#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""English-mode leftovers: authored strings that had no entry in the i18n table, so English
mode showed Arabic. Keys are taken verbatim from the bundle, never retyped."""
import io, re, json, hashlib, glob, os
idx = io.open('index.html', encoding='utf-8').read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open('app.%s.js' % cur, encoding='utf-8').read()

# the crash-note paragraph: take the literal straight out of the bundle
m = re.search(r'className:"crash-note",children:"([^"]+)"', s)
assert m, "crash-note literal not found"
note_ar = m.group(1)
note_en = ("Egyptian national list of crash-cart and emergency medicines - Egyptian Drug Authority (EDA), "
           "issue 1/2024. The drug, strength and indication come from the list; the dose and preparation come "
           "from the drug's own label.")
pairs = [
    ("من بروتوكول التطبيق ·", "From the app protocol ·"),
    ("IV · بطء القلب", "IV · bradycardia"),
    (note_ar, note_en),
    ("الجرعات السريعة في سطر واحد لكل دوا", "Quick doses, one line per drug"),
    ("الوريد", "Intravenous"),
    ("التحضير الوريدي", "IV preparation"),
    ("الإيكو والسونار", "Echo and ultrasound"),
    ("الإيكو", "Echo"),
    ("السونار", "Ultrasound"),
    ("كراش كار", "Crash cart"),
]
i = s.find('var D={')
assert i != -1
j = s.find('};', i)
table = s[i:j]
add = []
for ar, en in pairs:
    key = json.dumps(ar, ensure_ascii=False) + ':' + json.dumps(en, ensure_ascii=False)
    if (json.dumps(ar, ensure_ascii=False) + ':') in table:
        print("already present:", ar[:40])
        continue
    add.append(key)
if add:
    s = s[:i + len('var D={')] + ','.join(add) + ',' + s[i + len('var D={'):]
print("added", len(add), "keys")
# no glued tokens: make sure no 'return' got glued to a name
assert 'return__' not in s

# data stamp over data/, name then bytes, sorted by name
h = hashlib.sha256()
for p in sorted(glob.glob('data/*.json'), key=os.path.basename):
    h.update(os.path.basename(p).encode('utf-8')); h.update(open(p, 'rb').read())
stamp = h.hexdigest()[:12]
mm = re.search(r'sg="([0-9a-f]{12})"', s)
assert mm, "no sg stamp"
print("data stamp:", stamp, "bundle sg was:", mm.group(1))
if mm.group(1) != stamp:
    s = s.replace('sg="%s"' % mm.group(1), 'sg="%s"' % stamp, 1)
io.open('app.%s.js' % cur, 'w', encoding='utf-8').write(s)
print("patched bundle", cur)
