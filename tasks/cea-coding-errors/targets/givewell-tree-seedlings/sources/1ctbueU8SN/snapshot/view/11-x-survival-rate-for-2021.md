# X. Survival Rate for 2021

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="From Ajaw's 2020 Survival Study Report" | E="From tab 1" | G="Calculated"
[2] A="Tree Species" | B="2020 Survival Rate Study Sample Size" | C="2020 Survival Rates (~12 months)" | E="Incremental trees planted per farmer, 2021" | G="weighted avg survival rate to apply to 2021"
[3] A="Decurrens"
    B  entered values: B=525
    C  entered values: C=0.363  fmt 0.00%
    E  ='1. All Trees Visually Verified '!E12   <- as written in E3  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=8.1456
    G  =E3*C3   <- as written in G3  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=2.9568528
    D,F  EMPTY (no value, no formula)
[4] A="Grevillea"
    B  entered values: B=643
    C  entered values: C=0.534  fmt 0.00%
    E  ='1. All Trees Visually Verified '!E14   <- as written in E4  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=17.6954
    G  =E4*C4   <- as written in G4  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=9.4493436
    D,F  EMPTY (no value, no formula)
[5] A="Gesho"
    B  entered values: B=1072
    C  entered values: C=0.586  fmt 0.00%
    E  ='1. All Trees Visually Verified '!E13   <- as written in E5  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=18.4691
    G  =E5*C5   <- as written in G5  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=10.8228926
    D,F  EMPTY (no value, no formula)
[6] A="Wanza"
    B  entered values: B=349
    C  entered values: C=0.331  fmt 0.00%
    E  ='1. All Trees Visually Verified '!E15   <- as written in E6  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=3.8163
    G  =E6*C6   <- as written in G6  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=1.2631953
    D,F  EMPTY (no value, no formula)
[7]
    E  =sum(E3:E6)   <- as written in E7  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=48.1264
    G  =sum(G3:G6)/E7   <- as written in G7  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.508915778
```
