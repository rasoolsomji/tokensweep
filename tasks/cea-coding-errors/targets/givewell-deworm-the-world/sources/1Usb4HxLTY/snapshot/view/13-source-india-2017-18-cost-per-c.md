# Source India 2017-18 cost per c

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Original sources:" | B="files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Bihar_cost_per_child_model_2018.xlsx, files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Chhattisgarh_cost_per_child_model_2018.xlsx, files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Jharkhand_cost_per_child_model_2018.xlsx, files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Karnataka_cost_per_child_model_2018.xls…"
[2] A="Bihar 2018 Cost per Child"
[3] A="Feb NDD Round 6: November 2017- April 2018"
[5] C="I. Results"
[6] C="Cost per Child"
[7] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[8] C="DtWI"
    D  =E22   <- as written in D8  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=291268.1379
    E,G  =D8/$D$37   <- as written in E8  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.006387771689, G=0.4296804892
    F  =E33   <- as written in F8  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0.00
        values: F=19592471.69
[9] C="Government"
    D  =D22   <- as written in D9  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=859241.1747
    E,G  =D9/$D$37   <- as written in E9  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.01884393017, G=1.267557691
    F  =D33   <- as written in F9  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0.00
        values: F=57797802.78
[10] C="Total"
    D:G  =SUM(D8:D9)   <- as written in D10  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=1150509.313, E=0.02523170185, F=77390274.47, G=1.69723818
[13] C="Cost by Program Area (USD)"
[14] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[15] C="Policy & Advocacy"
    D:E  entered values: D=3905.711792, E=3899.615515  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D15:E15)   <- as written in F15  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=7805.327308
    G  =F15/$F$22   <- as written in G15  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.006784236531
[16] C="Prevalence Surveys"
    D:E  entered values: D=0, E=60000  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D16:E16)   <- as written in F16  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=60000
    G  =F16/$F$22   <- as written in G16  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.05215081646
[17] C="Drug Procurement and Management"
    D:E  entered values: D=628971.782, E=16214.26678  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D17:E17)   <- as written in F17  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=645186.0488
    G  =F17/$F$22   <- as written in G17  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.5607829869
[18] C="Training and Distribution"
    D:E  entered values: D=73841.90551, E=19323.38336  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D18:E18)   <- as written in F18  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=93165.28887
    G  =F18/$F$22   <- as written in G18  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.08097743134
[19] C="Public Mobilization and Community Sensitization"
    D:E  entered values: D=147730.6697, E=6565.277581  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D19:E19)   <- as written in F19  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=154295.9473
    G  =F19/$F$22   <- as written in G19  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1341109938
[20] C="Monitoring and Evaluation"
    D:E  entered values: D=4791.105772, E=60697.66196  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D20:E20)   <- as written in F20  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=65488.76773
    G  =F20/$F$22   <- as written in G20  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.0569215451
[21] C="Program Management and Planning"
    D:E  entered values: D=0, E=124567.9327  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D21:E21)   <- as written in F21  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=124567.9327
    G  =F21/$F$22   <- as written in G21  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1082719899
[22] C="Total"
    D:F  =SUM(D15:D21)   <- as written in D22  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=859241.1747, E=291268.1379, F=1150509.313
    G  =F22/$F$22   <- as written in G22  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[24] C="Cost by Program Area (local currency)"
[25] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[26] C="Policy & Advocacy"
    D:E  =D15*$D$38   <- as written in D26  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=262722, E=262311.9272
    F  =SUM(D26:E26)   <- as written in F26  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=525033.9272
    G  =F26/$F$33   <- as written in G26  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.006784236531
[27] C="Prevalence Surveys"
    D:E  =D16*$D$38   <- as written in D27  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=4035966
    F  =SUM(D27:E27)   <- as written in F27  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=4035966
    G  =F27/$F$33   <- as written in G27  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.05215081646
[28] C="Drug Procurement and Management"
    D:E  =D17*$D$38   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=42308478.78, E=1090670.491
    F  =SUM(D28:E28)   <- as written in F28  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=43399149.27
    G  =F28/$F$33   <- as written in G28  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.5607829869
[29] C="Training and Distribution"
    D:E  =D18*$D$38   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=4967057, E=1299808.637
    F  =SUM(D29:E29)   <- as written in F29  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=6266865.637
    G  =F29/$F$33   <- as written in G29  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.08097743134
[30] C="Public Mobilization and Community Sensitization"
    D:E  =D19*$D$38   <- as written in D30  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=9937266, E=441620.6183
    F  =SUM(D30:E30)   <- as written in F30  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=10378886.62
    G  =F30/$F$33   <- as written in G30  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1341109938
[31] C="Monitoring and Evaluation"
    D:E  =D20*$D$38   <- as written in D31  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=322279, E=4082894.999
    F  =SUM(D31:E31)   <- as written in F31  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=4405173.999
    G  =F31/$F$33   <- as written in G31  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.0569215451
[32] C="Program Management and Planning"
    D:E  =D21*$D$38   <- as written in D32  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=8379199.018
    F  =SUM(D32:E32)   <- as written in F32  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=8379199.018
    G  =F32/$F$33   <- as written in G32  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1082719899
[33] C="Total"
    D:F  =SUM(D26:D32)   <- as written in D33  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=57797802.78, E=19592471.69, F=77390274.47
    G  =F33/$F$33   <- as written in G33  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[36] C="II. Assumptions"
[37] C="Approximate # children treated"
    D  entered values: D=45597769  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[38] C="Exchange rate"
    D  entered values: D=67.2661  fmt 0.00
[42] C="Weighted Average Bihar"
[43] D="# of Children Dewormed" | E="Cost per Child"
[44] C="Feb Round"
    D  =D37   <- as written in D44  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=45597769
    E  =E10   <- as written in E44  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.02523170185
[45] C="Aug Round"
    D  =D90   <- as written in D45  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=17463905
    E  =E62   <- as written in E45  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.03702140906
[46] C="Weighted average cost per child (Feb & Aug)"
    D  =SUMPRODUCT(D44:D45,E44:E45)/(SUM(D44:D45))   <- as written in D46  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=0.02849666952
[54] A="Bihar 2018 Cost per Child"
[55] A="Aug NDD Round 7: May 2018- October 2018"
[57] C="I. Results"
[58] C="Cost per Child"
[59] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[60] C="DtWI"
    D  =E74   <- as written in D60  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=309475.2906
    E,G  =D60/$D$90   <- as written in E60  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.01772085285, G=1.19201266
    F  =E85   <- as written in F60  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=20817195.85
[61] C="Government"
    D  =D74   <- as written in D61  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=337063.0802
    E,G  =D61/$D$90   <- as written in E61  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.01930055621, G=1.298273144
    F  =D85   <- as written in F61  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=22672918.86
[62] C="Total"
    D:G  =SUM(D60:D61)   <- as written in D62  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=646538.3708, E=0.03702140906, F=43490114.7, G=2.490285804
[65] C="Cost by Program Area (USD)"
[66] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[67] C="Policy & Advocacy"
    D:E  entered values: D=4450.042443, E=4262.421512  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D67:E67)   <- as written in F67  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=8712.463956
    G  =F67/$F$74   <- as written in G67  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.0134755559
[68] C="Prevalence Surveys"
    D:E  entered values: D=0, E=60121.30703  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D68:E68)   <- as written in F68  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=60121.30703
    G  =F68/$F$74   <- as written in G68  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.09298954207
[69] C="Drug Procurement and Management"
    D:E  entered values: D=241331.9961, E=8206.260859  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D69:E69)   <- as written in F69  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=249538.2569
    G  =F69/$F$74   <- as written in G69  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.3859604753
[70] C="Training and Distribution"
    D:E  entered values: D=21150.3146, E=9917.789358  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D70:E70)   <- as written in F70  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=31068.10396
    G  =F70/$F$74   <- as written in G70  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.04805299324
[71] C="Public Mobilization and Community Sensitization"
    D:E  entered values: D=68101.4731, E=2725.542797  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D71:E71)   <- as written in F71  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=70827.0159
    G  =F71/$F$74   <- as written in G71  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1095480471
[72] C="Monitoring and Evaluation"
    D:E  entered values: D=2029.253963, E=76847.74133  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D72:E72)   <- as written in F72  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=78876.9953
    G  =F72/$F$74   <- as written in G72  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1219989391
[73] C="Program Management and Planning"
    D:E  entered values: D=0, E=147394.2277  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D73:E73)   <- as written in F73  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=147394.2277
    G  =F73/$F$74   <- as written in G73  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2279744473
[74] C="Total"
    D:F  =SUM(D67:D73)   <- as written in D74  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=337063.0802, E=309475.2906, F=646538.3708
    G  =F74/$F$74   <- as written in G74  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[76] C="Cost by Program Area (local currency)"
[77] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[78] C="Policy & Advocacy"
    D:E  =D67*$D$91   <- as written in D78  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=299337, E=286716.4717
    F  =SUM(D78:E78)   <- as written in F78  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=586053.4717
    G  =F78/$F$85   <- as written in G78  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.0134755559
[79] C="Prevalence Surveys"
    D:E  =D68*$D$91   <- as written in D79  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=4044125.851
    F  =SUM(D79:E79)   <- as written in F79  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=4044125.851
    G  =F79/$F$85   <- as written in G79  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.09298954207
[80] C="Drug Procurement and Management"
    D:E  =D69*$D$91   <- as written in D80  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=16233462.18, E=552003.1635
    F  =SUM(D80:E80)   <- as written in F80  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=16785465.34
    G  =F80/$F$85   <- as written in G80  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3859604753
[81] C="Training and Distribution"
    D:E  =D70*$D$91   <- as written in D81  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=1422699.177, E=667131.0108
    F  =SUM(D81:E81)   <- as written in F81  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=2089830.188
    G  =F81/$F$85   <- as written in G81  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.04805299324
[82] C="Public Mobilization and Community Sensitization"
    D:E  =D71*$D$91   <- as written in D82  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=4580920.5, E=183336.6344
    F  =SUM(D82:E82)   <- as written in F82  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=4764257.134
    G  =F82/$F$85   <- as written in G82  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1095480471
