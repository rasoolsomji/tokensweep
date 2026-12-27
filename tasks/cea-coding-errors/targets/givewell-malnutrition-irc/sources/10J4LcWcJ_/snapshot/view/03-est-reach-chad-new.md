# Est. Reach Chad (NEW)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="NOTE: Recall that the Chad reach projections were NOT based on the same formula as most other countries, because using this formula with available data on prevalence, incidence factor, etc. returned an estimate well below the actual admissions in our Chad sites over the past three years. This mis-match of projections and actual reach in prior years suggests that the input data for this formula (po…"
[4] A="Step 1: Identify Increase Factors from 2018-2020" | J="Incidence Correction Factor:"
    M  entered values: M=2.6
[5] A="CASELAOD GiveWell"
[6] G="Correction factor SAM"
    I  entered values: I=2.6
[7] G="Correction factor factor MAM"
    I  entered values: I=2.6
[8] G="Coverage chosen for SAM"
    I  entered values: I=1
[9] G="Coverage chosen for MAM"
    I  entered values: I=1
[10] G="Nomnre de mois (12)"
    I  entered values: I=1
[12] A="2018-2020"
[13] A="STATE" | B="District" | C="Population 2021 covered" | D="Nombre femmes en age de procreer (22%)" | E="Number of children 0-59 months (19,93%)" | F="Number of children 6-59 months (18,8%)" | G="Acute Malnutrition Prevalence (SMART)" | J="Number of children suffering of acute malnutrition" | N="BENEFICIAIRES" | P="ACTUAL ADMISSIONS" | Q="% of Actual Admissions Predicted by Formula"
[15] J="6-59 MONTHS"
[16] G="Global" | H="Severe ( fourchette la + haute)" | I="Moderate" | J="Global" | K="Severe" | L="Moderate" | N="OTP" | O="SC (15%)"
[17] B="BARO"
    A  entered values: A=2018
    C:F,P  entered values: C=57737, D=12702, E=11507, F=10855, P=2423  fmt #,##0
    G:I  entered values: G=0.186, H=0.047, I=0.155  fmt 0.00%
    J:L  =$F17*G17*$M$4   <- as written in J17  (pattern 1 of 4 in this row)  fmt #,##0
        values: J=5249.478, K=1326.481, L=4374.565
    N  =K17   <- as written in N17  (pattern 2 of 4 in this row)  fmt #,##0
        values: N=1326.481
    O  =0.15*N17   <- as written in O17  (pattern 3 of 4 in this row)  fmt 0
        values: O=198.97215
    Q  =K17/P17   <- as written in Q17  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.5474539827
    M  EMPTY (no value, no formula)
[18] B="Mangalme"
    C:F,P  entered values: C=116948, D=25729, E=23308, F=21986, P=4793  fmt #,##0
    G:I  entered values: G=0.186, H=0.047, I=0.155  fmt 0.00%
    J:L  =$F18*G18*$M$4   <- as written in J18  (pattern 1 of 4 in this row)  fmt #,##0
        values: J=10632.4296, K=2686.6892, L=8860.358
    N  =K18   <- as written in N18  (pattern 2 of 4 in this row)  fmt #,##0
        values: N=2686.6892
    O  =0.15*N18   <- as written in O18  (pattern 3 of 4 in this row)  fmt 0
        values: O=403.00338
    Q  =K18/P18   <- as written in Q18  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.5605443772
    M  EMPTY (no value, no formula)
[19] B="Melfi"
    C:F,P  entered values: C=119050, D=26191, E=23727, F=22381, P=4448  fmt #,##0
    G:I  entered values: G=0.186, H=0.047, I=0.155  fmt 0.00%
    J:L  =$F19*G19*$M$4   <- as written in J19  (pattern 1 of 4 in this row)  fmt #,##0
        values: J=10823.4516, K=2734.9582, L=9019.543
    N  =K19   <- as written in N19  (pattern 2 of 4 in this row)  fmt #,##0
        values: N=2734.9582
    O  =0.15*N19   <- as written in O19  (pattern 3 of 4 in this row)  fmt 0
        values: O=410.24373
    Q  =K19/P19   <- as written in Q19  (pattern 4 of 4 in this row)  fmt 0%
        values: Q=0.614873696
    M  EMPTY (no value, no formula)
