"""Generate the lltai English ⇄ Arabic parallel dataset (fully offline, deterministic).

    uv run python scripts/generate_dataset.py                  # data/en_ar.csv + data/ar_en.csv
    uv run python scripts/generate_dataset.py --size 50000 --seed 42 --out data

Sources: the hand-curated lexicon (scripts/dataset_src/lexicon.py), Arabic/English number
words, slot tables and aligned sentence templates (scripts/dataset_src/templates.py).
"""

from __future__ import annotations

import argparse
import csv
import random
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.dataset_src import lexicon  # noqa: E402
from scripts.dataset_src.grammar import (  # noqa: E402
    COUNT_NOUNS,
    ar_number,
    en_number,
    to_arabic_indic,
)
from scripts.dataset_src.templates import (  # noqa: E402
    DOSES,
    NUMERIC_RANGES,
    TABLES,
    TEMPLATES,
    slot_value,
)

FIELDS = ["id", "source", "target", "domain", "type", "split", "variant", "entities"]
DOMAINS = ["general", "medical", "emergency", "security", "numbers_time"]
SPLIT_RATIOS = (("train", 0.90), ("val", 0.05), ("test", 0.05))

CHOICE_RE = re.compile(r"\{(\w+):([^|{}]*)\|([^{}]*)\}")
SLOT_RE = re.compile(r"[{<](\w+?)(\d*)(?:\.(\w+))?[}>]")
NUMBER_RE = re.compile(r"\d+(?:[.:]\d+)?")
TASHKEEL_RE = re.compile(r"[ً-ْ]")

# Gulf-dialect rewrites applied to some Arabic sources in ar_en (phrase-level, longest first)
GULF = [
    ("ماذا حدث", "وش صار"),
    ("لا أستطيع", "ما أقدر"),
    ("هل تستطيع", "تقدر"),
    ("أحتاج إلى", "أبي"),
    ("نحتاج إلى", "نبي"),
    ("لا أفهم", "ما أفهم"),
    ("لا أعرف", "ما أدري"),
    ("كيف أصل إلى", "كيف أروح"),
    ("أين", "وين"),
    ("الآن", "الحين"),
    ("ماذا", "وش"),
    ("لماذا", "ليش"),
    ("كثيرا", "واجد"),
    ("جيد", "زين"),
    ("نعم", "إيه"),
]


@dataclass
class Pair:
    en: str
    ar: str
    domain: str
    type: str
    en_entities: list[str] = field(default_factory=list)
    ar_entities: list[str] = field(default_factory=list)


# ------------------------------------------------------------------ special (numeric) slots
def _time(rng: random.Random) -> dict:
    h = rng.randint(1, 12)
    m = rng.choice([0, 0, 0, 5, 10, 15, 20, 30, 30, 40, 45, 50])
    period = rng.choice(["am", "pm"])
    clock = f"{h}:{m:02d}" if m else f"{h}"
    if period == "am":
        ar_period = "ليلا" if h == 12 else "صباحا"
    elif h == 12 or h < 3:
        ar_period = "ظهرا" if h == 12 else "بعد الظهر"
    elif h < 6:
        ar_period = "عصرا"
    else:
        ar_period = "مساء"
    return {"en": f"{clock} {period}", "ar": f"{clock} {ar_period}", "g": "m", "ent": [clock]}


def _num(lo: int, hi: int):
    def f(rng: random.Random) -> dict:
        n = str(rng.randint(lo, hi))
        return {"en": n, "ar": n, "g": "m", "ent": [n]}

    return f


def _dose(rng: random.Random) -> dict:
    (en_u, ar_u), amounts = rng.choice(sorted(DOSES.items()))
    s = f"{rng.choice(amounts):g}"
    return {"en": f"{s} {en_u}", "ar": f"{s} {ar_u}", "g": "m", "ent_en": [s, en_u], "ent_ar": [s, ar_u]}


def _temp(rng: random.Random) -> dict:
    s = f"{rng.randint(350, 415) / 10:.1f}"
    return {"en": s, "ar": s, "g": "m", "ent": [s]}


def _phone(rng: random.Random) -> dict:
    s = rng.choice(["911", "997", "998", "999", "112", "937", "993"]) if rng.random() < 0.4 else \
        "05" + "".join(str(rng.randint(0, 9)) for _ in range(8))
    return {"en": s, "ar": s, "g": "m", "ent": [s]}


