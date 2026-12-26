#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Arabic-name pass for trade cards that are still empty.

The Arabic name is taken from the catalogue itself, never written here: the English generic search
returns combination products whose ingredient list prints the Arabic name of that molecule, and
that Arabic token is then searched on its own. A product is kept only when its ingredient list
holds exactly one ingredient, the same rule as every other pass.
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
def arabic_tokens(x):
    ing = x.get('active_ingredient') or ''
    out = []
    for part in re.split(r'\s*;\s*', ing):
        part = re.sub(r'[\d\.\,\-/()]+', ' ', part).strip()
        toks = [t for t in part.split() if re.search(r'[\u0600-\u06FF]', t)]
        if toks: out.append(' '.join(toks[:2]))
    return out
doc = json.load(open('data/trade-eg.json', encoding='utf-8'))
empties = [k for k, v in doc['drugs'].items() if not v['names']]
print("empty before:", len(empties))
filled, unresolved = [], []
for k in empties:
    print(" ..", k, flush=True)
    hits = get(k)
    cand = []
    for x in hits:
        cand += arabic_tokens(x)
    cand = [c for c in dict.fromkeys(cand) if len(c) > 4]
    names = []
    for c in cand[:3]:
        for x in get(c):
            if not single(x): continue
            nm = x.get('name_en') or ''
            names.append({"ar": x.get('name_ar') or '', "en": nm, "strength": x.get('strength') or '',
                          "form": x.get('drug_form') or '', "maker": x.get('manufacturer') or '',
                          "url": x.get('details_url') or '', "via_ar": c})
        time.sleep(0.2)
        if names: break
    if names:
        doc['drugs'][k] = {"names": names, "arabic_pass": cand[:2]}
        filled.append((k, len(names), cand[:2]))
        print("  filled", k, len(names), "via", cand[:2], flush=True)
        json.dump(doc, open('data/trade-eg.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
        json.dump(doc, open('curation/trade-eg.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
    else:
        unresolved.append(k)
json.dump(doc, open('data/trade-eg.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(doc, open('curation/trade-eg.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
cov = sum(1 for v in doc['drugs'].values() if v['names']); tot = sum(len(v['names']) for v in doc['drugs'].values())
print("filled", len(filled), "of", len(empties))
print("still empty:", unresolved)
print("TOTAL covered", cov, "names", tot)
