#!/usr/bin/env python3
"""Three audit fixes in one build.

3. Egyptian products: a trade name must land on the label that exists, and one count everywhere.
   Cause: canonical() resolved an active string against the *loaded* drug entries, which are empty
   when the index table is built, so every salt kept its own key ("bisoprolol fumarate") and the
   result card said "no label" while the app held the bisoprolol label. Now it resolves against the
   bundled index too, and the card counts the same number the drug page counts.
4. Calculator names: the drawer entry and the screen that opens now carry the same name.
5. Interaction screen: says up front how many labels carry no interaction section, before picking.
"""
import glob, hashlib, json, os, re, sys, time

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
m = re.search(r'app\.([0-9a-f]{12})\.js\?v=[0-9a-f]{12}', idx)
if not m:
    sys.exit("cannot find the live bundle in index.html")
base = "app.%s.js" % m.group(1)
s = open(os.path.join(ROOT, base), encoding="utf-8").read()
log = []

def esc(t, upper=True):
    fmt = "\\u%04X" if upper else "\\u%04x"
    return "".join(fmt % ord(ch) if ord(ch) > 127 else ch for ch in t)

def sub_once(old, new, label):
    """The bundle mixes literal Arabic and \\uXXXX escapes (either case); try each form."""
    global s
    for i, (a, b) in enumerate((
            (old, new),
            (esc(old, True), esc(new, True)),
            (esc(old, False), esc(new, False)))):
        if s.count(a) == 1:
            s = s.replace(a, b)
            log.append(label)
            return
    sys.exit("ANCHOR %s: not found in any form" % label)

# ---- 3. salt-aware canonical, resolved against the bundled index as well as loaded entries
sub_once("for(let n of l)if(pg.has(n))return n;return Ct[t]||t}",
         "for(let n of l)if(pg.has(n)||b0[n])return n;return Ct[t]||t}",
         "canonical: bundled keys")
sub_once("let m=b=>{if(!b.row.combo||!r.length)return b.canonical;for(let p of r)if(b.tokens.includes(p)||b.activeKey.includes(p))return p;return b.canonical};",
         "let m=b=>{if(!b.row.combo||!r.length)return Xd(b.row.active)||b.canonical;for(let p of r)if(b.tokens.includes(p)||b.activeKey.includes(p))return p;return Xd(b.row.active)||b.canonical};",
         "canonical at search time")
# one authoritative count on the result card (the drug page counts egyptTotal)
sub_once('children:u.egypt.length?__I18N.fmt("{0} ', 'children:(u.egyptTotal||u.egypt.length)?__I18N.fmt("{0} ', "result card: count shown")
sub_once('[u.egypt.length,fn(u.egypt)', '[(u.egyptTotal||u.egypt.length),fn(u.egypt)', "result card: count value")

# ---- 4. drawer name == screen name
sub_once('{id:"calc",ar:"حاسبة التنقيط والمضخة",icon:"calc"},{id:"infusion",ar:"تقطير الفازوبريسرز",icon:"calc"}',
         '{id:"calc",ar:"حاسبة التنقيط والمضخة",icon:"calc"},{id:"infusion",ar:"حاسبة التقطير من الكيس",icon:"calc"}',
         "drawer: infusion label")
sub_once('infusion:"حاسبة التقطير",calc:"حاسبة الحقن"',
         'infusion:"حاسبة التقطير من الكيس",calc:"حاسبة التنقيط والمضخة"',
         "appbar: calculator titles")
sub_once('var D={', 'var D={"حاسبة التقطير من الكيس":"Drip calculator from the bag",', "i18n: new label")

# ---- 5. interaction screen states the gap before a pair is picked
drugs, missing = 0, 0
for path in sorted(glob.glob(os.path.join(ROOT, "data", "*.json"))):
    if os.path.basename(path) == "index.json":
        continue
    for name, entry in json.load(open(path, encoding="utf-8")).items():
        drugs += 1
        if not any("drug_interactions" in (g.get("l") or {}) for g in entry.get("g", [])):
            missing += 1
line = ('kids.push(prE("p", { key: "i2", className: "pr-intro" }, lang === "en"\n'
        '    ? "%d of the %d drugs in the app carry no interaction section in their label. If one of your two is one of them, this screen says so instead of showing an empty result."\n'
        '    : "من %d دوا في التطبيق، %d نشرة مفيهاش قسم تداخلات أصلاً. لو واحد من الدوايين اللي اخترتهم منهم، الشاشة هتقولك كده بدل ما تسيب النتيجة فاضية."));\n  '
        % (missing, drugs, drugs, missing))
sub_once('kids.push(Pr3Picker({ key: "pa",', line + 'kids.push(Pr3Picker({ key: "pa",', "interaction hint")

# ---- stamp
css = open(os.path.join(ROOT, "assets", "app.css"), encoding="utf-8").read()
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
print("interaction gap: %d of %d drugs" % (missing, drugs))
print("build:", build, "->", new_name)
