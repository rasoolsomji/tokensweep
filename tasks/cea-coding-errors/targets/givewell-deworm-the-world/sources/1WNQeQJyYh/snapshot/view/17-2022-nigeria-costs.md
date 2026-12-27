# 2022 Nigeria costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Source:" | C="https://files.givewell.org/files/DWDA%202009/DtWI/DTW%20Nigeria%20CPC%20Model%202022.xlsx"
[3] B="Cross Rivers State, Nigeria 2022 Cost per Child Analysis"
[6] C="I. Results"
[7] C="Cost per Child"
[8] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency"
[9] C="DtWI"
    D  =E23   <- as written in D9  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: D=273158
    E,G  =D9/$D$39   <- as written in E9  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: E=0.5150455259, G=231.2601796
    F  =E34   <- as written in F9  (pattern 3 of 3 in this row)  fmt [$₦]#,##0
        values: F=122650455.1
[10] C="Partners (WHO)"
    D  =D23   <- as written in D10  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: D=21791
    E,G  =D10/$D$39   <- as written in E10  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: E=0.04108741847, G=18.4486289
    F  =D34   <- as written in F10  (pattern 3 of 3 in this row)  fmt [$₦]#,##0
        values: F=9784359.477
[11] C="Total"
    D:G  =SUM(D9:D10)   <- as written in D11  fmt "$"#,##0.00
        values: D=294949, E=0.5561329444, F=132434814.5, G=249.7088085
[14] C="Cost by Program Area (USD)"
[15] C="Cost Category" | D="Partners (WHO/RTI)" | E="DtWI" | F="Total" | G="Percentage"
[16] C="Policy & Advocacy"
    D:E  entered values: D=0, E=19249  fmt "$"#,##0
    F  =SUM(D16:E16)   <- as written in F16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: F=19249
    G  =F16/$F$23   <- as written in G16  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.06526213006
[17] C="Prevalence Surveys"
    D:E  entered values: D=5880, E=7500  fmt "$"#,##0
    F  =SUM(D17:E17)   <- as written in F17  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: F=13380
    G  =F17/$F$23   <- as written in G17  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.04536377475
[18] C="Drug Procurement and Management"
    D:E  entered values: D=15911, E=2780  fmt "$"#,##0
    F  =SUM(D18:E18)   <- as written in F18  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: F=18691
    G  =F18/$F$23   <- as written in G18  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.06337027757
[19] C="Training and Distribution"
    D:E  entered values: D=0, E=36832  fmt "$"#,##0
    F  =SUM(D19:E19)   <- as written in F19  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: F=36832
    G  =F19/$F$23   <- as written in G19  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.124875826
[20] C="Public Mobilization and Community Sensitization"
    D:E  entered values: D=0, E=2488  fmt "$"#,##0
    F  =SUM(D20:E20)   <- as written in F20  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: F=2488
    G  =F20/$F$23   <- as written in G20  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.008435356621
[21] C="Monitoring and Evaluation"
    D:E  entered values: D=0, E=99011  fmt "$"#,##0
    F  =SUM(D21:E21)   <- as written in F21  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: F=99011
    G  =F21/$F$23   <- as written in G21  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.3356885428
[22] C="Program Management and Planning"
    D:E  entered values: D=0, E=105298  fmt "$"#,##0
    F  =SUM(D22:E22)   <- as written in F22  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: F=105298
    G  =F22/$F$23   <- as written in G22  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.3570040922
[23] C="Total"
    D:F  =SUM(D16:D22)   <- as written in D23  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=21791, E=273158, F=294949
    G  =F23/$F$23   <- as written in G23  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[25] C="Cost by Program Area (local currency)"
[26] C="Cost Category" | D="Partners (WHO)" | E="DtWI" | F="Total" | G="Percentage"
[27] C="Policy & Advocacy"
    D:E  =D16*$D$40   <- as written in D27  (pattern 1 of 3 in this row)  fmt [$₦]#,##0
        values: D=0, E=8642978.091
    F  =SUM(D27:E27)   <- as written in F27  (pattern 2 of 3 in this row)  fmt [$₦]#,##0
        values: F=8642978.091
    G  =F27/$F$34   <- as written in G27  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.06526213006
