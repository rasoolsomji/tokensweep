# Comprehensiveness (2018-22)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="HKI 2018 VAS expenditures"
[2] A="Source"
    B  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_VAS_expense_summary_2018_redacted.xlsx","HKI VAS expense summary 2018")   <- as written in B2
        values: B=HKI VAS expense summary 2018
[4] A="Guinea"
    B  entered values: B=832259.43  fmt "$"#,##0
[5] A="Mali"
    B  entered values: B=464032.09  fmt "$"#,##0
[6] A="Burkina Faso"
    B  entered values: B=497352.38  fmt "$"#,##0
[7] A="Côte d'Ivoire"
    B  entered values: B=472416.4  fmt "$"#,##0
[8] A="Sierra Leone"
    B  entered values: B=17773.57  fmt "$"#,##0
[9] A="Niger"
    B  entered values: B=58.07  fmt "$"#,##0
[10] A="Regional support"
    B  entered values: B=712594.85  fmt "$"#,##0
[11] A="Headquarters"
    B  entered values: B=35952.82  fmt "$"#,##0
[12] A="HKI 2018 VAS expenditures, allocated at country-level"
[13] B="HKI 2018 VAS expenditures per country (with regional support and headquarters costs allocated proportionally)"
[14] A="Guinea"
    B  =B4+((B4/sum($B$4:$B$9)*sum($B$10:$B$11)))   <- as written in B14  fmt "$"#,##0
        values: B=1105033.219
[15] A="Mali"
    B  =B5+((B5/sum($B$4:$B$9)*sum($B$10:$B$11)))   <- as written in B15  fmt "$"#,##0
        values: B=616119.0315
[16] A="Burkina Faso"
    B  =B6+((B6/sum($B$4:$B$9)*sum($B$10:$B$11)))   <- as written in B16  fmt "$"#,##0
        values: B=660360.0769
[17] A="Côte d'Ivoire"
    B  =B7+((B7/sum($B$4:$B$9)*sum($B$10:$B$11)))   <- as written in B17  fmt "$"#,##0
        values: B=627251.3067
[18] A="Sierra Leone"
    B  =B8+((B8/sum($B$4:$B$9)*sum($B$10:$B$11)))   <- as written in B18  fmt "$"#,##0
        values: B=23598.87381
[19] A="Niger"
    B  =B9+((B9/sum($B$4:$B$9)*sum($B$10:$B$11)))   <- as written in B19  fmt "$"#,##0
        values: B=77.10249556
[20] A="Comprehensiveness of 2018 coverage surveys"
[21] A="Location" | B="Year (round)" | C="Estimated spending" [note] | D="Have we seen a coverage survey?"
[22] A="Guinea" | B="2018 (1)" | D="Yes"
    C  =B14/2   <- as written in C22  fmt "$"#,##0
        values: C=552516.6093
[23] A="Mali" | B="2018 (1)" | D="Yes"
    C  =B15/2   <- as written in C23  fmt "$"#,##0
        values: C=308059.5157
[24] A="Burkina Faso" | B="2018 (1)" | D="Yes"
    C  =B16/2   <- as written in C24  fmt "$"#,##0
        values: C=330180.0385
[25] A="Côte d'Ivoire" | B="2018 (1)" | D="No"
    C  =B17/2   <- as written in C25  fmt "$"#,##0
        values: C=313625.6534
[27] A="Guinea" | B="2018 (2)" | D="No"
    C  =B14/2   <- as written in C27  fmt "$"#,##0
        values: C=552516.6093
[28] A="Mali" | B="2018 (2)" | D="Yes"
    C  =B15/2   <- as written in C28  fmt "$"#,##0
        values: C=308059.5157
[29] A="Burkina Faso" | B="2018 (2)" | D="No"
    C  =B16/2   <- as written in C29  fmt "$"#,##0
        values: C=330180.0385
