#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render the IV preparation data: every field, with a null shown as غير مذكور."""
import io, re, sys
idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
p = "app.%s.js" % cur
s = io.open(p, encoding="utf-8").read()
i = s.find("var IVD=null,IVW=false;"); j = s.find("function CartSec(", i)
if i < 0 or j < 0: sys.exit("anchors missing")

COMP = r'''var IVD=null,IVW=false;
function ivLoad(cb){if(IVD)return cb(IVD);fetch("data/iv.json?v="+sg).then(function(r){return r.json();}).then(function(d){IVD=d;cb(d);}).catch(function(){cb(null);});}
function ivUseData(){
  var st=(0,K.useState)(0);var setTick=st[1];
  (0,K.useEffect)(function(){if(!IVD){ivLoad(function(){setTick(function(v){return v+1;});});}},[]);
  return IVD;
}
function ivTotals(d){
  var drugs=0,preps=0;
  for(var k in d.drugs){drugs++;for(var i=0;i<d.drugs[k].routes.length;i++){preps+=(d.drugs[k].routes[i].preps||[]).length;}}
  return {drugs:drugs,preps:preps};
}
function IvCard(props){
  var d=ivUseData();
  var ar=(document.documentElement.lang||"ar").slice(0,2)==="ar";
  var T=function(a,b){return ar?a:b;};
  if(!d||!props.g)return null;
  var rec=d.drugs[props.g];
  if(!rec)return null;
  var DIG="٠١٢٣٤٥٦٧٨٩";
  var num=function(v){var t=String(v);return ar?t.replace(/[0-9]/g,function(x){return DIG[+x];}):t;};
  var NS=T("غير مذكور","Not stated");
  var val=function(v){
    if(v===null||v===undefined||v==="")return (0,c.jsx)("span",{className:"ivp-ns",children:NS});
    return (0,c.jsx)("bdi",{dir:"ltr",children:String(v)});
  };
  var row=function(key,label,v){
    return (0,c.jsxs)("div",{className:"ivp-row",children:[
      (0,c.jsx)("dt",{children:label}),
      (0,c.jsx)("dd",{children:val(v)})]},key);
  };
  var LIM=[["light","الضوء","Light"],["filter","فلتر","Filter"],["line","الخط","Line"],["other","غير ذلك","Other"]];
  var preps=[];var rt=[];
  for(var i=0;i<rec.routes.length;i++){
    var R=rec.routes[i];
    for(var j=0;j<(R.preps||[]).length;j++){preps.push({route:R.route,pr:R.preps[j]});rt.push(R.route);}
  }
  var multi=false;for(i=1;i<rt.length;i++){if(rt[i]!==rt[0])multi=true;}
  var body=preps.map(function(x,k){
    var pr=x.pr,lim=pr.limits||{};
    var rows=[];
    if(!rec.nodilute)rows.push(row("d",T("المخفف","Diluent"),pr.diluent));
    rows.push(row("v",T("الحجم النهائي","Final volume"),pr.final_volume),
              row("c",T("التركيز بعد التخفيف","Final concentration"),pr.final_concentration),
              row("m",T("أقصى تركيز","Max concentration"),pr.max_concentration),
              row("t",T("مدة الحقن","Infusion time"),pr.infusion_time));
    for(var z=0;z<LIM.length;z++){
      if(lim[LIM[z][0]])rows.push(row("l"+z,T(LIM[z][1],LIM[z][2]),lim[LIM[z][0]]));
    }
    var src=pr.source||{};
    var srcTxt=[src.agency,src.name,src.label_effective].filter(Boolean).join(" · ");
    var srcEl=src.url?(0,c.jsx)("a",{className:"ivp-src",href:src.url,target:"_blank",rel:"noopener",dir:"ltr",children:srcTxt}):(0,c.jsx)("div",{className:"ivp-src",dir:"ltr",children:srcTxt});
    return (0,c.jsxs)("article",{className:"ivp",children:[
      (0,c.jsxs)("div",{className:"ivp-h",children:[
        (0,c.jsx)("span",{className:"ivp-n",children:num(k+1)}),
        (0,c.jsx)("span",{className:"ivp-v",dir:"ltr",children:pr.value||""})]}),
      multi?(0,c.jsx)("div",{className:"ivp-route",children:x.route}):null,
      rec.nodilute?(0,c.jsx)("div",{className:"ivp-chip",children:T("يتحضّر زي ما هو — ممنوع التخفيف","Given as supplied — do not dilute")}):null,
      (0,c.jsx)("dl",{className:"ivp-kv",children:rows}),
      (pr.infusion_time===null&&pr.infusion_time_note)?(0,c.jsx)("p",{className:"ivp-note",children:(0,c.jsx)("bdi",{dir:"ltr",children:pr.infusion_time_note})}):null,
      srcTxt?srcEl:null]},pr.id||k);
  });
  var warn=(rec.warnings||[]).map(function(w,k){
    return (0,c.jsx)("div",{className:"ivw",children:(0,c.jsx)("p",{children:T(w.ar,w.en)})},k);
  });
  var notes=(rec.notes||[]).map(function(n,k){
    return (0,c.jsx)("li",{children:(0,c.jsx)("bdi",{dir:"ltr",children:n})},k);
  });
  var FL={max_concentration:["أقصى تركيز","Max concentration"],infusion_time:["مدة الحقن","Infusion time"],
          final_volume:["الحجم النهائي","Final volume"],final_concentration:["التركيز بعد التخفيف","Final concentration"],
          diluent:["المخفف","Diluent"],"limits.filter":["فلتر","Filter"],"limits.light":["الضوء","Light"],
          "limits.line":["الخط","Line"],"limits.other":["غير ذلك","Other"],value:["التركيز","Concentration"]};
  var gaps=(rec.gaps||[]).map(function(g,k){
    var nm=FL[g.field]?T(FL[g.field][0],FL[g.field][1]):g.field;
    return (0,c.jsxs)("li",{children:[(0,c.jsx)("b",{children:nm})," — ",(0,c.jsx)("bdi",{dir:"ltr",children:String(g.reason||"")})]},k);
  });
  return (0,c.jsxs)("section",{className:"card ivcard",children:[
    (0,c.jsxs)("div",{className:"card-title",children:[
      (0,c.jsx)(da,{name:"fluids",size:16}),
      (0,c.jsx)("span",{children:T("التحضير الوريدي","IV preparation")})]}),
    (0,c.jsx)("p",{className:"dr-hint",children:T("كل تركيز متاح، التخفيف، والتركيز بعد التخفيف، ومدة الحقن أو حد المعدل — كل رقم جنبه مصدره. اللي النشرة مش ذاكراه مكتوب «غير مذكور»، مش فاضي ومش رقم من دوا تاني.","Every concentration, its dilution, the final concentration, and the infusion time or rate limit — each figure beside its source. Anything the label does not state reads «Not stated»: never blank, never a number borrowed from another drug.")}),
    warn.length?(0,c.jsx)("div",{className:"ivw-wrap",children:warn}):null,
    (0,c.jsx)("div",{className:"ivp-list",children:body}),
    notes.length?(0,c.jsxs)("div",{className:"ivn",children:[
      (0,c.jsx)("h4",{children:T("ملاحظات من النشرة","Notes from the label")}),
      (0,c.jsx)("ul",{children:notes})]}):null,
    gaps.length?(0,c.jsxs)("div",{className:"ivg",children:[
      (0,c.jsx)("h4",{children:T("نواقص النشرة","Stated gaps")}),
      (0,c.jsx)("ul",{children:gaps})]}):null]});
}
function IvList(){
  var d=ivUseData();
  var ar=(document.documentElement.lang||"ar").slice(0,2)==="ar";
  var T=function(a,b){return ar?a:b;};
  if(!d)return (0,c.jsx)("p",{className:"dr-hint",children:T("بيتحمّل…","Loading…")});
  var t=ivTotals(d),keys=[];for(var k in d.drugs)keys.push(k);keys.sort();
  var rows=keys.map(function(k){
    var rec=d.drugs[k],n=0;
    for(var i=0;i<rec.routes.length;i++)n+=(rec.routes[i].preps||[]).length;
    return (0,c.jsxs)("button",{type:"button",className:"eu-item",onClick:function(){euGo({s:"drug",g:k,gi:0});},children:[
      (0,c.jsx)("span",{className:"eu-n",children:String(n)}),
      (0,c.jsxs)("span",{className:"eu-tx",children:[
        (0,c.jsx)("span",{className:"eu-t",dir:"ltr",children:rec.en})]})]},k);
  });
  return (0,c.jsxs)("div",{className:"eu-wrap",children:[
    (0,c.jsx)("h2",{className:"eu-h1",children:T("التحضير الوريدي","IV preparation")}),
    (0,c.jsxs)("p",{className:"dr-hint",children:[String(t.drugs)+" "+T("دوا","drugs")+" · "+String(t.preps)+" "+T("تحضير","preparations")+" — "+T("الرقم اللي جنب الدوا = عدد التحضيرات.","the number beside each drug is how many preparations it has.")]}),
    (0,c.jsx)("div",{className:"eu-list",children:rows})]});
}
'''
s = s[:i] + COMP + s[j:]
io.open(p, "w", encoding="utf-8").write(s)
print("IV screen rewritten")
