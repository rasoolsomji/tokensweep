# AMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Long-lasting insecticide-treated net (LLIN) distributions - Against Malaria Foundation (AMF)" | B="DRC" | C="Guinea" | D="Togo" | E="Uganda" | F="Nigeria (PMI states)" [note] | G="Nigeria (Global Fund states)" [note] | H="Chad"
[5] A="Funding allocation"
[7] A="Percentage of total costs covered by AMF" [note]
    B:G  entered values: B=0.460542709, C=0.52318548, D=0.4937973342, E=0.5732945901, F=0.5059746558, G=0.5059746558  fmt 0%
    H  =C7   <- as written in H7  fmt 0%
        values: H=0.52318548
[8] A="Percentage of total costs covered by other philanthropic actors" [note]
    B:G  entered values: B=0.03103974946, C=0, D=0, E=0, F=0, G=0  fmt 0%
    H  =C8   <- as written in H8  fmt 0%
        values: H=0
[9] A="Percentage of total costs covered by the Global Fund" [note]
    B:G  entered values: B=0.4479772344, C=0.4202540294, D=0.4487409685, E=0.3782670391, F=0.4380130978, G=0.4380130978  fmt 0%
    H  =C9   <- as written in H9  fmt 0%
        values: H=0.4202540294
[10] A="Percentage of total costs covered by domestic governments" [note]
    B:G  entered values: B=0.0604403072, C=0.05656049059, D=0.05746169723, E=0.04843837083, F=0.0560122464, G=0.0560122464  fmt 0%
    H  =C10   <- as written in H10  fmt 0%
        values: H=0.05656049059
[12] A="Number of people covered"
[14] A="Donation to AMF (arbitrary size)" [note]
    B:H  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000  fmt "$"#,##0
[15] A="Total spending by all contributors" [note]
    B:H  =B14/B7   <- as written in B15  fmt "$"#,##0
        values: B=217135.1279, C=191136.8029, D=202512.2314, E=174430.3919, F=197638.3577, G=197638.3577, H=191136.8029
[16] A="Cost per long-lasting insecticide-treated net (LLIN)" [note]
    B:G  entered values: B=5.51, C=4.497279902, D=4.858036491, E=4.652797675, F=5.352211143, G=5.352211143  fmt "$"#,##0.00
    H  =C16   <- as written in H16  fmt "$"#,##0.00
        values: H=4.497279902
[17] A="Number of people covered with each net" [note]
    B:H  entered values: B=1.8, C=1.8, D=1.8, E=1.8, F=1.8, G=1.8, H=1.8  fmt #,##0.0
[18] A="Cost per person covered"
    B:H  =B16/B17   <- as written in B18  fmt "$"#,##0.00
        values: B=3.061111111, C=2.498488834, D=2.698909161, E=2.584887597, F=2.973450635, G=2.973450635, H=2.498488834
[19] A="Total number of people covered"
    B:H  =B15/B18   <- as written in B19  fmt #,##0
        values: B=70933.4356, C=76500.96343, D=75034.84528, E=67480.84212, F=66467.67743, G=66467.67743, H=76500.96343
[21] A="Age distribution of net coverage"
[23] A="Percent of population under 5 years old (used for mortality effects and development effects)" [note]
    B  =13629465.1519444/87670443.7766788   <- as written in B23  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.1554624862
    C  =2143394.87689442/12643148.9336671   <- as written in C23  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.1695301454
    D  =1114855.20710404/7921526.58517355   <- as written in D23  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.1407374191
    E  =7089749.81596238/41117856.2413241   <- as written in E23  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.172425084
    F:G  =33521637.830718/214823785.7115   <- as written in F23  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.1560424872, G=0.1560424872
    H  =3332666.56158174/16398859.7420741   <- as written in H23  (pattern 6 of 6 in this row)  fmt 0%
        values: H=0.2032255056
[24] A="Percent of population ages 5-9" [note]
    B  =12763832.6557654/87670443.7766788   <- as written in B24  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.1455887766
    C  =1933404.91137462/12643148.9336671   <- as written in C24  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.1529211529
    D  =1074824.79732476/7921526.58517355   <- as written in D24  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.1356840485
    E  =6314355.69254718/41117856.2413241   <- as written in E24  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.1535672399
    F:G  =31315804.4739165/214823785.7115   <- as written in F24  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.1457743814, G=0.1457743814
    H  =2751338.52652141/16398859.7420741   <- as written in H24  (pattern 6 of 6 in this row)  fmt 0%
        values: H=0.1677762094
[25] A="Percent of population ages 10-14" [note]
    B  =11301847.5012717/87670443.7766788   <- as written in B25  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.1289128584
    C  =1636389.58910505/12643148.9336671   <- as written in C25  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.1294289577
    D  =957955.990123928/7921526.58517355   <- as written in D25  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.1209307297
    E  =5673366.42359162/41117856.2413241   <- as written in E25  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.1379781667
    F:G  =28910632.0515107/214823785.7115   <- as written in F25  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.1345783567, G=0.1345783567
    H  =2226082.47505384/16398859.7420741   <- as written in H25  (pattern 6 of 6 in this row)  fmt 0%
        values: H=0.1357461744
[26] A="Percent of population ages 5-14 (used for development effects only)" [note]
    B  =24065680.1570372/87670443.7766788   <- as written in B26  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.274501635
    C  =3569794.50047968/12643148.9336671   <- as written in C26  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.2823501107
    D  =2032780.78744869/7921526.58517355   <- as written in D26  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.2566147782
    E  =11987722.1161388/41117856.2413241   <- as written in E26  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.2915454066
    F:G  =60226436.5254272/214823785.7115   <- as written in F26  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.2803527381, G=0.2803527381
    H  =4977421.00157526/16398859.7420741   <- as written in H26  (pattern 6 of 6 in this row)  fmt 0%
        values: H=0.3035223839
