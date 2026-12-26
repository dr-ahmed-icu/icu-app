#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit fix: a drug with no label (ethanol) still showed the 'rest of the label' heading and a
'copy the dose' button, both of which lead nowhere. Both are now gated on having a label, so
the page ends at the plain statement that the label is unavailable."""
import io, re, hashlib, glob, os
idx = io.open('index.html', encoding='utf-8').read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open('app.%s.js' % cur, encoding='utf-8').read()
a = '(0,c.jsx)("p",{className:"dr-grouph",children:"باقي النشرة"}),'
b = '_!=null?(0,c.jsx)("p",{className:"dr-grouph",children:"باقي النشرة"}):null,'
assert a in s, "group heading not found"
s = s.replace(a, b, 1)
c1 = ('(0,c.jsxs)("button",{type:"button",className:"ab-primary",onClick:r3,children:['
      '(0,c.jsx)(da,{name:"copy",size:16})," انسخ الجرعة"]}),')
c2 = ('_!=null?(0,c.jsxs)("button",{type:"button",className:"ab-primary",onClick:r3,children:['
      '(0,c.jsx)(da,{name:"copy",size:16})," انسخ الجرعة"]}):null,')
assert c1 in s, "copy button not found"
s = s.replace(c1, c2, 1)
assert 'return__' not in s
h = hashlib.sha256()
for p in sorted(glob.glob('data/*.json'), key=os.path.basename):
    h.update(os.path.basename(p).encode('utf-8')); h.update(open(p, 'rb').read())
stamp = h.hexdigest()[:12]
mm = re.search(r'sg="([0-9a-f]{12})"', s); assert mm
if mm.group(1) != stamp:
    s = s.replace('sg="%s"' % mm.group(1), 'sg="%s"' % stamp, 1)
io.open('app.%s.js' % cur, 'w', encoding='utf-8').write(s)
print("patched", cur)
