# BF SUMMARY BUDGET

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[3] A="SUMMARY BURKIA FASO BUDGET"
[5] A="N°" | B="RUBRIQUES" | C="3 MONTHS" | D="Y1" | E="Y2" | F="TOTAL"
[6] B="TOTAL PERSONNEL"
    A  entered values: A=1
    C:E  entered values: C=115456.6083, D=481232.7764, E=451526.5963  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C6:E6)   <- as written in F6  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=1048215.981
[7] B="TOTAL BENEFITS"
    A  entered values: A=2
    C:E  entered values: C=43285.2828, D=161705.4646, E=152335.5989  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C7:E7)   <- as written in F7  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=357326.3463
[8] B="TOTAL TRAVEL & CONFERENCES"
    A  entered values: A=3
    C:E  entered values: C=1690.949768, D=10043.32478, E=9481.921272  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C8:E8)   <- as written in F8  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=21216.19582
[9] B="TOTAL FACILITIES"
    A  entered values: A=4
    C:E  entered values: C=21629.84476, D=81104.79437, E=81104.79437  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C9:E9)   <- as written in F9  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=183839.4335
[10] B="TOTAL PROFESSIONAL"
    A  entered values: A=5
    C:E  entered values: C=1785.910845, D=7333.329301, E=7333.329301  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C10:E10)   <- as written in F10  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=16452.56945
[11] B="TOTAL OFFICE SUPPLIES & EQUIPMENT"
    A  entered values: A=6
    C:E  entered values: C=7801, D=62213.2807, E=33424.94737  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C11:E11)   <- as written in F11  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=103439.2281
[12] B="TOTAL PROGRAM SUPPLIES & DIRECT ASSITANCE"
    A  entered values: A=7
    C:E  entered values: C=12049.30748, D=248619.2982, E=116308.7719  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C12:E12)   <- as written in F12  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=376977.3777
[13] B="TOTAL CONTRACTUAL"
    A  entered values: A=8
    C:E  entered values: C=54237.10526, D=230845.2632, E=191899.2895  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C13:E13)   <- as written in F13  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=476981.6579
[14] B="TOTAL Miscellaneous"
    A  entered values: A=9
    C:E  entered values: C=15157.89474, D=63438.59649, E=67684.21053  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C14:E14)   <- as written in F14  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=146280.7018
[15] B="TOTAL CONTRIBUTIONS IN-KIND"
    A  entered values: A=10
    C:E  entered values: C=0, D=0, E=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C15:E15)   <- as written in F15  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0
[16] B="Total Direct Cost"
    C:E  =SUM(C6:C15)   <- as written in C16  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: C=273093.9039, D=1346536.128, E=1111099.459
    F  =SUM(C16:E16)   <- as written in F16  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=2730729.491
[17] B="ICR(11.11%)"
    C:E  entered values: C=23448.29923, D=117041.3596, E=98409.62723  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C17:E17)   <- as written in F17  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=238899.2861
[18] B="Total Granted Amount"
    C:F  =C16+C17   <- as written in C18  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: C=296542.2031, D=1463577.488, E=1209509.087, F=2969628.777
[19]
    F  entered values: F=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
[22] E="Cible(Admissions):"
    F  entered values: F=30000
[23] E="Cout de reference/Enfant"
    F  =(F18-72000)/F22   <- as written in F23  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=96.58762592
```
