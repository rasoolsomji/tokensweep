# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] G="25th-75th percentile" [note] | H="Cost-effectiveness over this range" [note]
    F  ='IRC Main CEA'!C1   <- as written in F1  (pattern 1 of 3 in this row)
        values: F=Burkina Faso
    I  ='IRC Main CEA'!B1   <- as written in I1  (pattern 2 of 3 in this row)
        values: I=DRC
    J:L  ='IRC Main CEA'!D1   <- as written in J1  (pattern 3 of 3 in this row)
        values: J=Somalia, K=Niger, L=Chad (Guera)
[3] C="Grant"
[4] E="Grant size to charity"
    F  ='IRC Costs'!C2   <- as written in F4  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: F=1624040.556
    I  ='IRC Costs'!B2   <- as written in I4  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: I=1392608.32
    J:L  ='IRC Costs'!D2   <- as written in J4  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: J=1226063.52, K=1644340.556, L=1183990.911
    G:H  EMPTY (no value, no formula)
[5] E="Total program cost (includes contributions from government and other philanthropic funders)"
    F  =sum('IRC Leverage and funging'!C22:C24)   <- as written in F5  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: F=2540738.216
    I  =sum('IRC Leverage and funging'!B22:B24)   <- as written in I5  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: I=1780014.649
    J:L  =sum('IRC Leverage and funging'!D22:D24)   <- as written in J5  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: J=1771068.527, K=2497216.496, L=1918138.296
    G:H  EMPTY (no value, no formula)
[7] C="Benefits from reducing mortality among malnourished children"
[8] E="Cost per malnourished child reached"
    F  =F5/sum('IRC Treatment change'!C7:C8)   <- as written in F8  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: F=215.3532985
    I  =I5/sum('IRC Treatment change'!B7:B8)   <- as written in I8  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: I=198.0381754
    J:L  =J5/sum('IRC Treatment change'!D7:D8)   <- as written in J8  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: J=182.4782834, K=186.5781975, L=138.4852963
    G:H  EMPTY (no value, no formula)
[9] E="Number of malnourished children reached" | G="8,000 - 16,000" | H="5x - 10x"
    F,I:L  =F5/F8   <- as written in F9  fmt #,##0
        values: F=11798, I=8988.24, J=9705.64, K=13384.28889, L=13850.84444
[10] E="Proportion of children reached who would have received government treatment in the absence of the charity's program" | G="45% - 2%" | H="5x - 9x"
    F  =sum('IRC Treatment change'!C25:C26)/F9   <- as written in F10  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.2073095425
    I  =sum('IRC Treatment change'!B25:B26)/I9   <- as written in I10  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.01
    J:L  =sum('IRC Treatment change'!D25:D26)/J9   <- as written in J10  (pattern 3 of 3 in this row)  fmt 0%
        values: J=0.2637438995, K=0.35, L=0.4
[11] E="Number of additional children receiving treatment as a result of the program"
    F,I:L  =F9*(1-F10)   <- as written in F11  fmt #,##0
        values: F=9352.162017, I=8898.3576, J=7145.836659, K=8699.787778, L=8310.506667
    G:H  EMPTY (no value, no formula)
[12] E="Annual mortality rate from all causes among children 6-59 months with untreated malnutrition" | G="4% - 11%" | H="4x - 10x"
    F  =sumproduct('IRC Main CEA'!C9:C10,'IRC Treatment change'!C7:C8)/sum('IRC Treatment change'!C7:C8)   <- as written in F12  (pattern 1 of 3 in this row)  fmt 0.0%
        values: F=0.08174545845
    I  =sumproduct('IRC Main CEA'!B9:B10,'IRC Treatment change'!B7:B8)/sum('IRC Treatment change'!B7:B8)   <- as written in I12  (pattern 2 of 3 in this row)  fmt 0.0%
        values: I=0.06625569928
    J:L  =sumproduct('IRC Main CEA'!D9:D10,'IRC Treatment change'!D7:D8)/sum('IRC Treatment change'!D7:D8)   <- as written in J12  (pattern 3 of 3 in this row)  fmt 0.0%
        values: J=0.0281189148, K=0.1164604911, L=0.06284685169
