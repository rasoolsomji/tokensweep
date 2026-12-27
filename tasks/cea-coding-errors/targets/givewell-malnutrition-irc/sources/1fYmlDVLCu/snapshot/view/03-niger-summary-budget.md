# NIGER SUMMARY BUDGET

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[3] A="SUMMARY NIGER BUDGET"
[5] A="N°" | B="RUBRIQUES" | C="3 MONTHS" | D="Y4" | E="Y5" | F="TOTAL"
[6] B="TOTAL PERSONNEL"
    A  entered values: A=1
    C:E  entered values: C=82867.67659, D=368682.4105, E=341489.3658  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C6:E6)   <- as written in F6  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=793039.4529
[7] B="TOTAL BENEFITS"
    A  entered values: A=2
    C:E  entered values: C=53317.44315, D=226413.3204, E=210112.9084  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C7:E7)   <- as written in F7  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=489843.672
[8] B="TOTAL TRAVEL & CONFERENCES"
    A  entered values: A=3
    C:E  entered values: C=1008.024513, D=9564.943684, E=8381.017455  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C8:E8)   <- as written in F8  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=18953.98565
[9] B="TOTAL FACILITIES"
    A  entered values: A=4
    C:E  entered values: C=12995.1411, D=54312.71951, E=53718.87742  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C9:E9)   <- as written in F9  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=121026.738
[10] B="TOTAL PROFESSIONAL"
    A  entered values: A=5
    C:E  entered values: C=0, D=0, E=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C10:E10)   <- as written in F10  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0
[11] B="TOTAL OFFICE SUPPLIES & EQUIPMENT"
    A  entered values: A=6
    C:E  entered values: C=1708.226678, D=17874.15563, E=7434.504274  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C11:E11)   <- as written in F11  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=27016.88658
[12] B="TOTAL PROGRAM SUPPLIES & DIRECT ASSITANCE"
    A  entered values: A=7
    C:E  entered values: C=74491.22807, D=597587.7193, E=390217.5439  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C12:E12)   <- as written in F12  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=1062296.491
[13] B="TOTAL CONTRACTUAL"
    A  entered values: A=8
    C:E  entered values: C=0, D=0, E=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C13:E13)   <- as written in F13  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0
[14] B="TOTAL Miscellaneous"
    A  entered values: A=9
    C:E  entered values: C=33583.67734, D=134913.3968, E=134389.222  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C14:E14)   <- as written in F14  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=302886.2962
[15] B="TOTAL CONTRIBUTIONS IN-KIND"
    A  entered values: A=10
    C:E  entered values: C=0, D=0, E=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C15:E15)   <- as written in F15  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0
[16] B="Total Direct Cost"
    C:E  =SUM(C6:C15)   <- as written in C16  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: C=259971.4175, D=1409348.666, E=1145743.439
    F  =SUM(C16:E16)   <- as written in F16  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=2815063.523
[17] B="ICR(11.11%)"
    C:E  entered values: C=28693.0405, D=154592.8181, E=126466.1227  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F  =SUM(C17:E17)   <- as written in F17  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: F=309751.9813
[18] B="Total Granted Amount"
    C:F  =C16+C17   <- as written in C18  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: C=288664.4579, D=1563941.484, E=1272209.562, F=3124815.504
[19]
    F  entered values: F=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
```
