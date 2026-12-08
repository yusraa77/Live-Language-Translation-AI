"""Hand-curated English ⇄ Arabic lexicon (Modern Standard Arabic).

Each category is (domain, block); every non-empty block line is "english|arabic".
Lines starting with "#" are comments. Arabic is written without tashkeel except
where it disambiguates an imperative (e.g. "أعطِ").
"""

from __future__ import annotations

CATEGORIES: dict[str, tuple[str, str]] = {}


def _add(name: str, domain: str, block: str) -> None:
    CATEGORIES[name] = (domain, block)


def entries() -> list[tuple[str, str, str, str]]:
    """Return (english, arabic, domain, category) for every lexicon line, de-duplicated on english."""
    out: list[tuple[str, str, str, str]] = []
    seen: set[str] = set()
    for name, (domain, block) in CATEGORIES.items():
        for line in block.strip().splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            en, ar = (p.strip() for p in line.split("|", 1))
            key = en.lower()
            if key in seen:
                continue
            seen.add(key)
            out.append((en, ar, domain, name))
    return out


_add("greetings", "general", """
hello|مرحبا
hi|أهلا
good morning|صباح الخير
good evening|مساء الخير
good night|تصبح على خير
goodbye|مع السلامة
welcome|أهلا وسهلا
thank you|شكرا
thanks a lot|شكرا جزيلا
you're welcome|عفوا
please|من فضلك
sorry|آسف
excuse me|عذرا
yes|نعم
no|لا
okay|حسنا
of course|بالتأكيد
maybe|ربما
congratulations|مبروك
peace be upon you|السلام عليكم
how are you|كيف حالك
I am fine|أنا بخير
nice to meet you|تشرفت بمعرفتك
see you later|أراك لاحقا
take care|اعتن بنفسك
good luck|حظا سعيدا
""")

_add("pronouns", "general", """
I|أنا
you|أنت
he|هو
she|هي
we|نحن
they|هم
this|هذا
that|ذلك
these|هؤلاء
those|أولئك
here|هنا
there|هناك
everyone|الجميع
someone|شخص ما
nobody|لا أحد
something|شيء ما
nothing|لا شيء
everything|كل شيء
myself|نفسي
yourself|نفسك
""")

_add("question_words", "general", """
what|ماذا
where|أين
when|متى
why|لماذا
who|من
how|كيف
how much|كم
how many|كم عدد
which|أي
how long|كم من الوقت
""")

_add("family_people", "general", """
man|رجل
woman|امرأة
child|طفل
boy|ولد
girl|بنت
baby|رضيع
infant|رضيع حديث الولادة
teenager|مراهق
adult|بالغ
elderly person|شخص مسن
father|أب
mother|أم
son|ابن
daughter|ابنة
brother|أخ
sister|أخت
husband|زوج
wife|زوجة
grandfather|جد
grandmother|جدة
uncle|عم
aunt|عمة
cousin|ابن العم
nephew|ابن الأخ
niece|ابنة الأخ
family|عائلة
relative|قريب
friend|صديق
neighbor|جار
guest|ضيف
stranger|غريب
person|شخص
people|ناس
parents|والدان
twins|توأمان
fiancé|خطيب
widow|أرملة
orphan|يتيم
guardian|ولي الأمر
companion|مرافق
""")

_add("professions", "general", """
doctor|طبيب
nurse|ممرضة
surgeon|جراح
pharmacist|صيدلي
paramedic|مسعف
dentist|طبيب أسنان
midwife|قابلة
anesthesiologist|طبيب تخدير
radiologist|أخصائي أشعة
pediatrician|طبيب أطفال
cardiologist|طبيب قلب
psychiatrist|طبيب نفسي
physiotherapist|أخصائي علاج طبيعي
lab technician|فني مختبر
receptionist|موظف استقبال
police officer|شرطي
officer|ضابط
soldier|جندي
guard|حارس
security guard|حارس أمن
firefighter|رجل إطفاء
rescuer|منقذ
driver|سائق
pilot|طيار
engineer|مهندس
teacher|معلم
student|طالب
lawyer|محام
judge|قاض
interpreter|مترجم فوري
translator|مترجم
volunteer|متطوع
employee|موظف
manager|مدير
worker|عامل
cleaner|عامل نظافة
cook|طباخ
farmer|مزارع
merchant|تاجر
journalist|صحفي
technician|فني
electrician|كهربائي
plumber|سباك
mechanic|ميكانيكي
accountant|محاسب
secretary|سكرتير
customs officer|موظف جمارك
border guard|حرس الحدود
detective|محقق
investigator|محقق
""")