def _count(kind: str):
    noun = COUNT_NOUNS[kind]
    lo, hi = NUMERIC_RANGES[kind]

    def f(rng: random.Random) -> dict:
        n = rng.randint(lo, hi)
        return {"en": noun.en(n), "ar": noun.ar(n), "g": "m", "ent": [str(n)]}

    return f


SPECIAL = {
    "time": _time, "dose": _dose, "temp": _temp, "phone": _phone,
    "sys": _num(85, 200), "dia": _num(45, 120), "pulse": _num(40, 180), "spo2": _num(75, 100),
    "rr": _num(8, 40), "glucose": _num(40, 500), "weight": _num(3, 150), "room": _num(1, 450),
    "floor": _num(1, 30), "gate": _num(1, 60), "bed": _num(1, 60), "plate": _num(1000, 9999),
    "num": _num(1, 1000),
    **{k: _count(k) for k in COUNT_NOUNS},
}
ENTITY_SLOTS = {"drug"}


def _draw(kind: str, rng: random.Random) -> dict:
    if kind in SPECIAL:
        return SPECIAL[kind](rng)
    v = slot_value(kind, rng.choice(TABLES[kind]))
    if kind in ENTITY_SLOTS:
        v["ent_en"], v["ent_ar"] = [v["en"]], [v["ar"]]
    return v


# ------------------------------------------------------------------ template filling
def _slot_names(*texts: str) -> list[str]:
    names = set()
    for t in texts:
        for m in SLOT_RE.finditer(t):
            names.add(m.group(1) + m.group(2))
        for m in CHOICE_RE.finditer(t):
            names.add(m.group(1))
    return sorted(names)


def _kind(name: str) -> str:
    """'time2' -> 'time' (second independent draw); 'spo2' is a slot type of its own."""
    return name if name in SPECIAL or name in TABLES else name.rstrip("0123456789")


def _render(text: str, values: dict[str, dict], lang: str) -> str:
    text = CHOICE_RE.sub(lambda m: m.group(2) if values[m.group(1)]["g"] == "m" else m.group(3), text)

    def sub(m: re.Match) -> str:
        v = values[m.group(1) + m.group(2)]
        attr = m.group(3)
        if attr is None:
            return v[lang]
        out = v.get(attr)
        if out is None:
            raise KeyError(f"slot {m.group(0)} has no form '{attr}'")
        return out

    return SLOT_RE.sub(sub, text)


def _fill(en_t: str, ar_t: str, domain: str, rng: random.Random) -> Pair:
    values = {name: _draw(_kind(name), rng) for name in _slot_names(en_t, ar_t)}
    en = _render(en_t, values, "en")
    ar = _render(ar_t, values, "ar")
    en = en[0].upper() + en[1:]
    en_ents, ar_ents = [], []
    for v in values.values():
        en_ents += v.get("ent", []) + v.get("ent_en", [])
        ar_ents += v.get("ent", []) + v.get("ent_ar", [])
    return Pair(en, ar, domain, "sentence", _uniq(en_ents), _uniq(ar_ents))


def _uniq(xs: list[str]) -> list[str]:
    return list(dict.fromkeys(xs))


def parse_templates() -> list[tuple[str, str, str]]:
    out = []
    for domain, block in TEMPLATES.items():
        for line in block.strip().splitlines():
            if line.strip():
                en, ar = (p.strip() for p in line.split("||"))
                out.append((domain, en, ar))
    return out


# ------------------------------------------------------------------ pair sources
def word_pairs() -> list[Pair]:
    pairs = [Pair(en, ar, dom, "word" if " " not in en else "phrase") for en, ar, dom, _ in lexicon.entries()]
    for n in range(0, 1001):
        en, ar = en_number(n), ar_number(n)
        pairs.append(Pair(en, ar, "numbers_time", "word" if " " not in en and "-" not in en else "phrase",
                          [], []))
    return pairs


