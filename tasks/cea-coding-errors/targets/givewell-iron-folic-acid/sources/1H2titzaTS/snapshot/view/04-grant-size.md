# Grant size

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="IFA grant size"
[2] A="IFA budget, Aug 2022-July 2026"
    B  ='Source IFA budget revised'!H4   <- as written in B2  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=10786671
[3] A="Current reserves"
    B  =-'Source IFA budget revised'!H5   <- as written in B3  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=-1601176
[4] A="Grant size"
    B  =B2+B3   <- as written in B4  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=9185495
[6] A="More details" | B="Budget" [note] | C="Grant"
[7] A="IFA core program"
    B  entered values: B=9426537  fmt "$"#,##0
    C  =B7/$B$11*$B$4   <- as written in C7  fmt "$"#,##0
        values: C=8027257.381
[8] A="Four coverage validation surveys"
    B  entered values: B=1056039  fmt "$"#,##0
    C  =B8/$B$11*$B$4   <- as written in C8  fmt "$"#,##0
        values: C=899280.0704
[9] A="IDinsight support"
    B  entered values: B=242886  fmt "$"#,##0
    C  =B9/$B$11*$B$4   <- as written in C9  fmt "$"#,##0
        values: C=206831.8871
[10] A="Pilot evaluation"
    B  entered values: B=61212  fmt "$"#,##0.0
    C  =B10/$B$11*$B$4   <- as written in C10  fmt "$"#,##0
        values: C=52125.66171
[11] A="Total"
    B:C  =SUM(B7:B10)   <- as written in B11  fmt "$"#,##0
        values: B=10786674, C=9185495
[13] A="Grant size, 6 months"
    B  =B4/8   <- as written in B13  fmt "$"#,##0
        values: B=1148186.875
```
