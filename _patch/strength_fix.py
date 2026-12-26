#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Attach the ampoule the Egyptian national cart names, where the app served a premix.

The national list gives the strength; the app's page must open on a document that states
that same strength. Each candidate is accepted only when its own dosage-forms text states
the national strength and its openfda route matches the ICU route.
"""
import glob, io, json, os, re, urllib.parse, urllib.request

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
KEEP = ["indications_and_usage", "dosage_and_administration", "dosage_forms_and_strengths",
        "contraindications", "warnings", "warnings_and_cautions", "boxed_warning",
        "pregnancy", "nursing_mothers", "use_in_specific_populations", "pediatric_use",
        "geriatric_use", "drug_interactions", "overdosage", "description", "how_supplied",
        "storage_and_handling", "adverse_reactions", "clinical_pharmacology"]

def api(search, limit=40):
    url = "https://api.fda.gov/drug/label.json?search=" + urllib.parse.quote(search, safe=':+"') + "&limit=%d" % limit
    try:
        return json.load(urllib.request.urlopen(url, timeout=30)).get("results", [])
    except Exception as e:
        print("   api error:", e)
        return []

def section(res):
    l = {}
    for k in KEEP:
        v = res.get(k)
        if not v:
            continue
        l[k] = " ".join(str(x) for x in v) if isinstance(v, list) else str(v)
    of = res.get("openfda") or {}
    l["openfda"] = {k: of.get(k) for k in ("generic_name", "brand_name", "manufacturer_name", "route", "product_type") if of.get(k)}
    l["set_id"] = res.get("set_id") or ""
    l["effective_time"] = res.get("effective_time") or ""
    l["tables"] = {}
    return l

# drug, search, route must contain, regex the dosage forms must match, reject regex
PLAN = [
    ("epinephrine", 'openfda.generic_name:"epinephrine"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS",
     r"1\s*mg\s*/\s*mL|1\s*mg/mL", r"auto-?injector|epipen|auvi|0\.1\s*mg/mL|1\s*mg/10\s*mL"),
    ("midazolam", 'openfda.generic_name:"midazolam hydrochloride"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS",
     r"5\s*mg\s*/\s*mL|5\s*mg/mL", r"in sodium chloride|premixed|1\s*mg/mL|2\s*mg/mL"),
    ("calcium gluconate", 'openfda.generic_name:"calcium gluconate"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS",
     r"10%|100\s*mg\s*/\s*mL|1000\s*mg", r"in sodium chloride|premix|in dextrose"),
    ("dopamine", 'openfda.generic_name:"dopamine hydrochloride"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS",
     r"40\s*mg\s*/\s*mL|200\s*mg\s*/\s*5\s*mL", r"in 5% dextrose|dextrose injection|premix"),
    ("heparin", 'openfda.generic_name:"heparin sodium"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS",
     r"5,?000\s*(USP\s*)?units?\s*(per|/)\s*mL", r"in sodium chloride|in dextrose|premix|flush|lock"),
    ("albuterol", 'openfda.generic_name:"albuterol sulfate"+AND+openfda.route:"RESPIRATORY (INHALATION)"', "RESPIRATORY (INHALATION)",
     r"inhalation solution|2\.5\s*mg\s*/\s*3\s*mL|5\s*mg\s*/\s*3\s*mL", r"inhaler|aerosol|hfa|nebulizer.*aerosol"),
    ("dextrose", 'openfda.generic_name:"dextrose"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS",
     r"25%|25\s*g/100\s*mL|250\s*mg/mL", r"in sodium chloride|in water for injection.*potassium|amino acid|parenteral nutrition"),
]

def load(key):
    for f in sorted(glob.glob("data/*.json")):
        if not os.path.basename(f)[0].isupper():
            continue
        d = json.load(io.open(f, encoding="utf-8"))
        if key in d:
            return f, d
    return None, None

report = []
for drug, search, route, want, reject in PLAN:
    p, d = load(drug)
    if not p:
        report.append((drug, "not in data", "", ""))
        continue
    chosen = None
    for cand in api(search):
        of = cand.get("openfda") or {}
        routes = [r.upper() for r in (of.get("route") or [])]
        if route not in routes:
            continue
        forms = " ".join(str(x) for x in (cand.get("dosage_forms_and_strengths") or []))
        if not forms or not re.search(want, forms, re.I) or re.search(reject, forms, re.I):
            continue
        chosen = cand
        break
    if not chosen:
        report.append((drug, "NO LABEL ACCEPTED", "", ""))
        print("MISS  %-20s no label states the national strength" % drug)
        continue
    of = chosen.get("openfda") or {}
    brand = (of.get("brand_name") or [""])[0]
    forms = re.sub(r"\s+", " ", " ".join(str(x) for x in (chosen.get("dosage_forms_and_strengths") or [])))[:150]
    entry = {"r": route, "l": section(chosen)}
    sid = entry["l"]["set_id"]
    old = [x for x in d[drug]["g"] if (x.get("l") or {}).get("set_id") != sid]
    d[drug]["g"] = [entry] + old
    json.dump(d, io.open(p, "w", encoding="utf-8"), ensure_ascii=False)
    print("ADDED %-20s %-38s %s" % (drug, brand[:36], entry["l"]["effective_time"]))
    print("      forms: %s" % forms)
    report.append((drug, brand, sid, entry["l"]["effective_time"]))
json.dump(report, io.open("/tmp/strength.json", "w"))
