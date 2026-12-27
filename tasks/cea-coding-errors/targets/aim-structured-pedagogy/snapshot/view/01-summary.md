# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Rwanda" | C="Average country in SSA" | D="AVG" | E="Notes / explanation"
[2] A="Costs"
    B  ='CEA (Rwanda)'!B116   <- as written in B2  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=23155995.14
    C  ='CEA (SSA)'!B116   <- as written in C2  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=33688567.87
    D  =AVERAGE(B2:C2)   <- as written in D2  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: D=28422281.5
[3] A="Benefits" | E="Benefits higher in SSA average case as average salary is higher than in Rwanda so an intervention that sees a % increase in salaries is more beneficial"
    B  ='CEA (Rwanda)'!B117   <- as written in B3  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=583271568.4
    C  ='CEA (SSA)'!B117   <- as written in C3  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=1920423914
    D  =AVERAGE(B3:C3)   <- as written in D3  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: D=1251847741
[4] A="BCR" | E="Benefits rise more than costs for SSA average case as some costs fixed regardless of country, so a higher BCR in SSA average case"
    B  ='CEA (Rwanda)'!B118   <- as written in B4  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=25.18879301
    C  ='CEA (SSA)'!B118   <- as written in C4  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=57.00521083
    D  =AVERAGE(B4:C4)   <- as written in D4  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=41.09700192
[5] A="$/DALY equivalent" | E="Difference not as extreme as BCR as the total increase in income means less to a wealthier cohort"
    B  ='CEA (Rwanda)'!B125   <- as written in B5  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=52.36729932
    C  ='CEA (SSA)'!B125   <- as written in C5  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=46.30678643
    D  =AVERAGE(B5:C5)   <- as written in D5  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: D=49.33704288
```
