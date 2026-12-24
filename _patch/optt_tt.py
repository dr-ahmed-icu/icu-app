# -*- coding: utf-8 -*-
"""Tetanus page ("tt"). Sections first, steps appended below."""

TT = {
    "id": "tt",
    "ar": "التيانوس (الكزاز)",
    "en": "Tetanus",
    "when": {
        "ar": "مريض مش قادر يفتح بقّه، أو وشه متشنّج، أو رقبته وبطنه متيبسين، بعد جرح أو من غير جرح "
              "معروف. الوعي بيبقى سليم، وده اللي بيفرّقه عن العدوى اللي في المخ.",
        "en": "A patient who cannot open his mouth, or has a fixed facial spasm, or a stiff neck and "
              "abdomen, after a wound or with no remembered wound at all. Consciousness stays intact, "
              "and that is what separates it from a brain infection.",
    },
    "sections": [
        {
            "h": {"ar": "السبب، إيه اللي بيحصل", "en": "The cause, what is happening"},
            "rows": [
                {"k": {"ar": "البكتيريا", "en": "The bacterium"},
                 "ar": "كلوستريديوم تيتاني، بكتيريا لا هوائية بتعمل أبواغها في التراب. البوغ بيدخل جرح "
                       "مستور أو نخر، يلاقي مكان من غير أكسجين، فيطلع سم. المرض مش بينتقل من واحد للتاني.",
                 "en": "Clostridium tetani, an anaerobe whose spores live in soil. The spore enters a "
                       "puncture or necrotic wound, finds an oxygen-free space, and produces toxin. The "
                       "disease is not transmitted from person to person.",
                 "s": ["who10t", "lan25t"]},
                {"k": {"ar": "السم", "en": "The toxin"},
                 "ar": "السم بيمشي على أعصاب الحركة راجعًا للمخ والنخاع، وهناك بيمنع إفراز GABA "
                       "والجليسين من الخلايا المثبّطة. النتيجة: مفيش كابح، فالعضلة بتفضل مشدودة وبتتشنج "
                       "مع أي لمسة أو صوت أو نور.",
                 "en": "The toxin travels retrogradely along motor nerves to the cord and brainstem, where "
                       "it blocks GABA and glycine release from inhibitory interneurons. The result is no "
                       "brake: muscle stays rigid and spasms at any touch, noise or light.",
                 "s": ["lan25t"]},
                {"k": {"ar": "الحضانة", "en": "Incubation"},
                 "ar": "3–21 يوم، والمتوسط 7. الحضانة القصيرة (أقل من 7 أيام) والوصول المتأخر للمستشفى "
                       "بيبقوا أسوأ إنذار. والجرح ممكن يكون بسيط لدرجة إن المريض نسيه.",
                 "en": "3-21 days, median 7. A short incubation (under 7 days) and a late presentation both "
                       "carry a worse outlook. The wound can be trivial enough that the patient has forgotten it.",
                 "s": ["who10t", "lan25t"]},
            ],
        },
        {
            "h": {"ar": "الأعراض والعلامات", "en": "Symptoms and signs"},
            "rows": [
                {"k": {"ar": "أول حاجة", "en": "What presents first"},
                 "ar": "تشنج المضغ (مش قادر يفتح بقّه) في 93–98% عند الدخول، وصعوبة بلع في 83%، ووجع "
                       "في الضهر والبطن من تشنج الجذع. تغيّر الصوت ممكن يسبق ده كله.",
                 "en": "Trismus (cannot open the mouth) in 93-98% at admission, dysphagia in 83%, and "
                       "back and abdominal pain from truncal spasm. Voice change can come before all of it.",
                 "s": ["lan25t"]},
                {"k": {"ar": "الفحص", "en": "On examination"},
                 "ar": "تيبس في العضلات الاتنين في نفس الوقت (agonist وantagonist)، زيادة ردود الفعل، "
                       "وقوة عضل أقل. البطن المتيبس ممكن يتشخّص غلط كبطن حاد ويتعمل له فتح بطن. الوعي "
                       "سليم؛ لو الوعي مطفي فكّر في تشخيص تاني.",
                 "en": "Rigidity in agonist and antagonist together, hyperreflexia, and reduced power. A "
                       "rigid abdomen can be misdiagnosed as an acute abdomen and opened. Consciousness is "
                       "intact; a depressed conscious level points to another diagnosis.",
                 "s": ["lan25t"]},
                {"k": {"ar": "علامات متأخرة", "en": "Late signs"},
                 "ar": "الابتسامة المتشنّجة (risus sardonicus) شائعة عند الدخول، والتقوّس للخلف "
                       "(opisthotonus) بقى نادر لأن المرضى بيوصلوا بدري. ضيق النفس في 5–10% بس، ولو موجود "
                       "فهو إنذار إن المجرى الهوائي هيقفل.",
                 "en": "Risus sardonicus is common at admission; opisthotonus has become rare because "
                       "patients present earlier. Dyspnoea is present in only 5-10%, and when it is there "
                       "it warns that the airway is about to obstruct.",
                 "s": ["lan25t"]},
                {"k": {"ar": "أنواعه", "en": "The forms"},
                 "ar": "معمّم (الأشيع)، موضعي في طرف واحد، رأسي (شلل أعصاب مخية مع تشنج المضغ)، ووليدي "
                       "في أول 28 يوم. الرأسي بيتشخّص غلط كجلطة، والموضعي ممكن يتعمّم.",
                 "en": "Generalised (commonest), localised to one limb, cephalic (cranial nerve palsies "
                       "with trismus), and neonatal in the first 28 days. Cephalic tetanus is misdiagnosed "
                       "as a stroke, and localised disease can generalise.",
                 "s": ["lan25t"]},
            ],
        },
        {
            "h": {"ar": "اللي ممكن يحصل للمريض", "en": "What can happen to him"},
            "rows": [
                {"k": {"ar": "المجرى الهوائي", "en": "The airway"},
                 "ar": "تشنج الحنجرة بيسدّ المجرى الهوائي فجأة، وده كان ولا زال أهم سبب للوفاة قبل "
                       "التنفس الصناعي. حوالي 50% من حالات التيانوس المعمّم محتاجة تنفس صناعي.",
                 "en": "Laryngeal spasm obstructs the airway abruptly, and that was, and remains, the "
                       "leading cause of death where ventilation is unavailable. Around 50% of adults with "
                       "generalised tetanus need mechanical ventilation.",
                 "s": ["lan25t", "who10t"]},
                {"k": {"ar": "الجهاز اللاإرادي", "en": "The autonomic system"},
                 "ar": "عدم استقرار في 10–30%: نوبات سرعة قلب وضغط عالي بتتبادل مع بطء وضغط واطي، وعرق "
                       "غزير، واحتباس بول مؤلم. ده أخطر مضاعفة وأصعب حاجة في السيطرة، والموت ممكن يكون "
                       "باضطراب نظم.",
                 "en": "Instability in 10-30%: bouts of tachycardia and hypertension alternating with "
                       "bradycardia and profound hypotension, drenching sweat, painful urinary retention. "
                       "It is the most feared complication, the hardest to control, and death can come "
                       "from an arrhythmia.",
                 "s": ["lan25t"]},
                {"k": {"ar": "مضاعفات ثانية", "en": "Other complications"},
                 "ar": "تكسر عضل وقصور كلوي، التهاب رئة وعدوى مكتسبة في المستشفى، جلطات، انسداد أمعاء، "
                       "وكسور من شدة التشنج (نادرة)، ونقص تغذية عند مريض محتاج سعرات عالية.",
                 "en": "Rhabdomyolysis and acute kidney injury, pneumonia and hospital-acquired infection, "
                       "venous thromboembolism, ileus, fractures from spasm (rare), and undernutrition in "
                       "a patient with high demands.",
                 "s": ["lan25t"]},
                {"k": {"ar": "الإنذار", "en": "Outlook"},
                 "ar": "الوفاة 5–50% في البالغين حسب مكان العلاج، و10–80% في تقرير WHO للطوارئ. بمستشفى "
                       "فيه عناية مركزة كويسة، معظم المرضى بيتعافوا بوظيفة كاملة.",
                 "en": "Case fatality is 5-50% in adults depending on the setting, and 10-80% in WHO's "
                       "emergency note. With good intensive care, most patients recover with full function.",
                 "s": ["lan25t", "who10t"]},
            ],
        },
        {
            "h": {"ar": "التشخيص", "en": "Diagnosis"},
            "rows": [
                {"k": {"ar": "سريري", "en": "Clinical"},
                 "ar": "مفيش تحليل بيأكد التيانوس. التشخيص من الشكل. WHO بتشترط واحد على الأقل من: تشنج "
                       "المضغ، أو الابتسامة المتشنّجة، أو انقباضات عضلية مؤلمة — ومش لازم تاريخ جرح.",
                 "en": "No test confirms tetanus. The diagnosis is the clinical picture. WHO requires at "
                       "least one of: trismus, risus sardonicus, or painful muscular contractions, and a "
                       "wound history is not required.",
                 "s": ["who10t"]},
                {"k": {"ar": "المزرعة والـPCR", "en": "Culture and PCR"},
                 "ar": "أحسن عينة هي نسيج من التنضير، بتتبعت في وسط لا هوائي. النتيجة السالبة مش بتنفي "
                       "المرض، والموجبة بتدعم. خد عينة الدم قبل الجلوبيولين لو هتشتغل بالتحليل.",
                 "en": "The best sample is tissue from debridement, sent in anaerobic medium. A negative "
                       "result does not exclude the disease; a positive one supports it. Take the serum "
                       "sample before immunoglobulin if you are testing at all.",
                 "s": ["ukhsa23", "lan25t"]},
                {"k": {"ar": "التشخيص التفريقي", "en": "Differential"},
                 "ar": "متلازمة مضادات الذهان الخبيثة، وتصلب العضلات، ونقص الكالسيوم، والتهاب سحايا، "
                       "وتصلب رقبة من سبب آخر. التيانوس محافظ على الوعي، وده الفرق العملي.",
                 "en": "Neuroleptic malignant syndrome, stiff-person syndrome, hypocalcaemia, meningitis, "
                       "and neck stiffness from another cause. Tetanus preserves consciousness, and that "
                       "is the practical difference.",
                 "s": ["lan25t"]},
            ],
        },
    ],
    "steps": [
        {"ar": "ابدأ بالبيئة والتمريض، مش بالدوا: غرفة هادية، نور واطي، ولفة أقل ما يمكن.",
         "en": "Start with the room and the nursing, not the drugs: a quiet room, low light, and as little handling as possible.",
         "dose": {"ar": "أي لمسة أو صوت أو نور بيجيب تشنج. حدد وقت للفحص والتمريض مع بعض بدل ما تدخل كل شوية. حط أنبوبة أنف معدة للتغذية والدوا، ووقاية من الجلطات بدوا (بلاش الضواغط الهوائية المتقطعة لأنها بتجيب تشنج)، ووقاية من قرحة المعدة للمتنبّب.",
                  "en": "Any touch, noise or light triggers spasm. Group the examination and the nursing into fewer visits instead of walking in every hour. Pass a nasogastric tube for feeding and drugs, give pharmacological VTE prophylaxis (avoid intermittent pneumatic compression, it triggers spasm), and stress-ulcer prophylaxis for the ventilated patient."},
         "s": ["lan25t"]},
        {"ar": "الجرح: نضّف ونضّر، وابعت النسيج للمزرعة والـPCR.",
         "en": "The wound: clean and debride, and send the tissue for culture and PCR.",
         "dose": {"ar": "التنضير بيشيل النخر اللي البكتيريا عايشة فيه، وفي نفس الوقت بيديك العينة الأحسن للتشخيص. نتيجته السالبة مش بتنفي التيانوس.",
                  "en": "Debridement removes the necrotic tissue the bacterium lives in, and at the same time gives you the best diagnostic sample. A negative result does not exclude tetanus."},
         "s": ["ukhsa23", "lan25t"]},
        {"ar": "الجلوبيولين والتطعيم: الاتنين، وفي مكانين مختلفين.",
         "en": "Immunoglobulin and vaccine: both, at two different sites.",
         "dose": {"ar": "جلوبيولين التيانوس البشري 500 وحدة عضل جرعة واحدة (WHO). لو مش متاح: IVIG بجرعة تعادل 5000 وحدة لو الوزن أقل من 50 كجم، و10000 وحدة لو أكتر. وكمان تطعيم التيانوس 0.5 مل عضل في مكان تاني، وبعدها جرعة تانية بعد 1–2 شهر وتالتة بعد 6–12 شهر — المرض نفسه مش بيعمل مناعة.",
                  "en": "Human tetanus immunoglobulin 500 units IM as a single dose (WHO). If it is not available: IVIG at a dose equal to 5,000 units if under 50 kg and 10,000 units if over. And tetanus vaccine 0.5 mL IM at a separate site, with a second dose after 1-2 months and a third after 6-12 months; the disease itself does not confer immunity."},
         "s": ["who10t", "ukhsa23", "lan25t"]},
        {"ar": "ميترونيدازول لمدة محددة، مش لحد ما تزهق.",
         "en": "Metronidazole for a set course, not until you get bored.",
         "dose": {"ar": "ميترونيدازول 500 مجم وريد كل 6 ساعات (WHO)، لمدة 7–10 أيام. بديل: بنسلين G 100,000–200,000 وحدة/كجم/يوم وريد مقسمة. الأدلة بتميل شوية للميترونيدازول، والبنسلين بديل شغال.",
                  "en": "Metronidazole 500 mg IV every 6 hours (WHO), for 7-10 days. Alternative: penicillin G 100,000-200,000 IU/kg/day IV in divided doses. The evidence leans slightly towards metronidazole, and penicillin is a working alternative."},
         "s": ["who10t", "lan25t"]},
        {"ar": "سيطرة التشنج ببنزوديازيبين، والجرعة بتكبر لحد ما التشنج يقف من غير ما التنفس يقف.",
         "en": "Spasm control with a benzodiazepine, escalated until the spasms stop without stopping his breathing.",
         "dose": {"ar": "ديازيبام 5 مجم وريد وكرّر بزيادة لحد السيطرة (WHO)، وممكن توصل 600 مجم/يوم في حالات شديدة؛ أو لورازيبام 2 مجم وريد جرعات؛ أو ميدازولام تسريب. جرعات عالية أكتر من 1 مجم/كجم/يوم من الديازيبام شائعة، ومستقلباته بتتجمع في القصور الكلوي فتزيد تثبيط التنفس. لو البنزوديازيبين لوحده مش كافي: مرخي عضل — وده آمن بس في مريض متنبّب ومخدّر.",
                  "en": "Diazepam 5 mg IV, repeated and escalated to control (WHO), up to 600 mg/day in severe cases; or lorazepam 2 mg IV increments; or a midazolam infusion. Doses above 1 mg/kg/day of diazepam are common, and its metabolites accumulate in renal impairment and deepen respiratory depression. If the benzodiazepine alone is not enough: a neuromuscular blocker, which is safe only in a ventilated, sedated patient."},
         "s": ["who10t", "lan25t"]},
        {"ar": "ماغنيسيوم للتشنج والجهاز اللاإرادي، بمستهدف رقمي.",
         "en": "Magnesium for the spasms and the autonomic storm, with a numerical target.",
         "dose": {"ar": "تحميل 5 جم (أو 75 مجم/كجم) وريد، وبعدها 2–3 جم/ساعة لحد السيطرة (WHO). المستهدف 2–4 ممول/لتر، ولحد أسبوع. راقب رد الفعل الرضفي: غيابه معناه إنك في آخر المدى العلاجي فتنزّل الجرعة، ولو مفيش معمل استخدم الركبة بدل التحليل.",
                  "en": "Loading dose 5 g (or 75 mg/kg) IV, then 2-3 g/hour until control (WHO). Target 2-4 mmol/L, for up to a week. Watch the patellar reflex: its loss means you are at the top of the therapeutic range, so reduce the dose, and use the knee jerk instead of a level where there is no laboratory."},
         "s": ["who10t", "lan25t"]},
        {"ar": "المجرى الهوائي: قرار مبكر، مش استنى الاختناق.",
         "en": "The airway: decide early, do not wait for the obstruction.",
         "trig": {"ar": "تشنج الحنجرة أو تشنج بيأثر على التنفس", "en": "laryngeal spasm or spasms that are compromising breathing"},
         "dose": {"ar": "تنفس صناعي لكل مريض شديد (Ablett III/IV)، وحوالي 50% من المعمّم بيحتاجوه. لو فيه اختيار، tracheostomy مبكر أفضل من أنبوبة حنجرية طويلة، لأن الأنبوبة نفسها بتحفّز التشنج وبتعمل ضيق تحت المزمار. متوسط مدة التنفس الصناعي حوالي 16 يوم.",
                  "en": "Mechanical ventilation for every severe case (Ablett III/IV), and about 50% of generalised cases need it. Where you have the choice, early tracheostomy beats a long endotracheal tube, because the tube itself provokes spasm and causes subglottic stenosis. Median duration of ventilation is around 16 days."},
         "s": ["lan25t", "who10t"]},
        {"ar": "الجهاز اللاإرادي: ماغنيسيوم ومورفين، وبتابع بلوكر واحد بس.",
         "en": "The autonomic storm: magnesium and an opioid, and only one beta-blocker.",
         "dose": {"ar": "ماغنيسيوم بنفس النظام، ومورفين أو فنتانيل للوجع والسيطرة على الجهاز اللاإرادي. من البيتا بلوكرز، إسمولول هو الوحيد الموصى به؛ بروبرانولول ممنوع لأنه بيعمل هبوط ضغط وموت مفاجئ.",
                  "en": "Magnesium on the same regimen, plus morphine or fentanyl for pain and autonomic control. Among beta-blockers, esmolol is the only one recommended; propranolol is out because it causes hypotension and sudden death."},
         "s": ["who10t", "lan25t"]},
        {"ar": "غذّيه من الأول: التيانوس بيحرق سعرات أعلى من أي مريض تاني في العناية.",
         "en": "Feed him from the start: tetanus burns more calories than any other patient in your unit.",
         "dose": {"ar": "تغذية عن طريق أنبوبة الأنف والمعدة أو الوريد بسعرات كافية، من غير ما تستنى ما يفتح بقّه. الحالة التكسيرية ونقص التغذية بيطوّلوا الإقامة.",
                  "en": "Nasogastric or intravenous nutrition with adequate calories, without waiting for him to open his mouth. The catabolic state and undernutrition prolong the stay."},
         "s": ["who10t", "lan25t"]},
        {"ar": "متابعة يومية بأرقام، ومش بس نظرة.",
         "en": "Daily follow-up with numbers, not just a look.",
         "dose": {"ar": "ماغنيسيوم بالدم (لو متاح)، وظائف كلى، CK، صورة دم وCRP، وغازات. دوّر على عدوى مكتسبة، جلطة، وتكسر عضل. الحرارة في التيانوس ممكن تكون من المرض نفسه أو من عدوى، ومش كل حرارة عدوى.",
                  "en": "Serum magnesium where available, renal function, CK, full blood count and CRP, and blood gases. Look for hospital-acquired infection, thrombosis and rhabdomyolysis. Fever in tetanus can come from the disease itself or from infection, and not every fever is infection."},
         "s": ["lan25t"]},
        {"ar": "الفطام والشفاء: العملية بتاخد أسابيع، والقرار مش بالساعة.",
         "en": "Weaning and recovery: this takes weeks, and the decision is not hourly.",
         "dose": {"ar": "التشنج بيوصل قمته في الأسبوع التاني، ولو عدّيت أسبوع لاثنين بدعم كويس فالفرص بتبقى أحسن بكتير. فطّم البنزوديازيبين بالتدريج مع نزول التشنج، ولو رجع ارجع للجرعة اللي كانت شغالة. الشفاء الكامل ممكن.",
                  "en": "Spasms peak in the second week, and getting through one to two weeks with good support greatly improves the chance of recovery. Taper the benzodiazepine as the spasms settle, and if they return, go back to the dose that worked. Full recovery is possible."},
         "s": ["who10t", "lan25t"]},
    ],
    "open": [
        {"ar": "الماغنيسيوم: تجربة عشوائية 2006 على 195 بالغ في فيتنام لقت قلب أهدى واحتياج أقل لميدازولام وبيبيكيورونيوم، بس مفيش فرق في التنفس الصناعي ولا مدة الإقامة ولا الوفاة. لسه مستخدم على نطاق واسع، ومراجعة منهجية حديثة لقت تحسن في السيطرة على الجهاز اللاإرادي.",
         "en": "Magnesium: a 2006 randomised trial in 195 Vietnamese adults found a slower heart rate and less need for midazolam and pipecuronium, but no difference in ventilation, length of stay or death. It is still widely used, and a recent systematic review found better autonomic control."},
        {"ar": "جرعة مضاد السم مش موحدة: WHO بتقول 500 وحدة عضل، والمملكة المتحدة بتحسب IVIG بالوزن (5000 أو 10000 وحدة مكافئة)، وفي أماكن الموارد المحدودة بيستخدموا المصل الحصاني. التلاتة مكتوبين، واللي متاح عندك هو اللي هتشتغل بيه.",
         "en": "The antitoxin dose is not uniform: WHO states 500 units IM, the UK calculates IVIG by weight (5,000 or 10,000 units equivalent), and resource-limited settings use equine serum. All three are written down, and you work with what you have."},
        {"ar": "البنزوديازيبين: ديازيبام وميدازولام مستخدمين على نطاق واسع، ومتعملتلهم مقارنة مباشرة ولا مرة. الديازيبام أرخص وبيدخل بأنبوبات، بس مستقلباته بتفضل أيام وبتزيد تثبيط التنفس في القصور الكلوي.",
         "en": "Benzodiazepines: diazepam and midazolam are both widely used and have never been compared head-to-head. Diazepam is cheaper and comes in ampoules, but its metabolites persist for days and deepen respiratory depression in renal impairment."},
        {"ar": "ميترونيدازول ولا بنسلين: أول تجربة (1985) لقت وفيات أقل بالميترونيدازول، وتلات دراسات بعدها ملقتش فرق في الوفاة ولا مدة الإقامة. الأدلة بتميل شوية للميترونيدازول، والبنسلين بديل معقول.",
         "en": "Metronidazole versus penicillin: the first trial (1985) found lower mortality with metronidazole, and three later studies found no difference in death or length of stay. The evidence leans slightly to metronidazole, and penicillin is a reasonable alternative."},
    ],
    "srcs": ["who10t", "lan25t", "ukhsa23"],
}
