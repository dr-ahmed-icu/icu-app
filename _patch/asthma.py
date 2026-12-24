# -*- coding: utf-8 -*-
"""Acute severe asthma page ("asthma"). Sections first, steps appended below."""

ASTHMA = {
    "id": "asthma",
    "ar": "الربو الحاد الشديد",
    "en": "Acute severe asthma",
    "when": {
        "ar": "مريض ربو مش قادر يكمّل جملة، أو بيتكلم بكلمات، أو قاعد متكوّر لقدّام. أهم من كل رقم: "
              "صدر ساكت، أو نعسان، أو إرهاق، أو بدأ يهدى بعد ما كان بيتعب — دي علامات خطر مش تحسّن.",
        "en": "An asthmatic who cannot finish a sentence, speaks in words, or sits hunched forward. More "
              "important than any number: a silent chest, drowsiness, exhaustion, or a patient who has "
              "gone quiet after working hard to breathe. Those are danger signs, not improvement.",
    },
    "sections": [
        {
            "h": {"ar": "شديد ولا خطر على الحياة", "en": "Severe or life-threatening"},
            "rows": [
                {"k": {"ar": "علامات الشدة", "en": "Severe features"},
                 "ar": "مش قادر يكمّل جملة، بيتكلم بكلمات، قاعد متكوّر لقدّام، معدل التنفس أكتر من 30، "
                       "النبض أكتر من 120، التشبع أقل من 90% على الهوا، وPEF أقل من أو يساوي 50% من "
                       "المتوقع أو الأفضل.",
                 "en": "Cannot complete a sentence, speaks in words, sits hunched forward, respiratory "
                       "rate above 30, pulse above 120, saturation under 90% on air, and PEF at or below "
                       "50% of predicted or best.",
                 "s": ["bts19", "gina25"]},
                {"k": {"ar": "علامات خطر على الحياة", "en": "Life-threatening features"},
                 "ar": "صدر ساكت، أو زرقة، أو مجهود تنفسي ضعيف، أو بطء نبض، أو عدم انتظام ضربات، أو هبوط "
                       "ضغط، أو إرهاق، أو نعسان ومشوّش، أو غيبوبة. واحد من دول كفاية عشان تنادي العناية "
                       "والتخدير قبل ما تستنى حاجة.",
                 "en": "A silent chest, cyanosis, poor respiratory effort, bradycardia, arrhythmia, "
                       "hypotension, exhaustion, drowsiness or confusion, or coma. Any one of them is "
                       "enough to call ICU and anaesthesia before you wait for anything else.",
                 "s": ["bts19"]},
                {"k": {"ar": "CO2 طبيعي مش طمأنينة", "en": "A normal CO2 is not reassurance"},
                 "ar": "مريض بيتنفس بسرعة من ساعات وCO2 طبيعي أو طالع: ده مش تحسّن، ده إرهاق. "
                       "الـhypercapnia في الربو معناها near-fatal asthma، ولازم تدخل تخدير وعناية فورًا "
                       "وتحضّر للتنبيب.",
                 "en": "A patient breathing fast for hours with a normal or rising CO2 is not improving, "
                       "they are tiring. Hypercapnia in asthma means near-fatal asthma: call anaesthesia "
                       "and ICU immediately and prepare to intubate.",
                 "s": ["bts19"]},
                {"k": {"ar": "مش كل ضيق نفس ربو", "en": "Not every breathlessness is asthma"},
                 "ar": "قبل ما تصرف كل التركيز على الشعب: فكر في الأنافيلاكسي، واسترواح الصدر، والجلطة "
                       "الرئوية، والربو القلبي، وانسداد المسار الهوائي العلوي أو جسم غريب. الحاجات دي "
                       "بتتشابه في الشكل وبتختلف في العلاج.",
                 "en": "Before you pour everything into the airways: think of anaphylaxis, pneumothorax, "
                       "pulmonary embolism, cardiac asthma, upper airway obstruction or a foreign body. "
                       "They look alike and are treated differently.",
                 "s": ["gina25", "bts19"]},
            ],
        },
        {
            "h": {"ar": "اللي بيقتل: الهوا المحبوس", "en": "What kills: the trapped air"},
            "rows": [
                {"k": {"ar": "auto-PEEP", "en": "Auto-PEEP"},
                 "ar": "الزفير مش بيخلص، فالهوا بيتراكم في الصدر، والضغط جوّا الصدر بيعلى، والرجوع "
                       "الوريدي للقلب بيقل. النتيجة: هبوط ضغط، وbarotrauma، واسترواح صدر. وكل ده بيحصل "
                       "في أول دقايق بعد التنبيب، مش بعد ساعات.",
                 "en": "Expiration never finishes, so air stacks up in the chest, the pressure inside the "
                       "chest rises and venous return falls. The result is hypotension, barotrauma and "
                       "pneumothorax. It happens in the first minutes after intubation, not hours later.",
                 "s": ["jcm24", "bts19"]},
                {"k": {"ar": "إزاي تقيسه", "en": "How you measure it"},
                 "ar": "في وضع حجمي: بلاتو بحبس شهيق، وauto-PEEP بحبس زفير. المستهدف بلاتو أقل من 30 سم "
                       "ماء، والـauto-PEEP ممكن يكون 10 سم ماء أو أكتر من غير ما يكون فيه مشكلة، بس كل ما "
                       "يعلى كل ما الخطر يعلى.",
                 "en": "In volume control: plateau pressure on an inspiratory hold, auto-PEEP on an "
                       "expiratory hold. Aim for a plateau under 30 cmH2O. Auto-PEEP can sit at 10 cmH2O or "
                       "more without trouble, but the higher it goes the higher the risk.",
                 "s": ["jcm24"]},
                {"k": {"ar": "لو الضغط وقع بعد التنبيب", "en": "If the pressure drops after intubation"},
                 "ar": "افصل المريض عن الجهاز وسيبه يفضى 30–60 ثانية، وبعدها شوف استرواح صدر أو خلل في "
                       "وظيفة القلب قبل ما تزوّد سوائل من غير حساب.",
                 "en": "Disconnect from the ventilator and let the chest empty for 30-60 seconds, then look "
                       "for a pneumothorax or cardiac dysfunction before you pour in fluid blindly.",
                 "s": ["jcm24"]},
            ],
        },
        {
            "h": {"ar": "الأدوية: اللي بيفيد واللي مش بيفيد", "en": "Drugs: what helps and what does not"},
            "rows": [
                {"k": {"ar": "بيفيد", "en": "Helps"},
                 "ar": "سالبوتامول بالنيبولايزر، وإبراتروبيوم في الحالة الشديدة، وستيرويد جهازي بدري، "
                       "وماغنيسيوم وريد لو الرد ضعيف. الأمينوفيلين آخر خط وبعد استشارة senior.",
                 "en": "Nebulised salbutamol, ipratropium in severe disease, early systemic steroid, and "
                       "intravenous magnesium when the response is poor. Aminophylline is the last line and "
                       "only after a senior opinion.",
                 "s": ["bts19", "gina25"]},
                {"k": {"ar": "مش بيفيد", "en": "Does not help"},
                 "ar": "مضاد حيوي روتيني (النوبة غالبًا فيروسية)، والـheliox بره الدراسات، والمهدئات، "
                       "والأشعة والغازات الروتينية، والماغنيسيوم بالنيبولايزر. والحاجة اللي بتضر فعلًا: إنك "
                       "تستنى التحسّن والصفير يقل — الصفير بيقل لما الصدر يسكت.",
                 "en": "Routine antibiotics (the trigger is usually viral), heliox outside trials, "
                       "sedatives, routine chest X-ray and blood gases, and nebulised magnesium. What "
                       "actually harms: waiting for the wheeze to settle. The wheeze falls when the chest "
                       "goes quiet.",
                 "s": ["bts19", "gina25"]},
                {"k": {"ar": "الستيرويد بدري", "en": "Steroid early"},
                 "ar": "الستيرويد بيقلل الوفيات والانتكاس والدخول، وكل ما تبدا بدري كل ما يبقى أحسن. "
                       "الأقراص زي الحقن لو المريض بيلع وبيحتفظ بيهم، والجرعة العالية مش أحسن من "
                       "40–50 مجم.",
                 "en": "Steroid cuts mortality, relapse and admission, and the earlier it goes in the "
                       "better. Tablets equal injections if the patient can swallow and keep them down, and "
                       "a bigger dose is not better than 40-50 mg.",
                 "s": ["bts19", "gina25"]},
            ],
        },
        {
            "h": {"ar": "التهوية: نفس قليل وزفير طويل", "en": "Ventilation: small breaths, long expiration"},
            "rows": [
                {"k": {"ar": "المبدأ", "en": "The principle"},
                 "ar": "الهدف مش CO2 طبيعي، الهدف إنك تسيب الصدر يفضى. نفس قليل ومعدل قليل وزفير طويل، "
                       "والـhypercapnia مسموحة طالما الضغط مستقر والدماغ مرتاح.",
                 "en": "The aim is not a normal CO2; the aim is to let the chest empty. Small breaths, a "
                       "slow rate and a long expiratory time, with permissive hypercapnia as long as the "
                       "pressure holds and the brain is comfortable.",
                 "s": ["jcm24"]},
                {"k": {"ar": "التزامن", "en": "Synchrony"},
                 "ar": "مريض الربو بيسحب بقوة على الجهاز، وده بيعمل إصابة رئة من المجهود نفسه. تهدئة "
                       "وتسكين كفاية، وblocker عضلي في البداية لو لازم، وبعد كده جرعات عند الحاجة مش "
                       "تسريب مستمر طول الوقت.",
                 "en": "The asthmatic pulls hard against the ventilator, and that effort injures the lung "
                       "by itself. Adequate sedation and analgesia, a neuromuscular blocker at the start if "
                       "needed, then boluses rather than a continuous infusion for days.",
                 "s": ["jcm24"]},
                {"k": {"ar": "الخطر الثاني", "en": "The second risk"},
                 "ar": "التسريب المستمر للـblocker مع الستيرويد بيرفع خطر myopathy العناية. استخدمه أقل "
                       "مدة ممكنة.",
                 "en": "A continuous blocker infusion together with steroid raises the risk of critical "
                       "illness myopathy. Use it for the shortest time that works.",
                 "s": ["jcm24"]},
            ],
        },
        {
            "h": {"ar": "لما الجهاز مش كفاية", "en": "When the ventilator is not enough"},
            "rows": [
                {"k": {"ar": "ECMO", "en": "ECMO"},
                 "ar": "المريض اللي فشل عليه الجهاز والـCO2 مش بيطلع، والضغوط عالية: VV-ECMO في مركز "
                       "بيعملها. النتائج في الربو من أحسن نتائج ECMO، بس مضاعفات النزيف حقيقية.",
                 "en": "A patient failing the ventilator with CO2 that will not clear and pressures that "
                       "stay high: VV-ECMO in a centre that does it. Outcomes in asthma are among the best "
                       "for ECMO, but bleeding complications are real.",
                 "s": ["bts19", "jcm24"]},
                {"k": {"ar": "التحويل", "en": "Transfer"},
                 "ar": "مريض العناية اللي بيتحول لازم يبقى معاه دكتور قادر يتنّب. التنبيب في الربو من أصعب "
                       "التنبيبات، واللي بيعمله لازم يكون أنستيزيست أو استشاري عناية.",
                 "en": "A patient transferred to ICU must travel with a doctor able to intubate. Intubation "
                       "in asthma is among the hardest, and whoever does it should be an anaesthetist or an "
                       "ICU consultant.",
                 "s": ["bts19"]},
            ],
        },
    ],
    "steps": [
        {"ar": "أوكسجين بالتدريج، والهدف رقم مش 100%.",
         "en": "Titrate oxygen to a target, not to 100%.",
         "dose": {"ar": "ماسك أو كانيولا 2–6 لتر/دقيقة، أو فينتوري لو محتاج دقة. التشبع المستهدف 94–98% "
                       "(جينا: 93–95%).",
                  "en": "Mask or nasal cannulae at 2-6 L/min, or a Venturi mask when you need precision. "
                        "Target saturation 94-98% (GINA: 93-95%)."},
         "s": ["bts19", "gina25"]},
        {"ar": "سالبوتامول نيبولايزر مدفوع بالأوكسجين، وكرره طول ما فيه استجابة.",
         "en": "Nebulised salbutamol driven by oxygen, repeated while there is a response.",
         "dose": {"ar": "5 مجم نيبولايزر، وكررها كل 15–30 دقيقة. لو الرد ضعيف: نيبولايزر مستمر 5–10 مجم "
                       "في الساعة. جرعة 10 مجم bolus مش أقوى من 5.",
                  "en": "5 mg nebulised, repeated every 15-30 minutes. If the response is poor: continuous "
                        "nebulisation at 5-10 mg/hour. A 10 mg bolus is no stronger than 5 mg."},
         "s": ["bts19"]},
        {"ar": "إبراتروبيوم مع السالبوتامول في الحالة الشديدة.",
         "en": "Ipratropium with the salbutamol in severe disease.",
         "trig": {"ar": "شديد أو خطر على الحياة، أو رد ضعيف على السالبوتامول",
                  "en": "severe or life-threatening, or a poor response to salbutamol"},
         "dose": {"ar": "0.5 مجم نيبولايزر كل 4–6 ساعات. مفيش فايدة منه في النوبات الخفيفة، وبيزود "
                       "الرجفة والخفقان.",
                  "en": "0.5 mg nebulised every 4-6 hours. No benefit in mild attacks, and it adds tremor "
                        "and palpitations."},
         "s": ["bts19", "gina25"]},
        {"ar": "ستيرويد جهازي فورًا، من غير ما تستنى نتيجة.",
         "en": "Systemic steroid immediately, without waiting for a result.",
         "dose": {"ar": "بريدنيزولون 40–50 مجم بالفم يوميًا، أو هيدروكورتيزون 100 مجم وريد كل 6 ساعات "
                       "(400 مجم/يوم). المدة 5–7 أيام، وبدون تقليل تدريجي لو أقل من 3 أسابيع.",
                  "en": "Prednisolone 40-50 mg orally each morning, or hydrocortisone 100 mg IV every 6 "
                        "hours (400 mg/day). Duration 5-7 days, with no taper if the course is under 3 weeks."},
         "s": ["bts19", "gina25"]},
        {"ar": "قيّم الرد بعد كل جرعة، ومتعتمدش على الصفير.",
         "en": "Reassess after every dose, and do not rely on the wheeze.",
         "dose": {"ar": "الصفير بيقل لما الهوا يقل، مش لما الشعب يتفتح. اللي بتقيسه: الكلام، ومجهود "
                       "التنفس، ومعدل التنفس، والتشبع، والوعي.",
                  "en": "The wheeze falls when less air moves, not when the bronchi open. Measure speech, "
                        "work of breathing, respiratory rate, saturation and level of consciousness."},
         "s": ["bts19", "jcm24"]},
        {"ar": "ماغنيسيوم وريد لو الرد على السالبوتامول والستيرويد ضعيف.",
         "en": "IV magnesium when the response to salbutamol and steroid is poor.",
         "trig": {"ar": "PEF أقل من 50% أو لسه بيتعب بعد العلاج الأولي",
                  "en": "PEF under 50% or still working hard after initial treatment"},
         "dose": {"ar": "1.2–2 جم تسريب وريد على 20 دقيقة، جرعة واحدة (جينا: 2 جم على 20 دقيقة). "
                       "متكرّرهاش: التكرار مش مدروس وممكن يعمل ضعف عضلي وهبوط تنفسي.",
                  "en": "1.2-2 g IV infusion over 20 minutes, a single dose (GINA: 2 g over 20 minutes). Do "
                        "not repeat it: repeat dosing is unstudied and can cause muscle weakness and "
                        "respiratory depression."},
         "s": ["bts19", "gina25"]},
        {"ar": "أمينوفيلين: آخر خط، وبعد senior، ومش لكل مريض.",
         "en": "Aminophylline: last line, after a senior opinion, not for everyone.",
         "dose": {"ar": "5 مجم/كجم تحميل على 20 دقيقة (إلا لو بياخد ثيوفيلين بالفم)، وبعدها 0.5–0.7 "
                       "مجم/كجم/ساعة. راقب المستوى يوميًا، ووقف لو ترجيع أو عدم انتظام ضربات.",
                  "en": "5 mg/kg loading over 20 minutes (unless already on oral theophylline), then "
                        "0.5-0.7 mg/kg/hour. Check levels daily, and stop if vomiting or arrhythmia."},
         "s": ["bts19"]},
        {"ar": "لو لسه بيتعب: نادي العناية والتخدير قبل ما يحتاج تنبيب، مش بعده.",
         "en": "If they are still working: call ICU and anaesthesia before they need intubation, not after.",
         "trig": {"ar": "CO2 طبيعي أو طالع، أو نعسان، أو صدر ساكت، أو إرهاق، أو PEF بيقل",
                  "en": "normal or rising CO2, drowsiness, silent chest, exhaustion, or a falling PEF"},
         "dose": {"ar": "دي قائمة دخول العناية في الدليل: فشل في الرد، نقص أكسجين مستمر أو بيتوحّل، "
                       "hypercapnia، pH نازل، إرهاق، نعسان أو مشوّش، أو توقف تنفس.",
                  "en": "The guideline's ICU list: failing to respond, persisting or worsening hypoxia, "
                        "hypercapnia, a falling pH, exhaustion, drowsiness or confusion, or respiratory arrest."},
         "s": ["bts19"]},
        {"ar": "التنبيب: مين بيعمله بيفرق أكتر من إيه اللي بتعمله.",
         "en": "Intubation: who does it matters more than what you give.",
         "dose": {"ar": "أنستيزيست أو استشاري عناية. كيتامين للتسكين (بيوسّع الشعب)، وتجنب الأدوية اللي "
                       "بتفرج الهيستامين. تهوية يدوية هادية وبطيئة، ومتزوّدش الضغط عشان تسمع صوت تنفس أحسن.",
                  "en": "An anaesthetist or ICU consultant. Ketamine for induction (it bronchodilates), and "
                        "avoid histamine-releasing drugs. Ventilate gently and slowly by hand; do not chase "
                        "a better breath sound with pressure."},
         "s": ["bts19", "jcm24"]},
        {"ar": "إعدادات الجهاز: نفس قليل، معدل قليل، زفير طويل.",
         "en": "Ventilator settings: small breaths, slow rate, long expiration.",
         "dose": {"ar": "حجم مد 6–8 مل/كجم من الوزن المثالي · معدل 10–12 في الدقيقة (مراجعة 2024: 12–14) · "
                       "تدفق شهيق 80–100 لتر/دقيقة · PEEP 0–5 سم ماء · I:E من 1:4 لـ 1:5 · بلاتو أقل من 30 "
                       "سم ماء.",
                  "en": "Tidal volume 6-8 mL/kg ideal body weight · rate 10-12/min (the 2024 review: 12-14) "
                        "· inspiratory flow 80-100 L/min · PEEP 0-5 cmH2O · I:E 1:4 to 1:5 · plateau under "
                        "30 cmH2O."},
         "s": ["jcm24", "bts19"]},
        {"ar": "لو الضغط وقع بعد التنبيب: افصل، سيب الصدر يفضى، وبعدها دوّر على استرواح صدر.",
         "en": "If the pressure drops after intubation: disconnect, let the chest empty, then look for a pneumothorax.",
         "dose": {"ar": "30–60 ثانية فصل عن الجهاز. لو الضغط رجع، المشكلة كانت حبس هوا. لو مرجعش، شوف "
                       "استرواح صدر أو مشكلة في القلب.",
                  "en": "30-60 seconds off the ventilator. If the pressure comes back, the problem was air "
                        "trapping. If it does not, look for a pneumothorax or a cardiac problem."},
         "s": ["jcm24"]},
        {"ar": "كمّل البخاخات على الدايرة، وراقب البوتاسيوم.",
         "en": "Keep the bronchodilators going through the circuit, and watch the potassium.",
         "dose": {"ar": "سالبوتامول بالنيبولايزر على الدايرة كل ساعتين لحد ما يتحسن، والستيرويد كمّل عليه. "
                       "السالبوتامول والستيرويد بينزّلوا البوتاسيوم، وده بيعمل اضطراب نظم في مريض تعبان.",
                  "en": "Nebulised salbutamol through the circuit every two hours until improving, with the "
                        "steroid continued. Salbutamol and steroid both lower potassium, and that causes "
                        "arrhythmia in a sick patient."},
         "s": ["bts19"]},
        {"ar": "لو مش بيعمل حاجة على الجهاز: ECMO، وبدري.",
         "en": "If they are not moving on the ventilator: ECMO, and early.",
         "trig": {"ar": "CO2 مش بيطلع والضغوط عالية، أو فشل تنفسي بيسوء",
                  "en": "CO2 that will not clear with high pressures, or worsening respiratory failure"},
         "dose": {"ar": "VV-ECMO في مركز بيعملها، للمريض اللي التهوية مش قادرة توصله لـCO2 مقبول من غير "
                       "ضغوط مؤذية.",
                  "en": "VV-ECMO in a centre that runs it, for the patient whose ventilation cannot reach an "
                        "acceptable CO2 without injurious pressures."},
         "s": ["bts19", "jcm24"]},
    ],
    "open": [
        {"ar": "هدف الأوكسجين مش رقم واحد: BTS 94–98% وجينا 93–95%. الاتنين فوق 92%، واللي بيفرق إنك "
               "متسبش التشبع ينزل تحت 90 ومتوصّلوش 100% كمان.",
         "en": "The oxygen target is not one number: BTS says 94-98%, GINA 93-95%. Both stay above 92%; what "
               "matters is not letting saturation fall under 90 and not pushing it to 100 either."},
        {"ar": "جرعة الماغنيسيوم بتختلف: 1.2–2 جم في BTS و2 جم في جينا، والاتنين على 20 دقيقة ومرة واحدة. "
               "مفيش دليل على تكرار الجرعة، والتكرار ممكن يعمل ضعف عضلي.",
         "en": "The magnesium dose differs: 1.2-2 g in BTS and 2 g in GINA, both over 20 minutes and once "
               "only. There is no evidence for repeating it, and repeating it can cause muscle weakness."},
        {"ar": "الـNIV مش متوصى بيها في الربو: BTS بتقول في العناية بس ومن غير المرجح إنها تغني عن التنبيب، "
               "والـERS/ATS مش حاطين توصية بيها. فيه دراسات رصدية بتقول إنها بتقلل التنبيب — بس مش في مريض "
               "بيعمل مجهود تنفسي وبيتعب.",
         "en": "NIV is not recommended in asthma: BTS allows it only in ICU and says it is unlikely to "
               "replace intubation, and ERS/ATS make no recommendation for it. Observational data suggest it "
               "reduces intubation, but not in a patient who is tiring before your eyes."},
        {"ar": "معدل التنفس على الجهاز بيتكتب بأرقام مختلفة: 6–10 في إرشادات AHA 2005، و10–12 في بروتوكول "
               "أسترالي، و12–14 في مراجعة 2024. اللي بيفرق فعلًا إنك تقلل الدقايق وتطوّل الزفير وتراقب "
               "البلاتو، مش الرقم اللي كتبته.",
         "en": "Ventilator rate is written differently across sources: 6-10 in the 2005 AHA guidance, 10-12 "
               "in an Australian protocol, 12-14 in the 2024 review. What actually matters is fewer breaths, "
               "a longer expiratory time and watching the plateau, not the number you typed."},
        {"ar": "الأمينوفيلين مش بيضيف توسيع شعب في معظم المرضى، وبيزود عدم انتظام الضربات والترجيع. عدد "
               "صغير جدًا من حالات near-fatal asthma ممكن يستفيد، ومحدش حددهم في الدراسات.",
         "en": "Aminophylline adds little bronchodilation in most patients and increases arrhythmia and "
               "vomiting. A very small number of near-fatal cases may benefit, and no trial has identified "
               "who they are."},
        {"ar": "الكيتامين بيوسّع الشعب ومستخدم كتسكين للتنبيب، بس الأدلة على فايدته في الربو ضعيفة وراجعة "
               "من دراسات صغيرة ومختلفة التصميم.",
         "en": "Ketamine bronchodilates and is used for induction, but the evidence for benefit in asthma is "
               "weak and comes from small, heterogeneous studies."},
    ],
    "srcs": ["bts19", "gina25", "jcm24"],
}
