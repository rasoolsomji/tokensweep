# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Niger, Dakoro and Mirriah departments" | C="Nigeria, Kaita local government area"
[2] A="Mortality reduction"
[3] A="Mortality rate without treatment"
[4] A="Annual all-cause mortality rate of children 6-59 months with untreated MAM, initial estimate"
    B  ='Untreated mortality'!B43   <- as written in B4  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.09380844574
    C  ='Untreated mortality'!D43   <- as written in C4  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.08698134788
[5] A="Annual all-cause mortality rate of children 6-59 months with untreated SAM, initial estimate"
    B  ='Untreated mortality'!B44   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.2548339668
    C  ='Untreated mortality'!D44   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.2277913168
[6] A="Plausibility adjustment from ceiling analysis" [note]
    B  entered values: B=0.41  fmt #,##0.00
    C  =0.41*0.9   <- as written in C6  fmt #,##0.00
        values: C=0.369
[8] A="Annual all-cause mortality rate of children 6-59 months with untreated MAM, adjusted"
    B:C  =B4*B6   <- as written in B8  fmt 0.0%
        values: B=0.03846146275, C=0.03209611737
[9] A="Annual all-cause mortality rate of children 6-59 months with untreated SAM, adjusted"
    B:C  =B5*B6   <- as written in B9  fmt 0.0%
        values: B=0.1044819264, C=0.0840549959
[11] A="Mortality risk reduction from government malnutrition treatment"
[12] A="Relative risk of mortality with MAM treatment"
    B  =1/'Treatment effect'!$C$6   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.5882352941
    C  =1/'Treatment effect'!$B$6   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.5988023952
[13] A="Relative risk of mortality with SAM treatment"
    B  =1/'Treatment effect'!$C$7   <- as written in B13  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.350877193
    C  =1/'Treatment effect'!$B$7   <- as written in C13  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.3597122302
[14] A="Percentage point reduction in annual mortality among all treated children with MAM"
    B:C  =B8*(1-B12)   <- as written in B14  fmt 0.00%
        values: B=0.0158370729, C=0.01287688541
[15] A="Percentage point reduction in annual mortality among all treated children with SAM"
    B:C  =B9*(1-B13)   <- as written in B15  fmt 0.00%
        values: B=0.06782160133, C=0.05381938586
[17] A="Mortality risk reduction from ALIMA malnutrition treatment"
[18] A="Relative risk of mortality with MAM treatment"
    B  =1/'Treatment effect'!$C$8   <- as written in B18  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.5847953216
    C  =1/'Treatment effect'!$B$8   <- as written in C18  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.5952380952
[19] A="Relative risk of mortality with SAM treatment"
    B  =1/'Treatment effect'!$C$9   <- as written in B19  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.3095975232
    C  =1/'Treatment effect'!$B$9   <- as written in C19  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.2976190476
[20] A="Percentage point reduction in annual mortality among all treated children with MAM"
    B:C  =B8*(1-B18)   <- as written in B20  fmt 0.00%
        values: B=0.01596937927, C=0.0129912856
[21] A="Percentage point reduction in annual mortality among all treated children with SAM"
    B:C  =B9*(1-B19)   <- as written in B21  fmt 0.0%
        values: B=0.07213458075, C=0.05903862807
[23] A="Number of children experiencing treatment change with ALIMA"
[24] A="Annual number of children with MAM who change from no treatment to ALIMA"
    B:C  ='Treatment change'!B22/3   <- as written in B24  fmt #,##0
        values: B=18134.33971, C=18358.57555
[25] A="Annual number of children with SAM who change from no treatment to ALIMA"
    B:C  ='Treatment change'!B23/3   <- as written in B25  fmt #,##0
        values: B=5530.003968, C=21406.31176
[26] A="Annual number of children with MAM who change from government treatment to ALIMA"
    B:C  ='Treatment change'!B24/3   <- as written in B26  fmt #,##0
        values: B=28496.81954, C=1989.799182
