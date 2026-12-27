# AMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Long-lasting insecticide-treated net (LLIN) distributions - Against Malaria Foundation (AMF)" | B="DRC" | C="Guinea" | D="Togo" | E="Uganda" | F="Nigeria (PMI states)" | G="Nigeria (Global Fund states)" | H="Chad" | I="South Sudan"
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations (arbitrary)" [note]
    B:H  =1/counta($B$1:$P$1)   <- as written in B7  fmt 0%
        values: B=0.125, C=0.125, D=0.125, E=0.125, F=0.125, G=0.125, H=0.125
[8] A="Percentage of total costs covered by AMF" [note]
    B:G  entered values: B=0.4633664367, C=0.52318548, D=0.4937973342, E=0.5732945901, F=0.5059746558, G=0.5059746558  fmt 0%
    H  =C8   <- as written in H8  fmt 0%
        values: H=0.52318548
[9] A="Percentage of total costs covered by other philanthropic actors" [note]
    B:G  entered values: B=0.03087727543, C=0, D=0, E=0, F=0, G=0  fmt 0%
    H  =C9   <- as written in H9  fmt 0%
        values: H=0
[10] A="Percentage of total costs covered by the Global Fund" [note]
    B:G  entered values: B=0.4456323486, C=0.4202540294, D=0.4487409685, E=0.3782670391, F=0.4380130978, G=0.4380130978  fmt 0%
    H  =C10   <- as written in H10  fmt 0%
        values: H=0.4202540294
[11] A="Percentage of total costs covered by domestic governments" [note]
    B:G  entered values: B=0.0601239393, C=0.05656049059, D=0.05746169723, E=0.04843837083, F=0.0560122464, G=0.0560122464  fmt 0%
    H  =C11   <- as written in H11  fmt 0%
        values: H=0.05656049059
[13] A="Number of people covered"
[15] A="Donation to AMF (arbitrary size)" [note]
    B:H  =if(100000*B7<>0,100000*B7,0.01)   <- as written in B15  fmt "$"#,##0
        values: B=12500, C=12500, D=12500, E=12500, F=12500, G=12500, H=12500
[16] A="Total spending by all contributors" [note]
    B:H  =B15/B8   <- as written in B16  fmt "$"#,##0
        values: B=26976.4899, C=23892.10037, D=25314.02892, E=21803.79898, F=24704.79471, G=24704.79471, H=23892.10037
[17] A="Cost per long-lasting insecticide-treated net (LLIN)" [note]
    B:G  entered values: B=5.540286842, C=4.497279902, D=4.858036491, E=4.652797675, F=5.352211143, G=5.352211143  fmt "$"#,##0.00
    H  =C17   <- as written in H17  fmt "$"#,##0.00
        values: H=4.497279902
[18] A="Number of people covered with each net" [note]
    B:H  entered values: B=1.8, C=1.8, D=1.8, E=1.8, F=1.8, G=1.8, H=1.8  fmt #,##0.0
[19] A="Cost per person covered"
    B:H  =B17/B18   <- as written in B19  fmt "$"#,##0.00
        values: B=3.077937134, C=2.498488834, D=2.698909161, E=2.584887597, F=2.973450635, G=2.973450635, H=2.498488834
[20] A="Total number of people covered"
    B:H  =B16/B19   <- as written in B20  fmt #,##0
        values: B=8764.470724, C=9562.620429, D=9379.355661, E=8435.105266, F=8308.459679, G=8308.459679, H=9562.620429
[21] A="Of all people covered, percentage who reside in each country"
    B:H  =B20/sum($B$20:$F$20)   <- as written in B21  fmt 0%
        values: B=0.1971758921, C=0.2151320112, D=0.2110090704, E=0.1897660975, F=0.1869169287, G=0.1869169287, H=0.2151320112
[23] A="Age distribution of net coverage"
[25] A="Percent of population under 5 years old (used for mortality effects and development effects)" [note]
    B  =13629465.1519444/87670443.7766788   <- as written in B25  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.1554624862
    C  =2143394.87689442/12643148.9336671   <- as written in C25  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.1695301454
    D  =1114855.20710404/7921526.58517355   <- as written in D25  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.1407374191
    E  =7089749.81596238/41117856.2413241   <- as written in E25  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.172425084
    F:G  =33521637.830718/214823785.7115   <- as written in F25  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.1560424872, G=0.1560424872
    H  =3332666.56158174/16398859.7420741   <- as written in H25  (pattern 6 of 6 in this row)  fmt 0%
        values: H=0.2032255056
[26] A="Percent of population ages 5-9" [note]
    B  =12763832.6557654/87670443.7766788   <- as written in B26  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.1455887766
    C  =1933404.91137462/12643148.9336671   <- as written in C26  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.1529211529
    D  =1074824.79732476/7921526.58517355   <- as written in D26  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.1356840485
    E  =6314355.69254718/41117856.2413241   <- as written in E26  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.1535672399
    F:G  =31315804.4739165/214823785.7115   <- as written in F26  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.1457743814, G=0.1457743814
    H  =2751338.52652141/16398859.7420741   <- as written in H26  (pattern 6 of 6 in this row)  fmt 0%
        values: H=0.1677762094
[27] A="Percent of population ages 10-14" [note]
    B  =11301847.5012717/87670443.7766788   <- as written in B27  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.1289128584
    C  =1636389.58910505/12643148.9336671   <- as written in C27  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.1294289577
    D  =957955.990123928/7921526.58517355   <- as written in D27  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.1209307297
    E  =5673366.42359162/41117856.2413241   <- as written in E27  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.1379781667
    F:G  =28910632.0515107/214823785.7115   <- as written in F27  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.1345783567, G=0.1345783567
    H  =2226082.47505384/16398859.7420741   <- as written in H27  (pattern 6 of 6 in this row)  fmt 0%
        values: H=0.1357461744
[28] A="Percent of population ages 5-14 (used for development effects only)" [note]
    B  =24065680.1570372/87670443.7766788   <- as written in B28  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.274501635
    C  =3569794.50047968/12643148.9336671   <- as written in C28  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.2823501107
    D  =2032780.78744869/7921526.58517355   <- as written in D28  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.2566147782
    E  =11987722.1161388/41117856.2413241   <- as written in E28  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.2915454066
    F:G  =60226436.5254272/214823785.7115   <- as written in F28  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.2803527381, G=0.2803527381
    H  =4977421.00157526/16398859.7420741   <- as written in H28  (pattern 6 of 6 in this row)  fmt 0%
        values: H=0.3035223839
