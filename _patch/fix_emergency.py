#!/usr/bin/env python3
"""Emergency strip: the first number must be the dose given first.

Amiodarone's row pulled "The recommended starting dose of amiodarone is about 1000 mg over
the first 24 hours of therapy" and tagged it "جرعة البداية". That sentence is the label's
24-hour total, not the dose given first. The label's own loading schedule says
"First Rapid: 150 mg over the FIRST 10 minutes (15 mg/min)". The row now leads with that
line, keeps its rate, and carries the 24-hour total underneath as a maintenance total.
"""
import hashlib, json, os, re, sys, time

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
m = re.search(r'app\.([0-9a-f]{12})\.js\?v=[0-9a-f]{12}', idx)
if not m:
    sys.exit("cannot find the live bundle in index.html")
base = "app.%s.js" % m.group(1)
s = open(os.path.join(ROOT, base), encoding="utf-8").read()
log = []

def sub_once(old, new, label):
    global s
    n = s.count(old)
    if n != 1:
        sys.exit("ANCHOR %s: found %d occurrences" % (label, n))
    s = s.replace(old, new)
    log.append(label)

# 1. the amiodarone row: lead with the rapid loading dose, keep the 24-hour total as maint
sub_once(
    r'extract:/The recommended starting dose of amiodarone is about\s*\d+\s*mg over the first 24 hours of therapy/i}',
    r'keepRate:!0,extract:/First Rapid:\s*[\d.]+\s*mg over the FIRST 10 minutes[^.]*\./i,'
    r'maint:/The recommended starting dose of amiodarone is about\s*[\d.]+\s*mg over the first 24 hours of therapy/i}',
    "amiodarone row extract")

# 2. Uh(): optional third argument keeps a parenthetical rate instead of cutting it
sub_once("function Uh(a,e){", "function Uh(a,e,r){", "Uh signature")
sub_once(
    r'let l=o[0].split(/\sTable \d|\sSee \(|\sDosage and Administration/i)[0].split(/\s*\(\s*\d/)[0].replace(/[\s(]+$/,"").trim();',
    r'let l=o[0].split(/\sTable \d|\sSee \(|\sDosage and Administration/i)[0];l=(r?l:l.split(/\s*\(\s*\d/)[0]).replace(/[\s(]+$/,"").trim();',
    "Uh rate handling")

# 3. the row: read the maint line too, and pass keepRate through
sub_once(
    "let o=e?Uh(t.key,t.extract):null;return e&&!o?null:",
    "let o=e?Uh(t.key,t.extract,t.keepRate):null,mt=e&&t.maint?Uh(t.key,t.maint,t.keepRate):null;return e&&!o?null:",
    "row extractor")

# 4. render the maintenance total under the dose
sub_once(
    ',o?(0,Me.jsx)("span",{className:"crash-cite",children:"1"}):null]},t.key)})',
    ',mt?(0,Me.jsxs)("span",{className:"crash-maint",dir:"rtl",children:["إجمالي أول 24 ساعة: ",(0,Me.jsx)("span",{dir:"ltr",children:mt})]}):null,'
    'o?(0,Me.jsx)("span",{className:"crash-cite",children:"1"}):null]},t.key)})',
    "maint line")

# 5. style for the maintenance line
css_path = os.path.join(ROOT, "assets", "app.css")
css = open(css_path, encoding="utf-8").read()
marker = "/* emergency strip: maintenance total under the starting dose */"
if marker not in css:
    css += ("\n" + marker + "\n"
            ".crash-maint{grid-column:1 / -1;font-size:11.5px;line-height:1.45;color:var(--ink-3, #6b5b57);"
            "opacity:.85;text-align:right;margin-top:1px}\n")
    open(css_path, "w", encoding="utf-8").write(css)
    log.append("stylesheet")

# 6. stamp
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
sw = re.sub(r"app\.css\?v=[0-9a-f]{12}", "app.css?v=" + build, sw)
open(sw_path, "w", encoding="utf-8").write(sw)

json.dump({"version": build, "builtAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())},
          open(os.path.join(ROOT, "version.json"), "w", encoding="utf-8"))

print("\n".join(log))
print("build:", build, "->", new_name)