[27] A="Annual number of children with SAM who change from government treatment to ALIMA"
    B:C  ='Treatment change'!B25/3   <- as written in B27  fmt #,##0
        values: B=15207.51091, C=3407.805428
[29] A="Deaths averted"
[30] A="Annual number of MAM deaths averted"
    B:C  =(B24*B20)+(B26*(B20-B14))   <- as written in B30  fmt #,##0
        values: B=293.3644594, C=238.7291316
[31] A="Annual number of SAM deaths averted"
    B:C  =(B25*B21)+(B27*(B21-B15))   <- as written in B31  fmt #,##0
        values: B=464.4941994, C=1281.585441
[32] A="Internal and external validity adjustment" [note]
    B:C  =96.8%*0.93   <- as written in B32  fmt 0%
        values: B=0.90024, C=0.90024
[33] A="Annual number of MAM deaths averted, adjusted"
    B:C  =B30*B32   <- as written in B33  fmt #,##0
        values: B=264.098421, C=214.9135135
[34] A="Annual number of SAM deaths averted, adjusted"
    B:C  =B31*B32   <- as written in B34  fmt #,##0
        values: B=418.156258, C=1153.734477
[36] A="Units of value"
[37] A="Value assigned to averting the death of a child via malnutrition treatment"
    B:C  ='Moral weights'!$B11   <- as written in B37  fmt #,##0
        values: B=118.6417, C=118.6417
[38] A="Annual units of value from mortality reduction"
    B:C  =B33*B37+B34*B37   <- as written in B38  fmt #,##0
        values: B=80943.85495, C=162378.7243
[40] A="Development effects"
[41] A="Units of value per child treated from development effects per treatment-year from seasonal malaria chemoprevention" [note]
    B:C  ='Moral weights'!$B$22   <- as written in B41  fmt #,##0.00
        values: B=0.0817, C=0.0817
[42] A="Development effects of malnutrition treatment as a percentage of development effects for seasonal malaria chemoprevention" [note]
    B:C  entered values: B=1.71, C=1.71  fmt 0%
[43] A="Units of value per child changing from no treatment to ALIMA"
    B:C  =B41*B42   <- as written in B43  fmt #,##0.00
        values: B=0.139707, C=0.139707
[44] A="Adjustment for children changing from government treatment to ALIMA" [note]
    B:C  =(B21-B15)/B21   <- as written in B44  fmt #,##0.00
        values: B=0.05979073244, C=0.08840385319
[45] A="Units of value per child changing from government treatment to ALIMA"
    B:C  =B43*B44   <- as written in B45  fmt #,##0.00
        values: B=0.008353183857, C=0.01235063712
[46] A="Total units of value from development effects"
    B:C  =(B43*(B24+B25))+(B45*(B26+B27))   <- as written in B46  fmt #,##0.00
        values: B=3671.144769, C=5622.096968
[47] A="Internal and external validity adjustment" [note]
    B:C  =B32*B6   <- as written in B47  fmt #,##0.00
        values: B=0.3690984, C=0.33218856
[48] A="Adjusted total units of value from development effects"
    B:C  =B46*B47   <- as written in B48  fmt #,##0
        values: B=1355.01366, C=1867.596296
[50] A="Vaccination benefits"
[51] A="Benefits in children who would not have been vaccinated in the absence of the ALIMA program"
[52] A="Total 0-23 month population in ALIMA health districts, 2023"
    B  =89443+81126   <- as written in B52  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=170569
    C  =320824*0.1222   <- as written in C52  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=39204.6928
[53] A="Counterfactual vaccination coverage" [note]
    B:C  =Vaccination!B12   <- as written in B53  fmt 0%
        values: B=0.815, C=0.5771428571
[54] A="Percentage point increase in ultimate vaccination rate of cohort"
    B  =Vaccination!D79   <- as written in B54  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.04906666667
    C  =B54*((1-C53)/(1-B53))   <- as written in C54  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.112152381
[55] A="Number of additional people vaccinated (fully vaccinated equivalents)"
    B:C  =B52*B54   <- as written in B55  fmt #,##0
        values: B=8369.252267, C=4396.899642
