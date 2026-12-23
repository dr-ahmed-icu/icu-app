/* ===== Shift cards: SBAR handover, daily rounds, FAST HUGS BID =====
   One screen with three cards, one field style, one build button. Everything typed stays on
   the device (localStorage), nothing is sent anywhere. The built card is a clean sheet meant
   to be screenshotted or printed, and it carries its own sources at the bottom. */
var SH_KEY = "drug-ref-shift-v1";
function shLoad() { try { var o = JSON.parse(localStorage.getItem(SH_KEY) || "{}"); return (o && typeof o === "object") ? o : {}; } catch (e) { return {}; } }
function shPut(o) { try { localStorage.setItem(SH_KEY, JSON.stringify(o)); } catch (e) {} }
/* prLang() reads the prefs store through a hook, so it is read once per render in
   ShiftScreen and kept here; every label then reads this instead of calling a hook. */
var SH_LANG = "ar";
function shT(ar, en) { return SH_LANG === "en" ? en : ar; }
function shStr(v) { return (v === null || v === undefined) ? "" : String(v); }

/* ---- the three cards: same shape, so one renderer draws all of them ---- */
var SH_SRC_HUGS = [
  { ar: "فنسنت ج.-ل. «Give your patient a fast hug (at least) once a day». Crit Care Med 2005;33(6):1225-1229. doi:10.1097/01.CCM.0000165962.16682.46",
    en: "Vincent JL. Give your patient a fast hug (at least) once a day. Crit Care Med 2005;33(6):1225-1229. doi:10.1097/01.CCM.0000165962.16682.46" },
  { ar: "فنسنت و.ر. الثالث، هاتون ك.و. «Critically ill patients need FAST HUGS BID (an updated mnemonic)». Crit Care Med 2009;37(7):2326-2327. PMID 19535943",
    en: "Vincent WR 3rd, Hatton KW. Critically ill patients need \"FAST HUGS BID\" (an updated mnemonic). Crit Care Med 2009;37(7):2326-2327. PMID 19535943" },
  { ar: "كلومباس م. وآخرون. وقاية الالتهاب الرئوي المرتبط بالمنفسة، تحديث 2022. Infect Control Hosp Epidemiol 2022;43(6):687-713. doi:10.1017/ice.2022.88 — رفع رأس السرير 30–45° (درجة الدليل: منخفضة)",
    en: "Klompas M, et al. Strategies to prevent ventilator-associated pneumonia, 2022 update. Infect Control Hosp Epidemiol 2022;43(6):687-713. doi:10.1017/ice.2022.88 — elevate the head of the bed to 30-45 degrees (quality of evidence: LOW)" },
  { ar: "إيفانز ل. وآخرون. حملة النجاة من الإنتان 2021. Intensive Care Med 2021;47:1181-1247. doi:10.1007/s00134-021-06506-y — هدف سكر الدم العلوي 180 مجم/دل",
    en: "Evans L, et al. Surviving Sepsis Campaign 2021. Intensive Care Med 2021;47:1181-1247. doi:10.1007/s00134-021-06506-y — upper blood glucose target 180 mg/dL" }
];
var SH_SRC_SBAR = [
  { ar: "معهد تحسين الرعاية الصحية (IHI). أداة SBAR: الموقف-الخلفية-التقييم-التوصية. ihi.org/resources/tools/sbar-tool-situation-background-assessment-recommendation (اتفتحت 23 ديسمبر 2026)",
    en: "Institute for Healthcare Improvement. SBAR Tool: Situation-Background-Assessment-Recommendation. ihi.org/resources/tools/sbar-tool-situation-background-assessment-recommendation (opened 23 December 2026)" },
  { ar: "ليونارد م.، جراهام س.، بوناكوم د. «The human factor: effective teamwork and communication in providing safe care». Qual Saf Health Care 2004;13(Suppl 1):i85-i90. doi:10.1136/qshc.2004.010074",
    en: "Leonard M, Graham S, Bonacum D. The human factor: the critical importance of effective teamwork and communication in providing safe care. Qual Saf Health Care 2004;13(Suppl 1):i85-i90. doi:10.1136/qshc.2004.010074" }
];
var SH_SRC_ROUNDS = [
  { ar: "الترتيب جهازًا جهازًا هو هيكل عمل، مش بروتوكول علاج، ومفيش فيه جرعات. أي رقم أو قرار دوائي في التطبيق ده له صفحته ومصدره.",
    en: "The system-by-system order is a working structure, not a treatment protocol, and it carries no doses. Any number or drug decision in this app has its own page and its own source." },
  { ar: "بنود FAST HUGS BID اللي تحت الكارت ليها مصادرها في تبويب FAST HUGS BID.",
    en: "The FAST HUGS BID items under the card carry their sources on the FAST HUGS BID tab." }
];

