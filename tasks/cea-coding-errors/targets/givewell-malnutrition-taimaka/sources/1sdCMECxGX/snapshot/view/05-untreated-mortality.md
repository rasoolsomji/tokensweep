# Untreated mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Niger, Dakoro and Mirriah departments" | D="Nigeria, Katsina state"
[2] A="Mortality rate in children 6-59 months with age structure of CMAM admissions"
[3] A="Under-5 mortality rate, 2019, IHME"
    B  =AVERAGE(B57,B64)   <- as written in B3  fmt 0.00%
        values: B=0.02561443108
    D  entered values: D=0.0336  fmt 0.00%
[4] A="External validity adjustment for current food insecurity situation" [note]
    B,D  =C138   <- as written in B4  fmt 0.0
        values: B=1.285714286, D=1.566666667
[5] A="Under-5 mortality rate, 2019, IHME, adjusted for current food insecurity situation"
    B,D  =B3*B4   <- as written in B5  fmt 0.00%
        values: B=0.03293283996, D=0.05264
[6] A="Under-5 mortality rate, SMART surveys, 2020-2022"
    B  =average(2.49*365/10000,3.54*365/10000)   <- as written in B6  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.1100475
    D  =1.52*365/10000   <- as written in D6  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.05548
[7] A="Weight to the IHME adjusted estimate" [note]
    B,D  entered values: B=3, D=3  fmt #,##0
[8] A="Weight to the SMART survey estimate" [note]
    B,D  entered values: B=1, D=1  fmt #,##0
[9] A="Under-5 mortality rate, best guess"
    B,D  =AVERAGE.WEIGHTED(B5:B6,B7:B8)   <- Google-only formula recovered from the export wrapper, as in B9; the stored result is all the export keeps  fmt 0.00%
        values: B=0.05221150497, D=0.05335
[10] A="Proportion of under-5 deaths that occur in children 6-59 months" [note]
    B  =D91   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6258992806
    D  =D91   <- as written in D10  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.6258992806
[11] A="Annualized mortality rate of children 6-59 months, 2019"
    B,D  =(60/54)*B10*B9   <- as written in B11  fmt 0.00%
        values: B=0.03631015933, D=0.03710191847
[12] A="Mortality age weighting factor for deaths occurring 6-11 months" [note]
    B,D  =$C83   <- as written in B12  fmt #,##0.00
        values: B=1.744548287, D=1.744548287
[13] A="Mortality age weighting factor for deaths occurring 12-23 months" [note]
    B,D  =$C84   <- as written in B13  fmt #,##0.00
        values: B=1.059190031, D=1.059190031
[14] A="Mortality age weighting factor for deaths occurring 24-35 months" [note]
    B,D  =$C85   <- as written in B14  fmt #,##0.00
        values: B=1.043613707, D=1.043613707
[15] A="Mortality age weighting factor for deaths occurring 36-47 months" [note]
    B,D  =$C86   <- as written in B15  fmt #,##0.00
        values: B=0.6230529595, D=0.6230529595
[16] A="Mortality age weighting factor for deaths occurring 48-59 months" [note]
    B,D  =$C87   <- as written in B16  fmt #,##0.00
        values: B=0.5295950156, D=0.5295950156
[17] A="Estimated annual mortality rate for children 6-11 months"
    B,D  =B$11*B12   <- as written in B17  fmt 0.0%
        values: B=0.06334482625, D=0.06472608829
[18] A="Estimated annual mortality rate for children 12-23 months"
    B,D  =B$11*B13   <- as written in B18  fmt 0.0%
        values: B=0.0384593588, D=0.03929798218
[19] A="Estimated annual mortality rate for children 24-35 months"
    B,D  =B$11*B14   <- as written in B19  fmt 0.0%
        values: B=0.03789377999, D=0.03872007067
[20] A="Estimated annual mortality rate for children 36-47 months"
    B,D  =B$11*B15   <- as written in B20  fmt 0.0%
        values: B=0.02262315223, D=0.0231164601
[21] A="Estimated annual mortality rate for children 48-59 months"
    B,D  =B$11*B16   <- as written in B21  fmt 0.0%
        values: B=0.0192296794, D=0.01964899109
