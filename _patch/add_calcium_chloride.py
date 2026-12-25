#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add calcium chloride to the emergency strip.

The strip carries seven drugs and calcium chloride was not one of them. The row quotes
the label's own adult dose range, taken verbatim from data/C.json
("The recommended dose range of Calcium Chloride Injection in: Adults is from 200 mg to
1,000 mg."), so the first number on the row is a dose from the label, not from us.
"""
import hashlib, io, json, os, re

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)

idx = io.open("index.html", encoding="utf-8").read()
old = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
raw = io.open("app.%s.js" % old, encoding="utf-8").read()

# the label sentence must exist before we promise to quote it
label = json.load(open("data/C.json", encoding="utf-8"))["calcium chloride"]["g"][0]["l"]
dosage = re.sub(r"\s+", " ", str(label.get("dosage_and_administration", "")))
quote_re = r"The recommended dose range of Calcium Chloride Injection[^.]*\."
m = re.search(quote_re, dosage)
assert m, "calcium chloride label no longer carries that sentence"
assert re.search(r"\d", m.group(0)), "the quoted sentence carries no number"
print("quote:", m.group(0))

anchor = ('{key:"calcium gluconate",ar:"جلوكونات الكالسيوم",route:"IV",'
          'extract:/(?:usual|recommended)[^.]{0,80}\\d+\\s*(?:to\\s*\\d+\\s*)?mL[^.]*\\./i}')
assert raw.count(anchor) == 1, "calcium gluconate row anchor"
row = (',{key:"calcium chloride",ar:"كلوريد الكالسيوم",route:"IV",'
       'extract:/The recommended dose range of Calcium Chloride Injection[^.]*\\./i}')
new_raw = raw.replace(anchor, anchor + row)

css = io.open("assets/app.css", encoding="utf-8").read()
new_id = hashlib.sha256((new_raw + css).encode()).hexdigest()[:12]
io.open("app.%s.js" % new_id, "w", encoding="utf-8").write(new_raw)
io.open("/tmp/calc_cl_id", "w").write(new_id)
print("new build id:", new_id)
