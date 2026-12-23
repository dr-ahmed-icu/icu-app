#!/usr/bin/env python3
"""Apply the shift-cards + information-architecture patch to the ICU app bundle."""
import hashlib, io, json, os, re, sys, time

ROOT = os.path.dirname(os.path.abspath(__file__)) + "/.."
ROOT = os.path.normpath(ROOT)
OLD = os.path.join(ROOT, "_patch", "base.js")
s = open(OLD, encoding="utf-8").read()
orig_len = len(s)
log = []


def sub_once(pattern, repl, label, flags=0):
    global s
    m = re.search(pattern, s, flags)
    if not m:
        sys.exit("ANCHOR MISSING: " + label)
    s = s[:m.start()] + repl + s[m.end():]
    log.append("%-40s @%d" % (label, m.start()))


# 1. i18n dictionary entries for the new navigation labels
D_ADD = [
    ("الشيفت", "Shift"),
    ("هاندوفر وراوند", "Handover & rounds"),
    ("الطوارئ", "Emergencies"),
    ("المريض والتنفس", "Patient & breathing"),
    ("الحسابات والدرجات", "Calculators & scores"),
    ("حاسبة التنقيط والمضخة", "Drip & pump calculator"),
    ("تقطير الفازوبريسرز", "Vasopressor infusion"),
    ("هاندوفر SBAR · راوند يومي · FAST HUGS BID", "SBAR handover · daily rounds · FAST HUGS BID"),
    ("بروتوكولات الطوارئ والحالات الحرجة", "Emergency protocols and critical states"),
    ("الوزن والكرياتينين و CrCl", "Weight, creatinine and CrCl"),
]
head = s[:600000]
pairs = []
for ar, en in D_ADD:
    if '"%s":' % ar not in head:
        pairs.append(json.dumps(ar, ensure_ascii=False) + ":" + json.dumps(en, ensure_ascii=False))
if pairs:
    sub_once(r"var D=\{", "var D={" + ",".join(pairs) + ",", "i18n entries (%d)" % len(pairs))

# 2. new drawer: five groups, every previous item still there, plus the new section
NEW_U5 = (
    'var U5=['
    '{label:"الشيفت",items:['
    '{id:"shift",ar:"هاندوفر وراوند",icon:"clipboard"},'
    '{id:"patient",ar:"مريضك",icon:"patient"},'
    '{id:"check",ar:"قبل ما تكتب الدوا",icon:"check"}]},'
    '{label:"الطوارئ",items:['
    '{id:"protocols",ar:"بروتوكولات الطوارئ",icon:"critical"},'
    '{id:"crit",ar:"الحالات الحرجة",icon:"critical"},'
    '{id:"arrhythmia",ar:"اضطرابات النظم",icon:"abg"},'
    '{id:"dcshock",ar:"الصدمة الكهربائية",icon:"critical"},'
    '{id:"thrombo",ar:"مذيبات الجلطات",icon:"thrombo"},'
    '{id:"admit",ar:"معايير الدخول",icon:"critical"}]},'
    '{label:"الأدوية",items:['
    '{id:"drugs",ar:"الأدوية",icon:"pill"},'
    '{id:"abx",ar:"المضادات الحيوية",icon:"antibiotic"},'
    '{id:"coverage",ar:"خريطة التغطية",icon:"antibiotic"},'
    '{id:"inter",ar:"فحص التداخل",icon:"interaction"},'
    '{id:"sedation",ar:"التهدئة والتسكين",icon:"patient"},'
    '{id:"anticoag",ar:"مضادات التخثر",icon:"thrombo"},'
    '{id:"electrolytes",ar:"الكهارل والتركيزات",icon:"fluids"},'
    '{id:"nutrition",ar:"التغذية في العناية",icon:"fluids"}]},'
    '{label:"المريض والتنفس",items:['
    '{id:"vent",ar:"التهوية",icon:"vent"},'
    '{id:"weaning",ar:"الفصل عن التنفس",icon:"vent"},'
    '{id:"abg",ar:"غازات الدم",icon:"abg"},'
    '{id:"fluids",ar:"السوائل والمنشطات",icon:"fluids"},'
    '{id:"renal",ar:"الجرعات الكلوية",icon:"calc"}]},'
    '{label:"الحسابات والدرجات",items:['
    '{id:"calc",ar:"حاسبة التنقيط والمضخة",icon:"calc"},'
    '{id:"infusion",ar:"تقطير الفازوبريسرز",icon:"calc"},'
    '{id:"scores",ar:"الدرجات",icon:"calc"},'
    '{id:"cases",ar:"حجز الحالات",icon:"calc"}]}'
    '],G5=['
)
sub_once(r"var U5=\[.*?\],G5=\[", NEW_U5, "drawer groups", re.S)

# 3. home tiles: the shift section first, then the sections he actually opens
NEW_VB = (
    'function Vb(){'
    'var base=['
    '{id:"shift",ar:"الشيفت",sub:"هاندوفر SBAR · راوند يومي · FAST HUGS BID",icon:"clipboard"},'
    '{id:"drugs",ar:"الأدوية",sub:__I18N.fmt("بحث بالعربي أو الإنجليزي · {0} دوا",[bn()]),icon:"pill"},'
    '{id:"protocols",ar:"بروتوكولات الطوارئ",sub:"بروتوكولات الطوارئ والحالات الحرجة",icon:"critical"},'
    '{id:"patient",ar:"مريضك",sub:"الوزن والكرياتينين و CrCl",icon:"patient"},'
    '{id:"abg",ar:"غازات الدم",sub:"الاضطراب والتعويض والفجوة",icon:"abg"}];'
    'var out=[],seen={},i,id;'
    'for(i=0;i<base.length;i++){out.push(base[i]);seen[base[i].id]=1;}'
    'try{var p=n5(),rec=(p&&p.recents)||[];'
    'for(i=0;i<rec.length&&out.length<7;i++){id=rec[i]&&rec[i].id;'
    'if(!id||seen[id]||id==="drug"||!H5[id])continue;'
    'out.push({id:id,ar:$5[id]||id,sub:"",icon:H5[id]});seen[id]=1;}}catch(e){}'
    'return out;}'
)
sub_once(r"function Vb\(\)\{return\[.*?icon:\"fluids\"\}\]\}", NEW_VB, "home tiles", re.S)

