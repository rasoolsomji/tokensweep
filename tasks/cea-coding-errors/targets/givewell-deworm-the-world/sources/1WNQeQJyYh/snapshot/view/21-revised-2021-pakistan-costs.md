# Revised 2021 Pakistan costs 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Source:" | C="https://files.givewell.org/files/DWDA%202009/DtWI/DTW%20Update%20to%20Pakistan%202021%20CPC%20analysis.xlsx"
[3] B="KP, Pakistan 2021 Cost per Child Analysis"
[7] D="I. Results"
[8] D="Cost per Child"
[9] D="Expensing Party" | E="Sum Total" | F="Cost per Child, USD"
[10] D="Evidence Action"
    E  =G25   <- as written in E10  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=249411.1979
    F  =E10/$E$31   <- as written in F10  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0.06495243969
[11] D="Government"
    E  =E25   <- as written in E11  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=0
    F  =E11/$E$31   <- as written in F11  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0
[12] D="Partners (IRD/WHO)"
    E  =F25   <- as written in E12  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=1206614.376
    F  =E12/$E$31   <- as written in F12  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0.3142302678
[13] D="Total"
    E  =SUM(E10:E12)   <- as written in E13  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=1456025.574
    F  =E13/$E$31   <- as written in F13  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0.3791827075
[15] D="II. Costs"
[16] D="Cost by Program Area (USD)"
[17] D="Cost Category" | E="Government" | F="Partners (IRD/WHO)" | G="Evidence Action" | H="Total"
[18] D="Policy & Advocacy"
    G  entered values: G=9527.907276  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E18:G18)   <- as written in H18  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=9527.907276
[19] D="Prevalence Surveys"
    G  entered values: G=11624.77459  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E19:G19)   <- as written in H19  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=11624.77459
[20] D="Drug Procurement and Management"
    F:G  entered values: F=121734.4174, G=84.693132  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E20:G20)   <- as written in H20  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=121819.1105
[21] D="Training and Distribution"
    F:G  entered values: F=412795.235, G=74303.1423  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E21:G21)   <- as written in H21  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=487098.3773
[22] D="Public Mobilization and Community Sensitization"
    F:G  entered values: F=21047.5376, G=3788.556768  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E22:G22)   <- as written in H22  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=24836.09437
[23] D="Monitoring and Evaluation"
    F:G  entered values: F=77861.3882, G=21939.17306  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E23:G23)   <- as written in H23  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=99800.56126
[24] D="Program Management and Planning"
    F:G  entered values: F=573175.7983, G=128142.9508  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E24:G24)   <- as written in H24  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=701318.7491
[25] D="Total"
    E:H  =SUM(E18:E24)   <- as written in E25  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=0, F=1206614.376, G=249411.1979, H=1456025.574
[30] D="III. Treatment Reach"
[31] D="Approximate # children treated"
    E  entered values: E=3839905  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[35] B="ICT, Pakistan 2021 Cost per Child Analysis"
[39] D="I. Results"
[40] D="Cost per Child"
[41] D="Expensing Party" | E="Sum Total" | F="Cost per Child, USD"
[42] D="Evidence Action"
    E  =G57   <- as written in E42  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=49288.90866
    F  =E42/$E$31   <- as written in F42  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0.01283597085
[43] D="Government"
    E  =E57   <- as written in E43  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=29152.23954
    F  =E43/$E$31   <- as written in F43  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0.007591916868
[44] D="Partners (IRD/WHO)"
    E  =F57   <- as written in E44  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=181473.9678
    F  =E44/$E$31   <- as written in F44  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0.04726001496
[45] D="Total"
    E  =SUM(E42:E44)   <- as written in E45  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=259915.116
    F  =E45/$E$31   <- as written in F45  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0.06768790268
[47] D="II. Costs"
[48] D="Cost by Program Area (USD)"
[49] D="Cost Category" | E="Government" | F="Partners (IRD/WHO)" | G="Evidence Action" | H="Total"
[50] D="Policy & Advocacy"
    E:G  entered values: E=0, F=3182.5774, G=572.863932  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E50:G50)   <- as written in H50  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=3755.441332