[22] A="Proportion of 6-59 month admissions occurring 6-11 months" [note]
    B  =B96   <- as written in B22  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.3255
    D  =B96   <- as written in D22  (pattern 2 of 2 in this row)  fmt 0.0%
        values: D=0.3255
[23] A="Proportion of 6-59 month admissions occurring 12-23 months" [note]
    B  =B97   <- as written in B23  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.4185
    D  =B97   <- as written in D23  (pattern 2 of 2 in this row)  fmt 0.0%
        values: D=0.4185
[24] A="Proportion of 6-59 month admissions occurring 24-35 months" [note]
    B  =B98   <- as written in B24  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.2072380952
    D  =B98   <- as written in D24  (pattern 2 of 2 in this row)  fmt 0.0%
        values: D=0.2072380952
[25] A="Proportion of 6-59 month admissions occurring 36-47 months" [note]
    B  =B99   <- as written in B25  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.03657142857
    D  =B99   <- as written in D25  (pattern 2 of 2 in this row)  fmt 0.0%
        values: D=0.03657142857
[26] A="Proportion of 6-59 month admissions occurring 48-59 months" [note]
    B  =B100   <- as written in B26  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.01219047619
    D  =B100   <- as written in D26  (pattern 2 of 2 in this row)  fmt 0.0%
        values: D=0.01219047619
[27] A="Mortality rate in children 6-59 months with age distribution of CMAM admissions"
    B,D  =SUMPRODUCT(B17:B21,B22:B26)   <- as written in B27  fmt 0.00%
        values: B=0.04562879733, D=0.0466237535
[29] A="Prevalence of MAM and SAM"
[30] A="Prevalence of untreated acute malnutrition (MAM and SAM) in children 6-59 months" [note]
    B  =F145*(1-(AVERAGE.WEIGHTED(0.208,F143,0.14,F144)))   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.090116
    D  =D157*(1-(AVERAGE.WEIGHTED(0.6,D155,0.164,D156)))   <- Google-only formula recovered from the export wrapper, as in D30; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0%
        values: D=0.160048
[31] A="External validity adjustment for current food insecurity situation" [note]
    B,D  entered values: B=1, D=1  fmt 0.0
[32] A="Adjusted prevalence of untreated acute malnutrition (MAM and SAM) in children 6-59 months"
    B,D  =B30*B31   <- as written in B32  fmt 0.0%
        values: B=0.090116, D=0.160048
[33] A="Adjusted prevalence of non-malnourished and treated malnourished children 6-59 months"
    B,D  =1-B32   <- as written in B33  fmt 0.0%
        values: B=0.909884, D=0.839952
[34] A="Prevalence of untreated SAM in children 6-59 months" [note]
    B  =F143*(1-0.208)   <- as written in B34  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.022176
    D  =D155*(1-0.6)   <- as written in D34  (pattern 2 of 2 in this row)  fmt 0.0%
        values: D=0.0196
[35] A="Adjusted prevalence of untreated MAM in children 6-59 months"
    B,D  =B32-B36   <- as written in B35  fmt 0.0%
        values: B=0.06794, D=0.140448
[36] A="Adjusted prevalence of untreated SAM in children 6-59 months"
    B,D  =B34*B31   <- as written in B36  fmt 0.0%
        values: B=0.022176, D=0.0196
[38] A="Mortality rate of untreated children by nutritional status"
[39] A="Mortality ratio for children 6-59 months with untreated MAM compared to non-malnourished and treated malnourished children" [note]
    B,D  entered values: B=2.54, D=2.44  fmt 0.00
[40] A="Mortality ratio for children 6-59 months with untreated SAM compared to non-malnourished and treated malnourished children" [note]
    B,D  entered values: B=6.9, D=6.39  fmt 0.00
[41] A="Mortality ratio for children 6-59 months with untreated acute malnutrition (MAM and SAM) compared to non-malnourished and treated malnourished children"
    B,D  =AVERAGE.WEIGHTED(B39:B40,B35:B36)   <- Google-only formula recovered from the export wrapper, as in B41; the stored result is all the export keeps  fmt 0.00
        values: B=3.612921124, D=2.923729881