var SH_CARDS = [];
SH_CARDS.push(
  {
    id: "sbar",
    tab: { ar: "هاندوفر SBAR", en: "SBAR handover" },
    title: { ar: "تسليم المريض — SBAR", en: "Patient handover — SBAR" },
    intro: { ar: "املأ اللي تعرفه بس. اللي تسيبه فاضي مش بيظهر على الكارت، فالكارت بيطلع على قد اللي عندك.", en: "Fill only what you know. Blank fields are left off the card, so the card comes out the size of what you have." },
    head: [
      { k: "bed", t: { ar: "المريض / السرير", en: "Patient / bed" }, ph: { ar: "سرير 7 · م.أ", en: "Bed 7 · M.A" }, w: 2 },
      { k: "day", t: { ar: "يوم العناية", en: "ICU day" }, ph: { ar: "3", en: "3" }, w: 1 },
      { k: "when", t: { ar: "التاريخ والوقت", en: "Date & time" }, ph: { ar: "23/12 · 08:00", en: "23/12 · 08:00" }, w: 2 }
    ],
    blocks: [
      { k: "S", t: { ar: "S — الموقف", en: "S — Situation" }, fields: [
        { k: "sit", t: { ar: "المشكلة دلوقتي", en: "The problem right now" }, ph: { ar: "مثال: هبوط ضغط بعد الشفط، محتاج تقييم", en: "e.g. hypotension after suctioning, needs review" }, type: "area" },
        { k: "status", t: { ar: "حالة المريض", en: "Patient status" }, type: "chips", opts: [
          { v: "stable", ar: "مستقر", en: "Stable" },
          { v: "watch", ar: "يحتاج متابعة", en: "Needs watching" },
          { v: "unstable", ar: "غير مستقر", en: "Unstable" } ] },
        { k: "vitals", t: { ar: "العلامات الحيوية", en: "Vital signs" }, type: "vitals", cols: [
          { k: "hr", ar: "النبض", en: "HR" }, { k: "bp", ar: "الضغط", en: "BP" },
          { k: "spo2", ar: "SpO2", en: "SpO2" }, { k: "rr", ar: "التنفس", en: "RR" },
          { k: "temp", ar: "الحرارة", en: "Temp" }, { k: "rass", ar: "RASS/GCS", en: "RASS/GCS" } ] }
      ] },
      { k: "B", t: { ar: "B — الخلفية", en: "B — Background" }, fields: [
        { k: "dx", t: { ar: "التشخيص عند الدخول", en: "Admission diagnosis" }, ph: { ar: "صدمة إنتانية · التهاب رئوي", en: "Septic shock · pneumonia" }, type: "text" },
        { k: "hx", t: { ar: "تاريخ مهم", en: "Relevant history" }, ph: { ar: "اللي يغيّر القرار النهاردة بس", en: "Only what changes a decision today" }, type: "area" },
        { k: "meds", t: { ar: "أدوية مهمة وحساسية", en: "Key drugs and allergies" }, ph: { ar: "المضاد · الفازوبريسر · الحساسية", en: "Antibiotic · vasopressor · allergies" }, type: "area" },
        { k: "lines", t: { ar: "الخطوط والأجهزة", en: "Lines and devices" }, ph: { ar: "سنترال · شرياني · بول · أنبوبة حنجرية · درنقة", en: "CVC · arterial · urinary · ETT · drain" }, type: "area" },
        { k: "labs", t: { ar: "آخر تحاليل أو أشعة مهمة", en: "Latest key labs or imaging" }, ph: { ar: "اللي بيتغير بيه القرار، بالتاريخ", en: "The ones that change the plan, with the date" }, type: "area" }
      ] },
      { k: "A", t: { ar: "A — التقييم", en: "A — Assessment" }, fields: [
        { k: "assess", t: { ar: "التقييم", en: "Assessment" }, ph: { ar: "المشكلة الفعالة والتشخيص الحالي", en: "The active problem and the working diagnosis" }, type: "area" },
        { k: "trend", t: { ar: "الاتجاه", en: "Trend" }, type: "chips", opts: [
          { v: "better", ar: "بيتحسن", en: "Improving" },
          { v: "flat", ar: "ثابت", en: "Static" },
          { v: "worse", ar: "بيتدهور", en: "Deteriorating" } ] },
        { k: "risk", t: { ar: "أهم المخاطر دلوقتي", en: "Biggest risks right now" }, ph: { ar: "مجرى هوائي · إنتان · نزيف · كلى", en: "Airway · sepsis · bleeding · renal" }, type: "area" },
        { k: "limits", t: { ar: "قيود العلاج / حالة الكود", en: "Treatment limits / code status" }, ph: { ar: "اتكلمت مع الأهل · كود كامل · DNR", en: "Discussed with family · full code · DNR" }, type: "text" }
      ] },
      { k: "R", t: { ar: "R — التوصية", en: "R — Recommendation" }, fields: [
        { k: "plan", t: { ar: "المطلوب من الفريق اللي جاي", en: "What the next team should do" }, ph: { ar: "أوامر واضحة، مش «يتابع»", en: "Specific orders, not \"keep an eye\"" }, type: "area" },
        { k: "watch", t: { ar: "متابعة مخصوصة وإمتى نعيد التقييم", en: "Specific monitoring and when to reassess" }, ph: { ar: "غازات دم بعد ساعتين · بول كل ساعة", en: "ABG in 2 hours · hourly urine" }, type: "area" },
        { k: "call", t: { ar: "اتصل بي لو", en: "Call me if" }, ph: { ar: "الضغط أقل من 90 · البول أقل من 0.5 مل/كجم/ساعة", en: "SBP below 90 · urine under 0.5 mL/kg/h" }, type: "text" }
      ] }
    ],
    src: SH_SRC_SBAR
  }
);

