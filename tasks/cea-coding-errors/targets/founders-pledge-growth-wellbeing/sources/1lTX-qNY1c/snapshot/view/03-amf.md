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
[10] A="Number of people covered"
[12] A="Donation to AMF (arbitrary size)" [note]
    B:H  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000  fmt "$"#,##0
[13] A="Total spending by all contributors" [note]
    B:H  =B12/B7   <- as written in B13  fmt "$"#,##0
        values: B=217135.1279, C=191136.8029, D=202512.2314, E=174430.3919, F=197638.3577, G=197638.3577, H=191136.8029
[14] A="Cost per long-lasting insecticide-treated net (LLIN)" [note]
    B:G  entered values: B=5.51, C=4.497279902, D=4.858036491, E=4.652797675, F=5.352211143, G=5.352211143  fmt "$"#,##0.00
    H  =C14   <- as written in H14  fmt "$"#,##0.00
        values: H=4.497279902
[15] A="Number of people covered with each net" [note]
    B:H  entered values: B=1.8, C=1.8, D=1.8, E=1.8, F=1.8, G=1.8, H=1.8  fmt #,##0.0
[16] A="Cost per person covered"
    B:H  =B14/B15   <- as written in B16  fmt "$"#,##0.00
        values: B=3.061111111, C=2.498488834, D=2.698909161, E=2.584887597, F=2.973450635, G=2.973450635, H=2.498488834
[17] A="Total number of people covered"
    B:H  =B13/B16   <- as written in B17  fmt #,##0
        values: B=70933.4356, C=76500.96343, D=75034.84528, E=67480.84212, F=66467.67743, G=66467.67743, H=76500.96343
[19] A="Age distribution of net coverage"
[21] A="Percent of population under 5 years old (used for mortality effects and development effects)" [note]
    B  =13629465.1519444/87670443.7766788   <- as written in B21  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.1554624862
    C  =2143394.87689442/12643148.9336671   <- as written in C21  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.1695301454
    D  =1114855.20710404/7921526.58517355   <- as written in D21  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.1407374191
    E  =7089749.81596238/41117856.2413241   <- as written in E21  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.172425084
    F:G  =33521637.830718/214823785.7115   <- as written in F21  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.1560424872, G=0.1560424872
    H  =3332666.56158174/16398859.7420741   <- as written in H21  (pattern 6 of 6 in this row)  fmt 0%
        values: H=0.2032255056
[22] A="Percent of population ages 5-9" [note]
    B  =12763832.6557654/87670443.7766788   <- as written in B22  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.1455887766
    C  =1933404.91137462/12643148.9336671   <- as written in C22  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.1529211529
    D  =1074824.79732476/7921526.58517355   <- as written in D22  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.1356840485
    E  =6314355.69254718/41117856.2413241   <- as written in E22  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.1535672399
    F:G  =31315804.4739165/214823785.7115   <- as written in F22  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.1457743814, G=0.1457743814
    H  =2751338.52652141/16398859.7420741   <- as written in H22  (pattern 6 of 6 in this row)  fmt 0%
        values: H=0.1677762094
[23] A="Percent of population ages 10-14" [note]
    B  =11301847.5012717/87670443.7766788   <- as written in B23  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.1289128584
    C  =1636389.58910505/12643148.9336671   <- as written in C23  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.1294289577
    D  =957955.990123928/7921526.58517355   <- as written in D23  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.1209307297
    E  =5673366.42359162/41117856.2413241   <- as written in E23  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.1379781667
    F:G  =28910632.0515107/214823785.7115   <- as written in F23  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.1345783567, G=0.1345783567
    H  =2226082.47505384/16398859.7420741   <- as written in H23  (pattern 6 of 6 in this row)  fmt 0%
        values: H=0.1357461744
[24] A="Percent of population ages 5-14 (used for development effects only)" [note]
    B  =24065680.1570372/87670443.7766788   <- as written in B24  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.274501635
    C  =3569794.50047968/12643148.9336671   <- as written in C24  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.2823501107
    D  =2032780.78744869/7921526.58517355   <- as written in D24  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.2566147782
    E  =11987722.1161388/41117856.2413241   <- as written in E24  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.2915454066
    F:G  =60226436.5254272/214823785.7115   <- as written in F24  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.2803527381, G=0.2803527381
    H  =4977421.00157526/16398859.7420741   <- as written in H24  (pattern 6 of 6 in this row)  fmt 0%
        values: H=0.3035223839
