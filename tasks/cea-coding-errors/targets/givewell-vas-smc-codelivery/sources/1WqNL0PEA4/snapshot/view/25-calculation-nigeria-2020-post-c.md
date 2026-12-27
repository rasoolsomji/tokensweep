# Calculation Nigeria 2020 post-c

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, 2020 SMC coverage report, Burkina Faso, Chad, Nigeria, Togo"
[3] A="Nigeria post-cycle coverage, total, weighted by target population (added by GiveWell)"
[4] A="State" | B="Target population" [note] | C="EoC cycle 1" | D="EoC cycle 2" | E="EoC cycle 3"
[5] A="Bauchi"
    B  entered values: B=694404  fmt #,##0
    C  ='Source 2020 post-cycle coverage'!D24   <- as written in C5  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.892
    D  ='Source 2020 post-cycle coverage'!D25   <- as written in D5  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.911
    E  ='Source 2020 post-cycle coverage'!D26   <- as written in E5  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.927
[6] A="Jigawa"
    B  entered values: B=1328357  fmt #,##0
    C  ='Source 2020 post-cycle coverage'!D29   <- as written in C6  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.957
    D  ='Source 2020 post-cycle coverage'!D30   <- as written in D6  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.971
    E  ='Source 2020 post-cycle coverage'!D31   <- as written in E6  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.978
[7] A="Kano"
    B  entered values: B=2899879  fmt #,##0
    C  ='Source 2020 post-cycle coverage'!D34   <- as written in C7  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.964
    D  ='Source 2020 post-cycle coverage'!D35   <- as written in D7  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.972
    E  ='Source 2020 post-cycle coverage'!D36   <- as written in E7  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.967
[8] A="Katsina"
    B  entered values: B=1873810  fmt #,##0
    C  ='Source 2020 post-cycle coverage'!D39   <- as written in C8  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.932
    D  ='Source 2020 post-cycle coverage'!D40   <- as written in D8  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.945
    E  ='Source 2020 post-cycle coverage'!D41   <- as written in E8  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.946
[9] A="Kebbi"
    B  entered values: B=1144284  fmt #,##0
    C  ='Source 2020 post-cycle coverage'!D44   <- as written in C9  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.878
    D  ='Source 2020 post-cycle coverage'!D45   <- as written in D9  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.918
    E  ='Source 2020 post-cycle coverage'!D46   <- as written in E9  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.926
[10] A="Sokoto"
    B  entered values: B=1146391  fmt #,##0
    C  ='Source 2020 post-cycle coverage'!D49   <- as written in C10  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.921
    D  ='Source 2020 post-cycle coverage'!D50   <- as written in D10  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.942
    E  ='Source 2020 post-cycle coverage'!D51   <- as written in E10  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.955
[11] A="Yobe"
    B  entered values: B=708829  fmt #,##0
    C  ='Source 2020 post-cycle coverage'!D54   <- as written in C11  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.96
    D  ='Source 2020 post-cycle coverage'!D55   <- as written in D11  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.957
    E  ='Source 2020 post-cycle coverage'!D56   <- as written in E11  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.935
[12] A="TOTAL"
    B  =SUM(B5:B11)   <- as written in B12  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=9795954
    C:E  =SUMPRODUCT(C5:C11,$B$5:$B$11)/$B$12   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.9364584191, D=0.9514715888, E=0.9531300791
```
