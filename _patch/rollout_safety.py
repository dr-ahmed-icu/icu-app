#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Roll the safety strip out to the drugs where its six conditions matter.

For every target drug this derives each cell mechanically from that drug's own
FDA label: the sentence that contains the condition's keyword, kept verbatim,
with the label section it came from. A condition the label does not mention is
left out entirely — the strip never prints «غير مذكور».

Nothing here writes a dose or a threshold: the cells are quotes and the section
number they came from.
"""
import hashlib
import json
import os
import re
import sys

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
DRY = "--dry" in sys.argv

# ------------------------------------------------------------------ targets
# Antibiotics and antifungals/antivirals used in ICU, cardiac drugs,
# anaesthesia and sedation, analgesics. Only names that exist in data/ survive.
TARGETS = [t.strip() for t in """
amikacin, amoxicillin clavulanate, amphotericin b, ampicillin, ampicillin sulbactam, azithromycin,
aztreonam, cefazolin, cefepime, cefiderocol, cefotaxime, ceftaroline, ceftazidime,
ceftazidime avibactam, ceftolozane, ceftriaxone, cefuroxime, cephalexin, ciprofloxacin,
clarithromycin, clindamycin, colistimethate, daptomycin, doxycycline, ertapenem, fluconazole,
gentamicin, imipenem cilastatin relebactam, levofloxacin, linezolid, meropenem,
meropenem vaborbactam, metronidazole, micafungin, moxifloxacin, nafcillin, oxacillin,
penicillin g, piperacillin, tobramycin, vancomycin, voriconazole, acyclovir, oseltamivir,
adenosine, amiodarone, atropine, bisoprolol, esmolol, metoprolol, labetalol, carvedilol, atenolol,
propranolol, sotalol, clevidipine, nicardipine, nitroglycerin, nitroprusside, digoxin, diltiazem,
verapamil, ivabradine, dobutamine, dopamine, norepinephrine, epinephrine, isoproterenol, milrinone,
vasopressin, phenylephrine, furosemide, bumetanide, torsemide, hydralazine, enalapril, lisinopril,
sacubitril, amlodipine, nifedipine,
propofol, midazolam, dexmedetomidine, etomidate, ketamine, fentanyl, remifentanil, sufentanil,
morphine, hydromorphone, rocuronium, vecuronium, cisatracurium, atracurium, pancuronium,
succinylcholine, sugammadex, neostigmine, bupivacaine, lidocaine, ropivacaine, sevoflurane,
isoflurane, droperidol, haloperidol, clonidine, dexamethasone,
ketorolac, ibuprofen, diclofenac, naproxen, celecoxib, acetaminophen, tramadol, oxycodone,
methadone, buprenorphine, meperidine, ketoprofen, meloxicam, piroxicam, indomethacin
""".replace("\n", " ").split(",") if t.strip()]

# ------------------------------------------------------------------ labels
def load_labels():
    out = {}
    for name in sorted(os.listdir("data")):
        if not re.match(r"^[A-Z]\.json$", name):
            continue
        d = json.load(open(os.path.join("data", name), encoding="utf-8"))
        for generic, v in d.items():
            routes = v.get("g") or []
            out[generic] = routes
    return out


LABELS = load_labels()

SECTION_NO = {
    "indications_and_usage": "1", "dosage_and_administration": "2", "contraindications": "4",
    "warnings": "5", "warnings_and_cautions": "5", "drug_interactions": "7", "pregnancy": "8.1",
    "nursing_mothers": "8.2", "geriatric_use": "8.5", "pediatric_use": "8.4",
    "use_in_specific_populations": "8", "labor_and_delivery": "8.2",
    "boxed_warning": "التحذير المحاط بإطار",
}

# k: (keyword regex, sections to look in, order, status, derived?)
CELLS = [
    ("pregnancy", r"pregnan", ["pregnancy", "use_in_specific_populations", "warnings_and_cautions", "warnings", "boxed_warning"], "section", 0),
    ("lactation", r"human milk|breast[- ]?feed|breastfeeding", None, "section", 0),
    ("g6pd", r"glucose-6-phosphate dehydrogenase|\bG6PD\b", None, "contra", 0),
    ("htn", r"hypertens", ["contraindications", "warnings_and_cautions", "warnings", "boxed_warning"], None, 0),
    ("dm", r"diabet|hypoglyc|hyperglyc", ["warnings_and_cautions", "warnings", "contraindications", "boxed_warning"], None, 1),
    ("asthma", r"asthma|bronchospastic|reactive airway|bronchial asthma", ["contraindications", "warnings_and_cautions", "warnings", "boxed_warning"], None, 1),
]
STATUS_OF_SECTION = {"contraindications": "contra", "warnings": "warn", "warnings_and_cautions": "warn",
                     "boxed_warning": "warn", "indications_and_usage": "indication",
                     "pregnancy": "section", "nursing_mothers": "section", "lactation": "section",
                     "use_in_specific_populations": "section"}


def clean(t):
    t = re.sub(r"\[\d+(?:\.\d+)?\]", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


def sentences(t):
    """Split on sentence ends and on numbered label headings, so a quote never starts
    mid-section with someone else's heading glued to it."""
    t = re.sub(r"(?<=\S)\s+(?=\d+(?:\.\d+)?\s+[A-Z][a-z])", ". ", t)
    parts = [x for x in re.split(r"(?<=[.;:])\s+", t) if x.strip()]
    out = []
    for part in parts:
        m = re.match(r"\s*\(?\s*(\d+(?:\.\d+)?)\s*\)?\s+", part)
        if m and len(part) > m.end() + 20:
            out.append(part[m.end():])
            out.append(part)
        else:
            out.append(part)
    return out


