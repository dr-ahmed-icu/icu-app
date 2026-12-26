#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Arabic-key pass, applied from pre-fetched results. The Arabic key is the app's own search
alias for that drug (the alias dictionary the app already ships), never a name written here.
Same keep rule as every other pass: single-ingredient products only."""
import json, re, sys, glob, os, io
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
res = json.load(open(sys.argv[1], encoding='utf-8'))['queries']
blocked = [q['q'] for q in res if not q['ok']]
if blocked:
    print("ABORT: %d queries did not return JSON: %s" % (len(blocked), blocked[:5])); sys.exit(3)
# alias map from the live bundle
idx = io.open('index.html', encoding='utf-8').read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open('app.%s.js' % cur, encoding='utf-8').read()
alias = {}
for m in re.finditer(r'\{generic:"([^"]+)",ar:\[([^\]]*)\]', s):
    ars = [json.loads('"' + x + '"') for x in re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(2))]
    alias.setdefault(ars[0] if ars else None, m.group(1))
def norm(x): return re.sub(r'[^a-z0-9]+', ' ', (x or '').lower()).strip()
def single(x):
    ing = x.get('active_ingredient') or ''
    return len([p for p in re.split(r'\s*;\s*', ing) if p.strip()]) == 1
doc = json.load(open('data/trade-eg.json', encoding='utf-8'))
filled = []
for q in res:
    key = q['q']; drug = alias.get(key)
    if not drug:
        print("  ? no drug for alias", key); continue
    items = [x for x in q['items'] if single(x)]
    seen = set(); names = []
    for x in items:
        kk = (norm(x.get('name_en') or ''), x.get('strength'))
        if kk in seen: continue
        seen.add(kk)
        names.append({"ar": x.get('name_ar') or '', "en": x.get('name_en') or '', "strength": x.get('strength') or '',
                      "form": x.get('drug_form') or '', "maker": x.get('manufacturer') or '',
                      "url": x.get('details_url') or '', "via_ar": key})
    if names:
        doc['drugs'][drug] = {"names": names, "arabic_pass": [key]}
        filled.append((drug, key, len(names)))
        print("  filled", drug, "via", key, len(names))
    else:
        print("  none", drug, "via", key, "| single-ingredient hits:", len(items), "of", len(q['items']))
json.dump(doc, open('data/trade-eg.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(doc, open('curation/trade-eg.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
cov = sum(1 for v in doc['drugs'].values() if v['names']); tot = sum(len(v['names']) for v in doc['drugs'].values())
print("filled", len(filled), "of", len(res))
print("TOTAL cards", len(doc['drugs']), "covered", cov, "names", tot)
