# Sightsavers

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Senegal" | C="Chad" | D="DRC" | E="West, Cameroon" | F="North, Cameroon" | G="Far-North, Cameroon" | H="East, Cameroon" | I="Adamoua, Cameroon" | J="Benue State" [note] | K="Kebbi State" [note] | L="Kogi State" [note] | M="Kwara State" [note] | N="Sokoto State" [note] | O="Taraba State" [note]
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B:O  entered values: B=0.1367917521, C=0.5681272783, D=0.01723551746, E=0.01575644491, F=0.02558721651, G=0.03386945256, H=0.02359976084, I=0.02291787926, J=0.04161427168, K=0.02911910076, L=0.02563104738, M=0.0202272694, N=0.02763312186, O=0.01188988697  fmt 0%
[8] A="Percentage of total costs covered by Sightsavers" [note]
    B:O  entered values: B=0.6056855549, C=0.5203942856, D=0.4305498061, E=0.3937507649, F=0.3937507649, G=0.3937507649, H=0.3937507649, I=0.3937507649, J=0.427845648, K=0.2539625171, L=0.2539625171, M=0.2539625171, N=0.2539625171, O=0.3523982404  fmt 0%
[9] A="Percentage of total costs covered by domestic governments" [note]
    B:O  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3  fmt 0%
[10] A="Percentage of total costs covered by drug donations" [note]
    B:O  entered values: B=0.09431444506, C=0.1796057144, D=0.2694501939, E=0.3062492351, F=0.3062492351, G=0.3062492351, H=0.3062492351, I=0.3062492351, J=0.272154352, K=0.4460374829, L=0.4460374829, M=0.4460374829, N=0.4460374829, O=0.3476017596  fmt 0%
[12] A="Number of children dewormed per year with hypothetical donation (Sightsavers)"
[14] A="Donation to Sightsavers (arbitrary size)" [note]
    B:O  =if(B7*100000<>0,B7*100000,0.01)   <- as written in B14  fmt "$"#,##0
        values: B=13679.17521, C=56812.72783, D=1723.551746, E=1575.644491, F=2558.721651, G=3386.945256, H=2359.976084, I=2291.787926, J=4161.427168, K=2911.910076, L=2563.104738, M=2022.72694, N=2763.312186, O=1188.988697
[15] A="Total amount spent on the program by all contributors" [note]
    B:O  =B14/B8   <- as written in B15  fmt "$"#,##0
        values: B=22584.61524, C=109172.4667, D=4003.141383, E=4001.62903, F=6498.328078, G=8601.74902, H=5993.578412, I=5820.402474, J=9726.468384, K=11465.90493, L=10092.45288, M=7964.667238, N=10880.78752, O=3373.991581
[16] A="Proportion of deworming going to children — Sightsavers" [note]
    B:O  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1  fmt 0%
[17] A="Worm burden adjustment — Sightsavers" [note]
    B:O  entered values: B=0.04871564124, C=0.178456373, D=0.01651459477, E=0.06022331467, F=0.1150291411, G=0.09018639114, H=0.04866366105, I=0.05679139162, J=0.07871657476, K=0.1234505662, L=0.02699435486, M=0.1015395166, N=0.1039075275, O=0.01506934502  fmt 0.0%
[18] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B:O  ='Deworm the World'!$B$25   <- as written in B18  fmt #,##0.00
        values: B=0.2291896943, C=0.2291896943, D=0.2291896943, E=0.2291896943, F=0.2291896943, G=0.2291896943, H=0.2291896943, I=0.2291896943, J=0.2291896943, K=0.2291896943, L=0.2291896943, M=0.2291896943, N=0.2291896943, O=0.2291896943
[19] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption)"
    B:O  =B17*B16*B18   <- as written in B19  fmt #,##0.00000
        values: B=0.01116512292, C=0.04090036157, D=0.003784974927, E=0.01380256308, F=0.02636349368, G=0.02066979141, H=0.0111532096, I=0.01301600168, J=0.0180410277, K=0.02829359751, L=0.006186827937, M=0.02327181077, N=0.02381453447, O=0.003453738578
[20] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:O  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A20,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU$1,0))   <- as written in B20  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041
[21] A="Units of value from each year of deworming — Sightsavers"
    B:O  =(B19*B20)   <- as written in B21  fmt #,##0.0000
        values: B=0.01610786747, C=0.0590067488, D=0.005460564557, E=0.0199128893, F=0.03803448159, G=0.02982020557, H=0.01609068018, I=0.01877812108, J=0.0260277012, K=0.04081903282, L=0.008925705984, M=0.033574126, N=0.03435711078, O=0.00498269152