def pick(section_text, pattern, limit=340, reject=None):
    """The sentence that contains the keyword, verbatim, trimmed at a word boundary.

    Two rules keep the quote about the right thing: a fragment that is only a heading
    is joined to what follows it, and if the keyword sits far into a long fragment the
    quote starts at the sentence boundary nearest before it, so the row is not led by
    a different topic.
    """
    whole = clean(section_text)
    parts = sentences(whole)
    for i, sent in enumerate(parts):
        m = re.search(pattern, sent, re.I)
        if not m:
            continue
        if reject and re.search(reject, sent[: m.start()], re.I):
            continue
        if len(sent.strip()) < 40 and i + 1 < len(parts):
            sent = (sent.rstrip() + " " + parts[i + 1].lstrip()).strip()
            m = re.search(pattern, sent, re.I) or m
        if m.start() > 120:
            before = sent[: m.start()]
            cut = max(before.rfind(". "), before.rfind("; "))
            if cut > 0:
                sent = sent[cut + 2:]
        sent = re.sub(r"^\s*(?:\(\s*\d+(?:\.\d+)?\s*\)\s*[\u2022\u00b7\-\u2013]?\s*)+", "", sent)
        sent = re.sub(r"\(\s*\d+(?:\.\d+)?\s*\)", "", sent).strip()
        dup = re.match(r"^(.{3,44}?):\s*\1\b", sent)
        if dup:
            sent = sent[dup.end(1) + 1:].lstrip()
        head_only = re.match(r"^([A-Z][A-Za-z ]{3,40}):\s*(.*)$", sent)
        if head_only and head_only.group(2).startswith(head_only.group(1)):
            sent = head_only.group(2)
        if len(sent) < 70:
            # a heading on its own says too little: keep reading to the end of the next sentence
            at = whole.find(sent)
            if at >= 0:
                nxt = whole.find(". ", at + len(sent))
                if nxt > 0:
                    sent = whole[at: nxt + 1]
        if len(sent) > limit:
            head = sent[:limit]
            head = head[: max(head.rfind(", "), head.rfind("; "), head.rfind(" "))]
            sent = head.rstrip(" ,;:") + "…"
        return sent
    return None


def leading_no(text):
    m = re.match(r"\s*(\d+(?:\.\d+)?)\s+[A-Z]", text or "")
    return m.group(1) if m else None


def build_for(generic, routes):
    if not routes:
        return None
    route = routes[0]
    l = route.get("l") or {}
    if not l:
        return None
    cells = []
    for key, pattern, sections, status, derived in CELLS:
        if sections is None:
            order = ["contraindications", "warnings_and_cautions", "warnings", "boxed_warning",
                     "drug_interactions", "pregnancy", "nursing_mothers"]
        else:
            order = sections
        hit = None
        for sec in order:
            text = l.get(sec)
            if not text:
                continue
            q = pick(str(text), pattern, reject=(r"pulmonary\s*$" if key == "htn" else None))
            if q:
                hit = (sec, q)
                break
        if not hit and key == "lactation":
            # nothing about human milk: try the label's own lactation wording, never an
            # animal-reproduction sentence, and say nothing if that is all there is.
            for sec in order:
                text = l.get(sec)
                if not text:
                    continue
                for q in [pick(str(text), r"nursing mothers|lactation|excreted in")]:
                    if q and not re.search(r"\brats?\b|\bmice\b|\banimals?\b|pup|reproduction stud", q, re.I):
                        hit = (sec, q)
                        break
                if hit:
                    break
        if not hit:
            continue  # the label does not support this cell: leave it out
        sec, q = hit
        no = leading_no(str(l.get(sec))) or SECTION_NO.get(sec, "")
        cells.append({"k": key, "s": STATUS_OF_SECTION.get(sec, status), "sec": no, "q": q,
                      **({"der": 1} if derived and sec in ("warnings", "warnings_and_cautions", "boxed_warning") else {})})
    if not cells:
        return None
    eff = str(route.get("effective_time") or "")
    dt = "%s/%s/%s" % (eff[6:8], eff[4:6], eff[0:4]) if len(eff) == 8 else ""
    return {"r": 0, "dt": dt, "c": cells}