_add("body_parts", "medical", """
body|جسم
head|رأس
face|وجه
forehead|جبهة
eye|عين
eyes|عينان
eyebrow|حاجب
eyelid|جفن
ear|أذن
nose|أنف
mouth|فم
lip|شفة
tongue|لسان
tooth|سن
teeth|أسنان
molar|ضرس
gum|لثة
jaw|فك
chin|ذقن
cheek|خد
throat|حلق
neck|رقبة
shoulder|كتف
arm|ذراع
elbow|مرفق
forearm|ساعد
wrist|معصم
hand|يد
palm|كف
finger|إصبع
thumb|إبهام
fingernail|ظفر
chest|صدر
breast|ثدي
back|ظهر
lower back|أسفل الظهر
spine|عمود فقري
rib|ضلع
abdomen|بطن
stomach|معدة
belly button|سرة
waist|خصر
hip|ورك
pelvis|حوض
groin|أربية
leg|ساق
thigh|فخذ
knee|ركبة
shin|قصبة الساق
calf|ربلة الساق
ankle|كاحل
foot|قدم
heel|كعب
toe|إصبع القدم
skin|جلد
hair|شعر
scalp|فروة الرأس
skull|جمجمة
brain|دماغ
heart|قلب
lung|رئة
lungs|رئتان
liver|كبد
kidney|كلية
kidneys|كليتان
bladder|مثانة
intestine|أمعاء
colon|قولون
appendix|زائدة دودية
gallbladder|مرارة
pancreas|بنكرياس
spleen|طحال
thyroid|غدة درقية
uterus|رحم
ovary|مبيض
prostate|بروستاتا
blood|دم
vein|وريد
artery|شريان
muscle|عضلة
bone|عظم
joint|مفصل
nerve|عصب
tendon|وتر
ligament|رباط
cartilage|غضروف
bone marrow|نخاع العظم
spinal cord|حبل شوكي
esophagus|مريء
trachea|قصبة هوائية
diaphragm|حجاب حاجز
collarbone|ترقوة
shoulder blade|لوح الكتف
pupil|بؤبؤ العين
retina|شبكية العين
eardrum|طبلة الأذن
sinus|جيب أنفي
tonsils|لوزتان
lymph node|عقدة لمفاوية
""")

_add("symptoms", "medical", """
pain|ألم
severe pain|ألم شديد
mild pain|ألم خفيف
sharp pain|ألم حاد
dull pain|ألم خفيف مستمر
chronic pain|ألم مزمن
fever|حمى
high fever|حمى شديدة
headache|صداع
migraine|صداع نصفي
dizziness|دوخة
vertigo|دوار
nausea|غثيان
vomiting|قيء
diarrhea|إسهال
constipation|إمساك
cough|سعال
dry cough|سعال جاف
sore throat|التهاب الحلق
runny nose|سيلان الأنف
sneezing|عطس
shortness of breath|ضيق في التنفس
difficulty breathing|صعوبة في التنفس
wheezing|أزيز
chest pain|ألم في الصدر
palpitations|خفقان
fatigue|تعب
weakness|ضعف
fainting|إغماء
loss of consciousness|فقدان الوعي
confusion|ارتباك
seizure|نوبة صرع
convulsions|تشنجات
numbness|خدر
tingling|وخز
paralysis|شلل
swelling|تورم
bruise|كدمة
bleeding|نزيف
heavy bleeding|نزيف حاد
rash|طفح جلدي
itching|حكة
burning sensation|إحساس بالحرقة
chills|قشعريرة
sweating|تعرق
night sweats|تعرق ليلي
loss of appetite|فقدان الشهية
weight loss|فقدان الوزن
thirst|عطش
dehydration|جفاف
blurred vision|تشوش الرؤية
double vision|ازدواج الرؤية
ringing in the ears|طنين في الأذنين
hearing loss|فقدان السمع
toothache|ألم في الأسنان
earache|ألم في الأذن
stomachache|ألم في المعدة
abdominal pain|ألم في البطن
back pain|ألم في الظهر
joint pain|ألم في المفاصل
muscle pain|ألم في العضلات
cramps|تقلصات
stiffness|تيبس
insomnia|أرق
anxiety|قلق
panic attack|نوبة هلع
depression|اكتئاب
hallucinations|هلوسة
memory loss|فقدان الذاكرة
slurred speech|تلعثم في الكلام
pale skin|شحوب الجلد
yellow skin|اصفرار الجلد
blue lips|ازرقاق الشفتين
cold sweat|عرق بارد
tremor|رعشة
limping|عرج
blood in urine|دم في البول
blood in stool|دم في البراز
painful urination|ألم عند التبول
frequent urination|كثرة التبول
heartburn|حرقة المعدة
bloating|انتفاخ
hiccups|فواق
snoring|شخير
coughing up blood|سعال مصحوب بدم
nosebleed|نزيف الأنف
fainting spell|نوبة إغماء
""")

