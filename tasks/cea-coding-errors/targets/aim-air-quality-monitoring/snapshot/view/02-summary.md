# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Cost per year at scale" | C="Impact per year at scale" | D="CEA at scale" | E="NPV cost" | F="NPV impact" | G="CEA"
[2] A="More local groups"
    B  ='ToC #1 More local groups'!B102   <- as written in B2  (pattern 1 of 5 in this row)  fmt [$$]#,##0
        values: B=400000
    C  ='ToC #1 More local groups'!B104   <- as written in C2  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=7227.041733
    D,G  =B2/C2   <- as written in D2  (pattern 3 of 5 in this row)  fmt [$$]#,##0
        values: D=55.34768094, G=59.89255706
    E  ='ToC #1 More local groups'!B281   <- as written in E2  (pattern 4 of 5 in this row)  fmt [$$]#,##0
        values: E=2444104.21
    F  ='ToC #1 More local groups'!B282   <- as written in F2  (pattern 5 of 5 in this row)  fmt #,##0
        values: F=40808.14595
[3] A="Stronger local teams"
    B  ='ToC #2 Stronger local teams '!B104   <- as written in B3  (pattern 1 of 5 in this row)  fmt [$$]#,##0
        values: B=400000
    C  ='ToC #2 Stronger local teams '!B106   <- as written in C3  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=2990.537789
    D,G  =B3/C3   <- as written in D3  (pattern 3 of 5 in this row)  fmt [$$]#,##0
        values: D=133.7552066, G=144.7385186
    E  ='ToC #2 Stronger local teams '!B284   <- as written in E3  (pattern 4 of 5 in this row)  fmt [$$]#,##0
        values: E=2444104.21
    F  ='ToC #2 Stronger local teams '!B285   <- as written in F3  (pattern 5 of 5 in this row)  fmt #,##0
        values: F=16886.34259
[4] A="Total GHD"
    B,E  =B2   <- as written in B4  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=400000, E=2444104.21
    C,F  =SUM(C2:C3)   <- as written in C4  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=10217.57952, F=57694.48854
    D,G  =B4/C4   <- as written in D4  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: D=39.14821501, G=42.3628716
[6] A="CO2"
    B  =B4   <- as written in B6  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=400000
    C  ='GHG BOTEC'!B16   <- as written in C6  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=31425.85155
    D  =B6/C6   <- as written in D6  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: D=12.72837426
```
