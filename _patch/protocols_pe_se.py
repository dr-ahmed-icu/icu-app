# -*- coding: utf-8 -*-
"""Content for the two ICU topic pages added to the emergency-protocol screen.

- "pe"  pre-eclampsia and eclampsia  (new page)
- "se"  status epilepticus           (existing page, extended in place, not duplicated)

Every dose and number carries a source key from PR_DATA.src, and every source entry carries its
date and link. Anything the sources leave open is written as open instead of being filled in.
"""

# ---------------------------------------------------------------- sources
SRC = {
    "acog22": {
        "short": "ACOG PB 222 (2020)",
        "full": "Gestational Hypertension and Preeclampsia. ACOG Practice Bulletin No. 222. "
                "Obstet Gynecol 2020;135(6):e237-e260 (interim update; reaffirmed 2026).",
        "date": "06/2020",
        "url": "https://www.acog.org/clinical/clinical-guidance/practice-bulletin/articles/2020/06/gestational-hypertension-and-preeclampsia",
    },
    "acog23htn": {
        "short": "ACOG 2023 acute hypertension algorithm",
        "full": "ACOG. Acute Hypertension in Pregnancy & Postpartum Algorithm, 2023 "
                "(adapted from the California Maternal Quality Care Collaborative toolkit, 2021).",
        "date": "2023",
        "url": "https://dam.acog.org/download/assets/hypertension_algorithm.pdf/11fc319664cd11f1907f969563514075",
    },
    "acog23ecl": {
        "short": "ACOG 2023 eclampsia algorithm",
        "full": "ACOG. Eclampsia Algorithm, 2023 (Obstetric Emergencies).",
        "date": "2023",
        "url": "https://dam.acog.org/download/assets/eclampsia_algorithm.pdf/0996e7b264cd11f1b87d969563514075",
    },
    "nice133": {
        "short": "NICE NG133 (2019, updated 2023)",
        "full": "Hypertension in pregnancy: diagnosis and management. NICE guideline NG133. "
                "Published 25 June 2019, updated 17 April 2023.",
        "date": "17/04/2023",
        "url": "https://www.nice.org.uk/guidance/ng133/chapter/Recommendations",
    },
    "who11": {
        "short": "WHO 2011",
        "full": "WHO recommendations for prevention and treatment of pre-eclampsia and eclampsia. "
                "World Health Organization, 2011.",
        "date": "2011",
        "url": "https://www.who.int/publications/i/item/9789241548335",
    },
    "mg_lbl": {
        "short": "FDA label, magnesium sulfate in 5% dextrose",
        "full": "Magnesium Sulfate in 5% Dextrose Injection, US prescribing information, "
                "set id 03ebeabb-8386-4af4-3086-bdf3c3fc4a5a, effective 24/08/2026 "
                "(the label the app already carries for this drug).",
        "date": "24/08/2026",
        "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=03ebeabb-8386-4af4-3086-bdf3c3fc4a5a",
    },
}

UI_INTRO = {
    "ar": "ثمانية بروتوكولات، كل واحد شاشة واحدة: الخطوات بالترتيب، والرقم اللي بيحرّك كل خطوة، "
          "ومصدر كل جرعة وسنته. وأي حاجة الدليل سايبها مفتوحة مكتوب إنها مفتوحة، ومش باحطّ فيها رقم من عندي.",
    "en": "Eight protocols, one screen each: the steps in order, the number that moves each step, "
          "and the source and year on every dose. Anything the guideline leaves open is marked "
          "open, not filled in by me.",
}

