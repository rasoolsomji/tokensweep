# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Policy" | B="Country" | C="Charity cost per DALY equivalent" | D="Total cost per DALY equivalent" | H="Population" | I="Adjusted cost effectiveness to pop of:"
    J  entered values: J=25000000  fmt #,##0
[2] A="Seat bealts - improved law" | B="Egypt"
    C  ='Seat belts - Improved law'!B56   <- as written in C2  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=16.87790676
    D  ='Seat belts - Improved law'!B57   <- as written in D2  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=89.69581502
    H  entered values: H=113677680  fmt #,##0
    I  =C2*H2/$J$1   <- as written in I2  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: I=76.74565136
    E:G  EMPTY (no value, no formula)
[3] A="Seat belts - New law" | B="Mexico"
    C  ='Seat belts - New law'!B62   <- as written in C3  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=18.94097462
    D  ='Seat belts - New law'!B63   <- as written in D3  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=47.58035496
    H  entered values: H=128964903  fmt #,##0
    I  =C3*H3/$J$1   <- as written in I3  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: I=97.70883818
    E:G  EMPTY (no value, no formula)
[4] A="Child restraints - New law" | B="Sudan"
    C  ='Child restraints - New law'!B59   <- as written in C4  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=68.56238736
    D  ='Child restraints - New law'!B60   <- as written in D4  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=318.1847824
[5] A="Drink driving - improved law" | B="Indonesia"
    C  ='Drink driving - Improved law'!B58   <- as written in C5  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: C=212.4021643
    D  ='Drink driving - Improved law'!B59   <- as written in D5  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: D=2961.691883
[6] A="Speed limit - improved law (without traffic calming)" | B="Brazil"
    C  ='Speed limit-Improved law (witho'!B59   <- as written in C6  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=3.009808081
    D  ='Speed limit-Improved law (witho'!B60   <- as written in D6  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: D=41.96814187
    H  entered values: H=216422446  fmt #,##0
    I  =C6*H6/$J$1   <- as written in I6  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: I=26.05560107
    E:G  EMPTY (no value, no formula)
[7] A="Speed limit - improved law (with traffic calming)" | B="Brazil"
    C  ='Speed limits - Improved law (wi'!B64   <- as written in C7  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=13.68808983
    D  ='Speed limits - Improved law (wi'!B65   <- as written in D7  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=592.653514
    H  entered values: H=216422446  fmt #,##0
    I  =C7*H7/$J$1   <- as written in I7  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: I=118.4963953
    E:G  EMPTY (no value, no formula)
[8] A="Country advocacy" | B="Egypt" | C="$5.73" | E="https://docs.google.com/spreadsheets/d/1U0WdV5stBgY8PAuDT49TS-Mz6e4bjN5uI_j2BBw0ed8/edit#gid=288754074"
    D  entered values: D=54.74  fmt [$$]#,##0.00
[9] A="Country advocacy" | B="Brazil" | C="$5.48" | E="https://docs.google.com/spreadsheets/d/1EOOqxiWJIDZtxpj0nyc1ZFE5Fkho8utr5fuV9NpM2cU/edit#gid=0"
    D  entered values: D=75.13  fmt [$$]#,##0.00
[11] A="Alcohol tax" | B="Average country in SSA"
    C  entered values: C=96  fmt [$$]#,##0.00
```
