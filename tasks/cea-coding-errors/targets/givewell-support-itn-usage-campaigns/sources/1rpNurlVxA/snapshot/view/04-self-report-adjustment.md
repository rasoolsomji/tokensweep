# Self-report adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Net presence with different denominators, 9 months post-distribution"
[2] A="Distribution" | B="Using self-reported nets received" | C="Using registered nets" | D="Adjustment factor"
[3] A="Uganda"
    B  =(('Results Net presence'!E17+'Results Net presence'!F17+'Results Net presence'!H17)+('Results Net presence'!E18+'Results Net presence'!F18+'Results Net presence'!H18)+('Results Net presence'!E19+'Results Net presence'!F19+'Results Net presence'!H19))/3   <- as written in B3  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.9655141542
    C  =(('Source Allocated vs Distributed'!C10+'Source Allocated vs Distributed'!E10+'Source Allocated vs Distributed'!G10)+('Source Allocated vs Distributed'!C11+'Source Allocated vs Distributed'!E11+'Source Allocated vs Distributed'!G11)+('Source Allocated vs Distributed'!C12+'Source Allocated vs Distributed'!E12+'Source Allocated vs Distributed'!G12))/3   <- as written in C3  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.9241275056
    D  =C3/B3   <- as written in D3  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.9571351197
[4] A="Malawi"
    B  ='Results Net presence'!E24+'Results Net presence'!F24+'Results Net presence'!H24   <- as written in B4  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.9811054109
    C  ='Source Allocated vs Distributed'!C32+'Source Allocated vs Distributed'!E32+'Source Allocated vs Distributed'!G32   <- as written in C4  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.9341195298
    D  =C4/B4   <- as written in D4  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.9521092427
[5] A="Guinea"
    B  ='Results Net presence'!E27+'Results Net presence'!F27+'Results Net presence'!H27   <- as written in B5  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.9603795478
    C  ='Source Allocated vs Distributed'!C19+'Source Allocated vs Distributed'!E19+'Source Allocated vs Distributed'!G19   <- as written in C5  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.875398962
    D  =C5/B5   <- as written in D5  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.9115135406
[6] A="Average"
    B:D  =average(B3:B5)   <- as written in B6  fmt 0%
        values: B=0.9689997043, C=0.9112153325, D=0.9402526344
```
