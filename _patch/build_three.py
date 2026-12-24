#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add three topics to the ICU app: acute severe asthma, post-arrest care, and the
antibiotic duration table.

Reads the live bundle named in index.html and:
  - adds the new sources to PR_DATA.src
  - inserts the two protocol pages (asthma, rosc) at the top of the list
  - repoints the last step of the cardiac-arrest page at the new post-arrest page
  - adds PR_DATA.duration and the screen that renders it, wired as a fourth route
    inside «المضادات الحيوية»
  - stamps a new build id and repoints index.html, sw.js and version.json
"""
import hashlib
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import three_src as S  # noqa: E402
import asthma as A  # noqa: E402
import rosc as R  # noqa: E402
import duration as D  # noqa: E402

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
log = []

idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
m = re.search(r"app\.([0-9a-f]{12})\.js\?v=[0-9a-f]{12}", idx)
if not m:
    sys.exit("cannot find the live bundle in index.html")
base = "app.%s.js" % m.group(1)
s = open(os.path.join(ROOT, base), encoding="utf-8").read()
log.append("read %s (%d bytes)" % (base, len(s)))

# ---------- 1. PR_DATA ----------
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
for new in (A.ASTHMA, R.ROSC):
    if new["id"] in ids:
        sys.exit("protocol id already exists: " + new["id"])
data["protocols"].insert(0, R.ROSC)
data["protocols"].insert(0, A.ASTHMA)
log.append("protocols now: %s" % ", ".join(p["id"] for p in data["protocols"]))

# the cardiac-arrest page's last step pointed at post-ROSC care in one line; point it at the page
arrest = [p for p in data["protocols"] if p["id"] == "arrest"]
if not arrest:
    sys.exit("arrest protocol missing")
last = arrest[0]["steps"][-1]
if "بعد الإنعاش" not in last["ar"]:
    last["ar"] = last["ar"] + " التفاصيل كلها في صفحة «بعد الإنعاش»."
    last["en"] = last["en"] + " The detail is in «After resuscitation»."
    log.append("arrest: last step now points at the post-arrest page")
else:
    log.append("arrest: last step already points at the post-arrest page, kept")

# ---------- 2. the duration table ----------
if "duration" in data:
    sys.exit("PR_DATA.duration already exists")
data["duration"] = D.DUR
log.append("duration table: %d groups, %d rows"
           % (len(D.DUR["groups"]), sum(len(g["rows"]) for g in D.DUR["groups"])))

# ---------- 3. source keys ----------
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
for g in D.DUR["groups"]:
    collect(g["rows"])
for key in D.DUR["srcs"]:
    used.add(key)
missing = sorted(used - known)
if missing:
    sys.exit("sources referenced but not defined: %s" % missing)
log.append("source keys checked: %d used, all defined" % len(used))

# ---------- 4. shape checks ----------
for p in (A.ASTHMA, R.ROSC):
    log.append("%s: %d sections, %d steps, %d open, srcs=%s"
               % (p["id"], len(p["sections"]), len(p["steps"]), len(p["open"]), p["srcs"]))
    for i, st in enumerate(p["steps"]):
        if not (st.get("ar") and st.get("en")):
            sys.exit("%s step %d missing a language" % (p["id"], i + 1))
        if not st.get("s"):
            sys.exit("%s step %d has no source" % (p["id"], i + 1))
    for i, sec in enumerate(p["sections"]):
        for j, row in enumerate(sec["rows"]):
            if not (row.get("ar") and row.get("en")):
                sys.exit("%s section %d row %d missing a language" % (p["id"], i + 1, j + 1))
            if not row.get("s"):
                sys.exit("%s section %d row %d has no source" % (p["id"], i + 1, j + 1))
    for i, o in enumerate(p["open"]):
        if not (o.get("ar") and o.get("en")):
            sys.exit("%s open %d missing a language" % (p["id"], i + 1))

for g in D.DUR["groups"]:
    for j, row in enumerate(g["rows"]):
        for k in ("inf", "dur", "note"):
            if not (row[k].get("ar") and row[k].get("en")):
                sys.exit("duration row %s missing %s" % (row["inf"]["en"], k))
        if not row.get("s"):
            sys.exit("duration row %s has no source" % row["inf"]["en"])

new_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
new_json = new_json.replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
s = s[:start] + new_json + s[end:]
log.append("PR_DATA rewritten: %d -> %d bytes" % (end - start, len(new_json)))

# ---------- 5. the duration screen + its route ----------
def esc(t):
    return "".join("\\u%04X" % ord(c) if ord(c) > 127 else c for c in t)


def esc_re(t):
    out = []
    for c in t:
        out.append(r"\\u%04X" % ord(c) if ord(c) > 127 else re.escape(c))
    return "".join(out)


MODULE = r"""
/* ---- antibiotic duration table: the same data read by infection, not by drug ---- */
function DurScreen(props) {
  var lang = prLang(), DD = PR_DATA.duration, kids = [], i, j, ops = [];
  kids.push(prE("h2", { key: "h", className: "pr-h" }, prT(DD.title, lang)));
  kids.push(prE("p", { key: "i", className: "pr-intro" }, prT(DD.intro, lang)));
  for (i = 0; i < DD.groups.length; i++) {
    var g = DD.groups[i], rows = [];
    for (j = 0; j < g.rows.length; j++) {
      var r = g.rows[j], alt = (lang === "en") ? r.inf.ar : r.inf.en;
      rows.push(prE("div", { key: "r" + j, className: "dur-row" },
        prE("div", { className: "dur-top" },
          prE("span", { className: "dur-inf" }, prT(r.inf, lang)),
          prE("span", { className: "dur-dur" }, prT(r.dur, lang))),
        alt ? prE("span", { className: "dur-alt" }, alt) : null,
        prE("p", { className: "dur-note" }, prT(r.note, lang)),
        PrChips({ keys: r.s, all: DD.srcs })));
    }
    kids.push(prE("h4", { key: "gh" + i, className: "pr-sec-h" }, prT(g.h, lang)));
    kids.push(prE("div", { key: "gr" + i, className: "dur-rows" }, rows));
  }
  for (i = 0; i < DD.open.length; i++) ops.push(prE("li", { key: "o" + i, className: "pr-li" }, prT(DD.open[i], lang)));
  kids.push(prE("div", { key: "op", className: "pr-open" },
    prE("h4", { className: "pr-sec-h" }, prT(DD.openTag, lang)),
    prE("ul", { className: "pr-list2" }, ops)));
  kids.push(PrSources({ key: "src", all: DD.srcs, lang: lang }));
  return prE("div", { className: "pr-detail" }, kids);
}