[28] A="Children under 5 covered"
    B:H  =B19*B23   <- as written in B28  fmt #,##0
        values: B=11027.48825, C=12969.21945, D=10560.21047, E=11635.38987, F=10371.7817, G=10371.7817, H=15546.94697
[29] A="Children 5-14 covered"
    B:H  =B19*B26   <- as written in B29  fmt #,##0
        values: B=19471.34405, C=21600.05549, D=19255.05018, E=19673.72955, F=18634.39536, G=18634.39536, H=23219.75479
[30] A="Equivalent coverage-years for an LLIN over a 36-month distribution" [note]
    B  =2.11*(1-0.173704447529312)   <- as written in B30  fmt 0.00
        values: B=1.743483616
    C:H  entered values: C=2.11, D=2.11, E=2.11, F=2.11, G=2.11, H=2.11
[32] A="Person-years of coverage for under 5s"
    B:H  =B28*B30   <- as written in B32  fmt #,##0
        values: B=19226.24509, C=27365.05305, D=22282.04409, E=24550.67263, F=21884.4594, G=21884.4594, H=32804.0581
[33] A="Person-years of coverage for ages 5-14"
    B:H  =B29*B30   <- as written in B33  fmt #,##0
        values: B=33947.96932, C=45576.11708, D=40628.15588, E=41511.56936, F=39318.57421, G=39318.57421, H=48993.6826
[34] A="Person-years of coverage for under 15s"
    B:H  =B33+B32   <- as written in B34  fmt #,##0
        values: B=53174.21441, C=72941.17013, D=62910.19997, E=66062.24199, F=61203.03361, G=61203.03361, H=81797.74071
[36] A="Mortality reduction in children under 5"
[38] A="Relative risk reduction for mortality per protected 1-59 month-old child (summary effect from Pryce et al. 2018 meta-analysis)" [note]
    B:H  entered values: B=0.17, C=0.17, D=0.17, E=0.17, F=0.17, G=0.17, H=0.17  fmt #,##0.00
[40] A="Adjustment for counterfactual mortality if AMF distributions ceased"
[41] A="Baseline 1-59 month-old all-cause mortality before mass distribution of nets (per 1,000 child-years, GBD 2004)" [note]
    B:H  entered values: B=24.27862218, C=26.20755637, D=17.74836288, E=19.95944755, F=33.15328605, G=35.60969311, H=30.76038575  fmt 0.0
[42] A="1-59 month-old all-cause mortality (per 1,000 child-years, GBD 2019)" [note]
    B:H  entered values: B=7.741741232, C=14.60053821, D=8.279774515, E=7.305017922, F=16.74247464, G=17.65108606, H=18.39646899  fmt 0.0
[43] A="Mortality today relative to pre-nets baseline"
    B:H  =B42/B41   <- as written in B43  fmt 0%
        values: B=0.3188706993, C=0.5571117736, D=0.4665091971, E=0.3659929918, F=0.5050019661, G=0.4956820607, H=0.5980571615
[44] A="Portion of mortality difference attributed to nets" [note]
    B:H  entered values: B=0.25, C=0.25, D=0.25, E=0.25, F=0.25, G=0.25, H=0.25  fmt 0%
[45] A="Malaria-attributable deaths averted per 1,000 children per year targeted with seasonal malaria chemoprevention" [note]
    B:H  entered values: B=0, C=0, D=0.5508420623, E=0, F=1.057221444, G=0.5605257743, H=0.7486351424  fmt #,##0.0
[46] A="Counterfactual mortality with no bednet distribution (per 1,000 child-years)" [note]
    B:C,E  =B42+B41*(1-B43)*B44   <- as written in B46  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=11.87596147, C=17.50229275, E=10.46862533
    D,F:H  =D42+D41*(1-D43)*D44-D45   <- as written in D46  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: D=10.09607954, F=19.78795605, G=21.58021205, H=20.73881304
[48] A="Pre-existing net adjustment"
[49] A="Adjustment for net coverage years lost due to residual nets from previous distributions" [note]
    B:H  entered values: B=0.97, C=0.97, D=0.97, E=0.97, F=0.98, G=0.97, H=0.97  fmt 0%
[51] A="Other adjustments"
[52] A="Net use adjustment" [note]
    B:H  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9, G=0.9, H=0.9  fmt 0%
[53] A="Internal validity adjustment — Nets" [note]
    B:H  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95  fmt 0%
[54] A="External validity adjustment — Nets" [note]
    B:H  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95  fmt 0%
[55] A="Proportion of mortality attributed to malaria in areas AMF works vs. the contexts of trials in the Cochrane Pryce et al. 2018 meta-analysis" [note]
    B:H  entered values: B=1.800492625, C=1.24496224, D=0.8585181326, E=1.528406839, F=0.7435358481, G=0.7243380798, H=0.2619340751  fmt 0%
[56] A="Efficacy reduction due to insecticide resistance" [note]
    B:H  entered values: B=0.05170825737, C=0.3164877288, D=0.3290475983, E=0.1149911144, F=0.135304418, G=0.135304418, H=0.2703972828  fmt 0%
[58] A="Deaths averted per 1,000 person-years of coverage for under 5s"
    B:H  =B38*B46*B49*B52*B53*B54*B55*(1-B56)   <- as written in B58  fmt 0.00
        values: B=2.715891846, C=1.994838836, D=0.7789405687, E=1.896647556, F=1.721594261, G=1.810383742, H=0.5308510911
[60] A="Total number of under-5 deaths averted"
    B:H  =(B32/1000)*B58   <- as written in B60  fmt #,##0
        values: B=52.21640226, C=54.58887057, D=17.3563881, E=46.56397325, F=37.6761597, G=39.6192695, H=17.41407004
[62] A="Comparable valuation"
[63] A="Value assigned to averting the death of an individual under 5 from malaria"
    B:H  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A63,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B63  fmt #,##0
        values: B=116.2526158, C=116.2526158, D=116.2526158, E=116.2526158, F=116.2526158, G=116.2526158, H=116.2526158
