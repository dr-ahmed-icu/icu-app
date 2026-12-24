/* ===================== bedside calculators ===================== */
var CLG=[{"k":"circ","ar":"الدوران والتروية","en":"Circulation and perfusion"},
{"k":"kid","ar":"الكلى والجرعات","en":"Kidney and dosing"},
{"k":"resp","ar":"التنفس والأكسجين","en":"Breathing and oxygen"},
{"k":"osm","ar":"الكهارل والأسمولية","en":"Electrolytes and osmolality"},
{"k":"acid","ar":"الحمض والقاعدة","en":"Acid and base"}];

var CLD=[
{"id":"map","g":"circ",
"n":"MAP — متوسط الضغط الشرياني","ne":"MAP — mean arterial pressure",
"u":"الضغط اللي الأعضاء بتشوفه فعلاً، والرقم اللي بيتظبط في الصدمة.","ue":"The pressure the organs actually see, and the number titrated in shock.",
"inputs":[{"k":"sbp","l":"الضغط الانقباضي","le":"Systolic pressure","u":"mmHg","ph":"110"},
{"k":"dbp","l":"الضغط الانبساطي","le":"Diastolic pressure","u":"mmHg","ph":"70"},
{"k":"icp","l":"ضغط داخل المخ (اختياري)","le":"ICP (optional)","u":"mmHg","ph":"—"}],
"calc":function(v){
  var sbp=clv(v,"sbp"),dbp=clv(v,"dbp"),icp=clv(v,"icp");
  if(sbp===null||dbp===null)return null;
  var map=(sbp+2*dbp)/3;
  var extra=[];
  if(icp!==null)extra.push(["ضغط التروية الدماغية CPP","Cerebral perfusion pressure CPP",clNum(map-icp,0)+" mmHg"]);
  var r={v:map,unit:"mmHg",dec:0,extra:extra};
  if(map<65){r.tone="bad";r.ba="أقل من الهدف";r.be="Below target";
    r.ma="تحت 65 مم زئبق، وهو الهدف اللي الدليل بيثبت عليه في الصدمة الإنتانية.";
    r.me="Under 65 mmHg, the target the Surviving Sepsis guideline settles on in septic shock.";
    r.xa="لو المريض في صدمة: سوائل مناسبة الأول، وبعدين نورأدرينالين كرافع أول. الرقم لوحده مش دليل تروية — بص على اللاكتات والبول والوعي وامتلاء الشعيرات.";
    r.xe="In shock: give appropriate fluid first, then norepinephrine as the first vasopressor. The number alone is not perfusion — look at lactate, urine, mentation and capillary refill.";}
  else if(map>100){r.tone="warn";r.ba="أعلى من المعتاد";r.be="Above the usual range";
    r.ma="مفيش دليل إن رفع الـMAP فوق 65 بيحسّن النتيجة في الصدمة الإنتانية. في SEPSISPAM مفيش فرق في الوفيات بين هدف 65–70 وهدف 80–85، والرجفان الأذيني كان أكتر في الهدف العالي.";
    r.me="There is no evidence that a MAP above 65 improves outcomes in septic shock. SEPSISPAM found no mortality difference between a 65–70 and an 80–85 target, with more atrial fibrillation at the higher target.";
    r.xa="لو الرافع هو اللي رفع الضغط، قلله بالتدريج. ومريض عنده ارتفاع مزمن قبل كده ممكن يحتاج هدف مختلف — القرار سريري، مش رقم ثابت.";
    r.xe="If a vasopressor is pushing it up, wean it down gradually. A patient with chronic hypertension may need a different target — a clinical call, not a fixed number.";}
  else {r.tone="ok";r.ba="داخل النطاق المعتاد";r.be="In the usual range";
    r.ma="فوق هدف 65 وفي النطاق المعتاد.";
    r.me="Above the 65 target and within the usual range.";
    r.xa="كمّل تقييم التروية بالكلى واللاكتات والوعي، مش بالرقم بس.";
    r.xe="Keep assessing perfusion with urine, lactate and mentation, not the number alone.";}
  return r;},
"formula":[["MAP = (الانقباضي + 2 × الانبساطي) ÷ 3","MAP = (systolic + 2 × diastolic) ÷ 3"],
["CPP = MAP − ضغط داخل المخ","CPP = MAP − ICP"]],
"s":"Evans L, Rhodes A, Alhazzani W, et al. Surviving Sepsis Campaign: international guidelines for management of sepsis and septic shock 2021. Crit Care Med 2021;49:e1063-e1143. · Asfar P, Meziani F, Hamel JF, et al. High versus low blood-pressure target in patients with septic shock (SEPSISPAM). N Engl J Med 2014;370:1583-1593. · Carney N, Totten AM, O'Reilly C, et al. Guidelines for the management of severe traumatic brain injury, 4th edition. Neurosurgery 2017;80:6-15 (CPP 60-70).",
"y":"2021 · 2014 · 2017",
"notes":[["هدف 65 ده في الصدمة الإنتانية تحديدًا؛ الأهداف في حالات تانية (نزيف دماغي، إصابة الحبل) مختلفة.","The 65 target is specifically for septic shock; targets in other states (intracranial haemorrhage, spinal injury) differ."],
["الضغط بالكام مش دقيق زي الشريان؛ لو فيه لاين شرياني الـMAP بيظهر جاهز على الشاشة.","A cuff reading is less accurate than an arterial line; with a line the MAP is displayed directly."]]},

{"id":"crcl_note","g":"kid",
"n":"CrCl — تصفية الكرياتينين","ne":"CrCl — creatinine clearance",
"u":"الرقم اللي بيتظبط عليه جرعات الأدوية الكلوية. موجود في شاشة «مريضك» وفي شاشة الجرعات الكلوية.","ue":"The number drug doses are adjusted to. It lives in the Patient screen and the renal dosing screen.",
"ext":true,"go":"patient",
"u2":"افتح شاشة مريضك — بتحسب كوكروفت-جولت من الوزن والسن والكرياتينين وتفضل محفوظة.","u2e":"Open the Patient screen — it computes Cockcroft-Gault from weight, age and creatinine and keeps it saved.",
"s":"Cockcroft DW, Gault MH. Prediction of creatinine clearance from serum creatinine. Nephron 1976;16:31-41."},

{"id":"egfr","g":"kid",
"n":"eGFR — CKD-EPI 2021","ne":"eGFR — CKD-EPI 2021",
"u":"تقدير معدل الفلترة لتصنيف مرض الكلى المزمن — مش لضبط جرعات الأدوية.","ue":"Estimated filtration rate for staging chronic kidney disease — not for drug dosing.",
"inputs":[{"k":"scr","l":"الكرياتينين","le":"Serum creatinine","u":"mg/dL","ph":"1.0"},
{"k":"age","l":"السن","le":"Age","u":"سنة","ph":"60"},
{"k":"sex","l":"النوع","le":"Sex","type":"sex"}],
"calc":function(v){
  var scr=clv(v,"scr"),age=clv(v,"age");
  if(scr===null||age===null||scr<=0)return null;
  var f=v.sex==="f";
  var k=f?0.7:0.9, a=f?-0.241:-0.302;
  var e=142*Math.pow(Math.min(scr/k,1),a)*Math.pow(Math.max(scr/k,1),-1.2)*Math.pow(0.9938,age)*(f?1.012:1);
  var r={v:e,unit:"mL/min/1.73m²",dec:0};
  var g,tone,ma,me,xa,xe;
  if(e>=90){g=["G1 — طبيعي أو عالي","G1 — normal or high"];tone="ok";}
  else if(e>=60){g=["G2 — انخفاض بسيط","G2 — mildly decreased"];tone="ok";}
  else if(e>=45){g=["G3a — انخفاض بسيط إلى متوسط","G3a — mildly to moderately decreased"];tone="warn";}
  else if(e>=30){g=["G3b — انخفاض متوسط إلى شديد","G3b — moderately to severely decreased"];tone="warn";}
  else if(e>=15){g=["G4 — انخفاض شديد","G4 — severely decreased"];tone="bad";}
  else {g=["G5 — فشل كلوي","G5 — kidney failure"];tone="bad";}
  r.ba=g[0];r.be=g[1];r.tone=tone;
  if(e>=60){r.ma="الفلترة في المدى اللي مفيش فيه انخفاض واضح. وده لوحده مش معناها مفيش مرض كلى: تصنيف CKD محتاج دليل تلف كلوي (ألبومين في البول) أو استمرار 3 شهور.";
    r.me="Filtration is in the range with no clear reduction. That alone does not mean no kidney disease: staging CKD needs evidence of damage (albuminuria) or persistence over 3 months.";
    r.xa="لو المريض على دوا بيتظبط بالكلى، استخدم CrCl (كوكروفت-جولت) — الشاشات الكلوية في التطبيق بتعمل كده.";
    r.xe="If the patient is on a renally adjusted drug, use CrCl (Cockcroft-Gault) — the app's renal screens do that.";}
  else {r.ma="الفلترة أقل من 60 لمدة 3 شهور أو أكتر = مرض كلى مزمن من الفئة "+g[0].split(" — ")[0]+" لو فيه دليل تلف كلوي.";
    r.me="Filtration under 60 for 3 months or more is chronic kidney disease in category "+g[1].split(" — ")[0]+" when there is evidence of kidney damage.";
    r.xa="راجع كل الأدوية اللي بتتطهر بالكلى، وابلغ النيفرولوجي، وظبط الجرعات على CrCl مش على الرقم ده.";
    r.xe="Review every renally cleared drug, involve nephrology, and adjust doses on CrCl rather than this number.";}
  return r;},
"formula":[["eGFR = 142 × min(Scr/κ, 1)^α × max(Scr/κ, 1)^−1.200 × 0.9938^السن × 1.012 (لو أنثى)","eGFR = 142 × min(Scr/κ, 1)^α × max(Scr/κ, 1)^−1.200 × 0.9938^age × 1.012 (if female)"],
["κ = 0.7 للأنثى و0.9 للذكر، وα = −0.241 للأنثى و−0.302 للذكر","κ = 0.7 female and 0.9 male; α = −0.241 female and −0.302 male"]],
"s":"Inker LA, Eneanya ND, Coresh J, et al. New creatinine- and cystatin C-based equations to estimate GFR without race. N Engl J Med 2021;385:1737-1749. DOI 10.1056/NEJMoa2102953. · KDIGO 2012 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney Disease. Kidney Int Suppl 2013;3:1-150 (G1-G5 categories).",
"y":"2021 · 2013",
"notes":[["المعادلة دي مبنية على كرياتينين مستقر. في AKI أو كرياتينين بيتغير كل يوم، الرقم مش صالح — استخدم CrCl أو تجميعة بول.","This equation assumes a stable creatinine. In AKI or a creatinine that moves daily the number is not valid — use CrCl or a timed urine collection."],
["مش معمول لها معايرة في الحمل، ولا في بتر الأطراف، ولا في كتلة عضلية متطرفة (رياضي أو هزيل جدًا).","It is not validated in pregnancy, amputation, or extreme muscle mass (athlete or cachectic patient)."],
["من 2021 المعادلة من غير معامل العرق، وده اللي NKF وNIDDK بينصحوا بيه دلوقتي.","Since 2021 the equation carries no race coefficient, which is what NKF and NIDDK now recommend."]]},

{"id":"crcl24","g":"kid",
"n":"تصفية الكرياتينين من تجميعة بول","ne":"Creatinine clearance from a urine collection",
"u":"لما تكون عامل تجميعة بول 24 ساعة أو 6 ساعات في العناية — بيقيس فعلاً مش بيقدّر.","ue":"When you have a 24-hour or 6-hour urine collection in the unit — this measures rather than estimates.",
"inputs":[{"k":"ucr","l":"كرياتينين البول","le":"Urine creatinine","u":"mg/dL","ph":"100"},
{"k":"vol","l":"حجم البول","le":"Urine volume","u":"mL","ph":"1800"},
{"k":"scr","l":"كرياتينين الدم","le":"Serum creatinine","u":"mg/dL","ph":"1.2"},
{"k":"hrs","l":"مدة التجميعة","le":"Collection time","u":"ساعة","ph":"24"}],
"calc":function(v){
  var ucr=clv(v,"ucr"),vol=clv(v,"vol"),scr=clv(v,"scr"),hrs=clv(v,"hrs");
  if(ucr===null||vol===null||scr===null||hrs===null||scr<=0||hrs<=0)return null;
  var c=(ucr*vol)/(scr*hrs*60);
  var r={v:c,unit:"mL/min",dec:0};
  if(c>=90){r.tone="ok";r.ba="طبيعي أو عالي";r.be="Normal or high";}
  else if(c>=60){r.tone="ok";r.ba="انخفاض بسيط";r.be="Mildly reduced";}
  else if(c>=30){r.tone="warn";r.ba="انخفاض متوسط";r.be="Moderately reduced";}
  else if(c>=15){r.tone="bad";r.ba="انخفاض شديد";r.be="Severely reduced";}
  else {r.tone="bad";r.ba="فشل كلوي";r.be="Kidney failure";}
  r.ma="الرقم ده مقاس من بول متجمّع، فبيعكس الفلترة أحسن من معادلة تقديرية — وبيزيد شوية عن الـGFR الحقيقي لأن الكرياتينين بيتفرز في الأنابيب.";
  r.me="This is measured from collected urine, so it reflects filtration better than an estimating equation — and runs slightly above true GFR because creatinine is secreted by the tubules.";
  r.xa="اتأكد إن التجميعة كاملة (الحجم والمدة). تجميعة ناقصة بتطلع رقم واطي غلط، وده اللي بيخلي الجرعات تتظبط غلط.";
  r.xe="Confirm the collection is complete (volume and time). An incomplete collection reads falsely low, and that is how doses get adjusted wrongly.";
  return r;},
"formula":[["CrCl = (كرياتينين البول × حجم البول) ÷ (كرياتينين الدم × المدة بالدقايق)","CrCl = (urine creatinine × urine volume) ÷ (serum creatinine × time in minutes)"]],
"s":"Creatinine Clearance. StatPearls, NCBI Bookshelf NBK544228. · Royal College of Pathologists of Australasia (RCPA) Manual: Creatinine clearance — timed urine collection.",
"y":"2024",
"notes":[["في العناية التجميعة 6 ساعات عملية أكتر من 24 ساعة، وبعد نفس الدقة لو الحجم اتسجل صح.","In the unit a 6-hour collection is more practical than 24 hours and just as accurate if the volume is recorded properly."]]},

{"id":"osmolality","g":"osm",
"n":"أسمولية الدم والفجوة الأسمولية","ne":"Serum osmolality and the osmolar gap",
"u":"لما تشك في تسمم (كحول، مانيتول، جليكول) أو في صوديوم كاذب.","ue":"When you suspect poisoning (alcohol, mannitol, glycol) or a spurious sodium.",
"inputs":[{"k":"na","l":"الصوديوم","le":"Sodium","u":"mmol/L","ph":"140"},
{"k":"glu","l":"الجلكوز","le":"Glucose","u":"mg/dL","ph":"100"},
{"k":"bun","l":"اليوريا (BUN)","le":"BUN","u":"mg/dL","ph":"14"},
{"k":"meas","l":"الأسمولية المقاسة (اختياري)","le":"Measured osmolality (optional)","u":"mOsm/kg","ph":"—"}],
"calc":function(v){
  var na=clv(v,"na"),glu=clv(v,"glu"),bun=clv(v,"bun"),meas=clv(v,"meas");
  if(na===null||glu===null||bun===null)return null;
  var osm=2*na+glu/18+bun/2.8;
  var extra=[];
  if(meas!==null)extra.push(["الفجوة الأسمولية (المقاسة − المحسوبة)","Osmolar gap (measured − calculated)",clNum(meas-osm,0)+" mOsm/kg"]);
  var r={v:osm,unit:"mOsm/kg",dec:0,extra:extra};
  if(osm<275){r.tone="warn";r.ba="أقل من المعتاد";r.be="Below the usual range";
    r.ma="الطبيعي من 275 إلى 295. الرقم الواطي معناه ماء زيادة بالنسبة للأملاح، زي نقص الصوديوم أو زيادة السوائل.";
    r.me="Normal is 275 to 295. A low value means too much water relative to solute, as in hyponatraemia or fluid overload.";
    r.xa="اربطه بالصوديوم والجلكوز. لو الصوديوم واطي، اتعامل مع الصوديوم نفسه مش مع الأسمولية.";
    r.xe="Tie it to the sodium and glucose. If the sodium is low, treat the sodium itself, not the osmolality.";}
  else if(osm>295){r.tone="warn";r.ba="أعلى من المعتاد";r.be="Above the usual range";
    r.ma="أعلى من 295 معناه أملاح زيادة بالنسبة للماء: جفاف، فرط صوديوم، أو سكر عالي.";
    r.me="Above 295 means too much solute relative to water: dehydration, hypernatraemia, or hyperglycaemia.";
    r.xa="شوف الصوديوم والجلكوز. ولو فيه فجوة أسمولية عالية، فكر في مادة مش محسوبة (كحول، مانيتول، إيثيلين جليكول).";
    r.xe="Look at sodium and glucose. If the osmolar gap is high, think of an unmeasured osmole (alcohol, mannitol, ethylene glycol).";}
  else {r.tone="ok";r.ba="داخل الطبيعي";r.be="Within the usual range";
    r.ma="الطبيعي من 275 إلى 295.";
    r.me="Normal is 275 to 295.";
    r.xa="لو فيه شك سريري في تسمم والفجوة عالية، الفجوة هي اللي بتتكلم مش الرقم الكلي.";
    r.xe="If poisoning is suspected clinically and the gap is high, the gap is what matters, not the total.";}
  return r;},
"formula":[["الأسمولية المحسوبة = 2 × الصوديوم + الجلكوز ÷ 18 + BUN ÷ 2.8","Calculated osmolality = 2 × sodium + glucose ÷ 18 + BUN ÷ 2.8"],
["الفجوة = المقاسة − المحسوبة","Gap = measured − calculated"]],
"s":"Serum Osmolality. StatPearls, NCBI Bookshelf NBK567764 (normal 275-295 mOsm/kg; the gap flags unmeasured osmoles). · Kar E, Kocatürk E, Küskü Kiraz Z, et al. Comparison of measured and calculated osmolality levels. Clin Exp Nephrol 2020;24:444-449.",
"y":"2024 · 2020",
"notes":[["الفجوة الطبيعية بتختلف بين المعامل والأجهزة؛ كتير بياخدوا فوق 10 غير طبيعي، لكن راجع مدى معملك.","The normal gap varies by laboratory and analyser; many take above 10 as abnormal, but check your own lab's range."],
["لو الصوديوم مقاس بطريقة مباشرة (direct ISE) الفجوة بتطلع أقل، وده مش تسمم.","If the sodium is measured by direct ISE the gap reads lower, and that is not poisoning."]]},

{"id":"na_corr","g":"osm",
"n":"الصوديوم المصحح للسكر العالي","ne":"Sodium corrected for hyperglycaemia",
"u":"في DKA وHHS: الصوديوم المقاس بيطلع واطي والسكر هو السبب.","ue":"In DKA and HHS: the measured sodium reads low because of the glucose.",
"inputs":[{"k":"na","l":"الصوديوم المقاس","le":"Measured sodium","u":"mmol/L","ph":"130"},
{"k":"glu","l":"الجلكوز","le":"Glucose","u":"mg/dL","ph":"400"}],
"calc":function(v){
  var na=clv(v,"na"),glu=clv(v,"glu");
  if(na===null||glu===null)return null;
  var c=na+1.6*(glu-100)/100;
  var r={v:c,unit:"mmol/L",dec:1,extra:[["الزيادة اللي السكر عملها","What the glucose added",clNum(1.6*(glu-100)/100,1)+" mmol/L"]]};
  if(c<135){r.tone="bad";r.ba="نقص صوديوم حقيقي";r.be="True hyponatraemia";
    r.ma="بعد التصحيح لسه الصوديوم واطي، يعني فيه نقص صوديوم حقيقي مش بس تخفيف بالسكر.";
    r.me="Even after correction the sodium is low, so there is true hyponatraemia and not only glucose dilution.";
    r.xa="اتعامل مع الصوديوم الحقيقي: راجع السوائل، والأدوية، ولو فيه أعراض عصبية اتعامل بسرعة وبحساب معدل التصحيح.";
    r.xe="Treat the true sodium: review fluids and drugs, and if there are neurological symptoms act fast with a calculated correction rate.";}
  else if(c>145){r.tone="warn";r.ba="فرط صوديوم";r.be="Hypernatraemia";
    r.ma="بعد التصحيح الصوديوم عالي — معناه إن الماء الحر ناقص أصلاً، والسكر كان بيخفي ده.";
    r.me="Corrected sodium is high — free water was already short, and the glucose was masking it.";
    r.xa="احسب عجز الماء الحر وابدأ تعويضه ببطء، وراجع السكر كل ساعة.";
    r.xe="Work out the free water deficit and replace it slowly, rechecking glucose hourly.";}
  else {r.tone="ok";r.ba="داخل الطبيعي بعد التصحيح";r.be="Normal after correction";
    r.ma="الرقم اللي اتخفف بالسكر هو اللي كان واطي؛ الصوديوم الحقيقي في النطاق.";
    r.me="The low number was dilution by glucose; the true sodium is in range.";
    r.xa="تابع الصوديوم المقاس كل ساعة أو اتنين وانت بتنزل السكر — هيرتفع لوحده من غير ما تزود صوديوم.";
    r.xe="Track the measured sodium hourly or two-hourly as the glucose falls — it will rise on its own without extra sodium.";}
  return r;},
"formula":[["الصوديوم المصحح = الصوديوم + 1.6 × (الجلكوز − 100) ÷ 100","Corrected sodium = sodium + 1.6 × (glucose − 100) ÷ 100"]],
"s":"Hillier TA, Abbott RD, Barrett EJ. Hyponatremia: evaluating the correction factor for hyperglycemia. Am J Med 1999;106:399-403.",
"y":"1999",
"notes":[["المعامل القديم كان 2.4 لكل 100 مجم/دل، وده بيبالغ في التصحيح؛ 1.6 هو اللي اتأسس على قياسات.","The older factor was 2.4 per 100 mg/dL, which overcorrects; 1.6 is the one derived from measurements."],
["المعامل ده اتحسب على جلكوز من 100 إلى 400 تقريبًا؛ فوق كده العلاقة أقل ثباتًا، والأسمولية المقاسة بتساعد.","The factor was derived for glucose roughly 100 to 400; above that the relation is less firm, and a measured osmolality helps."]]},

{"id":"ca_corr","g":"osm",
"n":"الكالسيوم المصحح للألبومين","ne":"Calcium corrected for albumin",
"u":"لما الكالسيوم الكلي واطي أو عالي والألبومين مش طبيعي.","ue":"When total calcium is low or high and the albumin is abnormal.",
"inputs":[{"k":"ca","l":"الكالسيوم الكلي","le":"Total calcium","u":"mg/dL","ph":"8.0"},
{"k":"alb","l":"الألبومين","le":"Albumin","u":"g/dL","ph":"2.5"}],
"calc":function(v){
  var ca=clv(v,"ca"),alb=clv(v,"alb");
  if(ca===null||alb===null)return null;
  var c=ca+0.8*(4-alb);
  var r={v:c,unit:"mg/dL",dec:1,extra:[["الفرق اللي الألبومين عمله","What the albumin added",clNum(0.8*(4-alb),1)+" mg/dL"]]};
  if(c<8.5){r.tone="warn";r.ba="أقل من المدى المعتاد";r.be="Below the usual range";
    r.ma="المدى المعتاد في المعامل غالبًا 8.5 إلى 10.5 مجم/دل، ومدى معملك هو الحكم.";
    r.me="The usual laboratory range is commonly 8.5 to 10.5 mg/dL, and your own lab's range is the reference.";
    r.xa="الأفضل تقيس الكالسيوم الأيوني لو متاح. ولو فيه أعراض (تنميل، تشنج، طول QT) عالج بغض النظر عن الرقم.";
    r.xe="Ionised calcium is the better test when available. With symptoms (tingling, tetany, long QT) treat regardless of the number.";}
  else if(c>10.5){r.tone="warn";r.ba="أعلى من المدى المعتاد";r.be="Above the usual range";
    r.ma="التصحيح رفع الرقم فوق المدى المعتاد.";
    r.me="The correction lifts the value above the usual range.";
    r.xa="أكد بالكالسيوم الأيوني، وابص على الـPTH والفوسفات وفيتامين د قبل ما تعالج.";
    r.xe="Confirm with ionised calcium, and look at PTH, phosphate and vitamin D before treating.";}
  else {r.tone="ok";r.ba="داخل المدى المعتاد";r.be="Within the usual range";
    r.ma="بعد التصحيح الرقم داخل المدى المعتاد.";
    r.me="After correction the value is within the usual range.";
    r.xa="لو المريض في العناية، الأيوني أدق — خصوصًا مع تغيرات الأس الهيدروجيني والألبومين.";
    r.xe="In critical illness the ionised value is more reliable — especially with shifts in pH and albumin.";}
  return r;},
"formula":[["الكالسيوم المصحح = الكالسيوم + 0.8 × (4 − الألبومين)","Corrected calcium = calcium + 0.8 × (4 − albumin)"]],
"s":"Payne RB, Little AJ, Williams RB, Milner JR. Interpretation of serum calcium in patients with abnormal serum proteins. Br Med J 1973;4:643-646. · Use of albumin-adjusted calcium measurements in clinical practice. JAMA Netw Open 2025;8(1):e2455251. DOI 10.1001/jamanetworkopen.2024.55251.",
"y":"1973 · 2025",
"notes":[["دراسة 2025 على 22,658 مريض لقت إن الكالسيوم الكلي من غير تصحيح كان أقرب للأيوني من كل معادلات التصحيح، والتصحيح بيصنّف غلط أكتر لما الألبومين أقل من 3. يعني الرقم ده للاسترشاد مش للحكم.","A 2025 study of 22,658 patients found unadjusted total calcium tracked ionised calcium better than the adjustment formulas, and misclassification was worse when albumin was under 3. Treat this number as a guide, not a verdict."],
["المعادلة دي تقديرية والأيوني هو المرجع.","The equation is an approximation; ionised calcium is the reference."]]},

{"id":"fwd","g":"osm",
"n":"عجز الماء الحر في فرط الصوديوم","ne":"Free water deficit in hypernatraemia",
"u":"لما تحسب كام لتر ماء ناقص، وبأي سرعة تعوّض.","ue":"To work out how many litres of water are missing, and how fast to replace them.",
"inputs":[{"k":"na","l":"الصوديوم","le":"Sodium","u":"mmol/L","ph":"155"},
{"k":"wt","l":"الوزن","le":"Weight","u":"kg","ph":"70"},
{"k":"sex","l":"النوع","le":"Sex","type":"sex"}],
"calc":function(v){
  var na=clv(v,"na"),wt=clv(v,"wt");
  if(na===null||wt===null)return null;
  var tbw=wt*(v.sex==="f"?0.5:0.6);
  var d=tbw*(na/140-1);
  var r={v:d,unit:"لتر",unitEn:"L",dec:1,extra:[["إجمالي ماء الجسم المحسوب","Calculated total body water",clNum(tbw,1)+" L"]]};
  if(na<145){r.tone="ok";r.ba="مفيش عجز";r.be="No deficit to replace";
    r.ma="الصوديوم مش عالي، فمفيش عجز ماء حر تحسبه بالمعادلة دي.";
    r.me="The sodium is not high, so there is no free water deficit to compute this way.";
    r.xa="لو الصوديوم واطي، شوف حاسبة تغير الصوديوم بالسوائل.";
    r.xe="If the sodium is low, see the sodium change calculator.";}
  else if(na<=155){r.tone="warn";r.ba="فرط صوديوم بسيط";r.be="Mild hypernatraemia";
    r.ma="نقص ماء حر. غالبًا المريض مش قادر يشرب أو بيفقد ماء مش محسوب (حرارة، تنفس، أسهال).";
    r.me="Free water is short. Usually the patient cannot drink or is losing unmeasured water (fever, breathing, diarrhoea).";
    r.xa="عوّض العجز على 48 ساعة أو أكتر، وبمعدل ما يزيدش عن 10 مليمول/لتر في 24 ساعة، وزوّد الفقد الجاري.";
    r.xe="Replace the deficit over 48 hours or more, no faster than 10 mmol/L per 24 hours, and add ongoing losses.";}
  else {r.tone="bad";r.ba="فرط صوديوم شديد";r.be="Severe hypernatraemia";
    r.ma="عجز ماء حر كبير. التصحيح السريع بيعمل وذمة مخ وتشنجات.";
    r.me="A large free water deficit. Correcting fast causes cerebral oedema and seizures.";
    r.xa="عوّض على 48 ساعة، بحد أقصى 10 مليمول/لتر في 24 ساعة، وأعد الصوديوم كل 4 إلى 6 ساعات في الأول.";
    r.xe="Replace over 48 hours, at most 10 mmol/L per 24 hours, rechecking sodium every 4 to 6 hours at first.";}
  return r;},
"formula":[["عجز الماء الحر = ماء الجسم الكلي × (الصوديوم ÷ 140 − 1)","Free water deficit = TBW × (sodium ÷ 140 − 1)"],
["ماء الجسم الكلي = 0.6 × الوزن للذكر، و0.5 للأنثى","TBW = 0.6 × weight in men, 0.5 in women"]],
"s":"Adrogué HJ, Madias NE. Hypernatremia. N Engl J Med 2000;342:1493-1499.",
"y":"2000",
"notes":[["0.6 و0.5 متوسطات؛ في المسنين والعجاف النسبة أقل، فالعجز المحسوب بيطلع أكبر من الحقيقي.","0.6 and 0.5 are averages; in the elderly and the very thin the fraction is lower, so the computed deficit overstates the real one."],
["المعادلة بتحسب العجز الحالي بس؛ الفقد المستمر (بول، أسهال، حرارة) بيتزاد كل ساعة.","The equation covers the existing deficit only; ongoing losses (urine, diarrhoea, fever) are added hourly."]]},

{"id":"fena","g":"kid",
"n":"FENa — نسبة طرح الصوديوم","ne":"FENa — fractional excretion of sodium",
"u":"تفريق الفشل الكلوي قبل الكلوي عن الكلوي، مع إنه مش حاسم دايمًا.","ue":"Separating pre-renal from intrinsic kidney injury, knowing it is not always decisive.",
"inputs":[{"k":"una","l":"صوديوم البول","le":"Urine sodium","u":"mmol/L","ph":"20"},
{"k":"ucr","l":"كرياتينين البول","le":"Urine creatinine","u":"mg/dL","ph":"100"},
{"k":"sna","l":"صوديوم الدم","le":"Serum sodium","u":"mmol/L","ph":"140"},
{"k":"scr","l":"كرياتينين الدم","le":"Serum creatinine","u":"mg/dL","ph":"1.5"}],
"calc":function(v){
  var una=clv(v,"una"),ucr=clv(v,"ucr"),sna=clv(v,"sna"),scr=clv(v,"scr");
  if(una===null||ucr===null||sna===null||scr===null||ucr<=0||sna<=0)return null;
  var f=(una*scr)/(sna*ucr)*100;
  var r={v:f,unit:"%",dec:2};
  if(f<1){r.tone="ok";r.ba="نمط قبل كلوي";r.be="Pre-renal pattern";
    r.ma="أقل من 1% معناه الكلى ماسكة الصوديوم — نمط قبل كلوي (نقص تروية أو نقص حجم).";
    r.me="Under 1% means the kidney is holding on to sodium — a pre-renal pattern (hypoperfusion or volume depletion).";
    r.xa="صلّح التروية والسوائل. ولو مش بيتحسن، فكر إن السبب مش قبل كلوي بس.";
    r.xe="Fix perfusion and volume. If it does not improve, reconsider whether the cause is purely pre-renal.";}
  else if(f<=2){r.tone="warn";r.ba="منطقة غير حاسمة";r.be="Indeterminate zone";
    r.ma="بين 1 و2% مش بيفرّق؛ ممكن قبل كلوي على CKD أو كلوي بادئ.";
    r.me="Between 1 and 2% it does not separate; it can be pre-renal on top of CKD or early intrinsic injury.";
    r.xa="استخدم السياق: البول، الاستجابة للسوائل، الميكروسكوب، والـFEUrea لو المريض على مدرات.";
    r.xe="Use the context: urine output, response to fluid, microscopy, and FEUrea if the patient is on diuretics.";}
  else {r.tone="bad";r.ba="نمط كلوي";r.be="Intrinsic pattern";
    r.ma="أكتر من 2% معناه الأنابيب مش ماسكة صوديوم — نمط كلوي حاد (ATN).";
    r.me="Above 2% means the tubules are not reabsorbing sodium — an intrinsic pattern (ATN).";
    r.xa="وقف الأدوية الكلوية، ظبط السوائل والضغط، وراجع المؤشرات للغسيل.";
    r.xe="Stop nephrotoxic drugs, correct volume and pressure, and review dialysis indications.";}
  return r;},
"formula":[["FENa = (صوديوم البول × كرياتينين الدم) ÷ (صوديوم الدم × كرياتينين البول) × 100","FENa = (urine Na × serum Cr) ÷ (serum Na × urine Cr) × 100"],
["FEUrea بديل على المدرات = (يوريا البول × كرياتينين الدم) ÷ (يوريا الدم × كرياتينين البول) × 100، وأقل من 35% قبل كلوي","FEUrea on diuretics = (urine urea × serum Cr) ÷ (serum urea × urine Cr) × 100; under 35% is pre-renal"]],
"s":"Seethapathy H, Fenves AZ. Fractional excretion of sodium: an imperfect tool for a flawed question. Clin J Am Soc Nephrol 2022;17:777-778.",
"y":"2022",
"notes":[["على مدرات، أو مانيتول، أو في CKD، أو بروتينية شديدة: FENa بيضلّل. استخدم FEUrea أو السياق.","On diuretics, mannitol, in CKD, or with heavy proteinuria, FENa misleads. Use FEUrea or the clinical context."],
["لازم عينة بول وسيرم في نفس الوقت.","Serum and urine must be sampled at the same time."]]},

{"id":"rox","g":"resp",
"n":"ROX index — على الـHFNC","ne":"ROX index on HFNC",
"u":"هل المريض على الهاي فلو بيتحسن ولا محتاج تنبيب؟ الرقم بيمنع التأخير.","ue":"Is the patient on high-flow improving or does he need a tube? The number helps avoid delay.",
"inputs":[{"k":"spo2","l":"SpO2","le":"SpO2","u":"%","ph":"94"},
{"k":"fio2","l":"FiO2","le":"FiO2","u":"%","ph":"60"},
{"k":"rr","l":"معدل التنفس","le":"Respiratory rate","u":"/دقيقة","ph":"28"}],
"calc":function(v){
  var s=clv(v,"spo2"),f=clv(v,"fio2"),rr=clv(v,"rr");
  if(s===null||f===null||rr===null||f<=0||rr<=0)return null;
  var rox=(s/(f/100))/rr;
  var r={v:rox,unit:"",dec:2,extra:[["SpO2/FiO2","SpO2/FiO2",clNum(s/f,0)]]};
  if(rox>=4.88){r.tone="ok";r.ba="متوقع ينجح";r.be="Likely to succeed";
    r.ma="4.88 أو أكتر عند 2 أو 6 أو 12 ساعة من بدء الهاي فلو = احتمال تنبيب أقل.";
    r.me="4.88 or more at 2, 6 or 12 hours after starting high flow means a lower chance of intubation.";
    r.xa="كمّل الهاي فلو مع متابعة قريبة، وراجع الرقم تاني بعد 6 و12 ساعة.";
    r.xe="Continue high flow with close monitoring, and recheck at 6 and 12 hours.";}
  else if(rox>=3.85){r.tone="warn";r.ba="منطقة رمادية";r.be="Grey zone";
    r.ma="بين 3.85 و4.88: مش نجاح مؤكد ولا فشل مؤكد.";
    r.me="Between 3.85 and 4.88: neither clear success nor clear failure.";
    r.xa="زوّد الفلو والـFiO2 لو محتمل، وقيّم تاني بعد نص ساعة، وبص على الاتجاه بين القراءات.";
    r.xe="Increase flow and FiO2 where tolerated, reassess in 30 minutes, and watch the trend between readings.";}
  else {r.tone="bad";r.ba="خطر فشل عالي";r.be="High risk of failure";
    r.ma="أقل من 3.85 عند 12 ساعة كان مرتبط بفشل الهاي فلو في دراسة الاشتقاق.";
    r.me="Under 3.85 at 12 hours was associated with high-flow failure in the derivation study.";
    r.xa="فكر في التنبيب بدل ما تستنى، قبل ما المريض يتعب ويبقى تنبيب طارئ.";
    r.xe="Consider intubation rather than waiting, before the patient tires and the tube becomes an emergency.";}
  return r;},
"formula":[["ROX = (SpO2 ÷ FiO2 كنسبة) ÷ معدل التنفس","ROX = (SpO2 ÷ FiO2 as a fraction) ÷ respiratory rate"]],
"s":"Roca O, Caralt B, Messika J, et al. An index combining respiratory rate and oxygenation to predict outcome of nasal high-flow therapy. Am J Respir Crit Care Med 2019;199:1368-1376. · Roca O, Messika J, Caralt B, et al. Predicting success of high-flow nasal cannula in pneumonia patients with hypoxemic respiratory failure: the utility of the ROX index. J Crit Care 2016;35:200-205. · Ricard JD, Roca O, Lemiale V, et al. Use of nasal high flow oxygen during acute respiratory failure. Intensive Care Med 2020;46:2238-2247.",
"y":"2019 · 2016 · 2020",
"notes":[["الحدود دي اشتُقت في مرضى الالتهاب الرئوي بنقص أكسجين حاد؛ استخدامها في أسباب تانية مش متحقق منه بنفس القوة.","The cut-offs were derived in pneumonia with acute hypoxaemia; use in other causes is not validated to the same degree."],
["الاتجاه بين القراءات أهم من قراءة واحدة: المريض اللي الرقم عنده بينزل محتاج قرار أسرع.","The trend between readings matters more than one reading: a falling index calls for a faster decision."]]},

{"id":"na_change","g":"acid",
"n":"تغيّر الصوديوم بلتر سوائل","ne":"Sodium change per litre of fluid",
"u":"لما تختار سوائل لنقص الصوديوم: اللتر هيرفع الصوديوم كام؟","ue":"When choosing fluid for hyponatraemia: how much will one litre raise the sodium?",
"inputs":[{"k":"sna","l":"صوديوم الدم","le":"Serum sodium","u":"mmol/L","ph":"120"},
{"k":"wt","l":"الوزن","le":"Weight","u":"kg","ph":"70"},
{"k":"sex","l":"النوع","le":"Sex","type":"sex"},
{"k":"inf","l":"السائل","le":"Fluid","type":"pick","opts":[["154","0.9% NaCl (154)"],["513","3% NaCl (513)"],["130","Ringer's lactate (130)"],["77","0.45% NaCl (77)"]]}],
"calc":function(v){
  var na=clv(v,"sna"),wt=clv(v,"wt"),inf=clv(v,"inf");
  if(inf===null)inf=154;
  if(na===null||wt===null||inf===null)return null;
  var tbw=wt*(v.sex==="f"?0.5:0.6);
  var d=(inf-na)/(tbw+1);
  var r={v:d,unit:"mmol/L لكل لتر","unitEn":"mmol/L per litre",dec:1,
    extra:[["ماء الجسم الكلي","Total body water",clNum(tbw,1)+" L"],
    ["بعد لتر واحد الصوديوم يبقى","After one litre the sodium becomes",clNum(na+d,1)+" mmol/L"]]};
  r.dec=1;
  var a=Math.abs(d);
  if(a<=4){r.tone="ok";r.ba="تغيير معتدل";r.be="Moderate change";
    r.ma="اللتر بيعمل فرق صغير؛ آمن لو السرعة محسوبة.";
    r.me="One litre moves the sodium only a little; safe if the rate is planned.";
    r.xa="احسب كام لتر في أول 24 ساعة بحيث الصوديوم يزيد 8 إلى 10 كحد أقصى، وأعد القياس كل 4 إلى 6 ساعات.";
    r.xe="Work out how many litres in the first 24 hours so the sodium rises by at most 8 to 10, and recheck every 4 to 6 hours.";}
  else if(a<=8){r.tone="warn";r.ba="قريب من الحد";r.be="Near the limit";
    r.ma="اللتر بيعمل فرق كبير؛ لازم حساب السرعة بالدقيقة، مش بالكيس.";
    r.me="One litre moves the sodium a lot; the rate must be planned per minute, not per bag.";
    r.xa="استخدم مضخة، وحدد معدل مل/ساعة بحيث ما تتعداش 8 إلى 10 في 24 ساعة.";
    r.xe="Use a pump and set mL/hour so the rise stays under 8 to 10 in 24 hours.";}
  else {r.tone="bad";r.ba="تغيير سريع";r.be="Rapid change";
    r.ma="اللتر بيعمل فرق أكبر من الآمن — خطر تلف الألياف العصبية لو زاد بسرعة.";
    r.me="One litre moves the sodium more than is safe — risk of osmotic demyelination if it runs fast.";
    r.xa="متحسبش كيس كامل. حدد معدل صغير بمضخة، وأعد الصوديوم كل ساعتين في البداية.";
    r.xe="Do not hang a whole bag. Set a small pump rate and recheck sodium every two hours at first.";}
  return r;},
"formula":[["التغير في الصوديوم لكل لتر = (صوديوم السائل − صوديوم الدم) ÷ (ماء الجسم الكلي + 1)","Change in sodium per litre = (infusate Na − serum Na) ÷ (TBW + 1)"]],
"s":"Adrogué HJ, Madias NE. Hyponatremia. N Engl J Med 2000;342:1581-1589.",
"y":"2000",
"notes":[["المعادلة بتفترض إن اللتر فضل في الجسم ومفيش فقد مستمر. في SIADH البول بيرجّع الصوديوم، فالرفع بيبقى أقل من المحسوب.","The equation assumes the litre stays in the body and nothing is being lost. In SIADH the urine gives sodium back, so the rise is smaller than calculated."],
["الحد الآمن 8 إلى 10 مليمول/لتر في 24 ساعة، وأقل في المرضى عاليي الخطورة (كبد، سوء تغذية، كحول).","The safe ceiling is 8 to 10 mmol/L in 24 hours, and lower in high-risk patients (liver disease, malnutrition, alcohol)."]]}
];

