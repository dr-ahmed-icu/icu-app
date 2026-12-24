# -*- coding: utf-8 -*-
"""Antibiotic duration table (PR_DATA.duration). Read by infection, not by drug."""

DUR = {
    "title": {"ar": "مدة المضاد الحيوي", "en": "Antibiotic duration"},
    "intro": {
        "ar": "المدة بتتحسب من أول يوم مضاد فعّال بيغطي الميكروب، مش من يوم ما الحرارة تنزل، ومش من يوم "
              "الدخول. ودي مدة المضاد، مش مدة السرير: المريض ممكن يخرج ويكمّل بالفم. والقاعدة اللي فوق كل "
              "جدول: لو المصدر مش متضبط، مفيش مدة قصيرة تنفع.",
        "en": "Duration counts from the first effective antibiotic that covers the organism, not from the day "
              "the fever broke and not from admission. It is the antibiotic's duration, not the bed's: the "
              "patient can go home and finish orally. The rule above every table: with the source "
              "uncontrolled, no short course works.",
    },
    "openTag": {"ar": "اللي المصادر مش متفق عليه", "en": "Where the sources disagree"},
    "groups": [
        {
            "h": {"ar": "التنفس", "en": "Respiratory"},
            "rows": [
                {"inf": {"ar": "التهاب رئوي مكتسب من المجتمع", "en": "Community-acquired pneumonia"},
                 "dur": {"ar": "5 أيام", "en": "5 days"},
                 "note": {"ar": "بشرط إنه بقى 48–72 ساعة من غير حرارة، ومفيش أكتر من علامة حيوية مش مستقرة، "
                                "ومفيش مضاد تاني بيتاخد لنفس السبب. الخمسة أيام حد أدنى مش هدف.",
                          "en": "Provided they have been afebrile for 48-72 hours, have no more than one "
                                "unstable vital sign, and are not on a second antibiotic for the same "
                                "reason. Five days is a minimum, not a target."},
                 "s": ["cap19"]},
                {"inf": {"ar": "التهاب رئوي داخل المستشفى وعلى الجهاز (HAP / VAP)",
                         "en": "Hospital-acquired and ventilator-associated pneumonia"},
                 "dur": {"ar": "7 أيام", "en": "7 days"},
                 "note": {"ar": "نفس المدة للاتنين. الطول أو القصر بيتحدد بالرد السريري والأشعة، مش بالرقم "
                                "لوحده.",
                          "en": "The same for both. Longer or shorter is set by the clinical and radiological "
                                "response, not by the number alone."},
                 "s": ["hap16"]},
            ],
        },
        {
            "h": {"ar": "البول", "en": "Urinary"},
            "rows": [
                {"inf": {"ar": "التهاب مثانة بسيط (ستات غير حامل)", "en": "Uncomplicated cystitis"},
                 "dur": {"ar": "3 أيام TMP-SMX أو فلوروكينولون · 5 أيام نيتروفورانتوين · 7 أيام غيرهم",
                         "en": "3 days TMP-SMX or a fluoroquinolone · 5 days nitrofurantoin · 7 days others"},
                 "note": {"ar": "لو فيه حرارة أو ألم جانب أو قيء، مش التهاب مثانة: دي عدوى أعلى.",
                          "en": "With fever, flank pain or vomiting it is not cystitis: that is upper tract "
                                "disease."},
                 "s": ["uti10"]},
                {"inf": {"ar": "التهاب كلوي أو عدوى بول معقدة", "en": "Pyelonephritis or complicated UTI"},
                 "dur": {"ar": "5–7 أيام فلوروكينولون · 7 أيام غير فلوروكينولون",
                         "en": "5-7 days fluoroquinolone · 7 days non-fluoroquinolone"},
                 "note": {"ar": "لو مستجيب سريريًا على مضاد فعّال. الـ14 يوم القديمة بقت مش لازمة في الأغلب، "
                                "وقصّر أكتر لو فيه تحسن سريع وsource اتضبط.",
                          "en": "If responding clinically to an effective agent. The old 14 days is usually "
                                "no longer needed, and shorter still is reasonable with rapid improvement and "
                                "source control."},
                 "s": ["cuti25", "uti10"]},
                {"inf": {"ar": "عدوى بول مرتبطة بسطرة", "en": "Catheter-associated UTI"},
                 "dur": {"ar": "7 أيام · 10–14 لو الرد متأخر", "en": "7 days · 10-14 if the response is slow"},
                 "note": {"ar": "وغيّر القسطرة أو شيلها لو عليها أسبوعين أو أكتر. من غير كده المضاد مش "
                                "هيخلص المشكلة.",
                          "en": "Change or remove the catheter if it has been in for two weeks or more. "
                                "Without that, the antibiotic will not finish the job."},
                 "s": ["cauti09"]},
            ],
        },
        {
            "h": {"ar": "البطن", "en": "Intra-abdominal"},
            "rows": [
                {"inf": {"ar": "عدوى داخل البطن بعد ضبط المصدر", "en": "Intra-abdominal infection after source control"},
                 "dur": {"ar": "4 أيام", "en": "4 days"},
                 "note": {"ar": "لو المصدر اتضبط كفاية (تجربة STOP-IT: 4 أيام زي 8). لو المصدر مش متضبط، "
                                "المدة بتطول ومش ليها رقم في الدليل.",
                          "en": "If source control is adequate (the STOP-IT trial: 4 days equals 8). With "
                                "inadequate source control the course lengthens and the guideline gives no "
                                "number."},
                 "s": ["iai24"]},
            ],
        },
        {
            "h": {"ar": "الجلد والأنسجة", "en": "Skin and soft tissue"},
            "rows": [
                {"inf": {"ar": "التهاب نسيج خلوي (cellulitis)", "en": "Cellulitis"},
                 "dur": {"ar": "5 أيام", "en": "5 days"},
                 "note": {"ar": "تطول لو لسه مش بيتحسن بعد 5 أيام. وارفع الرجل وعلّم حدود الاحمرار عشان "
                                "تعرف إذا كان بيزيد ولا ثابت.",
                          "en": "Extend if it has not improved by 5 days. Elevate the limb and mark the "
                                "border of the redness so you can tell whether it is spreading."},
                 "s": ["ssti14"]},
                {"inf": {"ar": "قدم سكري: عدوى أنسجة لينة", "en": "Diabetic foot: soft tissue infection"},
                 "dur": {"ar": "1–2 أسبوع", "en": "1-2 weeks"},
                 "note": {"ar": "أطول لو العدوى واسعة أو بتستجيب ببطء أو فيه نقص تروية شديد. ولو فيه عظم "
                                "مكشوف، دي حكاية تانية.",
                          "en": "Longer if the infection is extensive, slow to respond, or there is severe "
                                "peripheral arterial disease. With exposed bone, that is a different story."},
                 "s": ["dfi23"]},
                {"inf": {"ar": "التهاب لفافة نخري (necrotizing fasciitis)", "en": "Necrotizing fasciitis"},
                 "dur": {"ar": "مفيش رقم ثابت", "en": "No fixed number"},
                 "note": {"ar": "المضاد مكمّل للجراحة، مش بديل عنها. كمّل لحد ما مفيش جراحة تنضيف تانية "
                                "والعلامات بتتحسن. القصر هنا خطر.",
                          "en": "The antibiotic is an adjunct to surgery, not a substitute. Continue until no "
                                "further debridement is needed and the signs are improving. Shortening here "
                                "is dangerous."},
                 "s": ["ssti14"]},
            ],
        },
        {
            "h": {"ar": "الدم والقلب", "en": "Blood and heart"},
            "rows": [
                {"inf": {"ar": "بكتيريا المكور العنقودي الذهبي في الدم (S. aureus bacteraemia)",
                         "en": "Staphylococcus aureus bacteraemia"},
                 "dur": {"ar": "أسبوعين على الأقل (غير معقدة) · 4–6 أسابيع (معقدة)",
                         "en": "At least 2 weeks (uncomplicated) · 4-6 weeks (complicated)"},
                 "note": {"ar": "معقدة يعني: جهاز مزروع، أو مصدر مش متشال، أو حمى مستمرة، أو بؤر بعيدة. "
                                "واسأل دايمًا: فيه إيه جوه المريض بيتشال؟",
                          "en": "Complicated means an implanted device, a source not removed, persistent "
                                "fever, or distant foci. Always ask: what inside this patient has to come out?"},
                 "s": ["mrsa11"]},
                {"inf": {"ar": "التهاب شغاف القلب", "en": "Infective endocarditis"},
                 "dur": {"ar": "4 أسابيع (صمام طبيعي) · 6 أسابيع (صمام صناعي)",
                         "en": "4 weeks (native valve) · 6 weeks (prosthetic valve)"},
                 "note": {"ar": "المدة بتتحسب من أول يوم للعلاج الفعّال، ومش بتتقصّر عشان الحرارة نزلت. "
                                "بعض الميكروبات (زي المكورات المعوية) بتحتاج مدة أطول.",
                          "en": "Counted from the first day of effective therapy, and not shortened because "
                                "the fever settled. Some organisms, enterococci for one, need longer."},
                 "s": ["ie15"]},
            ],
        },
        {
            "h": {"ar": "المخ والسحايا", "en": "Brain and meninges"},
            "rows": [
                {"inf": {"ar": "التهاب سحايا بكتيري", "en": "Bacterial meningitis"},
                 "dur": {"ar": "مكور رئوي 10–14 · سحائي 5–7 · هييموفيلس 7–10 · ليستيريا 21 يوم",
                         "en": "Pneumococcus 10-14 · meningococcus 5-7 · H. influenzae 7-10 · Listeria 21 days"},
                 "note": {"ar": "المدة حسب الميكروب، وممكن تتغير حسب الرد السريري. والليستيريا هي اللي "
                                "بتنسى: 21 يوم مش أسبوعين.",
                          "en": "Duration follows the organism and may change with the clinical response. "
                                "Listeria is the one people forget: 21 days, not two weeks."},
                 "s": ["who25"]},
            ],
        },
        {
            "h": {"ar": "حاجات خاصة", "en": "Special situations"},
            "rows": [
                {"inf": {"ar": "عدوى المطثية العسيرة (C. difficile)", "en": "Clostridioides difficile infection"},
                 "dur": {"ar": "10 أيام", "en": "10 days"},
                 "note": {"ar": "فانكومايسين بالفم 125 مجم 4 مرات يوميًا، أو فيداكسوميسين 200 مجم مرتين. "
                                "مش مدة أطول لمجرد إن الإسهال لسه موجود.",
                          "en": "Oral vancomycin 125 mg four times daily, or fidaxomicin 200 mg twice daily. "
                                "Not a longer course just because the diarrhoea is still there."},
                 "s": ["cdi17"]},
                {"inf": {"ar": "حمى عوز المناعة (neutropenic fever)", "en": "Febrile neutropenia"},
                 "dur": {"ar": "لحد ما ANC ≥500 ومن غير حرارة 48 ساعة",
                         "en": "Until ANC ≥500 and afebrile for 48 hours"},
                 "note": {"ar": "لو فيه بؤرة موثقة، المدة بتحكمها البؤرة والميكروب مش العدلات لوحدها.",
                          "en": "With a documented focus, the focus and the organism drive the duration, not "
                                "the neutrophil count alone."},
                 "s": ["fn10"]},
                {"inf": {"ar": "سيبسس وصدمة إنتانية", "en": "Sepsis and septic shock"},
                 "dur": {"ar": "أقصر أفضل، مع مراجعة يومية", "en": "Shorter is better, with daily review"},
                 "note": {"ar": "SSC 2021: راجع كل يوم وقصّر لما تقدر، خصوصًا بعد ضبط المصدر. مفيش مدة "
                                "ثابتة للكل.",
                          "en": "SSC 2021: reassess daily and shorten when you can, especially after source "
                                "control. There is no fixed duration for everyone."},
                 "s": ["ssc21"]},
            ],
        },
    ],
    "open": [
        {"ar": "البطن: SIS 2024 بتقول مش أكتر من 4 أيام بعد ضبط المصدر، والنسخة اللي قبلها (2017) كانت "
               "بتقول 4–7. الفرق مش كبير، واللي بيفرق فعلًا هو إذا كان المصدر اتضبط ولا لأ.",
         "en": "Abdomen: SIS 2024 says no more than 4 days after adequate source control, while the 2017 "
               "version said 4-7. The gap is small; what actually matters is whether the source was "
               "controlled."},
        {"ar": "البول: دليل 2025 بيقول 5–7 أيام للفلوروكينولون و7 لغير الفلوروكينولون، ودليل 2010 كان "
               "بيقول 14 يوم لغير الفلوروكينولون. الجديد هو اللي بيتعمل بيه.",
         "en": "Urine: the 2025 guideline says 5-7 days for a fluoroquinolone and 7 for a non-fluoroquinolone, "
               "while the 2010 guideline said 14 days for non-fluoroquinolones. The newer one is what you "
               "work to."},
        {"ar": "فيه حالات الدليل مابيديش فيها رقم خالص: الإمبيما، والالتهاب الرئوي بالشفط، والتهاب اللفافة "
               "النخري. المدة فيها بتتحكم بالتحسن السريري والتصوير وضبط المصدر، ومش هتلاقي رقم تمسك فيه.",
         "en": "Some conditions carry no number at all in the guidelines: empyema, aspiration pneumonia and "
               "necrotizing fasciitis. Duration there follows clinical and radiological improvement and "
               "source control, and you will not find a number to hold on to."},
        {"ar": "القصر مش أأمن دايمًا. الحالات اللي فيها المدة القصيرة خطر: خراج مش متصرف، بكتيريا في الدم، "
               "التهاب شغاف، التهاب عظم، ومريض مثبط مناعة. دي الحالات اللي بتتكلم فيها عن أسابيع مش أيام.",
         "en": "Shorter is not always safer. Where a short course is dangerous: an undrained abscess, "
               "bacteraemia, endocarditis, osteomyelitis, and the immunosuppressed patient. Those are the "
               "cases where you are talking weeks, not days."},
    ],
    "srcs": ["cap19", "hap16", "uti10", "cuti25", "cauti09", "iai24", "ssti14", "dfi23", "mrsa11", "ie15",
             "who25", "cdi17", "fn10", "ssc21"],
}
