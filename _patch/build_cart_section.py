#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Wire the «كراش كار» section into the app.

Built on curation/crash-cart.json: the EDA national crash cart list (12), the national
emergency medication list (39), and the app's own additions in their own marked block.
One scannable list, the group name as a small label, one tap to the drug page.
"""
import glob, hashlib, io, json, os, re, sys

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
cart = json.load(io.open("curation/crash-cart.json", encoding="utf-8"))
keys = {}
for p in sorted(glob.glob("data/*.json")):
    if not os.path.basename(p)[0].isupper():
        continue
    for k, v in json.load(io.open(p, encoding="utf-8")).items():
        if isinstance(v, dict) and "g" in v:
            keys[k] = v

idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open("app.%s.js" % cur, encoding="utf-8").read()

alias = {}
for m in re.finditer(r'\{generic:"([^"]+)",ar:\[([^\]]*)\]', s):
    alias.setdefault(m.group(1), m.group(2).split('","')[0].strip('"'))

def cut(t, n=120):
    t = re.sub(r"\s+", " ", t or "").strip()
    if len(t) <= n:
        return t
    return t[:n].rsplit(" ", 1)[0] + "…"

ST = cart.get("display_states", {})
def live_forms(k):
    g = (keys.get(k) or {}).get("g") or []
    if not g:
        return None
    l = g[0].get("l") or {}
    t = re.sub(r"\s+", " ", str(l.get("dosage_forms_and_strengths", "") or "")).strip()
    if not t:
        t = re.sub(r"\s+", " ", str(l.get("how_supplied", "") or "")).strip()
    t = re.sub(r"^\d+(\.\d+)*\s*DOSAGE FORMS? (&|AND) STRENGTHS?\s*", "", t)
    return t or None

def mismatch(national, pres):
    if not national or not pres:
        return False
    nums = re.findall(r"\d+(?:[.,]\d+)?", national)
    return not any(n.replace(",", "") in pres.replace(",", "") for n in nums) if nums else False

def build_rows(rows, addition=False):
    out = []
    for r in rows:
        k = r.get("app_key") or r.get("key")
        name_ar = alias.get(k or "", "")
        label = name_ar or r.get("national_name") or k or ""
        in_app = bool(k and k in keys)
        pres = live_forms(k) if in_app else None
        if not pres:
            pres = r.get("presentation_label")
        if not pres:
            pres = (ST.get("not_in_label") or "النشرة مش ذاكرة كذا")
        else:
            pres = cut(pres)
        eg = 1 if mismatch((r.get("national_strength") or ""), pres) else 0
        note = None
        if not in_app:
            note = "مش في التطبيق"
        elif addition:
            note = "إضافة التطبيق"
        out.append({"n": label, "k": k or "", "r": (r.get("national_strength") or "").strip() or "",
                    "p": pres, "x": 1 if not in_app else 0, "a": 1 if addition else 0,
                    "e": eg, "note": note or ""})
    return out

secs = []
for sec in cart["sections"]:
    secs.append({"t": sec["title_ar"], "rows": build_rows(sec["rows"])})
adds = cart.get("additions", {}).get("rows") or []
if adds:
    secs.append({"t": cart["additions"]["title_ar"], "rows": build_rows(adds, addition=True)})

DATA = json.dumps(secs, ensure_ascii=False, separators=(",", ":"))
CITE = cart.get("cite", "")
SRC = cart.get("source", {})
SRCLINE = "%s — %s %s" % (SRC.get("name", ""), SRC.get("authority", ""), "إصدار " + SRC.get("version", ""))

FUNC = (
 'var CART_SEC=' + DATA + ';\n'
 'function CartSec(props){\n'
 ' var en=false;try{en=!!(window.__I18N&&window.__I18N.get&&window.__I18N.get()==="en");}catch(e){}\n'
 ' var out=[];\n'
 ' out.push((0,Me.jsxs)("div",{className:"crash-head",children:[(0,Me.jsx)("span",{className:"crash-title",children:en?"Crash cart":"كراش كار"}),(0,Me.jsx)("span",{className:"crash-sub",children:en?"Egyptian national list · 1/2024":"القائمة القومية المصرية · إصدار 1/2024"})]}));\n'
 ' out.push((0,Me.jsx)("p",{className:"dr-hint",children:en?"The list, the ampoule strength and the indication come from the Egyptian Drug Authority national list. Doses and preparation come from each drug\'s own label; a cell the label does not answer says so.":"الدوا والتركيز والدواعي من القائمة القومية لهيئة الدواء المصرية. الجرعة والتحضير من نشرة كل دوا نفسه، والخانة اللي النشرة ما بتردش عليها بتقول كده."}));\n'
 ' CART_SEC.forEach(function(sec){\n'
 '  out.push((0,Me.jsx)("p",{className:"dr-grouph",children:sec.t}));\n'
 '  sec.rows.forEach(function(d){\n'
 '   out.push((0,Me.jsxs)("button",{type:"button",className:"crash-row",onClick:function(){if(!d.x&&d.k)props.onPick(d.k);},children:[\n'
 '    (0,Me.jsx)("span",{className:"crash-name",children:d.n}),\n'
 '    (0,Me.jsx)("span",{className:"crash-route",children:d.r}),\n'
 '    (0,Me.jsx)("span",{className:"crash-dose",dir:"ltr",children:d.p}),\n'
 '    d.note?(0,Me.jsx)("span",{className:"crash-src",dir:"rtl",children:d.note}):null]}));\n'
 '  });\n'
 ' });\n'
 ' out.push((0,Me.jsx)("p",{className:"crash-note",children:"' + CITE.replace('"', "'") + ' · ' + SRCLINE.replace('"', "'") + '"}));\n'
 ' return (0,Me.jsx)("section",{className:"crash",children:out});\n'
 '}\n'
)

anchor_fn = "function e5("
if s.count(anchor_fn) != 1:
    sys.exit("strip component anchor: %d" % s.count(anchor_fn))
s = s.replace(anchor_fn, FUNC + anchor_fn, 1)

# menu entry, first in the emergency group
nav_old = '{label:"الطوارئ",items:[{id:"protocols"'
nav_new = '{label:"الطوارئ",items:[{id:"cart",ar:"كراش كار",icon:"critical"},{id:"protocols"'
if s.count(nav_old) != 1:
    sys.exit("nav anchor: %d" % s.count(nav_old))
s = s.replace(nav_old, nav_new, 1)

# route id lists
s = s.replace('En=["shift","catalog","check","protocols"', 'En=["shift","catalog","check","cart","protocols"', 1)
s = s.replace('$5=Object.fromEntries([{id:"protocols"', '$5=Object.fromEntries([{id:"cart",ar:"كراش كار"},{id:"protocols"', 1)
s = s.replace('H5=Object.fromEntries([...Fc,{id:"inter"', 'H5=Object.fromEntries([{id:"cart",ar:"",icon:"critical"},...Fc,{id:"inter"', 1)

# router branch
router_old = 'F==="crit"?(0,c.jsxs)(c.Fragment,{children:['
if s.count(router_old) != 1:
    sys.exit("router anchor: %d" % s.count(router_old))
s = s.replace(router_old, 'F==="cart"?(0,c.jsx)(CartSec,{onPick:Ya}):' + router_old, 1)

css = io.open("assets/app.css", encoding="utf-8").read()
marker = "/* crash cart section */"
if marker not in css:
    css += ("\n" + marker + "\n"
            ".crash-row .crash-dose{grid-column:1 / -1;text-align:left;direction:ltr;font-size:12px;line-height:1.45}\n"
            ".crash-row .crash-src{grid-column:1 / -1;text-align:right;font-size:11px;color:#8a4b3a;opacity:.85}\n")
    io.open("assets/app.css", "w", encoding="utf-8").write(css)

build = hashlib.sha256((s + css).encode("utf-8")).hexdigest()[:12]
io.open("app.%s.js" % build, "w", encoding="utf-8").write(s)
io.open("/tmp/cartsec_id", "w").write(build)
print("sections:", [(x["t"], len(x["rows"])) for x in secs])
print("build", build)
