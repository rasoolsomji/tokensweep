# Nigeria 2018

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Original source:" | B="Deworm the World, Nigeria cost per child model 2018"
[2] A="Rivers, Nigeria 2018 Cost per Child Analysis"
[3] A="December 2017- October 2018"
[5] C="I. Results"
[6] C="Cost per Child"
[7] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[8] C="DtWI"
    D  =E22   <- as written in D8  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=390250.8959
    E,G  =D8/$D$38   <- as written in E8  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.3489629907, G=151.2502613
    F  =E33   <- as written in F8  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=169145587.3
[9] C="Partners"
    D  =D22   <- as written in D9  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=68773.57538
    E,G  =D9/$D$38   <- as written in E9  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.06149744382, G=68773.57538
    F  =D33   <- as written in F9  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=7.691058972e+10
[10] C="Total"
    D:G  =SUM(D8:D9)   <- as written in D10  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=459024.4713, E=0.4104604345, F=7.707973531e+10, G=68924.82564
[13] C="Cost by Program Area (USD)"
[14] C="Cost Category" | D="Partners (WHO)" | E="DtWI" | F="Total" | G="Percentage"
[15] C="Policy & Advocacy"
    D:E  entered values: D=0, E=21946.21784  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D15:E15)   <- as written in F15  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=21946.21784
    G  =F15/$F$21   <- as written in G15  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1394090383
[16] C="Prevalence Surveys"
    D  entered values: D=24040.93538  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    E  entered values: E=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D16:E16)   <- as written in F16  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=24040.93538
    G  =F16/$F$21   <- as written in G16  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.15271532
[17] C="Drug Procurement and Management"
    D:E  entered values: D=44732.64, E=11083.563  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D17:E17)   <- as written in F17  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=55816.203
    G  =F17/$F$21   <- as written in G17  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.3545614664
[18] C="Training and Distribution"
    D  entered values: D=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    E  entered values: E=145621.4266  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D18:E18)   <- as written in F18  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=145621.4266
    G  =F18/$F$21   <- as written in G18  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.9250315101
[19] C="Public Mobilization and Community Sensitization"
    D  entered values: D=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    E  entered values: E=8762.031  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D19:E19)   <- as written in F19  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=8762.031
    G  =F19/$F$21   <- as written in G19  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.05565908093
[20] C="Monitoring and Evaluation"
    D  entered values: D=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    E  entered values: E=45414.4508  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D20:E20)   <- as written in F20  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=45414.4508
    G  =F20/$F$21   <- as written in G20  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2884863786
[21] C="Program Management and Planning"
    D  entered values: D=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    E  entered values: E=157423.2067  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D21:E21)   <- as written in F21  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=157423.2067
    G  =F21/$F$21   <- as written in G21  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[22] C="Total"
    D:F  =SUM(D15:D21)   <- as written in D22  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=68773.57538, E=390250.8959, F=459024.4713
    G  =F22/$F$21   <- as written in G22  (pattern 2 of 2 in this row)  fmt 0%
        values: G=2.915862794
[24] C="Cost by Program Area (local currency)"
[25] C="Cost Category" | D="Partners" | E="DtWI" | F="Total" | G="Percentage"
[26] C="Policy & Advocacy"
    D  =D15*$D$38   <- as written in D26  (pattern 1 of 4 in this row)  fmt [$NGN]\ #,##0
        values: D=0
    E  =E15*$D$39   <- as written in E26  (pattern 2 of 4 in this row)  fmt [$NGN]\ #,##0
        values: E=9512100.919
    F  =SUM(D26:E26)   <- as written in F26  (pattern 3 of 4 in this row)  fmt [$NGN]\ #,##0
        values: F=9512100.919
    G  =F26/$F$33   <- as written in G26  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.0001234059884
[27] C="Prevalence Surveys"
    D  =D16*$D$38   <- as written in D27  (pattern 1 of 4 in this row)  fmt [$NGN]\ #,##0
        values: D=2.688536269e+10
    E  =E16*$D$39   <- as written in E27  (pattern 2 of 4 in this row)  fmt [$NGN]\ #,##0
        values: E=0
    F  =SUM(D27:E27)   <- as written in F27  (pattern 3 of 4 in this row)  fmt [$NGN]\ #,##0
        values: F=2.688536269e+10
    G  =F27/$F$33   <- as written in G27  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.3487993645
