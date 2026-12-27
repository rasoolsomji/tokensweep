# Impact Numbers (Draft)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Area" | C="Decurrens" | D="Gesho" | E="Grevillea" | F="Wanza" | G="Total"
[3] B="OAF Trees Planted (est)"
    C:G  ='4. Scale_ReportedOct9'!C41   <- as written in C3  fmt #,##0.0
        values: C=#REF!, D=#REF!, E=#REF!, F=#REF!, G=#REF!
[4] B="Share of Total OAF Trees Planted"
    C:F  =C3/$G$3   <- as written in C4  fmt 0.0%
        values: C=#REF!, D=#REF!, E=#REF!, F=#REF!
[5] B="Treatment Trees Verified after 3 months (includes non OAF trees)"
    C:F  =#REF!   <- as written in C5  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: C=#REF!, D=#REF!, E=#REF!, F=#REF!
    G  =SUM(C5:F5)   <- as written in G5  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=#REF!
[6] B="Control Trees Verified after 3 months"
    C:F  =#REF!   <- as written in C6  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: C=#REF!, D=#REF!, E=#REF!, F=#REF!
    G  =SUM(C6:F6)   <- as written in G6  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=#REF!
[7] B="Incremental Impact on Trees Verified Planted"
    C:F  =#REF!   <- as written in C7  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: C=#REF!, D=#REF!, E=#REF!, F=#REF!
    G  =SUM(C7:F7)   <- as written in G7  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=#REF!
[8] B="Share of Incremental Trees Planted"
    C:F  =C7/$G$7   <- as written in C8  fmt 0%
        values: C=#REF!, D=#REF!, E=#REF!, F=#REF!
[9] B="Share of Incremental Trees Survived"
    C:F  =C13/$G$13   <- as written in C9  fmt 0%
        values: C=#REF!, D=#REF!, E=#REF!, F=#REF!
[10] B="Share of Sales Trees Planted"
    D:E  =D7/($D$7+$E$7)   <- as written in D10  fmt 0%
        values: D=#REF!, E=#REF!
[11] B="Share of Free Trees Planted"
    C  =C7/(C7+F7)   <- as written in C11  (pattern 1 of 2 in this row)  fmt 0%
        values: C=#REF!
    F  =F7/(F7+C7)   <- as written in F11  (pattern 2 of 2 in this row)  fmt 0%
        values: F=#REF!
[12] B="Survival Rates Expected"
    C:F  entered values: C=0.46, D=0.62, E=0.63, F=0.46  fmt 0%
[13] B="Expected Incremental Trees Survived"
    C:F  =C7*C12   <- as written in C13  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: C=#REF!, D=#REF!, E=#REF!, F=#REF!
    G  =SUM(C13:F13)   <- as written in G13  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=#REF!
[14] B="Impact per tree (2019)"
    C:G  entered values: C=0.7, D=6.3, E=3.1, F=11.1, G=3.6  fmt "$"#,##0.00
[15] B="Impact per tree 2020 (with Eucalyptus as OC)"
    C:F  entered values: C=0.13, D=5.83, E=1.96, F=10.4  fmt "$"#,##0.00
    G  =SUMPRODUCT(C15:F15,C9:F9)   <- as written in G15  fmt "$"#,##0.00
        values: G=#REF!
[16] B="Impact per tree 2020"
    C:F  entered values: C=0.62, D=6.45, E=3.23, F=11.68  fmt "$"#,##0.00
    G  =SUMPRODUCT(C16:F16,C9:F9)   <- as written in G16  fmt "$"#,##0.00
        values: G=#REF!
[17] B="Impact per SALES tree 2020"
    D:E  =D16   <- as written in D17  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=6.45, E=3.23
    G  =(D17*D10)+(E17*E10)   <- as written in G17  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: G=#REF!
    F  EMPTY (no value, no formula)
[18] B="Impact per FREE tree 2020"
    C,F  =C16   <- as written in C18  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.62, F=11.68
    G  =(C18*C11)+(F18*F11)   <- as written in G18  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: G=#REF!
    D:E  EMPTY (no value, no formula)
[19] B="Total Impact per farmer"
    C:F  =C16*C13   <- as written in C19  (pattern 1 of 2 in this row)
        values: C=#REF!, D=#REF!, E=#REF!, F=#REF!
    G  =SUM(C19:F19)   <- as written in G19  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: G=#REF!
```
