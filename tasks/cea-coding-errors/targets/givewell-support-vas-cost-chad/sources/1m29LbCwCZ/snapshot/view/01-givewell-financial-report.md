# GiveWell_Financial Report_%

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Nutrition International"
[2] A="Chad VAS Grant - Revised Budget - Summary by funding source"
[3] A="Submitted: 2024-03-31"
[5] A="GiveWell" | B="Budget" | F="Actual spending as of March 2024" | K="Variance" | L="%"
[6] A="Spending Report" | B="Good Ventures" | C="GiveWell" | D="Effective Ventures" | E="Total Budget" | F="Good Ventures" | H="GiveWell" | I="Effective Ventures" | J="Total Spending"
[9] A="Cost Categories" | F="Y1" | G="Y2" | I="Y2"
[10] A="Program Activities (PURE)"
    B:K  =SUM(B11:B13)   <- as written in B10  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6559582, C=2097677.957, D=2173913.043, E=10831173, F=2300266.9, G=1104846.456, H=0, I=834193.7312, J=4239307.088, K=6591865.912
    L  =J10/E10   <- as written in L10  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.3913987052
[11] A="Campaign activities"
    B  =4437476+219652.710776258   <- as written in B11  (pattern 1 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=4657128.711
    C:D,F:G,I  entered values: C=999850.9565, D=2173913.043, F=1802546.16, G=430718.95, I=618023.2  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E  =SUM(B11:D11)   <- as written in E11  (pattern 2 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: E=7830892.711
    J  =SUM(F11:I11)   <- as written in J11  (pattern 3 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=2851288.31
    K  =+E11-J11   <- as written in K11  (pattern 4 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: K=4979604.401
    L  =J11/E11   <- as written in L11  (pattern 5 of 5 in this row)  fmt 0%
        values: L=0.364107697
    H  EMPTY (no value, no formula)
[12] A="Post event coverage surveys"
    B:C,F:G,I  entered values: B=1200000, C=510000, F=138382.8443, G=317095.8488, I=216170.5312  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E  =SUM(B12:D12)   <- as written in E12  (pattern 1 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: E=1710000
    J  =SUM(F12:I12)   <- as written in J12  (pattern 2 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=671649.2242
    K  =+E12-J12   <- as written in K12  (pattern 3 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: K=1038350.776
    L  =J12/E12   <- as written in L12  (pattern 4 of 4 in this row)  fmt 0%
        values: L=0.3927773241
    D,H  EMPTY (no value, no formula)
[13] A="VACs procurement"
    B  =922106-219652.710776258   <- as written in B13  (pattern 1 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=702453.2892
    C,F:G  entered values: C=587827, F=359337.8959, G=357031.6574  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E  =SUM(B13:D13)   <- as written in E13  (pattern 2 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: E=1290280.289
    J  =SUM(F13:I13)   <- as written in J13  (pattern 3 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=716369.5533
    K  =+E13-J13   <- as written in K13  (pattern 4 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: K=573910.736
    L  =J13/E13   <- as written in L13  (pattern 5 of 5 in this row)  fmt 0%
        values: L=0.5552046011
    D,H:I  EMPTY (no value, no formula)
[14] A="Program Management (ALLOCATED)"
    B:K  =SUM(B15:B17)   <- as written in B14  (pattern 1 of 2 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=1224418, C=926539, D=0, E=2150957, F=78364.95627, G=501936.4672, H=0, I=0, J=580301.4234, K=1570655.577
    L  =J14/E14   <- as written in L14  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.269787552
[15] A="Country Program and Technical Support"
    B:C,F:G  entered values: B=758341, C=326246, F=33592.62179, G=251259.72  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E  =SUM(B15:D15)   <- as written in E15  (pattern 1 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: E=1084587
    J  =SUM(F15:I15)   <- as written in J15  (pattern 2 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=284852.3418
    K  =+E15-J15   <- as written in K15  (pattern 3 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: K=799734.6582
    L  =J15/E15   <- as written in L15  (pattern 4 of 4 in this row)  fmt 0%
        values: L=0.2626366919
    D,H:I  EMPTY (no value, no formula)
[16] A="Regional and Global Program and Technical Support"
    B:C,F:G  entered values: B=406077, C=580293, F=42236.19829, G=234986.9639  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E  =SUM(B16:D16)   <- as written in E16  (pattern 1 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: E=986370
    J  =SUM(F16:I16)   <- as written in J16  (pattern 2 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=277223.1622
    K  =+E16-J16   <- as written in K16  (pattern 3 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: K=709146.8379
    L  =J16/E16   <- as written in L16  (pattern 4 of 4 in this row)  fmt 0%
        values: L=0.2810539272
    D,H:I  EMPTY (no value, no formula)
[17] A="Travel"
    B:C,F:G  entered values: B=60000, C=20000, F=2536.13619, G=15689.78331  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E  =SUM(B17:D17)   <- as written in E17  (pattern 1 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: E=80000
    J  =SUM(F17:I17)   <- as written in J17  (pattern 2 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=18225.9195
    K  =+E17-J17   <- as written in K17  (pattern 3 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: K=61774.0805
    L  =J17/E17   <- as written in L17  (pattern 4 of 4 in this row)  fmt 0%
        values: L=0.2278239938
    D,H:I  EMPTY (no value, no formula)
[18] A="Total direct cost"
    B:K  =SUM(B10,B14)   <- as written in B18  (pattern 1 of 2 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=7784000, C=3024216.957, D=2173913.043, E=12982130, F=2378631.856, G=1606782.923, H=0, I=834193.7312, J=4819608.511, K=8162521.489
    L  =J18/E18   <- as written in L18  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.3712494414
[19] A="Indirect 15%"
    B:E  =B18*0.15   <- as written in B19  (pattern 1 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=1167600, C=453632.5435, D=326086.9565, E=1947319.5
    F:I  entered values: F=356794.7785, G=241017.4385, H=0, I=125129.0597  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    J  =SUM(F19:I19)   <- as written in J19  (pattern 2 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=722941.2766
    K  =+E19-J19   <- as written in K19  (pattern 3 of 4 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: K=1224378.223
    L  =J19/E19   <- as written in L19  (pattern 4 of 4 in this row)  fmt 0%
        values: L=0.3712494414
[20] A="Interest earned as of Feb 2024"
    C,J  entered values: C=9836, J=0  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E  =SUM(B20:D20)   <- as written in E20  (pattern 1 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: E=9836
    K  =+E20-J20   <- as written in K20  (pattern 2 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: K=9836
    L  =J20/E20   <- as written in L20  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0
    D,F:I  EMPTY (no value, no formula)
[21] A="Grand Total"
    B,F:J  =SUM(B19,B18)   <- as written in B21  (pattern 1 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=8951600, F=2735426.635, G=1847800.362, H=0, I=959322.7909, J=5542549.788
    C:E,K  =SUM(C19,C18,C20)   <- as written in C21  (pattern 2 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=3487685.5, D=2500000, E=14939285.5, K=9396735.712
    L  =J21/E21   <- as written in L21  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0.3710050114
```