# ------------------------------------------------------------------ build
def main():
    payload, hidden, stats = {}, 0, []
    missing = [g for g in TARGETS if g not in LABELS]
    for g in TARGETS:
        if g not in LABELS:
            continue
        spec = build_for(g, LABELS[g])
        if not spec:
            continue
        payload[g] = spec
        got = {c["k"] for c in spec["c"]}
        hidden += 6 - len(got)
        stats.append((g, len(got), 6 - len(got)))
    print("targets listed: %d, present in data: %d, with a strip: %d" % (
        len(TARGETS), len(TARGETS) - len(missing), len(payload)))
    print("cells hidden as unsupported: %d" % hidden)
    if missing:
        print("not in data (skipped):", ", ".join(missing))
    for g, n, h in stats:
        print("  %-28s %d cells, %d hidden" % (g, n, h))
    data_js = "var SF_DATA=" + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";"
    if DRY:
        return
    idx = open("index.html", encoding="utf-8").read()
    old = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
    raw = open("app.%s.js" % old, encoding="utf-8").read()
    # replace the whole SF_DATA assignment
    start = raw.index("var SF_DATA=")
    i = raw.index("{", start)
    depth, j = 0, i
    while True:
        ch = raw[j]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                break
        elif ch == '"':
            j += 1
            while raw[j] != '"':
                if raw[j] == "\\":
                    j += 1
                j += 1
        j += 1
    end = raw.index(";", j) + 1
    new_raw = raw[:start] + data_js + raw[end:]
    assert "var SF_DATA=" in new_raw

    # ---- the strip itself: hide unsupported cells, no six-cell promise, no empty date
    old_note = ("ست خانات من نص النشرة نفسها. الرقم جنب كل خانة هو رقم القسم، "
                "واللي النشرة ما بتتكلمش عنه مكتوب «غير مذكور».")
    new_note = ("خانات من نص النشرة نفسها. الرقم جنب كل خانة هو رقم القسم. "
                "الخانة اللي النشرة ما بتتكلمش عنها مش موجودة هنا، بدل ما نحطّ فيها رقم من عندنا.")
    assert new_raw.count(old_note) == 2, "note anchor (dictionary + jsx)"
    en_old = '"Six cells, all from the label itself. The number beside each cell is its section, and a condition the label never addresses says so rather than being guessed."'
    en_new = ('"Cells taken from the label itself. The number beside each cell is its section. '
              'A condition the label never addresses is left out rather than filled in."')
    pair_old = '"%s":%s' % (old_note, en_old)
    pair_new = '"%s":%s' % (new_note, en_new)
    assert new_raw.count(pair_old) == 1, "dictionary pair anchor"
    new_raw = new_raw.replace(pair_old, pair_new)
    assert new_raw.count(old_note) == 1, "jsx note anchor"
    new_raw = new_raw.replace(old_note, new_note)
    old_loop = 'for(var i=0;i<data.c.length;i++){\n    var cell=data.c[i];'
    assert new_raw.count(old_loop) == 1, "cell loop anchor"
    new_raw = new_raw.replace(old_loop, 'for(var i=0;i<data.c.length;i++){\n    var cell=data.c[i];\n    if(!cell||cell.s==="none")continue;')
    old_foot = '(0,c.jsx)("b",{dir:"ltr",children:data.dt})'
    assert new_raw.count(old_foot) == 1, "footer date anchor"
    new_raw = new_raw.replace(old_foot, 'data.dt?(0,c.jsx)("b",{dir:"ltr",children:data.dt}):null')
    old_ret = 'return (0,c.jsxs)("section",{className:"sf",children:['
    assert new_raw.count(old_ret) == 1, "section return anchor"
    new_raw = new_raw.replace(old_ret, 'if(!rows.length)return null;\n  ' + old_ret)
    css = open("assets/app.css", encoding="utf-8").read()
    new_id = hashlib.sha256((new_raw + css).encode()).hexdigest()[:12]
    open("app.%s.js" % new_id, "w", encoding="utf-8").write(new_raw)
    open("/tmp/rollout_new_id", "w").write(new_id)
    print("new build id:", new_id)


if __name__ == "__main__":
    main()
