/* ===== Content status: what the app carries, what it lacks =====================
   Every number on this screen is computed at build time from data/*.json by
   _patch/coverage_build.py and written to coverage.json. Nothing here is a
   hand-written list, and the review date shown for a section is the newest label
   date among the drugs that carry it, never the build date. */
var CT_SECTIONS = [
  ["indications_and_usage", "المؤشرات", "Indications"],
  ["dosage_and_administration", "الجرعة", "Dosage"],
  ["dosage_forms_and_strengths", "الأشكال والتركيزات", "Dosage forms"],
  ["boxed_warning", "التحذير في إطار", "Boxed warning"],
  ["contraindications", "موانع الاستخدام", "Contraindications"],
  ["warnings_and_cautions", "التحذيرات", "Warnings"],
  ["drug_interactions", "التداخلات", "Drug interactions"],
  ["overdosage", "الجرعة الزائدة", "Overdosage"],
  ["use_in_specific_populations", "فئات معينة", "Specific populations"],
  ["pregnancy", "الحمل", "Pregnancy"],
  ["storage_and_handling", "التخزين", "Storage and handling"],
  ["description", "وصف الدوا", "Description"]
];
var CT_LANG = "ar";
var ctE = xn.createElement;
function ctT(ar, en) { return CT_LANG === "en" ? en : ar; }
function ctNum(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ","); }

function CatalogScreen() {
  var prefs = z0();
  CT_LANG = (prefs && prefs.lang === "en") ? "en" : "ar";
  var st = xn.useState({ state: "load", data: null, err: "" });
  var s = st[0], set = st[1];
  var op = xn.useState(""), open = op[0], setOpen = op[1];

  xn.useEffect(function () {
    var alive = true;
    fetch("./coverage.json", { cache: "no-cache" }).then(function (r) {
      if (!r.ok) throw new Error("HTTP " + r.status);
      return r.json();
    }).then(function (d) {
      if (alive) set({ state: "ok", data: d, err: "" });
    }).catch(function (e) {
      if (alive) set({ state: "err", data: null, err: String((e && e.message) || e) });
    });
    return function () { alive = false; };
  }, []);

  var head = ctE("div", { className: "cstat-head" },
    ctE("p", { className: "dr-hint" }, ctT(
      "الأرقام دي بتتحسب من ملفات البيانات نفسها وقت كل بناء، مش قائمة مكتوبة بإيد. وتاريخ آخر مراجعة لكل قسم هو أحدث تاريخ نشرة بين الأدوية اللي القسم ده موجود عندها.",
      "These figures are computed from the data files at build time, not a hand-written list. The review date for a section is the newest label date among the drugs that carry it.")));

  if (s.state === "load") {
    return ctE("div", { className: "cstat-wrap" }, head, ctE("p", { className: "dr-hint" }, ctT("بحسب…", "Loading…")));
  }
  if (s.state === "err") {
    return ctE("div", { className: "cstat-wrap" }, head,
      ctE("div", { className: "honest-note" }, ctT("مش قادر أقرا ملف الحالة (" + s.err + "). مفيش أرقام من غير الملف ده، ومش هخمّن.", "Could not read the status file (" + s.err + "). There are no numbers without it, and I will not guess.")));
  }

  var d = s.data;
  var total = d.drugs || 0;
  var byKey = {};
  (d.sections || []).forEach(function (x) { byKey[x.key] = x; });

  var rows = CT_SECTIONS.map(function (pair) {
    var k = pair[0], x = byKey[k] || { have: 0, missing: total, missingNames: [], newest: "" };
    var pct = total ? Math.round((x.have / total) * 100) : 0;
    var isOpen = open === k;
    var kids = [
      ctE("button", { type: "button", className: "cstat-row" + (isOpen ? " cstat-row-on" : ""), key: "r", onClick: function () { setOpen(isOpen ? "" : k); }, "aria-expanded": isOpen },
        ctE("span", { className: "cstat-k" }, ctT(pair[1], pair[2])),
        ctE("span", { className: "cstat-c" }, ctT(ctNum(x.have) + " من " + ctNum(total), ctNum(x.have) + " of " + ctNum(total))),
        ctE("span", { className: "cstat-bar", "aria-hidden": "true" }, ctE("span", { className: "cstat-fill", style: { width: pct + "%" } })),
        ctE("span", { className: "cstat-p" }, pct + "%"),
        ctE("span", { className: "cstat-d" }, x.newest ? ctT("آخر نشرة: ", "newest label: ") + x.newest : ctT("مفيش تاريخ", "no date")))
    ];
    if (isOpen) {
      var miss = x.missingNames || [];
      kids.push(ctE("div", { className: "cstat-miss", key: "m" },
        ctE("p", { className: "dr-hint" }, x.missing
          ? ctT("ناقص عند " + ctNum(x.missing) + " دوا" + (x.missing > miss.length ? " (أول " + miss.length + ")" : "") + ":", "Missing for " + ctNum(x.missing) + " drugs" + (x.missing > miss.length ? " (first " + miss.length + ")" : "") + ":")
          : ctT("الملف ده موجود لكل الأدوية في التطبيق.", "This section is present for every drug in the app.")),
        miss.length ? ctE("p", { className: "cstat-names", dir: "ltr" }, miss.join(" · ")) : null));
    }
    return ctE("div", { className: "cstat-item", key: k }, kids);
  });

  var dates = d.labelDates || {};
  var foot = ctE("div", { className: "cstat-foot" },
    ctE("p", { className: "dr-hint" }, ctT(
      "الأدوية: " + ctNum(total) + " · فيها تاريخ نشرة: " + ctNum(dates.dated || 0) +
      (dates.oldest ? " · أقدم تاريخ نشرة: " + dates.oldest : "") +
      (dates.newest ? " · أحدث تاريخ نشرة: " + dates.newest : ""),
      "Drugs: " + ctNum(total) + " · with a label date: " + ctNum(dates.dated || 0) +
      (dates.oldest ? " · oldest label: " + dates.oldest : "") +
      (dates.newest ? " · newest label: " + dates.newest : ""))),
    ctE("p", { className: "dr-hint" }, ctT(
      "القسم اللي مش موجود عند دوا معناه إن النشرة المحفوظة للدوا ده مفيهاش القسم ده. التطبيق بيسيبه فاضي بدل ما يخمّن، وصفحة الدوا نفسها بتقولك الناقص.",
      "A section missing for a drug means the stored label for that drug does not carry it. The app leaves it empty instead of guessing, and the drug page itself names what is missing.")));

  return ctE("div", { className: "cstat-wrap" }, head, ctE("div", { className: "cstat-list" }, rows), foot);
}
