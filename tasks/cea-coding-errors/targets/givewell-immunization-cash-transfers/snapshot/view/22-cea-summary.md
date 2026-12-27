# CEA Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="High incentive" | C="Low incentive" | D="High incentive" | E="Low incentive"
[2] B:C="All Sindh" | D:E="Targeted"
[3] A="Cohort"
    B  ='CEA Main'!B7   <- as written in B3  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=521.6718776
    C:E  =#REF!   <- as written in C3  (pattern 2 of 2 in this row)
        values: C=#REF!, D=#REF!, E=#REF!
[4] A="Relative risk for vaccine-preventable disease from meta-analyses, adjusted"
    B:E  =#REF!   <- as written in B4  fmt #,##0.00
        values: B=#REF!, C=#REF!, D=#REF!, E=#REF!
[5] A="Mortality from vaccine-preventable diseases for those without vaccination in North West Nigeria"
    B  ='CEA Main'!B21   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.01632017787
    C:E  =#REF!   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=#REF!, D=#REF!, E=#REF!
[6] A="Increase in vaccination rates due to mCCTs, adjusted"
    B  ='CEA Main'!B26   <- as written in B6  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.03109990004
    C:E  =#REF!   <- as written in C6  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=#REF!, D=#REF!, E=#REF!
[7] A="Units of value from child deaths averted in the cohort"
    B  ='CEA Main'!B31   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0
        values: B=20.56674701
    C:E  =#REF!   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0
        values: C=#REF!, D=#REF!, E=#REF!
[8] A="Units of value from additional benefits"
    B  ='CEA Main'!B39   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0
        values: B=10.05418319
    C:E  =#REF!   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0
        values: C=#REF!, D=#REF!, E=#REF!
[9] A="Total units of value"
    B  ='CEA Main'!B45   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0
        values: B=34.82793981
    C:E  =#REF!   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0
        values: C=#REF!, D=#REF!, E=#REF!
[10] A="Total costs per cohort, with leveraging and funging"
    B:E  =#REF!   <- as written in B10  fmt "$"#,##0
        values: B=#REF!, C=#REF!, D=#REF!, E=#REF!
[11] A="Total units of value per $100,000, with leveraging and funging"
    B:E  =#REF!   <- as written in B11  fmt #,##0
        values: B=#REF!, C=#REF!, D=#REF!, E=#REF!
[12] A="mCCTs vs. cash"
    B:E  =#REF!   <- as written in B12  fmt #,##0.0
        values: B=#REF!, C=#REF!, D=#REF!, E=#REF!
[13] A="Total adjustment for additional benefits and negative or offsetting impacts"
    B:E  =InclusionExclusion!$M39-1   <- as written in B13  fmt 0%
        values: B=0.223, C=0.223, D=0.223, E=0.223
[14] A="Downside adjustments for organizational quality, risk of wastage, quality of monitoring and evaluation, confidence in funds being used for intended purpose"
    B:E  entered values: B=-0.05, C=-0.05, D=-0.05, E=-0.05  fmt 0%
[15] A="Total units of value per cohort, including additional benefits, negative or offsetting impacts, and downside adjustments"
    B:E  =B9*(1+B13)*(1+B14)   <- as written in B15  fmt 0
        values: B=40.46484186, C=#REF!, D=#REF!, E=#REF!
[16] A="Total child death equivalents averted in cohort, including additional benefits, negative or offsetting impacts, and downside adjustments"
    B:E  =B15/#REF!   <- as written in B16  fmt 0.00
        values: B=#REF!, C=#REF!, D=#REF!, E=#REF!
[17] A="mCCTs vs. cash, including including additional benefits, negative or offsetting impacts, and downside adjustments"
    B:E  =B12*(1+B13)*(1+B14)   <- as written in B17  fmt 0.0
        values: B=#REF!, C=#REF!, D=#REF!, E=#REF!
[18] A="Units of value generated per $100,000, GiveDirectly" [note]
    B  entered values: B=344  fmt 0
[19] A="Units of value per $100,000 spent, mCCTs, including things left out and downside adjustments"
    B  =B18*B17   <- as written in B19  fmt #,##0
        values: B=#REF!
[20] A="Cost per outcome as good as averting the death of a child under 5, including things left out and downside adjustments"
    B  =100000/(B19/#REF!)   <- as written in B20  fmt "$"#,##0
        values: B=#REF!
```
