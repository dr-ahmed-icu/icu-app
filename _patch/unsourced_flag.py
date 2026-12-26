#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Put a visible not-sourced-yet chip on the drugs whose label has no source document."""
import io, re, sys
idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
p = "app.%s.js" % cur
s = io.open(p, encoding="utf-8").read()
if "function SrcFlag(" in s: sys.exit("already wired")

COMP = r'''var UNS=null;
function unsLoad(cb){if(UNS)return cb(UNS);fetch("data/unsourced.json?v="+sg).then(function(r){return r.json();}).then(function(d){UNS=d;cb(d);}).catch(function(){cb(null);});}
function SrcFlag(props){
  var st=(0,K.useState)(0);var setTick=st[1];
  (0,K.useEffect)(function(){if(!UNS){unsLoad(function(){setTick(function(v){return v+1;});});}},[]);
  var ar=(document.documentElement.lang||"ar").slice(0,2)==="ar";
  if(!UNS||!UNS.drugs||!props.g)return null;
  var hit=false;for(var i=0;i<UNS.drugs.length;i++){if(UNS.drugs[i]===props.g)hit=true;}
  if(!hit)return null;
  return (0,c.jsxs)("div",{className:"srcflag",children:[
    (0,c.jsx)("span",{className:"srcflag-t",children:ar?"غير موثّق بعد":"Not sourced yet"}),
    (0,c.jsx)("p",{children:ar?"النشرة على الصفحة دي مش مربوطة بمستند مصدر، فمتعتمدش عليها كمرجع. هنحط النشرة الرسمية أو نفضّل إنها تتحذف.":"This drug's label is not linked to a source document, so do not rely on this page as a reference. Its official label is being added, or the entry is removed."})]});
}
'''
s = s.replace("function CartSec(", COMP + "function CartSec(", 1)
anchor = "(0,c.jsx)(IvCard,{g:f.generic}),"
if s.count(anchor) != 1: sys.exit("anchor count %d" % s.count(anchor))
s = s.replace(anchor, "(0,c.jsx)(SrcFlag,{g:f.generic})," + anchor, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("unsourced flag wired")
