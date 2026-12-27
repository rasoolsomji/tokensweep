# Conservative budget, based on 5

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cost per child based on Project Overview Two-Pager, old projetions based on 3 grades and 5 years, rather than 4 grades and 6 years"
[2] A="Source:" | B="https://drive.google.com/drive/folders/1tDolTWDqUZIJ57fFwjO0HWhgBaTGgIUx"
[3] B="children" | C="cost/child" | D="total" | F="joe wolf"
[4]
    A:C  entered values: A=2023, B=139, C=47
    D  =B4*C4   <- as written in D4  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: D=6533
    E  =B4*84*160/600   <- as written in E4  (pattern 2 of 5 in this row)
        values: E=3113.6
    F  =B4*4/3.15   <- as written in F4  (pattern 3 of 5 in this row)
        values: F=176.5079365
    G  =(#REF!*(F4-#REF!)+#REF!*#REF!)/F4   <- as written in G4  (pattern 4 of 5 in this row)
        values: G=#REF!
    H  =E4/D4   <- as written in H4  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: H=0.4765957447
[5]
    A  =A4+1   <- as written in A5  (pattern 1 of 6 in this row)
        values: A=2024
    B:C  entered values: B=693, C=36
    D  =B5*C5   <- as written in D5  (pattern 2 of 6 in this row)  fmt "$"#,##0.00
        values: D=24948
    E  =(B5-B4)*84*160/600+B5*5   <- as written in E5  (pattern 3 of 6 in this row)
        values: E=15874.6
    F  =B5*4/3.15   <- as written in F5  (pattern 4 of 6 in this row)
        values: F=880
    G  =(#REF!*(F5-F4)+#REF!*F4)/F5   <- as written in G5  (pattern 5 of 6 in this row)
        values: G=#REF!
    H  =E5/D5   <- as written in H5  (pattern 6 of 6 in this row)  fmt "$"#,##0.00
        values: H=0.6363075196
[6]
    A  =A5+1   <- as written in A6  (pattern 1 of 6 in this row)
        values: A=2025
    B:C  entered values: B=1387, C=22
    D  =B6*C6   <- as written in D6  (pattern 2 of 6 in this row)  fmt "$"#,##0.00
        values: D=30514
    E  =(B6-B5)*84*160/600+B6*5   <- as written in E6  (pattern 3 of 6 in this row)
        values: E=22480.6
    F  =B6*4/3.15   <- as written in F6  (pattern 4 of 6 in this row)
        values: F=1761.269841
    G  =(#REF!*(F6-F5)+#REF!*F5)/F6   <- as written in G6  (pattern 5 of 6 in this row)
        values: G=#REF!
    H  =E6/D6   <- as written in H6  (pattern 6 of 6 in this row)  fmt "$"#,##0.00
        values: H=0.736730681
[7]
    A  =A6+1   <- as written in A7  (pattern 1 of 6 in this row)
        values: A=2026
    B:C  entered values: B=2080, C=16
    D  =B7*C7   <- as written in D7  (pattern 2 of 6 in this row)  fmt "$"#,##0.00
        values: D=33280
    E  =(B7-B6)*84*160/600+B7*5   <- as written in E7  (pattern 3 of 6 in this row)
        values: E=25923.2
    F  =B7*4/3.15   <- as written in F7  (pattern 4 of 6 in this row)
        values: F=2641.269841
    G  =(#REF!*(F7-F6)+#REF!*F6)/F7   <- as written in G7  (pattern 5 of 6 in this row)
        values: G=#REF!
    H  =E7/D7   <- as written in H7  (pattern 6 of 6 in this row)  fmt "$"#,##0.00
        values: H=0.7789423077
[8]
    A  =A7+1   <- as written in A8  (pattern 1 of 6 in this row)
        values: A=2027
    B:C  entered values: B=2774, C=15
    D  =B8*C8   <- as written in D8  (pattern 2 of 6 in this row)  fmt "$"#,##0.00
        values: D=41610
    E  =(B8-B7)*84*160/600+B8*5   <- as written in E8  (pattern 3 of 6 in this row)
        values: E=29415.6
    F  =B8*4/3.15   <- as written in F8  (pattern 4 of 6 in this row)
        values: F=3522.539683
    G  =(#REF!*(F8-F7)+#REF!*F7)/F8   <- as written in G8  (pattern 5 of 6 in this row)
        values: G=#REF!
    H  =E8/D8   <- as written in H8  (pattern 6 of 6 in this row)  fmt "$"#,##0.00
        values: H=0.7069358327
[11] A="total"
    B,D  =sum(B4:B8)   <- as written in B11
        values: B=7073, D=136885
[13] A="cost per child year"
    D  =D11/sum(B4:B8)   <- as written in D13  fmt "$"#,##0.00
        values: D=19.35317404
```
