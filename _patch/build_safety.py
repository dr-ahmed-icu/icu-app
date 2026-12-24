#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rebuild the drug page around safety: a six-cell strip at the top, then the four
sections he named (dose, renal, contraindications, interactions) as collapsible
cards, then the rest of the label.

Reads the live bundle named in index.html, verifies every quoted clause against
that drug's own label text, and stamps a new build.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import safety_src as S  # noqa: E402

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
DRY = "--dry" in sys.argv
log = []

# ---------------------------------------------------------------- read + decode
idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
m = re.search(r"app\.([0-9a-f]{12})\.js\?v=[0-9a-f]{12}", idx)
if not m:
    sys.exit("cannot find the live bundle in index.html")
base = "app.%s.js" % m.group(1)
raw = open(os.path.join(ROOT, base), encoding="utf-8").read()
log.append("read %s (%d bytes)" % (base, len(raw)))
s = re.sub(r"\\u([0-9a-fA-F]{4})", lambda mm: chr(int(mm.group(1), 16)), raw)
log.append("decoded to %d chars" % len(s))

if "var SF_DATA=" in s:
    sys.exit("this build already carries the safety strip")

# ---------------------------------------------------------------- data
def norm(t):
    return re.sub(r"\s+", " ", t).strip()

def label_text(drug, route):
    files = []
    for name in sorted(os.listdir(os.path.join(ROOT, "data"))):
        if re.match(r"^[A-Z]\.json$", name):
            files.append(os.path.join(ROOT, "data", name))
    for path in files:
        d = json.load(open(path, encoding="utf-8"))
        if drug in d:
            g = d[drug]["g"][route]
            return " ".join(norm(json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v)
                            for v in g.get("l", {}).values())
    return None

payload = {}
for drug, spec in S.DRUGS.items():
    body = label_text(drug, spec["route"])
    if body is None:
        sys.exit("label not found for " + drug)
    body = norm(re.sub(r'[\[\]{}"]', " ", body))
    cells = []
    for c in spec["cells"]:
        for field in ("q", "more"):
            q = c.get(field)
            if q is None:
                continue
            if norm(q) not in body:
                sys.exit("NOT VERBATIM in %s: %s" % (drug, q[:90]))
            if re.search(r"pregnancy\s*category|category\s*[a-dx]\b", q, re.I):
                sys.exit("letter grade in a quote for " + drug)
        cells.append(c)
    payload[drug] = {"r": spec["route"], "dt": spec["date"], "c": cells}
    log.append("%-14s %d cells verified verbatim" % (drug, len(cells)))

data_js = "var SF_DATA=" + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n"

# ---------------------------------------------------------------- cut helper
def cut(s, anchor, label):
    """Remove the whole `cond?expr:null,` segment that starts at `anchor`."""
    i = s.find(anchor)
    if i < 0:
        sys.exit("ANCHOR MISSING: " + label)
    depth = 0
    q = None
    k = i
    while k < len(s):
        ch = s[k]
        if q:
            if ch == "\\":
                k += 2
                continue
            if ch == q:
                q = None
        elif ch in "\"'`":
            q = ch
        elif ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif ch == "," and depth == 0:
            return s[:i], s[i:k + 1], s[k + 1:]
        k += 1
    sys.exit("segment never closed: " + label)

CARDS = [
    ("boxed", '_!=null&&_.boxed?(0,c.jsx)(ae,{icon:"warn",title:"تحذير في إطار"'),
    ("doseind", '_!=null&&_.dosage&&Wc.length?(0,c.jsxs)(ae,{icon:"calc",title:"الجرعة حسب الدواعي"'),
    ("fulldose", '_!=null&&_.dosage?(0,c.jsxs)(ae,{icon:"calc",title:"الجرعة كاملة"'),
    ("prep", 'E0.length||Kc.length?(0,c.jsxs)(ae,{icon:"fluids",title:"التحضير والتخفيف"'),
    ("admin", 'Jc.length?(0,c.jsxs)(ae,{icon:"critical",title:"الإعطاء ومعدل التسريب"'),
    ("renal", 'Hc.length?(0,c.jsxs)(ae,{icon:"interaction",title:"تعديل الجرعة"'),
    ("rrt", 'Tt.length?(0,c.jsxs)(ae,{icon:"fluids",title:"الغسيل الكلوي (RRT)"'),
    ("contra", '_!=null&&_.contraindications?(0,c.jsx)(ae,{icon:"warn",title:"موانع الاستخدام"'),
    ("inter", '_!=null&&_.interactions?(0,c.jsxs)(ae,{icon:"interaction",title:"التداخلات"'),
]
ORDER = ["boxed", "doseind", "fulldose", "prep", "admin", "renal", "rrt", "contra", "inter"]

