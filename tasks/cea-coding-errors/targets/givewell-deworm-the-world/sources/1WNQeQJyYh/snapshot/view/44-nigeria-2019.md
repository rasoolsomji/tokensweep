# Nigeria 2019

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="http://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Nigeria_cost_per_child_model_2019.xlsx"
[2] A="Nigeria 2018 Cost per Child"
[5] C="I. Results"
[6] C="Cost per Child"
[7] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[8] C="DtWI"
    D  =E22   <- as written in D8  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=2058224.799
    E,G  =D8/$D$38   <- as written in E8  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.3775998061, G=135.6791623
    F  =E33   <- as written in F8  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=739561334.8
[9] C="Partners"
    D  =D22   <- as written in D9  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=386848.612
    E,G  =D9/$D$38   <- as written in E9  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.07097084873, G=25.50124537
    F  =D33   <- as written in F9  (pattern 3 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=139002443.3
[10] C="Total"
    D:G  =SUM(D8:D9)   <- as written in D10  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=2445073.411, E=0.4485706548, F=878563778.1, G=161.1804077
[13] C="Cost by Program Area (USD)"
[14] C="Cost Category" | D="Partners (WHO/RTI)" | E="DtWI" | F="Total" | G="Percentage"
[15] C="Policy & Advocacy"
    D:E  =SUM('Rivers, Nigeria July 2019'!D15,'Rivers, Nigeria November 2019'!D15,'Oyo, Nigeria July 2019'!D15,'Oyo, Nigeria November 2019'!D15,'Ogun, Nigeria July 2019'!D15,'Ogun, Nigeria Nov 2019'!D15,'CRS, Nigeria 2019'!D15)   <- as written in D15  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=0, E=119920.5705
    F  =SUM(D15:E15)   <- as written in F15  (pattern 2 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=119920.5705
    G  =F15/$F$22   <- as written in G15  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.0490457955
[16] C="Prevalence Surveys"
    D:E  =SUM('Rivers, Nigeria July 2019'!D16,'Rivers, Nigeria November 2019'!D16,'Oyo, Nigeria July 2019'!D16,'Oyo, Nigeria November 2019'!D16,'Ogun, Nigeria July 2019'!D16,'Ogun, Nigeria Nov 2019'!D16,'CRS, Nigeria 2019'!D16)   <- as written in D16  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=66286.78197, E=75432.79
    F  =SUM(D16:E16)   <- as written in F16  (pattern 2 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=141719.572
    G  =F16/$F$22   <- as written in G16  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.05796127483
[17] C="Drug Procurement and Management"
    D:E  =SUM('Rivers, Nigeria July 2019'!D17,'Rivers, Nigeria November 2019'!D17,'Oyo, Nigeria July 2019'!D17,'Oyo, Nigeria November 2019'!D17,'Ogun, Nigeria July 2019'!D17,'Ogun, Nigeria Nov 2019'!D17,'CRS, Nigeria 2019'!D17)   <- as written in D17  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=320561.83, E=45524.62055
    F  =SUM(D17:E17)   <- as written in F17  (pattern 2 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=366086.4505
    G  =F17/$F$22   <- as written in G17  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1497241142
[18] C="Training and Distribution"
    D:E  =SUM('Rivers, Nigeria July 2019'!D18,'Rivers, Nigeria November 2019'!D18,'Oyo, Nigeria July 2019'!D18,'Oyo, Nigeria November 2019'!D18,'Ogun, Nigeria July 2019'!D18,'Ogun, Nigeria Nov 2019'!D18,'CRS, Nigeria 2019'!D18)   <- as written in D18  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=0, E=539946.2258
    F  =SUM(D18:E18)   <- as written in F18  (pattern 2 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=539946.2258
    G  =F18/$F$22   <- as written in G18  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2208302717
[19] C="Public Mobilization and Community Sensitization"
    D:E  =SUM('Rivers, Nigeria July 2019'!D19,'Rivers, Nigeria November 2019'!D19,'Oyo, Nigeria July 2019'!D19,'Oyo, Nigeria November 2019'!D19,'Ogun, Nigeria July 2019'!D19,'Ogun, Nigeria Nov 2019'!D19,'CRS, Nigeria 2019'!D19)   <- as written in D19  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=0, E=49963.38774
    F  =SUM(D19:E19)   <- as written in F19  (pattern 2 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=49963.38774
    G  =F19/$F$22   <- as written in G19  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.02043430987
[20] C="Monitoring and Evaluation"
    D:E  =SUM('Rivers, Nigeria July 2019'!D20,'Rivers, Nigeria November 2019'!D20,'Oyo, Nigeria July 2019'!D20,'Oyo, Nigeria November 2019'!D20,'Ogun, Nigeria July 2019'!D20,'Ogun, Nigeria Nov 2019'!D20,'CRS, Nigeria 2019'!D20)   <- as written in D20  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=0, E=435308.0606
    F  =SUM(D20:E20)   <- as written in F20  (pattern 2 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=435308.0606
    G  =F20/$F$22   <- as written in G20  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1780347611
[21] C="Program Management and Planning"
    D:E  =SUM('Rivers, Nigeria July 2019'!D21,'Rivers, Nigeria November 2019'!D21,'Oyo, Nigeria July 2019'!D21,'Oyo, Nigeria November 2019'!D21,'Ogun, Nigeria July 2019'!D21,'Ogun, Nigeria Nov 2019'!D21,'CRS, Nigeria 2019'!D21)   <- as written in D21  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=0, E=792129.1439
    F  =SUM(D21:E21)   <- as written in F21  (pattern 2 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=792129.1439
    G  =F21/$F$22   <- as written in G21  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3239694728
[22] C="Total"
    D:F  =SUM(D15:D21)   <- as written in D22  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=386848.612, E=2058224.799, F=2445073.411
    G  =F22/$F$22   <- as written in G22  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[24] C="Cost by Program Area (local currency)"
[25] C="Cost Category" | D="Partners" | E="DtWI" | F="Total" | G="Percentage"
[26] C="Policy & Advocacy"
    D:E  =D15*$D$39   <- as written in D26  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=43089859.39
    F  =SUM(D26:E26)   <- as written in F26  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=43089859.39
    G  =F26/$F$33   <- as written in G26  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.0490457955
[27] C="Prevalence Surveys"
    D:E  =D16*$D$39   <- as written in D27  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=23818166.5, E=27104510.1
    F  =SUM(D27:E27)   <- as written in F27  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=50922676.6
    G  =F27/$F$33   <- as written in G27  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.05796127483
[28] C="Drug Procurement and Management"
    D:E  =D17*$D$39   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=115184276.8, E=16357906.66
    F  =SUM(D28:E28)   <- as written in F28  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=131542183.4
    G  =F28/$F$33   <- as written in G28  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1497241142
[29] C="Training and Distribution"
    D:E  =D18*$D$39   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=194013477.8
    F  =SUM(D29:E29)   <- as written in F29  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=194013477.8
    G  =F29/$F$33   <- as written in G29  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2208302717
[30] C="Public Mobilization and Community Sensitization"
    D:E  =D19*$D$39   <- as written in D30  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=17952844.48
    F  =SUM(D30:E30)   <- as written in F30  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=17952844.48
    G  =F30/$F$33   <- as written in G30  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.02043430987
[31] C="Monitoring and Evaluation"
    D:E  =D20*$D$39   <- as written in D31  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=156414892.3
    F  =SUM(D31:E31)   <- as written in F31  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=156414892.3
    G  =F31/$F$33   <- as written in G31  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1780347611
[32] C="Program Management and Planning"
    D:E  =D21*$D$39   <- as written in D32  (pattern 1 of 3 in this row)  fmt [$NGN]\ #,##0
        values: D=0, E=284627844
    F  =SUM(D32:E32)   <- as written in F32  (pattern 2 of 3 in this row)  fmt [$NGN]\ #,##0
        values: F=284627844
    G  =F32/$F$33   <- as written in G32  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3239694728
[33] C="Total"
    D:F  =SUM(D26:D32)   <- as written in D33  (pattern 1 of 2 in this row)  fmt [$NGN]\ #,##0
        values: D=139002443.3, E=739561334.8, F=878563778.1
    G  =F33/$F$33   <- as written in G33  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[37] C="II. Assumptions"
[38] C="Approximate # children treated"
    D  =SUM('Rivers, Nigeria July 2019'!D38,'Rivers, Nigeria November 2019'!D38,'Oyo, Nigeria July 2019'!D38,'Oyo, Nigeria November 2019'!D38,'Ogun, Nigeria July 2019'!D38,'Ogun, Nigeria Nov 2019'!D38,'CRS, Nigeria 2019'!D38)   <- as written in D38  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=5450810
[39] C="Exchange rate"
    D  entered values: D=359.32  fmt 0.00
```
