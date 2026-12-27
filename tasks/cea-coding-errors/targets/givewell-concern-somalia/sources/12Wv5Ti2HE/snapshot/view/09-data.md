# Data

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Lifeboat data"
[2] A="This data reflects the number of people that ALIMA believes they can reach with this grant specifically"
[3] A="Consultation type" | B="No. consultations" [note] | C="% of total consultations"
[4] A="Oupatient peds"
    B  entered values: B=30949
    C  =B4/$B$14   <- as written in C4  fmt 0.00%
        values: C=0.3415175123
[5] A="Outpatient non-peds"
    B  entered values: B=30906
    C  =B5/$B$14   <- as written in C5  fmt 0.00%
        values: C=0.3410430138
[6] A="Inpatient peds"
    B  entered values: B=5617
    C  =B6/$B$14   <- as written in C6  fmt 0.00%
        values: C=0.0619827415
[7] A="Uncomplicated SAM"
    B  entered values: B=5136
    C  =B7/$B$14   <- as written in C7  fmt 0.00%
        values: C=0.05667497959
[8] A="Complicated SAM"
    B  entered values: B=2222
    C  =B8/$B$14   <- as written in C8  (pattern 1 of 2 in this row)  fmt 0.00%
        values: C=0.02451943237
    D  =B8/(B7+B8)   <- as written in D8  (pattern 2 of 2 in this row)
        values: D=0.3019842348
[9] A="Antenatal"
    B  entered values: B=8014
    C  =B9/$B$14   <- as written in C9  fmt 0.00%
        values: C=0.08843327227
[10] A="Assisted deliveries"
    B  entered values: B=3318
    C  =B10/$B$14   <- as written in C10  fmt 0.00%
        values: C=0.03661362583
[11] A="Complicated deliveries"
    B  entered values: B=501
    C  =B11/$B$14   <- as written in C11  fmt 0.00%
        values: C=0.005528458873
[12] A="C-sections"
    B  entered values: B=70
    C  =B12/$B$14   <- as written in C12  fmt 0.00%
        values: C=0.0007724393635
[13] A="Neonatal care"
    B  entered values: B=3889
    C  =B13/$B$14   <- as written in C13  fmt 0.00%
        values: C=0.04291452407
[14] A="Total number consultations"
    B  =sum(B4:B13)   <- as written in B14
        values: B=90622
[16] A="2024 historical data"
[17] A="This data is the 2024 data across areas (Makary and Mokolo, and below split by health facility within each region. I use this data to sense check the lifeboat data)." | H="Données 2024 (12 mois)" | I="MOKOLO" | J="MAKARY"
[18] A="Activities" | B="Mokolo (Number)" | C="Makary (Number)" | D="Total" | H="ACTIVITÉS" | I:J="Nombre" | K="Total"
[19] A="SAM (Severe Acute Malnutrition)" | H="MAS" | K="11 355"
    B:D  entered values: B=2984, C=8371, D=11355  fmt #,##0
    I:J  entered values: I=2984, J=8371
    E:G  EMPTY (no value, no formula)
[20] A="MAM (Moderate Acute Malnutrition)" | H="MAM"
    B:D  entered values: B=2003, C=13078, D=15081  fmt #,##0
    I:K  entered values: I=2003, J=13078, K=15081
    E:G  EMPTY (no value, no formula)
[21] A="CMAM (Community Management of Acute Malnutrition)*" | H="PCIMA"
    B:D  entered values: B=4987, C=21449, D=26436  fmt #,##0
    I:K  entered values: I=4987, J=21449, K=26436
    E:G  EMPTY (no value, no formula)
[22] A="OPD under 5 years (Outpatient Department for children under 5)" | H="OPD -5 ans"
    B:D  entered values: B=11200, C=53142, D=64342  fmt #,##0
    I:K  entered values: I=11200, J=53142, K=64342
    E:G  EMPTY (no value, no formula)
[23] A="OPD over 5 years (Outpatient Department for patients over 5)" | H="OPD +under-5ans"
    B:D  entered values: B=3335, C=17449, D=20784  fmt #,##0
    I:K  entered values: I=3335, J=17449, K=20784
    E:G  EMPTY (no value, no formula)
[24] A="IPD pedia (Inpatient Department pediatrics)" | H="IPD pedia"
    B:D  entered values: B=4380, C=3453, D=7833  fmt #,##0
    I:K  entered values: I=4380, J=3453, K=7833
    E:G  EMPTY (no value, no formula)
[25] A="Malaria ACT (Artemisinin-based Combination Therapy for malaria)" | H="Palu ACT"
    B:D  entered values: B=3810, C=8074, D=11884  fmt #,##0
    I:K  entered values: I=3810, J=8074, K=11884
    E:G  EMPTY (no value, no formula)
