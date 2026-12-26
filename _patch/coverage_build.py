#!/usr/bin/env python3
"""Build the content-status screen: compute coverage.json from data/*.json, patch the
bundle, stamp the shell. Nothing here is hand-written: every count and date comes from
the data files themselves."""
import glob, hashlib, json, os, re, sys, time

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
SECTIONS = [
    ("indications_and_usage", "المؤشرات", "Indications"),
    ("dosage_and_administration", "الجرعة", "Dosage"),
    ("dosage_forms_and_strengths", "الأشكال والتركيزات", "Dosage forms"),
    ("boxed_warning", "التحذير في إطار", "Boxed warning"),
    ("contraindications", "موانع الاستخدام", "Contraindications"),
    ("warnings_and_cautions", "التحذيرات", "Warnings"),
    ("drug_interactions", "التداخلات", "Drug interactions"),
    ("overdosage", "الجرعة الزائدة", "Overdosage"),
    ("use_in_specific_populations", "فئات معينة", "Specific populations"),
    ("pregnancy", "الحمل", "Pregnancy"),
    ("storage_and_handling", "التخزين", "Storage and handling"),
    ("description", "وصف الدوا", "Description"),
]

# ---------- 1. coverage.json from the data files ----------
def norm_date(v):
    s = str(v or "")
    if len(s) == 8 and s.isdigit():
        return "%s-%s-%s" % (s[0:4], s[4:6], s[6:8])
    return ""

drugs = {}
for path in sorted(glob.glob(os.path.join(ROOT, "data", "*.json"))):
    if os.path.basename(path) == "index.json":
        continue
    for name, entry in json.load(open(path, encoding="utf-8")).items():
        # data/ also holds files that are not drug maps (echo-us.json, iv.json, trade-eg.json);
        # only a drug entry carries the label groups list
        if not isinstance(entry, dict) or not isinstance(entry.get("g"), list):
            continue
        present, dates = set(), []
        for g in entry.get("g", []):
            lab = g.get("l") or {}
            present |= set(lab.keys())
            d = norm_date(lab.get("effective_time"))
            if d:
                dates.append(d)
        drugs[name] = (present, dates)

total = len(drugs)
sections, all_dates = [], []
for key, ar, en in SECTIONS:
    have, miss, newest, oldest = 0, [], "", "9999-99-99"
    for name, (present, dates) in sorted(drugs.items()):
        if key in present:
            have += 1
            if dates:
                d = max(dates)
                if d > newest: newest = d
                if d < oldest: oldest = d
                all_dates.append(d)
        else:
            miss.append(name)
    sections.append({"key": key, "ar": ar, "en": en, "have": have,
                     "missing": len(miss), "missingNames": miss[:60],
                     "newest": newest, "oldest": ("" if oldest == "9999-99-99" else oldest)})

