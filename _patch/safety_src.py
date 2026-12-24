# -*- coding: utf-8 -*-
"""Content for the safety strip: six label-backed cells for three drugs.

Every `q` and `more` string must be a verbatim substring of that drug's own
FDA label text, whitespace-normalised. The build refuses to run otherwise.
`sec` is the label's own section number. `der` marks a cell whose wording sits
inside the warnings rather than in a section dedicated to that condition, so
the cell can say so out loud.
"""

DRUGS = {
    "esmolol": {
        "route": 0,
        "date": "23/06/2023",
        "cells": [
            {"k": "pregnancy", "s": "section", "sec": "8.1",
             "q": "There are no adequate and well-controlled studies in pregnant women.",
             "more": "Esmolol hydrochloride injection should be used during pregnancy only if the potential benefit justifies the potential risk to the fetus."},
            {"k": "lactation", "s": "section", "sec": "8.3",
             "q": "It is not known whether this drug is excreted in human milk."},
            {"k": "g6pd", "s": "none", "sec": ""},
            {"k": "htn", "s": "indication", "sec": "1.2",
             "q": "Control of perioperative tachycardia and hypertension"},
            {"k": "dm", "s": "warn", "sec": "5.6", "der": 1,
             "q": "Beta-blockers may prevent early warning signs of hypoglycemia, such as tachycardia, and increase the risk for severe or prolonged hypoglycemia at any time during treatment, especially in patients with diabetes mellitus or children and patients who are fasting (i.e., surgery, not eating regularly, or are vomiting)."},
            {"k": "asthma", "s": "warn", "sec": "5.5", "der": 1,
             "q": "Patients with reactive airways disease should, in general, not receive beta blockers."},
        ],
    },
    "albuterol": {
        "route": 0,
        "date": "31/12/2024",
        "cells": [
            {"k": "pregnancy", "s": "section", "sec": "8.1",
             "q": "Available data from epidemiological studies and postmarketing case reports of pregnancy outcomes following inhaled albuterol use do not consistently demonstrate a risk of major birth defects or miscarriage."},
            {"k": "lactation", "s": "section", "sec": "8.2",
             "q": "There are no available data on the presence of albuterol or the components of Albuterol Sulfate HFA in human milk, the effects on the breastfed child, or the effects on milk production."},
            {"k": "g6pd", "s": "none", "sec": ""},
            {"k": "htn", "s": "warn", "sec": "5.4", "der": 1,
             "q": "Therefore, Albuterol Sulfate HFA, like all other sympathomimetic amines, should be used with caution in patients with underlying cardiovascular disorders, especially coronary insufficiency, cardiac arrhythmias, and hypertension."},
            {"k": "dm", "s": "warn", "sec": "5", "der": 1,
             "q": "Hypokalemia and changes in blood glucose may occur."},
            {"k": "asthma", "s": "indication", "sec": "1.1",
             "q": "Albuterol Sulfate HFA Inhalation Aerosol is indicated for the treatment or prevention of bronchospasm in adult and pediatric patients aged 4 years and older with reversible obstructive airway disease."},
        ],
    },
    "methylene blue": {
        "route": 0,
        "date": "27/01/2025",
        "cells": [
            {"k": "pregnancy", "s": "section", "sec": "8.1",
             "q": "Methylene blue injection may cause fetal harm when administered to a pregnant woman."},
            {"k": "lactation", "s": "section", "sec": "8.2",
             "q": "Discontinue breast-feeding for up to 8 days after treatment."},
            {"k": "g6pd", "s": "contra", "sec": "4",
             "q": "Patients with glucose-6-phosphate dehydrogenase deficiency (G6PD) due to the risk of hemolytic anemia"},
            {"k": "htn", "s": "none", "sec": ""},
            {"k": "dm", "s": "none", "sec": ""},
            {"k": "asthma", "s": "none", "sec": ""},
        ],
    },
}

# Strings the interface adds. Arabic is the authored language; English mode needs
# every one of these in the app's dictionary or the strip stays Arabic in English.
DICT = [
    ("قبل الجرعة", "Before the dose"),
    ("الأمان في نظرة", "Safety at a glance"),
    ("ست خانات من نص النشرة نفسها. الرقم جنب كل خانة هو رقم القسم، واللي النشرة ما بتتكلمش عنه مكتوب «غير مذكور».",
     "Six cells, all from the label itself. The number beside each cell is its section, and a condition the label never addresses says so rather than being guessed."),
    ("نقص G6PD", "G6PD deficiency"),
    ("الضغط", "Blood pressure"),
    ("السكر", "Diabetes"),
    ("الربو", "Asthma"),
    ("في الموانع", "In contraindications"),
    ("في التحذير المبرز", "In the boxed warning"),
    ("في التحذيرات", "In warnings"),
    ("قسم في النشرة", "Label section"),
    ("مؤشر استخدام", "Approved indication"),
    ("النشرة مش بتذكرها", "Not in the label"),
    ("القسم", "Section"),
    ("الموانع", "Contraindications"),
    ("التحذير المبرز", "Boxed warning"),
    ("الفئات الخاصة", "Specific populations"),
    ("من نص النشرة حرفيًا", "Verbatim from the label"),
    ("الخانة دي متجمّعة من التحذيرات، مش من قسم مخصص للحالة.",
     "This cell comes from the warnings, not from a section dedicated to the condition."),
    ("دوّرنا في الموانع والتحذيرات والفئات الخاصة وقسمي الحمل والرضاعة. مفيش ذكر للحالة دي في النشرة، والتطبيق مش بيحط حكم من عنده.",
     "Searched the contraindications, warnings, specific populations, pregnancy and lactation sections. The label never mentions this condition, and the app does not substitute a verdict of its own."),
    ("المصدر: نشرة FDA للدوا ده", "Source: the FDA label for this drug"),
    ("أرقام الخانات هي أقسام النشرة نفسها، وتقدر تفتح النشرة كاملة من كارت المصدر تحت.",
     "the cell numbers are the label's own sections; open the full label from the source card below."),
    ("باقي النشرة", "The rest of the label"),
]