[28] C="Prevalence Surveys"
    D:E  =D17*$D$40   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$₦]#,##0
        values: D=2640174.096, E=3367569
    F  =SUM(D28:E28)   <- as written in F28  (pattern 2 of 3 in this row)  fmt [$₦]#,##0
        values: F=6007743.096
    G  =F28/$F$34   <- as written in G28  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.04536377475
[29] C="Drug Procurement and Management"
    D:E  =D18*$D$40   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$₦]#,##0
        values: D=7144185.381, E=1248245.576
    F  =SUM(D29:E29)   <- as written in F29  (pattern 2 of 3 in this row)  fmt [$₦]#,##0
        values: F=8392430.957
    G  =F29/$F$34   <- as written in G29  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.06337027757
[30] C="Training and Distribution"
    D:E  =D19*$D$40   <- as written in D30  (pattern 1 of 3 in this row)  fmt [$₦]#,##0
        values: D=0, E=16537906.85
    F  =SUM(D30:E30)   <- as written in F30  (pattern 2 of 3 in this row)  fmt [$₦]#,##0
        values: F=16537906.85
    G  =F30/$F$34   <- as written in G30  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.124875826
[31] C="Public Mobilization and Community Sensitization"
    D:E  =D20*$D$40   <- as written in D31  (pattern 1 of 3 in this row)  fmt [$₦]#,##0
        values: D=0, E=1117134.89
    F  =SUM(D31:E31)   <- as written in F31  (pattern 2 of 3 in this row)  fmt [$₦]#,##0
        values: F=1117134.89
    G  =F31/$F$34   <- as written in G31  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.008435356621
[32] C="Monitoring and Evaluation"
    D:E  =D21*$D$40   <- as written in D32  (pattern 1 of 3 in this row)  fmt [$₦]#,##0
        values: D=0, E=44456849.9
    F  =SUM(D32:E32)   <- as written in F32  (pattern 2 of 3 in this row)  fmt [$₦]#,##0
        values: F=44456849.9
    G  =F32/$F$34   <- as written in G32  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3356885428
[33] C="Program Management and Planning"
    D:E  =D22*$D$40   <- as written in D33  (pattern 1 of 3 in this row)  fmt [$₦]#,##0
        values: D=0, E=47279770.74
    F  =SUM(D33:E33)   <- as written in F33  (pattern 2 of 3 in this row)  fmt [$₦]#,##0
        values: F=47279770.74
    G  =F33/$F$34   <- as written in G33  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3570040922
[34] C="Total"
    D:F  =SUM(D27:D33)   <- as written in D34  (pattern 1 of 2 in this row)  fmt [$₦]#,##0
        values: D=9784359.477, E=122650455.1, F=132434814.5
    G  =F34/$F$34   <- as written in G34  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[38] C="II. Assumptions"
[39] C="Approximate # children treated" | F="STH" | G="SCH"
    D  entered values: D=530357  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[40] C="Exchange rate"
    D  entered values: D=449.0092  fmt 0.00
    F  entered values: F=530357  fmt #,##0
    G  entered values: G=0  fmt 0
    E  EMPTY (no value, no formula)
[41] C="Number of LGAs reached"
    D  entered values: D=9
[44] B="Rivers State, Nigeria 2022 Cost per Child Analysis" | L="Rivers State, Nigeria 2022 Cost per Child Analysis"
[45] B="May costing model" | L="November costing model"
[47] C="I. Results" | M="I. Results"
[48] C="Cost per Child" | M="Cost per Child"
[49] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency" | M="Expensing Party" | N="Sum Total" | O="Cost per Child, USD" | P="Sum Total, local currency" | Q="Cost per child, local currency"
[50] C="DtWI" | F="₦226,139,396" | G="₦180.45" | M="DtWI" | P="₦111,452,364" | Q="₦247.76"
    D,N  entered values: D=503640, N=248218  fmt "$"#,##0
    E,O  entered values: E=0.4, O=0.55  fmt "$"#,##0.00
    H:L  EMPTY (no value, no formula)
