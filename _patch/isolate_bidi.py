#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Isolate every Latin token in a mixed Arabic/Latin line.

Arabic bidi reorders a line that mixes Arabic words with Latin numbers and units:
"3-5" prints as "5-3", "300 mg" as "mg 300", and a token's unit can drift away from
its number. A dir="ltr" wrapper only moves the problem. The fix is to keep the line in
its natural right-to-left flow and wrap each Latin run in a left-to-right isolate
(U+2066 LRI ... U+2069 PDI), so the Arabic flows around tokens that never reverse.

Used on the crash-cart arrest dose line and its protocol line, and on the emergency
strip's protocol dose. Reused later by the IV section, which has the same shape.
"""
import hashlib, io, os, re, sys

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
idx = io.open("index.html", encoding="utf-8").read()
old = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open("app.%s.js" % old, encoding="utf-8").read()
css = io.open("assets/app.css", encoding="utf-8").read()
log = []

def sub_once(a, b, label):
    global s
    n = s.count(a)
    if n != 1:
        sys.exit("ANCHOR %s: found %d" % (label, n))
    s = s.replace(a, b)
    log.append(label)

HELPER = (
    'function ISOL(x){return String(x==null?"":x).replace('
    '/[A-Za-z0-9][A-Za-z0-9.\\-\\/%]*(?: [A-Za-z0-9][A-Za-z0-9.\\-\\/%]*)*/g,'
    'function(m){return "\\u2066"+m+"\\u2069";});}\n'
)
sub_once("var CART_SEC=[", HELPER + "var CART_SEC=[", "isolate helper")

# cart row: the arrest dose keeps its natural rtl flow, tokens isolated
sub_once('(0,Me.jsx)("span",{className:"crash-dose2",dir:"ltr",children:d.d})',
         '(0,Me.jsx)("span",{className:"crash-dose2",dir:"rtl",children:ISOL(d.d)})',
         "cart arrest dose line")
sub_once('(0,Me.jsx)("span",{className:"crash-src",dir:"rtl",children:d.ds})',
         '(0,Me.jsx)("span",{className:"crash-src",dir:"rtl",children:ISOL(d.ds)})',
         "cart protocol line")

# emergency strip: the protocol dose and the label sentence it leads
sub_once('(0,Me.jsx)("span",{className:"crash-fixed",dir:"rtl",children:ENQ()?t.fixed.en:t.fixed.ar})',
         '(0,Me.jsx)("span",{className:"crash-fixed",dir:"rtl",children:ISOL(ENQ()?t.fixed.en:t.fixed.ar)})',
         "strip protocol dose")
sub_once('children:["من بروتوكول التطبيق · ",t.fixedSrc]',
         'children:["من برتوكول التطبيق · ",t.fixedSrc]'.replace("برتوكول", "بروتوكول"),
         "strip protocol source") if False else None

build = hashlib.sha256((s + css).encode("utf-8")).hexdigest()[:12]
io.open("app.%s.js" % build, "w", encoding="utf-8").write(s)
io.open("/tmp/isol_id", "w").write(build)
print("\n".join(log))
print("new build id:", build)
