# 1-59 month malaria mortality ra

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="State" | B="Abia" | C="Borno" | D="FCT" | E="Kogi"
[2] A="Annual malaria mortality rate among 1-59-month-olds" [note]
    B  ='Abia adjustment'!B6   <- as written in B2  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.004334479574
    C  ='Borno adjustment'!B9   <- as written in C2  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.00331059967
    D  ='Nigeria 2023'!AL20   <- as written in D2  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.003205587241
    E  ='Nigeria 2023'!AN20   <- as written in E2  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002682641958
[4] A="[pre-update malaria mortality rate among 1-59-month-olds]" [note] | F="Average"
    B:E  entered values: B=0.0036, C=0.0023, D=0.0026, E=0.0026  fmt 0.00%
[5] A="% change"
    B:E  =(B2-B4)/B4   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.204022104, C=0.4393911611, D=0.2329181694, E=0.03178536852
    F  =average(B5:E5)   <- as written in F5  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.2270292007
```
