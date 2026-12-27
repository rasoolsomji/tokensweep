# Vietnam 2016

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="http://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_External_Vietnam_2016_Costing_Model.xlsx" | O="Added by GiveWell"
[3] A="Vietnam April 2016 Cost per Child Analysis" | H="Vietnam November 2016 Cost per Child Analysis" | O="Combined"
[5] A="I. Results" | H="I. Results"
[6] A="Cost per Child" | H="Cost per Child"
[7] A="Expensing Party" | B="Sum Total" | C="Cost per Child, USD" | D="Sum Total, local currency" | E="Cost per child, local currency" | H="Expensing Party" | I="Sum Total" | J="Cost per Child, USD" | K="Sum Total, local currency" | L="Cost per child, local currency" | O="Expensing Party" | P="Sum Total" | Q="Cost per Child, USD"
[8] A="DtWI" | D="VND 2,960,734,488" | E="VND 4,271" | H="DtWI" | K="VND 1,260,670,776" | L="VND 1,761" | O="DtWI"
    B,I  entered values: B=134377, I=57217  fmt "$"#,##0
    C,J  entered values: C=0.19, J=0.08  fmt "$"#,##0.00
    P  =B8+I8   <- as written in P8  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: P=191594
    Q  =P8/P$26   <- as written in Q8  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: Q=0.2676596648
    F:G,M:N  EMPTY (no value, no formula)
[9] A="Government" | D="VND 3,330,569,615" | E="VND 4,805" | H="Government" | K="VND 2,865,047,062" | L="VND 4,003" | O="Government"
    B,I  entered values: B=151162, I=130034  fmt "$"#,##0
    C,J  entered values: C=0.22, J=0.18  fmt "$"#,##0.00
    P  =B9+I9   <- as written in P9  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: P=281196
    Q  =P9/P$26   <- as written in Q9  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: Q=0.3928349902
    F:G,M:N  EMPTY (no value, no formula)
[10] A="Partners" | D="VND 2,269,195,849" | E="VND 3,274" | H="Partners" | K="VND 2,039,009,422" | L="VND 2,849" | O="Partners"
    B,I  entered values: B=102991, I=92543  fmt "$"#,##0
    C,J  entered values: C=0.15, J=0.13  fmt "$"#,##0.00
    P  =B10+I10   <- as written in P10  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: P=195534
    Q  =P10/P$26   <- as written in Q10  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: Q=0.2731639034
    F:G,M:N  EMPTY (no value, no formula)
[11] A="Total" | D="VND 8,560,499,952" | E="VND 12,350" | H="Total" | K="VND 6,164,727,260" | L="VND 8,612" | O="Total"
    B,I  entered values: B=388530, I=279794  fmt "$"#,##0
    C,J  entered values: C=0.56, J=0.39
    P  =B11+I11   <- as written in P11  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: P=668324
    Q  =P11/P$26   <- as written in Q11  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: Q=0.9336585584
    F:G,M:N  EMPTY (no value, no formula)
[14] A="Cost by Program Area (USD)" | H="Cost by Program Area (USD)" | O="Cost by Program Area (USD)"
[15] A="Cost Category" | B="Government" | C="Partners" | D="DtWI" | E="Total" | F="Percentage" | H="Cost Category" | I="Government" | J="Partners" | K="DtWI" | L="Total" | M="Percentage" | O="Cost Category" | P="Government" | Q="Partners" | R="DtWI" | S="Total" | T="Percentage"
[16] A="Policy & Advocacy" | H="Policy & Advocacy" | O="Policy & Advocacy"
    B:E,I:L  entered values: B=3552, C=3, D=3624, E=7179, I=3985, J=0, K=45, L=4030  fmt "$"#,##0
    F,M  entered values: F=0.02, M=0.01  fmt 0%
    P:S  =B16+I16   <- as written in P16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: P=7537, Q=3, R=3669, S=11209
    T  =S16/S$23   <- as written in T16  (pattern 2 of 2 in this row)  fmt 0%
        values: T=0.01677180529
    G,N  EMPTY (no value, no formula)
[17] A="Prevalence Surveys" | H="Prevalence Surveys" | O="Prevalence Surveys"
    B:E,I:L  entered values: B=6719, C=0, D=37, E=6755, I=6719, J=0, K=0, L=6719  fmt "$"#,##0
    F,M  entered values: F=0.02, M=0.02  fmt 0%
    P:S  =B17+I17   <- as written in P17  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: P=13438, Q=0, R=37, S=13474
    T  =S17/S$23   <- as written in T17  (pattern 2 of 2 in this row)  fmt 0%
        values: T=0.02016088005
    G,N  EMPTY (no value, no formula)
