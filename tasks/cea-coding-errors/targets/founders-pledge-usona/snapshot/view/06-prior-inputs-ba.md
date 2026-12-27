# Prior inputs BA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Confidence interval" | B="Cumulative distribution function" [note] | C="AG" | D="JH" | E="SC" | F="SH" | G="R1" | H="R2" | I="R3" | J="Median" [note]
[2] A="99.8% LB"
    B  entered values: B=0.001  fmt 0.0%
    C:I  entered values: C=-1, D=-0.1, E=-0.4, F=-1, G=-1.5, H=0.5, I=-1  fmt 0.00
    J  =median(C2:I2)   <- as written in J2  fmt 0.00
        values: J=-1
[3] A="98% LB"
    B  entered values: B=0.01  fmt 0%
    C:I  entered values: C=-0.5, D=0, E=-0.25, F=-0.5, G=-0.8, H=0.8, I=-0.3  fmt 0.00
    J  =median(C3:I3)   <- as written in J3  fmt 0.00
        values: J=-0.3
[4] A="90% LB"
    B  entered values: B=0.05  fmt 0%
    C:I  entered values: C=-0.3, D=0.01, E=-0.15, F=-0.1, G=-0.2, H=0.9, I=-0.04  fmt 0.00
    J  =median(C4:I4)   <- as written in J4  fmt 0.00
        values: J=-0.1
[5] A="80% LB"
    B  entered values: B=0.1  fmt 0%
    C:I  entered values: C=-0.15, D=0.04, E=-0.05, F=0, G=0, H=1, I=0.02  fmt 0.00
    J  =median(C5:I5)   <- as written in J5  fmt 0.00
        values: J=0
[6] A="50% LB"
    B  entered values: B=0.25  fmt 0%
    C:I  entered values: C=0.03, D=0.1, E=0, F=0.1, G=0.3, H=1.1, I=0.07  fmt 0.00
    J  =median(C6:I6)   <- as written in J6  fmt 0.00
        values: J=0.1
[7] A="Median"
    B  entered values: B=0.5  fmt 0%
    C:I  entered values: C=0.15, D=0.18, E=0.05, F=0.2, G=0.7, H=1.3, I=0.12  fmt 0.00
    J  =median(C7:I7)   <- as written in J7  fmt 0.00
        values: J=0.18
[8] A="50% UB"
    B  entered values: B=0.75  fmt 0%
    C:I  entered values: C=0.3, D=0.25, E=0.2, F=0.4, G=1, H=1.4, I=0.26  fmt 0.00
    J  =median(C8:I8)   <- as written in J8  fmt 0.00
        values: J=0.3
[9] A="80% UB"
    B  entered values: B=0.9  fmt 0%
    C:I  entered values: C=0.6, D=0.3, E=0.3, F=1, G=1.5, H=1.5, I=0.37  fmt 0.00
    J  =median(C9:I9)   <- as written in J9  fmt 0.00
        values: J=0.6
[10] A="90% UB"
    B  entered values: B=0.95  fmt 0%
    C:I  entered values: C=0.8, D=0.7, E=0.5, F=1.5, G=2, H=1.6, I=0.6  fmt 0.00
    J  =median(C10:I10)   <- as written in J10  fmt 0.00
        values: J=0.8
[11] A="98% UB"
    B  entered values: B=0.99  fmt 0%
    C:I  entered values: C=1.05, D=1, E=0.9, F=2, G=2.5, H=1.7, I=1  fmt 0.00
    J  =median(C11:I11)   <- as written in J11  fmt 0.00
        values: J=1.05
[12] A="99.8% UB"
    B  entered values: B=0.999  fmt 0.0%
    C:I  entered values: C=1.5, D=1.1, E=1.5, F=3.5, G=3, H=2, I=1.9  fmt 0.00
    J  =median(C12:I12)   <- as written in J12  fmt 0.00
        values: J=1.9
```