[26] A="Children under 5 covered"
    B:H  =B17*B21   <- as written in B26  fmt #,##0
        values: B=11027.48825, C=12969.21945, D=10560.21047, E=11635.38987, F=10371.7817, G=10371.7817, H=15546.94697
[27] A="Children 5-14 covered"
    B:H  =B17*B24   <- as written in B27  fmt #,##0
        values: B=19471.34405, C=21600.05549, D=19255.05018, E=19673.72955, F=18634.39536, G=18634.39536, H=23219.75479
[28] A="Equivalent coverage-years for an LLIN over a 36-month distribution" [note]
    B  =2.11*(1-0.173704447529312)   <- as written in B28  fmt 0.00
        values: B=1.743483616
    C:H  entered values: C=2.11, D=2.11, E=2.11, F=2.11, G=2.11, H=2.11
[30] A="Person-years of coverage for under 5s"
    B:H  =B26*B28   <- as written in B30  fmt #,##0
        values: B=19226.24509, C=27365.05305, D=22282.04409, E=24550.67263, F=21884.4594, G=21884.4594, H=32804.0581
[31] A="Person-years of coverage for ages 5-14"
    B:H  =B27*B28   <- as written in B31  fmt #,##0
        values: B=33947.96932, C=45576.11708, D=40628.15588, E=41511.56936, F=39318.57421, G=39318.57421, H=48993.6826
[32] A="Person-years of coverage for under 15s"
    B:H  =B31+B30   <- as written in B32  fmt #,##0
        values: B=53174.21441, C=72941.17013, D=62910.19997, E=66062.24199, F=61203.03361, G=61203.03361, H=81797.74071
[34] A="Mortality reduction in children under 5"
[36] A="Relative risk reduction for mortality per protected 1-59 month-old child (summary effect from Pryce et al. 2018 meta-analysis)" [note]
    B:H  entered values: B=0.17, C=0.17, D=0.17, E=0.17, F=0.17, G=0.17, H=0.17  fmt #,##0.00
[38] A="Adjustment for counterfactual mortality if AMF distributions ceased"
[39] A="Baseline 1-59 month-old all-cause mortality before mass distribution of nets (per 1,000 child-years, GBD 2004)" [note]
    B:H  entered values: B=24.27862218, C=26.20755637, D=17.74836288, E=19.95944755, F=33.15328605, G=35.60969311, H=30.76038575  fmt 0.0
[40] A="1-59 month-old all-cause mortality (per 1,000 child-years, GBD 2019)" [note]
    B:H  entered values: B=7.741741232, C=14.60053821, D=8.279774515, E=7.305017922, F=16.74247464, G=17.65108606, H=18.39646899  fmt 0.0
[41] A="Mortality today relative to pre-nets baseline"
    B:H  =B40/B39   <- as written in B41  fmt 0%
        values: B=0.3188706993, C=0.5571117736, D=0.4665091971, E=0.3659929918, F=0.5050019661, G=0.4956820607, H=0.5980571615
[42] A="Portion of mortality difference attributed to nets" [note]
    B:H  entered values: B=0.25, C=0.25, D=0.25, E=0.25, F=0.25, G=0.25, H=0.25  fmt 0%
[43] A="Malaria-attributable deaths averted per 1,000 children per year targeted with seasonal malaria chemoprevention" [note]
    B:H  entered values: B=0, C=0, D=0.5508420623, E=0, F=1.057221444, G=0.5605257743, H=0.7486351424  fmt #,##0.0
[44] A="Counterfactual mortality with no bednet distribution (per 1,000 child-years)" [note]
    B:C,E  =B40+B39*(1-B41)*B42   <- as written in B44  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=11.87596147, C=17.50229275, E=10.46862533
    D,F:H  =D40+D39*(1-D41)*D42-D43   <- as written in D44  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: D=10.09607954, F=19.78795605, G=21.58021205, H=20.73881304
