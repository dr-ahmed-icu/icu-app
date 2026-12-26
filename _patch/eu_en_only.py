#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Echo/Ultrasound in English mode: the second line under each title is the mirror-language
subtitle. In Arabic mode it stays the English subtitle (approved, untouched). In English
mode the title is already English, so the Arabic mirror line is dropped rather than printed
twice. Arabic mode output is byte-identical to before."""
import io, re, json, hashlib, glob, os
idx = io.open('index.html', encoding='utf-8').read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open('app.%s.js' % cur, encoding='utf-8').read()
a = '(0,c.jsx)("span",{className:"eu-e",dir:"ltr",children:ar?tp.en:tp.ar})'
b = '(0,c.jsx)("span",{className:"eu-e",dir:"ltr",children:ar?tp.en:""})'
assert a in s, "eu-e span not found"
s = s.replace(a, b, 1)
c1 = '(0,c.jsx)("p",{className:"eu-en",dir:"ltr",children:ar?T.en:T.ar})'
c2 = '(0,c.jsx)("p",{className:"eu-en",dir:"ltr",children:ar?T.en:""})'
assert c1 in s, "eu-en p not found"
s = s.replace(c1, c2, 1)
h = hashlib.sha256()
for p in sorted(glob.glob('data/*.json'), key=os.path.basename):
    h.update(os.path.basename(p).encode('utf-8')); h.update(open(p, 'rb').read())
stamp = h.hexdigest()[:12]
mm = re.search(r'sg="([0-9a-f]{12})"', s); assert mm
if mm.group(1) != stamp:
    s = s.replace('sg="%s"' % mm.group(1), 'sg="%s"' % stamp, 1)
io.open('app.%s.js' % cur, 'w', encoding='utf-8').write(s)
print("patched", cur)