[83] C="Monitoring and Evaluation"
    D:E  =D72*$D$91   <- as written in D83  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=136500, E=5169247.853
    F  =SUM(D83:E83)   <- as written in F83  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=5305747.853
    G  =F83/$F$85   <- as written in G83  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1219989391
[84] C="Program Management and Planning"
    D:E  =D73*$D$91   <- as written in D84  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=9914634.861
    F  =SUM(D84:E84)   <- as written in F84  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=9914634.861
    G  =F84/$F$85   <- as written in G84  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2279744473
[85] C="Total"
    D:F  =SUM(D78:D84)   <- as written in D85  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=22672918.86, E=20817195.85, F=43490114.7
    G  =F85/$F$85   <- as written in G85  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[89] C="II. Assumptions"
[90] C="Approximate # children treated"
    D  entered values: D=17463905  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[91] C="Exchange rate"
    D  entered values: D=67.2661  fmt 0.00
[98] A="Chhattisgarh 2018 Cost per Child"
[99] A="Feb NDD: November 2017-April 2018"
[101] C="I. Results"
[102] C="Cost per Child"
[103] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[104] C="DtWI"
    D  =E118   <- as written in D104  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=316500.0688
    E,G  =D104/$D$134   <- as written in E104  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.03338002692, G=2.245344229
    F  =E129   <- as written in F104  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=21289725.28
[105] C="Government"
    D  =D118   <- as written in D105  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=300437.2039
    E,G  =D105/$D$134   <- as written in E105  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.03168593925, G=2.131389558
    F  =D129   <- as written in F105  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=20209239
[106] C="Total"
    D:G  =SUM(D104:D105)   <- as written in D106  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=616937.2727, E=0.06506596617, F=41498964.28, G=4.376733787
[109] C="Cost by Program Area (USD)"
[110] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[111] C="Policy & Advocacy"
    D:E  entered values: D=101.1653716, E=2856.444904  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D111:E111)   <- as written in F111  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=2957.610276
    G  =F111/$F$118   <- as written in G111  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.004794021056
[112] C="Prevalence Surveys"
    D:E  entered values: D=0, E=69930.84377  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D112:E112)   <- as written in F112  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=69930.84377
    G  =F112/$F$118   <- as written in G112  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1133516272
[113] C="Drug Procurement and Management"
    D:E  entered values: D=128445.086, E=15338.24639  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D113:E113)   <- as written in F113  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=143783.3324
    G  =F113/$F$118   <- as written in G113  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2330598892
[114] C="Training and Distribution"
    D:E  entered values: D=74706.1447, E=20396.44771  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D114:E114)   <- as written in F114  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=95102.59241
    G  =F114/$F$118   <- as written in G114  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1541527747
[115] C="Public Mobilization and Community Sensitization"
    D:E  entered values: D=95930.50586, E=7429.166487  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D115:E115)   <- as written in F115  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=103359.6723
    G  =F115/$F$118   <- as written in G115  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1675367609
[116] C="Monitoring and Evaluation"
    D:E  entered values: D=1254.301944, E=73768.2227  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D116:E116)   <- as written in F116  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=75022.52465
    G  =F116/$F$118   <- as written in G116  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1216047854
[117] C="Program Management and Planning"
    D:E  entered values: D=0, E=126780.6969  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D117:E117)   <- as written in F117  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=126780.6969
    G  =F117/$F$118   <- as written in G117  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2055001416
[118] C="Total"
    D:F  =SUM(D111:D117)   <- as written in D118  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=300437.2039, E=316500.0688, F=616937.2727
    G  =F118/$F$118   <- as written in G118  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[120] C="Cost by Program Area (local currency)"
[121] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[122] C="Policy & Advocacy"
    D:E  =D111*$D$135   <- as written in D122  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=6805, E=192141.9086
    F  =SUM(D122:E122)   <- as written in F122  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=198946.9086
    G  =F122/$F$129   <- as written in G122  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.004794021056
[123] C="Prevalence Surveys"
    D:E  =D112*$D$135   <- as written in D123  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=4703975.13
    F  =SUM(D123:E123)   <- as written in F123  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=4703975.13
    G  =F123/$F$129   <- as written in G123  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1133516272
[124] C="Drug Procurement and Management"
    D:E  =D113*$D$135   <- as written in D124  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=8640000, E=1031744.015
    F  =SUM(D124:E124)   <- as written in F124  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=9671744.015
    G  =F124/$F$129   <- as written in G124  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2330598892
[125] C="Training and Distribution"
    D:E  =D114*$D$135   <- as written in D125  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=5025191, E=1371989.491
    F  =SUM(D125:E125)   <- as written in F125  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=6397180.491
    G  =F125/$F$129   <- as written in G125  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1541527747
[126] C="Public Mobilization and Community Sensitization"
    D:E  =D115*$D$135   <- as written in D126  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=6452871, E=499731.0558
    F  =SUM(D126:E126)   <- as written in F126  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=6952602.056
    G  =F126/$F$129   <- as written in G126  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1675367609
[127] C="Monitoring and Evaluation"
    D:E  =D116*$D$135   <- as written in D127  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=84372, E=4962100.645
    F  =SUM(D127:E127)   <- as written in F127  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=5046472.645
    G  =F127/$F$129   <- as written in G127  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1216047854
[128] C="Program Management and Planning"
    D:E  =D117*$D$135   <- as written in D128  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=8528043.034
    F  =SUM(D128:E128)   <- as written in F128  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=8528043.034
    G  =F128/$F$129   <- as written in G128  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2055001416
[129] C="Total"
    D:F  =SUM(D122:D128)   <- as written in D129  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=20209239, E=21289725.28, F=41498964.28
    G  =F129/$F$129   <- as written in G129  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[133] C="II. Assumptions"
[134] C="Approximate # children treated"
    D  entered values: D=9481720  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[135] C="Exchange rate"
    D  entered values: D=67.2661  fmt 0
[139] C="Weighted Average Chhattisgarh"
[140] D="# of Children Dewormed" | E="Cost per Child"
[141] C="Feb Round"
    D  =D134   <- as written in D141  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=9481720
    E  =E106   <- as written in E141  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.06506596617
[142] C="Aug Round"
    D  =D185   <- as written in D142  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=9342416
    E  =E158   <- as written in E142  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.06275459346
[143] C="Weighted average cost per child (Feb & Aug)"
    D  =SUMPRODUCT(D141:D142,E141:E142)/(SUM(D141:D142))   <- as written in D143  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=0.06391883222
[150] A="Chhattisgarh 2018 Cost per Child"
[151] A="Aug NDD: May 2018-October 2018"
[153] C="I. Results"
[154] C="Cost per Child"
[155] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[156] C="DtWI"
    D  =E170   <- as written in D156  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=315813.3099
    E,G  =D156/$D$185   <- as written in E156  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.03380424399, G=2.273879657
    F  =E181   <- as written in F156  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=21243529.69
[157] C="Government"
    D  =D170   <- as written in D157  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=270466.2081
    E,G  =D157/$D$185   <- as written in E157  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.02895034947, G=1.947377102
    F  =D181   <- as written in F157  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=18193207
[158] C="Total"
    D:G  =SUM(D156:D157)   <- as written in D158  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=586279.518, E=0.06275459346, F=39436736.69, G=4.221256759
[161] C="Cost by Program Area (USD)"
[162] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[163] C="Policy & Advocacy"
    D:E  entered values: D=37.76047667, E=4188.139729  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D163:E163)   <- as written in F163  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=4225.900206
    G  =F163/$F$170   <- as written in G163  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.007207995634
[164] C="Prevalence Surveys"
    D:E  entered values: D=0, E=70082.47756  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D164:E164)   <- as written in F164  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=70082.47756
    G  =F164/$F$170   <- as written in G164  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.119537653
[165] C="Drug Procurement and Management"
    D:E  entered values: D=139148.8432, E=12922.08596  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D165:E165)   <- as written in F165  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=152070.9291
    G  =F165/$F$170   <- as written in G165  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2593829811
[166] C="Training and Distribution"
    D:E  entered values: D=21553.02597, E=13911.62018  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D166:E166)   <- as written in F166  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=35464.64614
    G  =F166/$F$170   <- as written in G166  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.06049102016
[167] C="Public Mobilization and Community Sensitization"
    D:E  entered values: D=109359.3801, E=2077.198459  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D167:E167)   <- as written in F167  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=111436.5786
    G  =F167/$F$170   <- as written in G167  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1900741458
[168] C="Monitoring and Evaluation"
    D:E  entered values: D=367.1983362, E=55565.99362  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D168:E168)   <- as written in F168  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=55933.19195
    G  =F168/$F$170   <- as written in G168  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.09540362615
[169] C="Program Management and Planning"
    D:E  entered values: D=0, E=157065.7944  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D169:E169)   <- as written in F169  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=157065.7944
    G  =F169/$F$170   <- as written in G169  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2679025782
[170] C="Total"
    D:F  =SUM(D163:D169)   <- as written in D170  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=270466.2081, E=315813.3099, F=586279.518
    G  =F170/$F$170   <- as written in G170  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[172] C="Cost by Program Area (local currency)"
[173] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[174] C="Policy & Advocacy"
    D:E  =D163*$D$186   <- as written in D174  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=2540, E=281719.8259
    F  =SUM(D174:E174)   <- as written in F174  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=284259.8259
    G  =F174/$F$181   <- as written in G174  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.007207995634
[175] C="Prevalence Surveys"
    D:E  =D164*$D$186   <- as written in D175  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=4714174.944
    F  =SUM(D175:E175)   <- as written in F175  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=4714174.944
    G  =F175/$F$181   <- as written in G175  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.119537653
[176] C="Drug Procurement and Management"
    D:E  =D165*$D$186   <- as written in D176  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=9360000, E=869218.3261
    F  =SUM(D176:E176)   <- as written in F176  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=10229218.33
    G  =F176/$F$181   <- as written in G176  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2593829811
[177] C="Training and Distribution"
    D:E  =D166*$D$186   <- as written in D177  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=1449788, E=935780.4339
    F  =SUM(D177:E177)   <- as written in F177  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=2385568.434
    G  =F177/$F$181   <- as written in G177  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.06049102016