[28] C="Drug Procurement and Management"
    D  =D17*$D$38   <- as written in D28  (pattern 1 of 4 in this row)  fmt [$NGN]\ #,##0
        values: D=5.002522703e+10
    E  =E17*$D$39   <- as written in E28  (pattern 2 of 4 in this row)  fmt [$NGN]\ #,##0
        values: E=4803924.327
    F  =SUM(D28:E28)   <- as written in F28  (pattern 3 of 4 in this row)  fmt [$NGN]\ #,##0
        values: F=5.003003096e+10
    G  =F28/$F$33   <- as written in G28  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.6490685361
[29] C="Training and Distribution"
    D  =D18*$D$38   <- as written in D29  (pattern 1 of 4 in this row)  fmt [$NGN]\ #,##0
        values: D=0
    E  =E18*$D$39   <- as written in E29  (pattern 2 of 4 in this row)  fmt [$NGN]\ #,##0
        values: E=63116374.56
    F  =SUM(D29:E29)   <- as written in F29  (pattern 3 of 4 in this row)  fmt [$NGN]\ #,##0
        values: F=63116374.56
    G  =F29/$F$33   <- as written in G29  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.0008188452426
[30] C="Public Mobilization and Community Sensitization"
    D  =D19*$D$38   <- as written in D30  (pattern 1 of 4 in this row)  fmt [$NGN]\ #,##0
        values: D=0
    E  =E19*$D$39   <- as written in E30  (pattern 2 of 4 in this row)  fmt [$NGN]\ #,##0
        values: E=3797707.82
    F  =SUM(D30:E30)   <- as written in F30  (pattern 3 of 4 in this row)  fmt [$NGN]\ #,##0
        values: F=3797707.82
    G  =F30/$F$33   <- as written in G30  (pattern 4 of 4 in this row)  fmt 0%
        values: G=4.926986068e-05
[31] C="Monitoring and Evaluation"
    D  =D20*$D$38   <- as written in D31  (pattern 1 of 4 in this row)  fmt [$NGN]\ #,##0
        values: D=0
    E  =E20*$D$39   <- as written in E31  (pattern 2 of 4 in this row)  fmt [$NGN]\ #,##0
        values: E=19683885.5
    F  =SUM(D31:E31)   <- as written in F31  (pattern 3 of 4 in this row)  fmt [$NGN]\ #,##0
        values: F=19683885.5
    G  =F31/$F$33   <- as written in G31  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.0002553704345
[32] C="Program Management and Planning"
    D  =D21*$D$38   <- as written in D32  (pattern 1 of 4 in this row)  fmt [$NGN]\ #,##0
        values: D=0
    E  =E21*$D$39   <- as written in E32  (pattern 2 of 4 in this row)  fmt [$NGN]\ #,##0
        values: E=68231594.14
    F  =SUM(D32:E32)   <- as written in F32  (pattern 3 of 4 in this row)  fmt [$NGN]\ #,##0
        values: F=68231594.14
    G  =F32/$F$33   <- as written in G32  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.0008852079455
[33] C="Total"
    D:F  =SUM(D26:D32)   <- as written in D33  (pattern 1 of 2 in this row)  fmt [$NGN]\ #,##0
        values: D=7.691058972e+10, E=169145587.3, F=7.707973531e+10
    G  =F33/$F$33   <- as written in G33  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[37] C="II. Assumptions"
[38] C="Approximate # children treated"
    D  entered values: D=1118316  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[39] C="Exchange rate"
    D  entered values: D=433.4278  fmt 0.00
[42] C="Weighted Average Rivers"
[43] D="# of Children Dewormed" | E="Cost per Child"
[44] C="June Round"
    D  =D38   <- as written in D44  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=1118316
    E  =E10   <- as written in E44  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.4104604345
[45] C="November Round"
    D  =D85   <- as written in D45  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=518783
    E  =E57   <- as written in E45  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.3618010658
[46] C="Weighted average cost per child (June + November)"
    D  =SUMPRODUCT(D44:D45,E44:E45)/(SUM(D44:D45))   <- as written in D46  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=0.395040687