SH_CARDS.push({
  id: "rounds",
  tab: { ar: "راوند يومي", en: "Daily rounds" },
  title: { ar: "الراوند اليومي — من فوق لتحت", en: "Daily rounds — system by system" },
  intro: { ar: "من فوق لتحت: الأجهزة الأولى، وبعدهم خطة اليوم. وكل جهاز اكتب فيه اللي اتغير، مش الوضع كله.", en: "Top to bottom: the systems first, then today's plan. Under each system write what changed, not the whole state." },
  head: [
    { k: "bed", t: { ar: "المريض / السرير", en: "Patient / bed" }, ph: { ar: "سرير 7 · م.أ", en: "Bed 7 · M.A" }, w: 2 },
    { k: "day", t: { ar: "يوم العناية", en: "ICU day" }, ph: { ar: "3", en: "3" }, w: 1 },
    { k: "when", t: { ar: "التاريخ", en: "Date" }, ph: { ar: "23/12", en: "23/12" }, w: 2 },
    { k: "dx", t: { ar: "التشخيص الرئيسي", en: "Main diagnosis" }, ph: { ar: "صدمة إنتانية · التهاب رئوي", en: "Septic shock · pneumonia" }, w: 3 }
  ],
  blocks: [
    { k: "resp", t: { ar: "التنفس", en: "Respiratory" }, fields: [
      { k: "resp", t: { ar: "المنفسة والغازات", en: "Ventilator and gases" }, ph: { ar: "الوضع والإعدادات · FiO2/PEEP · SpO2 وABG · P/F · الإفرازات · جاهز لـ SBT؟", en: "Mode and settings · FiO2/PEEP · SpO2 and ABG · P/F · secretions · SBT ready?" }, type: "area" } ] },
    { k: "cv", t: { ar: "الدورة الدموية", en: "Cardiovascular" }, fields: [
      { k: "cv", t: { ar: "الضغط والتروية", en: "Pressure and perfusion" }, ph: { ar: "النبض والضغط · الفازوبريسر وجرعته · التروية واللاكتات · البول", en: "HR and BP · vasopressor and its dose · perfusion and lactate · urine" }, type: "area" } ] },
    { k: "neuro", t: { ar: "الجهاز العصبي", en: "Neurological" }, fields: [
      { k: "neuro", t: { ar: "الوعي والتهدئة", en: "Consciousness and sedation" }, ph: { ar: "GCS · RASS · الحدقات · التهدئة الحالية · CAM-ICU", en: "GCS · RASS · pupils · current sedation · CAM-ICU" }, type: "area" } ] },
    { k: "renal", t: { ar: "الكلى والسوائل", en: "Renal and fluids" }, fields: [
      { k: "renal", t: { ar: "البول والميزان", en: "Urine and balance" }, ph: { ar: "بول 24 ساعة · الميزان · الكرياتينين · الكهارل", en: "24-hour urine · balance · creatinine · electrolytes" }, type: "area" } ] },
    { k: "gi", t: { ar: "الهضم والتغذية", en: "Gut and nutrition" }, fields: [
      { k: "gi", t: { ar: "التغذية والبطن", en: "Feeding and abdomen" }, ph: { ar: "الطريق والمعدل والهدف · التحمل · البطن · الكبد", en: "Route, rate and target · tolerance · abdomen · liver" }, type: "area" } ] },
    { k: "heme", t: { ar: "الدم والتخثر", en: "Haematology" }, fields: [
      { k: "heme", t: { ar: "الأنيميا والتخثر", en: "Anaemia and clotting" }, ph: { ar: "Hb · الصفائح · التخثر · وقاية الجلطات", en: "Hb · platelets · coagulation · thromboprophylaxis" }, type: "area" } ] },
    { k: "id", t: { ar: "العدوى والمضادات", en: "Infection and antibiotics" }, fields: [
      { k: "id", t: { ar: "العدوى والمضاد", en: "Infection and antibiotic" }, ph: { ar: "الحرارة وWBC · المزارع · يوم المضاد · تنزيل أو تضييق؟", en: "Temperature and WBC · cultures · antibiotic day · de-escalate or narrow?" }, type: "area" } ] },
    { k: "lines", t: { ar: "الخطوط والأجهزة", en: "Lines and devices" }, fields: [
      { k: "lines", t: { ar: "كل خط: محتاجينه؟", en: "Every line: still needed?" }, ph: { ar: "سنترال · شرياني · بول · درنقة · مكان القسطرة والجلد", en: "CVC · arterial · urinary · drain · catheter site and skin" }, type: "area" } ] },
    { k: "plan", t: { ar: "خطة اليوم", en: "Today's plan" }, fields: [
      { k: "plan", t: { ar: "الخطة", en: "The plan" }, ph: { ar: "اللي هيتعمل النهاردة، بالترتيب", en: "What gets done today, in order" }, type: "area", rows: 4 } ] },
    { k: "goals", t: { ar: "هدف نهاية اليوم", en: "End-of-day goal" }, fields: [
      { k: "goals", t: { ar: "الهدف والمطلوب", en: "Goal and asks" }, ph: { ar: "استشارة · أشعة · كلام مع الأهل · فطام", en: "Consult · imaging · family update · weaning" }, type: "area" } ] }
  ],
  src: SH_SRC_ROUNDS
});