[56] A="Number of additional people vaccinated (fully vaccinated equivalents), annualized" [note]
    B:C  =B55/2   <- as written in B56  fmt #,##0
        values: B=4184.626133, C=2198.449821
[57] A="Units of value per child fully vaccinated equivalent, New Incentives" [note]
    B:C  =4578/1123   <- as written in B57  fmt #,##0.0
        values: B=4.076580588, C=4.076580588
[58] A="Double-counting adjustment for vaccination benefits" [note]
    B  =Vaccination!B38   <- as written in B58  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9793208588
    C  =Vaccination!D38   <- as written in C58  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.840418497
[59] A="Units of value from additional vaccination"
    B:C  =B56*B57*B58   <- as written in B59  fmt #,##0
        values: B=16706.2009, C=7531.963241
[61] A="Benefits in children who are vaccinated younger as a result of the ALIMA program"
[62] A="Total 0-23 month population in ALIMA health districts, 2023"
    B:C  =B52   <- as written in B62  fmt #,##0
        values: B=170569, C=39204.6928
[63] A="Vaccination coverage" [note]
    B:C  =B53   <- as written in B63  fmt 0%
        values: B=0.815, C=0.5771428571
[64] A="Number of people that go from receiving government-only vaccination to receiving ALIMA-supported vaccination (fully vaccinated equivalents)"
    B:C  =B62*B63   <- as written in B64  fmt #,##0
        values: B=139013.735, C=22626.70842
[65] A="Number of people that go from receiving government-only vaccination to receiving ALIMA-supported vaccination (fully vaccinated equivalents), annualized" [note]
    B:C  =B64/2   <- as written in B65  fmt #,##0
        values: B=69506.8675, C=11313.35421
[66] A="Units of value per child fully vaccinated equivalent, New Incentives" [note]
    B:C  =4578/1123   <- as written in B66  fmt #,##0.0
        values: B=4.076580588, C=4.076580588
[67] A="Units of value from vaccination"
    B:C  =B65*B66   <- as written in B67  fmt #,##0
        values: B=283350.3468, C=46119.80015
[68] A="Increase in life-saving effect of vaccination when administered 4 months earlier" [note]
    B:C  =Vaccination!B23   <- as written in B68  fmt 0%
        values: B=0.1205704425, C=0.1485707663
[69] A="Double-counting adjustment for vaccination benefits" [note]
    B  =Vaccination!B38   <- as written in B69  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9793208588
    C  =Vaccination!D38   <- as written in C69  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.840418497
[70] A="Adjustment for incomplete coverage by ALIMA" [note]
    B:C  entered values: B=0.7, C=0.7  fmt 0%
[71] A="Internal validity adjustment" [note]
    B:C  entered values: B=0.67, C=0.67  fmt 0%
[72] A="Units of value from vaccinating children at a younger age"
    B:C  =B67*B68*B69*B70*B71   <- as written in B72  fmt #,##0
        values: B=15691.42736, C=2700.780101
[74] A="Total units of value from vaccination"
    B:C  =B59+B72   <- as written in B74  fmt #,##0
        values: B=32397.62827, C=10232.74334
[76] A="Malaria treatment benefits" [note]
[77] A="Annual malaria mortality rate in children under 5, 2019" [note]
    B:C  ='Malaria mortality rates'!B3   <- as written in B77  fmt 0.00%
        values: B=0.003956746132, C=0.00159
[78] A="Annual expected deaths due to malaria in cohort treated for malnutrition"
    B:C  =B77*sum(B24:B27)   <- as written in B78  fmt 0
        values: B=266.5607408, C=71.80836216
[79] A="Percent reduction in probability of malaria death due to test-and-treat for malaria" [note]
    B:C  entered values: B=0.25, C=0.25  fmt 0%
[80] A="Annual number of malaria deaths averted"
    B:C  =B78*B79   <- as written in B80  fmt 0
        values: B=66.6401852, C=17.95209054
