#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit fixes: full boxed warning on the card (open by default, no truncation, taken from
whichever route group's label carries it), and the interaction screen's counts read from the
data (drug count at runtime, missing-interaction count injected from coverage.json)."""
import io, re, json, hashlib, glob, os
idx = io.open('index.html', encoding='utf-8').read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open('app.%s.js' % cur, encoding='utf-8').read()

# ---- 1. boxed warning ----
old = (',_!=null&&_.boxed?(0,c.jsx)(ae,{icon:"warn",title:"تحذير في إطار",subtitle:"Boxed warning",'
       'children:(0,c.jsx)(le,{text:_.boxed,limit:700})}):null,')
new = (',(function(){var bw=(_&&_.boxed)||"",rte="";'
       'if(!bw&&typeof p!=="undefined"&&p){for(var qi=0;qi<p.length;qi++){var ql=(p[qi]||{}).chosen;'
       'if(ql&&ql.boxed_warning){bw=ql.boxed_warning;rte=(p[qi]||{}).r||(p[qi]||{}).route||(p[qi]||{}).rte||"";break;}}}'
       'if(!bw)return null;'
       'return (0,c.jsx)(ae,{icon:"warn",title:"تحذير في إطار",subtitle:"Boxed warning",defaultOpen:!0,'
       'children:[(0,c.jsx)(le,{text:bw}),rte?(0,c.jsx)("p",{className:"dr-hint",children:(en?'
       '"This boxed warning comes from the "+String(rte).toLowerCase()+" label for this drug.":'
       '"التحذير ده مأخوذ من نشرة "+og(rte)+" للدوا ده.")}):null]});})(),')
assert old in s, "boxed render not found"
s = s.replace(old, new, 1)

# ---- 3. interaction counts ----
old2 = ('"77 of the 473 drugs in the app carry no interaction section in their label. If one of your two is one of them, '
        'this screen says so instead of showing an empty result."')
new2 = ('PR3_NOINT+" of the "+names.length+" drugs in the app carry no interaction section in their label. '
        'If one of your two is one of them, this screen says so instead of showing an empty result."')
assert old2 in s, "en intro literal not found"
s = s.replace(old2, new2, 1)
old3 = ('"من 473 دوا في التطبيق، 77 نشرة مفيهاش قسم تداخلات أصلاً. لو واحد من الدوايين اللي اخترتهم منهم، '
        'الشاشة هتقولك كده بدل ما تسيب النتيجة فاضية."')
new3 = ('"من "+names.length+" دوا في التطبيق، "+PR3_NOINT+" نشرة مفيهاش قسم تداخلات أصلاً. '
        'لو واحد من الدوايين اللي اخترتهم منهم، الشاشة هتقولك كده بدل ما تسيب النتيجة فاضية."')
assert old3 in s, "ar intro literal not found"
s = s.replace(old3, new3, 1)

cov = json.load(open('coverage.json', encoding='utf-8'))
no_int = [x for x in cov['sections'] if x['key'] == 'drug_interactions'][0]['missing']
print("drugs in data", cov['drugs'], "| no interaction section", no_int)
if 'var PR3_NOINT=' in s:
    s = re.sub(r'var PR3_NOINT=\d+;', 'var PR3_NOINT=%d;' % no_int, s, count=1)
else:
    anchor = 'function pr3Entry('
    i = s.find(anchor)
    assert i != -1, "pr3 module anchor not found"
    s = s[:i] + ('var PR3_NOINT=%d;/*injected from coverage.json at build*/\n' % no_int) + s[i:]
print("PR3_NOINT set to", no_int)

assert 'return__' not in s
h = hashlib.sha256()
for p in sorted(glob.glob('data/*.json'), key=os.path.basename):
    h.update(os.path.basename(p).encode('utf-8')); h.update(open(p, 'rb').read())
stamp = h.hexdigest()[:12]
mm = re.search(r'sg="([0-9a-f]{12})"', s); assert mm
if mm.group(1) != stamp:
    s = s.replace('sg="%s"' % mm.group(1), 'sg="%s"' % stamp, 1)
io.open('app.%s.js' % cur, 'w', encoding='utf-8').write(s)
open('/tmp/stamp_a1', 'w').write(stamp)
print("patched", cur, "stamp", stamp)
