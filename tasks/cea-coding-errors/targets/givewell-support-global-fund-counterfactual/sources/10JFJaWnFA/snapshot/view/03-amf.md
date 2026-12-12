# AMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Long-lasting insecticide-treated net (LLIN) distributions - Against Malaria Foundation (AMF)" | B="DRC" | C="Guinea" | D="Togo" | E="Uganda" | F="Nigeria (PMI states)" [note] | G="Nigeria (Global Fund states)" [note] | H="Chad" | I="South Sudan"
[5] A="Funding allocation"
[7] A="Percentage of total costs covered by AMF" [note]
    B:G,I  entered values: B=0.460542709, C=0.52318548, D=0.4937973342, E=0.5732945901, F=0.5059746558, G=0.5059746558, I=0.4255239  fmt 0%
    H  =C7   <- as written in H7  fmt 0%
        values: H=0.52318548
[8] A="Percentage of total costs covered by other philanthropic actors" [note]
    B:G,I  entered values: B=0.03103974946, C=0, D=0, E=0, F=0, G=0, I=0  fmt 0%
    H  =C8   <- as written in H8  fmt 0%
        values: H=0
[10] A="Number of people covered"
[12] A="Donation to AMF (arbitrary size)" [note]
    B:I  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000  fmt "$"#,##0
[13] A="Total spending by all contributors" [note]
    B:I  =B12/B7   <- as written in B13  fmt "$"#,##0
        values: B=217135.1279, C=191136.8029, D=202512.2314, E=174430.3919, F=197638.3577, G=197638.3577, H=191136.8029, I=235004.4263
[14] A="Cost per long-lasting insecticide-treated net (LLIN)" [note]
    B:G,I  entered values: B=5.51, C=4.497279902, D=4.858036491, E=4.652797675, F=5.352211143, G=5.352211143, I=5.22178  fmt "$"#,##0.00
    H  =C14   <- as written in H14  fmt "$"#,##0.00
        values: H=4.497279902
[15] A="Number of people covered with each net" [note]
    B:I  entered values: B=1.8, C=1.8, D=1.8, E=1.8, F=1.8, G=1.8, H=1.8, I=1.8  fmt #,##0.0
[16] A="Cost per person covered"
    B:I  =B14/B15   <- as written in B16  fmt "$"#,##0.00
        values: B=3.061111111, C=2.498488834, D=2.698909161, E=2.584887597, F=2.973450635, G=2.973450635, H=2.498488834, I=2.900988889
[17] A="Total number of people covered"
    B:I  =B13/B16   <- as written in B17  fmt #,##0
        values: B=70933.4356, C=76500.96343, D=75034.84528, E=67480.84212, F=66467.67743, G=66467.67743, H=76500.96343, I=81008.38552
[19] A="Age distribution of net coverage"
[21] A="Percent of population under 5 years old (used for mortality effects and development effects)" [note]
    B  =13629465.1519444/87670443.7766788   <- as written in B21  (pattern 1 of 7 in this row)  fmt 0%
        values: B=0.1554624862
    C  =2143394.87689442/12643148.9336671   <- as written in C21  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.1695301454
    D  =1114855.20710404/7921526.58517355   <- as written in D21  (pattern 3 of 7 in this row)  fmt 0%
        values: D=0.1407374191
    E  =7089749.81596238/41117856.2413241   <- as written in E21  (pattern 4 of 7 in this row)  fmt 0%
        values: E=0.172425084
    F:G  =33521637.830718/214823785.7115   <- as written in F21  (pattern 5 of 7 in this row)  fmt 0%
        values: F=0.1560424872, G=0.1560424872
    H  =3332666.56158174/16398859.7420741   <- as written in H21  (pattern 6 of 7 in this row)  fmt 0%
        values: H=0.2032255056
    I  =1516375.15541563/9282963.04697691   <- as written in I21  (pattern 7 of 7 in this row)  fmt 0%
        values: I=0.1633503384
[22] A="Percent of population ages 5-9" [note]
    B  =12763832.6557654/87670443.7766788   <- as written in B22  (pattern 1 of 7 in this row)  fmt 0%
        values: B=0.1455887766
    C  =1933404.91137462/12643148.9336671   <- as written in C22  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.1529211529
    D  =1074824.79732476/7921526.58517355   <- as written in D22  (pattern 3 of 7 in this row)  fmt 0%
        values: D=0.1356840485
    E  =6314355.69254718/41117856.2413241   <- as written in E22  (pattern 4 of 7 in this row)  fmt 0%
        values: E=0.1535672399
    F:G  =31315804.4739165/214823785.7115   <- as written in F22  (pattern 5 of 7 in this row)  fmt 0%
        values: F=0.1457743814, G=0.1457743814
    H  =2751338.52652141/16398859.7420741   <- as written in H22  (pattern 6 of 7 in this row)  fmt 0%
        values: H=0.1677762094
    I  =1342387.97845529/9282963.04697691   <- as written in I22  (pattern 7 of 7 in this row)  fmt 0%
        values: I=0.1446077046
