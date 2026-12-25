#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Roll the safety strip out to the drugs where its six conditions matter.

For every target drug this derives each cell mechanically from that drug's own FDA
label: the sentence that contains the condition's keyword, kept verbatim, with the
label section it came from. A condition the label does not mention is left out
entirely, so the strip never prints «غير مذكور».

Nothing here writes a dose or a threshold: a cell is a quote and its section number.
"""
import hashlib
import json
import os
import re
import sys

ROOT = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
os.chdir(ROOT)
DRY = "--dry" in sys.argv
log = []

# Antibiotics and antifungals/antivirals used in ICU, cardiac drugs, anaesthesia and
# sedation, analgesics. Only names that exist in data/ survive.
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

SECTION_NO = {
    "indications_and_usage": "1", "dosage_and_administration": "2", "contraindications": "4",
    "warnings": "5", "warnings_and_cautions": "5", "drug_interactions": "7", "pregnancy": "8.1",
    "nursing_mothers": "8.2", "geriatric_use": "8.5", "pediatric_use": "8.4",
    "use_in_specific_populations": "8", "labor_and_delivery": "8.2",
    "boxed_warning": "التحذير المحاط بإطار",
}
STATUS_OF_SECTION = {"contraindications": "contra", "warnings": "warn",
                     "warnings_and_cautions": "warn", "boxed_warning": "warn",
                     "indications_and_usage": "indication", "pregnancy": "section",
                     "nursing_mothers": "section", "lactation": "section",
                     "use_in_specific_populations": "section"}

# key, keyword, sections in order (None = the broad order), default status, derived?
CELLS = [
    ("pregnancy", r"pregnan",
     ["pregnancy", "use_in_specific_populations", "warnings_and_cautions", "warnings", "boxed_warning"],
     "section", 0),
    ("lactation", r"human milk|breast[- ]?feed|breastfeeding", None, "section", 0),
    ("g6pd", r"glucose-6-phosphate dehydrogenase|\bG6PD\b", None, "contra", 0),
    ("htn", r"hypertens", ["contraindications", "warnings_and_cautions", "warnings", "boxed_warning"],
     None, 0),
    ("dm", r"diabet|hypoglyc|hyperglyc",
     ["warnings_and_cautions", "warnings", "contraindications", "boxed_warning"], None, 1),
    ("asthma", r"asthma|bronchospastic|reactive airway|bronchial asthma",
     ["contraindications", "warnings_and_cautions", "warnings", "boxed_warning"], None, 1),
]
BROAD = ["contraindications", "warnings_and_cautions", "warnings", "boxed_warning",
         "drug_interactions", "pregnancy", "nursing_mothers"]


def load_labels():
    out = {}
    for name in sorted(os.listdir("data")):
        if not re.match(r"^[A-Z]\.json$", name):
            continue
        d = json.load(open(os.path.join("data", name), encoding="utf-8"))
        for generic, v in d.items():
            out[generic] = v.get("g") or []
    return out


LABELS = load_labels()


def clean(t):
    t = re.sub(r"\[\d+(?:\.\d+)?\]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def sentences(t):
    """Split on sentence ends and before numbered label headings, so a quote never
    starts with someone else's heading glued to it."""
    t = re.sub(r"(?<=\S)\s+(?=\d+(?:\.\d+)?\s+[A-Z][a-z])", ". ", t)
    parts = [x for x in re.split(r"(?<=[.;:])\s+", t) if x.strip()]
    out = []
    for part in parts:
        m = re.match(r"\s*\(?\s*(\d+(?:\.\d+)?)\s*\)?\s+", part)
        if m and len(part) > m.end() + 20:
            out.append(part[m.end():])
        out.append(part)
    return out