[30] A="Côte d'Ivoire" | B="2018 (2)" | D="Yes"
    C  =B17/2   <- as written in C30  fmt "$"#,##0
        values: C=313625.6534
[33] A="Percent of countries with at least one coverage survey (excluding Sierra Leone and Niger due to insignificant spending)"
    D  =4/4   <- as written in D33  fmt 0%
        values: D=1
[34] A="Percent of spending with coverage survey"
    D  =sumif(D22:D30,"Yes",C22:C30)/sum(C22:C30)   <- as written in D34  fmt 0%
        values: D=0.60238741
[35] A="Percent of spending without coverage survey"
    D  =sumif(D22:D30,"no",C22:C30)/sum(C22:C30)   <- as written in D35  fmt 0%
        values: D=0.39761259
[37] A="HKI 2019 VAS expenditures"
[38] A="Source"
    B  =hyperlink("https://docs.google.com/spreadsheets/d/1jq0aJTK1h6Lzu8-BM5UhdxGsLzFuQcX5ZjLSMLtVxo8/edit#gid=78474314","HKI's spending on VAS campaigns, 2018-2019")   <- as written in B38
        values: B=HKI's spending on VAS campaigns, 2018-20…
[40] A="Burkina Faso"
    B  entered values: B=565044  fmt "$"#,##0
[41] A="Côte d'Ivoire"
    B  entered values: B=1173552  fmt "$"#,##0
[42] A="Guinea"
    B  entered values: B=819743  fmt "$"#,##0
[43] A="Kenya"
    B  entered values: B=482683  fmt "$"#,##0
[44] A="Mali"
    B  entered values: B=574135  fmt "$"#,##0
[45] A="Niger"
    B  entered values: B=864667  fmt "$"#,##0
[46] A="Sierra Leone"
    B  entered values: B=156656  fmt "$"#,##0
[47] A="Regional support"
    B  entered values: B=1078677  fmt "$"#,##0
[48] A="Headquarters"
    B  entered values: B=126113  fmt "$"#,##0
[49] A="Total"
    B  =SUM(B40:B48)   <- as written in B49  fmt "$"#,##0
        values: B=5841270
[51] A="HKI 2019 VAS expenditures, allocated at country-level"
[52] B="HKI 2019 VAS expenditures per country (with regional support and headquarters costs allocated proportionally)"
[53] A="Burkina Faso"
    B  =B40+((B40/sum($B$40:$B$46)*sum($B$47:$B$48)))   <- as written in B53  fmt "$"#,##0
        values: B=711870.7653
[54] A="Côte d'Ivoire"
    B  =B41+((B41/sum($B$40:$B$46)*sum($B$47:$B$48)))   <- as written in B54  fmt "$"#,##0
        values: B=1478499.657
[55] A="Guinea"
    B  =B42+((B42/sum($B$40:$B$46)*sum($B$47:$B$48)))   <- as written in B55  fmt "$"#,##0
        values: B=1032753.337
[56] A="Kenya"
    B  =B43+((B43/sum($B$40:$B$46)*sum($B$47:$B$48)))   <- as written in B56  fmt "$"#,##0
        values: B=608108.2475
[57] A="Mali"
    B  =B44+((B44/sum($B$40:$B$46)*sum($B$47:$B$48)))   <- as written in B57  fmt "$"#,##0
        values: B=723324.063
[58] A="Niger"
    B  =B45+((B45/sum($B$40:$B$46)*sum($B$47:$B$48)))   <- as written in B58  fmt "$"#,##0
        values: B=1089350.845
[59] A="Sierra Leone"
    B  =B46+((B46/sum($B$40:$B$46)*sum($B$47:$B$48)))   <- as written in B59  fmt "$"#,##0
        values: B=197363.0843
[60] A="Total"
    B  =SUM(B53:B59)   <- as written in B60  fmt "$"#,##0
        values: B=5841270
