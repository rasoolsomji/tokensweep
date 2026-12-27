# Sightsavers

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - Sightsavers" | B="Active" | C="Overall" | D="Senegal" | E="Chad" | F="DRC" | G="West, Cameroon" | H="North, Cameroon" | I="Far-North, Cameroon" | J="East, Cameroon" | K="Adamoua, Cameroon" | L="Benue State" [note] | M="Kebbi State" [note] | N="Kogi State" [note] | O="Kwara State" [note] | P="Sokoto State" [note] | Q="Taraba State" [note]
[2] A=""Active" column pulls data from:"
[3]
    A  =Results!C12   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(A7:AAA7,,match($A$3,$A$1:$AAA$1,0))   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  =sum(D7:Q7)   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1
    D:Q  entered values: D=0.1367917521, E=0.5681272783, F=0.01723551746, G=0.01575644491, H=0.02558721651, I=0.03386945256, J=0.02359976084, K=0.02291787926, L=0.04161427168, M=0.02911910076, N=0.02563104738, O=0.0202272694, P=0.02763312186, Q=0.01188988697  fmt 0%
[8] A="Percentage of total costs covered by Sightsavers" [note]
    B  =index(A8:AAA8,,match($A$3,$A$1:$AAA$1,0))   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4541734805
    C  =C14/C15   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.4541734805
    D:Q  entered values: D=0.6056855549, E=0.5203942856, F=0.4305498061, G=0.3937507649, H=0.3937507649, I=0.3937507649, J=0.3937507649, K=0.3937507649, L=0.427845648, M=0.2539625171, N=0.2539625171, O=0.2539625171, P=0.2539625171, Q=0.3523982404  fmt 0%
[9] A="Percentage of total costs covered by domestic governments" [note]
    B  =index(A9:AAA9,,match($A$3,$A$1:$AAA$1,0))   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3
    C  =SUMPRODUCT(D9:Q9,D15:Q15)/C15   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3
    D:Q  entered values: D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3  fmt 0%
[10] A="Percentage of total costs covered by drug donations" [note]
    B  =index(A10:AAA10,,match($A$3,$A$1:$AAA$1,0))   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2458265195
    C  =sumproduct(D10:Q10,D15:Q15)/C15   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2458265195
    D:Q  entered values: D=0.09431444506, E=0.1796057144, F=0.2694501939, G=0.3062492351, H=0.3062492351, I=0.3062492351, J=0.3062492351, K=0.3062492351, L=0.272154352, M=0.4460374829, N=0.4460374829, O=0.4460374829, P=0.4460374829, Q=0.3476017596  fmt 0%
[12] A="Number of children dewormed per year with hypothetical donation (Sightsavers)"
[14] A="Donation to Sightsavers (arbitrary size)" [note]
    B  =index(A14:AAA14,,match($A$3,$A$1:$AAA$1,0))   <- as written in B14  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:Q  =if(D7*$C$14<>0,D7*$C$14,0.01)   <- as written in D14  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=13679.17521, E=56812.72783, F=1723.551746, G=1575.644491, H=2558.721651, I=3386.945256, J=2359.976084, K=2291.787926, L=4161.427168, M=2911.910076, N=2563.104738, O=2022.72694, P=2763.312186, Q=1188.988697
[15] A="Total amount spent on the program by all contributors" [note]
    B  =index(A15:AAA15,,match($A$3,$A$1:$AAA$1,0))   <- as written in B15  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=220180.1829
    C  =sum(D15:Q15)   <- as written in C15  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=220180.1829
    D:Q  =D14/D8   <- as written in D15  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=22584.61524, E=109172.4667, F=4003.141383, G=4001.62903, H=6498.328078, I=8601.74902, J=5993.578412, K=5820.402474, L=9726.468384, M=11465.90493, N=10092.45288, O=7964.667238, P=10880.78752, Q=3373.991581
[16] A="Proportion of deworming going to children — Sightsavers" [note]
    B  =index(A16:AAA16,,match($A$3,$A$1:$AAA$1,0))   <- as written in B16  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  entered values: C=1  fmt 0%
    D:Q  =$C$16   <- as written in D16  (pattern 2 of 2 in this row)  fmt 0%
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1
[17] A="Worm burden adjustment — Sightsavers" [note]
    B  =index(A17:AAA17,,match($A$3,$A$1:$AAA$1,0))   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.1099346165
    C  =sumproduct(D17:Q17,D24:Q24)   <- as written in C17  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.1099346165
    D:Q  entered values: D=0.04871564124, E=0.178456373, F=0.01651459477, G=0.06022331467, H=0.1150291411, I=0.09018639114, J=0.04866366105, K=0.05679139162, L=0.07871657476, M=0.1234505662, N=0.02699435486, O=0.1015395166, P=0.1039075275, Q=0.01506934502  fmt 0.0%
[18] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B  =index(A18:AAA18,,match($A$3,$A$1:$AAA$1,0))   <- as written in B18  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.2291896943
    C  ='Deworm the World'!C25   <- as written in C18  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.2291896943
    D:Q  =$C$18   <- as written in D18  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.2291896943, E=0.2291896943, F=0.2291896943, G=0.2291896943, H=0.2291896943, I=0.2291896943, J=0.2291896943, K=0.2291896943, L=0.2291896943, M=0.2291896943, N=0.2291896943, O=0.2291896943, P=0.2291896943, Q=0.2291896943
[19] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption)"
    B  =index(A19:AAA19,,match($A$3,$A$1:$AAA$1,0))   <- as written in B19  (pattern 1 of 2 in this row)  fmt #,##0.00000
        values: B=0.02519588114
    C:Q  =C17*C16*C18   <- as written in C19  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: C=0.02519588114, D=0.01116512292, E=0.04090036157, F=0.003784974927, G=0.01380256308, H=0.02636349368, I=0.02066979141, J=0.0111532096, K=0.01301600168, L=0.0180410277, M=0.02829359751, N=0.006186827937, O=0.02327181077, P=0.02381453447, Q=0.003453738578
[20] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(A20:AAA20,,match($A$3,$A$1:$AAA$1,0))   <- as written in B20  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights and discount rate'!$A$1:$ZU$35,match($A20,'Moral weights and discount rate'!$A$1:$A$35,0),match('Deworm the World'!B$1,'Moral weights and discount rate'!$A$1:$ZU$1,0))   <- as written in C20  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:Q  =$C$20   <- as written in D20  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041, Q=1.442695041
[21] A="Units of value from each year of deworming — Sightsavers"
    B  =index(A21:AAA21,,match($A$3,$A$1:$AAA$1,0))   <- as written in B21  (pattern 1 of 3 in this row)  fmt #,##0.0000
        values: B=0.03634997277
    C  =(C19*$C$20)   <- as written in C21  (pattern 2 of 3 in this row)  fmt #,##0.0000
        values: C=0.03634997277
    D:Q  =(D19*D20)   <- as written in D21  (pattern 3 of 3 in this row)  fmt #,##0.0000
        values: D=0.01610786747, E=0.0590067488, F=0.005460564557, G=0.0199128893, H=0.03803448159, I=0.02982020557, J=0.01609068018, K=0.01877812108, L=0.0260277012, M=0.04081903282, N=0.008925705984, O=0.033574126, P=0.03435711078, Q=0.00498269152
