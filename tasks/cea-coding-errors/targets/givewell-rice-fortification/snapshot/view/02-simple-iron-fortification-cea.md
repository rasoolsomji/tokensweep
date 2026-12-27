# Simple iron fortification CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Main calculations" | B="West Bengal" | C="Madya Pradesh"
[2] A="Program cost"
    B:C  ='Iron fortification CEA'!E5   <- as written in B2  fmt "$"#,##0
        values: B=2430969.421, C=1637163.679
[3] A="Annual cost per person"
    B:C  ='Iron fortification CEA'!E9   <- as written in B3  fmt "$"#,##0.0000
        values: B=0.01425490534, C=0.01344017671
[4] A="Outputs"
[5] A="Number of people-years of support"
    B:C  =B2/B3   <- as written in B5  fmt #,##0
        values: B=170535641, C=121811172.2
[6] A="Increase in coverage of rice fortified above minimum standard over the counterfactual thanks to Nutrition International support, average over 3 years"
    B:C  ='Iron fortification CEA'!$D$14   <- as written in B6  fmt 0%
        values: B=0.076, C=0.076
[7] A="Total additional iron intake per individual per week, NaFeEDTA-equivalent (mg)"
    B:C  ='Iron fortification CEA'!E21   <- as written in B7  fmt #,##0.00
        values: B=0.3037250783, C=0.3037250783
[8] A="Anemia morbidity averted"
[9] A="Annual anemia years lived with disability (YLDs) in this population in absence of an iron fortification program"
    B:C  ='Iron fortification CEA'!E28*(B5/100000)   <- as written in B9  fmt #,##0
        values: B=2143107.777, C=1315890.109
[10] A="Reduction in anemia prevalence from iron fortification trials"
    B:C  ='Iron fortification CEA'!E30   <- as written in B10  fmt 0%
        values: B=0.29, C=0.29
[11] A="Dose adjustment for program settings relative to trial settings"
    B:C  =(B7/'Effect on iron intake'!$L$15)-1   <- as written in B11  fmt 0%
        values: B=-0.9785975532, C=-0.9785975532
[12] A="Internal validity adjustment"
    B:C  ='Iron fortification CEA'!E46   <- as written in B12  fmt 0%
        values: B=-0.25, C=-0.25
[13] A="External validity adjustment"
    B:C  =(1+'Iron fortification CEA'!E34)*(1+'Iron fortification CEA'!E38)*(1+'Iron fortification CEA'!E39)*(1+('Iron fortification CEA'!E41*'Iron fortification CEA'!E42))*(1+'Iron fortification CEA'!E43)*(1+'Iron fortification CEA'!E44)*(1+(B11*'Iron fortification CEA'!E42))-1   <- as written in B13  fmt 0%
        values: B=-0.9715517641, C=-0.9715517641
[14] A="Adjusted reduction in anemia from iron fortification"
    B:C  =B10*(1+B12)*(1+B13)   <- as written in B14  fmt 0.0%
        values: B=0.006187491307, C=0.006187491307
[15] A="Annual anemia YLDs (all ages) averted by iron fortification"
    B:C  =B9*B14   <- as written in B15  fmt #,##0
        values: B=13260.46074, C=8142.058611
[16] A="Units of value assigned to 1 YLD averted"
    B:C  entered values: B=2.3, C=2.3
[17] A="Cost-effectiveness from anemia morbidity averted only"
    B:C  =(B15*B16)/B2/'Iron fortification CEA'!E138   <- as written in B17  fmt #,##0.0
        values: B=3.740065067, C=3.409904084
[18] A="Development effects"
[19] A="Historical estimate from the United States of long-run annual income increase among iron deficient population, one year of fortification"
    B:C  ='Iron fortification CEA'!E59   <- as written in B19  fmt 0.00%
        values: B=0.003166666667, C=0.003166666667
[20] A="Adjustment for differences in iron increase between historical US study and current program settings"
    B:C  =((B7/7)/'Iron fortification CEA'!$E$63-1)   <- as written in B20  fmt 0%
        values: B=-0.9628091741, C=-0.9628091741
[21] A="Replicability adjustment"
    B:C  ='Iron fortification CEA'!E67   <- as written in B21  fmt 0%
        values: B=-0.6, C=-0.6
