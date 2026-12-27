# AMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Long-lasting insecticide-treated net (LLIN) distributions - Against Malaria Foundation (AMF)" | B="DRC" | C="Guinea" | D="Togo" | E="Uganda" | F="Nigeria (PMI states)" [note] | G="Nigeria (Global Fund states)" [note] | H="Chad" | I="South Sudan"
[5] A="Funding allocation"
[7] A="Percentage of total costs covered by AMF" [note]
    B:I  entered values: B=0.5039085, C=0.6365521, D=0.6534446, E=0.5993375, F=0.6809358, G=0.6809358, H=0.6365521, I=0.4300644  fmt 0%
[8] A="Percentage of total costs covered by other philanthropic actors" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[10] A="Number of people covered"
[12] A="Costs"
[13] A="Donation to AMF (arbitrary size)" [note]
    B:I  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000  fmt "$"#,##0
[14] A="Total spending by all contributors" [note]
    B:I  =B13/B7   <- as written in B14  fmt "$"#,##0
        values: B=198448.7263, C=157096.3319, D=153035.1617, E=166850.8979, F=146856.7228, G=146856.7228, H=157096.3319, I=232523.3151
[15] A="Cost per long-lasting insecticide-treated net (LLIN) distributed" [note]
    B:I  entered values: B=5.85033, C=3.93785, D=3.66624, E=4.44504, F=4.34286, G=4.34286, H=3.93785, I=5.32824  fmt "$"#,##0.00
[17] A="Net usage"
[18] A="Number of nets distributed"
    B:I  =B14/B15   <- as written in B18  fmt #,##0
        values: B=33920.94571, C=39893.935, D=41741.71949, E=37536.42214, F=33815.67049, G=33815.67049, H=39893.935, I=43639.79759
[19] A="Proportion of distributed nets used in trials from Pryce et al. 2018 meta-analysis" [note]
    B:I  entered values: B=0.7, C=0.7, D=0.7, E=0.7, F=0.7, G=0.7, H=0.7, I=0.7  fmt 0%
[20] A="Adjustment for net usage in program contexts" [note]
    B:I  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9  fmt 0%
[21] A="Proportion of distributed nets used in program contexts"
    B:I  =B19*B20   <- as written in B21  fmt 0%
        values: B=0.63, C=0.63, D=0.63, E=0.63, F=0.63, G=0.63, H=0.63, I=0.63
[22] A="Number of nets used"
    B:I  =B18*B21   <- as written in B22  fmt #,##0
        values: B=21370.1958, C=25133.17905, D=26297.28328, E=23647.94595, F=21303.87241, G=21303.87241, H=25133.17905, I=27493.07248
[24] A="Net coverage"
[25] A="Number of people sleeping under each used net" [note]
    B:I  entered values: B=2.15114, C=1.99095, D=1.72163, E=1.76505, F=1.93645, G=1.93645, H=1.93645, I=1.93645  fmt #,##0.0
[26] A="Total number of people sleeping under distributed nets"
    B:I  =B22*B25   <- as written in B26  fmt #,##0
        values: B=45970.28299, C=50038.90283, D=45274.19181, E=41739.807, F=41253.88373, G=41253.88373, H=48669.14457, I=53238.96021
[27] A="Equivalent coverage-years for an LLIN over a 36-month distribution" [note]
    B  =2.11*(1-0.173704447529312)   <- as written in B27  fmt 0.00
        values: B=1.743483616
    C:I  entered values: C=2.11, D=2.11, E=2.11, F=2.11, G=2.11, H=2.11, I=2.11  fmt #,##0.0
[28] A="Adjustment for net coverage years lost due to residual nets from previous distributions" [note]
    B:I  entered values: B=0.97, C=0.97, D=0.97, E=0.97, F=0.98, G=0.97, H=0.97, I=0.97  fmt 0%
[29] A="Total person-years of effective coverage"
    B:I  =B26*B27*B28   <- as written in B29  fmt #,##0
        values: B=77743.98214, C=102414.6224, D=92662.68838, E=85428.86298, F=85304.78078, G=84434.32383, H=99611.1382, I=108964.1799
[31] A="Age distribution of net coverage"
[33] A="Percent of population under 5 years old (used for mortality effects and development effects)" [note]
    B  =13629465.1519444/87670443.7766788   <- as written in B33  (pattern 1 of 7 in this row)  fmt 0%
        values: B=0.1554624862
    C  =2143394.87689442/12643148.9336671   <- as written in C33  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.1695301454
    D  =1114855.20710404/7921526.58517355   <- as written in D33  (pattern 3 of 7 in this row)  fmt 0%
        values: D=0.1407374191
    E  =7089749.81596238/41117856.2413241   <- as written in E33  (pattern 4 of 7 in this row)  fmt 0%
        values: E=0.172425084
    F:G  =33521637.830718/214823785.7115   <- as written in F33  (pattern 5 of 7 in this row)  fmt 0%
        values: F=0.1560424872, G=0.1560424872
    H  =3332666.56158174/16398859.7420741   <- as written in H33  (pattern 6 of 7 in this row)  fmt 0%
        values: H=0.2032255056
    I  =1516375.15541563/9282963.04697691   <- as written in I33  (pattern 7 of 7 in this row)  fmt 0%
        values: I=0.1633503384
