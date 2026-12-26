#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import io, re, json, hashlib, glob, os
idx = io.open('index.html', encoding='utf-8').read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open('app.%s.js' % cur, encoding='utf-8').read()
pairs = [("إضافة التطبيق", "App addition")]
i = s.find('var D={'); assert i != -1
j = s.find('};', i); table = s[i:j]
add = []
for ar, en in pairs:
    k = json.dumps(ar, ensure_ascii=False)
    if k + ':' in table: print("present", ar); continue
    add.append(k + ':' + json.dumps(en, ensure_ascii=False))
if add:
    s = s[:i + len('var D={')] + ','.join(add) + ',' + s[i + len('var D={'):]
print("added", len(add))
h = hashlib.sha256()
for p in sorted(glob.glob('data/*.json'), key=os.path.basename):
    h.update(os.path.basename(p).encode('utf-8')); h.update(open(p, 'rb').read())
stamp = h.hexdigest()[:12]
mm = re.search(r'sg="([0-9a-f]{12})"', s); assert mm
if mm.group(1) != stamp: s = s.replace('sg="%s"' % mm.group(1), 'sg="%s"' % stamp, 1)
io.open('app.%s.js' % cur, 'w', encoding='utf-8').write(s)
print("patched", cur)
