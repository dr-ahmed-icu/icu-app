#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Port the echo and ultrasound sections into the app's own screens.

Content comes from data/echo-us.json, built from the package's content.json plus the captions
and credits read out of the rendered pages, so no clinical text, number or caption is retyped
here. Each topic renders the same blocks in the same order as the approved pages: figures with
their caption and credit, level one, level two, the number rows, the commonest error, the source.
"""
import hashlib, io, os, re, sys, json, glob

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open("app.%s.js" % cur, encoding="utf-8").read()
css = io.open("assets/app.css", encoding="utf-8").read()
if "function EchoSec(" in s:
    sys.exit("echo section already wired")

COMP = r'''
var EUD=null,EUW=false;
function euLoad(cb){if(EUD)return cb(EUD);fetch("data/echo-us.json").then(function(r){return r.json();}).then(function(d){EUD=d;cb(d);}).catch(function(){cb(null);});}
function euGo(r){var h=Do(r);history.pushState({r:r,y:0,d:0},"",h);window.dispatchEvent(new PopStateEvent("popstate",{state:{r:r,y:0,d:0}}));}
function EchoSec(props){
  var sec=props.sec||"echo";var st=(0,K.useState)(0);var tick=st[0],setTick=st[1];
  (0,K.useEffect)(function(){if(!EUD){euLoad(function(){setTick(tick+1);});}},[]);
  var ar=(document.documentElement.lang||"ar").slice(0,2)==="ar";
  var L=function(o){return o?(ar?(o.ar||o.en):(o.en||o.ar)):"";};
  if(!EUD)return (0,c.jsx)("p",{className:"dr-hint",children:ar?"بيتحمّل…":"Loading…"});
  var S=null;for(var i=0;i<EUD.sections.length;i++){if(EUD.sections[i].id===sec)S=EUD.sections[i];}
  if(!S)return (0,c.jsx)("p",{className:"dr-hint",children:ar?"القسم مش موجود.":"Section not found."});
  var t=props.route&&props.route.t;
  if(!t){
    return (0,c.jsxs)("div",{className:"eu-wrap"},[
      (0,c.jsx)("h2",{className:"eu-h1",children:L(S)}),
      (0,c.jsx)("p",{className:"dr-hint",children:ar?"كل موضوع بنفس الترتيب: إزاي تمسك البروب، مكانه على الجسم، واللي بتشوفه على الشاشة.":"Every topic in the same order: how to hold the probe, where it goes on the body, and what you see on the screen."}),
      (0,c.jsx)("div",{className:"eu-list",children:S.topics.map(function(tp,k){
        return (0,c.jsxs)("button",{type:"button",className:"eu-item",onClick:function(){euGo({s:sec,t:tp.id});},children:[
          (0,c.jsx)("span",{className:"eu-n",children:(k+1)+" / "+S.topics.length}),
          (0,c.jsxs)("span",{className:"eu-tx"},[
            (0,c.jsx)("span",{className:"eu-t",children:L(tp)}),
            (0,c.jsx)("span",{className:"eu-e",dir:"ltr",children:ar?tp.en:tp.ar})])]});})})
    ]);
  }
  var T=null,n=0;for(n=0;n<S.topics.length;n++){if(S.topics[n].id===t)T=S.topics[n];}
  if(!T)return (0,c.jsx)("p",{className:"dr-hint",children:ar?"الموضوع مش موجود.":"Topic not found."});
  var idxT=0;for(n=0;n<S.topics.length;n++){if(S.topics[n].id===t)idxT=n;}
  var ch=[];
  ch.push((0,c.jsxs)("div",{className:"eu-head",key:"h"},[
    (0,c.jsx)("button",{type:"button",className:"eu-back",onClick:function(){euGo({s:sec});},children:ar?"رجوع":"Back"}),
    (0,c.jsxs)("div",{className:"eu-tt"},[
      (0,c.jsx)("span",{className:"eu-n",children:(idxT+1)+" / "+S.topics.length}),
      (0,c.jsx)("h2",{className:"eu-h1",children:L(T)}),
      (0,c.jsx)("p",{className:"eu-en",dir:"ltr",children:ar?T.en:T.ar})])]));
  if(T.figures&&T.figures.length){
    ch.push((0,c.jsx)("div",{className:"eu-figs",key:"f",children:T.figures.map(function(f,k){
      return (0,c.jsxs)("figure",{className:"eu-fig"},[
        (0,c.jsx)("img",{src:f.file,alt:ar?f.ar:f.en,loading:"lazy"}),
        (0,c.jsx)("figcaption",{children:(ar?f.ar:f.en)}),
        (0,c.jsx)("div",{className:"eu-cr",dir:"ltr",children:f.credit})],k);})}));
  }
  var lv=[["1",T.level1],["2",T.level2]];
  for(n=0;n<lv.length;n++){
    var arr=lv[n][1]?(ar?lv[n][1].ar:lv[n][1].en):null;
    if(!arr||!arr.length)continue;
    ch.push((0,c.jsxs)("section",{className:"eu-lv",key:"l"+n},[
      (0,c.jsx)("h3",{className:"eu-lvh",children:lv[n][0]==="1"?(ar?"المستوى الأول · للمبتدئ — اقرأ ده لوحده يكفي":"Level 1 · beginner — this alone is enough"):(ar?"المستوى الثاني · للخبير — القياسات والحيل":"Level 2 · experienced — measurements and tricks")}),
      (0,c.jsx)("ul",{className:"eu-ul",children:arr.map(function(x,j){return (0,c.jsx)("li",{children:(0,c.jsx)("bdi",{dir:"rtl",children:x})},j);})})]));
  }
  if(T.numbers&&T.numbers.length){
    ch.push((0,c.jsxs)("section",{className:"eu-lv",key:"n"},[
      (0,c.jsx)("h3",{className:"eu-lvh",children:ar?"الأرقام اللي بتغيّر القرار":"The numbers that change a decision"}),
      (0,c.jsx)("div",{className:"eu-nums",children:T.numbers.map(function(x,j){
        return (0,c.jsxs)("div",{className:"eu-num"},[
          (0,c.jsx)("span",{className:"eu-nk",children:(0,c.jsx)("bdi",{dir:"rtl",children:ar?x.ar:x.en})}),
          (0,c.jsx)("span",{className:"eu-nv",dir:"ltr",children:(0,c.jsx)("bdi",{dir:"ltr",children:x.value})})],j);})})]));
  }
  if(T.error&&(T.error.ar||T.error.en)){
    ch.push((0,c.jsxs)("section",{className:"eu-err",key:"e"},[
      (0,c.jsx)("h3",{children:ar?"أشهر غلطة":"The commonest error"}),
      (0,c.jsx)("p",{children:(0,c.jsx)("bdi",{dir:"rtl",children:ar?T.error.ar:T.error.en})})]));
  }
  var src=T.source&&EUD.sources?EUD.sources[T.source]:null;
  if(src){
    ch.push((0,c.jsxs)("p",{className:"eu-src",key:"s"},[
      (0,c.jsx)("span",{children:ar?"المصدر: ":"Source: "}),
      (0,c.jsx)("a",{href:src.url,target:"_blank",rel:"noopener",dir:"ltr",children:ar?src.ar:src.en})]));
  }
  return (0,c.jsx)("div",{className:"eu-wrap",children:ch});
}
'''
marker="function CartSec("
i=s.find(marker)
if i<0: sys.exit("CartSec anchor missing")
s=s[:i]+COMP+s[i:]

# route into the screen chain
old='F==="cart"?(0,c.jsx)(CartSec,{onPick:Ya})'
assert s.count(old)==1
s=s.replace(old,'F==="echo"||F==="us"?(0,c.jsx)(EchoSec,{sec:F,route:e}):'+old)

build=hashlib.sha256((s+css).encode("utf-8")).hexdigest()[:12]
io.open("app.%s.js"%build,"w",encoding="utf-8").write(s)
io.open("/tmp/eu_id","w").write(build)
print("build",build)