var CLEXTRA=[{"go":"patient","n":"CrCl — كوكروفت-جولت","ne":"CrCl — Cockcroft-Gault","u":"محسوبة ومحفوظة مع بيانات المريض في شاشة «مريضك»، وبتُستخدم في شاشة الجرعات الكلوية و«قبل ما تكتب الدوا».","ue":"Computed and stored with the patient in the Patient screen, and used by the renal dosing and before-you-prescribe screens."},
{"go":"vent","n":"الوزن المتوقع والحجم","ne":"Predicted body weight and tidal volume","u":"حاسبة الوزن المتوقع (Devine) والحجم 6 مل/كجم موجودة جوه شاشة التهوية.","ue":"The Devine predicted weight and the 6 mL/kg volume calculator sit inside the ventilation screen."},
{"go":"abg","n":"فجوة الأنيونات ووينترز و A-a","ne":"Anion gap, Winter's and A-a gradient","u":"فجوة الأنيونات مع تصحيح الألبومين، ونسبة الدلتا، وPaCO2 المتوقع، وPaO2/FiO2، وفرق A-a — كلهم في شاشة غازات الدم.","ue":"Anion gap with albumin correction, delta ratio, expected PaCO2, PaO2/FiO2 and the A-a gradient all live in the blood gas screen."}];

