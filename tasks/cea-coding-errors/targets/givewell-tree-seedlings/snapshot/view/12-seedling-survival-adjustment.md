# Seedling survival adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Scenario 1: Treatment" [note] | C="Scenario 1: Control" [note] | D="Scenario 1: Treatment effect if seedlings survival rate is equal" [note] | E="Scenario 2: Treatment" [note] | F="Scenario 2: Control" [note] | G="Scenario 2: Treatment effect if treated seedlings outsurvive control ones" [note] | H="Scenario 3: Treatment" [note] | I="Scenario 3: Control" [note] | J="Scenario 3: Treatment effect if control seedlings outsurvive treated ones" [note] | K="Weighted average treatment effect"
[2] A="Seedling death year 0 to 1"
    B:C,E:F,H:I  entered values: B=0.3, C=0.3, E=0.3, F=0.3, H=0.3, I=0.3  fmt 0%
    D,G  EMPTY (no value, no formula)
[3] A="Seedling death year 1+ (Assumption)"
    B:C,E:F,H:I  entered values: B=0.02, C=0.02, E=0.02, F=0.04, H=0.04, I=0.02  fmt 0%
    D,G  EMPTY (no value, no formula)
[5] A="Seedlings Year 0"
    B:C,F,H:I  entered values: B=20, C=14, F=14, H=20, I=14
    D,G,J  =B5-C5   <- as written in D5  (pattern 1 of 2 in this row)
        values: D=6, G=6, J=6
    E  entered values: E=20  fmt 0.00
    K  =(D5*$D$22)+(G5*$G$22)+(J5*$J$22)   <- as written in K5  (pattern 2 of 2 in this row)  fmt 0.00
        values: K=6
[6] A="Seedlings Year 1 - Measured treatment effect"
    B:C,E:F,H:I  =B5*(1-B$2)   <- as written in B6  (pattern 1 of 3 in this row)
        values: B=14, C=9.8, E=14, F=9.8, H=14, I=9.8
    D,G,J  =B6-C6   <- as written in D6  (pattern 2 of 3 in this row)
        values: D=4.2, G=4.2, J=4.2
    K  =(D6*$D$22)+(G6*$G$22)+(J6*$J$22)   <- as written in K6  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=4.2
[7] A="Seedlings Year 2"
    B:C,E:F,H:I  =B6*(1-B$3)   <- as written in B7  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=13.72, C=9.604, E=13.72, F=9.408, H=13.44, I=9.604
    D,G,J  =B7-C7   <- as written in D7  (pattern 2 of 3 in this row)  fmt 0.0
        values: D=4.116, G=4.312, J=3.836
    K  =(D7*$D$22)+(G7*$G$22)+(J7*$J$22)   <- as written in K7  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=4.2098
[8] A="Seedlings Year 3"
    B:C,E:F,H:I  =B7*(1-B$3)   <- as written in B8  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=13.4456, C=9.41192, E=13.4456, F=9.03168, H=12.9024, I=9.41192
    D,G,J  =B8-C8   <- as written in D8  (pattern 2 of 3 in this row)  fmt 0.0
        values: D=4.03368, G=4.41392, J=3.49048
    K  =(D8*$D$22)+(G8*$G$22)+(J8*$J$22)   <- as written in K8  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=4.215652
[9] A="Seedlings Year 4"
    B:C,E:F,H:I  =B8*(1-B$3)   <- as written in B9  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=13.176688, C=9.2236816, E=13.176688, F=8.6704128, H=12.386304, I=9.2236816
    D,G,J  =B9-C9   <- as written in D9  (pattern 2 of 3 in this row)  fmt 0.0
        values: D=3.9530064, G=4.5062752, J=3.1626224
    K  =(D9*$D$22)+(G9*$G$22)+(J9*$J$22)   <- as written in K9  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=4.21778504
[10] A="Seedlings Year 5"
    B:C,E:F,H:I  =B9*(1-B$3)   <- as written in B10  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=12.91315424, C=9.039207968, E=12.91315424, F=8.323596288, H=11.89085184, I=9.039207968
    D,G,J  =B10-C10   <- as written in D10  (pattern 2 of 3 in this row)  fmt 0.0
        values: D=3.873946272, G=4.589557952, J=2.851643872
    K  =(D10*$D$22)+(G10*$G$22)+(J10*$J$22)   <- as written in K10  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=4.216417576
[11] A="Seedlings Year 6"
    B:C,E:F,H:I  =B10*(1-B$3)   <- as written in B11  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=12.65489116, C=8.858423809, E=12.65489116, F=7.990652436, H=11.41521777, I=8.858423809
    D,G,J  =B11-C11   <- as written in D11  (pattern 2 of 3 in this row)  fmt 0.0
        values: D=3.796467347, G=4.664238719, J=2.556793958
    K  =(D11*$D$22)+(G11*$G$22)+(J11*$J$22)   <- as written in K11  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=4.211757932