[46] A="Pre-existing net adjustment"
[47] A="Adjustment for net coverage years lost due to residual nets from previous distributions" [note]
    B:H  entered values: B=0.97, C=0.97, D=0.97, E=0.97, F=0.98, G=0.97, H=0.97  fmt 0%
[49] A="Other adjustments"
[50] A="Net use adjustment" [note]
    B:H  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9, G=0.9, H=0.9  fmt 0%
[51] A="Internal validity adjustment — Nets" [note]
    B:H  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95  fmt 0%
[52] A="External validity adjustment — Nets" [note]
    B:H  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95  fmt 0%
[53] A="Proportion of mortality attributed to malaria in areas AMF works vs. the contexts of trials in the Cochrane Pryce et al. 2018 meta-analysis" [note]
    B:H  entered values: B=1.800492625, C=1.24496224, D=0.8585181326, E=1.528406839, F=0.7435358481, G=0.7243380798, H=0.2619340751  fmt 0%
[54] A="Efficacy reduction due to insecticide resistance" [note]
    B:H  entered values: B=0.05170825737, C=0.3164877288, D=0.3290475983, E=0.1149911144, F=0.135304418, G=0.135304418, H=0.2703972828  fmt 0%
[56] A="Deaths averted per 1,000 person-years of coverage for under 5s"
    B:H  =B36*B44*B47*B50*B51*B52*B53*(1-B54)   <- as written in B56  fmt 0.00
        values: B=2.715891846, C=1.994838836, D=0.7789405687, E=1.896647556, F=1.721594261, G=1.810383742, H=0.5308510911
[58] A="Total number of under-5 deaths averted"
    B:H  =(B30/1000)*B56   <- as written in B58  fmt #,##0
        values: B=52.21640226, C=54.58887057, D=17.3563881, E=46.56397325, F=37.6761597, G=39.6192695, H=17.41407004
[60] A="Comparable valuation"
[61] A="Value assigned to averting the death of an individual under 5 from malaria"
    B:H  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A61,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B61  fmt #,##0
        values: B=116.2526158, C=116.2526158, D=116.2526158, E=116.2526158, F=116.2526158, G=116.2526158, H=116.2526158
[62] A="Total units of value from under-5 deaths averted (before accounting for leverage and funging)"
    B:H  =B58*B61   <- as written in B62  fmt #,##0
        values: B=6070.29335, C=6346.098996, D=2017.725517, E=5413.183692, F=4379.952118, G=4605.843715, H=2024.431193
[64] A="Mortality reduction in individuals 5+ years old"
[66] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
[67] A="Number of malaria deaths per year (GBD 2019)" [note]
    B:H  entered values: B=57160.15, C=11336.5, D=5436.19, E=22586.59, F=55752.71304, G=77647.60805, H=7194.2  fmt #,##0
[68] A="Number of under-5 malaria deaths per year (GBD 2019)" [note]
    B:H  entered values: B=44077.95, C=8181.1, D=1880.41, E=17385.77, F=30014.75796, G=44919.36155, H=4525.73  fmt #,##0
[69] A="Number of age 5+ malaria deaths per year"
    B:H  =B67-B68   <- as written in B69  fmt #,##0
        values: B=13082.2, C=3155.4, D=3555.78, E=5200.82, F=25737.95508, G=32728.2465, H=2668.47
[70] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
    B:H  =B69/B68   <- as written in B70  fmt 0%
        values: B=0.2967969245, C=0.3856938553, D=1.89095995, E=0.2991423446, F=0.8575099991, G=0.7285999928, H=0.5896220057
[71] A="Relative efficacy of LLINs for reducing mortality of individuals age 5+" [note]
    B:H  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8  fmt 0%
[73] A="Total number of age 5+ deaths averted"
    B:H  =B58*B70*B71   <- as written in B73  fmt #,##0
        values: B=12.39813408, C=16.84367356, D=26.25618782, E=11.1434049, F=25.84614694, G=23.09327958, H=8.214175123
