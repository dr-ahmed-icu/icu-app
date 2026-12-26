#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit fix: the antibiotic-duration rows printed the Arabic title under the English one in
English mode (the component wrote the mirror language on purpose). English mode now shows no
second line; Arabic mode keeps its English second line."""
import io, re, hashlib, glob, os
idx = io.open('index.html', encoding='utf-8').read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open('app.%s.js' % cur, encoding='utf-8').read()
old = 'var r = g.rows[j], alt = (lang === "en") ? r.inf.ar : r.inf.en;'
new = 'var r = g.rows[j], alt = (lang === "en") ? "" : r.inf.en;'
assert old in s, "duration mirror line not found"
s = s.replace(old, new, 1)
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
