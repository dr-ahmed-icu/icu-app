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
}

UI_INTRO = {
    "ar": "تسعة بروتوكولات، كل واحد شاشة واحدة: الخطوات بالترتيب، والرقم اللي بيحرّك كل خطوة، "
          "ومصدر كل جرعة وسنته. وأي حاجة الدليل سايبها مفتوحة مكتوب إنها مفتوحة، ومش باحطّ فيها رقم من عندي.",
    "en": "Nine protocols, one screen each: the steps in order, the number that moves each step, "
          "and the source and year on every dose. Anything the guideline leaves open is marked "
          "open, not filled in by me.",
}