[20] A="TOTAL"
    J:L  =sum(J17:J19)   <- as written in J20  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=26705.3592, K=6748.1284, L=22254.466
    P  entered values: P=11664  fmt #,##0
    Q  =K20/P20   <- as written in Q20  (pattern 2 of 2 in this row)  fmt 0%
        values: Q=0.5785432442
    M:O  EMPTY (no value, no formula)
[21] B="Mangalme"
    A  entered values: A=2019
    C:F,P  entered values: C=121190, D=26662, E=24153, F=22784, P=4500  fmt #,##0
    G:I  entered values: G=0.218, H=0.052, I=0.178  fmt 0.00%
    J:L  =$F21*G21*$M$4   <- as written in J21  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=12913.9712, K=3080.3968, L=10544.4352
    N  =K21   <- as written in N21  (pattern 2 of 3 in this row)  fmt #,##0
        values: N=3080.3968
    O  =0.15*N21   <- as written in O21  (pattern 3 of 3 in this row)  fmt 0
        values: O=462.05952
    M  EMPTY (no value, no formula)
[22] B="Melfi"
    C:F,P  entered values: C=123368, D=27141, E=24587, F=23193, P=6899  fmt #,##0
    G:I  entered values: G=0.218, H=0.052, I=0.178  fmt 0.00%
    J:L  =$F22*G22*$M$4   <- as written in J22  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=13145.7924, K=3135.6936, L=10733.7204
    N  =K22   <- as written in N22  (pattern 2 of 3 in this row)  fmt #,##0
        values: N=3135.6936
    O  =0.15*N22   <- as written in O22  (pattern 3 of 3 in this row)  fmt 0
        values: O=470.35404
    M  EMPTY (no value, no formula)
[23] A="TOTAL"
    J:L  =sum(J21:J22)   <- as written in J23  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=26059.7636, K=6216.0904, L=21278.1556
    P  entered values: P=11399  fmt #,##0
    Q  =K23/P23   <- as written in Q23  (pattern 2 of 2 in this row)  fmt 0%
        values: Q=0.5453189227
    M:O  EMPTY (no value, no formula)
[24] B="Mangalme"
    A  entered values: A=2020
    C:F,P  entered values: C=125585, D=27629, E=25029, F=23610, P=2110  fmt #,##0
    G:I  entered values: G=0.152, H=0.031, I=0.133  fmt 0.00%
    J:L  =$F24*G24*$M$4   <- as written in J24  fmt #,##0
        values: J=9330.672, K=1902.966, L=8164.338
    M:O  EMPTY (no value, no formula)
[25] B="Melfi"
    C:F,P  entered values: C=127842, D=28125, E=25479, F=24034, P=4759  fmt #,##0
    G:I  entered values: G=0.152, H=0.031, I=0.133  fmt 0.00%
    J:L  =$F25*G25*$M$4   <- as written in J25  fmt #,##0
        values: J=9498.2368, K=1937.1404, L=8310.9572
    M:O  EMPTY (no value, no formula)
[26] A="TOTAL"
    J:L  =sum(J24:J25)   <- as written in J26  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=18828.9088, K=3840.1064, L=16475.2952
    P  entered values: P=6869  fmt #,##0
    Q  =K26/P26   <- as written in Q26  (pattern 2 of 2 in this row)  fmt 0%
        values: Q=0.5590488281
    M:O  EMPTY (no value, no formula)
