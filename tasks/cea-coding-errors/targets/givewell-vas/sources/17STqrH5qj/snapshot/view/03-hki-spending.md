# HKI spending

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="HKI Country-level budgets, 2022-23"
[2] A="Source: HKI, GiveWell Annual Report: Financial Data, October 2023, Table 1"
[4] A="Jan 2022-June 2023" | C="Burkina Faso" | D="Cameroon" | E="Cote d'Ivoire" | F="DRC" | G="Guinea" | H="Kenya" | I="Mali" | J="Niger" | K="Nigeria" | L="Management" | M="Total"
[5] A="Personnel"
    C:L  entered values: C=371060, D=722381, E=865270, F=781362, G=399351, H=1199493, I=410196, J=483668, K=1150548, L=2216088  fmt "$"#,##0
    M  =SUM(C5:L5)   <- as written in M5  fmt "$"#,##0
        values: M=8599417
[6] A="Travel"
    C:L  entered values: C=13928, D=38980, E=33855, F=58005, G=12661, H=47180, I=17544, J=12475, K=20554, L=498534  fmt "$"#,##0
    M  =SUM(C6:L6)   <- as written in M6  fmt "$"#,##0
        values: M=753716
[7] A="Equipment and supplies"
    C:L  entered values: C=13877, D=274715, E=219000, F=149006, G=80296, H=281380, I=40676, J=94852, K=587688, L=69532  fmt "$"#,##0
    M  =SUM(C7:L7)   <- as written in M7  fmt "$"#,##0
        values: M=1811022
[8] A="Other Direct Costs"
    C:L  entered values: C=136458, D=294400, E=327613, F=186286, G=131424, H=221129, I=118995, J=213768, K=165703, L=155416  fmt "$"#,##0
    M  =SUM(C8:L8)   <- as written in M8  fmt "$"#,##0
        values: M=1951192
[9] A="Activities" | B="Planning"
    C:L  entered values: C=5243, D=442787, E=121440, F=535801, G=11917, H=644408, I=102173, J=116447, K=383415, L=271483  fmt "$"#,##0
    M  =SUM(C9:L9)   <- as written in M9  fmt "$"#,##0
        values: M=2635114
[10] B="Policy"
    C:L  entered values: C=6330, D=0, E=0, F=0, G=35552, H=12695, I=0, J=0, K=2121, L=7009  fmt "$"#,##0
    M  =SUM(C10:L10)   <- as written in M10  fmt "$"#,##0
        values: M=63707
[11] B="Training"
    C:L  entered values: C=25567, D=76267, E=4420, F=0, G=4257, H=572345, I=251, J=0, K=1087636, L=3922  fmt "$"#,##0
    M  =SUM(C11:L11)   <- as written in M11  fmt "$"#,##0
        values: M=1774665
[12] B="Distribution"
    C:L  entered values: C=80, D=105109, E=160982, F=0, G=35297, H=645576, I=136085, J=58584, K=577080, L=8  fmt "$"#,##0
    M  =SUM(C12:L12)   <- as written in M12  fmt "$"#,##0
        values: M=1718801
[13] B="Mobilization"
    C:L  entered values: C=8055, D=623362, E=26912, F=0, G=0, H=7118, I=6485, J=14938, K=290551, L=0  fmt "$"#,##0
    M  =SUM(C13:L13)   <- as written in M13  fmt "$"#,##0
        values: M=977421
[14] B="Research"
    C:L  entered values: C=87314, D=68357, E=205209, F=558, G=338179, H=2603, I=32929, J=319, K=6628, L=210345  fmt "$"#,##0
    M  =SUM(C14:L14)   <- as written in M14  fmt "$"#,##0
        values: M=952441
[15] B="Monitoring"
    C:D,F:L  entered values: C=637, D=79002, F=428620, G=0, H=187377, I=0, J=499, K=2014205, L=119089  fmt "$"#,##0
    M  =SUM(C15:L15)   <- as written in M15  fmt "$"#,##0
        values: M=2829429
    E  EMPTY (no value, no formula)
