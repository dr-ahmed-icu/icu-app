#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add nalbuphine (FDA label) as a drug entry with its label sections."""
import json, urllib.parse, urllib.request, io, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
KEEP = ["indications_and_usage","dosage_and_administration","dosage_forms_and_strengths","boxed_warning",
        "contraindications","warnings_and_cautions","drug_interactions","overdosage","use_in_specific_populations",
        "pregnancy","pediatric_use","geriatric_use","description","how_supplied","storage_and_handling","adverse_reactions"]

def fetch(generic, route):
    q = 'openfda.generic_name:"%s"+AND+openfda.route:"%s"' % (generic, route)
    url = "https://api.fda.gov/drug/label.json?search=" + urllib.parse.quote(q, safe=':+"') + "&limit=5"
    with urllib.request.urlopen(url, timeout=40) as r:
        d = json.load(r)
    for res in d.get("results", []):
        of = res.get("openfda") or {}
        if route not in [x.upper() for x in (of.get("route") or [])]: continue
        if not res.get("dosage_and_administration"): continue
        return res
    return None

def build(generic, route):
    res = fetch(generic, route)
    if not res: return None
    l = {}
    for k in KEEP:
        v = res.get(k)
        if v: l[k] = v[0] if isinstance(v, list) else v
    if "warnings_and_cautions" not in l and res.get("warnings"):
        l["warnings_and_cautions"] = res["warnings"][0]
    l["set_id"] = res.get("set_id")
    l["effective_time"] = res.get("effective_time")
    l["openfda"] = res.get("openfda")
    return {"g": [{"r": route, "l": l}]}

def add(key, generic, route, letter):
    rec = build(generic, route)
    if not rec: print("no label for", generic, route); return False
    f = 'data/%s.json' % letter
    D = json.load(open(f, encoding='utf-8'))
    D[key] = rec
    json.dump(D, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    ix = json.load(open('data/index.json', encoding='utf-8'))
    ix['letters'][key] = letter; ix['count'] = len(ix['letters'])
    json.dump(ix, open('data/index.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print("added", key, "set_id", (rec['g'][0]['l'].get('set_id') or '')[:12], "sections", len(rec['g'][0]['l']))
    return True

if __name__ == "__main__":
    add("nalbuphine", "nalbuphine hydrochloride", "INTRAVENOUS", "N")
