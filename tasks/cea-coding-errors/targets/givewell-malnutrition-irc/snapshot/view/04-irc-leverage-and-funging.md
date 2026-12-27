# IRC Leverage and funging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="DRC" | C="Burkina Faso" | D="Somalia" | E="Niger" | F="Chad (Guera"
[3]
    A:F  ='IRC Treatment change'!A23   <- as written in A3
        values: A=Number of children with MAM who change f…, B=0, C=0, D=4858.077142, E=0, F=0
[4]
    A:F  ='IRC Treatment change'!A24   <- as written in A4
        values: A=Number of children with SAM who change f…, B=8898.3576, C=9352.162017, D=2287.759517, E=8699.787778, F=8310.506667
[5]
    A:F  ='IRC Treatment change'!A25   <- as written in A5
        values: A=Number of children with MAM who change f…, B=0, C=0, D=1679.895834, E=0, F=0
[6]
    A:F  ='IRC Treatment change'!A26   <- as written in A6
        values: A=Number of children with SAM who change f…, B=89.8824, C=2445.837983, D=879.9075066, E=4684.501111, F=5540.337778
[8] A="UNICEF/WFP costs" [note]
[9] A="Cost per child with MAM switching from no treatment to IRC" [note]
    B:F  =62.1/150*70   <- as written in B9  fmt "$"#,##0.00
        values: B=28.98, C=28.98, D=28.98, E=28.98, F=28.98
[10] A="Cost per child with SAM switching from no treatment to IRC" [note]
    B:F  =49.2*140/150*1.2   <- as written in B10  fmt "$"#,##0.00
        values: B=55.104, C=55.104, D=55.104, E=55.104, F=55.104
[11] A="Cost per child with MAM switching from government treatment to IRC" [note]
    B  =B9*(average('IRC Treatment effect'!B8:E8)/average('IRC Treatment effect'!B6:E6)-1)   <- as written in B11  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.3000887574
    C:F  =C9*(average('IRC Treatment effect'!$B$8:$E$8)/average('IRC Treatment effect'!$B$6:$E$6)-1)   <- as written in C11  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.3000887574, D=0.3000887574, E=0.3000887574, F=0.3000887574
[12] A="Cost per child with SAM switching from government treatment to IRC" [note]
    B:F  =B10*(average('IRC Treatment effect'!$B$9:$E$9)/average('IRC Treatment effect'!$B$7:$E$7)-1)   <- as written in B12  fmt "$"#,##0.00
        values: B=9.676567474, C=9.676567474, D=9.676567474, E=9.676567474, F=9.676567474
[14] A="Government costs"
[15] A="Cost per child with GAM switching from no treatment to IRC" [note]
    B:F  ='IRC Main CEA'!B68*0.33   <- as written in B15  fmt "$"#,##0.00
        values: B=43.45974671, C=38.61191523, D=35.43412051, E=34.46111554, F=23.97755977
[16] A="Cost per child with GAM switching from government treatment to IRC" [note]
    B:F  =B15*(B12/B10)   <- as written in B16  fmt "$"#,##0.00
        values: B=7.63177213, C=6.780466082, D=6.222427736, E=6.051562677, F=4.210592244
[19] A="Leverage/Funging adjustment" [note]
[20] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:F  ='IRC Main CEA'!B63/B25   <- as written in B20  fmt #,##0.00
        values: B=0.0240895005, C=0.02124345605, D=0.01578772595, E=0.02838300631, F=0.02192415727
[21] A="Total expenditure attributable to different actors:"
[22] A="IRC, annual"
    B:F  ='IRC Main CEA'!B67   <- as written in B22  fmt "$"#,##0
        values: B=1392608.32, C=1624040.556, D=1226063.52, E=1644340.556, F=1183990.911
[23] A="Domestic government, annual"
    B:F  =(sum(B3:B4)*B15+sum(B5:B6)*B16)   <- as written in B23  fmt "$"#,##0
        values: B=387406.3294, C=377688.8085, D=269134.6286, E=328152.9439, F=222593.7736
[24] A="UNICEF/WFP, annual"
    B  entered values: B=0  fmt "$"#,##0
    C:F  =(sumproduct(C3:C6,C9:C12))   <- as written in C24  fmt "$"#,##0
        values: C=539008.8521, D=275870.3782, E=524722.9968, F=511553.6117
[25] A="Total expenditure, annual"
    B:F  =sum(B22:B24)   <- as written in B25  fmt "$"#,##0
        values: B=1780014.649, C=2540738.216, D=1771068.527, E=2497216.496, F=1918138.296
[26] A="For reference only - % total expenditure shouldered by IRC"
    B:F  =B22/B25   <- as written in B26  fmt 0.0%
        values: B=0.7823577859, C=0.6392002707, D=0.6922733375, E=0.658469363, F=0.6172604516