[64] A="Total units of value from under-5 deaths averted (before accounting for leverage and funging)"
    B:H  =B60*B63   <- as written in B64  fmt #,##0
        values: B=6070.29335, C=6346.098996, D=2017.725517, E=5413.183692, F=4379.952118, G=4605.843715, H=2024.431193
[66] A="Mortality reduction in individuals 5+ years old"
[68] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
[69] A="Number of malaria deaths per year (GBD 2019)" [note]
    B:H  entered values: B=57160.15, C=11336.5, D=5436.19, E=22586.59, F=55752.71304, G=77647.60805, H=7194.2  fmt #,##0
[70] A="Number of under-5 malaria deaths per year (GBD 2019)" [note]
    B:H  entered values: B=44077.95, C=8181.1, D=1880.41, E=17385.77, F=30014.75796, G=44919.36155, H=4525.73  fmt #,##0
[71] A="Number of age 5+ malaria deaths per year"
    B:H  =B69-B70   <- as written in B71  fmt #,##0
        values: B=13082.2, C=3155.4, D=3555.78, E=5200.82, F=25737.95508, G=32728.2465, H=2668.47
[72] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
    B:H  =B71/B70   <- as written in B72  fmt 0%
        values: B=0.2967969245, C=0.3856938553, D=1.89095995, E=0.2991423446, F=0.8575099991, G=0.7285999928, H=0.5896220057
[73] A="Relative efficacy of LLINs for reducing mortality of individuals age 5+" [note]
    B:H  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8  fmt 0%
[75] A="Total number of age 5+ deaths averted"
    B:H  =B60*B72*B73   <- as written in B75  fmt #,##0
        values: B=12.39813408, C=16.84367356, D=26.25618782, E=11.1434049, F=25.84614694, G=23.09327958, H=8.214175123
[77] A="Comparable valuation"
[78] A="Value assigned to averting the death of an individual 5 or older from malaria"
    B:H  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A78,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B78  fmt #,##0
        values: B=73.19140463, C=73.19140463, D=73.19140463, E=73.19140463, F=73.19140463, G=73.19140463, H=73.19140463
[79] A="Total units of value from age 5+ deaths averted (before accounting for leverage and funging)"
    B:H  =B78*B75   <- as written in B79  fmt #,##0
        values: B=907.4368481, C=1232.812127, D=1921.727266, E=815.6014572, F=1891.715798, G=1690.22957, H=601.2070151
[81] A="Overall mortality reduction"
[83] A="Total deaths averted"
    B:H  =B75+B60   <- as written in B83  fmt #,##0
        values: B=64.61453634, C=71.43254412, D=43.61257591, E=57.70737815, F=63.52230663, G=62.71254908, H=25.62824516
[85] A="Reduction in malaria prevalence (used for estimating income increases)"
[87] A="Relative reduction in malaria prevalence"
[88] A="Reduction in malaria incidence for children under 5 (from Pryce et al. 2018 meta-analysis)" [note]
    B:H  entered values: B=0.45, C=0.45, D=0.45, E=0.45, F=0.45, G=0.45, H=0.45  fmt 0%
[89] A="Expected reduction in malaria prevalence in current day distributions" [note]
    B:H  =B88*B52*B53*B54*(1-B56)*B49   <- as written in B89  fmt 0%
        values: B=0.336214111, C=0.2423373107, D=0.237884245, E=0.313777356, F=0.309735903, G=0.3065753326, H=0.2586785458
[91] A="Baseline malaria prevalence"
[92] A="Malaria prevalence in AMF context (Age <5) (GBD 2019)" [note]
    B  =28309.33/100000   <- as written in B92  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.2830933
    C  =33757.61/100000   <- as written in C92  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.3375761
    D  =30426.94/100000   <- as written in D92  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3042694
    E  =38599.14/100000   <- as written in E92  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.3859914
    F:H  entered values: F=0.2816456063, G=0.1950922459, H=0.118  fmt 0%
[93] A="Malaria prevalence in AMF context (Age 5-9) (GBD 2019)" [note]
    B  =31278.98/100000   <- as written in B93  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3127898
    C  =37364.59/100000   <- as written in C93  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.3736459
    D  =33589.94/100000   <- as written in D93  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3358994
    E  =42709.18/100000   <- as written in E93  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.4270918
    H  entered values: H=0.118  fmt 0%
    F:G  EMPTY (no value, no formula)
[94] A="Malaria prevalence in AMF context (Age 10-14) (GBD 2019)" [note]
    B  =29161.94/100000   <- as written in B94  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.2916194
    C  =34825.88/100000   <- as written in C94  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.3482588
    D  =31313.64/100000   <- as written in D94  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3131364
    E  =39785.54/100000   <- as written in E94  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.3978554
    H  entered values: H=0.118  fmt 0%
    F:G  EMPTY (no value, no formula)
[95] A="Malaria prevalence in AMF context (Age 5-14) (GBD 2019)" [note]
    B  =30284.77/100000   <- as written in B95  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3028477
    C  =36200.85/100000   <- as written in C95  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.3620085
    D  =32517.22/100000   <- as written in D95  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3251722
    E  =41325.53/100000   <- as written in E95  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.4132553
    F:H  entered values: F=0.2954578023, G=0.211716306, H=0.118  fmt 0%
[96] A="Expected increase in malaria prevalence in the absence of an LLIN distribution" [note]
    B:H  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2  fmt 0%
[97] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Age <5)"
    B:H  =B92*(1+B96)   <- as written in B97  fmt 0%
        values: B=0.33971196, C=0.40509132, D=0.36512328, E=0.46318968, F=0.3379747275, G=0.234110695, H=0.1416
[98] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Ages 5-14)"
    B:H  =B95*(1+B96)   <- as written in B98  fmt 0%
        values: B=0.36341724, C=0.4344102, D=0.39020664, E=0.49590636, F=0.3545493627, G=0.2540595672, H=0.1416