[22] A="Cost per person dewormed (per year) - Sightsavers" [note]
    B:O  entered values: B=1.5164831, C=1.713718175, D=1.062102269, E=0.8716020816, F=0.8716020816, G=0.8716020816, H=0.8716020816, I=0.8716020816, J=0.998650175, K=0.6383728159, L=0.6383728159, M=0.6383728159, N=0.6383728159, O=0.8891333213  fmt "$"#,##0.00
[23] A="Total number of children dewormed (per year)"
    B:O  =B15/B22   <- as written in B23  fmt #,##0
        values: B=14892.75762, C=63705.0294, D=3769.073376, E=4591.119175, F=7455.613307, G=9868.894535, H=6876.507685, I=6677.820759, J=9739.61516, K=17961.14221, L=15809.65328, M=12476.51379, N=17044.56588, O=3794.697039
[24] A="Percentage of children dewormed (per year) in each country" [note]
    B:O  =B23/sum($B$23:$O$23)   <- as written in B24  fmt 0%
        values: B=0.07650533162, C=0.3272580221, D=0.01936204268, E=0.02358496016, F=0.0383001042, G=0.05069733012, H=0.03532519057, I=0.03430451934, J=0.05003321124, K=0.09226787787, L=0.08121550074, M=0.06409288658, N=0.08755934924, O=0.01949367356
[26] A="Intuition check"
[28] A="Aggregate adjustment to Miguel and Kremer development effect — Sightsavers"
    B:O  =product('Deworm the World'!$B$11:$B$12,B17)   <- as written in B28  fmt 0.00%
        values: B=0.005699730025, C=0.02087939564, D=0.001932207588, E=0.007046127817, F=0.01345840951, G=0.01055180776, H=0.005693648343, I=0.006644592819, J=0.009209839247, K=0.01444371624, L=0.003158339519, M=0.01188012345, N=0.01215718072, O=0.001763113368
[30] A="Initial results"
[32]
    A:O  =A19   <- as written in A32  fmt #,##0.00000
        values: A=Present value of lifetime benefits from …, B=0.01116512292, C=0.04090036157, D=0.003784974927, E=0.01380256308, F=0.02636349368, G=0.02066979141, H=0.0111532096, I=0.01301600168, J=0.0180410277, K=0.02829359751, L=0.006186827937, M=0.02327181077, N=0.02381453447, O=0.003453738578
[33]
    A:O  =A20   <- as written in A33  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041
