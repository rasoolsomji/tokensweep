# Results

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="CPU5LSE from new method" | D="Units of good per $10,000" | J="Cost per life saved equivalent"
[2] A="Parameters" | B="Explanation" | C="U5 lives" | D="Adult lives" | E="Increases in ln(income)" | F="Andrew" | G="Chelsea" | H="Chris" | I="Elie" | J="Holden" | K="Isabel" | L="James" | M="Josh" | N="Natalie" | O="Sophie" | P="Median"
[4] A="Value of goverment funding in different sectors (in specific units)"
[5] A="Social security" | B="See "Uganda calculations". We've guessed how effective different programs would be in social security, education and health"
    C:E  ='Uganda calculations'!E78   <- as written in C5  fmt #,##0.0
        values: C=0, D=0, E=0
[6] A="Education" | B="See "Uganda calculations". We've guessed how effective different programs would be in social security, education and health"
    C:E  ='Uganda calculations'!E79   <- as written in C6  fmt #,##0.0
        values: C=0, D=0, E=0
[7] A="Health" | B="See "Uganda calculations". We've guessed how effective different programs would be in social security, education and health"
    C:E  ='Uganda calculations'!E80   <- as written in C7  fmt #,##0.0
        values: C=0.3705035971, D=0.1819925877, E=0
[10] A="Personal values"
[11] A="Value assigned to averting the death of an individual under 5 — AMF" [note] | B="Taken directly from "Moral weights" sheet in main cost-effectiveness analysis"
    F:O  =index(importrange('Spreadsheet settings'!$B$4,"'Moral Weights'!$A$1:$Z$100"),match($A11,importrange('Spreadsheet settings'!$B$4,"'Moral Weights'!$A$1:$A$100"),0),match(F$2,importrange('Spreadsheet settings'!$B$4,"'Moral Weights'!$A$1:$Z$1"),0))   <- Google-only formula recovered from the export wrapper, as in F11; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: F=#REF!, G=#REF!, H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!
    P  =median(F11:O11)   <- as written in P11  (pattern 2 of 2 in this row)
        values: P=#REF!
[12] A="Value assigned to averting the death of an individual 5 or older — AMF" | B="Taken directly from "Moral weights" sheet in main cost-effectiveness analysis"
    F:O  =index(importrange('Spreadsheet settings'!$B$4,"'Moral Weights'!$A$1:$Z$100"),match($A12,importrange('Spreadsheet settings'!$B$4,"'Moral Weights'!$A$1:$A$100"),0),match(F$2,importrange('Spreadsheet settings'!$B$4,"'Moral Weights'!$A$1:$Z$1"),0))   <- Google-only formula recovered from the export wrapper, as in F12; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: F=#REF!, G=#REF!, H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!
    P  =median(F12:O12)   <- as written in P12  (pattern 2 of 2 in this row)
        values: P=#REF!
[13] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" | B="Taken directly from "Moral weights" sheet in main cost-effectiveness analysis"
    F:O  =index(importrange('Spreadsheet settings'!$B$4,"'Moral Weights'!$A$1:$Z$100"),match($A13,importrange('Spreadsheet settings'!$B$4,"'Moral Weights'!$A$1:$A$100"),0),match(F$2,importrange('Spreadsheet settings'!$B$4,"'Moral Weights'!$A$1:$Z$1"),0))   <- Google-only formula recovered from the export wrapper, as in F13; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: F=#REF!, G=#REF!, H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!
    P  =median(F13:O13)   <- as written in P13  (pattern 2 of 2 in this row)
        values: P=#REF!
[15] A="Value assigned to averting the death of an under 5 (in under 5 life saved equivalents)" | B="Ratios calculated from above"
    F:O  =F11/F$11   <- as written in F15  (pattern 1 of 2 in this row)  fmt 0%
        values: F=#REF!, G=#REF!, H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!
    P  =median(F15:O15)   <- as written in P15  (pattern 2 of 2 in this row)
        values: P=#REF!
