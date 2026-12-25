#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Three English-mode leaks: the amiodarone 24-hour line, and two screens with no title."""
import hashlib, io, os, re

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
idx = io.open("index.html", encoding="utf-8").read()
old = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
raw = io.open("app.%s.js" % old, encoding="utf-8").read()

def once(before, after, label):
    global raw
    assert raw.count(before) == 1, "anchor: " + label
    raw = raw.replace(before, after)
    print("patched:", label)

# 1. the two screens that kept the fallback title «دليل الدوا»
once('Gb={abxdur:"مدة المضاد الحيوي",',
     'Gb={modes:"مودات الفنت",calcs:"الحاسبات",abxdur:"مدة المضاد الحيوي",',
     "titles for modes and calcs")
# 2. its English
once('"الحاسبات":"Calculations",', '"الحاسبات":"Calculations","مودات الفنت":"Ventilator modes",',
     "dictionary for modes")

# 3. the amiodarone maintenance line was Arabic inside an English screen
once('function prLang() {', 'function ENQ(){try{return !!(window.__I18N&&window.__I18N.get&&window.__I18N.get()==="en");}catch(e){return false;}}\nfunction prLang() {',
     "ENQ helper")
once('(0,Me.jsxs)("span",{className:"crash-maint",dir:"rtl",children:["إجمالي أول 24 ساعة: ",(0,Me.jsx)("span",{dir:"ltr",children:mt})]})',
     '(0,Me.jsxs)("span",{className:"crash-maint",dir:ENQ()?"ltr":"rtl",children:[ENQ()?"First 24-hour total: ":"إجمالي أول 24 ساعة: ",(0,Me.jsx)("span",{dir:"ltr",children:mt})]})',
     "amiodarone 24-hour line")

css = io.open("assets/app.css", encoding="utf-8").read()
new_id = hashlib.sha256((raw + css).encode()).hexdigest()[:12]
io.open("app.%s.js" % new_id, "w", encoding="utf-8").write(raw)
io.open("/tmp/lang_id", "w").write(new_id)
print("new build id:", new_id)