[22] A="Cost per person dewormed (per year) - Sightsavers" [note]
    B  =index(A22:AAA22,,match($A$3,$A$1:$AAA$1,0))   <- as written in B22  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.131083869
    C  =average.weighted(D22:Q22,D23:Q23)   <- Google-only formula recovered from the export wrapper, as in C22; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.131083869
    D:Q  entered values: D=1.5164831, E=1.713718175, F=1.062102269, G=0.8716020816, H=0.8716020816, I=0.8716020816, J=0.8716020816, K=0.8716020816, L=0.998650175, M=0.6383728159, N=0.6383728159, O=0.6383728159, P=0.6383728159, Q=0.8891333213  fmt "$"#,##0.00
[23] A="Total number of children dewormed (per year)"
    B  =index(A23:AAA23,,match($A$3,$A$1:$AAA$1,0))   <- as written in B23  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=194663.0032
    C  =sum(D23:Q23)   <- as written in C23  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=194663.0032
    D:Q  =D15/D22   <- as written in D23  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=14892.75762, E=63705.0294, F=3769.073376, G=4591.119175, H=7455.613307, I=9868.894535, J=6876.507685, K=6677.820759, L=9739.61516, M=17961.14221, N=15809.65328, O=12476.51379, P=17044.56588, Q=3794.697039
[24] A="Percentage of children dewormed (per year) in each country" [note]
    B  =index(A24:AAA24,,match($A$3,$A$1:$AAA$1,0))   <- as written in B24  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D24:Q24)   <- as written in C24  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:Q  =D23/$C$23   <- as written in D24  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.07650533162, E=0.3272580221, F=0.01936204268, G=0.02358496016, H=0.0383001042, I=0.05069733012, J=0.03532519057, K=0.03430451934, L=0.05003321124, M=0.09226787787, N=0.08121550074, O=0.06409288658, P=0.08755934924, Q=0.01949367356
[26] A="Intuition check"
[28] A="Aggregate adjustment to Miguel and Kremer development effect — Sightsavers"
    B  =index(A28:AAA28,,match($A$3,$A$1:$AAA$1,0))   <- as written in B28  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.01286235013
    C  =product('Deworm the World'!C11:C12,C17)   <- as written in C28  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.01286235013
    D:Q  =product('Deworm the World'!$C$11:$C$12,D17)   <- as written in D28  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.005699730025, E=0.02087939564, F=0.001932207588, G=0.007046127817, H=0.01345840951, I=0.01055180776, J=0.005693648343, K=0.006644592819, L=0.009209839247, M=0.01444371624, N=0.003158339519, O=0.01188012345, P=0.01215718072, Q=0.001763113368
[30] A="Initial results"
[32]
    A,C:Q  =A19   <- as written in A32  (pattern 1 of 2 in this row)  fmt #,##0.00000
        values: A=Present value of lifetime benefits from …, C=0.02519588114, D=0.01116512292, E=0.04090036157, F=0.003784974927, G=0.01380256308, H=0.02636349368, I=0.02066979141, J=0.0111532096, K=0.01301600168, L=0.0180410277, M=0.02829359751, N=0.006186827937, O=0.02327181077, P=0.02381453447, Q=0.003453738578
    B  =index(A32:AAA32,,match($A$3,$A$1:$AAA$1,0))   <- as written in B32  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: B=0.02519588114
[33]
    A,C:Q  =A20   <- as written in A33  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041, Q=1.442695041
    B  =index(A33:AAA33,,match($A$3,$A$1:$AAA$1,0))   <- as written in B33  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=1.442695041
[34]
    A,C:Q  =A23   <- as written in A34  (pattern 1 of 2 in this row)
        values: A=Total number of children dewormed (per y…, C=194663.0032, D=14892.75762, E=63705.0294, F=3769.073376, G=4591.119175, H=7455.613307, I=9868.894535, J=6876.507685, K=6677.820759, L=9739.61516, M=17961.14221, N=15809.65328, O=12476.51379, P=17044.56588, Q=3794.697039
    B  =index(A34:AAA34,,match($A$3,$A$1:$AAA$1,0))   <- as written in B34  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=194663.0032
[35] A="Total units of value generated"
    B  =index(A35:AAA35,,match($A$3,$A$1:$AAA$1,0))   <- as written in B35  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7075.994865
    C  =sum(D35:Q35)   <- as written in C35  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7075.994865
    D:Q  =product(D32:D34)   <- as written in D35  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=239.8905659, E=3759.026667, F=20.58126849, G=91.42244791, H=283.570387, I=294.2924638, J=110.6476859, K=125.3969267, L=253.4997932, M=733.1564532, N=141.1123169, O=418.8880458, P=585.6020382, Q=18.90780475
[36] A="Units of value generated per dollar spent"
    B  =index(A36:AAA36,,match($A$3,$A$1:$AAA$1,0))   <- as written in B36  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.03213729216
    C:Q  =C35/C15   <- as written in C36  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.03213729216, D=0.01062185755, E=0.03443200268, F=0.005141279441, G=0.02284630765, H=0.04363743776, I=0.03421309586, J=0.01846103918, K=0.02154437383, L=0.02606288153, M=0.06394231052, N=0.0139819644, O=0.052593289, P=0.05381982115, Q=0.005603986939
[38] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B  =index(C38:AB38,,match($A$3,$C$1:$AB$1,0))   <- as written in B38  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=9.342665143
    C:Q  =C36/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C38  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=9.342665143, D=3.087891096, E=10.00976279, F=1.494626616, G=6.641673514, H=12.68588426, I=9.946124164, J=5.366827622, K=6.263186999, L=7.576767003, M=18.58873463, N=4.064711201, O=15.28944895, P=15.64601537, Q=1.629140787
[40] A="Downside adjustments — Sightsavers" [note]
[42] A="Risk of wastage"
[43] A="Double treatment" [note]
    B  =index(C43:AA43,,match($A$3,$C$1:$AA$1,0))   <- as written in B43  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:Q  =$C43   <- as written in D43  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[44] A="Ineffective goods" [note]
    B  =index(C44:AA44,,match($A$3,$C$1:$AA$1,0))   <- as written in B44  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:Q  =$C44   <- as written in D44  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[45] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C45:AA45,,match($A$3,$C$1:$AA$1,0))   <- as written in B45  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:Q  =$C45   <- as written in D45  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[46] A="Total adjustment for risk of wastage"
    B  =index(C46:AA46,,match($A$3,$C$1:$AA$1,0))   <- as written in B46  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:Q  =SUM(C43:C45)   <- as written in C46  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[48] A="Quality of monitoring and evaluation"
    B  =index(C48:AA48,,match($A$3,$C$1:$AA$1,0))   <- as written in B48  fmt 0%
        values: B=
