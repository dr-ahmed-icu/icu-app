#!/usr/bin/env python3
"""Add the hyponatraemia page to the ICU app bundle (build after the organophosphate/tetanus one).

Reads the live bundle named in index.html, inserts protocol "hn" after "tt", adds its sources, sets
the intro to ten protocols, stamps a new build and repoints the shell. Nothing else is touched.
"""
import hashlib
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import optt_src as S  # noqa: E402
import optt_hn as H  # noqa: E402

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
log = []

idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
m = re.search(r"app\.([0-9a-f]{12})\.js\?v=[0-9a-f]{12}", idx)
if not m:
    sys.exit("cannot find the live bundle in index.html")
base = "app.%s.js" % m.group(1)
s = open(os.path.join(ROOT, base), encoding="utf-8").read()
log.append("read %s (%d bytes)" % (base, len(s)))

marker = "var PR_DATA = "
start = s.find(marker)
if start < 0:
    sys.exit("PR_DATA not found")
start += len(marker)
depth = 0
end = None
for k in range(start, len(s)):
    if s[k] == "{":
        depth += 1
    elif s[k] == "}":
        depth -= 1
        if depth == 0:
            end = k + 1
            break
if end is None:
    sys.exit("PR_DATA braces never closed")

data = json.loads(s[start:end])
log.append("PR_DATA parsed: %d protocols" % len(data["protocols"]))

for key, val in S.SRC.items():
    if key in data["src"]:
        log.append("source already present, kept: %s" % key)
        continue
    data["src"][key] = val
log.append("sources now: %d" % len(data["src"]))

data["ui"]["intro"] = S.UI_INTRO

ids = [p["id"] for p in data["protocols"]]
if H.HN["id"] in ids:
    sys.exit("hn already exists")
pos = ids.index("tt") + 1
data["protocols"].insert(pos, H.HN)
log.append("protocol 'hn' inserted at position %d of %d" % (pos + 1, len(data["protocols"])))

known = set(data["src"])
used = set()


def collect(rows):
    for r in rows or []:
        for key in r.get("s") or []:
            used.add(key)


for p in data["protocols"]:
    collect(p.get("steps"))
    for sec in p.get("sections") or []:
        collect(sec.get("rows"))
    for key in p.get("srcs") or []:
        used.add(key)
missing = sorted(used - known)
if missing:
    sys.exit("sources referenced but not defined: %s" % missing)
log.append("source keys checked: %d used, all defined" % len(used))

p = H.HN
log.append("hn: %d sections, %d steps, %d open, srcs=%s"
           % (len(p["sections"]), len(p["steps"]), len(p["open"]), p["srcs"]))
for i, st in enumerate(p["steps"]):
    if not (st.get("ar") and st.get("en")):
        sys.exit("step %d missing a language" % (i + 1))
    if not st.get("s"):
        sys.exit("step %d has no source" % (i + 1))
for i, r in enumerate(p["sections"]):
    for j, row in enumerate(r["rows"]):
        if not row.get("s"):
            sys.exit("section %d row %d has no source" % (i + 1, j + 1))

new_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
new_json = new_json.replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
s = s[:start] + new_json + s[end:]
log.append("PR_DATA rewritten: %d -> %d bytes" % (end - start, len(new_json)))

css_path = os.path.join(ROOT, "assets", "app.css")
css = open(css_path, encoding="utf-8").read()
build = hashlib.sha256((s + css).encode("utf-8")).hexdigest()[:12]
new_name = "app.%s.js" % build
open(os.path.join(ROOT, new_name), "w", encoding="utf-8").write(s)

idx = re.sub(r"app\.[0-9a-f]{12}\.js\?v=[0-9a-f]{12}", new_name + "?v=" + build, idx)
idx = re.sub(r"app\.css\?v=[0-9a-f]{12}", "app.css?v=" + build, idx)
idx = re.sub(r"sw\.js\?v=[0-9a-f]{12}", "sw.js?v=" + build, idx)
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(idx)

sw_path = os.path.join(ROOT, "sw.js")
sw = open(sw_path, encoding="utf-8").read()
sw = re.sub(r"const VERSION = '[0-9a-f]{12}';", "const VERSION = '%s';" % build, sw)
sw = re.sub(r"\./app\.[0-9a-f]{12}\.js\?v=[0-9a-f]{12}", "./" + new_name + "?v=" + build, sw)
open(sw_path, "w", encoding="utf-8").write(sw)

json.dump({"version": build, "builtAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())},
          open(os.path.join(ROOT, "version.json"), "w", encoding="utf-8"))

if base != new_name and os.path.exists(os.path.join(ROOT, base)):
    os.remove(os.path.join(ROOT, base))
    log.append("removed superseded %s" % base)

print("\n".join(log))
print("new build:", build, "->", new_name)
