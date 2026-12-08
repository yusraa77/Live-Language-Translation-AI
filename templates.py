"""Aligned EN/AR sentence templates and the slot tables used to fill them.

Template syntax (same in both languages):
  {slot}            the slot value in the template's language
  {slot.attr}       a named form of the slot value (e.g. part.poss1 -> "رأسي", sym.np -> "a fever")
  {slot:X|Y}        X if the slot's grammatical gender is masculine, Y if feminine
  <slot.attr>       a slot reference usable inside a {slot:X|Y} choice
Slot names ending in digits (hours2) draw a second independent value of the same type.
"""

from __future__ import annotations

from scripts.dataset_src.grammar import COUNT_NOUNS, ar_definite, ar_possessive


def _rows(block: str) -> list[list[str]]:
    return [[p.strip() for p in line.split("|")] for line in block.strip().splitlines() if line.strip()]


# --- people (gender drives Arabic agreement) -------------------------------------------------
# en | ar | g
PERSONS = _rows("""
the patient|المريض|m
the man|الرجل|m
the boy|الولد|m
the child|الطفل|m
the baby|الرضيع|m
the old man|الرجل المسن|m
the driver|السائق|m
the injured man|الرجل المصاب|m
the young man|الشاب|m
the worker|العامل|m
the passenger|المسافر|m
the visitor|الزائر|m
the student|الطالب|m
my father|أبي|m
my son|ابني|m
my brother|أخي|m
my husband|زوجي|m
my grandfather|جدي|m
my friend|صديقي|m
the woman|المرأة|f
the girl|الفتاة|f
the mother|الأم|f
the old woman|المرأة المسنة|f
the pregnant woman|المرأة الحامل|f
the injured woman|المرأة المصابة|f
the lady|السيدة|f
the little girl|الطفلة|f
the nurse|الممرضة|f
my mother|أمي|f
my daughter|ابنتي|f
my sister|أختي|f
my wife|زوجتي|f
my grandmother|جدتي|f
""")

# security-context people
SEC_PERSONS = _rows("""
the suspect|المشتبه به|m
the man|الرجل|m
the driver|السائق|m
the passenger|المسافر|m
the visitor|الزائر|m
the young man|الشاب|m
the guard|الحارس|m
the officer|الضابط|m
the witness|الشاهد|m
the woman|المرأة|f
the girl|الفتاة|f
the lady|السيدة|f
the female passenger|المسافرة|f
the female visitor|الزائرة|f
""")

# en | ar (indefinite) | g
BODY_PARTS = _rows("""
head|رأس|m
chest|صدر|m
stomach|معدة|f
back|ظهر|m
neck|رقبة|f
arm|ذراع|f
hand|يد|f
leg|ساق|f
foot|قدم|f
knee|ركبة|f
shoulder|كتف|m
eye|عين|f
ear|أذن|f
throat|حلق|m
tooth|ضرس|m
ankle|كاحل|m
wrist|معصم|m
elbow|مرفق|m
finger|إصبع|m
hip|ورك|m
jaw|فك|m
abdomen|بطن|m
nose|أنف|m
forehead|جبهة|f
thigh|فخذ|m
side|جنب|m
""")

# en noun phrase | en bare | ar indefinite | ar definite
SYMPTOMS = _rows("""
a fever|fever|حمى|الحمى
a high fever|high fever|حمى شديدة|الحمى الشديدة
a headache|headache|صداع|الصداع
a severe headache|severe headache|صداع شديد|الصداع الشديد
a cough|cough|سعال|السعال
a dry cough|dry cough|سعال جاف|السعال الجاف
nausea|nausea|غثيان|الغثيان
diarrhea|diarrhea|إسهال|الإسهال
dizziness|dizziness|دوخة|الدوخة
chest pain|chest pain|ألم في الصدر|ألم الصدر
abdominal pain|abdominal pain|ألم في البطن|ألم البطن
back pain|back pain|ألم في الظهر|ألم الظهر
shortness of breath|shortness of breath|ضيق في التنفس|ضيق التنفس
a rash|rash|طفح جلدي|الطفح الجلدي
a sore throat|sore throat|التهاب في الحلق|التهاب الحلق
a runny nose|runny nose|سيلان في الأنف|سيلان الأنف
chills|chills|قشعريرة|القشعريرة
fatigue|fatigue|تعب|التعب
vomiting|vomiting|قيء|القيء
palpitations|palpitations|خفقان|الخفقان
numbness|numbness|خدر|الخدر
swelling|swelling|تورم|التورم
blurred vision|blurred vision|تشوش في الرؤية|تشوش الرؤية
an earache|earache|ألم في الأذن|ألم الأذن
a toothache|toothache|ألم في الأسنان|ألم الأسنان
constipation|constipation|إمساك|الإمساك
heartburn|heartburn|حرقة في المعدة|حرقة المعدة
insomnia|insomnia|أرق|الأرق
joint pain|joint pain|ألم في المفاصل|ألم المفاصل
muscle pain|muscle pain|ألم في العضلات|ألم العضلات
""")

# en | ar (indefinite) ; definite form is derived
DRUGS = _rows("""
paracetamol|باراسيتامول
ibuprofen|إيبوبروفين
aspirin|أسبرين
morphine|مورفين
insulin|إنسولين
adrenaline|أدرينالين
amoxicillin|أموكسيسيلين
penicillin|بنسلين
metformin|ميتفورمين
heparin|هيبارين
warfarin|وارفارين
salbutamol|سالبوتامول
prednisolone|بريدنيزولون
diazepam|ديازيبام
omeprazole|أوميبرازول
ondansetron|أوندانسيترون
furosemide|فوروسيميد
naloxone|نالوكسون
lidocaine|ليدوكائين
codeine|كودايين
tramadol|ترامادول
ceftriaxone|سيفترياكسون
azithromycin|أزيثروميسين
ciprofloxacin|سيبروفلوكساسين
dexamethasone|ديكساميثازون
hydrocortisone|هيدروكورتيزون
atropine|أتروبين
amiodarone|أميودارون
cetirizine|سيتريزين
loratadine|لوراتادين
""")

