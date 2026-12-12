# Results Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Retention (% AMF nets received that are present in households)" [note]
[3] A="Country" | B="Distribution year" | C="Survey period (months post-distribution)"
[4] E="18-23" | F="24-30"
    C:D  entered values: C=43993, D=44182  fmt m-d
[5] A="Togo" | C:D="-"
    B  entered values: B=2017
    E  ='Results Net presence'!F14+'Results Net presence'!G14+'Results Net presence'!I14   <- as written in E5  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.9646497506
    F  ='Results Net presence'!F15+'Results Net presence'!G15+'Results Net presence'!I15   <- as written in F5  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.9871814475
[6] A="Uganda"
    B  entered values: B=2017
    C  =average(('Results Net presence'!F16+'Results Net presence'!G16+'Results Net presence'!I16),('Results Net presence'!F17+'Results Net presence'!G17+'Results Net presence'!I17))   <- as written in C6  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.9709857558
    D  ='Results Net presence'!F18+'Results Net presence'!G18+'Results Net presence'!I18   <- as written in D6  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.9545709511
    E  ='Results Net presence'!F19+'Results Net presence'!G19+'Results Net presence'!I19   <- as written in E6  (pattern 3 of 4 in this row)  fmt 0%
        values: E=0.9518590476
    F  ='Results Net presence'!F20+'Results Net presence'!G20+'Results Net presence'!I20   <- as written in F6  (pattern 4 of 4 in this row)  fmt 0%
        values: F=0.9410252365
[7] A="Zambia" | C="-" | E:F="-"
    B  entered values: B=2017
    D  ='Results Net presence'!F21+'Results Net presence'!G21+'Results Net presence'!I21   <- as written in D7  fmt 0%
        values: D=0.9591712566
[8] A="Ghana" | D:F="-"
    B  entered values: B=2018
    C  ='Results Net presence'!F22+'Results Net presence'!G22+'Results Net presence'!I22   <- as written in C8  fmt 0%
        values: C=0.9564707852
[9] A="Malawi" | D:F="-"
    B  entered values: B=2018
    C  ='Results Net presence'!F23+'Results Net presence'!G23+'Results Net presence'!I23   <- as written in C9  fmt 0%
        values: C=0.9811054109
[10] A="Guinea" | D:F="-"
    B  entered values: B=2019
    C  ='Results Net presence'!F25+'Results Net presence'!G25+'Results Net presence'!I25   <- as written in C10  fmt 0%
        values: C=0.9603795478
[11] A="Average"
    C:F  =AVERAGE(C5:C10)   <- as written in C11  fmt 0%
        values: C=0.9672353749, D=0.9568711038, E=0.9582543991, F=0.964103342
```
