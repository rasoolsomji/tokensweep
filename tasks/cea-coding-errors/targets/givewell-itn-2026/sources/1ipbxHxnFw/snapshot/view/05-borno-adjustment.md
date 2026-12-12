# Borno adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="State/country" | B="Annual malaria mortality rate among 1-59-month-olds" [note] | C="% of burden compared to Borno"
[2] A="Borno" | C="-"
    B  ='Nigeria 2023'!AH20   <- as written in B2  fmt 0.00%
        values: B=0.002799181606
[3] A="Yobe"
    B  ='Nigeria 2023'!V20   <- as written in B3  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.002879382318
    C  =B3/B$2   <- as written in C3  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.028651486
[4] A="Gombe"
    B  ='Nigeria 2023'!T20   <- as written in B4  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.00356565205
    C  =B4/B$2   <- as written in C4  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.273819477
[5] A="Adamawa"
    B  ='Nigeria 2023'!S20   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.003486764643
    C  =B5/B$2   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.245637166
[6] D="Average/adjustment" [note]
    C  =average(C3:C5)   <- as written in C6  fmt 0%
        values: C=1.18270271
[7]
    C  =average(B3:B5)   <- as written in C7  fmt 0.00%
        values: C=0.00331059967
[8] B="Final malaria mortality rate among 1-59-month-olds in Borno"
[9]
    B  =B2*C6   <- as written in B9  fmt 0.00%
        values: B=0.00331059967
```