def phrase_pairs(rng: random.Random) -> list[Pair]:
    """Short noun/number phrases derived from the slot tables."""
    out: list[Pair] = []
    for kind, domain in (("p", "general"), ("sp", "security"), ("hplace", "medical"), ("place", "general"),
                         ("item", "security"), ("forbidden", "security"), ("allergen", "medical"),
                         ("route", "medical"), ("freq", "medical"), ("cond", "medical"), ("dir", "general"),
                         ("lang", "general")):
        for row in TABLES[kind]:
            v = slot_value(kind, row)
            out.append(Pair(v["en"], v["ar"], domain, "phrase"))
    for row in TABLES["part"]:
        v = slot_value("part", row)
        for en_pfx, attr in (("my", "poss1"), ("your", "poss2"), ("his", "poss3m"), ("her", "poss3f"),
                             ("the", "def")):
            out.append(Pair(f"{en_pfx} {v['en']}", v[attr], "medical", "phrase"))
        out.append(Pair(f"pain in the {v['en']}", f"ألم في {v['def']}", "medical", "phrase"))
    for row in TABLES["sym"]:
        v = slot_value("sym", row)
        out.append(Pair(f"the {v['en']}", v["def"], "medical", "phrase"))
    for row in TABLES["drug"]:
        v = slot_value("drug", row)
        out.append(Pair(f"the {v['en']}", v["def"], "medical", "phrase", [v["en"]], [v["ar"]]))
        for (en_u, ar_u), amounts in sorted(DOSES.items()):
            for d in rng.sample(amounts, min(4, len(amounts))):
                d = f"{d:g}"
                out.append(Pair(f"{d} {en_u} of {v['en']}", f"{d} {ar_u} من {v['def']}", "medical",
                                "phrase", [d, en_u, v["en"]], [d, ar_u, v["ar"]]))
    for row in TABLES["color"]:
        v = slot_value("color", row)
        for veh in TABLES["veh"]:
            out.append(Pair(f"a {v['en']} {veh[0]}", f"{veh[1]} {v['f']}", "security", "phrase"))
    for kind, noun in COUNT_NOUNS.items():
        lo, hi = NUMERIC_RANGES[kind]
        for n in range(lo, min(hi, 60) + 1):
            dom = "numbers_time" if kind in ("hours", "days", "weeks", "months", "minutes", "years", "times") \
                else "general"
            out.append(Pair(noun.en(n), noun.ar(n), dom, "phrase", [str(n)], [str(n)]))
            if kind in ("hours", "days", "minutes", "weeks"):
                out.append(Pair(f"every {noun.en(n)}", f"كل {noun.ar(n)}", "numbers_time", "phrase", [str(n)], [str(n)]))
                out.append(Pair(f"for {noun.en(n)}", f"لمدة {noun.ar(n)}", "numbers_time", "phrase", [str(n)], [str(n)]))
                out.append(Pair(f"{noun.en(n)} ago", f"قبل {noun.ar(n)}", "numbers_time", "phrase", [str(n)], [str(n)]))
    for h in range(1, 13):
        for m in (0, 15, 30, 45):
            for period in ("am", "pm"):
                t = _time_fixed(h, m, period)
                out.append(Pair(f"at {t['en']}", f"الساعة {t['ar']}", "numbers_time", "phrase", t["ent"], t["ent"]))
    for n in range(1, 31):
        out.append(Pair(f"floor {n}", f"الطابق {n}", "general", "phrase", [str(n)], [str(n)]))
        out.append(Pair(f"room {n * 7}", f"الغرفة رقم {n * 7}", "general", "phrase", [str(n * 7)], [str(n * 7)]))
    return out


def _time_fixed(h: int, m: int, period: str) -> dict:
    class R:  # deterministic stand-in for _time's rng
        def __init__(self):
            self.calls = iter([h, m, period])

        def randint(self, *_):
            return next(self.calls)

        def choice(self, _):
            return next(self.calls)

    return _time(R())


def sentence_pairs(n_target: int, rng: random.Random) -> list[Pair]:
    templates = parse_templates()
    out: list[Pair] = []
    seen: set[str] = set()
    stale = 0
    order = list(range(len(templates)))
    while len(out) < n_target and stale < 20:
        rng.shuffle(order)
        added = 0
        for i in order:
            domain, en_t, ar_t = templates[i]
            p = _fill(en_t, ar_t, domain, rng)
            if p.en in seen:
                continue
            seen.add(p.en)
            out.append(p)
            added += 1
            if len(out) >= n_target:
                break
        stale = stale + 1 if added == 0 else 0
    return out


