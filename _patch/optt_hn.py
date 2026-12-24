# -*- coding: utf-8 -*-
"""Hyponatraemia page ("hn"). Sections first, steps appended below."""

HN = {
    "id": "hn",
    "ar": "نقص الصوديوم (Hyponatraemia)",
    "en": "Hyponatraemia",
    "when": {
        "ar": "صوديوم أقل من 135. أول سؤالين قبل أي علاج: هو صوديوم حقيقي ولا كاذب؟ وبعدها: المريض عنده "
              "أعراض ولا لأ، ونقص الصوديوم حاد ولا مزمن؟ الإجابتين دول هما اللي بيحددوا إذا كنت هتحقن "
              "هايبرتونيك، وبأي سرعة.",
        "en": "A sodium under 135. Two questions come before any treatment: is this a real sodium or a "
              "spurious one, and then: does the patient have symptoms, and is the low sodium acute or "
              "chronic? Those two answers decide whether you give hypertonic saline, and how fast.",
    },
    "sections": [
        {
            "h": {"ar": "حقيقي ولا كاذب: الأسموزالية الأول", "en": "True or spurious: osmolality first"},
            "rows": [
                {"k": {"ar": "أسرع طريق", "en": "The fastest route"},
                 "ar": "قارن الأسمولية المقاسة بالمحسوبة، وشوف صوديوم غازات الدم. الاتنين بيقولوا لك في "
                       "دقايق إذا كان الرقم بتاع المعمل هو المشكلة ولا المريض هو المشكلة.",
                 "en": "Compare the measured osmolality with the calculated one, and look at the sodium "
                       "on the blood gas. Between them they tell you in minutes whether the problem is the "
                       "laboratory number or the patient.",
                 "s": ["pseudo23", "ese14"]},
                {"k": {"ar": "احسب", "en": "Calculate"},
                 "ar": "الأسمولية المحسوبة = 2 × الصوديوم + الجلكوز ÷ 18 + اليوريا ÷ 2.8 (الجلكوز واليوريا "
                       "بالمجم/دل). حاسبة «أسمولية الدم والفجوة الأسمولية» في التطبيق بتحسبها وبتحسب "
                       "الفجوة معاها، فمتكرّرهاش بإيدك.",
                 "en": "Calculated osmolality = 2 x sodium + glucose / 18 + urea / 2.8 (glucose and urea "
                       "in mg/dL). The app's «أسمولية الدم والفجوة الأسمولية» calculator does it and gives "
                       "you the gap with it, so do not do it by hand.",
                 "s": ["pseudo23"]},
                {"k": {"ar": "مقاسة طبيعية وصوديوم واطي", "en": "Normal measured, low sodium"},
                 "ar": "الأسمولية المقاسة في الطبيعي (275–295) والصوديوم واطي في المعمل: ده مش نقص صوديوم "
                       "حقيقي. الفجوة بين المقاسة والمحسوبة بتطلع كبيرة — ممكن توصل لعشرات زي 40 — لأن "
                       "الدهون أو البروتين واخدين حيز من حجم العينة، والجهاز بيخفف العينة قبل ما يقيس، "
                       "فبيقرأ الصوديوم في حجم أكبر من اللي فيه الصوديوم فعلاً.",
                 "en": "A measured osmolality in the normal range (275-295) with a low laboratory sodium is "
                       "not true hyponatraemia. The gap between measured and calculated comes out large, "
                       "tens of units, and that is because lipid or protein occupy volume in the sample and "
                       "the analyser dilutes the sample before measuring, so it reads the sodium in a larger "
                       "volume than the one that actually holds it.",
                 "s": ["pseudo23", "ese14"]},
                {"k": {"ar": "مقاسة واطية زي المحسوبة", "en": "Low measured, matching calculated"},
                 "ar": "المقاسة واطية زي المحسوبة، والفجوة قريبة من صفر: نقص صوديوم حقيقي، والمية زيادة "
                       "بالنسبة للأملاح. ده اللي بيتعالج.",
                 "en": "The measured osmolality is low like the calculated one and the gap is near zero: "
                       "this is true hyponatraemia, too much water relative to solute. This is the one you treat.",
                 "s": ["pseudo23", "ese14"]},
                {"k": {"ar": "صوديوم غازات الدم", "en": "The blood-gas sodium"},
                 "ar": "أسرع من كل ده: جهاز الغازات بيقيس الصوديوم مباشرة من غير تخفيف، فمش بيتأثر "
                       "بالدهون ولا بالبروتين. لو صوديوم الغازات طبيعي والمعمل بيقول واطي، العيب في العينة "
                       "مش في المريض. ولو الاتنين واطيين، يبقى حقيقي.",
                 "en": "Faster than all of it: the blood-gas analyser measures sodium directly with no "
                       "dilution, so lipid and protein do not affect it. If the gas sodium is normal while "
                       "the laboratory reads low, the fault is in the sample, not in the patient. If both "
                       "are low, it is real.",
                 "s": ["pseudo23"]},
                {"k": {"ar": "بص على العينة", "en": "Look at the sample"},
                 "ar": "عينة عكرة أو لبني معناها دهون. وده اللي بيخلي الصوديوم يطلع واطي من غير ما يكون "
                       "فيه مية زيادة. في الميلوما والـIVIG الحكاية بروتين ولزوجة، مش دهون.",
                 "en": "A turbid or milky sample means lipid. That is what makes the sodium read low "
                       "without any excess water. In myeloma and after IVIG the story is protein and "
                       "viscosity, not lipid.",
                 "s": ["pseudo23"]},
                {"k": {"ar": "السكر عالي", "en": "High glucose"},
                 "ar": "صحّح الصوديوم للسكر: 1.6 لكل 100 سكر فوق 100. لو رجع طبيعي فهو مش صوديوم كاذب، ده "
                       "انتقال (translocational): المية خرجت من الخلية للسائل، والصوديوم الكلي زي ما هو. "
                       "ده كمان مش محتاج تصحيح صوديوم، محتاج علاج السكر. الرقم بالظبط في حاسبة «الصوديوم "
                       "المصحح للسكر العالي».",
                 "en": "Correct the sodium for the glucose: 1.6 for every 100 of glucose above 100. If it "
                       "comes back normal this is not pseudohyponatraemia, it is translocation: water has "
                       "left the cell into the extracellular fluid and the total sodium is unchanged. That "
                       "one also needs no sodium correction, it needs the glucose treated. The exact number "
                       "is in the «الصوديوم المصحح للسكر العالي» calculator.",
                 "s": ["pseudo23", "ese14"]},
                {"k": {"ar": "اسأل عن", "en": "Ask about"},
                 "ar": "المانيتول، والجليسين بعد استئصال البروستاتا بالمنظار (TURP)، والـIVIG (فيه مالتوز "
                       "وبيرفع الفجوة)، والميلوما أو أي بروتين عالي. كل دول بيعملوا أرقام غريبة من غير "
                       "ما يكون فيه نقص صوديوم حقيقي.",
                 "en": "Mannitol, glycine after transurethral prostate resection (TURP), IVIG (it contains "
                       "maltose and raises the gap), and myeloma or any high protein. All of them produce "
                       "odd numbers without a real sodium deficit.",
                 "s": ["pseudo23", "ese14"]},
            ],
        },
        {
            "h": {"ar": "حقيقي: حاد ولا مزمن، وعنده أعراض ولا لأ", "en": "Real: acute or chronic, symptoms or none"},
            "rows": [
                {"k": {"ar": "الحدة", "en": "Acuteness"},
                 "ar": "حاد يعني موثّق إنه أقل من 48 ساعة. مزمن يعني موجود من 48 ساعة أو أكتر. ولو مش "
                       "عرفت، اعتبره مزمن إلا لو فيه دليل على العكس — وده القرار اللي بيحمي من الـosmotic "
                       "demyelination.",
                 "en": "Acute means documented to be under 48 hours old. Chronic means present for 48 hours "
                       "or more. If you cannot tell, treat it as chronic unless something says otherwise, "
                       "and that is the decision that protects against osmotic demyelination.",
                 "s": ["ese14"]},
                {"k": {"ar": "الأعراض", "en": "Symptoms"},
                 "ar": "شديد: ترجيع، تشنج، غيبوبة، أو ضيق تنفس. متوسط: غثيان، تشوش، وصداع. خفيف: مفيش "
                       "أعراض، وده بيتلقط في تحليل روتيني.",
                 "en": "Severe: vomiting, seizures, coma, or respiratory distress. Moderate: nausea, "
                       "confusion, headache. Mild: no symptoms, picked up on a routine panel.",
                 "s": ["ese14", "sfe22"]},
                {"k": {"ar": "الرقم", "en": "The number"},
                 "ar": "خفيف 130–135، متوسط 125–129، شديد أقل من 125 ممول/لتر. الرقم بيفسر الأعراض، ومش "
                       "هو اللي بيحدد إذا كنت هتحقن هايبرتونيك — الأعراض هي اللي بتحدد.",
                 "en": "Mild 130-135, moderate 125-129, profound under 125 mmol/L. The number explains the "
                       "symptoms; it is not what decides whether you give hypertonic saline. The symptoms decide.",
                 "s": ["sfe22", "ese14"]},
                {"k": {"ar": "الأعراض بتحمي من إيه", "en": "What the symptoms protect you from"},
                 "ar": "وذمة المخ هي اللي بتقتل في النقص الحاد، والتصحيح السريع هو اللي بيعمل التلف في "
                       "المزمن. عشان كده المريض اللي عنده أعراض بيتحقن بسرعة، واللي مش عنده بيتصحح ببطء — "
                       "والاتنين بنفس الرقم.",
                 "en": "Cerebral oedema is what kills in acute hyponatraemia, and rapid correction is what "
                       "does the damage in chronic hyponatraemia. That is why the symptomatic patient is "
                       "corrected quickly and the asymptomatic one slowly, at the same number.",
                 "s": ["ese14", "sterns23"]},
            ],
        },
        {
            "h": {"ar": "مين في خطر أعلى لـ osmotic demyelination", "en": "Who is at higher risk of osmotic demyelination"},
            "rows": [
                {"k": {"ar": "الأرقام والحالات", "en": "The numbers and the conditions"},
                 "ar": "صوديوم 105 أو أقل، إدمان كحول، نقص بوتاسيوم، سوء تغذية، ومرض كبد متقدم. دول "
                       "اللي بيتحطّلهم سقف 8 ممول/لتر في 24 ساعة بدل 10.",
                 "en": "A sodium of 105 or less, alcohol use disorder, hypokalaemia, malnutrition, and "
                       "advanced liver disease. These are the patients held to 8 mmol/L in 24 hours instead "
                       "of 10.",
                 "s": ["sterns23", "ese14"]},
                {"k": {"ar": "الدليل من الحالات", "en": "What the cases show"},
                 "ar": "مراجعة منهجية لـ96 حالة تلف دماغي بعد التصحيح: متوسط الصوديوم عند الدخول 105، و66% "
                       "اتصححوا بأكتر من 10 في أول يوم، وأكتر من 90% كانوا أقل من 120. والأسباب المصاحبة "
                       "الأكتر: اضطرابات الجهاز الهضمي والتغذية 38%، والكحول 31%، ومدرات البول 27%.",
                 "en": "A systematic review of 96 demyelination cases: median admission sodium 105, 66% "
                       "were corrected by more than 10 in the first day, and over 90% were below 120. The "
                       "commonest associated conditions were gastrointestinal and nutritional disorders in "
                       "38%, alcohol in 31%, and diuretics in 27%.",
                 "s": ["bastos23"]},
                {"k": {"ar": "المدة", "en": "Duration"},
                 "ar": "كل ما النقص أقدم والصوديوم أقل، كل ما التصحيح السريع أخطر. النقص الحاد اللي حصل "
                       "في ساعات (شرب مية غزير في مريض نفسي، أو بعد مجهود) تحمّله المخ أعلى بكتير، وسقف "
                       "التصحيح اللي بيتحط للمزمن مش لازم يتطبق عليه بنفس الحرفية.",
                 "en": "The longer the hyponatraemia has been there and the lower the sodium, the more "
                       "dangerous rapid correction is. Hyponatraemia that developed over hours (heavy water "
                       "drinking in a psychiatric patient, or after endurance exercise) is tolerated far "
                       "better, and the chronic-correction ceiling does not have to be applied to it to the "
                       "letter.",
                 "s": ["sterns23", "ese14"]},
            ],
        },
        {
            "h": {"ar": "الحاسبات اللي في التطبيق", "en": "The calculators in the app"},
            "rows": [
                {"k": {"ar": "الصوديوم المصحح", "en": "Corrected sodium"},
                 "ar": "«الصوديوم المصحح للسكر العالي»: تحط الصوديوم والجلكوز، وتطلع لك القيمة بعد التصحيح "
                       "ومعناها. استخدمها قبل ما تقرر إن ده نقص صوديوم حقيقي في مريض سكره عالي.",
                 "en": "«الصوديوم المصحح للسكر العالي»: enter the sodium and the glucose and it gives you "
                       "the corrected value and what it means. Use it before deciding a high-glucose patient "
                       "has true hyponatraemia.",
                 "s": ["pseudo23"]},
                {"k": {"ar": "الأسمولية والفجوة", "en": "Osmolality and the gap"},
                 "ar": "«أسمولية الدم والفجوة الأسمولية»: بتحسب 2×الصوديوم + الجلكوز/18 + اليوريا/2.8، "
                       "وبتعرض الفجوة لو دخّلت المقاسة. دي اللي بتفصل الحقيقي عن الكاذب في الخطوة الأولى.",
                 "en": "«أسمولية الدم والفجوة الأسمولية»: it computes 2 x sodium + glucose / 18 + urea / "
                       "2.8, and shows the gap if you enter the measured value. This is the one that "
                       "separates true from spurious in the first step.",
                 "s": ["pseudo23"]},
                {"k": {"ar": "عجز الماء الحر", "en": "Free water deficit"},
                 "ar": "«عجز الماء الحر» متبنية أصلاً لفرط الصوديوم، فهي مش حاسبة نقص صوديوم. استخدمها "
                       "لما تحسب كمية الماء الحر اللي هترجّعها في التصحيح الزيادة، وافتكر إن الجرعة المكتوبة "
                       "في الخطوة هي 10 مل/كجم، والرقم اللي الحاسبة بتطلعه بيخص عجز فرط الصوديوم مش تصحيح "
                       "النقص.",
                 "en": "«عجز الماء الحر» was built for hypernatraemia, so it is not a hyponatraemia "
                       "calculator. Use it when you size the free water you give back after overcorrection, "
                       "and remember the dose in the step is 10 mL/kg: the number the calculator returns is "
                       "the hypernatraemic deficit, not a hyponatraemia correction.",
                 "s": ["ese14"]},
            ],
        },
        {
            "h": {"ar": "السبب باختصار: الحجم والبول", "en": "The cause in brief: volume and urine"},
            "rows": [
                {"k": {"ar": "ناقص الحجم", "en": "Low volume"},
                 "ar": "ضغط واطي، عرق، ترجيع أو إسهال، وبول قليل. صوديوم البول 30 أو أقل. العلاج: محلول "
                       "0.9% أو متوازن 0.5–1 مل/كجم/ساعة، مش تقييد سوائل.",
                 "en": "Low pressure, sweating, vomiting or diarrhoea, and little urine. Urine sodium 30 or "
                       "less. Treatment: 0.9% saline or a balanced crystalloid at 0.5-1 mL/kg/hour, not fluid "
                       "restriction.",
                 "s": ["ese14"]},
                {"k": {"ar": "طبيعي الحجم", "en": "Normal volume"},
                 "ar": "من غير علامات نقص أو زيادة حجم، وصوديوم بول أكتر من 30، وأسمولية بول أكتر من 100 "
                       "مع أسمولية دم واطية. ده غالبًا SIAD. الأول: تقييد السوائل، وبعده يوريا 0.25–0.5 "
                       "جم/كجم/يوم أو مدر حلقي مع ملح فموي.",
                 "en": "No signs of low or high volume, urine sodium above 30, and urine osmolality above "
                       "100 with a low plasma osmolality. This is usually SIAD. First line: fluid "
                       "restriction, then urea 0.25-0.5 g/kg/day or a loop diuretic with oral salt.",
                 "s": ["ese14"]},
                {"k": {"ar": "زايد الحجم", "en": "High volume"},
                 "ar": "وذمة، أو قصور قلب أو كبد أو كلى، وصوديوم بول 30 أو أقل. العلاج تقييد سوائل، وممنوع "
                       "فابتان أو ديميكلوسيكلين.",
                 "en": "Oedema, or heart, liver or kidney failure, with urine sodium 30 or less. Treatment "
                       "is fluid restriction, and vaptans or demeclocycline are out.",
                 "s": ["ese14"]},
            ],
        },
    ],
    "steps": [
        {"ar": "أعد القياس قبل أي علاج: عينة تانية، وأسمولية، وصوديوم غازات الدم.",
         "en": "Repeat the measurement before treating: a second sample, an osmolality, and the blood-gas sodium.",
         "dose": {"ar": "لو صوديوم الغازات طبيعي والمعمل واطي، يبقى الصوديوم كاذب ومفيش حاجة تتعالج. ولو الاتنين واطيين، يبقى حقيقي وابدأ.",
                  "en": "If the gas sodium is normal and the laboratory is low, the sodium is spurious and nothing needs treating. If both are low, it is real, so start."},
         "s": ["pseudo23"]},
        {"ar": "صنّف قبل ما تحقن: أعراض ولا لأ، وحاد ولا مزمن.",
         "en": "Classify before you inject: symptoms or none, acute or chronic.",
         "dose": {"ar": "شديد: ترجيع أو تشنج أو غيبوبة أو ضيق تنفس · متوسط: غثيان وتشوش وصداع · خفيف: مفيش أعراض. حاد: موثق أقل من 48 ساعة · مزمن: 48 ساعة أو أكتر · ومش معروف = مزمن.",
                  "en": "Severe: vomiting, seizure, coma or respiratory distress · moderate: nausea, confusion, headache · mild: no symptoms. Acute: documented under 48 hours · chronic: 48 hours or more · unknown counts as chronic."},
         "s": ["ese14", "sfe22"]},
        {"ar": "شديد الأعراض: هايبرتونيك 3% بالبلعات، مش بالتسريب البطيء.",
         "en": "Severe symptoms: 3% hypertonic saline as boluses, not as a slow infusion.",
         "trig": {"ar": "ترجيع أو تشنج أو غيبوبة أو ضيق تنفس", "en": "vomiting, seizure, coma or respiratory distress"},
         "dose": {"ar": "150 مل 3% وريد على 20 دقيقة. أعد قياس الصوديوم بعد 20 دقيقة، وكرر البلعة، بحد أقصى 3 جرعات، أو لحد ما الصوديوم يطلع 5 ممول/لتر. الهدف في أول ساعة هو +5، مش الوصول لرقم طبيعي.",
                  "en": "150 mL of 3% IV over 20 minutes. Recheck the sodium after 20 minutes, repeat the bolus, up to a maximum of three doses, or until the sodium has risen by 5 mmol/L. The target in the first hour is +5, not a normal number."},
         "s": ["ese14", "sfe22"]},
        {"ar": "متوسط الأعراض: بلعة واحدة، وبعدها راقب.",
         "en": "Moderate symptoms: one bolus, then watch.",
         "trig": {"ar": "غثيان أو تشوش أو صداع من غير أعراض شديدة", "en": "nausea, confusion or headache without severe features"},
         "dose": {"ar": "150 مل 3% على 20 دقيقة مرة واحدة، وبعدها قياس الصوديوم كل ساعتين في أول 24 ساعة.",
                  "en": "150 mL of 3% over 20 minutes once, then measure the sodium every two hours for the first 24 hours."},
         "s": ["ese14"]},
        {"ar": "بعد +5: وقّف الهايبرتونيك وابدأ علاج السبب.",
         "en": "After +5: stop the hypertonic saline and treat the cause.",
         "dose": {"ar": "وقّف تسريب 3%، وسيب الخط بمحلول 0.9% بأقل كمية ممكنة لحد ما تبدأ علاج السبب، وابدأ علاج السبب نفسه في نفس الوقت.",
                  "en": "Stop the 3% infusion, keep the line with the smallest feasible volume of 0.9% saline until cause-specific treatment starts, and start that treatment at the same time."},
         "s": ["ese14"]},
        {"ar": "السقف: 10 في أول 24 ساعة، و8 بعدها، و18 في 48 ساعة.",
         "en": "The ceiling: 10 in the first 24 hours, 8 after that, and 18 in 48 hours.",
         "dose": {"ar": "الدليل الأوروبي: متعديش 10 ممول/لتر في أول 24 ساعة، و8 في كل 24 ساعة بعدها، لحد ما الصوديوم يوصل 130. وفي المريض عالي الخطر (صوديوم 105 أو أقل، كحول، نقص بوتاسيوم، سوء تغذية، كبد متقدم): السقف 8 في 24 ساعة، والهدف الأدنى 4–6. وفي الخطر العادي: 10–12 في 24 ساعة و18 في 48 ساعة.",
                  "en": "European guideline: do not exceed 10 mmol/L in the first 24 hours, or 8 in every 24 hours after that, until the sodium reaches 130. In the high-risk patient (sodium 105 or less, alcohol, hypokalaemia, malnutrition, advanced liver disease) the ceiling is 8 in 24 hours and the minimum goal 4-6. At ordinary risk: 10-12 in 24 hours and 18 in 48 hours."},
         "s": ["ese14", "sterns23"]},
        {"ar": "راقب بالتحليل، ومش بالشعور: كل 6 و12 ساعة، وكل ساعتين لو البول زاد فجأة.",
         "en": "Monitor with the laboratory, not with a feeling: at 6 and 12 hours, and every two hours if the urine output suddenly rises.",
         "dose": {"ar": "قياس بعد 6 و12 ساعة، وبعدها يوميًا لحد ما يستقر. زيادة البول فجأة لأكتر من 100 مل/ساعة إنذار إن الصوديوم هيطير فوق — قيس كل ساعتين لحد ما يستقر.",
                  "en": "Measure at 6 and 12 hours, then daily until stable. A sudden rise in urine output above 100 mL/hour warns that the sodium is about to run up: measure every two hours until it settles."},
         "s": ["ese14"]},
        {"ar": "التصحيح الزيادة: رجّع الصوديوم بنفسك، متستناش.",
         "en": "Overcorrection: bring the sodium back down yourself, do not wait.",
         "trig": {"ar": "الصوديوم زاد أكتر من 10 في 24 ساعة أو أكتر من 8 في أي 24 ساعة بعدها", "en": "the sodium has risen more than 10 in 24 hours or more than 8 in any 24 hours after that"},
         "dose": {"ar": "وقّف العلاج النشط. 10 مل/كجم ماء خالي من الإلكتروليت (جلكوز) على ساعة تحت مراقبة البول والسوائل، وديسموبريسين 2 ميكروجرام وريد، مش أكتر من مرة كل 8 ساعات. الاتنين توصية ضعيفة في الدليل وبيتعملوا بعد استشارة خبير.",
                  "en": "Stop the active treatment. Give 10 mL/kg of electrolyte-free water (glucose) over one hour under close urine and fluid-balance monitoring, and desmopressin 2 micrograms IV, no more often than every 8 hours. Both are weak recommendations in the guideline and are done after expert advice."},
         "s": ["ese14", "sterns23"]},
        {"ar": "عالج السبب من أول ساعة، لأن ده اللي بيمنع الرجوع.",
         "en": "Treat the cause from the first hour, because that is what stops it coming back.",
         "dose": {"ar": "ناقص الحجم: 0.9% أو محلول متوازن 0.5–1 مل/كجم/ساعة. SIAD: تقييد سوائل أول، وبعده يوريا 0.25–0.5 جم/كجم/يوم أو مدر حلقي مع ملح فموي. زايد الحجم: تقييد سوائل. وقف أي دوا أو سائل بيعمل المشكلة.",
                  "en": "Low volume: 0.9% or a balanced crystalloid at 0.5-1 mL/kg/hour. SIAD: fluid restriction first, then urea 0.25-0.5 g/kg/day or a loop diuretic with oral salt. High volume: fluid restriction. Stop any drug or fluid that is causing it."},
         "s": ["ese14"]},
        {"ar": "ثلاثة ممنوعات في الحالة الشديدة.",
         "en": "Three things not to do in the severe case.",
         "dose": {"ar": "متحسبش الجرعة بمعادلة أندروج-مادياس — الدليل بيقول إنها مش دقيقة في الحالة المتغيرة وبتزيد خطر التصحيح الزيادة. ومتستخدمش فابتان (aquaretic) في مريض عنده أعراض شديدة. ومتحاولش توصّل الرقم للطبيعي في أول ساعة.",
                  "en": "Do not size the dose with the Adrogué-Madias formula: the guidance says it is imprecise in this changing situation and increases the risk of overcorrection. Do not use a vaptan (aquaretic) in a severely symptomatic patient. And do not chase a normal number in the first hour."},
         "s": ["sfe22"]},
        {"ar": "نداء الخبير والتحويل للعناية: أربع حالات.",
         "en": "Call for help and move to critical care: four situations.",
         "dose": {"ar": "تشنج أو غيبوبة · صوديوم 105 أو أقل · تصحيح زيادة · أو مريض مش بيستجيب للبلعات. الأربعة دول مش حالات تتحل في القسم.",
                  "en": "Seizure or coma · a sodium of 105 or less · overcorrection · or a patient not responding to the boluses. None of these four belongs on the ward."},
         "s": ["ese14", "sterns23"]},
    ],
    "open": [
        {"ar": "سقف 18 ممول/لتر في 48 ساعة جاي من فريق خبراء أمريكي، مش من الدليل الأوروبي، اللي بيسيبها 10 ثم 8 لكل 24 ساعة. الاتنين مكتوبين في الشاشة والاتنين معتبرين.",
         "en": "The 18 mmol/L in 48 hours ceiling comes from the US expert panel, not from the European guideline, which stays at 10 then 8 per 24 hours. Both are on the screen and both are respected."},
        {"ar": "معدل التصحيح الأمثل مش محسوم: مراجعة 2023 من عشرين مركز دافعت عن السقوف ضد دراسة بتقول الخطر أقل، وخلصت إن الأدلة مش كفاية لتخفيفها. يعني الرقم اللي بتقراه لسه محافظ.",
         "en": "The ideal rate is not settled: a 2023 review from twenty centres defended the ceilings against a study claiming the risk is lower, and concluded the evidence is not there to relax them. The number you are reading is the conservative one."},
        {"ar": "دقة المعمل نفسها حد: صوديوم زاد 8 على الورق ممكن يكون زاد 10 فعلاً، عشان كده الهدف لازم يبقى بعيد عن السقف مش على حدّه.",
         "en": "The laboratory's own precision is a limit: a sodium that rose 8 on paper may have risen 10 in reality, so aim comfortably below the ceiling rather than at it."},
        {"ar": "حد الفجوة الأسمولية الطبيعي مش رقم واحد في كل الأجهزة، والفجوة نفسها بتتأثر بالبروتين والدهون وبالجهاز اللي بيقيس. الرقم بيفسر مع العينة والغازات، مش لوحده.",
         "en": "The upper limit of a normal osmol gap is not one number across analysers, and the gap itself is affected by protein, lipid and the analyser. The number is read with the sample and the blood gas, not alone."},
    ],
    "srcs": ["ese14", "sfe22", "sterns23", "bastos23", "pseudo23"],
}