SH_CARDS.push({
  id: "hugs",
  tab: { ar: "FAST HUGS BID", en: "FAST HUGS BID" },
  title: { ar: "FAST HUGS BID — كل مريض، كل يوم", en: "FAST HUGS BID — every patient, every day" },
  intro: { ar: "علّم على البند لما يبقى اتعمل، واكتب جنبه اللي يخص المريض ده. اللي تكتبه هو اللي يظهر على الكارت.", en: "Tick an item when it is done, and write beside it what applies to this patient. What you write is what the card shows." },
  head: [
    { k: "bed", t: { ar: "المريض / السرير", en: "Patient / bed" }, ph: { ar: "سرير 7 · م.أ", en: "Bed 7 · M.A" }, w: 2 },
    { k: "day", t: { ar: "يوم العناية", en: "ICU day" }, ph: { ar: "3", en: "3" }, w: 1 },
    { k: "when", t: { ar: "التاريخ", en: "Date" }, ph: { ar: "23/12", en: "23/12" }, w: 2 }
  ],
  blocks: [
    { k: "hugs", t: { ar: "البنود", en: "The items" }, fields: [
      { k: "F", type: "check", letter: "F", t: { ar: "التغذية", en: "Feeding" },
        g: { ar: "الطريق (NG/OG) والمعدل والهدف، والتحمل. التغذية المعوية تبدأ بدري لو مفيش مانع.", en: "Route (NG/OG), rate and target, and tolerance. Enteral feeding starts early when nothing blocks it." } },
      { k: "A", type: "check", letter: "A", t: { ar: "التسكين", en: "Analgesia" },
        g: { ar: "قيّم الألم بمقياس مناسب (NRS لو بيتكلم، CPOT أو BPS لو مش بيتكلم)، وسجّل الدوا والاستجابة.", en: "Score pain with a suitable tool (NRS if talking, CPOT or BPS if not), and record the drug and the response." } },
      { k: "S", type: "check", letter: "S", t: { ar: "التهدئة", en: "Sedation" },
        g: { ar: "حدد هدف RASS وراجع الجرعة كل يوم؛ التهدئة الخفيفة هي الأصل إلا لو فيه سبب واضح للعميق.", en: "Set a RASS target and review the dose daily; light sedation is the default unless there is a clear reason for deep." } },
      { k: "T", type: "check", letter: "T", t: { ar: "وقاية الجلطات", en: "Thromboprophylaxis" },
        g: { ar: "دوا أو وسيلة ميكانيكية، حسب خطورة النزيف ووظيفة الكلى، ويتسجل سبب الامتناع لو فيه.", en: "Drug or mechanical, according to bleeding risk and renal function, and record the reason if withheld." } },
      { k: "H", type: "check", letter: "H", t: { ar: "رفع رأس السرير", en: "Head of bed" },
        g: { ar: "30–45 درجة (درجة الدليل منخفضة، لكنها ممارسة أساسية)، وأقل لو فيه مانع طبي.", en: "30-45 degrees (low quality of evidence, but an essential practice), lower only if medically contraindicated." } },
      { k: "U", type: "check", letter: "U", t: { ar: "وقاية المعدة", en: "Ulcer prophylaxis" },
        g: { ar: "لها دواعي (تنفس صناعي، اضطراب تخثر، نزيف سابق)، وتراجع كل يوم مش تتكرر لوحدها.", en: "It has indications (ventilation, coagulopathy, previous bleeding) and is reviewed daily rather than continued on its own." } },
      { k: "G", type: "check", letter: "G", t: { ar: "ضبط السكر", en: "Glucose control" },
        g: { ar: "قياس منظم، وهدف سكر الدم العلوي 180 مجم/دل حسب SSC 2021، وتجنّب الهبوط.", en: "Regular checks, an upper glucose target of 180 mg/dL per SSC 2021, and avoiding hypoglycaemia." } },
      { k: "S2", type: "check", letter: "S", t: { ar: "محاولة تنفس تلقائي", en: "Spontaneous breathing trial" },
        g: { ar: "كل يوم: هل السبب اتحل؟ هل الأكسجين وPEEP مناسبين؟ هل المريض صاحي ومستقر؟", en: "Every day: is the cause resolved, are oxygen and PEEP acceptable, is the patient awake and stable?" } },
      { k: "B", type: "check", letter: "B", t: { ar: "الأمعاء", en: "Bowel regimen" },
        g: { ar: "الإمساك متوقع مع الأفيونات؛ ملين حسب البروتوكول، وتقييم التحمل.", en: "Constipation is expected with opioids; a laxative per protocol, and a tolerance check." } },
      { k: "I", type: "check", letter: "I", t: { ar: "الخطوط والقساطر", en: "Indwelling devices" },
        g: { ar: "كل خط وقسطرة: محتاجينه النهاردة؟ شيل اللي مش لازم — وقاية CLABSI وCAUTI.", en: "Every line and catheter: is it needed today? Remove what is not, for CLABSI and CAUTI prevention." } },
      { k: "D", type: "check", letter: "D", t: { ar: "تنزيل المضاد", en: "De-escalation" },
        g: { ar: "راجع المضاد يوم 3–5 على المزرعة: ضيّق أو وقّف. وراجع كل الأدوية للكلى والتداخل.", en: "Review the antibiotic on day 3-5 against cultures: narrow or stop. Review every drug for renal dose and interactions." } }
    ] },
    { k: "extra", t: { ar: "زيادة على الحروف", en: "Beyond the letters" }, fields: [
      { k: "M", type: "check", letter: "M", t: { ar: "الحركة", en: "Mobilisation" },
        g: { ar: "درجة الحركة أو العلاج الطبيعي النهاردة، والجلد والمراتب.", en: "Today's mobility level or physiotherapy, and skin and pressure areas." } },
      { k: "Fam", type: "check", letter: "ع", t: { ar: "كلام مع الأهل", en: "Family" },
        g: { ar: "تحديث يومي للأهل، والخطة اللي اتكلمتوا فيها.", en: "A daily update to the family, and the plan you agreed." } }
    ] }
  ],
  src: SH_SRC_HUGS
});