[51] D="Prevalence Surveys"
    E  entered values: E=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  entered values: G=11624.77459  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E51:G51)   <- as written in H51  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=11624.77459
    F  EMPTY (no value, no formula)
[52] D="Drug Procurement and Management"
    E  entered values: E=616.1049843  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  entered values: F=6467.28  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E52:G52)   <- as written in H52  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=7083.384984
    G  EMPTY (no value, no formula)
[53] D="Training and Distribution"
    E:G  entered values: E=17177.00696, F=9556.5284, G=1720.175112  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E53:G53)   <- as written in H53  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=28453.71047
[54] D="Public Mobilization and Community Sensitization"
    E:G  entered values: E=10033.51611, F=20087.971, G=3615.83478  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E54:G54)   <- as written in H54  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=33737.32189
[55] D="Monitoring and Evaluation"
    E:G  entered values: E=1017.558992, F=28606.3526, G=7199.120161  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E55:G55)   <- as written in H55  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=36823.03175
[56] D="Program Management and Planning"
    E:G  entered values: E=308.0524921, F=113573.2584, G=24556.14008  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E56:G56)   <- as written in H56  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=138437.4509
[57] D="Total"
    E:H  =SUM(E50:E56)   <- as written in E57  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=29152.23954, F=181473.9678, G=49288.90866, H=259915.116
[62] D="III. Treatment Reach"
[63] D="Approximate # children treated"
    E  entered values: E=215576  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[66] B="Punjab, Pakistan 2021 Cost per Child Analysis"
[70] D="I. Results"
[71] D="Cost per Child"
[72] D="Expensing Party" | E="Sum Total" | F="Cost per Child, USD"
[73] D="Evidence Action"
    E  =G88   <- as written in E73  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=126791.1658
    F  =E73/$E$31   <- as written in F73  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0.03301934965
[74] D="Government"
    E  =E88   <- as written in E74  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=0
    F  =E74/$E$31   <- as written in F74  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0
[75] D="Partners (IRD/WHO)"
    E  =F88   <- as written in E75  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=578972.3417
    F  =E75/$E$31   <- as written in F75  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0.1507777775
[76] D="Total"
    E  =SUM(E73:E75)   <- as written in E76  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=705763.5075
    F  =E76/$E$31   <- as written in F76  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0.1837971271
[78] D="II. Costs"
[79] D="Cost by Program Area (USD)"
[80] D="Cost Category" | E="Government" | F="Partners (IRD/WHO)" | G="Evidence Action" | H="Total"
[81] D="Policy & Advocacy"
    F:G  entered values: F=8916.9068, G=1605.043224  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E81:G81)   <- as written in H81  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=10521.95002
[82] D="Prevalence Surveys"
    G  entered values: G=11624.77459  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E82:G82)   <- as written in H82  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=11624.77459
[83] D="Drug Procurement and Management"
    F  entered values: F=49268.16  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E83:G83)   <- as written in H83  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=49268.16
[84] D="Training and Distribution"
    F:G  entered values: F=186460.4893, G=33562.88808  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E84:G84)   <- as written in H84  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=220023.3774
[85] D="Public Mobilization and Community Sensitization"
    F:G  entered values: F=49795.04013, G=8963.107224  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E85:G85)   <- as written in H85  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=58758.14736
[86] D="Monitoring and Evaluation"
    F:G  entered values: F=48355.94033, G=15265.66086  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E86:G86)   <- as written in H86  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=63621.6012
[87] D="Program Management and Planning"
    F:G  entered values: F=236175.8051, G=55769.69182  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(E87:G87)   <- as written in H87  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=291945.4969
[88] D="Total"
    E:H  =SUM(E81:E87)   <- as written in E88  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=0, F=578972.3417, G=126791.1658, H=705763.5075
[93] D="III. Treatment Reach"
[94] D="Approximate # children treated"
    E  entered values: E=1607706  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
```
