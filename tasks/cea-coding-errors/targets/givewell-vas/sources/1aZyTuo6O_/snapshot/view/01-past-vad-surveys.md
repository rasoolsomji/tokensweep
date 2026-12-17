# Past VAD surveys

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="VAD data sources for HKI countries reported in WHO Micronutrients Database, part of the Vitamin and Mineral Nutrition Information Systems (VMNIS)" [note]
[2] B="Burkina Faso" | C="Cameroon" | D="Cote d'Ivoire" | E="Democratic Republic of the Congo" | F="Guinea" | G="Kenya" | H="Madagascar" | I="Mali" | J="Mozambique" | K="Niger" | L="Angola" | M="Chad" | N="Togo" | O="Uganda"
[3] A="National VAD Results"
[4] A="National VAD survey available in VMNIS?" | B="N" | C:E="Y" | F="N" | G:H="Y" | I="N" | J="Y" | K="N" | L="Y" | M:N="N" | O="Y"
[5] A="National VAD prevalence, 1st survey" | B="n/a" | F="n/a" | I="n/a" | K="n/a" | M:N="n/a"
    C:E,G:H,J,L,O  entered values: C=0.39, D=0.24, E=0.61, G=0.41, H=0.42, J=0.69, L=0.64, O=0.28
[6] A="Year, 1st survey" | B="n/a" | F="n/a" | I="n/a" | K="n/a" | M:N="n/a"
    C:E,G:H,J,L,O  entered values: C=2000, D=2007, E=1999, G=1994, H=2000, J=2002, L=1999, O=2001
[7] A="Age range, 1st survey" | B="n/a" | C="12-71 mos" | D="6-59 mos" | E="6-36 mos" | F="n/a" | G="6-72 mos" | H="6-59" | I="n/a" | J="6-59 mos" | K="n/a" | L="0-60 mos" | M:N="n/a" | O="6-59 mos"
[8] A="Sample size, 1st survey" | B="n/a" | F="n/a" | I="n/a" | K="n/a" | M:N="n/a"
    C:E,G:H,J,L,O  entered values: C=2375, D=782, E=601, G=6425, H=589, J=705, L=765, O=859
[9] A="National VAD prevalence, 2nd survey" | B="n/a" | D:F="n/a" | H:N="n/a"
    C,G,O  entered values: C=0.35, G=0.84, O=0.2
[10] A="Year, 2nd survey" | B="n/a" | D:F="n/a" | H:N="n/a"
    C,G,O  entered values: C=2009, G=1999, O=2006
[11] A="Age range, 2nd survey" | B="n/a" | C="12-59 mos" | D:F="n/a" | G="2-60 mos" | H:N="n/a" | O="6-59 mos"
[12] A="Sample size, 2nd survey" | B="n/a" | D:F="n/a" | H:N="n/a"
    C,G,O  entered values: C=838, G=945, O=2460
[13] A="National VAD prevalence, 3rd survey" | B:F="n/a" | H:N="n/a"
    G,O  entered values: G=0.09, O=0.38
[14] A="Age range, 3rd survey" | B:F="n/a" | G="6-59 mos" | H:N="n/a" | O="6-59 mos"
[15] A="Year, 3rd survey" | B:F="n/a" | H:N="n/a"
    G,O  entered values: G=2011, O=2011
[16] A="Sample size, 3rd survey" | B:F="n/a" | H:N="n/a"
    G,O  entered values: G=918, O=2091
[17] A="Average VAD rate across all past surveys" | B="n/a" | F="n/a" | I="n/a" | K="n/a" | M:N="n/a"
    C:E,G:H,J,L,O  =average(C5,C9,C13)   <- as written in C17  fmt 0%
        values: C=0.37, D=0.24, E=0.61, G=0.4466666667, H=0.42, J=0.69, L=0.64, O=0.2866666667
[18] A="VAD rate in most recent survey" | I="n/a" | K="n/a" | M:N="n/a"
    B,G,O  =B13   <- as written in B18  (pattern 1 of 3 in this row)
        values: B=n/a, G=0.09, O=0.38
    C  =C9   <- as written in C18  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.35
    D:F,H,J,L  =D5   <- as written in D18  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.24, E=0.61, F=n/a, H=0.42, J=0.69, L=0.64
[19] A="Year of most recent survey" | M:N="n/a"
    B,D:F,H:L  =B6   <- as written in B19  (pattern 1 of 3 in this row)
        values: B=n/a, D=2007, E=1999, F=n/a, H=2000, I=n/a, J=2002, K=n/a, L=1999
    C  =C10   <- as written in C19  (pattern 2 of 3 in this row)
        values: C=2009
    G,O  =G15   <- as written in G19  (pattern 3 of 3 in this row)
        values: G=2011, O=2011