[75] A="Comparable valuation"
[76] A="Value assigned to averting the death of an individual 5 or older from malaria"
    B:H  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A76,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B76  fmt #,##0
        values: B=73.19140463, C=73.19140463, D=73.19140463, E=73.19140463, F=73.19140463, G=73.19140463, H=73.19140463
[77] A="Total units of value from age 5+ deaths averted (before accounting for leverage and funging)"
    B:H  =B76*B73   <- as written in B77  fmt #,##0
        values: B=907.4368481, C=1232.812127, D=1921.727266, E=815.6014572, F=1891.715798, G=1690.22957, H=601.2070151
[79] A="Overall mortality reduction"
[81] A="Total deaths averted"
    B:H  =B73+B58   <- as written in B81  fmt #,##0
        values: B=64.61453634, C=71.43254412, D=43.61257591, E=57.70737815, F=63.52230663, G=62.71254908, H=25.62824516
[83] A="Reduction in malaria prevalence (used for estimating income increases)"
[85] A="Relative reduction in malaria prevalence"
[86] A="Reduction in malaria incidence for children under 5 (from Pryce et al. 2018 meta-analysis)" [note]
    B:H  entered values: B=0.45, C=0.45, D=0.45, E=0.45, F=0.45, G=0.45, H=0.45  fmt 0%
[87] A="Expected reduction in malaria prevalence in current day distributions" [note]
    B:H  =B86*B50*B51*B52*(1-B54)*B47   <- as written in B87  fmt 0%
        values: B=0.336214111, C=0.2423373107, D=0.237884245, E=0.313777356, F=0.309735903, G=0.3065753326, H=0.2586785458
[89] A="Baseline malaria prevalence"
[90] A="Malaria prevalence in AMF context (Age <5) (GBD 2019)" [note]
    B  =28309.33/100000   <- as written in B90  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.2830933
    C  =33757.61/100000   <- as written in C90  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.3375761
    D  =30426.94/100000   <- as written in D90  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3042694
    E  =38599.14/100000   <- as written in E90  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.3859914
    F:H  entered values: F=0.2816456063, G=0.1950922459, H=0.118  fmt 0%
[91] A="Malaria prevalence in AMF context (Age 5-9) (GBD 2019)" [note]
    B  =31278.98/100000   <- as written in B91  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3127898
    C  =37364.59/100000   <- as written in C91  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.3736459
    D  =33589.94/100000   <- as written in D91  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3358994
    E  =42709.18/100000   <- as written in E91  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.4270918
    H  entered values: H=0.118  fmt 0%
    F:G  EMPTY (no value, no formula)
[92] A="Malaria prevalence in AMF context (Age 10-14) (GBD 2019)" [note]
    B  =29161.94/100000   <- as written in B92  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.2916194
    C  =34825.88/100000   <- as written in C92  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.3482588
    D  =31313.64/100000   <- as written in D92  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3131364
    E  =39785.54/100000   <- as written in E92  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.3978554
    H  entered values: H=0.118  fmt 0%
    F:G  EMPTY (no value, no formula)
[93] A="Malaria prevalence in AMF context (Age 5-14) (GBD 2019)" [note]
    B  =30284.77/100000   <- as written in B93  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3028477
    C  =36200.85/100000   <- as written in C93  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.3620085
    D  =32517.22/100000   <- as written in D93  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3251722
    E  =41325.53/100000   <- as written in E93  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.4132553
    F:H  entered values: F=0.2954578023, G=0.211716306, H=0.118  fmt 0%
[94] A="Expected increase in malaria prevalence in the absence of an LLIN distribution" [note]
    B:H  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2  fmt 0%
[95] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Age <5)"
    B:H  =B90*(1+B94)   <- as written in B95  fmt 0%
        values: B=0.33971196, C=0.40509132, D=0.36512328, E=0.46318968, F=0.3379747275, G=0.234110695, H=0.1416
[96] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Ages 5-14)"
    B:H  =B93*(1+B94)   <- as written in B96  fmt 0%
        values: B=0.36341724, C=0.4344102, D=0.39020664, E=0.49590636, F=0.3545493627, G=0.2540595672, H=0.1416
