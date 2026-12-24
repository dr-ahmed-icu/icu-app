#!/usr/bin/env python3
"""Build the bedside-calculators screen into the ICU app bundle."""
import hashlib
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__)) + "/.."
ROOT = os.path.normpath(ROOT)

OLD = "app.e9f2cd187af1.js"
OLD_HASH = "e9f2cd187af1"

s = io.open(os.path.join(ROOT, OLD), encoding="utf-8").read()
module = io.open(os.path.join(ROOT, "_patch", "calc_module.js"), encoding="utf-8").read()
css = io.open(os.path.join(ROOT, "_patch", "calc.css"), encoding="utf-8").read()

log = []


def sub_once(text, old, new, label):
    if text.count(old) != 1:
        sys.exit("ANCHOR FAIL %s: found %d" % (label, text.count(old)))
    log.append(label)
    return text.replace(old, new)


# 0. i18n entry for the new navigation label
if '"\u0627\u0644\u062d\u0627\u0633\u0628\u0627\u062a":"Calculations"' not in s:
    s = sub_once(s, "var D={", 'var D={"\u0627\u0644\u062d\u0627\u0633\u0628\u0627\u062a":"Calculations",', "i18n entry")

# 1. module before the scores component
s = sub_once(s, "function A5({onBack:a}){", module + "\nfunction A5({onBack:a}){", "module inserted")

# 2. nav item in the calculators & scores group
s = sub_once(
    s,
    '{id:"scores",ar:"\u0627\u0644\u062f\u0631\u062c\u0627\u062a",icon:"calc"}',
    '{id:"calcs",ar:"\u0627\u0644\u062d\u0627\u0633\u0628\u0627\u062a",icon:"calc"},'
    '{id:"scores",ar:"\u0627\u0644\u062f\u0631\u062c\u0627\u062a",icon:"calc"}',
    "nav item",
)

# 3. router branch
s = sub_once(
    s,
    'F==="scores"?(0,c.jsx)(ScoresScreen,{onBack:Ga})',
    'F==="calcs"?(0,c.jsx)(CalcScreen,{onBack:Ga,onPick:u=>Ya(u)}):F==="scores"?(0,c.jsx)(ScoresScreen,{onBack:Ga})',
    "router branch",
)

new_hash = hashlib.sha1(s.encode("utf-8")).hexdigest()[:12]
out = os.path.join(ROOT, "app.%s.js" % new_hash)
io.open(out, "w", encoding="utf-8").write(s)

# 4. css (append once)
css_path = os.path.join(ROOT, "assets", "app.css")
cur_css = io.open(css_path, encoding="utf-8").read()
if "/* ---- bedside calculators screen ---- */" not in cur_css:
    io.open(css_path, "w", encoding="utf-8").write(cur_css.rstrip("\n") + "\n" + css)
    log.append("css appended")

# 5. shell pointers
idx = io.open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
idx = idx.replace("app.%s.js?v=%s" % (OLD_HASH, OLD_HASH), "app.%s.js?v=%s" % (new_hash, new_hash))
idx = idx.replace("assets/app.css?v=%s" % OLD_HASH, "assets/app.css?v=%s" % new_hash)
idx = idx.replace("sw.js?v=%s" % OLD_HASH, "sw.js?v=%s" % new_hash)
io.open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(idx)

sw = io.open(os.path.join(ROOT, "sw.js"), encoding="utf-8").read()
sw = sw.replace("const VERSION = '%s';" % OLD_HASH, "const VERSION = '%s';" % new_hash)
io.open(os.path.join(ROOT, "sw.js"), "w", encoding="utf-8").write(sw)

import datetime
io.open(os.path.join(ROOT, "version.json"), "w", encoding="utf-8").write(
    json.dumps({"version": new_hash, "builtAt": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")})
)

io.open(os.path.join(ROOT, "newhash.txt"), "w").write(new_hash)
print("hash", new_hash)
print("patches:", ", ".join(log))
print("bundle bytes", len(s))