# allergens: en | ar (definite)
ALLERGENS = _rows("""
penicillin|البنسلين
aspirin|الأسبرين
peanuts|الفول السوداني
nuts|المكسرات
eggs|البيض
milk|الحليب
seafood|المأكولات البحرية
latex|اللاتكس
dust|الغبار
pollen|حبوب اللقاح
bee stings|لسعات النحل
ibuprofen|الإيبوبروفين
sulfa drugs|أدوية السلفا
gluten|الغلوتين
""")

# en | ar

ROUTES = _rows("""
by mouth|عن طريق الفم
intravenously|عن طريق الوريد
into the muscle|في العضل
under the tongue|تحت اللسان
under the skin|تحت الجلد
""")

FREQUENCIES = _rows("""
once a day|مرة واحدة في اليوم
twice a day|مرتين في اليوم
three times a day|ثلاث مرات في اليوم
four times a day|أربع مرات في اليوم
before meals|قبل الأكل
after meals|بعد الأكل
at bedtime|قبل النوم
in the morning|في الصباح
in the evening|في المساء
as needed|عند الحاجة
""")

CONDITIONS = _rows("""
diabetes|السكري
high blood pressure|ارتفاع ضغط الدم
asthma|الربو
heart disease|مرض في القلب
epilepsy|الصرع
kidney disease|مرض في الكلى
anemia|فقر الدم
a heart condition|مشكلة في القلب
cancer|السرطان
arthritis|التهاب المفاصل
a thyroid problem|مشكلة في الغدة الدرقية
""")

TESTS = _rows("""
a blood test|تحليل دم|تحليل الدم
a urine test|تحليل بول|تحليل البول
an X-ray|أشعة سينية|الأشعة السينية
a CT scan|أشعة مقطعية|الأشعة المقطعية
an MRI|رنين مغناطيسي|الرنين المغناطيسي
an ultrasound|فحص بالموجات فوق الصوتية|فحص الموجات فوق الصوتية
an ECG|تخطيط للقلب|تخطيط القلب
a pregnancy test|اختبار حمل|اختبار الحمل
a blood sugar test|فحص لسكر الدم|فحص سكر الدم
""")

# en (with article) | ar (definite)
HOSPITAL_PLACES = _rows("""
the emergency room|قسم الطوارئ
the operating room|غرفة العمليات
the intensive care unit|وحدة العناية المركزة
the waiting room|غرفة الانتظار
the pharmacy|الصيدلية
the laboratory|المختبر
the radiology department|قسم الأشعة
the reception|الاستقبال
the maternity ward|جناح الولادة
the children's ward|جناح الأطفال
the isolation room|غرفة العزل
the recovery room|غرفة الإفاقة
the clinic|العيادة
the burn unit|وحدة الحروق
the blood bank|بنك الدم
""")

PLACES = _rows("""
the hospital|المستشفى
the pharmacy|الصيدلية
the police station|مركز الشرطة
the airport|المطار
the bus station|محطة الحافلات
the train station|محطة القطار
the exit|المخرج
the emergency exit|مخرج الطوارئ
the entrance|المدخل
the bathroom|دورة المياه
the elevator|المصعد
the stairs|الدرج
the parking lot|موقف السيارات
the mosque|المسجد
the market|السوق
the hotel|الفندق
the embassy|السفارة
the bank|البنك
the school|المدرسة
the reception|الاستقبال
the assembly point|نقطة التجمع
the shelter|الملجأ
the main gate|البوابة الرئيسية
the information desk|مكتب الاستعلامات
the gas station|محطة الوقود
the restaurant|المطعم
the clinic|العيادة
the office|المكتب
""")

DIRECTIONS = _rows("""
on the left|على اليسار
on the right|على اليمين
straight ahead|إلى الأمام مباشرة
upstairs|في الطابق العلوي
downstairs|في الطابق السفلي
next to the entrance|بجانب المدخل
behind the building|خلف المبنى
at the end of the corridor|في نهاية الممر
across the street|في الجهة المقابلة من الشارع
near the main gate|قرب البوابة الرئيسية
""")

INCIDENTS = _rows("""
a fire|حريق|الحريق
an explosion|انفجار|الانفجار
a car accident|حادث سيارة|حادث السيارة
a gas leak|تسرب غاز|تسرب الغاز
a building collapse|انهيار مبنى|انهيار المبنى
a flood|فيضان|الفيضان
an earthquake|زلزال|الزلزال
a chemical spill|تسرب كيميائي|التسرب الكيميائي
a stampede|تدافع|التدافع
a power outage|انقطاع كهرباء|انقطاع الكهرباء
a fight|شجار|الشجار
a robbery|سطو|السطو
""")

# en | ar (definite)
SEC_ITEMS = _rows("""
your bag|حقيبتك
your passport|جواز سفرك
your ID card|بطاقة هويتك
your phone|هاتفك
your wallet|محفظتك
your keys|مفاتيحك
your ticket|تذكرتك
your documents|وثائقك
your driver's license|رخصة قيادتك
your entry permit|تصريح دخولك
your backpack|حقيبة ظهرك
your laptop|حاسوبك المحمول
""")