_add("conditions", "medical", """
disease|مرض
illness|مرض
infection|عدوى
inflammation|التهاب
injury|إصابة
wound|جرح
deep wound|جرح عميق
cut|جرح قطعي
burn|حرق
first-degree burn|حرق من الدرجة الأولى
second-degree burn|حرق من الدرجة الثانية
third-degree burn|حرق من الدرجة الثالثة
fracture|كسر
broken bone|عظم مكسور
sprain|التواء
dislocation|خلع
concussion|ارتجاج في المخ
head injury|إصابة في الرأس
internal bleeding|نزيف داخلي
shock|صدمة
heart attack|نوبة قلبية
cardiac arrest|سكتة قلبية
stroke|سكتة دماغية
diabetes|سكري
high blood pressure|ارتفاع ضغط الدم
low blood pressure|انخفاض ضغط الدم
hypertension|ارتفاع ضغط الدم المزمن
asthma|ربو
allergy|حساسية
allergic reaction|رد فعل تحسسي
anaphylaxis|صدمة تحسسية
pneumonia|التهاب رئوي
bronchitis|التهاب الشعب الهوائية
flu|إنفلونزا
cold|زكام
COVID-19|كوفيد-19
tuberculosis|سل
malaria|ملاريا
hepatitis|التهاب الكبد
cancer|سرطان
tumor|ورم
anemia|فقر الدم
epilepsy|صرع
kidney failure|فشل كلوي
liver failure|فشل كبدي
heart failure|فشل القلب
appendicitis|التهاب الزائدة الدودية
food poisoning|تسمم غذائي
poisoning|تسمم
overdose|جرعة زائدة
heatstroke|ضربة شمس
hypothermia|انخفاض حرارة الجسم
frostbite|قضمة الصقيع
drowning|غرق
choking|اختناق
suffocation|اختناق بسبب نقص الأكسجين
smoke inhalation|استنشاق الدخان
electric shock|صعقة كهربائية
snake bite|لدغة ثعبان
dog bite|عضة كلب
insect sting|لسعة حشرة
scorpion sting|لدغة عقرب
pregnancy|حمل
miscarriage|إجهاض
labor|مخاض
premature birth|ولادة مبكرة
dementia|خرف
autism|توحد
obesity|سمنة
malnutrition|سوء التغذية
arthritis|التهاب المفاصل
osteoporosis|هشاشة العظام
ulcer|قرحة
gastritis|التهاب المعدة
kidney stones|حصى الكلى
gallstones|حصى المرارة
urinary tract infection|التهاب المسالك البولية
meningitis|التهاب السحايا
sepsis|تعفن الدم
blood clot|جلطة دموية
pulmonary embolism|انسداد رئوي
hemorrhage|نزيف
trauma|رضح
spinal injury|إصابة في العمود الفقري
eye injury|إصابة في العين
chemical burn|حرق كيميائي
measles|حصبة
chickenpox|جدري الماء
mumps|النكاف
cholera|كوليرا
dengue fever|حمى الضنك
rabies|داء الكلب
tetanus|كزاز
""")

_add("medications", "medical", """
medicine|دواء
medication|دواء
drug|عقار
tablet|قرص
pill|حبة
capsule|كبسولة
syrup|شراب
injection|حقنة
ointment|مرهم
cream|كريم
drops|قطرات
eye drops|قطرة للعين
ear drops|قطرة للأذن
inhaler|بخاخ
spray|بخاخ
patch|لصقة
suppository|تحميلة
vaccine|لقاح
antibiotic|مضاد حيوي
painkiller|مسكن
anesthetic|مخدر
sedative|مهدئ
antidote|ترياق
antiseptic|مطهر
antihistamine|مضاد للهيستامين
paracetamol|باراسيتامول
acetaminophen|أسيتامينوفين
ibuprofen|إيبوبروفين
aspirin|أسبرين
morphine|مورفين
codeine|كودايين
tramadol|ترامادول
fentanyl|فنتانيل
insulin|إنسولين
adrenaline|أدرينالين
epinephrine|إبينفرين
amoxicillin|أموكسيسيلين
penicillin|بنسلين
ceftriaxone|سيفترياكسون
azithromycin|أزيثروميسين
ciprofloxacin|سيبروفلوكساسين
metformin|ميتفورمين
heparin|هيبارين
warfarin|وارفارين
nitroglycerin|نيتروغليسرين
salbutamol|سالبوتامول
prednisolone|بريدنيزولون
hydrocortisone|هيدروكورتيزون
dexamethasone|ديكساميثازون
diazepam|ديازيبام
lorazepam|لورازيبام
omeprazole|أوميبرازول
ondansetron|أوندانسيترون
furosemide|فوروسيميد
atropine|أتروبين
naloxone|نالوكسون
lidocaine|ليدوكائين
ketamine|كيتامين
oxytocin|أوكسيتوسين
amiodarone|أميودارون
digoxin|ديجوكسين
atorvastatin|أتورفاستاتين
amlodipine|أملوديبين
loratadine|لوراتادين
cetirizine|سيتريزين
clopidogrel|كلوبيدوقرل
saline|محلول ملحي
glucose|جلوكوز
oxygen|أكسجين
oral rehydration salts|أملاح الإرواء الفموي
iron supplements|مكملات الحديد
vitamin D|فيتامين د
calcium|كالسيوم
potassium|بوتاسيوم
magnesium|مغنيسيوم
prescription|وصفة طبية
dose|جرعة
dosage|جرعة
side effect|أثر جانبي
""")

_add("medical_procedures", "medical", """
examination|فحص
check-up|فحص دوري
diagnosis|تشخيص
treatment|علاج
surgery|عملية جراحية
operation|عملية
blood test|تحليل دم
urine test|تحليل بول
X-ray|أشعة سينية
CT scan|أشعة مقطعية
MRI|رنين مغناطيسي
ultrasound|موجات فوق صوتية
ECG|تخطيط القلب
biopsy|خزعة
vaccination|تطعيم
blood transfusion|نقل دم
dialysis|غسيل كلى
stitches|غرز
cast|جبيرة
splint|جبيرة مؤقتة
bandage|ضمادة
dressing|ضماد
CPR|إنعاش قلبي رئوي
resuscitation|إنعاش
defibrillation|إزالة الرجفان
intubation|تنبيب
IV drip|محلول وريدي
catheter|قسطرة
oxygen mask|قناع أكسجين
ventilation|تنفس صناعي
anesthesia|تخدير
amputation|بتر
delivery|ولادة
cesarean section|عملية قيصرية
physical therapy|علاج طبيعي
chemotherapy|علاج كيميائي
radiotherapy|علاج إشعاعي
admission|دخول المستشفى
discharge|خروج من المستشفى
follow-up|متابعة
referral|تحويل
triage|فرز
isolation|عزل
quarantine|حجر صحي
observation|مراقبة
consent|موافقة
informed consent|موافقة مستنيرة
medical history|تاريخ مرضي
allergy history|تاريخ الحساسية
vital signs|العلامات الحيوية
blood pressure|ضغط الدم
heart rate|معدل ضربات القلب
pulse|نبض
temperature|درجة الحرارة
oxygen saturation|تشبع الأكسجين
respiratory rate|معدل التنفس
blood sugar|سكر الدم
blood type|فصيلة الدم
weight|وزن
height|طول
appointment|موعد
""")

