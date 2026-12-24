# -*- coding: utf-8 -*-
"""Organophosphate poisoning page ("op"). Sections first, steps appended below."""

OP = {
    "id": "op",
    "ar": "التسمم بالمركبات الفوسفورية العضوية",
    "en": "Organophosphate poisoning",
    "when": {
        "ar": "مريض لمس أو شرب مبيد حشري، وجاله عرق غزير وحدقة ضيقة وتزبيح في الصدر. الشكل الكامل: "
              "حدقة ضيقة، عرق، إفرازات، ضيق نفس، ترجيع، ويمكن غيبوبة. ريحة المبيد أو الكيروسين في النفس "
              "بتقوّي الشك، ومش شرط تكون موجودة.",
        "en": "A patient who touched or drank an insecticide, with drenching sweat, pinpoint pupils and a "
              "wet chest. The full picture: pinpoint pupils, sweating, secretions, breathlessness, "
              "vomiting, and possibly coma. The smell of pesticide or kerosene on the breath supports "
              "it, and is not required.",
    },
    "sections": [
        {
            "h": {"ar": "السبب، إيه اللي بيحصل جوه", "en": "The cause, what is happening inside"},
            "rows": [
                {"k": {"ar": "الإنزيم", "en": "The enzyme"},
                 "ar": "المبيد بيثبّط إنزيم الأسيتيل كولين إستراز في المشابك وعلى كرات الدم الحمراء، "
                       "والبيوتيريل كولين إستراز في البلازما. الإنزيم ده اللي بيكسّر الأسيتيل كولين بعد ما "
                       "يوصّل الرسالة. لما يتثبّط، الأسيتيل كولين بيتجمّع، والمستقبلات في الجهاز العصبي "
                       "اللاإرادي والمخ ووصلة العضلة بتفضل مشتغلة.",
                 "en": "The pesticide inhibits acetylcholinesterase in synapses and on red cells, and "
                       "butyrylcholinesterase in plasma. That enzyme breaks acetylcholine down once the "
                       "signal has been delivered. When it is inhibited, acetylcholine accumulates and "
                       "the receptors of the autonomic nervous system, the brain and the neuromuscular "
                       "junction stay switched on.",
                 "s": ["edd08"]},
                {"k": {"ar": "التعتيق", "en": "Ageing"},
                 "ar": "الرابطة بين المبيد والإنزيم بتقوى مع الوقت لحد ما تبقى مش قابلة للفك (التعتيق). "
                       "بعدها الأوكسيم مش بينفع، والإنزيم مش بيرجع غير بكرات دم جديدة. عشان كده الأوكسيم "
                       "بيتأخر كل ما الوقت يعدّي، وسرعة التعتيق بتختلف من مبيد للتاني (الباراثيون بيعتق في "
                       "دقايق).",
                 "en": "The bond between pesticide and enzyme strengthens with time until it cannot be "
                       "broken (ageing). After that the oxime cannot work, and the enzyme only returns "
                       "with new red cells. So the oxime is lost with delay, and the speed of ageing "
                       "differs between pesticides (parathion ages within minutes).",
                 "s": ["edd08", "epa13"]},
                {"k": {"ar": "ليه الضعف مش بيستجيب للأتروبين", "en": "Why atropine does not fix the weakness"},
                 "ar": "الأتروبين بيقفل مستقبلات المسكارين بس: الإفرازات، التزبيح، بطء القلب. مش بيعمل "
                       "حاجة للمستقبلات النيكوتينية في العضلة، فالضعف والرجفة وضعف عضلات التنفس مش "
                       "بيتحلّوا بالأتروبين، ومحتاجين أوكسيم ودعم تنفسي.",
                 "en": "Atropine blocks muscarinic receptors only: secretions, bronchospasm, bradycardia. "
                       "It does nothing at the nicotinic receptors of muscle, so fasciculations, weakness "
                       "and weakness of the breathing muscles do not respond to atropine. They need an "
                       "oxime and respiratory support.",
                 "s": ["epa13", "edd08"]},
            ],
        },
        {
            "h": {"ar": "الأعراض والعلامات", "en": "Symptoms and signs"},
            "rows": [
                {"k": {"ar": "مسكارين", "en": "Muscarinic"},
                 "ar": "حدقة ضيقة (pinpoint)، عرق غزير، إفرازات لعاب وأنف، تزبيح وصفير في الصدر، "
                       "بطء القلب، ترجيع ومغص وإسهال، تبول لا إرادي، ودموع.",
                 "en": "Pinpoint pupils, drenching sweat, salivation and a runny nose, bronchorrhoea and "
                       "wheeze, bradycardia, vomiting, colic and diarrhoea, urinary incontinence, and tears.",
                 "s": ["edd08"]},
                {"k": {"ar": "نيكوتين", "en": "Nicotinic"},
                 "ar": "رجفة تحت الجلد (fasciculations)، ضعف عضلي، ضعف عضلات التنفس، ويمكن ارتفاع ضغط "
                       "وسرعة قلب من تحفيز النيكوتين في العقدة.",
                 "en": "Fasciculations, muscle weakness, weakness of the muscles of breathing, and "
                       "sometimes hypertension and tachycardia from nicotinic ganglion stimulation.",
                 "s": ["edd08", "epa13"]},
                {"k": {"ar": "المخ", "en": "Central"},
                 "ar": "هياج وتشوش، نعاس، غيبوبة، وتشنجات. التشنجات أقل شيوعًا في التسمم بالمبيدات "
                       "العادية، وأكتر في غازات الأعصاب.",
                 "en": "Agitation and confusion, drowsiness, coma, and seizures. Seizures are less common "
                       "with ordinary pesticides and more common with nerve agents.",
                 "s": ["edd08"]},
                {"k": {"ar": "الصورة الشديدة", "en": "The severe picture"},
                 "ar": "حدقة ضيقة + عرق غزير + وعي منخفض + تنفس وحش. الرقم اللي بيحكم على الشدة هو التنفس "
                       "والإفرازات، مش حجم الجرعة اللي بلعها.",
                 "en": "Pinpoint pupils, drenching sweat, depressed consciousness and poor breathing. "
                       "Severity is judged by the breathing and the secretions, not by how much was swallowed.",
                 "s": ["edd08"]},
                {"k": {"ar": "الفرق عن الكاربامات", "en": "Versus carbamates"},
                 "ar": "تسمم الكاربامات شكله زي الفوسفورية بالظبط، والفرق مش في الإيد. الفرق إن الرابطة "
                       "بتفك لوحدها أسرع، والدليل بيوصي بالأوكسيم لكل مريض محتاج أتروبين من غير تفريق، "
                       "عشان ما تضيّعش وقت في تشخيص تفريقي مش هيغيّر أول دقيقة.",
                 "en": "Carbamate poisoning looks identical at the bedside. The difference is that the "
                       "bond breaks on its own, faster; the guidance recommends an oxime for every patient "
                       "who needs atropine rather than spend the first minutes on a differential that will "
                       "not change them.",
                 "s": ["who08", "edd08"]},
            ],
        },
        {
            "h": {"ar": "اللي ممكن يحصل للمريض", "en": "What can happen to him"},
            "rows": [
                {"k": {"ar": "فشل تنفسي", "en": "Respiratory failure"},
                 "ar": "السبب الأول للوفاة: إفرازات وصفير بيسدّوا المجرى الهوائي، وضعف عضلات التنفس. "
                       "المريض ممكن يبقى واعي وبيرفض التنبيب وهو بينزل.",
                 "en": "The leading cause of death: secretions and bronchospasm blocking the airway, plus "
                       "weakness of the breathing muscles. A patient can be awake and refuse intubation "
                       "while he is going down.",
                 "s": ["edd08"]},
                {"k": {"ar": "المتلازمة الوسطى", "en": "Intermediate syndrome"},
                 "ar": "بعد ما يبان إنه استقر وبقى واعي، بيدخل فجأة في فشل تنفسي محيطي: ضعف في عضلات "
                       "الرقبة والتنفس. دي من أهم أسباب الوفاة في مريض اتظبط في الاستقبال. علّم نفسك تسأله "
                       "يرفع راسه من المخدة، وقيس التايدال كل 4 ساعات.",
                 "en": "After he seems to have stabilised and is awake, he can suddenly develop peripheral "
                       "respiratory failure: weakness of the neck and breathing muscles. It is a major "
                       "cause of death in patients who were stabilised on arrival. Teach yourself to ask "
                       "him to lift his head off the bed, and check tidal volume every 4 hours.",
                 "s": ["edd08"]},
                {"k": {"ar": "شفط وعدوى", "en": "Aspiration and infection"},
                 "ar": "شفط إفرازات أو ترجيع، والتهاب رئة. وضع المريض على جنبه الشمال وراسه واطي بيقلل "
                       "الخطر، والتنبيب المبكر بيحمي أكتر.",
                 "en": "Aspiration of secretions or vomit, and pneumonia. Left lateral position with the "
                       "head low reduces the risk, and early intubation protects more.",
                 "s": ["edd08"]},
                {"k": {"ar": "رجوع الأعراض", "en": "Recurrence"},
                 "ar": "المبيدات الدهنية بتتخزن في الدهون وتطلع تاني، فالأعراض بترجع بعد أيام أو أسابيع. "
                       "ده مش فشل في العلاج، ده طبيعة الدوا.",
                 "en": "Fat-soluble pesticides are stored in fat and released again, so cholinergic "
                       "features come back days to weeks later. That is not treatment failure, it is the "
                       "behaviour of the compound.",
                 "s": ["edd08"]},
            ],
        },
        {
            "h": {"ar": "التشخيص والتحاليل", "en": "Diagnosis and tests"},
            "rows": [
                {"k": {"ar": "التشخيص سريري", "en": "Clinical diagnosis"},
                 "ar": "التشخيص من الشكل والريحة والتاريخ. متستناش تحليل إنزيم الكولين إستراز عشان تبدأ "
                       "أتروبين؛ النتيجة بتيجي بعد ما تكون خلصت.",
                 "en": "The diagnosis is the picture, the smell and the history. Do not wait for a "
                       "cholinesterase result before giving atropine; the result arrives after you have "
                       "already finished.",
                 "s": ["edd08"]},
                {"k": {"ar": "الإنزيم", "en": "The enzyme"},
                 "ar": "البيوتيريل كولين إستراز في البلازما بيثبت التعرض، ومش بيقول الشدة. أسيتيل كولين "
                       "إستراز كرات الدم بيمشي مع الشدة واحتياج الأتروبين، بس لازم تتبّرّد وتتخفّف فورًا "
                       "وإلا الرقم مش صحيح.",
                 "en": "Plasma butyrylcholinesterase confirms exposure and does not grade severity. "
                       "Red-cell acetylcholinesterase tracks severity and atropine need, but the sample "
                       "must be diluted and cooled immediately or the number is wrong.",
                 "s": ["edd08"]},
                {"k": {"ar": "التحاليل اللي بتغيّر قرار", "en": "Tests that change a decision"},
                 "ar": "غازات دم، بوتاسيوم وصوديوم، سكر، كرياتينين، وإنزيمات كبد، ورسم قلب، وأشعة صدر. "
                       "المبيدات بتعمل حاجات تانية غير الكولين إستراز: نقص بوتاسيوم، حمضية، وتأثير مباشر "
                       "على عضلة القلب.",
                 "en": "Blood gas, potassium and sodium, glucose, creatinine, liver enzymes, ECG and chest "
                       "X-ray. Pesticides do other things besides inhibiting cholinesterase: hypokalaemia, "
                       "acidosis, and a direct effect on the myocardium.",
                 "s": ["edd08", "sp23"]},
                {"k": {"ar": "احتفظ بالعلبة", "en": "Keep the container"},
                 "ar": "لو العلبة أو اسم المبيد موجود، خدها واقرأها. الاسم بيقول لك سرعة التعتيق واستجابة "
                       "الأوكسيم، وممكن يغيّر الخطة.",
                 "en": "If the container or the pesticide name is available, take it and read it. The name "
                       "tells you the speed of ageing and the likely oxime response, and can change the plan.",
                 "s": ["edd08"]},
            ],
        },
    ],
    "steps": [
        {"ar": "اقفل التعرض الأول: متلمسوش بإيدك، والبس قفاز ومريول ونظارة.",
         "en": "Stop the exposure first: do not touch him bare-handed, and put on gloves, a gown and eye protection.",
         "dose": {"ar": "اقلع الهدوم كلها وحطها في كيس مقفول، واغسل الجلد والشعر بمية وصابون، واغسل العين بمية جارية 10–15 دقيقة. المريض نفسه مصدر تسمم لكل اللي حواليه، ومريضين كتير بيتسمموا من إهمال الخطوة دي.",
                  "en": "Remove all his clothes into a sealed bag, wash skin and hair with soap and water, and irrigate the eyes with running water for 10-15 minutes. The patient himself is a poisoning source for everyone around him, and staff have been poisoned by skipping this step."},
         "s": ["who08", "epa13"]},
        {"ar": "المجرى الهوائي والأكسجين قبل أي دوا: شفط، أوكسجين عالي، وعلى جنبه الشمال وراسه واطي.",
         "en": "Airway and oxygen before any drug: suction, high-flow oxygen, left lateral with the head low.",
         "dose": {"ar": "نضّف الإفرازات بالشفط، وأكسجين عالي التدفق، ونبّب لو الإفرازات أو التنفس مش مأمّنين. لو هتنبّب: بلاش سكسينيل كولين — الشلل بيطول لأنه بيتكسّر بنفس الإنزيم المثبّط؛ استخدم روكورونيوم أو فيكورونيوم.",
                  "en": "Clear secretions by suction, give high-flow oxygen, and intubate if secretions or breathing are not safe. If you intubate: avoid suxamethonium, because its breakdown uses the same inhibited enzyme and the paralysis is prolonged; use rocuronium or vecuronium."},
         "s": ["edd08", "who08"]},
        {"ar": "أتروبين بالتحميل: ابدأ بجرعة، وقيس، وضاعف. مفيش سقف للجرعة.",
         "en": "Atropine by loading: start, reassess, double. There is no ceiling.",
         "dose": {"ar": "1–3 مجم وريد بلعة (WHO: 1.2–3 مجم). سجّل النبض والضغط والحدقة والعرق وصوت الصدر، وراجع بعد 5 دقايق: لو مفيش تحسّن ضاعف الجرعة، وكرّر كل 5 دقايق لحد ما الصدر يبقى نضيف، والنبض فوق 80، والضغط الانقباضي فوق 80، والعرق يقف. بيسحب من غير حد أقصى — مريض ممكن ياخد عشرات المليجرامات. الحدقة مش مقياس، وسرعة القلب مش مانع.",
                  "en": "1-3 mg IV bolus (WHO: 1.2-3 mg). Record pulse, blood pressure, pupils, sweat and chest sounds, and review after 5 minutes: if nothing has improved, double the dose, and repeat every 5 minutes until the chest is clear, the pulse is above 80, systolic pressure is above 80, and sweating stops. There is no maximum: a patient may take tens of milligrams. The pupils are not an endpoint, and tachycardia is not a contraindication."},
         "s": ["edd08", "who08", "epa13"]},
        {"ar": "بعد ما يستقر: أتروبين تسريب، بجرعة محسوبة من اللي وصّلك.",
         "en": "Once he is stable: an atropine infusion, dosed from what got you there.",
         "dose": {"ar": "10–20% من إجمالي الجرعة اللي ثبّتت المريض، كل ساعة. زيادة الأتروبين علامتها: هياج، حرارة، بطن ساكت، احتباس بول — وقّف التسريب واستنى 30–60 دقيقة وابدأ أقل. نقصه علامته: رجوع الإفرازات والتزبيح.",
                  "en": "10-20% of the total dose that stabilised him, every hour. Too much atropine shows as agitation, fever, an absent bowel sound and urinary retention: stop the infusion, wait 30-60 minutes, restart lower. Too little shows as secretions and wheeze coming back."},
         "s": ["edd08"]},
        {"ar": "أوكسيم لكل مريض محتاج أتروبين — بس مش بلعة سريعة.",
         "en": "An oxime for every patient who needs atropine, but never as a fast bolus.",
         "dose": {"ar": "براليدوكسيم كلوريد 1–2 جم وريد على 20–30 دقيقة (إيدلستون: 2 جم)، وبعدها 500 مجم/ساعة (إيدلستون: 0.5–1 جم/ساعة) لحد ما الأتروبين يبقى مش محتاج لـ12–24 ساعة والمريض يتنزّه. البلعة السريعة بتعمل ترجيع وشفط وضربات قلب سريعة.",
                  "en": "Pralidoxime chloride 1-2 g IV over 20-30 minutes (Eddleston: 2 g), then 500 mg/hour (Eddleston: 0.5-1 g/hour) until atropine has not been needed for 12-24 hours and the patient is extubated. A rapid bolus causes vomiting, aspiration and tachycardia."},
         "s": ["who08", "edd08"]},
        {"ar": "لو اتشنج: بنزوديازيبين، بجرعة الحالة الصرعية. ومفيش ديازيبام وقائي.",
         "en": "If he seizes: a benzodiazepine at status-epilepticus doses. And no prophylactic diazepam.",
         "dose": {"ar": "لورازيبام 0.1 مجم/كجم وريد لحد 4 مجم، أو ديازيبام 10 مجم وريد. الدليل مش بيدّي ديازيبام لكل مريض عشان يمنع التشنج؛ بيقول إن التشنجات مش شائعة في مريض أكسجينه كويس.",
                  "en": "Lorazepam 0.1 mg/kg IV up to 4 mg, or diazepam 10 mg IV. The guidance does not give diazepam to every patient to prevent seizures; it notes that seizures are uncommon in a well-oxygenated patient."},
         "s": ["se25", "edd08"]},
        {"ar": "قرار التنبيب بأرقام، مش بإحساسك.",
         "en": "The decision to intubate is made on numbers, not on a feeling.",
         "trig": {"ar": "التنفس بيوحش أو الضعف بيزيد", "en": "breathing is worsening or the weakness is progressing"},
         "dose": {"ar": "نبّب لو: التايدال أقل من 5 مل/كجم، أو السعة الحيوية أقل من 15 مل/كجم، أو فيه وقفات نفس، أو PaO2 أقل من 8 كيلوباسكال على FiO2 فوق 60%. وفي المريض الواعي: خليه يرفع راسه من المخدة وهو مقاوم، أي ضعف يعني خطر فشل تنفسي محيطي — قيس التايدال كل 4 ساعات.",
                  "en": "Intubate if: tidal volume is under 5 mL/kg, vital capacity under 15 mL/kg, there are apnoeic spells, or PaO2 is under 8 kPa on FiO2 above 60%. In the conscious patient: ask him to lift his head off the bed against pressure; any weakness means he is at risk of peripheral respiratory failure, so check tidal volume every 4 hours."},
         "s": ["edd08"]},
        {"ar": "الضغط والكلى: أرقام واضحة، ومتسيبش الضغط ينزل.",
         "en": "Pressure and kidneys: clear numbers, and do not let the pressure fall.",
         "dose": {"ar": "الهدف ضغط انقباضي فوق 80، وبول فوق 0.5 مل/كجم/ساعة. سوايل وريد، ولو الضغط فضل واطي: نورإبينفرين. دور الأتروبين مقابل الرافعات في الضغط الواطي مش محسوم في الدليل.",
                  "en": "Target a systolic pressure above 80 and urine above 0.5 mL/kg/hour. Give intravenous fluid, and if the pressure stays low, norepinephrine. The guideline notes the value of vasopressors versus more atropine in severe hypotension is not settled."},
         "s": ["edd08"]},
        {"ar": "تنضيف المعدة: آخر حاجة، وبعد ما المريض يبقى متظبط.",
         "en": "Gut decontamination: last, and only after the patient is stabilised.",
         "trig": {"ar": "بلع المبيد من أقل من ساعة والمجرى الهوائي مأمّن", "en": "the pesticide was swallowed under an hour ago and the airway is protected"},
         "dose": {"ar": "فحم نشط جرعة واحدة لو المجرى الهوائي مأمّن ومفيش مانع. مفيش دليل إن أي طريقة تنضيف بتغيّر النتيجة، والترجيع القسري والغسيل لمريض غير واعي خطرهم أكبر من فايدتهم.",
                  "en": "A single dose of activated charcoal if the airway is protected and there is no contraindication. No form of decontamination has been shown to change outcome, and forced emesis or lavage in an unconscious patient does more harm than good."},
         "s": ["who08", "edd08"]},
        {"ar": "الهياج: بنزوديازيبين، ومفيش تقييد بالحبال.",
         "en": "Agitation: a benzodiazepine, and no physical restraint.",
         "dose": {"ar": "راجع جرعة الأتروبين الأول (الزيادة بتعمل هياج)، وبعدها سكّن ببنزوديازيبين. تقييد مريض في جو حر بيسبب ارتفاع حرارة شديد، والأتروبين بيمنع التعرق فيزيدها.",
                  "en": "Review the atropine dose first (too much causes agitation), then sedate with a benzodiazepine. Restraining a patient in a hot room causes severe hyperthermia, and atropine makes it worse by blocking sweating."},
         "s": ["edd08"]},
        {"ar": "متى تسيبه يطلع من العناية: بعد 48 ساعة على الأقل، وبعد ما تتأكد إن مفيش ضعف.",
         "en": "When he can leave critical care: at least 48 hours, and only once you have excluded weakness.",
         "dose": {"ar": "مراقبة في العناية 48 ساعة على الأقل، لأن المتلازمة الوسطى والرجوع بيحصلوا بعد الاستقرار. مريض فضل من غير أعراض 12 ساعة ممكن يتنقل، بس القرار بالفحص مش بالساعة.",
                  "en": "Critical-care observation for at least 48 hours, because the intermediate syndrome and recurrence both happen after apparent stabilisation. A patient who has stayed symptom-free for 12 hours can be stepped down, but the decision is the examination, not the clock."},
         "s": ["sp23", "edd08"]},
    ],
    "open": [
        {"ar": "نظام الأتروبين مش محسوم: مفيش تجربة عشوائية بتقارن أنظمة التحميل، ومراجعة 2004 لقت أكتر من 30 نظام مختلف. الأرقام هنا هي أرقام إيدلستون وWHO وEPA، والاتنين مختلفين في الفاصل الزمني (5 دقايق مقابل 5–10).",
         "en": "The atropine regimen is not settled: no randomised trial compares loading regimens, and a 2004 review found more than 30 different ones. The numbers here are Eddleston's, WHO's and EPA's, and they differ on the interval (5 minutes versus 5-10)."},
        {"ar": "فايدة الأوكسيم متغيرة بالمبيد: الباراثيون والكينالوفوس (داي إيثيل) بيتفكوا كويس، والداي ميثيل زي المونوكروتوفوس بيستجيب ضعيف، والبروفينوفوس (S-alkyl) مش بيستجيب خالص. WHO بتوصي بيه لكل مريض محتاج أتروبين، وإيدلستون بيقول الأدلة محدودة.",
         "en": "Oxime benefit varies with the pesticide: parathion and quinalphos (diethyl) are reactivated well, dimethyl compounds such as monocrotophos respond poorly, and profenofos (S-alkyl) not at all. WHO recommends an oxime for everyone needing atropine; Eddleston describes the evidence as limited."},
        {"ar": "الماغنيسيوم: دراسات صغيرة بتقول فيه فايدة، وإيدلستون بيطلب تجارب أكبر قبل ما يبقى توصية. مش في الخطوات هنا.",
         "en": "Magnesium: small studies suggest benefit, and Eddleston asks for much larger trials before it becomes a recommendation. It is not one of the steps here."},
        {"ar": "تحليل الإنزيم مش بيغيّر أول ساعة: نتيجته بتيجي بعد القرار، والفرق بين الكاربامات والفوسفورية مش بتشوفه في العيادة.",
         "en": "The cholinesterase assay does not change the first hour: the result arrives after the decision, and the bedside cannot tell a carbamate from an organophosphate."},
    ],
    "srcs": ["edd08", "who08", "epa13", "sp23", "se25"],
}