[49] A="Misappropriation without monitoring results" [note]
    B  =index(C49:AA49,,match($A$3,$C$1:$AA$1,0))   <- as written in B49  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1
    C  entered values: C=0.1  fmt 0%
    D:Q  =$C49   <- as written in D49  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1
[50] A="False monitoring results" [note]
    B  =index(C50:AA50,,match($A$3,$C$1:$AA$1,0))   <- as written in B50  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:Q  =$C50   <- as written in D50  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05
[51] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C51:AA51,,match($A$3,$C$1:$AA$1,0))   <- as written in B51  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.15
    C:Q  =sum(C48:C50)   <- as written in C51  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15, K=0.15, L=0.15, M=0.15, N=0.15, O=0.15, P=0.15, Q=0.15
[53] A="Confidence in funds being used for intended purpose"
[54] A="Change of priorities" [note]
    B  =index(C54:AA54,,match($A$3,$C$1:$AA$1,0))   <- as written in B54  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02
    C  entered values: C=0.02  fmt 0%
    D:Q  =$C54   <- as written in D54  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02, P=0.02, Q=0.02
[55] A="Non-funding bottlenecks" [note]
    B  =index(C55:AA55,,match($A$3,$C$1:$AA$1,0))   <- as written in B55  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:Q  =$C55   <- as written in D55  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[56] A="Within-org fungibility" [note]
    B  =index(C56:AA56,,match($A$3,$C$1:$AA$1,0))   <- as written in B56  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:Q  =$C56   <- as written in D56  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05
[57] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C57:AA57,,match($A$3,$C$1:$AA$1,0))   <- as written in B57  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.07
    C:Q  =sum(C54:C56)   <- as written in C57  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.07, D=0.07, E=0.07, F=0.07, G=0.07, H=0.07, I=0.07, J=0.07, K=0.07, L=0.07, M=0.07, N=0.07, O=0.07, P=0.07, Q=0.07
[59] A="Total downside adjustment factor"
    B  =index(C59:AA59,,match($A$3,$C$1:$AA$1,0))   <- as written in B59  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.78
    C:Q  =1-sum(C46,C51,C57)   <- as written in C59  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.78, D=0.78, E=0.78, F=0.78, G=0.78, H=0.78, I=0.78, J=0.78, K=0.78, L=0.78, M=0.78, N=0.78, O=0.78, P=0.78, Q=0.78
[61] A="Results after downside adjustments"
[62] A="Total units of value generated"
    B  =index(C62:AA62,,match($A$3,$C$1:$AA$1,0))   <- as written in B62  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5519.275995
    C  =sum(D62:Q62)   <- as written in C62  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5519.275995
    D:Q  =D35*D59   <- as written in D62  (pattern 3 of 3 in this row)  fmt 0
        values: D=187.1146414, E=2932.0408, F=16.05338942, G=71.30950937, H=221.1849019, I=229.5481217, J=86.30519499, K=97.80960286, L=197.7298387, M=571.8620335, N=110.0676072, O=326.7326758, P=456.7695898, Q=14.74808771
[63] A="Units of value per dollar spent"
    B  =index(C63:AA63,,match($A$3,$C$1:$AA$1,0))   <- as written in B63  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.02506708788
    C:Q  =C62/C15   <- as written in C63  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.02506708788, D=0.008285048891, E=0.02685696209, F=0.004010197964, G=0.01782011997, H=0.03403720145, I=0.02668621477, J=0.01439961056, K=0.01680461159, L=0.02032904759, M=0.04987500221, N=0.01090593223, O=0.04102276542, P=0.0419794605, Q=0.004371109812
[64] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B  =index(C64:AA64,,match($A$3,$C$1:$AA$1,0))   <- as written in B64  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=7.287278812
    C:Q  =C63/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C64  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=7.287278812, D=2.408555055, E=7.807614978, F=1.16580876, G=5.180505341, H=9.894989721, I=7.757976848, J=4.186125545, K=4.885285859, L=5.909878262, M=14.49921301, N=3.170474737, O=11.92577018, P=12.20389199, Q=1.270729814
[66] A="Inclusion/exclusion — Deworming"
[67] A="Included effects"
[68]
    A  =filter(InclusionExclusion!C:C,InclusionExclusion!A:A="Deworming",InclusionExclusion!D:D="Included")   <- Google-only formula recovered from the export wrapper, as in A68; the stored result is all the export keeps
        values: A=Developmental effects
[70] A="Adjustments for excluded effects"
[71]
    A  =filter(InclusionExclusion!C:C,InclusionExclusion!A:A="Deworming",InclusionExclusion!D:D="Excluded")   <- Google-only formula recovered from the export wrapper, as in A71; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Direct health effects
    B  =index(C71:Z71,,match($A$3,$C$1:$Z$1,0))   <- as written in B71  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.008
    C  =iferror(if(isblank(A71),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A71)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C71  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.008
    D:Q  =$C71   <- as written in D71  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008, M=0.008, N=0.008, O=0.008, P=0.008, Q=0.008
[72] A="HIV reduction"
    B  =index(C72:Z72,,match($A$3,$C$1:$Z$1,0))   <- as written in B72  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A72),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A72)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C72  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.06
    D:Q  =$C72   <- as written in D72  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06, O=0.06, P=0.06, Q=0.06
[73] A="Possible increases in diseases of affluence (harms of deworming)"
    B  =index(C73:Z73,,match($A$3,$C$1:$Z$1,0))   <- as written in B73  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A73),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A73)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C73  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:Q  =$C73   <- as written in D73  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025, Q=-0.025
[74] A="Averted mortality"
    B  =index(C74:Z74,,match($A$3,$C$1:$Z$1,0))   <- as written in B74  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.035
    C  =iferror(if(isblank(A74),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A74)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C74  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.035
    D:Q  =$C74   <- as written in D74  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035, M=0.035, N=0.035, O=0.035, P=0.035, Q=0.035
[75] A="Short-term anemia effects"
    B  =index(C75:Z75,,match($A$3,$C$1:$Z$1,0))   <- as written in B75  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A75),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A75)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C75  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:Q  =$C75   <- as written in D75  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09, O=0.09, P=0.09, Q=0.09