[34] A="Percent of population ages 5-9" [note]
    B  =12763832.6557654/87670443.7766788   <- as written in B34  (pattern 1 of 7 in this row)  fmt 0%
        values: B=0.1455887766
    C  =1933404.91137462/12643148.9336671   <- as written in C34  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.1529211529
    D  =1074824.79732476/7921526.58517355   <- as written in D34  (pattern 3 of 7 in this row)  fmt 0%
        values: D=0.1356840485
    E  =6314355.69254718/41117856.2413241   <- as written in E34  (pattern 4 of 7 in this row)  fmt 0%
        values: E=0.1535672399
    F:G  =31315804.4739165/214823785.7115   <- as written in F34  (pattern 5 of 7 in this row)  fmt 0%
        values: F=0.1457743814, G=0.1457743814
    H  =2751338.52652141/16398859.7420741   <- as written in H34  (pattern 6 of 7 in this row)  fmt 0%
        values: H=0.1677762094
    I  =1342387.97845529/9282963.04697691   <- as written in I34  (pattern 7 of 7 in this row)  fmt 0%
        values: I=0.1446077046
[35] A="Percent of population ages 10-14" [note]
    B  =11301847.5012717/87670443.7766788   <- as written in B35  (pattern 1 of 7 in this row)  fmt 0%
        values: B=0.1289128584
    C  =1636389.58910505/12643148.9336671   <- as written in C35  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.1294289577
    D  =957955.990123928/7921526.58517355   <- as written in D35  (pattern 3 of 7 in this row)  fmt 0%
        values: D=0.1209307297
    E  =5673366.42359162/41117856.2413241   <- as written in E35  (pattern 4 of 7 in this row)  fmt 0%
        values: E=0.1379781667
    F:G  =28910632.0515107/214823785.7115   <- as written in F35  (pattern 5 of 7 in this row)  fmt 0%
        values: F=0.1345783567, G=0.1345783567
    H  =2226082.47505384/16398859.7420741   <- as written in H35  (pattern 6 of 7 in this row)  fmt 0%
        values: H=0.1357461744
    I  =1309739.90536986/9282963.04697691   <- as written in I35  (pattern 7 of 7 in this row)  fmt 0%
        values: I=0.1410907163
[36] A="Percent of population ages 5-14 (used for development effects only)" [note]
    B  =24065680.1570372/87670443.7766788   <- as written in B36  (pattern 1 of 7 in this row)  fmt 0%
        values: B=0.274501635
    C  =3569794.50047968/12643148.9336671   <- as written in C36  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.2823501107
    D  =2032780.78744869/7921526.58517355   <- as written in D36  (pattern 3 of 7 in this row)  fmt 0%
        values: D=0.2566147782
    E  =11987722.1161388/41117856.2413241   <- as written in E36  (pattern 4 of 7 in this row)  fmt 0%
        values: E=0.2915454066
    F:G  =60226436.5254272/214823785.7115   <- as written in F36  (pattern 5 of 7 in this row)  fmt 0%
        values: F=0.2803527381, G=0.2803527381
    H  =4977421.00157526/16398859.7420741   <- as written in H36  (pattern 6 of 7 in this row)  fmt 0%
        values: H=0.3035223839
    I  =2652127.88382515/9282963.04697691   <- as written in I36  (pattern 7 of 7 in this row)  fmt 0%
        values: I=0.2856984209
[38] A="Person-years of coverage for under 5s"
    B:I  =B29*B33   <- as written in B38  fmt #,##0
        values: B=12086.27275, C=17362.36583, D=13041.10761, E=14730.07887, F=13311.17016, G=13175.3419, H=20243.52392, I=17799.33566
[39] A="Person-years of coverage for ages 5-14"
    B:I  =B29*B36   <- as written in B39  fmt #,##0
        values: B=21340.85021, C=28916.77997, D=23778.61522, E=24906.39259, F=23915.42886, G=23671.39387, H=30234.21012, I=31130.89412
[40] A="Person-years of coverage for under 15s"
    B:I  =B39+B38   <- as written in B40  fmt #,##0
        values: B=33427.12295, C=46279.1458, D=36819.72284, E=39636.47147, F=37226.59902, G=36846.73577, H=50477.73404, I=48930.22978
