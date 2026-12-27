# Sheet12

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Metric" | B="q1 (AG)" | C="q2 (AG)" | D="q3 (AG)" | E="q2' (AG)" | F="q3' (AG)" | G="q1 (SH)" | H="q2 (SH)" | I="q3 (SH)" | J="q2' (SH)" | K="q3' (SH)" | L="Median q1 (mean)" | M="SD (AG)" [note] | N="SD (SH)" [note] | O="Median SD"
[2] A="Depression"
    B,G  entered values: B=-0.097, G=-0.09  fmt #,##0.00
    C:D,H:I  entered values: C=-0.18, D=-0.04, H=-0.3, I=-0.05
    E,J  =B2-(F2-B2)   <- as written in E2  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: E=-0.167, J=-0.215
    F,K  =B2+(D2-C2)/2   <- as written in F2  (pattern 2 of 4 in this row)  fmt #,##0.000
        values: F=-0.027, K=0.035
    L  =median(B2,G2)   <- as written in L2  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: L=-0.0935
    M:N  entered values: M=0.104, N=0.185  fmt #,##0.000
    O  =median(M2:N2)   <- as written in O2  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: O=0.1445
[3] A="Happiness"
    B,G  entered values: B=0.102, G=0.1  fmt #,##0.00
    C:D,H:I  entered values: C=0.04, D=0.18, H=0.06, I=0.32
    E,J  =B3-(F3-B3)   <- as written in E3  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: E=0.032, J=-0.03
    F,K  =B3+(D3-C3)/2   <- as written in F3  (pattern 2 of 4 in this row)  fmt #,##0.000
        values: F=0.172, K=0.23
    L  =median(B3,G3)   <- as written in L3  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: L=0.101
    M:N  entered values: M=0.104, N=0.193  fmt #,##0.000
    O  =median(M3:N3)   <- as written in O3  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: O=0.1485
[4] A="LS"
    B,G  entered values: B=0.097, G=0.09  fmt #,##0.00
    C:D,H:I  entered values: C=0.04, D=0.18, H=0.05, I=0.3
    E,J  =B4-(F4-B4)   <- as written in E4  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: E=0.027, J=-0.035
    F,K  =B4+(D4-C4)/2   <- as written in F4  (pattern 2 of 4 in this row)  fmt #,##0.000
        values: F=0.167, K=0.215
    L  =median(B4,G4)   <- as written in L4  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: L=0.0935
    M:N  entered values: M=0.104, N=0.17  fmt #,##0.000
    O  =median(M4:N4)   <- as written in O4  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: O=0.137
```