[30] A="Children under 5 covered"
    B:H  =B20*B25   <- as written in B30  fmt #,##0
        values: B=1362.546409, C=1621.152432, D=1320.026309, E=1454.423734, F=1296.472713, G=1296.472713, H=1943.368371
[31] A="Children 5-14 covered"
    B:H  =B20*B28   <- as written in B31  fmt #,##0
        values: B=2405.861544, C=2700.006936, D=2406.881272, E=2459.216194, F=2329.29942, G=2329.29942, H=2902.469349
[32] A="Equivalent coverage-years for an LLIN over a 36-month distribution" [note]
    B  =2.11*(1-0.173704447529312)   <- as written in B32  fmt 0.00
        values: B=1.743483616
    C:H  entered values: C=2.11, D=2.11, E=2.11, F=2.11, G=2.11, H=2.11
[34] A="Person-years of coverage for under 5s"
    B:H  =B30*B32   <- as written in B34  fmt #,##0
        values: B=2375.577339, C=3420.631631, D=2785.255511, E=3068.834078, F=2735.557425, G=2735.557425, H=4100.507263
[35] A="Person-years of coverage for ages 5-14"
    B:H  =B31*B32   <- as written in B35  fmt #,##0
        values: B=4194.580183, C=5697.014636, D=5078.519484, E=5188.94617, F=4914.821777, G=4914.821777, H=6124.210326
[36] A="Person-years of coverage for under 15s"
    B:H  =B35+B34   <- as written in B36  fmt #,##0
        values: B=6570.157522, C=9117.646266, D=7863.774996, E=8257.780248, F=7650.379201, G=7650.379201, H=10224.71759
[38] A="Mortality reduction in children under 5"
[40] A="Relative risk of death averted per protected 1-59 month-old child (summary effect from Pryce et al. 2018 meta-analysis)" [note]
    B:H  entered values: B=0.17, C=0.17, D=0.17, E=0.17, F=0.17, G=0.17, H=0.17  fmt #,##0.00
[42] A="Adjustment for counterfactual mortality if AMF distributions ceased"
[43] A="Baseline 1-59 month-old all-cause mortality before mass distribution of nets (per 1,000 child-years, GBD 2004)" [note]
    B:H  entered values: B=24.27862218, C=26.20755637, D=17.74836288, E=19.95944755, F=30.34367596, G=30.34367596, H=30.76038575  fmt 0.0
[44] A="1-59 month-old all-cause mortality (per 1,000 child-years, GBD 2019)" [note]
    B:H  entered values: B=7.741741232, C=14.60053821, D=8.279774515, E=7.305017922, F=15.04721908, G=15.04721908, H=18.39646899  fmt 0.0
[45] A="Mortality today relative to pre-nets baseline"
    B:H  =B44/B43   <- as written in B45  fmt 0%
        values: B=0.3188706993, C=0.5571117736, D=0.4665091971, E=0.3659929918, F=0.4958930849, G=0.4958930849, H=0.5980571615
[46] A="Portion of mortality difference attributed to nets" [note]
    B:H  entered values: B=0.25, C=0.25, D=0.25, E=0.25, F=0.25, G=0.25, H=0.25  fmt 0%
[47] A="Target population of 3-59 month-olds for seasonal malaria chemoprevention programs (SMC)" | H:I="N/A"
    D,F:G  entered values: D=490000, F=8960943, G=6450000  fmt #,##0
    E  EMPTY (no value, no formula)
[48] A="Total population under 5 (2019)" [note] | F:I="N/A"
    D  entered values: D=1114855.207  fmt #,##0
[49] A="Total neonatal population (first month of life) (2019)" [note] | F:I="N/A"
    D  entered values: D=17774.847  fmt #,##0
[50] A="Total population aged 1-59 months" | H:I="N/A"
    D  =D48-D49   <- as written in D50  fmt #,##0
        values: D=1097080.36
    F:G  entered values: F=10880065.49, G=14770931.55  fmt #,##0
    E  EMPTY (no value, no formula)
[51] A="Proportion of total population aged 1-59 months that are targeted for SMC programs" | H="N/A"
    D,F:G  =D47/D50   <- as written in D51  fmt 0%
        values: D=0.4466400255, F=0.8236111269, G=0.4366684645
    I  entered values: I=0.3  fmt 0%
    E  EMPTY (no value, no formula)
[52] A="In AMF's absence, what is our best guess of the probability that available bed nets would be targeted across the country evenly?" | F:I="N/A"
    D  entered values: D=0.7  fmt 0%
[53] A="In AMF's absence, what is our best guess of the probability that available bed nets would be targeted at non-SMC areas?" | F:I="N/A"
    D  entered values: D=0.3  fmt 0%
[54] A="What % of the nets that AMF counterfactually causes to be distributed are in areas with SMC distribution?"
    D  =product(D51:D52)+D53*100%   <- as written in D54  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.6126480178
    F:G,I  =F51   <- as written in F54  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.8236111269, G=0.4366684645, I=0.3
    H  entered values: H=1  fmt 0%
    E  EMPTY (no value, no formula)
[55] A="Malaria-attributable deaths averted per 1,000 children per year targeted with seasonal malaria chemoprevention"
    D  ='Malaria Consortium'!D70*D54   <- as written in D55  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: D=0.5508420623
    F:G  ='Malaria Consortium'!$C$70*F54   <- as written in F55  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: F=1.057221444, G=0.5605257743
    H:I  ='Malaria Consortium'!E70*H54   <- as written in H55  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: H=0.7486351424, I=0.3966158213
    E  EMPTY (no value, no formula)
[57] A="Counterfactual mortality with no bednet distribution (per 1,000 child-years)" [note]
    B:C,E  =B44+B43*(1-B45)*B46   <- as written in B57  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=11.87596147, C=17.50229275, E=10.46862533
    D  =D44+D43*(1-D45)*D46-AMF!D55   <- as written in D57  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: D=10.09607954
    F:H  =F44+F43*(1-F45)*F46-F55   <- as written in F57  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: F=17.81411185, G=18.31080752, H=20.73881304