[16] A="Value assigned to averting the death of an individual 5 or older (in under 5 life saved equivalents)" | B="Ratios calculated from above"
    F:O  =F12/F$11   <- as written in F16  (pattern 1 of 2 in this row)  fmt 0%
        values: F=#REF!, G=#REF!, H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!
    P  =median(F16:O16)   <- as written in P16  (pattern 2 of 2 in this row)
        values: P=#REF!
[17] A="Value assigned to increasing ln(consumption) by one unit for one person for one year (in under 5 life saved equivalents)" | B="Ratios calculated from above"
    F:O  =F13/F$11   <- as written in F17  (pattern 1 of 2 in this row)  fmt 0%
        values: F=#REF!, G=#REF!, H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!
    P  =median(F17:O17)   <- as written in P17  (pattern 2 of 2 in this row)
        values: P=#REF!
[19] A="Value of goverment funding in different sectors (in under 5 life saved equivalents)"
[21] A="Social security"
    F:P  =10000/(($C5*F$15)+($D5*F$16)+($E5*F$17))   <- as written in F21  fmt "$"#,##0
        values: F=#REF!, G=#REF!, H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!
[22] A="Education"
    F:P  =10000/(($C6*F$15)+($D6*F$16)+($E6*F$17))   <- as written in F22  fmt "$"#,##0
        values: F=#REF!, G=#REF!, H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!
[23] A="Health"
    F:P  =10000/(($C7*F$15)+($D7*F$16)+($E7*F$17))   <- as written in F23  fmt "$"#,##0
        values: F=#REF!, G=#REF!, H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!
[25] A="DTWI" | C="% social security" | D="% education" | E="% health"
[26] A="Counterfactual use of money: cost per life saved equivalent"
[27] A="Government costs" | B="Government in-kind support through teachers / health officials to help distribute the drugs. How valuable is the alternative use for these funds?"
    C:E  entered values: C=0.05, D=0.7, E=0.25  fmt 0.00%
    F:O  =$C27*F$21+$D27*F$22+$E27*F$23   <- as written in F27  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: F=#REF!, G=#REF!, H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!
    P  =median(F27:O27)   <- as written in P27  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: P=#REF!
[29] A="SCI"
[30] A="Counterfactual use of money: cost per life saved equivalent"
[31] A="Government costs" | B="A combination of in-kind support and co-financing. How valuable is the alternative use for these funds?"
    C:E  entered values: C=0.05, D=0.7, E=0.25  fmt 0.00%
    F:O  =$C31*F$21+$D31*F$22+$E31*F$23   <- as written in F31  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: F=#REF!, G=#REF!, H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!
    P  =median(F31:O31)   <- as written in P31  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: P=#REF!
[33] A="Sightsavers"
[34] A="Counterfactual use of money: cost per life saved equivalent"
[35] A="Government costs" | B="A combination of in-kind support and co-financing. How valuable is the alternative use for these funds?"
    C:E  entered values: C=0.05, D=0.7, E=0.25  fmt 0.00%
    F:O  =$C35*F$21+$D35*F$22+$E35*F$23   <- as written in F35  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: F=#REF!, G=#REF!, H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!
    P  =median(F35:O35)   <- as written in P35  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: P=#REF!
[37] A="AMF"
[38] A="Counterfactual use of money: cost per life saved equivalent"
[39] A="Government costs" | B="If the government funded AMF bednet distributions, how valuable is the thing they would have funded instead?"
    C:E  entered values: C=0.1, D=0.1, E=0.8  fmt 0.00%
    F:O  =$C39*F$21+$D39*F$22+$E39*F$23   <- as written in F39  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: F=#REF!, G=#REF!, H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!
    P  =median(F39:O39)   <- as written in P39  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: P=#REF!
[41] A="Malaria Consortium"
[42] A="Counterfactual use of money: cost per life saved equivalent"
[43] A="Government costs" | B="What is the CPU5LSE for the counterfactual use of the government funds which may be funged against MC costs"
    C:E  entered values: C=0.1, D=0.1, E=0.8  fmt 0.00%
    F:O  =$C43*F$21+$D43*F$22+$E43*F$23   <- as written in F43  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: F=#REF!, G=#REF!, H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!
    P  =median(F43:O43)   <- as written in P43  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: P=#REF!
```