[13] E="Reduction in all-cause mortality from receiving NGO-supported malnutrition treatment, instead of no treatment" | G="50% - 70%" | H="6x - 8x"
    F  =(sumproduct('IRC Main CEA'!C25:C26,'IRC Main CEA'!C21:C22)*'IRC Main CEA'!C33)/(F11*F12)   <- as written in F13  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.5934071856
    I  =(sumproduct('IRC Main CEA'!B25:B26,'IRC Main CEA'!B21:B22)*'IRC Main CEA'!B33)/(I11*I12)   <- as written in I13  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.602907781
    J:L  =(sumproduct('IRC Main CEA'!D25:D26,'IRC Main CEA'!D21:D22)*'IRC Main CEA'!D33)/(J11*J12)   <- as written in J13  (pattern 3 of 3 in this row)  fmt 0%
        values: J=0.4961880769, K=0.5847708978, L=0.619311828
[14] E="Increased reduction in all-cause mortality from receiving NGO-supported malnutrition treatment, instead of standard treatment" | G="0% - 8%" | H="7x"
    F  =((sumproduct('IRC Main CEA'!C27:C28,'IRC Main CEA'!C21:C22)-sumproduct('IRC Main CEA'!C27:C28,'IRC Main CEA'!C15:C16))*'IRC Main CEA'!C33)/(F9*F10*F12)   <- as written in F14  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.04676179556
    I  =((sumproduct('IRC Main CEA'!B27:B28,'IRC Main CEA'!B21:B22)-sumproduct('IRC Main CEA'!B27:B28,'IRC Main CEA'!B15:B16))*'IRC Main CEA'!B33)/(I9*I10*I12)   <- as written in I14  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.04697307308
    J:L  =((sumproduct('IRC Main CEA'!D27:D28,'IRC Main CEA'!D21:D22)-sumproduct('IRC Main CEA'!D27:D28,'IRC Main CEA'!D15:D16))*'IRC Main CEA'!D33)/(J9*J10*J12)   <- as written in J14  (pattern 3 of 3 in this row)  fmt 0%
        values: J=0.03165476044, K=0.03496388029, L=0.06539141273
[15] E="Total number of deaths averted among malnourished children"
    F,I:L  =(F11*F12*F13)+(F9*F10*F12*F14)   <- as written in F15  fmt #,##0
        values: F=463.0072509, I=355.7342096, J=101.9791189, K=611.5539588, L=346.228685
    G:H  EMPTY (no value, no formula)
[17] C="Initial cost-effectiveness estimate (malnutrition-related mortality benefits only)"
[18] E="Cost per under-five death averted due to malnutrition treatment"
    F,I:L  =F5/F15   <- as written in F18  fmt "$"#,##0
        values: F=5487.469605, I=5003.776981, J=17366.97224, K=4083.395194, L=5540.090638
    G:H  EMPTY (no value, no formula)
[19] E="Moral value of averting the death of a person under age five"
    F  ='IRC Main CEA'!C38   <- as written in F19  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=118.9906083
    I  ='IRC Main CEA'!B38   <- as written in I19  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=118.9906083
    J:L  ='IRC Main CEA'!D38   <- as written in J19  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=118.9906083, K=118.9906083, L=118.9906083
    G:H  EMPTY (no value, no formula)
[20] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program (malnutrition-related mortality benefits only)"
    F  =((F15*F19)/F4)/('IRC Main CEA'!C73/10000)   <- as written in F20  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=10.12648677
    I  =((I15*I19)/I4)/('IRC Main CEA'!B73/10000)   <- as written in I20  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=9.073284396
    J:L  =((J15*J19)/J4)/('IRC Main CEA'!D73/10000)   <- as written in J20  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=2.95437869, K=13.21024558, L=10.3868188
    G:H  EMPTY (no value, no formula)
[22] C="Percentage of program impact coming from different benefits"
[23] E="Reduced mortality among malnourished children"
    F,I:L  =1-sum(F24:F25)   <- as written in F23  fmt 0%
        values: F=0.979910965, I=0.9757095633, J=0.4686976229, K=0.985607752, L=0.9404682509
    G:H  EMPTY (no value, no formula)
[24] E="Income increases in later life" | G="0% - 4%" | H="7x"
    F  ='IRC Main CEA'!C49/'IRC Main CEA'!C$60   <- as written in F24  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.02008903499
    I  ='IRC Main CEA'!B49/'IRC Main CEA'!B$60   <- as written in I24  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.02429043674
    J:L  ='IRC Main CEA'!D49/'IRC Main CEA'!D$60   <- as written in J24  (pattern 3 of 3 in this row)  fmt 0%
        values: J=0.03353814598, K=0.01439224804, L=0.02402924527