[98] A="Absolute reduction in malaria prevalence"
[99] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age <5)"
    B:H  =B87*B95   <- as written in B99  fmt 0%
        values: B=0.1142159546, C=0.09816874106, D=0.08685707581, E=0.1453384331, F=0.1046829074, G=0.07177256419, H=0.03662888208
[100] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age 5-14)"
    B:H  =B87*B96   <- as written in B100  fmt 0%
        values: B=0.1221860043, C=0.1052737996, D=0.09282401197, E=0.1556041865, F=0.109816667, G=0.07788839632, H=0.03662888208
[102] A="Long-term income increases for children currently aged 14 and under"
[104] A="Prevalence reduction"
[105] A="Reduction in the number of people infected with malaria at a single point of time (Age<5)" [note]
    B:H  =B30*B99   <- as written in B105  fmt #,##0
        values: B=2195.943937, C=2686.392807, D=1935.353193, E=3568.156292, F=2290.928837, G=1570.703767, H=1201.575976
[106] A="Reduction in the number of people infected with malaria at a single point of time (Age 5-14)" [note]
    B:H  =B31*B100   <- as written in B106  fmt #,##0
        values: B=4147.966725, C=4797.971016, D=3771.268427, E=6459.373979, F=4317.834773, G=3062.460691, H=1794.583823
[108] A="Increase in income from prevalence reduction"
[109] A="Increase in income from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B:H  entered values: B=0.023, C=0.023, D=0.023, E=0.023, F=0.023, G=0.023, H=0.023  fmt 0.00%
[110] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B:H  entered values: B=0.52, C=0.52, D=0.52, E=0.52, F=0.52, G=0.52, H=0.52  fmt 0%
[111] A="Adjusted increase in ln(income) from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:H  =(ln(1+B109)-ln(1))*B110   <- as written in B111  fmt 0.000
        values: B=0.01182453322, C=0.01182453322, D=0.01182453322, E=0.01182453322, F=0.01182453322, G=0.01182453322, H=0.01182453322
[113] A="Duration of long term benefits"
[114] A="Average number of years between nets being distributed and the beginning of long term benefits" [note]
    B:H  entered values: B=10, C=10, D=10, E=10, F=10, G=10, H=10  fmt 0
[115] A="Discount rate"
    B:H  =index('Moral weights and discount rate'!$1:$39,match("Overall discount rate",'Moral weights and discount rate'!$A:$A,0), match("Active",'Moral weights and discount rate'!$1:$1,0))   <- as written in B115  fmt 0.0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04
[116] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B:H  =B111/(1+B115)^B114   <- as written in B116  fmt 0.000
        values: B=0.007988230959, C=0.007988230959, D=0.007988230959, E=0.007988230959, F=0.007988230959, G=0.007988230959, H=0.007988230959
[117] A="Duration of long term benefits of AMF (in years)" [note]
    B:H  entered values: B=40, C=40, D=40, E=40, F=40, G=40, H=40  fmt 0
[118] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14"
    B:H  =pv(B115,B117,-B116,,1)   <- as written in B118  fmt #,##0.00
        values: B=0.1644336191, C=0.1644336191, D=0.1644336191, E=0.1644336191, F=0.1644336191, G=0.1644336191, H=0.1644336191
[119] A="Multiplier for resource sharing within households" [note]
    B:H  entered values: B=2, C=2, D=2, E=2, F=2, G=2, H=2  fmt #,##0
[121] A="Present value of benefits from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:H  =B119*B118   <- as written in B121  fmt #,##0.00
        values: B=0.3288672381, C=0.3288672381, D=0.3288672381, E=0.3288672381, F=0.3288672381, G=0.3288672381, H=0.3288672381
[123] A="Total units of increase in units of annual ln(income) (Age<5) — Present value"
    B:H  =B105*B121   <- as written in B123  fmt #,##0
        values: B=722.1740175, C=883.4665829, D=636.4742593, E=1173.449705, F=753.4114395, G=516.5530098, H=395.1589727
