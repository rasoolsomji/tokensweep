# Vietnam 2018

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Vietnam 2018 Cost per Child Analysis"
[3] C="I. Results"
[4] C="Cost per Child"
[5] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[6] C="DtWI"
    D  =F21   <- as written in D6  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=57564.59052
    E,G  =D6/$D$37   <- as written in E6  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.07241976781, G=1640.874707
    F  =F32   <- as written in F6  (pattern 3 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: F=1304288642
[7] C="Government"
    D  =D21   <- as written in D7  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=151652.8519
    E,G  =D7/$D$37   <- as written in E7  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.1907885424, G=4322.854148
    F  =D32   <- as written in F7  (pattern 3 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: F=3436124368
[8] C="Partners"
    D  =E21   <- as written in D8  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=107657.3589
    E,G  =D8/$D$37   <- as written in E8  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.1354395274, G=3068.765637
    F  =E32   <- as written in F8  (pattern 3 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: F=2439282017
[9] C="Total"
    D:G  =SUM(D6:D8)   <- as written in D9  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=316874.8013, E=0.3986478376, F=7179695027, G=9032.494492
[12] C="Cost by Program Area (USD)"
[13] C="Cost Category" | D="Government" | E="Partners (EMW and WHO)" | F="DtWI" | G="Total" | H="Percentage"
[14] C="Policy & Advocacy"
    D:F  entered values: D=15805.49918, E=7.836584912, F=745.2526  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D14:F14)   <- as written in G14  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=16558.58837
    H  =G14/$G$21   <- as written in H14  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.05225593294
[15] C="Prevalence Surveys"
    D  entered values: D=0
    E:F  entered values: E=6718.995161, F=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(E15:F15)   <- as written in G15  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=6718.995161
    H  =G15/$G$21   <- as written in H15  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.0212039428
[16] C="Drug Procurement and Management"
    D:F  entered values: D=4742.290205, E=35081.64899, F=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D16:F16)   <- as written in G16  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=39823.9392
    H  =G16/$G$21   <- as written in H16  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1256772045
[17] C="Training and Distribution"
    D:F  entered values: D=71606.95881, E=0, F=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D17:F17)   <- as written in G17  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=71606.95881
    H  =G17/$G$21   <- as written in H17  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2259787099
[18] C="Public Mobilization and Community Sensitization"
    D:F  entered values: D=28412.69581, E=0, F=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D18:F18)   <- as written in G18  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=28412.69581
    H  =G18/$G$21   <- as written in H18  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.08966536846
[19] C="Monitoring and Evaluation"
    D:F  entered values: D=7797.136295, E=28887.79694, F=1528.913728  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D19:F19)   <- as written in G19  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=38213.84696
    H  =G19/$G$21   <- as written in H19  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1205960424
[20] C="Program Management and Planning"
    D:F  entered values: D=23288.27155, E=36961.08124, F=55290.42419  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D20:F20)   <- as written in G20  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=115539.777
    H  =G20/$G$21   <- as written in H20  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.364622799
[21] C="Total"
    D:G  =SUM(D14:D20)   <- as written in D21  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=151652.8519, E=107657.3589, F=57564.59052, G=316874.8013
    H  =G21/$G$21   <- as written in H21  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[23] C="Cost by Program Area (local currency)"
[24] C="Cost Category" | D="Government" | E="Partners" | F="DtWI" | G="Total" | H="Percentage"
[25] C="Policy & Advocacy"
    D:F  =D14*$D$38   <- as written in D25  (pattern 1 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=358118296, E=177560, F=16885805.89
    G  =SUM(D25:F25)   <- as written in G25  (pattern 2 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: G=375181661.9
    H  =G25/$G$32   <- as written in H25  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.05225593294
[26] C="Prevalence Surveys"
    D:F  =D15*$D$38   <- as written in D26  (pattern 1 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=0, E=152237842.7, F=0
    G  =SUM(E26:F26)   <- as written in G26  (pattern 2 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: G=152237842.7
    H  =G26/$G$32   <- as written in H26  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.0212039428
[27] C="Drug Procurement and Management"
    D:F  =D16*$D$38   <- as written in D27  (pattern 1 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=107450000, E=794874000, F=0
    G  =SUM(D27:F27)   <- as written in G27  (pattern 2 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: G=902324000
    H  =G27/$G$32   <- as written in H27  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1256772045
[28] C="Training and Distribution"
    D:F  =D17*$D$38   <- as written in D28  (pattern 1 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=1622458220, E=0, F=0
    G  =SUM(D28:F28)   <- as written in G28  (pattern 2 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: G=1622458220
    H  =G28/$G$32   <- as written in H28  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.2259787099
[29] C="Public Mobilization and Community Sensitization"
    D:F  =D18*$D$38   <- as written in D29  (pattern 1 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=643770000, E=0, F=0
    G  =SUM(D29:F29)   <- as written in G29  (pattern 2 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: G=643770000
    H  =G29/$G$32   <- as written in H29  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.08966536846
[30] C="Monitoring and Evaluation"
    D:F  =D19*$D$38   <- as written in D30  (pattern 1 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=176666180, E=654534760, F=34641865.63
    G  =SUM(D30:F30)   <- as written in G30  (pattern 2 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: G=865842805.6
    H  =G30/$G$32   <- as written in H30  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1205960424
[31] C="Program Management and Planning"
    D:F  =D20*$D$38   <- as written in D31  (pattern 1 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=527661672, E=837457854.3, F=1252760970
    G  =SUM(D31:F31)   <- as written in G31  (pattern 2 of 3 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: G=2617880497
    H  =G31/$G$32   <- as written in H31  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.364622799
[32] C="Total"
    D:G  =SUM(D25:D31)   <- as written in D32  (pattern 1 of 2 in this row)  fmt _([$VND]\ * #,##0_);_([$VND]\ * \(#,##0\);_([$VND]\ * "-"??_);_(@_)
        values: D=3436124368, E=2439282017, F=1304288642, G=7179695027
    H  =G32/$G$32   <- as written in H32  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[36] C="II. Assumptions"
[37] C="Approximate # children treated"
    D  entered values: D=794874  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[38] C="Exchange rate"
    D  entered values: D=22657.82889  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[42] A="Source: files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Vietnam_cost_per_child_model_2018.xlsx"
```
