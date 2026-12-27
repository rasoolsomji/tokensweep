# Nigeria (four states) 2017

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:"
    B  =HYPERLINK("files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Nigeria_cost_per_child_model_2017.xlsx","Deworm the World, Nigeria cost per child model 2017")   <- as written in B1
        values: B=Deworm the World, Nigeria cost per child…
[2] A="Nigeria 2017 Cost per Child"
[5] C="I. Results"
[6] C="Cost per Child"
[7] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[8] C="DtWI"
    D  =F23   <- as written in D8  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=1999301.448
    E,G  =D8/$D$39   <- as written in E8  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.5571998085, G=184.0768909
    F  =F34   <- as written in F8  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=660490526
[9] C="Partners"
    D  =D23   <- as written in D9  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=318446.4088
    E,G  =D9/$D$39   <- as written in E9  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.08875013727, G=29.31955304
    F  =D34   <- as written in F9  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=105202162.6
[10] C="Government"
    D  =E23   <- as written in D10  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=4038.011186
    E,G  =D10/$D$39   <- as written in E10  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.001125382599, G=0.3717821268
    F  =E34   <- as written in F10  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=1334000
[11] C="Total"
    D:G  =SUM(D8:D10)   <- as written in D11  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=2321785.868, E=0.6470753283, F=767026688.6, G=213.7682261
[14] C="Cost by Program Area (USD)"
[15] C="Cost Category" | D="Partners (WHO/RTI)" | E="Gov" | F="DtWI" | G="Total" | H="Percentage"
[16] C="Policy & Advocacy"
    D:F  entered values: D=0, E=0, F=86823.47838  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D16:F16)   <- as written in G16  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=86823.47838
    H  =G16/$G$23   <- as written in H16  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.03739512742
[17] C="Prevalence Surveys"
    D:F  entered values: D=18814.64508, E=0, F=68987.03196  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D17:F17)   <- as written in G17  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=87801.67704
    H  =G17/$G$23   <- as written in H17  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.03781644046
[18] C="Drug Procurement and Management"
    D:F  entered values: D=279215.8266, E=272.4295403, F=17447.7632  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D18:F18)   <- as written in G18  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=296936.0193
    H  =G18/$G$23   <- as written in H18  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1278912166
[19] C="Training and Distribution"
    D:F  entered values: D=0, E=0, F=536272.2301  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D19:F19)   <- as written in G19  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=536272.2301
    H  =G19/$G$23   <- as written in H19  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2309740263
[20] C="Public Mobilization and Community Sensitization"
    D:F  entered values: D=0, E=0, F=42366.86947  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D20:F20)   <- as written in G20  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=42366.86947
    H  =G20/$G$23   <- as written in H20  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.01824753525
[21] C="Monitoring and Evaluation"
    D:F  entered values: D=20415.93711, E=0, F=296232.0646  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D21:F21)   <- as written in G21  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=316648.0017
    H  =G21/$G$23   <- as written in H21  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1363812253
[22] C="Program Management and Planning"
    D:F  entered values: D=0, E=3765.581645, F=951172.0107  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D22:F22)   <- as written in G22  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=954937.5923
    H  =G22/$G$23   <- as written in H22  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.4112944287
[23] C="Total"
    D:G  =SUM(D16:D22)   <- as written in D23  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=318446.4088, E=4038.011186, F=1999301.448, G=2321785.868
    H  =G23/$G$23   <- as written in H23  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[25] C="Cost by Program Area (local currency)"
[26] C="Cost Category" | D="Partners" | E="Gov" | F="DtWI" | G="Total" | H="Percentage"
[27] C="Policy & Advocacy"
    D:F  =D16*$D$40   <- as written in D27  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=0, F=28683060.75
    G  =SUM(D27:F27)   <- as written in G27  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: G=28683060.75
    H  =G27/$G$34   <- as written in H27  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.03739512742
[28] C="Prevalence Surveys"
    D:F  =D17*$D$40   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=6215618.378, E=0, F=22790600.72
    G  =SUM(D28:F28)   <- as written in G28  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: G=29006219.1
    H  =G28/$G$34   <- as written in H28  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.03781644046
[29] C="Drug Procurement and Management"
    D:F  =D18*$D$40   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=92241921.97, E=90000, F=5764054.392
    G  =SUM(D29:F29)   <- as written in G29  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: G=98095976.36
    H  =G29/$G$34   <- as written in H29  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1278912166
[30] C="Training and Distribution"
    D:F  =D19*$D$40   <- as written in D30  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=0, F=177163242.5
    G  =SUM(D30:F30)   <- as written in G30  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: G=177163242.5
    H  =G30/$G$34   <- as written in H30  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.2309740263
[31] C="Public Mobilization and Community Sensitization"
    D:F  =D20*$D$40   <- as written in D31  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=0, F=13996346.54
    G  =SUM(D31:F31)   <- as written in G31  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: G=13996346.54
    H  =G31/$G$34   <- as written in H31  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.01824753525
[32] C="Monitoring and Evaluation"
    D:F  =D21*$D$40   <- as written in D32  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=6744622.252, E=0, F=97863417.4
    G  =SUM(D32:F32)   <- as written in G32  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: G=104608039.7
    H  =G32/$G$34   <- as written in H32  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1363812253
[33] C="Program Management and Planning"
    D:F  =D22*$D$40   <- as written in D33  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=1244000, F=314229803.7
    G  =SUM(D33:F33)   <- as written in G33  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: G=315473803.7
    H  =G33/$G$34   <- as written in H33  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.4112944287
[34] C="Total"
    D:G  =SUM(D27:D33)   <- as written in D34  (pattern 1 of 2 in this row)  fmt [$NGN]\ #,##0
        values: D=105202162.6, E=1334000, F=660490526, G=767026688.6
    H  =G34/$G$34   <- as written in H34  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[38] C="II. Assumptions"
[39] C="Approximate # children treated"
    D  entered values: D=3588123  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[40] C="Exchange rate"
    D  entered values: D=330.36065  fmt 0
```
