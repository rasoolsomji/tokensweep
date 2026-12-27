# IRC Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Malnutrition treatment" | B="DRC" | C="Burkina Faso" | D="Somalia" | E="Niger" | F="Chad (Guera)"
[2] A="Mortality reduction"
[3] A="Mortality rate without treatment"
[4] A="Annual all-cause mortality rate of children 6-59 months with untreated MAM"
    B:F  ='IRC Untreated mortality'!B44   <- as written in B4  fmt 0.0%
        values: B=0.03191248526, C=0.02881757032, D=0.03203833048, E=0.06427430792, F=0.05186213077
[5] A="Annual all-cause mortality rate of children 6-59 months with untreated SAM"
    B:F  ='IRC Untreated mortality'!B45   <- as written in B5  fmt 0.0%
        values: B=0.09292524443, C=0.08174545845, D=0.0928323756, E=0.1746034349, F=0.1409122235
[6] A="Plausibility adjustment from ceiling analysis" [note]
    B:F  entered values: B=0.713, C=1, D=0.542, E=0.667, F=0.446  fmt 0.0%
[9] A="Annual all-cause mortality rate of children 6-59 months with untreated MAM, adjusted"
    B:F  =B4*B$6   <- as written in B9  fmt 0.0%
        values: B=0.02275360199, C=0.02881757032, D=0.01736477512, E=0.04287096338, F=0.02313051032
[10] A="Annual all-cause mortality rate of children 6-59 months with untreated SAM, adjusted"
    B:F  =B5*B$6   <- as written in B10  fmt 0.0%
        values: B=0.06625569928, C=0.08174545845, D=0.05031514758, E=0.1164604911, F=0.06284685169
[12] A="Mortality risk reduction from government malnutrition treatment"
[13] A="Relative risk of mortality with MAM treatment"
    B:F  =1/'IRC Treatment effect'!B6   <- as written in B13  fmt 0.00
        values: B=0.5882352941, C=0.5952380952, D=0.5952380952, E=0.5882352941, F=0.5917159763
[14] A="Relative risk of mortality with SAM treatment"
    B:F  =1/'IRC Treatment effect'!B7   <- as written in B14  fmt 0.00
        values: B=0.3436426117, C=0.3546099291, D=0.3355704698, E=0.350877193, F=0.3460207612
[15] A="Percentage point reduction in annual mortality among all treated children with MAM"
    B:F  =B9*(1-B13)   <- as written in B15  fmt 0.0%
        values: B=0.009369130231, C=0.01166425465, D=0.007028599453, E=0.01765274963, F=0.009443817824
[16] A="Percentage point reduction in annual mortality among all treated children with SAM"
    B:F  =B10*(1-B14)   <- as written in B16  fmt 0.0%
        values: B=0.04348741774, C=0.05275770722, D=0.03343086987, E=0.07559716088, F=0.04110053623
[18] A="Mortality risk reduction from IRC malnutrition treatment"
[19] A="Relative risk of mortality with MAM treatment"
    B:F  =1/'IRC Treatment effect'!B8   <- as written in B19  fmt 0.00
        values: B=0.5813953488, C=0.5917159763, D=0.5847953216, E=0.5847953216, F=0.5847953216
[20] A="Relative risk of mortality with SAM treatment"
    B:F  =1/'IRC Treatment effect'!B9   <- as written in B20  fmt 0.00
        values: B=0.288184438, C=0.2994011976, D=0.2816901408, E=0.3095975232, F=0.2688172043
[21] A="Percentage point reduction in annual mortality among all treated children with MAM"
    B:F  =B9*(1-B19)   <- as written in B21  fmt 0.0%
        values: B=0.009524763623, C=0.01176575356, D=0.007209935868, E=0.01780022456, F=0.009603896099
[22] A="Percentage point reduction in annual mortality among all treated children with SAM"
    B:F  =B10*(1-B20)   <- as written in B22  fmt 0.0%
        values: B=0.04716183782, C=0.05727077029, D=0.03614186657, E=0.08040461149, F=0.04595253672
[24] A="Number of children experiencing treatment change with IRC"
[25] A="Annual number of children with MAM who change from no treatment to IRC"
    B:F  ='IRC Treatment change'!B23   <- as written in B25  fmt #,##0
        values: B=0, C=0, D=4858.077142, E=0, F=0
