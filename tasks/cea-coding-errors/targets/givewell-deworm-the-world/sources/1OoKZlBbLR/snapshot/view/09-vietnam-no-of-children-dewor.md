# Vietnam - no. of children dewor

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Vietnam"
[2]
    B:E  entered values: B=42461, C=42675, D=43040, E=43405  fmt mmmm yyyy
[3] A="Reported number of children dewormed"
    B  ='Vietnam targets and treatment n'!E18   <- as written in B3  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=693162
    C  ='Vietnam targets and treatment n'!E27   <- as written in C3  (pattern 2 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=715812
    D  ='Vietnam targets and treatment n'!E36   <- as written in D3  (pattern 3 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=740406
    E  ='Vietnam targets and treatment n'!E45   <- as written in E3  (pattern 4 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: E=794874
[4] A="Targeted population"
    B  ='Vietnam targets and treatment n'!D5   <- as written in B4  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=Not reported
    C  ='Vietnam targets and treatment n'!D27   <- as written in C4  (pattern 2 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=725948
    D  ='Vietnam targets and treatment n'!D36   <- as written in D4  (pattern 3 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=750349
    E  ='Vietnam targets and treatment n'!D45   <- as written in E4  (pattern 4 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: E=802568
[5] A="Coverage" | E="Not reported"
    B:D  entered values: B=0.97, C=0.975, D=0.976  fmt 0%
[6] A="Adjustment factor"
    B  =average(C6:D6)   <- as written in B6  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.9889564794
    C:D  =1-((C3/C4)-(C5))/(C3/C4)   <- as written in C6  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.988806139, D=0.9891068198
    E  =average(C6:D6)   <- as written in E6  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=0.9889564794
[7] A="Adjusted number of children dewormed"
    B:E  =B3*B6   <- as written in B7  fmt #,##0
        values: B=685507.0512, C=707799.3, D=732340.624, E=786095.7926
[8] A="Sources" | B:E=""Vietnam targets and treatment numbers" sheet"
[9]
    B:E  =HYPERLINK("https://docs.google.com/spreadsheets/d/12szMyVeL4pnm5V3d99nNuSLNcTKiTksbcbX8fg0bFMw/edit?usp=sharing","Deworm the World monitoring summary [2019]")   <- as written in B9
        values: B=Deworm the World monitoring summary [201…, C=Deworm the World monitoring summary [201…, D=Deworm the World monitoring summary [201…, E=Deworm the World monitoring summary [201…
```