[16] A="Sub Agreements" | B="Planning"
    C:L  entered values: C=0, D=0, E=2937, F=267200, G=0, H=47352, I=125316, J=0, K=0, L=0  fmt "$"#,##0
    M  =SUM(C16:L16)   <- as written in M16  fmt "$"#,##0
        values: M=442805
[17] B="Policy"
    C:E,G:L  entered values: C=0, D=0, E=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
    M  =SUM(C17:L17)   <- as written in M17  fmt "$"#,##0
        values: M=0
    F  EMPTY (no value, no formula)
[18] B="Training"
    C:E,G:L  entered values: C=0, D=0, E=7537, G=172274, H=0, I=174744, J=99164, K=0, L=0  fmt "$"#,##0
    M  =SUM(C18:L18)   <- as written in M18  fmt "$"#,##0
        values: M=453719
    F  EMPTY (no value, no formula)
[19] B="Distribution"
    C:L  entered values: C=369900, D=1822581, E=1554413, F=1928434, G=302976, H=5785, I=764172, J=1914729, K=0, L=0  fmt "$"#,##0
    M  =SUM(C19:L19)   <- as written in M19  fmt "$"#,##0
        values: M=8662990
[20] B="Mobilization"
    C:L  entered values: C=0, D=49276, E=0, F=0, G=387688, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
    M  =SUM(C20:L20)   <- as written in M20  fmt "$"#,##0
        values: M=436964
[21] B="Research"
    C:L  entered values: C=0, D=0, E=29100, F=0, G=16173, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
    M  =SUM(C21:L21)   <- as written in M21  fmt "$"#,##0
        values: M=45273
[22] B="Monitoring"
    C:L  entered values: C=417518, D=0, E=0, F=6088, G=443719, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
    M  =SUM(C22:L22)   <- as written in M22  fmt "$"#,##0
        values: M=867325
[23] A="Total direct costs"
    C:L  entered values: C=1455967, D=4597218, E=3558689, F=4341359, G=2371762, H=3874441, I=1929566, J=3009443, K=6286130, L=3551426  fmt "$"#,##0
    M  =SUM(C23:L23)   <- as written in M23  fmt "$"#,##0
        values: M=34976001
[24] A="Indirect Costs"
    C:L  entered values: C=155987, D=710350, E=550171, F=599155, G=327599, H=538326, I=280080, J=448908, K=827024, L=545061  fmt "$"#,##0
    M  =SUM(C24:L24)   <- as written in M24  fmt "$"#,##0
        values: M=4982661
[25] A="Total"
    C:J,L  entered values: C=1611953, D=5307568, E=4108860, F=4940514, G=2699361, H=4412767, I=2209646, J=3458351, L=4096487  fmt "$"#,##0
    K  =7113154+300000   <- as written in K25  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: K=7413154
    M  =SUM(C25:L25)   <- as written in M25  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: M=40258661
[29] A="Nigeria state-level budgets, 2022-23"
[30] A="source: HKI, Forecast for VAS campaigns in Nigeria, 2022-23"
[32] C="Expenditure Category" | D="FY 22" | E="FY 23" | F="Total" | I="Adamawa" | J="Akwa-Ibom" | K="Benue" | L="Ebonyi" | M="Ekiti" | O="FCT" | P="Nasarawa" | Q="Taraba"
[33] B="National support costs" | C="Personnel" | H="Total Jan 2022-Jun 2023 direct and indirect HKI costs"
    D:F  entered values: D=309402, E=185673, F=495075  fmt #,##0
    I  =F48   <- as written in I33  (pattern 1 of 8 in this row)  fmt "$"#,##0
        values: I=979730
    J  =F88   <- as written in J33  (pattern 2 of 8 in this row)  fmt "$"#,##0
        values: J=749908
    K  =F56   <- as written in K33  (pattern 3 of 8 in this row)  fmt "$"#,##0
        values: K=1365130
    L  =F64   <- as written in L33  (pattern 4 of 8 in this row)  fmt "$"#,##0
        values: L=411512
    M  =F96   <- as written in M33  (pattern 5 of 8 in this row)  fmt "$"#,##0
        values: M=600759
    O  =F97   <- as written in O33  (pattern 6 of 8 in this row)  fmt "$"#,##0
        values: O=300000
    P  =F72   <- as written in P33  (pattern 7 of 8 in this row)  fmt "$"#,##0
        values: P=747288
    Q  =F80   <- as written in Q33  (pattern 8 of 8 in this row)  fmt "$"#,##0
        values: Q=822754
    G,N  EMPTY (no value, no formula)