[49] A="Rivers, Nigeria 2018 Cost per Child Analysis"
[50] A="November 2018- December 2018"
[52] C="I. Results"
[53] C="Cost per Child"
[54] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[55] C="DtWI"
    D  =E69   <- as written in D55  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=142903.987
    E,G  =D55/$D$85   <- as written in E55  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.275460042, G=119.39204
    F  =E80   <- as written in F55  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=61938560.68
[56] C="Partners"
    D  =D69   <- as written in D56  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=44792.25538
    E,G  =D56/$D$85   <- as written in E56  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.08634102386, G=37.42260002
    F  =D80   <- as written in F56  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=19414208.71
[57] C="Total"
    D:G  =SUM(D55:D56)   <- as written in D57  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=187696.2423, E=0.3618010658, F=81352769.38, G=156.81464
[60] C="Cost by Program Area (USD)"
[61] C="Cost Category" | D="Partners (WHO)" | E="DtWI" | F="Total" | G="Percentage"
[62] C="Policy & Advocacy"
    D:E  entered values: D=0, E=5589.565548  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D62:E62)   <- as written in F62  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=5589.565548
    G  =F62/$F$69   <- as written in G62  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.0297798479
[63] C="Prevalence Surveys"
    D  entered values: D=24040.93538  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    E  entered values: E=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D63:E63)   <- as written in F63  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=24040.93538
    G  =F63/$F$69   <- as written in G63  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1280842657
[64] C="Drug Procurement and Management"
    D:E  entered values: D=20751.32, E=243.375  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D64:E64)   <- as written in F64  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=20994.695
    G  =F64/$F$69   <- as written in G64  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1118546367
[65] C="Training and Distribution"
    D  entered values: D=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    E  entered values: E=39034.38569  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D65:E65)   <- as written in F65  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=39034.38569
    G  =F65/$F$69   <- as written in G65  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2079657281
[66] C="Public Mobilization and Community Sensitization"
    D  entered values: D=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    E  entered values: E=2993.73965  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D66:E66)   <- as written in F66  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=2993.73965
    G  =F66/$F$69   <- as written in G66  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.01594991787
[67] C="Monitoring and Evaluation"
    D  entered values: D=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    E  entered values: E=54680.04963  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D67:E67)   <- as written in F67  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=54680.04963
    G  =F67/$F$69   <- as written in G67  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2913220262
[68] C="Program Management and Planning"
    D  entered values: D=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    E  entered values: E=40362.87142  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D68:E68)   <- as written in F68  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=40362.87142
    G  =F68/$F$69   <- as written in G68  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2150435774
[69] C="Total"
    D:F  =SUM(D62:D68)   <- as written in D69  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=44792.25538, E=142903.987, F=187696.2423
    G  =F69/$F$69   <- as written in G69  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[71] C="Cost by Program Area (local currency)"
[72] C="Cost Category" | D="Partners" | E="DtWI" | F="Total" | G="Percentage"
[73] C="Policy & Advocacy"
    D:E  =D62*$D$86   <- as written in D73  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=2422673.099
    F  =SUM(D73:E73)   <- as written in F73  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=2422673.099
    G  =F73/$F$80   <- as written in G73  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.0297798479
[74] C="Prevalence Surveys"
    D:E  =D63*$D$86   <- as written in D74  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=10420009.73, E=0
    F  =SUM(D74:E74)   <- as written in F74  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=10420009.73
    G  =F74/$F$80   <- as written in G74  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1280842657
[75] C="Drug Procurement and Management"
    D:E  =D64*$D$86   <- as written in D75  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=8994198.975, E=105485.4908
    F  =SUM(D75:E75)   <- as written in F75  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=9099684.466
    G  =F75/$F$80   <- as written in G75  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1118546367
[76] C="Training and Distribution"
    D:E  =D65*$D$86   <- as written in D76  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=16918587.92
    F  =SUM(D76:E76)   <- as written in F76  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=16918587.92
    G  =F76/$F$80   <- as written in G76  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2079657281
[77] C="Public Mobilization and Community Sensitization"
    D:E  =D66*$D$86   <- as written in D77  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=1297569.99
    F  =SUM(D77:E77)   <- as written in F77  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=1297569.99
    G  =F77/$F$80   <- as written in G77  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.01594991787