segs = {}
for name, anchor in CARDS:
    before, seg, after = cut(s, anchor, name)
    s = before + after
    segs[name] = seg
    log.append("cut %-9s %6d chars" % (name, len(seg)))

# ---------------------------------------------------------------- module + data
mod = open(os.path.join(ROOT, "_patch", "safety_module.js"), encoding="utf-8").read()
anchor = "function le({text:a,limit:e,onCopy:i}){"
if anchor not in s:
    sys.exit("ANCHOR MISSING: le")
s = s.replace(anchor, data_js + mod + "\n" + anchor, 1)
log.append("module + data inserted (%d chars)" % (len(mod) + len(data_js)))

# ---------------------------------------------------------------- strip + dossier
strip = '(0,c.jsx)(SafetyStrip,{g:f.generic,route:d}),'
dossier = "".join(segs[n] for n in ORDER)
head = '(0,c.jsx)("p",{className:"dr-grouph",children:"باقي النشرة"}),'

# the strip opens the page; the four sections he named follow the patient card
target = 'p.length?(0,c.jsx)(wg,{patient:!!S.patient'
if target not in s:
    sys.exit("ANCHOR MISSING: patient answer card")
s = s.replace(target, strip + target, 1)
log.append("strip placed above the patient answer")

ind = '_!=null&&_.indications?(0,c.jsxs)(ae,{icon:"check",title:"المؤشرات"'
if ind not in s:
    sys.exit("ANCHOR MISSING: indications")
s = s.replace(ind, dossier + head + ind, 1)
log.append("%d cards placed before the rest of the label" % len(ORDER))

# ---------------------------------------------------------------- dictionary
i = s.find("var D={")
j = s.find("};", i)
D = s[i + len("var D={"):j]
add = []
for ar, en in S.DICT:
    key = json.dumps(ar, ensure_ascii=False) + ":"
    if key in D:
        continue
    add.append(json.dumps(ar, ensure_ascii=False) + ":" + json.dumps(en, ensure_ascii=False))
if add:
    s = s[:i + len("var D={")] + ",".join(add) + "," + s[i + len("var D={"):]
log.append("dictionary entries added: %d" % len(add))

# ---------------------------------------------------------------- css
css = open(os.path.join(ROOT, "_patch", "safety.css"), encoding="utf-8").read()
css_path = os.path.join(ROOT, "assets", "app.css")
cur = open(css_path, encoding="utf-8").read()
if ".sf-kicker" in cur:
    sys.exit("stylesheet already patched")
new_css = cur + css

# ---------------------------------------------------------------- stamp
build = hashlib.sha256((s + new_css).encode("utf-8")).hexdigest()[:12]
new_name = "app.%s.js" % build
log.append("new build %s -> %s" % (build, new_name))

if DRY:
    open("/tmp/dry_bundle.js", "w", encoding="utf-8").write(s)
    open("/tmp/dry_app.css", "w", encoding="utf-8").write(new_css)
    print("\n".join(log))
    print("dry run: /tmp/dry_bundle.js %d chars" % len(s))
    sys.exit(0)

open(os.path.join(ROOT, new_name), "w", encoding="utf-8").write(s)
open(css_path, "w", encoding="utf-8").write(new_css)

idx = re.sub(r"app\.[0-9a-f]{12}\.js\?v=[0-9a-f]{12}", new_name + "?v=" + build, idx)
idx = re.sub(r"app\.css\?v=[0-9a-f]{12}", "app.css?v=" + build, idx)
idx = re.sub(r"sw\.js\?v=[0-9a-f]{12}", "sw.js?v=" + build, idx)
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(idx)

sw_path = os.path.join(ROOT, "sw.js")
sw = open(sw_path, encoding="utf-8").read()
sw = re.sub(r"const VERSION = '[0-9a-f]{12}';", "const VERSION = '%s';" % build, sw)
sw = re.sub(r"\./app\.[0-9a-f]{12}\.js\?v=[0-9a-f]{12}", "./" + new_name + "?v=" + build, sw)
sw = re.sub(r"app\.css\?v=[0-9a-f]{12}", "app.css?v=" + build, sw)
open(sw_path, "w", encoding="utf-8").write(sw)

json.dump({"version": build, "builtAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())},
          open(os.path.join(ROOT, "version.json"), "w", encoding="utf-8"))

for name in sorted(os.listdir(ROOT)):
    if re.match(r"^app\.[0-9a-f]{12}\.js$", name) and name != new_name:
        os.remove(os.path.join(ROOT, name))
        log.append("removed " + name)

print("\n".join(log))
