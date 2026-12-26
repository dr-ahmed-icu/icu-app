#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Second pass for empty trade cards: query the catalogue by the brand names the label itself carries.

The brand names come from the drug's own label record (openfda.brand_name), so nothing here is a
name this script made up. A product is kept only when its ingredient field holds exactly one
ingredient, same rule as the generic pass.
"""
import json, re, glob, urllib.parse, urllib.request, time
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
    except Exception:
        return []
def norm(s): return re.sub(r'[^a-z0-9]+',' ',(s or '').lower()).strip()
def single(x):
    ing = x.get('active_ingredient') or ''
    return len([p for p in re.split(r'\s*;\s*', ing) if p.strip()]) == 1
D = {}
for f in glob.glob('data/[A-Z].json'): D.update(json.load(open(f, encoding='utf-8')))
doc = json.load(open('data/trade-eg.json', encoding='utf-8'))
empties = [k for k, v in doc['drugs'].items() if not v['names']]
print("empty cards to retry:", len(empties))
filled = []
for k in empties:
    rec = D.get(k) or {}
    brands = []
    for g in rec.get('g', []):
        of = (g.get('l') or {}).get('openfda') or {}
        brands += of.get('brand_name') or []
    brands = [b for b in dict.fromkeys(brands) if b and len(b) > 3]
    names, tried = [], []
    for b in brands[:4]:
        tried.append(b)
        for x in get(b):
            if not single(x): continue
            nm = (x.get('name_en') or '')
            # the catalogue's own record must carry the brand we searched for
            if norm(b.split()[0]) not in norm(nm): continue
            names.append({"ar": x.get('name_ar') or '', "en": nm, "strength": x.get('strength') or '',
                          "form": x.get('drug_form') or '', "maker": x.get('manufacturer') or '',
                          "url": x.get('details_url') or ''})
        time.sleep(0.2)
    if names:
        doc['drugs'][k] = {"names": names, "brand_pass": True}
        filled.append((k, len(names), tried))
        print("  filled", k, len(names), "via", tried[:3])
json.dump(doc, open('data/trade-eg.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(doc, open('curation/trade-eg.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
cov = sum(1 for v in doc['drugs'].values() if v['names']); tot = sum(len(v['names']) for v in doc['drugs'].values())
print("filled", len(filled), "| TOTAL covered", cov, "names", tot)
print("still empty:", [k for k,v in doc['drugs'].items() if not v['names']])