[51] C="Partners (WHO)" | F="₦19,579,081" | G="₦15.62" | M="Partners (WHO)" | P="₦8,757,940" | Q="₦19.47"
    D,N  entered values: D=43605, N=19505  fmt "$"#,##0
    E,O  entered values: E=0.03, O=0.04  fmt "$"#,##0.00
    H:L  EMPTY (no value, no formula)
[52] C="Total" | F="₦245,718,477" | G="₦196.08" | M="Total" | P="₦120,210,304" | Q="₦267.23"
    D,N  entered values: D=547245, N=267723  fmt "$"#,##0
    E,O  entered values: E=0.44, O=0.6  fmt "$"#,##0.00
    H:L  EMPTY (no value, no formula)
[55] C="Cost by Program Area (USD)" | M="Cost by Program Area (USD)"
[56] C="Cost Category" | D="Partners (WHO/CIFF)" | E="DtWI" | F="Total" | G="Percentage" | M="Cost Category" | N="Partners (WHO/CIFF)" | O="DtWI" | P="Total" | Q="Percentage"
[57] C="Policy & Advocacy" | M="Policy & Advocacy"
    D:F,N:P  entered values: D=0, E=24247, F=24247, N=0, O=7828, P=7828  fmt "$"#,##0
    G,Q  entered values: G=0.04, Q=0.03  fmt 0%
    H:L  EMPTY (no value, no formula)
[58] C="Prevalence Surveys" | M="Prevalence Surveys"
    D:F,N:P  entered values: D=6010, E=4969, F=10979, N=6010, O=4969, P=10979  fmt "$"#,##0
    G,Q  entered values: G=0.02, Q=0.04  fmt 0%
    H:L  EMPTY (no value, no formula)
[59] C="Drug Procurement and Management" | M="Drug Procurement and Management"
    D:F,N:P  entered values: D=37595, E=8033, F=45628, N=13495, O=1111, P=14606  fmt "$"#,##0
    G,Q  entered values: G=0.08, Q=0.05  fmt 0%
    H:L  EMPTY (no value, no formula)
[60] C="Training and Distribution" | M="Training and Distribution"
    D:F,N:P  entered values: D=0, E=199691, F=199691, N=0, O=39933, P=39933  fmt "$"#,##0
    G,Q  entered values: G=0.36, Q=0.15  fmt 0%
    H:L  EMPTY (no value, no formula)
[61] C="Public Mobilization and Community Sensitization" | M="Public Mobilization and Community Sensitization"
    D:F,N:P  entered values: D=0, E=12427, F=12427, N=0, O=4996, P=4996  fmt "$"#,##0
    G,Q  entered values: G=0.02, Q=0.02  fmt 0%
    H:L  EMPTY (no value, no formula)
[62] C="Monitoring and Evaluation" | M="Monitoring and Evaluation"
    D:F,N:P  entered values: D=0, E=137098, F=137098, N=0, O=58293, P=58293  fmt "$"#,##0
    G,Q  entered values: G=0.25, Q=0.22  fmt 0%
    H:L  EMPTY (no value, no formula)
[63] C="Program Management and Planning" | M="Program Management and Planning"
    D:F,N:P  entered values: D=0, E=117175, F=117175, N=0, O=131088, P=131088  fmt "$"#,##0
    G,Q  entered values: G=0.21, Q=0.49  fmt 0%
    H:L  EMPTY (no value, no formula)
[64] C="Total" | M="Total"
    D:F,N:P  entered values: D=43605, E=503640, F=547245, N=19505, O=248218, P=267723  fmt "$"#,##0
    G,Q  entered values: G=1, Q=1  fmt 0%
    H:L  EMPTY (no value, no formula)