[42] A="Mortality reduction in children under 5"
[44] A="Effect of bednet distributions on mortality"
[45] A="Reduction in malaria incidence for children under 5 receiving nets (from Pryce et al. 2018 meta-analysis)" [note]
    B:I  entered values: B=0.45, C=0.45, D=0.45, E=0.45, F=0.45, G=0.45, H=0.45, I=0.45  fmt 0%
[46] A="Reduction in malaria incidence for children under 5 sleeping under nets"
    B:I  =B45/B19   <- as written in B46  fmt 0%
        values: B=0.6428571429, C=0.6428571429, D=0.6428571429, E=0.6428571429, F=0.6428571429, G=0.6428571429, H=0.6428571429, I=0.6428571429
[47] A="Internal validity adjustment — Nets" [note]
    B:I  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95  fmt 0%
[48] A="External validity adjustment — Nets" [note]
    B:I  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95  fmt 0%
[49] A="Efficacy reduction due to insecticide resistance" [note]
    B:I  entered values: B=0.0376862, C=0.2070199, D=0.3290475983, E=0.1149911144, F=0.135304418, G=0.135304418, H=0.585957, I=0.3067736  fmt 0%
[50] A="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note]
    B:I  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1  fmt 0%
[51] A="Expected reduction in malaria mortality among children treated"
    B:I  =B46*B47*B48*(1-B49)*B50   <- as written in B51  fmt 0%
        values: B=0.5583138458, C=0.4600700616, D=0.3892722059, E=0.513463191, F=0.5016778475, G=0.5016778475, H=0.2402188763, I=0.4021951024
[53] A="Counterfactual mortality in the absence of bednets"
[54] A="Annual 1-59 month malaria mortality rate in AMF countries (per 1,000 child-years, GBD 2019)" [note]
    B:I  entered values: B=3.05645, C=3.67391, D=1.63914, E=2.35048, F=2.90653, G=2.70483, H=1.31903, I=2.51618  fmt #,##0.0
[55] A="Ratio of indirect malaria deaths per direct malaria death" [note]
    B:I  entered values: B=0.75, C=0.75, D=0.75, E=0.75, F=0.75, G=0.75, H=0.75, I=0.75  fmt #,##0.00
[56] A="Malaria-attributable deaths in target population (per 1,000 child-years), 1-59-month-old children, 2019, before adjusting for SMC"
    B:I  =B54*(1+B55)   <- as written in B56  fmt #,##0.0
        values: B=5.3487875, C=6.4293425, D=2.868495, E=4.11334, F=5.0864275, G=4.7334525, H=2.3083025, I=4.403315
[57] A="Malaria-attributable deaths averted per 1,000 children per year targeted with seasonal malaria chemoprevention" [note]
    B:I  entered values: B=0, C=0, D=0.5508420623, E=0, F=1.15929, G=0.51706, H=0.7486351424, I=0.39662  fmt #,##0.0
[58] A="Malaria-attributable deaths in target population (per 1,000 child-years), 1-59-month-old children, 2019, after adjusting for SMC"
    B:I  =B56-B57   <- as written in B58  fmt #,##0.0
        values: B=5.3487875, C=6.4293425, D=2.317652938, E=4.11334, F=3.9271375, G=4.2163925, H=1.559667358, I=4.006695
[59] A="Proportion of 1-59-month-old children sleeping under a net, 2019" [note]
    B:I  entered values: B=0.591, C=0.586, D=0.795, E=0.704, F=0.4709335, G=0.5097281, H=0.313, I=0.494  fmt 0.0%
[60] A="Malaria-attributable deaths (per 1,000 person-years), 1-59 month-old-children, 2019, in absence of bed nets"
    B:I  =B58/((1-B51)*B59+(1-B59))   <- as written in B60  fmt #,##0.0
        values: B=7.982829835, C=8.802507936, D=3.356346066, E=6.441971548, F=5.141961379, G=5.665056849, H=1.686470564, I=5.000145889
[62] A="Deaths averted per 1,000 person-years of coverage for under 5s"
    B:I  =B51*B60   <- as written in B62  fmt 0.00
        values: B=4.456924425, C=4.049770368, D=1.306532237, E=3.307715267, F=2.579608116, G=2.842033526, H=0.4051220636, I=2.011034188
[64] A="Total number of under-5 deaths averted"
    B:I  =(B38/1000)*B62   <- as written in B64  fmt #,##0
        values: B=53.86760422, C=70.31359466, D=17.0386275, E=48.72290678, F=34.33760259, G=37.44476338, H=8.201098184, I=35.79507253
[66] A="Comparable valuation"
[67] A="Value assigned to averting the death of an individual under 5 from malaria"
    B:I  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A67,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B67  fmt #,##0
        values: B=116.2526158, C=116.2526158, D=116.2526158, E=116.2526158, F=116.2526158, G=116.2526158, H=116.2526158, I=116.2526158