[23] A="Percent of population ages 10-14" [note]
    B  =11301847.5012717/87670443.7766788   <- as written in B23  (pattern 1 of 7 in this row)  fmt 0%
        values: B=0.1289128584
    C  =1636389.58910505/12643148.9336671   <- as written in C23  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.1294289577
    D  =957955.990123928/7921526.58517355   <- as written in D23  (pattern 3 of 7 in this row)  fmt 0%
        values: D=0.1209307297
    E  =5673366.42359162/41117856.2413241   <- as written in E23  (pattern 4 of 7 in this row)  fmt 0%
        values: E=0.1379781667
    F:G  =28910632.0515107/214823785.7115   <- as written in F23  (pattern 5 of 7 in this row)  fmt 0%
        values: F=0.1345783567, G=0.1345783567
    H  =2226082.47505384/16398859.7420741   <- as written in H23  (pattern 6 of 7 in this row)  fmt 0%
        values: H=0.1357461744
    I  =1309739.90536986/9282963.04697691   <- as written in I23  (pattern 7 of 7 in this row)  fmt 0%
        values: I=0.1410907163
[24] A="Percent of population ages 5-14 (used for development effects only)" [note]
    B  =24065680.1570372/87670443.7766788   <- as written in B24  (pattern 1 of 7 in this row)  fmt 0%
        values: B=0.274501635
    C  =3569794.50047968/12643148.9336671   <- as written in C24  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.2823501107
    D  =2032780.78744869/7921526.58517355   <- as written in D24  (pattern 3 of 7 in this row)  fmt 0%
        values: D=0.2566147782
    E  =11987722.1161388/41117856.2413241   <- as written in E24  (pattern 4 of 7 in this row)  fmt 0%
        values: E=0.2915454066
    F:G  =60226436.5254272/214823785.7115   <- as written in F24  (pattern 5 of 7 in this row)  fmt 0%
        values: F=0.2803527381, G=0.2803527381
    H  =4977421.00157526/16398859.7420741   <- as written in H24  (pattern 6 of 7 in this row)  fmt 0%
        values: H=0.3035223839
    I  =2652127.88382515/9282963.04697691   <- as written in I24  (pattern 7 of 7 in this row)  fmt 0%
        values: I=0.2856984209
[26] A="Children under 5 covered"
    B:I  =B17*B21   <- as written in B26  fmt #,##0
        values: B=11027.48825, C=12969.21945, D=10560.21047, E=11635.38987, F=10371.7817, G=10371.7817, H=15546.94697, I=13232.74719
[27] A="Children 5-14 covered"
    B:I  =B17*B24   <- as written in B27  fmt #,##0
        values: B=19471.34405, C=21600.05549, D=19255.05018, E=19673.72955, F=18634.39536, G=18634.39536, H=23219.75479, I=23143.96782
[28] A="Equivalent coverage-years for an LLIN over a 36-month distribution" [note]
    B  =2.11*(1-0.173704447529312)   <- as written in B28  fmt 0.00
        values: B=1.743483616
    C:I  entered values: C=2.11, D=2.11, E=2.11, F=2.11, G=2.11, H=2.11, I=2.11
[30] A="Person-years of coverage for under 5s"
    B:I  =B26*B28   <- as written in B30  fmt #,##0
        values: B=19226.24509, C=27365.05305, D=22282.04409, E=24550.67263, F=21884.4594, G=21884.4594, H=32804.0581, I=27921.09657
[31] A="Person-years of coverage for ages 5-14"
    B:I  =B27*B28   <- as written in B31  fmt #,##0
        values: B=33947.96932, C=45576.11708, D=40628.15588, E=41511.56936, F=39318.57421, G=39318.57421, H=48993.6826, I=48833.77211
[32] A="Person-years of coverage for under 15s"
    B:I  =B31+B30   <- as written in B32  fmt #,##0
        values: B=53174.21441, C=72941.17013, D=62910.19997, E=66062.24199, F=61203.03361, G=61203.03361, H=81797.74071, I=76754.86868
[34] A="Mortality reduction in children under 5"
[36] A="Relative risk reduction for mortality per protected 1-59 month-old child (summary effect from Pryce et al. 2018 meta-analysis)" [note]
    B:I  entered values: B=0.17, C=0.17, D=0.17, E=0.17, F=0.17, G=0.17, H=0.17, I=0.17  fmt #,##0.00