[22] A="Estimate of income increase per year of iron fortification among iron-deficient population, current program settings"
    B:C  =B19*(1+B20)*(1+B21)   <- as written in B22  fmt 0.000%
        values: B=4.710837949e-05, C=4.710837949e-05
[23] A="Adjusted increase in ln(income) per anemia case averted among people under age 15"
    B:C  =ln(1+B22)-ln(1)   <- as written in B23  fmt #,##0.000
        values: B=4.710726992e-05, C=4.710726992e-05
[24] A="Present value of total lifetime benefits per person with dietary iron deficiency among people under age 15 (units of increase in ln(income)"
    B:C  =(pv('Iron fortification CEA'!E71,'Iron fortification CEA'!E73,-(B23/(1+'Iron fortification CEA'!E71)^'Iron fortification CEA'!E70),,1))*'Iron fortification CEA'!E75   <- as written in B24  fmt 0.000%
        values: B=0.001310160618, C=0.001310160618
[25] A="Proportion of children in current programs who would benefit (with baseline dietary iron deficiency)"
    B:C  ='Iron fortification CEA'!E78   <- as written in B25  fmt 0%
        values: B=0.34905005, C=0.34905005
[26] A="Total present value of units of increase in units of annual ln(income) among people under age 15"
    B:C  =((B5*B25*'Iron fortification CEA'!E79)*B24)   <- as written in B26  fmt #,##0
        values: B=21093.78139, C=15066.9867
[27] A="Units of value assigned to increasing ln(income) for one person for one year"
    B:C  ='Iron fortification CEA'!E82   <- as written in B27  fmt #,##0.00
        values: B=1.442695041, C=1.442695041
[28] A="Cost-effectiveness from development effects only"
    B:C  =B26*B27/B2/'Iron fortification CEA'!E138   <- as written in B28  fmt #,##0.0
        values: B=3.73182859, C=3.958047908
[29] A="Neonatal deaths averted"
[30] A="Annual birth rate, per 1,000 individuals"
    B:C  ='Iron fortification CEA'!E85   <- as written in B30  fmt #,##0
        values: B=16, C=16
[31] A="Neonatal mortality rate"
    B:C  ='Iron fortification CEA'!E86   <- as written in B31  fmt 0%
        values: B=0.02142978082, C=0.02142978082
[32] A="Impact of iron supplementation on neonatal mortality, % reduction"
    B:C  ='Iron fortification CEA'!E87   <- as written in B32  fmt 0%
        values: B=0.26, C=0.26
[33] A="Internal validity adjustment"
    B:C  ='Iron fortification CEA'!E95   <- as written in B33  fmt 0%
        values: B=-0.51, C=-0.51
[34] A="External validity adjustment"
    B:C  ='Iron fortification CEA'!E96   <- as written in B34  fmt 0%
        values: B=0.1697710491, C=0.09666035851
[35] A="Adjustment for lower effectiveness of iron fortification vs. supplementation"
    B:C  =('Iron fortification CEA'!E98-1)   <- as written in B35  fmt 0%
        values: B=-0.9909460608, C=-0.9909460608
[36] A="% of women regularly taking iron supplements in pregnancy"
    B:C  ='Iron fortification CEA'!E91   <- as written in B36  fmt 0%
        values: B=0.33, C=0.33
[37] A="% reduction in neonatal mortality, iron fortification"
    B:C  =B32*(1+B33)*(1+B34)*(1-B36)*(1+B35)   <- as written in B37  fmt 0.0%
        values: B=0.0009040296513, C=0.0008475277981
[38] A="Neonatal deaths averted"
    B:C  =B30*B31*B32*(1+B33)*(1+B34)*(1-B36)*(1+B35)/1000*B5   <- as written in B38  fmt #,##0
        values: B=52.86102075, C=35.39800496
[39] A="Units of value assigned to averting a neonatal death"
    B:C  ='Iron fortification CEA'!E102   <- as written in B39  fmt #,##0
        values: B=84, C=84
[40] A="Cost-effectiveness from neonatal deaths averted only"
    B:C  =B38*B39/B2/'Iron fortification CEA'!E138   <- as written in B40  fmt #,##0.0
        values: B=0.5445121051, C=0.5414248371
[41] A="Increased physical work capacity"
[42] A="Increase in productivity from iron fortification in people with anemia working manual labor jobs"
    B:C  ='Iron fortification CEA'!E108   <- as written in B42  fmt 0.0%
        values: B=0.0006644128141, C=0.0006644128141