[68] A="Total units of value from under-5 deaths averted (before accounting for leverage and funging)"
    B:I  =B64*B67   <- as written in B68  fmt #,##0
        values: B=6262.249897, C=8174.139304, D=1980.785016, E=5664.165362, F=3991.836121, G=4353.051691, H=953.3991163, I=4161.270814
[70] A="Mortality reduction in individuals 5+ years old"
[72] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
[73] A="Number of malaria deaths per year (GBD 2019)" [note]
    B:I  entered values: B=57160.15, C=11336.5, D=5436.19, E=22586.59, F=55752.71304, G=77647.60805, H=7194.2, I=5109.31  fmt #,##0
[74] A="Number of under-5 malaria deaths per year (GBD 2019)" [note]
    B:I  entered values: B=44077.95, C=8181.1, D=1880.41, E=17385.77, F=30014.75796, G=44919.36155, H=4525.73, I=4010.3  fmt #,##0
[75] A="Number of age 5+ malaria deaths per year"
    B:I  =B73-B74   <- as written in B75  fmt #,##0
        values: B=13082.2, C=3155.4, D=3555.78, E=5200.82, F=25737.95508, G=32728.2465, H=2668.47, I=1099.01
[76] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
    B:I  =B75/B74   <- as written in B76  fmt 0%
        values: B=0.2967969245, C=0.3856938553, D=1.89095995, E=0.2991423446, F=0.8575099991, G=0.7285999928, H=0.5896220057, I=0.2740468294
[77] A="Relative efficacy of LLINs for reducing mortality of individuals age 5+" [note]
    B:I  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8  fmt 0%
[79] A="Total number of age 5+ deaths averted"
    B:I  =B64*B76*B77   <- as written in B79  fmt #,##0
        values: B=12.79019141, C=21.69561713, D=25.77548977, E=11.66006765, F=23.55587005, G=21.82580347, H=3.868438369, I=7.847620908
[81] A="Comparable valuation"
[82] A="Value assigned to averting the death of an individual 5 or older from malaria"
    B:I  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A82,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B82  fmt #,##0
        values: B=73.19140463, C=73.19140463, D=73.19140463, E=73.19140463, F=73.19140463, G=73.19140463, H=73.19140463, I=73.19140463
[83] A="Total units of value from age 5+ deaths averted (before accounting for leverage and funging)"
    B:I  =B82*B79   <- as written in B83  fmt #,##0
        values: B=936.1320748, C=1587.932692, D=1886.544301, E=853.4167296, F=1724.087216, G=1597.461213, H=283.1364379, I=574.3783972
[85] A="Overall mortality reduction"
[87] A="Total deaths averted"
    B:I  =B79+B64   <- as written in B87  fmt #,##0
        values: B=66.65779563, C=92.00921178, D=42.81411727, E=60.38297443, F=57.89347264, G=59.27056685, H=12.06953655, I=43.64269344
[89] A="Reduction in malaria prevalence (used for estimating income increases)"
[91] A="Relative reduction in malaria prevalence"
[92] A="Expected reduction in malaria prevalence in current day distributions" [note]
    B:I  =B51   <- as written in B92  fmt 0%
        values: B=0.5583138458, C=0.4600700616, D=0.3892722059, E=0.513463191, F=0.5016778475, G=0.5016778475, H=0.2402188763, I=0.4021951024
[94] A="Baseline malaria prevalence"
[95] A="Malaria prevalence in AMF context (Age <5) (GBD 2019)" [note]
    B  =28309.33/100000   <- as written in B95  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.2830933
    C  =33757.61/100000   <- as written in C95  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3375761
    D  =30426.94/100000   <- as written in D95  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3042694
    E  =38599.14/100000   <- as written in E95  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.3859914
    F:H  entered values: F=0.2816456063, G=0.1950922459, H=0.118  fmt 0%
    I  =18320.81/100000   <- as written in I95  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1832081
[96] A="Malaria prevalence in AMF context (Age 5-9) (GBD 2019)" [note]
    B  =31278.98/100000   <- as written in B96  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3127898
    C  =37364.59/100000   <- as written in C96  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3736459
    D  =33589.94/100000   <- as written in D96  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3358994
    E  =42709.18/100000   <- as written in E96  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.4270918
    H  entered values: H=0.118  fmt 0%
    I  =20351.11/100000   <- as written in I96  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.2035111
    F:G  EMPTY (no value, no formula)