[78] C="Monitoring and Evaluation"
    D:E  =D67*$D$86   <- as written in D78  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=23699853.62
    F  =SUM(D78:E78)   <- as written in F78  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=23699853.62
    G  =F78/$F$80   <- as written in G78  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2913220262
[79] C="Program Management and Planning"
    D:E  =D68*$D$86   <- as written in D79  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=17494390.56
    F  =SUM(D79:E79)   <- as written in F79  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=17494390.56
    G  =F79/$F$80   <- as written in G79  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2150435774
[80] C="Total"
    D:F  =SUM(D73:D79)   <- as written in D80  (pattern 1 of 2 in this row)  fmt [$NGN]\ #,##0
        values: D=19414208.71, E=61938560.68, F=81352769.38
    G  =F80/$F$80   <- as written in G80  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[84] C="II. Assumptions"
[85] C="Approximate # children treated"
    D  entered values: D=518783  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[86] C="Exchange rate"
    D  entered values: D=433.4278  fmt 0.00
[93] A="Cross River State, Nigeria 2018 Cost per Child Analysis"
[94] A="December 2017- December 2018"
[96] C="I. Results"
[97] C="Cost per Child"
[98] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[99] C="DtWI"
    D  =E113   <- as written in D99  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=392505.745
    E  =D99/D129   <- as written in E99  (pattern 2 of 4 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.6214142469
    F  =E124   <- as written in F99  (pattern 3 of 4 in this row)  fmt [$NGN]\ #,##0
        values: F=170122901.5
    G  =F99/$D$129   <- as written in G99  (pattern 4 of 4 in this row)  fmt [$NGN]\ #,##0.00
        values: G=269.3382099
[100] C="Partners"
    D  =D113   <- as written in D100  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=66206.83189
    E,G  =D100/$D$129   <- as written in E100  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.1048185131, G=45.43125753
    F  =D124   <- as written in F100  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=28695881.49
[101] C="Total"
    D:G  =SUM(D99:D100)   <- as written in D101  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=458712.5769, E=0.72623276, F=198818783, G=314.7694675
[104] C="Cost by Program Area (USD)"
[105] C="Cost Category" | D="Partners (RTI/WHO)" | E="DtWI" | F="Total" | G="Percentage"
[106] C="Policy & Advocacy"
    E  entered values: E=12521.0277  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D106:E106)   <- as written in F106  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=12521.0277
    G  =F106/$F$21   <- as written in G106  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.07953736914
[107] C="Prevalence Surveys"
    D  entered values: D=18814.64508  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    E  entered values: E=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D107:E107)   <- as written in F107  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=18814.64508
    G  =F107/$F$21   <- as written in G107  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1195163374
[108] C="Drug Procurement and Management"
    D  entered values: D=45406.07167  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    E  entered values: E=3963.5492  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D108:E108)   <- as written in F108  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=49369.62087
    G  =F108/$F$21   <- as written in G108  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.3136108196
[109] C="Training and Distribution"
    E  entered values: E=80718.02346  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D109:E109)   <- as written in F109  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=80718.02346
    G  =F109/$F$21   <- as written in G109  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.5127453897
[110] C="Public Mobilization and Community Sensitization"
    E  entered values: E=24952.8346  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D110:E110)   <- as written in F110  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=24952.8346
    G  =F110/$F$21   <- as written in G110  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1585079807
[111] C="Monitoring and Evaluation"
    D  entered values: D=1986.115132  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    E  entered values: E=98981.71507  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D111:E111)   <- as written in F111  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=100967.8302
    G  =F111/$F$21   <- as written in G111  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.6413783097
[112] C="Program Management and Planning"
    E  entered values: E=171368.595  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D112:E112)   <- as written in F112  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=171368.595
    G  =F112/$F$21   <- as written in G112  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1.08858534
[113] C="Total"
    D:F  =SUM(D106:D112)   <- as written in D113  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=66206.83189, E=392505.745, F=458712.5769
    G  =F113/$F$21   <- as written in G113  (pattern 2 of 2 in this row)  fmt 0%
        values: G=2.913881546