[76] A="Investment of income increases"
    B  =index(C76:Z76,,match($A$3,$C$1:$Z$1,0))   <- as written in B76  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1
    C  =iferror(if(isblank(A76),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A76)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C76  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1
    D:Q  =$C76   <- as written in D76  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1
[77] A="Non-income long-run benefits of deworming"
    B  =index(C77:Z77,,match($A$3,$C$1:$Z$1,0))   <- as written in B77  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.04
    C  =iferror(if(isblank(A77),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A77)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C77  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.04
    D:Q  =$C77   <- as written in D77  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04, Q=0.04
[78] A="Other NTD prevention (relevant to Sightsavers and END Fund)"
    B  =index(C78:Z78,,match($A$3,$C$1:$Z$1,0))   <- as written in B78  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.14
    C  =iferror(if(isblank(A78),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A78)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C78  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.14
    D:Q  =$C78   <- as written in D78  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.14, E=0.14, F=0.14, G=0.14, H=0.14, I=0.14, J=0.14, K=0.14, L=0.14, M=0.14, N=0.14, O=0.14, P=0.14, Q=0.14
[79] A="Drug resistance"
    B  =index(C79:Z79,,match($A$3,$C$1:$Z$1,0))   <- as written in B79  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A79),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A79)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C79  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.04
    D:Q  =$C79   <- as written in D79  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04, O=-0.04, P=-0.04, Q=-0.04
[80] A="Unprogrammed deworming"
    B  =index(C80:Z80,,match($A$3,$C$1:$Z$1,0))   <- as written in B80  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.14
    C  =iferror(if(isblank(A80),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A80)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C80  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.14
    D:Q  =$C80   <- as written in D80  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14, M=-0.14, N=-0.14, O=-0.14, P=-0.14, Q=-0.14
[81] A="Marginal funding goes to lower priority areas"
    B  =index(C81:Z81,,match($A$3,$C$1:$Z$1,0))   <- as written in B81  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A81),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A81)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C81  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:Q  =$C81   <- as written in D81  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025, Q=-0.025
[82] A="General equilibrium effects"
    B  =index(C82:Z82,,match($A$3,$C$1:$Z$1,0))   <- as written in B82  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.03
    C  =iferror(if(isblank(A82),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A82)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C82  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.03
    D:Q  =$C82   <- as written in D82  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03, M=-0.03, N=-0.03, O=-0.03, P=-0.03, Q=-0.03
[83]
    B  =index(C83:Z83,,match($A$3,$C$1:$Z$1,0))   <- as written in B83  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A83),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A83)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C83  (pattern 2 of 3 in this row)  fmt 0%
        values: C=
    D:Q  =$C83   <- as written in D83  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=, P=, Q=
[84] A="Total adjustment factor for excluded effects"
    B  =index(C84:Z84,,match($A$3,$C$1:$Z$1,0))   <- as written in B84  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.213
    C:Q  =1+sum(C70:C83)   <- as written in C84  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.213, D=1.213, E=1.213, F=1.213, G=1.213, H=1.213, I=1.213, J=1.213, K=1.213, L=1.213, M=1.213, N=1.213, O=1.213, P=1.213, Q=1.213
[86] A="Results after adjustments for excluded effects"
[87] A="Total units of value generated"
    B  =index(A87:AAA87,,match($A$3,$A$1:$AAA$1,0))   <- as written in B87  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6694.881781
    C  =sum(D87:Q87)   <- as written in C87  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6694.881781
    D:Q  =D62*D84   <- as written in D87  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=226.97006, E=3556.565491, F=19.47276137, G=86.49843487, H=268.297286, I=278.4418717, J=104.6882015, K=118.6430483, L=239.8462943, M=693.6686467, N=133.5120075, O=396.3267357, P=554.0615124, Q=17.88943039
[88] A="Units of value generated per dollar spent"
    B  =index(C88:Z88,,match($A$3,$C$1:$Z$1,0))   <- as written in B88  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0.0304063776
    C:Q  =C87/C15   <- as written in C88  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.0304063776, D=0.0100497643, E=0.03257749502, F=0.00486437013, G=0.02161580552, H=0.04128712536, I=0.03237037851, J=0.01746672761, K=0.02038399386, L=0.02465913473, M=0.06049837768, N=0.01322889579, O=0.04976061445, P=0.05092108558, Q=0.005302156202
[89] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B  =index(C89:Z89,,match($A$3,$C$1:$Z$1,0))   <- as written in B89  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=8.839469199
    C:Q  =C88/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C89  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=8.839469199, D=2.921577282, E=9.470636968, F=1.414126026, G=6.283952978, H=12.00262253, I=9.410425917, J=5.077770286, K=5.925851747, L=7.168682332, M=17.58754538, N=3.845785856, O=14.46595923, P=14.80332098, Q=1.541395264
[91] A="Leverage/Funging adjustment" [note]
[93] A="Cost per child dewormed breakdown"
[94] A="Philanthropic actors"
    B  =index(A94:AAA94,,match($A$3,$A$1:$AAA$1,0))   <- as written in B94  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.5137082977
    C:Q  =C8*C22   <- as written in C94  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.5137082977, D=0.9185119079, E=0.8918091455, F=0.4572879257, G=0.3431939863, H=0.3431939863, I=0.3431939863, J=0.3431939863, K=0.3431939863, L=0.4272681312, M=0.1621227672, N=0.1621227672, O=0.1621227672, P=0.1621227672, Q=0.3133290179
[95] A="Government financial costs"
    B  =index(A95:AAA95,,match($A$3,$A$1:$AAA$1,0))   <- as written in B95  fmt "$"#,##0.00
        values: B=0
    C:Q  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0  fmt "$"#,##0.00
[96] A="Government in-kind costs"
    B  =index(A96:AAA96,,match($A$3,$A$1:$AAA$1,0))   <- as written in B96  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.3393251608
    C:Q  =C9*C22   <- as written in C96  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.3393251608, D=0.45494493, E=0.5141154525, F=0.3186306806, G=0.2614806245, H=0.2614806245, I=0.2614806245, J=0.2614806245, K=0.2614806245, L=0.2995950525, M=0.1915118448, N=0.1915118448, O=0.1915118448, P=0.1915118448, Q=0.2667399964
[97] A="Donated drug costs"
    B  =index(A97:AAA97,,match($A$3,$A$1:$AAA$1,0))   <- as written in B97  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.2780504109
    C:Q  =C10*C22   <- as written in C97  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.2780504109, D=0.143026262, E=0.3077935771, F=0.2861836622, G=0.2669274708, H=0.2669274708, I=0.2669274708, J=0.2669274708, K=0.2669274708, L=0.2717869913, M=0.284738204, N=0.284738204, O=0.284738204, P=0.284738204, Q=0.309064307