FORBIDDEN = _rows("""
weapons|الأسلحة
knives|السكاكين
sharp objects|الأدوات الحادة
liquids|السوائل
lighters|الولاعات
drones|الطائرات المسيرة
cameras|الكاميرات
explosives|المتفجرات
fireworks|الألعاب النارية
alcohol|الكحول
""")

COLORS = _rows("""
red|أحمر|حمراء
blue|أزرق|زرقاء
green|أخضر|خضراء
yellow|أصفر|صفراء
black|أسود|سوداء
white|أبيض|بيضاء
gray|رمادي|رمادية
brown|بني|بنية
""")

# en | ar | ar gender ; vehicles for "a {color} {vehicle}"
VEHICLES = _rows("""
car|سيارة|f
truck|شاحنة|f
van|حافلة صغيرة|f
motorcycle|دراجة نارية|f
bus|حافلة|f
pickup truck|سيارة نقل|f
""")

DAYS_OF_WEEK = _rows("""
Sunday|الأحد
Monday|الاثنين
Tuesday|الثلاثاء
Wednesday|الأربعاء
Thursday|الخميس
Friday|الجمعة
Saturday|السبت
""")

LANGUAGES = _rows("""
Arabic|العربية
English|الإنجليزية
French|الفرنسية
Urdu|الأردية
Hindi|الهندية
Bengali|البنغالية
Tagalog|التاغالوغية
Indonesian|الإندونيسية
Turkish|التركية
Persian|الفارسية
""")

NATIONALITIES = _rows("""
Saudi|سعودي|سعودية
Egyptian|مصري|مصرية
Indian|هندي|هندية
Pakistani|باكستاني|باكستانية
Filipino|فلبيني|فلبينية
British|بريطاني|بريطانية
American|أمريكي|أمريكية
Yemeni|يمني|يمنية
Sudanese|سوداني|سودانية
Jordanian|أردني|أردنية
Syrian|سوري|سورية
Indonesian|إندونيسي|إندونيسية
""")

# numeric slots: type -> (min, max) ; count nouns come from grammar.COUNT_NOUNS
NUMERIC_RANGES = {
    "hours": (3, 72), "days": (3, 30), "weeks": (3, 12), "months": (3, 24), "minutes": (3, 60),
    "years": (3, 95), "tablets": (3, 12), "people": (3, 200), "injured": (3, 120), "children": (3, 40),
    "cars": (3, 30), "bags": (3, 15), "meters": (3, 900), "kilometers": (3, 300), "times": (3, 10),
}
# unit (en, ar) -> realistic amounts
DOSES = {
    ("mg", "ملغ"): [5, 10, 20, 25, 40, 50, 75, 80, 100, 125, 150, 200, 250, 300, 325, 400, 500, 600, 650, 750,
                    800, 875, 1000],
    ("ml", "مل"): [2.5, 5, 7.5, 10, 15, 20],
    ("mcg", "ميكروغرام"): [25, 50, 100, 200, 500],
    ("g", "غرام"): [1, 2],
}


def _prefixed(prefix: str, word: str) -> str:
    """Attach a one-letter preposition: ل + المريض -> للمريض, ب + أبي -> بأبي."""
    if prefix == "ل" and word.startswith("ال"):
        return "لل" + word[2:]
    return prefix + word


def slot_value(kind: str, row: list[str]) -> dict:
    """Turn a table row into a slot value: {"en", "ar", "g", ...attrs}."""
    if kind in ("p", "sp"):
        en, ar, g = row
        return {"en": en, "ar": ar, "g": g, "li": _prefixed("ل", ar), "bi": _prefixed("ب", ar)}
    if kind == "part":
        en, ar, g = row
        v = {"en": en, "ar": ar, "g": g, "def": ar_definite(ar)}
        for k, person in (("poss1", "1s"), ("poss2", "2m"), ("poss3m", "3m"), ("poss3f", "3f")):
            v[k] = ar_possessive(ar, person)
        v["bposs3m"], v["bposs3f"] = "ب" + v["poss3m"], "ب" + v["poss3f"]
        return v
    if kind == "sym":
        np, en, ar, ar_def = row
        return {"en": en, "np": np, "ar": ar, "def": ar_def, "g": "m"}
    if kind == "drug":
        en, ar = row
        return {"en": en, "ar": ar, "def": ar_definite(ar), "g": "m"}
    if kind in ("test", "inc"):
        np, ar, ar_def = row
        return {"en": np, "ar": ar, "def": ar_def, "bare": np.split(" ", 1)[1], "g": "m"}
    if kind == "color":
        en, m, f = row
        return {"en": en, "ar": m, "f": f, "g": "m"}
    if kind == "veh":
        en, ar, g = row
        return {"en": en, "ar": ar, "g": g}
    if kind == "nat":
        en, m, f = row
        return {"en": en, "ar": m, "f": f, "g": "m"}
    en, ar = row[0], row[1]
    return {"en": en, "ar": ar, "g": "m"}


TABLES = {
    "p": PERSONS, "sp": SEC_PERSONS, "part": BODY_PARTS, "sym": SYMPTOMS, "drug": DRUGS, "allergen": ALLERGENS,
    "route": ROUTES, "freq": FREQUENCIES, "cond": CONDITIONS, "test": TESTS,
    "hplace": HOSPITAL_PLACES, "place": PLACES, "dir": DIRECTIONS, "inc": INCIDENTS, "item": SEC_ITEMS,
    "forbidden": FORBIDDEN, "color": COLORS, "veh": VEHICLES, "dow": DAYS_OF_WEEK, "lang": LANGUAGES,
    "nat": NATIONALITIES,
}
SPECIAL_SLOTS = {"time", "dose", "temp", "sys", "dia", "pulse", "spo2", "room", "floor", "gate", "phone",
                 "bed", "plate", "num", "glucose", "weight", "rr"} | set(COUNT_NOUNS)