[124] A="Total units of increase in units of annual ln(income) (Ages 5-14) — Present value"
    B:H  =B106*B121   <- as written in B124  fmt #,##0
        values: B=1364.130361, C=1577.895477, D=1240.246632, E=2124.276481, F=1419.994396, G=1007.142989, H=590.1798254
[126] A="Comparable valuation"
[127] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:H  =index('Moral weights and discount rate'!$A$1:$ZW$39,match($A127,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZW1,0))   <- as written in B127  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041
[128] A="Total units of value from development benefits generated, before accounting for leverage and funging"
    B:H  =B127*sum(B123:B124)   <- as written in B128  fmt #,##0
        values: B=3009.90098, C=3550.994837, D=2707.535923, E=4757.613214, F=3135.561821, G=2198.228662, H=1421.543398
[130] A="Initial results"
[132] A="Initial cost per death averted estimate"
    B:H  =B13/(B58+B73)   <- as written in B132  fmt "$"#,##0
        values: B=3360.468714, C=2675.766421, D=4643.436604, E=3022.67054, F=3111.322119, G=3151.496161, H=7458.052697
[134] A="Total units of value generated"
    B:H  =sum(B62,B77,B128)   <- as written in B134  fmt #,##0
        values: B=9987.631178, C=11129.90596, D=6646.988706, E=10986.39836, F=9407.229737, G=8494.301947, H=4047.181606
[135] A="Units of value generated per dollar spent"
    B:H  =B134/B13   <- as written in B135  fmt #,##0.00
        values: B=0.04599730719, C=0.05823005193, D=0.03282265304, E=0.06298442746, F=0.04759819828, G=0.04297901504, H=0.02117426651
[137] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:H  =B135/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B137  fmt #,##0.0
        values: B=13.71198146, C=17.35861165, D=9.784564302, E=18.77591003, F=14.18921351, G=12.81221648, H=6.312133636
[139] A="Percent of total units of value generated from mortality reduction in children under 5"
    B:H  =B62/B$134   <- as written in B139  fmt 0%
        values: B=0.6077810886, C=0.5701844219, D=0.3035548285, E=0.4927168589, F=0.4655942546, G=0.5422274537, H=0.5002076483
[140] A="Percent of total units of value generated from mortality reduction in individuals older than 5"
    B:H  =B77/B$134   <- as written in B140  fmt 0%
        values: B=0.09085606306, C=0.1107657271, D=0.2891124615, E=0.07423738247, F=0.2010916977, G=0.1989839283, H=0.1485495522
[141] A="Percent of total units of value generated from development benefits"
    B:H  =B128/B$134   <- as written in B141  fmt 0%
        values: B=0.3013628484, C=0.3190498509, D=0.40733271, E=0.4330457587, F=0.3333140477, G=0.258788618, H=0.3512427995
[143] A="Supplemental charity-level adjustments — AMF" [note]
[145] A="Risk of wastage"
[146] A="Double treatment" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[147] A="Ineffective goods" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[148] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:H  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05  fmt 0%
[149] A="Total adjustment for risk of wastage"
    B:H  =SUM(B146:B148)   <- as written in B149  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05
[151] A="Quality of monitoring and evaluation"
[152] A="Misappropriation without monitoring results" [note]
    B:H  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02  fmt 0%
[153] A="False monitoring results" [note]
    B:H  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02  fmt 0%
[154] A="Total adjustment for quality of monitoring and evaluation"
    B:H  =sum(B151:B153)   <- as written in B154  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04
[156] A="Confidence in funds being used for intended purpose"
[157] A="Change of priorities" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[158] A="Non-funding bottlenecks" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[159] A="Within-org fungibility" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[160] A="Total adjustment for confidence in funds being used for intended purpose"
    B:H  =sum(B157:B159)   <- as written in B160  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[162] A="Total adjustment factor"
    B:H  =1-sum(B149,B154,B160)   <- as written in B162  fmt 0%
        values: B=0.91, C=0.91, D=0.91, E=0.91, F=0.91, G=0.91, H=0.91
[164] A="Results after supplemental charity-level adjustments"
[166] A="Number of deaths averted"
    B:H  =B81*B162   <- as written in B166  fmt #,##0
        values: B=58.79922807, C=65.00361515, D=39.68744408, E=52.51371412, F=57.80529904, G=57.06841966, H=23.3217031
