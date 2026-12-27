# Comparisons to other outcomes

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Comparing our best guess for the value of modern contraception to other outcomes"
[3] B="Value" | C="Notes"
[4] A="Year of modern contraception from contraception"
[5] A="GiveWell's current best guess of units of value per year" | C="Calculation"
    B  =Model!B106   <- as written in B5  fmt 0.0
        values: B=0.699701628
[7] A="Increase in consumption (30%)"
[8] A="Percentage increase in consumption" | C="Arbitrary"
    B  entered values: B=0.3  fmt 0%
[9] A="Units of value per increase in ln consumption" | C="Source: GiveWell moral weights"
    B  entered values: B=1.44
[10] A="Total units of value" | C="Calculation"
    B  =ln(1+B8)*B9   <- as written in B10  fmt 0.0
        values: B=0.3778045408
[12] A="Increase in consumption (60%)"
[13] A="Percentage increase in consumption" | C="Arbitrary"
    B  entered values: B=0.6  fmt 0%
[14] A="Units of value per increase in ln consumption" | C="Source: GiveWell moral weights"
    B  entered values: B=1.44
[15] A="Total units of value" | C="Calculation"
    B  =ln(1+B13)*B14   <- as written in B15  fmt 0.0
        values: B=0.6768052261
[17] A="Increase in consumption (90%)"
[18] A="Percentage increase in consumption" | C="Arbitrary"
    B  entered values: B=0.9  fmt 0%
[19] A="Units of value per increase in ln consumption" | C="Source: GiveWell moral weights"
    B  entered values: B=1.44
[20] A="Total units of value" | C="Calculation"
    B  =ln(1+B18)*B19   <- as written in B20  fmt 0.0
        values: B=0.9242695961
[22] A="Increase in consumption (100%)"
[23] A="Percentage increase in consumption" | C="Arbitrary"
    B  entered values: B=1  fmt 0%
[24] A="Units of value per increase in ln consumption" | C="Source: GiveWell moral weights"
    B  entered values: B=1.44
[25] A="Total units of value" | C="Calculation"
    B  =ln(1+B23)*B24   <- as written in B25  fmt 0.0
        values: B=0.99813194
[28] A="Increase in consumption (400%)"
[29] A="Percentage increase in consumption" | C="Arbitrary"
    B  entered values: B=4  fmt 0%
[30] A="Units of value per increase in ln consumption" | C="Source: GiveWell moral weights"
    B  entered values: B=1.44
[31] A="Total units of value" | C="Calculation"
    B  =ln(1+B29)*B30   <- as written in B31  fmt 0.0
        values: B=2.317590594
[34] A="Averting a year of severe anemia"
[35] A="Disability weight for severe anemia" | C="Source: GBD 2021 disability weights" [note]
    B  entered values: B=0.1487662  fmt 0.00
[36] A="Value of averting one year of life lived with disease/disability" | C="Source: GiveWell moral weights"
    B  entered values: B=2.3
[37] A="Percentage of benefits that come from income effects (beyond DALYs)" | C="Source: Iron fortification CEA"
    B  entered values: B=0.5  fmt 0%
[38] A="Total units of value" | C="Calculation"
    B  =B35*B36/(1-B37)   <- as written in B38  fmt 0.0
        values: B=0.68432452
[39] A="Total units of value- averting for a year for 3 people" | C="Calculation"
    B  =B38*3   <- as written in B39  fmt 0.0
        values: B=2.05297356
[41] A="Averting a year of mild episode of major depressive disorder"
[42] A="Disability weight for mild depression" | C="Source: GBD 2021 disability weights" [note]
    B  entered values: B=0.1454356  fmt 0.00
[43] A="Value of averting one year of life lived with disease/disability" | C="Source: GiveWell moral weights"
    B  entered values: B=2.3
[44] A="Percentage of benefits that come from income effects (beyond DALYs)" | C="GiveWell guesstimate"
    B  entered values: B=0.25  fmt 0%
[45] A="Total units of value" | C="Calculation"
    B  =B42*B43/(1-B44)   <- as written in B45  fmt 0.0
        values: B=0.4460025067
[46] A="Total units of value- averting for 18 months" | C="Calculation"
    B  =B45*1.5   <- as written in B46  fmt 0.0
        values: B=0.66900376
[47] A="Total units of value- averting for a year for five people" | C="Calculation"
    B  =B45*5   <- as written in B47  fmt 0.0
        values: B=2.230012533
[49] A="Averting a year of moderate episode of major depressive disorder"
[50] A="Disability weight for moderate depression" | C="Source: GBD 2021 disability weights" [note]
    B  entered values: B=0.396187  fmt 0.00
[51] A="Value of averting one year of life lived with disease/disability" | C="Source: GiveWell moral weights"
    B  entered values: B=2.3
[52] A="Percentage of benefits that come from income effects (beyond DALYs)" | C="GiveWell guesstimate"
    B  entered values: B=0.25  fmt 0%
[53] A="Total units of value" | C="Calculation"
    B  =B50*B51/(1-B52)   <- as written in B53  fmt 0.0
        values: B=1.214973467