[34] C="Travel" | H="Total state target pop., 2022- mid 2023"
    D:F  entered values: D=13678, E=6834, F=20512  fmt #,##0
    I  =sum('Supplements delivered'!E102,'Supplements delivered'!E108,'Supplements delivered'!E115)   <- as written in I34  (pattern 1 of 8 in this row)  fmt #,##0
        values: I=2726340
    J  =sum('Supplements delivered'!E103,'Supplements delivered'!E109)   <- as written in J34  (pattern 2 of 8 in this row)  fmt #,##0
        values: J=2434716
    K  =sum('Supplements delivered'!E104,'Supplements delivered'!E110,'Supplements delivered'!E116)   <- as written in K34  (pattern 3 of 8 in this row)  fmt #,##0
        values: K=3692710
    L  =sum('Supplements delivered'!E111,'Supplements delivered'!E117)   <- as written in L34  (pattern 4 of 8 in this row)  fmt #,##0
        values: L=1234213
    M  =sum('Supplements delivered'!E105,'Supplements delivered'!E112)   <- as written in M34  (pattern 5 of 8 in this row)  fmt #,##0
        values: M=1398550
    O  =sum('Supplements delivered'!E118)   <- as written in O34  (pattern 6 of 8 in this row)  fmt #,##0
        values: O=1112840
    P  =sum('Supplements delivered'!E106,'Supplements delivered'!E113,'Supplements delivered'!E119)   <- as written in P34  (pattern 7 of 8 in this row)  fmt #,##0
        values: P=3478949
    Q  =sum('Supplements delivered'!E107,'Supplements delivered'!E114,'Supplements delivered'!E120)   <- as written in Q34  (pattern 8 of 8 in this row)  fmt #,##0
        values: Q=1964467
    G,N  EMPTY (no value, no formula)
[35] C="Equipment and supplies" | H="Share of overall Nigeria target pop, 2022-mid.2023"
    D:F  entered values: D=41471, E=47248, F=88719  fmt #,##0
    I:M,O:Q  =I34/sum('Supplements delivered'!$E$102:$E$120)   <- as written in I35  (pattern 1 of 2 in this row)  fmt 0.0%
        values: I=0.1511041671, J=0.1349412521, K=0.2046640804, L=0.06840479449, M=0.07751297818, O=0.06167783965, P=0.19281663, Q=0.108878258
    R  =sum(I35:Q35)   <- as written in R35  (pattern 2 of 2 in this row)  fmt 0.0%
        values: R=1
    G,N  EMPTY (no value, no formula)
[36] C="Other Direct Costs" | H="Share of national support costs"
    D:F  entered values: D=28250, E=10119, F=38369  fmt #,##0
    I:M,O:Q  =$F$40*I35   <- as written in I36  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: I=216996.4635, J=193785.3538, K=293912.3553, L=98234.21004, M=111314.2176, O=88573.81854, P=276898.5635, Q=156357.0177
    R  =sum(I36:Q36)   <- as written in R36  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: R=1436072
    G,N  EMPTY (no value, no formula)