/* ---- reading and writing one card's values ---- */
function shCardData(state, id) { var d = state.data && state.data[id]; return (d && typeof d === "object") ? d : {}; }
function shVal(state, id, k) { var f = shCardData(state, id).f || {}; return shStr(f[k]); }
function shTickOf(state, id, k) { var t = shCardData(state, id).t || {}; return !!t[k]; }
function shNoteOf(state, id, k) { var n = shCardData(state, id).n || {}; return shStr(n[k]); }
function shAny(state, id) {
  var d = shCardData(state, id), f = d.f || {}, t = d.t || {}, n = d.n || {}, k;
  for (k in f) if (shStr(f[k]).trim()) return true;
  for (k in t) if (t[k]) return true;
  for (k in n) if (shStr(n[k]).trim()) return true;
  return false;
}
function shToday() {
  var d = new Date(), p = function (n) { return (n < 10 ? "0" : "") + n; };
  return p(d.getDate()) + "/" + p(d.getMonth() + 1) + " · " + p(d.getHours()) + ":" + p(d.getMinutes());
}

/* ---- one field, in the app's own input style ---- */
function shField(card, f, state, api) {
  var val = shVal(state, card.id, f.k), body, label;
  label = prE("label", { className: "sk-l", key: "l" }, shT(f.t.ar, f.t.en));
  if (f.type === "area") {
    body = prE("textarea", { className: "sk-in sk-area", rows: f.rows || 2, value: val, placeholder: shT(f.ph.ar, f.ph.en), onChange: function (e) { api.field(f.k, e.target.value); } });
  } else if (f.type === "chips") {
    body = prE("div", { className: "sk-chips" }, f.opts.map(function (o) {
      return prE("button", { type: "button", key: o.v, className: val === o.v ? "sk-chip on" : "sk-chip", "aria-pressed": val === o.v, onClick: function () { api.field(f.k, val === o.v ? "" : o.v); } }, shT(o.ar, o.en));
    }));
  } else if (f.type === "vitals") {
    body = prE("div", { className: "sk-vitals" }, f.cols.map(function (c) {
      var k = f.k + "." + c.k;
      return prE("div", { className: "sk-v", key: c.k },
        prE("span", { className: "sk-vl" }, shT(c.ar, c.en)),
        prE("input", { className: "sk-in sk-vin", type: "text", inputMode: "decimal", value: shVal(state, card.id, k), "aria-label": shT(c.ar, c.en), onChange: function (e) { api.field(k, e.target.value); } }));
    }));
  } else if (f.type === "check") {
    var on = shTickOf(state, card.id, f.k), note = shNoteOf(state, card.id, f.k);
    body = prE("div", { className: "sk-check" },
      prE("button", { type: "button", className: on ? "sk-tick on" : "sk-tick", "aria-pressed": on, "aria-label": shT("اتعمل", "Done"), onClick: function () { api.tick(f.k, !on); } }, prE(da, { name: "check", size: 15 })),
      prE("div", { className: "sk-cbody" },
        prE("div", { className: "sk-ch" }, prE("b", { className: "sk-letter" }, f.letter), prE("span", null, shT(f.t.ar, f.t.en))),
        prE("p", { className: "sk-g" }, shT(f.g.ar, f.g.en)),
        prE("input", { className: "sk-in", type: "text", value: note, placeholder: shT("اكتب جنبه اللي عملته للمريض ده", "Write beside it what you did for this patient"), onChange: function (e) { api.note(f.k, e.target.value); } })));
  } else {
    body = prE("input", { className: "sk-in", type: "text", value: val, placeholder: shT(f.ph.ar, f.ph.en), onChange: function (e) { api.field(f.k, e.target.value); } });
  }
  /* a check item draws its own heading, so it does not take the field label above it */
  return prE("div", { className: "sk-f", key: f.k }, f.type === "check" ? null : label, body);
}

