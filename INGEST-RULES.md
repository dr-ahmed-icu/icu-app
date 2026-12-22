# Label ingest rules — read this before rebuilding `data/*.json`

These rules exist because of a real error: the tenecteplase entry was built from the
wrong openFDA document. TNKase has two label documents with the same effective date
(15/12/2025, Genentech). One is STEMI only; the other adds acute ischaemic stroke
(weight-based bolus, maximum 25 mg, within 3 hours). The ingest took the first one it
got back and the app then told doctors, in both languages, that tenecteplase has no
stroke indication.

## Rule 1 — pick by product, then by date, then by content

When openFDA returns more than one label document for a drug:

1. Keep only documents whose `openfda.brand_name` **and** `openfda.manufacturer_name`
   match the product this entry is meant to represent. A generic name matches many
   products: `epinephrine` returns a lidocaine injection, `naloxone` returns
   buprenorphine/naloxone tablets, `atropine` returns diphenhydramine/diphenoxylate
   combinations, `cefepime` returns ZAYNICH, `imipenem` returns RECARBRIO. None of those
   is a revision of the drug the app shows.
2. Among those, take the **newest `effective_time`**.
3. If two candidates share the newest date, take the document whose
   `indications_and_usage` text **contains the other's** — the superset. Do not take
   whichever came back first. openFDA does not guarantee result order.

## Rule 2 — one entry per product presentation

A drug entry may hold several groups (`g[]`), one per label document, for genuinely
different presentations of the same product (Activase vs Cathflo; vial vs premixed bag).
Do not add a second group for a document that merely supersedes the first — replace it.
The drug page shows `g[0]` as the default, so a superseded document left in `g[0]` is
what the doctor reads.

## Rule 3 — the date travels with the number

Every drug page prints the label date and the set id it came from. Every dose quoted in a
hand-written section card carries its label date and set id too. If a number cannot be
tied to a dated document, it does not go in.

## Rule 4 — bump the data version

`data/*.json` changes require bumping the data stamp in two places or returning phones
keep the cached copy:

- `sg="…"` in the app bundle (the `?v=` the app appends to every data fetch)
- `DATA_V` in `sw.js`

The stamp is the first 12 hex characters of a sha256 over every file in `data/`, name
then bytes, sorted by name.

## What this rule does not fix

Routine SPL revisions across manufacturers are not clinical changes. 302 of the 473
drugs have some newer document under the same brand name; on inspection almost all are
different products or dosage forms. The rule above is about picking the right document
for the product, not about chasing every newer date.