# --- templates: domain -> block of "EN || AR" lines ---------------------------------------------
TEMPLATES: dict[str, str] = {}

TEMPLATES["medical"] = """
My {part} hurts. || {part.poss1} {part:يؤلمني|تؤلمني}.
My {part} hurts a lot. || {part.poss1} {part:يؤلمني|تؤلمني} كثيرا.
I have pain in my {part}. || أشعر بألم في {part.poss1}.
I have a sharp pain in my {part}. || أشعر بألم حاد في {part.poss1}.
I can't move my {part}. || لا أستطيع تحريك {part.poss1}.
Does your {part} hurt? || هل {part:يؤلمك|تؤلمك} {part.poss2}؟
Can you move your {part}? || هل تستطيع تحريك {part.poss2}؟
Show me your {part}. || أرني {part.poss2}.
Don't move your {part}. || لا تحرك {part.poss2}.
{p} injured {p:his|her} {part}. || {p} {p:أصيب|أصيبت} في {p:<part.poss3m>|<part.poss3f>}.
{p} has pain in {p:his|her} {part}. || {p} {p:يشعر|تشعر} بألم في {p:<part.poss3m>|<part.poss3f>}.
{p} broke {p:his|her} {part}. || {p} {p:كسر|كسرت} {p:<part.poss3m>|<part.poss3f>}.
{p} cannot feel {p:his|her} {part}. || {p} لا {p:يشعر|تشعر} {p:<part.bposs3m>|<part.bposs3f>}.
The pain started in my {part}. || بدأ الألم في {part.poss1}.
I have {sym.np}. || أعاني من {sym}.
I have had {sym.np} for {days}. || أعاني من {sym} منذ {days}.
I have had {sym.np} for {hours}. || أعاني من {sym} منذ {hours}.
{p} has {sym.np}. || {p} {p:يعاني|تعاني} من {sym}.
{p} has had {sym.np} since {dow}. || {p} {p:يعاني|تعاني} من {sym} منذ يوم {dow}.
{p} has had {sym.np} for {days}. || {p} {p:يعاني|تعاني} من {sym} منذ {days}.
Do you have {sym.np}? || هل تعاني من {sym}؟
Does {p} have {sym.np}? || هل {p:يعاني|تعاني} {p} من {sym}؟
When did the {sym} start? || منذ متى تعاني من {sym}؟
{p} does not have {sym.np}. || {p} لا {p:يعاني|تعاني} من {sym}.
I don't have {sym.np}. || لا أعاني من {sym}.
Give {p} {dose} of {drug}. || أعطِ {p} {dose} من {drug.def}.
Give {dose} of {drug} every {hours}. || أعطِ {dose} من {drug.def} كل {hours}.
Give {dose} of {drug} {route}. || أعطِ {dose} من {drug.def} {route}.
Give {dose} of {drug} {freq}. || أعطِ {dose} من {drug.def} {freq}.
Do not give {drug} to {p}. || لا تعطِ {drug.def} {p.li}.
Do not give {p} {drug}. || لا تعطِ {p} {drug.def}.
Do not give more than {dose} of {drug}. || لا تعطِ أكثر من {dose} من {drug.def}.
Do not give {drug} on an empty stomach. || لا تعطِ {drug.def} على معدة فارغة.
Stop the {drug} immediately. || أوقف {drug.def} فورا.
Take {tablets} {freq}. || تناول {tablets} {freq}.
Take {dose} of {drug} {freq}. || تناول {dose} من {drug.def} {freq}.
Take {dose} of {drug} every {hours} for {days}. || تناول {dose} من {drug.def} كل {hours} لمدة {days}.
Take this medicine {freq} for {days}. || تناول هذا الدواء {freq} لمدة {days}.
Did you take {drug} today? || هل تناولت {drug.def} اليوم؟
{p} took {dose} of {drug} at {time}. || {p} {p:تناول|تناولت} {dose} من {drug.def} الساعة {time}.
{p} took {tablets} of {drug}. || {p} {p:تناول|تناولت} {tablets} من {drug.def}.
The next dose of {drug} is at {time}. || الجرعة التالية من {drug.def} الساعة {time}.
The maximum dose is {dose} per day. || الجرعة القصوى هي {dose} في اليوم.
Inject {dose} of {drug} {route}. || احقن {dose} من {drug.def} {route}.
Are you allergic to {allergen}? || هل لديك حساسية من {allergen}؟
I am allergic to {allergen}. || لدي حساسية من {allergen}.
I am not allergic to {allergen}. || ليس لدي حساسية من {allergen}.
{p} is allergic to {allergen}. || {p} {p:لديه|لديها} حساسية من {allergen}.
{p} is not allergic to {allergen}. || {p} ليس {p:لديه|لديها} حساسية من {allergen}.
Do you have {cond}? || هل تعاني من {cond}؟
I have {cond}. || أعاني من {cond}.
{p} has {cond}. || {p} {p:يعاني|تعاني} من {cond}.
{p} does not have {cond}. || {p} لا {p:يعاني|تعاني} من {cond}.
The blood pressure is {sys} over {dia}. || ضغط الدم {sys} على {dia}.
{p}'s blood pressure is {sys} over {dia}. || ضغط الدم لدى {p} {sys} على {dia}.
The pulse is {pulse} beats per minute. || النبض {pulse} في الدقيقة.
The heart rate is {pulse}. || معدل ضربات القلب {pulse}.
The temperature is {temp} degrees. || درجة الحرارة {temp} درجة.
{p} has a temperature of {temp} degrees. || درجة حرارة {p} {temp} درجة.
Oxygen saturation is {spo2} percent. || تشبع الأكسجين {spo2} بالمئة.
The respiratory rate is {rr} breaths per minute. || معدل التنفس {rr} في الدقيقة.
Blood sugar is {glucose} milligrams per deciliter. || سكر الدم {glucose} ملليغرام لكل ديسيلتر.
{p} weighs {weight} kilograms. || وزن {p} {weight} كغ.
{p} is {years} old. || عمر {p} {years}.
The patient in bed {bed} needs {drug}. || المريض في السرير رقم {bed} يحتاج إلى {drug.def}.
The patient in room {room} has {sym.np}. || المريض في الغرفة رقم {room} يعاني من {sym}.
Check the blood pressure every {minutes}. || افحص ضغط الدم كل {minutes}.
Check the blood pressure every {hours}. || افحص ضغط الدم كل {hours}.
Check the blood sugar before meals. || افحص سكر الدم قبل الأكل.
We need {test.en}. || نحتاج إلى إجراء {test}.
We need {test.en} for {p}. || نحتاج إلى إجراء {test} {p.li}.
{p} needs {test.en}. || {p} {p:يحتاج|تحتاج} إلى {test}.
The results of the {test.bare} are normal. || نتائج {test.def} طبيعية.
The results of the {test.bare} will be ready in {hours}. || ستكون نتائج {test.def} جاهزة خلال {hours}.
The results of the {test.bare} are not ready yet. || نتائج {test.def} ليست جاهزة بعد.
Take {p} to {hplace}. || خذ {p} إلى {hplace}.
Take {p} to {hplace} immediately. || خذ {p} إلى {hplace} فورا.
Please wait in {hplace}. || من فضلك انتظر في {hplace}.
Where is {hplace}? || أين {hplace}؟
{hplace} is {dir}. || {hplace} {dir}.
{p} is in {hplace}. || {p} في {hplace}.
{p} was moved to {hplace}. || {p:نقل|نقلت} {p} إلى {hplace}.
The doctor will see you in {minutes}. || سيراك الطبيب خلال {minutes}.
Your appointment is on {dow} at {time}. || موعدك يوم {dow} الساعة {time}.
Come back in {days}. || عد بعد {days}.
Come back in {weeks}. || عد بعد {weeks}.
Do not eat or drink for {hours} before the surgery. || لا تأكل ولا تشرب لمدة {hours} قبل العملية.
Do not eat anything after {time}. || لا تأكل أي شيء بعد الساعة {time}.
Rest for {days}. || استرح لمدة {days}.
Drink plenty of water. || اشرب الكثير من الماء.
Keep the wound clean and dry. || حافظ على الجرح نظيفا وجافا.
Change the dressing every {days}. || غيّر الضمادة كل {days}.
Remove the stitches in {days}. || تزال الغرز بعد {days}.
Are you pregnant? || هل أنت حامل؟
How many weeks pregnant are you? || في أي أسبوع من الحمل أنت؟
I have been pregnant for {weeks}. || أنا حامل منذ {weeks}.
Has {p} vomited? || هل {p:تقيأ|تقيأت} {p}؟
{p} vomited {times} today. || {p} {p:تقيأ|تقيأت} {times} اليوم.
{p} fainted {minutes} ago. || {p:أغمي|أغمي} على {p} قبل {minutes}.
{p} is not breathing. || {p} لا {p:يتنفس|تتنفس}.
{p} is breathing normally. || {p} {p:يتنفس|تتنفس} بشكل طبيعي.
{p} is unconscious. || {p} {p:فاقد|فاقدة} الوعي.
{p} is conscious. || {p} {p:واع|واعية}.
{p} is bleeding heavily. || {p} {p:ينزف|تنزف} بشدة.
{p} is bleeding from the {part}. || {p} {p:ينزف|تنزف} من {part.def}.
{p} is in stable condition. || حالة {p} مستقرة.
{p} is in critical condition. || حالة {p} حرجة.
{p} needs surgery. || {p} {p:يحتاج|تحتاج} إلى عملية جراحية.
{p} needs a blood transfusion. || {p} {p:يحتاج|تحتاج} إلى نقل دم.
{p} needs oxygen. || {p} {p:يحتاج|تحتاج} إلى أكسجين.
{p} has diabetes and needs insulin. || {p} {p:مصاب|مصابة} بالسكري {p:ويحتاج|وتحتاج} إلى الإنسولين.
{p} has not eaten for {hours}. || {p} لم {p:يأكل|تأكل} منذ {hours}.
{p} has not slept for {days}. || {p} لم {p:ينم|تنم} منذ {days}.
{p} has a history of {cond}. || {p} {p:لديه|لديها} تاريخ مرضي مع {cond}.
Is {p} taking any medication? || هل {p:يتناول|تتناول} {p} أي أدوية؟
{p} takes {drug} every day. || {p} {p:يتناول|تتناول} {drug.def} كل يوم.
{p} stopped taking {drug} {days} ago. || {p} {p:توقف|توقفت} عن تناول {drug.def} قبل {days}.
Sign the consent form, please. || وقّع استمارة الموافقة من فضلك.
Do you agree to the surgery? || هل توافق على العملية؟
The surgery will take about {hours}. || ستستغرق العملية حوالي {hours}.
Visiting hours end at {time}. || تنتهي ساعات الزيارة الساعة {time}.
Only {people} are allowed in the room. || يسمح بدخول {people} فقط إلى الغرفة.
Wash your hands before entering. || اغسل يديك قبل الدخول.
Wear a mask in {hplace}. || ارتدِ كمامة في {hplace}.
"""

