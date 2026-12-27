# Intraorg funging adjustment - P

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Additional Philippines funding attributable to grant expansion"
[2] H="Total: 2024-2028" | I="Notes"
    B:G  entered values: B=2023, C=2024, D=2025, E=2026, F=2027, G=2028
[3] A="Philippines budget, no expansion" | I="Based on conversations with MiracleFeet, we assume that absent this grant the Philippines program would be maintained at FY2023 levels using unrestricted funding."
    B  =SUm('Children treated by country'!K6, 'Children treated by country'!K13)   <- as written in B3  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=252613
    C:G  =B3   <- as written in C3  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=252613, D=252613, E=252613, F=252613, G=252613
    H  =SUM(C3:G3)   <- as written in H3  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=1263065
[4] A="Philippines budget, with grant expansion" | B="-" | I="Philippines budget with 5 year grant"
    C:G  ='Children treated by country'!B6   <- as written in C4  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=346014.94, D=415539.36, E=508038.38, F=541258.92, G=541258.92
    H  =SUM(C4:G4)   <- as written in H4  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=2352110.52
[5] A="Portion of Philippines budget that would be funded absent this grant" | B="-"
    C:H  =C3/C4   <- as written in C5  fmt 0.0%
        values: C=0.7300638522, D=0.6079159385, E=0.4972321186, F=0.4667137864, G=0.4667137864, H=0.5369921988
[7] A="Increase in cost effectiveness (CE) caused by the expansion of the Philippines program"
[8] A="Cost per child treated - year 1 of grant" | C="Assumes that 560 infants would be enrolled; see "Children treated by country" sheet."
    B  ='Children treated by country'!B8   <- as written in B8  fmt "$"#,##0
        values: B=596.8347391
[9] A="Cost per child treated - whole grant period" | C="See "Children treated by country" sheet"
    B  ='Children treated by country'!G8   <- as written in B9  fmt "$"#,##0
        values: B=423.6891867
[11] A="Lower scale Philippines program is X as cost-effective as expanded program" [note]
    B  =B17/C17   <- as written in B11  fmt 0.0%
        values: B=0.7098936421
[14] B="Year 1 of grant" | C="Final year of grant"
[15] A="Cost-effectiveness summary"
[16] A="Cost per child treated (including overhead costs)"
    B  =B8   <- as written in B16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=596.8347391
    C  =B9   <- as written in C16  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=423.6891867
[17] A="Cost-effectiveness of Philippines program (x cash)"
    B:C  =B90   <- as written in B17  fmt 0
        values: B=6.166916095, C=8.687098643
[18] A="Full cost-effectiveness (CE) calculations"
[19] A="Cost per child (including overhead costs)"
    B:C  =B16   <- as written in B19  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=596.8347391, C=423.6891867
[20] A="Grant amount, including overhead costs but excluding enhanced M&E"
    B:C  =1000000   <- as written in B20  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=1000000, C=1000000
[21] A="Adjustment for optimism in targets" [note]
    B:C  entered values: B=1, C=1  fmt 0%
[22] A="Number of infant clubfoot cases treated"
    B:C  =B20/(B19/B21)   <- as written in B22  fmt #,##0
        values: B=1675.505688, C=2360.220726
[23] A="Intuition check: Average cost per infant treated"
    B:C  =B20/B22   <- as written in B23  fmt 0
        values: B=596.8347391, C=423.6891867
[25] A="Government costs"
[26] A="Government costs as a portion of NGO costs"
    B:C  entered values: B=0.2, C=0.2  fmt 0%
[27] A="Government costs per child treated"
    B:C  =B23*B26   <- as written in B27  fmt "$"#,##0
        values: B=119.3669478, C=84.73783734
[28] A="Total NGO costs"
    B:C  =B20   <- as written in B28  fmt "$"#,##0
        values: B=1000000, C=1000000
[29] A="Total Government costs"
    B:C  =B27*B22   <- as written in B29  fmt "$"#,##0
        values: B=200000, C=200000
[30] A="Total costs to treat clubfoot cases"
    B:C  =sum(B28:B29)   <- as written in B30  fmt "$"#,##0
        values: B=1200000, C=1200000
[32] A="Prevalence of bilateral clubfoot among treated cases" [note]
    B:C  entered values: B=0.5, C=0.5  fmt 0%
