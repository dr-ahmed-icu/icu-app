#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply pre-fetched catalogue results (fetched through tools web_fetch, since direct
access from this box is 403) to data/trade-eg.json.

Same keep rule as trade_batch.py: single-ingredient products only, and the generic must
appear in the product's own name/ingredient text, or the ingredient's leading token must
dominate. A query that did not parse as JSON is never written as "no Egyptian product".
"""
import json, re, sys, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
res = json.load(open(sys.argv[1], encoding='utf-8'))['queries']
def norm(s): return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()
def single(x):
    ing = x.get('active_ingredient') or ''
    return len([p for p in re.split(r'\s*;\s*', ing) if p.strip()]) == 1
def firstword(s):
    s = re.sub(r'[\d\.\,\-/]+', ' ', (s or '')).strip()
    return s.split()[0] if s.split() else ''
blocked = [q['q'] for q in res if not q['ok']]
if blocked:
    print("ABORT: %d queries did not return catalogue JSON (block/limit), nothing written: %s" % (len(blocked), blocked[:8]))
    sys.exit(3)
doc = json.load(open('data/trade-eg.json', encoding='utf-8'))
stats = []
for q in res:
    k = q['q']
    items = [x for x in q['items'] if single(x)]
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
json.dump(doc, open('data/trade-eg.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(doc, open('curation/trade-eg.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
cov = sum(1 for v in doc['drugs'].values() if v['names']); tot = sum(len(v['names']) for v in doc['drugs'].values())
print("batch with names", sum(1 for _, n in stats if n), "names", sum(n for _, n in stats))
print("empty in batch:", [k for k, n in stats if not n])
print("TOTAL cards", len(doc['drugs']), "covered", cov, "names", tot)
