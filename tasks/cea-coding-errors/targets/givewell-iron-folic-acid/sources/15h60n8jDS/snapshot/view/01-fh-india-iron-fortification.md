# FH (India) Iron fortification

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="3-year grant (2022-2025)" | C="Steady state" [note]
[2] A="Anemia morbidity averted"
[3] A="Adjustment for decline in anemia and iron deficiency from 3-year grant period to steady state" [note]
    B  entered values: B=1  fmt 0.00
    C  =average(Counterfactual!D133,Counterfactual!G58)   <- as written in C3  fmt 0.00
        values: C=0.895671482
[4] A="Annual YLDs per person attributed to dietary iron deficiency in India" [note]
    B:C  =Counterfactual!$B$212/100000*B3   <- as written in B4  fmt 0.0000
        values: B=0.00544979194, C=0.004881223223
[5] A="Relative risk of iron deficiency with iron fortification from academic literature" [note]
    B:C  entered values: B=0.48, C=0.48  fmt 0%
[6] A="Implied discount factor for difference in effectiveness of FH's program compared to academic literature on fortification"
    B:C  =(1-B7)/(1-B5)   <- as written in B6  fmt 0%
        values: B=1.153846154, C=1.153846154
[7] A="Adjusted relative risk of iron deficiency with iron fortification in FH's program" [note]
    B:C  entered values: B=0.4, C=0.4  fmt 0%
[8] A="Internal validity adjustment for iron deficiency" [note]
    B:C  entered values: B=0.9, C=0.9  fmt 0%
[9] A="External validity adjustment for iron deficiency" [note]
    B:C  entered values: B=1, C=1  fmt 0%
[10] A="Annual iron deficiency YLDs per person averted by iron fortification"
    B:C  =B4*(1-B7)*B8*B9   <- as written in B10  fmt 0.0000
        values: B=0.002942887647, C=0.002635860541
[11] A="Value assigned to 1 YLD averted" [note]
    B:C  entered values: B=2.3, C=2.3  fmt 0.0
[12] A="Units of value per beneficiary"
    B:C  =B10*B11   <- as written in B12  fmt 0.0000
        values: B=0.006768641589, C=0.006062479243
[14] A="Cognitive benefits in children"
[15] A="Percent of population that's 0-14 years old" [note]
    B:C  entered values: B=0.309, C=0.309  fmt 0.0%
[16] A="Proportion of children under 5 with dietary iron deficiency" [note]
    B:C  =Counterfactual!$B$203*B3   <- as written in B16  fmt 0.0%
        values: B=0.1991534378, C=0.1783760548
[17] A="Proportion of children 5 to 14 with dietary iron deficiency" [note]
    B:C  =Counterfactual!$C$203*B3   <- as written in B17  fmt 0.0%
        values: B=0.1901341589, C=0.1702977439
[18] A="Proportion of children 0-14 with dietary iron deficiency" [note]
    B:C  =((B16*0.303)+(B17*0.697))   <- as written in B18  fmt 0.0%
        values: B=0.1928670004, C=0.1727454721
[19] A="Increase in IQ from iron supplementation in children with anemia (standard deviations)" [note]
    B:C  entered values: B=0.3, C=0.3
[20] A="Internal validity adjustment for IQ in children" [note]
    B:C  entered values: B=0.7, C=0.7  fmt 0%
[21] A="External validity adjustment for IQ in children" [note]
    B:C  entered values: B=0.7, C=0.7  fmt 0%
[22] A="Adjustment for lower effectiveness of iron fortification vs. supplementation" [note]
    B:C  =(1-B7)/(1-21%)   <- as written in B22  fmt 0.0%
        values: B=0.7594936709, C=0.7594936709
[23] A="IQ points per standard deviation" [note]
    B:C  entered values: B=15, C=15
[24] A="Increase in IQ from iron fortification in children with iron deficiency (points)"
    B:C  =B19*B23*B20*B21*B22   <- as written in B24  fmt 0.00
        values: B=1.674683544, C=1.674683544
[25] A="Percentage increase in wages/consumption for every 1 point increase in IQ" [note]
    B:C  entered values: B=0.0067, C=0.0067  fmt 0.0%
[26] A="Adjustment to amortize benefits" [note]
    B:C  entered values: B=0.1, C=0.1  fmt 0.0%
[27] A="Percent of cognitive benefit that is retained into adulthood" [note]
    B:C  entered values: B=0.33, C=0.33  fmt 0%
[28] A="Multiplier for resource sharing" [note]
    B:C  entered values: B=2, C=2
[29] A="Percent increase in consumption from one year of iron fortification (cohort mean)"
    B:C  =B24*B25*B26*B27*B28*B15*B18   <- as written in B29  fmt 0.000%
        values: B=4.413345185e-05, C=3.952907423e-05
[30] A="Mean increase in annual ln(consumption)"
    B:C  =LN(1+B29)-LN(1)   <- as written in B30  fmt 0.00000
        values: B=4.4132478e-05, C=3.952829297e-05