[81] A="Value assigned to averting the death of a child via malnutrition treatment"
    B:C  ='Moral weights'!$B11   <- as written in B81  fmt #,##0
        values: B=118.6417, C=118.6417
[82] A="Annual units of value from malaria testing and treatment"
    B:C  =B80*B81   <- as written in B82  fmt #,##0
        values: B=7906.30486, C=2129.86654
[84] A="Adjustments"
[85] A="Total units of value"
    B:C  =B38+B48+B74+B82   <- as written in B85  fmt #,##0
        values: B=122602.8017, C=176608.9305
[86] A="Downside adjustments"
    B:C  ='Downside adjustment'!$B19   <- as written in B86  fmt 0%
        values: B=0.8, C=0.8
[87] A="Excluded effects"
    B  ='Excluded effects'!B12   <- as written in B87  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.41771865
    C  ='Excluded effects'!D12   <- as written in C87  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.196462067
[88] A="Total annual units of value after downside / excluded effects"
    B:C  =B85*B86*B87   <- as written in B88  fmt #,##0
        values: B=139053.0229, C=169044.7088
[89] A="Total annual units of value after leverage and funging adjustment"
    B:C  ='Leverage and funging'!B102   <- as written in B89  fmt #,##0
        values: B=95383.21732, C=112109.6844
[91] A="Intervention cost"
[92] A="Total annual cost (USD)"
    B:C  =Costs!B10/3   <- as written in B92  fmt "$"#,##0
        values: B=2622054.973, C=1863125.373
[93] A="Cost per child treated for malnutrition"
    B:C  =B92/(('Treatment change'!B6+'Treatment change'!B7)/3)   <- as written in B93  fmt "$"#,##0
        values: B=38.9209823, C=41.25382134
[95] A="Results"
[96] A="Units of value per dollar donated"
    B:C  =B89/B92   <- as written in B96  fmt #,##0.000
        values: B=0.03637727595, C=0.06017291483
[97] A="Total units of value per $10,000 donated"
    B:C  =B96*10000   <- as written in B97  fmt #,##0.00
        values: B=363.7727595, C=601.7291483
[98] A="Units of value per $10,000 donated, GiveDirectly" [note]
    B:C  entered values: B=33.5, C=33.5  fmt #,##0.0
[99] A="Cost-effectiveness in multiples of GiveDirectly"
    B:C  =B97/B98   <- as written in B99  fmt #,##0.0
        values: B=10.85888834, C=17.96206413
[101] A="Contribution of each outcome to overall cost-effectiveness"
[102] A="Percent of cost-effectiveness coming from mortality reduction"
    B:C  =B38/(B38+B48+B74+B82)   <- as written in B102  fmt 0%
        values: B=0.6602121143, C=0.9194253306
[103] A="Percent of cost-effectiveness coming from development effects"
    B:C  =B48/(B38+B48+B74+B82)   <- as written in B103  fmt 0%
        values: B=0.01105206114, C=0.01057475571
[104] A="Percent of cost-effectiveness coming from vaccination"
    B:C  =B74/(B38+B48+B74+B82)   <- as written in B104  fmt 0%
        values: B=0.2642486779, C=0.05794012407
[105] A="Percent of cost-effectiveness coming from malaria testing and treatment"
    B:C  =B82/(B38+B48+B74+B82)   <- as written in B105  fmt 0%
        values: B=0.06448714669, C=0.01205978959
[108] A="Sensitivity analysis 1: no vaccination benefits"
[109] A="Cost-effectiveness in multiples of GiveDirectly"
    B:C  =B99*(B102+B103+B105)   <- as written in B109  fmt 0.0
        values: B=7.989441455, C=16.9213399
[111] A="Pp reduction in mortality as a result of MAM treatment - for reference only"
    B:C  =B8*(1-B12)*B32   <- as written in B111  fmt 0.0%
        values: B=0.01425716651, C=0.01159228732
[112] A="Pp reduction in mortality as a result of SAM treatment - for reference only"
    B:C  =B9*(1-B13)*B32   <- as written in B112  fmt 0.0%
        values: B=0.06105571838, C=0.04845036393
```
