# lltai English ⇄ Arabic Dataset

A synthetic English ⇄ Arabic parallel corpus for **emergency, medical and security** communication. It is generated offline and is fully reproducible. It is the reference data behind the Phase 1 translation step:

- **Grounding (retrieval):** for every input, `lltai` finds the most similar dataset pairs and the dataset glossary terms the input contains, and adds them to the Gemini prompt (`src/lltai/dataset/`, `src/lltai/llm/prompts.py`).
- **Offline baseline:** `TranslationMemory` returns the closest dataset translation. The notebook uses it when no Gemini key is configured.
- **Evaluation:** the `test` split is used for chrF/BLEU and entity-preservation checks in `notebooks/lltai_demo.ipynb`.

| File | Direction | Rows |
|---|---|---|
| `en_ar.csv` | English source → Arabic target | 50,000 |
| `ar_en.csv` | Arabic source → English target | 50,000 |

## Schema

UTF-8 CSV with a header row and one pair per row.

| Column | Meaning |
|---|---|
| `id` | `enar-000001` / `aren-000001` |
| `source` | Text in the source language (what the user says or types) |
| `target` | Reference translation (clean MSA Arabic or standard English) |
| `domain` | `general`, `medical`, `emergency`, `security`, `numbers_time` |
| `type` | `word` (single lexicon word), `phrase` (multi-word term or noun/number phrase), `sentence` |
| `split` | `train` (90%), `val` (5%), `test` (5%), stratified by domain |
| `variant` | How the source was written. See [Source variants](#source-variants). |
| `entities` | Values that must survive translation unchanged, separated by `\|`: numbers, times, dose units, drug names (as written in the source) |

Example rows:

```
enar-000361,Take 10 ml of aspirin every 24 hours for 21 days.,تناول 10 مل من الأسبرين كل 24 ساعة لمدة 21 يوما.,medical,sentence,train,original,21|10|ml|aspirin|24
aren-000001,٨٠ ملغ من السيتريزين.,80 mg of cetirizine.,numbers_time,sentence,train,arabic_indic_digits,٨٠|ملغ|سيتريزين
```

## Statistics (seed 42, size 50,000)

| | `en_ar.csv` | `ar_en.csv` |
|---|---|---|
| words | 1,190 | 1,168 |
| phrases | 3,400 | 3,389 |
| sentences | 45,410 | 45,443 |
| medical | 22,093 | 22,070 |
| emergency | 8,380 | 8,358 |
| general | 8,375 | 8,362 |
| numbers_time | 5,645 | 5,721 |
| security | 5,507 | 5,489 |
| train / val / test | 45,000 / 2,500 / 2,500 | 45,000 / 2,500 / 2,500 |
| rows with entities | 35,063 | 35,104 |
| sentence length, English (mean words) | 6.7 | 6.7 |
| sentence length, Arabic (mean words) | 5.6 | 5.6 |
| distinct source tokens | 1,648 (EN) | 2,973 (AR, incl. variants) |

The `notebooks/lltai_demo.ipynb` notebook plots these distributions.

## How it is generated

`scripts/generate_dataset.py` builds it from three hand-written sources:

1. **Lexicon** (`scripts/dataset_src/lexicon.py`): 1,593 curated EN–AR term pairs in 37 categories.
   - Medical: body parts, symptoms, conditions, medications (generic drug names transliterated into Arabic), procedures, equipment, hospital places.
   - Emergency and security vocabulary.
   - Everyday words: people, professions, places, directions, transport, time, units, colours, adjectives, verbs, imperatives, ordinals, weather, animals, clothing, home, work, technology, government services.
2. **Number words** (`scripts/dataset_src/grammar.py`): every cardinal from 0 to 1,000 in both languages, e.g. "one hundred and twenty-five" = "مئة وخمسة وعشرون".
3. **Templates** (`scripts/dataset_src/templates.py`): 357 aligned EN/AR sentence templates (124 medical, 79 security, 75 emergency, 47 general, 32 numbers/time). Their slots are filled from tables of people, body parts, symptoms, drugs, doses, routes, frequencies, allergens, conditions, tests, places, incidents, documents, nationalities and languages, plus numeric generators (times, doses, vital signs, durations, counts, room and gate numbers, phone numbers).

Arabic grammar the generator handles explicitly:

- **Gender agreement** with the subject. For example, `{p:يعاني|تعاني}` gives "المريض يعاني" but "المرأة تعاني". Possessive suffixes come out as رأسي / رأسه / رأسها, and ة becomes ت before a suffix (رقبتي).
- **Counted nouns after digits:** 3–10 take the plural ("4 ساعات"), 11–99 the accusative singular ("12 ساعة", "15 يوما"), and 100, 101 and so on the singular.
- **Prepositions fused with the article:** ل + المريض → للمريض, ب + أبي → بأبي.
- **Dose units paired with realistic amounts:** mg 5–1000, ml 2.5–20, mcg 25–500, g 1–2.

Negation templates such as "Do not give …" / "لا تعطِ …" are included on purpose, because negation errors are a patient-safety risk (BRD §11).

### Source variants

Real input arrives as speech-recognition output or in informal spelling, so part of the sources is deliberately written in non-standard ways. **Targets are always clean.**

| Variant | File | Example |
|---|---|---|
| `original` | both | `Do not give aspirin to the patient.` |
| `asr_style` | both | `do not give aspirin to the patient` (no punctuation, lower case; decimals such as `7.5` are kept) |
| `arabic_indic_digits` | ar_en | `٥٠٠ ملغ` instead of `500 ملغ` |
| `no_hamza` | ar_en | `اعط` / `امي` instead of `أعط` / `أمي` |
| `ta_marbuta_as_ha` | ar_en | `الممرضه` instead of `الممرضة` |
| `no_tashkeel` | ar_en | `أعط` instead of `أعطِ` |
| `gulf_dialect` | ar_en | `وين المستشفى؟` (MSA `أين`), `أبي` (MSA `أحتاج إلى`), `الحين` (MSA `الآن`) |

`ar_en.csv` is not just `en_ar.csv` with the columns swapped. It is sampled with a different random stream and carries the Arabic input variants above, so the two files cover different sentences.

## Regenerate

```bash
cd lltai
uv run python scripts/generate_dataset.py                       # default: --size 50000 --seed 42 --out data
uv run python scripts/generate_dataset.py --size 200000 --seed 7 --out /tmp/big
shasum data/*.csv                                               # identical on every run with the same seed
```

Generation takes about 3 seconds. It needs no network, no API key and no LLM.

## Limitations

- **Synthetic.** Sentences come from templates, so the vocabulary is broad but the sentence structures repeat. Train, val and test share templates (with different slot values), so test scores overestimate performance on real speech. Use the dataset for grounding and regression checks, not as the only quality benchmark. BRD/wiki Phase 3 still calls for a human-reviewed corpus with real recordings.
- **Some fillers are clinically odd.** Slot values are drawn independently, which can produce things like "every 68 hours" or "The man broke his head". The pairs are still grammatical and correctly translated.
- **Arabic register.** Arabic targets are Modern Standard Arabic without tashkeel (except a few imperatives) and use Western digits. Only a small set of Gulf phrases is included, and other dialects are not covered.
- **No review yet.** The dataset has not been reviewed by a certified medical interpreter. Do not use it as a clinical reference.

## Licence

Generated by the project team for the King Khalid University graduation project *Live Language Translation Using AI Tools*. It may be used and modified freely for research and education. It contains no personal data, because all names, numbers and phone numbers are synthetic.
## Screenshots

### Home Interface
![Home Interface](Home%20Interface.png)

### User Login Interface
![User Login Interface](User%20Login%20Interface.png)

### User Register Interface
![User Register Interface](User%20Register%20Interface.png)

### User History Interface
![User History Interface](User%20History%20Interface.png)

### Admin Home Interface
![Admin Home Interface](Admin%20Home%20Interface.png)

### Admin Manage Users Interface
![Admin Manage Users Interface](Admin%20Manage%20Users%20Interface.png)