_add("medical_equipment", "medical", """
stretcher|نقالة
wheelchair|كرسي متحرك
crutches|عكازات
ambulance|سيارة إسعاف
syringe|حقنة
needle|إبرة
thermometer|ميزان حرارة
stethoscope|سماعة طبية
blood pressure monitor|جهاز قياس الضغط
glucometer|جهاز قياس السكر
pulse oximeter|جهاز قياس الأكسجين
defibrillator|جهاز إزالة الرجفان
ventilator|جهاز تنفس صناعي
oxygen tank|أسطوانة أكسجين
first aid kit|حقيبة إسعافات أولية
gloves|قفازات
face mask|كمامة
gown|رداء طبي
gauze|شاش
cotton|قطن
tourniquet|رباط ضاغط
scissors|مقص
scalpel|مشرط
tweezers|ملقط
cervical collar|طوق رقبة
spine board|لوح العمود الفقري
blanket|بطانية
ice pack|كمادة ثلج
hot pack|كمادة ساخنة
bed|سرير
hospital bed|سرير المستشفى
monitor|شاشة مراقبة
x-ray machine|جهاز الأشعة
infusion pump|مضخة التسريب
suction device|جهاز الشفط
""")

_add("medical_places", "medical", """
hospital|مستشفى
clinic|عيادة
pharmacy|صيدلية
emergency room|قسم الطوارئ
emergency department|قسم الطوارئ
intensive care unit|وحدة العناية المركزة
operating room|غرفة العمليات
waiting room|غرفة الانتظار
ward|جناح
maternity ward|جناح الولادة
pediatric ward|جناح الأطفال
laboratory|مختبر
radiology department|قسم الأشعة
reception|الاستقبال
health center|مركز صحي
blood bank|بنك الدم
burn unit|وحدة الحروق
isolation room|غرفة العزل
recovery room|غرفة الإفاقة
morgue|مشرحة
field hospital|مستشفى ميداني
first aid station|نقطة إسعاف
""")

_add("emergency", "emergency", """
emergency|حالة طوارئ
accident|حادث
car accident|حادث سيارة
traffic accident|حادث مروري
fire|حريق
explosion|انفجار
earthquake|زلزال
flood|فيضان
storm|عاصفة
sandstorm|عاصفة رملية
collapse|انهيار
building collapse|انهيار مبنى
gas leak|تسرب غاز
chemical spill|تسرب كيميائي
smoke|دخان
flames|ألسنة اللهب
victim|ضحية
casualty|مصاب
injured person|شخص مصاب
survivor|ناج
rescue|إنقاذ
evacuation|إخلاء
evacuate|يخلي
shelter|ملجأ
assembly point|نقطة التجمع
emergency exit|مخرج الطوارئ
fire exit|مخرج الحريق
fire extinguisher|طفاية حريق
fire alarm|إنذار الحريق
alarm|إنذار
siren|صفارة إنذار
help|مساعدة
danger|خطر
dangerous|خطير
safe|آمن
warning|تحذير
urgent|عاجل
immediately|فورا
quickly|بسرعة
slowly|ببطء
calm|هادئ
stay calm|حافظ على هدوئك
don't move|لا تتحرك
call an ambulance|اتصل بالإسعاف
call the police|اتصل بالشرطة
call the fire department|اتصل بالدفاع المدني
civil defense|الدفاع المدني
red crescent|الهلال الأحمر
paramedics|المسعفون
rescue team|فريق الإنقاذ
search and rescue|البحث والإنقاذ
first aid|إسعافات أولية
mass casualty incident|حادث إصابات جماعية
disaster|كارثة
crowd|حشد
stampede|تدافع
trapped|محاصر
missing person|شخص مفقود
unconscious|فاقد الوعي
conscious|واع
breathing|يتنفس
not breathing|لا يتنفس
alive|حي
dead|ميت
critical condition|حالة حرجة
stable condition|حالة مستقرة
serious condition|حالة خطيرة
priority|أولوية
hotline|خط ساخن
emergency number|رقم الطوارئ
""")

