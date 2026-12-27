# CRS, Nigeria 2019

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="http://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Nigeria_cost_per_child_model_2019.xlsx"
[2] A="Cross River State, Nigeria 2019 Cost per Child Analysis"
[3] A="January 2019- January 2020"
[4]
    A  entered values: A=2
[5] C="I. Results"
[6] C="Cost per Child"
[7] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[8] C="DtWI"
    D  =E22   <- as written in D8  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=285734.6241
    E,G  =D8/$D$38   <- as written in E8  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.4806067056, G=172.6916015
    F  =E33   <- as written in F8  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=102670165.1
[9] C="Partners"
    D  =D22   <- as written in D9  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=50895.90318
    E,G  =D9/$D$38   <- as written in E9  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.08560709936, G=30.76034294
    F  =D33   <- as written in F9  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=18287915.93
[10] C="Total"
    D:G  =SUM(D8:D9)   <- as written in D10  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=336630.5273, E=0.566213805, F=120958081.1, G=203.4519444
[13] C="Cost by Program Area (USD)"
[14] C="Cost Category" | D="Partners (RTI/WHO)" | E="DtWI" | F="Total" | G="Percentage"
[15] C="Policy & Advocacy"
    E  entered values: E=10970.70715  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D15:E15)   <- as written in F15  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=10970.70715
    G  =F15/$F$22   <- as written in G15  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.0325897572
[16] C="Prevalence Surveys"
    D  entered values: D=11759.15317  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D16:E16)   <- as written in F16  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=11759.15318
    G  =F16/$F$22   <- as written in G16  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.03493192751
    E  EMPTY (no value, no formula)
[17] C="Drug Procurement and Management"
    D:E  entered values: D=39136.75, E=4308.152032  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D17:E17)   <- as written in F17  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=43444.90203
    G  =F17/$F$22   <- as written in G17  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1290581172
[18] C="Training and Distribution"
    E  entered values: E=58654.89109  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D18:E18)   <- as written in F18  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=58654.89109
    G  =F18/$F$22   <- as written in G18  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1742411526
[19] C="Public Mobilization and Community Sensitization"
    E  entered values: E=4590.205286  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D19:E19)   <- as written in F19  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=4590.205286
    G  =F19/$F$22   <- as written in G19  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.01363573685
[20] C="Monitoring and Evaluation"
    E  entered values: E=58713.0602  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D20:E20)   <- as written in F20  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=58713.0602
    G  =F20/$F$22   <- as written in G20  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1744139508
[21] C="Program Management and Planning"
    E  entered values: E=148497.6083  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D21:E21)   <- as written in F21  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=148497.6083
    G  =F21/$F$22   <- as written in G21  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.4411293579
[22] C="Total"
    D:F  =SUM(D15:D21)   <- as written in D22  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=50895.90318, E=285734.6241, F=336630.5273
    G  =F22/$F$22   <- as written in G22  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[24] C="Cost by Program Area (local currency)"
[25] C="Cost Category" | D="Partners" | E="DtWI" | F="Total" | G="Percentage"
[26] C="Policy & Advocacy"
    D:E  =D15*$D$39   <- as written in D26  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=3941994.493
    F  =SUM(D26:E26)   <- as written in F26  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=3941994.493
    G  =F26/$F$33   <- as written in G26  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.0325897572
[27] C="Prevalence Surveys"
    D:E  =D16*$D$39   <- as written in D27  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=4225298.919, E=0
    F  =SUM(D27:E27)   <- as written in F27  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=4225298.919
    G  =F27/$F$33   <- as written in G27  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.03493192751
[28] C="Drug Procurement and Management"
    D:E  =D17*$D$39   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=14062617.01, E=1548005.188
    F  =SUM(D28:E28)   <- as written in F28  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=15610622.2
    G  =F28/$F$33   <- as written in G28  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1290581172
[29] C="Training and Distribution"
    D:E  =D18*$D$39   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=21075875.47
    F  =SUM(D29:E29)   <- as written in F29  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=21075875.47
    G  =F29/$F$33   <- as written in G29  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1742411526
[30] C="Public Mobilization and Community Sensitization"
    D:E  =D19*$D$39   <- as written in D30  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=1649352.563
    F  =SUM(D30:E30)   <- as written in F30  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=1649352.563
    G  =F30/$F$33   <- as written in G30  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.01363573685
[31] C="Monitoring and Evaluation"
    D:E  =D20*$D$39   <- as written in D31  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=21096776.79
    F  =SUM(D31:E31)   <- as written in F31  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=21096776.79
    G  =F31/$F$33   <- as written in G31  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1744139508
[32] C="Program Management and Planning"
    D:E  =D21*$D$39   <- as written in D32  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=53358160.63
    F  =SUM(D32:E32)   <- as written in F32  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=53358160.63
    G  =F32/$F$33   <- as written in G32  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.4411293579
[33] C="Total"
    D:F  =SUM(D26:D32)   <- as written in D33  (pattern 1 of 2 in this row)  fmt [$NGN]\ #,##0
        values: D=18287915.93, E=102670165.1, F=120958081.1
    G  =F33/$F$33   <- as written in G33  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[37] C="II. Assumptions" | F="STH" | G="SCH"
[38] C="Approximate # children treated"
    D  entered values: D=594529  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F:G  entered values: F=328268, G=266261
    E  EMPTY (no value, no formula)
[39] C="Exchange rate"
    D  entered values: D=359.32
```