[37] C="Activities" | H="Total HKI costs, 2022- mid 2023 (state and national)"
    D:F  entered values: D=97659, E=81600, F=179260  fmt #,##0
    I:M,O:Q  =sum(I33+I36)   <- as written in I37  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: I=1196726.463, J=943693.3538, K=1659042.355, L=509746.21, M=712073.2176, O=388573.8185, P=1024186.564, Q=979111.0177
    R  =sum(I37:Q37)   <- as written in R37  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: R=7413153
    G,N  EMPTY (no value, no formula)
[38] C="Total direct costs" | H="Allocation of management costs"
    D:F  entered values: D=490460, E=331474, F=821934  fmt #,##0
    I:M,O:Q  =($K$25/sum($C$25:$K$25)*$L$25)*I35   <- as written in I38  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: I=126892.6634, J=113319.5412, K=171870.6423, L=57444.25668, M=65093.03109, O=51795.16551, P=161921.5155, Q=91432.63488
    R  =sum(I38:Q38)   <- as written in R38  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: R=839769.4505
    G,N  EMPTY (no value, no formula)
[39] C="Indirect Costs" | H="Total including management costs"
    D:F  entered values: D=506996, E=107142, F=614138  fmt #,##0
    I:M,O:Q  =sum(I37:I38)   <- as written in I39  fmt "$"#,##0
        values: I=1323619.127, J=1057012.895, K=1830912.998, L=567190.4667, M=777166.2487, O=440368.984, P=1186108.079, Q=1070543.653
    G,N  EMPTY (no value, no formula)
[40] C="Total Expenditure"
    D:F  entered values: D=997456, E=438616, F=1436072  fmt #,##0
[41] B="Adamawa" | C="Personnel"
    D:F  entered values: D=79377, E=23375, F=102752  fmt #,##0
[42] C="Travel"
    D:F  entered values: D=5, E=0, F=5
[43] C="Equipment and supplies"
    D:F  entered values: D=98039, E=4110, F=102150  fmt #,##0
[44] C="Other Direct Costs"
    D:F  entered values: D=32417, E=-10898, F=21519  fmt #,##0
[45] C="Activities"
    D:F  entered values: D=602996, E=129617, F=732614  fmt #,##0
[46] C="Total direct costs"
    D:F  entered values: D=812835, E=146205, F=959040  fmt #,##0
[47] C="Indirect Costs" | D="-"
    E:F  entered values: E=20690, F=20690  fmt #,##0
[48] C="Total Expenditure"
    D:F  entered values: D=812835, E=166895, F=979730  fmt #,##0
    H  =sum(F40,F48,F56,F64,F72,F80,F88,F96,F97)   <- as written in H48  fmt #,##0
        values: H=7413153
    G  EMPTY (no value, no formula)
[49] B="Benue" | C="Personnel"
    D:F  entered values: D=93868, E=34726, F=128594  fmt #,##0
[50] C="Travel" | D="-"
    E:F  entered values: E=0, F=0
[51] C="Equipment and supplies"
    D:F  entered values: D=46959, E=1894, F=48853  fmt #,##0
[52] C="Other Direct Costs"
    D:F  entered values: D=36805, E=-43464, F=-6659  fmt #,##0
[53] C="Activities"
    D:F  entered values: D=564005, E=553042, F=1117047  fmt #,##0
[54] C="Total direct costs"
    D:F  entered values: D=741637, E=546198, F=1287835  fmt #,##0
[55] C="Indirect Costs" | D="-"
    E:F  entered values: E=77295, F=77295  fmt #,##0
[56] C="Total Expenditure"
    D:F  entered values: D=741637, E=623493, F=1365130  fmt #,##0
[57] B="Ebonyi" | C="Personnel"
    D:F  entered values: D=5006, E=31962, F=36968  fmt #,##0
[58] C="Travel" | D="-"
    E:F  entered values: E=0, F=0
[59] C="Equipment and supplies"
    D:F  entered values: D=43835, E=9992, F=53828  fmt #,##0
[60] C="Other Direct Costs"
    D:F  entered values: D=34203, E=-3669, F=30534  fmt #,##0
[61] C="Activities"
    D:F  entered values: D=49712, E=205913, F=255625  fmt #,##0
