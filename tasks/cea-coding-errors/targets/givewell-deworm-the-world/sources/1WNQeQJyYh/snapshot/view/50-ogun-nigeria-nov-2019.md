# Ogun, Nigeria Nov 2019

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="http://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Nigeria_cost_per_child_model_2019.xlsx"
[2] A="Ogun, Nigeria 2019 Cost per Child Analysis"
[3] A="Sept. 2019 - January 2020"
[5] C="I. Results"
[6] C="Cost per Child"
[7] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[8] C="DtWI"
    D  =E22   <- as written in D8  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=258830.6281
    E,G  =D8/$D$38   <- as written in E8  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.4729193064, G=169.9293652
    F  =E33   <- as written in F8  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=93003021.27
[9] C="Partners"
    D  =D22   <- as written in D9  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=64041.92
    E,G  =D9/$D$38   <- as written in E9  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.1170134331, G=42.04526679
    F  =D33   <- as written in F9  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=23011542.69
[10] C="Total"
    D:G  =SUM(D8:D9)   <- as written in D10  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=322872.5481, E=0.5899327395, F=116014564, G=211.974632
[13] C="Cost by Program Area (USD)"
[14] C="Cost Category" | D="Partners (WHO)" | E="DtWI" | F="Total" | G="Percentage"
[15] C="Policy & Advocacy"
    E  entered values: E=17112.20035  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D15:E15)   <- as written in F15  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=17112.20035
    G  =F15/$F$22   <- as written in G15  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.05299986157
[16] C="Prevalence Surveys"
    E  entered values: E=10452.5806  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D16:E16)   <- as written in F16  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=10452.5806
    G  =F16/$F$22   <- as written in G16  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.03237370493
[17] C="Drug Procurement and Management"
    D:E  entered values: D=64041.92, E=5098.459512  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D17:E17)   <- as written in F17  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=69140.37951
    G  =F17/$F$22   <- as written in G17  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2141414002
[18] C="Training and Distribution"
    E  entered values: E=70909.74962  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D18:E18)   <- as written in F18  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=70909.74962
    G  =F18/$F$22   <- as written in G18  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2196214886
[19] C="Public Mobilization and Community Sensitization"
    E  entered values: E=5513.169513  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D19:E19)   <- as written in F19  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=5513.169513
    G  =F19/$F$22   <- as written in G19  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.017075374
[20] C="Monitoring and Evaluation"
    E  entered values: E=52026.83746  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D20:E20)   <- as written in F20  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=52026.83746
    G  =F20/$F$22   <- as written in G20  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1611373831
[21] C="Program Management and Planning"
    E  entered values: E=97717.63101  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D21:E21)   <- as written in F21  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=97717.63101
    G  =F21/$F$22   <- as written in G21  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.3026507877
[22] C="Total"
    D:F  =SUM(D15:D21)   <- as written in D22  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=64041.92, E=258830.6281, F=322872.5481
    G  =F22/$F$22   <- as written in G22  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[24] C="Cost by Program Area (local currency)"
[25] C="Cost Category" | D="Partners" | E="DtWI" | F="Total" | G="Percentage"
[26] C="Policy & Advocacy"
    D:E  =D15*$D$39   <- as written in D26  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=6148755.831
    F  =SUM(D26:E26)   <- as written in F26  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=6148755.831
    G  =F26/$F$33   <- as written in G26  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.05299986157
[27] C="Prevalence Surveys"
    D:E  =D16*$D$39   <- as written in D27  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=3755821.261
    F  =SUM(D27:E27)   <- as written in F27  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=3755821.261
    G  =F27/$F$33   <- as written in G27  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.03237370493
[28] C="Drug Procurement and Management"
    D:E  =D17*$D$39   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=23011542.69, E=1831978.472
    F  =SUM(D28:E28)   <- as written in F28  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=24843521.17
    G  =F28/$F$33   <- as written in G28  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2141414002
[29] C="Training and Distribution"
    D:E  =D18*$D$39   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=25479291.23
    F  =SUM(D29:E29)   <- as written in F29  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=25479291.23
    G  =F29/$F$33   <- as written in G29  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2196214886
[30] C="Public Mobilization and Community Sensitization"
    D:E  =D19*$D$39   <- as written in D30  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=1980992.069
    F  =SUM(D30:E30)   <- as written in F30  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=1980992.069
    G  =F30/$F$33   <- as written in G30  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.017075374
[31] C="Monitoring and Evaluation"
    D:E  =D20*$D$39   <- as written in D31  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=18694283.23
    F  =SUM(D31:E31)   <- as written in F31  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=18694283.23
    G  =F31/$F$33   <- as written in G31  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1611373831
[32] C="Program Management and Planning"
    D:E  =D21*$D$39   <- as written in D32  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=35111899.17
    F  =SUM(D32:E32)   <- as written in F32  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=35111899.17
    G  =F32/$F$33   <- as written in G32  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3026507877
[33] C="Total"
    D:F  =SUM(D26:D32)   <- as written in D33  (pattern 1 of 2 in this row)  fmt [$NGN]\ #,##0.00
        values: D=23011542.69, E=93003021.27, F=116014564
    G  =F33/$F$33   <- as written in G33  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[37] C="II. Assumptions" | F="STH" | G="SCH"
[38] C="Approximate # children treated"
    D  entered values: D=547304  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F:G  entered values: F=270007, G=510724
    E  EMPTY (no value, no formula)
[39] C="Exchange rate"
    D  entered values: D=359.32
```