_add("security", "security", """
security|أمن
checkpoint|نقطة تفتيش
security check|تفتيش أمني
inspection|تفتيش
search|تفتيش
identity card|بطاقة الهوية
ID|هوية
passport|جواز سفر
visa|تأشيرة
residence permit|إقامة
driver's license|رخصة القيادة
permit|تصريح
entry permit|تصريح دخول
document|وثيقة
documents|وثائق
bag|حقيبة
luggage|أمتعة
suitcase|حقيبة سفر
backpack|حقيبة ظهر
weapon|سلاح
gun|مسدس
rifle|بندقية
knife|سكين
ammunition|ذخيرة
explosives|متفجرات
bomb|قنبلة
suspicious package|طرد مشبوه
suspicious object|جسم مشبوه
suspect|مشتبه به
criminal|مجرم
thief|لص
theft|سرقة
robbery|سطو
assault|اعتداء
fight|شجار
violence|عنف
threat|تهديد
attack|هجوم
terrorism|إرهاب
arrest|اعتقال
detention|احتجاز
prison|سجن
police station|مركز الشرطة
patrol|دورية
police car|سيارة شرطة
handcuffs|أصفاد
witness|شاهد
statement|إفادة
report|بلاغ
complaint|شكوى
investigation|تحقيق
evidence|دليل
fingerprint|بصمة
camera|كاميرا
surveillance camera|كاميرا مراقبة
metal detector|جهاز كشف المعادن
x-ray scanner|جهاز الفحص بالأشعة
barrier|حاجز
gate|بوابة
entrance|مدخل
exit|مخرج
restricted area|منطقة محظورة
authorized personnel only|للمصرح لهم فقط
curfew|حظر تجول
border|حدود
customs|جمارك
smuggling|تهريب
drugs|مخدرات
contraband|بضائع مهربة
lost and found|المفقودات
lost child|طفل تائه
hostage|رهينة
fugitive|هارب
riot|شغب
protest|احتجاج
lockdown|إغلاق تام
alert|حالة تأهب
clearance|تصريح أمني
badge|شارة
uniform|زي رسمي
radio|جهاز لاسلكي
flashlight|مصباح يدوي
vehicle|مركبة
license plate|لوحة السيارة
""")

_add("places", "general", """
house|منزل
home|بيت
apartment|شقة
building|مبنى
room|غرفة
kitchen|مطبخ
bathroom|حمام
toilet|دورة مياه
bedroom|غرفة نوم
living room|غرفة المعيشة
office|مكتب
school|مدرسة
university|جامعة
mosque|مسجد
church|كنيسة
market|سوق
supermarket|سوبر ماركت
shop|متجر
mall|مركز تسوق
bank|بنك
restaurant|مطعم
cafe|مقهى
hotel|فندق
airport|مطار
train station|محطة القطار
bus station|محطة الحافلات
bus stop|موقف الحافلات
port|ميناء
street|شارع
road|طريق
highway|طريق سريع
bridge|جسر
tunnel|نفق
square|ميدان
park|حديقة
parking lot|موقف سيارات
city|مدينة
village|قرية
desert|صحراء
sea|بحر
beach|شاطئ
mountain|جبل
river|نهر
farm|مزرعة
factory|مصنع
warehouse|مستودع
stadium|ملعب
embassy|سفارة
ministry|وزارة
court|محكمة
municipality|بلدية
gas station|محطة وقود
library|مكتبة
museum|متحف
post office|مكتب البريد
elevator|مصعد
stairs|درج
floor|طابق
ground floor|الطابق الأرضي
basement|قبو
roof|سطح
door|باب
window|نافذة
wall|جدار
corridor|ممر
hall|قاعة
camp|مخيم
neighborhood|حي
""")

_add("directions", "general", """
left|يسار
right|يمين
straight ahead|إلى الأمام مباشرة
back|خلف
up|أعلى
down|أسفل
north|شمال
south|جنوب
east|شرق
west|غرب
near|قريب
far|بعيد
inside|داخل
outside|خارج
in front of|أمام
behind|خلف
next to|بجانب
between|بين
above|فوق
below|تحت
upstairs|في الطابق العلوي
downstairs|في الطابق السفلي
around the corner|عند الزاوية
across the street|في الجهة المقابلة من الشارع
this way|من هنا
that way|من هناك
""")

_add("transport", "general", """
car|سيارة
bus|حافلة
truck|شاحنة
taxi|سيارة أجرة
train|قطار
metro|مترو
plane|طائرة
helicopter|مروحية
boat|قارب
ship|سفينة
motorcycle|دراجة نارية
bicycle|دراجة
fire truck|سيارة إطفاء
ticket|تذكرة
flight|رحلة جوية
seat|مقعد
seat belt|حزام الأمان
traffic light|إشارة المرور
traffic|زحمة السير
speed|سرعة
""")