[98] A="Total costs"
    B  =index(A98:AAA98,,match($A$3,$A$1:$AAA$1,0))   <- as written in B98  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.131083869
    C:Q  =sum(C94:C97)   <- as written in C98  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.131083869, D=1.5164831, E=1.713718175, F=1.062102269, G=0.8716020816, H=0.8716020816, I=0.8716020816, J=0.8716020816, K=0.8716020816, L=0.998650175, M=0.6383728159, N=0.6383728159, O=0.6383728159, P=0.6383728159, Q=0.8891333213
[99] A="CHECKSUM"
    B  =index(A99:AAA99,,match($A$3,$A$1:$AAA$1,0))   <- as written in B99  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0
    C:Q  =(C98-C22)/C98   <- as written in C99  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[101] A="Total expenditure attributable to different actors:"
[102] A="Philanthropic actors"
    B  =index(A102:AAA102,,match($A$3,$A$1:$AAA$1,0))   <- as written in B102  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:Q  =C14   <- as written in C102  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=13679.17521, E=56812.72783, F=1723.551746, G=1575.644491, H=2558.721651, I=3386.945256, J=2359.976084, K=2291.787926, L=4161.427168, M=2911.910076, N=2563.104738, O=2022.72694, P=2763.312186, Q=1188.988697
[103] A="Government financial costs"
    B  =index(A103:AAA103,,match($A$3,$A$1:$AAA$1,0))   <- as written in B103  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D103:Q103)   <- as written in C103  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=0
    D:Q  =(D95/D94)*D102   <- as written in D103  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[104] A="Government in-kind costs"
    B  =index(A104:AAA104,,match($A$3,$A$1:$AAA$1,0))   <- as written in B104  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=66054.05487
    C  =sum(D104:Q104)   <- as written in C104  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=66054.05487
    D:Q  =(D96/D94)*D102   <- as written in D104  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=6775.384571, E=32751.74002, F=1200.942415, G=1200.488709, H=1949.498423, I=2580.524706, J=1798.073524, K=1746.120742, L=2917.940515, M=3439.771478, N=3027.735865, O=2389.400171, P=3264.236255, Q=1012.197474
[105] A="Donated drug costs"
    B  =index(A105:AAA105,,match($A$3,$A$1:$AAA$1,0))   <- as written in B105  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=54126.12802
    C  =sum(D105:Q105)   <- as written in C105  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=54126.12802
    D:Q  =(D97/D94)*D102   <- as written in D105  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=2130.055453, E=19607.99888, F=1078.647222, G=1225.49583, H=1990.108003, I=2634.279058, J=1835.528804, K=1782.493806, L=2647.100701, M=5114.223373, N=4501.612281, O=3552.540127, P=4853.239077, Q=1172.80541
[106] A="Total expenditure"
    B  =index(A106:AAA106,,match($A$3,$A$1:$AAA$1,0))   <- as written in B106  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=220180.1829
    C:Q  =sum(C102:C105)   <- as written in C106  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=220180.1829, D=22584.61523, E=109172.4667, F=4003.141383, G=4001.62903, H=6498.328078, I=8601.74902, J=5993.578412, K=5820.402474, L=9726.468384, M=11465.90493, N=10092.45288, O=7964.667238, P=10880.78752, Q=3373.991581
[108] A="Upstream / downstream expenditure"
[109] A="Expenditure causally upstream of our donation" [note]
    B  =index(A109:AAA109,,match($A$3,$A$1:$AAA$1,0))   <- as written in B109  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:Q  =C102+C103   <- as written in C109  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=13679.17521, E=56812.72783, F=1723.551746, G=1575.644491, H=2558.721651, I=3386.945256, J=2359.976084, K=2291.787926, L=4161.427168, M=2911.910076, N=2563.104738, O=2022.72694, P=2763.312186, Q=1188.988697
[110] A="Expenditure causally downstream of our donation" [note]
    B  =index(A110:AAA110,,match($A$3,$A$1:$AAA$1,0))   <- as written in B110  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=120180.1829
    C:Q  =C104+C105   <- as written in C110  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=120180.1829, D=8905.440024, E=52359.7389, F=2279.589637, G=2425.984539, H=3939.606427, I=5214.803764, J=3633.602328, K=3528.614548, L=5565.041216, M=8553.994851, N=7529.348146, O=5941.940299, P=8117.475332, Q=2185.002885
[112] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[113] A="Domestic government financial costs"
    B  =index(A113:O113,,match($A$3,$A$1:$O$1,0))   <- as written in B113  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.00360953606
    C:Q  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in C113  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606, G=0.00360953606, H=0.00360953606, I=0.00360953606, J=0.00360953606, K=0.00360953606, L=0.00360953606, M=0.00360953606, N=0.00360953606, O=0.00360953606, P=0.00360953606, Q=0.00360953606
[114] A="Domestic government in-kind costs"
    B  =index(A114:O114,,match($A$3,$A$1:$O$1,0))   <- as written in B114  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.00360953606
    C:Q  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in C114  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606, G=0.00360953606, H=0.00360953606, I=0.00360953606, J=0.00360953606, K=0.00360953606, L=0.00360953606, M=0.00360953606, N=0.00360953606, O=0.00360953606, P=0.00360953606, Q=0.00360953606
[115] A="Donated drug costs"
    B  =index(A115:O115,,match($A$3,$A$1:$O$1,0))   <- as written in B115  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.005443126011
    C:Q  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$34   <- as written in C115  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.005443126011, D=0.005443126011, E=0.005443126011, F=0.005443126011, G=0.005443126011, H=0.005443126011, I=0.005443126011, J=0.005443126011, K=0.005443126011, L=0.005443126011, M=0.005443126011, N=0.005443126011, O=0.005443126011, P=0.005443126011, Q=0.005443126011
[117] A="Probability of scenarios in absence of philanthropic spending"
[118] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B  =index(A118:AAA118,,match($A$3,$A$1:$AAA$1,0))   <- as written in B118  fmt 0%
        values: B=0.2
    C:Q  entered values: C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2  fmt 0%
[119] A="Scenario 3: Government financial costs would stay the same" [note]
    B  =index(A119:AAA119,,match($A$3,$A$1:$AAA$1,0))   <- as written in B119  fmt 0%
        values: B=0
    C:Q  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0  fmt 0%
[120] A="Scenario 4: Distributions would go unfunded" [note]
    B  =index(A120:AAA120,,match($A$3,$A$1:$AAA$1,0))   <- as written in B120  fmt 0%
        values: B=0.8
    C:Q  entered values: C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8, M=0.8, N=0.8, O=0.8, P=0.8, Q=0.8  fmt 0%