[100] A="Absolute reduction in malaria prevalence"
[101] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age <5)"
    B:H  =B89*B97   <- as written in B101  fmt 0%
        values: B=0.1142159546, C=0.09816874106, D=0.08685707581, E=0.1453384331, F=0.1046829074, G=0.07177256419, H=0.03662888208
[102] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age 5-14)"
    B:H  =B89*B98   <- as written in B102  fmt 0%
        values: B=0.1221860043, C=0.1052737996, D=0.09282401197, E=0.1556041865, F=0.109816667, G=0.07788839632, H=0.03662888208
[104] A="Long-term income increases for children currently aged 14 and under"
[106] A="Prevalence reduction"
[107] A="Reduction in the number of people infected with malaria at a single point of time (Age<5)" [note]
    B:H  =B32*B101   <- as written in B107  fmt #,##0
        values: B=2195.943937, C=2686.392807, D=1935.353193, E=3568.156292, F=2290.928837, G=1570.703767, H=1201.575976
[108] A="Reduction in the number of people infected with malaria at a single point of time (Age 5-14)" [note]
    B:H  =B33*B102   <- as written in B108  fmt #,##0
        values: B=4147.966725, C=4797.971016, D=3771.268427, E=6459.373979, F=4317.834773, G=3062.460691, H=1794.583823
[110] A="Increase in income from prevalence reduction"
[111] A="Increase in income from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B:H  entered values: B=0.023, C=0.023, D=0.023, E=0.023, F=0.023, G=0.023, H=0.023  fmt 0.00%
[112] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B:H  entered values: B=0.52, C=0.52, D=0.52, E=0.52, F=0.52, G=0.52, H=0.52  fmt 0%
[113] A="Adjusted increase in ln(income) from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:H  =(ln(1+B111)-ln(1))*B112   <- as written in B113  fmt 0.000
        values: B=0.01182453322, C=0.01182453322, D=0.01182453322, E=0.01182453322, F=0.01182453322, G=0.01182453322, H=0.01182453322
[115] A="Duration of long term benefits"
[116] A="Average number of years between nets being distributed and the beginning of long term benefits" [note]
    B:H  entered values: B=10, C=10, D=10, E=10, F=10, G=10, H=10  fmt 0
[117] A="Discount rate"
    B:H  =index('Moral weights and discount rate'!$1:$39,match("Overall discount rate",'Moral weights and discount rate'!$A:$A,0), match("Active",'Moral weights and discount rate'!$1:$1,0))   <- as written in B117  fmt 0.0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04
[118] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B:H  =B113/(1+B117)^B116   <- as written in B118  fmt 0.000
        values: B=0.007988230959, C=0.007988230959, D=0.007988230959, E=0.007988230959, F=0.007988230959, G=0.007988230959, H=0.007988230959
[119] A="Duration of long term benefits of AMF (in years)" [note]
    B:H  entered values: B=40, C=40, D=40, E=40, F=40, G=40, H=40  fmt 0
[120] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14"
    B:H  =pv(B117,B119,-B118,,1)   <- as written in B120  fmt #,##0.00
        values: B=0.1644336191, C=0.1644336191, D=0.1644336191, E=0.1644336191, F=0.1644336191, G=0.1644336191, H=0.1644336191
[121] A="Multiplier for resource sharing within households" [note]
    B:H  entered values: B=2, C=2, D=2, E=2, F=2, G=2, H=2  fmt #,##0
[123] A="Present value of benefits from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:H  =B121*B120   <- as written in B123  fmt #,##0.00
        values: B=0.3288672381, C=0.3288672381, D=0.3288672381, E=0.3288672381, F=0.3288672381, G=0.3288672381, H=0.3288672381
[125] A="Total units of increase in units of annual ln(income) (Age<5) — Present value"
    B:H  =B107*B123   <- as written in B125  fmt #,##0
        values: B=722.1740175, C=883.4665829, D=636.4742593, E=1173.449705, F=753.4114395, G=516.5530098, H=395.1589727
[126] A="Total units of increase in units of annual ln(income) (Ages 5-14) — Present value"
    B:H  =B108*B123   <- as written in B126  fmt #,##0
        values: B=1364.130361, C=1577.895477, D=1240.246632, E=2124.276481, F=1419.994396, G=1007.142989, H=590.1798254
[128] A="Comparable valuation"
[129] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:H  =index('Moral weights and discount rate'!$A$1:$ZW$39,match($A129,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZW1,0))   <- as written in B129  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041
[130] A="Total units of value from development benefits generated, before accounting for leverage and funging"
    B:H  =B129*sum(B125:B126)   <- as written in B130  fmt #,##0
        values: B=3009.90098, C=3550.994837, D=2707.535923, E=4757.613214, F=3135.561821, G=2198.228662, H=1421.543398
[132] A="Initial results"
[134] A="Initial cost per death averted estimate"
    B:H  =B15/(B60+B75)   <- as written in B134  fmt "$"#,##0
        values: B=3360.468714, C=2675.766421, D=4643.436604, E=3022.67054, F=3111.322119, G=3151.496161, H=7458.052697
[136] A="Total units of value generated"
    B:H  =sum(B64,B79,B130)   <- as written in B136  fmt #,##0
        values: B=9987.631178, C=11129.90596, D=6646.988706, E=10986.39836, F=9407.229737, G=8494.301947, H=4047.181606
[137] A="Units of value generated per dollar spent"
    B:H  =B136/B15   <- as written in B137  fmt #,##0.00
        values: B=0.04599730719, C=0.05823005193, D=0.03282265304, E=0.06298442746, F=0.04759819828, G=0.04297901504, H=0.02117426651
[139] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:H  =B137/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B139  fmt #,##0.0
        values: B=13.71198146, C=17.35861165, D=9.784564302, E=18.77591003, F=14.18921351, G=12.81221648, H=6.312133636