/* ---- the built card: one clean sheet, screenshot-ready ---- */
function shSheetRows(card, state) {
  var out = [], i, j;
  for (i = 0; i < card.blocks.length; i++) {
    var b = card.blocks[i], rows = [];
    for (j = 0; j < b.fields.length; j++) {
      var f = b.fields[j], v = "", k;
      if (f.type === "check") {
        var on = shTickOf(state, card.id, f.k), note = shNoteOf(state, card.id, f.k);
        if (!on && !note.trim()) continue;
        rows.push(prE("div", { className: "sk-srow sk-srow-check", key: f.k },
          prE("span", { className: on ? "sk-smark on" : "sk-smark", "aria-hidden": "true" }, on ? "✓" : "○"),
          prE("span", { className: "sk-sk" }, f.letter + " · " + shT(f.t.ar, f.t.en)),
          prE("span", { className: "sk-sv" }, note.trim())));
        continue;
      }
      if (f.type === "chips") {
        for (k = 0; k < f.opts.length; k++) if (f.opts[k].v === shVal(state, card.id, f.k)) v = shT(f.opts[k].ar, f.opts[k].en);
      } else if (f.type === "vitals") {
        var bits = [];
        for (k = 0; k < f.cols.length; k++) {
          var cv = shVal(state, card.id, f.k + "." + f.cols[k].k).trim();
          if (cv) bits.push(shT(f.cols[k].ar, f.cols[k].en) + " " + cv);
        }
        v = bits.join(" · ");
      } else {
        v = shVal(state, card.id, f.k).trim();
      }
      if (!v) continue;
      rows.push(prE("div", { className: "sk-srow", key: f.k },
        prE("span", { className: "sk-sk" }, shT(f.t.ar, f.t.en)),
        prE("span", { className: "sk-sv" }, v)));
    }
    if (rows.length) out.push(prE("section", { className: "sk-sblock", key: b.k },
      prE("h4", { className: "sk-sbh" }, shT(b.t.ar, b.t.en)), rows));
  }
  return out;
}
function shSheet(card, state) {
  var meta = [], i;
  for (i = 0; i < card.head.length; i++) {
    var v = shVal(state, card.id, card.head[i].k).trim();
    if (v) meta.push(v);
  }
  /* a citation is published in Latin script; rendering it as written keeps the line readable in both languages */
  var srcs = (card.src || []).map(function (s, idx) { return prE("li", { key: idx, className: "sk-src", dir: "ltr" }, s.en); });
  var body = shSheetRows(card, state);
  return prE("article", { className: "sk-sheet" },
    prE("header", { className: "sk-shead" },
      prE("div", { className: "sk-sbrand" }, shT("دليل الدوا", "Drug Guide")),
      prE("h3", { className: "sk-stitle" }, shT(card.title.ar, card.title.en)),
      meta.length ? prE("div", { className: "sk-meta" }, meta.join(" · ")) : null),
    body.length ? prE("div", { className: "sk-sbody" }, body) : prE("p", { className: "sk-empty" }, shT("لسه فاضي — املأ اللي فوق وابنِ الكارت.", "Empty so far. Fill the form above and build the card.")),
    prE("footer", { className: "sk-sfoot" },
      prE("p", { className: "sk-priv" }, shT("سرير وأحرف فقط. الكارت ده يفضل جوه المستشفى.", "Bed and initials only. Keep this card inside the hospital.")),
      (srcs.length && body.length) ? prE("ul", { className: "sk-srcs" }, srcs) : null));
}

