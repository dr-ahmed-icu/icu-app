"""Fix the empty «الاسم العلمي / الشركة / تاريخ النشرة» block on every drug page.

Zp was defined as function Zp({children}) -> <div class="sh-facts">{children}</div>
but its only call site passes `items`, so the div rendered with no children at all:
height 0, no labels, on every drug page. Render the items instead, with rows that
survive RTL (flex + logical alignment, no hard left/right).
"""
import hashlib, io, json, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

shell = io.open("index.html", encoding="utf-8").read()
old_id = re.search(r"app\.([a-f0-9]{12})\.js", shell).group(1)
src_path = "app.%s.js" % old_id
b = io.open(src_path, encoding="utf-8").read()

old_fn = 'function Zp({children:a}){return(0,Ka.jsx)("div",{className:"sh-facts",children:a})}'
assert b.count(old_fn) == 1, "Zp anchor not found exactly once"
new_fn = (
    'function Zp(a){var t=(a&&a.items)||[];'
    'return(0,Ka.jsxs)("div",{className:"sh-facts",children:t.map(function(e,i){'
    'return(0,Ka.jsxs)("div",{className:"sh-fact",children:['
    '(0,Ka.jsx)("span",{className:"sh-fact-k",children:e.label}),'
    '(0,Ka.jsx)("span",{className:"sh-fact-v",children:e.value})]},i)})})}'
)
b2 = b.replace(old_fn, new_fn)
assert b2 != b

css = io.open("assets/app.css", encoding="utf-8").read()
block = """
/* the label's own facts: generic name, brand in the label, company, label date */
.sh-facts{display:flex;flex-direction:column;margin:10px 0 4px;border:1px solid var(--line);border-radius:12px;padding:2px 12px}
.sh-fact{display:flex;align-items:baseline;justify-content:space-between;gap:12px;padding:8px 0;border-top:1px dashed var(--line-2);text-align:start}
.sh-fact:first-child{border-top:0}
.sh-fact-k{font-size:12.5px;color:var(--ink-3);flex:0 0 auto}
.sh-fact-v{font-weight:600;font-size:13px;text-align:end;word-break:break-word}
"""
if ".sh-facts{display:flex" not in css:
    css = css.rstrip() + "\n" + block
io.open("assets/app.css", "w", encoding="utf-8").write(css)

new_id = hashlib.sha256((b2 + css).encode()).hexdigest()[:12]
io.open("app.%s.js" % new_id, "w", encoding="utf-8").write(b2)
print("build id:", new_id)

# shell stays on the old build until the new bundle returns 200
io.open("/tmp/facts_new_id", "w").write(new_id)
