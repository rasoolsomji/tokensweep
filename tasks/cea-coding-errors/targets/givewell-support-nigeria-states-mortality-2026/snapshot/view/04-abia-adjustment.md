# Abia adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Abia" | B="Annual malaria mortality rate among 1-59-month-olds" [note] | C="For year"
[2] A="GBD 2023 estimate"
    B  ='Nigeria 2023'!AE20   <- as written in B2  fmt 0.00%
        values: B=0.005068959149
    C  entered values: C=2023
[3] A="GBD 2021 estimate"
    B  entered values: B=0.0036  fmt 0.00%
    C  entered values: C=2021
[5] B="Final malaria mortality rate among 1-59-month-olds in Abia"
[6]
    B  =average(B2:B3)   <- as written in B6  fmt 0.00%
        values: B=0.004334479574
[7] A="% change from GBD 2023 estimate"
    B  =(B6-B2)/B2   <- as written in B7  fmt 0%
        values: B=-0.144897513
```