/* ---- the same card as plain text, for WhatsApp ---- */
function shPlain(card, state) {
  var out = [], meta = [], i, j, k;
  out.push(shT(card.title.ar, card.title.en));
  for (i = 0; i < card.head.length; i++) {
    var hv = shVal(state, card.id, card.head[i].k).trim();
    if (hv) meta.push(shT(card.head[i].t.ar, card.head[i].t.en) + ": " + hv);
  }
  if (meta.length) out.push(meta.join(" · "));
  for (i = 0; i < card.blocks.length; i++) {
    var b = card.blocks[i], rows = [];
    for (j = 0; j < b.fields.length; j++) {
      var f = b.fields[j], v = "";
      if (f.type === "check") {
        var on = shTickOf(state, card.id, f.k), note = shNoteOf(state, card.id, f.k).trim();
        if (!on && !note) continue;
        rows.push((on ? "✓ " : "○ ") + f.letter + " · " + shT(f.t.ar, f.t.en) + (note ? " — " + note : ""));
        continue;
      }
      if (f.type === "chips") {
        for (k = 0; k < f.opts.length; k++) if (f.opts[k].v === shVal(state, card.id, f.k)) v = shT(f.opts[k].ar, f.opts[k].en);
      } else if (f.type === "vitals") {
        var bits = [];
        for (k = 0; k < f.cols.length; k++) {
          var cv = shVal(state, card.id, f.k + "." + f.cols[k].k).trim();
          if (cv) bits.push(shT(f.cols[k].ar, f.cols[k].en) + " " + cv);
        }
        v = bits.join(" · ");
      } else {
        v = shVal(state, card.id, f.k).trim();
      }
      if (v) rows.push(shT(f.t.ar, f.t.en) + ": " + v);
    }
    if (rows.length) { out.push(""); out.push("— " + shT(b.t.ar, b.t.en)); out.push(rows.join("\n")); }
  }
  return out.join("\n");
}

function shCopy(text, done) {
  var ok = function () { done(true); };
  var bad = function () { done(false); };
  try {
    if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(text).then(ok, function () { shCopyFallback(text, ok, bad); }); return; }
  } catch (e) {}
  shCopyFallback(text, ok, bad);
}
function shCopyFallback(text, ok, bad) {
  try {
    var t = document.createElement("textarea");
    t.value = text; t.setAttribute("readonly", ""); t.style.position = "fixed"; t.style.opacity = "0";
    document.body.appendChild(t); t.select();
    var r = document.execCommand("copy");
    document.body.removeChild(t);
    if (r) ok(); else bad();
  } catch (e) { bad(); }
}