[27] A="Upstream / downstream expenditure"
[28] A="Expenditure causally upstream of our donation" [note]
    B:F  =B22   <- as written in B28  fmt "$"#,##0
        values: B=1392608.32, C=1624040.556, D=1226063.52, E=1644340.556, F=1183990.911
[29] A="Expenditure causally downstream of our donation" [note]
    B:F  =sum(B23:B24)   <- as written in B29  fmt "$"#,##0
        values: B=387406.3294, C=916697.6605, D=545005.0068, E=852875.9407, F=734147.3853
[31] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[32] A="Domestic government" [note]
    B:F  entered values: B=0.005071038557, C=0.005071038557, D=0.005071038557, E=0.005071038557, F=0.005071038557  fmt 0.00000
[33] A="UNICEF/WFP" [note]
    B:F  =0.75*average($B$20:$F$20)   <- as written in B33  fmt 0.00000
        values: B=0.01671417691, C=0.01671417691, D=0.01671417691, E=0.01671417691, F=0.01671417691
[34] A="Other philanthropic funders" [note]
    B:F  entered values: B=0.005639073842, C=0.005639073842, D=0.005639073842, E=0.005639073842, F=0.005639073842  fmt 0.00000
[36] A="Probability of scenarios in absence of IRC's spending"
[37] A="Scenario 1: Government costs would replace IRC's costs" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[38] A="Scenario 2: Other philanthropic funders would replace IRC's costs" [note]
    B:F  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0  fmt 0%
[39] A="Scenario 3: Distributions would go unfunded" [note]
    B:F  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=1  fmt 0%
[41] A="What fraction of the program would still happen?"
[42] A="Scenario 1: Government costs would replace IRC's costs"
    B:F  entered values: B=1, C=1, D=1, E=1, F=1  fmt 0%
[43] A="Scenario 2: Other philanthropic funders would replace IRC's costs"
    B:F  entered values: B=1, C=1, D=1, E=1, F=1  fmt 0%
[44] A="Scenario 3: Distributions would go unfunded"
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[46] A="Expected change in amount of funding spent on the program by other actors in absence of IRC's spending"
[47] A="Scenario 1: Government costs would replace IRC's costs"
[48] A="Government spending"
    B:F  =B28   <- as written in B48  fmt "$"#,##0
        values: B=1392608.32, C=1624040.556, D=1226063.52, E=1644340.556, F=1183990.911
[49] A="UNICEF/WFP"
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt "$"#,##0
[50] A="Other philanthropic funders spending"
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt "$"#,##0
[52] A="Scenario 2: Other philanthropic funders would replace IRC's costs" [note]
[53] A="Government spending"
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt "$"#,##0
[54] A="UNICEF/WFP"
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt "$"#,##0
[55] A="Other philanthropic funders spending"
    B:F  =B28   <- as written in B55  fmt "$"#,##0
        values: B=1392608.32, C=1624040.556, D=1226063.52, E=1644340.556, F=1183990.911
[57] A="Scenario 3: Distributions would go unfunded"
[58] A="Government spending"
    B:F  =-B23   <- as written in B58  fmt "$"#,##0
        values: B=-387406.3294, C=-377688.8085, D=-269134.6286, E=-328152.9439, F=-222593.7736
[59] A="UNICEF/WFP"
    B:F  =-B24   <- as written in B59  fmt "$"#,##0
        values: B=0, C=-539008.8521, D=-275870.3782, E=-524722.9968, F=-511553.6117
[60] A="Other philanthropic funders spending"
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt "$"#,##0
[62] A="Units of value generated by changes in amount of funding spent on the program by other actors in absence of IRC's spending"
[63] A="Scenario 1: Government costs would replace philanthropic costs"
[64] A="Government spending"
    B:F  =B48*B20   <- as written in B64  fmt #,##0
        values: B=33547.23882, C=34500.23417, D=19356.75485, E=46671.32836, F=25958.00294
[65] A="UNICEF/WFP"
    B:F  =B49*B20   <- as written in B65  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[66] A="Other philanthropic funders spending"
    B:F  =B50*B20   <- as written in B66  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[68] A="Scenario 2: Other philanthropic funders costs would replace philanthropic costs"
[69] A="Government spending"
    B:F  =B53*B20   <- as written in B69  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[70] A="UNICEF/WFP"
    B:F  =B54*B20   <- as written in B70  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[71] A="Other philanthropic funders spending"
    B:F  =B55*B20   <- as written in B71  fmt #,##0
        values: B=33547.23882, C=34500.23417, D=19356.75485, E=46671.32836, F=25958.00294
[73] A="Scenario 3: Distributions would go unfunded"
[74] A="Government spending"
    B:F  =B58*B20   <- as written in B74  fmt #,##0
        values: B=-9332.424966, C=-8023.415604, D=-4249.02376, E=-9313.967076, F=-4880.1809
