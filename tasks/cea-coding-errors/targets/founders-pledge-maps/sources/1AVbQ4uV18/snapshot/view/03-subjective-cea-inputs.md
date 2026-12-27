# Subjective CEA inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="AG" | F="SH" | J="Average"
[2] A="Input" | B="Conservative" | C="Best guess" | D="Optimistic" | E="Comparable to StrongMinds CEA best guess" | F="Conservative" | G="Best guess" | H="Optimistic" | I="Comparable to StrongMinds CEA best guess" | J="Conservative" | K="Best guess" | L="Optimistic" | M="Comparable to StrongMinds CEA best guess"
[3] A="Yearly retention rate of benefits" [note]
    B:I  entered values: B=0.3, C=0.5, D=0.75, E=0.75, F=0.3, G=0.5, H=0.7, I=0.75
    J:M  =median(B3,F3)   <- as written in J3
        values: J=0.3, K=0.5, L=0.725, M=0.75
[4] A="Discount - accuracy of AfH planning" [note]
    B:D,F:H  entered values: B=0.4, C=0.7, D=1, F=0.5, G=0.75, H=1
    E,I  =C4   <- as written in E4  (pattern 1 of 2 in this row)
        values: E=0.7, I=0.75
    J:M  =median(B4,F4)   <- as written in J4  (pattern 2 of 2 in this row)
        values: J=0.45, K=0.725, L=1, M=0.725
[5] A="Yearly discount rate - inherent uncertainty of prediction" [note]
    B:D,F:H  entered values: B=0.25, C=0.15, D=0.05, F=0.3, G=0.1, H=0.05
    E,I  =C5   <- as written in E5  (pattern 1 of 2 in this row)
        values: E=0.15, I=0.1
    J:M  =median(B5,F5)   <- as written in J5  (pattern 2 of 2 in this row)
        values: J=0.275, K=0.125, L=0.05, M=0.125
[6] A="Yearly discount rate - chance of other funder facilitating scale-up"
    B:D,F:I  entered values: B=0.3, C=0.2, D=0.1, F=0.5, G=0.3, H=0.2, I=0.2
    E  =D6   <- as written in E6  (pattern 1 of 2 in this row)
        values: E=0.1
    J:M  =median(B6,F6)   <- as written in J6  (pattern 2 of 2 in this row)
        values: J=0.4, K=0.25, L=0.15, M=0.15
```
