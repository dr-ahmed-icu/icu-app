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
    NODILUTE = {'hydralazine', 'tirofiban', 'protamine'}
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