[38] A="Adjustment for counterfactual mortality if AMF distributions ceased"
[39] A="Baseline 1-59 month-old all-cause mortality before mass distribution of nets (per 1,000 child-years, GBD 2004)" [note]
    B:I  entered values: B=24.27862218, C=26.20755637, D=17.74836288, E=19.95944755, F=33.15328605, G=35.60969311, H=30.76038575, I=22.46051541  fmt 0.0
[40] A="1-59 month-old all-cause mortality (per 1,000 child-years, GBD 2019)" [note]
    B:I  entered values: B=7.741741232, C=14.60053821, D=8.279774515, E=7.305017922, F=16.74247464, G=17.65108606, H=18.39646899, I=14.17933001  fmt 0.0
[41] A="Mortality today relative to pre-nets baseline"
    B:I  =B40/B39   <- as written in B41  fmt 0%
        values: B=0.3188706993, C=0.5571117736, D=0.4665091971, E=0.3659929918, F=0.5050019661, G=0.4956820607, H=0.5980571615, I=0.6313002954
[42] A="Portion of mortality difference attributed to nets" [note]
    B:I  entered values: B=0.25, C=0.25, D=0.25, E=0.25, F=0.25, G=0.25, H=0.25, I=0.25  fmt 0%
[43] A="Malaria-attributable deaths averted per 1,000 children per year targeted with seasonal malaria chemoprevention" [note]
    B:I  entered values: B=0, C=0, D=0.5508420623, E=0, F=1.057221444, G=0.5605257743, H=0.7486351424, I=0.39662  fmt #,##0.0
[44] A="Counterfactual mortality with no bednet distribution (per 1,000 child-years)" [note]
    B:C,E  =B40+B39*(1-B41)*B42   <- as written in B44  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=11.87596147, C=17.50229275, E=10.46862533
    D,F:I  =D40+D39*(1-D41)*D42-D43   <- as written in D44  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: D=10.09607954, F=19.78795605, G=21.58021205, H=20.73881304, I=15.85300636
[46] A="Pre-existing net adjustment"
[47] A="Adjustment for net coverage years lost due to residual nets from previous distributions" [note]
    B:I  entered values: B=0.97, C=0.97, D=0.97, E=0.97, F=0.98, G=0.97, H=0.97, I=0.97  fmt 0%
[49] A="Other adjustments"
[50] A="Net use adjustment" [note]
    B:I  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9  fmt 0%
[51] A="Internal validity adjustment — Nets" [note]
    B:I  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95  fmt 0%
[52] A="External validity adjustment — Nets" [note]
    B:I  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95  fmt 0%
[53] A="Proportion of mortality attributed to malaria in areas AMF works vs. the contexts of trials in the Cochrane Pryce et al. 2018 meta-analysis" [note]
    B:I  entered values: B=1.800492625, C=1.24496224, D=0.8585181326, E=1.528406839, F=0.7435358481, G=0.7243380798, H=0.2619340751, I=0.8529528  fmt 0%
[54] A="Efficacy reduction due to insecticide resistance" [note]
    B:I  entered values: B=0.1058407, C=0.2070199, D=0.3290475983, E=0.1149911144, F=0.135304418, G=0.135304418, H=0.585957, I=0.3067736  fmt 0%
[56] A="Deaths averted per 1,000 person-years of coverage for under 5s"
    B:I  =B36*B44*B47*B50*B51*B52*B53*(1-B54)   <- as written in B56  fmt 0.00
        values: B=2.560857427, C=2.314322019, D=0.7789405687, E=1.896647556, F=1.721594261, G=1.810383742, H=0.3012532343, I=1.255515568
[58] A="Total number of under-5 deaths averted"
    B:I  =(B30/1000)*B56   <- as written in B58  fmt #,##0
        values: B=49.23567252, C=63.33154482, D=17.3563881, E=46.56397325, F=37.6761597, G=39.6192695, H=9.882328603, I=35.05537144
[60] A="Comparable valuation"
[61] A="Value assigned to averting the death of an individual under 5 from malaria"
    B:I  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A61,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B61  fmt #,##0
        values: B=116.2526158, C=116.2526158, D=116.2526158, E=116.2526158, F=116.2526158, G=116.2526158, H=116.2526158, I=116.2526158
[62] A="Total units of value from under-5 deaths averted (before accounting for leverage and funging)"
    B:I  =B58*B61   <- as written in B62  fmt #,##0
        values: B=5723.775721, C=7362.457747, D=2017.725517, E=5413.183692, F=4379.952118, G=4605.843715, H=1148.84655, I=4075.278627
