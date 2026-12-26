#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digoxin opens on the injection, not the oral tablets.

The EDA national crash cart names Digoxin 250 mcg/ml ampoule; the app served the 125 and
250 mcg tablets, with the injection stored second. Wrong form on the cart, same class as
the dangerous twelve.
"""
import glob, hashlib, io, json, os, re, sys

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
p = None
for f in sorted(glob.glob("data/*.json")):
    if not os.path.basename(f)[0].isupper():
        continue
    d = json.load(io.open(f, encoding="utf-8"))
    if "digoxin" in d:
        p = f
        break
if not p:
    sys.exit("digoxin not found")
g = d["digoxin"]["g"]
iv = [i for i, x in enumerate(g) if "INTRAVENOUS" in (x.get("r") or "").upper()]
if not iv:
    sys.exit("no intravenous digoxin document")
if iv[0] != 0:
    g.insert(0, g.pop(iv[0]))
    d["digoxin"]["g"] = g
    json.dump(d, io.open(p, "w", encoding="utf-8"), ensure_ascii=False)
l = g[0].get("l") or {}
of = l.get("openfda") or {}
print("digoxin ->", (of.get("brand_name") or [""])[0], "|", g[0].get("r"), "|", l.get("effective_time"), "|", l.get("set_id"))

idx = io.open("index.html", encoding="utf-8").read()
cur = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
s = io.open("app.%s.js" % cur, encoding="utf-8").read()
m = re.search(r'"digoxin":\{[^}]*\}', s)
old = m.group(0)
new = '"digoxin":{"b":"Digoxin","f":"وريدي","e":"intravenous","r":"INTRAMUSCULAR,INTRAVENOUS,PARENTERAL"}'
s = s.replace(old, new)
print("declared form:", old, "->", new)

h = hashlib.sha256()
for f in sorted(glob.glob("data/*.json"), key=os.path.basename):
    h.update(os.path.basename(f).encode("utf-8"))
    h.update(open(f, "rb").read())
stamp = h.hexdigest()[:12]
mm = re.search(r'sg="([0-9a-f]{12})"', s)
s2 = s.replace('sg="%s"' % mm.group(1), 'sg="%s"' % stamp, 1)
css = io.open("assets/app.css", encoding="utf-8").read()
build = hashlib.sha256((s2 + css).encode("utf-8")).hexdigest()[:12]
io.open("app.%s.js" % build, "w", encoding="utf-8").write(s2)
io.open("/tmp/dig_id", "w").write(build)
io.open("/tmp/dig_stamp", "w").write(stamp)
print("stamp", stamp, "build", build)