# ---------------------------------------------------------------- pre-eclampsia / eclampsia
PE = {
    "id": "pe",
    "ar": "ما قبل تسمم الحمل وتسمم الحمل",
    "en": "Pre-eclampsia and eclampsia",
    "when": {
        "ar": "حامل بعد 20 أسبوع (أو ولدت خلال 6 أسابيع)، وضغطها 140/90 أو أكتر، مع بروتين في البول "
              "أو علامة على تأثر عضو. أول تشنج بيحوّلها لتسمم الحمل.",
        "en": "Pregnant beyond 20 weeks, or delivered within the last 6 weeks, with a blood pressure "
              "of 140/90 or more, plus proteinuria or a sign of organ involvement. The first seizure "
              "makes it eclampsia.",
    },
    "sections": [
        {
            "h": {"ar": "السبب، ليه بتحصل", "en": "The cause, why it happens"},
            "rows": [
                {"k": {"ar": "الأساس", "en": "The mechanism"},
                 "ar": "المشيمة هي المصدر. الأوعية اللي بتغذّيها مش بتتصلح كويس، فالمشيمة بتطلع مواد "
                       "مضادة لتكوين الأوعية، وبطانة الأوعية في الجسم كله بتتأذى: ضيق في الأوعية، تسريب "
                       "سائل للأنسجة، وتنشيط للصفائح. النتيجة: ضغط عالي، بروتين في البول، وترسيب في "
                       "الكلى والكبد والمخ.",
                 "en": "The placenta is the source. Its vessels do not remodel properly, so it releases "
                       "anti-angiogenic factors and the endothelium is injured throughout the body: "
                       "vasoconstriction, leaky capillaries, platelet activation. The result is high "
                       "blood pressure, protein in the urine, and deposition in kidney, liver and brain.",
                 "s": ["acog22"]},
                {"k": {"ar": "مين في الخطر", "en": "Who is at risk"},
                 "ar": "أول حمل، حمل توأم، تسمم حمل في حمل سابق، ضغط مزمن، سكر حمل أو سكر قبل الحمل، "
                       "مرض كلوي، ذئبة أو متلازمة أضداد الشحوم، سمنة قبل الحمل (BMI فوق 30)، سن 35 أو "
                       "أكتر، تلقيح صناعي، وانقطاع نفس أثناء النوم.",
                 "en": "First pregnancy, multiple gestation, pre-eclampsia in a previous pregnancy, "
                       "chronic hypertension, gestational or pre-gestational diabetes, kidney disease, "
                       "lupus or antiphospholipid syndrome, pre-pregnancy BMI above 30, age 35 or older, "
                       "assisted reproduction, obstructive sleep apnoea.",
                 "s": ["acog22"]},
                {"k": {"ar": "زيادة من NICE", "en": "NICE adds"},
                 "ar": "فرق أكتر من 10 سنين بين الحملين، وBMI 35 أو أكتر، وتاريخ عائلي، وسن 40 أو أكتر.",
                 "en": "A gap of more than 10 years between pregnancies, BMI 35 or more, family history, "
                       "and age 40 or older.",
                 "s": ["nice133"]},
            ],
        },
        {
            "h": {"ar": "الأعراض والعلامات", "en": "Symptoms and signs"},
            "rows": [
                {"k": {"ar": "الضغط والبروتين", "en": "Pressure and protein"},
                 "ar": "ضغط 140/90 أو أكتر مرتين بينهم 4 ساعات بعد 20 أسبوع. بروتين 300 مجم في 24 ساعة، "
                       "أو نسبة بروتين/كرياتينين 0.3 أو أكتر، أو 2+ في الشرائط لو مفيش طريقة أدق.",
                 "en": "140/90 or more on two occasions 4 hours apart after 20 weeks. Protein of 300 mg "
                       "or more in 24 hours, or a protein/creatinine ratio of 0.3 or more, or 2+ on "
                       "dipstick when nothing more precise is available.",
                 "s": ["acog22"]},
                {"k": {"ar": "أعراض المريضة", "en": "What she reports"},
                 "ar": "صداع جديد، زغللة أو وميض، وجع شديد تحت الضلوع على اليمين أو في فم المعدة، "
                       "ترجيع، وتورم مفاجئ في الوش أو الإيدين أو الرجلين.",
                 "en": "New headache, blurred vision or flashing lights, severe pain just below the ribs "
                       "or in the epigastrium, vomiting, and sudden swelling of the face, hands or feet.",
                 "s": ["nice133"]},
                {"k": {"ar": "علامات الشدة", "en": "Severe features"},
                 "ar": "ضغط 160/110 أو أكتر، صفائح أقل من 100 ألف، إنزيمات كبد (AST أو ALT) الضعف، كرياتينين فوق "
                       "1.1 مجم/دل أو الضعف، وذمة رئة، صداع مش بيستجيب للدوا، أو زغللة.",
                 "en": "160/110 or more, platelets under 100,000, AST or ALT twice normal, creatinine "
                       "above 1.1 mg/dL or double, pulmonary oedema, headache unresponsive to medication, "
                       "or visual disturbance.",
                 "s": ["acog22"]},
                {"k": {"ar": "HELLP", "en": "HELLP"},
                 "ar": "LDH 600 أو أكتر، وإنزيمات الكبد الضعف، وصفائح أقل من 100 ألف. دي أخطر صورة من "
                       "تسمم الحمل.",
                 "en": "LDH of 600 or more, liver enzymes twice normal, and platelets under 100,000, "
                       "the most dangerous form of pre-eclampsia.",
                 "s": ["acog22"]},
            ],
        },
        {
            "h": {"ar": "اللي ممكن يحصل للمريضة", "en": "What can happen to her"},
            "rows": [
                {"k": {"ar": "على الأم", "en": "Mother"},
                 "ar": "وذمة رئة، جلطة قلبية، جلطة أو نزيف مخي، ARDS، تخثر منتشر، فشل كلوي، وإصابة "
                       "شبكية. وأخطرهم التشنج والوفاة.",
                 "en": "Pulmonary oedema, myocardial infarction, cerebral infarction or haemorrhage, "
                       "ARDS, coagulopathy, renal failure and retinal injury, and, worst of all, "
                       "eclampsia and death.",
                 "s": ["acog22"]},
                {"k": {"ar": "على الجنين", "en": "Baby"},
                 "ar": "نقص نمو، قلة سائل، انفصال مشيمة، تعب جنين، وولادة مبكرة.",
                 "en": "Growth restriction, oligohydramnios, placental abruption, a non-reassuring "
                       "fetal status, and preterm birth.",
                 "s": ["acog22"]},
                {"k": {"ar": "التشنج نفسه", "en": "The seizure itself"},
                 "ar": "نقص أكسجين شديد، إصابة من الوقوع، والتهاب رئة بالشفط؛ والأثر العصبي الدائم نادر.",
                 "en": "Severe hypoxia, injury from the fall, and aspiration pneumonia; permanent "
                       "neurological damage is rare.",
                 "s": ["acog22"]},
            ],
        },
        {
            "h": {"ar": "سلّم تسمم الماغنيسيوم (مجم/دل)", "en": "Magnesium toxicity ladder (mg/dL)"},
            "rows": [
                {"k": {"ar": "المدى العلاجي", "en": "Therapeutic range"},
                 "ar": "من 4.9 لـ8.5: المدى اللي بيوقف التشنج.",
                 "en": "4.9 to 8.5: the range that prevents seizures.",
                 "s": ["acog23ecl"]},
                {"k": {"ar": "فقد ردود الفعل", "en": "Reflexes lost"},
                 "ar": "من 8.5 لـ12.2: ردود الفعل العميقة بتختفي.",
                 "en": "8.5 to 12.2: the deep tendon reflexes disappear.",
                 "s": ["acog23ecl"]},
                {"k": {"ar": "شلل تنفسي", "en": "Respiratory paralysis"},
                 "ar": "من 12.2 لـ15.8: شلل تنفسي.",
                 "en": "12.2 to 15.8: respiratory paralysis.",
                 "s": ["acog23ecl"]},
                {"k": {"ar": "اضطراب التوصيل", "en": "Conduction change"},
                 "ar": "فوق 18.2: اضطراب في توصيل القلب.",
                 "en": "Above 18.2: altered cardiac conduction.",
                 "s": ["acog23ecl"]},
                {"k": {"ar": "وقوف القلب", "en": "Cardiac arrest"},
                 "ar": "فوق 30: وقوف القلب.",
                 "en": "Above 30: cardiac arrest.",
                 "s": ["acog23ecl"]},
            ],
        },
    ],
    "steps": [
        {"ar": "أول ما تشك: قيس الضغط صح، واطلب التحاليل قبل أي قرار.",
         "en": "The moment you suspect it: measure the pressure properly and send the bloods before deciding anything.",
         "dose": {"ar": "صورة دم كاملة، AST وALT، كرياتينين، LDH، وتحليل بروتين في البول (24 ساعة أو نسبة بروتين/كرياتينين).",
                  "en": "Full blood count, AST and ALT, creatinine, LDH, and protein in the urine (24-hour collection or protein/creatinine ratio)."},
         "s": ["acog22"]},
        {"ar": "ضغط 160/110 أو أكتر ده طارئ: نزّله في دقايق، ومتستناش 4 ساعات.",
         "en": "A pressure of 160/110 or more is an emergency: bring it down within minutes and do not wait 4 hours.",
         "dose": {"ar": "الهدف 130–150/80–100. لابيتالول 20 مجم وريد على دقيقتين، قيس بعد 10 دقايق وادّي 40، وبعدها 80 مجم · أو هيدرالازين 5–10 مجم وريد على دقيقتين، و10 مجم كل 20 دقيقة · أو نيفيديبين 10 مجم فموي (immediate release)، وبعدها 20 مجم. لو الضغط فضل 160/110 بعد الجرعات: حوّل للدوا التاني واطلب مساعدة.",
                  "en": "Target 130-150/80-100. Labetalol 20 mg IV over 2 minutes, recheck at 10 minutes, then 40 mg, then 80 mg · or hydralazine 5-10 mg IV over 2 minutes, then 10 mg every 20 minutes · or nifedipine 10 mg orally (immediate release), then 20 mg. If it stays at 160/110 after those doses: switch to the other agent and get help."},
         "s": ["acog23htn"]},
        {"ar": "الماغنيسيوم للوقاية من التشنج، ويبدأ مع خفض الضغط في نفس الوقت، مش بعده.",
         "en": "Magnesium for seizure prophylaxis, started at the same time as the blood-pressure treatment, not after it.",
         "dose": {"ar": "تحميل 4–6 جم وريد على 20–30 دقيقة، وبعدها صيانة 1–2 جم/ساعة.",
                  "en": "Loading dose 4-6 g IV over 20-30 minutes, then maintenance 1-2 g/hour."},
         "s": ["acog23ecl"]},
        {"ar": "مفيش وريد خالص: نفس الماغنيسيوم عضل.",
         "en": "No intravenous access at all: the same magnesium, intramuscularly.",
         "trig": {"ar": "الوريد مش متاح أو مش ممكن يتعمله", "en": "IV access is not available or cannot be obtained"},
         "dose": {"ar": "10 جم تحميل عضل (5 جم في كل إلية)، وبعدها 5 جم عضل كل 4 ساعات.",
                  "en": "10 g loading dose IM (5 g into each buttock), then 5 g IM every 4 hours."},
         "s": ["acog23ecl"]},
        {"ar": "الكلى مش كويسة: الماغنيسيوم بيتجمّع في الجسم.",
         "en": "Poor kidneys: magnesium accumulates.",
         "dose": {"ar": "كرياتينين 1 مجم/دل أو أكتر: نزّل الصيانة واطلب مساعدة، وقيس المستوى كل 4 ساعات. في القصور الشديد أو بول أقل من 0.5 مل/كجم/ساعة: تحميل 4 جم وبعدها 1 جم/ساعة، بحد أقصى 20 جم في 48 ساعة.",
                  "en": "Creatinine of 1 mg/dL or more: reduce the maintenance dose, get advice, and check the level every 4 hours. With severe impairment or urine under 0.5 mL/kg/hour: 4 g loading then 1 g/hour, maximum 20 g in 48 hours."},
         "s": ["acog23ecl", "mg_lbl"]},
        {"ar": "راقب الماغنيسيوم سريريًا قبل أي حاجة تانية.",
         "en": "Watch the magnesium clinically before anything else.",
         "dose": {"ar": "ردود الفعل، معدل التنفس، البول، ومستوى الوعي. المدى العلاجي 4.9–8.5 مجم/دل. المستوى فوق 9.6: وقّف التسريب، وارجع لما ينزل تحت 8.4.",
                  "en": "Reflexes, respiratory rate, urine output and conscious level. Therapeutic range 4.9-8.5 mg/dL. Above 9.6: stop the infusion and restart when it falls below 8.4."},
         "s": ["acog23ecl"]},
        {"ar": "تسمم ماغنيسيوم: الترياق يبقى جنب السرير، مش في الدواية.",
         "en": "Magnesium toxicity: the antidote belongs at the bedside, not in the drug room.",
         "dose": {"ar": "جلوكونات الكالسيوم 10% 10 مل (1 جم) وريد على 3 دقايق، أو كلوريد الكالسيوم 10% 5 مل (500 مجم) وريد على 5–10 دقايق.",
                  "en": "Calcium gluconate 10% 10 mL (1 g) IV over 3 minutes, or calcium chloride 10% 5 mL (500 mg) IV over 5-10 minutes."},
         "s": ["acog23ecl"]},
        {"ar": "المريضة اتشنجت (إكلامبسيا): الماغنيسيوم هو أول دوا، مش البنزوديازيبين.",
         "en": "She has seized (eclampsia): magnesium is the first drug, not a benzodiazepine.",
         "dose": {"ar": "تحميل 4–6 جم وريد على 20–30 دقيقة وبعدها 1–2 جم/ساعة. خلّيها على جنبها الشمال، أوكسجين، وأشعة مقطعية على المخ بعد ما تستقر.",
                  "en": "4-6 g IV over 20-30 minutes, then 1-2 g/hour. Left lateral position, oxygen, and a CT head once she is stable."},
         "s": ["acog23ecl"]},
        {"ar": "التشنج فضل بعد تحميل الماغنيسيوم: كمّل الصيانة، ضيف بنزوديازيبين، واستعد للتنبيب.",
         "en": "The seizure continues after the magnesium loading dose: continue maintenance, add a benzodiazepine, and prepare to intubate.",
         "trig": {"ar": "التشنج مستمر أو رجع بعد التحميل", "en": "the seizure persists or recurs after the loading dose"},
         "dose": {"ar": "لورازيبام 4 مجم وريد على 3–5 دقايق، أو ديازيبام 5–10 مجم وريد ببطء، أو ميدازولام 10 مجم عضل لو مفيش وريد. لو لسه بيتشنج: فوسفينيتوين 20 مجم PE/كجم وريد بمعدل 150 مجم PE/دقيقة، وبعدها ليفيتيراسيتام 60 مجم/كجم وريد (حد أقصى 4.5 جم).",
                  "en": "Lorazepam 4 mg IV over 3-5 minutes, or diazepam 5-10 mg IV slowly, or midazolam 10 mg IM if there is no IV access. If still seizing: fosphenytoin 20 mg PE/kg IV at 150 mg PE/min, then levetiracetam 60 mg/kg IV (maximum 4.5 g)."},
         "s": ["acog23ecl"]},
        {"ar": "الماغنيسيوم تهدئة ولا لأ؟ لأ. هو مضاد تشنج، والمريضة بتفضل صاحية، وده اللي بيسمح لك تراقب ردود الفعل والوعي. مش بتخدّر مريضة إكلامبسيا عشان تشنجها يوقف: التنبيب والتخدير مكانهم لما التشنج يكمل بعد الماغنيسيوم والبنزوديازيبين، أو لما المجرى الهوائي مش مأمّن. ولو مريضة على ماغنيسيوم داخلة تخدير، قول لطبيب التخدير: الماغنيسيوم بيقوّي ويطوّل تأثير مرخيات العضل، والمراقبة بـtrain-of-four.",
         "en": "Is magnesium sedation? No. It is an anticonvulsant and the patient stays awake, which is what lets you watch her reflexes and her conscious level. You do not sedate an eclamptic patient to stop the seizure: intubation and anaesthesia are for a seizure that continues after magnesium and a benzodiazepine, or for an airway you cannot protect. And if a patient on magnesium goes for anaesthesia, tell the anaesthetist: magnesium potentiates and prolongs neuromuscular blockade, and the block is monitored with train-of-four.",
         "s": ["mg_lbl"]},
        {"ar": "الولادة هي العلاج النهائي، بس بعد ما تثبّت المريضة وضغطها.",
         "en": "Delivery is the definitive treatment, but only after she has been stabilised.",
         "dose": {"ar": "من غير شدة ومن 37 أسبوع: ولّد. بشدة ومن 34 أسبوع: الولادة هي القرار بعد تثبيت الأم، ومتأجّلهاش عشان الكورتيزون. قبل 34 أسبوع وحالتها وحالة الجنين ثابتة: ممكن تنتظر تحت مراقبة لصيقة. إكلامبسيا: ثبّت الأول (ماغنيسيوم وضغط) وبعدها ولّد، مفيش انتظار لسن حمل معين.",
                  "en": "Without severe features from 37 weeks: deliver. With severe features from 34 weeks: deliver once the mother is stable, and do not delay for steroids. Before 34 weeks with a stable mother and fetus: expectant management under close surveillance may be considered. Eclampsia: stabilise first (magnesium and blood pressure), then deliver, no gestational age is waited for."},
         "s": ["acog22"]},
        {"ar": "بعد الولادة: الماغنيسيوم والضغط لسه محتاجين متابعة.",
         "en": "After delivery: the magnesium and the pressure still need watching.",
         "dose": {"ar": "كمّل الماغنيسيوم 24–48 ساعة بعد آخر تشنج أو بعد الولادة، أيهما أبعد.",
                  "en": "Continue magnesium for 24-48 hours after the last seizure or after delivery, whichever is later."},
         "s": ["acog23ecl"]},
        {"ar": "الوقاية في الحمل الجاي: أسبرين.",
         "en": "Prevention in the next pregnancy: aspirin.",
         "dose": {"ar": "NICE: 75–150 مجم يوميًا من 12 أسبوع لحد الولادة للحوامل عالية الخطورة. ACOG: يبدأ بين 12 و28 أسبوع (الأفضل قبل 16) ويكمّل لحد الولادة.",
                  "en": "NICE: 75-150 mg daily from 12 weeks until birth for women at high risk. ACOG: start between 12 and 28 weeks (optimally before 16) and continue until delivery."},
         "s": ["nice133", "acog22"]},
    ],
    "open": [
        {"ar": "الماغنيسيوم مش تهدئة ومش بيوقف تسمم الحمل نفسه؛ بيمنع التشنج. الدليل مش بيقول إنه بيعالج المرض، والولادة هي اللي بتشيل المصدر.",
         "en": "Magnesium is not sedation and it does not stop the disease; it prevents the seizure. The guideline does not present it as treating pre-eclampsia, and delivery is what removes the source."},
        {"ar": "مدة الماغنيسيوم بعد الولادة: ACOG 2023 بيقول 24–48 ساعة بعد آخر تشنج أو الولادة، أيهما أبعد. الأدلة التانية بتختلف في المدة، وبروتوكول وحدتك بيحكم.",
         "en": "Duration after delivery: ACOG 2023 says 24-48 hours after the last seizure or delivery, whichever is later. Other guidance differs on the duration, and your unit protocol governs."},
        {"ar": "هدف الضغط مش رقم واحد: خوارزمية ACOG 2023 بتحط 130–150/80–100، وNICE هدفها في علاج الضغط في الحمل 135/85. الرقمين مش واحد، والاتنين مكتوبين.",
         "en": "The blood-pressure target is not one number: the ACOG 2023 algorithm sets 130-150/80-100, while NICE aims for 135/85 in pregnancy. The two are not the same, and both are shown as written."},
        {"ar": "الأسبرين: NICE بتحدد 75–150 مجم؛ ACOG بتحدد التوقيت (12–28 أسبوع) وسايبة الجرعة في جدولها. عشان كده الرقم في الشاشة دي هو رقم NICE.",
         "en": "Aspirin: NICE states 75-150 mg; ACOG states the timing (12-28 weeks) and keeps the dose in its own table. So the number on this screen is NICE's."},
        {"ar": "WHO 2011: الماغنيسيوم موصى به بقوة للوقاية في تسمم الحمل الشديد وللعلاج في الإكلامبسيا، بنظام وريدي أو عضلي كامل، من غير ما تحدد توصيتها جرعة واحدة.",
         "en": "WHO 2011: magnesium is strongly recommended for prevention in severe pre-eclampsia and for treatment of eclampsia, as a full intravenous or intramuscular regimen, without naming a single dose in the recommendation itself."},
    ],
    "srcs": ["acog22", "acog23htn", "acog23ecl", "nice133", "mg_lbl", "who11"],
}