[33] A="Percent of treated children who would have counterfactually been treated without NGO support"
    B:C  entered values: B=0.15, C=0.15  fmt 0%
[34] A="Marginal number of bilateral cases treated as a result of NGO support"
    B:C  =B22*B32*(1-B33)   <- as written in B34  fmt #,##0
        values: B=712.0899173, C=1003.093809
[35] A="Marginal number of unilateral cases treated as a result of NGO support"
    B:C  =B22*(1-B32)*(1-B33)   <- as written in B35  fmt #,##0
        values: B=712.0899173, C=1003.093809
[37] A="Counterfactual burden of disability"
[38] A="Bilateral clubfoot disability weight" [note]
    B:C  entered values: B=0.237, C=0.237
[39] A="Unilateral clubfoot disability weight as percent of bilateral"
    B:C  entered values: B=0.75, C=0.75  fmt 0%
[40] A="Unilateral clubfoot disability weight"
    B:C  =B39*B38   <- as written in B40  fmt 0.000
        values: B=0.17775, C=0.17775
[41] A="Intuition check: Disability weight of severe osteoarthritis of the hip" [note]
    B:C  entered values: B=0.165, C=0.165
[42] A="Life expectancy at birth, low SDI countries, 2019" [note]
    B:C  entered values: B=66, C=66
[43] A="Expected years of clubfoot disability averted per successful treatment" [note]
    B:C  =B42-4   <- as written in B43
        values: B=62, C=62
[45] A="Adjustments for partial efficacy and relapse"
[46] A=""Initial correction" rates in programmatic settings" [note]
    B:C  entered values: B=0.78, C=0.78  fmt 0%
[47] A="Percent of treated patients experiencing relapse"
    B:C  entered values: B=0.47, C=0.47  fmt 0%
[48] A="Years after completion of treatment at which patients experience relapse" [note]
    B:C  =14.5/2   <- as written in B48
        values: B=7.25, C=7.25
[49] A="Years lived post-relapse"
    B:C  =B43-B48   <- as written in B49  fmt 0
        values: B=54.75, C=54.75
[50] A="Percent of disability-adjusted life years (DALYs) averted for relapsed foot without further intervention" [note]
    B:C  entered values: B=0.05, C=0.05  fmt 0%
[52] A="Disability-adjusted life years (DALYs) averted"
[53] A="DALYs averted by treating one bilateral case of clubfoot, without relapse"
    B:C  =B43*B38*B46   <- as written in B53  fmt 0.0
        values: B=11.46132, C=11.46132
[54] A="DALYs averted by treating one unilateral case of clubfoot, without relapse"
    B:C  =B43*B40*B46   <- as written in B54  fmt 0.0
        values: B=8.59599, C=8.59599
[55] A="DALYs averted by treating one bilateral case of clubfoot, with relapse"
    B:C  =B38*B46*(B48+B50*B49)   <- as written in B55  fmt 0.0
        values: B=1.84628925, C=1.84628925
[56] A="DALYs averted by treating one unilateral case of clubfoot, with relapse"
    B:C  =B40*B46*(B48+B49*B50)   <- as written in B56  fmt 0.0
        values: B=1.384716938, C=1.384716938
[58] A="Total DALYs averted by treating bilateral cases without relapse"
    B:C  =B53*B34*(1-B47)   <- as written in B58  fmt #,##0
        values: B=4325.589918, C=6093.29294
[59] A="Total DALYs averted by treating unilateral cases without relapse"
    B:C  =B54*B35*(1-B47)   <- as written in B59  fmt #,##0
        values: B=3244.192438, C=4569.969705
[60] A="Total DALYs averted by treating bilateral cases with relapse"
    B:C  =B55*B34*B47   <- as written in B60  fmt #,##0
        values: B=617.9202609, C=870.4406184
[61] A="Total DALYs averted by treating unilateral cases with relapse"
    B:C  =B56*B35*B47   <- as written in B61  fmt #,##0
        values: B=463.4401957, C=652.8304638
[63] A="Total DALYs averted with $1,000,000 grant"
    B:C  =SUM(B58:B61)   <- as written in B63  fmt #,##0
        values: B=8651.142812, C=12186.53373