[42] A="Annual all-cause mortality rate of non-malnourished and treated malnourished children 6-59 months"
    B,D  =B27/(B32*B41+B33)   <- as written in B42  fmt 0.0%
        values: B=0.03693245895, D=0.03564809339
[43] A="Annual all-cause mortality rate of children 6-59 months with untreated MAM"
    B,D  =B42*B39   <- as written in B43  fmt 0.0%
        values: B=0.09380844574, D=0.08698134788
[44] A="Annual all-cause mortality rate of children 6-59 months with untreated SAM"
    B,D  =B42*B40   <- as written in B44  fmt 0.0%
        values: B=0.2548339668, D=0.2277913168
[45] A="Percent of total mortality occurring in non-malnourished children 6-59 months" [note]
    B,D  =(B42*B33)/((B42*B33)+(B43*B35)+(B44*B36))   <- as written in B45  fmt 0%
        values: B=0.7364702873, D=0.642219579
[46] A="Percent of total mortality occurring in MAM children 6-59 months" [note]
    B,D  =(B43*B35)/((B42*B33)+(B43*B35)+(B44*B36))   <- as written in B46  fmt 0%
        values: B=0.1396781457, D=0.2620200098
[47] A="Percent of total mortality occurring in SAM children 6-59 months" [note]
    B,D  =(B44*B36)/((B42*B33)+(B43*B35)+(B44*B36))   <- as written in B47  fmt 0%
        values: B=0.1238515669, D=0.09576041125
[50] A="Under-5 mortality rate supplementary calculations"
[52] A="Niger, Dakoro" [note]
[53] A="Country-wide annual under-5 mortality rate (deaths per 100 population), Niger 2019" [note]
    B  entered values: B=0.0248  fmt 0.00%
[54] A="Under-5 deaths per 1,000 live births, Dakoro 2017" [note]
    B  entered values: B=103
[55] A="Under-5 deaths per 1,000 live births, Niger 2017" [note]
    B  entered values: B=108.1  fmt 0
[56] A="Subnational correction factor"
    B  =B54/B55   <- as written in B56  fmt 0.00
        values: B=0.9528214616
[57] A="Department-wide annual under-5 mortality rate, Dakoro 2019"
    B  =B53*B56   <- as written in B57  fmt 0.00%
        values: B=0.02362997225
[59] A="Niger, Mirriah" [note]
[60] A="Country-wide annual under-5 mortality rate (deaths per 100 population), Niger 2019" [note]
    B  entered values: B=0.0248  fmt 0.00%
[61] A="Under-5 deaths per 1,000 live births, Mirriah 2017" [note]
    B  entered values: B=120.3  fmt 0
[62] A="Under-5 deaths per 1,000 live births, Niger 2017" [note]
    B  entered values: B=108.1  fmt 0
[63] A="Subnational correction factor"
    B  =B61/B62   <- as written in B63  fmt 0.00
        values: B=1.112858464
[64] A="Department-wide annual under-5 mortality rate, Mirriah 2019"
    B  =B60*B63   <- as written in B64  fmt 0.00%
        values: B=0.02759888992
[67] A="Age structure supplementary calculations" [note]
[69] A="Chad" | D="Ethiopia" | G="Mali" | J="Nigeria"
[71] A="Age (months)" | B="Mortality rate" | D="Age (months)" | E="Mortality rate" | G="Age (months)" | H="Mortality rate" | J="Age (months)" | K="Mortality rate"
[72] A="0-5" | D="0-5" | G="0-5" | J="0-5"
    B,E,H,K  entered values: B=0.05, E=0.04, H=0.044, K=0.052  fmt 0.0%
    C,F,I  EMPTY (no value, no formula)
[73]
    A,D,G,J  entered values: A=44723, D=44723, G=44723, J=44723  fmt m-d
    B,E,H,K  entered values: B=0.022, E=0.007, H=0.011, K=0.016  fmt 0.0%
    C,F,I  EMPTY (no value, no formula)