# ---------------------------------------------------------------- status epilepticus (extended)
SE_SECTIONS = [
    {
        "h": {"ar": "المراحل بالأرقام", "en": "The stages, by number"},
        "rows": [
            {"k": {"ar": "5 دقايق", "en": "5 minutes"},
             "ar": "تشنج مستمر 5 دقايق، أو تشنجات متكررة من غير رجوع كامل للوعي. قبل كده كان التعريف "
                   "30 دقيقة؛ الرقم اتغيّر لأن التأخير في العلاج بيسوّح النتيجة.",
             "en": "Five minutes of continuous seizure, or repeated seizures without full recovery of "
                   "consciousness. The definition used to be 30 minutes; it changed because delay in "
                   "treatment worsens the outcome.",
             "s": ["se25"]},
            {"k": {"ar": "تشنجي / غير تشنجي", "en": "Convulsive / non-convulsive"},
             "ar": "التشنجي هو الشائع. غير التشنجي بيتشخص بالرسم، ومريضه ممكن يبان بس وعيه مش زي "
                   "ما كان. وغير التشنجي اللي بييجي بعد تشنج سبب مهم للغيبوبة، وبيتعامل زي التشنجي.",
             "en": "Convulsive is the common type. Non-convulsive is diagnosed on the EEG, and its "
                   "patient may only look less alert than usual; non-convulsive SE following convulsive "
                   "SE is an important treatable cause of coma and is treated like convulsive SE.",
             "s": ["se25"]},
            {"k": {"ar": "مقاوم", "en": "Refractory"},
             "ar": "مش بيرد على بنزوديازيبين + دوا تاني غير بنزوديازيبين → عناية مركزة وتخدير وريدي.",
             "en": "No response to a benzodiazepine plus a non-benzodiazepine anticonvulsant → critical "
                   "care and intravenous anaesthesia.",
             "s": ["se25"]},
            {"k": {"ar": "فوق المقاوم", "en": "Super-refractory"},
             "ar": "مستمر أو رجع رغم تسريب تخدير وريدي كافي أكتر من 24 ساعة.",
             "en": "Continues or recurs despite an adequate continuous intravenous anaesthetic for more "
                   "than 24 hours.",
             "s": ["se25"]},
        ],
    },
    {
        "h": {"ar": "اللي بيحصل للمريض", "en": "What it does to the patient"},
        "rows": [
            {"k": {"ar": "المدة", "en": "Duration"},
             "ar": "الوفاة والمراضة عالية، وبتزيد كل ما التشنج يفضل شغال من غير سيطرة.",
             "en": "Morbidity and mortality are high, and they rise the longer the seizure runs "
                   "uncontrolled.",
             "s": ["se25"]},
            {"k": {"ar": "أكسجين وإصابة", "en": "Hypoxia and injury"},
             "ar": "التشنج بيعرّض لنقص أكسجين شديد، وإصابة من الوقوع، والتهاب رئة بالشفط.",
             "en": "A seizure exposes the patient to severe hypoxia, injury from a fall, and aspiration "
                   "pneumonia.",
             "s": ["acog22"]},
            {"k": {"ar": "تكسر عضل", "en": "Rhabdomyolysis"},
             "ar": "لو التشنج طال أو فيه شك في تكسر عضل: اطلب CK ودهون، خصوصًا في المريض الصغير.",
             "en": "If the seizure is prolonged or rhabdomyolysis is suspected: send CK and triglycerides, "
                   "particularly in a younger patient.",
             "s": ["se25"]},
        ],
    },
    {
        "h": {"ar": "التحاليل والدور على السبب", "en": "Investigations and the search for the cause"},
        "rows": [
            {"k": {"ar": "سكر", "en": "Glucose"},
             "ar": "سكر الدم فورًا قبل أي حاجة، لأن نقص السكر أشهر سبب بيتعالج في دقيقة.",
             "en": "Blood glucose immediately, before anything else, because hypoglycaemia is the commonest "
                   "cause you can fix in a minute.",
             "s": ["se25"]},
            {"k": {"ar": "دم", "en": "Blood"},
             "ar": "صورة دم وتخثر، كلى وكبد، كالسيوم وماغنيسيوم، CRP، غازات دم ولاكتات، ومزرعة دم.",
             "en": "Full blood count and clotting, renal and liver function, calcium and magnesium, CRP, "
                   "blood gas and lactate, and blood cultures.",
             "s": ["se25"]},
            {"k": {"ar": "أدوية وسُموم", "en": "Drugs and toxins"},
             "ar": "مستوى مضادات الصرع لو المريض بياخدها، وتحليل سموم في البول لو فيه شك. وما توقفش "
                   "جرعة عشان بتستنى النتيجة؛ عدم الالتزام بالدوا سبب شائع للتشنج.",
             "en": "Antiepileptic levels if the patient takes them, and a urine toxicology screen if a "
                   "toxic cause is suspected. Never withhold a dose while waiting for the level; "
                   "non-adherence is a common cause of SE.",
             "s": ["se25"]},
            {"k": {"ar": "مخ", "en": "Brain"},
             "ar": "أشعة مقطعية، وبزل نخاع لو مفيش مانع، ورسم مخ لو المريض لسه مش واعي من غير تشنج ظاهر.",
             "en": "CT head, lumbar puncture if not contraindicated, and an EEG if the patient stays "
                   "unconscious without visible seizures.",
             "s": ["se25"]},
            {"k": {"ar": "حمل", "en": "Pregnancy"},
             "ar": "تحليل حمل لكل مريضة في سن الإنجاب. ولو حامل: فكّر في إكلامبسيا الأول، الماغنيسيوم "
                   "هو الدوا، مش البنزوديازيبين (صفحة تسمم الحمل).",
             "en": "A pregnancy test in every patient of childbearing age. If she is pregnant, think of "
                   "eclampsia first: magnesium is the drug, not a benzodiazepine (see the "
                   "pre-eclampsia page).",
             "s": ["se25", "acog23ecl"]},
        ],
    },
]