[62] C="Total direct costs"
    D:F  entered values: D=132755, E=244199, F=376954  fmt #,##0
[63] C="Indirect Costs" | D="-"
    E:F  entered values: E=34558, F=34558  fmt #,##0
[64] C="Total Expenditure"
    D:F  entered values: D=132755, E=278756, F=411512  fmt #,##0
[65] B="Nasarawa" | C="Personnel"
    D:F  entered values: D=76976, E=32618, F=109594  fmt #,##0
[66] C="Travel" | D="-"
    E:F  entered values: E=0, F=0
[67] C="Equipment and supplies"
    D:F  entered values: D=59932, E=18601, F=78534  fmt #,##0
[68] C="Other Direct Costs"
    D:F  entered values: D=32801, E=-10645, F=22156  fmt #,##0
[69] C="Activities"
    D:F  entered values: D=355336, E=154117, F=509453  fmt #,##0
[70] C="Total direct costs"
    D:F  entered values: D=525046, E=194691, F=719736  fmt #,##0
[71] C="Indirect Costs" | D="-"
    E:F  entered values: E=27552, F=27552  fmt #,##0
[72] C="Total Expenditure"
    D:F  entered values: D=525046, E=222242, F=747288  fmt #,##0
[73] B="Taraba" | C="Personnel"
    D:F  entered values: D=84423, E=32878, F=117301  fmt #,##0
[74] C="Travel"
    D:F  entered values: D=7, E=0, F=7
[75] C="Equipment and supplies"
    D:F  entered values: D=83380, E=24685, F=108065  fmt #,##0
[76] C="Other Direct Costs"
    D:F  entered values: D=18607, E=-20256, F=-1649  fmt #,##0
[77] C="Activities"
    D:F  entered values: D=333768, E=227845, F=561613  fmt #,##0
[78] C="Total direct costs"
    D:F  entered values: D=520184, E=265153, F=785337  fmt #,##0
[79] C="Indirect Costs" | D="-"
    E:F  entered values: E=37417, F=37417  fmt #,##0
[80] C="Total Expenditure"
    D:F  entered values: D=520184, E=302570, F=822754  fmt #,##0
[81] B="Akwa-Ibom" | C="Personnel" | E="-"
    D,F  entered values: D=83209, F=83209  fmt #,##0
[82] C="Travel" | D:F="-"
[83] C="Equipment and supplies"
    D,F  entered values: D=35810, F=36276  fmt #,##0
    E  entered values: E=467
[84] C="Other Direct Costs"
    D,F  entered values: D=15874, F=15650  fmt #,##0
    E  entered values: E=-224
[85] C="Activities"
    D:F  entered values: D=606546, E=7177, F=613723  fmt #,##0
[86] C="Total direct costs"
    D:F  entered values: D=741439, E=7419, F=748858  fmt #,##0
[87] C="Indirect Costs" | D="-"
    E:F  entered values: E=1050, F=1050  fmt #,##0
[88] C="Total Expenditure"
    D:F  entered values: D=741439, E=8469, F=749908  fmt #,##0
[89] B="Ekiti" | C="Personnel" | E="-"
    D,F  entered values: D=77056, F=77056  fmt #,##0
[90] C="Travel" | E="-"
    D,F  entered values: D=30, F=30
[91] C="Equipment and supplies"
    D:F  entered values: D=70184, E=1080, F=71264  fmt #,##0
[92] C="Other Direct Costs"
    D:F  entered values: D=44722, E=1062, F=45784  fmt #,##0
[93] C="Activities"
    D:F  entered values: D=293225, E=99077, F=392302  fmt #,##0
[94] C="Total direct costs"
    D:F  entered values: D=485217, E=101218, F=586435  fmt #,##0
[95] C="Indirect Costs" | D="-"
    E:F  entered values: E=14324, F=14324  fmt #,##0
[96] C="Total Expenditure"
    D:F  entered values: D=485217, E=115542, F=600759  fmt #,##0
