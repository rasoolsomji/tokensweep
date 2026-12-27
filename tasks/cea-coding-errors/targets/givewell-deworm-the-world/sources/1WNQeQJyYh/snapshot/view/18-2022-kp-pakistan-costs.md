# 2022 KP, Pakistan costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Source:" | C="https://files.givewell.org/files/DWDA%202009/DtWI/DTW%20KP%20CPC%20Model%202022.xlsx"
[3] B="Khyber Pakhtunkhwa 2022 Cost per Child Analysis"
[6] C="I. Results"
[7] C="Cost per Child"
[8] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[9] C="DtWI"
    D  =F24   <- as written in D9  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: D=293424
    E,G  =D9/$D$40   <- as written in E9  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: E=0.05775017123, G=13.1202614
    F  =F35   <- as written in F9  (pattern 3 of 3 in this row)  fmt [$Rs]#,##0
        values: F=66662998.56
[10] C="Government"
    D  =D24   <- as written in D10  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: D=29051
    E,G  =D10/$D$40   <- as written in E10  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: E=0.005717665305, G=1.298996381
    F  =D35   <- as written in F10  (pattern 3 of 3 in this row)  fmt [$Rs]#,##0
        values: F=6600096.69
[11] C="Partners (IRD/WHO)"
    D  =E24   <- as written in D11  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: D=1123974
    E,G  =D11/$D$40   <- as written in E11  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: E=0.2212146619, G=50.25775904
    F  =E35   <- as written in F11  (pattern 3 of 3 in this row)  fmt [$Rs]#,##0
        values: F=255355653.1
[12] C="Total"
    D:G  =SUM(D9:D11)   <- as written in D12  fmt "$"#,##0
        values: D=1446449, E=0.2846824984, F=328618748.3, G=64.67701682
[15] C="Cost by Program Area (USD)"
[16] C="Cost Category" | D="Government" | E="Partners (IRD/WHO)" | F="DtWI" | G="Total" | H="Percentage"
[17] C="Policy & Advocacy"
    D:F  entered values: D=0, E=0, F=0  fmt "$"#,##0
    G  =SUM(D17:F17)   <- as written in G17  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: G=0
    H  =G17/$G$24   <- as written in H17  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0
[18] C="Prevalence Surveys"
    D:F  entered values: D=0, E=0, F=11280  fmt "$"#,##0
    G  =SUM(D18:F18)   <- as written in G18  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: G=11280
    H  =G18/$G$24   <- as written in H18  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.007798408378
[19] C="Drug Procurement and Management"
    D:F  entered values: D=0, E=156654, F=195  fmt "$"#,##0
    G  =SUM(D19:F19)   <- as written in G19  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: G=156849
    H  =G19/$G$24   <- as written in H19  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1084372833
[20] C="Training and Distribution"
    D:F  entered values: D=0, E=400877, F=72158  fmt "$"#,##0
    G  =SUM(D20:F20)   <- as written in G20  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: G=473035
    H  =G20/$G$24   <- as written in H20  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.3270319244
[21] C="Public Mobilization and Community Sensitization"
    D:F  entered values: D=29051, E=52448, F=9441  fmt "$"#,##0
    G  =SUM(D21:F21)   <- as written in G21  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: G=90940
    H  =G21/$G$24   <- as written in H21  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.06287121081
[22] C="Monitoring and Evaluation"
    D:F  entered values: D=0, E=77586, F=26633  fmt "$"#,##0
    G  =SUM(D22:F22)   <- as written in G22  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: G=104219
    H  =G22/$G$24   <- as written in H22  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.07205162436
[23] C="Program Management and Planning"
    D:F  entered values: D=0, E=436409, F=173717  fmt "$"#,##0
    G  =SUM(D23:F23)   <- as written in G23  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: G=610126
    H  =G23/$G$24   <- as written in H23  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.4218095488