TEMPLATES["emergency"] = """
There is {inc.en}! || هناك {inc}!
There is {inc.en} at {place}. || هناك {inc} في {place}.
There is {inc.en} on floor {floor}. || هناك {inc} في الطابق {floor}.
There was {inc.en} {minutes} ago. || وقع {inc} قبل {minutes}.
The {inc.bare} happened at {time}. || وقع {inc.def} الساعة {time}.
How many people are injured? || كم عدد المصابين؟
There are {injured}. || يوجد {injured}.
There are {injured} and {people} trapped. || يوجد {injured} و{people} محاصرون.
{people} are trapped inside the building. || {people} محاصرون داخل المبنى.
{children} are missing. || {children} مفقودون.
Evacuate the building now. || أخلوا المبنى الآن.
Evacuate floor {floor} immediately. || أخلوا الطابق {floor} فورا.
Go to {place} now. || اذهبوا إلى {place} الآن.
Use the emergency exit. || استخدموا مخرج الطوارئ.
Do not use the elevator. || لا تستخدموا المصعد.
Do not use the elevator, use the stairs. || لا تستخدموا المصعد، استخدموا الدرج.
Do not go back inside. || لا تعودوا إلى الداخل.
Do not touch {p}. || لا تلمس {p}.
Do not move {p}. || لا تحرك {p}.
Do not give {p} any water. || لا تعطِ {p} أي ماء.
Keep {p} warm. || أبقِ {p} {p:دافئا|دافئة}.
Lay {p} on {p:his|her} side. || ضع {p} على {p:جنبه|جنبها}.
Raise {p:his|her} legs. || ارفع {p:ساقيه|ساقيها}.
Press firmly on the wound. || اضغط بقوة على الجرح.
Apply pressure for {minutes}. || اضغط لمدة {minutes}.
Start CPR now. || ابدأ الإنعاش القلبي الرئوي الآن.
Give rescue breaths {times}. || أعطِ أنفاس الإنقاذ {times}.
Push hard and fast in the center of the chest. || اضغط بقوة وبسرعة في منتصف الصدر.
Bring the defibrillator. || أحضر جهاز إزالة الرجفان.
Bring a stretcher. || أحضر نقالة.
Bring the first aid kit. || أحضر حقيبة الإسعافات الأولية.
Send more ambulances to {place}. || أرسلوا المزيد من سيارات الإسعاف إلى {place}.
The ambulance will arrive in {minutes}. || ستصل سيارة الإسعاف خلال {minutes}.
The ambulance is {kilometers} away. || سيارة الإسعاف على بعد {kilometers}.
The fire is {meters} from here. || الحريق على بعد {meters} من هنا.
Stay {meters} away from the building. || ابقوا على بعد {meters} من المبنى.
Call the emergency number {phone}. || اتصل برقم الطوارئ {phone}.
The emergency number is {phone}. || رقم الطوارئ هو {phone}.
Call me on {phone}. || اتصل بي على الرقم {phone}.
Is anyone injured? || هل هناك أي مصاب؟
Is anyone trapped? || هل هناك أي شخص محاصر؟
Can you hear me? || هل تسمعني؟
Can you walk? || هل تستطيع المشي؟
Can you breathe? || هل تستطيع التنفس؟
Stay calm, help is coming. || حافظ على هدوئك، المساعدة في الطريق.
Stay where you are. || ابقَ في مكانك.
Cover your mouth and nose. || غطِّ فمك وأنفك.
Stay low under the smoke. || ابقَ منخفضا تحت الدخان.
Turn off the gas. || أغلق الغاز.
Do not light any fire. || لا تشعل أي نار.
{p} is trapped under the rubble. || {p} {p:محاصر|محاصرة} تحت الأنقاض.
{p} is missing. || {p} {p:مفقود|مفقودة}.
{p} was last seen at {time}. || {p:شوهد|شوهدت} {p} آخر مرة الساعة {time}.
{p} was last seen near {place}. || {p:شوهد|شوهدت} {p} آخر مرة قرب {place}.
{p} is {years} old and is wearing a {color} shirt. || عمر {p} {years} {p:ويرتدي|وترتدي} قميصا لونه {color}.
{p} has been missing for {hours}. || {p} {p:مفقود|مفقودة} منذ {hours}.
{p} has burns on {p:his|her} {part}. || {p} {p:لديه|لديها} حروق في {p:<part.poss3m>|<part.poss3f>}.
{p} inhaled a lot of smoke. || {p} {p:استنشق|استنشقت} الكثير من الدخان.
{p} fell from floor {floor}. || {p} {p:سقط|سقطت} من الطابق {floor}.
{p} fell {meters} down. || {p} {p:سقط|سقطت} من ارتفاع {meters}.
{p} was hit by a {color} {veh}. || {p:صدمت|صدمت} {p} {veh} {veh:<color.ar>|<color.f>}.
{p} is in shock. || {p} {p:مصاب|مصابة} بصدمة.
{p} was stung by a scorpion {minutes} ago. || {p:لدغ|لدغت} {p} عقرب قبل {minutes}.
{p} was bitten by a snake. || {p:لدغ|لدغت} {p} ثعبان.
The road is closed for {hours}. || الطريق مغلق لمدة {hours}.
The water level is rising. || منسوب المياه يرتفع.
Move to higher ground. || انتقلوا إلى مكان مرتفع.
The shelter is {dir}. || الملجأ {dir}.
The assembly point is {dir}. || نقطة التجمع {dir}.
The emergency exit is {dir}. || مخرج الطوارئ {dir}.
We have {injured} at {place}. || لدينا {injured} في {place}.
Send fire trucks to {place} now. || أرسلوا سيارات الإطفاء إلى {place} الآن.
This is a mass casualty incident. || هذا حادث إصابات جماعية.
Priority one: {injured}. || الأولوية الأولى: {injured}.
Red tag for {p}. || بطاقة حمراء {p.li}.
"""

