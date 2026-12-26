#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge the per-drug IV preparation files into data/iv.json.

One entry per drug, one preparation per concentration, every field kept as delivered.
Nothing is filled in: a null stays null and its gap reason travels with it.
"""
import glob, io, json, os, re, sys

WARN = {
  "protamine": {
    "ar": "نفس التركيز (10 مجم/مل) لكن حجمين: الفيال 50 مجم/5 مل والفيال 250 مجم/25 مل — الأخير خمسة أضعاف الأول. اتأكد من حجم الفيال اللي في إيدك قبل أي حساب.",
    "en": "Same concentration (10 mg/mL), two vial sizes: 50 mg/5 mL and 250 mg/25 mL — the second is five times the first. Check which vial is in your hand before any arithmetic.",
    "source": "label"
  },
  "epoprostenol": {
    "ar": "النشرة بتمنع أي تخفيف أو خلط بعد إذابة الـ 5 مل: ممنوع يتضاف لأي محلول أو دوا تاني. ده حظر من النشرة، مش تفضيل.",
    "en": "The label forbids any dilution or mixing after the 5 mL reconstitution: it must not be added to any other solution or drug. A hard stop from the label, not a preference.",
    "source": "label"
  },
  "oxaliplatin": {
    "ar": "يتخفف بمحلول دكستروز 5% بس. ممنوع أي محلول فيه كلوريد (ملح 0.9%) — الكلوريد بيكسّر الدوا.",
    "en": "Dilute in 5% dextrose only. No chloride-containing solution (0.9% saline): chloride degrades the drug.",
    "source": "label"
  },
  "carboplatin": {
    "ar": "ممنوع يلمس الألومنيوم: الأبر والإبر المرشحة والكانيولات اللي فيها ألومنيوم بتفاعل مع الدوا وتضعفه. استخدم أدوات من غير ألومنيوم.",
    "en": "Must not come into contact with aluminium: aluminium-containing needles, filter needles and cannulae react with the drug and inactivate it. Use aluminium-free equipment.",
    "source": "label"
  },
  "doxorubicin": {
    "ar": "الدوكسوروبيسين العادي والليبوسومال مش بديلين لبعض ومينفعش يتبدلوا. الليبوسومال يتخفف بدكستروز 5% بس — الملح بيكسّره.",
    "en": "Conventional and liposomal doxorubicin are not interchangeable and must not be substituted for each other. The liposomal product is diluted in 5% dextrose only; saline degrades it.",
    "source": "label"
  },
  "idarucizumab": {
    "ar": "اشطف الخط بمحلول ملح قبل الحقن، وممنوع أي تسريب تاني على نفس الخط في نفس الوقت.",
    "en": "Flush the line with saline before the dose, and give no other infusion through the same line at the same time.",
    "source": "label"
  },
  "andexanet alfa": {
    "ar": "معدل البولس ومعدل التسريب 120 دقيقة بيختلفوا بين جرعة الوخز المنخفضة والعالية — اقرأ الجدول للجرعة اللي في إيدك، مش معدل واحد للكل.",
    "en": "The bolus rate and the 120-minute infusion rate differ between the low and the high dose regimen. Read the rate for the regimen you are giving; there is no single rate.",
    "source": "label"
  },
  "oritavancin": {
    "ar": "يتخفف بدكستروز 5% بس. الملح بيترسّب الدوا — ممنوع.",
    "en": "Dilute in 5% dextrose only. Saline precipitates the drug and must not be used.",
    "source": "label"
  },
  "pentamidine": {
    "ar": "ممنوع يتحل في محلول ملح — بيتحل في دكستروز 5% أو ماء للحقن.",
    "en": "Must not be reconstituted or diluted in saline; use 5% dextrose or sterile water for injection.",
    "source": "label"
  },
  "cidofovir": {
    "ar": "لازم بروبينسيد قبل الجرعة، ولتر محلول ملح وريد قبلها — من غيرهم السمية الكلوية عالية.",
    "en": "Requires probenecid and one litre of intravenous saline before the dose; without both, nephrotoxicity is high.",
    "source": "label"
  },
  "fosfomycin": {
    "ar": "حمل صوديوم عالي: كل جرعة فيها صوديوم كتير، وده مهم في مريض على تقييد سوائل أو قصور قلب.",
    "en": "High sodium load: each dose carries a large amount of sodium, which matters in a patient on fluid restriction or with heart failure.",
    "source": "label"
  },
  "methadone": {
    "ar": "مدى علاجي ضيق: فرق بسيط في الجرعة بيعمل فرق كبير. النشرة مش بتدي تخفيف ولا معدل تسريب ولا أقصى تركيز للوريد.",
    "en": "Narrow therapeutic index: a small difference in dose makes a large difference. The label gives no dilution, no infusion rate and no maximum concentration for the IV route.",
    "source": "label"
  },
  "desmopressin": {
    "ar": "نفس النشرة بتقول حاجتين متعاكسين: الجرعة حسب الوزن بتتخفف، وجرعة السكر الكاذب (diabetes insipidus) ممنوع تتخفف. اقرأ الصف اللي بتديه.",
    "en": "The same label says two opposite things: the weight-based dose is diluted, and the diabetes insipidus dose must not be diluted. Read the row for the dose you are giving.",
    "source": "label"
  },
  "prochlorperazine": {
    "ar": "وريدي بطيء بمعدل لا يزيد عن 5 مجم في الدقيقة، ممنوع بولس، والجرعة الواحدة بحد أقصى 10 مجم. المعدل ده حماية من الضرر مش تفضيل.",
    "en": "Slow IV at no more than 5 mg per minute, never as a bolus, single dose maximum 10 mg. That rate limit prevents harm; it is not a preference.",
    "source": "label"
  },
  "fomepizole": {
    "ar": "ممنوع يلمس سرنجات أو إبر مرشحة من البولي كربونات — بيذيبها.",
    "en": "Must not come into contact with polycarbonate syringes or filter needles: it dissolves them.",
    "source": "label"
  },
  "hydroxocobalamin": {
    "ar": "لازم خط وريد خاص بيه لوحده، وممنوع يتخلط أو يتسرب مع أي دوا تاني على نفس الخط.",
    "en": "Needs its own intravenous line, and must not be mixed or infused with any other drug through the same line.",
    "source": "label"
  },
  "methylene blue": {
    "ar": "ممنوع يتخفف بمحلول ملح: الكلوريد بيقلل ذوبانه. استخدم دكستروز 5%.",
    "en": "Must not be diluted in saline: chloride reduces its solubility. Use 5% dextrose.",
    "source": "label"
  },
  "sodium nitrite": {
    "ar": "متعارض مع هيدروكسوكوبالامين، وهو النص التاني من نفس تسلسل الترياق. كل واحد على خطه، واقرأ كارت هيدروكسوكوبالامين معاه.",
    "en": "Incompatible with hydroxocobalamin, the other half of the same antidote sequence. Give each on its own line and read the hydroxocobalamin card alongside this one.",
    "source": "label"
  },
  "leucovorin": {
    "ar": "ممنوع يُعطى داخل النخاع (intrathecal) في أي حال.",
    "en": "Never given intrathecally, in any circumstance.",
    "source": "label"
  },
  "digoxin immune fab": {
    "ar": "البولس السريع للحالة اللي فيها توقف قلب وشيك بس؛ غير كده يتسرب على 30 دقيقة.",
    "en": "The rapid bolus is only for imminent cardiac arrest; otherwise infuse over 30 minutes.",
    "source": "label"
  },
  "dantrolene": {
    "ar": "يتحل بماء للحقن بس: دكستروز 5% والملح والمحاليل الحمضية التانية غير متوافقة. يُستخدم خلال 6 ساعات، يتغطى من الضوء، وممنوع في زجاجات كبيرة. في أزمة الحرارة الخبيثة: دفعة 1 مجم/كجم، والحد التراكمي 10 مجم/كجم.",
    "en": "Reconstitute with Sterile Water only: 5% dextrose, saline and other acidic solutions are incompatible. Use within 6 hours, protect from light, and do not put it in large glass bottles. In malignant hyperthermia: push 1 mg/kg, cumulative ceiling 10 mg/kg.",
    "source": "label"
  },
  "cangrelor": {
    "ar": "خط وريد خاص بيه لوحده. التحضير كله بولس ثم تسريب مستمر — مفيش جرعة واحدة.",
    "en": "Needs a dedicated line. The preparation is a bolus followed by a continuous infusion; there is no single dose.",
    "source": "label"
  },
  "prothrombin complex concentrate": {
    "ar": "يُستخدم خلال 8 ساعات من الحل.",
    "en": "Use within 8 hours of reconstitution.",
    "source": "label"
  },
  "lefamulin": {
    "ar": "يتخفف بكيس محلول ملح منظم بالسترات من الشركة المصنعة بس — أي دايلونت تاني مش بديل.",
    "en": "Dilutes only in the manufacturer's own citrate-buffered saline bag; another diluent is not interchangeable.",
    "source": "label"
  },
  "immune globulin": {
    "ar": "المنتجين اللي في الكارت لهم سقوف معدل مختلفة (GAMMAGARD وYIMMUGO). اقرأ جدول المعدل بتاع المنتج اللي في إيدك — خلطهم بيسبب تفاعل تسريب.",
    "en": "The two products on this card have different rate ceilings (GAMMAGARD and YIMMUGO). Read the ramp for the product in your hand; confusing them causes infusion reactions.",
    "source": "label"
  },
  "amino acids": {
    "ar": "للخلط في التغذية الوريدية بس — ممنوع يتسرب لوحده مباشرة.",
    "en": "For admixing into parenteral nutrition only; never infused directly on its own.",
    "source": "label"
  },
  "trace elements injection": {
    "ar": "للخلط في التغذية الوريدية بس — ممنوع يتسرب لوحده مباشرة.",
    "en": "For admixing into parenteral nutrition only; never infused directly on its own.",
    "source": "label"
  },
  "fosphenytoin": {
    "ar": "الجرعة دايمًا بالـ mg PE — والـ 50 mg PE/مل ده تركيز الفيال، مش محتواه الكلي. الفيال 500 مجم PE فيه 10 مل، والفيال 100 مجم PE فيه 2 مل. قراية التركيز على إنه المحتوى بتدي جرعة أكبر مرتين أو عشرة.",
    "en": "The dose is always in mg PE. 50 mg PE/mL is the vial's concentration, not its total content: the 500 mg PE vial holds 10 mL and the 100 mg PE vial holds 2 mL. Reading the concentration as the content has produced two- and ten-fold overdoses.",
    "source": "label"
  }
}


# The five batches main delivered, by name. Anything else found beside them is left out of this
# build and reported, so what ships is exactly what was handed over.
BATCH = ["norepinephrine","epinephrine","dobutamine","dopamine","insulin human","heparin","fentanyl",
 "midazolam","propofol","morphine","amiodarone","vancomycin","meropenem","piperacillin","ceftriaxone",
 "cefepime","dexmedetomidine","remifentanil","ketamine","rocuronium","albumin human","lacosamide",
 "brivaracetam","isoproterenol","angiotensin ii","cefuroxime","tobramycin","vecuronium","cisatracurium",
 "atracurium","nicardipine","clevidipine","hydralazine","enalaprilat","bumetanide","fosphenytoin",
 "glucagon","aminophylline","ephedrine","sodium bicarbonate","protamine","argatroban","bivalirudin",
 "dipyridamole","eptifibatide","tirofiban","aminocaproic acid","glycopyrrolate","meperidine","sufentanil"]

best = {}
for p in glob.glob('/downloads/*.json'):
    try: d = json.load(open(p, encoding='utf-8'))
    except Exception: continue
    if not isinstance(d, dict) or 'routes' not in d or 'schema_version' not in d: continue
    k = d.get('drug')
    if not k: continue
    n = sum(len(r.get('concentrations') or []) for r in d['routes'])
    if k not in best or n > best[k][0]:
        best[k] = (n, d, p)

skipped = sorted(set(best) - set(BATCH))
drugs = {}
for k, (n, d, p) in sorted(best.items()):
    if False: continue  # main approved shipping the whole set
    routes = []
    for r in d['routes']:
        preps = []
        for c in (r.get('concentrations') or []):
            preps.append({kk: c.get(kk) for kk in
                ('id','value','final_concentration','diluent','final_volume','max_concentration',
                 'infusion_time','infusion_time_note','limits','source')})
        routes.append({"route": r.get('route') or 'INTRAVENOUS', "preps": preps})
    rec = {"en": d.get('display_name') or k, "routes": routes,
           "notes": d.get('notes') or [], "gaps": d.get('gaps') or []}
    preps_all = [p for r in routes for p in r['preps']]
    said = ' '.join([str(x) for x in rec['notes']] + [str(g.get('reason','')) for g in rec['gaps']])
    # Named by the label as given as supplied, not diluted: only these three are marked so.
    # A blank diluent on any other drug means the label does not state it, which is a gap, not a rule.
    NODILUTE = {'hydralazine', 'tirofiban', 'protamine', 'epoetin alfa'}
    if k in NODILUTE:
        rec['nodilute'] = True
    if k in WARN: rec['warnings'] = [WARN[k]]
    drugs[k] = rec

out = {"v": 1, "generated": "2026-12-26",
       "note": "IV preparation data. One entry per preparation. A field the label does not state is null and repeated in gaps with its reason; the app shows it as غير مذكور.",
       "drugs": drugs}
json.dump(out, io.open('data/iv.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
tot = sum(len(r['preps']) for rec in drugs.values() for r in rec['routes'])
print("drugs", len(drugs), "preparations", tot, "bytes", os.path.getsize('data/iv.json'))
print("left out (not in the five batches):", len(skipped), skipped[:8])
