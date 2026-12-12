# Source Mozambique  (2022)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Target population" | C="Number of treatments" | D="Cost per child and cycle" | E="Budget" | F="Annual budget" | G="Notes"
[2] A="Mozambique 21/22 (2)" | D="-" | G="20% of 2022 country budget"
    B  =114276   <- as written in B2  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=114276
    C  =B2*4   <- as written in C2  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=457104
    E  ='Source 2022-25 projections (202'!E5*0.2   <- as written in E2  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=1361582.666
    F  =E2+E3   <- as written in F2  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=6807913.328
[3] A="Mozambique 22/23 (1)" | G="80% of 2022 country budget; 70% of 2022/23 campaign costs"
    B  entered values: B=1281909.05  fmt #,##0
    C  =B3*4   <- as written in C3  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=5127636.2
    D  =SUM(E3:E4)/C3   <- as written in D3  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: D=1.517360451
    E  ='Source 2022-25 projections (202'!E5*0.8   <- as written in E3  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=5446330.663
[4] A="Mozambique 22/23 (2)" | G="30% of 2022/23 campaign costs"
    E  =E3/0.7*0.3   <- as written in E4  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=2334141.713
    F  =E4+E5   <- as written in F4  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=11201736.88
[5] A="Mozambique 23/24 (1)" | G="2.9% population growth in Nampula + 1 new province 10% reduction of unit cost during phased scale-up 70% of 2022/23 campaign costs"
    B  =B3*1.029+1000000   <- as written in B5  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=2319084.412
    C  =B5*4   <- as written in C5  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=9276337.65
    D  =D3*0.9   <- as written in D5  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: D=1.365624406
    E  =C5*D5*0.7   <- as written in E5  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=8867595.162
[6] A="Mozambique 23/24 (2)" | G="30% of 2023/24 campaign costs"
    E  =C5*D5*0.3   <- as written in E6  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=3800397.927
    F  =E6+E7   <- as written in F6  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=15454051.31
[7] A="Mozambique 24/25 (1)" | G="2.9% population growth + 1 new province 10% reduction of unit cost during phased scale-up 70% of 2023/24 campaign costs"
    B  =B5*1.029+1000000   <- as written in B7  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=3386337.86
    C  =B7*4   <- as written in C7  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=13545351.44
    D  =D5*0.9   <- as written in D7  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: D=1.229061965
    E  =C7*D7*0.7   <- as written in E7  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=11653653.38
[8] A="Mozambique 24/25 (2)" | G="30% of 2024/25 campaign costs"
    E  =C7*D7*0.3   <- as written in E8  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=4994422.878
    F  =E8+E9   <- as written in F8  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=16386451.74
[9] A="Mozambique 25/26 (1)" | G="2.9% population growth 5% reduction of unit cost during final phase of scale-up 70% of 2025/26 campaign costs"
    B  =B7*1.029   <- as written in B9  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=3484541.658
    C  =B9*4   <- as written in C9  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=13938166.63
    D  =D7*0.95   <- as written in D9  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: D=1.167608867
    E  =C9*D9*0.7   <- as written in E9  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=11392028.86
[10] A="Mozambique 25/26 (2)" | G="30% of 2025/26 campaign costs"
    E  =C9*D9*0.3   <- as written in E10  fmt #,##0
        values: E=4882298.084
```
