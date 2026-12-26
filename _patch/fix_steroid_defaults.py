#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dexamethasone and methylprednisolone open on the intravenous product.

Same class as the dangerous twelve: the page served the oral tablet while the ICU use is
the intravenous dose. Dexamethasone already stores the sodium phosphate injection with
INTRAVENOUS among its routes, so it only needs to move to the front. Methylprednisolone
stores an oral tablet and a multi-route compounding kit, not the succinate injection, so
that document is fetched and attached first.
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

def load(key):
    for p in sorted(glob.glob("data/*.json")):
        if not os.path.basename(p)[0].isupper():
            continue
        d = json.load(io.open(p, encoding="utf-8"))
        if key in d:
            return p, d
    raise SystemExit("key not found: " + key)

# --- dexamethasone: the sodium phosphate injection is already stored, move it to the front
p, d = load("dexamethasone")
g = d["dexamethasone"]["g"]
iv = [i for i, x in enumerate(g) if "INTRAVENOUS" in (x.get("r") or "").upper()]
assert iv, "dexamethasone has no intravenous document"
if iv[0] != 0:
    g.insert(0, g.pop(iv[0]))
    d["dexamethasone"]["g"] = g
    json.dump(d, io.open(p, "w", encoding="utf-8"), ensure_ascii=False)
print("dexamethasone groups:", [(x.get("r"), ((x.get("l") or {}).get("openfda") or {}).get("brand_name")) for x in g])

# --- methylprednisolone: attach the succinate injection
chosen = None
for cand in api('openfda.generic_name:"methylprednisolone sodium succinate"+AND+openfda.route:"INTRAVENOUS"'):
    routes = [r.upper() for r in ((cand.get("openfda") or {}).get("route") or [])]
    if "INTRAVENOUS" not in routes or not cand.get("dosage_and_administration"):
        continue
    chosen = cand
    break
if not chosen:
    raise SystemExit("no methylprednisolone succinate IV label accepted")
brand = ((chosen.get("openfda") or {}).get("brand_name") or [""])[0]
print("methylprednisolone IV:", brand, chosen.get("set_id"), chosen.get("effective_time"))
p, d = load("methylprednisolone")
sid = chosen.get("set_id")
entry = {"r": "INTRAVENOUS", "l": section(chosen)}
old = [x for x in d["methylprednisolone"]["g"] if (x.get("l") or {}).get("set_id") != sid]
d["methylprednisolone"]["g"] = [entry] + old
json.dump(d, io.open(p, "w", encoding="utf-8"), ensure_ascii=False)
print("methylprednisolone groups:", [(x.get("r"), ((x.get("l") or {}).get("openfda") or {}).get("brand_name")) for x in d["methylprednisolone"]["g"]][:3])

# --- the declared form on the page
idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open("app.%s.js" % cur, encoding="utf-8").read()
for key, old_e, new_e in [
    ("dexamethasone", '"dexamethasone":{"b":"Dexamethasone","f":"فموي","e":"oral","r":"ORAL"}',
     '"dexamethasone":{"b":"Dexamethasone Sodium Phosphate","f":"وريدي","e":"intravenous","r":"INTRAVENOUS"}'),
    ("methylprednisolone", '"methylprednisolone":{"b":"MethylPREDNISolone","f":"فموي","e":"oral","r":"ORAL"}',
     '"methylprednisolone":{"b":"Methylprednisolone Sodium Succinate","f":"وريدي","e":"intravenous","r":"INTRAVENOUS"}'),
]:
    if old_e not in s:
        m = re.search(r'"%s":\{[^}]*\}' % key, s)
        print("FORM ENTRY for %s is: %s" % (key, m.group(0) if m else "NOT FOUND"))
        continue
    s = s.replace(old_e, new_e)
    print("declared form updated:", key)

h = hashlib.sha256()
for f in sorted(glob.glob("data/*.json"), key=os.path.basename):
    h.update(os.path.basename(f).encode("utf-8"))
    h.update(open(f, "rb").read())
stamp = h.hexdigest()[:12]
m = re.search(r'sg="([0-9a-f]{12})"', s)
s2 = s.replace('sg="%s"' % m.group(1), 'sg="%s"' % stamp, 1)
css = io.open("assets/app.css", encoding="utf-8").read()
build = hashlib.sha256((s2 + css).encode("utf-8")).hexdigest()[:12]
io.open("app.%s.js" % build, "w", encoding="utf-8").write(s2)
io.open("/tmp/steroid_id", "w").write(build)
io.open("/tmp/steroid_stamp", "w").write(stamp)
print("stamp", stamp, "build", build)
