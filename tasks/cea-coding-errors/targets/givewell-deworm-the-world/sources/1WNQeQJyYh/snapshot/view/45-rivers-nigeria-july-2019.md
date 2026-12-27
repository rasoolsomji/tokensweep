# Rivers, Nigeria July 2019

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="http://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Nigeria_cost_per_child_model_2019.xlsx"
[2] A="Rivers, Nigeria 2019 Cost per Child Analysis"
[3] A="January 2019 - October 2019"
[5] C="I. Results"
[6] C="Cost per Child"
[7] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[8] C="DtWI"
    D  =E22   <- as written in D8  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=474700.9663
    E,G  =D8/$D$38   <- as written in E8  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.4354870953, G=156.4792231
    F  =E33   <- as written in F8  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=170569551.2
[9] C="Partners"
    D  =D22   <- as written in D9  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=42718.43641
    E,G  =D9/$D$38   <- as written in E9  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.03918957219, G=14.08159708
    F  =D33   <- as written in F9  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=15349588.57
[10] C="Total"
    D:G  =SUM(D8:D9)   <- as written in D10  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=517419.4027, E=0.4746766675, F=185919139.8, G=170.5608202
[13] C="Cost by Program Area (USD)"
[14] C="Cost Category" | D="Partners (WHO/CIFF)" | E="DtWI" | F="Total" | G="Percentage"
[15] C="Policy & Advocacy"
    E  entered values: E=22341.3965  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D15:E15)   <- as written in F15  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=22341.3965
    G  =F15/$F$22   <- as written in G15  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.04317850545
[16] C="Prevalence Surveys"
    D:E  entered values: D=10017.05641, E=10017.05641  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D16:E16)   <- as written in F16  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=20034.11282
    G  =F16/$F$22   <- as written in G16  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.03871929176
[17] C="Drug Procurement and Management"
    D:E  entered values: D=32701.38, E=10681.06288  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D17:E17)   <- as written in F17  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=43382.44288
    G  =F17/$F$22   <- as written in G17  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.08384386565
[18] C="Training and Distribution"
    E  entered values: E=128095.5333  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D18:E18)   <- as written in F18  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=128095.5333
    G  =F18/$F$22   <- as written in G18  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2475661574
[19] C="Public Mobilization and Community Sensitization"
    E  entered values: E=20220.00277  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D19:E19)   <- as written in F19  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=20220.00277
    G  =F19/$F$22   <- as written in G19  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.03907855536
[20] C="Monitoring and Evaluation"
    E  entered values: E=115879.3828  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D20:E20)   <- as written in F20  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=115879.3828
    G  =F20/$F$22   <- as written in G20  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2239563923
[21] C="Program Management and Planning"
    E  entered values: E=167466.5317  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D21:E21)   <- as written in F21  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=167466.5317
    G  =F21/$F$22   <- as written in G21  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.3236572321
[22] C="Total"
    D:F  =SUM(D15:D21)   <- as written in D22  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=42718.43641, E=474700.9663, F=517419.4027
    G  =F22/$F$22   <- as written in G22  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[24] C="Cost by Program Area (local currency)"
[25] C="Cost Category" | D="Partners" | E="DtWI" | F="Total" | G="Percentage"
[26] C="Policy & Advocacy"
    D:E  =D15*$D$39   <- as written in D26  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=8027710.591
    F  =SUM(D26:E26)   <- as written in F26  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=8027710.591
    G  =F26/$F$33   <- as written in G26  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.04317850545
[27] C="Prevalence Surveys"
    D:E  =D16*$D$39   <- as written in D27  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=3599328.709, E=3599328.709
    F  =SUM(D27:E27)   <- as written in F27  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=7198657.417
    G  =F27/$F$33   <- as written in G27  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.03871929176
[28] C="Drug Procurement and Management"
    D:E  =D17*$D$39   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=11750259.86, E=3837919.515
    F  =SUM(D28:E28)   <- as written in F28  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=15588179.38
    G  =F28/$F$33   <- as written in G28  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.08384386565
[29] C="Training and Distribution"
    D:E  =D18*$D$39   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=46027287.01
    F  =SUM(D29:E29)   <- as written in F29  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=46027287.01
    G  =F29/$F$33   <- as written in G29  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2475661574
[30] C="Public Mobilization and Community Sensitization"
    D:E  =D19*$D$39   <- as written in D30  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=7265451.396
    F  =SUM(D30:E30)   <- as written in F30  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=7265451.396
    G  =F30/$F$33   <- as written in G30  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.03907855536
[31] C="Monitoring and Evaluation"
    D:E  =D20*$D$39   <- as written in D31  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=41637779.81
    F  =SUM(D31:E31)   <- as written in F31  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=41637779.81
    G  =F31/$F$33   <- as written in G31  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2239563923
[32] C="Program Management and Planning"
    D:E  =D21*$D$39   <- as written in D32  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=60174074.17
    F  =SUM(D32:E32)   <- as written in F32  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=60174074.17
    G  =F32/$F$33   <- as written in G32  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3236572321
[33] C="Total"
    D:F  =SUM(D26:D32)   <- as written in D33  (pattern 1 of 2 in this row)  fmt [$NGN]\ #,##0
        values: D=15349588.57, E=170569551.2, F=185919139.8
    G  =F33/$F$33   <- as written in G33  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[37] C="II. Assumptions"
[38] C="Approximate # children treated"
    D  entered values: D=1090046  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[39] C="Exchange rate"
    D  entered values: D=359.32  fmt 0.00
[42] C="Weighted Average Rivers"
[43] D="# of Children Dewormed" | E="Cost per Child"
[44] C="June Round"
    D  =D38   <- as written in D44  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=1090046
    E  =E10   <- as written in E44  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.4746766675
[45] C="November Round"
    D  ='Rivers, Nigeria November 2019'!D38   <- as written in D45  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=398857
    E  ='Rivers, Nigeria November 2019'!E10   <- as written in E45  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.4210377508
[46] C="Weighted average cost per child (June + November)"
    D  =SUMPRODUCT(D44:D45,E44:E45)/(SUM(D44:D45))   <- as written in D46  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=0.4603075263
```