function clv(v,k){if(!v)return null;var s=v[k];if(s===undefined||s===null)return null;s=String(s).trim();if(s==="")return null;var n=Number(s);return isFinite(n)?n:null;}
function clNum(x,d){if(x===undefined||x===null||!isFinite(x))return "—";var p=Math.pow(10,d===undefined?1:d);var r=Math.round(x*p)/p;return (r%1===0)?String(Math.round(r)):r.toFixed(d===undefined?1:d);}
function clUnit(s,en){return scIsEN()?(s.unitEn||s.unit||""):(s.unit||"");}

function CalcScreen(props){
var H=Ua.createElement;
var st=Ua.useState(null),cur=st[0],setCur=st[1];
var vs=Ua.useState({}),vals=vs[0],setVals=vs[1];
var qs=Ua.useState(""),q=qs[0],setQ=qs[1];
var cs=Ua.useState(0),copied=cs[0],setCopied=cs[1];
function open(id){setCur(id);setVals({});setCopied(0);}
var wrap=function(kids){return H("div",{className:"sc-wrap cl-wrap"},kids);};
var backBtn=H("button",{type:"button",className:"dr-more",key:"back",onClick:props.onBack},scTx("رجوع","Back"));
if(!cur){
  var out=[];
  out.push(H("p",{className:"dr-hint",key:"i"},scTx("حاسبات السرير اللي بتتستخدم في الشيفت: اكتب الأرقام والنتيجة بتظهر وانت بتكتب، وتحتها معناها والخطوة اللي بعدها والمصدر.","The bedside calculations used on a shift: type the numbers, the answer appears as you type, with what it means, the next step and the source underneath.")));
  out.push(H("input",{key:"q",className:"sc-q",type:"search",placeholder:scTx("ابحث عن حاسبة…","Search calculations…"),value:q,onChange:function(e){setQ(e.target.value);}}));
  var needle=(q||"").trim().toLowerCase();
  var hit=function(s){if(!needle)return true;return (s.n+" "+s.ne+" "+s.u+" "+s.ue).toLowerCase().indexOf(needle)>=0;};
  var any=false;
  CLG.forEach(function(g){
    var items=CLD.filter(function(s){return s.g===g.k&&hit(s);});
    if(!items.length)return;
    any=true;
    out.push(H("div",{className:"sc-grp",key:"g"+g.k},scTx(g.ar,g.en)));
    items.forEach(function(s){
      if(s.ext){
        out.push(H("button",{type:"button",key:s.id,className:"sc-row",onClick:function(){if(props.onPick)props.onPick(s.go);}},
          H("span",{className:"sc-nm"},scTx(s.n,s.ne)),
          H("span",{className:"sc-use"},scTx(s.u,s.ue)),
          H("span",{className:"sc-go"},"›")));
        return;
      }
      out.push(H("button",{type:"button",key:s.id,className:"sc-row",onClick:function(){open(s.id);}},
        H("span",{className:"sc-nm"},scTx(s.n,s.ne)),
        H("span",{className:"sc-use"},scTx(s.u,s.ue)),
        H("span",{className:"sc-go"},"›")));
    });
  });
  if(!any)out.push(H("p",{className:"dr-hint",key:"none"},scTx("مفيش حاسبة بالاسم ده.","No calculation with that name.")));
  out.push(H("div",{className:"sc-grp",key:"eg"},scTx("موجود في مكان تاني في التطبيق","Already in the app, elsewhere")));
  CLEXTRA.forEach(function(x,i){
    out.push(H("button",{type:"button",key:"x"+i,className:"sc-row",onClick:function(){if(props.onPick)props.onPick(x.go);}},
      H("span",{className:"sc-nm"},scTx(x.n,x.ne)),
      H("span",{className:"sc-use"},scTx(x.u,x.ue)),
      H("span",{className:"sc-go"},"›")));
  });
  out.push(backBtn);
  return wrap(out);
}
var s=null;
for(var i=0;i<CLD.length;i++){if(CLD[i].id===cur){s=CLD[i];break;}}
if(!s)return wrap([backBtn]);
var res=null;
try{res=s.calc(vals);}catch(e){res=null;}
var top=H("div",{className:"sc-top",key:"top"},
  H("button",{type:"button",className:"sc-back",onClick:function(){setCur(null);}},"‹ "+scTx("الحاسبات","Calculations")),
  H("span",{className:"sc-topname"},scTx(s.n,s.ne)));
top.props.children.push(H("span",{className:"sc-topnum"+(res?"":" sc-topnum--idle"),key:"n"},res?clNum(res.v,res.dec):"—"));
var body=[top];
body.push(H("p",{className:"sc-use sc-use--d",key:"u"},scTx(s.u,s.ue)));
s.inputs.forEach(function(it){
  if(it.type==="sex"){
    var on=vals[it.k]||"m";
    body.push(H("div",{className:"cl-item",key:it.k},
      H("span",{className:"sc-lbl"},scTx(it.l,it.le)),
      H("div",{className:"sc-opts"},
        H("button",{type:"button",className:"sc-opt"+(on==="m"?" sc-opt--on":""),onClick:function(){setVals(function(p){var n2={};for(var k in p)n2[k]=p[k];n2[it.k]="m";return n2;});}},H("span",{className:"sc-ot"},scTx("ذكر","Male"))),
        H("button",{type:"button",className:"sc-opt"+(on==="f"?" sc-opt--on":""),onClick:function(){setVals(function(p){var n2={};for(var k in p)n2[k]=p[k];n2[it.k]="f";return n2;});}},H("span",{className:"sc-ot"},scTx("أنثى","Female"))))));
    return;
  }
  if(it.type==="pick"){
    var cur2=vals[it.k]||it.opts[0][0];
    body.push(H("div",{className:"cl-item",key:it.k},
      H("span",{className:"sc-lbl"},scTx(it.l,it.le)),
      H("div",{className:"sc-opts cl-pick"},it.opts.map(function(o){
        return H("button",{type:"button",key:o[0],className:"sc-opt"+(cur2===o[0]?" sc-opt--on":""),onClick:function(){setVals(function(p){var n2={};for(var k in p)n2[k]=p[k];n2[it.k]=o[0];return n2;});}},H("span",{className:"sc-ot cl-otltr",dir:"ltr"},o[1]));
      }))));
    return;
  }
  body.push(H("label",{className:"cl-item",key:it.k,htmlFor:"cl-"+it.k},
    H("span",{className:"sc-lbl"},scTx(it.l,it.le)+" · "+(it.u||"")),
    H("input",{id:"cl-"+it.k,className:"cl-in",type:"number",inputMode:"decimal",step:"any",
      placeholder:it.ph||"",value:vals[it.k]!==undefined?vals[it.k]:"",
      onChange:function(e){var val=e.target.value;setVals(function(p){var n2={};for(var k in p)n2[k]=p[k];n2[it.k]=val;return n2;});}})));
});
if(res){
  var copyText=scIsEN()
    ? (s.ne+": "+clNum(res.v,res.dec)+(clUnit(res)?" "+clUnit(res):"")+" — "+res.be+". "+res.me+" "+res.xe)
    : (s.ne+": "+clNum(res.v,res.dec)+(clUnit(res)?" "+clUnit(res):"")+" — "+res.ba+". "+res.ma+" "+res.xa);
  body.push(H("div",{className:"sc-band sc-band--"+res.tone,key:"band"},
    H("div",{className:"sc-band-top"},
      H("span",{className:"sc-band-num"},clNum(res.v,res.dec)),
      H("span",{className:"sc-band-of"},clUnit(res)),
      H("span",{className:"sc-band-name"},scTx(res.ba,res.be))),
    (res.extra||[]).map(function(x,i){
      return H("div",{className:"cl-x",key:"x"+i},H("span",{className:"cl-xk"},scTx(x[0],x[1])),H("span",{className:"cl-xv",dir:"ltr"},x[2]));
    }),
    H("div",{className:"sc-band-l"},scTx("المعنى","What it means")),
    H("p",{className:"sc-band-t"},scTx(res.ma,res.me)),
    H("div",{className:"sc-band-l"},scTx("الخطوة اللي بعدها","Next step")),
    H("p",{className:"sc-band-t"},scTx(res.xa,res.xe)),
    H("button",{type:"button",className:"sc-copy",onClick:function(){var ok=scCopy(copyText);setCopied(ok?2:1);}},
      copied===2?scTx("اتنسخت","Copied"):scTx("انسخ النتيجة","Copy the result"))));
}else{
  body.push(H("p",{className:"dr-hint",key:"idle"},scTx("املا الخانات اللي فوق عشان النتيجة تطلع.","Fill the fields above for the result to appear.")));
}
body.push(H("div",{className:"sc-evi",key:"form"},H("div",{className:"sc-evi-h"},scTx("المعادلة","The equation")),
  s.formula.map(function(f,i){return H("p",{className:"abx-line cl-f",dir:"ltr",key:i},scTx(f[0],f[1]));})));
body.push(H("div",{className:"sc-evi",key:"evi"},
  H("div",{className:"sc-evi-h"},scTx("المصدر","Source")+" · "+s.y),
  H("p",{className:"abx-cite"},s.s),
  (s.notes||[]).map(function(k,i){return H("p",{className:"abx-note",key:i},scTx(k[0],k[1]));})));
body.push(H("div",{className:"sc-foot",key:"b"},backBtn));
return wrap(body);
}
