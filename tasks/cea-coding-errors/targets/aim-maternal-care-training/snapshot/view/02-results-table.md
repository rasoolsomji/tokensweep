# Results table

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | B="Total Impact / year" | C="Estimate 1: CE (2023 USD / DALY) Excluding costs for provision" | D="Estimate 2: CE (2023 USD / DALY) Including costs for provision"
[2]
    A  =TRANSPOSE(Results!F2:O2)   <- as written in A2  (pattern 1 of 4 in this row)
        values: A=Ghana
    B  =_xlfn.XLOOKUP(A2,Results!$2:$2,Results!$27:$27)   <- as written in B2  (pattern 2 of 4 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: B=39412.07318
    C  =_xlfn.XLOOKUP(A2,Results!$2:$2,Results!$6:$6)   <- as written in C2  (pattern 3 of 4 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: C=33.29315659
    D  =_xlfn.XLOOKUP(A2,Results!$2:$2,Results!$10:$10)   <- as written in D2  (pattern 4 of 4 in this row)  fmt 0
        values: D=44.72896123
[3] A="Nigeria"
    B  =_xlfn.XLOOKUP(A3,Results!$2:$2,Results!$27:$27)   <- as written in B3  (pattern 1 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: B=159137.8963
    C  =_xlfn.XLOOKUP(A3,Results!$2:$2,Results!$6:$6)   <- as written in C3  (pattern 2 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: C=28.47675261
    D  =_xlfn.XLOOKUP(A3,Results!$2:$2,Results!$10:$10)   <- as written in D3  (pattern 3 of 3 in this row)  fmt 0
        values: D=37.15880845
[4] A="Pakistan"
    B  =_xlfn.XLOOKUP(A4,Results!$2:$2,Results!$27:$27)   <- as written in B4  (pattern 1 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: B=234199.0321
    C  =_xlfn.XLOOKUP(A4,Results!$2:$2,Results!$6:$6)   <- as written in C4  (pattern 2 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: C=15.62602382
    D  =_xlfn.XLOOKUP(A4,Results!$2:$2,Results!$10:$10)   <- as written in D4  (pattern 3 of 3 in this row)  fmt 0
        values: D=24.55277378
[5] A="Ethiopia"
    B  =_xlfn.XLOOKUP(A5,Results!$2:$2,Results!$27:$27)   <- as written in B5  (pattern 1 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: B=123251.4633
    C  =_xlfn.XLOOKUP(A5,Results!$2:$2,Results!$6:$6)   <- as written in C5  (pattern 2 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: C=35.95815399
    D  =_xlfn.XLOOKUP(A5,Results!$2:$2,Results!$10:$10)   <- as written in D5  (pattern 3 of 3 in this row)  fmt 0
        values: D=44.70927526
[6] A="India"
    B  =_xlfn.XLOOKUP(A6,Results!$2:$2,Results!$27:$27)   <- as written in B6  (pattern 1 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: B=255900.1052
    C  =_xlfn.XLOOKUP(A6,Results!$2:$2,Results!$6:$6)   <- as written in C6  (pattern 2 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: C=76.42146616
    D  =_xlfn.XLOOKUP(A6,Results!$2:$2,Results!$10:$10)   <- as written in D6  (pattern 3 of 3 in this row)  fmt 0
        values: D=99.13265299
[7] A="Chad"
    B  =_xlfn.XLOOKUP(A7,Results!$2:$2,Results!$27:$27)   <- as written in B7  (pattern 1 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: B=20142.29829
    C  =_xlfn.XLOOKUP(A7,Results!$2:$2,Results!$6:$6)   <- as written in C7  (pattern 2 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: C=98.72624156
    D  =_xlfn.XLOOKUP(A7,Results!$2:$2,Results!$10:$10)   <- as written in D7  (pattern 3 of 3 in this row)  fmt 0
        values: D=105.7725285
[8] A="Guinea-Bissau"
    B  =_xlfn.XLOOKUP(A8,Results!$2:$2,Results!$27:$27)   <- as written in B8  (pattern 1 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: B=3422.264751
    C  =_xlfn.XLOOKUP(A8,Results!$2:$2,Results!$6:$6)   <- as written in C8  (pattern 2 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: C=156.4408954
    D  =_xlfn.XLOOKUP(A8,Results!$2:$2,Results!$10:$10)   <- as written in D8  (pattern 3 of 3 in this row)  fmt 0
        values: D=163.8398877
[9] A="Sierra Leone"
    B  =_xlfn.XLOOKUP(A9,Results!$2:$2,Results!$27:$27)   <- as written in B9  (pattern 1 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: B=15339.58759
    C  =_xlfn.XLOOKUP(A9,Results!$2:$2,Results!$6:$6)   <- as written in C9  (pattern 2 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: C=50.34784211
    D  =_xlfn.XLOOKUP(A9,Results!$2:$2,Results!$10:$10)   <- as written in D9  (pattern 3 of 3 in this row)  fmt 0
        values: D=59.3385635
[10] A="Angola"
    B  =_xlfn.XLOOKUP(A10,Results!$2:$2,Results!$27:$27)   <- as written in B10  (pattern 1 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: B=52454.45187
    C  =_xlfn.XLOOKUP(A10,Results!$2:$2,Results!$6:$6)   <- as written in C10  (pattern 2 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: C=36.4096314
    D  =_xlfn.XLOOKUP(A10,Results!$2:$2,Results!$10:$10)   <- as written in D10  (pattern 3 of 3 in this row)  fmt 0
        values: D=46.88845198
[11] A="Côte d'Ivoire"
    B  =_xlfn.XLOOKUP(A11,Results!$2:$2,Results!$27:$27)   <- as written in B11  (pattern 1 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: B=60288.22694
    C  =_xlfn.XLOOKUP(A11,Results!$2:$2,Results!$6:$6)   <- as written in C11  (pattern 2 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: C=53.92051741
    D  =_xlfn.XLOOKUP(A11,Results!$2:$2,Results!$10:$10)   <- as written in D11  (pattern 3 of 3 in this row)  fmt 0
        values: D=62.83580621
[13] B="Average (dropping two) ="
    C:D  =AVERAGE(C2,C3,C4,C5,C6,C9,C10,C11)   <- as written in C13  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: C=41.30669301, D=52.41816167
```
