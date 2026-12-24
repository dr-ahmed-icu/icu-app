# -*- coding: utf-8 -*-
"""Sources and intro line for the two new ICU topic pages:
- "op"  organophosphate poisoning  (new page)
- "tt"  tetanus                    (new page)

Every dose and number carries a source key from PR_DATA.src, and every source entry carries its
date and link. Anything the sources leave open is written as open instead of being filled in.
"""

SRC = {
    "edd08": {
        "short": "Eddleston, Lancet 2008",
        "full": "Eddleston M, Buckley NA, Eyer P, Dawson AH. Management of acute organophosphorus "
                "pesticide poisoning. Lancet 2008;371(9612):597-607.",
        "date": "16/02/2008",
        "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC2493390/",
    },
    "who08": {
        "short": "WHO 2008",
        "full": "Clinical management of acute pesticide intoxication: prevention of suicidal behaviours. "
                "World Health Organization, Geneva, 2008.",
        "date": "2008",
        "url": "https://www.who.int/publications/i/item/9789241597456",
    },
    "epa13": {
        "short": "US EPA 2013",
        "full": "Recognition and Management of Pesticide Poisonings, 6th edition. US Environmental "
                "Protection Agency, 2013. Chapter 5: Organophosphates.",
        "date": "2013",
        "url": "https://www.epa.gov/sites/default/files/documents/rmpp_6thed_ch5_organophosphates.pdf",
    },
    "sp23": {
        "short": "StatPearls 2023",
        "full": "Tobarran A, Bhatt R, Balasundaram P. Organophosphate Toxicity. StatPearls, NCBI "
                "Bookshelf, last update 12 November 2023.",
        "date": "12/11/2023",
        "url": "https://www.ncbi.nlm.nih.gov/books/NBK470430/",
    },
    "who10t": {
        "short": "WHO 2010",
        "full": "Current recommendations for treatment of tetanus during humanitarian emergencies. "
                "WHO technical note WHO/HSE/GAR/DCE/2010.2, World Health Organization, January 2010.",
        "date": "01/2010",
        "url": "https://www.who.int/publications/i/item/WHO-HSE-GAR-DCE-2010-2",
    },
    "lan25t": {
        "short": "Lancet ID 2025",
        "full": "Sudarshan R, Sayo AR, Renner DR, et al. Tetanus: recognition and management. "
                "Lancet Infect Dis 2025;25(11):e645-e657 (online 18 June 2025).",
        "date": "18/06/2025",
        "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7617864/",
    },
    "ukhsa23": {
        "short": "UKHSA 2023",
        "full": "UK Health Security Agency. Guidance on the management of suspected tetanus cases and "
                "the assessment and management of tetanus-prone wounds. Updated 18 September 2023.",
        "date": "18/09/2023",
        "url": "https://www.gov.uk/government/publications/tetanus-advice-for-health-professionals/"
               "guidance-on-the-management-of-suspected-tetanus-cases-and-the-assessment-and-management-of-tetanus-prone-wounds",
    },
    "ese14": {
        "short": "ESE 2014",
        "full": "Spasovski G, Vanholder R, Allolio B, et al. Clinical practice guideline on diagnosis and "
                "treatment of hyponatraemia. Eur J Endocrinol 2014;170(3):G1-G47 (European Society of "
                "Endocrinology, European Renal Association, European Society of Intensive Care Medicine).",
        "date": "2014",
        "url": "https://www.european-renal-best-practice.org/sites/default/files/u33/"
               "short%20version%20hyponatraemia%20English%20FINAL.pdf",
    },
    "sfe22": {
        "short": "Society for Endocrinology 2022",
        "full": "Ball S, Barth J, Levy M and the Society for Endocrinology Clinical Committee. Emergency "
                "management of severe and moderately severely symptomatic hyponatraemia in adult patients. "
                "Society for Endocrinology, 2022.",
        "date": "2022",
        "url": "https://www.endocrinology.org/media/xhrhxhxm/emergency-management-of-severe-and-"
               "moderately-severely-symptomatic-hyponatraemia-in-adult-patients-2022.pdf",
    },
    "sterns23": {
        "short": "Sterns, CJASN 2023",
        "full": "Sterns RH, Rondon-Berrios H, Adrogu\u00e9 HJ, et al. Treatment guidelines for hyponatremia: "
                "stay the course. Clin J Am Soc Nephrol 2024;19(1):129-135 (published online 28 June 2023).",
        "date": "28/06/2023",
        "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10843202/",
    },
    "bastos23": {
        "short": "Bastos & Rocha 2023",
        "full": "Pires Bastos A, Rocha PN. Osmotic demyelination as a complication of hyponatremia "
                "correction: a systematic review. J Bras Nefrol 2024;46(1):47-55 (published online 28 July 2023).",
        "date": "28/07/2023",
        "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10962407/",
    },
    "pseudo23": {
        "short": "Aziz, J Clin Med 2023",
        "full": "Aziz F, Sam R, Lew SQ, et al. Pseudohyponatremia: mechanism, diagnosis, clinical "
                "associations and management. J Clin Med 2023;12(12):4076.",
        "date": "15/06/2023",
        "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10299669/",
    },
}

UI_INTRO = {
    "ar": "عشرة بروتوكولات، كل واحد شاشة واحدة: الخطوات بالترتيب، والرقم اللي بيحرّك كل خطوة، "
          "ومصدر كل جرعة وسنته. وأي حاجة الدليل سايبها مفتوحة مكتوب إنها مفتوحة، ومش باحطّ فيها رقم من عندي.",
    "en": "Ten protocols, one screen each: the steps in order, the number that moves each step, "
          "and the source and year on every dose. Anything the guideline leaves open is marked "
          "open, not filled in by me.",
}
