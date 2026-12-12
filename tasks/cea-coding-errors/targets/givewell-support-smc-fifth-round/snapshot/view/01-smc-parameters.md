# SMC parameters

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Parameter" | B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Togo" | F="Mozambique"
[2] A="Expected proportion of this grant that is spent in areas where 5 cycles of SMC will be delivered"
    B  =sumproduct('Source Workings'!D5:D6,'Source Workings'!F5:F6)/sum('Source Workings'!F5:F6)   <- as written in B2  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3
    C  =sumproduct('Source Workings'!D13:D14,'Source Workings'!F13:F14)/sum('Source Workings'!F13:F14)   <- as written in C2  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0
    D  =sumproduct('Source Workings'!D29:D30,'Source Workings'!F29:F30)/sum('Source Workings'!F29:F30)   <- as written in D2  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.55
    E  =sumproduct('Source Workings'!D37:D38,'Source Workings'!F37:F38)/sum('Source Workings'!F37:F38)   <- as written in E2  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0
    F  =sumproduct('Source Workings'!D20:D22,'Source Workings'!F20:F22)/sum('Source Workings'!F20:F22)   <- as written in F2  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0
[3] A="Average number of SMC cycles per year"
    B:F  =B2*5+(1-B2)*4   <- as written in B3  fmt 0.00
        values: B=4.3, C=4, D=4.55, E=4, F=4
```