[62] A="Comprehensiveness of 2019 coverage surveys"
[63] A="Location" | B="Year (round)" | C="Estimated spending" [note] | D="Have we seen a coverage survey?" | E="Proportion of VAS campaign spending"
[64] A="Burkina Faso" | B="2019 (1)" | D="Yes"
    C  =B53/2   <- as written in C64  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=355935.3826
    E  =C64/sum($C$64:$C$75)   <- as written in E64  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.063065424
[65] A="Côte d'Ivoire" | B="2019 (1)" | D="No"
    C  =B54/2   <- as written in C65  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=739249.8286
    E  =C65/sum($C$64:$C$75)   <- as written in E65  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.1309819314
[66] A="Guinea" | B="2019 (1)" | D="Yes"
    C  =B55/2   <- as written in C66  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=516376.6687
    E  =C66/sum($C$64:$C$75)   <- as written in E66  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.09149276847
[67] A="Kenya" | B="2019 (1)" | D="No"
    C  =B56/2   <- as written in C67  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=304054.1238
    E  =C67/sum($C$64:$C$75)   <- as written in E67  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.05387298697
[68] A="Mali" | B="2019 (1)" | D="Yes"
    C  =B57   <- as written in C68  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=723324.063
    E  =C68/sum($C$64:$C$75)   <- as written in E68  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.1281601688
[69] A="Niger" | B="2019 (1)" | D="Yes"
    C  =B58/2   <- as written in C69  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=544675.4226
    E  =C69/sum($C$64:$C$75)   <- as written in E69  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.09650680473
[71] A="Burkina Faso" | B="2019 (2)" | D="No"
    C  =C64   <- as written in C71  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=355935.3826
    E  =C71/sum($C$64:$C$75)   <- as written in E71  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.063065424
[72] A="Côte d'Ivoire" | B="2019 (2)" | D="Yes"
    C  =C65   <- as written in C72  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=739249.8286
    E  =C72/sum($C$64:$C$75)   <- as written in E72  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.1309819314
[73] A="Guinea" | B="2019 (2)" | D="Yes"
    C  =C66   <- as written in C73  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=516376.6687
    E  =C73/sum($C$64:$C$75)   <- as written in E73  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.09149276847
[74] A="Kenya" | B="2019 (2)" | D="No" [note]
    C  =C67   <- as written in C74  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=304054.1238
    E  =C74/sum($C$64:$C$75)   <- as written in E74  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.05387298697
[75] A="Niger" | B="2019 (2)" | D="Yes"
    C  =C69   <- as written in C75  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=544675.4226
    E  =C75/sum($C$64:$C$75)   <- as written in E75  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.09650680473
[77] A="Percent of countries with at least one coverage survey" [note]
    D  =5/6   <- as written in D77  fmt 0%
        values: D=0.8333333333
[78] A="Percent of spending with coverage survey"
    D  =SUMIF(D64:D75,"Yes",E64:E75)   <- as written in D78  fmt 0%
        values: D=0.6982066706
[79] A="Percent of spending without coverage survey"
    D  =1-D78   <- as written in D79  fmt 0%
        values: D=0.3017933294
[81] A="HKI 2020 VAS expenditures"
[82] A="Source" | B="HKI's spending on VAS campaigns, 2018-2020"
[84] A="Burkina Faso"
    B  entered values: B=794145  fmt "$"#,##0
[85] A="Côte d'Ivoire"
    B  entered values: B=1015907  fmt "$"#,##0
[86] A="Guinea"
    B  entered values: B=1274493  fmt "$"#,##0
[87] A="Kenya"
    B  entered values: B=631163  fmt "$"#,##0
[88] A="Mali"
    B  entered values: B=1088508  fmt "$"#,##0
[89] A="Niger"
    B  entered values: B=1036926  fmt "$"#,##0
[90] A="Nigeria"
    B  entered values: B=493004  fmt "$"#,##0
[91] A="DRC"
    B  entered values: B=32476  fmt "$"#,##0
