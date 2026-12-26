#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SmofKabiven and Aminoleban: close them out.

Both cards already carry label text from the manufacturer's own document. What was missing was
the provenance and the practical sections. SmofKabiven now carries the HPRA SmPC's posology,
pack sizes, storage and mixing steps (read 26 Dec 2026, licence PA2059-058-002, revision
25 August 2026), cross-checked against the Medsafe NZ datasheet. Aminoleban's text is the
Otsuka Indonesia product information itself, which I opened and read today.
Both come off the "not documented yet" list, because each now has a document behind it.
"""
import io, json, re

HPRA = ('https://assets.hpra.ie/products/Human/18447/Licence_PA2059-058-002_25082026152446.pdf')
MEDSAFE = ('https://www.medsafe.govt.nz/profs/datasheet/s/smofkabiveninf.pdf')
OTSUKA = ('https://www.otsuka.co.id/storage/app/media/PI%20Pdf/210831%20PI%20Aminoleban.pdf')
SRC = ('Source: SmofKabiven Central emulsion for infusion, Summary of Product Characteristics, '
       'Health Products Regulatory Authority (Ireland), licence PA2059-058-002, revision 25 August 2026 '
       '- non-US (no FDA label for SmofKabiven). Cross-checked against the Medsafe NZ datasheet.\n\n')

h = json.load(open('/tmp/hpra_smof.json', encoding='utf-8'))[0]['text']
def sec(a, b):
    i = h.find(a); j = h.find(b, i + 1)
    return re.sub(r'\n{3,}', '\n\n', h[i:j]).strip() if i != -1 and j != -1 else ''

s42 = sec('4.2 Posology and method of administration', '4.3 Contraindications')
s63 = sec('6.3 Shelf life', '6.4 Special precautions')
s64 = sec('6.4 Special precautions for storage', '6.5 Nature')
s65 = sec('6.5 Nature and contents', '6.6 Special precautions')
s66 = sec('6.6 Special precautions for disposal', '7 MARKETING')

d = json.load(open('data/S.json', encoding='utf-8'))
lab = d['smofkabiven']['g'][0]['l']
lab['dosage_and_administration'] = SRC + s42
lab['dosage_forms_and_strengths'] = SRC + s65
lab['storage_and_handling'] = SRC + s63 + '\n\n' + s64 + '\n\n' + s66
lab['source_note'] = {
    'name': 'SmofKabiven Central emulsion for infusion - Summary of Product Characteristics, HPRA (Ireland), licence PA2059-058-002',
    'publisher': 'Health Products Regulatory Authority (Ireland)',
    'url': HPRA,
    'date': 'revision 25 August 2026',
    'accessed': '26 December 2026',
    'cross_check': MEDSAFE,
}
json.dump(d, open('data/S.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

a = json.load(open('data/A.json', encoding='utf-8'))
alab = a['aminoleban']['g'][0]['l']
alab['source_note'] = {
    'name': 'AMINOLEBAN 8% Amino Acid for Intravenous Administration - product information leaflet',
    'publisher': 'Otsuka Indonesia (manufacturer)',
    'url': OTSUKA,
    'date': '2021-08-31',
    'accessed': '26 December 2026',
}
json.dump(a, open('data/A.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

u = json.load(open('data/unsourced.json', encoding='utf-8'))
before = list(u['drugs'])
u['drugs'] = [x for x in u['drugs'] if x not in ('smofkabiven', 'aminoleban')]
for k in ('smofkabiven', 'aminoleban'):
    u.get('leads', {}).pop(k, None)
json.dump(u, open('data/unsourced.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('unsourced was', before, '-> now', u['drugs'])
print('smofkabiven sections:', list(lab.keys()))