[178] C="Public Mobilization and Community Sensitization"
    D:E  =D167*$D$186   <- as written in D178  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=7356179, E=139725.0392
    F  =SUM(D178:E178)   <- as written in F178  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=7495904.039
    G  =F178/$F$181   <- as written in G178  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1900741458
[179] C="Monitoring and Evaluation"
    D:E  =D168*$D$186   <- as written in D179  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=24700, E=3737707.683
    F  =SUM(D179:E179)   <- as written in F179  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=3762407.683
    G  =F179/$F$181   <- as written in G179  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.09540362615
[180] C="Program Management and Planning"
    D:E  =D169*$D$186   <- as written in D180  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=10565203.43
    F  =SUM(D180:E180)   <- as written in F180  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=10565203.43
    G  =F180/$F$181   <- as written in G180  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2679025782
[181] C="Total"
    D:F  =SUM(D174:D180)   <- as written in D181  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=18193207, E=21243529.69, F=39436736.69
    G  =F181/$F$181   <- as written in G181  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[184] C="II. Assumptions"
[185] C="Approximate # children treated"
    D  entered values: D=9342416  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[186] C="Exchange rate"
    D  entered values: D=67.2661  fmt 0.00
[192] A="Jharkhand 2018 Cost per Child"
[193] A="Feb NDD Round: November 2017-April 2018"
[195] C="I. Results"
[196] C="Cost per Child"
[197] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[198] C="DtWI"
    D  =E212   <- as written in D198  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=219787.7224
    E,G  =D198/$D$227   <- as written in E198  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.02684472493, G=1.805739951
    F  =E223   <- as written in F198  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=14784262.91
[199] C="Government"
    D  =D212   <- as written in D199  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=292488.9017
    E,G  =D199/$D$227   <- as written in E199  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.03572439818, G=2.403040941
    F  =D223   <- as written in F199  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=19674587.71
[200] C="Total"
    D:G  =SUM(D198:D199)   <- as written in D200  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=512276.6241, E=0.06256912311, F=34458850.62, G=4.208780892
[203] C="Cost by Program Area (USD)"
[204] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[205] C="Policy & Advocacy"
    D:E  entered values: D=460.8562114, E=3043.760828  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D205:E205)   <- as written in F205  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=3504.617039
    G  =F205/$F$212   <- as written in G205  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.006841258949
[206] C="Prevalence Surveys"
    D:E  entered values: D=0, E=13235.45237  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D206:E206)   <- as written in F206  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=13235.45237
    G  =F206/$F$212   <- as written in G206  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.02583653391
[207] C="Drug Procurement and Management"
    D:E  entered values: D=105090.6416, E=9883.113673  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D207:E207)   <- as written in F207  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=114973.7553
    G  =F207/$F$212   <- as written in G207  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2244368568
[208] C="Training and Distribution"
    D:E  entered values: D=14370.28459, E=13533.00614  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D208:E208)   <- as written in F208  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=27903.29073
    G  =F208/$F$212   <- as written in G208  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.05446918602
[209] C="Public Mobilization and Community Sensitization"
    D:E  entered values: D=164729.1266, E=5142.017927  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D209:E209)   <- as written in F209  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=169871.1445
    G  =F209/$F$212   <- as written in G209  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.3316004215
[210] C="Monitoring and Evaluation"
    D:E  entered values: D=7837.992689, E=67763.63461  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D210:E210)   <- as written in F210  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=75601.6273
    G  =F210/$F$212   <- as written in G210  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1475796938
[211] C="Program Management and Planning"
    D:E  entered values: D=0, E=107186.7368  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D211:E211)   <- as written in F211  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=107186.7368
    G  =F211/$F$212   <- as written in G211  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.209236049
[212] C="Total"
    D:F  =SUM(D205:D211)   <- as written in D212  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=292488.9017, E=219787.7224, F=512276.6241
    G  =F212/$F$212   <- as written in G212  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[214] C="Cost by Program Area (local currency)"
[215] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[216] C="Policy & Advocacy"
    D:E  =D205*$D$228   <- as written in D216  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=31000, E=204741.9202
    F  =SUM(D216:E216)   <- as written in F216  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=235741.9202
    G  =F216/$F$223   <- as written in G216  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.006841258949
[217] C="Prevalence Surveys"
    D:E  =D206*$D$228   <- as written in D217  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=890297.2627
    F  =SUM(D217:E217)   <- as written in F217  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=890297.2627
    G  =F217/$F$223   <- as written in G217  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.02583653391
[218] C="Drug Procurement and Management"
    D:E  =D207*$D$228   <- as written in D218  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=7069037.61, E=664798.5126
    F  =SUM(D218:E218)   <- as written in F218  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=7733836.123
    G  =F218/$F$223   <- as written in G218  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2244368568
[219] C="Training and Distribution"
    D:E  =D208*$D$228   <- as written in D219  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=966633, E=910312.5446
    F  =SUM(D219:E219)   <- as written in F219  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=1876945.545
    G  =F219/$F$223   <- as written in G219  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.05446918602
[220] C="Public Mobilization and Community Sensitization"
    D:E  =D209*$D$228   <- as written in D220  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=11080685.9, E=345883.492
    F  =SUM(D220:E220)   <- as written in F220  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=11426569.39
    G  =F220/$F$223   <- as written in G220  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3316004215
[221] C="Monitoring and Evaluation"
    D:E  =D210*$D$228   <- as written in D221  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=527231.2, E=4558195.422
    F  =SUM(D221:E221)   <- as written in F221  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=5085426.622
    G  =F221/$F$223   <- as written in G221  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1475796938
[222] C="Program Management and Planning"
    D:E  =D211*$D$228   <- as written in D222  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=7210033.758
    F  =SUM(D222:E222)   <- as written in F222  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=7210033.758
    G  =F222/$F$223   <- as written in G222  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.209236049
[223] C="Total"
    D:F  =SUM(D216:D222)   <- as written in D223  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=19674587.71, E=14784262.91, F=34458850.62
    G  =F223/$F$223   <- as written in G223  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[226] C="II. Assumptions"
[227] C="Approximate # children treated"
    D  entered values: D=8187371  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[228] C="Exchange rate"
    D  entered values: D=67.2661  fmt 0
[231] C="Weighted Average Jharkhand"
[232] D="# of Children Dewormed" | E="Cost per Child"
[233] C="Feb Round"
    D  =D227   <- as written in D233  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=8187371
    E  =E200   <- as written in E233  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.06256912311
[234] C="Aug Round"
    D  =D275   <- as written in D234  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=11695267
    E  =E247   <- as written in E234  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.04997939277
[235] C="Weighted average cost per child (Feb & Aug)"
    D  =SUMPRODUCT(D233:D234,E233:E234)/(SUM(D233:D234))   <- as written in D235  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=0.05516365419
[239] A="Jharkhand 2018 Cost per Child"
[240] A="Aug NDD Round: May 2018-October 2018"
[242] C="I. Results"
[243] C="Cost per Child"
[244] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[245] C="DtWI"
    D  =E259   <- as written in D245  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=216966.5295
    E,G  =D245/$D$275   <- as written in E245  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.01855165252, G=1.247897313
    F  =E270   <- as written in F245  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=14594492.27
[246] C="Government"
    D  =D259   <- as written in D246  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=367555.8135
    E,G  =D246/$D$275   <- as written in E246  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.03142774025, G=2.114021519
    F  =D270   <- as written in F246  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=24724046.1
[247] C="Total"
    D:G  =SUM(D245:D246)   <- as written in D247  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=584522.343, E=0.04997939277, F=39318538.37, G=3.361918832
[250] C="Cost by Program Area (USD)"
[251] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[252] C="Policy & Advocacy"
    D:E  entered values: D=184.3424846, E=4942.776179  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D252:E252)   <- as written in F252  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=5127.118664
    G  =F252/$F$259   <- as written in G252  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.00877146738
[253] C="Prevalence Surveys"
    D:E  entered values: D=0, E=13341.59602  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D253:E253)   <- as written in F253  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=13341.59602
    G  =F253/$F$259   <- as written in G253  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.02282478366
[254] C="Drug Procurement and Management"
    D:E  entered values: D=124027.4389, E=10623.18685  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D254:E254)   <- as written in F254  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=134650.6257
    G  =F254/$F$259   <- as written in G254  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2303601006
[255] C="Training and Distribution"
    D:E  entered values: D=25437.71677, E=13918.7509  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D255:E255)   <- as written in F255  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=39356.46767
    G  =F255/$F$259   <- as written in G255  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.06733098939
[256] C="Public Mobilization and Community Sensitization"
    D:E  entered values: D=215542.569, E=1359.494611  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D256:E256)   <- as written in F256  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=216902.0636
    G  =F256/$F$259   <- as written in G256  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.3710757445
[257] C="Monitoring and Evaluation"
    D:E  entered values: D=2363.746374, E=57296.1155  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D257:E257)   <- as written in F257  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=59659.86187
    G  =F257/$F$259   <- as written in G257  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1020660076
[258] C="Program Management and Planning"
    D:E  entered values: D=0, E=115484.6094  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D258:E258)   <- as written in F258  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=115484.6094
    G  =F258/$F$259   <- as written in G258  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1975709069
[259] C="Total"
    D:F  =SUM(D252:D258)   <- as written in D259  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=367555.8135, E=216966.5295, F=584522.343
    G  =F259/$F$259   <- as written in G259  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[261] C="Cost by Program Area (local currency)"
[262] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[263] C="Policy & Advocacy"
    D:E  =D252*$D$276   <- as written in D263  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=12400, E=332481.2768
    F  =SUM(D263:E263)   <- as written in F263  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=344881.2768
    G  =F263/$F$270   <- as written in G263  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.00877146738
[264] C="Prevalence Surveys"
    D:E  =D253*$D$276   <- as written in D264  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=897437.132
    F  =SUM(D264:E264)   <- as written in F264  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=897437.132
    G  =F264/$F$270   <- as written in G264  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.02282478366
[265] C="Drug Procurement and Management"
    D:E  =D254*$D$276   <- as written in D265  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=8342842.105, E=714580.3487
    F  =SUM(D265:E265)   <- as written in F265  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=9057422.454
    G  =F265/$F$270   <- as written in G265  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2303601006
