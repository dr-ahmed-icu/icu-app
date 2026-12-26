#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""The dose, source and note lines wrap Latin runs in bidi isolates before they reach the
DOM, so the i18n net could not match them. Translate first, then isolate."""
import io, re, hashlib, glob, os
idx = io.open('index.html', encoding='utf-8').read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open('app.%s.js' % cur, encoding='utf-8').read()
TR = '(window.__I18N&&window.__I18N.tr?window.__I18N.tr(%s):%s)'
n = 0
for field in ('d.d', 'd.ds', 'd.note'):
    old = 'children:ISOL(%s)' % field
    new = 'children:ISOL(%s)' % (TR % (field, field))
    if old in s:
        s = s.replace(old, new)
        n += 1
        print('patched', field)
assert n >= 2, "cart fields not found"
h = hashlib.sha256()
for p in sorted(glob.glob('data/*.json'), key=os.path.basename):
    h.update(os.path.basename(p).encode('utf-8')); h.update(open(p, 'rb').read())
stamp = h.hexdigest()[:12]
mm = re.search(r'sg="([0-9a-f]{12})"', s); assert mm
if mm.group(1) != stamp:
    s = s.replace('sg="%s"' % mm.group(1), 'sg="%s"' % stamp, 1)
io.open('app.%s.js' % cur, 'w', encoding='utf-8').write(s)
print('patched bundle', cur)