[74] A="6-11 (annualized)" | D="6-11 (annualized)" | G="6-11 (annualized)" | J="6-11 (annualized)"
    B,E,H,K  =B73*2   <- as written in B74  fmt 0.0%
        values: B=0.044, E=0.014, H=0.022, K=0.032
    C,F,I  EMPTY (no value, no formula)
[75]
    A,D,G,J  entered values: A=44918, D=44918, G=44918, J=44918  fmt m-d
    B,E,H,K  entered values: B=0.024, E=0.002, H=0.015, K=0.027  fmt 0.0%
    C,F,I  EMPTY (no value, no formula)
[76] A="24-35" | D="24-35" | G="24-35" | J="24-35"
    B,E,H,K  entered values: B=0.02, E=0.005, H=0.017, K=0.025  fmt 0.0%
    C,F,I  EMPTY (no value, no formula)
[77] A="36-47" | D="36-47" | G="36-47" | J="36-47"
    B,E,H,K  entered values: B=0.015, E=0.004, H=0.009, K=0.012  fmt 0.0%
    C,F,I  EMPTY (no value, no formula)
[78] A="48-59" | D="48-59" | G="48-59" | J="48-59"
    B,E,H,K  entered values: B=0.014, E=0.006, H=0.007, K=0.007  fmt 0.0%
    C,F,I  EMPTY (no value, no formula)
[80] A="Mean of four locations"
[82] A="Age (months)" | B="Annual mortality rate" | C="Mortality age weighting factor"
[83]
    A  entered values: A=44723  fmt m-d
    B  =(B74+E74+H74+K74)/4   <- as written in B83  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.028
    C  =B83/AVERAGE(B$83:B$87)   <- as written in C83  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.744548287
[84]
    A  entered values: A=44918  fmt m-d
    B  =(B75+E75+H75+K75)/4   <- as written in B84  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.017
    C  =B84/AVERAGE(B$83:B$87)   <- as written in C84  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.059190031
[85] A="24-35"
    B  =(B76+E76+H76+K76)/4   <- as written in B85  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.01675
    C  =B85/AVERAGE(B$83:B$87)   <- as written in C85  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.043613707
[86] A="36-47"
    B  =(B77+E77+H77+K77)/4   <- as written in B86  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.01
    C  =B86/AVERAGE(B$83:B$87)   <- as written in C86  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.6230529595
[87] A="48-59"
    B  =(B78+E78+H78+K78)/4   <- as written in B87  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.0085
    C  =B87/AVERAGE(B$83:B$87)   <- as written in C87  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.5295950156
[89] A="Proportion of under-5 deaths that occur in children 6-59 months"
[90] A="Chad" | B="Ethiopia" | C="Mali" | D="Nigeria"
[91]
    A  =(B73+B75+B76+B77+B78)/(B73+B75+B76+B77+B78+B72)   <- as written in A91  (pattern 1 of 4 in this row)  fmt 0%
        values: A=0.6551724138
    B  =(E73+E75+E76+E77+E78)/(E73+E75+E76+E77+E78+E72)   <- as written in B91  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.375
    C  =(H73+H75+H76+H77+H78)/(H73+H75+H76+H77+H78+H72)   <- as written in C91  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.572815534
    D  =(K73+K75+K76+K77+K78)/(K73+K75+K76+K77+K78+K72)   <- as written in D91  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.6258992806
[94] A="Age distribution of admissions in Nigeria supplementary calculations" [note]
[96] A="Estimated Nigeria admissions 6-11 months" [note]
    B  entered values: B=0.3255  fmt 0%
[97] A="Estimated Nigeria admissions 12-23 months" [note]
    B  entered values: B=0.4185  fmt 0.0%
[98] A="Estimated Nigeria admissions 24-35 months" [note]
    B  entered values: B=0.2072380952  fmt 0%
[99] A="Estimated Nigeria admissions 36-47 months" [note]
    B  entered values: B=0.03657142857  fmt 0%
[100] A="Estimated Nigeria admissions 48-59 months" [note]
    B  entered values: B=0.01219047619  fmt 0%
