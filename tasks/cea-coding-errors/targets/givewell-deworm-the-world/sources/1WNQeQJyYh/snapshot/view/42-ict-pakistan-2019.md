# ICT, Pakistan 2019

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="http://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Pakistan_2019_cost_per_child_model.xlsx"
[2] A="ICT, Pakistan 2019 Cost per Child Analysis"
[6] C="I. Results"
[7] C="Cost per Child"
[8] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD"
[9] C="DtWI"
    D  =F24   <- as written in D9  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=84905.87542
    E  =D9/$D$30   <- as written in E9  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.4238512151
[10] C="Government"
    D  =D24   <- as written in D10  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=156370.5188
    E  =D10/$D$30   <- as written in E10  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.7806036284
[11] C="Partners"
    D  =E24   <- as written in D11  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=6009.6
    E  =D11/$D$30   <- as written in E11  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.03
[12] C="Total"
    D  =SUM(D9:D11)   <- as written in D12  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=247285.9943
    E  =D12/$D$30   <- as written in E12  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=1.234454844
[14] C="II. Costs"
[15] C="Cost by Program Area (USD)"
[16] C="Cost Category" | D="Government/IRD" | E="Partners (WHO)" | F="DtWI" | G="Total"
[17] C="Policy & Advocacy"
    D,F  entered values: D=8866.203679, F=1595.916662  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D17:F17)   <- as written in G17  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=10462.12034
    E  EMPTY (no value, no formula)
[18] C="Prevalence Surveys"
    F  entered values: F=17204.6664  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D18:F18)   <- as written in G18  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=17204.6664
[19] C="Drug Procurement and Management"
    E:F  entered values: E=6009.6, F=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D19:F19)   <- as written in G19  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=6009.6
[20] C="Training and Distribution"
    D,F  entered values: D=19638.71874, F=3534.969373  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D20:F20)   <- as written in G20  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=23173.68811
    E  EMPTY (no value, no formula)
[21] C="Public Mobilization and Community Sensitization"
    D,F  entered values: D=15091.71031, F=2716.507856  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D21:F21)   <- as written in G21  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=17808.21817
    E  EMPTY (no value, no formula)
[22] C="Monitoring and Evaluation"
    D,F  entered values: D=42171.04834, F=8565.211744  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D22:F22)   <- as written in G22  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=50736.26008
    E  EMPTY (no value, no formula)
[23] C="Program Management and Planning"
    D,F  entered values: D=70602.83778, F=51288.60338  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D23:F23)   <- as written in G23  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=121891.4412
    E  EMPTY (no value, no formula)
[24] C="Total"
    D:G  =SUM(D17:D23)   <- as written in D24  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=156370.5188, E=6009.6, F=84905.87542, G=247285.9943
[29] C="III. Treatment Reach"
[30] C="Approximate # children treated"
    D  entered values: D=200320  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
```
