#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Second catalogue pass (egyptdwa.com) for the cards that came out empty.

Keep rule, deliberately strict:
 - the drug's generic must appear as a whole word in the page's Latin name or ingredient line
   (so 'ethanol' does not match 'Ethanolamine');
 - a combination product never lands on a single-agent card, whether the catalogue separates
   the ingredients with a plus sign or with a hyphen;
 - nothing but the trade names and the page URL is stored: the catalogue prints a price on the
   same line as the ingredient, and no price goes into the app.
Phenylephrine is excluded: its Egyptian products are cold-and-flu combinations and eye drops,
which are not the injectable this card is about.
"""
import json, re, sys

EXCLUDE = {"phenylephrine"}
res = json.load(open(sys.argv[1], encoding='utf-8'))['queries']
bad = [q['q'] for q in res if not q['ok']]
if bad:
    print("ABORT: %d searches failed: %s" % (len(bad), bad[:5])); sys.exit(3)

IMG = re.compile(r'!\[[^\]]*\]\((https://egyptdwa\.com/uploads/drugs/[^)]+-(\d+)\.jpg)\)')

def parse(text):
    out, parts = [], IMG.split(text)
    i = 1
    while i + 1 < len(parts):
        pid = parts[i + 1]
        body = parts[i + 2] if i + 2 < len(parts) else ''
        lines = [l.strip() for l in body.split('\n') if l.strip() and not l.strip().startswith('![')]
        ar = lines[0] if lines else ''
        en = lines[1] if len(lines) > 1 else ''
        ing = lines[2] if len(lines) > 2 else ''
        if ar or en:
            out.append({'ar': ar, 'en': en, 'ing': ing, 'id': pid})
        i += 3
    return out

def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()

def is_combo(ing):
    if '+' in ing:
        return True
    # a hyphen between two Latin words, but not a stereo/position prefix like N- or L-
    for m in re.finditer(r'([A-Za-z]{2,})-([A-Za-z]{3,})', ing):
        if m.group(1).lower() not in ('n', 'l', 'd', 'dl'):
            return True
    return False

doc = json.load(open('data/trade-eg.json', encoding='utf-8'))
filled = []
for q in res:
    drug = q['q']
    if drug in EXCLUDE:
        continue
    card = doc['drugs'].get(drug) or {'names': []}
    if card.get('names'):
        continue
    toks = [t for t in norm(drug).split() if t]
    keep, seen = [], set()
    for p in parse(q['text']):
        blob = ' ' + norm(p['en']) + ' ' + norm(p['ing']) + ' '
        if not all((' ' + t + ' ') in blob for t in toks):
            continue
        # the ingredient line must begin with this drug and carry a real strength, otherwise
        # the catalogue's own entry is incomplete (a name and a price, no substance data)
        lat_head = re.match(r'[^A-Za-z]*([A-Za-z][A-Za-z \-\.]*)', p['ing'])
        if not lat_head:
            continue
        if not norm(lat_head.group(1)).startswith(toks[0]):
            continue
        if not re.search(r'(mg|mcg|g\b|ml|iu|units?|%|مجم|مج|وحدة|جرام|مل)', p['ing'], re.I):
            continue
        # the substance named before the strength must be this drug, allowing a salt or a
        # qualifier word, so 'Adenosine Triphosphate' does not pass for adenosine
        ALLOW = {'hydrochloride','hcl','sodium','potassium','calcium','sulfate','sulphate','acetate',
                 'citrate','tartrate','mesylate','maleate','succinate','synthetic','human','recombinant',
                 'nitrate','chloride','bitartrate','fumarate','dihydrate','monohydrate','base','usp'}
        head_txt = re.split(r'\d', p['ing'])[0]
        head_words = [w for w in norm(head_txt).split() if w]
        if head_words[:len(toks)] != toks:
            continue
        if any(w not in ALLOW for w in head_words[len(toks):]):
            continue
        if is_combo(p['ing']):
            continue
        key = (norm(p['en']), p['id'])
        if key in seen:
            continue
        seen.add(key)
        keep.append({'ar': p['ar'], 'en': p['en'], 'strength': '', 'form': '', 'maker': '',
                     'url': 'https://egyptdwa.com/m/' + p['id'], 'src': 'egyptdwa'})
    if keep:
        doc['drugs'][drug] = {'names': keep, 'second_source': 'egyptdwa.com'}
        filled.append((drug, len(keep)))
json.dump(doc, open('data/trade-eg.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(doc, open('curation/trade-eg.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("cards filled:", len(filled), "names", sum(n for _, n in filled))
for d, n in filled:
    print("   ", d, n)