[25] E="Vaccines provided to children under age two"
    F  ='IRC Main CEA'!C57/'IRC Main CEA'!C$60   <- as written in F25  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0
    I  ='IRC Main CEA'!B57/'IRC Main CEA'!B$60   <- as written in I25  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0
    J:L  ='IRC Main CEA'!D57/'IRC Main CEA'!D$60   <- as written in J25  (pattern 3 of 3 in this row)  fmt 0%
        values: J=0.4977642311, K=0, L=0.03550250378
    G:H  EMPTY (no value, no formula)
[27] C="Supplemental adjustments"
[28] E="Adjustment for additional program benefits and downsides" | G="-20% - +15%" | H="6x - 8x"
    F  =product('IRC Main CEA'!C61:C62)-1   <- as written in F28  (pattern 1 of 3 in this row)  fmt "+"0%;"-"0%;
        values: F=-0.04
    I  =product('IRC Main CEA'!B61:B62)-1   <- as written in I28  (pattern 2 of 3 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.01159799697
    J:L  =product('IRC Main CEA'!D61:D62)-1   <- as written in J28  (pattern 3 of 3 in this row)  fmt "+"0%;"-"0%;
        values: J=0.08, K=-0.04, L=-0.04
[29] E="Adjustment for leverage/funging" | G="-35% - -10%" | H="6x - 9x"
    F  ='IRC Main CEA'!C64/'IRC Main CEA'!C63-1   <- as written in F29  (pattern 1 of 3 in this row)  fmt "+"0%;"-"0%;
        values: F=-0.2337964623
    I  ='IRC Main CEA'!B64/'IRC Main CEA'!B63-1   <- as written in I29  (pattern 2 of 3 in this row)  fmt "+"0%;"-"0%;
        values: I=-0.08436766113
    J:L  ='IRC Main CEA'!D64/'IRC Main CEA'!D63-1   <- as written in J29  (pattern 3 of 3 in this row)  fmt "+"0%;"-"0%;
        values: J=-0.2406666704, K=-0.1833132097, L=-0.2301583473
[31] C="Final cost-effectiveness estimate"
[32] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program"
    F,I:L  =F20/F23*(1+F28)*(1+F29)   <- as written in F32  fmt #,##0.0
        values: F=7.601294663, I=8.415863868, J=5.169274915, K=10.50832617, L=8.162271839
    G:H  EMPTY (no value, no formula)
[33] E="Total number of deaths averted in expectation" [note]
    F  =(F15*'IRC Main CEA'!C61*(1+(('IRC Main CEA'!C62-1)*0.2))*(1+F29))   <- as written in F33  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: F=295.1584843
    I  =(I15*'IRC Main CEA'!B61*(1+(('IRC Main CEA'!B62-1)*0.2))*(1+I29))   <- as written in I33  (pattern 2 of 4 in this row)  fmt #,##0.0
        values: I=272.850723
    J,L  =(((J15/J23*J25)+J15)*'IRC Main CEA'!D61*(1+(('IRC Main CEA'!D62-1)*0.2))*(1+J29))   <- as written in J33  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: J=136.6814096, L=230.1338181
    K  =(K15*'IRC Main CEA'!E61*(1+(('IRC Main CEA'!E62-1)*0.2))*(1+K29))   <- as written in K33  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: K=415.540769
    G:H  EMPTY (no value, no formula)
[34] E="Final cost per life saved" [note]
    F,I:L  =F5/F33   <- as written in F34  fmt "$"#,##0
        values: F=8608.047376, I=6523.767392, J=12957.64019, K=6009.558345, L=8334.882339
    G:H  EMPTY (no value, no formula)
[35] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program, portfolio"
    F  =AVERAGE.WEIGHTED(F32,'IRC Costs'!C2,I32,'IRC Costs'!B2,J32,'IRC Costs'!D2,K32,'IRC Costs'!E2,L32,'IRC Costs'!F2)   <- Google-only formula recovered from the export wrapper, as in F35; the stored result is all the export keeps  fmt #,##0.0
        values: F=8.10997583
```