[31] A="Mean number of years between supplementation and initial consumption benefits" [note]
    B:C  entered values: B=11, C=11
[32] A="Median duration of consumption benefits" [note]
    B:C  entered values: B=40, C=40
[33] A="Discount rate" [note]
    B:C  entered values: B=0.04, C=0.04  fmt 0%
[34] A="Present value of lifetime benefits"
    B:C  =PV(B33,B31+B32,-B30)-PV(B33,B31,-B30)   <- as written in B34  fmt #,##0.0000
        values: B=0.0005674116447, C=0.0005082155986
[35] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" [note]
    B:C  entered values: B=1.44, C=1.44  fmt 0.00
[36] A="Units of value per beneficiary"
    B:C  =B34*B35   <- as written in B36  fmt 0.00000
        values: B=0.0008170727683, C=0.000731830462
[38] A="Cognitive benefits in adults"
[39] A="Proportion of cohort of income-earning age" [note]
    B:C  =63.6%   <- as written in B39  fmt 0%
        values: B=0.636, C=0.636
[40] A="Proportion of working-age adults that have dietary iron deficiency" [note]
    B:C  =Counterfactual!$D$203*B3   <- as written in B40  fmt 0.0%
        values: B=0.2383103438, C=0.2134477788
[41] A="Increase in IQ from iron supplementation in adults with anemia (standard deviations)" [note]
    B:C  entered values: B=0.35, C=0.35
[42] A="Internal validity adjustment for IQ in adults" [note]
    B:C  entered values: B=0.85, C=0.85  fmt 0%
[43] A="External validity adjustment for IQ in adults" [note]
    B:C  entered values: B=0.6, C=0.6  fmt 0%
[44] A="Adjustment for lower effectiveness of iron fortification vs. supplementation" [note]
    B:C  =(1-B7)/(1-21%)   <- as written in B44  fmt 0.0%
        values: B=0.7594936709, C=0.7594936709
[45] A="IQ points per standard deviation" [note]
    B:C  entered values: B=15, C=15
[46] A="Increase in IQ from iron fortification in average adult (points)"
    B:C  =B39*B40*B41*B42*B43*B44*B45   <- as written in B46  fmt 0.00
        values: B=0.3082149125, C=0.2760593074
[47] A="Percentage increase in wages/consumption for every 1 point increase in IQ" [note]
    B:C  entered values: B=0.0067, C=0.0067  fmt 0.0%
[48] A="Multiplier for resource sharing" [note]
    B:C  entered values: B=2, C=2
[49] A="Percentage increase in consumption from iron fortification in average adult"
    B:C  =B46*B47*B48   <- as written in B49  fmt 0.00%
        values: B=0.004130079827, C=0.003699194719
[50] A="Increase in annual ln(consumption)"
    B:C  =LN(1+B49)-LN(1)   <- as written in B50  fmt 0.0000
        values: B=0.004121574458, C=0.003692369525
[51] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" [note]
    B:C  entered values: B=1.44, C=1.44  fmt 0.00
[52] A="Units of value per beneficiary"
    B:C  =B50*B51   <- as written in B52  fmt 0.000
        values: B=0.005935067219, C=0.005317012116
[54] A="Intervention cost"
[55] A="Annual cost per person (nominal USD)" [note]
    B  ='Annual cost per person'!B6   <- as written in B55  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.6844736997
    C  ='Annual cost per person'!B17   <- as written in C55  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.4262054343
[56] A="Adjustment to account for Fortify Health growing slower than anticipated" [note]
    B:C  entered values: B=1.25, C=1.05  fmt #,##0.00
[57] A="Annual cost per person (nominal USD), with adjustment"
    B:C  =B55*B56   <- as written in B57  fmt "$"#,##0.00
        values: B=0.8555921246, C=0.4475157061
[59] A="Results"
[60] A="Units of value per dollar donated"
    B:C  =(B12+B36+B52)/B57   <- as written in B60  fmt #,##0.00
        values: B=0.01580283547, C=0.02706345645
[61] A="Total units of value per $10,000 donated"
    B:C  =B60*10000   <- as written in B61  fmt #,##0.00
        values: B=158.0283547, C=270.6345645
[62] A="Cost-effectiveness, multiples of cash transfers from GiveDirectly" [note]
    B:C  =B61/34.4   <- as written in B62  fmt #,##0.0
        values: B=4.593847521, C=7.867283852
[64] A="Contribution of each outcome to overall cost-effectiveness"
[65] A="Percent of value coming from anemia morbidity averted"
    B:C  =B12/(B12+B36+B52)   <- as written in B65  fmt 0%
        values: B=0.5006102311, C=0.5005629718
[66] A="Percent of value coming from cognitive benefits in children"
    B:C  =B36/(B12+B36+B52)   <- as written in B66  fmt 0%
        values: B=0.06043088291, C=0.06042531714
[67] A="Percent of value coming from cognitive benefits in adults"
    B:C  =B52/(B12+B36+B52)   <- as written in B67  fmt 0%
        values: B=0.438958886, C=0.4390117111
```