[34]
    A:O  =A23   <- as written in A34
        values: A=Total number of children dewormed (per y…, B=14892.75762, C=63705.0294, D=3769.073376, E=4591.119175, F=7455.613307, G=9868.894535, H=6876.507685, I=6677.820759, J=9739.61516, K=17961.14221, L=15809.65328, M=12476.51379, N=17044.56588, O=3794.697039
[35] A="Total units of value generated"
    B:O  =product(B32:B34)   <- as written in B35  fmt #,##0
        values: B=239.8905659, C=3759.026667, D=20.58126849, E=91.42244791, F=283.570387, G=294.2924638, H=110.6476859, I=125.3969267, J=253.4997932, K=733.1564532, L=141.1123169, M=418.8880458, N=585.6020382, O=18.90780475
[36] A="Units of value generated per dollar spent"
    B:O  =B35/B15   <- as written in B36  fmt #,##0.00
        values: B=0.01062185755, C=0.03443200268, D=0.005141279441, E=0.02284630765, F=0.04363743776, G=0.03421309586, H=0.01846103918, I=0.02154437383, J=0.02606288153, K=0.06394231052, L=0.0139819644, M=0.052593289, N=0.05381982115, O=0.005603986939
[38] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:O  =B36/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B38  fmt #,##0.0
        values: B=3.087891096, C=10.00976279, D=1.494626616, E=6.641673514, F=12.68588426, G=9.946124164, H=5.366827622, I=6.263186999, J=7.576767003, K=18.58873463, L=4.064711201, M=15.28944895, N=15.64601537, O=1.629140787
[40] A="Downside adjustments — Sightsavers" [note]
[42] A="Risk of wastage"
[43] A="Double treatment" [note]
    B:O  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt 0%
[44] A="Ineffective goods" [note]
    B:O  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt 0%
[45] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:O  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt 0%
[46] A="Total adjustment for risk of wastage"
    B:O  =SUM(B43:B45)   <- as written in B46  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0
[48] A="Quality of monitoring and evaluation"
[49] A="Misappropriation without monitoring results" [note]
    B:O  entered values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1  fmt 0%
[50] A="False monitoring results" [note]
    B:O  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05  fmt 0%
[51] A="Total adjustment for quality of monitoring and evaluation"
    B:O  =sum(B48:B50)   <- as written in B51  fmt 0%
        values: B=0.15, C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15, K=0.15, L=0.15, M=0.15, N=0.15, O=0.15
[53] A="Confidence in funds being used for intended purpose"
[54] A="Change of priorities" [note]
    B:O  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02  fmt 0%
[55] A="Non-funding bottlenecks" [note]
    B:O  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt 0%
[56] A="Within-org fungibility" [note]
    B:O  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05  fmt 0%
[57] A="Total adjustment for confidence in funds being used for intended purpose"
    B:O  =sum(B54:B56)   <- as written in B57  fmt 0%
        values: B=0.07, C=0.07, D=0.07, E=0.07, F=0.07, G=0.07, H=0.07, I=0.07, J=0.07, K=0.07, L=0.07, M=0.07, N=0.07, O=0.07
[59] A="Total downside adjustment factor"
    B:O  =1-sum(B46,B51,B57)   <- as written in B59  fmt 0%
        values: B=0.78, C=0.78, D=0.78, E=0.78, F=0.78, G=0.78, H=0.78, I=0.78, J=0.78, K=0.78, L=0.78, M=0.78, N=0.78, O=0.78
[61] A="Results after downside adjustments"
[62] A="Total units of value generated"
    B:O  =B35*B59   <- as written in B62  fmt 0
        values: B=187.1146414, C=2932.0408, D=16.05338942, E=71.30950937, F=221.1849019, G=229.5481217, H=86.30519499, I=97.80960286, J=197.7298387, K=571.8620335, L=110.0676072, M=326.7326758, N=456.7695898, O=14.74808771
[63] A="Units of value per dollar spent"
    B:O  =B62/B15   <- as written in B63  fmt #,##0.00
        values: B=0.008285048891, C=0.02685696209, D=0.004010197964, E=0.01782011997, F=0.03403720145, G=0.02668621477, H=0.01439961056, I=0.01680461159, J=0.02032904759, K=0.04987500221, L=0.01090593223, M=0.04102276542, N=0.0419794605, O=0.004371109812
[64] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B:O  =B63/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B64  fmt #,##0.0
        values: B=2.408555055, C=7.807614978, D=1.16580876, E=5.180505341, F=9.894989721, G=7.757976848, H=4.186125545, I=4.885285859, J=5.909878262, K=14.49921301, L=3.170474737, M=11.92577018, N=12.20389199, O=1.270729814
[66] A="Adjustments for effects excluded from our core model — Deworming"
[67] A="Effects included in our core model (above)"
[68]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="Deworming",'Adjustments for excluded effect'!D:D="Included")   <- Google-only formula recovered from the export wrapper, as in A68; the stored result is all the export keeps
        values: A=Developmental effects
