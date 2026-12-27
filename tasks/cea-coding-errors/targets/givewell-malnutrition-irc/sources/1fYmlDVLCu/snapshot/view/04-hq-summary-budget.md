# HQ SUMMARY BUDGET

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[3] B="SUMMARY HQ BUDGET"
[5] B="N°" | C="RUBRIQUES" | D="3 MONTHS" | E="Y1" | F="Y2" | G="TOTAL"
[6] C="Subtotal Personnel"
    B  entered values: B=1
    D:F  entered values: D=79808.334, E=512844.7718, F=469590.2939  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  =SUM(D6:F6)   <- as written in G6  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=1062243.4
[7] C="Subtotal Benefits"
    B  entered values: B=2
    D:F  entered values: D=52406.74938, E=269226.2881, F=269539.2462  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  =SUM(D7:F7)   <- as written in G7  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=591172.2837
[8] C="Subtotal Travel"
    B  entered values: B=3
    D:F  entered values: D=0, E=100040, F=56284.8  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  =SUM(D8:F8)   <- as written in G8  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=156324.8
[9] C="Subtotal Equipment"
    B  entered values: B=4
    D:F  entered values: D=0, E=4500, F=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  =SUM(D9:F9)   <- as written in G9  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=4500
[10] C="Subtotal Supplies"
    B  entered values: B=5
    D:F  entered values: D=1140, E=11788, F=12259.52  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  =SUM(D10:F10)   <- as written in G10  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=25187.52
[11] C="Subtotal Contracted Services"
    B  entered values: B=6
    D:F  entered values: D=0, E=5000, F=5000  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  =SUM(D11:F11)   <- as written in G11  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=10000
[12] C="Subtotal Other Direct Costs"
    B  entered values: B=7
    D:F  entered values: D=495, E=46665, F=46665  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  =SUM(D12:F12)   <- as written in G12  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=93825
[13] C="Total Direct Cost"
    D:F  =SUM(D6:D12)   <- as written in D13  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=133850.0834, E=950064.0599, F=859338.8601
    G  =SUM(D13:F13)   <- as written in G13  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=1943253.003
[14] C="ICR"
    D:F  =(D13-D9)*11.11%   <- as written in D14  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=14870.74426, E=105052.1671, F=95472.54736
    G  =SUM(D14:F14)   <- as written in G14  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=215395.4587
[15] C="Total Granted Amount"
    D:G  =D13+D14   <- as written in D15  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=148720.8276, E=1055116.227, F=954811.4075, G=2158648.462
[16]
    G  entered values: G=0.4586829022  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
```