[18] A="Drug Procurement and Management" | H="Drug Procurement and Management" | O="Drug Procurement and Management"
    B:E,I:L  entered values: B=4810, C=31460, D=0, E=36270, I=4877, J=32488, K=0, L=37365  fmt "$"#,##0
    F,M  entered values: F=0.09, M=0.13  fmt 0%
    P:S  =B18+I18   <- as written in P18  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: P=9687, Q=63948, R=0, S=73635
    T  =S18/S$23   <- as written in T18  (pattern 2 of 2 in this row)  fmt 0%
        values: T=0.110178596
    G,N  EMPTY (no value, no formula)
[19] A="Training and Distribution" | H="Training and Distribution" | O="Training and Distribution"
    B:E,I:L  entered values: B=82011, C=6093, D=0, E=88105, I=55549, J=0, K=0, L=55549  fmt "$"#,##0
    F,M  entered values: F=0.23, M=0.2  fmt 0%
    P:S  =B19+I19   <- as written in P19  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: P=137560, Q=6093, R=0, S=143654
    T  =S19/S$23   <- as written in T19  (pattern 2 of 2 in this row)  fmt 0%
        values: T=0.2149466426
    G,N  EMPTY (no value, no formula)
[20] A="Public Mobilization and Community Sensitization" | H="Public Mobilization and Community Sensitization" | O="Public Mobilization and Community Sensitization"
    B:E,I:L  entered values: B=37348, C=0, D=269, E=37617, I=41986, J=0, K=0, L=41986  fmt "$"#,##0
    F,M  entered values: F=0.1, M=0.15  fmt 0%
    P:S  =B20+I20   <- as written in P20  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: P=79334, Q=0, R=269, S=79603
    T  =S20/S$23   <- as written in T20  (pattern 2 of 2 in this row)  fmt 0%
        values: T=0.1191083965
    G,N  EMPTY (no value, no formula)
[21] A="Monitoring and Evaluation" | H="Monitoring and Evaluation" | O="Monitoring and Evaluation"
    B:E,I:L  entered values: B=8284, C=28815, D=0, E=37099, I=8506, J=30546, K=0, L=39052  fmt "$"#,##0
    F,M  entered values: F=0.1, M=0.14  fmt 0%
    P:S  =B21+I21   <- as written in P21  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: P=16790, Q=59361, R=0, S=76151
    T  =S21/S$23   <- as written in T21  (pattern 2 of 2 in this row)  fmt 0%
        values: T=0.1139432371
    G,N  EMPTY (no value, no formula)
[22] A="Program Management and Planning" | H="Program Management and Planning" | O="Program Management and Planning"
    B:E,I:L  entered values: B=8438, C=36619, D=130447, E=175504, I=8413, J=29509, K=57172, L=95094  fmt "$"#,##0
    F,M  entered values: F=0.45, M=0.34  fmt 0%
    P:S  =B22+I22   <- as written in P22  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: P=16851, Q=66128, R=187619, S=270598
    T  =S22/S$23   <- as written in T22  (pattern 2 of 2 in this row)  fmt 0%
        values: T=0.4048904424
    G,N  EMPTY (no value, no formula)
[23] A="Total" | H="Total" | O="Total"
    B:E,I:L  entered values: B=151162, C=102991, D=134377, E=388530, I=130034, J=92543, K=57217, L=279794  fmt "$"#,##0
    F,M  entered values: F=1, M=1  fmt 0%
    P:S  =B23+I23   <- as written in P23  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: P=281196, Q=195534, R=191594, S=668324
    T  =sum(T16:T22)   <- as written in T23  (pattern 2 of 2 in this row)  fmt 0%
        values: T=1
    G,N  EMPTY (no value, no formula)
[25] A="II. Assumptions" | H="II. Assumptions"
[26] A="Approximate # children treated" | H="Approximate # children treated" | O="Approximate # children treated per year"
    B,I  entered values: B=693162, I=715812  fmt #,##0
    P  =max(B26,I26)   <- as written in P26  fmt #,##0
        values: P=715812
    C:G,J:N  EMPTY (no value, no formula)
[27] A="Exchange rate" | H="Exchange rate"
    B,I  entered values: B=22033, I=22033
```