[97] A="Malaria prevalence in AMF context (Age 10-14) (GBD 2019)" [note]
    B  =29161.94/100000   <- as written in B97  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.2916194
    C  =34825.88/100000   <- as written in C97  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3482588
    D  =31313.64/100000   <- as written in D97  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3131364
    E  =39785.54/100000   <- as written in E97  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.3978554
    H  entered values: H=0.118  fmt 0%
    I  =18971.28/100000   <- as written in I97  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1897128
    F:G  EMPTY (no value, no formula)
[98] A="Malaria prevalence in AMF context (Age 5-14) (GBD 2019)" [note]
    B  =30284.77/100000   <- as written in B98  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3028477
    C  =36200.85/100000   <- as written in C98  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3620085
    D  =32517.22/100000   <- as written in D98  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3251722
    E  =41325.53/100000   <- as written in E98  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.4132553
    F:H  entered values: F=0.2954578023, G=0.211716306, H=0.118  fmt 0%
    I  =19669.69/100000   <- as written in I98  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.1966969
[99] A="Expected increase in malaria prevalence in the absence of an LLIN distribution" [note]
    B:I  =1/((1-B92)*B59+(1-B59)) - 1   <- as written in B99  fmt 0%
        values: B=0.4924559698, C=0.3691147945, D=0.4481659491, E=0.5661169629, F=0.3093408058, G=0.3435791021, H=0.08130144244, I=0.2479477197
[100] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Age <5)"
    B:I  =B95*(1+B99)   <- as written in B100  fmt 0%
        values: B=0.4225042856, C=0.4621804328, D=0.4406325844, E=0.6045076791, F=0.3687700851, G=0.2621218645, H=0.1275935702, I=0.2286341306
[101] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Ages 5-14)"
    B:I  =B98*(1+B99)   <- as written in B101  fmt 0%
        values: B=0.4519868578, C=0.4956311931, D=0.4709033076, E=0.6472061353, F=0.3868549569, G=0.2844576043, H=0.1275935702, I=0.2454674478
[103] A="Absolute reduction in malaria prevalence"
[104] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age <5)"
    B:I  =B92*B100   <- as written in B104  fmt 0%
        values: B=0.2358899925, C=0.2126353802, D=0.1715260181, E=0.3103924418, F=0.1850037825, G=0.1315007328, H=0.03065038405, I=0.09195552759
[105] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age 5-14)"
    B:I  =B92*B101   <- as written in B105  fmt 0%
        values: B=0.2523505208, C=0.2280250735, D=0.1833095693, E=0.3323165274, F=0.1940765621, G=0.1427060786, H=0.03065038405, I=0.09872580532
[107] A="Long-term income increases for children currently aged 14 and under"
[109] A="Prevalence reduction"
[110] A="Reduction in the number of people infected with malaria at a single point of time (Age<5)" [note]
    B:I  =B38*B104   <- as written in B110  fmt #,##0
        values: B=2851.030788, C=3691.853259, D=2236.889261, E=4572.10515, F=2462.61683, G=1732.567114, H=620.4717827, I=1636.747301
[111] A="Reduction in the number of people infected with malaria at a single point of time (Age 5-14)" [note]
    B:I  =B39*B105   <- as written in B111  fmt #,##0
        values: B=5385.374664, C=6593.75088, D=4358.847716, E=8276.805897, F=4641.424214, G=3378.051796, H=926.6901518, I=3073.422592
[113] A="Increase in income from prevalence reduction"
[114] A="Increase in income from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B:I  entered values: B=0.023, C=0.023, D=0.023, E=0.023, F=0.023, G=0.023, H=0.023, I=0.023  fmt 0.00%
[115] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B:I  entered values: B=0.52, C=0.52, D=0.52, E=0.52, F=0.52, G=0.52, H=0.52, I=0.52  fmt 0%
[116] A="Adjusted increase in ln(income) from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:I  =(ln(1+B114)-ln(1))*B115   <- as written in B116  fmt 0.000
        values: B=0.01182453322, C=0.01182453322, D=0.01182453322, E=0.01182453322, F=0.01182453322, G=0.01182453322, H=0.01182453322, I=0.01182453322
[118] A="Duration of long term benefits"
[119] A="Average number of years between nets being distributed and the beginning of long term benefits" [note]
    B:I  entered values: B=10, C=10, D=10, E=10, F=10, G=10, H=10, I=10  fmt 0
[120] A="Discount rate"
    B:I  =index('Moral weights and discount rate'!$1:$39,match("Overall discount rate",'Moral weights and discount rate'!$A:$A,0), match("Active",'Moral weights and discount rate'!$1:$1,0))   <- as written in B120  fmt 0.0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04
[121] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B:I  =B116/(1+B120)^B119   <- as written in B121  fmt 0.000
        values: B=0.007988230959, C=0.007988230959, D=0.007988230959, E=0.007988230959, F=0.007988230959, G=0.007988230959, H=0.007988230959, I=0.007988230959