[266] C="Training and Distribution"
    D:E  =D255*$D$276   <- as written in D266  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=1711096, E=936260.0902
    F  =SUM(D266:E266)   <- as written in F266  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=2647356.09
    G  =F266/$F$270   <- as written in G266  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.06733098939
[267] C="Public Mobilization and Community Sensitization"
    D:E  =D256*$D$276   <- as written in D267  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=14498708, E=91447.90048
    F  =SUM(D267:E267)   <- as written in F267  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=14590155.9
    G  =F267/$F$270   <- as written in G267  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3710757445
[268] C="Monitoring and Evaluation"
    D:E  =D257*$D$276   <- as written in D268  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=159000, E=3854086.235
    F  =SUM(D268:E268)   <- as written in F268  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=4013086.235
    G  =F268/$F$270   <- as written in G268  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1020660076
[269] C="Program Management and Planning"
    D:E  =D258*$D$276   <- as written in D269  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=7768199.286
    F  =SUM(D269:E269)   <- as written in F269  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=7768199.286
    G  =F269/$F$270   <- as written in G269  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1975709069
[270] C="Total"
    D:F  =SUM(D263:D269)   <- as written in D270  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=24724046.1, E=14594492.27, F=39318538.37
    G  =F270/$F$270   <- as written in G270  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[274] C="II. Assumptions"
[275] C="Approximate # children treated"
    D  entered values: D=11695267  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[276] C="Exchange rate"
    D  entered values: D=67.2661  fmt 0
[281] A="Karnataka 2018 Cost per Child"
[282] A="Aug NDD: May 2018-October 2018"
[284] C="I. Results"
[285] C="Cost per Child"
[286] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[287] C="DtWI"
    D  =F302   <- as written in D287  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=231769.6857
    E,G  =D287/$D$317   <- as written in E287  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.0148154188, G=0.9965754425
    F  =F313   <- as written in F287  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=15590242.85
[288] C="Government"
    D  =D302   <- as written in D288  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=674750.0973
    E,G  =D288/$D$317   <- as written in E288  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.04313206556, G=2.901325835
    F  =D313   <- as written in F288  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=45387807.52
[289] C="Partners"
    D  =E302   <- as written in D289  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=70942.11312
    E,G  =D289/$D$317   <- as written in E289  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.004534834284, G=0.3050406164
    F  =E313   <- as written in F289  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=4771999.276
[290] C="Total"
    D:G  =SUM(D287:D289)   <- as written in D290  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=977461.8961, E=0.06248231864, F=65750049.65, G=4.202941894
[293] C="Cost by Program Area (USD)"
[294] C="Cost Category" | D="Government" | E="Partners (WHO/NCDC)" | F="DtWI" | G="Total" | H="Percentage"
[295] C="Policy & Advocacy"
    D,F  entered values: D=0, F=4633.582761  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D295:F295)   <- as written in G295  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=4633.582761
    H  =G295/$G$302   <- as written in H295  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.004740422905
    E  EMPTY (no value, no formula)
[296] C="Prevalence Surveys"
    D:F  entered values: D=0, E=5823.599043, F=121.3070278  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D296:F296)   <- as written in G296  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=5944.906071
    H  =G296/$G$302   <- as written in H296  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.006081982423
[297] C="Drug Procurement and Management"
    D:F  entered values: D=400013.7294, E=65118.51408, F=12827.22789  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D297:F297)   <- as written in G297  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=477959.4713
    H  =G297/$G$302   <- as written in H297  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.4889801569
[298] C="Training and Distribution"
    D,F  entered values: D=116164.6951, F=13188.68637  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D298:F298)   <- as written in G298  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=129353.3815
    H  =G298/$G$302   <- as written in H298  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1323359837
    E  EMPTY (no value, no formula)
[299] C="Public Mobilization and Community Sensitization"
    D,F  entered values: D=150768.4257, F=1274.537702  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D299:F299)   <- as written in G299  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=152042.9634
    H  =G299/$G$302   <- as written in H299  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.155548737
    E  EMPTY (no value, no formula)
[300] C="Monitoring and Evaluation"
    D,F  entered values: D=7803.247104, F=78036.42804  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D300:F300)   <- as written in G300  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=85839.67515
    H  =G300/$G$302   <- as written in H300  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.08781894772
    E  EMPTY (no value, no formula)
[301] C="Program Management and Planning"
    D,F  entered values: D=0, F=121687.9159  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D301:F301)   <- as written in G301  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=121687.9159
    H  =G301/$G$302   <- as written in H301  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1244937694
    E  EMPTY (no value, no formula)
[302] C="Total"
    D:G  =SUM(D295:D301)   <- as written in D302  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=674750.0973, E=70942.11312, F=231769.6857, G=977461.8961
    H  =G302/$G$302   <- as written in H302  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[304] C="Cost by Program Area (local currency)"
[305] C="Cost Category" | D="Government" | E="Partners" | F="DtWI" | G="Total" | H="Percentage"
[306] C="Policy & Advocacy"
    D:F  =D295*$D$318   <- as written in D306  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=0, F=311683.0414
    G  =SUM(D306:F306)   <- as written in G306  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: G=311683.0414
    H  =G306/$G$313   <- as written in H306  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.004740422905
[307] C="Prevalence Surveys"
    D:F  =D296*$D$318   <- as written in D307  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=391730.7956, F=8159.850663
    G  =SUM(D307:F307)   <- as written in G307  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: G=399890.6462
    H  =G307/$G$313   <- as written in H307  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.006081982423
[308] C="Drug Procurement and Management"
    D:F  =D297*$D$318   <- as written in D308  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=26907363.52, E=4380268.48, F=862837.5938
    G  =SUM(D308:F308)   <- as written in G308  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: G=32150469.59
    H  =G308/$G$313   <- as written in H308  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.4889801569
[309] C="Training and Distribution"
    D:F  =D298*$D$318   <- as written in D309  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=7813946, E=0, F=887151.496
    G  =SUM(D309:F309)   <- as written in G309  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: G=8701097.496
    H  =G309/$G$313   <- as written in H309  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1323359837
[310] C="Public Mobilization and Community Sensitization"
    D:F  =D299*$D$318   <- as written in D310  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=10141604, E=0, F=85733.1805
    G  =SUM(D310:F310)   <- as written in G310  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: G=10227337.18
    H  =G310/$G$313   <- as written in H310  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.155548737
[311] C="Monitoring and Evaluation"
    D:F  =D300*$D$318   <- as written in D311  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=524894, E=0, F=5249206.172
    G  =SUM(D311:F311)   <- as written in G311  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: G=5774100.172
    H  =G311/$G$313   <- as written in H311  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.08781894772
[312] C="Program Management and Planning"
    D:F  =D301*$D$318   <- as written in D312  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=0, F=8185471.518
    G  =SUM(D312:F312)   <- as written in G312  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: G=8185471.518
    H  =G312/$G$313   <- as written in H312  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1244937694
[313] C="Total"
    D:G  =SUM(D306:D312)   <- as written in D313  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=45387807.52, E=4771999.276, F=15590242.85, G=65750049.65
    H  =G313/$G$313   <- as written in H313  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[316] C="II. Assumptions"
[317] C="Approximate # children treated"
    D  entered values: D=15643816  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[318] C="Exchange rate"
    D  entered values: D=67.2661  fmt 0
[323] A="Madhya Pradesh 2018 Cost per Child"
[324] A="Feb NDD: November 2017-October 2018"
[326] C="I. Results"
[327] C="Cost per Child"
[328] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[329] C="DtWI"
    D  =F344   <- as written in D329  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=378752.885
    E,G  =D329/$D$359   <- as written in E329  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.01470751337, G=0.9893170654
    F  =F355   <- as written in F329  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=25477229.44
[330] C="Government"
    D  =D344   <- as written in D330  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=606789.4981
    E,G  =D330/$D$359   <- as written in E330  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.02356249949, G=1.584957447
    F  =D355   <- as written in F330  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=40816363.06
[331] C="Partners"
    D  =E344   <- as written in D331  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=306274.2154
    E,G  =D331/$D$359   <- as written in E331  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.01189306352, G=0.8
    F  =E355   <- as written in F331  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=20601872
[332] C="Total"
    D:G  =SUM(D329:D331)   <- as written in D332  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=1291816.598, E=0.05016307638, F=86895464.5, G=3.374274512
[335] C="Cost by Program Area (USD)"
[336] C="Cost Category" | D="Government" | E="Partners" | F="DtWI" | G="Total" | H="Percentage"
[337] C="Policy & Advocacy"
    D:F  entered values: D=0, E=0, F=8519.169449  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D337:F337)   <- as written in G337  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=8519.169449
    H  =G337/$G$344   <- as written in H337  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.006594720535
[338] C="Prevalence Surveys"
    D:F  entered values: D=0, E=0, F=64045.49014  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D338:F338)   <- as written in G338  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=64045.49014
    H  =G338/$G$344   <- as written in H338  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.04957785046
[339] C="Drug Procurement and Management"
    D:F  entered values: D=0, E=306274.2154, F=13635.95584  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D339:F339)   <- as written in G339  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=319910.1712
    H  =G339/$G$344   <- as written in H339  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2476436451
[340] C="Training and Distribution"
    D:F  entered values: D=231441.8258, E=0, F=24563.509  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D340:F340)   <- as written in G340  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=256005.3348
    H  =G340/$G$344   <- as written in H340  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1981746752
[341] C="Public Mobilization and Community Sensitization"
    D:F  entered values: D=372314.9411, E=0, F=4679.493028  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D341:F341)   <- as written in G341  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=376994.4341
    H  =G341/$G$344   <- as written in H341  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2918327838
[342] C="Monitoring and Evaluation"
    D:F  entered values: D=3032.731197, E=0, F=83321.08564  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D342:F342)   <- as written in G342  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=86353.81683
    H  =G342/$G$344   <- as written in H342  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.06684680854
[343] C="Program Management and Planning"
    D:F  entered values: D=0, E=0, F=179988.1819  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D343:F343)   <- as written in G343  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=179988.1819
    H  =G343/$G$344   <- as written in H343  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1393295164