_add("time_words", "numbers_time", """
time|وقت
now|الآن
today|اليوم
tomorrow|غدا
yesterday|أمس
tonight|الليلة
this morning|هذا الصباح
this evening|هذا المساء
morning|صباح
noon|ظهر
afternoon|بعد الظهر
evening|مساء
night|ليل
midnight|منتصف الليل
day|يوم
week|أسبوع
month|شهر
year|سنة
hour|ساعة
minute|دقيقة
second|ثانية
early|مبكرا
late|متأخرا
soon|قريبا
later|لاحقا
before|قبل
after|بعد
always|دائما
never|أبدا
sometimes|أحيانا
often|غالبا
usually|عادة
again|مرة أخرى
once|مرة واحدة
twice|مرتين
daily|يوميا
weekly|أسبوعيا
monthly|شهريا
every day|كل يوم
every night|كل ليلة
every morning|كل صباح
twice a day|مرتين في اليوم
three times a day|ثلاث مرات في اليوم
once a day|مرة واحدة في اليوم
before meals|قبل الأكل
after meals|بعد الأكل
on an empty stomach|على معدة فارغة
at bedtime|قبل النوم
as needed|عند الحاجة
right now|حالا
last night|الليلة الماضية
last week|الأسبوع الماضي
next week|الأسبوع القادم
two days ago|منذ يومين
Sunday|الأحد
Monday|الاثنين
Tuesday|الثلاثاء
Wednesday|الأربعاء
Thursday|الخميس
Friday|الجمعة
Saturday|السبت
January|يناير
February|فبراير
March|مارس
April|أبريل
May|مايو
June|يونيو
July|يوليو
August|أغسطس
September|سبتمبر
October|أكتوبر
November|نوفمبر
December|ديسمبر
spring|الربيع
summer|الصيف
autumn|الخريف
winter|الشتاء
""")

_add("units", "numbers_time", """
milligram|ملليغرام
gram|غرام
kilogram|كيلوغرام
microgram|ميكروغرام
milliliter|مليلتر
liter|لتر
centimeter|سنتيمتر
meter|متر
kilometer|كيلومتر
degree|درجة
percent|بالمئة
unit|وحدة
dose|جرعة
drop|قطرة
teaspoon|ملعقة صغيرة
tablespoon|ملعقة كبيرة
cup|كوب
bottle|زجاجة
box|علبة
piece|قطعة
half|نصف
quarter|ربع
third|ثلث
double|ضعف
""")

_add("colors", "general", """
red|أحمر
blue|أزرق
green|أخضر
yellow|أصفر
black|أسود
white|أبيض
gray|رمادي
brown|بني
orange|برتقالي
pink|وردي
purple|بنفسجي
dark|غامق
light|فاتح
""")

_add("adjectives", "general", """
big|كبير
small|صغير
long|طويل
short|قصير
tall|طويل القامة
heavy|ثقيل
light weight|خفيف
hot|حار
cold|بارد
warm|دافئ
new|جديد
old|قديم
young|شاب
good|جيد
bad|سيئ
fast|سريع
slow|بطيء
easy|سهل
difficult|صعب
clean|نظيف
dirty|متسخ
open|مفتوح
closed|مغلق
full|ممتلئ
empty|فارغ
wet|مبلل
dry|جاف
strong|قوي
weak|ضعيف
sick|مريض
healthy|بصحة جيدة
tired|متعب
hungry|جائع
thirsty|عطشان
happy|سعيد
sad|حزين
afraid|خائف
angry|غاضب
worried|قلق
pregnant|حامل
blind|أعمى
deaf|أصم
disabled|ذو إعاقة
injured|مصاب
broken|مكسور
swollen|متورم
infected|ملتهب
contagious|معد
normal|طبيعي
abnormal|غير طبيعي
high|مرتفع
low|منخفض
correct|صحيح
wrong|خطأ
important|مهم
necessary|ضروري
possible|ممكن
impossible|مستحيل
available|متاح
busy|مشغول
free|مجاني
expensive|غال
cheap|رخيص
quiet|هادئ
loud|عال
bright|ساطع
deep|عميق
shallow|سطحي
sharp|حاد
painful|مؤلم
severe|شديد
mild|خفيف
sudden|مفاجئ
chronic|مزمن
acute|حاد
alone|وحده
together|معا
ready|جاهز
lost|تائه
missing|مفقود
suspicious|مشبوه
forbidden|ممنوع
allowed|مسموح
""")

_add("verbs", "general", """
to be|يكون
to have|يملك
to go|يذهب
to come|يأتي
to eat|يأكل
to drink|يشرب
to sleep|ينام
to wake up|يستيقظ
to sit|يجلس
to stand|يقف
to walk|يمشي
to run|يركض
to stop|يتوقف
to wait|ينتظر
to open|يفتح
to close|يغلق
to give|يعطي
to take|يأخذ
to bring|يحضر
to carry|يحمل
to help|يساعد
to call|يتصل
to speak|يتكلم
to say|يقول
to tell|يخبر
to ask|يسأل
to answer|يجيب
to understand|يفهم
to know|يعرف
to see|يرى
to look|ينظر
to hear|يسمع
to listen|يستمع
to read|يقرأ
to write|يكتب
to sign|يوقع
to show|يُري
to find|يجد
to lose|يفقد
to search|يبحث
to need|يحتاج
to want|يريد
to like|يحب
to feel|يشعر
to hurt|يؤلم
to breathe|يتنفس
to cough|يسعل
to vomit|يتقيأ
to bleed|ينزف
to faint|يغمى عليه
to fall|يسقط
to break|يكسر
to burn|يحترق
to swallow|يبلع
to chew|يمضغ
to lie down|يستلقي
to turn|يستدير
to move|يتحرك
to raise|يرفع
to lower|يخفض
to push|يدفع
to pull|يسحب
to press|يضغط
to hold|يمسك
to leave|يغادر
to enter|يدخل
to exit|يخرج
to return|يعود
to arrive|يصل
to stay|يبقى
to live|يعيش
to die|يموت
to work|يعمل
to pay|يدفع
to buy|يشتري
to sell|يبيع
to use|يستخدم
to check|يفحص
to examine|يفحص
to treat|يعالج
to inject|يحقن
to measure|يقيس
to test|يختبر
to wash|يغسل
to clean|ينظف
to cover|يغطي
to remove|يزيل
to cut|يقطع
to tie|يربط
to press firmly|يضغط بقوة
to evacuate|يخلي
to rescue|ينقذ
to protect|يحمي
to arrest|يعتقل
to search a bag|يفتش حقيبة
to inspect|يفتش
to report|يبلغ
to steal|يسرق
to attack|يهاجم
to escape|يهرب
to hide|يختبئ
to shout|يصرخ
to cry|يبكي
to repeat|يكرر
to translate|يترجم
to remember|يتذكر
to forget|ينسى
to try|يحاول
to start|يبدأ
to finish|ينهي
to allow|يسمح
to forbid|يمنع
to agree|يوافق
to refuse|يرفض
to wear|يرتدي
to drive|يقود
to park|يركن
""")

