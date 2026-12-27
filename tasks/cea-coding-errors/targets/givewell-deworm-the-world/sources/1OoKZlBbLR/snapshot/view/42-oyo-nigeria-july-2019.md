# Oyo, Nigeria July 2019

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="http://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Nigeria_cost_per_child_model_2019.xlsx"
[2] A="Oyo, Nigeria 2019 Cost per Child Analysis"
[3] A="January 2019 - October 2019"
[5] C="I. Results"
[6] C="Cost per Child"
[7] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[8] C="DtWI"
    D  =E22   <- as written in D8  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=298234.1857
    E,G  =D8/$D$38   <- as written in E8  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.3927637889, G=141.1278846
    F  =E33   <- as written in F8  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=107161507.6
[9] C="Partners"
    D  =D22   <- as written in D9  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=40026.41799
    E,G  =D9/$D$38   <- as written in E9  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.05271336533, G=18.94096643
    F  =D33   <- as written in F9  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=14382292.51
[10] C="Total"
    D:G  =SUM(D8:D9)   <- as written in D10  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=338260.6037, E=0.4454771542, F=121543800.1, G=160.0688511
[13] C="Cost by Program Area (USD)"
[14] C="Cost Category" | D="Partners (WHO)" | E="DtWI" | F="Total" | G="Percentage"
[15] C="Policy & Advocacy"
    E  entered values: E=20923.34483  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D15:E15)   <- as written in F15  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=20923.34483
    G  =F15/$F$22   <- as written in G15  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.0618556953
[16] C="Prevalence Surveys"
    D:E  entered values: D=17246.75799, E=17246.75799  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D16:E16)   <- as written in F16  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=34493.51598
    G  =F16/$F$22   <- as written in G16  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1019731994
[17] C="Drug Procurement and Management"
    D:E  entered values: D=22779.66, E=6407.692239  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D17:E17)   <- as written in F17  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=29187.35224
    G  =F17/$F$22   <- as written in G17  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.08628658472
[18] C="Training and Distribution"
    E  entered values: E=94964.65799  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D18:E18)   <- as written in F18  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=94964.65799
    G  =F18/$F$22   <- as written in G18  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2807440682
[19] C="Public Mobilization and Community Sensitization"
    E  entered values: E=5096.352222  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D19:E19)   <- as written in F19  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=5096.352222
    G  =F19/$F$22   <- as written in G19  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.01506634874
[20] C="Monitoring and Evaluation"
    E  entered values: E=45965.61439  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D20:E20)   <- as written in F20  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=45965.61439
    G  =F20/$F$22   <- as written in G20  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1358881699
[21] C="Program Management and Planning"
    E  entered values: E=107629.766  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D21:E21)   <- as written in F21  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=107629.766
    G  =F21/$F$22   <- as written in G21  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.3181859338
[22] C="Total"
    D:F  =SUM(D15:D21)   <- as written in D22  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=40026.41799, E=298234.1857, F=338260.6037
    G  =F22/$F$22   <- as written in G22  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[24] C="Cost by Program Area (local currency)"
[25] C="Cost Category" | D="Partners" | E="DtWI" | F="Total" | G="Percentage"
[26] C="Policy & Advocacy"
    D:E  =D15*$D$39   <- as written in D26  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=7518176.266
    F  =SUM(D26:E26)   <- as written in F26  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=7518176.266
    G  =F26/$F$33   <- as written in G26  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.0618556953
[27] C="Prevalence Surveys"
    D:E  =D16*$D$39   <- as written in D27  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=6197105.081, E=6197105.081
    F  =SUM(D27:E27)   <- as written in F27  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=12394210.16
    G  =F27/$F$33   <- as written in G27  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1019731994
[28] C="Drug Procurement and Management"
    D:E  =D17*$D$39   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=8185187.431, E=2302411.975
    F  =SUM(D28:E28)   <- as written in F28  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=10487599.41
    G  =F28/$F$33   <- as written in G28  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.08628658472
[29] C="Training and Distribution"
    D:E  =D18*$D$39   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=34122700.91
    F  =SUM(D29:E29)   <- as written in F29  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=34122700.91
    G  =F29/$F$33   <- as written in G29  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2807440682
[30] C="Public Mobilization and Community Sensitization"
    D:E  =D19*$D$39   <- as written in D30  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=1831221.28
    F  =SUM(D30:E30)   <- as written in F30  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=1831221.28
    G  =F30/$F$33   <- as written in G30  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.01506634874
[31] C="Monitoring and Evaluation"
    D:E  =D20*$D$39   <- as written in D31  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=16516364.56
    F  =SUM(D31:E31)   <- as written in F31  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=16516364.56
    G  =F31/$F$33   <- as written in G31  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1358881699
[32] C="Program Management and Planning"
    D:E  =D21*$D$39   <- as written in D32  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=38673527.53
    F  =SUM(D32:E32)   <- as written in F32  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=38673527.53
    G  =F32/$F$33   <- as written in G32  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3181859338
[33] C="Total"
    D:F  =SUM(D26:D32)   <- as written in D33  (pattern 1 of 2 in this row)  fmt [$NGN]\ #,##0.00
        values: D=14382292.51, E=107161507.6, F=121543800.1
    G  =F33/$F$33   <- as written in G33  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[37] C="II. Assumptions" | F="STH" | G="SCH"
[38] C="Approximate # children treated"
    D  entered values: D=759322  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F:G  entered values: F=759322, G=0
    E  EMPTY (no value, no formula)
[39] C="Exchange rate"
    D  entered values: D=359.32  fmt 0
[42] C="Weighted Average Oyo"
[43] D="# of Children Dewormed" | E="Cost per Child"
[44] C="July Round"
    D  =D38   <- as written in D44  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=759322
    E  =E10   <- as written in E44  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.4454771542
[45] C="Nov Round"
    D  ='Oyo, Nigeria November 2019'!D38   <- as written in D45  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=1627156
    E  ='Oyo, Nigeria November 2019'!E10   <- as written in E45  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.2684219612
[46] C="Weighted average cost per child (Feb & Aug)"
    D  =SUMPRODUCT(D44:D45,E44:E45)/(SUM(D44:D45))   <- as written in D46  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=0.3247568209
```