[64] A="Mortality reduction in individuals 5+ years old"
[66] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
[67] A="Number of malaria deaths per year (GBD 2019)" [note]
    B:I  entered values: B=57160.15, C=11336.5, D=5436.19, E=22586.59, F=55752.71304, G=77647.60805, H=7194.2, I=5109.31  fmt #,##0
[68] A="Number of under-5 malaria deaths per year (GBD 2019)" [note]
    B:I  entered values: B=44077.95, C=8181.1, D=1880.41, E=17385.77, F=30014.75796, G=44919.36155, H=4525.73, I=4010.3  fmt #,##0
[69] A="Number of age 5+ malaria deaths per year"
    B:I  =B67-B68   <- as written in B69  fmt #,##0
        values: B=13082.2, C=3155.4, D=3555.78, E=5200.82, F=25737.95508, G=32728.2465, H=2668.47, I=1099.01
[70] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
    B:I  =B69/B68   <- as written in B70  fmt 0%
        values: B=0.2967969245, C=0.3856938553, D=1.89095995, E=0.2991423446, F=0.8575099991, G=0.7285999928, H=0.5896220057, I=0.2740468294
[71] A="Relative efficacy of LLINs for reducing mortality of individuals age 5+" [note]
    B:I  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8  fmt 0%
[73] A="Total number of age 5+ deaths averted"
    B:I  =B58*B70*B71   <- as written in B73  fmt #,##0
        values: B=11.69039695, C=19.54127015, D=26.25618782, E=11.1434049, F=25.84614694, G=23.09327958, H=4.66147073, I=7.685450717
[75] A="Comparable valuation"
[76] A="Value assigned to averting the death of an individual 5 or older from malaria"
    B:I  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A76,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B76  fmt #,##0
        values: B=73.19140463, C=73.19140463, D=73.19140463, E=73.19140463, F=73.19140463, G=73.19140463, H=73.19140463, I=73.19140463
[77] A="Total units of value from age 5+ deaths averted (before accounting for leverage and funging)"
    B:I  =B76*B73   <- as written in B77  fmt #,##0
        values: B=855.6365731, C=1430.25301, D=1921.727266, E=815.6014572, F=1891.715798, G=1690.22957, H=341.1795903, I=562.5089332
[79] A="Overall mortality reduction"
[81] A="Total deaths averted"
    B:I  =B73+B58   <- as written in B81  fmt #,##0
        values: B=60.92606947, C=82.87281497, D=43.61257591, E=57.70737815, F=63.52230663, G=62.71254908, H=14.54379933, I=42.74082215
[83] A="Reduction in malaria prevalence (used for estimating income increases)"
[85] A="Relative reduction in malaria prevalence"
[86] A="Reduction in malaria incidence for children under 5 (from Pryce et al. 2018 meta-analysis)" [note]
    B:I  entered values: B=0.45, C=0.45, D=0.45, E=0.45, F=0.45, G=0.45, H=0.45, I=0.45  fmt 0%
[87] A="Expected reduction in malaria prevalence in current day distributions" [note]
    B:I  =B86*B50*B51*B52*(1-B54)*B47   <- as written in B87  fmt 0%
        values: B=0.3170216091, C=0.2811488146, D=0.237884245, E=0.313777356, F=0.309735903, G=0.3065753326, H=0.1467977553, I=0.2457814271
[89] A="Baseline malaria prevalence"
[90] A="Malaria prevalence in AMF context (Age <5) (GBD 2019)" [note]
    B  =28309.33/100000   <- as written in B90  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.2830933
    C  =33757.61/100000   <- as written in C90  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3375761
    D  =30426.94/100000   <- as written in D90  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3042694
    E  =38599.14/100000   <- as written in E90  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.3859914
    F:H  entered values: F=0.2816456063, G=0.1950922459, H=0.118  fmt 0%
    I  =18320.81/100000   <- as written in I90  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1832081
[91] A="Malaria prevalence in AMF context (Age 5-9) (GBD 2019)" [note]
    B  =31278.98/100000   <- as written in B91  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3127898
    C  =37364.59/100000   <- as written in C91  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3736459
    D  =33589.94/100000   <- as written in D91  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3358994
    E  =42709.18/100000   <- as written in E91  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.4270918
    H  entered values: H=0.118  fmt 0%
    I  =20351.11/100000   <- as written in I91  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.2035111
    F:G  EMPTY (no value, no formula)
[92] A="Malaria prevalence in AMF context (Age 10-14) (GBD 2019)" [note]
    B  =29161.94/100000   <- as written in B92  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.2916194
    C  =34825.88/100000   <- as written in C92  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3482588
    D  =31313.64/100000   <- as written in D92  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3131364
    E  =39785.54/100000   <- as written in E92  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.3978554
    H  entered values: H=0.118  fmt 0%
    I  =18971.28/100000   <- as written in I92  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1897128
    F:G  EMPTY (no value, no formula)