[122] A="Duration of long term benefits of AMF (in years)" [note]
    B:I  entered values: B=40, C=40, D=40, E=40, F=40, G=40, H=40, I=40  fmt 0
[123] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14"
    B:I  =pv(B120,B122,-B121,,1)   <- as written in B123  fmt #,##0.00
        values: B=0.1644336191, C=0.1644336191, D=0.1644336191, E=0.1644336191, F=0.1644336191, G=0.1644336191, H=0.1644336191, I=0.1644336191
[124] A="Multiplier for resource sharing within households" [note]
    B:I  entered values: B=2, C=2, D=2, E=2, F=2, G=2, H=2, I=2  fmt #,##0
[126] A="Present value of benefits from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:I  =B124*B123   <- as written in B126  fmt #,##0.00
        values: B=0.3288672381, C=0.3288672381, D=0.3288672381, E=0.3288672381, F=0.3288672381, G=0.3288672381, H=0.3288672381, I=0.3288672381
[128] A="Total units of increase in units of annual ln(income) (Age<5) — Present value"
    B:I  =B110*B126   <- as written in B128  fmt #,##0
        values: B=937.6106211, C=1214.129585, D=735.6395932, E=1503.615593, F=809.8739953, G=569.7845616, H=204.0528415, I=538.2725644
[129] A="Total units of increase in units of annual ln(income) (Ages 5-14) — Present value"
    B:I  =B111*B126   <- as written in B129  fmt #,##0
        values: B=1771.073292, C=2168.468641, D=1433.48221, E=2721.970296, F=1526.412362, G=1110.930564, H=304.7580308, I=1010.748
[131] A="Comparable valuation"
[132] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:I  =index('Moral weights and discount rate'!$A$1:$ZW$39,match($A132,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZW1,0))   <- as written in B132  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041
[133] A="Total units of value from development benefits generated, before accounting for leverage and funging"
    B:I  =B132*sum(B128:B129)   <- as written in B133  fmt #,##0
        values: B=3907.804849, C=4880.057686, D=3129.381268, E=6096.231807, F=3370.548742, G=2424.759377, H=734.0589223, I=2234.764286
[135] A="Initial results"
[137] A="Initial cost per death averted estimate"
    B:I  =B14/(B64+B79)   <- as written in B137  fmt "$"#,##0
        values: B=2977.127048, C=1707.397867, D=3574.408897, E=2763.210979, F=2536.671512, G=2477.734406, H=13015.93738, I=5327.886453
[139] A="Total units of value generated"
    B:I  =sum(B68,B83,B133)   <- as written in B139  fmt #,##0
        values: B=11106.18682, C=14642.12968, D=6996.710586, E=12613.8139, F=9086.472079, G=8375.272281, H=1970.594476, I=6970.413497
[140] A="Units of value generated per dollar spent"
    B:I  =B139/B14   <- as written in B140  fmt #,##0.000
        values: B=0.05596501941, C=0.09320478397, D=0.0457196275, E=0.07559931688, F=0.06187304135, G=0.05703022731, H=0.01254386052, I=0.02997726698
[142] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:I  =B140/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B142  fmt #,##0.0
        values: B=16.68339639, C=27.78471932, D=13.62920403, E=22.53645908, F=18.44460138, G=17.00093913, H=3.739375051, I=8.936343326
[144] A="Percent of total units of value generated from mortality reduction in children under 5"
    B:I  =B68/B$139   <- as written in B144  fmt 0%
        values: B=0.5638523823, C=0.5582616383, D=0.2831023225, E=0.4490446274, F=0.439316391, G=0.5197504684, H=0.4838129446, I=0.5969905251
[145] A="Percent of total units of value generated from mortality reduction in individuals older than 5"
    B:I  =B83/B$139   <- as written in B145  fmt 0%
        values: B=0.08428924256, C=0.1084495716, D=0.2696330337, E=0.06765731098, F=0.1897422015, G=0.1907354363, H=0.1436807224, I=0.08240234205
[146] A="Percent of total units of value generated from development benefits"
    B:I  =B133/B$139   <- as written in B146  fmt 0%
        values: B=0.3518583752, C=0.3332887901, D=0.4472646439, E=0.4832980617, F=0.3709414075, G=0.2895140953, H=0.372506333, I=0.3206071328
[148] A="Supplemental charity-level adjustments — AMF" [note]
[150] A="Risk of wastage"
[151] A="Double treatment" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[152] A="Ineffective goods" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[153] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[154] A="Total adjustment for risk of wastage"
    B:I  =SUM(B151:B153)   <- as written in B154  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0
[156] A="Quality of monitoring and evaluation"
[157] A="Misappropriation without monitoring results" [note]
    B:I  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02  fmt 0%
