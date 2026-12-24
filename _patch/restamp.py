#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Re-stamp the build after a stylesheet-only change: recompute the id from the
current bundle plus the current css, rename the bundle, and repoint the shell."""
import hashlib
import json
import os
import re
import time

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")

idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
m = re.search(r"app\.([0-9a-f]{12})\.js\?v=[0-9a-f]{12}", idx)
base = "app.%s.js" % m.group(1)
s = open(os.path.join(ROOT, base), encoding="utf-8").read()
css = open(os.path.join(ROOT, "assets", "app.css"), encoding="utf-8").read()

build = hashlib.sha256((s + css).encode("utf-8")).hexdigest()[:12]
new_name = "app.%s.js" % build
if new_name != base:
    open(os.path.join(ROOT, new_name), "w", encoding="utf-8").write(s)
    os.remove(os.path.join(ROOT, base))

idx = re.sub(r"app\.[0-9a-f]{12}\.js\?v=[0-9a-f]{12}", new_name + "?v=" + build, idx)
idx = re.sub(r"app\.css\?v=[0-9a-f]{12}", "app.css?v=" + build, idx)
idx = re.sub(r"sw\.js\?v=[0-9a-f]{12}", "sw.js?v=" + build, idx)
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(idx)

sw = open(os.path.join(ROOT, "sw.js"), encoding="utf-8").read()
sw = re.sub(r"const VERSION = '[0-9a-f]{12}';", "const VERSION = '%s';" % build, sw)
sw = re.sub(r"\./app\.[0-9a-f]{12}\.js\?v=[0-9a-f]{12}", "./" + new_name + "?v=" + build, sw)
sw = re.sub(r"app\.css\?v=[0-9a-f]{12}", "app.css?v=" + build, sw)
open(os.path.join(ROOT, "sw.js"), "w", encoding="utf-8").write(sw)

json.dump({"version": build, "builtAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())},
          open(os.path.join(ROOT, "version.json"), "w", encoding="utf-8"))
print("build", build, "->", new_name)
