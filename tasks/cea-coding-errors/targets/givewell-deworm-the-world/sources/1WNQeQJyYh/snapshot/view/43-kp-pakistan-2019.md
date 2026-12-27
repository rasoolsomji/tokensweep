# KP, Pakistan 2019

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="http://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Pakistan_2019_cost_per_child_model.xlsx"
[2] A="KP, Pakistan 2019 Cost per Child Analysis"
[6] C="I. Results"
[7] C="Cost per Child"
[8] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD"
[9] C="DtWI"
    D  =F24   <- as written in D9  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=408308.7847
    E  =D9/$D$29   <- as written in E9  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.1508936774
[10] C="Government/IRD"
    D  =D24   <- as written in D10  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=849906.9599
    E  =D10/$D$29   <- as written in E10  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.3140897072
[11] C="Partners"
    D  =E24   <- as written in D11  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=81178.11
    E  =D11/$D$29   <- as written in E11  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.03
[12] C="Total"
    D  =SUM(D9:D11)   <- as written in D12  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=1339393.855
    E  =D12/$D$29   <- as written in E12  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.4949833845
[14] C="II. Costs"
[15] C="Cost by Program Area (USD)"
[16] C="Cost Category" | D="Government/IRD" | E="Partners (WHO)" | F="DtWI" | G="Total"
[17] C="Policy & Advocacy"
    D,F  entered values: D=254.6361512, F=45.83450722  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D17:F17)   <- as written in G17  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=300.4706584
    E  EMPTY (no value, no formula)
[18] C="Prevalence Surveys"
    F  entered values: F=17204.6664  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D18:F18)   <- as written in G18  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=17204.6664
[19] C="Drug Procurement and Management"
    D:F  entered values: D=216.1413414, E=81178.11, F=38.90544146  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D19:F19)   <- as written in G19  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=81433.15678
[20] C="Training and Distribution"
    D,F  entered values: D=458158.3328, F=82468.49991  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D20:F20)   <- as written in G20  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=540626.8327
    E  EMPTY (no value, no formula)
[21] C="Public Mobilization and Community Sensitization"
    D,F  entered values: D=15099.13438, F=2717.844188  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D21:F21)   <- as written in G21  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=17816.97856
    E  EMPTY (no value, no formula)
[22] C="Monitoring and Evaluation"
    D,F  entered values: D=42105.103, F=13425.4568  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D22:F22)   <- as written in G22  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=55530.5598
    E  EMPTY (no value, no formula)
[23] C="Program Management and Planning"
    D,F  entered values: D=334073.6122, F=292407.5774  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D23:F23)   <- as written in G23  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=626481.1896
    E  EMPTY (no value, no formula)
[24] C="Total"
    D:F  =SUM(D17:D23)   <- as written in D24  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=849906.9599, E=81178.11, F=408308.7847
    G  =SUM(D24:F24)   <- as written in G24  (pattern 2 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=1339393.855
[28] C="III. Treatment Reach"
[29] C="Approximate # children treated"
    D  entered values: D=2705937  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
```
