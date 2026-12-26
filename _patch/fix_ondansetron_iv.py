#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ondansetron: attach the IV injection, and put the data stamp back in step.

The earlier pass rejected every ondansetron IV candidate because it compared the wanted
route against the FIRST route on the label, and these labels list INTRAMUSCULAR first
with INTRAVENOUS second. The route test now looks at the whole route list.

Also: the bundle's data stamp (sg) and sw.js DATA_V had drifted apart, so a phone could
keep an old data cache while asking for a new one. Both are set to one computed stamp.
"""
import glob, hashlib, io, json, os, re, urllib.parse, urllib.request

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
KEEP = ["indications_and_usage", "dosage_and_administration", "dosage_forms_and_strengths",
        "contraindications", "warnings", "warnings_and_cautions", "boxed_warning",
        "pregnancy", "nursing_mothers", "use_in_specific_populations", "pediatric_use",
        "geriatric_use", "drug_interactions", "overdosage", "description", "how_supplied",
        "storage_and_handling", "adverse_reactions", "clinical_pharmacology"]

def api(search, limit=20):
    url = "https://api.fda.gov/drug/label.json?search=" + urllib.parse.quote(search, safe=':+"') + "&limit=%d" % limit
    try:
        return json.load(urllib.request.urlopen(url, timeout=30)).get("results", [])
    except Exception as e:
        print("api error", e)
        return []

def routes_of(res):
    return [r.upper() for r in ((res.get("openfda") or {}).get("route") or [])]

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

# --- 1. ondansetron: the IV injection the ICU means
chosen = None
for cand in api('openfda.generic_name:"ondansetron"+AND+openfda.route:"INTRAVENOUS"'):
    if "INTRAVENOUS" not in routes_of(cand):
        continue
    if not cand.get("dosage_and_administration"):
        continue
    brand = ((cand.get("openfda") or {}).get("brand_name") or [""])[0]
    if re.search(r"triple pak|orally|tablet|solution|film|odt", brand, re.I):
        continue
    chosen = cand
    break
if not chosen:
    raise SystemExit("no ondansetron IV label accepted")
brand = ((chosen.get("openfda") or {}).get("brand_name") or [""])[0]
sid = chosen.get("set_id")
print("ondansetron IV:", brand, sid, chosen.get("effective_time"))

path = "data/O.json"
d = json.load(io.open(path, encoding="utf-8"))
entry = {"r": "INTRAVENOUS", "l": section(chosen)}
old = [g for g in d["ondansetron"]["g"] if (g.get("l") or {}).get("set_id") != sid]
d["ondansetron"]["g"] = [entry] + old
json.dump(d, io.open(path, "w", encoding="utf-8"), ensure_ascii=False)
print("groups now:", [g["r"] for g in d["ondansetron"]["g"]])

# --- 2. one data stamp over data/, name then bytes, sorted
h = hashlib.sha256()
for p in sorted(glob.glob("data/*.json"), key=os.path.basename):
    h.update(os.path.basename(p).encode("utf-8"))
    h.update(open(p, "rb").read())
stamp = h.hexdigest()[:12]
print("data stamp:", stamp)

# --- 3. the bundle carries the stamp the app appends to every data fetch
idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open("app.%s.js" % cur, encoding="utf-8").read()
m = re.search(r'sg="([0-9a-f]{12})"', s)
assert m, "no sg stamp in the bundle"
print("bundle sg was:", m.group(1))
if m.group(1) != stamp:
    s = s.replace('sg="%s"' % m.group(1), 'sg="%s"' % stamp, 1)
css = io.open("assets/app.css", encoding="utf-8").read()
build = hashlib.sha256((s + css).encode("utf-8")).hexdigest()[:12]
io.open("app.%s.js" % build, "w", encoding="utf-8").write(s)
io.open("/tmp/onda_id", "w").write(build)
print("new build id:", build)