[27] A="Grand total"
    J:L  =J20+J23+J26   <- as written in J27  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=71594.0316, K=16804.3252, L=60007.9168
    N:O  entered values: N=0, O=0
    P  entered values: P=29932  fmt #,##0
    Q  =K27/P27   <- as written in Q27  (pattern 2 of 2 in this row)  fmt 0%
        values: Q=0.5614167179
    M  EMPTY (no value, no formula)
[29] N="Suggested Increase Factor:" | R="This is larger than the retrospective increase factor because we believe we can also increase coverage, given the greater and more flexible GiveWell funding."
    Q  entered values: Q=0.9  fmt 0%
[30] A="Step 2: Calculate Projected Reach Based on Formula, 2021-2023"
[31] A="CASELAOD GiveWell"
[32] H="Correction factor SAM"
    J  entered values: J=2.6
[33] H="Correction factor factor MAM"
    J  entered values: J=2.6
[34] H="Coverage chosen for SAM"
    J  entered values: J=1
[35] H="Coverage chosen for MAM"
    J  entered values: J=1
[36] H="Nomnre de mois (18)"
    J  entered values: J=3
[37] J="No. of Years:"
    K  entered values: K=3
[38] A="2021-2023"
[39] A="STATE" | B="District" | C="Health center" | D="Population 2021 covered by IRC programs (Projetion demographique DSSIS 2021)" | E="Nombre femmes en age de procreer (22%)" | F="Number of children 0-59 months (19,93%)" | G="Number of children 6-59 months (18,8%)" | H="Acute Malnutrition Prevalence (SMART)" | K="Number of children suffering of acute malnutrition" | N="BENEFICIAIRES" | Q="ANNEE 1" | R="ANNEE 2" | S="ANNEE 3"
[41] K="6-59 MONTHS"
[42] H="Global" | I="Severe ( fourchette la + haute)" | J="Moderate" | K="Global" | L="Severe" | M="Moderate" | N="OTP" | O="SC (15%)"
[43] A="GUERA" | B="Melfi" | C="AMKAROUMA"
    D:G,M  entered values: D=11763, E=2588, F=2344, G=2211, M=1152  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    K  =G43*H43*K37*M4   <- as written in K43  fmt #,##0
        values: K=1431.4014
    L,N:O,Q:S  entered values: L=640, N=544, O=96, Q=213, R=213, S=213
    P  EMPTY (no value, no formula)
[44] B="Melfi" | C="DJANA"
    D:G,K  entered values: D=7926, E=1744, F=1580, G=1490, K=1207  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L:O,Q:S  entered values: L=431, M=776, N=367, O=65, Q=144, R=144, S=144
    P  EMPTY (no value, no formula)
[45] B="Melfi" | C="FELDE"
    D  entered values: D=2987  fmt #,##0
    E:G,K:O,Q:S  entered values: E=657, F=595, G=562, K=455, L=163, M=293, N=138, O=24, Q=54, R=54, S=54
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    P  EMPTY (no value, no formula)
[46] B="Melfi" | C="GOGMI PUBLIC"
    D:G  entered values: D=5784, E=1272, F=1153, G=1087  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    K:O,Q:S  entered values: K=881, L=315, M=566, N=267, O=47, Q=105, R=105, S=105
    P  EMPTY (no value, no formula)
[47] B="Melfi" | C="GOGMI PRIVE"
    D:G  entered values: D=5963, E=1312, F=1188, G=1121  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    K:O,Q:S  entered values: K=908, L=324, M=584, N=276, O=49, Q=108, R=108, S=108
    P  EMPTY (no value, no formula)
[48] B="Melfi" | C="MAGNAM"
    D:G,K  entered values: D=7729, E=1700, F=1540, G=1453, K=1177  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L:O,Q:S  entered values: L=421, M=757, N=357, O=63, Q=140, R=140, S=140
    P  EMPTY (no value, no formula)
