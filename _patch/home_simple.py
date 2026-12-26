#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Home screen, simplified: a plain list instead of five cards, emergency doses behind one row,
and the install banner that shows once and then stays out of the way."""
import io, re, sys
idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
p = "app.%s.js" % cur
s = io.open(p, encoding="utf-8").read()

# 1) emergency doses leave the home screen and get their own screen
old = "(0,c.jsx)(e5,{onPick:u=>Ya(u)}),"
if s.count(old) != 1: sys.exit("e5 anchor %d" % s.count(old))
new = ('(0,c.jsxs)("button",{type:"button",className:"bigtile",onClick:()=>ei("edoses"),children:['
       '(0,c.jsx)("span",{className:"ic",children:(0,c.jsx)(da,{name:"warn",size:20})}),'
       '(0,c.jsxs)("span",{className:"txt",children:[(0,c.jsx)("span",{className:"t",children:"جرعات الطوارئ"}),'
       '(0,c.jsx)("span",{className:"s",children:"الجرعات السريعة في سطر واحد لكل دوا"})]})]}),')
s = s.replace(old, new)

route_anchor = 'F==="echo"||F==="us"?'
if s.count(route_anchor) != 1: sys.exit("route anchor %d" % s.count(route_anchor))
s = s.replace(route_anchor,
  'F==="edoses"?(0,c.jsxs)("div",{className:"eu-wrap",children:['
  '(0,c.jsx)("button",{type:"button",className:"eu-back",onClick:()=>ei("main"),children:"رجوع"}),'
  '(0,c.jsx)(e5,{onPick:u=>Ya(u)})]}):' + route_anchor, 1)

# 2) the install banner shows once, then keeps out of the way
hook = 'return(0,ye.useEffect)(()=>{let o=l=>{l.preventDefault(),e(l)};return window.addEventListener("beforeinstallprompt",o),()=>window.removeEventListener("beforeinstallprompt",o)},[]),'
if s.count(hook) != 1: sys.exit("hook anchor %d" % s.count(hook))
s = s.replace(hook,
  'return(0,ye.useEffect)(()=>{if(!(a&&!i))return;var id=setTimeout(function(){try{localStorage.setItem("drug-ref-install-dismissed","1")}catch(e){};t(!0)},8000);return function(){clearTimeout(id)}},[a,i]),'
  + hook, 1)

io.open(p, "w", encoding="utf-8").write(s)
print("home simplified in", p)