[59] A="Pre-existing net adjustment"
[60] A="Adjustment for net coverage years lost due to residual nets from previous distributions" [note]
    B:H  entered values: B=0.97, C=0.97, D=0.97, E=0.97, F=0.98, G=0.97, H=0.9303482587  fmt 0%
[62] A="Other adjustments"
[63] A="Net use adjustment" [note]
    B:H  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9, G=0.9, H=0.9  fmt 0%
[64] A="Internal validity adjustment — Nets" [note]
    B:H  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95  fmt 0%
[65] A="External validity adjustment — Nets" [note]
    B:H  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95  fmt 0%
[66] A="Proportion of mortality attributed to malaria in areas AMF works vs. the contexts of trials in the Cochrane Pryce et al. 2018 meta-analysis" [note]
    B:H  entered values: B=1.800492625, C=1.24496224, D=0.8585181326, E=1.528406839, F=0.7796208553, G=0.8636878811, H=0.3974327426  fmt 0%
[67] A="Efficacy reduction due to insecticide resistance" [note]
    B:H  entered values: B=0.05170825737, C=0.3164877288, D=0.2791928529, E=0.2482803052, F=0.1523445531, G=0.1523445531, H=0.2703972828  fmt 0%
[69] A="Deaths averted per 1,000 person-years of coverage for under 5s"
    B:H  =B40*B57*B60*B63*B64*B65*B66*(1-B67)   <- as written in B69  fmt 0.00
        values: B=2.715891846, C=1.994838836, D=0.8368193148, E=1.610997749, F=1.593058401, G=1.795535748, H=0.7725350159
[71] A="Total number of under-5 deaths averted"
    B:H  =(B34/1000)*B69   <- as written in B71  fmt #,##0
        values: B=6.451811124, C=6.823608821, D=2.330755609, E=4.943884792, F=4.357902738, G=4.911791146, H=3.167785444
[73] A="Comparable valuation"
[74] A="Value assigned to averting the death of an individual under 5 from malaria"
    B:H  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A74,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B74  fmt #,##0
        values: B=116.2526158, C=116.2526158, D=116.2526158, E=116.2526158, F=116.2526158, G=116.2526158, H=116.2526158
[75] A="Total units of value from under-5 deaths averted (before accounting for leverage and funging)"
    B:H  =B71*B74   <- as written in B75  fmt #,##0
        values: B=750.0399198, C=793.2623745, D=270.9564363, E=574.7395392, F=506.6175926, G=571.008569, H=368.2633441
[77] A="Mortality reduction in individuals 5+ years old"
[79] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
[80] A="Number of malaria deaths per year (GBD 2019)" [note]
    B:H  entered values: B=57160.15, C=11336.5, D=5436.19, E=22586.59, F=191106.09, G=191106.09, H=5875.97  fmt #,##0
[81] A="Number of under-5 malaria deaths per year (GBD 2019)" [note]
    B:H  entered values: B=44077.95, C=8181.1, D=1880.41, E=17385.77, F=95636.13, G=95636.13, H=4004.21  fmt #,##0
[82] A="Number of age 5+ malaria deaths per year"
    B:H  =B80-B81   <- as written in B82  fmt #,##0
        values: B=13082.2, C=3155.4, D=3555.78, E=5200.82, F=95469.96, G=95469.96, H=1871.76
[83] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
    B:H  =B82/B81   <- as written in B83  fmt 0%
        values: B=0.2967969245, C=0.3856938553, D=1.89095995, E=0.2991423446, F=0.9982624767, G=0.9982624767, H=0.467448011
[84] A="Relative efficacy of LLINs for reducing mortality of individuals age 5+" [note]
    B:H  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8  fmt 0%
[86] A="Total number of age 5+ deaths averted"
    B:H  =B71*B83*B84   <- as written in B86  fmt #,##0
        values: B=1.53190216, C=2.105459195, D=3.525892408, E=1.18314023, F=3.480264624, G=3.922605436, H=1.184620004
[88] A="Comparable valuation"
[89] A="Value assigned to averting the death of an individual 5 or older from malaria"
    B:H  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A89,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B89  fmt #,##0
        values: B=73.19140463, C=73.19140463, D=73.19140463, E=73.19140463, F=73.19140463, G=73.19140463, H=73.19140463
[90] A="Total units of value from age 5+ deaths averted (before accounting for leverage and funging)"
    B:H  =B89*B86   <- as written in B90  fmt #,##0
        values: B=112.1220708, C=154.1015158, D=258.0650179, E=86.59569532, F=254.7254563, G=287.1010017, H=86.70400203
[92] A="Overall mortality reduction"
[94] A="Total deaths averted"
    B:H  =B86+B71   <- as written in B94  fmt #,##0
        values: B=7.983713284, C=8.929068016, D=5.856648016, E=6.127025022, F=7.838167362, G=8.834396583, H=4.352405448
[96] A="Reduction in malaria prevalence (used for estimating income increases)"
[98] A="Relative reduction in malaria prevalence"
[99] A="Reduction in malaria incidence for children under 5 (from Pryce et al. 2018 meta-analysis)" [note]
    B:H  entered values: B=0.45, C=0.45, D=0.45, E=0.45, F=0.45, G=0.45, H=0.45  fmt 0%
[100] A="Expected reduction in malaria prevalence in current day distributions" [note]
    B:H  =B99*B63*B64*B65*(1-B67)*B60   <- as written in B100  fmt 0%
        values: B=0.336214111, C=0.2423373107, D=0.2555601017, E=0.2665200566, F=0.3036320883, G=0.3005338017, H=0.2481042625
[102] A="Baseline malaria prevalence"
[103] A="Malaria prevalence in AMF context (Age <5) (GBD 2019)" [note]
    B  =28309.33/100000   <- as written in B103  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.2830933
    C  =33757.61/100000   <- as written in C103  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3375761
    D  =30426.94/100000   <- as written in D103  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3042694
    E  =38599.14/100000   <- as written in E103  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.3859914
    F:G  =21795.84/100000   <- as written in F103  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.2179584, G=0.2179584
    H  entered values: H=0.118  fmt 0%