[141] A="Percent of total units of value generated from mortality reduction in children under 5"
    B:H  =B64/B$136   <- as written in B141  fmt 0%
        values: B=0.6077810886, C=0.5701844219, D=0.3035548285, E=0.4927168589, F=0.4655942546, G=0.5422274537, H=0.5002076483
[142] A="Percent of total units of value generated from mortality reduction in individuals older than 5"
    B:H  =B79/B$136   <- as written in B142  fmt 0%
        values: B=0.09085606306, C=0.1107657271, D=0.2891124615, E=0.07423738247, F=0.2010916977, G=0.1989839283, H=0.1485495522
[143] A="Percent of total units of value generated from development benefits"
    B:H  =B130/B$136   <- as written in B143  fmt 0%
        values: B=0.3013628484, C=0.3190498509, D=0.40733271, E=0.4330457587, F=0.3333140477, G=0.258788618, H=0.3512427995
[145] A="Supplemental charity-level adjustments — AMF" [note]
[147] A="Risk of wastage"
[148] A="Double treatment" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[149] A="Ineffective goods" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[150] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:H  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05  fmt 0%
[151] A="Total adjustment for risk of wastage"
    B:H  =SUM(B148:B150)   <- as written in B151  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05
[153] A="Quality of monitoring and evaluation"
[154] A="Misappropriation without monitoring results" [note]
    B:H  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02  fmt 0%
[155] A="False monitoring results" [note]
    B:H  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02  fmt 0%
[156] A="Total adjustment for quality of monitoring and evaluation"
    B:H  =sum(B153:B155)   <- as written in B156  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04
[158] A="Confidence in funds being used for intended purpose"
[159] A="Change of priorities" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[160] A="Non-funding bottlenecks" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[161] A="Within-org fungibility" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[162] A="Total adjustment for confidence in funds being used for intended purpose"
    B:H  =sum(B159:B161)   <- as written in B162  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[164] A="Total adjustment factor"
    B:H  =1-sum(B151,B156,B162)   <- as written in B164  fmt 0%
        values: B=0.91, C=0.91, D=0.91, E=0.91, F=0.91, G=0.91, H=0.91
[166] A="Results after supplemental charity-level adjustments"
[168] A="Number of deaths averted"
    B:H  =B83*B164   <- as written in B168  fmt #,##0
        values: B=58.79922807, C=65.00361515, D=39.68744408, E=52.51371412, F=57.80529904, G=57.06841966, H=23.3217031
[169] A="Cost per life saved, after supplemental charity-level adjustments"
    B:H  =B15/B168   <- as written in B169  fmt "$"#,##0
        values: B=3692.822763, C=2940.402661, D=5102.677587, E=3321.615978, F=3419.035296, G=3463.182595, H=8195.662304
[171] A="Total units of value generated, after supplemental charity-level adjustments"
    B:H  =B136*B164   <- as written in B171  fmt #,##0
        values: B=9088.744372, C=10128.21442, D=6048.759722, E=9997.62251, F=8560.579061, G=7729.814772, H=3682.935262
[172] A="Units of value generated per dollar spent, after supplemental charity-level adjustments"
    B:H  =B171/B15   <- as written in B172  fmt #,##0.00
        values: B=0.04185754954, C=0.05298934725, D=0.02986861426, E=0.05731582899, F=0.04331436044, G=0.03911090368, H=0.01926858253
[173] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:H  =B172/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B173  fmt #,##0.0
        values: B=12.47790313, C=15.7963366, D=8.903953515, E=17.08607813, F=12.91218429, G=11.659117, H=5.744041608
[175] A="Supplemental intervention-level adjustments — AMF" [note]
[176] A="Outcomes included in our core model (above)"
[177]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="AMF",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A177; the stored result is all the export keeps
        values: A=Malaria child mortality
