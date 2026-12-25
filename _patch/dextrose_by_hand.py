#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dextrose: the two plain IV solutions, picked and checked by hand.

D5W: set_id 085614c7 — "Dextrose Injection USP (5% and 10%)", single-dose containers,
dosage section opens "Only for intravenous infusion", with peripheral/central vein rules.
D50W: set_id 4ed365da — "50% (25 g/50 mL) (500 mg/mL) ... single-dose", dosage section
opens "Only for intravenous infusion. Do not administer subcutaneously or intramuscularly."
Both are direct-infusion solutions; neither is a bulk package and neither is an admixture.
"""
import json, re, urllib.parse, urllib.request, io, hashlib, os

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)

PICK = [
    ("INTRAVENOUS", "085614c7-ada4-4e2c-87c0-c9bc2f18365a", "Only for intravenous infusion"),
    ("INTRAVENOUS,50% DEXTROSE", "4ed365da-4e62-4329-c1b9-c197ab4fb6e1", "Only for intravenous infusion"),
]
KEEP = ["indications_and_usage", "dosage_and_administration", "dosage_forms_and_strengths",
        "contraindications", "warnings", "warnings_and_cautions", "boxed_warning",
        "pregnancy", "nursing_mothers", "use_in_specific_populations", "pediatric_use",
        "geriatric_use", "drug_interactions", "overdosage", "description", "how_supplied",
        "storage_and_handling", "adverse_reactions"]

def fetch(sid):
    q = 'set_id:"%s"' % sid
    url = "https://api.fda.gov/drug/label.json?search=" + urllib.parse.quote(q, safe=':+"') + "&limit=1"
    d = json.load(urllib.request.urlopen(url, timeout=30))
    return d["results"][0]

def section(res):
    l = {}
    for k in KEEP:
        v = res.get(k)
        if not v:
            continue
        if isinstance(v, list):
            v = " ".join(str(x) for x in v)
        l[k] = str(v)
    of = res.get("openfda") or {}
    l["openfda"] = {k: of.get(k) for k in ("generic_name", "brand_name", "manufacturer_name", "route", "product_type") if of.get(k)}
    l["set_id"] = res.get("set_id") or ""
    l["effective_time"] = res.get("effective_time") or ""
    l["tables"] = {}
    return l

routes = []
for route, sid, proof in PICK:
    res = fetch(sid)
    dose = " ".join(res.get("dosage_and_administration") or [])
    forms = " ".join(res.get("dosage_forms_and_strengths") or [])
    assert proof in dose, "the label no longer says: " + proof
    assert "bulk package" not in (dose + forms).lower(), "bulk package, not a direct infusion"
    assert re.search(r"\b(5|10|50)\s*%", forms), "no concentration in the label's forms section"
    print("checked", sid, "->", (res.get("openfda", {}).get("brand_name") or [""])[0],
          "| forms:", forms[:90])
    routes.append({"r": route, "l": section(res)})

p = "data/D.json"
d = json.load(open(p, encoding="utf-8"))
old = [x for x in d["dextrose"]["g"] if (x.get("r") or "").upper() not in ("INTRAVENOUS", "INTRAVENOUS,50% DEXTROSE")]
d["dextrose"]["g"] = routes + old
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False)
print("dextrose routes now:", [(x["r"], ((x["l"].get("openfda") or {}).get("brand_name") or [""])[0]) for x in d["dextrose"]["g"]])

# the route label and its English, so the two solutions are told apart
try:
    old_id = io.open("/tmp/guard_id").read().strip()
    if not os.path.exists("app.%s.js" % old_id):
        raise IOError
except Exception:
    old_id = re.search(r"app\.([0-9a-f]{12})\.js\?v=", io.open("index.html", encoding="utf-8").read()).group(1)
raw = io.open("app.%s.js" % old_id, encoding="utf-8").read()
a = 'rc={INTRAVENOUS:"وريدي",'
assert raw.count(a) == 1
raw = raw.replace(a, 'rc={INTRAVENOUS:"وريدي","INTRAVENOUS,50% DEXTROSE":"وريدي 50% (D50W)",')
b = '"الحاسبات":"Calculations",'
assert raw.count(b) == 1
raw = raw.replace(b, b + '"وريدي 50% (D50W)":"IV 50% (D50W)",')
css = io.open("assets/app.css", encoding="utf-8").read()
new_id = hashlib.sha256((raw + css).encode()).hexdigest()[:12]
io.open("app.%s.js" % new_id, "w", encoding="utf-8").write(raw)
io.open("/tmp/dex_id", "w").write(new_id)
print("new build id:", new_id)
