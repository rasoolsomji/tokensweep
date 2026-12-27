# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] G="25th-75th percentile" [note] | H="Cost-effectiveness over this range" [note]
    F  ='Main CEA'!B1   <- as written in F1
        values: F=Nigeria, Gombe state (Taimaka)
[3] C="Grant"
[4] E="Grant size to charity"
    F  =Costs!B1   <- as written in F4  fmt "$"#,##0
        values: F=4787985.2
[5] E="Cost per child (illustrative only)"
    F  =F4/F9   <- as written in F5  fmt "$"#,##0
        values: F=105.4065076
[7] C="Benefits from reducing mortality among malnourished children"
[8] C="Number of additional children receiving treatment as a result of the program"
[9] E="Number of severely malnourished children treated" | G="20,000- 70,000" | H="4-13x"
    F  ='Treatment change'!B7   <- as written in F9  fmt #,##0
        values: F=45424
[10] E="Proportion of children reached who would have received government treatment in the absence of Taimaka"
    F  ='Treatment change'!B11   <- as written in F10  fmt 0%
        values: F=0.0465520683
[11] E="Number of additional children receiving treatment as a result of the program"
    F  =F9*(1-F10)   <- as written in F11  fmt #,##0
        values: F=43309.41885
[12] C="Annual mortality rate from all causes among children 6-59 months with untreated malnutrition"
[13] E="Annual mortality rate from all causes among children 6-59 months with untreated malnutrition - initial estimate"
    F  ='Main CEA'!B5   <- as written in F13  fmt 0.0%
        values: F=0.1321771
[14] E="Annual mortality rate from all causes among children 6-59 months with untreated malnutrition - plausibility discount"
    F  ='Main CEA'!B6   <- as written in F14  fmt 0%
        values: F=0.3286322691
[15] E="Annual mortality rate from all causes among children 6-59 months with untreated malnutrition - best guess" | G="3%-8%" | H="6-16x"
    F  =F13*F14   <- as written in F15  fmt 0.0%
        values: F=0.04343766029
[17] E="Sensitivity checks on plausibility discount - illustrative only; change input in source sheets to test effect on CEA"
[18] E="Prevalence of untreated severe acute malnutrition"
    F  ='Untreated mortality'!G61*(1-'Untreated mortality'!E61)   <- as written in F18  fmt 0%
        values: F=0.03487171526
[19] E="Prevalence of untreated moderate acute malnutrition"
    F  ='Untreated mortality'!H61*(1-'Untreated mortality'!D61)   <- as written in F19  fmt 0%
        values: F=0.09235959574
[20] E="ICF - severe acute malnutrition"
    F  ='Incidence correction factor (IC'!C10   <- as written in F20  fmt #,##0.00
        values: F=8
[21] E="ICF - moderate acute malnutrition"
    F  ='Incidence correction factor (IC'!F11   <- as written in F21  fmt #,##0.00
        values: F=4.181130157
[23] C="Malnutrition treatment's effect on mortality"
[24] E="Reduction in all-cause mortality from receiving NGO-supported malnutrition treatment, instead of no treatment" | G="15%-70%" | H="2-10x"
    F  =(1-'Main CEA'!B19)*'Main CEA'!B32   <- as written in F24  fmt 0%
        values: F=0.5949166667
[25] E="Increased reduction in all-cause mortality from receiving NGO-supported malnutrition treatment, instead of standard treatment"
    F  ='Main CEA'!B21/'Main CEA'!B15-1   <- as written in F25  fmt 0%
        values: F=0.09697699304
[26] E="Total number of deaths averted among malnourished children"
    F  =(F11*F15*F24)+(F9*F10*F15*F25)   <- as written in F26  fmt #,##0
        values: F=1128.100398
[28] C="Malnutrition treatment's effect on income increases"
[29] E="Ratio of value generated from income increases to value generated from mortalities averted"
    F  ='Main CEA'!B43   <- as written in F29  fmt #,##0.00
        values: F=0.2015
[31] C="Percentage of program impact coming from different benefits"
[32] E="Reduced mortality among malnourished children"
    F  =1/(1+F29)   <- as written in F32  fmt 0%
        values: F=0.8322929671
[33] E="Income increases in later life"
    F  =1-F32   <- as written in F33  fmt 0%
        values: F=0.1677070329
[35] C="Supplemental adjustments"
[36] E="Adjustment for additional program benefits and downsides"
    F  =product('Main CEA'!B49:B50)-1   <- as written in F36  fmt "+"0%;"-"0%;
        values: F=-0.02045637367
[37] E="Adjustment for leverage/funging"
    F  ='Main CEA'!B52/'Main CEA'!B51-1   <- as written in F37  fmt "+"0%;"-"0%;
        values: F=-0.09906706939
[39] C="Final cost-effectiveness estimate"
[40] E="Moral value of averting the death of a person under age five"
    F  ='Main CEA'!B37   <- as written in F40  fmt #,##0
        values: F=117.59366
[41] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" [note]
    F  =((F26*F40)/F4/('Main CEA'!B62/10000))/F32*(1+F36)*(1+F37)   <- as written in F41  fmt #,##0.0
        values: F=8.769484676
```