[178] A="Malaria adult mortality"
[179] A="Developmental effects"
[181] A="Supplemental intervention-level adjustments"
[182]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="AMF",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A182; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Malaria morbidity
    B:H  =iferror(if(isblank($A182),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A182)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B182  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[183] A="Short-term anemia effects"
    B:H  =iferror(if(isblank($A183),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A183)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B183  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[184] A="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)"
    B:H  =iferror(if(isblank($A184),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A184)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B184  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02
[185] A="Prevention of stillbirths"
    B:H  =iferror(if(isblank($A185),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A185)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B185  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[186] A="Investment of income increases"
    B:H  =iferror(if(isblank($A186),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A186)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B186  fmt 0%
        values: B=0.025, C=0.025, D=0.025, E=0.025, F=0.025, G=0.025, H=0.025
[187] A="Rebound effects / decreased immunity development"
    B:H  =iferror(if(isblank($A187),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A187)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B187  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04
[188] A="Effect on fertility"
    B:H  =iferror(if(isblank($A188),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A188)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B188  fmt 0%
        values: B=Not specified, C=Not specified, D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified
[189] A="Treatment costs averted from prevention"
    B:H  =iferror(if(isblank($A189),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A189)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B189  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06
[190] A="Subnational adjustments"
    B:H  =iferror(if(isblank($A190),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A190)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B190  fmt 0%
        values: B=0.024, C=0.024, D=0.024, E=0.024, F=0.024, G=0.024, H=0.024
[191] A="Marginal funding goes to lower priority areas" [note]
    B:H  entered values: B=-0.05, C=-0.15, D=-0.15, E=-0.15, F=-0.05, G=-0.05, H=0  fmt 0%
[192] A="Mosquito insecticide resistance in trials underlying our estimates"
    B:H  =iferror(if(isblank($A192),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A192)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B192  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05
[193] A="Differences in mosquito species"
    B:H  =iferror(if(isblank($A193),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A193)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B193  fmt 0%
        values: B=-0.02, C=-0.02, D=-0.02, E=-0.02, F=-0.02, G=-0.02, H=-0.02
[194] A="Adjustment for program impact being to move distributions closer together" [note]
    B,F  entered values: B=-0.4060606309, F=-0.3509953899  fmt 0%
    C:E,G:H  =iferror(if(isblank($A194),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A194)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in C194  fmt 0%
        values: C=Not specified, D=Not specified, E=Not specified, G=Not specified, H=Not specified
[196] A="Total adjustment factor"
    B:H  =1+sum(B180:B194)   <- as written in B196  fmt 0%
        values: B=0.9329393691, C=1.239, D=1.239, E=1.239, F=0.9880046101, G=1.339, H=1.389
[198] A="Results after supplemental intervention-level adjustments"
[200] A="Total units of value generated"
    B:H  =B171*B196   <- as written in B200  fmt #,##0
        values: B=8479.24744, C=12548.85767, D=7494.413296, E=12387.05429, F=8457.891577, G=10350.22198, H=5115.597078
[201] A="Units of value generated per dollar spent"
    B:H  =B200/B15   <- as written in B201  fmt #,##0.00
        values: B=0.03905055586, C=0.06565380125, D=0.03700721307, E=0.07101431212, F=0.0427947878, G=0.05236950003, H=0.02676406113
[202] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:H  =B201/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B202  fmt #,##0.0
        values: B=11.64112707, C=19.57166105, D=11.0319984, E=21.1696508, F=12.7572976, G=15.61155766, H=7.978473794
[204] A="Leverage/Funging adjustment" [note]
[208] A="Cost per net breakdown"
[209] A="AMF"
    B:H  =B7*B$16   <- as written in B209  fmt "$"#,##0.00
        values: B=2.537590326, C=2.352911544, D=2.398885469, E=2.667423736, F=2.708083191, G=2.708083191, H=2.352911544
[210] A="Other philanthropic actors"
    B:H  =B8*B$16   <- as written in B210  fmt "$"#,##0.00
        values: B=0.1710290195, C=0, D=0, E=0, F=0, G=0, H=0
[211] A="Global Fund"
    B:H  =B9*B$16   <- as written in B211  fmt "$"#,##0.00
        values: B=2.468354561, C=1.89, D=2.18, E=1.76, F=2.344338583, G=2.344338583, H=1.89
[212] A="Domestic government"
    B:H  =B10*B$16   <- as written in B212  fmt "$"#,##0.00
        values: B=0.3330260927, C=0.2543683575, D=0.279151022, E=0.2253739392, F=0.2997893693, G=0.2997893693, H=0.2543683575
[213] A="Total costs per net"
    B:H  =sum(B209:B212)   <- as written in B213  fmt "$"#,##0.00
        values: B=5.51, C=4.497279902, D=4.858036491, E=4.652797675, F=5.352211143, G=5.352211143, H=4.497279902
[215] A="Total expenditure attributable to different actors:"
[216] A="AMF"
    B:H  =B14   <- as written in B216  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000
[217] A="Other philanthropic actors"
    B:H  =B$15*B8   <- as written in B217  fmt "$"#,##0
        values: B=6739.819968, C=0, D=0, E=0, F=0, G=0, H=0
[218] A="Global Fund"
    B:H  =B$15*B9   <- as written in B218  fmt "$"#,##0
        values: B=97271.59407, C=80326.0116, D=90875.53484, E=65981.26785, F=86568.1893, G=86568.1893, H=80326.0116
[219] A="Domestic government"
    B:H  =B$15*B10   <- as written in B219  fmt "$"#,##0
        values: B=13123.71383, C=10810.79134, D=11636.69652, E=8449.124006, F=11070.16839, G=11070.16839, H=10810.79134
[220] A="Total expenditure"
    B:H  =sum(B216:B219)   <- as written in B220  fmt "$"#,##0
        values: B=217135.1279, C=191136.8029, D=202512.2314, E=174430.3919, F=197638.3577, G=197638.3577, H=191136.8029
[222] A="Upstream / downstream expenditure"
[223] A="Expenditure causally upstream of our donation" [note]
    B:H  =sum(B216:B218)   <- as written in B223  fmt "$"#,##0
        values: B=204011.414, C=180326.0116, D=190875.5348, E=165981.2679, F=186568.1893, G=186568.1893, H=180326.0116
[224] A="Expenditure causally downstream of our donation" [note]
    B:H  =B219   <- as written in B224  fmt "$"#,##0
        values: B=13123.71383, C=10810.79134, D=11636.69652, E=8449.124006, F=11070.16839, G=11070.16839, H=10810.79134
[226] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[227] A="Domestic government" [note]
    B:H  ='Value of counterfactual spendin'!$B$42   <- as written in B227  fmt 0.00000
        values: B=0.005071038557, C=0.005071038557, D=0.005071038557, E=0.005071038557, F=0.005071038557, G=0.005071038557, H=0.005071038557
[228] A="The Global Fund" [note]
    B:H  ='Value of counterfactual spendin'!$B$44   <- as written in B228  fmt #,##0.00000
        values: B=0.01766296596, C=0.01766296596, D=0.01766296596, E=0.01766296596, F=0.01766296596, G=0.01766296596, H=0.01766296596
[230] A="Probability of scenarios in absence of philanthropic funding"
[231] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[232] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note]
    B:H  entered values: B=0.25, C=0.35, D=0.6, E=0.4, F=0.2, G=0.2, H=0.4  fmt 0%
[233] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B:G  =1-sum(B231:B232)   <- as written in B233  fmt 0%
        values: B=0.75, C=0.65, D=0.4, E=0.6, F=0.8, G=0.8
    H  entered values: H=0.6  fmt 0%
[234] A="Scenario 4: Distributions would go unfunded" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[236] A="What fraction of the program would still happen?"
[237] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:H  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1  fmt 0%
[238] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note]
    B:H  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1  fmt 0%
[239] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B:H  =(B223-sum(B216:B217))/B223   <- as written in B239  fmt 0%
        values: B=0.4767948623, C=0.445448834, D=0.4760983901, E=0.3975223753, F=0.4640029451, G=0.4640029451, H=0.445448834
[240] A="Scenario 4: Distributions would go unfunded" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[242] A="Expected change in amount of funding spent on LLIN distributions by other actors in absence of philanthropic spending"
[243] A="Scenario 1: Government costs would replace philanthropic costs"
[244] A="Global Fund and/or PMI"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[245] A="Government financial costs"
    B:H  =sum(B216:B217)   <- as written in B245  fmt "$"#,##0
        values: B=106739.82, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000
[246] A="Government in-kind costs"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[248] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
[249] A="Global Fund and/or PMI"
    B:H  =sum(B216:B217)   <- as written in B249  fmt "$"#,##0
        values: B=106739.82, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000
[250] A="Government financial costs"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[251] A="Government in-kind costs"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[253] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[254] A="Global Fund and/or PMI"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[255] A="Government financial costs"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[256] A="Government in-kind costs"
    B:H  =B239*B224-B224   <- as written in B256  fmt "$"#,##0
        values: B=-6866.394503, C=-5995.136945, D=-6096.484043, E=-5090.408162, F=-5933.577653, G=-5933.577653, H=-5995.136945
[258] A="Scenario 4: Distributions would go unfunded"
[259] A="Global Fund and/or PMI"
    B:H  =-B218   <- as written in B259  fmt "$"#,##0
        values: B=-97271.59407, C=-80326.0116, D=-90875.53484, E=-65981.26785, F=-86568.1893, G=-86568.1893, H=-80326.0116
[260] A="Government financial costs"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[261] A="Government in-kind costs"
    B:H  =-B219   <- as written in B261  fmt "$"#,##0
        values: B=-13123.71383, C=-10810.79134, D=-11636.69652, E=-8449.124006, F=-11070.16839, G=-11070.16839, H=-10810.79134
[263] A="Units of value generated by changes in amount of funding spent on LLIN distributions by other actors in absence of philanthropic spending"
[264] A="Scenario 1: Government costs would replace philanthropic costs"
[265] A="Global Fund and/or PMI"
    B:H  =B244*B$201   <- as written in B265  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[266] A="Government financial costs"
    B:H  =B245*B$201   <- as written in B266  fmt #,##0
        values: B=4168.249302, C=6565.380125, D=3700.721307, E=7101.431212, F=4279.47878, G=5236.950003, H=2676.406113
[267] A="Government in-kind costs"
    B:H  =B246*B$197   <- as written in B267  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[269] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
[270] A="Global Fund and/or PMI"
    B:H  =B249*B$201   <- as written in B270  fmt #,##0
        values: B=4168.249302, C=6565.380125, D=3700.721307, E=7101.431212, F=4279.47878, G=5236.950003, H=2676.406113
[271] A="Government financial costs"
    B:H  =B250*B$201   <- as written in B271  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[272] A="Government in-kind costs"
    B:H  =B251*B$201   <- as written in B272  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[274] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[275] A="Global Fund and/or PMI"
    B:H  =B254*B$201   <- as written in B275  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[276] A="Government financial costs"
    B:H  =B255*B$201   <- as written in B276  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[277] A="Government in-kind costs"
    B:H  =B256*B$201   <- as written in B277  fmt #,##0
        values: B=-268.1365221, C=-393.6035295, D=-225.613884, E=-361.491834, F=-253.9261965, G=-310.7384951, H=-160.4542117
[279] A="Scenario 4: Distributions would go unfunded"
[280] A="Global Fund and/or PMI"
    B:H  =B259*B$201   <- as written in B280  fmt #,##0
        values: B=-3798.509818, C=-5273.708001, D=-3363.050281, E=-4685.614349, F=-3704.667291, G=-4533.532792, H=-2149.850285
[281] A="Government financial costs"
    B:H  =B260*B$201   <- as written in B281  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[282] A="Government in-kind costs"
    B:H  =B261*B$201   <- as written in B282  fmt #,##0
        values: B=-512.4883201, C=-709.7695462, D=-430.6417077, E=-600.0087293, F=-473.745507, G=-579.7391838, H=-289.3406804
[284] A="Units of value generated by changes in amount of funding spent on counterfactual programs by other actors in absence of philanthropic spending"
[285] A="Scenario 1: Government costs would replace philanthropic costs"
[286] A="Global Fund and/or PMI"
    B:H  =-B244*B228   <- as written in B286  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[287] A="Government financial costs"
    B:H  =-B245*B$227   <- as written in B287  fmt #,##0
        values: B=-541.2817426, C=-507.1038557, D=-507.1038557, E=-507.1038557, F=-507.1038557, G=-507.1038557, H=-507.1038557
[288] A="Government in-kind costs"
    B:H  =-B246*B$227   <- as written in B288  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[290] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
[291] A="Global Fund and/or PMI"
    B:H  =-B249*B$228   <- as written in B291  fmt #,##0
        values: B=-1885.341807, C=-1766.296596, D=-1766.296596, E=-1766.296596, F=-1766.296596, G=-1766.296596, H=-1766.296596
[292] A="Government financial costs"
    B:H  =-B250*B$227   <- as written in B292  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[293] A="Government in-kind costs"
    B:H  =-B251*B$227   <- as written in B293  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[295] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[296] A="Global Fund and/or PMI"
    B:H  =-B254*B$228   <- as written in B296  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[297] A="Government financial costs"
    B:H  =-B255*B$227   <- as written in B297  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[298] A="Government in-kind costs"
    B:H  =-B256*B$227   <- as written in B298  fmt #,##0
        values: B=34.81975127, C=30.4015706, D=30.91550564, E=25.81365606, F=30.08940106, G=30.08940106, H=30.4015706
[300] A="Scenario 4: Distributions would go unfunded"
[301] A="Global Fund and/or PMI"
    B:H  =-B259*B$228   <- as written in B301  fmt #,##0
        values: B=1718.104855, C=1418.795609, D=1605.131479, E=1165.424888, F=1529.050981, G=1529.050981, H=1418.795609
[302] A="Government financial costs"
    B:H  =-B260*B$227   <- as written in B302  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[303] A="Government in-kind costs"
    B:H  =-B261*B$227   <- as written in B303  fmt #,##0
        values: B=66.55085885, C=54.82193973, D=59.01013675, E=42.8458336, F=56.13725072, G=56.13725072, H=54.82193973
[305] A="Net units of value created by changes in spending by other actors in absence of philanthropic spending"
[306] A="Scenario 1: Government costs would replace philanthropic costs"
    B:H  =sum(B265:B267,B286:B288)   <- as written in B306  fmt #,##0
        values: B=3626.96756, C=6058.276269, D=3193.617452, E=6594.327356, F=3772.374924, G=4729.846148, H=2169.302257
[307] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
    B:H  =sum(B270:B272,B291:B293)   <- as written in B307  fmt #,##0
        values: B=2282.907495, C=4799.083528, D=1934.424711, E=5335.134616, F=2513.182184, G=3470.653407, H=910.109517
[308] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:H  =sum(B275:B277,B296:B298)   <- as written in B308  fmt #,##0
        values: B=-233.3167708, C=-363.2019589, D=-194.6983783, E=-335.6781779, F=-223.8367955, G=-280.649094, H=-130.0526411
[309] A="Scenario 4: Distributions would go unfunded"
    B:H  =sum(B280:B282,B301:B303)   <- as written in B309  fmt #,##0
        values: B=-2526.342424, C=-4509.859998, D=-2129.550373, E=-4077.352357, F=-2593.224566, G=-3528.083744, H=-965.5734169
[311] A="Net units of value created by philanthropic spending"
[312] A="Scenario 1: Government costs would replace philanthropic costs"
    B:H  =(sum(B$216:B$217)/B$220)*B$200-B306   <- as written in B312  fmt #,##0
        values: B=541.2817426, C=507.1038557, D=507.1038557, E=507.1038557, F=507.1038557, G=507.1038557, H=507.1038557
[313] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
    B:H  =(sum(B$216:B$217)/B$220)*B$200-B307   <- as written in B313  fmt #,##0
        values: B=1885.341807, C=1766.296596, D=1766.296596, E=1766.296596, F=1766.296596, G=1766.296596, H=1766.296596
[314] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:H  =(sum(B$216:B$217)/B$220)*B$200-B308   <- as written in B314  fmt #,##0
        values: B=4401.566073, C=6928.582083, D=3895.419686, E=7437.10939, F=4503.315575, G=5517.599097, H=2806.458754
[315] A="Scenario 4: Distributions would go unfunded"
    B:H  =(sum(B$216:B$217)/B$220)*B$200-B309   <- as written in B315  fmt #,##0
        values: B=6694.591726, C=11075.24012, D=5830.271681, E=11178.78357, F=6872.703346, G=8765.033748, H=3641.97953
[316] A="Overall"
    B:H  =sumproduct(B312:B315,B231:B234)   <- as written in B316  fmt #,##0
        values: B=3772.510006, C=5121.782163, D=2617.945832, E=5168.784272, F=3955.911779, G=4767.338597, H=2390.393891
[318] A="Results after leverage/funging"
[320] A="Total units of value generated by philanthropic spending, after accounting for leverage/funging" [note]
    B:H  =B316   <- as written in B320  fmt #,##0
        values: B=3772.510006, C=5121.782163, D=2617.945832, E=5168.784272, F=3955.911779, G=4767.338597, H=2390.393891
[321] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:H  =B320/(sum(B7:B8)*B15)   <- as written in B321  fmt #,##0.00
        values: B=0.03534304262, C=0.05121782163, D=0.02617945832, E=0.05168784272, F=0.03955911779, G=0.04767338597, H=0.02390393891
[322] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:H  =B321/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B322  fmt #,##0.0
        values: B=10.53590253, C=15.26823772, D=7.804201355, E=15.40835289, F=11.79273142, G=14.21162726, H=7.125859907
[323] A="% change in cost-effectiveness from leverage/funging"
    B:H  =(B322-B202)/B202   <- as written in B323  fmt 0%
        values: B=-0.09494136916, C=-0.219880332, D=-0.2925849815, E=-0.2721489348, F=-0.07560897413, G=-0.08967269229, H=-0.1068642837
[325] A="Cost per life saved estimates"
[326] A="Number of deaths averted, after supplemental charity-level adjustments"
    B:H  =B168   <- as written in B326  fmt #,##0
        values: B=58.79922807, C=65.00361515, D=39.68744408, E=52.51371412, F=57.80529904, G=57.06841966, H=23.3217031
[327] A="Supplemental intervention-level adjustments that impact cost per life saved"
    B:H  =sum(arrayformula(SUMIF($A$182:$A$194,filter('Supplemental intervention-level'!$C$19:$C$34,'Supplemental intervention-level'!$N$19:$N$34="Yes"),B182:B194)))   <- Google-only formula recovered from the export wrapper, as in B327; the stored result is all the export keeps  fmt 0%
        values: B=-0.4420606309, C=-0.136, D=-0.136, E=-0.136, F=-0.3869953899, G=-0.036, H=0.014
[328] A="Funging adjustment"
    B:H  =if(B323<0,B323,0)   <- as written in B328  fmt 0%
        values: B=-0.09494136916, C=-0.219880332, D=-0.2925849815, E=-0.2721489348, F=-0.07560897413, G=-0.08967269229, H=-0.1068642837
[329] A="Cost per life saved, after all adjustments"
    B:H  =B15/((B326)*(1+B327)*(1+B328))   <- as written in B329  fmt "$"#,##0
        values: B=7312.986016, C=4362.463812, D=8348.531883, E=5281.936265, F=6033.705696, G=3946.39712, H=9049.584577
```
