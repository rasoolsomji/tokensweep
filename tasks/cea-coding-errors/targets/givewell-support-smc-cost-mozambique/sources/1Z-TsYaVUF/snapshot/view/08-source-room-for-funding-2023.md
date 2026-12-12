# Source Room for funding (2023)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, Room for more funding analysis, 2023"
[2] A="Projected expenditure" | B="USD" | C="Funding gap¹"
[3] A="Projected expenditure 2023¹"
    B  ='Source 2023-26 projections (202'!D19   <- as written in B3  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=56157113.54
    C  =B3+'Source Funds in bank (2023)'!B28   <- as written in C3  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-125974072.6
[4] A="Projected expenditure 2024"
    B  ='Source 2023-26 projections (202'!G19   <- as written in B4  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=82003584.56
    C  =B4+C3   <- as written in C4  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-43970488
[5] A="Projected expenditure 2025"
    B  ='Source 2023-26 projections (202'!I19   <- as written in B5  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=95439151.41
    C  =B5+C4   <- as written in C5  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=51468663.42
[6] A="Projected expenditure 2026"
    B  ='Source 2023-26 projections (202'!K19   <- as written in B6  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=102851822.8
    C  =B6+C5   <- as written in C6  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=154320486.2
[7] A="TOTAL"
    B  =SUM(B3:B6)   <- as written in B7  fmt #,##0
        values: B=336451672.3
[8] A="¹Balance after committed funds as of 30 April 2023 plus projected expenditure May-Dec 23"
```
