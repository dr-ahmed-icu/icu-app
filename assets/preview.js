/* Plainer drug page: one line at the top, a compact patient strip, one line per
   section, and the label identity card and sources collapsed away.
   Runs on every render because the app swaps drug pages in place. */
(function(){
  function txt(e){return e?e.textContent.replace(/\s+/g," ").trim():"";}
  function head(s){
    var t=String(s||"").replace(/\s+/g," ").trim();
    var m=t.match(/^(WARNING[S]?:?[^.]{0,150}\.)/);
    if(m) return m[1];
    m=t.match(/^[^.]{20,150}\./);
    if(m) return m[0];
    if(t.length<=150) return t;
    var cut=t.slice(0,150);
    cut=cut.slice(0,cut.lastIndexOf(" "));
    return cut+"…";
  }
  var applied=null, warnCache={};
  function dedupe(el){
    if(!el||el.getAttribute("data-dd")) return;
    var parts=txt(el).split("·").map(function(x){return x.trim();}).filter(Boolean);
    var seen={}, out=[];
    function norm(x){return x.replace(/[\u064B-\u0652\u0640]/g,"").replace(/[\u0623\u0625\u0622]/g,"\u0627").replace(/\u0649/g,"\u064A").replace(/\u0629/g,"\u0647").replace(/\s+/g," ").trim();}
    parts.forEach(function(p){var k=norm(p);if(!seen[k]){seen[k]=1;out.push(p);}});
    el.textContent=out.join(" · ");
    el.setAttribute("data-dd","1");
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
        for(var i=0;i<gs.length;i++){var bw=gs[i]&&gs[i].l&&gs[i].l.boxed_warning;if(bw) return bw;}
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
    var a=document.querySelector(".answer"); if(a) a.classList.add("pv-strip");
    var gh=document.querySelector(".dr-grouph");
    if(gh && !gh.getAttribute("data-pv")){ gh.textContent="أقسام النشرة"; gh.setAttribute("data-pv","1"); }
    var tag=name+"|"+txt(document.querySelector(".dr-routes .dr-route-on"));
    if(applied===tag && document.querySelector(".pv-oneline")) return;
    applied=tag;
    var old=document.querySelector(".pv-oneline"); if(old) old.parentNode.removeChild(old);
    var route=txt(document.querySelector(".dr-routes .dr-route-on"));
    var box=document.createElement("div");
    box.className="pv-oneline";
    box.innerHTML="<b>"+name+"</b>"+(route?" · "+route:"")+'<span class="pv-w">…</span>';
    anchorEl.parentNode.insertBefore(box,anchorEl.nextSibling);
    if(sf) sf.style.display="none";
    boxedFor(name.toLowerCase().trim()).then(function(bw){
      var w=box.querySelector(".pv-w");
      if(!w||!box.parentNode) return;
      if(bw){
        w.innerHTML='<i class="pv-k">أقوى تحذير — تحذير في إطار من النشرة</i>'+
          '<span dir="ltr" style="display:block;font-weight:600;text-align:left">'+head(bw).replace(/</g,"&lt;")+'</span>';
      }else{
        w.innerHTML='<i class="pv-k">النشرة المحفوظة مش فيها تحذير في إطار للدوا ده</i>';
      }
    });
  }
  var t=null;
  function schedule(){ clearTimeout(t); t=setTimeout(apply,120); }
  var n=0, iv=setInterval(function(){ n++; apply(); if(document.querySelector(".pv-oneline")&&n>6) clearInterval(iv); },250);
  new MutationObserver(schedule).observe(document.getElementById("root")||document.body,{childList:true,subtree:true});
})();