TEMPLATES["security"] = """
Please show me {item}. || من فضلك أرني {item}.
Open your bag, please. || افتح حقيبتك من فضلك.
Put {item} on the table. || ضع {item} على الطاولة.
Put {item} in the tray. || ضع {item} في الصندوق.
Take {item} with you. || خذ {item} معك.
Do not leave {item} unattended. || لا تترك {item} دون مراقبة.
We need to search your bag. || نحتاج إلى تفتيش حقيبتك.
Your name is not on the list. || اسمك ليس في القائمة.
What is your name? || ما اسمك؟
What is your nationality? || ما جنسيتك؟
I am {nat}. || أنا {nat}.
{sp} is {nat}. || {sp} {sp:<nat.ar>|<nat.f>}.
Do you speak {lang}? || هل تتكلم {lang}؟
I speak {lang}. || أتكلم {lang}.
{sp} speaks only {lang}. || {sp} {sp:يتكلم|تتكلم} {lang} فقط.
We need an interpreter for {lang}. || نحتاج إلى مترجم للغة {lang}.
Where are you going? || إلى أين أنت ذاهب؟
Where are you coming from? || من أين أنت قادم؟
What is the purpose of your visit? || ما هو غرض زيارتك؟
How long will you stay? || كم من الوقت ستبقى؟
I will stay for {days}. || سأبقى لمدة {days}.
I will stay for {weeks}. || سأبقى لمدة {weeks}.
Stop the car. || أوقف السيارة.
Turn off the engine. || أطفئ المحرك.
Step out of the vehicle. || انزل من المركبة.
Keep your hands where I can see them. || أبقِ يديك حيث أستطيع رؤيتهما.
Put your hands up. || ارفع يديك.
Do not move. || لا تتحرك.
Stand behind the line. || قف خلف الخط.
Wait here for {minutes}. || انتظر هنا لمدة {minutes}.
Please go to gate {gate}. || من فضلك اذهب إلى البوابة رقم {gate}.
Gate {gate} is closed. || البوابة رقم {gate} مغلقة.
Gate {gate} opens at {time}. || تفتح البوابة رقم {gate} الساعة {time}.
{forbidden} are not allowed. || {forbidden} غير مسموح بها.
{forbidden} are not allowed inside. || {forbidden} غير مسموح بها في الداخل.
Do you have any {forbidden}? || هل معك أي من {forbidden}؟
I don't have any {forbidden}. || ليس معي أي من {forbidden}.
This area is restricted. || هذه منطقة محظورة.
Authorized personnel only. || للمصرح لهم فقط.
Entry is not allowed after {time}. || الدخول غير مسموح بعد الساعة {time}.
The curfew starts at {time}. || يبدأ حظر التجول الساعة {time}.
Report to {place}. || توجه إلى {place}.
Go to {place}. || اذهب إلى {place}.
{place} is {dir}. || {place} {dir}.
Where is {place}? || أين {place}؟
How do I get to {place}? || كيف أصل إلى {place}؟
{sp} is carrying {bags}. || {sp} {sp:يحمل|تحمل} {bags}.
{sp} left a bag near {place}. || {sp} {sp:ترك|تركت} حقيبة قرب {place}.
There is a suspicious bag near {place}. || هناك حقيبة مشبوهة قرب {place}.
There is a suspicious package at gate {gate}. || هناك طرد مشبوه عند البوابة رقم {gate}.
Do not touch the package. || لا تلمس الطرد.
Move away from the bag. || ابتعد عن الحقيبة.
{sp} ran towards {place}. || {sp} {sp:ركض|ركضت} باتجاه {place}.
{sp} is wearing a {color} jacket. || {sp} {sp:يرتدي|ترتدي} سترة {color.f}.
{sp} is driving a {color} {veh}. || {sp} {sp:يقود|تقود} {veh} {veh:<color.ar>|<color.f>}.
The license plate number is {plate}. || رقم لوحة السيارة {plate}.
{sp} is about {years} old. || عمر {sp} حوالي {years}.
{sp} is not allowed to enter. || {sp} غير {sp:مسموح له|مسموح لها} بالدخول.
{sp} is allowed to enter. || {sp} {sp:مسموح له|مسموح لها} بالدخول.
{sp} was arrested at {time}. || {sp:اعتقل|اعتقلت} {sp} الساعة {time}.
Did you lose {item}? || هل فقدت {item}؟
Someone stole {item}. || سرق أحدهم {item}.
When did you lose {item}? || متى فقدت {item}؟
Did you see what happened? || هل رأيت ما حدث؟
I saw {sp} at {time}. || رأيت {sp} الساعة {time}.
I saw {inc.en} near {place}. || رأيت {inc} قرب {place}.
Please fill in this form. || من فضلك املأ هذه الاستمارة.
Sign here, please. || وقّع هنا من فضلك.
Your permit expires in {days}. || ينتهي تصريحك بعد {days}.
Your visa is valid for {months}. || تأشيرتك صالحة لمدة {months}.
Your passport has expired. || انتهت صلاحية جواز سفرك.
We will return {item} after the inspection. || سنعيد {item} بعد التفتيش.
The inspection will take {minutes}. || سيستغرق التفتيش {minutes}.
There are {people} in the queue. || يوجد {people} في الطابور.
We have {cars} at the checkpoint. || لدينا {cars} عند نقطة التفتيش.
Close gate {gate} now. || أغلق البوابة رقم {gate} الآن.
Lock down the building. || أغلقوا المبنى بالكامل.
All units go to gate {gate}. || على جميع الوحدات التوجه إلى البوابة رقم {gate}.
Call security to room {room}. || استدع الأمن إلى الغرفة رقم {room}.
"""

