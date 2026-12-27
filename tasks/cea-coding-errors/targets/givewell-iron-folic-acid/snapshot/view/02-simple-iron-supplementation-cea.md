# Simple iron supplementation CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="India" | C="Bihar" | D="Uttar Pradesh"
[2] A="Grant size"
    B:D  ='Iron supplementation CEA'!D5   <- as written in B2  fmt "$"#,##0
        values: B=1000000, C=4029538.978, D=5024141.022
[3] A="Anemia morbidity averted"
[4] A="Annual cost per person"
    B:D  ='Iron supplementation CEA'!D9   <- as written in B4  fmt "$"#,##0.00
        values: B=0.42, C=0.81, D=0.81
[5] A="Number of people reached"
    B:D  =B2/B4   <- as written in B5  fmt #,##0
        values: B=2380952.381, C=4974739.48, D=6202643.237
[6] A="Annual anemia years lived with disability (YLDs) in this population in absence of an iron supplementation program"
    B:D  ='Iron supplementation CEA'!D15*('Iron supplementation CEA'!D12/100000)   <- as written in B6  fmt #,##0
        values: B=33676.7619, C=79653.61736, D=95226.95192
[7] A="Reduction in anemia prevalence from iron supplementation (trials included in Low et al. 2013)"
    B:D  ='Iron supplementation CEA'!D17   <- as written in B7  fmt 0%
        values: B=0.5, C=0.5, D=0.5
[8] A="Internal validity adjustment"
    B:D  ='Iron supplementation CEA'!D31   <- as written in B8  fmt 0%
        values: B=-0.1, C=-0.1, D=-0.1
[9] A="External validity adjustment"
    B:D  ='Iron supplementation CEA'!D32   <- as written in B9  fmt 0%
        values: B=-0.103982434, C=-0.1265320323, D=-0.1105311102
[10] A="Adjusted reduction in anemia from iron fortification"
    B:D  =B7*(1+B8)*(1+B9)   <- as written in B10  fmt 0%
        values: B=0.4032079047, C=0.3930605855, D=0.4002610004
[11] A="Annual anemia YLDs (all ages) averted by iron fortification"
    B:D  =B6*B10   <- as written in B11  fmt #,##0
        values: B=13578.7366, C=31308.69748, D=38115.63504
[12] A="Units of value assigned to 1 YLD averted"
    B:D  ='Iron supplementation CEA'!D36   <- as written in B12
        values: B=2.3, C=2.3, D=2.3
[13] A="Cost-effectiveness from anemia morbidity averted only"
    B:D  =B11*B12/B2/'Iron supplementation CEA'!D67   <- as written in B13  fmt #,##0.0
        values: B=9.310208434, C=5.327330969, D=5.201653018
[14] A="Development effects"
[15] A="Estimate of income increase per year of iron fortification among iron-deficient population, current program settings"
    B:D  ='Iron fortification CEA'!D54   <- as written in B15  fmt 0.00%
        values: B=0.001339285714, C=0.001339285714, D=0.001339285714
[16] A="Adjustment for higher effectiveness of iron supplementation vs. fortification"
    B:D  ='Iron supplementation CEA'!D40   <- as written in B16  fmt 0%
        values: B=1.64240251, C=1.625469932, D=1.634195393
[17] A="Estimate of income increase per year of iron supplementation among iron-deficient population, program settings"
    B:D  =B15*B16   <- as written in B17  fmt 0.00%
        values: B=0.002199646218, C=0.002176968659, D=0.002188654544
[18] A="Present value of total lifetime benefits per person with dietary iron deficiency among people under age 15 (units of increase in ln(income)"
    B:D  ='Iron supplementation CEA'!D49   <- as written in B18  fmt #,##0.00
        values: B=0.06110999267, C=0.06048065522, D=0.06080495843
[19] A="Proportion of children in current programs who would benefit (with baseline dietary iron deficiency)"
    B:D  ='Iron supplementation CEA'!D50   <- as written in B19  fmt 0%
        values: B=0.34905005, C=0.4083608, D=0.3970374
[20] A="Total present value of units of increase in units of annual ln(income) among people under age 15"
    B:D  ='Iron supplementation CEA'!D53   <- as written in B20  fmt #,##0
        values: B=13736.55037, C=33232.10971, D=40501.79335
[21] A="Units of value assigned to increasing ln(income) for one person for one year"
    B:D  ='Iron supplementation CEA'!D54   <- as written in B21  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041
[22] A="Cost-effectiveness from development effects only"
    B:D  =B20*B21/B2/'Iron supplementation CEA'!D67   <- as written in B22  fmt #,##0.0
        values: B=5.907781517, C=3.54690286, D=3.467042578
[23] A="Benefit streams (% of total)"
[24] A="Anemia morbidity averted"
    B:D  ='Iron supplementation CEA'!D74   <- as written in B24  fmt 0%
        values: B=0.6117896295, C=0.600314469, D=0.6000502567
[25] A="Development effects"
    B:D  ='Iron supplementation CEA'!D75   <- as written in B25  fmt 0%
        values: B=0.3882103705, C=0.399685531, D=0.3999497433
[26] A="Supplemental adjustments"
[27] A="Supplemental adjustments"
    C:D  =sum('Iron supplementation CEA'!E58:E63)   <- as written in C27  fmt 0%
        values: C=-0.01, D=-0.01
[28] A="Leverage and funging"
    C:D  =('Iron supplementation CEA'!E70-'Iron supplementation CEA'!E68)/'Iron supplementation CEA'!E68   <- as written in C28  fmt 0%
        values: C=0.966440588, D=0.9831330969
[29] A="Cost-effectiveness estimates"
[30] A="Cost-effectiveness, in multiples of cash transfers"
    B  =B13/B24*(1+B27)   <- as written in B30  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=15.21798995
    C:D  =C13/C24*(1+C27)*(1+C28)   <- as written in C30  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=17.27614705, D=17.01926537
```