[122] A="What fraction of the program would still happen?"
[123] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A123:AAA123,,match($A$3,$A$1:$AAA$1,0))   <- as written in B123  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=1
    C:Q  =1   <- as written in C123  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1
[124] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A124:AAA124,,match($A$3,$A$1:$AAA$1,0))   <- as written in B124  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0
    C:Q  =C103/C109   <- as written in C124  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[125] A="Scenario 4: Distributions would go unfunded"
    B  =index(A125:AAA125,,match($A$3,$A$1:$AAA$1,0))   <- as written in B125
        values: B=0
    C  entered values: C=0
    D:Q  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0  fmt 0%
[127] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[128] A="Scenario 1: Government costs would replace philanthropic costs"
[129] A="Government financial"
    B  =index(A129:AAA129,,match($A$3,$A$1:$AAA$1,0))   <- as written in B129  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=100000
    C  =sumif(D129:U129,"<>#DIV/0!")   <- as written in C129  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=100000
    D:Q  =D102   <- as written in D129  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=13679.17521, E=56812.72783, F=1723.551746, G=1575.644491, H=2558.721651, I=3386.945256, J=2359.976084, K=2291.787926, L=4161.427168, M=2911.910076, N=2563.104738, O=2022.72694, P=2763.312186, Q=1188.988697
[130] A="Government in-kind"
    B  =index(A130:AAA130,,match($A$3,$A$1:$AAA$1,0))   <- as written in B130  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D130:U130,"<>#DIV/0!")   <- as written in C130  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:Q  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0  fmt "$"#,##0
[131] A="Donated drugs"
    B  =index(A131:AAA131,,match($A$3,$A$1:$AAA$1,0))   <- as written in B131  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D131:U131,"<>#DIV/0!")   <- as written in C131  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:Q  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0  fmt "$"#,##0
[133] A="Scenario 3: Government financial costs would stay the same"
[134] A="Government financial"
    B  =index(A134:AAA134,,match($A$3,$A$1:$AAA$1,0))   <- as written in B134  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D134:U134,"<>#DIV/0!")   <- as written in C134  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:Q  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0  fmt "$"#,##0
[135] A="Government in-kind" [note]
    B  =index(A135:AAA135,,match($A$3,$A$1:$AAA$1,0))   <- as written in B135  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-66054.05487
    C  =sumif(D135:U135,"<>#DIV/0!")   <- as written in C135  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-66054.05487
    D:Q  =(D104-D124*D104)*-1   <- as written in D135  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-6775.384571, E=-32751.74002, F=-1200.942415, G=-1200.488709, H=-1949.498423, I=-2580.524706, J=-1798.073524, K=-1746.120742, L=-2917.940515, M=-3439.771478, N=-3027.735865, O=-2389.400171, P=-3264.236255, Q=-1012.197474
[136] A="Donated drugs" [note]
    B  =index(A136:AAA136,,match($A$3,$A$1:$AAA$1,0))   <- as written in B136  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-54126.12802
    C  =sumif(D136:U136,"<>#DIV/0!")   <- as written in C136  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-54126.12802
    D:Q  =(D105-D105*D124)*-1   <- as written in D136  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-2130.055453, E=-19607.99888, F=-1078.647222, G=-1225.49583, H=-1990.108003, I=-2634.279058, J=-1835.528804, K=-1782.493806, L=-2647.100701, M=-5114.223373, N=-4501.612281, O=-3552.540127, P=-4853.239077, Q=-1172.80541
[138] A="Scenario 4: Distributions would go unfunded"
[139] A="Government financial"
    B  =index(A139:AAA139,,match($A$3,$A$1:$AAA$1,0))   <- as written in B139  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D139:U139,"<>#DIV/0!")   <- as written in C139  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=0
    D:Q  =-D103   <- as written in D139  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[140] A="Government in-kind" [note]
    B  =index(A140:AAA140,,match($A$3,$A$1:$AAA$1,0))   <- as written in B140  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-66054.05487
    C  =sumif(D140:U140,"<>#DIV/0!")   <- as written in C140  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-66054.05487
    D:Q  =-D104   <- as written in D140  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-6775.384571, E=-32751.74002, F=-1200.942415, G=-1200.488709, H=-1949.498423, I=-2580.524706, J=-1798.073524, K=-1746.120742, L=-2917.940515, M=-3439.771478, N=-3027.735865, O=-2389.400171, P=-3264.236255, Q=-1012.197474
[141] A="Donated drugs" [note]
    B  =index(A141:AAA141,,match($A$3,$A$1:$AAA$1,0))   <- as written in B141  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-54126.12802
    C  =sumif(D141:U141,"<>#DIV/0!")   <- as written in C141  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-54126.12802
    D:Q  =-D105   <- as written in D141  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-2130.055453, E=-19607.99888, F=-1078.647222, G=-1225.49583, H=-1990.108003, I=-2634.279058, J=-1835.528804, K=-1782.493806, L=-2647.100701, M=-5114.223373, N=-4501.612281, O=-3552.540127, P=-4853.239077, Q=-1172.80541
[143] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[144] A="Scenario 1: Government costs would replace philanthropic costs"
[145] A="Government financial"
    B  =index(A145:AAA145,,match($A$3,$A$1:$AAA$1,0))   <- as written in B145  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3059.066042
    C  =sumif(D145:U145,"<>#DIV/0!")   <- as written in C145  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3059.066042
    D:Q  =D129*D$36   <- as written in D145  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=145.2982505, E=1956.175997, F=8.861261158, G=35.99765879, H=111.6560568, I=115.8778827, J=43.56761095, K=49.37513582, L=108.4587833, M=186.1942583, N=35.83723919, O=106.3818625, P=148.7209676, Q=6.663077126
[146] A="Government in-kind"
    B  =index(A146:AAA146,,match($A$3,$A$1:$AAA$1,0))   <- as written in B146  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D146:U146,"<>#DIV/0!")   <- as written in C146  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =D130*D$36   <- as written in D146  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[147] A="Donated drugs"
    B  =index(A147:AAA147,,match($A$3,$A$1:$AAA$1,0))   <- as written in B147  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D147:U147,"<>#DIV/0!")   <- as written in C147  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =D131*D$36   <- as written in D147  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[149] A="Scenario 3: Government financial costs would stay the same"
[150] A="Government financial"
    B  =index(A150:AAA150,,match($A$3,$A$1:$AAA$1,0))   <- as written in B150  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D150:U150,"<>#DIV/0!")   <- as written in C150  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =D134*D$36   <- as written in D150  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[151] A="Government in-kind"
    B  =index(A151:AAA151,,match($A$3,$A$1:$AAA$1,0))   <- as written in B151  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2122.798459
    C  =sumif(D151:U151,"<>#DIV/0!")   <- as written in C151  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2122.798459
    D:Q  =D135*D$36   <- as written in D151  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-71.96716977, E=-1127.708, F=-6.174380548, G=-27.42673437, H=-85.07111611, I=-88.28773913, J=-33.19430577, K=-37.61907802, L=-76.04993795, M=-219.946936, N=-42.33369507, O=-125.6664138, P=-175.6806115, Q=-5.672341426