[49] B="Melfi" | C="MARGUEYA"
    D  entered values: D=3982  fmt #,##0
    E:G,K:O,Q:S  entered values: E=876, F=794, G=749, K=607, L=217, M=390, N=184, O=33, Q=72, R=72, S=72
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    P  EMPTY (no value, no formula)
[50] B="Melfi" | C="MELFI URBAIN"
    D:G,K,M  entered values: D=18306, E=4027, F=3648, G=3441, K=2789, M=1793  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L,N:O,Q:S  entered values: L=996, N=847, O=149, Q=332, R=332, S=332
    P  EMPTY (no value, no formula)
[51] B="Melfi" | C="MOKOFI"
    D:G,K  entered values: D=9380, E=2063, F=1869, G=1763, K=1429  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L:O,Q:S  entered values: L=510, M=919, N=434, O=77, Q=170, R=170, S=170
    P  EMPTY (no value, no formula)
[52] B="Melfi" | C="N'DJAMENA ALI DINAR"
    D:G,K:M  entered values: D=18756, E=4126, F=3738, G=3526, K=2857, L=1021, M=1837  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    N:O,Q:S  entered values: N=867, O=153, Q=340, R=340, S=340
    P  EMPTY (no value, no formula)
[53] B="Melfi" | C="SILA"
    D:G,K  entered values: D=10062, E=2214, F=2005, G=1892, K=1533  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L:O,Q:S  entered values: L=547, M=985, N=465, O=82, Q=182, R=182, S=182
    P  EMPTY (no value, no formula)
[54] A="MELFI TOTAL"
    D:G,K:N,Q:S  entered values: D=102638, E=22580, F=20456, G=19296, K=15636, L=5584, M=10052, N=4747, Q=1861, R=1861, S=1861  fmt #,##0
    O  entered values: O=838
    H:J,P  EMPTY (no value, no formula)
[55] B="Mangalme" | C="ABREYE"
    D:G,K,M  entered values: D=10387, E=2285, F=2070, G=1953, K=1582, M=1017  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L,N:O,Q:S  entered values: L=565, N=480, O=85, Q=188, R=188, S=188
    P  EMPTY (no value, no formula)
[56] B="Mangalme" | C="AMGARKOYE"
    D:G,K,M  entered values: D=10753, E=2366, F=2143, G=2022, K=1638, M=1053  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L,N:O,Q:S  entered values: L=585, N=497, O=88, Q=195, R=195, S=195
    P  EMPTY (no value, no formula)
[57] B="Mangalme" | C="BITCHOTCHI"
    D:G,K  entered values: D=7581, E=1668, F=1511, G=1425, K=1155  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L:O,Q:S  entered values: L=412, M=742, N=351, O=62, Q=137, R=137, S=137
    P  EMPTY (no value, no formula)
[58] B="Mangalme" | C="DABAZINE"
    D:F  entered values: D=5274, E=1160, F=1051  fmt #,##0
    G,K:O,Q:S  entered values: G=991, K=803, L=287, M=517, N=244, O=43, Q=96, R=96, S=96
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    P  EMPTY (no value, no formula)
[59] B="Mangalme" | C="DJOGORI"
    D:G,K,M  entered values: D=13839, E=3045, F=2758, G=2602, K=2108, M=1355  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L,N:O,Q:S  entered values: L=753, N=640, O=113, Q=251, R=251, S=251
    P  EMPTY (no value, no formula)
[60] B="Mangalme" | C="DJONDJOL"
    D:G,K  entered values: D=7300, E=1606, F=1455, G=1372, K=1112  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L:O,Q:S  entered values: L=397, M=715, N=338, O=60, Q=132, R=132, S=132
    P  EMPTY (no value, no formula)
[61] B="Mangalme" | C="EREF"
    D:G,K,M  entered values: D=14608, E=3214, F=2911, G=2746, K=2225, M=1431  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L,N:O,Q:S  entered values: L=795, N=676, O=119, Q=265, R=265, S=265
    P  EMPTY (no value, no formula)
