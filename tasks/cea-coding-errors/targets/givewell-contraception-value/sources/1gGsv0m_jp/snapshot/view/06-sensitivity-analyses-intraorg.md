# Sensitivity Analyses - intraorg

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="See cell note for explanation of this sheet's utility" [note]
[2] B="Whole 5-year Grant Period"
[3] B="Philippines" | C="Chad" | D="Cote d'Ivoire" | E="Total - 3 countries"
[4] A="Grant amount, including overhead costs but excluding enhanced M&E"
    B  ='Children treated by country'!Y6   <- as written in B4  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=2352110.52
    C  ='Children treated by country'!Y8   <- as written in C4  (pattern 2 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: C=1300663.968
    D  ='Children treated by country'!Y10   <- as written in D4  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=1557806.5
    E  ='Children treated by country'!Y15   <- as written in E4  (pattern 4 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=5210580.988
[5] A="Targeted number of infant clubfoot cases treated"
    B  ='Children treated by country'!$G$4   <- as written in B5  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=7402
    C  ='Children treated by country'!$G$10   <- as written in C5  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=2365.8
    D  ='Children treated by country'!$G$16   <- as written in D5  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=3278.95
    E  ='Children treated by country'!$G$22   <- as written in E5  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=13046.75
[6] A="Adjustment for optimism in targets" [note]
    B:E  entered values: B=0.75, C=0.75, D=0.75, E=0.75  fmt 0%
[7] A="Adjusted number of infant clubfoot cases treated"
    B:E  =product(B5:B6)   <- as written in B7  fmt #,##0
        values: B=5551.5, C=1774.35, D=2459.2125, E=9785.0625
[8] A="Intuition check: Average cost per infant treated"
    B:E  =B4/B7   <- as written in B8  fmt "$"#,##0
        values: B=423.6891867, C=733.0368687, D=633.4574584, E=532.503598
[10] A="Government costs"
[11] A="Government costs as a portion of NGO costs"
    B:E  entered values: B=0.2, C=0.2, D=0.2, E=0.2  fmt 0%
[12] A="Government costs per infant treated"
    B:E  =B8*B11   <- as written in B12  fmt "$"#,##0
        values: B=84.73783734, C=146.6073737, D=126.6914917, E=106.5007196
[13] A="Total NGO costs"
    B:E  =B4   <- as written in B13  fmt "$"#,##0
        values: B=2352110.52, C=1300663.968, D=1557806.5, E=5210580.988
[14] A="Total Government costs"
    B:E  =B12*B7   <- as written in B14  fmt "$"#,##0
        values: B=470422.104, C=260132.7936, D=311561.3, E=1042116.198
[15] A="Total costs to treat clubfoot cases"
    B:E  =sum(B13:B14)   <- as written in B15  fmt "$"#,##0
        values: B=2822532.624, C=1560796.762, D=1869367.8, E=6252697.186
[17] A="Prevalence of bilateral clubfoot among treated cases" [note]
    B:E  entered values: B=0.5, C=0.5, D=0.5, E=0.5  fmt 0%
[18] A="Percent of treated children who would have counterfactually been treated without NGO support" [note]
    B:D  entered values: B=0.15, C=0, D=0  fmt 0%
    E  =AVERAGE.WEIGHTED(B18:D18,B7:D7)   <- Google-only formula recovered from the export wrapper, as in E18; the stored result is all the export keeps  fmt 0%
        values: E=0.08510165367
[19] A="Marginal number of bilateral cases treated as a result of NGO support"
    B:E  =B7*B17*(1-B18)   <- as written in B19  fmt #,##0
        values: B=2359.3875, C=887.175, D=1229.60625, E=4476.16875
[20] A="Marginal number of unilateral cases treated as a result of NGO support"
    B:E  =B7*(1-B17)*(1-B18)   <- as written in B20  fmt #,##0
        values: B=2359.3875, C=887.175, D=1229.60625, E=4476.16875
[22] A="Counterfactual burden of disability"
[23] A="Bilateral clubfoot disability weight" [note]
    B:E  entered values: B=0.237, C=0.237, D=0.237, E=0.237
[24] A="Unilateral clubfoot disability weight as percent of bilateral"
    B:E  entered values: B=0.75, C=0.75, D=0.75, E=0.75  fmt 0%
[25] A="Unilateral clubfoot disability weight"
    B:E  =B24*B23   <- as written in B25  fmt 0.000
        values: B=0.17775, C=0.17775, D=0.17775, E=0.17775
[26] A="Intuition check: Disability weight of severe osteoarthritis of the hip" [note]
    B:E  entered values: B=0.165, C=0.165, D=0.165, E=0.165
[27] A="Life expectancy at birth, low SDI countries, 2019" [note]
    B:E  entered values: B=66, C=66, D=66, E=66
[28] A="Expected years of clubfoot disability averted per successful treatment"
    B:E  =B27-4   <- as written in B28
        values: B=62, C=62, D=62, E=62
[30] A="Adjustments for partial efficacy and relapse"
[31] A=""Initial correction" rates in programmatic settings" [note]
    B:E  ='Initial Correction'!$B$14   <- as written in B31  fmt 0%
        values: B=0.7804166667, C=0.7804166667, D=0.7804166667, E=0.7804166667
[32] A="Percent of treated patients experiencing relapse"
    B:E  entered values: B=0.47, C=0.47, D=0.47, E=0.47  fmt 0%
[33] A="Years after completion of treatment at which patients experience relapse"
    B:E  =14.5/2   <- as written in B33
        values: B=7.25, C=7.25, D=7.25, E=7.25
[34] A="Years lived post-relapse"
    B:E  =B28-B33   <- as written in B34  fmt 0
        values: B=54.75, C=54.75, D=54.75, E=54.75
[35] A="Percent of disability-adjusted life years (DALYs) averted for relapsed foot without further intervention"
    B:E  entered values: B=0.05, C=0.05, D=0.05, E=0.05  fmt 0%
[37] A="Disability-adjusted life years (DALYs) averted"
[38] A="DALYs averted by treating one bilateral case of clubfoot, without relapse"
    B:E  =B28*B23*B31   <- as written in B38  fmt 0.0
        values: B=11.4674425, C=11.4674425, D=11.4674425, E=11.4674425
[39] A="DALYs averted by treating one unilateral case of clubfoot, without relapse"
    B:E  =B28*B25*B31   <- as written in B39  fmt 0.0
        values: B=8.600581875, C=8.600581875, D=8.600581875, E=8.600581875
[40] A="DALYs averted by treating one bilateral case of clubfoot, with relapse"
    B:E  =B23*B31*(B33+B35*B34)   <- as written in B40  fmt 0.0
        values: B=1.847275516, C=1.847275516, D=1.847275516, E=1.847275516
[41] A="DALYs averted by treating one unilateral case of clubfoot, with relapse"
    B:E  =B25*B31*(B33+B34*B35)   <- as written in B41  fmt 0.0
        values: B=1.385456637, C=1.385456637, D=1.385456637, E=1.385456637
[43] A="Total DALYs averted by treating bilateral cases without relapse"
    B:E  =B38*B19*(1-B$32)   <- as written in B43  fmt #,##0
        values: B=14339.75446, C=5392.022999, D=7473.232654, E=27205.01011
[44] A="Total DALYs averted by treating unilateral cases without relapse"
    B:E  =B39*B20*(1-B$32)   <- as written in B44  fmt #,##0
        values: B=10754.81585, C=4044.017249, D=5604.92449, E=20403.75758
[45] A="Total DALYs averted by treating bilateral cases with relapse"
    B:E  =B40*B19*B$32   <- as written in B45  fmt #,##0
        values: B=2048.466217, C=770.2626281, D=1067.568114, E=3886.29696
[46] A="Total DALYs averted by treating unilateral cases with relapse"
    B:E  =B41*B20*B$32   <- as written in B46  fmt #,##0
        values: B=1536.349663, C=577.6969711, D=800.6760856, E=2914.72272
[48] A="Total DALYs averted with grant"
    B:E  =SUM(B43:B46)   <- as written in B48  fmt #,##0
        values: B=28679.38619, C=10783.99985, D=14946.40134, E=54409.78738
[49] A="Value of averting one year of life lived with disease/disability (YLD)"
    B:E  entered values: B=2.3, C=2.3, D=2.3, E=2.3
[50] A="Total units of value from DALYs averted with grant"
    B:E  =B48*B49   <- as written in B50  fmt #,##0
        values: B=65962.58823, C=24803.19965, D=34376.72309, E=125142.511
[51] A="Income effects from treatment" [note]
[52] A="Increase in adult income from treating bilateral clubfoot case without relapse"
    B:E  entered values: B=0.25, C=0.25, D=0.25, E=0.25  fmt 0%
[53] A="Increase in adult income from treating unilateral clubfoot case without relapse"
    B:E  entered values: B=0.15, C=0.15, D=0.15, E=0.15  fmt 0%
[54] A="Treatment effect of treating bilateral case on ln(income)"
    B:E  =ln(1+B52)-ln(1)   <- as written in B54  fmt #,##0.000
        values: B=0.2231435513, C=0.2231435513, D=0.2231435513, E=0.2231435513
[55] A="Treatment effect of treating unilateral case on ln(income)"
    B:E  =ln(1+B53)-ln(1)   <- as written in B55  fmt #,##0.000
        values: B=0.1397619424, C=0.1397619424, D=0.1397619424, E=0.1397619424
[56] A="Discount rate"
    B:E  entered values: B=0.04, C=0.04, D=0.04, E=0.04  fmt 0%
[57] A="Average number of years between treatment and the beginning of long-term benefits" [note]
    B:E  =16-1   <- as written in B57  fmt #,##0
        values: B=15, C=15, D=15, E=15
[58] A="Benefit on one year's income for bilateral treatment (discounted back because of delay between treatment and working for income)"
    B:E  =B54/(1+B56)^B57   <- as written in B58  fmt 0.000
        values: B=0.1239036931, C=0.1239036931, D=0.1239036931, E=0.1239036931
[59] A="Benefit on one year's income for unilateral treatment (discounted back because of delay between treatment and working for income)"
    B:E  =B55/(1+B56)^B57   <- as written in B59  fmt 0.000
        values: B=0.07760484543, C=0.07760484543, D=0.07760484543, E=0.07760484543
[60] A="Duration of long-term income benefits of treatment (in years)" [note]
    B:E  =B27-16   <- as written in B60  fmt #,##0
        values: B=50, C=50, D=50, E=50
[62] A="Present value of lifetime benefits from bilateral treatment (in terms of increases in ln(income))"
    B:E  =pv(B56,B60,-B58,,1)   <- as written in B62  fmt 0.000
        values: B=2.768190889, C=2.768190889, D=2.768190889, E=2.768190889
[63] A="Present value of lifetime benefits from unilateral treatment (in terms of increases in ln(income))"
    B:E  =pv(B56,B60,-B59,,1)   <- as written in B63  fmt #,##0.00
        values: B=1.733806481, C=1.733806481, D=1.733806481, E=1.733806481
[64] A="Multiplier for resource sharing within households" [note]
    B:E  entered values: B=2, C=2, D=2, E=2  fmt #,##0
[65] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:E  entered values: B=1.44, C=1.44, D=1.44, E=1.44
[67] A="Units of value from increased consumption from treating bilateral cases without relapse"
    B:E  =B65*B64*B62*B19*(1-B32)   <- as written in B67  fmt #,##0
        values: B=9969.277076, C=3748.63959, D=5195.537147, E=18913.45381
[68] A="Units of value from increased consumption from treating unilateral cases without relapse"
    B:E  =B65*B64*B63*B20*(1-B32)   <- as written in B68  fmt #,##0
        values: B=6244.077053, C=2347.892857, D=3254.13107, E=11846.10098
[69] A="Total units of value from increased consumption from treating clubfoot cases without relapse"
    B:E  =sum(B67:B68)   <- as written in B69  fmt #,##0
        values: B=16213.35413, C=6096.532447, D=8449.668217, E=30759.55479
[71] A="Initial cost-effectiveness estimate"
[72] A="Total units of value generated from clubfoot treatment funded by grant"
    B:E  =sum(B50,B69)   <- as written in B72  fmt #,##0
        values: B=82175.94236, C=30899.7321, D=42826.39131, E=155902.0658
[73] A="Units of value generated per dollar spent"
    B:E  =B72/B15   <- as written in B73  fmt #,##0.000
        values: B=0.02911425776, C=0.01979740915, D=0.02290955868, E=0.02493357045
[74] A="Units of value generated per dollar spent by GiveDirectly's cash transfer program"
    B:E  entered values: B=0.00335, C=0.00335, D=0.00335, E=0.00335  fmt 0.00000
[75] A="Cost-effectiveness in multiples of GiveDirectly's cash transfers (x cash)"
    B:E  =B73/B74   <- as written in B75  fmt 0
        values: B=8.690823213, C=5.909674374, D=6.838674233, E=7.44285685
[77] A="Supplemental charity-level adjustments"
[79] A="Risk of wastage"
[80] A="Ineffective training" [note]
    B:E  entered values: B=0.02, C=0.02, D=0.02, E=0.02  fmt 0%
[81] A="Travel subsidies don't reach recipients or are taken back from them inappropriately" [note]
    B:E  entered values: B=0.02, C=0.02, D=0.02, E=0.02  fmt 0%
[82] A="Total adjustment for risk of wastage"
    B:E  =SUM(B80:B81)   <- as written in B82  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04
[84] A="Quality of monitoring and evaluation"
[85] A="Misappropriation without monitoring results" [note]
    B:E  entered values: B=0.02, C=0.02, D=0.02, E=0.02  fmt 0%
[86] A="False monitoring results" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[87] A="Total adjustment for quality of monitoring and evaluation"
    B:E  =sum(B84:B86)   <- as written in B87  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02
[89] A="Confidence in funds being used for intended purpose"
[90] A="Change of priorities" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[91] A="Non-funding bottlenecks" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[92] A="Total adjustment for confidence in funds being used for intended purpose"
    B:E  =sum(B90:B91)   <- as written in B92  fmt 0%
        values: B=0, C=0, D=0, E=0
[94] A="Total supplemental charity-level adjustment factor"
    B:E  =1-sum(B82,B87,B92)   <- as written in B94  fmt 0%
        values: B=0.94, C=0.94, D=0.94, E=0.94
[96] A="Results after supplemental charity-level adjustments"
[98] A="Total units of value generated from clubfoot treatment funded by grant"
    B:E  =B72*B94   <- as written in B98  fmt #,##0
        values: B=77245.38582, C=29045.74817, D=40256.80783, E=146547.9418
[99] A="Units of value generated per dollar spent"
    B:E  =B98/B15   <- as written in B99  fmt #,##0.00
        values: B=0.0273674023, C=0.01860956461, D=0.02153498516, E=0.02343755622
[100] A="Cost-effectiveness in multiples of GiveDirectly cash transfers, after supplemental charity-level adjustments (x cash)"
    B:E  =B99/B74   <- as written in B100  fmt 0.0
        values: B=8.16937382, C=5.555093912, D=6.428353779, E=6.996285439
[102] A="Supplemental intervention-level adjustments — Clubfoot treatment"
[103] A="Outcomes included in our core model (above)"
[104] A="Morbidity averted"
[105] A="Developmental effects"
[107] A="Supplemental intervention-level adjustments"
[108] A="Treatment of walking age children" [note]
    B:E  ='Treatment of neglected cases'!$B$8   <- as written in B108  fmt 0%
        values: B=0.09346388947, C=0.09346388947, D=0.09346388947, E=0.09346388947
[109] A="Risk of skin sores from casting or infections following surgery" [note]
    B:E  entered values: B=-0.03, C=-0.03, D=-0.03, E=-0.03  fmt 0%
[110] A="Total supplemental intervention-level adjustment factor"
    B:E  =1+sum(B107:B109)   <- as written in B110  fmt 0%
        values: B=1.063463889, C=1.063463889, D=1.063463889, E=1.063463889
[112] A="Results after supplemental intervention-level adjustments"
[114] A="Total units of value generated from clubfoot treatment funded by grant"
    B:E  =B98*B110   <- as written in B114  fmt #,##0
        values: B=82147.67844, C=30889.10432, D=42811.66143, E=155848.4442
[115] A="Units of value generated per dollar spent"
    B:E  =B114/B15   <- as written in B115  fmt #,##0.00
        values: B=0.02910424409, C=0.01979059996, D=0.02290167908, E=0.0249249947
[116] A="Cost-effectiveness in multiples of GiveDirectly cash transfers, after supplemental intervention-level adjustments (x cash)"
    B:E  =B115/B74   <- as written in B116  fmt #,##0.0
        values: B=8.687834057, C=5.907641778, D=6.836322113, E=7.440296925
[118] A="Leverage/Funging adjustment" [note]
[120] A="Total expenditure attributable to different actors:"
[121] A="NGO"
    B:E  =B13   <- as written in B121  fmt "$"#,##0
        values: B=2352110.52, C=1300663.968, D=1557806.5, E=5210580.988
[122] A="Government costs"
    B:E  =B14   <- as written in B122  fmt "$"#,##0
        values: B=470422.104, C=260132.7936, D=311561.3, E=1042116.198
[123] A="Total expenditure"
    B:E  =sum(B121:B122)   <- as written in B123  fmt "$"#,##0
        values: B=2822532.624, C=1560796.762, D=1869367.8, E=6252697.186
[125] A="Upstream / downstream expenditure"
[126] A="Expenditure causally upstream of our donation" [note]
    B:D  =B121   <- as written in B126  fmt "$"#,##0
        values: B=2352110.52, C=1300663.968, D=1557806.5
[127] A="Expenditure causally downstream of our donation" [note]
    B:D  =B122   <- as written in B127  fmt "$"#,##0
        values: B=470422.104, C=260132.7936, D=311561.3
[129] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[130] A="Units of value per government health dollar spent"
    B:D  =0.0056   <- as written in B130  fmt 0.000
        values: B=0.0056, C=0.0056, D=0.0056
[131] A="Units of value per NGO dollar spent on overall portfolio of clubfoot treatment"
    B:D  =B74*'Intraorg funging - Whole portfo'!$C$5   <- as written in B131  fmt 0.000
        values: B=0.02430564239, C=0.02430564239, D=0.02430564239
[133] A="Probability of scenarios in absence of philanthropic spending"
[134] A="Scenario 1: Government costs would replace philanthropic costs"
    B:D  entered values: B=0.1, C=0.05, D=0.05  fmt 0%
[135] A="Scenario 2: NGO would fund country program from unrestricted funds"
    B:D  entered values: B=0.9, C=0.15, D=0.15  fmt 0%
[136] A="Scenario 3: Clubfoot cases would go untreated"
    B:D  =1-sum(B134:B135)   <- as written in B136  fmt 0%
        values: B=0, C=0.8, D=0.8
[138] A="What fraction of the clubfoot treatment program would still happen in absence of philanthropic spending?"
[139] A="Scenario 1: Government costs would replace philanthropic costs"
    B:D  =1   <- as written in B139  fmt 0%
        values: B=1, C=1, D=1
[140] A="Scenario 2: NGO would fund country program from unrestricted funds"
    B  ='Intraorg funging adjustment - P'!$H$5   <- as written in B140  fmt 0%
        values: B=0.5369921988
    C:D  entered values: C=0.8, D=0.8  fmt 0%
[141] A="Scenario 3: Clubfoot cases would go untreated"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[143] A="Expected change in amount of funding spent on treating clubfoot in the specified countries by non-philanthropic actors in absence of philanthropic spending (USD)"
[144] A="Scenario 1: Government costs would replace philanthropic costs"
[145] A="In-kind government contributions"
    B:D  =sum(B121)   <- as written in B145  fmt "$"#,##0
        values: B=2352110.52, C=1300663.968, D=1557806.5
[146] A="NGO unrestricted funding"
    B:D  entered values: B=0, C=0, D=0  fmt #,##0
[147] A="Scenario 2: NGO would fund country program from unrestricted funds"
[148] A="In-kind government contributions"
    B:D  =(1-B140)*-B127   <- as written in B148  fmt #,##0
        values: B=-217809.104, C=-52026.55872, D=-62312.26
[149] A="NGO unrestricted funding"
    B:D  =B140*B121   <- as written in B149  fmt "$"#,##0
        values: B=1263065, C=1040531.174, D=1246245.2
[150] A="Scenario 3: Clubfoot cases would go untreated"
[151] A="In-kind government contributions"
    B:D  =-B122   <- as written in B151  fmt "$"#,##0
        values: B=-470422.104, C=-260132.7936, D=-311561.3
[152] A="NGO unrestricted funding"
    B:D  entered values: B=0, C=0, D=0  fmt #,##0
[154] A="Units of value generated by changes in amount of funding spent on specified country clubfoot treatment by non-philanthropic actors in absence of philanthropic spending"
[155] A="Scenario 1: Government costs would replace philanthropic costs"
[156] A="In-kind government contributions"
    B:D  =B145*B115   <- as written in B156  fmt #,##0
        values: B=68456.3987, C=25740.92027, D=35676.38453
[157] A="NGO unrestricted funding"
    B:D  =B146*B115   <- as written in B157  fmt #,##0
        values: B=0, C=0, D=0
[158] A="Scenario 2: NGO would fund country program from unrestricted funds"
[159] A="In-kind government contributions"
    B:D  =B148*B115   <- as written in B159  fmt #,##0
        values: B=-6339.169328, C=-1029.636811, D=-1427.055381
[160] A="NGO unrestricted funding" [note]
    B:D  =B149*B115   <- as written in B160  fmt #,##0
        values: B=36760.55206, C=20592.73621, D=28541.10762
[161] A="Scenario 3: Clubfoot cases would go untreated"
[162] A="In-kind government contributions"
    B:D  =B151*B115   <- as written in B162  fmt #,##0
        values: B=-13691.27974, C=-5148.184054, D=-7135.276905
[163] A="NGO unrestricted funding"
    B:D  =B152*B115   <- as written in B163  fmt #,##0
        values: B=0, C=0, D=0
[165] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[166] A="Scenario 1: Government costs would replace philanthropic costs"
[167] A="In-kind government contributions"
    B:D  =-B145*B130   <- as written in B167  fmt #,##0
        values: B=-13171.81891, C=-7283.718221, D=-8723.7164
[168] A="NGO unrestricted funding"
    B:D  =B146*B131   <- as written in B168  fmt #,##0
        values: B=0, C=0, D=0
[169] A="Scenario 2: NGO would fund country program from unrestricted funds"
[170] A="In-kind government contributions"
    B:D  =-B148*B130   <- as written in B170  fmt #,##0
        values: B=1219.730982, C=291.3487288, D=348.948656
[171] A="NGO unrestricted funding"
    B:D  =-B149*B131   <- as written in B171  fmt #,##0
        values: B=-30699.6062, C=-25290.77862, D=-30290.79016
[172] A="Scenario 3: Clubfoot cases would go untreated"
[173] A="In-kind government contributions"
    B:D  =-B151*B130   <- as written in B173  fmt #,##0
        values: B=2634.363782, C=1456.743644, D=1744.74328
[174] A="NGO unrestricted funding"
    B:D  =B163*B131   <- as written in B174  fmt #,##0
        values: B=0, C=0, D=0
[176] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[177] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =sum(B156:B157,B167:B168)   <- as written in B177  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=55284.57979
    C:D  =sum(C156,C167)   <- as written in C177  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=18457.20205, D=26952.66813
[178] A="Scenario 2: NGO would fund country program from unrestricted funds"
    B:D  =sum(B159:B160,B170:B171)   <- as written in B178  fmt #,##0
        values: B=941.5075147, C=-5436.330486, D=-2827.789262
[179] A="Scenario 3: Clubfoot cases would go untreated"
    B  =sum(B162:B163,B173:B174)   <- as written in B179  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-11056.91596
    C:D  =sum(C162,C173)   <- as written in C179  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-3691.44041, D=-5390.533625
[181] A="Net units of value created by philanthropic spending"
[182] A="Scenario 1: Government costs would replace philanthropic costs"
    B:D  =B121*B115-B177   <- as written in B182  fmt #,##0
        values: B=13171.81891, C=7283.718221, D=8723.7164
[183] A="Scenario 2: NGO would fund country program from unrestricted funds"
    B:D  =B121*B115-B178   <- as written in B183  fmt #,##0
        values: B=67514.89119, C=31177.25075, D=38504.17379
[184] A="Scenario 3: Clubfoot cases would go untreated"
    B:D  =B121*B115-B179   <- as written in B184  fmt #,##0
        values: B=79513.31466, C=29432.36068, D=41066.91815
[185] A="Overall"
    B:D  =SUMPRODUCT(B182:B184,B134:B136)   <- as written in B185  fmt #,##0
        values: B=62080.58396, C=28586.66207, D=39065.34641
[187] A="Results after leverage / funging adjustment"
[189] A="Total units of value generated by philanthropic spending, after accounting for leverage/funging"
    B:D  =B185   <- as written in B189  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=62080.58396, C=28586.66207, D=39065.34641
    E  =SUM(B189:D189)   <- as written in E189  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=129732.5924
[190] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:E  =B189/sum(B121)   <- as written in B190  fmt #,##0.00
        values: B=0.02639356588, C=0.02197851464, D=0.02507714945, E=0.02489791306
[192] A="Cost-effectiveness in multiples of GiveDirectly cash transfers, after all adjustments (x cash)"
    B:E  =B190/B74   <- as written in B192  fmt #,##0.0
        values: B=7.878676381, C=6.56075064, D=7.485716253, E=7.432212854
[193] A="% change in cost-effectiveness from leverage and funging"
    B:E  =(B192-B116)/B116   <- as written in B193  fmt 0%
        values: B=-0.09313687052, C=0.1105532269, D=0.09499174113, E=-0.001086525272
[195] A="Intuition check: DALYs averted per child treated"
    B:E  =B48/B7   <- as written in B195  fmt 0
        values: B=5.166060738, C=6.077718515, D=6.077718515, E=5.560494619
[196] A="Intuition check: Portion of value from averted morbidity"
    B:E  =B50/B72   <- as written in B196  fmt 0%
        values: B=0.8026995047, C=0.8026995047, D=0.8026995047, E=0.8026995047
[197] A="Intutition check: Portion of value from increased consumption"
    B:E  =B69/B72   <- as written in B197  fmt 0%
        values: B=0.1973004953, C=0.1973004953, D=0.1973004953, E=0.1973004953
[200] A="Cost-effectiveness (x cash) with and without assumption that program is at lower scale and less cost-effective (CE) when funded from unrestricted funding"
[201] B="Philippines" | C="Chad" | D="Cote d'Ivoire" | E="Total - 3 countries"
[202] A="Program is funded at lower scale / lower CE when intraorg funging occurs"
    B:E  ='Cost-effectiveness analysis (CE'!B191   <- as written in B202  fmt #,##0.0
        values: B=9.096766022, C=6.766411972, D=7.723707514, E=8.104560541
[203] A="Program is funded at same CE as high scale when intraorg funging occurs"
    B:E  =B192   <- as written in B203  fmt #,##0.0
        values: B=7.878676381, C=6.56075064, D=7.485716253, E=7.432212854
```