# ------------------------------------------------------------------ variants (input noise)
def _asr_style(text: str) -> str:
    """Speech-recognition-like input: no sentence punctuation, lower case. Decimal points (7.5) are kept."""
    return re.sub(r"(?<!\d)[.,]|[.,](?!\d)|[!?؟،]", "", text).lower().strip()


def en_variant(p: Pair, rng: random.Random) -> tuple[str, str]:
    if p.type == "sentence" and rng.random() < 0.15:
        return _asr_style(p.en), "asr_style"
    return p.en, "original"


def ar_variant(p: Pair, rng: random.Random) -> tuple[str, str, list[str]]:
    src, ents = p.ar, p.ar_entities
    r = rng.random()
    if TASHKEEL_RE.search(src) and rng.random() < 0.5:
        return TASHKEEL_RE.sub("", src), "no_tashkeel", ents
    gulf = _gulf(src)
    if gulf != src and r < 0.30:
        return gulf, "gulf_dialect", ents
    if NUMBER_RE.search(src) and r < 0.30:
        return to_arabic_indic(src), "arabic_indic_digits", [to_arabic_indic(e) for e in ents]
    if r < 0.38:
        return re.sub("[أإآ]", "ا", src), "no_hamza", ents
    if r < 0.44 and re.search(r"ة\b", src):
        return re.sub(r"ة\b", "ه", src), "ta_marbuta_as_ha", ents
    if p.type == "sentence" and r < 0.54:
        return _asr_style(src), "asr_style", ents
    return src, "original", ents


def _gulf(text: str) -> str:
    out = text
    for msa, gulf in GULF:
        out = re.sub(rf"(?<!\w){msa}(?!\w)", gulf, out)
    return out


# ------------------------------------------------------------------ assembly
def assign_splits(rows: list[dict], rng: random.Random) -> None:
    by_domain: dict[str, list[dict]] = {}
    for r in rows:
        by_domain.setdefault(r["domain"], []).append(r)
    for domain in sorted(by_domain):
        group = by_domain[domain]
        idx = list(range(len(group)))
        rng.shuffle(idx)
        n = len(group)
        n_val = round(n * SPLIT_RATIOS[1][1])
        n_test = round(n * SPLIT_RATIOS[2][1])
        for rank, i in enumerate(idx):
            group[i]["split"] = "test" if rank < n_test else "val" if rank < n_test + n_val else "train"


def build_direction(direction: str, size: int, seed: int) -> list[dict]:
    rng = random.Random(f"{seed}-{direction}")
    base = word_pairs() + phrase_pairs(rng)
    sentences = sentence_pairs(max(0, size - len(base)) + size // 10, rng)  # headroom for de-duplication
    rows: list[dict] = []
    seen: set[str] = set()
    for p in base + sentences:
        if direction == "en_ar":
            src, variant = en_variant(p, rng)
            tgt, ents = p.ar, p.en_entities
        else:
            src, variant, ents = ar_variant(p, rng)
            tgt = p.en
        if not src or src in seen:
            continue
        seen.add(src)
        rows.append({"source": src, "target": tgt, "domain": p.domain, "type": p.type, "variant": variant,
                     "entities": "|".join(ents)})
        if len(rows) >= size:
            break
    rng.shuffle(rows)
    assign_splits(rows, rng)
    prefix = direction.replace("_", "")
    for i, r in enumerate(rows, 1):
        r["id"] = f"{prefix}-{i:06d}"
    return rows


def write_csv(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in FIELDS})


def summarize(name: str, rows: list[dict]) -> str:
    def fmt(c: Counter) -> str:
        return ", ".join(f"{k}={v}" for k, v in sorted(c.items()))

    return (f"{name}: {len(rows)} rows\n  type: {fmt(Counter(r['type'] for r in rows))}\n"
            f"  domain: {fmt(Counter(r['domain'] for r in rows))}\n  split: {fmt(Counter(r['split'] for r in rows))}\n"
            f"  variant: {fmt(Counter(r['variant'] for r in rows))}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--size", type=int, default=50_000, help="rows per direction file")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out", type=Path, default=ROOT / "data")
    args = ap.parse_args(argv)
    for direction in ("en_ar", "ar_en"):
        rows = build_direction(direction, args.size, args.seed)
        write_csv(rows, args.out / f"{direction}.csv")
        print(summarize(direction, rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