[26] A="Annual number of children with SAM who change from no treatment to IRC"
    B:F  ='IRC Treatment change'!B24   <- as written in B26  fmt #,##0
        values: B=8898.3576, C=9352.162017, D=2287.759517, E=8699.787778, F=8310.506667
[27] A="Annual number of children with MAM who change from government treatment to IRC"
    B:F  ='IRC Treatment change'!B25   <- as written in B27  fmt #,##0
        values: B=0, C=0, D=1679.895834, E=0, F=0
[28] A="Annual number of children with SAM who change from government treatment to IRC"
    B:F  ='IRC Treatment change'!B26   <- as written in B28  fmt #,##0
        values: B=89.8824, C=2445.837983, D=879.9075066, E=4684.501111, F=5540.337778
[30] A="Deaths averted"
[31] A="Annual number of MAM deaths averted"
    B:F  =(B25*B21)+(B27*(B21-B15))   <- as written in B31  fmt #,##0
        values: B=0, C=0, D=35.33105092, E=0, F=0
[32] A="Annual number of SAM deaths averted"
    B:F  =(B26*B22)+(B28*(B22-B16))   <- as written in B32  fmt #,##0
        values: B=419.9931636, C=546.6437436, D=85.06932556, E=722.0235641, F=408.7705844
[33] A="Internal and external validity adjustment" [note]
    B:F  =0.7 * 1.1 * 1.1   <- as written in B33  fmt 0%
        values: B=0.847, C=0.847, D=0.847, E=0.847, F=0.847
[34] A="Annual number of MAM deaths averted, adjusted"
    B:F  =B31*B33   <- as written in B34  fmt #,##0
        values: B=0, C=0, D=29.92540013, E=0, F=0
[35] A="Annual number of SAM deaths averted, adjusted"
    B:F  =B32*B33   <- as written in B35  fmt #,##0
        values: B=355.7342096, C=463.0072509, D=72.05371875, E=611.5539588, F=346.228685
[37] A="Units of value"
[38] A="Value assigned to averting the death of a child via malnutrition treatment"
    B:F  ='Moral weights'!$B11   <- as written in B38  fmt #,##0
        values: B=118.9906083, C=118.9906083, D=118.9906083, E=118.9906083, F=118.9906083
[39] A="Annual units of value from mortality reduction"
    B:F  =B34*B38+B35*B38   <- as written in B39  fmt #,##0
        values: B=42329.02999, C=55093.51442, D=12134.55739, E=72769.17755, F=41197.96183
[41] A="Development effects"
[42] A="Units of value per child treated from development effects per treatment-year from seasonal malaria chemoprevention" [note]
    B:F  ='Moral weights'!$B$22   <- as written in B42  fmt #,##0.00
        values: B=0.0817, C=0.0817, D=0.0817, E=0.0817, F=0.0817
[43] A="Development effects of malnutrition treatment as a percentage of development effects for seasonal malaria chemoprevention" [note]
    B:F  entered values: B=1.71, C=1.71, D=1.71, E=1.71, F=1.71  fmt 0%
[44] A="Units of value per child changing from no treatment to IRC"
    B:F  =B42*B43   <- as written in B44  fmt #,##0.00
        values: B=0.139707, C=0.139707, D=0.139707, E=0.139707, F=0.139707
[45] A="Adjustment for children changing from government treatment to IRC" [note]
    B:F  =(B22-B16)/B22   <- as written in B45  fmt #,##0.00
        values: B=0.07791087552, C=0.07880220646, D=0.07500986972, E=0.05979073244, F=0.1055872176
[46] A="Units of value per child changing from government treatment to IRC"
    B:F  =B44*B45   <- as written in B46  fmt #,##0.00
        values: B=0.01088469469, C=0.01100921986, D=0.01047940387, E=0.008353183857, F=0.01475127341
[47] A="Annual units of value from development effects"
    B:F  =(B44*(B25+B26))+(B46*(B27+B28))   <- as written in B47  fmt #,##0
        values: B=1244.141188, C=1333.489267, D=1025.148615, E=1254.55175, F=1242.762992
[48] A="Internal and external validity adjustment" [note]
    B:F  =B33   <- as written in B48  fmt #,##0.00
        values: B=0.847, C=0.847, D=0.847, E=0.847, F=0.847
[49] A="Adjusted annual units of value from development effects"
    B:F  =B47*B48   <- as written in B49  fmt #,##0
        values: B=1053.787586, C=1129.465409, D=868.3008771, E=1062.605332, F=1052.620254
