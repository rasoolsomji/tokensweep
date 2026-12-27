# Rwanda

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Program Information" [note]
[2] B="Country/Program" | C="Rwanda" | G="Tree Products Usage and Price"
[3] B="Program Model" | C="Seedlings" | H="Annual Value Sources" | J="Full Cut Tree Value Source" | K="Uncut Trees"
[4] B="Species" | C="Grevillea" | H="Small Firewood" | I="Bean Poles" | J="Trader Sales"
[5] B="Discount Rate" | G="Unit" | H="bundle" | I="kg" | J:K="Tree"
    C  entered values: C=0.075  fmt 0.00%
[6] B="Exchange Rate" | G="Unit Price (Local)"
    C  entered values: C=950
    H:J  entered values: H=93.48, I=15, J=8854  fmt #,##0.00
    D:F  EMPTY (no value, no formula)
[7] G="Unit Price (USD)"
    H:J  =H6/$C$6   <- as written in H7  fmt "$"#,##0.00
        values: H=0.0984, I=0.01578947368, J=9.32
[8] G="% trees farmer uses for this product in a given year"
    H:J  entered values: H=0.29, I=0.61, J=0.63  fmt 0%
    K  =1-J8   <- as written in K8  fmt 0%
        values: K=0.37
[9] B="IMPACT" | G="Year product start getting used"
    H:J  entered values: H=3, I=3, J=14
[10] B="NPV/Grevillea Tree" | G="Unit / Tree/Year"
    C  =npv(C5,D36:W36)+C36   <- as written in C10  fmt "$"#,##0.00
        values: C=5.668582246
    H:I  entered values: H=20.09, I=7.79  fmt #,##0.00
    D:F  EMPTY (no value, no formula)
[12] G="Farmer Costs Per Tree"
[13] G="Input Costs per tree" | I="Labour Costs per tree" | K="Land Opportunity Cost per tree"
[14] G="Cost of Seedlings" | I="Maint.Day/Tree/Yr" | K="Land per Tree (m2)"
    H  entered values: H=0  fmt "$"#,##0.00
    J  entered values: J=0.03  fmt #,##0.00
    L  entered values: L=1  fmt 0.00
[15] G="Other Input Costs" | I="Labor Cost / Day" | K="Profit (acre) of alt. crop"
    H,J,L  entered values: H=0, J=0.44, L=443  fmt "$"#,##0.00
[16] K="% of trees displacing productive land"
    L  entered values: L=1  fmt 0%
[17] G="Total Input Costs (USD)" | I="Labour Cost (USD)" | K="Land Opp Cost (USD)"
    H  =H14+H15   <- as written in H17  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=0
    J  =J14*J15   <- as written in J17  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: J=0.0132
    L  =L15/4047*L14   <- as written in L17  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: L=0.1094638003
[19] B="Year --->"
    C:W  entered values: C=0, D=1, E=2, F=3, G=4, H=5, I=6, J=7, K=8, L=9, M=10, N=11, O=12, P=13, Q=14, R=15, S=16, T=17, U=18, V=19, W=20  fmt #,##0
[20] B="QUANTITY PER TREE"
[21] B="Trader Sale (tree)"
    C:W  =if(C$19=$J$9,($J$8), 0)   <- as written in C21  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0.63, R=0, S=0, T=0, U=0, V=0, W=0
[22] B="Small Firewood (bundle)"
    C:W  =if(and(C$19>=$H$9,C$19<=$J$9),($H$8*$H$10), if(C$19>$J$9, ($K$8*$H$8*$H$10), 0))   <- as written in C22  fmt #,##0.0
        values: C=0, D=0, E=0, F=5.8261, G=5.8261, H=5.8261, I=5.8261, J=5.8261, K=5.8261, L=5.8261, M=5.8261, N=5.8261, O=5.8261, P=5.8261, Q=5.8261, R=2.155657, S=2.155657, T=2.155657, U=2.155657, V=2.155657, W=2.155657
[23] B="Poles (kg)"
    C:W  =if(and(C$19>=$I$9,C$19<=$J$9),($I$8*$I$10), if(C$19>$J$9, ($K$8*$I$8*$I$10), 0))   <- as written in C23  fmt #,##0.0
        values: C=0, D=0, E=0, F=4.7519, G=4.7519, H=4.7519, I=4.7519, J=4.7519, K=4.7519, L=4.7519, M=4.7519, N=4.7519, O=4.7519, P=4.7519, Q=4.7519, R=1.758203, S=1.758203, T=1.758203, U=1.758203, V=1.758203, W=1.758203
[24] B="REVENUE PER TREE"
[25] B="Trader Sale"
    C:W  =C21*$J$7   <- as written in C25  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=5.8716, R=0, S=0, T=0, U=0, V=0, W=0
[26] B="Firewood"
    C:W  =C22*$H$7   <- as written in C26  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0.57328824, G=0.57328824, H=0.57328824, I=0.57328824, J=0.57328824, K=0.57328824, L=0.57328824, M=0.57328824, N=0.57328824, O=0.57328824, P=0.57328824, Q=0.57328824, R=0.2121166488, S=0.2121166488, T=0.2121166488, U=0.2121166488, V=0.2121166488, W=0.2121166488