[26] A="ARI antibiotics (Acute Respiratory Infection treated with antibiotics)" | H="IRA antibiotic"
    B:D  entered values: B=3674, C=25585, D=29259  fmt #,##0
    I:K  entered values: I=3674, J=25585, K=29259
    E:G  EMPTY (no value, no formula)
[27] A="Diarrhea" | H="Diarrhée"
    B:D  entered values: B=3635, C=16935, D=20570  fmt #,##0
    I:K  entered values: I=3635, J=16935, K=20570
    E:G  EMPTY (no value, no formula)
[28] A="Total consultations" | H="Total de consultations"
    B:D,K  entered values: B=23902, C=95493, D=119395, K=119395  fmt #,##0
    I:J  entered values: I=23902, J=95493
    E:G  EMPTY (no value, no formula)
[29] A="% of CMAM out of total consultations" | H="% de PCIMA sur les consultations"
    B:D,I:K  entered values: B=0.21, C=0.22, D=0.22, I=0.21, J=0.22, K=0.22  fmt 0%
    E:G  EMPTY (no value, no formula)
[30] A="% ACT (malaria treatment)" | H="% ACT"
    B:D,I:K  entered values: B=0.16, C=0.08, D=0.1, I=0.16, J=0.08, K=0.1  fmt 0%
    F  =(0.3*B22)+(0.3*C22)+(0.3*B23)+(0.3*C23)+(0.3*B24)+(0.3*C24)   <- as written in F30  (pattern 1 of 2 in this row)
        values: F=27887.7
    G  =sum(C19:C27)   <- as written in G30  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=167536
    E  EMPTY (no value, no formula)
[31] A="% ARI Antibiotics" | H="% IRA Antibiotic"
    B:D,I:K  entered values: B=0.15, C=0.27, D=0.25, I=0.15, J=0.27, K=0.25  fmt 0%
    F  =F30/D28   <- as written in F31  fmt 0.00%
        values: F=0.2335751078
    E,G  EMPTY (no value, no formula)
[32] A="% ORS/Albendazole/Zinc**" | H="% SRO/Albenda/ Zinc"
    B:D,I:K  entered values: B=0.15, C=0.18, D=0.17, I=0.15, J=0.18, K=0.17  fmt 0%
    E:G  EMPTY (no value, no formula)
[33]
    B:D  =sum(B29:B32)   <- as written in B33  fmt 0%
        values: B=0.67, C=0.75, D=0.74
[35] A="Mokolo clinic data on consultations"
[36] A="Health Facility" | B="Population 2025" | C="Outpatient Dept. 0-5 years" | D="Outpatient Dept. 5+ years" | E="Inpatient Dept. 0-5 years" | F="Simple Severe Acute Malnutrition" | G="Severe Acute Malnutrition with complications" | H="First Antenatal Care visit" | I="Second Antenatal Care visit" | J="Delivery" | K="Delivery with complications" | L="Cesarean section" | M="Psychosocial care" | N="Health education sessions" | O="Referrals" | P="Available Human Resources"
[37] A="MOKOLO HEALTH DISTRICT"
[38] A="Regional Annex Hospital Mokolo" | B:D="N/A" | H="N/A" | K="N/A"
    E,G,I,N  entered values: E=4380, G=2026, I=1265, N=6340  fmt #,##0
    F,J,L:M,O:P  entered values: F=0, J=697, L=18, M=61, O=44, P=54
[39] A="Gadala" | G="-" | L="N/A" | P="5 CHWs, 5 Birth Attendants, 1 Psychosocial Agent"
    B:C,N  entered values: B=9732, C=1333, N=5450  fmt #,##0
    D:F,H:K,M,O  entered values: D=0, E=0, F=191, H=681, I=632, J=350, K=23, M=109, O=15
[40] A="Ldamang" | G="-" | H:L="N/A" | P="9 CHWs, 1 Psychosocial Agent"
    B:C,N  entered values: B=19333, C=2792, N=8772  fmt #,##0
    D:F,M,O  entered values: D=0, E=0, F=359, M=145, O=12
[41] A="Mokolo 2" | G="-" | H:L="N/A" | O="-" | P="13 CHWs, 2 Psychosocial Agents"
    B,N  entered values: B=12629, N=5670  fmt #,##0
    C:F,M  entered values: C=815, D=0, E=0, F=164, M=88
[42] A="Zamay-Grede" | G="-" | L="N/A" | P="8 CHWs, 6 Birth Attendants, 1 Psychosocial Agent"
    B:C,N  entered values: B=10950, C=2197, N=5600  fmt #,##0
    D:F,H:K,M,O  entered values: D=0, E=0, F=153, H=607, I=538, J=316, K=18, M=76, O=18