[344] C="Total"
    D:G  =SUM(D337:D343)   <- as written in D344  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=606789.4981, E=306274.2154, F=378752.885, G=1291816.598
    H  =G344/$G$344   <- as written in H344  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[346] C="Cost by Program Area (local currency)"
[347] C="Cost Category" | D="Government" | E="Partners" | F="DtWI" | G="Total" | H="Percentage"
[348] C="Policy & Advocacy"
    D:F  =D337*$D$360   <- as written in D348  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=0, F=573051.3041
    G  =SUM(D348:F348)   <- as written in G348  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: G=573051.3041
    H  =G348/$G$355   <- as written in H348  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.006594720535
[349] C="Prevalence Surveys"
    D:F  =D338*$D$360   <- as written in D349  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=0, F=4308090.344
    G  =SUM(D349:F349)   <- as written in G349  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: G=4308090.344
    H  =G349/$G$355   <- as written in H349  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.04957785046
[350] C="Drug Procurement and Management"
    D:F  =D339*$D$360   <- as written in D350  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=20601872, F=917237.5689
    G  =SUM(D350:F350)   <- as written in G350  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: G=21519109.57
    H  =G350/$G$355   <- as written in H350  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.2476436451
[351] C="Training and Distribution"
    D:F  =D340*$D$360   <- as written in D351  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=15568189, E=0, F=1652291.452
    G  =SUM(D351:F351)   <- as written in G351  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: G=17220480.45
    H  =G351/$G$355   <- as written in H351  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1981746752
[352] C="Public Mobilization and Community Sensitization"
    D:F  =D341*$D$360   <- as written in D352  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=25044174.06, E=0, F=314771.2459
    G  =SUM(D352:F352)   <- as written in G352  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: G=25358945.31
    H  =G352/$G$355   <- as written in H352  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.2918327838
[353] C="Monitoring and Evaluation"
    D:F  =D342*$D$360   <- as written in D353  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=204000, E=0, F=5604684.478
    G  =SUM(D353:F353)   <- as written in G353  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: G=5808684.478
    H  =G353/$G$355   <- as written in H353  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.06684680854
[354] C="Program Management and Planning"
    D:F  =D343*$D$360   <- as written in D354  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=0, F=12107103.04
    G  =SUM(D354:F354)   <- as written in G354  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: G=12107103.04
    H  =G354/$G$355   <- as written in H354  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1393295164
[355] C="Total"
    D:G  =SUM(D348:D354)   <- as written in D355  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=40816363.06, E=20601872, F=25477229.44, G=86895464.5
    H  =G355/$G$355   <- as written in H355  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[358] C="II. Assumptions"
[359] C="Approximate # children treated"
    D  entered values: D=25752340  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[360] C="Exchange rate"
    D  entered values: D=67.2661  fmt 0
[371] A="Rajasthan 2018 Cost per Child Analysis"
[372] A="Feb NDD: November 2017-October 2018"
[374] C="I. Results"
[375] C="Cost per Child"
[376] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[377] C="DtWI"
    D  =E391   <- as written in D377  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=313749.6049
    E,G  =D377/$D$407   <- as written in E377  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.01479662083, G=0.9953109767
    F  =E402   <- as written in F377  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=21104712.3
[378] C="Government"
    D  =D391   <- as written in D378  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=806553.075
    E,G  =D378/$D$407   <- as written in E378  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.03803753008, G=2.558636302
    F  =D402   <- as written in F378  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=54253679.8
[379] C="Total"
    D:G  =SUM(D377:D378)   <- as written in D379  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=1120302.68, E=0.05283415091, F=75358392.1, G=3.553947279
[382] C="Cost by Program Area (USD)"
[383] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[384] C="Policy & Advocacy"
    D:E  entered values: D=22.2994941, E=3111.048689  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D384:E384)   <- as written in F384  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=3133.348183
    G  =F384/$F$391   <- as written in G384  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.002796876451
[385] C="Prevalence Surveys"
    D:E  entered values: D=0, E=45818.76264  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D385:E385)   <- as written in F385  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=45818.76264
    G  =F385/$F$391   <- as written in G385  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.04089855667
[386] C="Drug Procurement and Management"
    D:E  entered values: D=501726.0522, E=8715.525376  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D386:E386)   <- as written in F386  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=510441.5776
    G  =F386/$F$391   <- as written in G386  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.455628275
[387] C="Training and Distribution"
    D:E  entered values: D=181983.5697, E=12268.11267  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D387:E387)   <- as written in F387  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=194251.6824
    G  =F387/$F$391   <- as written in G387  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1733921429
[388] C="Public Mobilization and Community Sensitization"
    D:E  entered values: D=121169.0733, E=5326.893827  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D388:E388)   <- as written in F388  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=126495.9671
    G  =F388/$F$391   <- as written in G388  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1129123132
[389] C="Monitoring and Evaluation"
    D:E  entered values: D=1652.08032, E=76073.45319  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D389:E389)   <- as written in F389  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=77725.5335
    G  =F389/$F$391   <- as written in G389  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.06937904809
[390] C="Program Management and Planning"
    D:E  entered values: D=0, E=162435.8085  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D390:E390)   <- as written in F390  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=162435.8085
    G  =F390/$F$391   <- as written in G390  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1449927876
[391] C="Total"
    D:F  =SUM(D384:D390)   <- as written in D391  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=806553.075, E=313749.6049, F=1120302.68
    G  =F391/$F$391   <- as written in G391  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[393] C="Cost by Program Area (local currency)"
[394] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[395] C="Policy & Advocacy"
    D:E  =D384*$D$408   <- as written in D395  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=1500, E=209268.1122
    F  =SUM(D395:E395)   <- as written in F395  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=210768.1122
    G  =F395/$F$402   <- as written in G395  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.002796876451
[396] C="Prevalence Surveys"
    D:E  =D385*$D$408   <- as written in D396  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=3082049.47
    F  =SUM(D396:E396)   <- as written in F396  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=3082049.47
    G  =F396/$F$402   <- as written in G396  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.04089855667
[397] C="Drug Procurement and Management"
    D:E  =D386*$D$408   <- as written in D397  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=33749154.8, E=586259.4015
    F  =SUM(D397:E397)   <- as written in F397  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=34335414.2
    G  =F397/$F$402   <- as written in G397  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.455628275
[398] C="Training and Distribution"
    D:E  =D387*$D$408   <- as written in D398  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=12241325, E=825228.094
    F  =SUM(D398:E398)   <- as written in F398  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=13066553.09
    G  =F398/$F$402   <- as written in G398  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1733921429
[399] C="Public Mobilization and Community Sensitization"
    D:E  =D388*$D$408   <- as written in D399  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=8150571, E=358319.3729
    F  =SUM(D399:E399)   <- as written in F399  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=8508890.373
    G  =F399/$F$402   <- as written in G399  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1129123132
[400] C="Monitoring and Evaluation"
    D:E  =D389*$D$408   <- as written in D400  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=111129, E=5117164.509
    F  =SUM(D400:E400)   <- as written in F400  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=5228293.509
    G  =F400/$F$402   <- as written in G400  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.06937904809
[401] C="Program Management and Planning"
    D:E  =D390*$D$408   <- as written in D401  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=10926423.34
    F  =SUM(D401:E401)   <- as written in F401  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=10926423.34
    G  =F401/$F$402   <- as written in G401  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1449927876
[402] C="Total"
    D:F  =SUM(D395:D401)   <- as written in D402  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=54253679.8, E=21104712.3, F=75358392.1
    G  =F402/$F$402   <- as written in G402  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[406] C="II. Assumptions"
[407] C="Approximate # children treated"
    D  entered values: D=21204139  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[408] C="Exchange rate"
    D  entered values: D=67.2661  fmt 0
[415] A="Telangana 2018 Cost per Child Analysis"
[416] A="Feb NDD: November 2017- April 2018"
[418] C="I. Results"
[419] C="Cost per Child"
[420] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[421] C="DtWI"
    D  =E434   <- as written in D421  (pattern 1 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=256624.1719
    E,G  =D421/$D$448   <- as written in E421  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.02670656094, G=1.796446199
    F  =E445   <- as written in F421  (pattern 3 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=17262107.21
[422] C="Government"
    D  =D434   <- as written in D422  (pattern 1 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=306235.4385
    E,G  =D422/$D$448   <- as written in E422  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.03186954423, G=2.143739949
    F  =D445   <- as written in F422  (pattern 3 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=20599263.63
[423] C="Total"
    D:G  =SUM(D421:D422)   <- as written in D423  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=562859.6104, E=0.05857610517, F=37861370.84, G=3.940186148
[425] C="Cost by Program Area (USD)"
[426] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[427] C="Policy & Advocacy"
    D:E  entered values: D=371.658235, E=2606.17628  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D427:E427)   <- as written in F427  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=2977.834515
    G  =F427/$F$434   <- as written in G427  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.005290545741
[428] C="Prevalence Surveys"
    D:E  entered values: D=0, E=27765.956  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D428:E428)   <- as written in F428  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=27765.956
    G  =F428/$F$434   <- as written in G428  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.04933016241
[429] C="Drug Procurement and Management"
    D:E  entered values: D=143638.9355, E=14888.94894  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D429:E429)   <- as written in F429  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=158527.8844
    G  =F429/$F$434   <- as written in G429  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2816472909
[430] C="Training and Distribution"
    D:E  entered values: D=72913.72623, E=18356.0449  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D430:E430)   <- as written in F430  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=91269.77113
    G  =F430/$F$434   <- as written in G430  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1621537048
[431] C="Public Mobilization and Community Sensitization"
    D:E  entered values: D=89311.11853, E=5164.453098  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D431:E431)   <- as written in F431  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=94475.57163
    G  =F431/$F$434   <- as written in G431  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1678492645
[432] C="Monitoring and Evaluation"
    D:E  entered values: D=0, E=70184.94748  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D432:E432)   <- as written in F432  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=70184.94748
    G  =F432/$F$434   <- as written in G432  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1246935225
[433] C="Program Management and Planning"
    D:E  entered values: D=0, E=117657.6452  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D433:E433)   <- as written in F433  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=117657.6452
    G  =F433/$F$434   <- as written in G433  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2090355091
