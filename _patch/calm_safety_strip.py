#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""The safety strip opens collapsed.

It used to occupy the whole first screen with six quoted clauses before the doctor saw
a dose. Now it is one calm row - «الأمان في نظرة» and how many cells there are - and it
opens on tap. Nothing is removed: every cell, every section number and the source line
are still there, one tap away.
"""
import hashlib, io, os, re

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
idx = io.open("index.html", encoding="utf-8").read()
old = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
raw = io.open("app.%s.js" % old, encoding="utf-8").read()

a = 'var open=st[0],setOpen=st[1];'
assert raw.count(a) == 1, "state anchor"
raw = raw.replace(a, a + '\n  var vis=(0,K.useState)(false),shown=vis[0],setShown=vis[1];')

old_ret = '''return (0,c.jsxs)("section",{className:"sf",children:[
    (0,c.jsx)("p",{className:"sf-kicker",children:"قبل الجرعة"}),
    (0,c.jsx)("h3",{className:"sf-title",children:"الأمان في نظرة"}),
    (0,c.jsx)("p",{className:"sf-note",children:"خانات من نص النشرة نفسها. الرقم جنب كل خانة هو رقم القسم. الخانة اللي النشرة ما بتتكلمش عنها مش موجودة هنا، بدل ما نحطّ فيها رقم من عندنا."}),
    (0,c.jsx)("div",{className:"sf-rows",children:rows}),'''
assert raw.count(old_ret) == 1, "return anchor"
new_ret = '''return (0,c.jsxs)("section",{className:"sf"+(shown?" sf-shown":""),children:[
    (0,c.jsxs)("button",{type:"button",className:"sf-head",onClick:function(){setShown(!shown);},"aria-expanded":shown,children:[
      (0,c.jsxs)("span",{className:"sf-head-l",children:[
        (0,c.jsx)("span",{className:"sf-kicker",children:"قبل الجرعة"}),
        (0,c.jsx)("span",{className:"sf-title",children:"الأمان في نظرة"})]}),
      (0,c.jsx)("span",{className:"sf-count",children:rows.length}),
      (0,c.jsx)("span",{className:"sf-chev",children:shown?"−":"+"})]}),
    shown?(0,c.jsx)("p",{className:"sf-note",children:"خانات من نص النشرة نفسها. الرقم جنب كل خانة هو رقم القسم. الخانة اللي النشرة ما بتتكلمش عنها مش موجودة هنا، بدل ما نحطّ فيها رقم من عندنا."}):null,
    shown?(0,c.jsx)("div",{className:"sf-rows",children:rows}):null,'''
raw = raw.replace(old_ret, new_ret)

# the footer belongs to the opened state too
b = '''    (0,c.jsxs)("div",{className:"sf-foot",children:['''
assert raw.count(b) == 1
raw = raw.replace(b, '''    shown?(0,c.jsxs)("div",{className:"sf-foot",children:[''')
c = '''      (0,c.jsx)("p",{className:"sf-foot-l",children:"أرقام الخانات هي أقسام النشرة نفسها، وتقدر تفتح النشرة كاملة من كارت المصدر تحت."})
    ]})'''
assert raw.count(c) == 1
raw = raw.replace(c, '''      (0,c.jsx)("p",{className:"sf-foot-l",children:"أرقام الخانات هي أقسام النشرة نفسها، وتقدر تفتح النشرة كاملة من كارت المصدر تحت."})
    ]}):null''')

css = io.open("assets/app.css", encoding="utf-8").read()
block = """
/* the safety strip is one calm row until it is opened */
.sf{padding:0;border:1px solid var(--line);border-radius:12px;margin:10px 0 6px;overflow:hidden}
.sf-head{display:flex;align-items:center;gap:10px;width:100%;background:none;border:0;padding:12px 14px;font:inherit;color:inherit;text-align:start;cursor:pointer}
.sf-head-l{display:flex;flex-direction:column;gap:2px;flex:1 1 auto;min-width:0}
.sf-head .sf-kicker{font-size:11px;letter-spacing:.02em;color:var(--ink-3);margin:0}
.sf-head .sf-title{font-size:15px;font-weight:600;margin:0}
.sf-count{font-size:12px;color:var(--ink-3);border:1px solid var(--line);border-radius:999px;padding:1px 8px}
.sf-chev{font-size:16px;color:var(--ink-3);width:18px;text-align:center}
.sf-shown .sf-note{padding:0 14px 8px;margin:0}
.sf-shown .sf-rows{padding:0 14px}
.sf-shown .sf-foot{padding:8px 14px 12px}
"""
if ".sf-head{" not in css:
    css = css.rstrip() + "\n" + block
io.open("assets/app.css", "w", encoding="utf-8").write(css)

new_id = hashlib.sha256((raw + css).encode()).hexdigest()[:12]
io.open("app.%s.js" % new_id, "w", encoding="utf-8").write(raw)
io.open("/tmp/calm_id", "w").write(new_id)
print("new build id:", new_id)