[51] A="Vaccinations"
[52] A="Total additional children in the vaccination registry, Aug 2022-June 2023, Guera"
    F  entered values: F=1526  fmt #,##0
[53] A="Total additional children in the vaccination registry, average across BCG, OPC, PENTA and Measles vaccines, Somalia"
    D  =average(3552,3858,3857,5593)   <- as written in D53  fmt #,##0
        values: D=4215
[54] A="% of vaccinations that would not otherwise occur in IRC's absence"
    D  =(20-5)/20   <- as written in D54  fmt 0%
        values: D=0.75
    F  entered values: F=0.25  fmt 0%
[55] A="Total additional children fully vaccinated, a year"
    D  =D53*D54   <- as written in D55  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=3161.25
    F  =F52*F54   <- as written in F55  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=381.5
[56] A="Units of value per child fully vaccinated equivalent, New Incentives"
    D,F  =4578/1123   <- as written in D56  fmt #,##0.0
        values: D=4.076580588, F=4.076580588
[57] A="Total units of value from additional children fully vaccinated, a year"
    D,F  =D55*D56   <- as written in D57  fmt #,##0
        values: D=12887.09038, F=1555.215494
[59] A="Adjustments"
[60] A="Total annual units of value"
    B:F  =B39+B49+B57   <- as written in B60  fmt #,##0
        values: B=43382.81757, C=56222.97983, D=25889.94865, E=73831.78288, F=43805.79758
[61] A="Downside adjustments"
    B:F  ='IRC Downside adjustment'!$B$19   <- as written in B61  fmt 0%
        values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8
[62] A="Excluded effects" [note]
    B  =120%+F57/F60   <- as written in B62  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.235502504
    C  =120%   <- as written in C62  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.2
    D:F  entered values: D=1.35, E=1.2, F=1.2  fmt 0%
[63] A="Total annual units of value after downside / excluded effects"
    B:F  =B60*B61*B62   <- as written in B63  fmt #,##0
        values: B=42879.66379, C=53974.06063, D=27961.14454, E=70878.51156, F=42053.56567
[64] A="Total annual units of value after leverage and funging adjustment"
    B:F  ='IRC Leverage and funging'!B107   <- as written in B64  fmt #,##0
        values: B=39262.00684, C=41355.1162, D=21231.82898, E=57885.54411, F=32374.5865
[66] A="Intervention cost"
[67] A="Total annual cost to IRC (USD)"
    B:F  ='IRC Costs'!B2   <- as written in B67  fmt "$"#,##0
        values: B=1392608.32, C=1624040.556, D=1226063.52, E=1644340.556, F=1183990.911
[68] A="Cost per malnutrition case treated"
    B:F  =B67/(('IRC Treatment change'!B4+'IRC Treatment change'!B5))   <- as written in B68  fmt "$"#,##0
        values: B=131.6962021, C=117.0058037, D=107.3761227, E=104.4276229, F=72.65927204
[70] A="Results"
[71] A="Units of value per dollar donated"
    B:F  =B64/B67   <- as written in B71  fmt #,##0.000
        values: B=0.02819314396, C=0.02546433712, D=0.01731707096, E=0.03520289268, F=0.02734361066
[72] A="Total units of value per $10,000 donated"
    B:F  =B71*10000   <- as written in B72  fmt #,##0.00
        values: B=281.9314396, C=254.6433712, D=173.1707096, E=352.0289268, F=273.4361066
[73] A="Units of value per $10,000 donated, GiveDirectly" [note]
    B:F  entered values: B=33.5, C=33.5, D=33.5, E=33.5, F=33.5  fmt #,##0.0
[74] A="Cost-effectiveness in multiples of GiveDirectly"
    B:F  =B72/B73   <- as written in B74  fmt #,##0.0
        values: B=8.415863868, C=7.601294663, D=5.169274915, E=10.50832617, F=8.162271839
[76] A="Contribution of each outcome to overall cost-effectiveness"
[77] A="Percent of cost-effectiveness coming from mortality reduction"
    B:F  =B39/(B$39+B$49)   <- as written in B77  fmt 0%
        values: B=0.9757095633, C=0.979910965, D=0.933222307, E=0.985607752, F=0.9750862544
[78] A="Percent of cost-effectiveness coming from development effects"
    B:F  =B49/(B$39+B$49)   <- as written in B78  fmt 0%
        values: B=0.02429043674, C=0.02008903499, D=0.06677769298, E=0.01439224804, F=0.02491374562
```