[92] A="Regional and global support"
    B  entered values: B=1259158  fmt "$"#,##0
[93] A="Total"
    B  =SUM(B84:B92)   <- as written in B93  fmt "$"#,##0
        values: B=7625780
[95] A="HKI 2020 VAS expenditures, allocated at country-level"
[96] B="HKI 2020 VAS expenditures per country (with regional and global support costs allocated proportionally)"
[97] A="Burkina Faso"
    B  =B84+(B84/sum(B$84:B$91)*B$92)   <- as written in B97  fmt "$"#,##0
        values: B=951206.9443
[98] A="Côte d'Ivoire"
    B  =B85+(B85/sum(B$84:B$91)*B$92)   <- as written in B98  fmt "$"#,##0
        values: B=1216827.901
[99] A="Guinea"
    B  =B86+(B86/sum(B$84:B$91)*B$92)   <- as written in B99  fmt "$"#,##0
        values: B=1526555.72
[100] A="Kenya"
    B  =B87+(B87/sum(B$84:B$91)*B$92)   <- as written in B100  fmt "$"#,##0
        values: B=755991.1963
[101] A="Mali"
    B  =B88+(B88/sum(B$84:B$91)*B$92)   <- as written in B101  fmt "$"#,##0
        values: B=1303787.556
[102] A="Niger"
    B  =B89+(B89/sum(B$84:B$91)*B$92)   <- as written in B102  fmt "$"#,##0
        values: B=1242003.931
[103] A="Nigeria"
    B  =B90+(B90/sum(B$84:B$91)*B$92)   <- as written in B103  fmt "$"#,##0
        values: B=590507.8145
[104] A="DRC"
    B  =B91+(B91/sum(B$84:B$91)*B$92)   <- as written in B104  fmt "$"#,##0
        values: B=38898.9375
[105] A="Total"
    B  =SUM(B97:B104)   <- as written in B105  fmt "$"#,##0
        values: B=7625780
[107] A="Comprehensiveness of 2020 coverage surveys"
[108] A="Location" | B="Year (round)" | C="Estimated spending" [note] | D="Have we seen a coverage survey?" | E="Proportion of VAS campaign spending"
[109] A="Burkina Faso" | B="2020 (1)" | D="No"
    C  =B97/2   <- as written in C109  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=475603.4721
    E  =C109/sum(C$109:C$121)   <- as written in E109  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.06268761408
[110] A="Côte d'Ivoire" | B="2020 (1)" | D="No"
    C  =B98/2   <- as written in C110  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=608413.9503
    E  =C110/sum(C$109:C$121)   <- as written in E110  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.0801928942
[111] A="Guinea" | B="2020 (1)" | D="Yes"
    C  =B99/2   <- as written in C111  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=763277.8599
    E  =C111/sum(C$109:C$121)   <- as written in E111  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.1006049592
[112] A="Kenya" | B="2020 (1)" | D="No"
    C  =B100/2   <- as written in C112  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=377995.5981
    E  =C112/sum(C$109:C$121)   <- as written in E112  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.04982226491
[113] A="Mali" | B="2020 (1)" | D="No"
    C  =B101/2   <- as written in C113  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=651893.7779
    E  =C113/sum(C$109:C$121)   <- as written in E113  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.08592381672
[114] A="Niger" | B="2020 (1)" | D="No"
    C  =B102   <- as written in C114  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=1242003.931
    E  =C114/sum(C$109:C$121)   <- as written in E114  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.1637041521
[115] A="Nigeria" | B="2020 (1)" | D="Yes"
    C  =B103   <- as written in C115  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=590507.8145
    E  =C115/sum(C$109:C$121)   <- as written in E115  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.07783274967
[117] A="Burkina Faso" | B="2020 (2)" | D="Yes"
    C  =C109   <- as written in C117  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=475603.4721
    E  =C117/sum(C$109:C$121)   <- as written in E117  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.06268761408
