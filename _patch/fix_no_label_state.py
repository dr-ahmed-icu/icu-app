#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A drug with no document must say so, not render as an empty page.

Ethanol, zinc, pyridoxine and phentolamine were deliberately left with no document
because no label could be stood behind. The page then showed nothing: the two existing
cards cover "known drug, label not downloaded yet" and "generic not in the list", and
these four fell between them, so the screen looked like a drug page with no content.

This adds the third state: the drug is in the list, the app has no label it will stand
behind for this use, and the wrong product was removed on purpose.
"""
import hashlib, io, os, re, sys

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open("app.%s.js" % cur, encoding="utf-8").read()

TITLE = "مفيش نشرة للدوا ده في التطبيق"
BODY = ("الدوا موجود في القائمة، لكن مفيش نشرة أقدر أضمنها للاستخدام ده، والمنتج الغلط اتشال من الصفحة "
        "بدل ما يفضل مكانه منتج تاني. الشكل والجرعة من النشرة الورقية أو من بروتوكول وحدتك، ومفيش رقم من عندنا هنا.")
TITLE_EN = "No label for this drug in the app"
BODY_EN = ("The drug is in the list, but there is no label this app can stand behind for this use, and the wrong "
           "product was removed rather than left in its place. Take the form and the dose from the paper label or "
           "your unit protocol; there is no number of ours on this page.")

anchor = ('!p.length&&(!f||!He(f.generic))?(0,c.jsx)(ma,{title:"مفيش نص نشرة للدوا ده",tone:"warning",children:'
          '"الاسم موجود في القائمة، لكن مفيش نشرة أمريكية محفوظة جوه التطبيق للاسم ده، ومفيش نص بيتحمّل من غيره. '
          'جرب الاسم العلمي الإنجليزي، أو راجع النشرة الورقية."}):null')
if s.count(anchor) != 1:
    sys.exit("anchor for the no-label card: found %d" % s.count(anchor))
card = (',!p.length&&f&&He(f.generic)&&Ve(f.generic)?(0,c.jsx)(ma,{title:"%s",tone:"warning",children:"%s"}):null'
        % (TITLE, BODY))
s = s.replace(anchor, anchor + card)

dict_anchor = '"مفيش نص نشرة للدوا ده":"No label text for this drug",'
if s.count(dict_anchor) != 1:
    sys.exit("dictionary anchor: found %d" % s.count(dict_anchor))
s = s.replace(dict_anchor, dict_anchor + '"%s":"%s","%s":"%s",' % (TITLE, TITLE_EN, BODY, BODY_EN))

css = io.open("assets/app.css", encoding="utf-8").read()
build = hashlib.sha256((s + css).encode("utf-8")).hexdigest()[:12]
io.open("app.%s.js" % build, "w", encoding="utf-8").write(s)
io.open("/tmp/nolabel_id", "w").write(build)
print("build", build)
