# Oyo, Nigeria November 2019

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="http://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Nigeria_cost_per_child_model_2019.xlsx"
[2] A="Oyo, Nigeria 2019 Cost per Child Analysis"
[3] A="November 2019 - March 2020"
[5] C="I. Results"
[6] C="Cost per Child"
[7] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[8] C="DtWI"
    D  =E22   <- as written in D8  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=313646.6467
    E,G  =D8/$D$38   <- as written in E8  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.1927575762, G=69.26165228
    F  =E33   <- as written in F8  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=112699513.1
[9] C="Partners"
    D  =D22   <- as written in D9  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=123117.758
    E,G  =D9/$D$38   <- as written in E9  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.07566438497, G=27.18772681
    F  =D33   <- as written in F9  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=44238672.8
[10] C="Total"
    D:G  =SUM(D8:D9)   <- as written in D10  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=436764.4047, E=0.2684219612, F=156938185.9, G=96.44937909
[13] C="Cost by Program Area (USD)"
[14] C="Cost Category" | D="Partners (WHO)" | E="DtWI" | F="Total" | G="Percentage"
[15] C="Policy & Advocacy"
    E  entered values: E=22478.47874  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D15:E15)   <- as written in F15  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=22478.47874
    G  =F15/$F$22   <- as written in G15  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.05146591274
[16] C="Prevalence Surveys"
    D:E  entered values: D=17246.75799, E=17246.75799  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D16:E16)   <- as written in F16  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=34493.51598
    G  =F16/$F$22   <- as written in G16  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.07897510789
[17] C="Drug Procurement and Management"
    D:E  entered values: D=105871, E=15092.02831  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D17:E17)   <- as written in F17  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=120963.0283
    G  =F17/$F$22   <- as written in G17  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2769525791
[18] C="Training and Distribution"
    E  entered values: E=71897.87533  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D18:E18)   <- as written in F18  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=71897.87533
    G  =F18/$F$22   <- as written in G18  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1646147776
[19] C="Public Mobilization and Community Sensitization"
    E  entered values: E=6159.786444  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D19:E19)   <- as written in F19  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=6159.786444
    G  =F19/$F$22   <- as written in G19  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.01410322448
[20] C="Monitoring and Evaluation"
    E  entered values: E=74820.39594  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D20:E20)   <- as written in F20  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=74820.39594
    G  =F20/$F$22   <- as written in G20  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1713060752
[21] C="Program Management and Planning"
    E  entered values: E=105951.3239  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D21:E21)   <- as written in F21  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=105951.3239
    G  =F21/$F$22   <- as written in G21  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2425823231
[22] C="Total"
    D:F  =SUM(D15:D21)   <- as written in D22  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=123117.758, E=313646.6467, F=436764.4047
    G  =F22/$F$22   <- as written in G22  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[24] C="Cost by Program Area (local currency)"
[25] C="Cost Category" | D="Partners" | E="DtWI" | F="Total" | G="Percentage"
[26] C="Policy & Advocacy"
    D:E  =D15*$D$39   <- as written in D26  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=8076966.98
    F  =SUM(D26:E26)   <- as written in F26  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=8076966.98
    G  =F26/$F$33   <- as written in G26  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.05146591274
[27] C="Prevalence Surveys"
    D:E  =D16*$D$39   <- as written in D27  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=6197105.081, E=6197105.081
    F  =SUM(D27:E27)   <- as written in F27  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=12394210.16
    G  =F27/$F$33   <- as written in G27  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.07897510789
[28] C="Drug Procurement and Management"
    D:E  =D17*$D$39   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=38041567.72, E=5422867.612
    F  =SUM(D28:E28)   <- as written in F28  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=43464435.33
    G  =F28/$F$33   <- as written in G28  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2769525791
[29] C="Training and Distribution"
    D:E  =D18*$D$39   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=25834344.56
    F  =SUM(D29:E29)   <- as written in F29  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=25834344.56
    G  =F29/$F$33   <- as written in G29  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1646147776
[30] C="Public Mobilization and Community Sensitization"
    D:E  =D19*$D$39   <- as written in D30  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=2213334.465
    F  =SUM(D30:E30)   <- as written in F30  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=2213334.465
    G  =F30/$F$33   <- as written in G30  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.01410322448
[31] C="Monitoring and Evaluation"
    D:E  =D20*$D$39   <- as written in D31  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=26884464.67
    F  =SUM(D31:E31)   <- as written in F31  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=26884464.67
    G  =F31/$F$33   <- as written in G31  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1713060752
[32] C="Program Management and Planning"
    D:E  =D21*$D$39   <- as written in D32  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=38070429.71
    F  =SUM(D32:E32)   <- as written in F32  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=38070429.71
    G  =F32/$F$33   <- as written in G32  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2425823231
[33] C="Total"
    D:F  =SUM(D26:D32)   <- as written in D33  (pattern 1 of 2 in this row)  fmt [$NGN]\ #,##0.00
        values: D=44238672.8, E=112699513.1, F=156938185.9
    G  =F33/$F$33   <- as written in G33  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[37] C="II. Assumptions" | F="STH" | G="SCH"
[38] C="Approximate # children treated"
    D  entered values: D=1627156  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F:G  entered values: F=921641, G=711107
    E  EMPTY (no value, no formula)
[39] C="Exchange rate"
    D  entered values: D=359.32  fmt 0
```
