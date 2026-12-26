#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Three cart drugs opened on an oral document while an intravenous one was stored.

Found by checking all 51 crash-cart drugs for "is the default document the IV one":
nitroglycerin (oral default, IV infusion stored), hydralazine (oral default, IV stored) and
phytonadione (oral default, IV/IM/SC stored). Same class as the dangerous twelve; worse on
a cart screen. The IV document moves to the front and the declared form follows it.
"""
import hashlib, io, json, os, re, sys

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
FIX = {"nitroglycerin": "Nitroglycerin", "hydralazine": "Hydralazine Hydrochloride",
       "phytonadione": "Phytonadione"}

def load(key):
    for p in sorted(__import__("glob").glob("data/*.json")):
        if not os.path.basename(p)[0].isupper():
            continue
        d = json.load(io.open(p, encoding="utf-8"))
        if key in d:
            return p, d
    raise SystemExit("not found: " + key)

for key in FIX:
    p, d = load(key)
    g = d[key]["g"]
    iv = [i for i, x in enumerate(g) if "INTRAVENOUS" in (x.get("r") or "").upper()]
    if not iv:
        sys.exit("%s has no intravenous document" % key)
    if iv[0] != 0:
        g.insert(0, g.pop(iv[0]))
        d[key]["g"] = g
        json.dump(d, io.open(p, "w", encoding="utf-8"), ensure_ascii=False)
    l = g[0].get("l") or {}
    of = l.get("openfda") or {}
    print("%-16s -> %-42s %-14s %s" % (key, (of.get("brand_name") or [""])[0], g[0].get("r"), l.get("effective_time")))

idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open("app.%s.js" % cur, encoding="utf-8").read()
for key, brand in FIX.items():
    m = re.search(r'"%s":\{[^}]*\}' % key, s)
    if not m:
        sys.exit("no form entry for " + key)
    old = m.group(0)
    new = '"%s":{"b":"%s","f":"وريدي","e":"intravenous","r":"INTRAVENOUS"}' % (key, brand)
    if old == new:
        print("form already IV:", key)
        continue
    s = s.replace(old, new)
    print("declared form:", key, "->", new)

h = hashlib.sha256()
import glob
for f in sorted(glob.glob("data/*.json"), key=os.path.basename):
    h.update(os.path.basename(f).encode("utf-8"))
    h.update(open(f, "rb").read())
stamp = h.hexdigest()[:12]
m = re.search(r'sg="([0-9a-f]{12})"', s)
s2 = s.replace('sg="%s"' % m.group(1), 'sg="%s"' % stamp, 1)
css = io.open("assets/app.css", encoding="utf-8").read()
build = hashlib.sha256((s2 + css).encode("utf-8")).hexdigest()[:12]
io.open("app.%s.js" % build, "w", encoding="utf-8").write(s2)
io.open("/tmp/cartiv_id", "w").write(build)
io.open("/tmp/cartiv_stamp", "w").write(stamp)
print("stamp", stamp, "build", build)
