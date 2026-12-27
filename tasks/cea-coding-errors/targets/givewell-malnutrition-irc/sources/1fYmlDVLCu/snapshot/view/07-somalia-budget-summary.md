# SOMALIA BUDGET SUMMARY

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[3] C="SOMALIA SUMMARY BUDGET"
[4] C="N°" | D="RUBRIQUES" | E="3 MOIS" | F="Y4" | G="TOTAL" | H="%"
[5] D="Subtotal Personnel"
    C  entered values: C=1
    E:F  entered values: E=72619.28597, F=303017.0339  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  =E5+F5   <- as written in G5  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=375636.3199
    H  =G5/$G$14   <- as written in H5  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2907826433
[6] D="Subtotal Benefits"
    C  entered values: C=2
    E:F  entered values: E=12701.85824, F=52473.56476  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  =E6+F6   <- as written in G6  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=65175.423
    H  =G6/$G$14   <- as written in H6  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.05045274053
[7] D="Subtotal Travel"
    C  entered values: C=3
    E:F  entered values: E=10616.29288, F=25118.52044  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  =E7+F7   <- as written in G7  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=35734.81332
    H  =G7/$G$14   <- as written in H7  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.0276625633
[8] D="Subtotal Equipment"
    C  entered values: C=4  fmt #,##0
    E:F  entered values: E=1991.922251, F=7862.88636  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  =E8+F8   <- as written in G8  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=9854.808611
    H  =G8/$G$14   <- as written in H8  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.00762867472
[9] D="Subtotal Supplies"
    C,E:F  entered values: C=5, E=66500.1677, F=488912.9209  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  =E9+F9   <- as written in G9  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=555413.0887
    H  =G9/$G$14   <- as written in H9  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.4299490691
[10] D="Subtotal Contracted Services"
    C,E:F  entered values: C=6, E=10053.57897, F=42808.43074  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  =E10+F10   <- as written in G10  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=52862.0097
    H  =G10/$G$14   <- as written in H10  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.04092084311
[11] D="Subtotal Other Direct Costs"
    C,E:F  entered values: C=7, E=15087.71728, F=53863.05577  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  =E11+F11   <- as written in G11  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=68950.77305
    H  =G11/$G$14   <- as written in H11  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.05337526481
[12] D="TOTAL DIRECT COST"
    E:F  =SUM(E5:E11)   <- as written in E12  (pattern 1 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=189570.8233, F=974056.4129
    G  =E12+F12   <- as written in G12  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=1163627.236
    H  =G12/$G$14   <- as written in H12  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.9007717989
[13] D="ICR 11,11%"
    E:F  =(E12-E8)*11.11%   <- as written in E13  (pattern 1 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=20840.0159, F=107344.1008
    G  =E13+F13   <- as written in G13  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=128184.1167
    H  =G13/$G$14   <- as written in H13  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.0992282011
[14] D="TOTAL PROJECT BUDGET"
    E:G  =E12+E13   <- as written in E14  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=210410.8392, F=1081400.514, G=1291811.353
    H  =G14/$G$14   <- as written in H14  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[15]
    G  entered values: G=0  fmt #,##0;[Red](#,##0)
    H  =G15/$G$14   <- as written in H15  fmt 0%
        values: H=0
[17] D="ACTUAL STATEMENT" | E="Target/Admission enfants"
    G  entered values: G=11158
[18] E="Cost per child"
    G  =G14/G17   <- as written in G18  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=115.7744536
[19] E="Reference Cost per Child"
    G  entered values: G=116  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
[20] E="Cost per child to reduice"
    G  =G19-G18   <- as written in G20  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=0.2255464328
```