[93] A="Malaria prevalence in AMF context (Age 5-14) (GBD 2019)" [note]
    B  =30284.77/100000   <- as written in B93  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3028477
    C  =36200.85/100000   <- as written in C93  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3620085
    D  =32517.22/100000   <- as written in D93  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3251722
    E  =41325.53/100000   <- as written in E93  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.4132553
    F:H  entered values: F=0.2954578023, G=0.211716306, H=0.118  fmt 0%
    I  =19669.69/100000   <- as written in I93  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1966969
[94] A="Expected increase in malaria prevalence in the absence of an LLIN distribution" [note]
    B:I  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2  fmt 0%
[95] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Age <5)"
    B:I  =B90*(1+B94)   <- as written in B95  fmt 0%
        values: B=0.33971196, C=0.40509132, D=0.36512328, E=0.46318968, F=0.3379747275, G=0.234110695, H=0.1416, I=0.21984972
[96] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Ages 5-14)"
    B:I  =B93*(1+B94)   <- as written in B96  fmt 0%
        values: B=0.36341724, C=0.4344102, D=0.39020664, E=0.49590636, F=0.3545493627, G=0.2540595672, H=0.1416, I=0.23603628
[98] A="Absolute reduction in malaria prevalence"
[99] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age <5)"
    B:I  =B87*B95   <- as written in B99  fmt 0%
        values: B=0.1076960322, C=0.1138909444, D=0.08685707581, E=0.1453384331, F=0.1046829074, G=0.07177256419, H=0.02078656215, I=0.05403497793
[100] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age 5-14)"
    B:I  =B87*B96   <- as written in B100  fmt 0%
        values: B=0.1152111182, C=0.1221339128, D=0.09282401197, E=0.1556041865, F=0.109816667, G=0.07788839632, H=0.02078656215, I=0.05801333374
[102] A="Long-term income increases for children currently aged 14 and under"
[104] A="Prevalence reduction"
[105] A="Reduction in the number of people infected with malaria at a single point of time (Age<5)" [note]
    B:I  =B30*B99   <- as written in B105  fmt #,##0
        values: B=2070.59031, C=3116.631736, D=1935.353193, E=3568.156292, F=2290.928837, G=1570.703767, H=681.8835925, I=1508.715837
[106] A="Reduction in the number of people infected with malaria at a single point of time (Age 5-14)" [note]
    B:I  =B31*B100   <- as written in B106  fmt #,##0
        values: B=3911.183507, C=5566.38951, D=3771.268427, E=6459.373979, F=4317.834773, G=3062.460691, H=1018.410228, I=2833.009919
[108] A="Increase in income from prevalence reduction"
[109] A="Increase in income from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B:I  entered values: B=0.023, C=0.023, D=0.023, E=0.023, F=0.023, G=0.023, H=0.023, I=0.023  fmt 0.00%
[110] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B:I  entered values: B=0.52, C=0.52, D=0.52, E=0.52, F=0.52, G=0.52, H=0.52, I=0.52  fmt 0%
[111] A="Adjusted increase in ln(income) from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:I  =(ln(1+B109)-ln(1))*B110   <- as written in B111  fmt 0.000
        values: B=0.01182453322, C=0.01182453322, D=0.01182453322, E=0.01182453322, F=0.01182453322, G=0.01182453322, H=0.01182453322, I=0.01182453322
[113] A="Duration of long term benefits"
[114] A="Average number of years between nets being distributed and the beginning of long term benefits" [note]
    B:I  entered values: B=10, C=10, D=10, E=10, F=10, G=10, H=10, I=10  fmt 0
[115] A="Discount rate"
    B:I  =index('Moral weights and discount rate'!$1:$39,match("Overall discount rate",'Moral weights and discount rate'!$A:$A,0), match("Active",'Moral weights and discount rate'!$1:$1,0))   <- as written in B115  fmt 0.0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04
[116] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B:I  =B111/(1+B115)^B114   <- as written in B116  fmt 0.000
        values: B=0.007988230959, C=0.007988230959, D=0.007988230959, E=0.007988230959, F=0.007988230959, G=0.007988230959, H=0.007988230959, I=0.007988230959
[117] A="Duration of long term benefits of AMF (in years)" [note]
    B:I  entered values: B=40, C=40, D=40, E=40, F=40, G=40, H=40, I=40  fmt 0
[118] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14"
    B:I  =pv(B115,B117,-B116,,1)   <- as written in B118  fmt #,##0.00
        values: B=0.1644336191, C=0.1644336191, D=0.1644336191, E=0.1644336191, F=0.1644336191, G=0.1644336191, H=0.1644336191, I=0.1644336191