_add("food_daily", "general", """
water|ماء
food|طعام
bread|خبز
rice|أرز
meat|لحم
chicken|دجاج
fish|سمك
egg|بيض
milk|حليب
cheese|جبن
fruit|فاكهة
vegetables|خضروات
apple|تفاحة
banana|موزة
dates|تمر
tea|شاي
coffee|قهوة
juice|عصير
sugar|سكر
salt|ملح
oil|زيت
soup|حساء
breakfast|فطور
lunch|غداء
dinner|عشاء
meal|وجبة
nuts|مكسرات
peanuts|فول سوداني
wheat|قمح
gluten|غلوتين
seafood|مأكولات بحرية
honey|عسل
""")

_add("objects", "general", """
phone|هاتف
mobile phone|هاتف محمول
charger|شاحن
key|مفتاح
keys|مفاتيح
wallet|محفظة
money|مال
cash|نقود
credit card|بطاقة ائتمان
watch|ساعة يد
glasses|نظارة
pen|قلم
paper|ورقة
form|استمارة
book|كتاب
computer|حاسوب
light|ضوء
lamp|مصباح
chair|كرسي
table|طاولة
clothes|ملابس
shirt|قميص
jacket|سترة
shoes|حذاء
hat|قبعة
towel|منشفة
soap|صابون
cup of water|كوب ماء
bottle of water|زجاجة ماء
rope|حبل
ladder|سلم
tool|أداة
battery|بطارية
cable|كابل
map|خريطة
sign|لافتة
number|رقم
name|اسم
address|عنوان
age|عمر
nationality|جنسية
language|لغة
Arabic|العربية
English|الإنجليزية
""")

_add("body_functions", "medical", """
urine|بول
stool|براز
sweat|عرق
tears|دموع
saliva|لعاب
mucus|مخاط
pus|صديد
breath|نفس
heartbeat|نبضة القلب
pregnancy test|اختبار الحمل
menstruation|الدورة الشهرية
blood sample|عينة دم
urine sample|عينة بول
""")

_add("phrases_common", "general", """
I don't understand|لا أفهم
I understand|أفهم
please repeat|من فضلك كرر
speak slowly|تكلم ببطء
I need help|أحتاج إلى مساعدة
help me|ساعدني
call a doctor|اتصل بطبيب
I am lost|أنا تائه
I don't know|لا أعرف
wait here|انتظر هنا
come with me|تعال معي
follow me|اتبعني
sit down|اجلس
stand up|قف
lie down|استلق
open your mouth|افتح فمك
close your eyes|أغمض عينيك
take a deep breath|خذ نفسا عميقا
breathe slowly|تنفس ببطء
hold your breath|احبس نفسك
don't worry|لا تقلق
everything is fine|كل شيء على ما يرام
it's an emergency|إنها حالة طارئة
be careful|انتبه
watch out|احذر
hurry up|أسرع
stop|توقف
go back|ارجع
move away|ابتعد
step back|تراجع إلى الخلف
hands up|ارفع يديك
show me|أرني
point to it|أشر إليه
where does it hurt|أين يؤلمك
how do you feel|كيف تشعر
what happened|ماذا حدث
what is your name|ما اسمك
how old are you|كم عمرك
where are you from|من أين أنت
do you speak English|هل تتكلم الإنجليزية
do you speak Arabic|هل تتكلم العربية
I speak a little Arabic|أتكلم العربية قليلا
""")

_add("imperatives", "general", """
open|افتح
close|أغلق
come|تعال
go|اذهب
sit|اجلس
stand|قف
wait|انتظر
look|انظر
listen|استمع
speak|تكلم
write|اكتب
read|اقرأ
sign|وقّع
give|أعطِ
take|خذ
bring|أحضر
put|ضع
hold|امسك
press|اضغط
push|ادفع
pull|اسحب
lift|ارفع
lower|اخفض
turn|استدر
turn left|انعطف يسارا
turn right|انعطف يمينا
run|اركض
walk|امشِ
breathe|تنفس
swallow|ابلع
cough|اسعل
relax|استرخ
drink|اشرب
eat|كل
rest|استرح
sleep|نم
call|اتصل
leave|غادر
enter|ادخل
show|أرِ
remove|أزل
wear|ارتدِ
wash|اغسل
clean|نظف
cover|غطِّ
repeat|كرر
answer|أجب
calm down|اهدأ
let go|اترك
keep going|استمر
""")

