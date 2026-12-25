#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Say out loud what product each label is for, and stop a wrong product's dose.

An ICU doctor asking for hydrocortisone was shown Cortifoam rectal foam, dextrose was
ACD-A blood-bank anticoagulant, ethanol was hand wipes, naloxone was nasal spray and
povidone-iodine was eye drops. The page now names the product form, brand and route
above the dose, warns when that route is topical, ophthalmic, otic, rectal, nasal,
vaginal, sublingual or transdermal, and for the products that are not an ICU drug in
that form at all it hides the dosing instead of printing it.
"""
import hashlib, io, json, os, re, glob

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)

FORM_RULES = [
    ("OPHTHALM", "قطرة عين", "eye drops"),
    ("AURICULAR", "قطرة أذن", "ear drops"),
    ("OTIC", "قطرة أذن", "ear drops"),
    ("RECTAL", "لبوس/رغوة شرجية", "rectal foam or suppository"),
    ("NASAL", "بخاخ أنف", "nasal spray"),
    ("VAGINAL", "مهبلي", "vaginal"),
    ("SUBLINGUAL", "تحت اللسان", "sublingual"),
    ("TRANSDERM", "لاصقة جلدية", "skin patch"),
    ("TOPICAL", "دهان/موضعي", "cream or topical solution"),
    ("CUTANEOUS", "دهان/موضعي", "cream or topical solution"),
    ("INHAL", "استنشاق", "inhalation"),
    ("INTRATHECAL", "داخل السائل النخاعي", "intrathecal"),
    ("SUBMUCOSAL", "تحت الغشاء المخاطي", "submucosal"),
    ("EPIDURAL", "فوق الجافية/تخدير موضعي", "epidural or local block"),
    ("INFILTRATION", "تخدير موضعي", "local infiltration"),
    ("INTRAVEN", "وريدي", "intravenous"),
    ("INJECT", "حقن", "injection"),
    ("INFUSION", "تسريب وريدي", "intravenous infusion"),
    ("INTRAMUSC", "عضلي", "intramuscular"),
    ("SUBCUT", "تحت الجلد", "subcutaneous"),
    ("ORAL", "فموي", "oral"),
]
NON_SYSTEMIC = ("قطرة عين", "قطرة أذن", "لبوس/رغوة شرجية", "بخاخ أنف", "مهبلي",
                "تحت اللسان", "لاصقة جلدية", "دهان/موضعي")

# the label is a different product from the one an ICU doctor means: no dose on screen
# after the openFDA fetch these are the only ones still without a label that matches
# what an ICU doctor means; everything else now opens on the right product
HIDE = {"ethanol"}  # dextrose was closed by hand: plain D5W and D50W labels, checked in _patch/dextrose_by_hand.py

def classify(route):
    r = (route or "").upper()
    for key, ar, en in FORM_RULES:
        if key in r:
            return ar, en
    return "", ""

def main():
    table = {}
    for p in sorted(glob.glob("data/*.json")):
        if not os.path.basename(p)[0].isupper():
            continue
        d = json.load(open(p, encoding="utf-8"))
        for g, v in d.items():
            routes = v.get("g") or []
            if not routes:
                continue
            r0 = routes[0]
            of = (r0.get("l") or {}).get("openfda") or {}
            brand = (of.get("brand_name") or [""])[0]
            route = r0.get("r") or ""
            ar, en = classify(route)
            if not ar:
                continue
            rec = {"b": brand[:70], "f": ar, "e": en, "r": route[:60]}
            if ar in NON_SYSTEMIC:
                rec["w"] = 1
            if g in HIDE:
                rec["x"] = 1
                rec["w"] = 1
            table[g] = rec
    warn = sum(1 for v in table.values() if v.get("w"))
    hide = sum(1 for v in table.values() if v.get("x"))
    print("drugs with a form record: %d, warned: %d, dose hidden: %d" % (len(table), warn, hide))
    for g in sorted(HIDE):
        print("   hide:", g, table.get(g, {}).get("f"), "|", table.get(g, {}).get("b"))

    idx = io.open("index.html", encoding="utf-8").read()
    old = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
    raw = io.open("app.%s.js" % old, encoding="utf-8").read()

    data_js = "var DRUG_FORM=" + json.dumps(table, ensure_ascii=False, separators=(",", ":")) + ";"
    if "var DRUG_FORM=" in raw:
        # rebuilding: replace the table in place
        start = raw.index("var DRUG_FORM=")
        end = raw.index(";", raw.index("}", raw.index("{", start))) + 1
        raw = raw[:start] + data_js + raw[end:]
    else:
        anchor = "var SF_DATA="
        assert raw.count(anchor) == 1
        raw = raw.replace(anchor, data_js + "\n" + anchor)

    helpers = '''
function DF(g){return DRUG_FORM[g]||null;}
function HD(g){var d=DF(g);return !!(d&&d.x);}
function FormGuard(props){
  var d=DF(props.g);
  if(!d)return null;
  var en=false;
  try{en=!!(window.__I18N&&window.__I18N.get&&window.__I18N.get()==="en");}catch(e){}
  var form=en?d.e:d.f;
  var line=(en?"This label is for: ":"النشرة دي عن: ")+form+(d.b?(en?" · ":" · ")+d.b:"")+(d.r?(en?" · route ":" · الطريق ")+d.r:"");
  var body=null;
  if(d.x){
    body=en
      ? "This is not the product an ICU doctor means. Its dosing is hidden here rather than printed as if it were; open the label itself if you need to read it."
      : "ده مش المنتج اللي الدكتور في العناية يقصده. الجرعة مخفية هنا بدل ما تتطبع كأنها هي؛ افتح النشرة نفسها لو محتاج تقراها.";
  }else if(d.w){
    body=en
      ? "This label's route is not intravenous. The numbers below belong to this product, not to an IV dose."
      : "طريق الاستخدام في النشرة دي مش وريدي. الأرقام اللي تحت بتاعة المنتج ده، مش جرعة وريدية.";
  }
  var kids=[(0,c.jsx)("span",{className:"pg-line",children:line})];
  if(body)kids.push((0,c.jsx)("span",{className:"pg-body",children:body}));
  return (0,c.jsx)("div",{className:"pg"+(d.x?" pg-hide":d.w?" pg-warn":""),children:kids});
}
'''
    anchor2 = "function SafetyStrip(props){"
    assert raw.count(anchor2) == 1
    if "function FormGuard(props){" not in raw:
        raw = raw.replace(anchor2, helpers + anchor2)

    # the guard sits right above the label facts
    z = "Na?(0,c.jsx)(Zp,"
    if "(0,c.jsx)(FormGuard,{g:f.generic})," + z in raw:
        pass
    else:
        assert raw.count(z) == 1
        raw = raw.replace(z, '(0,c.jsx)(FormGuard,{g:f.generic}),' + z)

    # no dose, no patient answer, no safety strip built from a product that is not this drug
    state = {"raw": raw}

    def once(before, after, label):
        r = state["raw"]
        if after in r and before not in r:
            print("already patched:", label)
            return
        assert r.count(before) == 1, "anchor: " + label
        state["raw"] = r.replace(before, after)

    once("_!=null&&_.dosage?(0,c.jsxs)(ae,{icon:\"calc\",title:\"الجرعة كاملة\"",
         "_!=null&&_.dosage&&!HD(f.generic)?(0,c.jsxs)(ae,{icon:\"calc\",title:\"الجرعة كاملة\"", "dose card")
    once("p.length?(0,c.jsx)(wg,{patient:", "p.length&&!HD(f.generic)?(0,c.jsx)(wg,{patient:", "patient card")
    once("(0,c.jsx)(SafetyStrip,{g:f.generic,route:d})",
         "HD(f.generic)?null:(0,c.jsx)(SafetyStrip,{g:f.generic,route:d})", "safety strip")
    raw = state["raw"]

    css = io.open("assets/app.css", encoding="utf-8").read()
    block = """
/* what product this label is for, said before the dose */
.pg{display:flex;flex-direction:column;gap:6px;margin:10px 0 2px;padding:10px 12px;border-radius:12px;border:1px solid var(--line);text-align:start}
.pg-warn{border-color:#c9a227;background:rgba(201,162,39,.08)}
.pg-hide{border-color:#b3261e;background:rgba(179,38,30,.07)}
.pg-line{font-size:12.5px;font-weight:600;color:var(--ink)}
.pg-body{font-size:12.5px;line-height:1.6;color:var(--ink-2)}
"""
    if ".pg-line{" not in css:
        css = css.rstrip() + "\n" + block
    io.open("assets/app.css", "w", encoding="utf-8").write(css)

    new_id = hashlib.sha256((raw + css).encode()).hexdigest()[:12]
    io.open("app.%s.js" % new_id, "w", encoding="utf-8").write(raw)
    io.open("/tmp/guard_id", "w").write(new_id)
    print("new build id:", new_id)

if __name__ == "__main__":
    main()
