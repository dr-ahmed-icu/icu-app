# Backlog — دليل الدوا (ICU drug app)

Kept by the standing update task. A cycle fixes defects first, then adds one thing only if it is genuinely worth adding; a cycle that ends with no change is a fine outcome. Every number carries a named source, gaps are shown as gaps, and no change ships without the screens that already worked still working, in both languages, at 390px.

## Shipped

- **Build 5c81b22ed56c / a77ddf610288b / a77ddf610288** — the two drip calculators are one calculator. Opening «حاسبة التنقيط والمضخة» or «حاسبة التقطير من الكيس» now lands on a first question, «التركيز جاي منين؟», with two cards: **من الأمبولة** (ampoule concentration: drip rate or syringe pump) and **من الكيس** (amount in the bag and its volume: dose to rate, rate to dose). Each card opens the screen that existed before, unchanged; the drawer keeps one calculator entry instead of two; the old `infusion` route lands on the same first question. `a77ddf610288b` is a cache-key bump (the stylesheet for the first question had shipped without its cache key changing, so phones that had already loaded the app kept the old stylesheet and the cards rendered as run-together text); `5c81b22ed56c` fixes the header title on the old `infusion` route, which said «حاسبة التقطير من الكيس» above a screen asking which source. Two unreferenced bundles deleted in the same push.

- **Build 5f417869628b** — two ICU topic pages in the protocol screen, at his request. **ما قبل تسمم الحمل وتسمم الحمل** is new: cause, symptoms, severe features, HELLP, what it does to mother and baby, the magnesium toxicity ladder, blood-pressure treatment, magnesium loading and maintenance (IV and IM), the renal adjustment, the antidote, eclampsia seizure management, the explicit answer that magnesium is not sedation, delivery timing and aspirin prophylaxis. **الحالة الصرعية** is the same page extended in place, not duplicated: the stages by number, what it does to the patient, the investigations, and seven added steps (critical-care admission, ventilation targets, cEEG, maintenance therapy, weaning, super-refractory management). The protocol renderer gained an optional `sections` block and per-row source chips; nothing else in the app was touched. Every number carries its source and date: ACOG PB 222 (2020), the ACOG 2023 acute-hypertension and eclampsia algorithms, NICE NG133 (2019, updated 2023), WHO 2011, the magnesium label the app already carries, and JICS 2025 for status epilepticus.

- **Build c0ad6be7b2b0** — offline pack. Drug data now lives in its own cache keyed on the DATA version (`drug-data-<DATA_V>`) instead of the build cache, so an app update keeps every label already downloaded and only a data change replaces them. A «نزّل الكل» card on the content status screen downloads all 23 data files with a live count, and says what it did.
- **Build fb6e136a490c** — emergency strip rows with no matching label sentence now render with the app's honest line instead of vanishing (calcium gluconate was missing entirely).

- **Build a34ec89aecd8** — one count for Egyptian products. Every search entry now builds its product list with the same function the drug page uses (`egList`), and the result card counts the list it shows. Before: a trade name could show a different number from its own page.
- **Build f71026a07519 / 64bd30cf288b** — Egyptian trade names land on the real label. The active-ingredient-to-drug-key map resolved only against entries already loaded in memory, which are empty when the index table is built, so every salt kept its own key ("bisoprolol fumarate") and the card said "no label" while the label was there. It now resolves against the bundled index and re-resolves at search time. Same build: calculator drawer names match the screens they open, and the interaction screen states its gap up front (77 of 473 labels carry no interaction section, computed from data).
- **Build 99296927a97f** — emergency strip: the first number is the dose given first. Amiodarone's row led with the label's 24-hour total ("about 1000 mg over the first 24 hours") tagged "جرعة البداية"; it now leads with "First Rapid: 150 mg over the FIRST 10 minutes (15 mg/min)" and keeps the 24-hour figure underneath as a maintenance total.
- **Build de6359c1217c** — content status screen «اللي جوه واللي ناقص»: per section, how many of the drugs carry it, the newest label date among them, and which drugs are missing it. Computed at build time from `data/*.json` by `_patch/coverage_build.py` into `coverage.json`. Styles use a `cstat-` prefix because `cv-` belongs to the antibiotic map.
- **Build 86727382802a** — Arabic search aliases (terlipressin, ammonium chloride, levosimendan, pancuronium, domperidone) plus the four cards that render stored interactions, overdose, storage and description.

## Open, in order

1. **Design direction "ب"** on screens that still lack it (source as part of the design).
2. **Enteral nutrition** remaining feeds with manufacturer product files; then the **RRT/CRRT settings** section.
3. **Sedation/analgesia ladder**; **concentrated potassium protocol**.
4. Thrombolytics — handled by a separate task.

Settled and shipped 2026-12-24: the two drip calculators are one calculator that first asks ampoule or bag, then continues (build 5c81b22ed56c).

## Findings

- Label section coverage (computed, see the content status screen): indications 472/473, dosage 472/473, contraindications 460/473, description 455/473, overdosage 434/473, pregnancy 408/473, interactions 396/473, forms 310/473, warnings 308/473, specific populations 302/473, boxed warning 173/473, storage 156/473.
- `_patch/` holds the build scripts: `coverage_build.py` + `catalog_module.js` (content status), `fix_emergency.py`, `fix_eg_calc_inter.py`. Each reads the live bundle named in `index.html` and stamps a new one.
- The bundle mixes literal Arabic and `\uXXXX` escapes; patch anchors must try both forms and both hex cases.