[104] A="Malaria prevalence in AMF context (Age 5-9) (GBD 2019)" [note]
    B  =31278.98/100000   <- as written in B104  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3127898
    C  =37364.59/100000   <- as written in C104  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3736459
    D  =33589.94/100000   <- as written in D104  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3358994
    E  =42709.18/100000   <- as written in E104  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.4270918
    F:G  =23955.54/100000   <- as written in F104  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.2395554, G=0.2395554
    H  entered values: H=0.118  fmt 0%
[105] A="Malaria prevalence in AMF context (Age 10-14) (GBD 2019)" [note]
    B  =29161.94/100000   <- as written in B105  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.2916194
    C  =34825.88/100000   <- as written in C105  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3482588
    D  =31313.64/100000   <- as written in D105  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3131364
    E  =39785.54/100000   <- as written in E105  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.3978554
    F:G  =22203.43/100000   <- as written in F105  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.2220343, G=0.2220343
    H  entered values: H=0.118  fmt 0%
[106] A="Malaria prevalence in AMF context (Age 5-14) (GBD 2019)" [note]
    B  =30284.77/100000   <- as written in B106  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3028477
    C  =36200.85/100000   <- as written in C106  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3620085
    D  =32517.22/100000   <- as written in D106  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3251722
    E  =41325.53/100000   <- as written in E106  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.4132553
    F:G  =23114.47/100000   <- as written in F106  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.2311447, G=0.2311447
    H  entered values: H=0.118  fmt 0%
[107] A="Expected increase in malaria prevalence in the absence of an LLIN distribution" [note]
    B:H  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2  fmt 0%
[108] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Age <5)"
    B:H  =B103*(1+B107)   <- as written in B108  fmt 0%
        values: B=0.33971196, C=0.40509132, D=0.36512328, E=0.46318968, F=0.26155008, G=0.26155008, H=0.1416
[109] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Ages 5-14)"
    B:H  =B106*(1+B107)   <- as written in B109  fmt 0%
        values: B=0.36341724, C=0.4344102, D=0.39020664, E=0.49590636, F=0.27737364, G=0.27737364, H=0.1416
[111] A="Absolute reduction in malaria prevalence"
[112] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age <5)"
    B:H  =B100*B108   <- as written in B112  fmt 0%
        values: B=0.1142159546, C=0.09816874106, D=0.09331094256, E=0.1234493397, F=0.07941499699, G=0.07860463988, H=0.03513156357
[113] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age 5-14)"
    B:H  =B100*B109   <- as written in B113  fmt 0%
        values: B=0.1221860043, C=0.1052737996, D=0.0997212486, E=0.1321689911, F=0.08421953756, G=0.08336015452, H=0.03513156357
[115] A="Long-term income increases for children currently aged 14 and under"
[117] A="Prevalence reduction"
[118] A="Reduction in the number of people infected with malaria at a single point of time (Age<5)" [note]
    B:H  =B34*B112   <- as written in B118  fmt #,##0
        values: B=271.3288336, C=335.7991008, D=259.894817, E=378.8455407, F=217.2442846, G=215.0275062, H=144.0572316
[119] A="Reduction in the number of people infected with malaria at a single point of time (Age 5-14)" [note]
    B:H  =B35*B113   <- as written in B119  fmt #,##0
        values: B=512.5189921, C=599.746377, D=506.436304, E=685.8177803, F=413.9240172, G=409.7003027, H=215.1530844
[121] A="Increase in income from prevalence reduction"
[122] A="Increase in income from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B:H  entered values: B=0.023, C=0.023, D=0.023, E=0.023, F=0.023, G=0.023, H=0.023  fmt 0.00%
[123] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B:H  entered values: B=0.52, C=0.52, D=0.52, E=0.52, F=0.52, G=0.52, H=0.52  fmt 0%
[124] A="Adjusted increase in ln(income) from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:H  =(ln(1+B122)-ln(1))*B123   <- as written in B124  fmt 0.000
        values: B=0.01182453322, C=0.01182453322, D=0.01182453322, E=0.01182453322, F=0.01182453322, G=0.01182453322, H=0.01182453322
[126] A="Duration of long term benefits"
[127] A="Average number of years between nets being distributed and the beginning of long term benefits" [note]
    B:H  entered values: B=10, C=10, D=10, E=10, F=10, G=10, H=10  fmt 0
[128] A="Discount rate"
    B:H  =index('Moral weights and discount rate'!$1:$39,match("Overall discount rate",'Moral weights and discount rate'!$A:$A,0), match("Active",'Moral weights and discount rate'!$1:$1,0))   <- as written in B128  fmt 0.0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04
[129] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B:H  =B124/(1+B128)^B127   <- as written in B129  fmt 0.000
        values: B=0.007988230959, C=0.007988230959, D=0.007988230959, E=0.007988230959, F=0.007988230959, G=0.007988230959, H=0.007988230959
[130] A="Duration of long term benefits of AMF (in years)" [note]
    B:H  entered values: B=40, C=40, D=40, E=40, F=40, G=40, H=40  fmt 0
[131] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14"
    B:H  =pv(B128,B130,-B129,,1)   <- as written in B131  fmt #,##0.00
        values: B=0.1644336191, C=0.1644336191, D=0.1644336191, E=0.1644336191, F=0.1644336191, G=0.1644336191, H=0.1644336191
[132] A="Multiplier for resource sharing within households" [note]
    B:H  entered values: B=2, C=2, D=2, E=2, F=2, G=2, H=2  fmt #,##0
[134] A="Present value of benefits from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:H  =B132*B131   <- as written in B134  fmt #,##0.00
        values: B=0.3288672381, C=0.3288672381, D=0.3288672381, E=0.3288672381, F=0.3288672381, G=0.3288672381, H=0.3288672381
[136] A="Total units of increase in units of annual ln(income) (Age<5) — Present value"
    B:H  =B118*B134   <- as written in B136  fmt #,##0
        values: B=89.23116412, C=110.4333229, D=85.47089069, E=124.5898867, F=71.44452789, G=70.7155021, H=47.37570388
[137] A="Total units of increase in units of annual ln(income) (Ages 5-14) — Present value"
    B:H  =B119*B134   <- as written in B137  fmt #,##0
        values: B=168.5507054, C=197.2369346, D=166.5503086, E=225.5429993, F=136.1260483, G=134.737007, H=70.75680063