[118] A="Côte d'Ivoire" | B="2020 (2)" | D="Yes"
    C  =C110   <- as written in C118  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=608413.9503
    E  =C118/sum(C$109:C$121)   <- as written in E118  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.0801928942
[119] A="Guinea" | B="2020 (2)" | D="Yes"
    C  =C111   <- as written in C119  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=763277.8599
    E  =C119/sum(C$109:C$121)   <- as written in E119  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.1006049592
[120] A="Kenya" | B="2020 (2)" | D="Yes"
    C  =C112   <- as written in C120  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=377995.5981
    E  =C120/sum(C$109:C$121)   <- as written in E120  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.04982226491
[121] A="Mali" | B="2020 (2)" | D="Yes"
    C  =C113   <- as written in C121  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=651893.7779
    E  =C121/sum(C$109:C$121)   <- as written in E121  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.08592381672
[123] A="Percent of countries with at least one coverage survey" [note]
    D  =6/7   <- as written in D123  fmt 0%
        values: D=0.8571428571
[124] A="Percent of spending with coverage survey"
    D  =sumif(D109:D121,"Yes",E109:E121)   <- as written in D124  fmt 0%
        values: D=0.557669258
[125] A="Percent of spending without coverage survey"
    D  =1-D124   <- as written in D125  fmt 0%
        values: D=0.442330742
[127] A="HKI 2021 VAS expenditures"
[128] A="Source" | B="Helen Keller's spending on VAS campaigns, 2018-2021 [2022], sheet "Summary [2021]""
[129] A="Country" | B="Amount" [note] | C="% of total"
[130] A="Burkina Faso"
    B  entered values: B=1212264.339  fmt "$"#,##0
    C  entered values: C=0.08013210961  fmt 0%
[131] A="Cameroon"
    B  entered values: B=1540473.63  fmt "$"#,##0
    C  entered values: C=0.1018271327  fmt 0%
[132] A="Côte d'Ivoire"
    B  entered values: B=2202689.3  fmt "$"#,##0
    C  entered values: C=0.1456003734  fmt 0%
[133] A="DRC"
    B  entered values: B=1525241.85  fmt "$"#,##0
    C  entered values: C=0.100820294  fmt 0%
[134] A="Guinea"
    B  entered values: B=846207.01  fmt "$"#,##0
    C  entered values: C=0.0559352863  fmt 0%
[135] A="Kenya"
    B  entered values: B=1069216.85  fmt "$"#,##0
    C  entered values: C=0.07067650104  fmt 0%
[136] A="Mali"
    B  entered values: B=1670132.21  fmt "$"#,##0
    C  entered values: C=0.1103977186  fmt 0%
[137] A="Niger"
    B  entered values: B=2113725.33  fmt "$"#,##0
    C  entered values: C=0.1397197495  fmt 0%
[138] A="Nigeria"
    B  entered values: B=1927802.73  fmt "$"#,##0
    C  entered values: C=0.1274300453  fmt 0%
[139] A="Sierra Leone"
    B  entered values: B=0  fmt "$"#,##0
    C  entered values: C=0  fmt 0%
[140] A="Senegal"
    B  entered values: B=0  fmt "$"#,##0
    C  entered values: C=0  fmt 0%
[141] A="Management"
    B  entered values: B=1020568.53  fmt "$"#,##0
    C  entered values: C=0.06746078943  fmt 0%
[142] A="Total"
    B  =SUM(B128:B141)   <- as written in B142  fmt "$"#,##0
        values: B=15128321.78
    C  entered values: C=1  fmt 0%
[143] A="HKI 2021 VAS expenditures, allocated at country-level"
[144] B="HKI 2021 VAS expenditures per country (with management costs allocated proportionally)"
[145] A="Burkina Faso"
    B  =B130+(B130/sum(B$130:B$138)*B$141)   <- as written in B145  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1299960.715
    C  =B145/B$154   <- as written in C145  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.08592894401