[12] A="Seedlings Year 7"
    B:C,E:F,H:I  =B11*(1-B$3)   <- as written in B12  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=12.40179333, C=8.681255332, E=12.40179333, F=7.671026339, H=10.95860906, I=8.681255332
    D,G,J  =B12-C12   <- as written in D12  (pattern 2 of 3 in this row)  fmt 0.0
        values: D=3.720538, G=4.730766993, J=2.277353723
    K  =(D12*$D$22)+(G12*$G$22)+(J12*$J$22)   <- as written in K12  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=4.204004732
[13] A="Seedlings Year 8"
    B:C,E:F,H:I  =B12*(1-B$3)   <- as written in B13  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=12.15375747, C=8.507630226, E=12.15375747, F=7.364185285, H=10.52026469, I=8.507630226
    D,G,J  =B13-C13   <- as written in D13  (pattern 2 of 3 in this row)  fmt 0.0
        values: D=3.64612724, G=4.78957218, J=2.012634468
    K  =(D13*$D$22)+(G13*$G$22)+(J13*$J$22)   <- as written in K13  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=4.193347318
[14] A="Seedlings Year 9"
    B:C,E:F,H:I  =B13*(1-B$3)   <- as written in B14  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=11.91068232, C=8.337477621, E=11.91068232, F=7.069617874, H=10.09945411, I=8.337477621
    D,G,J  =B14-C14   <- as written in D14  (pattern 2 of 3 in this row)  fmt 0.0
        values: D=3.573204695, G=4.841064442, J=1.761976484
    K  =(D14*$D$22)+(G14*$G$22)+(J14*$J$22)   <- as written in K14  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=4.179966145
[15] A="Seedlings Year 10"
    B:C,E:F,H:I  =B14*(1-B$3)   <- as written in B15  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=11.67246867, C=8.170728069, E=11.67246867, F=6.786833159, H=9.695475942, I=8.170728069
    D,G,J  =B15-C15   <- as written in D15  (pattern 2 of 3 in this row)  fmt 0.0
        values: D=3.501740601, G=4.885635511, J=1.524747873
    K  =(D15*$D$22)+(G15*$G$22)+(J15*$J$22)   <- as written in K15  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=4.164033165
[16] A="Seedlings Year 11"
    B:C,E:F,H:I  =B15*(1-B$3)   <- as written in B16  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=11.4390193, C=8.007313507, E=11.4390193, F=6.515359833, H=9.307656904, I=8.007313507
    D,G,J  =B16-C16   <- as written in D16  (pattern 2 of 3 in this row)  fmt 0.0
        values: D=3.431705789, G=4.923659464, J=1.300343396
    K  =(D16*$D$22)+(G16*$G$22)+(J16*$J$22)   <- as written in K16  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=4.14571219
[17] A="Seedlings Year 12"
    B:C,E:F,H:I  =B16*(1-B$3)   <- as written in B17  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=11.21023891, C=7.847167237, E=11.21023891, F=6.254745439, H=8.935350628, I=7.847167237
    D,G,J  =B17-C17   <- as written in D17  (pattern 2 of 3 in this row)  fmt 0.0
        values: D=3.363071673, G=4.955493471, J=1.08818339
    K  =(D17*$D$22)+(G17*$G$22)+(J17*$J$22)   <- as written in K17  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=4.125159248
[18] A="Seedlings Year 13"
    B:C,E:F,H:I  =B17*(1-B$3)   <- as written in B18  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=10.98603413, C=7.690223893, E=10.98603413, F=6.004555622, H=8.577936603, I=7.690223893
    D,G,J  =B18-C18   <- as written in D18  (pattern 2 of 3 in this row)  fmt 0.0
        values: D=3.29581024, G=4.98147851, J=0.88771271
    K  =(D18*$D$22)+(G18*$G$22)+(J18*$J$22)   <- as written in K18  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=4.102522912
[19] A="Seedlings Year 14"
    B:C,E:F,H:I  =B18*(1-B$3)   <- as written in B19  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=10.76631345, C=7.536419415, E=10.76631345, F=5.764373397, H=8.234819139, I=7.536419415
    D,G,J  =B19-C19   <- as written in D19  (pattern 2 of 3 in this row)  fmt 0.0
        values: D=3.229894035, G=5.001940053, J=0.6983997238
    K  =(D19*$D$22)+(G19*$G$22)+(J19*$J$22)   <- as written in K19  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=4.077944629
[20] A="Seedlings Year 15"
    B:C,E:F,H:I  =B19*(1-B$3)   <- as written in B20  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=10.55098718, C=7.385691026, E=10.55098718, F=5.533798461, H=7.905426373, I=7.385691026
    D,G,J  =B20-C20   <- as written in D20  (pattern 2 of 3 in this row)  fmt 0.0
        values: D=3.165296154, G=5.01718872, J=0.5197353465
    K  =(D20*$D$22)+(G20*$G$22)+(J20*$J$22)   <- as written in K20  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=4.051559025
[22] A="Subjective probability of scenario"
    D,G  entered values: D=0.4, G=0.55  fmt 0%
    J  =1-D22-G22   <- as written in J22  fmt 0%
        values: J=0.05
    E:F,H:I  EMPTY (no value, no formula)
[23] A="Adjustment to account for differential survival"
    K  =K20/K6   <- as written in K23  fmt 0.00
        values: K=0.9646569107
```