[24] C="Total"
    D:G  =SUM(D17:D23)   <- as written in D24  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=29051, E=1123974, F=293424, G=1446449
    H  =G24/$G$24   <- as written in H24  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[26] C="Cost by Program Area (local currency)"
[27] C="Cost Category" | D="Government" | E="Partners (IRD/WHO)" | F="DtWI" | G="Total" | H="Percentage"
[28] C="Policy & Advocacy"
    D:F  =D17*$D$41   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$Rs]#,##0
        values: D=0, E=0, F=0
    G  =SUM(D28:F28)   <- as written in G28  (pattern 2 of 3 in this row)  fmt [$Rs]#,##0
        values: G=0
    H  =G28/$G$35   <- as written in H28  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0
[29] C="Prevalence Surveys"
    D:F  =D18*$D$41   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$Rs]#,##0
        values: D=0, E=0, F=2562703.2
    G  =SUM(D29:F29)   <- as written in G29  (pattern 2 of 3 in this row)  fmt [$Rs]#,##0
        values: G=2562703.2
    H  =G29/$G$35   <- as written in H29  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.007798408378
[30] C="Drug Procurement and Management"
    D:F  =D19*$D$41   <- as written in D30  (pattern 1 of 3 in this row)  fmt [$Rs]#,##0
        values: D=0, E=35590222.26, F=44302.05
    G  =SUM(D30:F30)   <- as written in G30  (pattern 2 of 3 in this row)  fmt [$Rs]#,##0
        values: G=35634524.31
    H  =G30/$G$35   <- as written in H30  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1084372833
[31] C="Training and Distribution"
    D:F  =D20*$D$41   <- as written in D31  (pattern 1 of 3 in this row)  fmt [$Rs]#,##0
        values: D=0, E=91075245.63, F=16393576.02
    G  =SUM(D31:F31)   <- as written in G31  (pattern 2 of 3 in this row)  fmt [$Rs]#,##0
        values: G=107468821.7
    H  =G31/$G$35   <- as written in H31  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.3270319244
[32] C="Public Mobilization and Community Sensitization"
    D:F  =D21*$D$41   <- as written in D32  (pattern 1 of 3 in this row)  fmt [$Rs]#,##0
        values: D=6600096.69, E=11915661.12, F=2144900.79
    G  =SUM(D32:F32)   <- as written in G32  (pattern 2 of 3 in this row)  fmt [$Rs]#,##0
        values: G=20660658.6
    H  =G32/$G$35   <- as written in H32  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.06287121081
[33] C="Monitoring and Evaluation"
    D:F  =D22*$D$41   <- as written in D33  (pattern 1 of 3 in this row)  fmt [$Rs]#,##0
        values: D=0, E=17626763.34, F=6050751.27
    G  =SUM(D33:F33)   <- as written in G33  (pattern 2 of 3 in this row)  fmt [$Rs]#,##0
        values: G=23677514.61
    H  =G33/$G$35   <- as written in H33  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.07205162436
[34] C="Program Management and Planning"
    D:F  =D23*$D$41   <- as written in D34  (pattern 1 of 3 in this row)  fmt [$Rs]#,##0
        values: D=0, E=99147760.71, F=39466765.23
    G  =SUM(D34:F34)   <- as written in G34  (pattern 2 of 3 in this row)  fmt [$Rs]#,##0
        values: G=138614525.9
    H  =G34/$G$35   <- as written in H34  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.4218095488
[35] C="Total"
    D:G  =SUM(D28:D34)   <- as written in D35  (pattern 1 of 2 in this row)  fmt [$Rs]#,##0
        values: D=6600096.69, E=255355653.1, F=66662998.56, G=328618748.3
    H  =G35/$G$35   <- as written in H35  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[39] C="II. Assumptions"
[40] C="Approximate # children treated"
    D  entered values: D=5080920  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[41] C="Exchange rate"
    D  entered values: D=227.19
```