[101] A="Sum check"
    B  =SUM(B96:B100)=1   <- as written in B101
        values: B=TRUE
[104] A="External validity adjustment for current food insecurity situation"
[106] A="IPC food insecurity data from the Famine Early Warning Systems Network (FEWS NET) archive" [note]
[108] C="Niger, Dakoro" | D="Niger, Mirriah" | E="Nigeria, Katsina"
[109]
    A  entered values: A=42005  fmt mmm yyyy
    C:E  entered values: C=1, D=1, E=1
    B  EMPTY (no value, no formula)
[110] A="July-Sept 2015"
    C:E  entered values: C=1, D=1, E=1
[111]
    A  entered values: A=42370  fmt mmm yyyy
    C:E  entered values: C=1, D=1, E=1
    B  EMPTY (no value, no formula)
[112] A="July-Sept 2016"
    C:E  entered values: C=1, D=1, E=1
[113]
    A  entered values: A=42736  fmt mmm yyyy
    C:E  entered values: C=1, D=1, E=1
    B  EMPTY (no value, no formula)
[114] A="July-Sept 2017"
    C:E  entered values: C=2, D=1, E=2
[115]
    A  entered values: A=43101  fmt mmm yyyy
    C:E  entered values: C=1, D=1, E=1
    B  EMPTY (no value, no formula)
[116] A="July-Sept 2018"
    C:E  entered values: C=2, D=1, E=2
[117]
    A  entered values: A=43466  fmt mmm yyyy
    C:E  entered values: C=1, D=1, E=2
    B  EMPTY (no value, no formula)
[118] A="July-Sept 2019"
    C:E  entered values: C=2, D=1, E=2
[119]
    A  entered values: A=43831  fmt mmm yyyy
    C:E  entered values: C=1, D=1, E=2
    B  EMPTY (no value, no formula)
[120] A="July-Sept 2020"
    C:E  entered values: C=1.5, D=1.5, E=2
[121]
    A  entered values: A=44197  fmt mmm yyyy
    C:E  entered values: C=1, D=1, E=2
    B  EMPTY (no value, no formula)
[122] A="July-Sept 2021"
    C:E  entered values: C=2, D=2, E=2
[123]
    A  entered values: A=44562  fmt mmm yyyy
    C:E  entered values: C=1, D=1, E=2.2
    B  EMPTY (no value, no formula)
[124] A="June-Sept 2022"
    C:E  entered values: C=2, D=2, E=2.5
[126] A="IPC food insecurity score yearly average"
[128] C="Niger, Dakoro and Mirriah" [note] | E="Nigeria, Katsina" [note]
[129]
    A  entered values: A=2015
    C  =AVERAGE(C110:D110)   <- as written in C129  (pattern 1 of 2 in this row)
        values: C=1
    E  =E110   <- as written in E129  (pattern 2 of 2 in this row)
        values: E=1
    B,D  EMPTY (no value, no formula)
[130]
    A  entered values: A=2016
    C  =average(C111:D112)   <- as written in C130  (pattern 1 of 2 in this row)
        values: C=1
    E  =AVERAGE(E111:E112)   <- as written in E130  (pattern 2 of 2 in this row)
        values: E=1
    B,D  EMPTY (no value, no formula)
[131]
    A  entered values: A=2017
    C  =AVERAGE(C113:D114)   <- as written in C131  (pattern 1 of 2 in this row)
        values: C=1.25
    E  =AVERAGE(E113:E114)   <- as written in E131  (pattern 2 of 2 in this row)
        values: E=1.5
    B,D  EMPTY (no value, no formula)
[132]
    A  entered values: A=2018
    C  =average(C115:D116)   <- as written in C132  (pattern 1 of 2 in this row)
        values: C=1.25
    E  =AVERAGE(E115:E116)   <- as written in E132  (pattern 2 of 2 in this row)
        values: E=1.5
    B,D  EMPTY (no value, no formula)
[133]
    A  entered values: A=2019
    C  =AVERAGE(C117:D118)   <- as written in C133  (pattern 1 of 2 in this row)
        values: C=1.25
    E  =AVERAGE(E117:E118)   <- as written in E133  (pattern 2 of 2 in this row)
        values: E=2
    B,D  EMPTY (no value, no formula)
