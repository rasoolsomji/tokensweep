# Auditing adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="AMF sources:"
[2] A="AMF PDM-9 results, DRC Équateur, 2019"
[4] A="GiveWell calculations:"
[5] B="Main" | C="Re-visit"
[6] A="User weights" [note]
    B  entered values: B=0.45  fmt 0%
    C  =1-B6   <- as written in C6  fmt 0%
        values: C=0.55
[8] D="Re-visit results"
[9] B="PDM result (# nets)" | C="Proportion" | D="Main (# nets)" | E="Re-visit (# nets)" | F="Proportion" | G="Adjustment factor"
[10] A="Nets hanging"
    B  ='Results Net presence'!E26*'Results Net presence'!D26   <- as written in B10  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=12450
    C  =B10/B12   <- as written in C10  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.9169919717
    D:E  entered values: D=595, E=481
    F  =E10/D10   <- as written in F10  (pattern 3 of 3 in this row)  fmt 0%
        values: F=0.8084033613
[11] A="Nets present not hanging"
    B  ='Results Net presence'!F26*'Results Net presence'!D26   <- as written in B11  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1127
    C  =B11/B12   <- as written in C11  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.08300802828
    D:E  entered values: D=81, E=38
    F  =E11/D11   <- as written in F11  (pattern 3 of 3 in this row)  fmt 0%
        values: F=0.4691358025
[12] A="Overall"
    B,D:E  =SUM(B10:B11)   <- as written in B12  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=13577, D=676, E=519
    F  =E12/D12   <- as written in F12  (pattern 2 of 3 in this row)  fmt 0%
        values: F=0.7677514793
    G  =B6*100%+C6*F12   <- as written in G12  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.8722633136
    C  EMPTY (no value, no formula)
```