[167] A="Cost per life saved, after supplemental charity-level adjustments"
    B:H  =B13/B166   <- as written in B167  fmt "$"#,##0
        values: B=3692.822763, C=2940.402661, D=5102.677587, E=3321.615978, F=3419.035296, G=3463.182595, H=8195.662304
[169] A="Total units of value generated, after supplemental charity-level adjustments"
    B:H  =B134*B162   <- as written in B169  fmt #,##0
        values: B=9088.744372, C=10128.21442, D=6048.759722, E=9997.62251, F=8560.579061, G=7729.814772, H=3682.935262
[170] A="Units of value generated per dollar spent, after supplemental charity-level adjustments"
    B:H  =B169/B13   <- as written in B170  fmt #,##0.00
        values: B=0.04185754954, C=0.05298934725, D=0.02986861426, E=0.05731582899, F=0.04331436044, G=0.03911090368, H=0.01926858253
[171] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:H  =B170/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B171  fmt #,##0.0
        values: B=12.47790313, C=15.7963366, D=8.903953515, E=17.08607813, F=12.91218429, G=11.659117, H=5.744041608
[173] A="Supplemental intervention-level adjustments — AMF" [note]
[174] A="Outcomes included in our core model (above)"
[175]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="AMF",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A175; the stored result is all the export keeps
        values: A=Malaria child mortality