[64] A="Value of averting one year of life lived with disease/disability (YLD)" [note]
    B:C  entered values: B=2.3, C=2.3
[65] A="Total units of value from DALYs averted with $1,000,000 grant"
    B:C  =B63*B64   <- as written in B65  fmt #,##0
        values: B=19897.62847, C=28029.02757
[66] A="Income effects from treatment" [note]
[67] A="Increase in adult income from treating bilateral clubfoot case without relapse" [note]
    B:C  entered values: B=0.25, C=0.25  fmt 0%
[68] A="Increase in adult income from treating unilateral clubfoot case without relapse" [note]
    B:C  entered values: B=0.15, C=0.15  fmt 0%
[69] A="Treatment effect of treating bilateral case on ln(income)"
    B:C  =ln(1+B67)-ln(1)   <- as written in B69  fmt #,##0.000
        values: B=0.2231435513, C=0.2231435513
[70] A="Treatment effect of treating unilateral case on ln(income)"
    B:C  =ln(1+B68)-ln(1)   <- as written in B70  fmt #,##0.000
        values: B=0.1397619424, C=0.1397619424
[71] A="Discount rate"
    B:C  entered values: B=0.04, C=0.04  fmt 0%
[72] A="Average number of years between treatment and the beginning of long-term benefits" [note]
    B:C  =16-1   <- as written in B72  fmt #,##0
        values: B=15, C=15
[73] A="Benefit on one year's income for bilateral treatment (discounted back because of delay between treatment and working for income)"
    B:C  =B69/(1+B71)^B72   <- as written in B73  fmt 0.000
        values: B=0.1239036931, C=0.1239036931
[74] A="Benefit on one year's income for unilateral treatment (discounted back because of delay between treatment and working for income)"
    B:C  =B70/(1+B71)^B72   <- as written in B74  fmt 0.000
        values: B=0.07760484543, C=0.07760484543
[75] A="Duration of long-term income benefits of treatment (in years)" [note]
    B:C  =B42-16   <- as written in B75  fmt #,##0
        values: B=50, C=50
[77] A="Present value of lifetime benefits from bilateral treatment (in terms of increases in ln(income))"
    B:C  =pv(B71,B75,-B73,,1)   <- as written in B77  fmt 0.000
        values: B=2.768190889, C=2.768190889
[78] A="Present value of lifetime benefits from unilateral treatment (in terms of increases in ln(income))"
    B:C  =pv(B71,B75,-B74,,1)   <- as written in B78  fmt #,##0.00
        values: B=1.733806481, C=1.733806481
[79] A="Multiplier for resource sharing within households" [note]
    B:C  entered values: B=2, C=2  fmt #,##0
[80] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:C  entered values: B=1.44, C=1.44
[82] A="Units of value from increased consumption from treating bilateral cases without relapse"
    B:C  =B80*B79*B77*B34*(1-B47)   <- as written in B82  fmt #,##0
        values: B=3008.840934, C=4238.439049
[83] A="Units of value from increased consumption from treating unilateral cases without relapse"
    B:C  =B80*B79*B78*B35*(1-B47)   <- as written in B83  fmt #,##0
        values: B=1884.5333, C=2654.669923
[84] A="Total units of value from increased consumption from treating clubfoot cases without relapse"
    B:C  =sum(B82:B83)   <- as written in B84  fmt #,##0
        values: B=4893.374234, C=6893.108972
[86] A="Initial cost-effectiveness estimate"
[87] A="Total units of value from clubfoot treatment funded by $1,000,000 grant"
    B:C  =sum(B65,B84)   <- as written in B87  fmt #,##0
        values: B=24791.0027, C=34922.13654
[88] A="Units of value generated per dollar spent"
    B:C  =B87/B30   <- as written in B88  fmt #,##0.000
        values: B=0.02065916892, C=0.02910178045
[89] A="Units of value generated per dollar spent by GiveDirectly's cash transfer program" [note]
    B:C  entered values: B=0.00335, C=0.00335  fmt 0.00000
[90] A="Cost-effectiveness in multiples of GiveDirectly's cash transfers (x cash)"
    B:C  =B88/B89   <- as written in B90  fmt 0
        values: B=6.166916095, C=8.687098643
```
