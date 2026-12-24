# Backlog — دليل الدوا (ICU drug app)

Kept by the standing update task. A cycle fixes defects first, then adds one thing only if it is genuinely worth adding; a cycle that ends with no change is a fine outcome. Every number carries a named source, gaps are shown as gaps, and no change ships without the screens that already worked still working, in both languages, at 390px.

## Shipped

- **Build a34ec89aecd8** — one count for Egyptian products. Every search entry now builds its product list with the same function the drug page uses (`egList`), and the result card counts the list it shows. Before: a trade name could show a different number from its own page.
- **Build f71026a07519 / 64bd30cf288b** — Egyptian trade names land on the real label. The active-ingredient-to-drug-key map resolved only against entries already loaded in memory, which are empty when the index table is built, so every salt kept its own key ("bisoprolol fumarate") and the card said "no label" while the label was there. It now resolves against the bundled index and re-resolves at search time. Same build: calculator drawer names match the screens they open, and the interaction screen states its gap up front (77 of 473 labels carry no interaction section, computed from data).
- **Build 99296927a97f** — emergency strip: the first number is the dose given first. Amiodarone's row led with the label's 24-hour total ("about 1000 mg over the first 24 hours") tagged "جرعة البداية"; it now leads with "First Rapid: 150 mg over the FIRST 10 minutes (15 mg/min)" and keeps the 24-hour figure underneath as a maintenance total.
- **Build de6359c1217c** — content status screen «اللي جوه واللي ناقص»: per section, how many of the drugs carry it, the newest label date among them, and which drugs are missing it. Computed at build time from `data/*.json` by `_patch/coverage_build.py` into `coverage.json`. Styles use a `cstat-` prefix because `cv-` belongs to the antibiotic map.
- **Build 86727382802a** — Arabic search aliases (terlipressin, ammonium chloride, levosimendan, pancuronium, domperidone) plus the four cards that render stored interactions, overdose, storage and description.

## Open, in order

1. **Offline pack**: a local snapshot of the Egyptian index plus a «نزّل الكل» button in a store keyed on the data version, so a new build stops wiping what he downloaded.
2. **Merge decision**: «حاسبة التنقيط والمضخة» (ampoule + pump) and «حاسبة التقطير من الكيس» (bag concentration) overlap. Merging is a design decision, not a rename; needs his answer.
3. **Emergency strip rows with no match**: calcium gluconate does not appear at all because no sentence in its stored label matches the row's pattern. The row should say so instead of vanishing.
4. **Design direction "ب"** on screens that still lack it (source as part of the design).
5. **Enteral nutrition** remaining feeds with manufacturer product files; then the **RRT/CRRT settings** section.
6. **Sedation/analgesia ladder**; **concentrated potassium protocol**.
7. Thrombolytics — handled by a separate task.

## Findings

- Label section coverage (computed, see the content status screen): indications 472/473, dosage 472/473, contraindications 460/473, description 455/473, overdosage 434/473, pregnancy 408/473, interactions 396/473, forms 310/473, warnings 308/473, specific populations 302/473, boxed warning 173/473, storage 156/473.
- `_patch/` holds the build scripts: `coverage_build.py` + `catalog_module.js` (content status), `fix_emergency.py`, `fix_eg_calc_inter.py`. Each reads the live bundle named in `index.html` and stamps a new one.
- The bundle mixes literal Arabic and `\uXXXX` escapes; patch anchors must try both forms and both hex cases.