[115] C="Cost by Program Area (local currency)"
[116] C="Cost Category" | D="Partners" | E="DtWI" | F="Total" | G="Percentage"
[117] C="Policy & Advocacy"
    D:E  =D106*$D$130   <- as written in D117  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=5426961.49
    F  =SUM(D117:E117)   <- as written in F117  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=5426961.49
    G  =F117/$F$124   <- as written in G117  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.02729602006
[118] C="Prevalence Surveys"
    D:E  =D107*$D$130   <- as written in D118  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=8154790.225, E=0
    F  =SUM(D118:E118)   <- as written in F118  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=8154790.225
    G  =F118/$F$124   <- as written in G118  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.04101619626
[119] C="Drug Procurement and Management"
    D:E  =D108*$D$130   <- as written in D119  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=19680253.75, E=1717912.41
    F  =SUM(D119:E119)   <- as written in F119  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=21398166.16
    G  =F119/$F$124   <- as written in G119  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1076264819
[120] C="Training and Distribution"
    D:E  =D109*$D$130   <- as written in D120  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=34985435.33
    F  =SUM(D120:E120)   <- as written in F120  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=34985435.33
    G  =F120/$F$124   <- as written in G120  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1759664494
[121] C="Public Mobilization and Community Sensitization"
    D:E  =D110*$D$130   <- as written in D121  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=10815252.2
    F  =SUM(D121:E121)   <- as written in F121  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=10815252.2
    G  =F121/$F$124   <- as written in G121  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.05439753749
[122] C="Monitoring and Evaluation"
    D:E  =D111*$D$130   <- as written in D122  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=860837.5122, E=42901427
    F  =SUM(D122:E122)   <- as written in F122  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=43762264.51
    G  =F122/$F$124   <- as written in G122  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2201113187
[123] C="Program Management and Planning"
    D:E  =D112*$D$130   <- as written in D123  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=74275913.11
    F  =SUM(D123:E123)   <- as written in F123  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=74275913.11
    G  =F123/$F$124   <- as written in G123  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3735859961
[124] C="Total"
    D:F  =SUM(D117:D123)   <- as written in D124  (pattern 1 of 2 in this row)  fmt [$NGN]\ #,##0
        values: D=28695881.49, E=170122901.5, F=198818783
    G  =F124/$F$124   <- as written in G124  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[128] C="II. Assumptions"
[129] C="Approximate # children treated"
    D  =519980+111653   <- as written in D129  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=631633
[130] C="Exchange rate"
    D  entered values: D=433.4278
[136] A="Oyo, Nigeria 2018 Cost per Child Analysis"
[137] A="December 2016- March 2018"
[139] C="I. Results"
[140] C="Cost per Child"
[141] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[142] C="DtWI"
    D  =E156   <- as written in D142  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=578950.3111
    E,G  =D142/$D$172   <- as written in E142  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.7733474272, G=335.190274
    F  =E167   <- as written in F142  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=250933159.6
[143] C="Partners"
    D  =D156   <- as written in D143  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=29945.16
    E,G  =D143/$D$172   <- as written in E143  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.04, G=17.337112
    F  =D167   <- as written in F143  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=12979064.82
[144] C="Total"
    D:G  =SUM(D142:D143)   <- as written in D144  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=608895.4711, E=0.8133474272, F=263912224.5, G=352.527386
[147] C="Cost by Program Area (USD)"
[148] C="Cost Category" | D="Partners (WHO)" | E="DtWI" | F="Total" | G="Percentage"
[149] C="Policy & Advocacy"
    E  entered values: E=14922.47117  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D149:E149)   <- as written in F149  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=14922.47117
    G  =F149/$F$156   <- as written in G149  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.0245074432
[150] C="Prevalence Surveys"
    E  entered values: E=34493.51598  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(D150:E150)   <- as written in F150  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=34493.51598
    G  =F150/$F$156   <- as written in G150  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.05664932262
[151] C="Drug Procurement and Management"
    D  entered values: D=29945.16  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    E  entered values: E=2551.181019  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D151:E151)   <- as written in F151  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=32496.34102
    G  =F151/$F$156   <- as written in G151  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.0533693262
[152] C="Training and Distribution"
    E  entered values: E=198904.3237  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D152:E152)   <- as written in F152  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=198904.3237
    G  =F152/$F$156   <- as written in G152  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.3266641536
