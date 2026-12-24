#!/usr/bin/env python3
"""Build the two ICU topic pages into the ICU app bundle.

Reads the live bundle named in index.html, edits PR_DATA (adds the pre-eclampsia/eclampsia page,
extends the status-epilepticus page in place), teaches the protocol renderer to draw an optional
`sections` block with its source chips, stamps a new build id and repoints the shell.

Nothing else in the app is touched: no nav change, no calculator, no scores screen.
"""
import hashlib
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import protocols_pe_se as C  # noqa: E402

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
log = []


def sub_once(text, old, new, label):
    n = text.count(old)
    if n != 1:
        sys.exit("ANCHOR %s: found %d occurrences" % (label, n))
    log.append(label)
    return text.replace(old, new)


idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
m = re.search(r"app\.([0-9a-f]{12})\.js\?v=[0-9a-f]{12}", idx)
if not m:
    sys.exit("cannot find the live bundle in index.html")
base = "app.%s.js" % m.group(1)
s = open(os.path.join(ROOT, base), encoding="utf-8").read()
log.append("read %s (%d bytes)" % (base, len(s)))

# ---- 1. PR_DATA: locate the literal, load it, edit it, put it back -------------
marker = "var PR_DATA = "
start = s.find(marker)
if start < 0:
    sys.exit("PR_DATA not found")
start += len(marker)
depth = 0
for k in range(start, len(s)):
    if s[k] == "{":
        depth += 1
    elif s[k] == "}":
        depth -= 1
        if depth == 0:
            end = k + 1
            break
else:
    sys.exit("PR_DATA braces never closed")

data = json.loads(s[start:end])
log.append("PR_DATA parsed: %d protocols" % len(data["protocols"]))

# sources
for key, val in C.SRC.items():
    if key in data["src"]:
        sys.exit("source key already present: " + key)
    data["src"][key] = val
log.append("sources added: %s" % ", ".join(sorted(C.SRC)))

# intro counts the protocols, so it has to count them right
data["ui"]["intro"] = C.UI_INTRO
log.append("ui.intro updated to eight protocols")

# pre-eclampsia / eclampsia: new page, placed after status epilepticus
ids = [p["id"] for p in data["protocols"]]
if "pe" in ids:
    sys.exit("pe already exists")
pos = ids.index("se") + 1
data["protocols"].insert(pos, C.PE)
log.append("protocol 'pe' inserted at position %d" % (pos + 1))

# status epilepticus: extend in place
se = None
for p in data["protocols"]:
    if p["id"] == "se":
        se = p
if se is None:
    sys.exit("status epilepticus protocol missing")
if se.get("sections"):
    sys.exit("status epilepticus already carries sections")
se["sections"] = C.SE_SECTIONS
se["steps"] = se["steps"] + C.SE_NEW_STEPS
se["open"] = se["open"] + C.SE_EXTRA_OPEN
for key in C.SE_EXTRA_SRCS:
    if key not in se["srcs"]:
        se["srcs"].append(key)
log.append("protocol 'se' extended: %d steps, %d sections" % (len(se["steps"]), len(se["sections"])))

# every source key a step or section uses must exist, or the chips silently vanish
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

new_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
# the bundle is parsed as JavaScript; these two are line separators in older engines
new_json = new_json.replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
s = s[:start] + new_json + s[end:]
log.append("PR_DATA rewritten: %d -> %d bytes" % (end - start, len(new_json)))

# ---- 2. renderer: a row label that is an object is translated like everything else
s = sub_once(
    s,
    'prE("span", { className: "pr-k" }, r.k),',
    'prE("span", { className: "pr-k" }, (r.k && typeof r.k === "object") ? prT(r.k, lang) : r.k),',
    "PrRows: translated row label",
)

# ---- 3. renderer: rows can carry their source chips, when the caller passes the list
s = sub_once(
    s,
    'r.g ? prE("span", { className: "pr-grade" }, r.g) : null),',
    'r.g ? prE("span", { className: "pr-grade" }, r.g) : null,'
    ' (props.all && r.s) ? PrChips({ keys: r.s, all: props.all }) : null),',
    "PrRows: source chips on rows",
)

# ---- 4. renderer: an optional sections block, drawn between the "when" box and the steps
s = sub_once(
    s,
    "  var st = [];\n",
    '  if (p.sections && p.sections.length) {\n'
    "    for (i = 0; i < p.sections.length; i++) {\n"
    '      kids.push(prE("h4", { key: "sc" + i, className: "pr-sec-h" }, prT(p.sections[i].h, lang)));\n'
    '      kids.push(PrRows({ key: "scr" + i, rows: p.sections[i].rows, lang: lang, all: all }));\n'
    "    }\n"
    "  }\n"
    "  var st = [];\n",
    "PrProtocol: sections block",
)

# ---- 5. stamp the build and repoint the shell ---------------------------------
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

# the bundle this one replaces is now dead weight; the two older rollback builds stay
if base != new_name and os.path.exists(os.path.join(ROOT, base)):
    os.remove(os.path.join(ROOT, base))
    log.append("removed superseded %s" % base)

print("\n".join(log))
print("new build:", build, "->", new_name)