"""

anchor = "/* ===== Phase 2:"
if anchor not in s:
    sys.exit("module anchor missing")
s = s.replace(anchor, MODULE + anchor, 1)
log.append("duration screen injected (%d bytes)" % len(MODULE))

# a drawer entry under «الأدوية», a title, a remembered section id, and the route
old_item = '{id:"abx",ar:"' + "المضادات الحيوية" + '",icon:"antibiotic"},'
new_item = old_item + '{id:"abxdur",ar:"' + "مدة المضاد الحيوي" + '",icon:"antibiotic"},'
if old_item not in s:
    sys.exit("drawer anchor missing")
s = s.replace(old_item, new_item, 1)
log.append("drawer: added abxdur under the drug group")

# the app bar and drawer label also need an English entry in the i18n dictionary
old_dict = 'var D={"\u0627\u0644\u062d\u0627\u0633\u0628\u0627\u062a":"Calculations",'
new_dict = 'var D={"' + esc("\u0645\u062f\u0629 \u0627\u0644\u0645\u0636\u0627\u062f \u0627\u0644\u062d\u064a\u0648\u064a") + '":"Antibiotic duration",' + old_dict[len('var D={'):]
if old_dict not in s:
    sys.exit("i18n anchor missing")
s = s.replace(old_dict, new_dict, 1)
log.append("i18n: Antibiotic duration")

old_gb = 'Gb={shift:"'
new_gb = 'Gb={abxdur:"' + "مدة المضاد الحيوي" + '",shift:"'
if old_gb not in s:
    sys.exit("appbar anchor missing")
s = s.replace(old_gb, new_gb, 1)
log.append("app bar title added")

old_en = 'En=["shift","catalog","check","protocols","admit","drugs","abx",'
new_en = 'En=["shift","catalog","check","protocols","admit","drugs","abx","abxdur",'
if old_en not in s:
    sys.exit("section-id anchor missing")
s = s.replace(old_en, new_en, 1)
log.append("section id registered")

old_disp = 'F==="catalog"?(0,c.jsx)(CatalogScreen,{}):null]'
new_disp = 'F==="catalog"?(0,c.jsx)(CatalogScreen,{}):F==="abxdur"?(0,c.jsx)(DurScreen,{}):null]'
if old_disp not in s:
    sys.exit("dispatcher anchor missing")
s = s.replace(old_disp, new_disp, 1)
log.append("dispatcher: abxdur -> DurScreen")

# ---------- 6. stylesheet ----------
CSS = """
/* antibiotic duration table */
.dur-rows{display:flex;flex-direction:column;gap:8px}
.dur-row{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius-2);padding:10px 12px}
.dur-top{display:flex;align-items:baseline;justify-content:space-between;gap:8px;flex-wrap:wrap}
.dur-inf{flex:1 1 140px;min-width:0;font-size:var(--fs-meta);font-weight:700;color:var(--ink)}
.dur-dur{flex:0 1 auto;max-width:100%;font-size:var(--fs-meta);font-weight:700;color:var(--accent-ink);background:var(--accent-soft);border-radius:8px;padding:2px 8px;white-space:normal;overflow-wrap:break-word;line-height:1.6}
.dur-alt{display:block;margin-top:2px;font-size:var(--fs-tiny);color:var(--ink-3);direction:ltr;text-align:start}
.dur-note{margin:6px 0 0;font-size:var(--fs-meta);line-height:1.75;color:var(--ink-2)}
"""
css_path = os.path.join(ROOT, "assets", "app.css")
css = open(css_path, encoding="utf-8").read()
if ".dur-row{" in css:
    sys.exit("duration styles already present")
css = css + CSS
open(css_path, "w", encoding="utf-8").write(css)
log.append("stylesheet appended (+%d bytes)" % len(CSS))

# ---------- 7. stamp the build ----------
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

if base != new_name and os.path.exists(os.path.join(ROOT, base)):
    os.remove(os.path.join(ROOT, base))
    log.append("removed superseded %s" % base)

print("\n".join(log))
print("new build:", build, "->", new_name)
