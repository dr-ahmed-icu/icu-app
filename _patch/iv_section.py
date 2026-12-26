#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Wire the curated IV preparation data into the app.

The drug page already shows the label's own preparation sentences verbatim. This adds the
structured card above it: for every preparation the concentration, the diluent and final
volume, the final concentration, the infusion time and any rate limit, each with the label
it came from. A field the label does not state is shown as not stated, never filled in.
"""
import io, re, sys
idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
p = "app.%s.js" % cur
s = io.open(p, encoding="utf-8").read()
if "function IvCard(" in s: sys.exit("already wired")

COMP = r'''var IVD=null,IVW=false;
function ivLoad(cb){if(IVD)return cb(IVD);fetch("data/iv.json?v="+sg).then(function(r){return r.json();}).then(function(d){IVD=d;cb(d);}).catch(function(){cb(null);});}
function ivCount(d){var n=0;for(var k in d.drugs){n+=(d.drugs[k].preps||[]).length;}return n;}
function ivUseData(){
  var st=(0,K.useState)(0);var setTick=st[1];
  (0,K.useEffect)(function(){if(!IVD){ivLoad(function(){setTick(function(v){return v+1;});});}},[]);
  return IVD;
}
function IvCard(props){
  var d=ivUseData();
  var ar=(document.documentElement.lang||"ar").slice(0,2)==="ar";
  if(!d||!props.g)return null;
  var rec=d.drugs[props.g];
  if(!rec||!rec.preps||!rec.preps.length)return null;
  var DIG="٠١٢٣٤٥٦٧٨٩";
  var num=function(v){if(v===null||v===undefined||v==="")return "";var t=String(v);return ar?t.replace(/[0-9]/g,function(x){return DIG[+x];}):t;};
  var T=function(a,b){return ar?a:b;};
  var rows=rec.preps.map(function(pr,k){
    var kv=[];
    var dil=pr.dilution||[pr.diluent,pr.final_volume].filter(Boolean).join(" → ");
    if(dil)kv.push((0,c.jsxs)("div",{className:"ivp-row",children:[(0,c.jsx)("dt",{children:T("التخفيف","Dilution")}),(0,c.jsx)("dd",{children:(0,c.jsx)("bdi",{dir:"ltr",children:dil})})]},k+"d"));
    if(pr.final_concentration)kv.push((0,c.jsxs)("div",{className:"ivp-row",children:[(0,c.jsx)("dt",{children:T("التركيز بعد التخفيف","Final concentration")}),(0,c.jsx)("dd",{children:(0,c.jsx)("bdi",{dir:"ltr",children:pr.final_concentration})})]},k+"c"));
    if(pr.max_concentration)kv.push((0,c.jsxs)("div",{className:"ivp-row",children:[(0,c.jsx)("dt",{children:T("أقصى تركيز","Max concentration")}),(0,c.jsx)("dd",{children:(0,c.jsx)("bdi",{dir:"ltr",children:pr.max_concentration})})]},k+"m"));
    if(pr.infusion_time)kv.push((0,c.jsxs)("div",{className:"ivp-row",children:[(0,c.jsx)("dt",{children:T("مدة الحقن","Infusion time")}),(0,c.jsx)("dd",{children:(0,c.jsx)("bdi",{dir:"ltr",children:pr.infusion_time})})]},k+"t"));
    if(pr.limits)kv.push((0,c.jsxs)("div",{className:"ivp-row",children:[(0,c.jsx)("dt",{children:T("حد المعدل","Rate limit")}),(0,c.jsx)("dd",{children:(0,c.jsx)("bdi",{dir:"ltr",children:pr.limits})})]},k+"l"));
    if(!kv.length)kv.push((0,c.jsx)("p",{className:"dr-hint",children:T("النشرة مش ذاكرة تفاصيل التحضير للحالة دي.","The label does not state preparation detail for this one.")},k+"n"));
    var src=pr.source||rec.source||null;
    var srcTxt=src?[src.agency,src.name,src.label_effective].filter(Boolean).join(" · "):"";
    var srcEl=src&&src.url?(0,c.jsx)("a",{className:"ivp-src",href:src.url,target:"_blank",rel:"noopener",dir:"ltr",children:srcTxt}):(0,c.jsx)("div",{className:"ivp-src",dir:"ltr",children:srcTxt});
    return (0,c.jsxs)("article",{className:"ivp",children:[
      (0,c.jsxs)("div",{className:"ivp-h",children:[
        (0,c.jsx)("span",{className:"ivp-n",children:num(k+1)}),
        (0,c.jsx)("span",{className:"ivp-v",dir:"ltr",children:pr.value||""})]}),
      (0,c.jsx)("dl",{className:"ivp-kv",children:kv}),
      srcTxt?srcEl:null]},pr.id||k);
  });
  return (0,c.jsxs)("section",{className:"card ivcard",children:[
    (0,c.jsxs)("div",{className:"card-title",children:[
      (0,c.jsx)(da,{name:"fluids",size:16}),
      (0,c.jsx)("span",{children:T("التحضير الوريدي","IV preparation")})]}),
    (0,c.jsx)("p",{className:"dr-hint",children:T("كل تركيز متاح، التخفيف، والتركيز بعد التخفيف، ومدة الحقن أو حد المعدل — كل رقم جنبه مصدره. اللي النشرة مش ذاكراه مكتوب إنه مش مذكور.","Every available concentration, the dilution, the final concentration, and the infusion time or rate limit — each figure beside its source. Anything the label does not state is marked as not stated.")}),
    (0,c.jsx)("div",{className:"ivp-list",children:rows})]});
}
function IvList(){
  var d=ivUseData();
  var ar=(document.documentElement.lang||"ar").slice(0,2)==="ar";
  var T=function(a,b){return ar?a:b;};
  if(!d)return (0,c.jsx)("p",{className:"dr-hint",children:T("بيتحمّل…","Loading…")});
  var keys=[];for(var k in d.drugs)keys.push(k);
  keys.sort();
  var rows=keys.map(function(k){
    var rec=d.drugs[k];
    var n=(rec.preps||[]).length;
    return (0,c.jsxs)("button",{type:"button",className:"eu-item",onClick:function(){euGo({s:"drug",g:k,gi:0});},children:[
      (0,c.jsx)("span",{className:"eu-n",children:String(n)}),
      (0,c.jsxs)("span",{className:"eu-tx",children:[
        (0,c.jsx)("span",{className:"eu-t",children:ar?(rec.ar||k):(rec.en||k)}),
        (0,c.jsx)("span",{className:"eu-e",dir:"ltr",children:ar?(rec.en||k):(rec.ar||k)})]})]},k);
  });
  return (0,c.jsxs)("div",{className:"eu-wrap",children:[
    (0,c.jsx)("h2",{className:"eu-h1",children:T("التحضير الوريدي","IV preparation")}),
    (0,c.jsxs)("p",{className:"dr-hint",children:[T("الدوا اللي وراه رقم = عدد التحضيرات المسجلة له. ","Drugs with a number = how many preparations are recorded. "),String(keys.length)+" "+T("دوا","drugs")]}),
    (0,c.jsx)("div",{className:"eu-list",children:rows})]});
}
'''
s = s.replace("function CartSec(", COMP + "function CartSec(", 1)

# the card sits above the label's own preparation excerpt on the drug page
anchor = "E0.length||Kc.length?(0,c.jsxs)(ae,{icon:\"fluids\",title:\"التحضير والتخفيف\""
if s.count(anchor) != 1: sys.exit("drug page anchor count %d" % s.count(anchor))
s = s.replace(anchor, "(0,c.jsx)(IvCard,{g:f.generic})," + anchor, 1)

# route the list screen
old = 'F==="echo"||F==="us"?'
if s.count(old) != 1: sys.exit("route anchor count %d" % s.count(old))
s = s.replace(old, 'F==="ivprep"?(0,c.jsx)(IvList,{}):' + old, 1)

# drawer entry
m = re.search(r'U5=\[\{label:', s)
if not m: sys.exit("drawer anchor missing")
s = s[:m.start()] + 'U5=[{label:"الوريد",items:[{id:"ivprep",ar:"التحضير الوريدي",icon:"fluids"}]},{label:' + s[m.end():]

io.open(p, "w", encoding="utf-8").write(s)
print("IV section wired into", p)