[43] A="Tourou" | G="-" | L="N/A" | O:P="-"
    B,N  entered values: B=9546, N=1011  fmt #,##0
    C:F,H:K,M  entered values: C=351, D=0, E=0, F=42, H=100, I=95, J=31, K=6, M=129
[44] A="Mobile Clinic Sirak" | G="-" | H:L="N/A" | P="-"
    B:D,N  entered values: B=14744, C=3712, D=3335, N=2134  fmt #,##0
    E:F,M,O  entered values: E=0, F=49, M=116, O=15
[45] A="TOTAL" | B="-" | P="-"
    C:E,G:J,N  entered values: C=11200, D=3335, E=4380, G=2026, H=1388, I=2530, J=1394, N=34977  fmt #,##0
    F,K:M,O  entered values: F=958, K=47, L=18, M=724, O=104
[47] A="Markary clinic data on consultations"
[48] A="Health Facility" | B="Population 2025" | C="Outpatient Dept. 0-5 years" | D="Outpatient Dept. 5+ years" | E="Inpatient Dept. 0-5 years" | F="Severe Acute Malnutrition" | G="Severe Acute Malnutrition with complications" | H="First Antenatal Care visit" | I="Second Antenatal Care visit" | J="Fourth Antenatal Care visit" | K="Delivery" | L="Delivery with complications" | M="Cesarean section" | N="Psychosocial care" | O="Health education sessions" | P="Referrals" | Q="Available Human Resources"
[49] A="MAKARY"
[50] A="Makary Health Center" | P="-" | Q="4 (1 Nurse Aid; 2 CHWs; 1 Hygienist)"
    B:D,H:J  entered values: B=33382, C=3623, D=4666, H=1525, I=1858, J=1074  fmt #,##0
    E:G,K:O  entered values: E=345, F=204, G=7, K=550, L=80, M=52, N=180, O=4
[51] A="Bomboyo" | Q="4 (1 Midwife; 2 CHWs; 1 Hygienist)"
    B:D  entered values: B=10635, C=2071, D=1398  fmt #,##0
    E:P  entered values: E=27, F=55, G=19, H=511, I=133, J=33, K=0, L=0, M=110, N=10, O=387, P=70
[52] A="Amchilga" | Q="4 (1 Midwife; 2 CHWs; 1 Hygienist)"
    B:D  entered values: B=17638, C=2857, D=5113  fmt #,##0
    E:P  entered values: E=51, F=119, G=7, H=872, I=370, J=428, K=335, L=9, M=87, N=61, O=74, P=0
[53] A="Bodo" | Q="5 (1 Midwife; 1 Nurse; 2 CHWs; 1 Hygienist)"
    B:D  entered values: B=27059, C=3790, D=1791  fmt #,##0
    E:P  entered values: E=36, F=57, G=57, H=472, I=256, J=288, K=73, L=0, M=90, N=36, O=124, P=0
[54] A="Ngouma" | Q="4 (1 Nurse Aid; 2 CHWs; 1 Hygienist)"
    B:D  entered values: B=20552, C=3219, D=2851  fmt #,##0
    E:P  entered values: E=44, F=114, G=17, H=976, I=980, J=446, K=207, L=0, M=93, N=13, O=10, P=4
[55] A="Biamo" | Q="5 (1 Midwife; 1 Nurse; 2 CHWs; 1 Hygienist)"
    B:D  entered values: B=22843, C=3638, D=7464  fmt #,##0
    E:P  entered values: E=0, F=0, G=14, H=329, I=886, J=354, K=174, L=35, M=879, N=6, O=117, P=0
[56] A="Woulky" | Q="5 (1 Midwife; 1 Nurse; 2 CHWs; 1 Hygienist)"
    B:D  entered values: B=21359, C=2681, D=2084  fmt #,##0
    E:P  entered values: E=39, F=110, G=18, H=877, I=787, J=340, K=63, L=5, M=76, N=22, O=78, P=0
[57] A="Bargaram" | Q="5 (1 Birth Attendant; 1 Nurse; 2 CHWs; 1 Hygienist)"
    B:D  entered values: B=10613, C=3576, D=2214  fmt #,##0
    E:P  entered values: E=96, F=896, G=85, H=537, I=567, J=187, K=0, L=0, M=718, N=72, O=75, P=0
[58] A="Blangoua" | Q="6 (1 Midwife; 1 Nurse Aid; 1 Nurse; 2 CHWs; 1 Hygienist)"
    B:E,H  entered values: B=41669, C=4734, D=12668, E=1120, H=1107  fmt #,##0
    F:G,I:P  entered values: F=519, G=39, I=840, J=309, K=553, L=719, M=70, N=144, O=0, P=6