/* ---- the screen: tabs, one form, one build button, one sheet ---- */
function ShiftScreen() {
  var prefs = z0();
  SH_LANG = (prefs && prefs.lang === "en") ? "en" : "ar";
  var init = xn.useState(function () {
    var s = shLoad();
    if (!s.tab) s.tab = "sbar";
    if (!s.data || typeof s.data !== "object") s.data = {};
    return s;
  });
  var state = init[0], setState = init[1];
  var bst = xn.useState(false), built = bst[0], setBuilt = bst[1];
  var mst = xn.useState(""), msg = mst[0], setMsg = mst[1];
  var sheetRef = xn.useRef(null);
  var card = SH_CARDS[0], i;
  for (i = 0; i < SH_CARDS.length; i++) if (SH_CARDS[i].id === state.tab) card = SH_CARDS[i];

  function save(next) { setState(next); shPut(next); }
  function mutate(kind, k, v) {
    var data = JSON.parse(JSON.stringify(state.data || {}));
    var c = data[card.id] || (data[card.id] = {});
    var bag = c[kind] || (c[kind] = {});
    bag[k] = v;
    /* writing a note is itself a record that the item was dealt with, so the card ticks it;
       an item he ticks by hand and leaves blank still prints as done. */
    if (kind === "n" && shStr(v).trim()) {
      var ticks = c.t || (c.t = {});
      ticks[k] = true;
    }
    save({ tab: state.tab, data: data });
  }
  var api = {
    field: function (k, v) { mutate("f", k, v); },
    tick: function (k, v) { mutate("t", k, v); },
    note: function (k, v) { mutate("n", k, v); }
  };

  xn.useEffect(function () {
    if (state.tab !== "hugs" && !shVal(state, state.tab, "when")) {
      var data = JSON.parse(JSON.stringify(state.data || {}));
      var c = data[state.tab] || (data[state.tab] = {});
      c.f = c.f || {};
      if (!c.f.when) { c.f.when = shToday(); save({ tab: state.tab, data: data }); }
    }
  }, []);

  var tabs = SH_CARDS.map(function (c) {
    return prE("button", { type: "button", key: c.id, className: state.tab === c.id ? "tab on" : "tab", "aria-pressed": state.tab === c.id, onClick: function () { setBuilt(false); setMsg(""); save({ tab: c.id, data: state.data }); } }, shT(c.tab.ar, c.tab.en));
  });

  var headFields = card.head.map(function (h) {
    return prE("div", { className: "sk-f sk-f-head sk-w" + (h.w || 1), key: h.k },
      prE("label", { className: "sk-l" }, shT(h.t.ar, h.t.en)),
      prE("input", { className: "sk-in", type: "text", value: shVal(state, card.id, h.k), placeholder: shT(h.ph.ar, h.ph.en), onChange: function (e) { api.field(h.k, e.target.value); } }));
  });

  var blocks = card.blocks.map(function (b) {
    return prE("section", { className: "sk-block", key: b.k },
      prE("h3", { className: "sk-bh" }, shT(b.t.ar, b.t.en)),
      b.fields.map(function (f) { return shField(card, f, state, api); }));
  });

  var pat = prefs && prefs.patient;
  var crcl = pat ? pr2CrCl(pat) : null;
  var patLine = null;
  if (pat && (pat.weight || crcl)) {
    patLine = prE("p", { className: "sk-pat" }, prE(da, { name: "patient", size: 14 }),
      prE("span", null, shT("من كارت المريض: ", "From the patient card: ") + (pat.weight ? pat.weight + shT(" كجم", " kg") : "") + (crcl ? " · CrCl " + crcl + shT(" مل/دقيقة", " mL/min") : "")));
  }

  var actions = prE("div", { className: "sk-actions" },
    prE("button", { type: "button", className: "sk-btn sk-primary", onClick: function () { setBuilt(true); setMsg(""); setTimeout(function () { if (sheetRef.current && sheetRef.current.scrollIntoView) sheetRef.current.scrollIntoView({ behavior: "smooth", block: "start" }); }, 60); } },
      prE(da, { name: "check", size: 16 }), prE("span", null, shT("ابنِ الكارت", "Build the card"))),
    prE("button", { type: "button", className: "sk-btn", onClick: function () { shCopy(shPlain(card, state), function (ok) { setMsg(ok ? shT("اتنسخ — الصقه في واتساب.", "Copied — paste it into WhatsApp.") : shT("مش قادر أنسخ — حدد النص وانسخه بإيدك.", "Couldn't copy — select the text and copy it by hand.")); }); } },
      prE(da, { name: "copy", size: 15 }), prE("span", null, shT("انسخ", "Copy"))),
    prE("button", { type: "button", className: "sk-btn", onClick: function () { setBuilt(true); setTimeout(function () { try { window.print(); } catch (e) {} }, 80); } },
      prE(da, { name: "check", size: 15 }), prE("span", null, shT("طباعة / PDF", "Print / PDF"))),
    prE("button", { type: "button", className: "sk-btn sk-ghost", onClick: function () {
      var data = JSON.parse(JSON.stringify(state.data || {}));
      delete data[card.id];
      setBuilt(false); setMsg(shT("اتمسح.", "Cleared."));
      save({ tab: state.tab, data: data });
    } }, prE("span", null, shT("مسح", "Clear"))));

  return prE("div", { className: "sk-wrap" },
    prE("p", { className: "dr-hint sk-noprint" }, shT(card.intro.ar, card.intro.en)),
    prE("div", { className: "tabs sk-tabs sk-noprint" }, tabs),
    prE("div", { className: "sk-form sk-noprint" },
      prE("div", { className: "sk-head" }, headFields),
      patLine,
      blocks),
    actions,
    msg ? prE("p", { className: "sk-msg sk-noprint", role: "status" }, msg) : null,
    built ? prE("div", { className: "sk-sheetwrap", ref: sheetRef }, shSheet(card, state)) : null);
}