[158] A="False monitoring results" [note]
    B:I  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02  fmt 0%
[159] A="Total adjustment for quality of monitoring and evaluation"
    B:I  =sum(B156:B158)   <- as written in B159  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04
[161] A="Confidence in funds being used for intended purpose"
[162] A="Change of priorities" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[163] A="Non-funding bottlenecks" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[164] A="Within-org fungibility" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[165] A="Total adjustment for confidence in funds being used for intended purpose"
    B:I  =sum(B162:B164)   <- as written in B165  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0
[167] A="Total adjustment factor"
    B:I  =1-sum(B154,B159,B165)   <- as written in B167  fmt 0%
        values: B=0.96, C=0.96, D=0.96, E=0.96, F=0.96, G=0.96, H=0.96, I=0.96
[169] A="Results after supplemental charity-level adjustments"
[171] A="Number of deaths averted"
    B:I  =B87*B167   <- as written in B171  fmt #,##0
        values: B=63.9914838, C=88.32884331, D=41.10155258, E=57.96765545, F=55.57773374, G=56.89974417, H=11.58675509, I=41.8969857
[172] A="Cost per life saved, after supplemental charity-level adjustments"
    B:I  =B14/B171   <- as written in B172  fmt "$"#,##0
        values: B=3101.174008, C=1778.539445, D=3723.342601, E=2878.344769, F=2642.366158, G=2580.97334, H=13558.2681, I=5549.881721
[174] A="Total units of value generated, after supplemental charity-level adjustments"
    B:I  =B139*B167   <- as written in B174  fmt #,##0
        values: B=10661.93935, C=14056.44449, D=6716.842162, E=12109.26134, F=8723.013196, G=8040.26139, H=1891.770697, I=6691.596957
[175] A="Units of value generated per dollar spent, after supplemental charity-level adjustments"
    B:I  =B174/B14   <- as written in B175  fmt #,##0.000
        values: B=0.05372641864, C=0.08947659261, D=0.0438908424, E=0.0725753442, F=0.05939811969, G=0.05474901822, H=0.0120421061, I=0.0287781763
[176] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:I  =B175/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B176  fmt #,##0.0
        values: B=16.01606053, C=26.67333055, D=13.08403587, E=21.63500072, F=17.70681733, G=16.32090156, H=3.589800049, I=8.578889593
[178] A="Supplemental intervention-level adjustments — AMF" [note]
[179] A="Outcomes included in our core model (above)"
[180]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="AMF",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A180; the stored result is all the export keeps
        values: A=Malaria child mortality
