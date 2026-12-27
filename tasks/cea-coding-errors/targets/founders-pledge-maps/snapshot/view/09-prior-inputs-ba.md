# Prior inputs BA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Confidence interval" | B="Cumulative distribution function" [note] | C="AG" | D="JH" | E="SC" | F="SH" | G="R1" | H="R2" | I="Median" [note]
[2] A="99.8% LB"
    B  entered values: B=0.001  fmt 0.0%
    C:H  entered values: C=-1, D=-0.5, E=-0.3, F=-0.6, G=-0.5, H=0.6  fmt 0.00
    I  =median(C2:H2)   <- as written in I2  fmt 0.00
        values: I=-0.5
[3] A="98% LB"
    B  entered values: B=0.01  fmt 0%
    C:H  entered values: C=-0.75, D=-0.3, E=-0.1, F=-0.3, G=0, H=0.7  fmt 0.00
    I  =median(C3:H3)   <- as written in I3  fmt 0.00
        values: I=-0.2
[4] A="90% LB"
    B  entered values: B=0.05  fmt 0%
    C:H  entered values: C=-0.25, D=-0.1, E=-0.05, F=-0.05, G=0.1, H=0.8  fmt 0.00
    I  =median(C4:H4)   <- as written in I4  fmt 0.00
        values: I=-0.05
[5] A="80% LB"
    B  entered values: B=0.1  fmt 0%
    C:H  entered values: C=0, D=0.05, E=-0.02, F=0.05, G=0.2, H=0.9  fmt 0.00
    I  =median(C5:H5)   <- as written in I5  fmt 0.00
        values: I=0.05
[6] A="50% LB"
    B  entered values: B=0.25  fmt 0%
    C:H  entered values: C=0.1, D=0.07, E=0, F=0.15, G=0.3, H=1  fmt 0.00
    I  =median(C6:H6)   <- as written in I6  fmt 0.00
        values: I=0.125
[7] A="Median"
    B  entered values: B=0.5  fmt 0%
    C:H  entered values: C=0.2, D=0.08, E=0.05, F=0.3, G=0.7, H=1.1  fmt 0.00
    I  =median(C7:H7)   <- as written in I7  fmt 0.00
        values: I=0.25
[8] A="50% UB"
    B  entered values: B=0.75  fmt 0%
    C:H  entered values: C=0.4, D=0.1, E=0.25, F=0.6, G=1, H=1.2  fmt 0.00
    I  =median(C8:H8)   <- as written in I8  fmt 0.00
        values: I=0.5
[9] A="80% UB"
    B  entered values: B=0.9  fmt 0%
    C:H  entered values: C=0.6, D=0.12, E=0.4, F=1.1, G=2, H=1.3  fmt 0.00
    I  =median(C9:H9)   <- as written in I9  fmt 0.00
        values: I=0.85
[10] A="90% UB"
    B  entered values: B=0.95  fmt 0%
    C:H  entered values: C=1, D=0.2, E=0.6, F=1.3, G=2.5, H=1.4  fmt 0.00
    I  =median(C10:H10)   <- as written in I10  fmt 0.00
        values: I=1.15
[11] A="98% UB"
    B  entered values: B=0.99  fmt 0%
    C:H  entered values: C=1.5, D=0.5, E=1, F=1.7, G=3, H=1.5  fmt 0.00
    I  =median(C11:H11)   <- as written in I11  fmt 0.00
        values: I=1.5
[12] A="99.8% UB"
    B  entered values: B=0.999  fmt 0.0%
    C:H  entered values: C=2, D=0.9, E=1.5, F=2.5, G=4, H=1.6  fmt 0.00
    I  =median(C12:H12)   <- as written in I12  fmt 0.00
        values: I=1.8
```