[434] C="Total"
    D:F  =SUM(D427:D433)   <- as written in D434  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=306235.4385, E=256624.1719, F=562859.6104
    G  =F434/$F$434   <- as written in G434  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[436] C="Cost by Program Area (local currency)"
[437] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[438] C="Policy & Advocacy"
    D:E  =D427*$D$449   <- as written in D438  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=25000, E=175307.3143
    F  =SUM(D438:E438)   <- as written in F438  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=200307.3143
    G  =F438/$F$445   <- as written in G438  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.005290545741
[439] C="Prevalence Surveys"
    D:E  =D428*$D$449   <- as written in D439  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=1867707.573
    F  =SUM(D439:E439)   <- as written in F439  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=1867707.573
    G  =F439/$F$445   <- as written in G439  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.04933016241
[440] C="Drug Procurement and Management"
    D:E  =D429*$D$449   <- as written in D440  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=9662031, E=1001521.528
    F  =SUM(D440:E440)   <- as written in F440  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=10663552.53
    G  =F440/$F$445   <- as written in G440  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2816472909
[441] C="Training and Distribution"
    D:E  =D430*$D$449   <- as written in D441  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=4904622, E=1234739.552
    F  =SUM(D441:E441)   <- as written in F441  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=6139361.552
    G  =F441/$F$445   <- as written in G441  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1621537048
[442] C="Public Mobilization and Community Sensitization"
    D:E  =D431*$D$449   <- as written in D442  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=6007610.63, E=347392.6185
    F  =SUM(D442:E442)   <- as written in F442  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=6355003.249
    G  =F442/$F$445   <- as written in G442  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1678492645
[443] C="Monitoring and Evaluation"
    D:E  =D432*$D$449   <- as written in D443  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=4721067.696
    F  =SUM(D443:E443)   <- as written in F443  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=4721067.696
    G  =F443/$F$445   <- as written in G443  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1246935225
[444] C="Program Management and Planning"
    D:E  =D433*$D$449   <- as written in D444  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=7914370.931
    F  =SUM(D444:E444)   <- as written in F444  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=7914370.931
    G  =F444/$F$445   <- as written in G444  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2090355091
[445] C="Total"
    D:F  =SUM(D438:D444)   <- as written in D445  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=20599263.63, E=17262107.21, F=37861370.84
    G  =F445/$F$445   <- as written in G445  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[447] C="II. Assumptions"
[448] C="Approximate # children treated"
    D  entered values: D=9609031  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[449] C="Exchange rate"
    D  entered values: D=67.2661  fmt 0
[451] C="Weighted Average Telangana"
[452] D="# of Children Dewormed" | E="Cost per Child"
[453] C="Feb Round"
    D  =D448   <- as written in D453  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=9609031
    E  =E423   <- as written in E453  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.05857610517
[454] C="Aug Round"
    D  =D493   <- as written in D454  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=9592861
    E  =E468   <- as written in E454  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.05512954239
[455] C="Weighted average cost per child (Feb & Aug)"
    D  =SUMPRODUCT(D453:D454,E453:E454)/(SUM(D453:D454))   <- as written in D455  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=0.05685427496
[460] A="Telangana 2017 Cost per Child Analysis"
[461] A="Aug NDD: May 2018- October 2018"
[463] C="I. Results"
[464] C="Cost per Child"
[465] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[466] C="DtWI"
    D  =E479   <- as written in D466  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=212663.5793
    E,G  =D466/$D$493   <- as written in E466  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.02216894202, G=1.491218271
    F  =E490   <- as written in F466  (pattern 3 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=14305049.59
[467] C="Government"
    D  =D479   <- as written in D467  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=316186.4578
    E,G  =D467/$D$493   <- as written in E467  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.03296060037, G=2.21713104
    F  =D490   <- as written in F467  (pattern 3 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=21268629.89
[468] C="Total"
    D:G  =SUM(D466:D467)   <- as written in D468  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=528850.0371, E=0.05512954239, F=35573679.48, G=3.708349311
[470] C="Cost by Program Area (USD)"
[471] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[472] C="Policy & Advocacy"
    D:E  entered values: D=683.8511524, E=4956.873368  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D472:E472)   <- as written in F472  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=5640.724521
    G  =F472/$F$479   <- as written in G472  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.01066601896
[473] C="Prevalence Surveys"
    D:E  entered values: D=0, E=27872.09965  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D473:E473)   <- as written in F473  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=27872.09965
    G  =F473/$F$479   <- as written in G473  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.05270321962
[474] C="Drug Procurement and Management"
    D:E  entered values: D=155445.5883, E=11004.09984  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D474:E474)   <- as written in F474  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=166449.6882
    G  =F474/$F$479   <- as written in G474  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.3147389175
[475] C="Training and Distribution"
    D:E  entered values: D=70485.16266, E=16790.37279  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D475:E475)   <- as written in F475  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=87275.53545
    G  =F475/$F$479   <- as written in G475  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1650288916
[476] C="Public Mobilization and Community Sensitization"
    D:E  entered values: D=84436.05917, E=601.0633066  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D476:E476)   <- as written in F476  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=85037.12248
    G  =F476/$F$479   <- as written in G476  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1607962873
[477] C="Monitoring and Evaluation"
    D:E  entered values: D=5135.796486, E=24523.23398  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D477:E477)   <- as written in F477  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=29659.03047
    G  =F477/$F$479   <- as written in G477  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.05608211854
[478] C="Program Management and Planning"
    D:E  entered values: D=0, E=126915.8364  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D478:E478)   <- as written in F478  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=126915.8364
    G  =F478/$F$479   <- as written in G478  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2399845466
[479] C="Total"
    D:F  =SUM(D472:D478)   <- as written in D479  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=316186.4578, E=212663.5793, F=528850.0371
    G  =F479/$F$479   <- as written in G479  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[481] C="Cost by Program Area (local currency)"
[482] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[483] C="Policy & Advocacy"
    D:E  =D472*$D$494   <- as written in D483  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=46000, E=333429.5397
    F  =SUM(D483:E483)   <- as written in F483  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=379429.5397
    G  =F483/$F$490   <- as written in G483  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.01066601896
[484] C="Prevalence Surveys"
    D:E  =D473*$D$494   <- as written in D484  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=1874847.442
    F  =SUM(D484:E484)   <- as written in F484  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=1874847.442
    G  =F484/$F$490   <- as written in G484  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.05270321962
[485] C="Drug Procurement and Management"
    D:E  =D474*$D$494   <- as written in D485  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=10456218.49, E=740202.88
    F  =SUM(D485:E485)   <- as written in F485  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=11196421.37
    G  =F485/$F$490   <- as written in G485  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3147389175
[486] C="Training and Distribution"
    D:E  =D475*$D$494   <- as written in D486  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=4741262, E=1129422.895
    F  =SUM(D486:E486)   <- as written in F486  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=5870684.895
    G  =F486/$F$490   <- as written in G486  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1650288916
[487] C="Public Mobilization and Community Sensitization"
    D:E  =D476*$D$494   <- as written in D487  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=5679684.4, E=40431.18448
    F  =SUM(D487:E487)   <- as written in F487  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=5720115.584
    G  =F487/$F$490   <- as written in G487  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1607962873
[488] C="Monitoring and Evaluation"
    D:E  =D477*$D$494   <- as written in D488  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=345465, E=1649582.309
    F  =SUM(D488:E488)   <- as written in F488  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=1995047.309
    G  =F488/$F$490   <- as written in G488  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.05608211854
[489] C="Program Management and Planning"
    D:E  =D478*$D$494   <- as written in D489  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=8537133.34
    F  =SUM(D489:E489)   <- as written in F489  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=8537133.34
    G  =F489/$F$490   <- as written in G489  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2399845466
[490] C="Total"
    D:F  =SUM(D483:D489)   <- as written in D490  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=21268629.89, E=14305049.59, F=35573679.48
    G  =F490/$F$490   <- as written in G490  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[492] C="II. Assumptions"
[493] C="Approximate # children treated"
    D  entered values: D=9592861  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[494] C="Exchange rate"
    D  entered values: D=67.2661  fmt 0
[501] A="Tripura 2018 Cost per Child Analysis"
[502] A="Feb NDD: November 2017-April 2018"
[504] C="I. Results"
[505] C="Cost per Child"
[506] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[507] C="DtWI"
    D  =E521   <- as written in D507  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=108940.6361
    E,G  =D507/$D$536   <- as written in E507  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.0991181287, G=6.667289957
    F  =E532   <- as written in F507  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=7328011.725
[508] C="Government"
    D  =D521   <- as written in D508  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=156947.232
    E,G  =D508/$D$536   <- as written in E508  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.1427962649, G=9.605347835
    F  =D532   <- as written in F508  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=10557228.2
[509] C="Total"
    D:G  =SUM(D507:D508)   <- as written in D509  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=265887.8681, E=0.2419143936, F=17885239.92, G=16.27263779
[512] C="Cost by Program Area (USD)"
[513] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[514] C="Policy & Advocacy"
    D:E  entered values: D=0, E=580.9442618  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D514:E514)   <- as written in F514  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=580.9442618
    G  =F514/$F$521   <- as written in G514  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.002184922035
[515] C="Prevalence Surveys"
    D:E  entered values: D=0, E=9189.844  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D515:E515)   <- as written in F515  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=9189.844
    G  =F515/$F$521   <- as written in G515  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.03456285563
[516] C="Drug Procurement and Management"
    D:E  entered values: D=22137.55815, E=1221.949  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D516:E516)   <- as written in F516  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=23359.50715
    G  =F516/$F$521   <- as written in G516  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.08785473107
[517] C="Training and Distribution"
    D:E  entered values: D=64389.32835, E=1690.130477  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D517:E517)   <- as written in F517  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=66079.45883
    G  =F517/$F$521   <- as written in G517  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.248523783
[518] C="Public Mobilization and Community Sensitization"
    D:E  entered values: D=64356.2805, E=2978.75892  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D518:E518)   <- as written in F518  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=67335.03942
    G  =F518/$F$521   <- as written in G518  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2532460014
[519] C="Monitoring and Evaluation"
    D:E  entered values: D=6064.06496, E=45258.3849  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D519:E519)   <- as written in F519  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=51322.44986
    G  =F519/$F$521   <- as written in G519  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1930229093