[181] A="Malaria adult mortality"
[182] A="Developmental effects"
[184] A="Supplemental intervention-level adjustments"
[185]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="AMF",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A185; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Malaria morbidity
    B:I  =iferror(if(isblank($A185),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A185)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B185  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09
[186] A="Short-term anemia effects"
    B:I  =iferror(if(isblank($A186),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A186)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B186  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09
[187] A="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)"
    B:I  =iferror(if(isblank($A187),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A187)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B187  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02
[188] A="Prevention of stillbirths"
    B:I  =iferror(if(isblank($A188),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A188)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B188  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09
[189] A="Investment of income increases"
    B:I  =iferror(if(isblank($A189),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A189)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B189  fmt 0%
        values: B=0.025, C=0.025, D=0.025, E=0.025, F=0.025, G=0.025, H=0.025, I=0.025
[190] A="Rebound effects / decreased immunity development"
    B:I  =iferror(if(isblank($A190),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A190)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B190  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04
[191] A="Effect on fertility"
    B:I  =iferror(if(isblank($A191),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A191)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B191  fmt 0%
        values: B=Not specified, C=Not specified, D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified, I=Not specified
[192] A="Treatment costs averted from prevention"
    B:I  =iferror(if(isblank($A192),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A192)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B192  fmt 0%
        values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2
[193] A="Subnational adjustments"
    B:I  =iferror(if(isblank($A193),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A193)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B193  fmt 0%
        values: B=0.024, C=0.024, D=0.024, E=0.024, F=0.024, G=0.024, H=0.024, I=0.024
[194] A="Marginal funding goes to lower priority areas" [note]
    B:I  entered values: B=-0.05, C=-0.15, D=-0.15, E=-0.15, F=-0.05, G=-0.05, H=0, I=-0.15  fmt 0%
[195] A="Mosquito insecticide resistance in trials underlying our estimates"
    B:I  =iferror(if(isblank($A195),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A195)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B195  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05
[196] A="Differences in mosquito species"
    B:I  =iferror(if(isblank($A196),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A196)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in B196  fmt 0%
        values: B=-0.02, C=-0.02, D=-0.02, E=-0.02, F=-0.02, G=-0.02, H=-0.02, I=-0.02
[197] A="Adjustment for program impact being to move distributions closer together" [note]
    B,F,I  entered values: B=-0.2974486, F=-0.3509953899, I=-0.3686111  fmt 0%
    C:E,G:H  =iferror(if(isblank($A197),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A197)*('Supplemental intervention-level'!$A:$A="AMF"),0))),"Not specified")   <- as written in C197  fmt 0%
        values: C=Not specified, D=Not specified, E=Not specified, G=Not specified, H=Not specified
[199] A="Total adjustment factor"
    B:I  =1+sum(B183:B197)   <- as written in B199  fmt 0%
        values: B=1.1815514, C=1.379, D=1.379, E=1.379, F=1.12800461, G=1.479, H=1.529, I=1.0103889
[201] A="Results after supplemental intervention-level adjustments"
[203] A="Total units of value generated"
    B:I  =B174*B199   <- as written in B203  fmt #,##0
        values: B=12597.62936, C=19383.83696, D=9262.525342, E=16698.67139, F=9839.599099, G=11891.5466, H=2892.517396, I=6761.115289
[204] A="Units of value generated per dollar spent"
    B:I  =B203/B14   <- as written in B204  fmt #,##0.000
        values: B=0.06348052516, C=0.1233882212, D=0.06052547167, E=0.1000813997, F=0.06700135284, G=0.08097379794, H=0.01841238023, I=0.0290771499
[205] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:I  =B204/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B205  fmt #,##0.0
        values: B=18.92379874, C=36.78252283, D=18.04288547, E=29.83466599, F=19.97337158, G=24.13861341, H=5.488804275, I=8.668014819
[207] A="Leverage/Funging adjustment" [note]
[209] A="Probability of scenarios in absence of philanthropic funding"
[210] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[211] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note]
    B:I  entered values: B=0.15, C=0.35, D=0.6, E=0.4, F=0.2, G=0.35, H=0.4, I=0.15  fmt 0%
[212] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B:I  =1-sum(B210:B211)   <- as written in B212  fmt 0%
        values: B=0.85, C=0.65, D=0.4, E=0.6, F=0.8, G=0.65, H=0.6, I=0.85
[213] A="Scenario 4: Distributions would go unfunded" [note]
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[215] A="Results after leverage/funging"
[217] A="Total units of value generated by philanthropic spending, after accounting for leverage/funging" [note]
    B:I  entered values: B=6007.664989, C=9123.970697, D=3803.901549, E=7131.047285, F=5989.307038, G=6214.019146, H=2000.958427, I=2931.581836  fmt #,##0
[218] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:I  =B217/(sum(B7:B8)*B14)   <- as written in B218  fmt #,##0.000
        values: B=0.06007664989, C=0.09123970697, D=0.03803901549, E=0.07131047285, F=0.05989307038, G=0.06214019146, H=0.02000958427, I=0.02931581836
[219] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:I  =B218/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B219  fmt #,##0.0
        values: B=17.9090899, C=27.198922, D=11.33958284, E=21.2579375, F=17.85436411, G=18.5242399, H=5.964937197, I=8.739162843
[220] A="% change in cost-effectiveness from leverage/funging"
    B:I  =(B219-B205)/B205   <- as written in B220  fmt 0%
        values: B=-0.05362077994, C=-0.2605476757, D=-0.3715205443, E=-0.2874752642, F=-0.106091626, G=-0.2325888987, H=0.08674620149, I=0.008208110637
[222] A="Cost per life saved estimates"
[223] A="Number of deaths averted, after supplemental charity-level adjustments"
    B:I  =B171   <- as written in B223  fmt #,##0
        values: B=63.9914838, C=88.32884331, D=41.10155258, E=57.96765545, F=55.57773374, G=56.89974417, H=11.58675509, I=41.8969857
[224] A="Supplemental intervention-level adjustments that impact cost per life saved"
    B:I  =SUMIF('Supplemental intervention-level'!$N22:$N35,"Yes",B185:B198)   <- as written in B224  fmt 0%
        values: B=-0.3334486, C=-0.136, D=-0.136, E=-0.136, F=-0.3869953899, G=-0.036, H=0.014, I=-0.5046111
[225] A="Funging adjustment"
    B:I  =if(B220<0,B220,0)   <- as written in B225  fmt 0%
        values: B=-0.05362077994, C=-0.2605476757, D=-0.3715205443, E=-0.2874752642, F=-0.106091626, G=-0.2325888987, H=0, I=0
[226] A="Cost per life saved, after all adjustments" [note]
    B:I  =B14/((B223)*(1+B224)*(1+B225))   <- as written in B226  fmt "$"#,##0
        values: B=4916.174555, C=2783.809936, D=6856.905611, E=4675.511445, F=4822.100441, G=3488.818746, H=13371.07308, I=11203.08049
```