[27] B="Poles"
    C:W  =C23*$I$7   <- as written in C27  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0.07503, G=0.07503, H=0.07503, I=0.07503, J=0.07503, K=0.07503, L=0.07503, M=0.07503, N=0.07503, O=0.07503, P=0.07503, Q=0.07503, R=0.0277611, S=0.0277611, T=0.0277611, U=0.0277611, V=0.0277611, W=0.0277611
[28] B="TOTAL REVENUE"
    C:W  =SUM(C25:C27)   <- as written in C28  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0.64831824, G=0.64831824, H=0.64831824, I=0.64831824, J=0.64831824, K=0.64831824, L=0.64831824, M=0.64831824, N=0.64831824, O=0.64831824, P=0.64831824, Q=6.51991824, R=0.2398777488, S=0.2398777488, T=0.2398777488, U=0.2398777488, V=0.2398777488, W=0.2398777488
[29] B="COST PER TREE"
[30] B="Input Costs (one time)"
    C  =-H17   <- as written in C30  fmt #,##0.00
        values: C=0
[31] B="Labour Costs"
    C:W  =ifs($J$9=0,$J$17 ,$J$9>C$19,$J$17 ,$J$9<=C$19,$J$17*$K$8)   <- as written in C31  fmt "$"#,##0.00
        values: C=0.0132, D=0.0132, E=0.0132, F=0.0132, G=0.0132, H=0.0132, I=0.0132, J=0.0132, K=0.0132, L=0.0132, M=0.0132, N=0.0132, O=0.0132, P=0.0132, Q=0.004884, R=0.004884, S=0.004884, T=0.004884, U=0.004884, V=0.004884, W=0.004884
[32] B="Land Opportunity Costs"
    C:W  =ifs($J$9=0,$L$17,$J$9>C$19,$L$17,$J$9<=C$19,$L$17*$K$8)   <- as written in C32  fmt "$"#,##0.00
        values: C=0.1094638003, D=0.1094638003, E=0.1094638003, F=0.1094638003, G=0.1094638003, H=0.1094638003, I=0.1094638003, J=0.1094638003, K=0.1094638003, L=0.1094638003, M=0.1094638003, N=0.1094638003, O=0.1094638003, P=0.1094638003, Q=0.04050160613, R=0.04050160613, S=0.04050160613, T=0.04050160613, U=0.04050160613, V=0.04050160613, W=0.04050160613
[33] B="TOTAL COSTS"
    C:W  =SUM(C30:C32)   <- as written in C33  fmt "$"#,##0.00
        values: C=0.1226638003, D=0.1226638003, E=0.1226638003, F=0.1226638003, G=0.1226638003, H=0.1226638003, I=0.1226638003, J=0.1226638003, K=0.1226638003, L=0.1226638003, M=0.1226638003, N=0.1226638003, O=0.1226638003, P=0.1226638003, Q=0.04538560613, R=0.04538560613, S=0.04538560613, T=0.04538560613, U=0.04538560613, V=0.04538560613, W=0.04538560613
[35] B="PROFIT PER TREE"
[36] B="PROFIT PER TREE"
    C:W  =C28-C33   <- as written in C36  fmt "$"#,##0.00
        values: C=-0.1226638003, D=-0.1226638003, E=-0.1226638003, F=0.5256544397, G=0.5256544397, H=0.5256544397, I=0.5256544397, J=0.5256544397, K=0.5256544397, L=0.5256544397, M=0.5256544397, N=0.5256544397, O=0.5256544397, P=0.5256544397, Q=6.474532634, R=0.1944921427, S=0.1944921427, T=0.1944921427, U=0.1944921427, V=0.1944921427, W=0.1944921427
[37] B="All profit (including ongoing)"
[38] B="Incremental trees" [note]
    C:W  entered values: C=6.8, D=6.8, E=6.8, F=6.8, G=6.8, H=6.8, I=6.8, J=6.8, K=6.8, L=6.8, M=6.8, N=6.8, O=6.8, P=6.8, Q=6.8, R=6.8, S=6.8, T=6.8, U=6.8, V=6.8, W=6.8  fmt #,##0
[39] B="Discount for substitution" [note]
    C:W  ='Substitution Evidence'!$B$22   <- as written in C39  fmt 0%
        values: C=0.910738293, D=0.910738293, E=0.910738293, F=0.910738293, G=0.910738293, H=0.910738293, I=0.910738293, J=0.910738293, K=0.910738293, L=0.910738293, M=0.910738293, N=0.910738293, O=0.910738293, P=0.910738293, Q=0.910738293, R=0.910738293, S=0.910738293, T=0.910738293, U=0.910738293, V=0.910738293, W=0.910738293