[97] B="Abuja (FCT)" [note] | C="Total expenditure"
    D  entered values: D=0  fmt #,##0
    E  =300000*1   <- as written in E97  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=300000
    F  =sum(D97:E97)   <- as written in F97  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=300000
[98] B="Grand total"
    D:E  =sum(D40,D48,D56,D64,D72,D80,D88,D96, D97)   <- as written in D98  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=4956569, E=2456583
    F  =sum(D98:E98)   <- as written in F98  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=7413152
[102] A="Forecasted budgets and target populations, FY 25-27 (for forward-looking adjustment)"
[103] A="source: Helen Keller International, 2023 room for more funding report, Table 7, p. 16" [note]
[105] C="Burkina Faso" | D="Cameroon" | E="Cote d'Ivoire" | F="DRC" | G="Guinea" | H="Kenya" | I="Mali" | J="Niger" | K="Nigeria (ext.)" [note] | L="Management" | M="Total"
[106] B="Total forecasted budget, FY 25"
    C:L  entered values: C=1867231, D=6556781, E=4182066, F=6393220, G=2536381, H=805212, I=2364438, J=4455645, K=9916733, L=2584404  fmt "$"#,##0
    M  =SUM(C106:L106)   <- as written in M106  fmt "$"#,##0
        values: M=41662111
[107] B="Total forecasted budget, FY 26"
    C:L  entered values: C=1792574, D=6720489, E=4601612, F=7183205, G=2520402, H=481995, I=2390663, J=4830889, K=10168559, L=2772071  fmt "$"#,##0
    M  =SUM(C107:L107)   <- as written in M107  fmt "$"#,##0
        values: M=43462459
[108] B="Total forecasted budget, FY 27"
    C:L  entered values: C=1843038, D=6874430, E=4790069, F=7243497, G=2615088, H=558820, I=2455885, J=3907550, K=9750144, L=2787399  fmt "$"#,##0
    M  =SUM(C108:L108)   <- as written in M108  fmt "$"#,##0
        values: M=42825920
[110] A="source: Helen Keller International, 2023 room for more funding report, Table 8, p. 16 and Table 18, p. 25" [note]
[111] C="Burkina Faso" | D="Cameroon" | E="Cote d'Ivoire" | F="DRC" | G="Guinea" | H="Kenya" | I="Mali" | J="Niger" | K="Nigeria (ext.)" [note] | L="Adamawa" [note] | M="Benue" | N="Ebonyi" | O="Nasarawa" | P="Taraba" | Q="Kaduna" | R="Niger" | S="Plateau" | T="Sokoto" | U="Kebbi"
[112] B="Total target population FY 25"
    C:U  entered values: C=1309605, D=5964258, E=4575033, F=10955462, G=1826863, H=701325, I=2109865, J=6867526, K=11917917, L=981666, M=1331725, N=647698, O=1279227, P=706629, Q=2082108, R=1453733, S=1035165, T=1268849, U=1131117  fmt #,##0
[113] B="Total target population FY 26"
    C:U  entered values: C=1329474, D=6107400, E=3529236, F=11284126, G=1938119, H=710745, I=2167386, J=7135360, K=12290849, L=1010134, M=1371676, N=679665, O=1317604, P=727828, Q=2144571, R=1503160, S=1063115, T=1306914, U=1166182  fmt #,##0
[114] B="Total target population FY 27"
    C:U  entered values: C=1348890, D=6253977, E=3683558, F=11622650, G=1938119, H=720301, I=2226506, J=7413640, K=12660468, L=1039428, M=1412827, N=698695, O=1357133, P=748935, Q=2208908, R=1554268, S=1091819, T=1346122, U=1202333  fmt #,##0
[116] A="Calculations for forward-looking adjustment management costs"
[117] A="Added by GiveWell:"
[118] D="Total Management costs"
[119] D="FY25" | E="FY26"
[120]
    D  =L106   <- as written in D120  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=2584404
    E  =L107   <- as written in E120  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=2772071
