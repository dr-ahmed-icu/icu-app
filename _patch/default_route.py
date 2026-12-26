#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Group 0 is the document for the form the app says the drug is.

The audit's root cause: the ingest picked a document by date and name, so group 0 was
whatever came first, not what an ICU doctor means. The app already declares, per drug,
the form and route it presents (DRUG_FORM: b brand, f/e form, r route). This pass puts
the document whose own route matches that declaration at the front, and prefers an
immediate-release systemic product over a depot or long-acting one.

Where no document matches the declared route, the drug is left as it is and listed as
needing a decision, instead of silently keeping the first document.
"""
import glob, hashlib, io, json, os, re, sys

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open("app.%s.js" % cur, encoding="utf-8").read()

i = s.find("var DRUG_FORM=")
assert i > 0, "no DRUG_FORM"
j = s.find("};", i)
form = json.loads(s[i + len("var DRUG_FORM="):j + 1])
print("DRUG_FORM records:", len(form))

DEPOT = re.compile(r"decanoate|pamoate|relprevv|maintena|depot|enanthate|undecanoate|"
                   r"\bXR\b|\bER\b|extended.release|prolonged|sustained|l\.a\.", re.I)

def label_text(g):
    l = g.get("l") or {}
    of = l.get("openfda") or {}
    parts = [str(x) for x in (of.get("brand_name") or [])] + [str(x) for x in (of.get("generic_name") or [])]
    parts.append(str(l.get("dosage_forms_and_strengths", ""))[:200])
    return " ".join(parts)

changed, decided, no_decl, no_match = [], [], [], []
for p in sorted(glob.glob("data/*.json")):
    if not os.path.basename(p)[0].isupper():
        continue
    d = json.load(io.open(p, encoding="utf-8"))
    dirty = False
    for key, rec in d.items():
        if not isinstance(rec, dict) or "g" not in rec:
            continue
        g = rec.get("g") or []
        if len(g) < 2:
            continue
        f = form.get(key) or {}
        target = (f.get("r") or "").upper().strip()
        if not target:
            no_decl.append(key)
            continue
        cands = [k for k, x in enumerate(g) if target in (x.get("r") or "").upper()]
        if not cands:
            no_match.append((key, target, [x.get("r") for x in g]))
            continue
        ir = [k for k in cands if not DEPOT.search(label_text(g[k]))]
        pick = ir[0] if ir else cands[0]
        if pick == 0:
            decided.append(key)
            continue
        g.insert(0, g.pop(pick))
        rec["g"] = g
        dirty = True
        changed.append((key, target, g[0].get("r"), g[1].get("r")))
    if dirty:
        json.dump(d, io.open(p, "w", encoding="utf-8"), ensure_ascii=False)

print("\nGROUP 0 CHANGED: %d" % len(changed))
for c in changed:
    print("  %-34s declared %-14s now %-16s (was %s)" % c)
print("\nalready right: %d | no declared route: %d | no document matches the declared route: %d"
      % (len(decided), len(no_decl), len(no_match)))
for n in no_match:
    print("  NEEDS A DECISION %-32s declared %-14s documents %s" % (n[0], n[1], n[2]))
io.open("/tmp/default_route.json", "w").write(json.dumps(
    {"changed": changed, "needs_decision": no_match, "already": decided, "no_declared": no_decl}))

# data stamp + bundle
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
io.open("/tmp/dr_id", "w").write(build)
io.open("/tmp/dr_stamp", "w").write(stamp)
print("\ndata stamp:", stamp, "| build:", build)
