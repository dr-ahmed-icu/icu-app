#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Emergency strip: the arrest bolus and the bradycardia dose lead their rows.

Two rows led with the wrong number. Epinephrine's row quoted only the label's infusion
titration ("Titrate 0.05 mcg/kg/min to 2 mcg/kg/min"), and atropine's quoted the label's
anticholinesterase-prevention dose in mg/kg, which is not a bradycardia dose.

Both numbers the ICU doctor needs are already in this app, in its own protocols:
  - adrenaline 1 mg IV, repeated every 3-5 minutes while resuscitation continues
    (cardiac arrest protocol, source ERC 2025 ALS)
  - atropine 500 micrograms IV, repeated every 3-5 minutes to a total of 3 mg
    (bradycardia protocol, source ERC 2025)

The rows now lead with those, name the protocol as the source, and the epinephrine label
sentence stays underneath as the label's own infusion text.
"""
import hashlib, io, os, re, sys

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
idx = io.open("index.html", encoding="utf-8").read()
old = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open("app.%s.js" % old, encoding="utf-8").read()
log = []

def sub_once(a, b, label):
    global s
    n = s.count(a)
    if n != 1:
        sys.exit("ANCHOR %s: found %d" % (label, n))
    s = s.replace(a, b)
    log.append(label)

# --- 1. the protocol numbers must exist in the app's own protocol text before we cite them
for need, who in [
    ('"ar":"أدرينالين وريد، وكرره كل 3–5 دقايق طول ما الإنعاش شغال."', "arrest adrenaline line"),
    ('"dose":{"ar":"1 مجم","en":"1 mg"}', "arrest adrenaline dose"),
    ('atropine 500 ميكروجرام وريد، ويتكرر كل 3‑5 دقايق لحد 3 mg', "bradycardia atropine line"),
    ('als25', "ALS source entry"),
    ('erc25', "ERC source entry"),
]:
    if need not in s:
        sys.exit("MISSING in bundle: %s" % who)
log.append("protocol text confirmed")

# --- 2. epinephrine row: arrest bolus first, label infusion underneath
old_epi = ('{key:"epinephrine",ar:"أدرينالين",route:"IV infusion",'
           'extract:/Titrate\\s+[\\d.]+\\s*mcg\\/kg\\/min\\s+to\\s+[\\d.]+\\s*mcg\\/kg\\/min[^.]*\\./i}')
new_epi = ('{key:"epinephrine",ar:"أدرينالين",route:"IV bolus · infusion",'
           'fixed:{ar:"1 مجم وريد في توقف القلب، ويتكرر كل 3-5 دقايق",'
           'en:"1 mg IV in cardiac arrest, repeated every 3-5 minutes"},'
           'fixedSrc:"ERC 2025 ALS",labelLead:"ونص النشرة للمعدل:",'
           'extract:/Titrate\\s+[\\d.]+\\s*mcg\\/kg\\/min\\s+to\\s+[\\d.]+\\s*mcg\\/kg\\/min[^.]*\\./i}')
sub_once(old_epi, new_epi, "epinephrine row")

# --- 3. atropine row: bradycardia dose only; the label's mg/kg prevention dose goes
old_atr = ('{key:"atropine",ar:"أتروبين",route:"IV",'
           'extract:/Usual initial dose is\\s+[\\d.]+\\s*(?:to\\s*[\\d.]+)?\\s*mg\\/kg[^.]*\\./i}')
new_atr = ('{key:"atropine",ar:"أتروبين",route:"IV · بطء القلب",'
           'fixed:{ar:"500 ميكروجرام وريد، ويتكرر كل 3-5 دقايق، بأقصى 3 مجم",'
           'en:"500 micrograms IV, repeated every 3-5 minutes, maximum 3 mg"},'
           'fixedSrc:"ERC 2025"}')
sub_once(old_atr, new_atr, "atropine row")

# --- 4. the row renders the protocol dose first, the label sentence under it
old_row = ('(0,Me.jsxs)("span",{className:"crash-dose",dir:"ltr",children:['
           't.lead&&o?(0,Me.jsxs)("span",{className:"crash-lead",dir:"rtl",children:[t.lead,": "]}):null,'
           'e?o||"النشرة مش بتدي رقم واحد واضح للطوارئ — افتح الصفحة":"…"]})')
new_row = ('(0,Me.jsxs)("span",{className:"crash-dose",dir:"ltr",children:['
           't.fixed?(0,Me.jsx)("span",{className:"crash-fixed",dir:"rtl",children:ENQ()?t.fixed.en:t.fixed.ar})'
           ':(t.lead&&o?(0,Me.jsxs)("span",{className:"crash-lead",dir:"rtl",children:[t.lead,": "]}):null),'
           't.fixed?null:(e?o||"النشرة مش بتدي رقم واحد واضح للطوارئ — افتح الصفحة":"…")]}),'
           't.fixed?(0,Me.jsxs)("span",{className:"crash-src",dir:"rtl",children:["من بروتوكول التطبيق · ",t.fixedSrc]}):null,'
           't.fixed&&o?(0,Me.jsxs)("span",{className:"crash-maint",dir:"rtl",children:[t.labelLead||"نص النشرة: ",'
           '(0,Me.jsx)("span",{dir:"ltr",children:o})]}):null')
sub_once(old_row, new_row, "row render")

# --- 5. the strip's own promise has to name the protocol, not only the label
sub_once('children:"من نص النشرة \\xB7 دوس تفتح الصفحة"',
         'children:"من النشرة ومن بروتوكول الإنعاش \\xB7 دوس تفتح الصفحة"',
         "strip subtitle")
sub_once('children:"كل جرعة فوق منقولة من نشرة الدوا نفسه، ورقم 1 بيرجع لنشرة الدوا اللي في صفحته مع تاريخها. اللي مكتوب عليه إن مفيش رقم واضح معناه إن النشرة مش بتدي جرعة طوارئ واحدة، ومش هنخترع واحدة."',
         'children:"كل جرعة فوق منقولة من نشرة الدوا نفسه أو من بروتوكول الإنعاش اللي في التطبيق، ومكتوب جنبها مصدرها. رقم 1 بيرجع لنشرة الدوا اللي في صفحته مع تاريخها. اللي مكتوب عليه إن مفيش رقم واضح معناه إن النشرة مش بتدي جرعة طوارئ واحدة، ومش هنخترع واحدة."',
         "strip note")

# --- 6. style
css_path = "assets/app.css"
css = io.open(css_path, encoding="utf-8").read()
marker = "/* emergency strip: protocol dose above the label sentence */"
if marker not in css:
    css += ("\n" + marker + "\n"
            ".crash-fixed{font-weight:700;display:block;line-height:1.45}\n"
            ".crash-src{grid-column:1 / -1;font-size:11px;line-height:1.4;color:var(--ink-3, #6b5b57);"
            "opacity:.85;text-align:right;margin-top:1px}\n")
    io.open(css_path, "w", encoding="utf-8").write(css)
    log.append("stylesheet")

build = hashlib.sha256((s + css).encode("utf-8")).hexdigest()[:12]
io.open("app.%s.js" % build, "w", encoding="utf-8").write(s)
io.open("/tmp/arrest_id", "w").write(build)
print("\n".join(log))
print("new build id:", build)