def pick(text, pattern, limit=340, reject=None):
    """The sentence that contains the keyword, verbatim.

    A fragment that is only a heading reads on to the end of the next sentence; a
    keyword far into a long fragment starts the quote at the nearest boundary before
    it, so the row is not led by a different topic.
    """
    whole = clean(text)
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
        if len(sent) < 70:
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
        order = sections if sections is not None else BROAD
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
            # nothing about human milk: the label's own lactation wording, never an
            # animal-reproduction sentence, and nothing at all if that is all there is
            for sec in order:
                text = l.get(sec)
                if not text:
                    continue
                q = pick(str(text), r"nursing mothers|lactation|excreted in")
                if q and not re.search(r"\brats?\b|\bmice\b|\banimals?\b|pup|reproduction stud", q, re.I):
                    hit = (sec, q)
                    break
            if hit:
                pass
        if not hit:
            continue  # the label does not support this cell: leave it out
        sec, q = hit
        no = leading_no(str(l.get(sec))) or SECTION_NO.get(sec, "")
        cell = {"k": key, "s": STATUS_OF_SECTION.get(sec, status), "sec": no, "q": q}
        if derived and sec in ("warnings", "warnings_and_cautions", "boxed_warning"):
            cell["der"] = 1
        cells.append(cell)
    if not cells:
        return None
    eff = str(route.get("effective_time") or "")
    dt = "%s/%s/%s" % (eff[6:8], eff[4:6], eff[0:4]) if len(eff) == 8 else ""
    return {"r": 0, "dt": dt, "c": cells}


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
        got = len(spec["c"])
        hidden += 6 - got
        stats.append((g, got, 6 - got))
    print("targets listed: %d, present in data: %d, with a strip: %d" % (
        len(TARGETS), len(TARGETS) - len(missing), len(payload)))
    print("cells hidden as unsupported: %d of %d" % (hidden, 6 * len(payload)))
    if missing:
        print("not in data (skipped):", ", ".join(missing))
    for g, n, h in stats:
        print("  %-28s %d cells, %d hidden" % (g, n, h))
    if DRY:
        return

    data_js = "var SF_DATA=" + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";"
    idx = open("index.html", encoding="utf-8").read()
    old = re.search(r"app\.([0-9a-f]{12})\.js\?v=", idx).group(1)
    raw = open("app.%s.js" % old, encoding="utf-8").read()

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

    # ---- the strip itself: no six-cell promise, no empty date, no unsupported row
    old_note = ("ست خانات من نص النشرة نفسها. الرقم جنب كل خانة هو رقم القسم، "
                "واللي النشرة ما بتتكلمش عنه مكتوب «غير مذكور».")
    new_note = ("خانات من نص النشرة نفسها. الرقم جنب كل خانة هو رقم القسم. "
                "الخانة اللي النشرة ما بتتكلمش عنها مش موجودة هنا، بدل ما نحطّ فيها رقم من عندنا.")
    en_old = ('"Six cells, all from the label itself. The number beside each cell is its section, '
              'and a condition the label never addresses says so rather than being guessed."')
    en_new = ('"Cells taken from the label itself. The number beside each cell is its section. '
              'A condition the label never addresses is left out rather than filled in."')
    pair_old = '"%s":%s' % (old_note, en_old)
    pair_new = '"%s":%s' % (new_note, en_new)
    if new_raw.count(pair_old) == 1:
        new_raw = new_raw.replace(pair_old, pair_new)
        assert new_raw.count(old_note) == 1, "jsx note anchor"
        new_raw = new_raw.replace(old_note, new_note)
    else:
        log.append("note already carries the new wording")

    def once(before, after, label):
        nonlocal new_raw
        if after in new_raw and before not in new_raw:
            log.append("already patched: " + label)
            return
        assert new_raw.count(before) == 1, "anchor: " + label
        new_raw = new_raw.replace(before, after)

    once('for(var i=0;i<data.c.length;i++){\n    var cell=data.c[i];',
         'for(var i=0;i<data.c.length;i++){\n    var cell=data.c[i];\n    if(!cell||cell.s==="none")continue;',
         "skip unsupported cells")
    once('(0,c.jsx)("b",{dir:"ltr",children:data.dt})',
         'data.dt?(0,c.jsx)("b",{dir:"ltr",children:data.dt}):null', "empty label date")
    once('return (0,c.jsxs)("section",{className:"sf",children:[',
         'if(!rows.length)return null;\n  return (0,c.jsxs)("section",{className:"sf",children:[',
         "no strip when nothing is supported")

    css = open("assets/app.css", encoding="utf-8").read()
    new_id = hashlib.sha256((new_raw + css).encode()).hexdigest()[:12]
    open("app.%s.js" % new_id, "w", encoding="utf-8").write(new_raw)
    open("/tmp/rollout_new_id", "w").write(new_id)
    print("new build id:", new_id)


if __name__ == "__main__":
    main()