[43] A="Percentage of beneficiaries that are working age, have anemia, and have physically demanding jobs"
    B:C  ='Iron fortification CEA'!E114   <- as written in B43  fmt 0%
        values: B=0.06966772551, C=0.06531349267
[44] A="Degree to which increased productivity would flow through to higher income"
    B:C  ='Iron fortification CEA'!E115   <- as written in B44  fmt 0%
        values: B=0.3, C=0.3
[45] A="Internal validity adjusment"
    B:C  ='Iron fortification CEA'!E116   <- as written in B45  fmt 0%
        values: B=-0.2, C=-0.2
[46] A="External validity adjustment"
    B:C  ='Iron fortification CEA'!E117   <- as written in B46  fmt 0%
        values: B=0.155, C=0.155
[47] A="Double-counting adjustment"
    B:C  ='Iron fortification CEA'!E118   <- as written in B47  fmt 0%
        values: B=-0.5, C=-0.5
[48] A="Average increase in income per beneficiary"
    B:C  =B42*B43*B44*(1+B45)*(1+B46)*(1+B47)   <- as written in B48  fmt 0.000%
        values: B=6.415534756e-06, C=6.014563834e-06
[49] A="Average increase in income per working-age beneficiary with anemia and physically demanding jobs"
    B:C  ='Iron fortification CEA'!E120   <- as written in B49  fmt 0.00%
        values: B=9.208761603e-05, C=9.208761603e-05
[50] A="Multiplier for resource sharing"
    B:C  ='Iron fortification CEA'!E124   <- as written in B50  fmt #,##0.0
        values: B=2.2, C=2.2
[51] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:C  ='Iron fortification CEA'!E126   <- as written in B51  fmt #,##0.00
        values: B=1.44, C=1.44
[52] A="Cost-effectiveness from increased physical work capacity only"
    B:C  =(ln(1+(B48*B50))-ln(1))*B51*B5/B2/'Iron fortification CEA'!E138   <- as written in B52  fmt #,##0.0
        values: B=0.4250331818, C=0.4226235203
[53] A="Benefit streams (% of total)"
[54] A="Anemia morbidity averted"
    B:C  ='Iron fortification CEA'!E147   <- as written in B54  fmt 0%
        values: B=0.4430601337, C=0.4092539535
[55] A="Development effects"
    B:C  ='Iron fortification CEA'!E148   <- as written in B55  fmt 0%
        values: B=0.4420844141, C=0.4750417358
[56] A="Neonatal deaths averted"
    B:C  ='Iron fortification CEA'!E149   <- as written in B56  fmt 0%
        values: B=0.0645046548, C=0.06498137475
[57] A="Increased physical work capacity"
    B:C  ='Iron fortification CEA'!E150   <- as written in B57  fmt 0%
        values: B=0.05035079737, C=0.05072293598
[58] A="Supplemental adjustments"
[59] A="Supplemental adjustments"
    B:C  =sum('Iron fortification CEA'!E131:E134)   <- as written in B59  fmt 0%
        values: B=0.1, C=0.1
[60] A="Cost-effectiveness estimates"
[61] A="Cost-effectiveness, multiples of cash transfers, before adjustment for behavioural activities and long term benefits"
    B:C  =sum(B17,B28,B40,B52)*(1+B59)   <- as written in B61  fmt 0.0
        values: B=9.285582839, C=9.165200384
[62] A="Adjustment for behavioural activities"
    B:C  ='Iron fortification CEA'!E140   <- as written in B62  fmt 0%
        values: B=0.15, C=0.15
[63] A="Adjustment for long term benefits"
    B:C  ='Iron fortification CEA'!E141   <- as written in B63  fmt 0%
        values: B=0.15, C=0.15
[64] A="Adjustment for funging"
    B:C  =(135/670*0.25)*-1   <- as written in B64  fmt 0%
        values: B=-0.05037313433, C=-0.05037313433
[65] A="Adjustment for leverage"
    B:C  ='Iron fortification CEA'!E143   <- as written in B65  fmt 0%
        values: B=-0.0697919292, C=-0.07070862751
[66] A="Cost-effectiveness, multiples of cash transfers, after adjustments"
    B:C  =B61*(1+B62)*(1+B63)*(1+B64)*(1+B65)   <- as written in B66  fmt 0
        values: B=10.84770698, C=10.69652088
```
