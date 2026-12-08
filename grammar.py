"""Small amount of English/Arabic grammar needed by the dataset generator.

- Cardinal number words 0..1000 in both languages (Arabic: masculine, nominative).
- Arabic counted-noun agreement for numbers written as digits ("4 ساعات", "12 ساعة").
- Definite article and possessive suffixes for Arabic nouns.
"""

from __future__ import annotations

EN_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
           "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
EN_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

AR_ONES = ["صفر", "واحد", "اثنان", "ثلاثة", "أربعة", "خمسة", "ستة", "سبعة", "ثمانية", "تسعة", "عشرة"]
AR_TEENS = {11: "أحد عشر", 12: "اثنا عشر"}
AR_TENS = ["", "", "عشرون", "ثلاثون", "أربعون", "خمسون", "ستون", "سبعون", "ثمانون", "تسعون"]
AR_HUNDREDS = ["", "مئة", "مئتان", "ثلاثمئة", "أربعمئة", "خمسمئة", "ستمئة", "سبعمئة", "ثمانمئة", "تسعمئة"]

ARABIC_INDIC = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")


def en_number(n: int) -> str:
    if n < 20:
        return EN_ONES[n]
    if n < 100:
        t, o = divmod(n, 10)
        return EN_TENS[t] + (f"-{EN_ONES[o]}" if o else "")
    if n < 1000:
        h, r = divmod(n, 100)
        return f"{EN_ONES[h]} hundred" + (f" and {en_number(r)}" if r else "")
    if n == 1000:
        return "one thousand"
    raise ValueError(n)


def ar_number(n: int) -> str:
    if n <= 10:
        return AR_ONES[n]
    if n < 20:
        return AR_TEENS.get(n) or f"{AR_ONES[n - 10]} عشر"
    if n < 100:
        t, o = divmod(n, 10)
        return f"{AR_ONES[o]} و{AR_TENS[t]}" if o else AR_TENS[t]
    if n < 1000:
        h, r = divmod(n, 100)
        return AR_HUNDREDS[h] + (f" و{ar_number(r)}" if r else "")
    if n == 1000:
        return "ألف"
    raise ValueError(n)


def to_arabic_indic(text: str) -> str:
    return text.translate(ARABIC_INDIC)


class CountNoun:
    """English singular/plural + Arabic singular, plural (3..10) and accusative singular (11+)."""

    def __init__(self, en_sg: str, en_pl: str, ar_sg: str, ar_pl: str, ar_acc: str | None = None):
        self.en_sg, self.en_pl, self.ar_sg, self.ar_pl = en_sg, en_pl, ar_sg, ar_pl
        self.ar_acc = ar_acc or ar_sg

    def en(self, n: int | float) -> str:
        return f"{_fmt(n)} {self.en_sg if n == 1 else self.en_pl}"

    def ar(self, n: int | float) -> str:
        # Numbers are written as digits; only n >= 3 is generated so the digit is always kept.
        # 3..10 -> plural, 11..99 -> accusative singular, 100, 101, 102, ... -> genitive singular.
        if isinstance(n, float) or n % 100 > 10:
            return f"{_fmt(n)} {self.ar_acc}"
        if n % 100 in (0, 1, 2):
            return f"{_fmt(n)} {self.ar_sg}"
        return f"{_fmt(n)} {self.ar_pl}"


def _fmt(n: int | float) -> str:
    return f"{n:g}" if isinstance(n, float) else str(n)


HOURS = CountNoun("hour", "hours", "ساعة", "ساعات")
DAYS = CountNoun("day", "days", "يوم", "أيام", "يوما")
WEEKS = CountNoun("week", "weeks", "أسبوع", "أسابيع", "أسبوعا")
MONTHS = CountNoun("month", "months", "شهر", "أشهر", "شهرا")
MINUTES = CountNoun("minute", "minutes", "دقيقة", "دقائق")
YEARS = CountNoun("year", "years", "سنة", "سنوات")
TABLETS = CountNoun("tablet", "tablets", "قرص", "أقراص", "قرصا")
PEOPLE = CountNoun("person", "people", "شخص", "أشخاص", "شخصا")
INJURED = CountNoun("injured person", "injured people", "مصاب", "مصابين", "مصابا")
CHILDREN = CountNoun("child", "children", "طفل", "أطفال", "طفلا")
CARS = CountNoun("car", "cars", "سيارة", "سيارات")
BAGS = CountNoun("bag", "bags", "حقيبة", "حقائب")
METERS = CountNoun("meter", "meters", "متر", "أمتار", "مترا")
KILOMETERS = CountNoun("kilometer", "kilometers", "كيلومتر", "كيلومترات", "كيلومترا")
TIMES = CountNoun("time", "times", "مرة", "مرات")

COUNT_NOUNS = {
    "hours": HOURS, "days": DAYS, "weeks": WEEKS, "months": MONTHS, "minutes": MINUTES, "years": YEARS,
    "tablets": TABLETS, "people": PEOPLE, "injured": INJURED, "children": CHILDREN, "cars": CARS,
    "bags": BAGS, "meters": METERS, "kilometers": KILOMETERS, "times": TIMES,
}


def ar_definite(word: str) -> str | None:
    """'مستشفى' -> 'المستشفى'; 'غرفة الانتظار' (definite idafa) is already definite.

    Returns None for other multi-word phrases, where the article placement depends on
    whether the phrase is an idafa or a noun-adjective phrase and cannot be guessed.
    """
    if word.startswith("ال"):
        return word
    head, *rest = word.split(" ")
    if not rest:
        return "ال" + head
    if rest[-1].startswith("ال"):
        return word
    return None


_SUFFIXES = {"1s": "ي", "2m": "ك", "3m": "ه", "3f": "ها"}


def ar_possessive(word: str, person: str) -> str:
    """'رأس' + 1s -> 'رأسي'; 'رقبة' + 1s -> 'رقبتي'."""
    suffix = _SUFFIXES[person]
    stem = word[:-1] + "ت" if word.endswith("ة") else word
    return stem + suffix
