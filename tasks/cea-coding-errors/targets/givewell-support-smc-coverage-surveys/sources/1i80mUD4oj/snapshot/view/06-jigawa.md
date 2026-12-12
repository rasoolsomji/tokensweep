# Jigawa

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="JIGAWA COVERAGE SUMMARY"
[2] A="LGA" | B="Targets" | C="Received SP +AQ"
[3] B="TARGET" | C:D="Treated" | E="Total treated" | F="Coverage"
[4] B="3- 59 M" | C="3-11 M" | D="12-59 M"
[6] A="Kazaure"
    B:D  entered values: B=47435, C=10963, D=29582  fmt #,##0
    E  =C6+D6   <- as written in E6  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=40545
    F  =E6/B6   <- as written in F6  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8547486034
[7] A="Roni"
    B:D  entered values: B=24862, C=4650, D=18787  fmt #,##0
    E  =C7+D7   <- as written in E7  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=23437
    F  =E7/B7   <- as written in F7  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9426836135
[8] A="Total Cycle 1"
    B:E  =SUM(B6:B7)   <- as written in B8  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=72297, C=15613, D=48369, E=63982
    F  =E8/B8   <- as written in F8  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8849883121
[10] A="Kazaure"
    B:D  entered values: B=47435, C=7953, D=32181  fmt #,##0
    E  =C10+D10   <- as written in E10  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=40134
    F  =E10/B10   <- as written in F10  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8460841151
[11] A="Roni"
    B:D  entered values: B=24862, C=4958, D=22076  fmt #,##0
    E  =C11+D11   <- as written in E11  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=27034
    F  =E11/B11   <- as written in F11  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.08736224
[12] A="Total Cycle 2"
    B:E  =SUM(B10:B11)   <- as written in B12  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=72297, C=12911, D=54257, E=67168
    F  =E12/B12   <- as written in F12  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9290565307
[14] A="Kazaure"
    B:D  entered values: B=47435, C=10315, D=36342  fmt #,##0
    E  =C14+D14   <- as written in E14  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=46657
    F  =E14/B14   <- as written in F14  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9835986086
[15] A="Roni"
    B:D  entered values: B=24862, C=5533, D=20078  fmt #,##0
    E  =C15+D15   <- as written in E15  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=25611
    F  =E15/B15   <- as written in F15  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.030126297
[16] A="Total Cycle 3"
    B:E  =SUM(B14:B15)   <- as written in B16  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=72297, C=15848, D=56420, E=72268
    F  =E16/B16   <- as written in F16  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9995988769
[18] A="Kazaure"
    B:D  entered values: B=47435, C=10740, D=38222  fmt #,##0
    E  =C18+D18   <- as written in E18  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=48962
    F  =E18/B18   <- as written in F18  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.03219142
[19] A="Roni"
    B:D  entered values: B=24862, C=4977, D=19410  fmt #,##0
    E  =C19+D19   <- as written in E19  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=24387
    F  =E19/B19   <- as written in F19  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9808945378
[20] A="Total Cycle 4"
    B:E  =SUM(B18:B19)   <- as written in B20  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=72297, C=15717, D=57632, E=73349
    F  =E20/B20   <- as written in F20  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=1.014551088
```