[119] A="Multiplier for resource sharing within households" [note]
    B:I  entered values: B=2, C=2, D=2, E=2, F=2, G=2, H=2, I=2  fmt #,##0
[121] A="Present value of benefits from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:I  =B119*B118   <- as written in B121  fmt #,##0.00
        values: B=0.3288672381, C=0.3288672381, D=0.3288672381, E=0.3288672381, F=0.3288672381, G=0.3288672381, H=0.3288672381, I=0.3288672381
[123] A="Total units of increase in units of annual ln(income) (Age<5) — Present value"
    B:I  =B105*B121   <- as written in B123  fmt #,##0
        values: B=680.9493165, C=1024.958071, D=636.4742593, E=1173.449705, F=753.4114395, G=516.5530098, H=224.2491738, I=496.1672105
[124] A="Total units of increase in units of annual ln(income) (Ages 5-14) — Present value"
    B:I  =B106*B121   <- as written in B124  fmt #,##0
        values: B=1286.260118, C=1830.603144, D=1240.246632, E=2124.276481, F=1419.994396, G=1007.142989, H=334.9217591, I=931.6841478
[126] A="Comparable valuation"
[127] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:I  =index('Moral weights and discount rate'!$A$1:$ZW$39,match($A127,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZW1,0))   <- as written in B127  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041
[128] A="Total units of value from development benefits generated, before accounting for leverage and funging"
    B:I  =B127*sum(B123:B124)   <- as written in B128  fmt #,##0
        values: B=2838.083295, C=4119.704005, D=2707.535923, E=4757.613214, F=3135.561821, G=2198.228662, H=806.7131318, I=2059.954074
[130] A="Initial results"
[132] A="Initial cost per death averted estimate"
    B:I  =B13/(B58+B73)   <- as written in B132  fmt "$"#,##0
        values: B=3563.911635, C=2306.38724, D=4643.436604, E=3022.67054, F=3111.322119, G=3151.496161, H=13142.15072, I=5498.359986
[134] A="Total units of value generated"
    B:I  =sum(B62,B77,B128)   <- as written in B134  fmt #,##0
        values: B=9417.495589, C=12912.41476, D=6646.988706, E=10986.39836, F=9407.229737, G=8494.301947, H=2296.739272, I=6697.741634
[135] A="Units of value generated per dollar spent"
    B:I  =B134/B13   <- as written in B135  fmt #,##0.000
        values: B=0.0433715893, C=0.06755587916, D=0.03282265304, E=0.06298442746, F=0.04759819828, G=0.04297901504, H=0.01201620639, I=0.02850049141
[137] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:I  =B135/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B137  fmt #,##0.0
        values: B=12.92924444, C=20.13867809, D=9.784564302, E=18.77591003, F=14.18921351, G=12.81221648, H=3.58207924, I=8.496110614
[139] A="Percent of total units of value generated from mortality reduction in children under 5"
    B:I  =B62/B$134   <- as written in B139  fmt 0%
        values: B=0.6077810886, C=0.5701844219, D=0.3035548285, E=0.4927168589, F=0.4655942546, G=0.5422274537, H=0.5002076483, I=0.6084556332
[140] A="Percent of total units of value generated from mortality reduction in individuals older than 5"
    B:I  =B77/B$134   <- as written in B140  fmt 0%
        values: B=0.09085606306, C=0.1107657271, D=0.2891124615, E=0.07423738247, F=0.2010916977, G=0.1989839283, H=0.1485495522, I=0.08398486593
[141] A="Percent of total units of value generated from development benefits"
    B:I  =B128/B$134   <- as written in B141  fmt 0%
        values: B=0.3013628484, C=0.3190498509, D=0.40733271, E=0.4330457587, F=0.3333140477, G=0.258788618, H=0.3512427995, I=0.3075595008
[143] A="Supplemental charity-level adjustments — AMF" [note]
[145] A="Risk of wastage"
[146] A="Double treatment" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[147] A="Ineffective goods" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[148] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:I  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05  fmt 0%
[149] A="Total adjustment for risk of wastage"
    B:I  =SUM(B146:B148)   <- as written in B149  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05
[151] A="Quality of monitoring and evaluation"
[152] A="Misappropriation without monitoring results" [note]
    B:I  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02  fmt 0%
[153] A="False monitoring results" [note]
    B:I  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02  fmt 0%
[154] A="Total adjustment for quality of monitoring and evaluation"
    B:I  =sum(B151:B153)   <- as written in B154  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04
[156] A="Confidence in funds being used for intended purpose"
[157] A="Change of priorities" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[158] A="Non-funding bottlenecks" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[159] A="Within-org fungibility" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[160] A="Total adjustment for confidence in funds being used for intended purpose"
    B:I  =sum(B157:B159)   <- as written in B160  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0
