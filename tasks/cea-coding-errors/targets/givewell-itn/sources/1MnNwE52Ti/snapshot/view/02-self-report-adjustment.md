# Self-report adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Self-report adjustment: net presence with self-reported vs. registered nets as denominators, 9 months post-distribution"
[3] A="Distribution" | B="% self-reported nets received present" [note] | C="% registered nets present" [note] | D="% registered nets reported received" [note] | E="Weight on self-reports" [note] | F="Best guess: % registered nets received" | G="Self-report adjustment" [note]
[4] A="Uganda"
    B:C  entered values: B=0.9655142, C=0.9241275  fmt 0%
    D  =C4/B4   <- as written in D4  (pattern 1 of 3 in this row)  fmt 0%
        values: D=0.9571350685
    E  entered values: E=0.5
    F  =E4*D4+(1-E4)*1   <- as written in F4  (pattern 2 of 3 in this row)  fmt 0%
        values: F=0.9785675343
    G  =F4/D4   <- as written in G4  (pattern 3 of 3 in this row)  fmt 0%
        values: G=1.022392311
[5] A="Malawi"
    B:C  entered values: B=0.9811054, C=0.9341195  fmt 0%
    D  =C5/B5   <- as written in D5  (pattern 1 of 3 in this row)  fmt 0%
        values: D=0.9521092229
    E  entered values: E=0.5
    F  =E5*D5+(1-E5)*1   <- as written in F5  (pattern 2 of 3 in this row)  fmt 0%
        values: F=0.9760546115
    G  =F5/D5   <- as written in G5  (pattern 3 of 3 in this row)  fmt 0%
        values: G=1.025149834
[6] A="Guinea"
    B:C  entered values: B=0.9603795, C=0.875399  fmt 0%
    D  =C6/B6   <- as written in D6  (pattern 1 of 3 in this row)  fmt 0%
        values: D=0.9115136256
    E  entered values: E=0.5
    F  =E6*D6+(1-E6)*1   <- as written in F6  (pattern 2 of 3 in this row)  fmt 0%
        values: F=0.9557568128
    G  =F6/D6   <- as written in G6  (pattern 3 of 3 in this row)  fmt 0%
        values: G=1.048538152
[7] A="Average"
    B:G  =average(B4:B6)   <- as written in B7  fmt 0%
        values: B=0.9689997, C=0.9112153333, D=0.940252639, E=0.5, F=0.9701263195, G=1.032026766
```