[134]
    A  entered values: A=2020
    C  =average(C119:D120)   <- as written in C134  (pattern 1 of 2 in this row)
        values: C=1.25
    E  =AVERAGE(E119:E120)   <- as written in E134  (pattern 2 of 2 in this row)
        values: E=2
    B,D  EMPTY (no value, no formula)
[135]
    A  entered values: A=2021
    C  =AVERAGE(C121:D122)   <- as written in C135  (pattern 1 of 2 in this row)
        values: C=1.5
    E  =AVERAGE(E121:E122)   <- as written in E135  (pattern 2 of 2 in this row)
        values: E=2
    B,D  EMPTY (no value, no formula)
[136]
    A  entered values: A=2022
    C  =AVERAGE(C123:D124)   <- as written in C136  (pattern 1 of 2 in this row)
        values: C=1.5
    E  =AVERAGE(E123:E124)   <- as written in E136  (pattern 2 of 2 in this row)
        values: E=2.35
    B,D  EMPTY (no value, no formula)
[137] A="2015-2020 average"
    C,E  =average(C129:C134)   <- as written in C137  fmt 0.0
        values: C=1.166666667, E=1.5
[138] A="Ratio of 2022 to 2015-2020 average"
    C,E  =C136/C137   <- as written in C138  fmt 0.0
        values: C=1.285714286, E=1.566666667
[141] A="Niger, GAM prevalence" [note]
[142] B="Dakoro and Mirriah (National Survey)" | C="Dakoro and Mirriah (ALIMA)" | F="Dakoro and Mirriah average"
[143] A="SAM prevalence in children 6-59 months, MUAC"
    B  =AVERAGE(B149:C149)   <- as written in B143  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.024
    C  =C149   <- as written in C143  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.032
    F  =average(B143:C143)   <- as written in F143  (pattern 3 of 3 in this row)  fmt 0.0%
        values: F=0.028
    D:E  EMPTY (no value, no formula)
[144] A="MAM prevalence in children 6-59 months, MUAC"
    B  =AVERAGE(B150:C150)   <- as written in B144  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.072
    C  =C150   <- as written in C144  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.086
    F  =average(B144:C144)   <- as written in F144  (pattern 3 of 3 in this row)  fmt 0.0%
        values: F=0.079
    D:E  EMPTY (no value, no formula)
[145] A="GAM prevalence in children 6-59 months, MUAC"
    B:C  =sum(B143:B144)   <- as written in B145  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.096, C=0.118
    F  =sum(F143,F144)   <- as written in F145  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.107
    D:E  EMPTY (no value, no formula)
[147] A="Source: Government of Niger, National Institute of Statistics, National Retrospective Nutrition and Mortality SMART Survey, 2021" [note]
[148] B="Maradi" [note] | C="Zinder" [note]
[149] A="SAM prevalence in children 6-59 months, MUAC"
    B  =1.6%   <- as written in B149  fmt 0.0%
        values: B=0.016
    C  entered values: C=0.032  fmt 0.0%
[150] A="MAM prevalence in children 6-59 months, MUAC"
    B  entered values: B=0.058  fmt 0.0%
    C  =8.6%   <- as written in C150  fmt 0.0%
        values: C=0.086
[151] A="GAM prevalence in children 6-59 months, MUAC"
    B  =sum(B149:B150)   <- as written in B151  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.074
    C  =sum(C149,C150)   <- as written in C151  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.118
[153] A="Nigeria, Katsina, GAM prevalence"
[154] A="ALIMA, Nigeria historical and projected malnutrition caseload figures, 2022" [note] | D="ALIMA estimate"
[155] A="SAM prevalence in children 6-59 months, MUAC"
    D  entered values: D=0.049  fmt 0%
[156] A="MAM prevalence in children 6-59 months, MUAC"
    D  entered values: D=0.168  fmt 0.00%
[157] A="GAM prevalence in children 6-59 months, MUAC"
    D  =D155+D156   <- as written in D157  fmt 0.00%
        values: D=0.217
```