[162] A="Total adjustment factor"
    B:I  =1-sum(B149,B154,B160)   <- as written in B162  fmt 0%
        values: B=0.91, C=0.91, D=0.91, E=0.91, F=0.91, G=0.91, H=0.91, I=0.91
[164] A="Results after supplemental charity-level adjustments"
[166] A="Number of deaths averted"
    B:I  =B81*B162   <- as written in B166  fmt #,##0
        values: B=55.44272321, C=75.41426162, D=39.68744408, E=52.51371412, F=57.80529904, G=57.06841966, H=13.23485739, I=38.89414816
[167] A="Cost per life saved, after supplemental charity-level adjustments"
    B:I  =B13/B166   <- as written in B167  fmt "$"#,##0
        values: B=3916.386413, C=2534.491472, D=5102.677587, E=3321.615978, F=3419.035296, G=3463.182595, H=14441.92387, I=6042.153831
[169] A="Total units of value generated, after supplemental charity-level adjustments"
    B:I  =B134*B162   <- as written in B169  fmt #,##0
        values: B=8569.920986, C=11750.29743, D=6048.759722, E=9997.62251, F=8560.579061, G=7729.814772, H=2090.032738, I=6094.944887
[170] A="Units of value generated per dollar spent, after supplemental charity-level adjustments"
    B:I  =B169/B13   <- as written in B170  fmt #,##0.000
        values: B=0.03946814626, C=0.06147585003, D=0.02986861426, E=0.05731582899, F=0.04331436044, G=0.03911090368, H=0.01093474781, I=0.02593544719
[171] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:I  =B170/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B171  fmt #,##0.0
        values: B=11.76561244, C=18.32619706, D=8.903953515, E=17.08607813, F=12.91218429, G=11.659117, H=3.259692109, I=7.731460659
[173] A="Supplemental intervention-level adjustments — AMF" [note]
[174] A="Outcomes included in our core model (above)"
[175]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="AMF",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A175; the stored result is all the export keeps
        values: A=Malaria child mortality
[176]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A176; the stored result is all the export keeps
        values: A=Malaria adult mortality
[177]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A177; the stored result is all the export keeps
        values: A=Developmental effects