[152] A="Donated drugs"
    B  =index(A152:AAA152,,match($A$3,$A$1:$AAA$1,0))   <- as written in B152  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1894.130364
    C  =sumif(D152:U152,"<>#DIV/0!")   <- as written in C152  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1894.130364
    D:Q  =D136*D$36   <- as written in D152  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-22.6251456, E=-675.14267, F=-5.545626787, G=-27.99805475, H=-86.84321413, I=-90.12684193, J=-33.88576917, K=-38.4027129, L=-68.99107195, M=-327.015259, N=-62.94138264, O=-186.8397696, P=-261.2004591, Q=-6.572386202
[154] A="Scenario 4: Distributions would go unfunded"
[155] A="Government financial"
    B  =index(A155:AAA155,,match($A$3,$A$1:$AAA$1,0))   <- as written in B155  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D155:U155,"<>#DIV/0!")   <- as written in C155  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =D139*D$36   <- as written in D155  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[156] A="Government in-kind"
    B  =index(A156:AAA156,,match($A$3,$A$1:$AAA$1,0))   <- as written in B156  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2122.798459
    C  =sumif(D156:U156,"<>#DIV/0!")   <- as written in C156  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2122.798459
    D:Q  =D140*D$36   <- as written in D156  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-71.96716977, E=-1127.708, F=-6.174380548, G=-27.42673437, H=-85.07111611, I=-88.28773913, J=-33.19430577, K=-37.61907802, L=-76.04993795, M=-219.946936, N=-42.33369507, O=-125.6664138, P=-175.6806115, Q=-5.672341426
[157] A="Donated drugs"
    B  =index(A157:AAA157,,match($A$3,$A$1:$AAA$1,0))   <- as written in B157  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1894.130364
    C  =sumif(D157:U157,"<>#DIV/0!")   <- as written in C157  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1894.130364
    D:Q  =D141*D$36   <- as written in D157  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-22.6251456, E=-675.14267, F=-5.545626787, G=-27.99805475, H=-86.84321413, I=-90.12684193, J=-33.88576917, K=-38.4027129, L=-68.99107195, M=-327.015259, N=-62.94138264, O=-186.8397696, P=-261.2004591, Q=-6.572386202
[160] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[161] A="Scenario 1: Government costs would replace philanthropic costs"
[162] A="Government financial"
    B  =index(A162:AAA162,,match($A$3,$A$1:$AAA$1,0))   <- as written in B162  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-360.953606
    C  =sumif(D162:U162,"<>#DIV/0!")   <- as written in C162  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-360.953606
    D:Q  =-D129*D113   <- as written in D162  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-49.3754762, E=-205.0675898, F=-6.22122218, G=-5.68734561, H=-9.235798068, I=-12.22530104, J=-8.518418778, K=-8.272291162, L=-15.02082143, M=-10.51064442, N=-9.251618978, O=-7.301105829, P=-9.974274981, Q=-4.291697576
[163] A="Government in-kind"
    B  =index(A163:AAA163,,match($A$3,$A$1:$AAA$1,0))   <- as written in B163  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D163:U163,"<>#DIV/0!")   <- as written in C163  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =-D130*D114   <- as written in D163  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[164] A="Donated drugs"
    B  =index(A164:AAA164,,match($A$3,$A$1:$AAA$1,0))   <- as written in B164  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D164:U164,"<>#DIV/0!")   <- as written in C164  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =-D131*D115   <- as written in D164  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[166] A="Scenario 3: Government financial costs would stay the same"
[167] A="Government financial"
    B  =index(A167:AAA167,,match($A$3,$A$1:$AAA$1,0))   <- as written in B167  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D167:U167,"<>#DIV/0!")   <- as written in C167  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =-D134*D113   <- as written in D167  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[168] A="Government in-kind"
    B  =index(A168:AAA168,,match($A$3,$A$1:$AAA$1,0))   <- as written in B168  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=238.424493
    C  =sumif(D168:U168,"<>#DIV/0!")   <- as written in C168  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=238.424493
    D:Q  =-D135*D114   <- as written in D168  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=24.45599493, E=118.2185866, F=4.334844953, G=4.333207285, H=7.036784859, I=9.314496982, J=6.490211223, K=6.302685785, L=10.53241151, M=12.41597919, N=10.92872179, O=8.624626082, P=11.78237847, Q=3.653563284
[169] A="Donated drugs"
    B  =index(A169:AAA169,,match($A$3,$A$1:$AAA$1,0))   <- as written in B169  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=294.6153353
    C  =sumif(D169:U169,"<>#DIV/0!")   <- as written in C169  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=294.6153353
    D:Q  =-D136*D115   <- as written in D169  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=11.59416024, E=106.7288087, F=5.871212752, G=6.670528227, H=10.83240864, I=14.33871286, J=9.99101458, K=9.702338399, L=14.40850268, M=27.83736227, N=24.5028429, O=19.33692357, P=26.41679186, Q=6.383727636
[170]
    B  =index(A170:AAA170,,match($A$3,$A$1:$AAA$1,0))   <- as written in B170  fmt #,##0
        values: B=
[171] A="Scenario 4: Distributions would go unfunded"
[172] A="Government financial"
    B  =index(A172:AAA172,,match($A$3,$A$1:$AAA$1,0))   <- as written in B172  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D172:U172,"<>#DIV/0!")   <- as written in C172  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =-D139*D113   <- as written in D172  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[173] A="Government in-kind"
    B  =index(A173:AAA173,,match($A$3,$A$1:$AAA$1,0))   <- as written in B173  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=238.424493
    C  =sumif(D173:U173,"<>#DIV/0!")   <- as written in C173  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=238.424493
    D:Q  =-D140*D114   <- as written in D173  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=24.45599493, E=118.2185866, F=4.334844953, G=4.333207285, H=7.036784859, I=9.314496982, J=6.490211223, K=6.302685785, L=10.53241151, M=12.41597919, N=10.92872179, O=8.624626082, P=11.78237847, Q=3.653563284
[174] A="Donated drugs"
    B  =index(A174:AAA174,,match($A$3,$A$1:$AAA$1,0))   <- as written in B174  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=294.6153353
    C  =sumif(D174:U174,"<>#DIV/0!")   <- as written in C174  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=294.6153353
    D:Q  =-D141*D115   <- as written in D174  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=11.59416024, E=106.7288087, F=5.871212752, G=6.670528227, H=10.83240864, I=14.33871286, J=9.99101458, K=9.702338399, L=14.40850268, M=27.83736227, N=24.5028429, O=19.33692357, P=26.41679186, Q=6.383727636
