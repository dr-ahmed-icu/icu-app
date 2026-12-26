#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the ICU route table: one row per drug, the form the app declares, and why.

The app's declared form used to be derived from whatever document was served, which is
circular. This table makes the declaration a curation decision the app owns, and says so
on the page.

Three kinds of row:
  mechanical      one document in the app; the declared form is that document's own form
  curated         more than one form stored, so the choice needs a written reason
  needs_document  the declared ICU form has no document in the app; a document must be
                  attached before the declaration is shown

Writes curation/route-table.json. It is not read by the app yet.
"""
import glob, io, json, os, re

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open("app.%s.js" % cur, encoding="utf-8").read()
i = s.find("var DRUG_FORM=")
j = s.find("};", i)
form = json.loads(s[i + len("var DRUG_FORM="):j + 1])

rows = []
for p in sorted(glob.glob("data/*.json")):
    if not os.path.basename(p)[0].isupper():
        continue
    d = json.load(io.open(p, encoding="utf-8"))
    for key, rec in d.items():
        if not isinstance(rec, dict) or "g" not in rec:
            continue
        g = rec.get("g") or []
        f = form.get(key) or {}
        docs = []
        for x in g:
            l = x.get("l") or {}
            of = l.get("openfda") or {}
            docs.append({"route": x.get("r") or "", "brand": (of.get("brand_name") or [""])[0],
                         "set_id": l.get("set_id", ""), "effective_time": l.get("effective_time", "")})
        declared = (f.get("r") or "").upper()
        matches = any(declared and declared in (x["route"] or "").upper() for x in docs) if docs else False
        if not docs:
            status, reason = "needs_document", "no document in the app"
        elif len(docs) == 1:
            status = "mechanical"
            reason = "the app holds one document for this drug and it is the %s form" % (docs[0]["route"] or "unstated")
        elif not matches:
            status, reason = "needs_document", "no stored document matches the declared route %s" % declared
        else:
            status, reason = "curated", ""
        rows.append({"drug": key, "declared_form_ar": f.get("f", ""), "declared_form_en": f.get("e", ""),
                     "declared_route": declared, "status": status, "reason": reason, "documents": docs})

out = {"schema_version": 1, "built": "2026-12-26", "note":
       "The declared form is a curation decision by this app about the form an intensive care "
       "unit uses. It is not a statement from the label.", "rows": rows}
json.dump(out, io.open("curation/route-table.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
counts = {}
for r in rows:
    counts[r["status"]] = counts.get(r["status"], 0) + 1
print("rows:", len(rows), counts)
print("\nneeds a document:")
for r in rows:
    if r["status"] == "needs_document":
        print("  %-30s declared %-14s docs %s" % (r["drug"], r["declared_route"], [d["route"] for d in r["documents"]]))
print("\ncurated rows to write (%d), first 25:" % counts.get("curated", 0))
for r in [x for x in rows if x["status"] == "curated"][:25]:
    print("  %-30s declared %-16s docs %s" % (r["drug"], r["declared_route"], [d["route"] for d in r["documents"]]))