dated = sum(1 for n, (p, dts) in drugs.items() if dts)
coverage = {
    "drugs": total,
    "labelDates": {
        "dated": dated,
        "newest": max(all_dates) if all_dates else "",
        "oldest": min(all_dates) if all_dates else "",
    },
    "sections": sections,
    "computedFrom": "data/*.json (%d drug entries, %d files)" % (
        total, len([p for p in glob.glob(os.path.join(ROOT, "data", "*.json"))
                    if os.path.basename(p) != "index.json"])),
}
json.dump(coverage, open(os.path.join(ROOT, "coverage.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1, sort_keys=False)
print("coverage.json: %d drugs, %d sections" % (total, len(sections)))

# ---------- 2. patch the bundle ----------
BASE = os.environ.get("BASE")
if BASE:
    base_name = BASE
else:
    idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    m = re.search(r'app\.([0-9a-f]{12})\.js\?v=[0-9a-f]{12}', idx)
    if not m:
        sys.exit("cannot find the live bundle in index.html")
    base_name = "app.%s.js" % m.group(1)
idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
s = open(os.path.join(ROOT, base_name), encoding="utf-8").read()
log = []

def sub_once(pattern, repl, label, flags=0):
    global s
    mm = re.search(pattern, s, flags)
    if not mm:
        sys.exit("ANCHOR MISSING: " + label)
    s = s[:mm.start()] + repl + s[mm.end():]
    log.append("%-34s @%d" % (label, mm.start()))

# i18n entry for the drawer label and the app bar title
sub_once(r"var D=\{", 'var D={"اللي جوه واللي ناقص":"What is in, what is missing",', "i18n entry")
# drawer item, right after the antibiotic coverage map
sub_once(r'\{id:"coverage",ar:"خريطة التغطية",icon:"antibiotic"\},',
         '{id:"coverage",ar:"خريطة التغطية",icon:"antibiotic"},{id:"catalog",ar:"اللي جوه واللي ناقص",icon:"clipboard"},',
         "drawer item")
# app bar title
sub_once(r'Gb=\{shift:"الشيفت",main:', 'Gb={shift:"الشيفت",catalog:"اللي جوه واللي ناقص",main:', "appbar title")
# remembered section ids
sub_once(r'En=\["shift","check"', 'En=["shift","catalog","check"', "section id list")
# the dispatcher
sub_once(r':F==="shift"\?\(0,c\.jsx\)\(ShiftScreen,\{\}\):null\]',
         ':F==="shift"?(0,c.jsx)(ShiftScreen,{}):F==="catalog"?(0,c.jsx)(CatalogScreen,{}):null]',
         "section dispatcher")
# the module, before the first render
module = open(os.path.join(ROOT, "_patch", "catalog_module.js"), encoding="utf-8").read()
sub_once(r"var Q5=V\(ia\(\)\);\(0,J5\.createRoot\)", module + "\nvar Q5=V(ia());(0,J5.createRoot)", "catalog module")

# ---------- 3. stylesheet ----------
css_add = """
/* content-status screen (cstat- prefix: cv- belongs to the antibiotic map) */
.cstat-wrap{padding:2px 0 18px}
.cstat-h{font-size:19px;margin:6px 0 4px}
.cstat-list{margin-top:10px;border-top:1px solid rgba(0,0,0,.08)}
.cstat-item{border-bottom:1px solid rgba(0,0,0,.08)}
.cstat-row{display:flex;align-items:center;gap:8px;width:100%;background:none;border:0;padding:11px 2px;text-align:start;font:inherit;color:inherit}
.cstat-row-on{background:rgba(74,46,42,.05)}
.cstat-k{flex:0 0 40%;font-weight:600;font-size:14px}
.cstat-c{flex:0 0 auto;font-size:12px;opacity:.75;font-variant-numeric:tabular-nums}
.cstat-bar{flex:1 1 auto;height:6px;border-radius:3px;background:rgba(0,0,0,.09);overflow:hidden;min-width:40px}
.cstat-fill{display:block;height:100%;background:#4a2e2a;border-radius:3px}
.cstat-p{flex:0 0 auto;font-size:12px;font-variant-numeric:tabular-nums;opacity:.85;min-width:34px;text-align:end}
.cstat-d{flex:0 0 auto;font-size:11px;opacity:.6;font-variant-numeric:tabular-nums}
.cstat-miss{padding:0 2px 12px}
.cstat-names{font-size:12px;line-height:1.7;opacity:.8;word-break:break-word}
.cstat-foot{margin-top:14px}
@media (max-width:430px){.cstat-row{flex-wrap:wrap}.cstat-k{flex:1 1 100%}.cstat-d{flex:1 1 100%;text-align:start}}
"""
css_path = os.path.join(ROOT, "assets", "app.css")
css = open(css_path, encoding="utf-8").read()
marker = "/* content-status screen"
if marker in css:
    css = css[:css.index(marker)].rstrip() + "\n"
css = css + css_add
open(css_path, "w", encoding="utf-8").write(css)
log.append("%-34s +%d bytes" % ("stylesheet replaced", len(css_add)))

# ---------- 4. stamp the build ----------
build = hashlib.sha256((s + css).encode("utf-8")).hexdigest()[:12]
new_name = "app.%s.js" % build
open(os.path.join(ROOT, new_name), "w", encoding="utf-8").write(s)

idx = re.sub(r"app\.[0-9a-f]{12}\.js\?v=[0-9a-f]{12}", new_name + "?v=" + build, idx)
idx = re.sub(r"app\.css\?v=[0-9a-f]{12}", "app.css?v=" + build, idx)
idx = re.sub(r"sw\.js\?v=[0-9a-f]{12}", "sw.js?v=" + build, idx)
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(idx)

sw_path = os.path.join(ROOT, "sw.js")
sw = open(sw_path, encoding="utf-8").read()
sw = re.sub(r"const VERSION = '[0-9a-f]{12}';", "const VERSION = '%s';" % build, sw)
sw = re.sub(r"\./app\.[0-9a-f]{12}\.js\?v=[0-9a-f]{12}", "./" + new_name + "?v=" + build, sw)
sw = re.sub(r"app\.css\?v=[0-9a-f]{12}", "app.css?v=" + build, sw)
open(sw_path, "w", encoding="utf-8").write(sw)

json.dump({"version": build, "builtAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())},
          open(os.path.join(ROOT, "version.json"), "w", encoding="utf-8"))

# ---------- 5. remove what nothing references ----------
refs = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read() + sw
removed = []
for name in sorted(os.listdir(ROOT)):
    p = os.path.join(ROOT, name)
    if not os.path.isfile(p):
        continue
    stale_bundle = re.match(r"^app\.[0-9a-f]{12}\.js$", name) and name != new_name
    loose_copy = name == "app.js" or name == "assets/app.js"
    if (stale_bundle or loose_copy) and name not in refs:
        os.remove(p)
        removed.append(name)
log.append("%-34s %s" % ("unreferenced files removed", ", ".join(removed) or "none"))

print("\n".join(log))
print("new build:", build, "->", new_name)
