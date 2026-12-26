#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Egyptian trade names from a public pharmacy catalogue, labelled as such."""
import io, re, sys
idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
p = "app.%s.js" % cur
s = io.open(p, encoding="utf-8").read()
if "function TradeCard(" in s: sys.exit("already wired")

COMP = r'''var TRD=null;
function trdLoad(cb){if(TRD)return cb(TRD);fetch("data/trade-eg.json?v="+sg).then(function(r){return r.json();}).then(function(d){TRD=d;cb(d);}).catch(function(){cb(null);});}
function TradeCard(props){
  var st=(0,K.useState)(0);var setTick=st[1];
  (0,K.useEffect)(function(){if(!TRD){trdLoad(function(){setTick(function(v){return v+1;});});}},[]);
  var ar=(document.documentElement.lang||"ar").slice(0,2)==="ar";
  var T=function(a,b){return ar?a:b;};
  if(!TRD||!TRD.drugs||!props.g)return null;
  var rec=TRD.drugs[props.g];
  if(!rec)return null;
  var names=rec.names||[];
  if(!names.length){
    return (0,c.jsxs)("section",{className:"card trd-empty",children:[
      (0,c.jsxs)("div",{className:"card-title",children:[(0,c.jsx)(da,{name:"store",size:16}),
        (0,c.jsx)("span",{children:T("أسماء في السوق المصري","Egyptian trade names")})]}),
      (0,c.jsx)("p",{className:"dr-hint",children:T("مفيش منتج مصري بالاسم ده في الكتالوج اللي اتفحص. الكارت سايب مكانه فاضي بدل ما يتألف.","No Egyptian product for this drug on the catalogue checked. The card stays empty rather than invented.")})]});
  }
  var rows=names.map(function(n,k){
    var bits=[n.strength,n.form,n.maker].filter(Boolean).join(" · ");
    return (0,c.jsxs)("div",{className:"trd-row",children:[
      (0,c.jsx)("div",{className:"trd-n",children:(0,c.jsx)("bdi",{dir:"rtl",children:ar?(n.ar||n.en):(n.en||n.ar)})}),
      (0,c.jsx)("div",{className:"trd-m",dir:"ltr",children:(0,c.jsx)("bdi",{dir:"ltr",children:bits})}),
      n.url?(0,c.jsx)("a",{className:"trd-src",href:n.url,target:"_blank",rel:"noopener",children:T("صفحة المنتج في الكتالوج","Catalogue page")}):null]},k);
  });
  return (0,c.jsxs)("section",{className:"card trd-card",children:[
    (0,c.jsxs)("div",{className:"card-title",children:[(0,c.jsx)(da,{name:"store",size:16}),
      (0,c.jsx)("span",{children:T("أسماء في السوق المصري","Egyptian trade names")})]}),
    (0,c.jsx)("p",{className:"trd-tag",children:T("من كتالوج صيدلية أون لاين (pharonline.com) — دي أسعار عرض في كتالوج، مش تسجيل في هيئة الدواء. الاسم والتركيز والشكل والشركة بس، ومفيش أسعار.","From the Pharonline catalogue (pharonline.com) — a catalogue listing, not an EDA registration. Name, strength, form and maker only. No prices.")}),
    (0,c.jsx)("div",{className:"trd-list",children:rows}),
    (0,c.jsxs)("p",{className:"trd-foot",children:[T("الكتالوج اتقرأ في ","Catalogue read on "),"2026-12-26"]})]});
}
'''
s = s.replace("function CartSec(", COMP + "function CartSec(", 1)
anchor = "(0,c.jsx)(SrcFlag,{g:f.generic}),"
if s.count(anchor) != 1: sys.exit("anchor count %d" % s.count(anchor))
s = s.replace(anchor, "(0,c.jsx)(TradeCard,{g:f.generic})," + anchor, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("trade card wired")
