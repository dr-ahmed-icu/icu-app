#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rebuild the crash-cart selection from the Egyptian national list.

Source: National Egyptian Crash Cart and Emergency Medication Lists, Egyptian Drug
Authority, Central Administration of Pharmaceutical Care, code EDREX:GL.CAP.Care.034,
Version/Year 1/2024. Both EDA URLs served this same document on 2026-12-26; the footer on
every page says 1/2024, so the "2025" file is the same 2024 list and there is no separate
2025 edition to compare against.

The national list supplies the selection, the ampoule strength and the indication.
Dosing and preparation still come from each drug's own label; nothing here is a dose.
"""
import glob, io, json, os

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)

SOURCE = {
    "name": "National Egyptian Crash Cart and Emergency Medication Lists",
    "authority": "Egyptian Drug Authority (EDA) — Central Administration of Pharmaceutical Care",
    "code": "EDREX:GL.CAP.Care.034",
    "version": "1/2024",
    "retrieved": "2026-12-26",
    "urls": [
        "https://edaegypt.gov.eg/media/jgaapmvq/final-crash-cart-and-emergency-medication-lis_guide-line.pdf",
        "https://edaegypt.gov.eg/media/kjzfjenn/final-crash-cart-and-emergency-medication-lis-guide-2025.pdf",
    ],
    "note": "Both URLs served the same document; every page footer reads Version/Year 1/2024, so no separate 2025 edition exists at those links.",
}

# (national name as printed, strength as printed, indication as printed, app key or None)
CRASH = [
    ("Adrenaline", "1 mg / ml ampoule", "Sudden cardiac arrest due to asystole, pulseless electrical activity, ventricular fibrillation, or pulseless ventricular tachycardia", "epinephrine"),
    ("Amiodarone", "150 mg / 3 ml ampoule", "Life-threatening arrhythmias: supraventricular arrhythmias, ventricular arrhythmias", "amiodarone"),
    ("Sodium Bicarbonate", "8.4%", "Prolonged cardiac arrest; acute severe metabolic acidosis", "sodium bicarbonate"),
    ("Lidocaine", "2% vial", "Ventricular arrhythmias", "lidocaine"),
    ("Dopamine", "200 mg / 5 ml ampoule", "Hypotension or shock; inotropic support", "dopamine"),
    ("Magnesium Sulfate", "10% ampoule", "Eclampsia/preeclampsia with severe features, seizure prophylaxis and treatment; torsades de pointes; hypomagnesemia", "magnesium sulfate"),
    ("Calcium Gluconate", "10% injection", "Hypocalcemia; hyperkalemia, severe/emergent", "calcium gluconate"),
    ("Atropine sulfate", "1 mg / ml ampoule", "Bradycardia; organophosphate or carbamate insecticide or nerve agent poisoning; muscarine-containing mushroom poisoning", "atropine"),
    ("Norepinephrine", "4 mg / 4 ml ampoule", "Cardiogenic shock; post-cardiac arrest shock; septic shock and other vasodilatory shock states", "norepinephrine"),
    ("Dextrose", "25% or 50%", "Hypoglycemia; severe/emergent hyperkalemia", "dextrose"),
    ("Sodium Chloride", "0.9%", "Septic shock or sepsis-induced hypoperfusion, fluid resuscitation; DKA or hyperosmolar hyperglycemic state, fluid management", "sodium chloride"),
    ("Midazolam", "5 mg / ml ampoule", "Status epilepticus", "midazolam"),
]

EMERGENCY = [
    ("Adrenaline", "1 mg / ml ampoule", "Cardiac arrest (asystole, PEA, VF, pulseless VT)", "epinephrine"),
    ("Norepinephrine", "4 mg / 4 ml ampoule", "Cardiogenic shock; post-cardiac arrest shock; septic and other vasodilatory shock", "norepinephrine"),
    ("Dopamine", "200 mg / 5 ml ampoule", "Hypotension or shock; inotropic support", "dopamine"),
    ("Dobutamine", "250 mg / 5 or 20 ml ampoule", "Inotropic support; acute decompensated heart failure", "dobutamine"),
    ("Amiodarone", "150 mg / 3 ml ampoule", "Life-threatening arrhythmias: supraventricular, ventricular", "amiodarone"),
    ("Digoxin", "250 mcg / ml ampoule", "Atrial fibrillation/flutter rate control; supraventricular tachycardia", "digoxin"),
    ("Propranolol", "1 mg / ml ampoule", "Atrial fibrillation/flutter; thyroid storm", "propranolol"),
    ("Atropine sulfate", "1 mg / ml ampoule", "Bradycardia; organophosphate poisoning; muscarine mushroom poisoning", "atropine"),
    ("Verapamil", "5 mg / 2 ml ampoule", "Supraventricular tachycardia", "verapamil"),
    ("Furosemide", "10 mg / ml ampoules", "Edema or volume overload", "furosemide"),
    ("Short-acting insulin", "not stated", "Diabetic ketoacidosis or hyperosmolar hyperglycemic state", "insulin human"),
    ("Streptokinase", "1.5 Million I.U", "STEMI", "streptokinase"),
    ("NaCl 0.9% Solution", "0.9%", "Septic shock or sepsis-induced hypoperfusion, fluid resuscitation; DKA or HHS fluid management", "sodium chloride"),
    ("Ringer Solution", "not stated", "not stated in the list", "ringer"),
    ("Acetyl Salicylic Acid / Aspirin", "75 mg tablets", "Acute coronary syndrome", "aspirin"),
    ("Clopidogrel", "75 mg tablets", "Acute coronary syndrome; ischemic stroke/transient ischemic attack", "clopidogrel"),
    ("Acetylcysteine", "concentrated solution for I.V infusion", "Acetaminophen overdose", "acetylcysteine"),
    ("Silver Sulfadiazine", "topical cream", "Burn treatment", "silver sulfadiazine"),
    ("Sodium Bicarbonate", "8.4%", "Prolonged cardiac arrest; acute severe metabolic acidosis", "sodium bicarbonate"),
    ("Hydrocortisone", "100 mg injection", "Septic shock; adrenal insufficiency, adrenal crisis", "hydrocortisone"),
    ("Heparin Sodium", "5000 I.U ampoules", "Atrial fibrillation; ACS; VTE", "heparin"),
    ("Ipratropium Bromide", "250, 500 mcg / 2 ml nebulizer solution", "Asthma, acute exacerbation, moderate to severe", "ipratropium"),
    ("Salbutamol", "2.5, 5 mg / 5 ml nebulizer solution", "Asthma acute exacerbation; hyperkalemia; COPD acute exacerbation", "salbutamol"),
    ("Tranexamic acid", "100 mg / ml ampoule", "Trauma-associated hemorrhage or traumatic brain injury; intracranial hemorrhage associated with thrombolytic treatment", "tranexamic acid"),
    ("Nitroglycerin", "1 mg / ml injection", "Hypertensive emergency; acute decompensated heart failure", "nitroglycerin"),
    ("Glucose 5% (Dextrose 5%)", "5% solution for infusion", "Hypernatremia", "dextrose"),
    ("Glucose 10% (Dextrose 10%)", "10% solution for infusion", "Calcium channel blocker or beta-blocker overdose/toxicity; hyperkalemia, severe/emergent", "dextrose"),
    ("Hyoscine Butylbromide", "ampoule", "Gastrointestinal/genitourinary spasm", "hyoscine butylbromide"),
    ("Ondansetron", "2 mg / ml ampoule", "Nausea and/or vomiting, acute, severe", "ondansetron"),
    ("Calcium Gluconate", "10% injection", "Hypocalcemia; severe hyperkalemia; cardiac arrest or cardiotoxicity with hypocalcemia or hypomagnesemia; calcium channel blocker overdose; beta-blocker overdose", "calcium gluconate"),
    ("Magnesium Sulfate", "10% ampoule", "Eclampsia/preeclampsia; torsades de pointes; hypomagnesemia", "magnesium sulfate"),
    ("Potassium Chloride", "injection", "Hypokalemia; DKA or HHS", "potassium chloride"),
    ("Vitamin K (Phytomenadion)", "10 mg / ml", "Reversal of anticoagulation due to warfarin or other coumarin or indandione derivatives", "phytonadione"),
    ("Midazolam", "5 mg / ml ampoule", "Status epilepticus", "midazolam"),
    ("Phenytoin", "50 mg / ml ampoule", "Status epilepticus", "phenytoin"),
    ("Isosorbide dinitrate", "sublingual tablets", "Angina", "isosorbide dinitrate"),
    ("Naloxone", "0.4 mg / ml injection", "Opioid overdose", "naloxone"),
    ("Flumazenil", "0.1 mg / ml ampoule", "Benzodiazepine overdose", "flumazenil"),
    ("Activated Charcoal", "not stated", "Acute poisoning", "activated charcoal"),
]

ALIAS = {"salbutamol": "albuterol"}  # the app carries the same molecule under the US name
keys = set()
for p in sorted(glob.glob("data/*.json")):
    if not os.path.basename(p)[0].isupper():
        continue
    for k, v in json.load(io.open(p, encoding="utf-8")).items():
        if isinstance(v, dict) and "g" in v:
            keys.add(k)

def row(t):
    name, strength, indication, key = t
    app_key = key if key in keys else ALIAS.get(key)
    return {"name_national": name, "strength_national": strength, "indication_national": indication,
            "app_key": app_key, "in_app": app_key in keys if app_key else False,
            "alias_of": ALIAS.get(key) if key in ALIAS else None,
            "dose_and_prep": "من نشرة الدوا نفسه، مش من القائمة القومية",
            "source": SOURCE["name"] + " (" + SOURCE["version"] + ")"}

out = {"schema_version": 2, "built": "2026-12-26", "source": SOURCE,
       "rule": "القائمة القومية بتحدد الدوا والتركيز والدواعي. الجرعة والتحضير من نشرة الدوا نفسه. مفيش رقم من عندنا.",
       "crash_cart_list": [row(t) for t in CRASH],
       "emergency_medication_list": [row(t) for t in EMERGENCY]}
json.dump(out, io.open("curation/crash-cart-national.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

nat_keys = {r["app_key"] for r in out["crash_cart_list"] + out["emergency_medication_list"] if r["app_key"]}
gaps = [r["name_national"] + " " + r["strength_national"] for r in out["crash_cart_list"] + out["emergency_medication_list"] if not r["in_app"]]
old = json.load(io.open("curation/crash-cart.json", encoding="utf-8"))
old_keys = [d["key"] for g in old["groups"] for d in g["drugs"]]
print("national rows:", len(out["crash_cart_list"]), "+", len(out["emergency_medication_list"]))
print("distinct app drugs on the national list:", len(nat_keys))
print("\nNATIONAL ITEMS THE APP DOES NOT CARRY (%d):" % len(gaps))
for g in gaps:
    print("   ", g)
print("\nOUR 51 ROWS NOT ON THE NATIONAL LIST (%d):" % len([k for k in old_keys if k not in nat_keys]))
for k in old_keys:
    if k not in nat_keys:
        print("   ", k)
print("\nON BOTH:", len([k for k in old_keys if k in nat_keys]))