[520] C="Program Management and Planning"
    D:E  entered values: D=0, E=48020.62458  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D520:E520)   <- as written in F520  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=48020.62458
    G  =F520/$F$521   <- as written in G520  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1806047975
[521] C="Total"
    D:F  =SUM(D514:D520)   <- as written in D521  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=156947.232, E=108940.6361, F=265887.8681
    G  =F521/$F$521   <- as written in G521  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[523] C="Cost by Program Area (local currency)"
[524] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[525] C="Policy & Advocacy"
    D:E  =D514*$D$537   <- as written in D525  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=39077.85481
    F  =SUM(D525:E525)   <- as written in F525  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=39077.85481
    G  =F525/$F$532   <- as written in G525  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.002184922035
[526] C="Prevalence Surveys"
    D:E  =D515*$D$537   <- as written in D526  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=618164.9655
    F  =SUM(D526:E526)   <- as written in F526  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=618164.9655
    G  =F526/$F$532   <- as written in G526  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.03456285563
[527] C="Drug Procurement and Management"
    D:E  =D516*$D$537   <- as written in D527  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=1489107.2, E=82195.74363
    F  =SUM(D527:E527)   <- as written in F527  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=1571302.944
    G  =F527/$F$532   <- as written in G527  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.08785473107
[528] C="Training and Distribution"
    D:E  =D517*$D$537   <- as written in D528  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=4331219, E=113688.4857
    F  =SUM(D528:E528)   <- as written in F528  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=4444907.486
    G  =F528/$F$532   <- as written in G528  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.248523783
[529] C="Public Mobilization and Community Sensitization"
    D:E  =D518*$D$537   <- as written in D529  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=4328996, E=200369.4954
    F  =SUM(D529:E529)   <- as written in F529  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=4529365.495
    G  =F529/$F$532   <- as written in G529  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2532460014
[530] C="Monitoring and Evaluation"
    D:E  =D519*$D$537   <- as written in D530  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=407906, E=3044355.044
    F  =SUM(D530:E530)   <- as written in F530  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=3452261.044
    G  =F530/$F$532   <- as written in G530  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1930229093
[531] C="Program Management and Planning"
    D:E  =D520*$D$537   <- as written in D531  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=3230160.135
    F  =SUM(D531:E531)   <- as written in F531  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=3230160.135
    G  =F531/$F$532   <- as written in G531  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1806047975
[532] C="Total"
    D:F  =SUM(D525:D531)   <- as written in D532  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=10557228.2, E=7328011.725, F=17885239.92
    G  =F532/$F$532   <- as written in G532  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[535] C="II. Assumptions"
[536] C="Approximate # children treated"
    D  entered values: D=1099099  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[537] C="Exchange rate"
    D  entered values: D=67.2661  fmt 0
[540] C="Weighted Average Tripura"
[541] D="# of Children Dewormed" | E="Cost per Child"
[542] C="Feb Round"
    D  =D536   <- as written in D542  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=1099099
    E  =E509   <- as written in E542  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.2419143936
[543] C="Aug Round"
    D  =D582   <- as written in D543  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=1059433
    E  =E555   <- as written in E543  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.213997432
[544] C="Weighted average cost per child (Feb & Aug)"
    D  =SUMPRODUCT(D542:D543,E542:E543)/(SUM(D542:D543))   <- as written in D544  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=0.2282124191
[547] A="Tripura 2018 Cost per Child Analysis"
[548] A="Aug NDD: May 2018-October 2018"
[550] C="I. Results"
[551] C="Cost per Child"
[552] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[553] C="DtWI"
    D  =E567   <- as written in D553  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=106878.3252
    E,G  =D553/$D$582   <- as written in E553  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.1008825714, G=6.785977134
    F  =E578   <- as written in F553  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=7189288.113
[554] C="Government"
    D  =D567   <- as written in D554  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=119837.6161
    E,G  =D554/$D$582   <- as written in E554  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.1131148606, G=7.608795525
    F  =D578   <- as written in F554  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=8061009.07
[555] C="Total"
    D:G  =SUM(D553:D554)   <- as written in D555  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=226715.9414, E=0.213997432, F=15250297.18, G=14.39477266
[558] C="Cost by Program Area (USD)"
[559] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[560] C="Policy & Advocacy"
    D:E  entered values: D=459.0722518, E=1372.345174  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D560:E560)   <- as written in F560  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=1831.417426
    G  =F560/$F$567   <- as written in G560  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.008078026692
[561] C="Prevalence Surveys"
    D:E  entered values: D=0, E=9235.334135  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D561:E561)   <- as written in F561  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=9235.334135
    G  =F561/$F$567   <- as written in G561  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.04073526581
[562] C="Drug Procurement and Management"
    D:E  entered values: D=20656.98219, E=919.2372356  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D562:E562)   <- as written in F562  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=21576.21943
    G  =F562/$F$567   <- as written in G562  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.09516851483
[563] C="Training and Distribution"
    D:E  entered values: D=28386.93547, E=37.98944444  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D563:E563)   <- as written in F563  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=28424.92491
    G  =F563/$F$567   <- as written in G563  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.125376825
[564] C="Public Mobilization and Community Sensitization"
    D:E  entered values: D=65862.56673, E=333.5853095  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D564:E564)   <- as written in F564  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=66196.15204
    G  =F564/$F$567   <- as written in G564  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2919783745
[565] C="Monitoring and Evaluation"
    D:E  entered values: D=4472.059477, E=44205.95203  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D565:E565)   <- as written in F565  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=48678.01151
    G  =F565/$F$567   <- as written in G565  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2147092578
[566] C="Program Management and Planning"
    D:E  entered values: D=0, E=50773.8819  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F  =SUM(D566:E566)   <- as written in F566  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=50773.8819
    G  =F566/$F$567   <- as written in G566  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2239537352
[567] C="Total"
    D:F  =SUM(D560:D566)   <- as written in D567  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=119837.6161, E=106878.3252, F=226715.9414
    G  =F567/$F$567   <- as written in G567  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[569] C="Cost by Program Area (local currency)"
[570] C="Cost Category" | D="Government" | E="DtWI" | F="Total" | G="Percentage"
[571] C="Policy & Advocacy"
    D:E  =D560*$D$583   <- as written in D571  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=30880, E=92312.30771
    F  =SUM(D571:E571)   <- as written in F571  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=123192.3077
    G  =F571/$F$578   <- as written in G571  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.008078026692
[572] C="Prevalence Surveys"
    D:E  =D561*$D$583   <- as written in D572  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=621224.9095
    F  =SUM(D572:E572)   <- as written in F572  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=621224.9095
    G  =F572/$F$578   <- as written in G572  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.04073526581
[573] C="Drug Procurement and Management"
    D:E  =D562*$D$583   <- as written in D573  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=1389514.63, E=61833.50381
    F  =SUM(D573:E573)   <- as written in F573  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=1451348.134
    G  =F573/$F$578   <- as written in G573  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.09516851483
[574] C="Training and Distribution"
    D:E  =D563*$D$583   <- as written in D574  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=1909478.44, E=2555.401769
    F  =SUM(D574:E574)   <- as written in F574  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=1912033.842
    G  =F574/$F$578   <- as written in G574  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.125376825
[575] C="Public Mobilization and Community Sensitization"
    D:E  =D564*$D$583   <- as written in D575  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=4430318, E=22438.98279
    F  =SUM(D575:E575)   <- as written in F575  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=4452756.983
    G  =F575/$F$578   <- as written in G575  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2919783745
[576] C="Monitoring and Evaluation"
    D:E  =D565*$D$583   <- as written in D576  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=300818, E=2973561.99
    F  =SUM(D576:E576)   <- as written in F576  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=3274379.99
    G  =F576/$F$578   <- as written in G576  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2147092578
[577] C="Program Management and Planning"
    D:E  =D566*$D$583   <- as written in D577  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=3415361.017
    F  =SUM(D577:E577)   <- as written in F577  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=3415361.017
    G  =F577/$F$578   <- as written in G577  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2239537352
[578] C="Total"
    D:F  =SUM(D571:D577)   <- as written in D578  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=8061009.07, E=7189288.113, F=15250297.18
    G  =F578/$F$578   <- as written in G578  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[581] C="II. Assumptions"
[582] C="Approximate # children treated"
    D  entered values: D=1059433  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[583] C="Exchange rate"
    D  entered values: D=67.2661  fmt 0
[590] A="Uttar Pradesh 2018 Cost Per Child"
[591] A="Feb NDD: November 2017-April 2018"
[593] C="I. Results"
[594] C="Cost per Child"
[595] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[596] C="DtWI"
    D  =F611   <- as written in D596  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=355725.9978
    E,G  =D596/$D$626   <- as written in E596  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.02152093151, G=1.447629131
    F  =F622   <- as written in F596  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=23928300.54
[597] C="Government"
    D  =D611   <- as written in D597  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=260650.5354
    E,G  =D597/$D$626   <- as written in E597  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.01576899736, G=1.060718953
    F  =D622   <- as written in F597  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=17532944.98
[598] C="Partners"
    D  =E611   <- as written in D598  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=245242.0863
    E,G  =D598/$D$626   <- as written in E598  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.01483680747, G=0.9980141752
    F  =E622   <- as written in F598  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=16496478.7
[599] C="Total"
    D  =G611   <- as written in D599  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=861618.6194
    E  =SUM(E596:E598)   <- as written in E599  (pattern 2 of 4 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.05212673634
    F  =G622   <- as written in F599  (pattern 3 of 4 in this row)  fmt [$INR]\ #,##0
        values: F=57957724.22
    G  =SUM(G596:G597)   <- as written in G599  (pattern 4 of 4 in this row)  fmt [$INR]\ #,##0.00
        values: G=2.508348084
[602] C="Cost by Program Area (USD)"
[603] C="Cost Category" | D="Government" | E="Partners" | F="DtWI" | G="Total" | H="Percentage"
[604] C="Policy & Advocacy"
    D:F  entered values: D=1978.411116, E=0, F=4174.175079  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D604:F604)   <- as written in G604  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=6152.586196
    H  =G604/$G$611   <- as written in H604  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.007140730315