[153] C="Public Mobilization and Community Sensitization"
    E  entered values: E=7254.611198  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D153:E153)   <- as written in F153  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=7254.611198
    G  =F153/$F$156   <- as written in G153  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.01191437864
[154] C="Monitoring and Evaluation"
    E  entered values: E=121880.6838  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D154:E154)   <- as written in F154  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=121880.6838
    G  =F154/$F$156   <- as written in G154  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2001668424
[155] C="Program Management and Planning"
    E  entered values: E=198943.5242  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D155:E155)   <- as written in F155  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=198943.5242
    G  =F155/$F$156   <- as written in G155  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.3267285334
[156] C="Total"
    D:F  =SUM(D149:D155)   <- as written in D156  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=29945.16, E=578950.3111, F=608895.4711
    G  =F156/$F$156   <- as written in G156  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[158] C="Cost by Program Area (local currency)"
[159] C="Cost Category" | D="Partners" | E="DtWI" | F="Total" | G="Percentage"
[160] C="Policy & Advocacy"
    D:E  =D149*$D$173   <- as written in D160  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=6467813.851
    F  =SUM(D160:E160)   <- as written in F160  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=6467813.851
    G  =F160/$F$167   <- as written in G160  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.0245074432
[161] C="Prevalence Surveys"
    D:E  =D150*$D$173   <- as written in D161  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=14950448.75
    F  =SUM(D161:E161)   <- as written in F161  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=14950448.75
    G  =F161/$F$167   <- as written in G161  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.05664932262
[162] C="Drug Procurement and Management"
    D:E  =D151*$D$173   <- as written in D162  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=12979064.82, E=1105752.776
    F  =SUM(D162:E162)   <- as written in F162  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=14084817.6
    G  =F162/$F$167   <- as written in G162  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.0533693262
[163] C="Training and Distribution"
    D:E  =D152*$D$173   <- as written in D163  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=86210663.42
    F  =SUM(D163:E163)   <- as written in F163  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=86210663.42
    G  =F163/$F$167   <- as written in G163  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3266641536
[164] C="Public Mobilization and Community Sensitization"
    D:E  =D153*$D$173   <- as written in D164  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=3144350.171
    F  =SUM(D164:E164)   <- as written in F164  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=3144350.171
    G  =F164/$F$167   <- as written in G164  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.01191437864
[165] C="Monitoring and Evaluation"
    D:E  =D154*$D$173   <- as written in D165  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=52826476.64
    F  =SUM(D165:E165)   <- as written in F165  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=52826476.64
    G  =F165/$F$167   <- as written in G165  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2001668424
[166] C="Program Management and Planning"
    D:E  =D155*$D$173   <- as written in D166  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=86227654.04
    F  =SUM(D166:E166)   <- as written in F166  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=86227654.04
    G  =F166/$F$167   <- as written in G166  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3267285334
[167] C="Total"
    D:F  =SUM(D160:D166)   <- as written in D167  (pattern 1 of 2 in this row)  fmt [$NGN]\ #,##0.00
        values: D=12979064.82, E=250933159.6, F=263912224.5
    G  =F167/$F$167   <- as written in G167  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[171] C="II. Assumptions"
[172] C="Approximate # children treated"
    D  entered values: D=748629  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[173] C="Exchange rate"
    D  entered values: D=433.4278  fmt 0
[179] A="Ogun, Nigeria 2018 Cost per Child Analysis"
[180] A="December 2016- March 2018"
[182] C="I. Results"
[183] C="Cost per Child"
[184] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[185] C="DtWI"
    D  =E199   <- as written in D185  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=383397.9716
    E,G  =D185/$D$215   <- as written in E185  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=2.300231414, G=996.9842411
    F  =E210   <- as written in F185  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=166175339.3
[186] C="Partners"
    D  =D199   <- as written in D186  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=6667.12
    E,G  =D186/$D$215   <- as written in E186  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.04, G=17.337112
    F  =D210   <- as written in F186  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=2889715.154
[187] C="Total"
    D:G  =SUM(D185:D186)   <- as written in D187  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=390065.0916, E=2.340231414, F=169065054.5, G=1014.321353