[70] A="Adjustments for excluded effects"
[71]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="Deworming",'Adjustments for excluded effect'!D:D="Excluded")   <- Google-only formula recovered from the export wrapper, as in A71; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Direct health effects
    B:O  =iferror(if(isblank($A71),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A71)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B71  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.008, C=0.008, D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008, M=0.008, N=0.008, O=0.008
[72] A="HIV reduction"
    B:O  =iferror(if(isblank($A72),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A72)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B72  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06, O=0.06
[73] A="Possible increases in diseases of affluence (harms of deworming)"
    B:O  =iferror(if(isblank($A73),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A73)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B73  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025
[74] A="Averted mortality"
    B:O  =iferror(if(isblank($A74),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A74)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B74  fmt 0%
        values: B=0.035, C=0.035, D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035, M=0.035, N=0.035, O=0.035
[75] A="Short-term anemia effects"
    B:O  =iferror(if(isblank($A75),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A75)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B75  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09, O=0.09
[76] A="Investment of income increases"
    B:O  =iferror(if(isblank($A76),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A76)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B76  fmt 0%
        values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1
[77] A="Non-income long-run benefits of deworming"
    B:O  =iferror(if(isblank($A77),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A77)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B77  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04
[78] A="Other NTD prevention (relevant to Sightsavers and END Fund)"
    B:O  =iferror(if(isblank($A78),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A78)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B78  fmt 0%
        values: B=0.14, C=0.14, D=0.14, E=0.14, F=0.14, G=0.14, H=0.14, I=0.14, J=0.14, K=0.14, L=0.14, M=0.14, N=0.14, O=0.14
[79] A="Drug resistance"
    B:O  =iferror(if(isblank($A79),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A79)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B79  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04, O=-0.04
[80] A="Unprogrammed deworming"
    B:O  =iferror(if(isblank($A80),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A80)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B80  fmt 0%
        values: B=-0.14, C=-0.14, D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14, M=-0.14, N=-0.14, O=-0.14
[81] A="Marginal funding goes to lower priority areas"
    B:O  =iferror(if(isblank($A81),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A81)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B81  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025
[82] A="General equilibrium effects"
    B:O  =iferror(if(isblank($A82),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A82)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B82  fmt 0%
        values: B=-0.03, C=-0.03, D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03, M=-0.03, N=-0.03, O=-0.03
[83]
    B:O  =iferror(if(isblank($A83),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A83)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B83  fmt 0%
        values: B=, C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=
[84] A="Total adjustment factor for excluded effects"
    B:O  =1+sum(B70:B83)   <- as written in B84  fmt 0%
        values: B=1.213, C=1.213, D=1.213, E=1.213, F=1.213, G=1.213, H=1.213, I=1.213, J=1.213, K=1.213, L=1.213, M=1.213, N=1.213, O=1.213
[86] A="Results after adjustments for excluded effects"
[87] A="Total units of value generated"
    B:O  =B62*B84   <- as written in B87  fmt #,##0
        values: B=226.97006, C=3556.565491, D=19.47276137, E=86.49843487, F=268.297286, G=278.4418717, H=104.6882015, I=118.6430483, J=239.8462943, K=693.6686467, L=133.5120075, M=396.3267357, N=554.0615124, O=17.88943039
[88] A="Units of value generated per dollar spent"
    B:O  =B87/B15   <- as written in B88  fmt #,##0.00
        values: B=0.0100497643, C=0.03257749502, D=0.00486437013, E=0.02161580552, F=0.04128712536, G=0.03237037851, H=0.01746672761, I=0.02038399386, J=0.02465913473, K=0.06049837768, L=0.01322889579, M=0.04976061445, N=0.05092108558, O=0.005302156202
[89] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B:O  =B88/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B89  fmt #,##0.0
        values: B=2.921577282, C=9.470636968, D=1.414126026, E=6.283952978, F=12.00262253, G=9.410425917, H=5.077770286, I=5.925851747, J=7.168682332, K=17.58754538, L=3.845785856, M=14.46595923, N=14.80332098, O=1.541395264
[91] A="Leverage/Funging adjustment" [note]
[93] A="Cost per child dewormed breakdown"
[94] A="Philanthropic actors"
    B:O  =B8*B22   <- as written in B94  fmt "$"#,##0.00
        values: B=0.9185119079, C=0.8918091455, D=0.4572879257, E=0.3431939863, F=0.3431939863, G=0.3431939863, H=0.3431939863, I=0.3431939863, J=0.4272681312, K=0.1621227672, L=0.1621227672, M=0.1621227672, N=0.1621227672, O=0.3133290179
[95] A="Government financial costs"
    B:O  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt "$"#,##0.00
[96] A="Government in-kind costs"
    B:O  =B9*B22   <- as written in B96  fmt "$"#,##0.00
        values: B=0.45494493, C=0.5141154525, D=0.3186306806, E=0.2614806245, F=0.2614806245, G=0.2614806245, H=0.2614806245, I=0.2614806245, J=0.2995950525, K=0.1915118448, L=0.1915118448, M=0.1915118448, N=0.1915118448, O=0.2667399964
[97] A="Donated drug costs"
    B:O  =B10*B22   <- as written in B97  fmt "$"#,##0.00
        values: B=0.143026262, C=0.3077935771, D=0.2861836622, E=0.2669274708, F=0.2669274708, G=0.2669274708, H=0.2669274708, I=0.2669274708, J=0.2717869913, K=0.284738204, L=0.284738204, M=0.284738204, N=0.284738204, O=0.309064307
[98] A="Total costs"
    B:O  =sum(B94:B97)   <- as written in B98  fmt "$"#,##0.00
        values: B=1.5164831, C=1.713718175, D=1.062102269, E=0.8716020816, F=0.8716020816, G=0.8716020816, H=0.8716020816, I=0.8716020816, J=0.998650175, K=0.6383728159, L=0.6383728159, M=0.6383728159, N=0.6383728159, O=0.8891333213
[99] A="CHECKSUM"
    B:O  =(B98-B22)/B98   <- as written in B99  fmt 0.00%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0
[101] A="Total expenditure attributable to different actors:"
[102] A="Philanthropic actors"
    B:O  =B14   <- as written in B102  fmt "$"#,##0
        values: B=13679.17521, C=56812.72783, D=1723.551746, E=1575.644491, F=2558.721651, G=3386.945256, H=2359.976084, I=2291.787926, J=4161.427168, K=2911.910076, L=2563.104738, M=2022.72694, N=2763.312186, O=1188.988697
[103] A="Government financial costs"
    B:O  =(B95/B94)*B102   <- as written in B103  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0
[104] A="Government in-kind costs"
    B:O  =(B96/B94)*B102   <- as written in B104  fmt "$"#,##0
        values: B=6775.384571, C=32751.74002, D=1200.942415, E=1200.488709, F=1949.498423, G=2580.524706, H=1798.073524, I=1746.120742, J=2917.940515, K=3439.771478, L=3027.735865, M=2389.400171, N=3264.236255, O=1012.197474
[105] A="Donated drug costs"
    B:O  =(B97/B94)*B102   <- as written in B105  fmt "$"#,##0
        values: B=2130.055453, C=19607.99888, D=1078.647222, E=1225.49583, F=1990.108003, G=2634.279058, H=1835.528804, I=1782.493806, J=2647.100701, K=5114.223373, L=4501.612281, M=3552.540127, N=4853.239077, O=1172.80541
[106] A="Total expenditure"
    B:O  =sum(B102:B105)   <- as written in B106  fmt "$"#,##0
        values: B=22584.61523, C=109172.4667, D=4003.141383, E=4001.62903, F=6498.328078, G=8601.74902, H=5993.578412, I=5820.402474, J=9726.468384, K=11465.90493, L=10092.45288, M=7964.667238, N=10880.78752, O=3373.991581
[108] A="Upstream / downstream expenditure"
[109] A="Expenditure causally upstream of our donation" [note]
    B:O  =B102+B103   <- as written in B109  fmt "$"#,##0
        values: B=13679.17521, C=56812.72783, D=1723.551746, E=1575.644491, F=2558.721651, G=3386.945256, H=2359.976084, I=2291.787926, J=4161.427168, K=2911.910076, L=2563.104738, M=2022.72694, N=2763.312186, O=1188.988697
[110] A="Expenditure causally downstream of our donation" [note]
    B:O  =B104+B105   <- as written in B110  fmt "$"#,##0
        values: B=8905.440024, C=52359.7389, D=2279.589637, E=2425.984539, F=3939.606427, G=5214.803764, H=3633.602328, I=3528.614548, J=5565.041216, K=8553.994851, L=7529.348146, M=5941.940299, N=8117.475332, O=2185.002885
[112] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[113] A="Domestic government financial costs"
    B:O  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in B113  fmt 0.000
        values: B=0.00360953606, C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606, G=0.00360953606, H=0.00360953606, I=0.00360953606, J=0.00360953606, K=0.00360953606, L=0.00360953606, M=0.00360953606, N=0.00360953606, O=0.00360953606
[114] A="Domestic government in-kind costs"
    B:O  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in B114  fmt 0.000
        values: B=0.00360953606, C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606, G=0.00360953606, H=0.00360953606, I=0.00360953606, J=0.00360953606, K=0.00360953606, L=0.00360953606, M=0.00360953606, N=0.00360953606, O=0.00360953606
[115] A="Donated drug costs"
    B:O  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$34   <- as written in B115  fmt 0.000
        values: B=0.005443126011, C=0.005443126011, D=0.005443126011, E=0.005443126011, F=0.005443126011, G=0.005443126011, H=0.005443126011, I=0.005443126011, J=0.005443126011, K=0.005443126011, L=0.005443126011, M=0.005443126011, N=0.005443126011, O=0.005443126011
[117] A="Probability of scenarios in absence of philanthropic spending"
[118] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:O  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2  fmt 0%
[119] A="Scenario 3: Government financial costs would stay the same" [note]
    B:O  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt 0%
[120] A="Scenario 4: Distributions would go unfunded" [note]
    B:O  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8, M=0.8, N=0.8, O=0.8  fmt 0%
[122] A="What fraction of the program would still happen?"
[123] A="Scenario 1: Government costs would replace philanthropic costs"
    B:O  =1   <- as written in B123  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1
[124] A="Scenario 3: Government financial costs would stay the same"
    B:O  =B103/B109   <- as written in B124  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0
[125] A="Scenario 4: Distributions would go unfunded"
    B:O  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt 0%
[127] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[128] A="Scenario 1: Government costs would replace philanthropic costs"
[129] A="Government financial"
    B:O  =B102   <- as written in B129  fmt "$"#,##0
        values: B=13679.17521, C=56812.72783, D=1723.551746, E=1575.644491, F=2558.721651, G=3386.945256, H=2359.976084, I=2291.787926, J=4161.427168, K=2911.910076, L=2563.104738, M=2022.72694, N=2763.312186, O=1188.988697
[130] A="Government in-kind"
    B:O  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt "$"#,##0
[131] A="Donated drugs"
    B:O  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt "$"#,##0
[133] A="Scenario 3: Government financial costs would stay the same"
[134] A="Government financial"
    B:O  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt "$"#,##0
[135] A="Government in-kind" [note]
    B:O  =(B104-B124*B104)*-1   <- as written in B135  fmt "$"#,##0
        values: B=-6775.384571, C=-32751.74002, D=-1200.942415, E=-1200.488709, F=-1949.498423, G=-2580.524706, H=-1798.073524, I=-1746.120742, J=-2917.940515, K=-3439.771478, L=-3027.735865, M=-2389.400171, N=-3264.236255, O=-1012.197474
[136] A="Donated drugs" [note]
    B:O  =(B105-B105*B124)*-1   <- as written in B136  fmt "$"#,##0
        values: B=-2130.055453, C=-19607.99888, D=-1078.647222, E=-1225.49583, F=-1990.108003, G=-2634.279058, H=-1835.528804, I=-1782.493806, J=-2647.100701, K=-5114.223373, L=-4501.612281, M=-3552.540127, N=-4853.239077, O=-1172.80541
[138] A="Scenario 4: Distributions would go unfunded"
[139] A="Government financial"
    B:O  =-B103   <- as written in B139  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0
[140] A="Government in-kind" [note]
    B:O  =-B104   <- as written in B140  fmt "$"#,##0
        values: B=-6775.384571, C=-32751.74002, D=-1200.942415, E=-1200.488709, F=-1949.498423, G=-2580.524706, H=-1798.073524, I=-1746.120742, J=-2917.940515, K=-3439.771478, L=-3027.735865, M=-2389.400171, N=-3264.236255, O=-1012.197474
[141] A="Donated drugs" [note]
    B:O  =-B105   <- as written in B141  fmt "$"#,##0
        values: B=-2130.055453, C=-19607.99888, D=-1078.647222, E=-1225.49583, F=-1990.108003, G=-2634.279058, H=-1835.528804, I=-1782.493806, J=-2647.100701, K=-5114.223373, L=-4501.612281, M=-3552.540127, N=-4853.239077, O=-1172.80541
[143] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[144] A="Scenario 1: Government costs would replace philanthropic costs"
[145] A="Government financial"
    B:O  =B129*B$36   <- as written in B145  fmt #,##0
        values: B=145.2982505, C=1956.175997, D=8.861261158, E=35.99765879, F=111.6560568, G=115.8778827, H=43.56761095, I=49.37513582, J=108.4587833, K=186.1942583, L=35.83723919, M=106.3818625, N=148.7209676, O=6.663077126
[146] A="Government in-kind"
    B:O  =B130*B$36   <- as written in B146  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0
[147] A="Donated drugs"
    B:O  =B131*B$36   <- as written in B147  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0
[149] A="Scenario 3: Government financial costs would stay the same"
[150] A="Government financial"
    B:O  =B134*B$36   <- as written in B150  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0
[151] A="Government in-kind"
    B:O  =B135*B$36   <- as written in B151  fmt #,##0
        values: B=-71.96716977, C=-1127.708, D=-6.174380548, E=-27.42673437, F=-85.07111611, G=-88.28773913, H=-33.19430577, I=-37.61907802, J=-76.04993795, K=-219.946936, L=-42.33369507, M=-125.6664138, N=-175.6806115, O=-5.672341426
[152] A="Donated drugs"
    B:O  =B136*B$36   <- as written in B152  fmt #,##0
        values: B=-22.6251456, C=-675.14267, D=-5.545626787, E=-27.99805475, F=-86.84321413, G=-90.12684193, H=-33.88576917, I=-38.4027129, J=-68.99107195, K=-327.015259, L=-62.94138264, M=-186.8397696, N=-261.2004591, O=-6.572386202
[154] A="Scenario 4: Distributions would go unfunded"
[155] A="Government financial"
    B:O  =B139*B$36   <- as written in B155  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0
[156] A="Government in-kind"
    B:O  =B140*B$36   <- as written in B156  fmt #,##0
        values: B=-71.96716977, C=-1127.708, D=-6.174380548, E=-27.42673437, F=-85.07111611, G=-88.28773913, H=-33.19430577, I=-37.61907802, J=-76.04993795, K=-219.946936, L=-42.33369507, M=-125.6664138, N=-175.6806115, O=-5.672341426
[157] A="Donated drugs"
    B:O  =B141*B$36   <- as written in B157  fmt #,##0
        values: B=-22.6251456, C=-675.14267, D=-5.545626787, E=-27.99805475, F=-86.84321413, G=-90.12684193, H=-33.88576917, I=-38.4027129, J=-68.99107195, K=-327.015259, L=-62.94138264, M=-186.8397696, N=-261.2004591, O=-6.572386202
[160] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[161] A="Scenario 1: Government costs would replace philanthropic costs"
[162] A="Government financial"
    B:O  =-B129*B113   <- as written in B162  fmt #,##0
        values: B=-49.3754762, C=-205.0675898, D=-6.22122218, E=-5.68734561, F=-9.235798068, G=-12.22530104, H=-8.518418778, I=-8.272291162, J=-15.02082143, K=-10.51064442, L=-9.251618978, M=-7.301105829, N=-9.974274981, O=-4.291697576
[163] A="Government in-kind"
    B:O  =-B130*B114   <- as written in B163  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0
[164] A="Donated drugs"
    B:O  =-B131*B115   <- as written in B164  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0
[166] A="Scenario 3: Government financial costs would stay the same"
[167] A="Government financial"
    B:O  =-B134*B113   <- as written in B167  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0
[168] A="Government in-kind"
    B:O  =-B135*B114   <- as written in B168  fmt #,##0
        values: B=24.45599493, C=118.2185866, D=4.334844953, E=4.333207285, F=7.036784859, G=9.314496982, H=6.490211223, I=6.302685785, J=10.53241151, K=12.41597919, L=10.92872179, M=8.624626082, N=11.78237847, O=3.653563284
[169] A="Donated drugs"
    B:O  =-B136*B115   <- as written in B169  fmt #,##0
        values: B=11.59416024, C=106.7288087, D=5.871212752, E=6.670528227, F=10.83240864, G=14.33871286, H=9.99101458, I=9.702338399, J=14.40850268, K=27.83736227, L=24.5028429, M=19.33692357, N=26.41679186, O=6.383727636
[171] A="Scenario 4: Distributions would go unfunded"
[172] A="Government financial"
    B:O  =-B139*B113   <- as written in B172  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0
[173] A="Government in-kind"
    B:O  =-B140*B114   <- as written in B173  fmt #,##0
        values: B=24.45599493, C=118.2185866, D=4.334844953, E=4.333207285, F=7.036784859, G=9.314496982, H=6.490211223, I=6.302685785, J=10.53241151, K=12.41597919, L=10.92872179, M=8.624626082, N=11.78237847, O=3.653563284
[174] A="Donated drugs"
    B:O  =-B141*B115   <- as written in B174  fmt #,##0
        values: B=11.59416024, C=106.7288087, D=5.871212752, E=6.670528227, F=10.83240864, G=14.33871286, H=9.99101458, I=9.702338399, J=14.40850268, K=27.83736227, L=24.5028429, M=19.33692357, N=26.41679186, O=6.383727636
[177] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[178] A="Scenario 1: Government costs would replace philanthropic costs"
    B:O  =sum(B145:B147,B162:B164)   <- as written in B178  fmt #,##0
        values: B=95.92277433, C=1751.108407, D=2.640038978, E=30.31031318, F=102.4202587, G=103.6525817, H=35.04919217, I=41.10284466, J=93.43796184, K=175.6836139, L=26.58562021, M=99.08075667, N=138.7466927, O=2.37137955
[179] A="Scenario 3: Government financial costs would stay the same"
    B:O  =sum(B150:B152,B167:B169)   <- as written in B179  fmt #,##0
        values: B=-58.5421602, C=-1577.903275, D=-1.513949629, E=-44.42105361, F=-154.0451367, G=-154.7613712, H=-50.59884913, I=-60.01676674, J=-120.1000957, K=-506.7088535, L=-69.84351302, M=-284.5446337, N=-398.6819002, O=-2.207436708
[180] A="Scenario 4: Distributions would go unfunded"
    B:O  =sum(B155:B157,B172:B174)   <- as written in B180  fmt #,##0
        values: B=-58.5421602, C=-1577.903275, D=-1.513949629, E=-44.42105361, F=-154.0451367, G=-154.7613712, H=-50.59884913, I=-60.01676674, J=-120.1000957, K=-506.7088535, L=-69.84351302, M=-284.5446337, N=-398.6819002, O=-2.207436708
[182] A="Net units of value created by philanthropic spending"
[183] A="Scenario 1: Government costs would replace philanthropic costs"
    B:O  =B$8*B$87-B178   <- as written in B183  fmt #,##0
        values: B=41.54971243, C=99.7079506, D=5.743954654, E=3.748511707, F=3.22200285, G=5.984118274, H=6.171867252, I=5.612946347, J=9.179231359, K=0.4822216728, L=7.321425275, M=1.571378715, N=1.964163665, O=3.932824242
[184] A="Scenario 3: Government financial costs would stay the same"
    B:O  =B$8*B$87-B179   <- as written in B184  fmt #,##0
        values: B=196.014647, C=3428.719633, D=9.897943261, E=78.4798785, F=259.6873983, G=264.3980712, H=91.81990856, I=106.7325577, J=222.7172889, K=682.874689, L=103.7505585, M=385.1967691, N=539.3927566, O=8.5116405
[185] A="Scenario 4: Distributions would go unfunded"
    B:O  =B$8*B$87-B180   <- as written in B185  fmt #,##0
        values: B=196.014647, C=3428.719633, D=9.897943261, E=78.4798785, F=259.6873983, G=264.3980712, H=91.81990856, I=106.7325577, J=222.7172889, K=682.874689, L=103.7505585, M=385.1967691, N=539.3927566, O=8.5116405
[186] A="Overall"
    B:O  =SUMPRODUCT(B183:B185,B118:B120)   <- as written in B186  fmt #,##0
        values: B=165.1216601, C=2762.917296, D=9.067145539, E=63.53360514, F=208.3943192, G=212.7152806, H=74.6903003, I=86.50863547, J=180.0096774, K=546.3961956, L=84.46473186, M=308.471691, N=431.907038, O=7.595877248
[188] A="Results after leverage / funging"
[190] A="Total units of value generated, after accounting for leverage/funging"
    B:O  =B186   <- as written in B190  fmt #,##0
        values: B=165.1216601, C=2762.917296, D=9.067145539, E=63.53360514, F=208.3943192, G=212.7152806, H=74.6903003, I=86.50863547, J=180.0096774, K=546.3961956, L=84.46473186, M=308.471691, N=431.907038, O=7.595877248
[191] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:O  =B190/B102   <- as written in B191  fmt 0.000
        values: B=0.01207102457, C=0.04863201261, D=0.005260732995, E=0.040322297, F=0.08144470077, G=0.06280446376, H=0.03164875305, I=0.03774722542, J=0.04325671702, K=0.1876418506, L=0.03295406958, M=0.1525028836, N=0.1563004861, O=0.006388519311
[193] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging"
    B:O  =B191/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B193  fmt #,##0.0
        values: B=3.509179925, C=14.13786223, D=1.529353081, E=11.72213629, F=23.67687244, G=18.25795003, H=9.200641439, I=10.97353459, J=12.57520454, K=54.54955473, L=9.580111344, M=44.3342696, N=45.43827453, O=1.857212997
[194] A="% change in cost-effectiveness from leverage and funging"
    B:O  =(B193-B89)/B89   <- as written in B194  fmt 0%
        values: B=0.2011251411, C=0.4928100697, D=0.0814828753, E=0.8654080211, F=0.9726415936, G=0.9401831749, H=0.8119451887, I=0.8518071428, J=0.7541863287, K=2.101601363, L=1.491067288, M=2.064730717, N=2.069464925, O=0.2048908156
```
