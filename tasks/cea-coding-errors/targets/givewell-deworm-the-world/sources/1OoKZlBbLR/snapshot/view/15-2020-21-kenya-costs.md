# 2020-21 Kenya Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="Deworm the World, Kenya costing model 2021"
[2] A="Kenya 2021 Cost per Child"
[3] A="NSBDP Round 9: July 2020 - September 2021"
[5] C="I. Results"
[7] C="Cost per Child"
[8] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[9] C="DtWI" | F="KES 209,275,759" | G="KES 32.63"
    D  entered values: D=2178702  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    E  entered values: E=0.34  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
[10] C="Government" | F="KES 16,359,176" | G="KES 2.55"
    D  entered values: D=150429  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    E  entered values: E=0.023  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
[11] C="Partners" | F="KES 20,255,193" | G="KES 3.16"
    D  entered values: D=186255  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    E  entered values: E=0.03  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
[12] C="Total" | F="KES 245,890,129" | G="KES 38.34"
    D  entered values: D=2515386  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    E  entered values: E=0.39  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
[14] C="Cost by Program Area (USD)"
[15] C="Cost Category" | D="Government" | E="Partners (KEMRI/WHO)" | F="DtWI" | G="Total" [note] | H="Percentage" | I="Total costs by program area (GiveWell calculated)" [note]
[16] C="Policy & Advocacy"
    F:G  entered values: F=42898, G=12738  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  entered values: H=0.01  fmt 0%
    I  =sum(D16:F16)   <- as written in I16  fmt "$"#,##0
        values: I=42898
[17] C="Prevalence Surveys"
    E,G  entered values: E=109886, G=109886  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  entered values: H=0.05  fmt 0%
    I  =sum(D17:F17)   <- as written in I17  fmt "$"#,##0
        values: I=109886
    F  EMPTY (no value, no formula)
[18] C="Drug Procurement and Management"
    D:G  entered values: D=150429, E=76368, F=21832, G=240302  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  entered values: H=0.11  fmt 0%
    I  =sum(D18:F18)   <- as written in I18  fmt "$"#,##0
        values: I=248629
[19] C="Training and Distribution"
    F:G  entered values: F=914625, G=771237  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  entered values: H=0.34  fmt 0%
    I  =sum(D19:F19)   <- as written in I19  fmt "$"#,##0
        values: I=914625
[20] C="Public Mobilization and Community Sensitization"
    F:G  entered values: F=67251, G=60844  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  entered values: H=0.03  fmt 0%
    I  =sum(D20:F20)   <- as written in I20  fmt "$"#,##0
        values: I=67251
[21] C="Monitoring and Evaluation"
    F:G  entered values: F=455128, G=327797  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  entered values: H=0.14  fmt 0%
    I  =sum(D21:F21)   <- as written in I21  fmt "$"#,##0
        values: I=455128
[22] C="Program Management and Planning"
    F:G  entered values: F=676967, G=738254  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  entered values: H=0.33  fmt 0%
    I  =sum(D22:F22)   <- as written in I22  fmt "$"#,##0
        values: I=676967
[23] C="Total"
    D:G  entered values: D=150429, E=186255, F=2178702, G=2261059  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  entered values: H=1  fmt 0%
    I  =sum(D23:F23)   <- as written in I23  fmt "$"#,##0
        values: I=2515386
[25] C="Cost by Program Area (local currency)"
[26] C="Cost Category" | D="Government" | E="Partners" | F="DtWI" | G="Total" | H="Percentage"
[27] C="Policy & Advocacy" | D:E="KES -" | F="KES 4,665,126" | G="KES 1,385,249"
    H  entered values: H=0.01  fmt 0%
[28] C="Prevalence Surveys" | D="KES -" | E="KES 11,950,146" | F="KES -" | G="KES 11,950,146"
    H  entered values: H=0.05  fmt 0%
[29] C="Drug Procurement and Management" | D="KES 16,359,176" | E="KES 8,305,047" | F="KES 2,374,219" | G="KES 26,132,822"
    H  entered values: H=0.11  fmt 0%
[30] C="Training and Distribution" | D:E="KES -" | F="KES 99,465,517" | G="KES 83,872,070"
    H  entered values: H=0.34  fmt 0%
[31] C="Public Mobilization and Community Sensitization" | D:E="KES -" | F="KES 7,313,561" | G="KES 6,616,764"
    H  entered values: H=0.03  fmt 0%
[32] C="Monitoring and Evaluation" | D:E="KES -" | F="KES 49,495,223" | G="KES 35,647,917"
    H  entered values: H=0.14  fmt 0%
[33] C="Program Management and Planning" | D:E="KES -" | F="KES 73,620,162" | G="KES 80,285,160"
    H  entered values: H=0.33  fmt 0%
[34] C="Total" | D="KES 16,359,176.33" | E="KES 20,255,193" | F="KES 236,933,808" | G="KES 245,890,129"
    H  entered values: H=1  fmt 0%
[38] C="II. Assumptions"
[39] C="Approximate # children treated for STH"
    D  entered values: D=6413164  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[40] C="Exchange rate"
    D  entered values: D=108.75  fmt _(* #,##0.00_);_(* \(#,##0.00\);_(* "-"??.00_);_(@_)
[41] C="Approximate # children treated for SCH" | D="-"
```
