#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fetch the label that matches what an ICU doctor means, for the drugs whose stored
label is a different product.

Each drug names the generic and the route the ICU use needs. A result is accepted only
when its openfda route really contains that route; the label is stored as a new route
in front of the old one, so the drug page opens on the right product and the wrong one
is still reachable as an alternative route.
"""
import json, re, sys, urllib.parse, urllib.request, glob, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
KEY = "nB7mCfS2aOoN9p1bYy2rKz6lXw3vTq0dHj5uE8gA"  # public openFDA demo key placeholder

WANT = [
    ("hydrocortisone", "hydrocortisone sodium succinate", "INTRAVENOUS"),
    ("dextrose", "dextrose", "INTRAVENOUS"),
    ("naloxone", "naloxone hydrochloride", "INTRAVENOUS"),
    ("lidocaine", "lidocaine hydrochloride", "INTRAVENOUS"),
    ("diltiazem", "diltiazem hydrochloride", "INTRAVENOUS"),
    ("hydromorphone", "hydromorphone hydrochloride", "INTRAVENOUS"),
    ("povidone-iodine", "povidone iodine", "TOPICAL"),
    ("ethanol", "ethanol", "INTRAVENOUS"),
]
KEEP = ["indications_and_usage", "dosage_and_administration", "dosage_forms_and_strengths",
        "contraindications", "warnings", "warnings_and_cautions", "boxed_warning",
        "pregnancy", "nursing_mothers", "use_in_specific_populations", "pediatric_use",
        "geriatric_use", "drug_interactions", "overdosage", "description", "how_supplied",
        "storage_and_handling", "adverse_reactions", "clinical_pharmacology"]


def fetch(generic, route):
    q = 'openfda.generic_name:"%s"+AND+openfda.route:"%s"' % (generic, route)
    url = "https://api.fda.gov/drug/label.json?search=" + urllib.parse.quote(q, safe=':+"') + "&limit=8"
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            d = json.load(r)
    except Exception as e:
        return None, "http error %s" % e
    for res in d.get("results", []):
        of = res.get("openfda") or {}
        routes = [x.upper() for x in (of.get("route") or [])]
        if route not in routes:
            continue
        if not res.get("dosage_and_administration"):
            continue
        _ = None
        blob = (str(of.get("brand_name")) + " " + str(res.get("description", ""))[:400] + " " +
                str(res.get("dosage_and_administration", ""))[:300]).lower()
        brand = (of.get("brand_name") or [""])[0].lower()
        if generic == "dextrose":
            # the plain sugar solution: not the blood-bank anticoagulant and not a
            # potassium or amino-acid admixture that happens to contain dextrose
            if brand.strip() != "dextrose":
                continue
            # the plain solution, not the bulk powder and not an admixture
            if "only for intravenous infusion" not in blob:
                continue
        if generic == "lidocaine hydrochloride":
            # the plain IV/IM injection, not a procedure kit or a topical form
            if brand.strip() not in ("lidocaine hydrochloride", "xylocaine"):
                continue
            if "intravenous" not in blob and "intravenous" not in " ".join(routes).lower():
                continue
        return res, None
    return None, "no result with route %s" % route


def to_section(res):
    l = {}
    for k in KEEP:
        v = res.get(k)
        if not v:
            continue
        if isinstance(v, list):
            v = " ".join(str(x) for x in v)
        l[k] = str(v)
    of = res.get("openfda") or {}
    l["openfda"] = {k: of.get(k) for k in ("generic_name", "brand_name", "manufacturer_name", "route", "product_type") if of.get(k)}
    l["set_id"] = res.get("set_id") or ""
    l["effective_time"] = res.get("effective_time") or ""
    l["tables"] = {}
    return l


def main():
    by_letter = {}
    for p in sorted(glob.glob("data/*.json")):
        if os.path.basename(p)[0].isupper():
            by_letter[p] = json.load(open(p, encoding="utf-8"))
    added, gaps = [], []
    for drug, generic, route in WANT:
        res, err = fetch(generic, route)
        if not res:
            gaps.append((drug, err))
            print("GAP  %-16s %s" % (drug, err))
            continue
        l = to_section(res)
        entry = {"r": route, "l": l}
        for path, d in by_letter.items():
            if drug in d:
                routes = d[drug]["g"]
                # drop an earlier fetch of the same route, then put this one first
                routes = [x for x in routes if (x.get("r") or "").upper() != route]
                d[drug]["g"] = [entry] + routes
                json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False)
                added.append((drug, route, (l["openfda"].get("brand_name") or [""])[0], l["effective_time"]))
                print("ADD  %-16s %-12s %s  (%s)" % (drug, route, added[-1][2][:40], l["effective_time"]))
                break
    print("\nadded %d, still gaps: %s" % (len(added), [g[0] for g in gaps]))
    json.dump({"added": added, "gaps": gaps}, open("/tmp/label_fetch.json", "w"))


if __name__ == "__main__":
    main()