[122] D="Burkina Faso" | E="Cameroon" | F="Cote d'Ivoire" | G="DRC" | H="Guinea" | I="Kenya" | J="Mali" | K="Niger" | L="Nigeria" | M="check"
[123] C="Share of total forecasted budget, FY25"
    D:L  =C106/($M$106-$L$106)   <- as written in D123  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.04778251191, E=0.1677882738, F=0.1070192271, G=0.1636027416, H=0.06490608571, I=0.02060540553, J=0.06050605784, K=0.1140201241, L=0.2537695725
    M  =SUM(D123:L123)   <- as written in M123  (pattern 2 of 2 in this row)  fmt 0.0%
        values: M=1
[124] B="Management costs, FY 25, assuming allocation is proportional to share of total forecasted budget ($)"
    D:L  =D123*$D$120   <- as written in D124  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=123489.3149, E=433632.6859, F=276580.9186, G=422815.5798, H=167743.5475, I=53252.69248, J=156372.0979, K=294674.0647, L=655843.0983
    M  =SUM(D124:L124)   <- as written in M124  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: M=2584404
[125] C="Share of total forecasted budget, FY26"
    D:L  =C107/($M$107-$L$107)   <- as written in D125  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.04405399133, E=0.1651615856, F=0.1130884277, G=0.1765332147, H=0.06194096748, I=0.01184542649, J=0.05875252406, K=0.1187230999, L=0.2499007628
    M  =SUM(D125:L125)   <- as written in M125  (pattern 2 of 2 in this row)  fmt 0.0%
        values: M=1
[126] B="Management costs, FY 26, assuming allocation is proportional to share of total forecasted budget ($)"
    D:L  =D125*$E$120   <- as written in D126  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=122120.7918, E=457839.6417, F=313489.1508, G=489362.6049, H=171704.7597, I=32836.36326, J=162866.1681, K=329108.8623, L=692742.6574
    M  =SUM(D126:L126)   <- as written in M126  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: M=2772071
[129] A="Added by GiveWell:"
[130] D="Nigeria- National support costs" [note] | I="Nigeria - Share of regional management costs" [note]
[131] D="FY 25" | E="FY 26" | F="FY 27" | I="FY 25" | J="FY 26"
[132]
    D:F  entered values: D=719942, E=749664, F=768709  fmt "$"#,##0
    I  =L124   <- as written in I132  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: I=655843.0983
    J  =L126   <- as written in J132  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: J=692742.6574
    G:H  EMPTY (no value, no formula)
[134] D="Adamawa" | E="Benue" | F="Ebonyi" | G="Nasarawa" | H="Taraba" | I="Kaduna" | J="Niger" | K="Plateau" | L="Sokoto" | M="Kebbi" | N="Abuja (FCT)" | O="Source"
[135] A="FY25" | C="Total state forecasted budget (FY25)" | O="HKI, Forecast for VAS campaigns in Nigeria, "Total forecast" row, "FY 25" column"
    D:N  entered values: D=942681, E=1259712, F=913628, G=891285, H=686864, I=523488, J=716453, K=775468, L=1030320, M=1010694, N=446193  fmt "$"#,##0
[136] C="Share of support costs (%)"
    D:N  =D135/sum($D$135:$N$135)   <- as written in D136  fmt 0.00%
        values: D=0.1025011346, E=0.1369730686, F=0.09934209625, G=0.09691266058, H=0.07468522155, I=0.05692075471, J=0.07790254117, K=0.08431945682, L=0.1120304419, M=0.1098964356, N=0.04851618816
[137] C="Share of nat'l support costs ($)"
    D:N  =D136*$D$132   <- as written in D137  fmt "$"#,##0
        values: D=73794.87187, E=98612.66498, F=71520.54746, G=69771.49468, H=53769.02778, I=40979.64199, J=56085.3113, K=60705.11838, L=80655.42043, M=79119.05961, N=34928.84153