TEMPLATES["general"] = """
Where is {place}? || أين {place}؟
How do I get to {place}? || كيف أصل إلى {place}؟
{place} is {dir}. || {place} {dir}.
{place} is about {meters} from here. || {place} على بعد حوالي {meters} من هنا.
{place} opens at {time}. || موعد فتح {place} الساعة {time}.
{place} closes at {time}. || موعد إغلاق {place} الساعة {time}.
Meet me at {place} at {time}. || قابلني عند {place} الساعة {time}.
I am waiting at {place}. || أنا أنتظر عند {place}.
I need to go to {place}. || أحتاج إلى الذهاب إلى {place}.
Can you take me to {place}? || هل يمكنك أن تأخذني إلى {place}؟
Do you speak {lang}? || هل تتكلم {lang}؟
I don't speak {lang}. || لا أتكلم {lang}.
I speak a little {lang}. || أتكلم {lang} قليلا.
Can you speak more slowly? || هل يمكنك التكلم ببطء أكثر؟
Please repeat that. || من فضلك كرر ذلك.
I don't understand. || لا أفهم.
I need an interpreter. || أحتاج إلى مترجم.
My phone number is {phone}. || رقم هاتفي {phone}.
Call {p} on {phone}. || اتصل {p.bi} على الرقم {phone}.
{p} is waiting outside. || {p} {p:ينتظر|تنتظر} في الخارج.
{p} is coming in {minutes}. || {p} {p:سيصل|ستصل} خلال {minutes}.
{p} arrived at {time}. || {p:وصل|وصلت} {p} الساعة {time}.
{p} will arrive on {dow}. || {p:سيصل|ستصل} {p} يوم {dow}.
{p} is {nat}. || {p} {p:<nat.ar>|<nat.f>}.
{p} speaks {lang}. || {p} {p:يتكلم|تتكلم} {lang}.
{p} doesn't speak {lang}. || {p} لا {p:يتكلم|تتكلم} {lang}.
{p} is {years} old. || عمر {p} {years}.
I have been here for {days}. || أنا هنا منذ {days}.
I have been waiting for {minutes}. || أنا أنتظر منذ {minutes}.
I have been waiting for {hours}. || أنا أنتظر منذ {hours}.
Wait {minutes}, please. || انتظر {minutes} من فضلك.
The meeting is on {dow} at {time}. || الاجتماع يوم {dow} الساعة {time}.
See you on {dow}. || أراك يوم {dow}.
I will call you at {time}. || سأتصل بك الساعة {time}.
The bus leaves at {time}. || تغادر الحافلة الساعة {time}.
The flight leaves at {time}. || تقلع الرحلة الساعة {time}.
The train arrives at {time}. || يصل القطار الساعة {time}.
It takes {minutes} by car. || يستغرق الأمر {minutes} بالسيارة.
It takes {hours} by bus. || يستغرق الأمر {hours} بالحافلة.
Room {room} is on floor {floor}. || الغرفة رقم {room} في الطابق {floor}.
My room number is {room}. || رقم غرفتي {room}.
Go to floor {floor}. || اذهب إلى الطابق {floor}.
I have {children}. || لدي {children}.
We are {people}. || نحن {people}.
There are {people} here. || يوجد {people} هنا.
I need water, please. || أحتاج إلى ماء من فضلك.
Thank you for your help. || شكرا لمساعدتك.
"""

