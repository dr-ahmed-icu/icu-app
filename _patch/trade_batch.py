#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fetch the next batch of Egyptian trade names from the pharmacy catalogue.

A product is kept only when the catalogue's own ingredient field holds exactly one ingredient:
a combination product never lands on a single-agent card.
Usage: trade_batch.py <count>
"""
import json, re, sys, urllib.parse, urllib.request, glob, os, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 50

PRI = ["cef","penem","cillin","mycin","floxacin","azole","vir","pril","olol","dipine","sartan","statin","parin",
       "xaban","gatran","dopa","amine","epine","fentanil","morfin","zepam","zolam","propofol","ketamine","curonium",
       "caine","insulin","heparin","warfarin","digoxin","amiodarone","adenosine","atropine","glyco","ondansetron",
       "metoclopramide","dexamethasone","prednis","hydrocortisone","furosemide","bumetanide","mannitol","salbutamol",
       "ipratropium","theophylline","nitro","nicardipine","labetalol","hydralazine","esmolol","milrinone","vasopressin",
       "levothyroxine","methotrexate","azathioprine","cyclosporin","tacrolimus","mycophenolate","sitagliptin","metformin",
       "gliclazide","empagliflozin","levetiracetam","phenytoin","valproate","lamotrigine","haloperidol","quetiapine",
       "olanzapine","risperidone","sertraline","fluoxetine","amitriptyline","gabapentin","pregabalin","tramadol"]

def get(q):
    url = "https://pharonline.com/search?q=" + urllib.parse.quote(q)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read()
        # A zero answer is only an answer when the catalogue actually answered.
        if not body.lstrip().startswith(b'['):
            raise SystemExit("BLOCKED: catalogue did not return JSON (rate limit or block page) — stop and retry later")
        return json.loads(body)
    except SystemExit:
        raise
    except Exception as e:
        print("  ! fetch failed", q, e); return []

def norm(s): return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()
def single(x):
    ing = x.get('active_ingredient') or ''
    return len([p for p in re.split(r'\s*;\s*', ing) if p.strip()]) == 1
def firstword(s):
    s = re.sub(r'[\d\.\,\-/]+', ' ', (s or '')).strip()
    return s.split()[0] if s.split() else ''

D = {}
for f in glob.glob('data/[A-Z].json'): D.update(json.load(open(f, encoding='utf-8')))
doc = json.load(open('data/trade-eg.json', encoding='utf-8'))
done = set(doc['drugs'])
unc = [k for k in sorted(D) if k not in done]
pri = [k for k in unc if any(p in k for p in PRI)]
rest = [k for k in unc if k not in pri]
batch = (pri + rest)[:N]
print("batch size", len(batch), "| uncovered before", len(unc))
stats = []
for k in batch:
    items = [x for x in get(k) if single(x)]
    counts = {}
    for x in items:
        w = firstword(x.get('active_ingredient')); counts[w] = counts.get(w, 0) + 1
    namehit = [x for x in items if all(t in norm(x.get('name_en')) + ' ' + norm(x.get('active_ingredient')) for t in norm(k).split())]
    if namehit: keep = items
    elif counts:
        tok = max(counts, key=counts.get); keep = [x for x in items if firstword(x.get('active_ingredient')) == tok]
    else: keep = []
    seen = set(); names = []
    for x in keep:
        kk = (norm(x.get('name_en') or ''), x.get('strength'))
        if kk in seen: continue
        seen.add(kk)
        names.append({"ar": x.get('name_ar') or '', "en": x.get('name_en') or '', "strength": x.get('strength') or '',
                      "form": x.get('drug_form') or '', "maker": x.get('manufacturer') or '', "url": x.get('details_url') or ''})
    doc['drugs'][k] = {"names": names}
    stats.append((k, len(names)))
    time.sleep(0.2)
json.dump(doc, open('data/trade-eg.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(doc, open('curation/trade-eg.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
cov = sum(1 for v in doc['drugs'].values() if v['names']); tot = sum(len(v['names']) for v in doc['drugs'].values())
print("batch with names", sum(1 for _, n in stats if n), "names", sum(n for _, n in stats))
print("empty in batch:", [k for k, n in stats if not n])
print("TOTAL drugs", len(doc['drugs']), "covered", cov, "names", tot, "| app drugs", len(D))
