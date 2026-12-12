# Calculation Nigeria 2019 post-c

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, Coverage report, 2019"
[3] A="Nigeria post-cycle coverage, total, weighted by target population (added by GiveWell)"
[4] A="State" | B="Target population" [note] | C="EoC cycle 1" | D="EoC cycle 2" | E="EoC cycle 3"
[5] A="Jigawa"
    B  entered values: B=1248011  fmt #,##0
    C  ='Source 2019 post-cycle coverage'!D18   <- as written in C5  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.965
    D  ='Source 2019 post-cycle coverage'!D19   <- as written in D5  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.986
    E  ='Source 2019 post-cycle coverage'!D20   <- as written in E5  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.987
[6] A="Katsina"
    B  entered values: B=394397  fmt #,##0
    C  ='Source 2019 post-cycle coverage'!D23   <- as written in C6  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.984
    D  ='Source 2019 post-cycle coverage'!D24   <- as written in D6  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.985
    E  ='Source 2019 post-cycle coverage'!D25   <- as written in E6  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.968
[7] A="Sokoto"
    B  entered values: B=1026555  fmt #,##0
    C  ='Source 2019 post-cycle coverage'!D28   <- as written in C7  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.977
    D  ='Source 2019 post-cycle coverage'!D29   <- as written in D7  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.996
    E  ='Source 2019 post-cycle coverage'!D30   <- as written in E7  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.994
[8] A="Yobe"
    B  entered values: B=136015  fmt #,##0
    C  ='Source 2019 post-cycle coverage'!D33   <- as written in C8  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.986
    D  ='Source 2019 post-cycle coverage'!D34   <- as written in D8  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.973
    E  ='Source 2019 post-cycle coverage'!D35   <- as written in E8  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.982
[9] A="Zamfara"
    B  entered values: B=1067315  fmt #,##0
    C  ='Source 2019 post-cycle coverage'!D38   <- as written in C9  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.914
    D  ='Source 2019 post-cycle coverage'!D39   <- as written in D9  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.957
    E  ='Source 2019 post-cycle coverage'!D40   <- as written in E9  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.963
[10] A="TOTAL"
    B  =SUM(B5:B9)   <- as written in B10  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3872293
    C:E  =SUMPRODUCT(C5:C9,$B$5:$B$9)/$B$10   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.9567969671, D=0.9800993161, E=0.9801298347
```