[66] C="Cost by Program Area (local currency)" | M="Cost by Program Area (local currency)"
[67] C="Cost Category" | D="Partners (WHO/CIFF)" | E="DtWI" | F="Total" | G="Percentage" | M="Cost Category" | N="Partners (WHO/CIFF)" | O="DtWI" | P="Total" | Q="Percentage"
[68] C="Policy & Advocacy" | D="₦0" | E:F="₦10,887,145" | M="Policy & Advocacy" | N="₦0" | O:P="₦3,514,850"
    G,Q  entered values: G=0.04, Q=0.03  fmt 0%
[69] C="Prevalence Surveys" | D="₦2,698,550" | E="₦2,231,131" | F="₦4,929,681" | M="Prevalence Surveys" | N="₦2,698,550" | O="₦2,231,131" | P="₦4,929,681"
    G,Q  entered values: G=0.02, Q=0.04  fmt 0%
[70] C="Drug Procurement and Management" | D="₦16,880,531" | E="₦3,606,897" | F="₦20,487,428" | M="Drug Procurement and Management" | N="₦6,059,390" | O="₦498,850" | P="₦6,558,240"
    G,Q  entered values: G=0.08, Q=0.05  fmt 0%
[71] C="Training and Distribution" | D="₦0" | E:F="₦89,663,256" | M="Training and Distribution" | N="₦0" | O:P="₦17,930,316"
    G,Q  entered values: G=0.36, Q=0.15  fmt 0%
[72] C="Public Mobilization and Community Sensitization" | D="₦0" | E:F="₦5,579,847" | M="Public Mobilization and Community Sensitization" | N="₦0" | O:P="₦2,243,254"
    G,Q  entered values: G=0.02, Q=0.02  fmt 0%
[73] C="Monitoring and Evaluation" | D="₦0" | E:F="₦61,558,373" | M="Monitoring and Evaluation" | N="₦0" | O:P="₦26,174,140"
    G,Q  entered values: G=0.25, Q=0.22  fmt 0%
[74] C="Program Management and Planning" | D="₦0" | E:F="₦52,612,747" | M="Program Management and Planning" | N="₦0" | O:P="₦58,859,823"
    G,Q  entered values: G=0.21, Q=0.49  fmt 0%
[75] C="Total" | D="₦19,579,081" | E="₦226,139,396" | F="₦245,718,477" | M="Total" | N="₦8,757,940" | O="₦111,452,364" | P="₦120,210,304"
    G,Q  entered values: G=1, Q=1  fmt 0%
[79] C="II. Assumptions" | M="II. Assumptions"
[80] C="Approximate # children treated" | F="STH" | G="SCH" | M="Approximate # children treated" | P="STH" | Q="SCH"
    D,N  entered values: D=1253172, N=449841  fmt #,##0
[81] C="Exchange rate" | M="Exchange rate"
    D,G,N,Q  entered values: D=449.01, G=0, N=449.01, Q=0
    F,P  entered values: F=1253172, P=449841  fmt #,##0
    E,H:L,O  EMPTY (no value, no formula)
[82] C="Number of LGAs reached" | M="Number of LGAs reached"
    D,N  entered values: D=16, N=6
[86] C="III. Weighted Average"
[87] D="# of Children Dewormed" | E="Cost per Child"
[88] C="May Round"
    D  entered values: D=1253172  fmt #,##0
    E  entered values: E=0.44  fmt "$"#,##0.00
[89] C="Nov Round"
    D  entered values: D=449841  fmt #,##0
    E  entered values: E=0.6  fmt "$"#,##0.00
[90] C="Weighted average cost per child (May & Nov)"
    D  entered values: D=0.48  fmt "$"#,##0.00
