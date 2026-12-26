#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Attach the product an ICU doctor means, or leave the drug unsourced.

Each entry either names the exact label (set_id from the audit) or a search that must
return a label whose own openfda route and brand match the ICU use. When neither works
the wrong product is removed and the drug is left with no label at all, which the page
already says out loud, instead of standing a different product in its place.
"""
import json, glob, os, re, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
KEEP = ["indications_and_usage", "dosage_and_administration", "dosage_forms_and_strengths",
        "contraindications", "warnings", "warnings_and_cautions", "boxed_warning",
        "pregnancy", "nursing_mothers", "use_in_specific_populations", "pediatric_use",
        "geriatric_use", "drug_interactions", "overdosage", "description", "how_supplied",
        "storage_and_handling", "adverse_reactions", "clinical_pharmacology"]

def api(search, limit=10):
    url = "https://api.fda.gov/drug/label.json?search=" + urllib.parse.quote(search, safe=':+"') + "&limit=%d" % limit
    try:
        return json.load(urllib.request.urlopen(url, timeout=30)).get("results", [])
    except Exception:
        return []

def by_set_id(sid):
    r = api('set_id:"%s"' % sid, 1)
    return r[0] if r else None

def section(res):
    l = {}
    for k in KEEP:
        v = res.get(k)
        if not v:
            continue
        l[k] = " ".join(str(x) for x in v) if isinstance(v, list) else str(v)
    of = res.get("openfda") or {}
    l["openfda"] = {k: of.get(k) for k in ("generic_name", "brand_name", "manufacturer_name", "route", "product_type") if of.get(k)}
    l["set_id"] = res.get("set_id") or ""
    l["effective_time"] = res.get("effective_time") or ""
    l["tables"] = {}
    return l

def brand(res):
    return ((res.get("openfda") or {}).get("brand_name") or [""])[0]

def route_of(res):
    return ((res.get("openfda") or {}).get("route") or [""])[0]

# drug key in data/ -> (mode, value, expected route, note)
PLAN = [
    ("imipenem cilastatin relebactam", "set", "be32f468-738b-40df-a425-591e12f65159", "INTRAVENOUS", "RECARBRIO"),
    ("haloperidol", "set", "4289f7db-e25d-4578-8adf-f0222ae64aa6", "INTRAMUSCULAR", "haloperidol lactate injection"),
    ("lorazepam", "set", "5fc0e987-61c9-40c4-b0d5-fcea07c8733e", "INTRAVENOUS", "Ativan injection"),
    ("octreotide", "set", "4e2c9856-1836-49f0-9472-4dbeeb408f39", "INTRAVENOUS", "Sandostatin injection"),
    ("clarithromycin", "search", 'openfda.generic_name:"clarithromycin"+AND+openfda.route:"ORAL"', "ORAL", "Biaxin"),
    ("vonoprazan", "search", 'openfda.generic_name:"vonoprazan"+AND+openfda.route:"ORAL"', "ORAL", "Voquezna tablets"),
    ("sodium bicarbonate", "search", 'openfda.generic_name:"sodium bicarbonate"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "sodium bicarbonate injection"),
    ("prednisolone", "search", 'openfda.generic_name:"prednisolone"+AND+openfda.route:"ORAL"', "ORAL", "prednisolone oral"),
    ("mannitol", "search", 'openfda.generic_name:"mannitol"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "mannitol injection"),
    ("magnesium sulfate", "search", 'openfda.generic_name:"magnesium sulfate"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "magnesium sulfate injection"),
    ("magnesium sulfate#plain", "search", 'openfda.generic_name:"magnesium sulfate"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "plain magnesium sulfate"),
    ("pyridoxine", "search", 'openfda.generic_name:"pyridoxine hydrochloride"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "pyridoxine injection"),
    ("zinc", "none", "", "", "no citable zinc supplement label; the diaper cream is gone"),
    ("pyridoxine", "none", "", "", "no IV pyridoxine label; the doxylamine combination is gone"),
    ("phentolamine", "none", "", "", "no extravasation label; the dental cartridge and eye drops are gone"),
    ("insulin aspart", "set", "13891e5a-e57a-46e8-911c-2f680352b52b", "INTRAVENOUS", "NovoLog"),
    ("olanzapine", "search", 'openfda.generic_name:"olanzapine"+AND+openfda.route:"INTRAMUSCULAR"', "INTRAMUSCULAR", "olanzapine short-acting IM"),
    ("alteplase", "set", "c669f77c-fa48-478b-a14b-80b20a0139c2", "INTRAVENOUS", "Activase"),
    ("acyclovir", "search", 'openfda.generic_name:"acyclovir"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "Zovirax IV"),
    ("metronidazole", "search", 'openfda.generic_name:"metronidazole"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "Flagyl IV"),
    ("levofloxacin", "search", 'openfda.generic_name:"levofloxacin"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "Levaquin IV"),
    ("moxifloxacin", "search", 'openfda.generic_name:"moxifloxacin"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "Avelox IV"),
    ("azithromycin", "search", 'openfda.generic_name:"azithromycin"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "Zithromax IV"),
    ("ciprofloxacin", "search", 'openfda.generic_name:"ciprofloxacin"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "Cipro IV"),
    ("clindamycin", "search", 'openfda.generic_name:"clindamycin"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "Cleocin IV"),
    ("sulfamethoxazole trimethoprim", "search", 'openfda.generic_name:"sulfamethoxazole and trimethoprim"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "Bactrim IV"),
    ("erythromycin", "search", 'openfda.generic_name:"erythromycin"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "erythromycin lactobionate"),
    ("valproic acid", "search", 'openfda.generic_name:"valproate sodium"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "Depacon"),
    ("ondansetron", "search", 'openfda.generic_name:"ondansetron"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "Zofran IV"),
    ("famotidine", "search", 'openfda.generic_name:"famotidine"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "Pepcid IV"),
    ("omeprazole", "search", 'openfda.generic_name:"omeprazole sodium"+AND+openfda.route:"INTRAVENOUS"', "INTRAVENOUS", "Prilosec IV"),
    ("ipratropium", "search", 'openfda.generic_name:"ipratropium bromide"+AND+openfda.route:"RESPIRATORY (INHALATION)"', "RESPIRATORY (INHALATION)", "ipratropium nebuliser solution"),
    ("ethanol", "none", "", "", "no citable IV ethanol label"),
]
BAD_BRAND = re.compile(r"triple pak|dual pak|tripak|mycapssa|bynfezia|pred forte|aridol|bowel|prep kit|elliotts|acd|anticoagulant|wipes|sanitiz|diaper|cortifoam|decanoate|in dextrose|in sodium chloride|vitamins|zincum|homeopath", re.I)

files = {}
for p in sorted(glob.glob("data/*.json")):
    if os.path.basename(p)[0].isupper():
        files[p] = json.load(open(p, encoding="utf-8"))

def find_key(drug):
    for p, d in files.items():
        if drug in d:
            return p, d
    return None, None

attached, unsourced, failed = [], [], []
for drug, mode, val, route, note in PLAN:
    p, d = find_key(drug)
    if not p:
        failed.append((drug, "not in data"))
        continue
    if drug.endswith("#plain"):
        drug = drug.split("#")[0]
        p, d = find_key(drug)
    if mode == "none":
        d[drug]["g"] = []
        unsourced.append((drug, note))
        print("UNSOURCED %-28s %s" % (drug, note))
        json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False)
        continue
    res = by_set_id(val) if mode == "set" else None
    if mode == "search":
        for cand in api(val, 20):
            b = brand(cand)
            if drug == "insulin aspart" and not re.search(r"novolog|novorapid|insulin aspart", b, re.I):
                continue
            if drug == "insulin aspart" and re.search(r"70/30|mix|premix|protamine", b, re.I):
                continue
            if drug == "olanzapine" and re.search(r"relprevv|pamoate|depot|maintena", b, re.I):
                continue
            if drug.startswith("magnesium sulfate#") and not re.match(r"^magnesium sulfate\b", b.strip(), re.I):
                continue
            if drug.startswith("magnesium sulfate#") and re.search(r"dextrose|sodium chloride|ringer|plasma-lyte", b, re.I):
                continue
            if BAD_BRAND.search(b):
                continue
            if route and route not in (route_of(cand) or "").upper():
                continue
            if not cand.get("dosage_and_administration"):
                continue
            res = cand
            break
    if not res:
        failed.append((drug, "no label found"))
        print("FAILED    %-28s %s" % (drug, note))
        continue
    b = brand(res)
    if BAD_BRAND.search(b):
        failed.append((drug, "wrong product again: " + b))
        print("REJECTED  %-28s %s" % (drug, b))
        continue
    entry = {"r": route_of(res) or route, "l": section(res)}
    old = [x for x in d[drug]["g"] if (x.get("l") or {}).get("set_id") != entry["l"]["set_id"]]
    d[drug]["g"] = [entry] + old
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False)
    attached.append((drug, entry["l"]["set_id"], b, entry["l"]["effective_time"]))
    print("ATTACHED  %-28s %-40s %s (%s)" % (drug, b[:38], entry["l"]["set_id"][:8], entry["l"]["effective_time"]))

json.dump({"attached": attached, "unsourced": unsourced, "failed": failed}, open("/tmp/wrong_products.json", "w"))
print("\nattached %d, unsourced %d, failed %s" % (len(attached), len(unsourced), [f[0] for f in failed]))
