# Source Room for funding (2022)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Projected expenditure" | B="USD" | C="Funding gap2"
[2] A="Projected expenditure 20221"
    B  ='Source 2022-25 projections (202'!D16   <- as written in B2  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=55828341.58
    C  =B2+'Source Funds in bank (2022)'!B29   <- as written in C2  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-115584082.9
[3] A="Projected expenditure 2023"
    B  ='Source 2022-25 projections (202'!G16   <- as written in B3  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=95557968.76
    C  =B3+C2   <- as written in C3  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-20026114.1
[4] A="Projected expenditure 2024"
    B  ='Source 2022-25 projections (202'!I16   <- as written in B4  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=118305136.2
    C  =B4+C3   <- as written in C4  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=98279022.14
[5] A="Projected expenditure 2025"
    B  ='Source 2022-25 projections (202'!K16   <- as written in B5  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=136320371.8
    C  =B5+C4   <- as written in C5  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=234599394
[6] A="TOTAL"
    B  =SUM(B2:B4)   <- as written in B6  fmt #,##0
        values: B=269691446.6
[7] A="Projected expenditure 20221"
[8] A="2Balance after committed funds as of 30 April 2022 plus projected expenditure"
```
