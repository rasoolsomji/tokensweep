# UN IGME and other survey data

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | B="UN IGME u5mr, 2021 (deaths per 1,000 live births)" [note] | C="Probability of death before age 5"
[2] A="Chad"
    B  entered values: B=106.38
    C  =B2/1000   <- as written in C2  fmt #,##0.000
        values: C=0.10638
[3] A="DRC"
    B  entered values: B=78.15
    C  =B3/1000   <- as written in C3  fmt #,##0.000
        values: C=0.07815
[4] A="South Sudan"
    B  entered values: B=98.77
    C  =B4/1000   <- as written in C4  fmt #,##0.000
        values: C=0.09877
[5] A="Uganda"
    B  entered values: B=41.99
    C  =B5/1000   <- as written in C5  fmt #,##0.000
        values: C=0.04199
[6] A="Zambia"
    B  entered values: B=57.16
    C  =B6/1000   <- as written in C6  fmt #,##0.000
        values: C=0.05716
[7] A="Uganda 2022"
    B  entered values: B=40.53
    C  =B7/1000   <- as written in C7  fmt #,##0.000
        values: C=0.04053
[9] A="Country-specific surveys"
[11] A="Uganda"
[12] A="Survey" | B="U5mr estimate (deaths per 1,000 live births)" | C="Year"
[13] A="Uganda Demographic and Health Survey 2022" [note] | C="2022"
    B  entered values: B=52  fmt #,##0
[15] A="DRC"
[16] A="Survey" | B="U5mr estimate (deaths per 1,000 live births)" | C="Year"
[17] A="Congo Democratic Republic Demographic and Health Survey 2023-24 - Key Indicators Report (French)" [note] | C="2023-24"
    B  entered values: B=92  fmt #,##0
[19] A="Zambia"
[20] A="Survey" | B="U5mr estimate (deaths per 1,000 live births)" | C="Year"
```