[605] C="Prevalence Surveys"
    D:F  entered values: D=0, E=0, F=68396.352  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D605:F605)   <- as written in G605  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=68396.352
    H  =F605/$G$611   <- as written in H605  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.07938123719
[606] C="Drug Procurement and Management"
    D:F  entered values: D=0, E=245242.0863, F=15735.16542  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D606:F606)   <- as written in G606  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=260977.2517
    H  =G606/$G$611   <- as written in H606  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.3028918431
[607] C="Training and Distribution"
    D:F  entered values: D=62542.1505, E=0, F=21399.26873  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D607:F607)   <- as written in G607  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=83941.41924
    H  =G607/$G$611   <- as written in H607  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.0974229402
[608] C="Public Mobilization and Community Sensitization"
    D:F  entered values: D=195593.7899, E=0, F=5816.430134  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D608:F608)   <- as written in G608  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=201410.22
    H  =G608/$G$611   <- as written in H608  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2337579707
[609] C="Monitoring and Evaluation"
    D:F  entered values: D=536.1839024, E=0, F=87176.83743  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D609:F609)   <- as written in G609  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=87713.02133
    H  =G609/$G$611   <- as written in H609  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1018002854
[610] C="Program Management and Planning"
    D:F  entered values: D=0, E=0, F=153027.769  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D610:F610)   <- as written in G610  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=153027.769
    H  =G610/$G$611   <- as written in H610  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1776049931
[611] C="Total"
    D:G  =SUM(D604:D610)   <- as written in D611  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=260650.5354, E=245242.0863, F=355725.9978, G=861618.6194
    H  =G611/$G$611   <- as written in H611  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[613] C="Cost by Program Area (local currency)"
[614] C="Cost Category" | D="Government" | E="Partners" | F="DtWI" | G="Total" | H="Percentage"
[615] C="Policy & Advocacy"
    D:G  =D604*$D$627   <- as written in D615  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=133080, E=0, F=280780.4783, G=413860.4783
    H  =G615/$G$622   <- as written in H615  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.007140730315
[616] C="Prevalence Surveys"
    D:F  =D605*$D$627   <- as written in D616  (pattern 1 of 3 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=0, F=4600755.853
    G  =F605*$D$627   <- as written in G616  (pattern 2 of 3 in this row)  fmt [$INR]\ #,##0
        values: G=4600755.853
    H  =G616/$G$622   <- as written in H616  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.07938123719
[617] C="Drug Procurement and Management"
    D:G  =D606*$D$627   <- as written in D617  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=16496478.7, F=1058443.211, G=17554921.91
    H  =G617/$G$622   <- as written in H617  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.3028918431
[618] C="Training and Distribution"
    D:G  =D607*$D$627   <- as written in D618  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=4206966.55, E=0, F=1439445.351, G=5646411.901
    H  =G618/$G$622   <- as written in H618  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.0974229402
[619] C="Public Mobilization and Community Sensitization"
    D:G  =D608*$D$627   <- as written in D619  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=13156831.43, E=0, F=391248.571, G=13548080
    H  =G619/$G$622   <- as written in H619  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2337579707
[620] C="Monitoring and Evaluation"
    D:G  =D609*$D$627   <- as written in D620  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=36067, E=0, F=5864045.864, G=5900112.864
    H  =G620/$G$622   <- as written in H620  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1018002854
[621] C="Program Management and Planning"
    D:G  =D610*$D$627   <- as written in D621  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=0, F=10293581.21, G=10293581.21
    H  =G621/$G$622   <- as written in H621  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1776049931
[622] C="Total"
    D:G  =SUM(D615:D621)   <- as written in D622  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=17532944.98, E=16496478.7, F=23928300.54, G=57957724.22
    H  =G622/$G$622   <- as written in H622  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[625] C="II. Assumptions"
[626] C="Approximate # children treated"
    D  entered values: D=16529303  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[627] C="Exchange rate"
    D  entered values: D=67.2661  fmt 0
[630] C="Weighted Average UP"
[631] D="# of Children Dewormed" | E="Cost per Child"
[632] C="Feb Round"
    D  =D626   <- as written in D632  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=16529303
    E  =E599   <- as written in E632  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.05212673634
[633] C="Aug Round"
    D  =D675   <- as written in D633  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=50594442
    E  =E648   <- as written in E633  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.04262100738
[634] C="Weighted average cost per child (Feb & Aug)"
    D  =SUMPRODUCT(D632:D633,E632:E633)/(SUM(D632:D633))   <- as written in D634  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=0.04496180458
[639] A="Uttar Pradesh 2018 Cost Per Child"
[640] A="Aug NDD: May 2018-October 2018"
[642] C="I. Results"
[643] C="Cost per Child"
[644] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[645] C="DtWI"
    D  =F660   <- as written in D645  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=406627.5819
    E,G  =D645/$D$675   <- as written in E645  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.008037001019, G=0.5406177142
    F  =F671   <- as written in F645  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=27352251.59
[646] C="Government"
    D  =D660   <- as written in D646  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=1142130.11
    E,G  =D646/$D$675   <- as written in E646  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.0225742209, G=1.518479801
    F  =D671   <- as written in F646  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=76826638.2
[647] C="Partners"
    D  =E660   <- as written in D647  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=607628.3938
    E,G  =D647/$D$675   <- as written in E647  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.01200978546, G=0.8078514296
    F  =E671   <- as written in F647  (pattern 3 of 3 in this row)  fmt [$INR]\ #,##0
        values: F=40872792.3
[648] C="Total"
    D  =G660   <- as written in D648  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=2156386.086
    E  =SUM(E645:E647)   <- as written in E648  (pattern 2 of 4 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: E=0.04262100738
    F  =G671   <- as written in F648  (pattern 3 of 4 in this row)  fmt [$INR]\ #,##0
        values: F=145051682.1
    G  =SUM(G645:G646)   <- as written in G648  (pattern 4 of 4 in this row)  fmt [$INR]\ #,##0.00
        values: G=2.059097515
[651] C="Cost by Program Area (USD)"
[652] C="Cost Category" | D="Government" | E="Partners" | F="DtWI" | G="Total" | H="Percentage"
[653] C="Policy & Advocacy"
    D:F  entered values: D=3574.62377, E=0, F=4847.523402  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D653:F653)   <- as written in G653  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=8422.147173
    H  =G653/$G$660   <- as written in H653  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.00390567683
[654] C="Prevalence Surveys"
    D:F  entered values: D=0, E=0, F=68547.98578  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D654:F654)   <- as written in G654  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=68547.98578
    H  =G654/$G$660   <- as written in H654  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.03178836398
[655] C="Drug Procurement and Management"
    D:F  entered values: D=276292.8563, E=607628.3938, F=30119.44374  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D655:F655)   <- as written in G655  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=914040.6938
    H  =G655/$G$660   <- as written in H655  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.4238761787
[656] C="Training and Distribution"
    D:F  entered values: D=281658.707, E=0, F=31215.20599  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D656:F656)   <- as written in G656  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=312873.913
    H  =G656/$G$660   <- as written in H656  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1450917881
[657] C="Public Mobilization and Community Sensitization"
    D:F  entered values: D=578685.0813, E=0, F=3179.367322  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D657:F657)   <- as written in G657  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=581864.4487
    H  =G657/$G$660   <- as written in H657  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2698331493
[658] C="Monitoring and Evaluation"
    D:F  entered values: D=1918.841735, E=0, F=83320.08805  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D658:F658)   <- as written in G658  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=85238.92978
    H  =G658/$G$660   <- as written in H658  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.03952860313
[659] C="Program Management and Planning"
    D:F  entered values: D=0, E=0, F=185397.9676  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  =SUM(D659:F659)   <- as written in G659  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=185397.9676
    H  =G659/$G$660   <- as written in H659  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.08597623998
[660] C="Total"
    D:G  =SUM(D653:D659)   <- as written in D660  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=1142130.11, E=607628.3938, F=406627.5819, G=2156386.086
    H  =G660/$G$660   <- as written in H660  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[662] C="Cost by Program Area (local currency)"
[663] C="Cost Category" | D="Government" | E="Partners" | F="DtWI" | G="Total" | H="Percentage"
[664] C="Policy & Advocacy"
    D:G  =D653*$D$676   <- as written in D664  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=240451, E=0, F=326073.9939, G=566524.9939
    H  =G664/$G$671   <- as written in H664  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.00390567683
[665] C="Prevalence Surveys"
    D:G  =D654*$D$676   <- as written in D665  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=0, F=4610955.667, G=4610955.667
    H  =G665/$G$671   <- as written in H665  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.03178836398
[666] C="Drug Procurement and Management"
    D:G  =D655*$D$676   <- as written in D666  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=18585142.9, E=40872792.3, F=2026017.514, G=61483952.71
    H  =G666/$G$671   <- as written in H666  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.4238761787
[667] C="Training and Distribution"
    D:G  =D656*$D$676   <- as written in D667  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=18946082.75, E=0, F=2099725.168, G=21045807.92
    H  =G667/$G$671   <- as written in H667  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1450917881
[668] C="Public Mobilization and Community Sensitization"
    D:G  =D657*$D$676   <- as written in D668  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=38925888.55, E=0, F=213863.6402, G=39139752.19
    H  =G668/$G$671   <- as written in H668  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2698331493
[669] C="Monitoring and Evaluation"
    D:G  =D658*$D$676   <- as written in D669  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=129073, E=0, F=5604617.375, G=5733690.375
    H  =G669/$G$671   <- as written in H669  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.03952860313
[670] C="Program Management and Planning"
    D:G  =D659*$D$676   <- as written in D670  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=0, E=0, F=12470998.23, G=12470998.23
    H  =G670/$G$671   <- as written in H670  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.08597623998
[671] C="Total"
    D:G  =SUM(D664:D670)   <- as written in D671  (pattern 1 of 2 in this row)  fmt [$INR]\ #,##0
        values: D=76826638.2, E=40872792.3, F=27352251.59, G=145051682.1
    H  =G671/$G$671   <- as written in H671  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[674] C="II. Assumptions"
[675] C="Approximate # children treated"
    D  entered values: D=50594442  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[676] C="Exchange rate"
    D  entered values: D=67.2661  fmt 0
```