[62] B="Mangalme" | C="IBIDO"
    D  entered values: D=4402  fmt #,##0
    E:G,K:O,Q:S  entered values: E=969, F=877, G=828, K=671, L=240, M=431, N=204, O=36, Q=80, R=80, S=80
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    P  EMPTY (no value, no formula)
[63] B="Mangalme" | C="KOUKA"
    D:G,K,M  entered values: D=14977, E=3295, F=2985, G=2816, K=2282, M=1467  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L,N:O,Q:S  entered values: L=815, N=693, O=122, Q=272, R=272, S=272
    P  EMPTY (no value, no formula)
[64] B="Mangalme" | C="KOULKOULAYE"
    D:G,K,M  entered values: D=12245, E=2694, F=2440, G=2302, K=1865, M=1199  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L,N:O,Q:S  entered values: L=666, N=566, O=100, Q=222, R=222, S=222
    P  EMPTY (no value, no formula)
[65] B="Mangalme" | C="MANGALME URBAIN"
    D:G,K,M  entered values: D=18313, E=4029, F=3650, G=3443, K=2790, M=1794  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L,N:O,Q:S  entered values: L=996, N=847, O=149, Q=332, R=332, S=332
    P  EMPTY (no value, no formula)
[66] B="Mangalme" | C="MOURAYE"
    D:G,K  entered values: D=9570, E=2105, F=1907, G=1799, K=1458  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L:O,Q:S  entered values: L=521, M=937, N=443, O=78, Q=174, R=174, S=174
    P  EMPTY (no value, no formula)
[67] A="MANGALME TOTAL"
    D:G,K:O,Q:S  entered values: D=129249, E=28435, F=25759, G=24299, K=19690, L=7032, M=12658, N=5977, O=1055, Q=2344, R=2344, S=2344  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    P  EMPTY (no value, no formula)
[68] B="BARO" | C="BARO CONFESSIONNEL"
    D:G,K  entered values: D=7024, E=1545, F=1400, G=1321, K=1070  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L:O,Q:S  entered values: L=382, M=688, N=325, O=57, Q=127, R=127, S=127
    P  EMPTY (no value, no formula)
[69] B="BARO" | C="BARO PUBLIC"
    D:G  entered values: D=6015, E=1323, F=1199, G=1131  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    K:O,Q:S  entered values: K=916, L=327, M=589, N=278, O=49, Q=109, R=109, S=109
    P  EMPTY (no value, no formula)
[70] B="BARO" | C="BOURTIE"
    D:G  entered values: D=5456, E=1200, F=1087, G=1026  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    K:O,Q:S  entered values: K=831, L=297, M=534, N=252, O=45, Q=99, R=99, S=99
    P  EMPTY (no value, no formula)
[71] B="BARO" | C="CHAWIR"
    D:G  entered values: D=5420, E=1192, F=1080, G=1019  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    K:O,Q:S  entered values: K=826, L=295, M=531, N=251, O=44, Q=98, R=98, S=98
    P  EMPTY (no value, no formula)
[72] B="BARO" | C="DJOUKOULKOULI"
    D:G  entered values: D=5749, E=1265, F=1146, G=1081  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    K:O,Q:S  entered values: K=876, L=313, M=563, N=266, O=47, Q=104, R=104, S=104
    P  EMPTY (no value, no formula)
[73] B="BARO" | C="DORGA"
    D:G,K,M  entered values: D=10328, E=2272, F=2058, G=1942, K=1573, M=1011  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L,N:O,Q:S  entered values: L=562, N=478, O=84, Q=187, R=187, S=187
    P  EMPTY (no value, no formula)
[74] B="BARO" | C="GAME"
    D:G,K  entered values: D=7460, E=1641, F=1487, G=1403, K=1137  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L:O,Q:S  entered values: L=406, M=731, N=345, O=61, Q=135, R=135, S=135
    P  EMPTY (no value, no formula)
[75] B="BARO" | C="SISSI"
    D:G,K  entered values: D=7062, E=1554, F=1407, G=1328, K=1076  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L:O,Q:S  entered values: L=384, M=692, N=327, O=58, Q=128, R=128, S=128
    P  EMPTY (no value, no formula)
