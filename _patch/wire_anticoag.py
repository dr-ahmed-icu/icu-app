#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render the curated anticoagulant content on the drug page.

The numbers come from curation/anticoag.json, transcribed from the EDF Blood Disorder
Medications volume 2025 with page numbers, and from the EDA high-alert list for the
strength-confusion line. Nothing here is typed into the bundle by hand: the curation file
is embedded as a constant and the render reads it.

Two cards are added per drug, placed by the existing page-order function:
  - «الجرعات المصرية» after the dose card: the Egyptian presentations and the dose for each
    indication separately, with the page each came from.
  - «التحاليل المطلوبة» after the renal adjustment: what to check before, what monitors
    therapy, the target, and the stop rule, saying plainly when no target is given.
A drug with a strength-confusion entry also gets a strip at the top of the page.
"""
import hashlib, io, json, os, re, sys

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open("app.%s.js" % cur, encoding="utf-8").read()
css = io.open("assets/app.css", encoding="utf-8").read()
data = json.load(io.open("curation/anticoag.json", encoding="utf-8"))
log = []

if "var ANTICOAG=" in s:
    sys.exit("anticoag already wired")

def sub_once(a, b, label):
    global s
    n = s.count(a)
    if n != 1:
        sys.exit("ANCHOR %s: found %d" % (label, n))
    s = s.replace(a, b)
    log.append(label)

CUR = json.dumps(data, ensure_ascii=False, separators=(",", ":"))

FUNCS = r"""
var ANTICOAG=%s;
function ACg(g){var k=String(g||"").toLowerCase().trim();return ANTICOAG.drugs[k]||null;}
function ACRows(rows,label){if(!rows||!rows.length)return null;var out=[];
 for(var i=0;i<rows.length;i++){out.push((0,c.jsxs)("div",{className:"ac-row",key:label+i,children:[
  (0,c.jsx)("span",{className:"ac-k",children:label}),
  (0,c.jsx)("span",{className:"ac-v",dir:"ltr",children:ISOL(rows[i])})]));}
 return out;}
function ACWarn(g){var a=ACg(g);if(!a||!a.strength_warning)return null;
 return (0,c.jsxs)("div",{className:"ac-warn",children:[
  (0,c.jsx)("b",{children:"تحذير التركيزات قبل أي حاجة"}),
  (0,c.jsx)("span",{dir:"rtl",children:ISOL(a.strength_warning.text)}),
  (0,c.jsx)("i",{children:"المصدر: القائمة القومية للأدوية عالية الخطورة — هيئة الدواء المصرية، أكتوبر 2025"})]);}
function ACDose(g){var a=ACg(g);if(!a)return null;
 var ch=[];var k=0;
 var pres=a.presentations||[];
 if(pres.length){ch.push((0,c.jsx)("p",{className:"ac-h",key:"hp",children:"الأشكال والتركيزات في مصر"}));
  for(k=0;k<pres.length;k++){ch.push((0,c.jsxs)("div",{className:"ac-row",key:"p"+k,children:[
   (0,c.jsx)("span",{className:"ac-k",children:"شكل مصري"}),
   (0,c.jsx)("span",{className:"ac-v",dir:"ltr",children:ISOL(pres[k].strength+" · "+pres[k].route)})]));}}
 var inds=a.indications||[];
 if(inds.length){ch.push((0,c.jsx)("p",{className:"ac-h",key:"hi",children:"الجرعة لكل دواعي الاستخدام لوحدها"}));
  for(k=0;k<inds.length;k++){ch.push((0,c.jsxs)("div",{className:"ac-row",key:"i"+k,children:[
   (0,c.jsx)("span",{className:"ac-k",dir:"ltr",children:inds[k].name}),
   (0,c.jsx)("span",{className:"ac-v",dir:"ltr",children:ISOL(inds[k].dose)})]));}}
 var gaps=a.gaps||[];
 if(gaps.length){ch.push((0,c.jsx)("p",{className:"ac-h",key:"hg",children:"اللي مش متأكدين منه"}));
  for(k=0;k<gaps.length;k++){ch.push((0,c.jsx)("p",{className:"ac-gap",key:"g"+k,children:gaps[k]}));}}
 if(!ch.length)return null;
 if(a.source){ch.unshift((0,c.jsx)("p",{className:"dr-hint",key:"s",children:(a.citation&&a.citation.kind==="elabel"?"المصدر: النشرة الإلكترونية المصرية — "+a.citation.sections:"المصدر: دستور الأدوية المصري — أدوية أمراض الدم 2025 (EDREX: GL.CAP.Care.032)، ص "+a.pages)}));}
 return (0,c.jsxs)(ae,{icon:"dose",title:"الجرعات المصرية",subtitle:"Egyptian presentations and doses — EDA formulary",cite:1,children:ch});}
function ACLab(g){var a=ACg(g);if(!a||!a.lab)return null;var L=a.lab;var ch=[];var k=0;
 if(a.source){ch.push((0,c.jsx)("p",{className:"dr-hint",key:"s",children:"المصدر: دستور الأدوية المصري — أدوية أمراض الدم 2025، ص "+a.pages}));}
 var before=ACRows(L.before,"قبل ما تبدأ")||[];
 for(k=0;k<before.length;k++)ch.push(before[k]);
 var during=ACRows(L.during,"اللي بيتابع العلاج")||[];
 for(k=0;k<during.length;k++)ch.push(during[k]);
 if(L.target){ch.push((0,c.jsxs)("div",{className:"ac-row ac-target",key:"t",children:[
  (0,c.jsx)("span",{className:"ac-k",children:"الهدف"}),
  (0,c.jsx)("span",{className:"ac-v",dir:"ltr",children:ISOL(L.target)})]));}
 if(L.stop_rule){ch.push((0,c.jsxs)("div",{className:"ac-row ac-stop",key:"x",children:[
  (0,c.jsx)("span",{className:"ac-k",children:"امتى توقف"}),
  (0,c.jsx)("span",{className:"ac-v",dir:"ltr",children:ISOL(L.stop_rule)})]));}
 if(L.note){ch.push((0,c.jsx)("p",{className:"ac-gap",key:"n",dir:"ltr",children:ISOL(L.note)}));}
 if(a.reversal){ch.push((0,c.jsxs)("div",{className:"ac-row",key:"r",children:[
  (0,c.jsx)("span",{className:"ac-k",children:"عكس التأثير"}),
  (0,c.jsx)("span",{className:"ac-v",dir:"ltr",children:ISOL(a.reversal)})]));}
 if(!ch.length)return null;
 return (0,c.jsxs)(ae,{icon:"warn",title:"التحاليل المطلوبة",subtitle:"Lab tests and monitoring",cite:1,children:ch});}
""" % CUR

marker = "function PG("
i = s.find(marker)
if i < 0:
    sys.exit("PG not found")
s = s[:i] + FUNCS + s[i:]
log.append("render functions")

# place the cards in the settled order
sub_once('"الجرعة كاملة","التحضير والتخفيف"', '"الجرعة كاملة","الجرعات المصرية","التحضير والتخفيف"', "order: doses")
sub_once('"الغسيل الكلوي (RRT)","التداخلات"', '"الغسيل الكلوي (RRT)","التحاليل المطلوبة","التداخلات"', "order: labs")

# insert the elements into the page children array
anchor = 'PG([(0,c.jsxs)("div",{className:"dr-titlerow",children:['
if anchor not in s:
    sys.exit("page array anchor not found")
s = s.replace(anchor, 'PG([ACWarn(f.generic),ACDose(f.generic),ACLab(f.generic),' + anchor[len("PG(["):], 1)
log.append("page array")

build = hashlib.sha256((s + css).encode("utf-8")).hexdigest()[:12]
io.open("app.%s.js" % build, "w", encoding="utf-8").write(s)
io.open("/tmp/ac_id", "w").write(build)
print("\n".join(log))
print("build", build)
