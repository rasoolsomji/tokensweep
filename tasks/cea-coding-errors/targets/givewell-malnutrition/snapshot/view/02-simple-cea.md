# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] G="25th-75th percentile" [note] | H="Cost-effectiveness over this range" [note]
    F  ='Main CEA'!B1   <- as written in F1
        values: F=Niger, Dakoro and Mirriah departments
[3] C="Grant"
[4] E="Grant size to charity"
    F  =Costs!B10   <- as written in F4  fmt "$"#,##0
        values: F=7866164.92
[5] E="Total program cost (includes contributions from government and other philanthropic funders)"
    F  ='Leverage and funging'!B20*3   <- as written in F5  fmt "$"#,##0
        values: F=13622610.84
[7] C="Benefits from reducing mortality among malnourished children"
[8] E="Cost per malnourished child reached"
    F  =F5/sum('Treatment change'!B6:B7)   <- as written in F8  fmt "$"#,##0
        values: F=67.40329
[9] E="Number of malnourished children reached" | G="150,000 - 250,000" | H="8x - 13x"
    F  =F5/F8   <- as written in F9  fmt #,##0
        values: F=202106.0224
[10] E="Proportion of children reached who would have received government treatment in the absence of the charity's program" | G="80% - 40%" | H="7x - 17x"
    F  =sum('Treatment change'!B24:B25)/F9   <- as written in F10  fmt 0%
        values: F=0.6487337181
[11] E="Number of additional children receiving treatment as a result of the program"
    F  =F9*(1-F10)   <- as written in F11  fmt #,##0
        values: F=70993.03102
[12] E="Annual mortality rate from all causes among children 6-59 months with untreated malnutrition" | G="3% - 9%" | H="6x - 17x"
    F  =sumproduct('Main CEA'!B8:B9,'Treatment change'!B6:B7)/sum('Treatment change'!B6:B7)   <- as written in F12  fmt 0.0%
        values: F=0.05878396968
[13] E="Reduction in all-cause mortality from receiving NGO-supported malnutrition treatment, instead of no treatment" | G="25% -70%" | H="7x - 16x"
    F  =(sumproduct('Main CEA'!B24:B25,'Main CEA'!B20:B21)*'Main CEA'!B32*3)/(F11*F12)   <- as written in F13  fmt 0%
        values: F=0.4455618871
[14] E="Increased reduction in all-cause mortality from receiving NGO-supported malnutrition treatment, instead of standard treatment" | G="0% - 15%" | H="10x - 16x"
    F  =((sumproduct('Main CEA'!B26:B27,'Main CEA'!B20:B21)-sumproduct('Main CEA'!B26:B27,'Main CEA'!B14:B15))*'Main CEA'!B32*3)/(F9*F10*F12)   <- as written in F14  fmt 0%
        values: F=0.02430434721
[15] E="Total number of deaths averted among malnourished children"
    F  =(F11*F12*F13)+(F9*F10*F12*F14)   <- as written in F15  fmt #,##0
        values: F=2046.764037
[17] C="Initial cost-effectiveness estimate (malnutrition-related mortality benefits only)"
[18] E="Cost per under-five death averted due to malnutrition treatment"
    F  =F5/F15   <- as written in F18  fmt "$"#,##0
        values: F=6655.682135
[19] E="Moral value of averting the death of a person under age five"
    F  ='Main CEA'!B37   <- as written in F19  fmt #,##0
        values: F=118.6417
[20] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program (malnutrition-related mortality benefits only)"
    F  =((F15*F19)/F4)/('Main CEA'!B98/10000)   <- as written in F20  fmt #,##0
        values: F=9.215041258
[22] C="Percentage of program impact coming from different benefits"
[23] E="Reduced mortality among malnourished children"
    F  =1-sum(F24:F26)   <- as written in F23  fmt 0%
        values: F=0.6602121143
[24] E="Income increases in later life" | G="0% - 2%" | H="11x"
    F  ='Main CEA'!B103   <- as written in F24  fmt 0%
        values: F=0.01105206114
[25] E="Vaccines provided to children under age two" | G="15% - 35%" | H="9x - 12x"
    F  ='Main CEA'!B104   <- as written in F25  fmt 0%
        values: F=0.2642486779
[26] E="Reduced mortality among children receiving malaria treatment" | G="1% - 10%" | H="10x - 11x"
    F  ='Main CEA'!B105   <- as written in F26  fmt 0%
        values: F=0.06448714669
[28] C="Supplemental adjustments"
[29] E="Adjustment for additional program benefits and downsides" | G="-5% - +25%" | H="9x - 12x"
    F  =product('Main CEA'!B86:B87)-1   <- as written in F29  fmt "+"0%;"-"0%;
        values: F=0.1341749203
[30] E="Adjustment for leverage/funging" | G="-45% - -25%" | H="9x - 12x"
    F  ='Main CEA'!B89/'Main CEA'!B88-1   <- as written in F30  fmt "+"0%;"-"0%;
        values: F=-0.3140514651
[32] C="Final cost-effectiveness estimate"
[33] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program"
    F  =F20/F23*(1+F29)*(1+F30)   <- as written in F33  fmt #,##0
        values: F=10.85888834
[34] E="Total number of deaths averted in expectation" [note]
    F  =(((F15/F23*sum(F25:F26))+F15)*'Main CEA'!B86*SUM(1,'Excluded effects'!B5,'Excluded effects'!B9,'Excluded effects'!B10,'Excluded effects'!B11)*(1+F30))   <- as written in F34  fmt #,##0
        values: F=2099.210088
[35] E="Final cost per life saved" [note]
    F  =F5/F34   <- as written in F35  fmt "$"#,##0
        values: F=6489.398518
```