[76] B="BARO" | C="TCHOUROUROU"
    D:G,K  entered values: D=7060, E=1553, F=1407, G=1327, K=1076  fmt #,##0
    H:J  entered values: H=0.083, I=0.035, J=0.063  fmt 0.00%
    L:O,Q:S  entered values: L=384, M=691, N=327, O=58, Q=128, R=128, S=128
    P  EMPTY (no value, no formula)
[77] A="BARO TOTAL"
    D:G,L,Q:S  entered values: D=61575, E=13546, F=12272, G=11576, L=3350, Q=1117, R=1117, S=1117  fmt #,##0
    H:K,M:P  EMPTY (no value, no formula)
[79] A="Grand total"
    D:G,K:O,Q:S  entered values: D=231887, E=51015, F=46215, G=43595, K=35327, L=15967, M=22710, N=10724, O=1893, Q=5322, R=5322, S=5322  fmt #,##0
    H:J,P  EMPTY (no value, no formula)
[82] A="Step 3: Apply Increase Factors to 2021-2023 Projections"
[84] A="DS" | B="YEAR 1" | E="YEAR 2" | H="YEAR 3" | J="TOTAL"
[85] B="OTP" | C="SC" | D="TOTAL" | E="OTP" | F="SC" | G="TOTAL" | H="OTP" | I="SC"
[86] A="BARO"
    B  =(1+$Q$29)*Q77   <- as written in B86  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=2122.3
    C,F,I  =0.15*B86   <- as written in C86  (pattern 2 of 5 in this row)  fmt 0
        values: C=318.345, F=318.345, I=318.345
    E  =(1+$Q$29)*R77   <- as written in E86  (pattern 3 of 5 in this row)  fmt #,##0
        values: E=2122.3
    H  =(1+$Q$29)*S77   <- as written in H86  (pattern 4 of 5 in this row)  fmt #,##0
        values: H=2122.3
    J  =B86+E86+H86   <- as written in J86  (pattern 5 of 5 in this row)  fmt #,##0
        values: J=6366.9
    D,G  EMPTY (no value, no formula)
[87] A="Mangalme"
    B  =(1+$Q$29)*Q67   <- as written in B87  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=4453.6
    C,F,I  =0.15*B87   <- as written in C87  (pattern 2 of 5 in this row)  fmt 0
        values: C=668.04, F=668.04, I=668.04
    E  =(1+$Q$29)*R67   <- as written in E87  (pattern 3 of 5 in this row)  fmt #,##0
        values: E=4453.6
    H  =(1+$Q$29)*S67   <- as written in H87  (pattern 4 of 5 in this row)  fmt #,##0
        values: H=4453.6
    J  =B87+E87+H87   <- as written in J87  (pattern 5 of 5 in this row)  fmt #,##0
        values: J=13360.8
    D,G  EMPTY (no value, no formula)
[88] A="Melfi"
    B  =(1+$Q$29)*Q54   <- as written in B88  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=3535.9
    C,F,I  =0.15*B88   <- as written in C88  (pattern 2 of 5 in this row)  fmt 0
        values: C=530.385, F=530.385, I=530.385
    E  =(1+$Q$29)*R54   <- as written in E88  (pattern 3 of 5 in this row)  fmt #,##0
        values: E=3535.9
    H  =(1+$Q$29)*S54   <- as written in H88  (pattern 4 of 5 in this row)  fmt #,##0
        values: H=3535.9
    J  =B88+E88+H88   <- as written in J88  (pattern 5 of 5 in this row)  fmt #,##0
        values: J=10607.7
    D,G  EMPTY (no value, no formula)
[89] A="Total"
    B,E,H  =sum(B86:B88)   <- as written in B89  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=10111.8, E=10111.8, H=10111.8
    J  =sum(J86:K88)   <- as written in J89  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=30335.4
    C:D,F:G,I  EMPTY (no value, no formula)
```
