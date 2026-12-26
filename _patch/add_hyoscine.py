#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add hyoscine butylbromide from the Buscopan SmPC (emc, UK). No FDA label exists."""
import json, re, urllib.request, io, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
URL = "https://www.medicines.org.uk/emc/product/890/smpc"
req = urllib.request.Request(URL, headers={"User-Agent":"Mozilla/5.0"})
html = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")
text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S|re.I)
text = re.sub(r"<[^>]+>", "\n", text)
text = re.sub(r"\n{2,}", "\n", text)
text = re.sub(r"[ \t]{2,}", " ", text)
def between(a, b):
    i = text.find(a); j = text.find(b, i+1) if b else len(text)
    if i < 0: return None
    return text[i:j if j > i else len(text)].strip()
SRC = ("Source: Buscopan Ampoules 20 mg/mL (hyoscine butylbromide) Summary of Product Characteristics, "
       "emc (UK), product 890 — non-US (there is no FDA label for hyoscine butylbromide).")
secs = {
 "indications_and_usage": between("4.1 Therapeutic indications", "4.2 Posology"),
 "dosage_and_administration": between("4.2 Posology and method of administration", "4.3 Contraindications"),
 "contraindications": between("4.3 Contraindications", "4.4 Special warnings"),
 "warnings_and_cautions": between("4.4 Special warnings", "4.5 Interaction"),
 "drug_interactions": between("4.5 Interaction", "4.6 Fertility"),
 "pregnancy": between("4.6 Fertility", "4.7 Effects on ability"),
 "overdosage": between("4.9 Overdose", "5. Pharmacological"),
 "description": between("2. Qualitative and quantitative composition", "3. Pharmaceutical form"),
 "dosage_forms_and_strengths": between("3. Pharmaceutical form", "4. Clinical particulars"),
 "storage_and_handling": between("6.4 Special precautions for storage", "6.5 Nature and contents"),
 "how_supplied": between("6.5 Nature and contents of container", "6.6 Special precautions"),
}
secs = {k: (SRC + "\n\n" + v if v else None) for k, v in secs.items()}
secs = {k: v for k, v in secs.items() if v}
secs["set_id"] = ""
secs["effective_time"] = ""
secs["openfda"] = {"generic_name": ["HYOSCINE BUTYLBROMIDE"], "brand_name": ["BUSCOPAN"],
                   "manufacturer_name": ["Sanofi"], "route": ["INTRAMUSCULAR", "INTRAVENOUS"],
                   "source": "emc (UK) SmPC, product 890"}
if len(secs) < 6:
    raise SystemExit("SmPC sections not extracted (%d) — page shape changed" % len(secs))
D = json.load(open('data/H.json', encoding='utf-8'))
D["hyoscine butylbromide"] = {"g": [{"r": "INTRAVENOUS", "l": secs}]}
json.dump(D, open('data/H.json','w',encoding='utf-8'), ensure_ascii=False, separators=(',',':'))
ix = json.load(open('data/index.json', encoding='utf-8'))
ix['letters']["hyoscine butylbromide"] = "H"; ix['count'] = len(ix['letters'])
json.dump(ix, open('data/index.json','w',encoding='utf-8'), ensure_ascii=False, separators=(',',':'))
print("added hyoscine butylbromide, sections:", sorted(k for k in secs if isinstance(secs[k], str)))
print("dosage head:", (secs.get("dosage_and_administration") or "")[:160].replace("\n"," "))
