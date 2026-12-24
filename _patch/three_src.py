# -*- coding: utf-8 -*-
"""Sources for the three topics added after the hyponatraemia page:
acute severe asthma ("asthma"), post-arrest care ("rosc"), and the antibiotic
duration table (PR_DATA.duration). Every number on the three screens carries a key
from here, and every entry carries its date and link.
"""

SRC = {
    # ---- acute severe asthma ----
    "bts19": {
        "short": "BTS/SIGN 2019",
        "full": "British Thoracic Society, Scottish Intercollegiate Guidelines Network. British guideline "
                "on the management of asthma. SIGN 158. Edinburgh: SIGN; 2019.",
        "date": "2019",
        "url": "https://www.sign.ac.uk/our-guidelines/british-guideline-on-the-management-of-asthma/",
    },
    "gina25": {
        "short": "GINA 2025",
        "full": "Global Initiative for Asthma. Global strategy for asthma management and prevention, "
                "2025 update. Published June 2025.",
        "date": "06/2025",
        "url": "https://ginasthma.org/2025-gina-strategy-report/",
    },
    "jcm24": {
        "short": "Gayen, J Clin Med 2024",
        "full": "Gayen S, Dachert S, Lashari BH, Gordon M, Desai P, Criner GJ, Cardet JC, Shenoy K. "
                "Critical care management of severe asthma exacerbations. J Clin Med 2024;13(3):859.",
        "date": "01/02/2024",
        "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10856115/",
    },
    # ---- after resuscitation ----
    "erc25": {
        "short": "ERC/ESICM 2025",
        "full": "Nolan JP, Sandroni C, Cariou A, Cronberg T, D'Arrigo S, Haywood K, Hoedemaekers A, "
                "Lilja G, Nikolaou N, Olasveengen TM, Robba C, Skrifvars MB, Swindell P, Soar J. European "
                "Resuscitation Council and European Society of Intensive Care Medicine guidelines 2025: "
                "post-resuscitation care. Resuscitation 2025;215(Suppl 1):110809.",
        "date": "2025",
        "url": "https://doi.org/10.1016/j.resuscitation.2025.110809",
    },
    "erc21": {
        "short": "ERC/ESICM 2021",
        "full": "Nolan JP, Sandroni C, Bottiger BW, et al. European Resuscitation Council and European "
                "Society of Intensive Care Medicine guidelines 2021: post-resuscitation care. "
                "Resuscitation 2021;161:220-269.",
        "date": "2021",
        "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7993077/",
    },
    "ttm2": {
        "short": "TTM2, NEJM 2021",
        "full": "Dankiewicz J, Cronberg T, Lilja G, et al. Hypothermia versus normothermia after "
                "out-of-hospital cardiac arrest. N Engl J Med 2021;384(24):2283-2294.",
        "date": "17/06/2021",
        "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa2100591",
    },
    # ---- antibiotic duration ----
    "cap19": {
        "short": "ATS/IDSA 2019",
        "full": "Metlay JP, Waterer GW, Long AC, et al. Diagnosis and treatment of adults with "
                "community-acquired pneumonia. An official clinical practice guideline of the American "
                "Thoracic Society and Infectious Diseases Society of America. Am J Respir Crit Care Med "
                "2019;200(7):e45-e67.",
        "date": "01/10/2019",
        "url": "https://www.atsjournals.org/doi/10.1164/rccm.201908-1581ST",
    },
    "hap16": {
        "short": "IDSA/ATS 2016",
        "full": "Kalil AC, Metersky ML, Klompas M, et al. Management of adults with hospital-acquired and "
                "ventilator-associated pneumonia: 2016 clinical practice guidelines by the Infectious "
                "Diseases Society of America and the American Thoracic Society. Clin Infect Dis "
                "2016;63(5):e61-e111.",
        "date": "01/09/2016",
        "url": "https://academic.oup.com/cid/article/63/5/e61/2237650",
    },
    "uti10": {
        "short": "IDSA 2010",
        "full": "Gupta K, Hooton TM, Naber KG, et al. International clinical practice guidelines for the "
                "treatment of acute uncomplicated cystitis and pyelonephritis in women: a 2010 update by "
                "the Infectious Diseases Society of America and the European Society for Microbiology and "
                "Infectious Diseases. Clin Infect Dis 2011;52(5):e103-e120.",
        "date": "01/03/2011",
        "url": "https://academic.oup.com/cid/article/52/5/e103/388285",
    },
    "cuti25": {
        "short": "IDSA 2025",
        "full": "Infectious Diseases Society of America. 2025 guideline on management and treatment of "
                "complicated urinary tract infections. Clinical Infectious Diseases 2025;82(Suppl 3).",
        "date": "2025",
        "url": "https://www.idsociety.org/practice-guideline/complicated-urinary-tract-infections/",
    },
    "cauti09": {
        "short": "IDSA 2009",
        "full": "Hooton TM, Bradley SF, Cardenas DD, et al. Diagnosis, prevention, and treatment of "
                "catheter-associated urinary tract infection in adults: 2009 international clinical "
                "practice guidelines from the Infectious Diseases Society of America. Clin Infect Dis "
                "2010;50(5):625-663.",
        "date": "01/03/2010",
        "url": "https://academic.oup.com/cid/article/50/5/625/324341",
    },
    "iai24": {
        "short": "SIS 2024",
        "full": "The Surgical Infection Society guidelines on the management of intra-abdominal infection: "
                "2024 update. Surgical Infections 2024. doi:10.1089/sur.2024.137",
        "date": "2024",
        "url": "https://doi.org/10.1089/sur.2024.137",
    },
    "ssti14": {
        "short": "IDSA 2014",
        "full": "Stevens DL, Bisno AL, Chambers HF, et al. Practice guidelines for the diagnosis and "
                "management of skin and soft tissue infections: 2014 update by the Infectious Diseases "
                "Society of America. Clin Infect Dis 2014;59(2):e10-e52.",
        "date": "15/07/2014",
        "url": "https://academic.oup.com/cid/article/59/2/e10/2895845",
    },
    "dfi23": {
        "short": "IWGDF/IDSA 2023",
        "full": "International Working Group on the Diabetic Foot, Infectious Diseases Society of America. "
                "Guidelines on the diagnosis and treatment of diabetes-related foot infections. 2023.",
        "date": "2023",
        "url": "https://www.idsociety.org/practice-guideline/diabetic-foot-infections/",
    },
    "mrsa11": {
        "short": "IDSA 2011",
        "full": "Liu C, Bayer A, Cosgrove SE, et al. Clinical practice guidelines by the Infectious "
                "Diseases Society of America for the treatment of methicillin-resistant Staphylococcus "
                "aureus infections in adults and children. Clin Infect Dis 2011;52(3):e18-e55.",
        "date": "01/02/2011",
        "url": "https://academic.oup.com/cid/article/52/3/e18/306145",
    },
    "ie15": {
        "short": "AHA 2015",
        "full": "Baddour LM, Wilson WR, Bayer AS, et al. Infective endocarditis in adults: diagnosis, "
                "antimicrobial therapy, and management of complications. A scientific statement from the "
                "American Heart Association. Circulation 2015;132(15):1435-1486.",
        "date": "15/09/2015",
        "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000000296",
    },
    "who25": {
        "short": "WHO 2025",
        "full": "World Health Organization. WHO guidelines on meningitis diagnosis, treatment and care. "
                "Geneva: World Health Organization; 2025.",
        "date": "2025",
        "url": "https://www.ncbi.nlm.nih.gov/books/NBK614844/",
    },
    "cdi17": {
        "short": "IDSA/SHEA 2017",
        "full": "McDonald LC, Gerding DN, Johnson S, et al. Clinical practice guidelines for Clostridium "
                "difficile infection in adults and children: 2017 update by the Infectious Diseases Society "
                "of America and the Society for Healthcare Epidemiology of America. Clin Infect Dis "
                "2018;66(7):e1-e48.",
        "date": "01/04/2018",
        "url": "https://academic.oup.com/cid/article/66/7/e1/4855916",
    },
    "fn10": {
        "short": "IDSA 2010",
        "full": "Freifeld AG, Bow EJ, Sepkowitz KA, et al. Clinical practice guideline for the use of "
                "antimicrobial agents in neutropenic patients with cancer: 2010 update by the Infectious "
                "Diseases Society of America. Clin Infect Dis 2011;52(4):e56-e93.",
        "date": "01/02/2011",
        "url": "https://academic.oup.com/cid/article/52/4/e56/382256",
    },
    "ssc21": {
        "short": "Surviving Sepsis 2021",
        "full": "Evans L, Rhodes A, Alhazzani W, et al. Surviving Sepsis Campaign: international guidelines "
                "for management of sepsis and septic shock 2021. Intensive Care Med 2021;47(11):1181-1247.",
        "date": "02/10/2021",
        "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8486643/",
    },
}

UI_INTRO = {
    "ar": "اتناشر بروتوكول، كل واحد شاشة واحدة: الخطوات بالترتيب، والرقم اللي بيحرّك كل خطوة، "
          "ومصدر كل جرعة وسنته. وأي حاجة الدليل سايبها مفتوحة مكتوب إنها مفتوحة، ومش باحطّ فيها رقم من عندي.",
    "en": "Twelve protocols, one screen each: the steps in order, the number that moves each step, "
          "and the source and year on every dose. Anything the guideline leaves open is marked "
          "open, not filled in by me.",
}
