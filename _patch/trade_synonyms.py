#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Say why a trade card is empty without claiming the drug is unavailable, and point a
synonym card at the Egyptian name its products are sold under."""
import io, re, sys
idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
p = "app.%s.js" % cur
s = io.open(p, encoding="utf-8").read()

old_empty = '''      (0,c.jsx)("p",{className:"dr-hint",children:T("مفيش منتج مصري بالاسم ده في الكتالوج اللي اتفحص. الكارت سايب مكانه فاضي بدل ما يتألف.","No Egyptian product for this drug on the catalogue checked. The card stays empty rather than invented.")})]});'''
new_empty = '''      (0,c.jsx)("p",{className:"dr-hint",children:rec.empty_note?T(rec.empty_note.ar,rec.empty_note.en):T("ملقيناش منتج مصري بالاسم ده في الكتالوج اللي اتفحص — وده مش معناه إن الدوا مش موجود في مصر، معناه إن البحث في الكتالوج ده ما رجعش حاجة. الكارت سايب مكانه فاضي بدل ما يتألف.","We found no Egyptian product under this name in the catalogue searched. That is not a claim that the drug is unavailable in Egypt — only that this catalogue returned nothing for it. The card stays empty rather than invented.")})]});'''
if s.count(old_empty) != 1: sys.exit("empty anchor %d" % s.count(old_empty))
s = s.replace(old_empty, new_empty)

old_tag = '''    (0,c.jsx)("p",{className:"trd-tag",children:'''
new_tag = '''    rec.alias_of?(0,c.jsx)("p",{className:"trd-alias",children:T("الدوا ده في الكتالوج باسم ","In the catalogue this drug is listed as "),(0,c.jsx)("bdi",{dir:"ltr",children:rec.alias_of}),T(" — والمنتجات تحت بالاسم ده."," — the products below are under that name.")}):null,
    (0,c.jsx)("p",{className:"trd-tag",children:'''
if s.count(old_tag) != 1: sys.exit("tag anchor %d" % s.count(old_tag))
s = s.replace(old_tag, new_tag)
io.open(p, "w", encoding="utf-8").write(s)
print("trade card wording and alias wired")
