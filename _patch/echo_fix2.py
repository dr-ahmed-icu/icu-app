#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Final EchoSec: props.children everywhere, caption numeral as its own badge,
credit shown in the page language and linked to the image's source page."""
import io, re, sys
idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
p = "app.%s.js" % cur
s = io.open(p, encoding="utf-8").read()
START = "var EUD=null,EUW=false;"
END = "function CartSec("
i = s.find(START); j = s.find(END, i)
if i < 0 or j < 0: sys.exit("anchors missing")

COMP = r'''var EUD=null,EUW=false;
function euLoad(cb){if(EUD)return cb(EUD);fetch("data/echo-us.json").then(function(r){return r.json();}).then(function(d){EUD=d;cb(d);}).catch(function(){cb(null);});}
function euGo(r){var h=Do(r);history.pushState({r:r,y:0,d:0},"",h);window.dispatchEvent(new PopStateEvent("popstate",{state:{r:r,y:0,d:0}}));}
function EchoSec(props){
  var sec=props.sec||"echo";
  var st=(0,K.useState)(0);var setTick=st[1];
  (0,K.useEffect)(function(){if(!EUD){euLoad(function(){setTick(function(v){return v+1;});});}},[]);
  var ar=(document.documentElement.lang||"ar").slice(0,2)==="ar";
  var L=function(o){return o?(ar?(o.ar||o.en):(o.en||o.ar)):"";};
  var DIG="٠١٢٣٤٥٦٧٨٩";
  var num=function(n){if(n===null||n===undefined)return "";var d=String(n);return ar?d.replace(/[0-9]/g,function(x){return DIG[+x];}):d;};
  if(!EUD)return (0,c.jsx)("p",{className:"dr-hint",children:ar?"بيتحمّل…":"Loading…"});
  var S=null;for(var i=0;i<EUD.sections.length;i++){if(EUD.sections[i].id===sec)S=EUD.sections[i];}
  if(!S)return (0,c.jsx)("p",{className:"dr-hint",children:ar?"القسم مش موجود.":"Section not found."});
  var t=props.route&&props.route.t;
  if(!t){
    var rows=S.topics.map(function(tp,k){
      return (0,c.jsxs)("button",{type:"button",className:"eu-item",onClick:function(){euGo({s:sec,t:tp.id});},children:[
        (0,c.jsx)("span",{className:"eu-n",children:num(k+1)+" / "+num(S.topics.length)}),
        (0,c.jsxs)("span",{className:"eu-tx",children:[
          (0,c.jsx)("span",{className:"eu-t",children:L(tp)}),
          (0,c.jsx)("span",{className:"eu-e",dir:"ltr",children:ar?tp.en:tp.ar})]})]},tp.id);
    });
    return (0,c.jsxs)("div",{className:"eu-wrap",children:[
      (0,c.jsx)("h2",{className:"eu-h1",children:L(S)}),
      (0,c.jsx)("p",{className:"dr-hint",children:ar?"كل موضوع بنفس الترتيب: إزاي تمسك البروب، مكانه على الجسم، واللي بتشوفه على الشاشة.":"Every topic in the same order: how to hold the probe, where it goes on the body, and what you see on the screen."}),
      (0,c.jsx)("div",{className:"eu-list",children:rows})]});
  }
  var T=null,idxT=0;
  for(var n=0;n<S.topics.length;n++){if(S.topics[n].id===t){T=S.topics[n];idxT=n;}}
  if(!T)return (0,c.jsx)("p",{className:"dr-hint",children:ar?"الموضوع مش موجود.":"Topic not found."});
  var ch=[];
  ch.push((0,c.jsxs)("div",{className:"eu-head",key:"h",children:[
    (0,c.jsx)("button",{type:"button",className:"eu-back",onClick:function(){euGo({s:sec});},children:ar?"رجوع":"Back"}),
    (0,c.jsx)("span",{className:"eu-n",children:num(idxT+1)+" / "+num(S.topics.length)}),
    (0,c.jsx)("h2",{className:"eu-h1",children:L(T)}),
    (0,c.jsx)("p",{className:"eu-en",dir:"ltr",children:ar?T.en:T.ar})]}));
  if(T.figures&&T.figures.length){
    var figs=T.figures.map(function(f,k){
      var cr=f.credit_en&&!ar?f.credit_en:f.credit;
      var crEl=f.page?(0,c.jsx)("a",{className:"eu-cr",href:f.page,target:"_blank",rel:"noopener",dir:"ltr",children:cr}):(0,c.jsx)("div",{className:"eu-cr",dir:"ltr",children:cr});
      return (0,c.jsxs)("figure",{className:"eu-fig",children:[
        (0,c.jsx)("img",{src:f.file,alt:(ar?f.ar:f.en)||"",loading:"lazy"}),
        (0,c.jsxs)("figcaption",{children:[
          (0,c.jsx)("span",{className:"eu-fn",children:num(f.n)}),
          (0,c.jsx)("span",{children:(ar?f.ar:f.en)})]}),
        crEl]},k);
    });
    ch.push((0,c.jsx)("div",{className:"eu-figs",key:"f",children:figs}));
  }
  var lv=[["1",T.level1],["2",T.level2]];
  for(n=0;n<lv.length;n++){
    var arr=lv[n][1]?(ar?lv[n][1].ar:lv[n][1].en):null;
    if(!arr||!arr.length)continue;
    var lis=arr.map(function(x,j){return (0,c.jsx)("li",{children:(0,c.jsx)("bdi",{dir:"rtl",children:x})},j);});
    ch.push((0,c.jsxs)("section",{className:"eu-lv",key:"l"+n,children:[
      (0,c.jsx)("h3",{className:"eu-lvh",children:lv[n][0]==="1"?(ar?"المستوى الأول · للمبتدئ — اقرأ ده لوحده يكفي":"Level 1 · beginner — this alone is enough"):(ar?"المستوى الثاني · للخبير — القياسات والحيل":"Level 2 · experienced — measurements and tricks")}),
      (0,c.jsx)("ul",{className:"eu-ul",children:lis})]}));
  }
  if(T.numbers&&T.numbers.length){
    var nrows=T.numbers.map(function(x,j){
      return (0,c.jsxs)("div",{className:"eu-num",children:[
        (0,c.jsx)("span",{className:"eu-nk",children:(0,c.jsx)("bdi",{dir:"rtl",children:ar?x.ar:x.en})}),
        (0,c.jsx)("span",{className:"eu-nv",dir:"ltr",children:(0,c.jsx)("bdi",{dir:"ltr",children:x.value})})]},j);
    });
    ch.push((0,c.jsxs)("section",{className:"eu-lv",key:"n",children:[
      (0,c.jsx)("h3",{className:"eu-lvh",children:ar?"الأرقام اللي بتغيّر القرار":"The numbers that change a decision"}),
      (0,c.jsx)("div",{className:"eu-nums",children:nrows})]}));
  }
  if(T.error&&(T.error.ar||T.error.en)){
    ch.push((0,c.jsx)("section",{className:"eu-err",key:"e",children:
      (0,c.jsx)("p",{children:(0,c.jsx)("bdi",{dir:"rtl",children:ar?T.error.ar:T.error.en})})}));
  }
  var src=T.source&&EUD.sources?EUD.sources[T.source]:null;
  if(src){
    ch.push((0,c.jsxs)("p",{className:"eu-src",key:"s",children:[
      (0,c.jsx)("span",{children:ar?"المصدر: ":"Source: "}),
      (0,c.jsx)("a",{href:src.url,target:"_blank",rel:"noopener",dir:"ltr",children:ar?src.ar:src.en})]}));
  }
  return (0,c.jsx)("div",{className:"eu-wrap",children:ch});
}
'''
s = s[:i] + COMP + s[j:]
io.open(p, "w", encoding="utf-8").write(s)
print("EchoSec final in", p)