[190] C="Cost by Program Area (USD)"
[191] C="Cost Category" | D="Partners (WHO)" | E="DtWI" | F="Total" | G="Percentage"
[192] C="Policy & Advocacy"
    E  entered values: E=10103.1396  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D192:E192)   <- as written in F192  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=10103.1396
    G  =F192/$F$199   <- as written in G192  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.02590116322
[193] C="Prevalence Surveys"
    E  entered values: E=10452.5806  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D193:E193)   <- as written in F193  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=10452.5806
    G  =F193/$F$199   <- as written in G193  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.02679701626
[194] C="Drug Procurement and Management"
    D:E  entered values: D=6667.12, E=831.7701341  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D194:E194)   <- as written in F194  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=7498.890134
    G  =F194/$F$199   <- as written in G194  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.01922471479
[195] C="Training and Distribution"
    E  entered values: E=122178.7059  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D195:E195)   <- as written in F195  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=122178.7059
    G  =F195/$F$199   <- as written in G195  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.3132264552
[196] C="Public Mobilization and Community Sensitization"
    E  entered values: E=5872.77813  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D196:E196)   <- as written in F196  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=5872.77813
    G  =F196/$F$199   <- as written in G196  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.01505589261
[197] C="Monitoring and Evaluation"
    E  entered values: E=68360.04079  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D197:E197)   <- as written in F197  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=68360.04079
    G  =F197/$F$199   <- as written in G197  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1752529059
[198] C="Program Management and Planning"
    E  entered values: E=165598.9564  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D198:E198)   <- as written in F198  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=165598.9564
    G  =F198/$F$199   <- as written in G198  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.424541852
[199] C="Total"
    D:F  =SUM(D192:D198)   <- as written in D199  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=6667.12, E=383397.9716, F=390065.0916
    G  =F199/$F$199   <- as written in G199  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[201] C="Cost by Program Area (local currency)"
[202] C="Cost Category" | D="Partners" | E="DtWI" | F="Total" | G="Percentage"
[203] C="Policy & Advocacy"
    D:E  =D192*$D$216   <- as written in D203  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=4378981.572
    F  =SUM(D203:E203)   <- as written in F203  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=4378981.572
    G  =F203/$F$210   <- as written in G203  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.02590116322
[204] C="Prevalence Surveys"
    D:E  =D193*$D$216   <- as written in D204  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=4530439.014
    F  =SUM(D204:E204)   <- as written in F204  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=4530439.014
    G  =F204/$F$210   <- as written in G204  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.02679701626
[205] C="Drug Procurement and Management"
    D:E  =D194*$D$216   <- as written in D205  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=2889715.154, E=360512.2993
    F  =SUM(D205:E205)   <- as written in F205  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=3250227.453
    G  =F205/$F$210   <- as written in G205  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.01922471479
[206] C="Training and Distribution"
    D:E  =D195*$D$216   <- as written in D206  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=52955647.72
    F  =SUM(D206:E206)   <- as written in F206  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=52955647.72
    G  =F206/$F$210   <- as written in G206  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3132264552
[207] C="Public Mobilization and Community Sensitization"
    D:E  =D196*$D$216   <- as written in D207  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=2545425.305
    F  =SUM(D207:E207)   <- as written in F207  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=2545425.305
    G  =F207/$F$210   <- as written in G207  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.01505589261
[208] C="Monitoring and Evaluation"
    D:E  =D197*$D$216   <- as written in D208  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=29629142.09
    F  =SUM(D208:E208)   <- as written in F208  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=29629142.09
    G  =F208/$F$210   <- as written in G208  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1752529059
[209] C="Program Management and Planning"
    D:E  =D198*$D$216   <- as written in D209  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: D=0, E=71775191.35
    F  =SUM(D209:E209)   <- as written in F209  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0.00
        values: F=71775191.35
    G  =F209/$F$210   <- as written in G209  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.424541852
[210] C="Total"
    D:F  =SUM(D203:D209)   <- as written in D210  (pattern 1 of 2 in this row)  fmt [$NGN]\ #,##0.00
        values: D=2889715.154, E=166175339.3, F=169065054.5
    G  =F210/$F$210   <- as written in G210  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[214] C="II. Assumptions"
[215] C="Approximate # children treated"
    D  entered values: D=166678  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[216] C="Exchange rate"
    D  entered values: D=433.4278
```