[146] A="Cameroon"
    B  =B131+(B131/sum(B$130:B$138)*B$141)   <- as written in B146  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1651912.984
    C  =B146/B$154   <- as written in C146  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1091934061
[147] A="Côte d'Ivoire"
    B  =B132+(B132/sum(B$130:B$138)*B$141)   <- as written in B147  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2362033.977
    C  =B147/B$154   <- as written in C147  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1561332454
[148] A="DRC"
    B  =B133+(B133/sum(B$130:B$138)*B$141)   <- as written in B148  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1635579.322
    C  =B148/B$154   <- as written in C148  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1081137317
[149] A="Guinea"
    B  =B134+(B134/sum(B$130:B$138)*B$141)   <- as written in B149  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=907422.4445
    C  =B149/B$154   <- as written in C149  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.05998169907
[150] A="Kenya"
    B  =B135+(B135/sum(B$130:B$138)*B$141)   <- as written in B150  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1146565.032
    C  =B150/B$154   <- as written in C150  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.07578930756
[151] A="Mali"
    B  =B136+(B136/sum(B$130:B$138)*B$141)   <- as written in B151  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1790951.191
    C  =B151/B$154   <- as written in C151  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1183839964
[152] A="Niger"
    B  =B137+(B137/sum(B$130:B$138)*B$141)   <- as written in B152  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2266634.267
    C  =B152/B$154   <- as written in C152  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1498272115
[153] A="Nigeria"
    B  =B138+(B138/sum(B$130:B$138)*B$141)   <- as written in B153  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2067261.846
    C  =B153/B$154   <- as written in C153  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1366484582
[154] A="Total"
    B  =SUM(B145:B153)   <- as written in B154  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=15128321.78
    C  =B154/B$154   <- as written in C154  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1
[156] A="Comprehensiveness of 2021 coverage surveys"
[157] A="Location" | B="Year (round)" | C="Estimated spending" [note] | D="Have we seen a coverage survey?" | E="Proportion of VAS campaign spending"
[158] A="Burkina Faso" | B="2021 (1)" | D="No"
    C  =B145/2   <- as written in C158  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=649980.3575
    E  =C158/sum(C$158:C$175)   <- as written in E158  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.042964472
[159] A="Côte d'Ivoire" | B="2021 (1)" | D="No"
    C  =B147/2   <- as written in C159  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=1181016.988
    E  =C159/sum(C$158:C$175)   <- as written in E159  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.0780666227
[160] A="DRC" | B="2021 (1)" | D="No"
    C  =B148/2   <- as written in C160  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=817789.6611
    E  =C160/sum(C$158:C$175)   <- as written in E160  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.05405686586
[161] A="Guinea" | B="2021 (1)" | D="No"
    C  =B149/2   <- as written in C161  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=453711.2222
    E  =C161/sum(C$158:C$175)   <- as written in E161  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.02999084954
[162] A="Kenya" | B="2021 (1)" | D="No"
    C  =B150/2   <- as written in C162  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=573282.5161
    E  =C162/sum(C$158:C$175)   <- as written in E162  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.03789465378
[163] A="Mali" | B="2021 (1)" | D="Yes" [note]
    C  =B151/2   <- as written in C163  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=895475.5956
    E  =C163/sum(C$158:C$175)   <- as written in E163  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.05919199821
[164] A="Niger" | B="2021 (1)" | D="No"
    C  =B152/2   <- as written in C164  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=1133317.134
    E  =C164/sum(C$158:C$175)   <- as written in E164  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.07491360576
[165] A="Nigeria" | B="2021 (1)" | D="No"
    C  =B153/2   <- as written in C165  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=1033630.923
    E  =C165/sum(C$158:C$175)   <- as written in E165  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.06832422909