[176] A="Malaria adult mortality"
[177] A="Developmental effects"
[179] A="Supplemental intervention-level adjustments"
[180]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="AMF",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A180; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Malaria morbidity
    B:H  =iferror(if(isblank($A180),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A180)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B180  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[181] A="Short-term anemia effects"
    B:H  =iferror(if(isblank($A181),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A181)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B181  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[182] A="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)"
    B:H  =iferror(if(isblank($A182),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A182)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B182  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02
[183] A="Prevention of stillbirths"
    B:H  =iferror(if(isblank($A183),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A183)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B183  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[184] A="Investment of income increases"
    B:H  =iferror(if(isblank($A184),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A184)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B184  fmt 0%
        values: B=0.025, C=0.025, D=0.025, E=0.025, F=0.025, G=0.025, H=0.025
[185] A="Rebound effects / decreased immunity development"
    B:H  =iferror(if(isblank($A185),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A185)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B185  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04
[186] A="Effect on fertility"
    B:H  =iferror(if(isblank($A186),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A186)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B186  fmt 0%
        values: B=Not specified, C=Not specified, D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified
[187] A="Treatment costs averted from prevention"
    B:H  =iferror(if(isblank($A187),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A187)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B187  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06
[188] A="Subnational adjustments"
    B:H  =iferror(if(isblank($A188),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A188)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B188  fmt 0%
        values: B=0.024, C=0.024, D=0.024, E=0.024, F=0.024, G=0.024, H=0.024
[189] A="Marginal funding goes to lower priority areas" [note]
    B:H  entered values: B=-0.05, C=-0.15, D=-0.15, E=-0.15, F=-0.05, G=-0.05, H=0  fmt 0%
[190] A="Mosquito insecticide resistance in trials underlying our estimates"
    B:H  =iferror(if(isblank($A190),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A190)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B190  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05
[191] A="Differences in mosquito species"
    B:H  =iferror(if(isblank($A191),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A191)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B191  fmt 0%
        values: B=-0.02, C=-0.02, D=-0.02, E=-0.02, F=-0.02, G=-0.02, H=-0.02
[192] A="Adjustment for program impact being to move distributions closer together" [note]
    B,F  entered values: B=-0.4060606309, F=-0.3509953899  fmt 0%
    C:E,G:H  =iferror(if(isblank($A192),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A192)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in C192  fmt 0%
        values: C=Not specified, D=Not specified, E=Not specified, G=Not specified, H=Not specified
[194] A="Total adjustment factor"
    B:H  =1+sum(B178:B192)   <- as written in B194  fmt 0%
        values: B=0.9329393691, C=1.239, D=1.239, E=1.239, F=0.9880046101, G=1.339, H=1.389
[196] A="Results after supplemental intervention-level adjustments"
[198] A="Total units of value generated"
    B:H  =B169*B194   <- as written in B198  fmt #,##0
        values: B=8479.24744, C=12548.85767, D=7494.413296, E=12387.05429, F=8457.891577, G=10350.22198, H=5115.597078
[199] A="Units of value generated per dollar spent"
    B:H  =B198/B13   <- as written in B199  fmt #,##0.00
        values: B=0.03905055586, C=0.06565380125, D=0.03700721307, E=0.07101431212, F=0.0427947878, G=0.05236950003, H=0.02676406113
[200] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:H  =B199/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B200  fmt #,##0.0
        values: B=11.64112707, C=19.57166105, D=11.0319984, E=21.1696508, F=12.7572976, G=15.61155766, H=7.978473794
[202] A="Leverage/Funging adjustment" [note]
[204] A="Probability of scenarios in absence of philanthropic funding"
[205] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[206] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note]
    B:H  entered values: B=0.25, C=0.35, D=0.6, E=0.4, F=0.2, G=0.2, H=0.4  fmt 0%
[207] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B:G  =1-sum(B205:B206)   <- as written in B207  fmt 0%
        values: B=0.75, C=0.65, D=0.4, E=0.6, F=0.8, G=0.8
    H  entered values: H=0.6  fmt 0%
[208] A="Scenario 4: Distributions would go unfunded" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[210] A="Results after leverage/funging"
[212] A="Total units of value generated by philanthropic spending, after accounting for leverage/funging" [note]
    B:H  entered values: B=3772.510006, C=5121.782163, D=2617.945832, E=5168.784272, F=3955.911779, G=4767.338597, H=2390.393891  fmt #,##0
[213] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:H  =B212/(sum(B7:B8)*B13)   <- as written in B213  fmt #,##0.00
        values: B=0.03534304262, C=0.05121782163, D=0.02617945832, E=0.05168784272, F=0.03955911779, G=0.04767338597, H=0.02390393891
[214] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:H  =B213/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B214  fmt #,##0.0
        values: B=10.53590253, C=15.26823772, D=7.804201355, E=15.40835289, F=11.79273142, G=14.21162726, H=7.125859907
[215] A="% change in cost-effectiveness from leverage/funging"
    B:H  =(B214-B200)/B200   <- as written in B215  fmt 0%
        values: B=-0.09494136916, C=-0.219880332, D=-0.2925849815, E=-0.2721489348, F=-0.07560897413, G=-0.08967269229, H=-0.1068642837
[217] A="Cost per life saved estimates"
[218] A="Number of deaths averted, after supplemental charity-level adjustments"
    B:H  =B166   <- as written in B218  fmt #,##0
        values: B=58.79922807, C=65.00361515, D=39.68744408, E=52.51371412, F=57.80529904, G=57.06841966, H=23.3217031
[219] A="Supplemental intervention-level adjustments that impact cost per life saved"
    B:H  =sum(arrayformula(SUMIF($A$180:$A$192,filter('Supplemental intervention-level'!$C$19:$C$34,'Supplemental intervention-level'!$N$19:$N$34="Yes"),B180:B192)))   <- Google-only formula recovered from the export wrapper, as in B219; the stored result is all the export keeps  fmt 0%
        values: B=-0.4420606309, C=-0.136, D=-0.136, E=-0.136, F=-0.3869953899, G=-0.036, H=0.014
[220] A="Funging adjustment"
    B:H  =if(B215<0,B215,0)   <- as written in B220  fmt 0%
        values: B=-0.09494136916, C=-0.219880332, D=-0.2925849815, E=-0.2721489348, F=-0.07560897413, G=-0.08967269229, H=-0.1068642837
[221] A="Cost per life saved, after all adjustments"
    B:H  =B13/((B218)*(1+B219)*(1+B220))   <- as written in B221  fmt "$"#,##0
        values: B=7312.986016, C=4362.463812, D=8348.531883, E=5281.936265, F=6033.705696, G=3946.39712, H=9049.584577
```
