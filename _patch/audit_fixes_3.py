#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit fix: a catalogue generic that carries a salt or ester ('Bisoprolol fumarate') resolved
to a drug key the app does not have, so the page said 'No label text for this drug' although
the app carries 'bisoprolol'. The resolver now strips a trailing salt word when the stripped
name is a drug the app actually bundles, and only then."""
import io, re, hashlib, glob, os
idx = io.open('index.html', encoding='utf-8').read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open('app.%s.js' % cur, encoding='utf-8').read()

# the normaliser, placed right before the search resolver
anchor = 'function f0(a){'
assert anchor in s, "resolver not found"
helper = (
 'function xs(g){try{'
 'if(!g||He(g))return g;'
 'var SALT={fumarate:1,hydrochloride:1,hcl:1,sodium:1,potassium:1,calcium:1,magnesium:1,citrate:1,'
 'sulfate:1,sulphate:1,tartrate:1,maleate:1,mesylate:1,succinate:1,acetate:1,phosphate:1,chloride:1,'
 'bromide:1,dihydrate:1,monohydrate:1,bitartrate:1,pamoate:1,besylate:1,tosylate:1,xinafoate:1,'
 'nitrate:1,gluconate:1,lactate:1,carbonate:1,bicarbonate:1};'
 'var w=String(g).toLowerCase().split(/[\\s,]+/).filter(Boolean);'
 'if(w.length<2)return g;'
 'var k=w.filter(function(t){return !SALT[t];}).join(" ");'
 'if(k&&k!==String(g).toLowerCase()&&He(k))return k;'
 'return g;}catch(e){return g;}}'
)
s = s.replace(anchor, helper + anchor, 1)

old = 'for(let[b,p]of s)x.set(b,{generic:b,egypt:p,bundled:He(b),source:"offline",egyptTotal:sc(b).length||p.length});'
new = ('for(let[b,p]of s){b=xs(b);x.set(b,{generic:b,egypt:p,bundled:He(b),source:"offline",'
       'egyptTotal:sc(b).length||p.length});}')
assert old in s, "map builder not found"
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