[139] A="Comparable valuation"
[140] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:H  =index('Moral weights and discount rate'!$A$1:$ZW$39,match($A140,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZW1,0))   <- as written in B140  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041
[141] A="Total units of value from development benefits generated, before accounting for leverage and funging"
    B:H  =B140*sum(B136:B137)   <- as written in B141  fmt #,##0
        values: B=371.9006248, C=443.8743547, D=363.5897344, E=505.1349782, F=299.4610409, G=296.405316, H=170.4291784
[143] A="Initial results"
[145] A="Initial cost per death averted estimate"
    B:H  =B16/(B71+B86)   <- as written in B145  fmt "$"#,##0
        values: B=3378.940218, C=2675.766421, D=4322.272544, E=3558.627377, F=3151.858537, G=2796.432612, H=5489.401357
[147] A="Total units of value generated"
    B:H  =sum(B75,B90,B141)   <- as written in B147  fmt #,##0
        values: B=1234.062615, C=1391.238245, D=892.6111885, E=1166.470213, F=1060.80409, G=1154.514887, H=625.3965245
[148] A="Units of value generated per dollar spent"
    B:H  =B147/B16   <- as written in B148  fmt #,##0.00
        values: B=0.04574585574, C=0.05823005193, D=0.03526152203, E=0.053498485, F=0.04293919874, G=0.04673242179, H=0.02617587047
[150] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:H  =B148/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B150  fmt #,##0.0
        values: B=13.63702278, C=17.35861165, D=10.51160092, E=15.9481126, F=12.80034709, G=13.93112207, H=7.803131804
[152] A="Percent of total units of value generated from mortality reduction in children under 5"
    B:H  =B75/B$147   <- as written in B152  fmt 0%
        values: B=0.6077810886, C=0.5701844219, D=0.3035548285, E=0.4927168589, F=0.4775788456, G=0.4945874458, H=0.5888477624
[153] A="Percent of total units of value generated from mortality reduction in individuals older than 5"
    B:H  =B90/B$147   <- as written in B153  fmt 0%
        values: B=0.09085606306, C=0.1107657271, D=0.2891124615, E=0.07423738247, F=0.2401248814, G=0.2486767429, H=0.1386384456
[154] A="Percent of total units of value generated from development benefits"
    B:H  =B141/B$147   <- as written in B154  fmt 0%
        values: B=0.3013628484, C=0.3190498509, D=0.40733271, E=0.4330457587, F=0.282296273, G=0.2567358113, H=0.272513792
[156] A="Supplemental charity-level adjustments — AMF" [note]
[158] A="Risk of wastage"
[159] A="Double treatment" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[160] A="Ineffective goods" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[161] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:H  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05  fmt 0%
[162] A="Total adjustment for risk of wastage"
    B:H  =SUM(B159:B161)   <- as written in B162  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05
[164] A="Quality of monitoring and evaluation"
[165] A="Misappropriation without monitoring results" [note]
    B:H  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02  fmt 0%
[166] A="False monitoring results" [note]
    B:H  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02  fmt 0%
[167] A="Total adjustment for quality of monitoring and evaluation"
    B:H  =sum(B164:B166)   <- as written in B167  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04
[169] A="Confidence in funds being used for intended purpose"
[170] A="Change of priorities" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[171] A="Non-funding bottlenecks" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[172] A="Within-org fungibility" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[173] A="Total adjustment for confidence in funds being used for intended purpose"
    B:H  =sum(B170:B172)   <- as written in B173  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[175] A="Total adjustment factor"
    B:H  =1-sum(B162,B167,B173)   <- as written in B175  fmt 0%
        values: B=0.91, C=0.91, D=0.91, E=0.91, F=0.91, G=0.91, H=0.91
[177] A="Results after supplemental charity-level adjustments"
[179] A="Number of deaths averted"
    B:H  =B94*B175   <- as written in B179  fmt #,##0
        values: B=7.265179088, C=8.125451894, D=5.329549695, E=5.57559277, F=7.132732299, G=8.03930089, H=3.960688957
[180] A="Cost per life saved, after supplemental charity-level adjustments"
    B:H  =B16/B179   <- as written in B180  fmt "$"#,##0
        values: B=3713.121119, C=2940.402661, D=4749.750048, E=3910.579535, F=3463.580809, G=3073.00287, H=6032.309183
[182] A="Total units of value generated, after supplemental charity-level adjustments"
    B:H  =B147*B175   <- as written in B182  fmt #,##0
        values: B=1122.99698, C=1266.026803, D=812.2761816, E=1061.487894, F=965.3317218, G=1050.608547, H=569.1108373
[183] A="Units of value generated per dollar spent, after supplemental charity-level adjustments"
    B:H  =B182/B16   <- as written in B183  fmt #,##0.00
        values: B=0.04162872872, C=0.05298934725, D=0.03208798505, E=0.04868362135, F=0.03907467085, G=0.04252650383, H=0.02382004213
[184] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:H  =B183/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B184  fmt #,##0.0
        values: B=12.40969073, C=15.7963366, D=9.565556833, E=14.51278247, F=11.64831585, G=12.67732108, H=7.100849941
[186] A="Supplemental intervention-level adjustments — AMF" [note]
[187] A="Outcomes included in our core model (above)"
[188]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="AMF",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A188; the stored result is all the export keeps
        values: A=Malaria child mortality
