# Pakistan 2019

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="http://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Pakistan_2019_cost_per_child_model.xlsx"
[2] A="Pakistan 2019 Cost per Child Analysis"
[6] C="I. Results"
[7] C="Cost per Child"
[8] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD"
[9] C="DtWI"
    D  =F24   <- as written in D9  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=493214.6601
    E  =D9/$D$30   <- as written in E9  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.1697078614
[10] C="Government"
    D  =D24   <- as written in D10  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=1006277.479
    E  =D10/$D$30   <- as written in E10  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.3462451802
[11] C="Partners"
    D  =E24   <- as written in D11  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=87187.71
    E  =D11/$D$30   <- as written in E11  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.03
[12] C="Total"
    D  =SUM(D9:D11)   <- as written in D12  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=1586679.849
    E  =D12/$D$30   <- as written in E12  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.5459530416
[14] C="II. Costs"
[15] C="Cost by Program Area (USD)"
[16] C="Cost Category" | D="Government/IRD" | E="Partners (WHO)" | F="DtWI" | G="Total"
[17] C="Policy & Advocacy"
    D:F  ='ICT, Pakistan 2019'!D17+'KP, Pakistan 2019'!D17   <- as written in D17  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=9120.839831, E=0, F=1641.751169
    G  =SUM(D17:F17)   <- as written in G17  (pattern 2 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=10762.591
[18] C="Prevalence Surveys"
    D:F  ='ICT, Pakistan 2019'!D18+'KP, Pakistan 2019'!D18   <- as written in D18  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=0, E=0, F=34409.3328
    G  =SUM(D18:F18)   <- as written in G18  (pattern 2 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=34409.3328
[19] C="Drug Procurement and Management"
    D:F  ='ICT, Pakistan 2019'!D19+'KP, Pakistan 2019'!D19   <- as written in D19  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=216.1413414, E=87187.71, F=38.90544146
    G  =SUM(D19:F19)   <- as written in G19  (pattern 2 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=87442.75678
[20] C="Training and Distribution"
    D:F  ='ICT, Pakistan 2019'!D20+'KP, Pakistan 2019'!D20   <- as written in D20  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=477797.0516, E=0, F=86003.46928
    G  =SUM(D20:F20)   <- as written in G20  (pattern 2 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=563800.5208
[21] C="Public Mobilization and Community Sensitization"
    D:F  ='ICT, Pakistan 2019'!D21+'KP, Pakistan 2019'!D21   <- as written in D21  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=30190.84469, E=0, F=5434.352044
    G  =SUM(D21:F21)   <- as written in G21  (pattern 2 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=35625.19673
[22] C="Monitoring and Evaluation"
    D:F  ='ICT, Pakistan 2019'!D22+'KP, Pakistan 2019'!D22   <- as written in D22  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=84276.15134, E=0, F=21990.66854
    G  =SUM(D22:F22)   <- as written in G22  (pattern 2 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=106266.8199
[23] C="Program Management and Planning"
    D:F  ='ICT, Pakistan 2019'!D23+'KP, Pakistan 2019'!D23   <- as written in D23  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=404676.45, E=0, F=343696.1808
    G  =SUM(D23:F23)   <- as written in G23  (pattern 2 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=748372.6308
[24] C="Total"
    D:F  =SUM(D17:D23)   <- as written in D24  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=1006277.479, E=87187.71, F=493214.6601
    G  =SUM(D24:F24)   <- as written in G24  (pattern 2 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=1586679.849
[29] C="III. Treatment Reach"
[30] C="Approximate # children treated"
    D  =SUM('ICT, Pakistan 2019'!D30,'KP, Pakistan 2019'!D29)   <- as written in D30  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=2906257
```
