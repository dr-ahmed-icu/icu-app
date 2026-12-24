# -*- coding: utf-8 -*-
"""Post-arrest care page ("rosc"), built on the ERC/ESICM 2025 post-resuscitation
guideline, with the 2021 wording kept only where it is what changed."""

ROSC = {
    "id": "rosc",
    "ar": "بعد الإنعاش",
    "en": "After resuscitation (post-ROSC care)",
    "when": {
        "ar": "مريض رجع له نبض بعد إنعاش، ولسه مش مستجيب. أول 24 ساعة هي اللي بتحدد مصيره: أكسجين مضبوط، "
              "ضغط مضبوط، وحمى ممنوعة. والقرار اللي بيقتل أكتر من غيره: إنك تحكم على المخ قبل 72 ساعة.",
        "en": "A patient with a pulse back after resuscitation who is still unresponsive. The first 24 hours "
              "set the outcome: controlled oxygen, controlled pressure, and no fever. And the decision that "
              "kills more than any other: judging the brain before 72 hours.",
    },
    "sections": [
        {
            "h": {"ar": "أول دقايق: أوكسجين وتهوية", "en": "The first minutes: oxygen and ventilation"},
            "rows": [
                {"k": {"ar": "الأوكسجين", "en": "Oxygen"},
                 "ar": "ابدأ بـ100% لحد ما تقدر تقيس، وبعدها نزّل للتشبع 94–98% أو PaO2 من 75 لـ100 مم "
                       "زئبق. متسيبش PaO2 تحت 60، ومتوصلوش لـhyperoxia: الاتنين بيرجعوا المخ أسوأ. وخد "
                       "بالك إن مقياس التشبع بيبالغ في أصحاب البشرة الغامقة وفي حالة قلة التدفق.",
                 "en": "Start at 100% until you can measure, then titrate to a saturation of 94-98% or a "
                       "PaO2 of 75-100 mmHg. Do not let PaO2 fall under 60, and do not push into hyperoxia: "
                       "both worsen the brain. Note that pulse oximetry overestimates saturation in darker "
                       "skin and in low-flow states.",
                 "s": ["erc25"]},
                {"k": {"ar": "التهوية", "en": "Ventilation"},
                 "ar": "الهدف CO2 طبيعي: 35–45 مم زئبق (4.7–6.0 kPa)، وحجم مد 6–8 مل/كجم من الوزن المثالي. "
                       "الـhypocapnia بتقلل تدفق الدم للمخ، وبتظهر لوحدها مع التبريد من غير ما تحس.",
                 "en": "Target normocapnia: 35-45 mmHg (4.7-6.0 kPa), with a tidal volume of 6-8 mL/kg ideal "
                       "body weight. Hypocapnia lowers cerebral blood flow and appears by itself with cooling, "
                       "without warning.",
                 "s": ["erc25"]},
                {"k": {"ar": "القياس", "en": "Measurement"},
                 "ar": "غازات دم شرياني وEtCO2 في كل مريض على الجهاز، والاتنين مع بعض. ولو المريض مبرّد أو "
                       "جاله انخفاض حرارة عرضي، اختار مرة واحدة: غازات مصححة للحرارة أو غير مصححة، ومتغيّرش "
                       "بينهم في نفس المريض.",
                 "en": "Arterial blood gases plus end-tidal CO2 in every ventilated patient, together. If the "
                       "patient is cooled or accidentally hypothermic, choose once: temperature-corrected or "
                       "uncorrected gases, and do not switch between them in the same patient.",
                 "s": ["erc25"]},
            ],
        },
        {
            "h": {"ar": "الضغط والقلب", "en": "Pressure and the heart"},
            "rows": [
                {"k": {"ar": "الهدف", "en": "The target"},
                 "ar": "ضغط انقباضي فوق 100، أو MAP فوق 60–65. خط شرياني لكل مريض، وإيكو في أقرب وقت عشان "
                       "تشوف لو فيه خلل في عضلة القلب.",
                 "en": "A systolic pressure above 100, or a MAP above 60-65. An arterial line for everyone, and "
                       "an echo as soon as possible to see whether the myocardium is stunned.",
                 "s": ["erc25"]},
                {"k": {"ar": "الأدوية", "en": "The drugs"},
                 "ar": "سوائل، ونورأدرينالين، و/أو دوبوتامين — حسب اللي المريض ناقصه فعلًا: حجم، أو "
                       "انقباض وعائي، أو تقوية عضلة.",
                 "en": "Fluids, noradrenaline and/or dobutamine, depending on what the patient actually "
                       "lacks: volume, vasoconstriction or inotropy.",
                 "s": ["erc25"]},
                {"k": {"ar": "البوتاسيوم والنظم", "en": "Potassium and rhythm"},
                 "ar": "امنع نقص البوتاسيوم وزيادته: الاتنين مرتبطين باضطراب النظم البطيني. ومفيش مضاد "
                       "اضطراب نظم وقائي لمريض مش عنده اضطراب.",
                 "en": "Avoid both hypokalaemia and hyperkalaemia: both are linked to ventricular arrhythmia. "
                       "And no prophylactic antiarrhythmic drug in a patient without an arrhythmia.",
                 "s": ["erc25"]},
            ],
        },
        {
            "h": {"ar": "السبب: قسطرة ولا تصوير", "en": "The cause: angiography or imaging"},
            "rows": [
                {"k": {"ar": "STEMI أو شك عالي", "en": "ST elevation or high suspicion"},
                 "ar": "قسطرة فورية وPCI لو فيه آفة، لمريض STEMI على ECG أو شك عالي في انسداد تاجي (عدم "
                       "استقرار ديناميكي أو كهربي).",
                 "en": "Immediate angiography and PCI if there is a lesion, for ST elevation on the ECG or a "
                       "high suspicion of coronary occlusion (haemodynamic or electrical instability).",
                 "s": ["erc25"]},
                {"k": {"ar": "من غير STEMI", "en": "Without ST elevation"},
                 "ar": "بعد إنعاش خارج المستشفى من غير STEMI: أجّل القسطرة، إلا لو السياق بيقول إن احتمال "
                       "الانسداد التاجي عالي. ده تغيّر عن نسخة 2021 اللي كانت بتوسّع في القسطرة.",
                 "en": "After out-of-hospital arrest without ST elevation: delay catheterisation unless the "
                       "context suggests a high likelihood of acute coronary occlusion. This is a change from "
                       "the 2021 version, which was more liberal.",
                 "s": ["erc25"]},
                {"k": {"ar": "التصوير", "en": "Imaging"},
                 "ar": "إيكو، وCT شامل بمرحلتين (مخ ورقبة وصدر وبطن وحوض، ومعاه CTPA) عند الدخول، قبل "
                       "القسطرة أو بعدها لو السبب مش واضح. ولو فيه علامات قبل الإنعاش بتقول سبب غير قلبي — "
                       "صداع، تشنج، عجز عصبي، ضيق نفس — التصوير يبقى الأول.",
                 "en": "Echo plus a dual-phase whole-body CT (head, neck, chest, abdomen, pelvis, with CTPA) on "
                       "admission, before or after angiography when the cause is not clear. With pre-arrest "
                       "features pointing away from the heart — headache, seizure, focal deficit, "
                       "breathlessness — imaging comes first.",
                 "s": ["erc25"]},
            ],
        },
        {
            "h": {"ar": "الحرارة: امنع الحمى، ومبرّدش روتيني", "en": "Temperature: prevent fever, do not cool routinely"},
            "rows": [
                {"k": {"ar": "الحمى", "en": "Fever"},
                 "ar": "امنع الحمى بنشاط: الهدف 37.5 أو أقل لكل مريض لسه في غيبوبة، من 36 لـ72 ساعة بعد رجوع "
                       "النبض. ده هو اللي بيفرق، مش رقم التبريد.",
                 "en": "Actively prevent fever: target 37.5 or below for every patient still comatose, for 36 "
                       "to 72 hours after ROSC. That is what matters, not the cooling number.",
                 "s": ["erc25"]},
                {"k": {"ar": "التبريد", "en": "Cooling"},
                 "ar": "مفيش تبريد روتيني لـ32–36. والمريض اللي عنده انخفاض حرارة خفيف (32–36) بعد رجوع "
                       "النبض ميتدفّأش بنشاط للوصول لدرجة طبيعية. لو استخدمت جهاز تحكم في الحرارة، استخدم "
                       "جهاز بfeedback من قياس مستمر.",
                 "en": "No routine cooling to 32-36. And a patient who is already mildly hypothermic (32-36) "
                       "after ROSC should not be actively warmed to normothermia. If you do use temperature "
                       "control, use a device with feedback from continuous measurement.",
                 "s": ["erc25"]},
                {"k": {"ar": "سوائل باردة قبل المستشفى", "en": "Prehospital cold fluids"},
                 "ar": "ممنوعة كطريقة لبدء التبريد: بتزود الانهيار القلبي والانتكاس من غير فايدة.",
                 "en": "Not to be used to start cooling: they increase cardiac collapse and re-arrest without "
                       "benefit.",
                 "s": ["erc25"]},
            ],
        },
        {
            "h": {"ar": "المخ: تشنجات، تهدئة، سكر", "en": "The brain: seizures, sedation, glucose"},
            "rows": [
                {"k": {"ar": "EEG", "en": "EEG"},
                 "ar": "EEG من اليوم الأول لكل مريض غيبوبة، متصل أو متقطع، عشان تلقط التشنجات الكهربية "
                       "وتتوقع النتيجة. والـEEG لازم يتسجل مع أي رجفة عضلية.",
                 "en": "EEG from day one for every comatose patient, continuous or intermittent, to catch "
                       "electrographic seizures and to help predict outcome. Record it with any myoclonic jerk.",
                 "s": ["erc25"]},
                {"k": {"ar": "التشنجات", "en": "Seizures"},
                 "ar": "ليفيتيراسيتام أو فالبروات كخط أول مع التهدئة. مفيش وقاية روتينية. والرجفة العضلية "
                       "مع خلفية EEG كويسة: جرّب wake-up trial بعد أيام.",
                 "en": "Levetiracetam or valproate first line alongside sedation. No routine prophylaxis. "
                       "Myoclonus with a benign EEG background: attempt a wake-up trial days later.",
                 "s": ["erc25"]},
                {"k": {"ar": "التهدئة", "en": "Sedation"},
                 "ar": "أدوية قصيرة المفعول، وsedation hold يومي، عشان تقدر تفحص المخ من غير تهدئة. ومفيش "
                       "blocker عضلي روتيني في مريض الغيبوبة؛ بيستخدم لو فيه نقص أكسجين حرج أو ARDS.",
                 "en": "Short-acting agents with a daily sedation hold, so you can examine the brain without "
                       "sedation in the way. No routine neuromuscular blocker in the comatose patient; use one "
                       "for critical hypoxaemia or ARDS.",
                 "s": ["erc25"]},
                {"k": {"ar": "السكر", "en": "Glucose"},
                 "ar": "بروتوكول السكر المعتاد في العناية. نسخة 2021 كانت بتحدد 7.8–10 ممول/لتر "
                       "(140–180 مجم/دل) وتجنب أقل من 4؛ نسخة 2025 ماحددتش رقم وسابت البروتوكول المعتاد.",
                 "en": "Use the standard ICU glucose protocol. The 2021 version specified 7.8-10 mmol/L "
                       "(140-180 mg/dL) and avoiding below 4; the 2025 version gives no number and leaves it "
                       "to the standard protocol.",
                 "s": ["erc25", "erc21"]},
            ],
        },
        {
            "h": {"ar": "العناية العامة", "en": "General intensive care"},
            "rows": [
                {"k": {"ar": "المضاد الحيوي", "en": "Antibiotics"},
                 "ar": "مفيش مضاد حيوي وقائي. بس العتبة تبقى منخفضة لو فيه أي اشتباه في التهاب رئوي — "
                       "الشفط والأنبوبة بيخلّوا الاشتباه منطقي.",
                 "en": "No prophylactic antibiotics. But keep a low threshold with any suspicion of pneumonia: "
                       "aspiration and a tube make the suspicion reasonable.",
                 "s": ["erc25"]},
                {"k": {"ar": "المعدة", "en": "The gut"},
                 "ar": "وقاية من قرحة الجهاز الهضمي (خصوصًا مع اعتلال التخثر)، ورأس السرير 30 درجة، وتغذية "
                       "معوية بكميات صغيرة تزيد بالتحمل.",
                 "en": "Stress ulcer prophylaxis (especially with coagulopathy), head up 30 degrees, and "
                       "enteral feeding at low rates increasing as tolerated.",
                 "s": ["erc25"]},
                {"k": {"ar": "مفيش دواء سحري للمخ", "en": "No magic brain drug"},
                 "ar": "مفيش دليل كفاية لأي دواء neuroprotective في مريض الغيبوبة بعد الإنعاش. والستيرويد "
                       "مش روتيني.",
                 "en": "There is not enough evidence for any specific neuroprotective drug in the comatose "
                       "post-arrest patient. And steroids are not routine.",
                 "s": ["erc25"]},
            ],
        },
        {
            "h": {"ar": "التوقع: متوقعش قبل 72 ساعة", "en": "Prognostication: never before 72 hours"},
            "rows": [
                {"k": {"ar": "امتى", "en": "When"},
                 "ar": "مريض مش صاحي ومش بينفذ أوامر (GCS الحركي أقل من 6) عند 72 ساعة أو أكتر من رجوع "
                       "النبض: هنا تبدأ التقييم. الفحص اليومي مسموح، والحكم النهائي لأ.",
                 "en": "A patient not awake and not obeying commands (GCS motor score below 6) at 72 hours or "
                       "more after ROSC: that is when assessment starts. Daily examination is fine; the final "
                       "judgement is not.",
                 "s": ["erc25"]},
                {"k": {"ar": "المعايير", "en": "The criteria"},
                 "ar": "غياب حدقة وقرنية، ورجفة عضلية خلال 96 ساعة (وstatus myoclonus خلال 72)، وEEG خبيث "
                       "(خلفية مكبوتة أو burst-suppression) بعد 24 ساعة، وغياب N20 في SSEP، وNSE صاعد بين 24 "
                       "و48 أو 72 ساعة، وإصابة منتشرة في CT/MRI.",
                 "en": "Absent pupillary and corneal reflexes, myoclonus within 96 hours (status myoclonus "
                       "within 72), a highly malignant EEG (suppressed background or burst-suppression) after "
                       "24 hours, absent N20 on SSEP, a rising NSE between 24 and 48 or 72 hours, and diffuse "
                       "anoxic injury on CT/MRI.",
                 "s": ["erc25"]},
                {"k": {"ar": "مفيش اختبار لوحده", "en": "No test stands alone"},
                 "ar": "مفيش مؤشر دقيق 100%، والقرار بيتبني على فحص + كهربية + دلالة حيوية + تصوير، وبعد "
                       "استبعاد التهدئة. والخطر الأكبر إنك تتوقع نتيجة سيئة فتوقف العلاج، فالنتيجة تتحقق "
                       "بسببك.",
                 "en": "No single predictor is 100% accurate; the decision rests on examination plus "
                       "electrophysiology plus a biomarker plus imaging, after sedation is excluded. The "
                       "biggest danger is predicting a poor outcome and withdrawing, so the prediction comes "
                       "true because of you.",
                 "s": ["erc25"]},
            ],
        },
    ],
    "steps": [
        {"ar": "ابدأ بالـABC: تنبيب لو لسه في غيبوبة، كابنوجرافي، وخط شرياني.",
         "en": "Start with ABC: intubate anyone still comatose, capnography, and an arterial line.",
         "dose": {"ar": "التنبيب لكل مريض لسه في غيبوبة أو محتاج تهدئة وتنفس صناعي، ومين بيعمله لازم يكون "
                       "بمعدل نجاح عالي. تأكيد مكان الأنبوبة بكابنوجرافي بموجة.",
                  "en": "Intubate anyone still comatose or needing sedation and ventilation, and only by "
                        "someone with a high success rate. Confirm tube placement with waveform capnography."},
         "s": ["erc25"]},
        {"ar": "أوكسجين 100% لحد ما تقدر تقيس، وبعدها 94–98%.",
         "en": "Oxygen at 100% until you can measure, then 94-98%.",
         "dose": {"ar": "PaO2 من 75 لـ100 مم زئبق (10–13 kPa). متسيبش PaO2 تحت 60، ومتوصّلوش hyperoxia.",
                  "en": "PaO2 75-100 mmHg (10-13 kPa). Do not let PaO2 fall below 60, and do not push into "
                        "hyperoxia."},
         "s": ["erc25"]},
        {"ar": "اضبط التهوية على CO2 من 35 لـ45، وبحجم مد صغير.",
         "en": "Ventilate to a CO2 of 35-45 with a small tidal volume.",
         "dose": {"ar": "PaCO2 35–45 مم زئبق (4.7–6.0 kPa)، وحجم مد 6–8 مل/كجم من الوزن المثالي. غازات "
                       "شرياني وEtCO2 مع بعض، وراقب الـhypocapnia في التبريد.",
                  "en": "PaCO2 35-45 mmHg (4.7-6.0 kPa), tidal volume 6-8 mL/kg ideal body weight. Arterial "
                        "gases plus end-tidal CO2 together, and watch for hypocapnia while cooling."},
         "s": ["erc25"]},
        {"ar": "اضبط الضغط: انقباضي فوق 100 أو MAP فوق 60–65.",
         "en": "Support the pressure: systolic above 100 or MAP above 60-65.",
         "dose": {"ar": "سوائل ونورأدرينالين و/أو دوبوتامين حسب الحاجة. الهدف مش الرقم لوحده: بول كافي "
                       "وlactate نازل.",
                  "en": "Fluids, noradrenaline and/or dobutamine as needed. The target is not the number "
                        "alone: adequate urine and a falling lactate."},
         "s": ["erc25"]},
        {"ar": "إيكو بدري، وCT شامل لو السبب مش واضح.",
         "en": "Early echo, and a whole-body CT when the cause is not clear.",
         "dose": {"ar": "إيكو في أقرب وقت لكل مريض. CT بمرحلتين (مخ ورقبة وصدر وبطن وحوض مع CTPA) عند "
                       "الدخول قبل القسطرة أو بعدها.",
                  "en": "Echo as soon as possible for every patient. Dual-phase CT (head, neck, chest, abdomen, "
                        "pelvis with CTPA) on admission, before or after angiography."},
         "s": ["erc25"]},
        {"ar": "STEMI أو شك عالي في انسداد تاجي: قسطرة فورية.",
         "en": "ST elevation or high suspicion of coronary occlusion: immediate angiography.",
         "trig": {"ar": "STEMI على ECG، أو عدم استقرار ديناميكي أو كهربي",
                  "en": "ST elevation on the ECG, or haemodynamic or electrical instability"},
         "dose": {"ar": "مختبر قسطرة فورًا وPCI للآفة.",
                  "en": "Cath lab at once with PCI of the lesion."},
         "s": ["erc25"]},
        {"ar": "من غير STEMI بعد إنعاش خارج المستشفى: أجّل القسطرة.",
         "en": "Without ST elevation after out-of-hospital arrest: delay catheterisation.",
         "dose": {"ar": "أجّلها إلا لو السياق بيقول احتمال انسداد تاجي عالي. ده تغيّر عن 2021.",
                  "en": "Delay unless the context suggests a high likelihood of acute coronary occlusion. This "
                        "is a change from 2021."},
         "s": ["erc25"]},
        {"ar": "الحرارة: امنع الحمى، ومتبرّدش روتيني.",
         "en": "Temperature: prevent fever, do not cool routinely.",
         "dose": {"ar": "الهدف 37.5 أو أقل لمدة 36–72 ساعة في المريض اللي لسه في غيبوبة. مفيش تبريد روتيني "
                       "لـ32–36، ومريض انخفاض الحرارة الخفيف ميتدفّأش بنشاط.",
                  "en": "Target 37.5 or below for 36-72 hours in the patient still comatose. No routine "
                        "cooling to 32-36, and do not actively rewarm a mildly hypothermic patient."},
         "s": ["erc25"]},
        {"ar": "تهدئة قصيرة المفعول وsedation hold يومي.",
         "en": "Short-acting sedation with a daily hold.",
         "dose": {"ar": "الهدف إنك تقدر تفحص المخ من غير تهدئة في الطريق. ومفيش blocker عضلي روتيني؛ بيستخدم "
                       "في نقص الأكسجين الحرج أو ARDS.",
                  "en": "The aim is to be able to examine the brain without sedation in the way. No routine "
                        "neuromuscular blocker; use one for critical hypoxaemia or ARDS."},
         "s": ["erc25"]},
        {"ar": "EEG من اليوم الأول، وعلاج التشنجات لو موجودة.",
         "en": "EEG from day one, and treat seizures if present.",
         "dose": {"ar": "ليفيتيراسيتام أو فالبروات مع التهدئة. مفيش وقاية روتينية، والـEEG بيحدد إذا كانت "
                       "الرجفة تشنجات كهربية.",
                  "en": "Levetiracetam or valproate alongside sedation. No routine prophylaxis, and the EEG "
                        "tells you whether the jerks are electrographic seizures."},
         "s": ["erc25"]},
        {"ar": "السكر ببروتوكول العناية المعتاد.",
         "en": "Glucose by the standard ICU protocol.",
         "dose": {"ar": "نسخة 2025 ماحددتش رقم؛ نسخة 2021 كانت بتقول 7.8–10 ممول/لتر (140–180 مجم/دل) وتجنب "
                       "أقل من 4 (70).",
                  "en": "The 2025 version gives no number; the 2021 version said 7.8-10 mmol/L (140-180 "
                        "mg/dL) and avoiding below 4 (70)."},
         "s": ["erc25", "erc21"]},
        {"ar": "البوتاسيوم: امنع النقص والزيادة.",
         "en": "Potassium: prevent both the low and the high.",
         "dose": {"ar": "الاتنين مرتبطين باضطراب النظم البطيني بعد الإنعاش. ومفيش مضاد اضطراب نظم وقائي "
                       "لمريض مستقر النظم.",
                  "en": "Both are linked to ventricular arrhythmia after ROSC. And no prophylactic "
                        "antiarrhythmic in a patient with a stable rhythm."},
         "s": ["erc25"]},
        {"ar": "المضاد الحيوي: مش وقائي، بس عتبة منخفضة.",
         "en": "Antibiotics: not prophylactic, but a low threshold.",
         "dose": {"ar": "لو فيه أي اشتباه في التهاب رئوي، ابدأ. مفيش مضاد وقائي لكل مريض.",
                  "en": "With any suspicion of pneumonia, start. There is no prophylaxis for everyone."},
         "s": ["erc25"]},
        {"ar": "باقي العناية: قرحة، رأس 30 درجة، تغذية معوية.",
         "en": "The rest of the care: ulcer prophylaxis, head up 30, enteral feeding.",
         "dose": {"ar": "وقاية من قرحة الجهاز الهضمي خصوصًا مع اعتلال التخثر، ورأس السرير 30 درجة، وتغذية "
                       "معوية بكميات صغيرة تزيد بالتحمل.",
                  "en": "Stress ulcer prophylaxis especially with coagulopathy, head up 30 degrees, and "
                        "enteral feeding at low rates increasing as tolerated."},
         "s": ["erc25"]},
        {"ar": "متوقعش النتيجة قبل 72 ساعة، ولو هتتوقع: بأكتر من اختبار.",
         "en": "Do not prognosticate before 72 hours, and when you do: use more than one test.",
         "trig": {"ar": "مريض مش صاحي ومش بينفذ أوامر عند 72 ساعة",
                  "en": "a patient not awake and not obeying commands at 72 hours"},
         "dose": {"ar": "بعد استبعاد التهدئة: فحص + SSEP + EEG + NSE + تصوير. متوقعش نتيجة سيئة من اختبار "
                       "واحد، ومتوقفش علاج على توقع مبكر.",
                  "en": "After sedation is excluded: examination plus SSEP plus EEG plus NSE plus imaging. "
                        "Do not predict a poor outcome from one test, and do not withdraw on an early "
                        "prediction."},
         "s": ["erc25"]},
    ],
    "open": [
        {"ar": "الحرارة اتغيرت بين 2021 و2025: نسخة 2021 كانت بتقول درجة ثابتة بين 32 و36 لمدة 24 ساعة، "
               "ونسخة 2025 بقت بتقول امنع الحمى (37.5 أو أقل) ومتبرّدش روتيني ومتدفّئش مريض انخفاض الحرارة "
               "الخفيف. الدليل اللي ورا التغيير هو TTM2: 33 درجة مقابل الحفاظ على أقل من 37.5، نفس الوفيات "
               "ونفس النتيجة العصبية.",
         "en": "Temperature changed between 2021 and 2025: the 2021 version asked for a constant 32-36 for 24 "
               "hours, while 2025 asks you to prevent fever (37.5 or below), not to cool routinely and not to "
               "rewarm a mildly hypothermic patient. The evidence behind the change is TTM2: 33 degrees versus "
               "keeping under 37.5, with the same mortality and the same neurological outcome."},
        {"ar": "الضغط: 2021 كانت بتقول MAP مش أقل من 65، و2025 بقت بتقول انقباضي فوق 100 أو MAP فوق 60–65. "
               "الرقم اتوسّع لتحت شوية، والهدف الحقيقي هو التروية مش الرقم.",
         "en": "Pressure: 2021 said a MAP of at least 65, while 2025 says systolic above 100 or MAP above "
               "60-65. The number moved slightly down; the real target is perfusion, not the number."},
        {"ar": "السكر: 2021 كانت بتحدد 7.8–10 ممول/لتر، و2025 سابت البروتوكول المعتاد من غير رقم. يعني الرقم "
               "اللي في دماغك من النسخة القديمة مش غلط، بس مش توصية حالية.",
         "en": "Glucose: 2021 specified 7.8-10 mmol/L, while 2025 leaves it to the standard protocol with no "
               "number. The number you remember from the old version is not wrong, it is just no longer a "
               "current recommendation."},
        {"ar": "القسطرة من غير STEMI: 2021 كانت بتوسّع فيها، و2025 بقت تأجّلها بعد الإنعاش خارج المستشفى إلا "
               "لو فيه احتمال عالي لانسداد تاجي. الفرق مهم لأن القسطرة مش مجانية ولا آمنة دايمًا في مريض "
               "غير مستقر.",
         "en": "Angiography without ST elevation: 2021 was liberal, while 2025 delays it after out-of-hospital "
               "arrest unless acute coronary occlusion is likely. The difference matters because angiography "
               "is neither free nor always safe in an unstable patient."},
        {"ar": "التوقع: 2021 كانت بتبدأ عند GCS الحركي 3 أو أقل، و2025 عند أقل من 6 (يعني مش بينفذ أوامر). "
               "النسخة الجديدة بتوسّع دايرة اللي بيتقيّموا، وده بيمنع إنك تسيب مريض ممكن يتحسن من غير تقييم.",
         "en": "Prognostication: 2021 started at a motor score of 3 or less, 2025 at below 6 (not obeying "
               "commands). The new version widens who gets assessed, which stops a patient who might recover "
               "from going unevaluated."},
        {"ar": "الستيرويد: مفيش روتيني في النسختين. فيه دراستين صغيرتين بيدعموا هيدروكورتيزون في مريض عنده "
               "صدمة بعد رجوع النبض، ومحدش بنى عليهم توصية.",
         "en": "Steroids: no routine use in either version. Two small trials support hydrocortisone in the "
               "patient with post-ROSC shock, and nobody has built a recommendation on them."},
    ],
    "srcs": ["erc25", "erc21", "ttm2"],
}