SE_NEW_STEPS = [
    {"ar": "حوّل للعناية بدري، مش بعد ما كل حاجة تفشل.",
     "en": "Move to critical care early, not after everything has failed.",
     "dose": {"ar": "أربع حالات: تشنج محتاج تنبيب عشان يوقف · وعي مش كافي لحماية المجرى الهوائي بعد وقف التشنج · تثبيط تنفسي من البنزوديازيبين مش آمن في القسم · اختلال أيضي محتاج مراقبة مش متاحة في القسم.",
              "en": "Four situations: a seizure that needs intubation to stop · a conscious level too low to protect the airway once seizures stop · respiratory depression from the benzodiazepine that cannot be managed safely on the ward · metabolic derangement needing monitoring the ward cannot provide."},
     "s": ["se25"]},
    {"ar": "لو اتعمله تنبيب: تهوية واقية للرئة بإعدادات محددة، مش أكسجين لوحده.",
     "en": "If intubated: lung-protective ventilation, and oxygen alone is not the target.",
     "trig": {"ar": "المريض اتعمله تنبيب", "en": "the patient is intubated"},
     "dose": {"ar": "6–8 مل/كجم من الوزن المثالي، ضغط هضبي أقل من 30 سم ماء، PEEP فوق 5، وPaO2 فوق 8 كيلوباسكال. متوسط الضغط 65 مم زئبق على الأقل، وسكر الدم 8–12 ممول/لتر كهدف عملي.",
              "en": "6-8 mL/kg of ideal body weight, plateau pressure under 30 cmH2O, PEEP above 5, and PaO2 above 8 kPa. Keep mean arterial pressure at 65 mmHg or more, and a pragmatic glucose target of 8-12 mmol/L."},
     "s": ["se25"]},
    {"ar": "راقب المخ بالرسم (cEEG) لو الوعي لسه مطفي أو المريض مقاوم.",
     "en": "Watch the brain with continuous EEG (cEEG) if consciousness stays depressed or the patient is refractory.",
     "dose": {"ar": "كمّل الرسم 24 ساعة على الأقل بعد وقف التشنج والمريض متخدر. الهدف: وقف التشنج، وتخفيف الشحنات، وburst suppression. BIS مش بديل للرسم، بيفوّت الشحنات الموضعية.",
              "en": "Continue cEEG for at least 24 hours after seizure control while the patient is sedated. Goals: seizure suppression, fewer focal discharges, and burst suppression. BIS is not a substitute for EEG, it misses focal activity."},
     "s": ["se25"]},
    {"ar": "ابدأ دوا الصيانة بالتوازي من أول يوم، مش بعد ما تسحب التخدير.",
     "en": "Start maintenance anticonvulsant therapy in parallel from day one, not after weaning the anaesthetic.",
     "dose": {"ar": "أي دوا صرع قديم يكمّل بجرعته الكاملة، وأي تقليل حديث يرجع. غياب دوا صيانة كفاية قبل سحب التخدير من أشهر أسباب رجوع التشنج.",
              "en": "Any existing anticonvulsant continues at full dose, and any recent reduction is reversed. Missing maintenance therapy before the anaesthetic is withdrawn is one of the commonest causes of rebound seizures."},
     "s": ["se25"]},
    {"ar": "بعد 24 ساعة من التخدير: فطّم بالتدريج، ولو التشنج رجع رجّع التسريب.",
     "en": "After 24 hours of anaesthesia: taper gradually, and restart the infusion if seizures return.",
     "dose": {"ar": "أقل مدة 24 ساعة قبل الفطام. الفطام السريع سبب شائع لرجوع التشنج.",
              "en": "A minimum of 24 hours before tapering. Rapid weaning is a common cause of recurrence."},
     "s": ["se25"]},
    {"ar": "لسه بيتشنج رغم كل ده (فوق المقاوم): غيّر التخدير، ضيف دوا، وفكّر في السبب المناعي.",
     "en": "Still seizing despite all of that (super-refractory): change the anaesthetic, add a drug, and think of an immune cause.",
     "trig": {"ar": "مستمر أو رجع رغم تسريب تخدير كافي أكتر من 24 ساعة", "en": "continues or recurs despite an adequate anaesthetic infusion for more than 24 hours"},
     "dose": {"ar": "تكرار التخدير 48 ساعة بدوا تاني (زي ثيوبنتون)، أو كيتامين وريدي أو مخدر استنشاقي، أو دوا صرع إضافي (لاكوزاميد أو فينوباربيتون)، وخلي الماغنيسيوم 1.0–1.5 ممول/لتر. ولو فيه شك في التهاب مخ مناعي (NORSE أو FIRES): ميثيل بريدنيزولون 1 جم/يوم لـ3 أيام، أو IVIG، أو تبادل بلازما، بالتنسيق مع أعصاب.",
              "en": "Repeat anaesthesia for 48 hours with a different agent (such as thiopentone), or intravenous ketamine or an inhalational agent, or an additional anticonvulsant (lacosamide or phenobarbitone), and keep magnesium at 1.0-1.5 mmol/L. If an immune encephalitis is suspected (NORSE or FIRES): methylprednisolone 1 g/day for 3 days, IVIG, or plasma exchange, with neurology."},
     "s": ["se25"]},
]

SE_EXTRA_OPEN = [
    {"ar": "الحالة فوق المقاومة مش محسومة: الدليل بيقول العلاج يتكمّل طول ما مفيش دليل على تلف مخي كارثي في الرسم، والشفاء ممكن يحصل بعد أسابيع أو شهور. مفيش مدة محددة يوقف عندها العلاج.",
     "en": "Super-refractory patients are not a settled case: the guidance says to continue treatment as long as MRI shows no devastating brain injury, and recovery can happen weeks to months later. No fixed duration is given for stopping."},
    {"ar": "الرسم المستمر مش متاح في كل وحدة؛ الدليل نفسه بيعترف بده وبيطلب التشاور مع مركز أعصاب. لو مش موجود عندك، ده مش سبب تأجيل العلاج، بس اعرف إن غير التشنجي ممكن يفوتك.",
     "en": "Continuous EEG is not available everywhere; the guidance itself says so and asks for discussion with a neuroscience centre. Not having it is not a reason to delay treatment, but understand that non-convulsive SE can be missed."},
]

SE_EXTRA_SRCS = ["acog23ecl"]
