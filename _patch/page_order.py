#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render the drug page from a settled order instead of source order.

The seven sections the user settled: Egyptian trade names, indications, dose, critical
warnings, renal and hepatic adjustment, interactions, pregnancy and lactation.

The cards are nested JSX in a fixed sequence, so instead of moving them by hand the page
children array is passed through one ordering function keyed by each card's own title.
Elements without a section title (the title row, the route tabs, the patient card, the
form guard) keep their place at the top.
"""
import hashlib, io, os, re, sys

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open("app.%s.js" % cur, encoding="utf-8").read()

if "function PG(" in s:
    sys.exit("page order already applied")

ORDER = ["أسماء في السوق المصري", "المؤشرات", "الجرعة حسب الدواعي", "الجرعة كاملة",
         "التحضير والتخفيف", "الإعطاء ومعدل التسريب", "تحذير في إطار", "موانع الاستخدام",
         "تحذيرات", "الاحتياطات", "تعديل الجرعة", "الغسيل الكلوي (RRT)", "التداخلات",
         "الحمل والرضاعة", "نقص إنزيم G6PD", "الأشكال والتركيزات", "فئات معينة",
         "الجرعة الزائدة", "التخزين", "وصف الدوا", "المصدر"]
FUNC = ("function PG(a){var O=%s;var out=[];for(var i=0;i<a.length;i++){"
        "var e=a[i],t=e&&e.props&&e.props.title;var k=t?O.indexOf(t):-1;"
        "out.push({e:e,o:k<0?-1:k,i:i});}"
        "out.sort(function(x,y){if(x.o!==y.o)return x.o-y.o;return x.i-y.i;});"
        "var r=[];for(var j=0;j<out.length;j++)r.push(out[j].e);return r;}\n"
        % ('["' + '","'.join(ORDER) + '"]'))

anchor = 'F==="drug"?(0,c.jsx)(c.Fragment,{children:f?(0,c.jsxs)(c.Fragment,{children:['
i = s.find(anchor)
if i < 0:
    sys.exit("drug page anchor not found")
start = i + len(anchor) - 1  # the '[' of children
assert s[start] == "[", s[start-1:start+1]
# match the array
depth = 1
k = start + 1
instr = None
esc = False
while k < len(s):
    ch = s[k]
    if instr:
        if esc:
            esc = False
        elif ch == "\\":
            esc = True
        elif ch == instr:
            instr = None
    else:
        if ch in '"\'':
            instr = ch
        elif ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
            if depth == 0:
                break
    k += 1
if depth != 0:
    sys.exit("array not closed")
print("page children array:", start, "to", k, "length", k - start)

s = s[:start] + "PG(" + s[start:k+1] + ")" + s[k+1:]
# insert the ordering function before the page component that uses it
marker = "function CartSec("
j = s.find(marker)
if j < 0:
    sys.exit("statement-level anchor for the ordering function not found")
s = s[:j] + FUNC + s[j:]

css = io.open("assets/app.css", encoding="utf-8").read()
build = hashlib.sha256((s + css).encode("utf-8")).hexdigest()[:12]
io.open("app.%s.js" % build, "w", encoding="utf-8").write(s)
io.open("/tmp/order_id", "w").write(build)
print("build", build)