[20] A="Type of biomarker used" | B="n/a" | C="Serum retinol (2000), RBP (2009)" | D="RBP" | E="Serum retinol" | F="n/a" | G="Serum retinol (1999), RBP (2011)" | H="Serum retinol" | L="Serum retinol" | O="Serum retinol (2001); RBP (2006 and 2011)"
[21] A="Notes" | E="Small sample size. No mention of correction for inflammation. Missing 3 provinces due to instability at time of mapping. Designed to be nationally representative but samples not collected from clusters in Oriental and Maniema provinces and Tanganyika district due to war. Data collected in 18 of the 30 health zones, covering 8 of the 11 provinces." | G="1994 survey included all provinces and made no mention of controlling for inflammation." | L="No mention of adjusting for information" | O="Survey limited to 41 out of 45 districts in Uganda, exlcuding districts of Kasese, Bundibugyo, Gulu, and Kitgum for security reasons. Survey covered 95% of the total population."
[22] A="References" | C="Source: Helen Keller International Cameroun, Ministère de la Sante Publique du Cameroun, UNICEF. Enquête nationale sur les carences en micronutriments et les habitudes de consommation des aliments fortifiables [National survey of micronutrient status and consumption of fortifiable foods]. Yaoundé (Cameroon): Helen Keller International; 2011. (for 2009 survey) The VMNIS database does not list a spe…" | D="Tschannen AB, Rohner F, Gohou V, Bosso E, Malan A. Enquête nationale sur l'anémie et les carences en vitamine A et fer en Côte d'Ivoire (Rapport final) [National survey on anaemia and iron and vitamin A deficiency in Côte d'Ivoire (final report)]. Abidjan: Ministère de la Santé et de l'Hygiène Publique, Helen Keller International; 2010 (in French)." | E="National bureau of health estimates. Ministère de la Santé, Bureau National TDCI, UNICEF, CEPLANUT. Importance de la carence en vitamine A en Republique Democratique du Congo. Kinshasa: Ministère de la Santé; 2000 (in French)." | G="Gitau W. Report of the National Micronutrient Survey - February to August 1994. Nairobi: University of Nairobi; 1995; Mwaniki DL, Omwega AM, Muniu EM, Mutunga JN, Akelola R, Shako BR et al. Anaemia and status of iron, vitamin A and zinc in Kenya. The 1999 National Survey. Nairobi: Ministry of Health; 2002; The Kenya National Micronutrient Survey 2011. Nairobi: Ministry of Health; 2012." | H="MOST, USAID Micronutrient Program. Enquête sur la carence en vitamine A chez les femmes et les enfants et enquête sur l’anémie chez les ecoliers de 6 à 14 ans, Madagascar 2000. Washington DC: U.S. Agency for International Development; 2001." | J="Maputo: National Directorate of Health, Ministry of Health; 2006." | L="UNICEF, Ministry of Health [Republic of Angola]. Assessing vitamin A and iron deficiency aneamia, nutritional aneamia among children aged 0 to 60 months in the Republic of Angola. Technical Report. Luanda: Ministry of Health, Angola; 2000." | O="Uganda Demographic and Health Survey 2000- 2001. Calverton: Uganda Bureau of Statistics and ORC Macro; 2001."
[24] A="Regional VAD results (if national unavailable)"
[25] A="Regional VAD survey available?" | B="Y" | C:E="n/a" | F="N" | G:H="n/a" | I="Y" | J="n/a" | K="N" | L="n/a" | M="Y" | N="N" | O="n/a"
[26] A="Average regional VAD prevalence" | C:H="n/a" | J:L="n/a" | N:O="n/a"
    B  =average(0.306,0.184)   <- as written in B26  fmt 0.0%
        values: B=0.245
    I  entered values: I=0.771  fmt 0.0%
    M  entered values: M=0.28  fmt 0%
[27] A="Year" | H="n/a"
    B,I,M  entered values: B=2010, I=1997, M=2008
    C:G,J:L  EMPTY (no value, no formula)
[28] A="Type of indicator used in survey" | B="Serum retinol" | H="n/a" | I="MRDR and serum retinol" | M="Serum retinol"
[29] A="Sample size" | H="n/a"
    B,I,M  entered values: B=180, I=1510, M=288
    C:G,J:L  EMPTY (no value, no formula)
[30] A="Notes" | B="V. small study" | H="n/a" | I="Narrow geographic focus" | M="Very small study with limited information value. However, a more recent 2012 VAD survey of adults in Chad (Crump et al. 2017) finds a similar 24% VAD rate."
[31] A="Reference" | B="Martin-Prevel et al. 2016" | H="n/a" | I="Schemann et al. 2002" | M="Bechir et al. 2012"
[33] A="Xerophthalmia"
[34] A="National xerophthalmia survey available in VMNIS?" | B:C="N" | D="Y" | E:F="N" | G="Y" | I="N (regional available)" | K="Y"
[35] A="Years" | D="2007 (same as above)" | K="1992, 2000"
    G,I  entered values: G=1994, I=1997
[37] A="Prevalence of vitamin A deficiency in most recent VAD survey result for under-5 children"
    B:N  =IF(B18<>"n/a",index($B18:$O18,match(B2,$B2:C2,FALSE)),B26)   <- as written in B37  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.245, C=0.35, D=0.24, E=0.61, F=n/a, G=0.09, H=0.42, I=0.771, J=0.69, K=n/a, L=0.64, M=0.28, N=n/a
    O  =IF(O18<>"n/a",index($B18:$O18,match(O2,$B2:$O2,FALSE)),O26)   <- as written in O37  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.38
```