[75] A="UNICEF/WFP"
    B:F  =B59*B20   <- as written in B75  fmt #,##0
        values: B=0, C=-11450.41086, D=-4355.365929, E=-14893.21613, F=-11215.38183
[76] A="Other philanthropic funders spending"
    B:F  =B60*B20   <- as written in B76  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[78] A="Units of value generated by changes in amount of funding spent on counterfactual programs by other actors in absence of IRC's spending"
[79] A="Scenario 1: Government costs would replace philanthropic costs"
[80] A="Government spending"
    B:F  =-B48*B32   <- as written in B80  fmt #,##0
        values: B=-7061.970485, C=-8235.572275, D=-6217.415383, E=-8338.514357, F=-6004.063561
[81] A="UNICEF/WFP"
    B:F  =-B49*B33   <- as written in B81  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[82] A="Other philanthropic funders spending"
    B:F  =-B50*B34   <- as written in B82  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[84] A="Scenario 2: Other philanthropic funders costs would replace philanthropic costs"
[85] A="Government spending"
    B:F  =-B53*B32   <- as written in B85  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[86] A="UNICEF/WFP"
    B:F  =-B54*B33   <- as written in B86  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[87] A="Other philanthropic funders spending"
    B:F  =-B55*B34   <- as written in B87  fmt #,##0
        values: B=-7853.021149, C=-9158.084615, D=-6913.862724, E=-9272.557814, F=-6676.612176
[89] A="Scenario 3: Distributions would go unfunded"
[90] A="Government spending"
    B:F  =-B58*B32   <- as written in B90  fmt #,##0
        values: B=1964.552434, C=1915.27451, D=1364.792079, E=1664.076231, F=1128.781608
[91] A="UNICEF/WFP"
    B:F  =-B59*B33   <- as written in B91  fmt #,##0
        values: B=0, C=9009.08931, D=4610.946306, E=8770.312998, F=8550.197566
[92] A="Other philanthropic funders spending"
    B:F  =-B60*B34   <- as written in B92  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[94] A="Net units of value created by changes in spending by other actors in absence of IRC's spending"
[95] A="Scenario 1: Government costs would replace philanthropic costs"
    B:F  =sum(B64:B66,B80:B82)   <- as written in B95  fmt #,##0
        values: B=26485.26834, C=26264.6619, D=13139.33947, E=38332.814, F=19953.93938
[96] A="Scenario 2: Government financial costs would stay the same"
    B:F  =sum(B69:B71,B85:B87)   <- as written in B96  fmt #,##0
        values: B=25694.21767, C=25342.14955, D=12442.89213, E=37398.77055, F=19281.39076
[97] A="Scenario 3: Distributions would go unfunded"
    B:F  =sum(B74:B76,B90:B92)   <- as written in B97  fmt #,##0
        values: B=-7367.872532, C=-8549.462644, D=-2628.651304, E=-13772.79398, F=-6416.58356
[99] A="Net units of value created by IRC's spending"
[100] A="Scenario 1: Government costs would replace philanthropic costs"
    B:F  =(B$22/B$25)*'IRC Main CEA'!B$63-B95   <- as written in B100  fmt #,##0
        values: B=7061.970485, C=8235.572275, D=6217.415383, E=8338.514357, F=6004.063561
[101] A="Scenario 2: Other philanthropic funders costs would replace philanthropic costs"
    B:F  =(B$22/B$25)*'IRC Main CEA'!B$63-B96   <- as written in B101  fmt #,##0
        values: B=7853.021149, C=9158.084615, D=6913.862724, E=9272.557814, F=6676.612176
[102] A="Scenario 3: Distributions would go unfunded"
    B:F  =(B$22/B$25)*'IRC Main CEA'!B$63-B97   <- as written in B102  fmt #,##0
        values: B=40915.11135, C=43049.69681, D=21985.40615, E=60444.12234, F=32374.5865
[103] A="Overall"
    B:F  =sumproduct(B37:B39,B100:B102)   <- as written in B103  fmt #,##0
        values: B=39262.00684, C=41355.1162, D=21231.82898, E=57885.54411, F=32374.5865
[105] A="Results after leverage / funging adjustment"
[107] A="Total units of value generated, after accounting for leverage/funging"
    B:F  =B103   <- as written in B107  fmt #,##0
        values: B=39262.00684, C=41355.1162, D=21231.82898, E=57885.54411, F=32374.5865
[108] A="Units of value generated per dollar spent by IRC"
    B:F  =B107/B22   <- as written in B108  fmt #,##0.0000
        values: B=0.02819314396, C=0.02546433712, D=0.01731707096, E=0.03520289268, F=0.02734361066
[110] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:F  =B108/(33.5/10000)   <- as written in B110  fmt #,##0.0
        values: B=8.415863868, C=7.601294663, D=5.169274915, E=10.50832617, F=8.162271839
```