[93] B="Lagos, Nigeria 2022 Cost per Child Analysis" | L="Lagos, Nigeria 2022 Cost per Child Analysis"
[94] B="May costing model" | L="November costing model"
[96] C="I. Results" | M="I. Results"
[97] C="Cost per Child" | M="Cost per Child"
[98] C="Expensing Party" | D="Sum Total" | E="Cost per Child, USD" | F="Sum Total, local currency" | G="Cost per child, local currency" | M="Expensing Party" | N="Sum Total" | O="Cost per Child, USD" | P="Sum Total, local currency" | Q="Cost per child, local currency"
[99] C="DtWI" | F="₦68,754,207" | G="₦162.32" | M="DtWI" | Q="₦171.45"
    D,N,P  entered values: D=153124, N=453833, P=203775555  fmt "$"#,##0
    E,O  entered values: E=0.36, O=0.38  fmt "$"#,##0.00
    H:L  EMPTY (no value, no formula)
[100] C="Partners (WHO)" | F="₦5,706,019" | G="₦13.47" | M="Partners (WHO)" | Q="₦13.47"
    D,N,P  entered values: D=12708, N=35656, P=16009901  fmt "$"#,##0
    E,O  entered values: E=0.03, O=0.03  fmt "$"#,##0.00
    H:L  EMPTY (no value, no formula)
[101] C="Total" | F="₦74,460,226" | G="₦175.79" | M="Total" | Q="₦184.92"
    D,N,P  entered values: D=165832, N=489489, P=219785456  fmt "$"#,##0
    E,O  entered values: E=0.39, O=0.41  fmt "$"#,##0.00
    H:L  EMPTY (no value, no formula)
[104] C="Cost by Program Area (USD)" | M="Cost by Program Area (USD)"
[105] C="Cost Category" | D="Partners (WHO)" | E="DtWI" | F="Total" | G="Percentage" | M="Cost Category" | N="Partners (WHO)" | O="DtWI" | P="Total" | Q="Percentage"
[106] C="Policy & Advocacy" | M="Policy & Advocacy"
    D:F,N:P  entered values: D=0, E=4923, F=4923, N=0, O=24744, P=24744  fmt "$"#,##0
    G,Q  entered values: G=0.03, Q=0.05  fmt 0%
    H:L  EMPTY (no value, no formula)
[107] C="Prevalence Surveys" | M="Prevalence Surveys"
    D:F,N:P  entered values: D=0, E=6837, F=6837, N=0, O=6837, P=6837  fmt "$"#,##0
    G,Q  entered values: G=0.04, Q=0.01  fmt 0%
    H:L  EMPTY (no value, no formula)
[108] C="Drug Procurement and Management" | M="Drug Procurement and Management"
    D:F,N:P  entered values: D=12708, E=1474, F=14182, N=35656, O=5944, P=41600  fmt "$"#,##0
    G,Q  entered values: G=0.09, Q=0.08  fmt 0%
    H:L  EMPTY (no value, no formula)
[109] C="Training and Distribution" | M="Training and Distribution"
    D:F,N:P  entered values: D=0, E=7245, F=7245, N=0, O=110526, P=110526  fmt "$"#,##0
    G,Q  entered values: G=0.04, Q=0.23  fmt 0%
    H:L  EMPTY (no value, no formula)
[110] C="Public Mobilization and Community Sensitization" | M="Public Mobilization and Community Sensitization"
    D:F,N:P  entered values: D=0, E=1475, F=1475, N=0, O=10735, P=10735  fmt "$"#,##0
    G,Q  entered values: G=0.01, Q=0.02  fmt 0%
    H:L  EMPTY (no value, no formula)
[111] C="Monitoring and Evaluation" | M="Monitoring and Evaluation"
    D:F,N:P  entered values: D=0, E=38927, F=38927, N=0, O=91189, P=91189  fmt "$"#,##0
    G,Q  entered values: G=0.23, Q=0.19  fmt 0%
    H:L  EMPTY (no value, no formula)
[112] C="Program Management and Planning" | M="Program Management and Planning"
    D:F,N:P  entered values: D=0, E=92243, F=92243, N=0, O=203858, P=203858  fmt "$"#,##0
    G,Q  entered values: G=0.56, Q=0.42  fmt 0%
    H:L  EMPTY (no value, no formula)
