#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import io, re, json, hashlib, glob, os
idx = io.open('index.html', encoding='utf-8').read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open('app.%s.js' % cur, encoding='utf-8').read()
notes = [m.group(1) for m in re.finditer(r'className:"crash-note",children:"([^"]+)"', s)]
assert len(notes) == 2, notes
ar = notes[1]
en = ("Every dose above comes from the drug's own label or from the resuscitation protocol in the app, "
      "with its source written beside it. The number 1 goes back to the label on the drug's page with its date. "
      "Where a row says there is no clear number, the label gives no single emergency dose and we will not invent one.")
i = s.find('var D={'); assert i != -1
key = json.dumps(ar, ensure_ascii=False) + ':' + json.dumps(en, ensure_ascii=False)
if (json.dumps(ar, ensure_ascii=False) + ':') in s[i:s.find('};', i)]:
    print("already present")
else:
    s = s[:i + len('var D={')] + key + ',' + s[i + len('var D={'):]
    print("added note key")
h = hashlib.sha256()
for p in sorted(glob.glob('data/*.json'), key=os.path.basename):
    h.update(os.path.basename(p).encode('utf-8')); h.update(open(p, 'rb').read())
stamp = h.hexdigest()[:12]
mm = re.search(r'sg="([0-9a-f]{12})"', s); assert mm
if mm.group(1) != stamp:
    s = s.replace('sg="%s"' % mm.group(1), 'sg="%s"' % stamp, 1)
io.open('app.%s.js' % cur, 'w', encoding='utf-8').write(s)
print("patched", cur, "stamp", stamp)