[40] B="Adjusted incremental trees"
    C:W  =C38*C39   <- as written in C40  fmt #,##0
        values: C=6.193020393, D=6.193020393, E=6.193020393, F=6.193020393, G=6.193020393, H=6.193020393, I=6.193020393, J=6.193020393, K=6.193020393, L=6.193020393, M=6.193020393, N=6.193020393, O=6.193020393, P=6.193020393, Q=6.193020393, R=6.193020393, S=6.193020393, T=6.193020393, U=6.193020393, V=6.193020393, W=6.193020393
[41] B="Adjusted profit"
    C:W  =C40*C36   <- as written in C41  fmt #,##0
        values: C=-0.759659417, D=-0.759659417, E=-0.759659417, F=3.255388664, G=3.255388664, H=3.255388664, I=3.255388664, J=3.255388664, K=3.255388664, L=3.255388664, M=3.255388664, N=3.255388664, O=3.255388664, P=3.255388664, Q=40.09691263, R=1.204493806, S=1.204493806, T=1.204493806, U=1.204493806, V=1.204493806, W=1.204493806
[42] B="Household Annual Income (Mean)" [note]
    C:W  ='Household Income'!$G$7*12   <- as written in C42  fmt #,##0
        values: C=1121.92255, D=1121.92255, E=1121.92255, F=1121.92255, G=1121.92255, H=1121.92255, I=1121.92255, J=1121.92255, K=1121.92255, L=1121.92255, M=1121.92255, N=1121.92255, O=1121.92255, P=1121.92255, Q=1121.92255, R=1121.92255, S=1121.92255, T=1121.92255, U=1121.92255, V=1121.92255, W=1121.92255
[43] B="Change in ln(income) due to program"
    C:W  =ln(C42+C41)-ln(C42)   <- as written in C43  fmt #,##0.00
        values: C=-0.0006773343826, D=-0.0006773343826, E=-0.0006773343826, F=0.002897414653, G=0.002897414653, H=0.002897414653, I=0.002897414653, J=0.002897414653, K=0.002897414653, L=0.002897414653, M=0.002897414653, N=0.002897414653, O=0.002897414653, P=0.002897414653, Q=0.03511563135, R=0.001073022106, S=0.001073022106, T=0.001073022106, U=0.001073022106, V=0.001073022106, W=0.001073022106
[44] B="GiveWell discount rate" [note]
    C  entered values: C=0.065  fmt 0.0%
[45] B="Discount"
    C:W  =1/(1+$C$44)^C19   <- as written in C45  fmt #,##0.00
        values: C=1, D=0.9389671362, E=0.8816592828, F=0.8278490918, G=0.7773230909, H=0.7298808365, I=0.6853341188, J=0.6435062148, K=0.6042311876, L=0.5673532278, M=0.5327260355, N=0.5002122399, O=0.4696828544, P=0.4410167647, Q=0.4141002485, R=0.3888265244, S=0.3650953281, T=0.3428125147, U=0.3218896851, V=0.3022438358, W=0.2837970289
[46] B="Present value of change in ln(income)"
    C:W  =C45*C43   <- as written in C46  fmt #,##0.000
        values: C=-0.0006773343826, D=-0.0006359947255, E=-0.000597178146, F=0.002398622089, G=0.002252227314, H=0.002114767431, I=0.001985697118, J=0.001864504336, K=0.001750708297, L=0.001643857556, M=0.001543528222, N=0.001449322274, O=0.001360865985, P=0.001277808436, Q=0.01454139167, R=0.000417219456, S=0.0003917553578, T=0.0003678454064, U=0.0003453947478, V=0.0003243143172, W=0.0003045204856
[48] B="Household members" [note]
    C:F  entered values: C=4.3, D=4.3, E=4.3, F=4.3  fmt #,##0.0
    G,K  =F48-1   <- as written in G48  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: G=3.3, K=2.3
    H:J,L:W  =G48   <- as written in H48  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: H=3.3, I=3.3, J=3.3, L=2.3, M=2.3, N=2.3, O=2.3, P=2.3, Q=2.3, R=2.3, S=2.3, T=2.3, U=2.3, V=2.3, W=2.3
[49] B="Present value of change in ln(income) after accounting for household multiplier"
    C:W  =C48*C46   <- as written in C49  fmt #,##0.00
        values: C=-0.002912537845, D=-0.00273477732, E=-0.002567866028, F=0.01031407498, G=0.007432350136, H=0.006978732522, I=0.00655280049, J=0.00615286431, K=0.004026629083, L=0.003780872379, M=0.00355011491, N=0.00333344123, O=0.003129991765, P=0.002938959404, Q=0.03344520084, R=0.0009596047489, S=0.0009010373229, T=0.0008460444347, U=0.0007944079199, V=0.0007459229295, W=0.0007003971169
[50] B="Total present value of change in ln(income) after accounting for household multiplier, 15 year"
    C  =sum(C49:R49)   <- as written in C50  fmt #,##0.000
        values: C=0.08438045561
[51] B="Total present value of change in ln(income), 10 years"
    C  =sum(C49:M49)   <- as written in C51  fmt #,##0.00
        values: C=0.04057325762
```