[179] A="Supplemental intervention-level adjustments"
[180]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="AMF",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A180; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Malaria morbidity
    B:I  =iferror(if(isblank($A180),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A180)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B180  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09
[181]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A181; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Short-term anemia effects
    B:I  =iferror(if(isblank($A181),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A181)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B181  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09
[182]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A182; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Prevention of diseases other than malari…
    B:I  =iferror(if(isblank($A182),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A182)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B182  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02
[183]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A183; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Prevention of stillbirths
    B:I  =iferror(if(isblank($A183),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A183)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B183  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09
[184]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A184; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Investment of income increases
    B:I  =iferror(if(isblank($A184),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A184)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B184  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.025, C=0.025, D=0.025, E=0.025, F=0.025, G=0.025, H=0.025, I=0.025
[185]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A185; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Rebound effects / decreased immunity dev…
    B:I  =iferror(if(isblank($A185),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A185)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B185  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04
[186]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A186; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Effect on fertility
    B:I  =iferror(if(isblank($A186),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A186)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B186  (pattern 2 of 2 in this row)  fmt 0%
        values: B=Not specified, C=Not specified, D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified, I=Not specified
[187]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A187; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Treatment costs averted from prevention
    B:I  =iferror(if(isblank($A187),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A187)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B187  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06
[188]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A188; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Subnational adjustments
    B:I  =iferror(if(isblank($A188),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A188)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B188  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.024, C=0.024, D=0.024, E=0.024, F=0.024, G=0.024, H=0.024, I=0.024
[189]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A189; the stored result is all the export keeps
        values: A=Marginal funding goes to lower priority …
    B:I  entered values: B=-0.05, C=-0.15, D=-0.15, E=-0.15, F=-0.05, G=-0.05, H=0, I=-0.15  fmt 0%
[190]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A190; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Mosquito insecticide resistance in trial…
    B:I  =iferror(if(isblank($A190),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A190)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B190  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05
[191]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A191; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Differences in mosquito species
    B:I  =iferror(if(isblank($A191),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A191)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B191  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.02, C=-0.02, D=-0.02, E=-0.02, F=-0.02, G=-0.02, H=-0.02, I=-0.02
[192]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A192; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Adjustment for program impact being to m…
    B,F,I  entered values: B=-0.4060606309, F=-0.3509953899, I=-0.3686111  fmt 0%
    C:E,G:H  =iferror(if(isblank($A192),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A192)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in C192  (pattern 2 of 2 in this row)  fmt 0%
        values: C=Not specified, D=Not specified, E=Not specified, G=Not specified, H=Not specified
[194] A="Total adjustment factor"
    B:I  =1+sum(B178:B192)   <- as written in B194  fmt 0%
        values: B=0.9329393691, C=1.239, D=1.239, E=1.239, F=0.9880046101, G=1.339, H=1.389, I=0.8703889
[196] A="Results after supplemental intervention-level adjustments"
[198] A="Total units of value generated"
    B:I  =B169*B194   <- as written in B198  fmt #,##0
        values: B=7995.216677, C=14558.61852, D=7494.413296, E=12387.05429, F=8457.891577, G=10350.22198, H=2903.055473, I=5304.972376
[199] A="Units of value generated per dollar spent"
    B:I  =B198/B13   <- as written in B199  fmt #,##0.000
        values: B=0.03682138747, C=0.07616857819, D=0.03700721307, E=0.07101431212, F=0.0427947878, G=0.05236950003, H=0.01518836471, I=0.02257392535
[200] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:I  =B199/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B200  fmt #,##0.0
        values: B=10.97660305, C=22.70615816, D=11.0319984, E=21.1696508, F=12.7572976, G=15.61155766, H=4.527712339, I=6.729377538
[202] A="Leverage/Funging adjustment" [note]
[204] A="Probability of scenarios in absence of philanthropic funding"
[205] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[206] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note]
    B:I  entered values: B=0.25, C=0.35, D=0.6, E=0.4, F=0.2, G=0.35, H=0.4, I=0.15  fmt 0%
[207] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B:I  =1-sum(B205:B206)   <- as written in B207  fmt 0%
        values: B=0.75, C=0.65, D=0.4, E=0.6, F=0.8, G=0.65, H=0.6, I=0.85
[208] A="Scenario 4: Distributions would go unfunded" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[210] A="Results after leverage/funging"
[212] A="Total units of value generated by philanthropic spending, after accounting for leverage/funging" [note]
    B:I  entered values: B=3555.668679, C=5810.927409, D=2557.449292, E=5128.453245, F=3935.746266, G=4169.353573, H=1613.882348, I=2259.219774  fmt #,##0
[213] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:I  =B212/(sum(B7:B8)*B13)   <- as written in B213  fmt #,##0.000
        values: B=0.0333115484, C=0.05810927409, D=0.02557449292, E=0.05128453245, F=0.03935746266, G=0.04169353573, H=0.01613882348, I=0.02259219774
[214] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:I  =B213/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B214  fmt #,##0.0
        values: B=9.930305967, C=17.32260729, D=7.623858746, E=15.28812448, F=11.73261722, G=12.42900996, H=4.811047903, I=6.734824612
[215] A="% change in cost-effectiveness from leverage/funging"
    B:I  =(B214-B200)/B200   <- as written in B215  fmt 0%
        values: B=-0.09532066316, C=-0.2370965105, D=-0.3089322109, E=-0.2778282162, F=-0.08032111652, G=-0.2038584346, H=0.06257808428, I=0.0008094468228
[217] A="Cost per life saved estimates"
[218] A="Number of deaths averted, after supplemental charity-level adjustments"
    B:I  =B166   <- as written in B218  fmt #,##0
        values: B=55.44272321, C=75.41426162, D=39.68744408, E=52.51371412, F=57.80529904, G=57.06841966, H=13.23485739, I=38.89414816
[219] A="Supplemental intervention-level adjustments that impact cost per life saved"
    B:I  =sum(arrayformula(SUMIF($A$180:$A$192,filter('Supplemental intervention-level'!$C$19:$C$34,'Supplemental intervention-level'!$N$19:$N$34="Yes"),B180:B192)))   <- Google-only formula recovered from the export wrapper, as in B219; the stored result is all the export keeps  fmt 0%
        values: B=-0.4420606309, C=-0.136, D=-0.136, E=-0.136, F=-0.3869953899, G=-0.036, H=0.014, I=-0.5046111
[220] A="Funging adjustment"
    B:I  =if(B215<0,B215,0)   <- as written in B220  fmt 0%
        values: B=-0.09532066316, C=-0.2370965105, D=-0.3089322109, E=-0.2778282162, F=-0.08032111652, G=-0.2038584346, H=0, I=0
[221] A="Cost per life saved, after all adjustments"
    B:I  =B13/((B218)*(1+B219)*(1+B220))   <- as written in B221  fmt "$"#,##0
        values: B=7758.96615, C=3845.098685, D=8546.016657, E=5323.474308, F=6064.620487, G=4512.404855, H=14242.52847, I=12196.78889
```