[189] A="Malaria adult mortality"
[190] A="Developmental effects"
[192] A="Supplemental intervention-level adjustments"
[193]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="AMF",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A193; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Malaria morbidity
    B:H  =iferror(if(isblank($A193),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A193)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B193  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[194] A="Short-term anemia effects"
    B:H  =iferror(if(isblank($A194),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A194)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B194  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[195] A="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)"
    B:H  =iferror(if(isblank($A195),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A195)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B195  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02
[196] A="Prevention of stillbirths"
    B:H  =iferror(if(isblank($A196),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A196)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B196  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[197] A="Investment of income increases"
    B:H  =iferror(if(isblank($A197),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A197)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B197  fmt 0%
        values: B=0.025, C=0.025, D=0.025, E=0.025, F=0.025, G=0.025, H=0.025
[198] A="Rebound effects / decreased immunity development"
    B:H  =iferror(if(isblank($A198),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A198)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B198  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04
[199] A="Effect on fertility"
    B:H  =iferror(if(isblank($A199),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A199)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B199  fmt 0%
        values: B=Not specified, C=Not specified, D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified
[200] A="Treatment costs averted from prevention"
    B:H  =iferror(if(isblank($A200),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A200)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B200  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06
[201] A="Subnational adjustments"
    B:H  =iferror(if(isblank($A201),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A201)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B201  fmt 0%
        values: B=0.024, C=0.024, D=0.024, E=0.024, F=0.024, G=0.024, H=0.024
[202] A="Marginal funding goes to lower priority areas" [note]
    B:H  entered values: B=-0.05, C=-0.15, D=-0.15, E=-0.15, F=-0.05, G=-0.05, H=0  fmt 0%
[203] A="Mosquito insecticide resistance in trials underlying our estimates"
    B:H  =iferror(if(isblank($A203),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A203)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B203  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05
[204] A="Differences in mosquito species"
    B:H  =iferror(if(isblank($A204),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A204)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B204  fmt 0%
        values: B=-0.02, C=-0.02, D=-0.02, E=-0.02, F=-0.02, G=-0.02, H=-0.02
[205] A="Adjustment for program impact being to move distributions closer together" [note]
    B,F  entered values: B=-0.4060606309, F=-0.3509953899  fmt 0%
    C:E,G:H  =iferror(if(isblank($A205),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A205)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in C205  fmt 0%
        values: C=Not specified, D=Not specified, E=Not specified, G=Not specified, H=Not specified
[207] A="Total adjustment factor"
    B:H  =1+sum(B191:B205)   <- as written in B207  fmt 0%
        values: B=0.9329393691, C=1.239, D=1.239, E=1.239, F=0.9880046101, G=1.339, H=1.389
[209] A="Results after supplemental intervention-level adjustments"
[211] A="Total units of value generated"
    B:H  =B182*B207   <- as written in B211  fmt #,##0
        values: B=1047.688094, C=1568.607209, D=1006.410189, E=1315.1835, F=953.7521914, G=1406.764844, H=790.4949531
[212] A="Units of value generated per dollar spent"
    B:H  =B211/B16   <- as written in B212  fmt #,##0.00
        values: B=0.03883707991, C=0.06565380125, D=0.03975701348, E=0.06031900685, F=0.03860595494, G=0.05694298863, H=0.03308603852
[213] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:H  =B212/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B213  fmt #,##0.0
        values: B=11.57748904, C=19.57166105, D=11.85172492, E=17.98133748, F=11.50858976, G=16.97493293, H=9.863080568
[215] A="Leverage/Funging adjustment" [note]
[219] A="Cost per net breakdown"
[220] A="AMF"
    B:H  =B8*B$17   <- as written in B220  fmt "$"#,##0.00
        values: B=2.567182972, C=2.352911544, D=2.398885469, E=2.667423736, F=2.708083191, G=2.708083191, H=2.352911544
[221] A="Other philanthropic actors"
    B:H  =B9*B$17   <- as written in B221  fmt "$"#,##0.00
        values: B=0.1710689628, C=0, D=0, E=0, F=0, G=0, H=0
[222] A="Global Fund"
    B:H  =B10*B$17   <- as written in B222  fmt "$"#,##0.00
        values: B=2.468931037, C=1.89, D=2.18, E=1.76, F=2.344338583, G=2.344338583, H=1.89
[223] A="Domestic government"
    B:H  =B11*B$17   <- as written in B223  fmt "$"#,##0.00
        values: B=0.3331038698, C=0.2543683575, D=0.279151022, E=0.2253739392, F=0.2997893693, G=0.2997893693, H=0.2543683575
[224] A="Total costs per net"
    B:H  =sum(B220:B223)   <- as written in B224  fmt "$"#,##0.00
        values: B=5.540286842, C=4.497279902, D=4.858036491, E=4.652797675, F=5.352211143, G=5.352211143, H=4.497279902
[226] A="Total expenditure attributable to different actors:"
[227] A="AMF"
    B:H  =B15   <- as written in B227  fmt "$"#,##0
        values: B=12500, C=12500, D=12500, E=12500, F=12500, G=12500, H=12500
[228] A="Other philanthropic actors"
    B:H  =B$16*B9   <- as written in B228  fmt "$"#,##0
        values: B=832.9605088, C=0, D=0, E=0, F=0, G=0, H=0
[229] A="Global Fund"
    B:H  =B$16*B10   <- as written in B229  fmt "$"#,##0
        values: B=12021.59655, C=10040.75145, D=11359.44186, E=8247.658482, F=10821.02366, G=10821.02366, H=10040.75145
[230] A="Domestic government"
    B:H  =B$16*B11   <- as written in B230  fmt "$"#,##0
        values: B=1621.932842, C=1351.348918, D=1454.587066, E=1056.140501, F=1383.771049, G=1383.771049, H=1351.348918
[231] A="Total expenditure"
    B:H  =sum(B227:B230)   <- as written in B231  fmt "$"#,##0
        values: B=26976.4899, C=23892.10037, D=25314.02892, E=21803.79898, F=24704.79471, G=24704.79471, H=23892.10037
[233] A="Upstream / downstream expenditure"
[234] A="Expenditure causally upstream of our donation" [note]
    B:H  =sum(B227:B229)   <- as written in B234  fmt "$"#,##0
        values: B=25354.55706, C=22540.75145, D=23859.44186, E=20747.65848, F=23321.02366, G=23321.02366, H=22540.75145
[235] A="Expenditure causally downstream of our donation" [note]
    B:H  =B230   <- as written in B235  fmt "$"#,##0
        values: B=1621.932842, C=1351.348918, D=1454.587066, E=1056.140501, F=1383.771049, G=1383.771049, H=1351.348918
[237] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[238] A="Domestic government" [note]
    B:H  ='Value of counterfactual spendin'!$B$42   <- as written in B238  fmt 0.00000
        values: B=0.005071038557, C=0.005071038557, D=0.005071038557, E=0.005071038557, F=0.005071038557, G=0.005071038557, H=0.005071038557
[239] A="The Global Fund" [note]
    B:H  ='Value of counterfactual spendin'!$B$44   <- as written in B239  fmt #,##0.00000
        values: B=0.0175664086, C=0.0175664086, D=0.0175664086, E=0.0175664086, F=0.0175664086, G=0.0175664086, H=0.0175664086
[241] A="Probability of scenarios in absence of philanthropic funding"
[242] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[243] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note]
    B:H  entered values: B=0.25, C=0.35, D=0.6, E=0.4, F=0.2, G=0.2, H=0.4  fmt 0%
[244] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B:G  =1-sum(B242:B243)   <- as written in B244  fmt 0%
        values: B=0.75, C=0.65, D=0.4, E=0.6, F=0.8, G=0.8
    H  entered values: H=0.6  fmt 0%
[245] A="Scenario 4: Distributions would go unfunded" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[247] A="What fraction of the program would still happen?"
[248] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:H  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1  fmt 0%
[249] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note]
    B:H  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1  fmt 0%
[250] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B:H  =(B234-sum(B227:B228))/B234   <- as written in B250  fmt 0%
        values: B=0.474139482, C=0.445448834, D=0.4760983901, E=0.3975223753, F=0.4640029451, G=0.4640029451, H=0.445448834
[251] A="Scenario 4: Distributions would go unfunded" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[253] A="Expected change in amount of funding spent on LLIN distributions by other actors in absence of philanthropic spending"
[254] A="Scenario 1: Government costs would replace philanthropic costs"
[255] A="Global Fund and/or PMI"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[256] A="Government financial costs"
    B:H  =sum(B227:B228)   <- as written in B256  fmt "$"#,##0
        values: B=13332.96051, C=12500, D=12500, E=12500, F=12500, G=12500, H=12500
[257] A="Government in-kind costs"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[259] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
[260] A="Global Fund and/or PMI"
    B:H  =sum(B227:B228)   <- as written in B260  fmt "$"#,##0
        values: B=13332.96051, C=12500, D=12500, E=12500, F=12500, G=12500, H=12500
[261] A="Government financial costs"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[262] A="Government in-kind costs"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[264] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[265] A="Global Fund and/or PMI"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[266] A="Government financial costs"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[267] A="Government in-kind costs"
    B:H  =B250*B235-B235   <- as written in B267  fmt "$"#,##0
        values: B=-852.9104441, C=-749.3921182, D=-762.0605054, E=-636.3010202, F=-741.6972067, G=-741.6972067, H=-749.3921182
[269] A="Scenario 4: Distributions would go unfunded"
[270] A="Global Fund and/or PMI"
    B:H  =-B229   <- as written in B270  fmt "$"#,##0
        values: B=-12021.59655, C=-10040.75145, D=-11359.44186, E=-8247.658482, F=-10821.02366, G=-10821.02366, H=-10040.75145
[271] A="Government financial costs"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[272] A="Government in-kind costs"
    B:H  =-B230   <- as written in B272  fmt "$"#,##0
        values: B=-1621.932842, C=-1351.348918, D=-1454.587066, E=-1056.140501, F=-1383.771049, G=-1383.771049, H=-1351.348918
[274] A="Units of value generated by changes in amount of funding spent on LLIN distributions by other actors in absence of philanthropic spending"
[275] A="Scenario 1: Government costs would replace philanthropic costs"
[276] A="Global Fund and/or PMI"
    B:H  =B255*B$212   <- as written in B276  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[277] A="Government financial costs"
    B:H  =B256*B$212   <- as written in B277  fmt #,##0
        values: B=517.8132527, C=820.6725156, D=496.9626685, E=753.9875856, F=482.5744367, G=711.7873579, H=413.5754815
[278] A="Government in-kind costs"
    B:H  =B257*B$208   <- as written in B278  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[280] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
[281] A="Global Fund and/or PMI"
    B:H  =B260*B$212   <- as written in B281  fmt #,##0
        values: B=517.8132527, C=820.6725156, D=496.9626685, E=753.9875856, F=482.5744367, G=711.7873579, H=413.5754815
[282] A="Government financial costs"
    B:H  =B261*B$212   <- as written in B282  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[283] A="Government in-kind costs"
    B:H  =B262*B$212   <- as written in B283  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[285] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[286] A="Global Fund and/or PMI"
    B:H  =B265*B$212   <- as written in B286  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[287] A="Government financial costs"
    B:H  =B266*B$212   <- as written in B287  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[288] A="Government in-kind costs"
    B:H  =B267*B$212   <- as written in B288  fmt #,##0
        values: B=-33.12455107, C=-49.20044118, D=-30.29724978, E=-38.38104559, F=-28.63392894, G=-42.2344556, H=-24.79441649
[290] A="Scenario 4: Distributions would go unfunded"
[291] A="Global Fund and/or PMI"
    B:H  =B270*B$212   <- as written in B291  fmt #,##0
        values: B=-466.883706, C=-659.2135001, D=-451.6174829, E=-497.4905684, F=-417.7559519, G=-616.1814273, H=-332.2086892
[292] A="Government financial costs"
    B:H  =B271*B$212   <- as written in B292  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[293] A="Government in-kind costs"
    B:H  =B272*B$212   <- as written in B293  fmt #,##0
        values: B=-62.99113537, C=-88.72119327, D=-57.83003757, E=-63.70534609, F=-53.42180275, G=-78.79605908, H=-44.71078235
[295] A="Units of value generated by changes in amount of funding spent on counterfactual programs by other actors in absence of philanthropic spending"
[296] A="Scenario 1: Government costs would replace philanthropic costs"
[297] A="Global Fund and/or PMI"
    B:H  =-B255*B239   <- as written in B297  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[298] A="Government financial costs"
    B:H  =-B256*B$238   <- as written in B298  fmt #,##0
        values: B=-67.61195681, C=-63.38798196, D=-63.38798196, E=-63.38798196, F=-63.38798196, G=-63.38798196, H=-63.38798196
[299] A="Government in-kind costs"
    B:H  =-B257*B$238   <- as written in B299  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[301] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
[302] A="Global Fund and/or PMI"
    B:H  =-B260*B$239   <- as written in B302  fmt #,##0
        values: B=-234.2122322, C=-219.5801075, D=-219.5801075, E=-219.5801075, F=-219.5801075, G=-219.5801075, H=-219.5801075
[303] A="Government financial costs"
    B:H  =-B261*B$238   <- as written in B303  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[304] A="Government in-kind costs"
    B:H  =-B262*B$238   <- as written in B304  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[306] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[307] A="Global Fund and/or PMI"
    B:H  =-B265*B$239   <- as written in B307  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[308] A="Government financial costs"
    B:H  =-B266*B$238   <- as written in B308  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[309] A="Government in-kind costs"
    B:H  =-B267*B$238   <- as written in B309  fmt #,##0
        values: B=4.325141747, C=3.800196325, D=3.864438205, E=3.226707007, F=3.761175132, G=3.761175132, H=3.800196325
[311] A="Scenario 4: Distributions would go unfunded"
[312] A="Global Fund and/or PMI"
    B:H  =-B270*B$239   <- as written in B312  fmt #,##0
        values: B=211.1762771, C=176.3799427, D=199.5445971, E=144.8817389, F=190.0865232, G=190.0865232, H=176.3799427
[313] A="Government financial costs"
    B:H  =-B271*B$238   <- as written in B313  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[314] A="Government in-kind costs"
    B:H  =-B272*B$238   <- as written in B314  fmt #,##0
        values: B=8.224883975, C=6.852742466, D=7.376267093, E=5.3557292, F=7.01715634, G=7.01715634, H=6.852742466
[316] A="Net units of value created by changes in spending by other actors in absence of philanthropic spending"
[317] A="Scenario 1: Government costs would replace philanthropic costs"
    B:H  =sum(B276:B278,B297:B299)   <- as written in B317  fmt #,##0
        values: B=450.2012959, C=757.2845336, D=433.5746865, E=690.5996036, F=419.1864548, G=648.3993759, H=350.1874995
[318] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
    B:H  =sum(B281:B283,B302:B304)   <- as written in B318  fmt #,##0
        values: B=283.6010205, C=601.092408, D=277.3825609, E=534.407478, F=262.9943292, G=492.2072503, H=193.9953739
[319] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:H  =sum(B286:B288,B307:B309)   <- as written in B319  fmt #,##0
        values: B=-28.79940933, C=-45.40024486, D=-26.43281158, E=-35.15433859, F=-24.87275381, G=-38.47328047, H=-20.99422016
[320] A="Scenario 4: Distributions would go unfunded"
    B:H  =sum(B291:B293,B312:B314)   <- as written in B320  fmt #,##0
        values: B=-310.4736802, C=-564.7020082, D=-302.5266563, E=-410.9584464, F=-274.0740751, G=-497.8738069, H=-193.6867865
[322] A="Net units of value created by philanthropic spending"
[323] A="Scenario 1: Government costs would replace philanthropic costs"
    B:H  =(sum(B$227:B$228)/B$231)*B$211-B317   <- as written in B323  fmt #,##0
        values: B=67.61195681, C=63.38798196, D=63.38798196, E=63.38798196, F=63.38798196, G=63.38798196, H=63.38798196
[324] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
    B:H  =(sum(B$227:B$228)/B$231)*B$211-B318   <- as written in B324  fmt #,##0
        values: B=234.2122322, C=219.5801075, D=219.5801075, E=219.5801075, F=219.5801075, G=219.5801075, H=219.5801075
[325] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:H  =(sum(B$227:B$228)/B$231)*B$211-B319   <- as written in B325  fmt #,##0
        values: B=546.612662, C=866.0727604, D=523.39548, E=789.1419242, F=507.4471906, G=750.2606383, H=434.5697016
[326] A="Scenario 4: Distributions would go unfunded"
    B:H  =(sum(B$227:B$228)/B$231)*B$211-B320   <- as written in B326  fmt #,##0
        values: B=828.2869329, C=1385.374524, D=799.4893247, E=1164.946032, F=756.6485119, G=1209.661165, H=607.2622679
[327] A="Overall"
    B:H  =sumproduct(B323:B326,B242:B245)   <- as written in B327  fmt #,##0
        values: B=468.5125546, C=639.8003319, D=341.1062565, E=561.3171975, F=449.8737739, G=644.1245322, H=348.573864
[329] A="Results after leverage/funging"
[331] A="Total units of value generated by philanthropic spending, after accounting for leverage/funging" [note]
    B:H  =B327   <- as written in B331  fmt #,##0
        values: B=468.5125546, C=639.8003319, D=341.1062565, E=561.3171975, F=449.8737739, G=644.1245322, H=348.573864
[332] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:H  =B331/(sum(B8:B9)*B16)   <- as written in B332  fmt #,##0.00
        values: B=0.03513942416, C=0.05118402655, D=0.02728850052, E=0.0449053758, F=0.03598990192, G=0.05152996257, H=0.02788590912
[333] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:H  =B332/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B333  fmt #,##0.0
        values: B=10.47520305, C=15.25816327, D=8.134811277, E=13.38647234, F=10.72873388, G=15.36128818, H=8.312901172
[334] A="% change in cost-effectiveness from leverage/funging"
    B:H  =(B333-B213)/B213   <- as written in B334  fmt 0%
        values: B=-0.09520941744, C=-0.2203950787, D=-0.3136179472, E=-0.255535226, F=-0.0677629404, G=-0.0950604488, H=-0.157169901
[336] A="Cost per life saved estimates"
[337] A="Number of deaths averted, after supplemental charity-level adjustments"
    B:H  =B179   <- as written in B337  fmt #,##0
        values: B=7.265179088, C=8.125451894, D=5.329549695, E=5.57559277, F=7.132732299, G=8.03930089, H=3.960688957
[338] A="Supplemental intervention-level adjustments that impact cost per life saved"
    B:H  =sum(arrayformula(SUMIF($A$193:$A$205,filter('Supplemental intervention-level'!$C$19:$C$34,'Supplemental intervention-level'!$N$19:$N$34="Yes"),B193:B205)))   <- Google-only formula recovered from the export wrapper, as in B338; the stored result is all the export keeps  fmt 0%
        values: B=-0.4420606309, C=-0.136, D=-0.136, E=-0.136, F=-0.3869953899, G=-0.036, H=0.014
[339] A="Funging adjustment"
    B:H  =if(B334<0,B334,0)   <- as written in B339  fmt 0%
        values: B=-0.09520941744, C=-0.2203950787, D=-0.3136179472, E=-0.255535226, F=-0.0677629404, G=-0.0950604488, H=-0.157169901
[340] A="Cost per life saved, after all adjustments"
    B:H  =B16/((B337)*(1+B338)*(1+B339))   <- as written in B340  fmt "$"#,##0
        values: B=7355.361753, C=4365.344198, D=8009.236062, E=6079.715091, F=6060.87351, G=3522.624588, H=7058.389194
```