[59] A="Hilé Alifa" | Q="5 (1 Midwife; 1 Nurse; 2 CHWs; 1 Hygienist)"
    B:D  entered values: B=24850, C=4519, D=10685  fmt #,##0
    E:P  entered values: E=424, F=150, G=49, H=255, I=422, J=365, K=451, L=50, M=38, N=21, O=50, P=5
[60] A="Blaram" | C:E="NA" | G:P="NA" | Q="-"
    B  entered values: B=11731  fmt #,##0
    F  entered values: F=70
[61] A="Kobro" | Q="5 (1 Midwife; 1 Birth Attendant; 2 CHWs; 1 Hygienist)"
    B:D  entered values: B=5342, C=2527, D=1732  fmt #,##0
    E:P  entered values: E=18, F=364, G=85, H=508, I=268, J=0, K=101, L=0, M=133, N=10, O=10, P=5
[62] A="Naga" | C:P="NA" | Q="-"
    B  entered values: B=13487  fmt #,##0
[63] A="Tchika" | Q="5 (1 Nurse; 1 Birth Attendant; 2 CHWs; 1 Hygienist)"
    B:D  entered values: B=9485, C=6267, D=5652  fmt #,##0
    E:P  entered values: E=33, F=310, G=38, H=773, I=458, J=26, K=0, L=0, M=151, N=719, O=196, P=0
[64] A="Fotokol Health Center" | P="-" | Q="3 (1 Midwife; 1 Nurse; 0 CHWs; 1 Hygienist)"
    B:D  entered values: B=17689, C=4517, D=3182  fmt #,##0
    E:O  entered values: E=523, F=138, G=67, H=904, I=174, J=185, K=730, L=87, M=414, N=80, O=3
[65] A="Sagme" | Q="7 (1 Midwife; 1 Nurse Aid; 1 Nurse; 1 Birth Attendant; 2 CHWs; 1 Hygienist)"
    B:D  entered values: B=19332, C=2491, D=2494  fmt #,##0
    E:P  entered values: E=38, F=109, G=87, H=395, I=671, J=75, K=90, L=10, M=69, N=14, O=0, P=7
[66] A="Makary Hospital" | B="-" | F:L="-" | N:Q="-"
    C:E  entered values: C=1530, D=2630, E=3453  fmt #,##0
    M  entered values: M=414
[67] A="TOTAL" | B="-" | Q="-"
    C:K,M:O  entered values: C=53142, D=39034, E=3453, F=5776, G=2595, H=16685, I=11650, J=8918, K=5146, M=1323, N=2147, O=1917  fmt #,##0
    L,P  entered values: L=308, P=31
[69] A="SMART survey 4 health areas in Logone-Chari, 2020"
[70] A="Deaths/ 10k people per day"
    B  entered values: B=0.44
[71] A="% chance of mortality"
    B  =(B70/10000)*100%*365   <- as written in B71  fmt 0.00%
        values: B=0.01606
[73] A="Deaths/ 10k children per day"
    B  entered values: B=1.03
[74] A="% chance of mortality"
    B  =(B73/10000)*100%*365   <- as written in B74  fmt 0.00%
        values: B=0.037595
[76] A="Equivalent data from IGME, 2020 here"
[77] A="Deaths per 1000 live births"
    B  entered values: B=100.79
[78] A="converted to % chance mortality, annual"
    B  =(B77/1000)/5   <- as written in B78  fmt 0.00%
        values: B=0.020158
[79]
    J  entered values: J=0.03  fmt 0%
    K  =J79*0.25   <- as written in K79  fmt 0.00%
        values: K=0.0075
[80] A="How much larger is SMART data versus equivalent IGME data?"
    B  =B74/B78   <- as written in B80  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.865016371
    J  entered values: J=0.02  fmt 0.00%
    K  =J80*0.25   <- as written in K80  (pattern 2 of 2 in this row)  fmt 0.00%
        values: K=0.005
    C:I  EMPTY (no value, no formula)
[81] A="Current IGME estimate"
    B  entered values: B=97.54
    J  entered values: J=0.02  fmt 0.00%
    K  =J81*0.25   <- as written in K81  fmt 0.00%
        values: K=0.005
    C:I  EMPTY (no value, no formula)
[82] A="converted to % chance mortality, annual"
    B  =((B81/1000)/5)*100%   <- as written in B82  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.019508
    J  entered values: J=0.0375  fmt 0.00%
    K  =J82*0.25   <- as written in K82  (pattern 2 of 2 in this row)  fmt 0.00%
        values: K=0.009375
    C:I  EMPTY (no value, no formula)
[83] A="Mutliplied by implied sclacing factor"
    B  =B82*B80   <- as written in B83  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.03638273936
    K  =sum(K79:K82)   <- as written in K83  (pattern 2 of 2 in this row)  fmt 0.00%
        values: K=0.026875
```