TEMPLATES["numbers_time"] = """
It is {time} now. || الساعة الآن {time}.
At {time}. || الساعة {time}.
Before {time}. || قبل الساعة {time}.
After {time}. || بعد الساعة {time}.
From {time} to {time2}. || من الساعة {time} إلى الساعة {time2}.
Every {hours}. || كل {hours}.
Every {minutes}. || كل {minutes}.
Every {days}. || كل {days}.
For {days}. || لمدة {days}.
For {weeks}. || لمدة {weeks}.
For {months}. || لمدة {months}.
For {hours}. || لمدة {hours}.
In {minutes}. || خلال {minutes}.
In {hours}. || خلال {hours}.
{days} ago. || قبل {days}.
{hours} ago. || قبل {hours}.
{minutes} ago. || قبل {minutes}.
{years} ago. || قبل {years}.
On {dow} at {time}. || يوم {dow} الساعة {time}.
Next {dow}. || يوم {dow} القادم.
Last {dow}. || يوم {dow} الماضي.
{dose}. || {dose}.
{dose} of {drug}. || {dose} من {drug.def}.
{tablets} {freq}. || {tablets} {freq}.
Number {num}. || رقم {num}.
Room {room}. || الغرفة رقم {room}.
Gate {gate}. || البوابة رقم {gate}.
Floor {floor}. || الطابق {floor}.
Bed {bed}. || السرير رقم {bed}.
{temp} degrees. || {temp} درجة.
{spo2} percent. || {spo2} بالمئة.
{sys} over {dia}. || {sys} على {dia}.
"""
