# Vietnam 2017

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="source:"
    B  =HYPERLINK("files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Vietnam_cost_per_child_model_2017.xlsx","Deworm the World, Vietnam cost per child model 2017")   <- as written in B1
        values: B=Deworm the World, Vietnam cost per child…
[2] A="Vietnam April 2017 Cost per Child Analysis"
[4] C="I. Results"
[5] C="Cost per Child"
[6] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[7] C="DtWI"
    D  =F22   <- as written in D7  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=104421.6431
    E,G  =D7/$D$38   <- as written in E7  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.141032951, G=3203.939095
    F  =F33   <- as written in F7  (pattern 3 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: F=2372215730
[8] C="Government"
    D  =D22   <- as written in D8  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=145122.5689
    E,G  =D8/$D$38   <- as written in E8  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.1960040423, G=4452.753837
    F  =D33   <- as written in F8  (pattern 3 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: F=3296845658
[9] C="Partners"
    D  =E22   <- as written in D9  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=99562.82665
    E,G  =D9/$D$38   <- as written in E9  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.1344705832, G=3054.857434
    F  =E33   <- as written in F9  (pattern 3 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: F=2261834773
[10] C="Total"
    D:G  =SUM(D7:D9)   <- as written in D10  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=349107.0387, E=0.4715075765, F=7930896161, G=10711.55037
[13] C="Cost by Program Area (USD)"
[14] C="Cost Category" | D="Government" | E="Partners" | F="DtWI" | G="Total" | H="Percentage"
[15] C="Policy & Advocacy"
    D:F  entered values: D=0, E=38.28534161, F=820.820164  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D15:F15)   <- as written in G15  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=859.1055056
    H  =G15/$G$22   <- as written in H15  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.00246086561
[16] C="Prevalence Surveys"
    D:F  entered values: D=6718.995161, E=0, F=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D16:F16)   <- as written in G16  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=6718.995161
    H  =G16/$G$22   <- as written in H16  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.01924623229
[17] C="Drug Procurement and Management"
    D:F  entered values: D=4729.799829, E=32591.64423, F=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D17:F17)   <- as written in G17  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=37321.44406
    H  =G17/$G$22   <- as written in H17  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1069054471
[18] C="Training and Distribution"
    D:F  entered values: D=71843.81063, E=0, F=5.85  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D18:F18)   <- as written in G18  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=71849.66063
    H  =G18/$G$22   <- as written in H18  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.205809831
[19] C="Public Mobilization and Community Sensitization"
    D:F  entered values: D=29076.05379, E=0, F=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D19:F19)   <- as written in G19  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=29076.05379
    H  =G19/$G$22   <- as written in H19  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.08328693083
[20] C="Monitoring and Evaluation"
    D:F  entered values: D=8972.662254, E=28617.09098, F=29.716  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D20:F20)   <- as written in G20  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=37619.46923
    H  =G20/$G$22   <- as written in H20  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1077591256
[21] C="Program Management and Planning"
    D:F  entered values: D=23781.24726, E=38315.80611, F=103565.257  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D21:F21)   <- as written in G21  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=165662.3103
    H  =G21/$G$22   <- as written in H21  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.4745315676
[22] C="Total"
    D:G  =SUM(D15:D21)   <- as written in D22  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=145122.5689, E=99562.82665, F=104421.6431, G=349107.0387
    H  =G22/$G$22   <- as written in H22  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[24] C="Cost by Program Area (local currency)"
[25] C="Cost Category" | D="Government" | E="Partners" | F="DtWI" | G="Total" | H="Percentage"
[26] C="Policy & Advocacy"
    D:F  =D15*$D$39   <- as written in D26  (pattern 1 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=0, E=869753.5, F=18647116.12
    G  =SUM(D26:F26)   <- as written in G26  (pattern 2 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: G=19516869.62
    H  =G26/$G$33   <- as written in H26  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.00246086561
[27] C="Prevalence Surveys"
    D:F  =D16*$D$39   <- as written in D27  (pattern 1 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=152639869.8, E=0, F=0
    G  =SUM(D27:F27)   <- as written in G27  (pattern 2 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: G=152639869.8
    H  =G27/$G$33   <- as written in H27  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.01924623229
[28] C="Drug Procurement and Management"
    D:F  =D17*$D$39   <- as written in D28  (pattern 1 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=107450000, E=740406000, F=0
    G  =SUM(D28:F28)   <- as written in G28  (pattern 2 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: G=847856000
    H  =G28/$G$33   <- as written in H28  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1069054471
[29] C="Training and Distribution"
    D:F  =D18*$D$39   <- as written in D29  (pattern 1 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=1632123500, E=0, F=132898.3303
    G  =SUM(D29:F29)   <- as written in G29  (pattern 2 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: G=1632256398
    H  =G29/$G$33   <- as written in H29  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.205809831
[30] C="Public Mobilization and Community Sensitization"
    D:F  =D19*$D$39   <- as written in D30  (pattern 1 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=660540000, E=0, F=0
    G  =SUM(D30:F30)   <- as written in G30  (pattern 2 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: G=660540000
    H  =G30/$G$33   <- as written in H30  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.08328693083
[31] C="Monitoring and Evaluation"
    D:F  =D20*$D$39   <- as written in D31  (pattern 1 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=203837920, E=650113437.4, F=675078.0826
    G  =SUM(D31:F31)   <- as written in G31  (pattern 2 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: G=854626435.5
    H  =G31/$G$33   <- as written in H31  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1077591256
[32] C="Program Management and Planning"
    D:F  =D21*$D$39   <- as written in D32  (pattern 1 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=540254368, E=870445582.2, F=2352760637
    G  =SUM(D32:F32)   <- as written in G32  (pattern 2 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: G=3763460588
    H  =G32/$G$33   <- as written in H32  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.4745315676
[33] C="Total"
    D:G  =SUM(D26:D32)   <- as written in D33  (pattern 1 of 2 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=3296845658, E=2261834773, F=2372215730, G=7930896161
    H  =G33/$G$33   <- as written in H33  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[37] C="II. Assumptions"
[38] C="Approximate # children treated"
    D  entered values: D=740406  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[39] C="Exchange rate"
    D  entered values: D=22717.6633  fmt 0
```
