/* Plainer drug page: one line at the top, a compact patient strip, one line per
   section, and the label identity card and sources collapsed away.
   Runs on every render because the app swaps drug pages in place. */
(function(){
  function txt(e){return e?e.textContent.replace(/\s+/g," ").trim():"";}
  function hideBoxedCard(){
    var heads=[].slice.call(document.querySelectorAll(".card-title"));
    for(var i=0;i<heads.length;i++){
      var t=heads[i].textContent.replace(/\s+/g," ").trim();
      if(t==="تحذير في إطار"||/^boxed warning$/i.test(t)){
        var card=heads[i].closest(".card");
        if(card) card.style.display="none";
      }
    }
  }
  /* A full stop only ends the sentence when it is really a full stop: not the dot
     inside "e.g." or "i.e.", not a dot inside brackets, not "Dr." or "approx.".
     Cutting on any dot left the boxed warning ending mid-abbreviation, "(e.". */
  function sentenceEnd(t,min,max){
    var depth=0,i,ch,next,prev;
    for(i=0;i<t.length&&i<max;i++){
      ch=t.charAt(i);
      if(ch==="(")depth++;
      else if(ch===")"){ if(depth>0) depth--; }
      else if(ch==="."&&depth===0){
        next=t.charAt(i+1);
        if(next!==""&&next!==" ")continue;
        /* the next sentence has to start like one: a capital, a digit or a bullet */
        var after=t.slice(i+1).replace(/^\s+/,"").charAt(0);
        if(after!==""&&!/[A-Z0-9\u2022\u00b7(\u0600-\u06ff]/.test(after))continue;
        prev=(t.slice(0,i).match(/([A-Za-z][A-Za-z.]*)$/)||[""])[0].toLowerCase();
        /* one letter before the dot is an initial or an abbreviation: "C. difficile", "e.g." */
        if(prev.length<2)continue;
        if(/^(e\.g|i\.e|etc|vs|approx|no|dr|mr|mrs|max|min|hr|hrs|sec|s|st|ca|cf|fig|ref)$/.test(prev))continue;
        if(i+1>=min)return t.slice(0,i+1);
      }
    }
    return null;
  }
  function head(s){
    /* drop bracketed cross-references first: cutting inside "[see Warnings and
       Precautions ( 5." leaves a half-finished reference on the page */
    var t=String(s||"").replace(/\[[^\]]*\]/g," ").replace(/\s+/g," ").replace(/\s+([.,;:])/g,"$1").trim();
    var pre=t.match(/^(WARNING[S]?:?\s*)/), lead=pre?pre[0]:"", body=pre?t.slice(pre[0].length):t;
    var cut=sentenceEnd(body,20,150);
    if(cut) return lead+cut;
    if(t.length<=150) return t;
    var c=t.slice(0,150);
    c=c.slice(0,c.lastIndexOf(" "));
    return c+"…";
  }
  var applied=null, warnCache={};
  function tidyRoutes(){
    var box=document.querySelector(".dr-routes");
    if(!box) return;
    var btns=[].slice.call(box.querySelectorAll("button"));
    if(!btns.length) return;
    var texts=btns.map(function(b){return b.textContent.replace(/\s+/g," ").trim();});
    var uniq={}; texts.forEach(function(t){uniq[t]=(uniq[t]||0)+1;});
    var keys=Object.keys(uniq);
    if(keys.length===1 && btns.length===1){
      /* a single route is not a choice: show it as a label */
      var lab=document.createElement("span");
      lab.className="dr-route-label";
      lab.textContent=texts[0];
      box.parentNode.replaceChild(lab,box);
      return;
    }
    if(keys.length===1 && btns.length>1){
      /* several label records share one route: number them instead of repeating the word */
      var n=0;
      btns.forEach(function(b){ n++; b.textContent=texts[0]+" · "+n; b.setAttribute("aria-label",texts[0]+" "+n); });
    }
  }
  function dedupe(el){
    if(!el||el.getAttribute("data-dd")) return;
    var parts=txt(el).split("·").map(function(x){return x.trim();}).filter(Boolean);
    var seen={}, out=[];
    function norm(x){return x.replace(/[\u064B-\u0652\u0640\u200B-\u200F\u061C]/g,"").replace(/[\u0623\u0625\u0622]/g,"\u0627").replace(/\u0649/g,"\u064A").replace(/\u0629/g,"\u0647").replace(/\s+/g," ").trim();}
    function skeleton(x){return norm(x).replace(/[\u0627\u064A\u0648\u0647]/g,"");}
    parts.forEach(function(p){
      var k=norm(p), sk=skeleton(p);
      if(seen[k]) return;
      /* a spelling that differs only by a weak letter (هيبارين / هبارين) is the same name:
         keep the fuller spelling, drop the shorter one */
      if(seen[sk]){ var j=seen[sk].i; if(norm(out[j]).length<norm(p).length) out[j]=p; return; }
      seen[k]={i:out.length}; seen[sk]={i:out.length}; out.push(p);
    });
    el.textContent=out.join(" · ");
    el.setAttribute("data-dd","1");
  }
  function asText(v){ if(v==null) return ""; if(Object.prototype.toString.call(v)==="[object Array]") return v.join(" "); return String(v); }
  function firstWarning(l){
    var keys=["warnings_and_cautions","warnings","precautions"];
    for(var i=0;i<keys.length;i++){
      var w=asText(l[keys[i]]).replace(/\s+/g," ").trim();
      if(!w) continue;
      w=w.replace(/^\d*\s*(WARNINGS?( AND PRECAUTIONS)?|PRECAUTIONS)\s*/i,"");
      w=w.replace(/^[\u2022\-\s]+/,"");
      var probe=w.replace(/e\.g\./gi,"eg").replace(/i\.e\./gi,"ie");
      var m=probe.match(/^(.{15,150}?)(?:\s*\(\s*5(\.\d+)?\s*\)|\.(?=\s+[A-Z]))/);
      var t=(m?m[1]:w.slice(0,150)).replace(/\s+$/,"");
      if(t){ if(!/[.!?…]$/.test(t)) t=t+"…"; return t; }
    }
    return null;
  }
  function boxedFor(key){
    if(warnCache[key]!==undefined) return Promise.resolve(warnCache[key]);
    return fetch("data/index.json").then(function(r){return r.json();}).then(function(ix){
      var L=(ix.letters||{})[key];
      if(!L) return null;
      return fetch("data/"+L+".json").then(function(r){return r.json();}).then(function(d){
        var rec=d[key];
        if(!rec){var ks=Object.keys(d);for(var i=0;i<ks.length;i++){if(ks[i].toLowerCase()===key){rec=d[ks[i]];break;}}}
        var gs=(rec&&rec.g)||[];
        for(var i=0;i<gs.length;i++){var bw=gs[i]&&gs[i].l&&asText(gs[i].l.boxed_warning).trim();if(bw) return {kind:"boxed",text:bw};}
        for(var j=0;j<gs.length;j++){var fw=firstWarning(gs[j]&&gs[j].l||{});if(fw) return {kind:"first",text:fw};}
        return null;
      });
    }).then(function(bw){warnCache[key]=bw||null;return warnCache[key];}).catch(function(){return null;});
  }
  function apply(){
    var anchorEl=document.querySelector(".dr-routes")||document.querySelector(".dr-arabic");
    var nameEl=document.querySelector(".dr-titlerow");
    var name=txt(nameEl);
    if(!name||!anchorEl) return;
    var sf=document.querySelector(".sf");
    dedupe(document.querySelector(".dr-arabic"));
    if(window.__pvBoxed) hideBoxedCard();
    var a=document.querySelector(".answer"); if(a) a.classList.add("pv-strip");
    var gh=document.querySelector(".dr-grouph");
    if(gh){ gh.textContent=((document.documentElement.lang||"ar").slice(0,2)==="ar")?"أقسام النشرة":"Label sections"; if(!gh.getAttribute("data-pv")) gh.setAttribute("data-pv","1"); }
    var tag=name+"|"+txt(document.querySelector(".dr-routes .dr-route-on"));
    if(applied===tag && document.querySelector(".pv-oneline")) return;
    applied=tag;
    var old=document.querySelector(".pv-oneline"); if(old) old.parentNode.removeChild(old);
    var route=txt(document.querySelector(".dr-routes .dr-route-on"));
    tidyRoutes();
    var box=document.createElement("div");
    box.className="pv-oneline";
    box.innerHTML="<b>"+name+"</b>"+(route?" · "+route:"")+'<span class="pv-w">…</span>';
    box.style.display="none";
    anchorEl.parentNode.insertBefore(box,anchorEl.nextSibling);
    if(sf) sf.style.display="none";
    var ar=function(){return (document.documentElement.lang||"ar").slice(0,2)==="ar";};
    boxedFor(name.toLowerCase().trim()).then(function(res){
      var w=box.querySelector(".pv-w");
      if(!w||!box.parentNode) return;
      var L=ar();
      if(res&&res.kind==="boxed"){ window.__pvBoxed=1; hideBoxedCard(); var _n=0; var _iv=setInterval(function(){hideBoxedCard(); if(++_n>25) clearInterval(_iv);},160);
        w.innerHTML='<i class="pv-k">'+(L?"أقوى تحذير — تحذير في إطار من النشرة":"Strongest warning - the label's boxed warning")+'</i>'+
          '<details class="pv-bw"><summary dir="ltr" style="font-weight:600;text-align:left">'+head(res.text).replace(/</g,"&lt;")+'</summary>'+
          '<span dir="ltr" style="display:block;text-align:left;font-weight:500">'+String(res.text||"").replace(/</g,"&lt;")+'</span></details>';
      }else if(res&&res.kind==="first"){
        w.innerHTML='<i class="pv-k">'+(L?"أول تحذير في النشرة":"First warning in the label")+'</i>'+
          '<details class="pv-bw"><summary dir="ltr" style="font-weight:600;text-align:left">'+head(res.text).replace(/</g,"&lt;")+'</summary>'+
          '<span dir="ltr" style="display:block;text-align:left;font-weight:500">'+String(res.text||"").replace(/</g,"&lt;")+'</span></details>';
      }else{
        w.innerHTML='<i class="pv-k">'+(L?"النشرة المحفوظة مش فيها تحذير في إطار للدوا ده":"The stored label has no boxed warning")+'</i>';
      }
    });
  }
  var t=null;
  function schedule(){ clearTimeout(t); t=setTimeout(apply,120); }
  var n=0, iv=setInterval(function(){ n++; apply(); if(document.querySelector(".pv-oneline")&&n>6) clearInterval(iv); },250);
  new MutationObserver(schedule).observe(document.getElementById("root")||document.body,{childList:true,subtree:true});
})();