[55] A="Averting a year of severe episode of major depressive disorder"
[56] A="Disability weight for severe depression" | C="Source: GBD 2021 disability weights" [note]
    B  entered values: B=0.6583288  fmt 0.00
[57] A="Value of averting one year of life lived with disease/disability" | C="Source: GiveWell moral weights"
    B  entered values: B=2.3
[58] A="Percentage of benefits that come from income effects (beyond DALYs)" | C="GiveWell guesstimate"
    B  entered values: B=0.25  fmt 0%
[59] A="Total units of value" | C="Calculation"
    B  =B56*B57/(1-B58)   <- as written in B59  fmt 0.0
        values: B=2.018874987
[61] A="Averting a year of mild anxiety disorder"
[62] A="Disability weight for mild anxiety" | C="Source: GBD 2021 disability weights" [note]
    B  entered values: B=0.02960415  fmt 0.00
[63] A="Value of averting one year of life lived with disease/disability" | C="Source: GiveWell moral weights"
    B  entered values: B=2.3
[64] A="Percentage of benefits that come from income effects (beyond DALYs)" | C="GiveWell guesstimate"
    B  entered values: B=0.25  fmt 0%
[65] A="Total units of value" | C="Calculation"
    B  =B62*B63/(1-B64)   <- as written in B65  fmt 0.0
        values: B=0.09078606
[67] A="Averting a year of moderate anxiety disorder"
[68] A="Disability weight for moderate anxiety" | C="Source: GBD 2021 disability weights" [note]
    B  entered values: B=0.13340737  fmt 0.00
[69] A="Value of averting one year of life lived with disease/disability" | C="Source: GiveWell moral weights"
    B  entered values: B=2.3
[70] A="Percentage of benefits that come from income effects (beyond DALYs)" | C="GiveWell guesstimate"
    B  entered values: B=0.25  fmt 0%
[71] A="Total units of value" | C="Calculation"
    B  =B68*B69/(1-B70)   <- as written in B71  fmt 0.0
        values: B=0.4091159347
[72] A="Total units of value-averting for a year for two people" | C="Calculation"
    B  =B71*2   <- as written in B72  fmt 0.0
        values: B=0.8182318693
[73] A="Total units of value-averting for a year for six people" | C="Calculation"
    B  =B71*6   <- as written in B73  fmt 0.0
        values: B=2.454695608
[75] A="Averting a year of severe anxiety disorder"
[76] A="Disability weight for severe anxiety" | C="Source: GBD 2021 disability weights" [note]
    B  entered values: B=0.5233054  fmt 0.00
[77] A="Value of averting one year of life lived with disease/disability" | C="Source: GiveWell moral weights"
    B  entered values: B=2.3
[78] A="Percentage of benefits that come from income effects (beyond DALYs)" | C="GiveWell guesstimate"
    B  entered values: B=0.25  fmt 0%
[79] A="Total units of value" | C="Calculation"
    B  =B76*B77/(1-B78)   <- as written in B79  fmt 0.0
        values: B=1.604803227
[81] A="Averting a year of clubfoot"
[82] A="Disability weight for clubfoot" | C="Source: MiracleFeet CEA"
    B  =(0.178+0.237)/2   <- as written in B82  fmt 0.00
        values: B=0.2075
[83] A="Value of averting one year of life lived with disease/disability" | C="Source: GiveWell moral weights"
    B  entered values: B=2.3
[84] A="Percentage of benefits that come from income effects (beyond DALYs)" | C="Source: MiracleFeet CEA"
    B  entered values: B=0.2  fmt 0%
[85] A="Total units of value" | C="Calculation"
    B  =B82*B83/(1-B84)   <- as written in B85  fmt 0.0
        values: B=0.5965625
[86] A="Total units of value- averting for a year for 4 people" | C="Calculation"
    B  =B85*4   <- as written in B86  fmt 0.0
        values: B=2.38625
[88] A="Averting a child death"
[89] A="Total units of value from averting the death of a child under 5 from malaria" | C="Source: Malaria Consortium SMC CEA"
    B  entered values: B=116.25262  fmt 0
[90] A="Number of women who would need to receive modern contraception for 20 years to generate equivalent moral value to averting one child death from malaria" | C="Calculation"
    B  =B89/(20*B5)   <- as written in B90  fmt 0
        values: B=8.307299522
[91] A="Number of unintended pregnancies averted that would generate equivalent moral value to averting one child death from malaria" | C="Calculation"
    B  =B89/Model!B107   <- as written in B91  fmt 0
        values: B=49.99134549
[94] A="Income - multiple years"
[95] A="Percentage increase in consumption" | C="Arbitrary"
    B  entered values: B=1  fmt 0%
[96] A="Units of value per increase in ln consumption" | C="Source: GiveWell moral weights"
    B  entered values: B=1.44
[97] A="Units of value per year" | C="Calculation"
    B  =ln(1+B95)*B96   <- as written in B97  fmt 0.0
        values: B=0.99813194
[98] A="Years per case"
    B:C  entered values: B=2.5, C=5
[99] A="Total units of value using discount rate of 4%" | D="Calculation"
    B:C  =pv(0.04,B98,-$B$97,,1)   <- as written in B99  fmt 0.0
        values: B=2.42381284, C=4.621246302
```