# 4. home order: tiles first, the emergency-doses strip right under them, and no second
#    "Sections" heading sitting on top of the strip
tiles_end = r',u\.id\)\)\}\),\(0,c\.jsx\)\(PrFavs,\{\}\)'
sub_once(r'\(0,c\.jsx\)\(e5,\{onPick:u=>Ya\(u\)\}\),', '', "early emergency strip removed")
sub_once(r'\(0,c\.jsx\)\("div",\{className:"h",children:\(0,c\.jsx\)\("span",\{children:"\\u0627\\u0644\\u0623\\u0642\\u0633\\u0627\\u0645"\}\)\}\),', '', "redundant heading removed")
sub_once(tiles_end, ',u.id))}),(0,c.jsx)(e5,{onPick:u=>Ya(u)}),(0,c.jsx)(PrFavs,{})', "emergency strip after tiles")

# 5. app bar title for the new section
sub_once(r'Gb=\{main:"', 'Gb={shift:"الشيفت",main:"', "appbar title")

# 5. the section ids the app remembers as a place
sub_once(r'En=\["check",', 'En=["shift","check",', "section id list")

# 6. a clipboard icon for the new section (the icon set had none)
sub_once(
    r'var I=V\(ia\(\)\),mh=\{interaction:',
    'var I=V(ia()),mh={clipboard:(0,I.jsxs)(I.Fragment,{children:[(0,I.jsx)("rect",{x:"5",y:"4",width:"14",height:"17",rx:"2"}),(0,I.jsx)("path",{d:"M9 4h6v3H9z"}),(0,I.jsx)("path",{d:"M8.5 11h7M8.5 15h7"})]}),interaction:',
    "clipboard icon",
)

# 7. route the new section to its screen
sub_once(r'F==="check"\?\(0,c\.jsx\)\(PrCheck,\{\}\):null\]',
         'F==="check"?(0,c.jsx)(PrCheck,{}):F==="shift"?(0,c.jsx)(ShiftScreen,{}):null]',
         "section dispatcher")

# 8. the module itself, loaded before the first render
module = open(os.path.join(ROOT, "_patch", "shift_module.js"), encoding="utf-8").read()
sub_once(r"var Q5=V\(ia\(\)\);\(0,J5\.createRoot\)",
         module + "\nvar Q5=V(ia());(0,J5.createRoot)",
         "shift module")

# 9. the stylesheet
css = open(os.path.join(ROOT, "_patch", "shift.css"), encoding="utf-8").read()
css_path = os.path.join(ROOT, "assets", "app.css")
base_css = open(os.path.join(ROOT, "_patch", "base.css"), encoding="utf-8").read()
open(css_path, "w", encoding="utf-8").write(base_css + css)
log.append("%-40s +%d bytes" % ("stylesheet appended", len(css)))

# 10. write the new bundle under its own content hash
build = hashlib.sha256((s + open(css_path, encoding="utf-8").read()).encode("utf-8")).hexdigest()[:12]
new_name = "app.%s.js" % build
open(os.path.join(ROOT, new_name), "w", encoding="utf-8").write(s)

# 11. point index.html, sw.js and version.json at the new build
idx_path = os.path.join(ROOT, "index.html")
idx = open(idx_path, encoding="utf-8").read()
idx = re.sub(r"app\.[0-9a-f]{12}\.js\?v=[0-9a-f]{12}", new_name + "?v=" + build, idx)
idx = re.sub(r"app\.css\?v=[0-9a-f]{12}", "app.css?v=" + build, idx)
idx = re.sub(r"sw\.js\?v=[0-9a-f]{12}", "sw.js?v=" + build, idx)
open(idx_path, "w", encoding="utf-8").write(idx)

sw_path = os.path.join(ROOT, "sw.js")
sw = open(sw_path, encoding="utf-8").read()
sw = re.sub(r"const VERSION = '[0-9a-f]{12}';", "const VERSION = '%s';" % build, sw)
sw = re.sub(r"\./app\.[0-9a-f]{12}\.js\?v=[0-9a-f]{12}", "./" + new_name + "?v=" + build, sw)
sw = re.sub(r"app\.css\?v=[0-9a-f]{12}", "app.css?v=" + build, sw)
open(sw_path, "w", encoding="utf-8").write(sw)

json.dump({"version": build, "builtAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())},
          open(os.path.join(ROOT, "version.json"), "w", encoding="utf-8"))

# 12. drop the superseded bundles (unreferenced; the repo carried 28 of them)
removed = []
for name in sorted(os.listdir(ROOT)):
    if re.match(r"^app\.[0-9a-f]{12}\.js$", name) and name != new_name:
        os.remove(os.path.join(ROOT, name))
        removed.append(name)
log.append("%-40s %d files" % ("old bundles removed", len(removed)))

print("\n".join(log))
print("old bundle %d bytes -> new %d bytes" % (orig_len, len(s)))
print("new build id:", build, "->", new_name)