_add("ordinals", "numbers_time", """
first|الأول
second|الثاني
third|الثالث
fourth|الرابع
fifth|الخامس
sixth|السادس
seventh|السابع
eighth|الثامن
ninth|التاسع
tenth|العاشر
eleventh|الحادي عشر
twelfth|الثاني عشر
twentieth|العشرون
last|الأخير
next|التالي
previous|السابق
""")

_add("weather_nature", "general", """
weather|طقس
sun|شمس
moon|قمر
star|نجم
sky|سماء
cloud|سحابة
rain|مطر
snow|ثلج
wind|رياح
dust|غبار
fog|ضباب
heat|حرارة
humidity|رطوبة
lightning|برق
thunder|رعد
air|هواء
earth|أرض
sand|رمل
stone|حجر
tree|شجرة
flower|زهرة
grass|عشب
plant|نبات
well|بئر
lake|بحيرة
valley|واد
island|جزيرة
forest|غابة
wave|موجة
""")

_add("animals", "general", """
animal|حيوان
dog|كلب
cat|قطة
horse|حصان
camel|جمل
cow|بقرة
sheep|خروف
goat|ماعز
bird|طائر
snake|ثعبان
scorpion|عقرب
spider|عنكبوت
bee|نحلة
mosquito|بعوضة
fly|ذبابة
rat|جرذ
mouse|فأر
lion|أسد
wolf|ذئب
""")

_add("clothing", "general", """
dress|فستان
trousers|بنطال
skirt|تنورة
coat|معطف
sweater|كنزة
socks|جوارب
sandals|صندل
boots|حذاء طويل
scarf|وشاح
headscarf|حجاب
abaya|عباءة
thobe|ثوب
belt|حزام
gloves|قفازات
ring|خاتم
necklace|قلادة
pocket|جيب
button|زر
""")

_add("home_items", "general", """
furniture|أثاث
sofa|أريكة
pillow|وسادة
mattress|مرتبة
carpet|سجادة
curtain|ستارة
mirror|مرآة
fridge|ثلاجة
oven|فرن
stove|موقد
sink|حوض
shower|دش
tap|صنبور
bucket|دلو
plate|صحن
spoon|ملعقة
fork|شوكة
glass|كأس
bowl|وعاء
pot|قدر
trash|قمامة
trash can|سلة المهملات
air conditioner|مكيف
fan|مروحة
heater|مدفأة
light switch|مفتاح الإضاءة
socket|مقبس كهربائي
""")

_add("work_education", "general", """
work|عمل
job|وظيفة
salary|راتب
company|شركة
meeting|اجتماع
contract|عقد
project|مشروع
lesson|درس
exam|امتحان
homework|واجب منزلي
class|صف
course|دورة
certificate|شهادة
degree|درجة علمية
research|بحث
question|سؤال
answer|إجابة
problem|مشكلة
solution|حل
idea|فكرة
information|معلومات
news|أخبار
message|رسالة
letter|رسالة بريدية
email|بريد إلكتروني
""")

_add("technology", "general", """
internet|الإنترنت
website|موقع إلكتروني
application|تطبيق
password|كلمة المرور
username|اسم المستخدم
screen|شاشة
keyboard|لوحة المفاتيح
printer|طابعة
microphone|ميكروفون
speaker|مكبر صوت
headphones|سماعات
signal|إشارة
network|شبكة
data|بيانات
file|ملف
video|فيديو
photo|صورة
voice|صوت
sound|صوت
recording|تسجيل
translation|ترجمة
""")

_add("government_services", "general", """
government|حكومة
police|الشرطة
army|الجيش
law|قانون
rule|قاعدة
fine|غرامة
tax|ضريبة
appointment booking|حجز موعد
application form|طلب
fee|رسوم
receipt|إيصال
stamp|ختم
signature|توقيع
copy|نسخة
original|أصل
queue|طابور
window|شباك
counter|منضدة
officer on duty|الضابط المناوب
insurance|تأمين
health insurance|تأمين صحي
insurance card|بطاقة التأمين
medical report|تقرير طبي
sick leave|إجازة مرضية
birth certificate|شهادة ميلاد
death certificate|شهادة وفاة
""")

_add("emotions_states", "general", """
pain relief|تخفيف الألم
fear|خوف
anger|غضب
happiness|سعادة
sadness|حزن
stress|توتر
shame|خجل
hope|أمل
trust|ثقة
love|حب
patience|صبر
comfort|راحة
rest|راحة
sleepy|نعسان
confused|مرتبك
nervous|متوتر
scared|مذعور
calm down please|اهدأ من فضلك
""")

_add("medical_extra", "medical", """
patient|مريض
visitor|زائر
bed number|رقم السرير
file number|رقم الملف
medical record|سجل طبي
health card|بطاقة صحية
blood donor|متبرع بالدم
organ donor|متبرع بالأعضاء
specialist|أخصائي
consultant|استشاري
resident doctor|طبيب مقيم
on-call doctor|الطبيب المناوب
night shift|الوردية الليلية
day shift|الوردية النهارية
infection control|مكافحة العدوى
hand sanitizer|معقم اليدين
sterile|معقم
disposable|للاستعمال مرة واحدة
expired|منتهي الصلاحية
fasting|صيام
diet|حمية
sugar-free|خال من السكر
salt-free|خال من الملح
wheelchair access|ممر للكراسي المتحركة
""")