[177] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[178] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A178:AAA178,,match($A$3,$A$1:$AAA$1,0))   <- as written in B178  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2698.112436
    C  =sumif(D178:U178,"<>#DIV/0!")   <- as written in C178  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2698.112436
    D:Q  =sum(D145:D147,D162:D164)   <- as written in D178  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=95.92277433, E=1751.108407, F=2.640038978, G=30.31031318, H=102.4202587, I=103.6525817, J=35.04919217, K=41.10284466, L=93.43796184, M=175.6836139, N=26.58562021, O=99.08075667, P=138.7466927, Q=2.37137955
[179] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A179:AAA179,,match($A$3,$A$1:$AAA$1,0))   <- as written in B179  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-3483.888995
    C  =sumif(D179:U179,"<>#DIV/0!")   <- as written in C179  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-3483.888995
    D:Q  =sum(D150:D152,D167:D169)   <- as written in D179  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-58.5421602, E=-1577.903275, F=-1.513949629, G=-44.42105361, H=-154.0451367, I=-154.7613712, J=-50.59884913, K=-60.01676674, L=-120.1000957, M=-506.7088535, N=-69.84351302, O=-284.5446337, P=-398.6819002, Q=-2.207436708
[180] A="Scenario 4: Distributions would go unfunded"
    B  =index(A180:AAA180,,match($A$3,$A$1:$AAA$1,0))   <- as written in B180  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-3483.888995
    C  =sumif(D180:U180,"<>#DIV/0!")   <- as written in C180  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-3483.888995
    D:Q  =sum(D155:D157,D172:D174)   <- as written in D180  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-58.5421602, E=-1577.903275, F=-1.513949629, G=-44.42105361, H=-154.0451367, I=-154.7613712, J=-50.59884913, K=-60.01676674, L=-120.1000957, M=-506.7088535, N=-69.84351302, O=-284.5446337, P=-398.6819002, Q=-2.207436708
[182] A="Net units of value created by philanthropic spending"
[183] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A183:AAA183,,match($A$3,$A$1:$AAA$1,0))   <- as written in B183  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=196.192309
    C  =sumif(D183:U183,"<>#DIV/0!")   <- as written in C183  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=196.192309
    D:Q  =D$8*D$87-D178   <- as written in D183  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=41.54971243, E=99.7079506, F=5.743954654, G=3.748511707, H=3.22200285, I=5.984118274, J=6.171867252, K=5.612946347, L=9.179231359, M=0.4822216728, N=7.321425275, O=1.571378715, P=1.964163665, Q=3.932824242
[184] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A184:AAA184,,match($A$3,$A$1:$AAA$1,0))   <- as written in B184  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6378.19374
    C  =sumif(D184:U184,"<>#DIV/0!")   <- as written in C184  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6378.19374
    D:Q  =D$8*D$87-D179   <- as written in D184  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=196.014647, E=3428.719633, F=9.897943261, G=78.4798785, H=259.6873983, I=264.3980712, J=91.81990856, K=106.7325577, L=222.7172889, M=682.874689, N=103.7505585, O=385.1967691, P=539.3927566, Q=8.5116405
[185] A="Scenario 4: Distributions would go unfunded"
    B  =index(A185:AAA185,,match($A$3,$A$1:$AAA$1,0))   <- as written in B185  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6378.19374
    C  =sumif(D185:U185,"<>#DIV/0!")   <- as written in C185  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6378.19374
    D:Q  =D$8*D$87-D180   <- as written in D185  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=196.014647, E=3428.719633, F=9.897943261, G=78.4798785, H=259.6873983, I=264.3980712, J=91.81990856, K=106.7325577, L=222.7172889, M=682.874689, N=103.7505585, O=385.1967691, P=539.3927566, Q=8.5116405
[186] A="Overall"
    B  =index(A186:P186,,match($A$3,$A$1:$P$1,0))   <- as written in B186  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5141.793453
    C  =SUM(D186:Q186)   <- as written in C186  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5141.793453
    D:Q  =SUMPRODUCT(D183:D185,D118:D120)   <- as written in D186  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=165.1216601, E=2762.917296, F=9.067145539, G=63.53360514, H=208.3943192, I=212.7152806, J=74.6903003, K=86.50863547, L=180.0096774, M=546.3961956, N=84.46473186, O=308.471691, P=431.907038, Q=7.595877248
[188] A="Results after leverage / funging"
[190] A="Total units of value generated, after accounting for leverage/funging"
    B  =index(A190:AAA190,,match($A$3,$A$1:$AAA$1,0))   <- as written in B190  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5141.793453
    C:Q  =C186   <- as written in C190  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5141.793453, D=165.1216601, E=2762.917296, F=9.067145539, G=63.53360514, H=208.3943192, I=212.7152806, J=74.6903003, K=86.50863547, L=180.0096774, M=546.3961956, N=84.46473186, O=308.471691, P=431.907038, Q=7.595877248
[191] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B  =index(A191:AAA191,,match($A$3,$A$1:$AAA$1,0))   <- as written in B191  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.05141793453
    C:Q  =C190/C102   <- as written in C191  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.05141793453, D=0.01207102457, E=0.04863201261, F=0.005260732995, G=0.040322297, H=0.08144470077, I=0.06280446376, J=0.03164875305, K=0.03774722542, L=0.04325671702, M=0.1876418506, N=0.03295406958, O=0.1525028836, P=0.1563004861, Q=0.006388519311
[193] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging"
    B  =index(C193:F193,,match($A$3,$C$1:$F$1,0))   <- as written in B193  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=14.94776045
    C:Q  =C191/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C193  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=14.94776045, D=3.509179925, E=14.13786223, F=1.529353081, G=11.72213629, H=23.67687244, I=18.25795003, J=9.200641439, K=10.97353459, L=12.57520454, M=54.54955473, N=9.580111344, O=44.3342696, P=45.43827453, Q=1.857212997
[194] A="% change in cost-effectiveness from leverage and funging"
    B  =index(C194:F,,match($A$3,$C$1:$F$1,0))   <- as written in B194  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6910246662
    C:Q  =(C193-C89)/C89   <- as written in C194  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.6910246662, D=0.2011251411, E=0.4928100697, F=0.0814828753, G=0.8654080211, H=0.9726415936, I=0.9401831749, J=0.8119451887, K=0.8518071428, L=0.7541863287, M=2.101601363, N=1.491067288, O=2.064730717, P=2.069464925, Q=0.2048908156
```