[113] C="Total" | M="Total"
    D:F,N:P  entered values: D=12708, E=153124, F=165832, N=35656, O=453833, P=489489  fmt "$"#,##0
    G,Q  entered values: G=1, Q=1  fmt 0%
    H:L  EMPTY (no value, no formula)
[115] C="Cost by Program Area (local currency)" | M="Cost by Program Area (local currency)"
[116] C="Cost Category" | D="Partners (WHO)" | E="DtWI" | F="Total" | G="Percentage" | M="Cost Category" | N="Partners (WHO)" | O="DtWI" | P="Total" | Q="Percentage"
[117] C="Policy & Advocacy" | D="₦0" | E:F="₦2,210,476" | M="Policy & Advocacy" | N="₦0" | O:P="₦11,110,303"
    G,Q  entered values: G=0.03, Q=0.05  fmt 0%
[118] C="Prevalence Surveys" | D="₦0" | E:F="₦3,069,881" | M="Prevalence Surveys" | N="₦0" | O:P="₦3,069,881"
    G,Q  entered values: G=0.04, Q=0.01  fmt 0%
[119] C="Drug Procurement and Management" | D="₦5,706,019" | E="₦661,841" | F="₦6,367,860" | M="Drug Procurement and Management" | N="₦16,009,901" | O="₦2,668,915" | P="₦18,678,816"
    G,Q  entered values: G=0.09, Q=0.08  fmt 0%
[120] C="Training and Distribution" | D="₦0" | E:F="₦3,253,077" | M="Training and Distribution" | N="₦0" | O:P="₦49,627,279"
    G,Q  entered values: G=0.04, Q=0.23  fmt 0%
[121] C="Public Mobilization and Community Sensitization" | D="₦0" | E:F="₦662,290" | M="Public Mobilization and Community Sensitization" | N="₦0" | O:P="₦4,820,122"
    G,Q  entered values: G=0.01, Q=0.02  fmt 0%
[122] C="Monitoring and Evaluation" | D="₦0" | E:F="₦17,478,612" | M="Monitoring and Evaluation" | N="₦0" | O:P="₦40,944,773"
    G,Q  entered values: G=0.23, Q=0.19  fmt 0%
[123] C="Program Management and Planning" | D="₦0" | E:F="₦41,418,029" | M="Program Management and Planning" | N="₦0" | O:P="₦91,534,281"
    G,Q  entered values: G=0.56, Q=0.42  fmt 0%
[124] C="Total" | D="₦5,706,019" | E="₦68,754,207" | F="₦74,460,226" | M="Total" | N="₦16,009,901" | O="₦203,775,555" | P="₦219,785,456"
    G,Q  entered values: G=1, Q=1  fmt 0%
[128] C="II. Assumptions" | M="II. Assumptions"
[129] C="Approximate # children treated" | F="STH" | G="SCH" | M="Approximate # children treated" | P="STH" | Q="SCH"
    D,N  entered values: D=423584, N=1188529  fmt #,##0
[130] C="Exchange rate" | M="Exchange rate"
    D,G,N,Q  entered values: D=449.01, G=0, N=449.01, Q=0
    F,P  entered values: F=423584, P=1188529  fmt #,##0
    E,H:L,O  EMPTY (no value, no formula)
[131] C="Number of LGAs reached" | M="Number of LGAs reached"
    D,N  entered values: D=3, N=10
[135] C="III. Weighted Average"
[136] D="# of Children Dewormed" | E="Cost per Child"
[137] C="May Round"
    D  entered values: D=423584  fmt #,##0
    E  entered values: E=0.39  fmt "$"#,##0.00
[138] C="Nov Round"
    D  entered values: D=1188529  fmt #,##0
    E  entered values: E=0.41  fmt "$"#,##0.00
[139] C="Weighted average cost per child (May & Nov)"
    D  entered values: D=0.41  fmt "$"#,##0.00
```
