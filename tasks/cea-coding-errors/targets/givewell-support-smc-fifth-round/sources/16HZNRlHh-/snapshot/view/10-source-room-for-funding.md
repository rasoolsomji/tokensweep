# Source Room for funding

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Projected expenditure" [note] | B="USD" | C="Balance"
[2] A="Projected expenditure (excl. committed funds and actuals Jan-Mar) 2021"
    B  ='Source 2021-24 projections'!E15-'Source 2021-24 projections'!C15-'Source Funds in bank & committe'!B20   <- as written in B2  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=42370959.02
    C  =B2+'Source Funds in bank & committe'!B23   <- as written in C2  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-44205059.83
[3] A="Projected expenditure 2022"
    B  ='Source 2021-24 projections'!H15   <- as written in B3  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=63367459.36
    C  =B3+C2   <- as written in C3  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=19162399.53
[4] A="Projected expenditure 2023"
    B  ='Source 2021-24 projections'!K15   <- as written in B4  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=73676078.63
    C  =B4+C3   <- as written in C4  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=92838478.16
[5] A="Projected expenditure 2024"
    B  ='Source 2021-24 projections'!N15   <- as written in B5  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=84279609.34
    C  =B5+C4   <- as written in C5  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=177118087.5
[6] A="TOTAL"
    B  =SUM(B2:B4)   <- as written in B6  fmt #,##0
        values: B=179414497
```