[167] A="Burkina Faso" | B="2021 (2)" | D="Yes" [note]
    C  =C158   <- as written in C167  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=649980.3575
    E  =C167/sum(C$158:C$175)   <- as written in E167  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.042964472
[168] A="Cameroon" | B="2021 (2)" | D="Yes"
    C  =B146   <- as written in C168  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=1651912.984
    E  =C168/sum(C$158:C$175)   <- as written in E168  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.1091934061
[169] A="Côte d'Ivoire" | B="2021 (2)" | D="Yes" [note]
    C  =C159   <- as written in C169  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=1181016.988
    E  =C169/sum(C$158:C$175)   <- as written in E169  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.0780666227
[170] A="DRC" | B="2021 (2)" | D="No"
    C  =C160   <- as written in C170  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=817789.6611
    E  =C170/sum(C$158:C$175)   <- as written in E170  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.05405686586
[171] A="Guinea" | B="2021 (2)" | D="Yes" [note]
    C  =C161   <- as written in C171  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=453711.2222
    E  =C171/sum(C$158:C$175)   <- as written in E171  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.02999084954
[172] A="Kenya" | B="2021 (2)" | D="No"
    C  =C162   <- as written in C172  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=573282.5161
    E  =C172/sum(C$158:C$175)   <- as written in E172  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.03789465378
[173] A="Mali" | B="2021 (2)" | D="No"
    C  =C163   <- as written in C173  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=895475.5956
    E  =C173/sum(C$158:C$175)   <- as written in E173  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.05919199821
[174] A="Niger" | B="2021 (2)" | D="Yes" [note]
    C  =C164   <- as written in C174  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=1133317.134
    E  =C174/sum(C$158:C$175)   <- as written in E174  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.07491360576
[175] A="Nigeria" | B="2021 (2)" | D="Yes" [note]
    C  =C165   <- as written in C175  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=1033630.923
    E  =C175/sum(C$158:C$175)   <- as written in E175  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.06832422909
[176] D="check"
    E  =SUM(E158:E175)   <- as written in E176  fmt 0%
        values: E=1
[177] A="Percent of countries with at least one coverage survey"
    D  =7/9   <- as written in D177  fmt 0%
        values: D=0.7777777778
[178] A="Percent of spending with coverage survey"
    D  =sumif(D158:D175,"Yes",E158:E175)   <- as written in D178  fmt 0%
        values: D=0.4626451834
[179] A="Percent of spending without coverage survey"
    D  =1-D178   <- as written in D179  fmt 0%
        values: D=0.5373548166
[182] A="Comprehensiveness of 2018-21 coverage surveys"
[184] A="Percent of spending with coverage survey"
    D  =((D34*sum(C22:C30))+(D78*sum(C64:C75))+(D124*sum(C109:C121))+(D178*sum(C158:C175)))/(sum(C22:C30)+sum(C64:C75)+sum(C109:C121)+sum(C158:C175))   <- as written in D184  fmt 0%
        values: D=0.541416057
[185] A="Percent of spending without coverage survey"
    D  =1-D184   <- as written in D185  fmt 0%
        values: D=0.458583943
[188] A="Comprehensiveness of 2022 surveys (incomplete, as 2022 is ongoing)"
[189] A="Location" | B="Year (round)" | C="Estimated spending" [note] | D="Have we seen a coverage survey?" | E="Proportion of VAS campaign spending"
[190] A="Cameroon" | B="2022 (1)" | C="We have not yet received spending information through 2022." | D="Yes" [note]
    E  =C190   <- as written in E190
        values: E=We have not yet received spending inform…
[191] A="DRC" | B="2022 (1)" | C="We have not yet received spending information through 2022." | D="Yes" [note]
    E  =C191   <- as written in E191
        values: E=We have not yet received spending inform…
[192] A="Kenya" | B="2022 (1)" | C="We have not yet received spending information through 2022." | D="Yes" [note]
    E  =C192   <- as written in E192
        values: E=We have not yet received spending inform…
```
