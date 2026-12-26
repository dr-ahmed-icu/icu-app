#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Crash-cart screen in English: row names use the app's own English generic (the row's
search key), and the authored dose/source/heading strings get English entries in the
i18n table. Nothing new is invented: the dose wording is a translation of the Arabic the
app already carries, with the same numbers and the same source line."""
import io, re, json, hashlib, glob, os
idx = io.open('index.html', encoding='utf-8').read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open('app.%s.js' % cur, encoding='utf-8').read()

# 1. row name: English generic when the row carries one
old = '(0,Me.jsx)("span",{className:"crash-name",children:d.n})'
new = ('(0,Me.jsx)("span",{className:"crash-name",children:(function(){'
       'var en=false;try{en=!!(window.__I18N&&window.__I18N.get&&window.__I18N.get()==="en");}catch(e){}'
       'if(en&&d.k){return d.k.charAt(0).toUpperCase()+d.k.slice(1);}return d.n;})()})')
assert old in s, "crash-name span not found"
s = s.replace(old, new, 1)

pairs = [
    ("ترولي الطوارئ — القائمة القومية المصرية", "Crash cart - the Egyptian national list"),
    ("أدوية الطوارئ — القائمة القومية المصرية", "Emergency drugs - the Egyptian national list"),
    ("إضافات التطبيق — مش في القائمة القومية", "App additions - not in the national list"),
    ("مفيش جرعة توقف قلب في بروتوكول ERC 2025 — الاستخدام في القائمة لدواعي تانية",
     "No cardiac-arrest dose in the ERC 2025 protocol - the list carries it for other indications"),
    ("1 mg IV كل 3-5 دقايق طول الإنعاش · غير قابل للصدمة: فورًا · قابل للصدمة: بعد الشوكة التالتة",
     "1 mg IV every 3-5 minutes throughout resuscitation · non-shockable: immediately · shockable: after the third shock"),
    ("300 mg بعد الشوكة التالتة، و150 mg بعد الخامسة",
     "300 mg after the third shock, and 150 mg after the fifth"),
    ("100 mg ثم 50 mg — بديل للأميودارون", "100 mg then 50 mg - alternative to amiodarone"),
    ("8 mmol IV على 10 دقايق في torsades، وتتكرر مرة لو لزم",
     "8 mmol IV over 10 minutes in torsades, repeated once if needed"),
    ("500 ميكروجرام IV، وتتكرر كل 3-5 دقايق لحد 3 mg — لبطء القلب مش للتوقف",
     "500 micrograms IV, repeated every 3-5 minutes up to 3 mg - for bradycardia, not for arrest"),
    ("من بروتوكول ERC 2025 ALS", "From the ERC 2025 ALS protocol"),
    ("مش في التطبيق", "Not in the app"),
]
i = s.find('var D={'); assert i != -1
j = s.find('};', i)
table = s[i:j]
add = []
for ar, en in pairs:
    k = json.dumps(ar, ensure_ascii=False)
    if k + ':' in table:
        print("present:", ar[:40]); continue
    add.append(k + ':' + json.dumps(en, ensure_ascii=False))
if add:
    s = s[:i + len('var D={')] + ','.join(add) + ',' + s[i + len('var D={'):]
print("added", len(add), "keys")
assert 'return__' not in s
h = hashlib.sha256()
for p in sorted(glob.glob('data/*.json'), key=os.path.basename):
    h.update(os.path.basename(p).encode('utf-8')); h.update(open(p, 'rb').read())
stamp = h.hexdigest()[:12]
mm = re.search(r'sg="([0-9a-f]{12})"', s); assert mm
if mm.group(1) != stamp:
    s = s.replace('sg="%s"' % mm.group(1), 'sg="%s"' % stamp, 1)
io.open('app.%s.js' % cur, 'w', encoding='utf-8').write(s)
print("patched", cur, "stamp", stamp)
