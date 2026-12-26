#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Second pass over still-empty cards, keyed by every alias the app already ships for that
drug (Arabic spellings and Latin brand names). Single-ingredient products only; the six
approved combination cards keep their own rule elsewhere."""
import json, re, sys, glob, os, io
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
res = json.load(open(sys.argv[1], encoding='utf-8'))['queries']
bad = [q['q'] for q in res if not q['ok']]
if bad:
    print("ABORT: %d queries did not return JSON: %s" % (len(bad), bad[:5])); sys.exit(3)
idx = io.open('index.html', encoding='utf-8').read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open('app.%s.js' % cur, encoding='utf-8').read()
alias = {}
for m in re.finditer(r'\{generic:"([^"]+)",ar:\[([^\]]*)\](?:,en:\[([^\]]*)\])?', s):
    g = m.group(1)
    ars = [json.loads('"' + x + '"') for x in re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(2) or '')]
    ens = [json.loads('"' + x + '"') for x in re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(3) or '')]
    alias[g] = ens + ars
def norm(x): return re.sub(r'[^a-z0-9]+', ' ', (x or '').lower()).strip()
def single(x):
    ing = x.get('active_ingredient') or ''
    return len([p for p in re.split(r'\s*;\s*', ing) if p.strip()]) == 1
doc = json.load(open('data/trade-eg.json', encoding='utf-8'))
filled = []
for q in res:
    key = q['q']
    drugs = [g for g, al in alias.items() if key in al]
    if not drugs: continue
    for drug in drugs:
        cur_card = doc['drugs'].get(drug) or {"names": []}
        if cur_card.get('names'): continue
        if len(key) < 5:
            print("  skip short key", key); continue
        # the product must actually be this drug: its own generic in the Latin name, or one
        # of the drug's Arabic spellings inside the catalogue's ingredient line
        toks = [t for t in norm(drug).split() if len(t) > 3]
        ars = [a for a in alias[drug] if re.search(r'[\u0600-\u06FF]', a) and len(a) >= 5]
        def is_this_drug(x):
            nm = norm(x.get('name_en'))
            if toks and all(t in nm for t in toks): return True
            ing = x.get('active_ingredient') or ''
            return any(a in ing for a in ars)
        items = [x for x in q['items'] if single(x) and is_this_drug(x)]
        if not items: continue
        seen = set(); names = []
        for x in items:
            kk = (norm(x.get('name_en') or ''), x.get('strength'))
            if kk in seen: continue
            seen.add(kk)
            names.append({"ar": x.get('name_ar') or '', "en": x.get('name_en') or '', "strength": x.get('strength') or '',
                          "form": x.get('drug_form') or '', "maker": x.get('manufacturer') or '',
                          "url": x.get('details_url') or ''})
        doc['drugs'][drug] = {"names": names}
        filled.append((drug, key, len(names)))
        print("  filled", drug, "via", key, len(names))
json.dump(doc, open('data/trade-eg.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(doc, open('curation/trade-eg.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
D = {}
for f in glob.glob('data/[A-Z].json'): D.update(json.load(open(f, encoding='utf-8')))
dr = doc['drugs']
cov = [k for k in D if k in dr and dr[k]['names']]
print("filled", len(filled))
print("APP covered", len(cov), "of", len(D), "| names", sum(len(dr[k]['names']) for k in cov))