[138] C="Share of regional mgmt costs ($)"
    D:N  =D136*$I$132   <- as written in D138  fmt "$"#,##0
        values: D=67224.66172, E=89832.84171, F=65152.82819, G=63559.49957, H=48981.7871, I=37331.08412, J=51091.84396, K=55300.3338, L=73474.39214, M=72074.81879, N=31819.00716
[139] C="Total projected budget (FY25)"
    D:N  =D135+D137+D138   <- as written in D139  fmt "$"#,##0
        values: D=1083700.534, E=1448157.507, F=1050301.376, G=1024615.994, H=789614.8149, I=601798.7261, J=823630.1553, K=891473.4522, L=1184449.813, M=1161887.878, N=512940.8487
[141] A="FY26" | C="Total state forecasted budget (FY26)" | O="HKI, Forecast for VAS campaigns in Nigeria, "Total forecast" row, "FY 26" column"
    D:N  entered values: D=980993, E=1164123, F=1024093, G=1024802, H=759813, I=500682, J=773528, K=692231, L=1142759, M=979312, N=376562  fmt "$"#,##0
[142] C="Share of support costs (%)"
    D:N  =D141/sum($D$141:$N$141)   <- as written in D142  fmt 0.00%
        values: D=0.1041515685, E=0.123594395, F=0.1087274753, G=0.1088027495, H=0.08066899121, I=0.05315717401, J=0.08212510636, K=0.07349384185, L=0.1213261891, M=0.1039730975, N=0.0399794116
[143] C="Share of nat'l support costs ($)"
    D:N  =D142*$E$132   <- as written in D143  fmt "$"#,##0
        values: D=78078.68143, E=92654.26854, F=81509.07407, G=81565.50443, H=60474.63863, I=39850.0197, J=61566.23573, K=55095.68746, L=90953.87624, M=77944.88816, N=29971.12562
[144] C="Share of regional mgmt costs ($)"
    D:N  =D142*$J$132   <- as written in D144  fmt "$"#,##0
        values: D=72150.23432, E=85619.10965, F=75320.1602, G=75372.30585, H=55882.85135, I=36824.24199, J=56891.56442, K=50912.31931, L=84047.82667, M=72026.59986, N=27695.44384
[145] C="Total projected budget (FY26)"
    D:N  =D141+D143+D144   <- as written in D145  fmt "$"#,##0
        values: D=1131221.916, E=1342396.378, F=1180922.234, G=1181739.81, H=876170.49, I=577356.2617, J=891985.8002, K=798239.0068, L=1317760.703, M=1129283.488, N=434228.5695
[147] A="FY27" | C="Total state forecasted budget (FY27)" | O="HKI, Forecast for VAS campaigns in Nigeria, "Total forecast" row, "FY 27" column"
    D:N  entered values: D=1149898, E=937791, F=913422, G=717848, H=617229, I=563986, J=672540, K=738520, L=1214531, M=1058419, N=397251  fmt "$"#,##0
[148] C="Share of support costs (%)"
    D:N  =D147/sum($D$147:$N$147)   <- as written in D148  fmt 0.00%
        values: D=0.128030543, E=0.1044143837, F=0.1017011201, G=0.07992575797, H=0.06872275978, I=0.0627946425, J=0.0748811298, K=0.08222739462, L=0.1352268318, M=0.1178451996, N=0.04423023715
[149] C="Share of support costs ($)"
    D:N  =D148*$F$132   <- as written in D149  fmt "$"#,##0
        values: D=98418.23068, E=80264.27646, F=78178.56636, G=61439.64948, H=52827.80395, I=48270.80684, J=57561.79841, K=63208.93829, L=103950.0826, M=90588.66552, N=34000.18137
[150] C="Total projected budget (FY27)"
    D:N  =D147+D149   <- as written in D150  fmt "$"#,##0
        values: D=1248316.231, E=1018055.276, F=991600.5664, G=779287.6495, H=670056.8039, I=612256.8068, J=730101.7984, K=801728.9383, L=1318481.083, M=1149007.666, N=431251.1814
```
