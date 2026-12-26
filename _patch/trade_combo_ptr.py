#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Trade card: combination products carry the catalogue's own ingredient line, the card says
it is a combination, and cards that are empty for a known reason carry a short pointer
instead of only a blank."""
import io, re, hashlib, glob, os
idx = io.open('index.html', encoding='utf-8').read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open('app.%s.js' % cur, encoding='utf-8').read()

# 1. pointer line in the empty state
a = '(0,c.jsx)("p",{className:"dr-hint",children:rec.empty_note?'
b = ('rec.pointer?(0,c.jsx)("p",{className:"trd-ptr",children:T(rec.pointer.ar,rec.pointer.en)}):null,'
     '(0,c.jsx)("p",{className:"dr-hint",children:rec.empty_note?')
assert a in s, "empty-state hint not found"
s = s.replace(a, b, 1)

# 2. combination line above the list
c = '(0,c.jsx)("div",{className:"trd-list",children:rows})'
d = ('rec.combo?(0,c.jsx)("p",{className:"trd-combo",children:T('
     '"منتج مركّب — كل صف تحت هو التركيبة نفسها، ومكتوب جنبه سطر المكونات زي ما الكتالوج بيسجّله.",'
     '"Combination product - every row below is the combination itself, with the catalogue\'s own ingredient line beside it."'
     ')}):null,' + c)
assert c in s, "trd-list not found"
s = s.replace(c, d, 1)

# 3. ingredient line on each combination row
e = '(0,c.jsx)("div",{className:"trd-m",dir:"ltr",children:(0,c.jsx)("bdi",{dir:"ltr",children:bits})}),'
f = ('n.ing?(0,c.jsx)("div",{className:"trd-ing",dir:"rtl",children:(0,c.jsx)("bdi",{dir:"rtl",children:n.ing})}):null,' + e)
assert e in s, "trd-m not found"
s = s.replace(e, f, 1)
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
open('/tmp/stamp_combo','w').write(stamp)
