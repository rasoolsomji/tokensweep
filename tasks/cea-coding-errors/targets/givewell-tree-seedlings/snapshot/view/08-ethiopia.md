# Ethiopia

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Program Information" [note]
[2] B="Country/Program" | C="Ethiopia" | G="Tree Products Usage and Price"
[3] B="Program Model" | C="Seedlings" | H="Annual Value Source" | I="Full Cut Tree Value Source" | J="Uncut Trees"
[4] B="Species" | C="Grevillea" | H="Firewood" | I="Trader Sales"
[5] B="Discount Rate" | G="Unit" | H="bundle" | I:J="tree"
    C  entered values: C=0.075  fmt 0.00%
[6] B="Exchange Rate" | G="Unit Price (Local)"
    C  entered values: C=29.25
    H:I  entered values: H=2.93, I=267.05  fmt #,##0.00
    D:F  EMPTY (no value, no formula)
[7] G="Unit Price (USD)"
    H:J  =H6/$C$6   <- as written in H7  fmt "$"#,##0.00
        values: H=0.1001709402, I=9.12991453, J=0
[8] G="% trees farmer uses for this product in a given year"
    H:J  entered values: H=0.14, I=1, J=0  fmt 0%
[9] B="IMPACT" | G="Year product start getting used"
    H:I  entered values: H=5, I=10
[10] B="NPV/Grevillea Tree" | G="Unit / Tree/Year"
    C  =npv(C5,D35:W35)+C35   <- as written in C10  fmt "$"#,##0.00
        values: C=3.22939941
    H  entered values: H=8.2  fmt #,##0.00
[12] G="Farmer Costs Per Tree"
[13] G="Input Costs per tree" | I="Labour Costs per tree" | K="Land Opportunity Cost per tree"
[14] G="Cost of Seedlings" | I="Maint.Day/Tree/Yr" | K="Land per Tree (m2)"
    H  =0.4/C6   <- as written in H14  fmt "$"#,##0.00
        values: H=0.01367521368
    J  entered values: J=0.02  fmt #,##0.00
    L  entered values: L=4  fmt 0.00
[15] G="Other Input Costs" | I="Labor Cost / Day" | K="Profit (acre) of alt. crop"
    H,J  entered values: H=0, J=1.54  fmt "$"#,##0.00
    L  =(770*0.6)*4047/10000   <- as written in L15  fmt "$"#,##0.00
        values: L=186.9714
[16] K="% of trees displacing productive land"
    L  entered values: L=1  fmt 0%
[17] G="Total Input Costs (USD)" | I="Labour Cost (USD)" | K="Land Opp Cost (USD)"
    H  =H14+H15   <- as written in H17  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=0.01367521368
    J  =J14*J15   <- as written in J17  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: J=0.0308
    L  =L15/4047*L14   <- as written in L17  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: L=0.1848
[20] B="Year --->"
    C:W  entered values: C=0, D=1, E=2, F=3, G=4, H=5, I=6, J=7, K=8, L=9, M=10, N=11, O=12, P=13, Q=14, R=15, S=16, T=17, U=18, V=19, W=20  fmt #,##0
[21] B="QUANTITY PER TREE"
[22] B="Trader Sale (Tree)"
    C:W  =if(C$20=$I$9,($I$8), 0)   <- as written in C22  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=1, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[23] B="Firewood (Bundle)"
    C:W  =if(and(C$20>=$H$9,C$20<=$I$9),($H$8*$H$10), if(C$20>$I$9, ($J$8*$H$8*$H$10), 0))   <- as written in C23  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0, H=1.148, I=1.148, J=1.148, K=1.148, L=1.148, M=1.148, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[24] B="REVENUE PER TREE"
[25] B="Trader Sale"
    C:W  =C22*$I$7   <- as written in C25  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=9.12991453, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[26] B="Firewood"
    C:W  =C23*$H$7   <- as written in C26  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0.1149962393, I=0.1149962393, J=0.1149962393, K=0.1149962393, L=0.1149962393, M=0.1149962393, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[27] B="TOTAL REVENUE"
    C:W  =SUM(C25:C26)   <- as written in C27  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0.1149962393, I=0.1149962393, J=0.1149962393, K=0.1149962393, L=0.1149962393, M=9.244910769, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[28] B="COST PER TREE"
[29] B="Input Costs (one time)"
    C  =H17   <- as written in C29  fmt "$"#,##0.00
        values: C=0.01367521368
[30] B="Labour Costs"
    C:W  =ifs($I$9=0,$J$17 ,$I$9>C$20,$J$17 ,$I$9<=C$20,$J$17*$J$8)   <- as written in C30  fmt "$"#,##0.00
        values: C=0.0308, D=0.0308, E=0.0308, F=0.0308, G=0.0308, H=0.0308, I=0.0308, J=0.0308, K=0.0308, L=0.0308, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[31] B="Land Opportunity Costs"
    C:W  =ifs($I$9=0,$L$17,$I$9>C$20,$L$17,$I$9<=C$20,$L$17*$J$8)   <- as written in C31  fmt "$"#,##0.00
        values: C=0.1848, D=0.1848, E=0.1848, F=0.1848, G=0.1848, H=0.1848, I=0.1848, J=0.1848, K=0.1848, L=0.1848, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[32] B="TOTAL COSTS"
    C:W  =SUM(C29:C31)   <- as written in C32  fmt "$"#,##0.00
        values: C=0.2292752137, D=0.2156, E=0.2156, F=0.2156, G=0.2156, H=0.2156, I=0.2156, J=0.2156, K=0.2156, L=0.2156, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[34] B="PROFIT PER TREE"
[35] B="PROFIT PER TREE"
    C:W  =C27-C32   <- as written in C35  fmt "$"#,##0.00
        values: C=-0.2292752137, D=-0.2156, E=-0.2156, F=-0.2156, G=-0.2156, H=-0.1006037607, I=-0.1006037607, J=-0.1006037607, K=-0.1006037607, L=-0.1006037607, M=9.244910769, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[36] B="All profit (including ongoing)"
[37] B="Incremental trees" [note]
    C:W  entered values: C=20, D=20, E=20, F=20, G=20, H=20, I=20, J=20, K=20, L=20, M=20, N=20, O=20, P=20, Q=20, R=20, S=20, T=20, U=20, V=20, W=20  fmt #,##0
[38] B="Discount for substitution" [note]
    C:W  ='Substitution Evidence'!$B$22*(97.8/(15.5+97.8))   <- as written in C38  fmt 0%
        values: C=0.7861447931, D=0.7861447931, E=0.7861447931, F=0.7861447931, G=0.7861447931, H=0.7861447931, I=0.7861447931, J=0.7861447931, K=0.7861447931, L=0.7861447931, M=0.7861447931, N=0.7861447931, O=0.7861447931, P=0.7861447931, Q=0.7861447931, R=0.7861447931, S=0.7861447931, T=0.7861447931, U=0.7861447931, V=0.7861447931, W=0.7861447931
[39] B="Adjusted incremental trees"
    C:W  =C37*C38   <- as written in C39  fmt #,##0
        values: C=15.72289586, D=15.72289586, E=15.72289586, F=15.72289586, G=15.72289586, H=15.72289586, I=15.72289586, J=15.72289586, K=15.72289586, L=15.72289586, M=15.72289586, N=15.72289586, O=15.72289586, P=15.72289586, Q=15.72289586, R=15.72289586, S=15.72289586, T=15.72289586, U=15.72289586, V=15.72289586, W=15.72289586
[40] B="Adjusted profit"
    C:W  =C39*C35   <- as written in C40  fmt #,##0
        values: C=-3.604870308, D=-3.389856348, E=-3.389856348, F=-3.389856348, G=-3.389856348, H=-1.581782453, I=-1.581782453, J=-1.581782453, K=-1.581782453, L=-1.581782453, M=145.3567693, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[41] B="Household Annual Income (Mean)" [note]
    C:W  ='Household Income'!$G$4*12   <- as written in C41  fmt #,##0
        values: C=1393.082827, D=1393.082827, E=1393.082827, F=1393.082827, G=1393.082827, H=1393.082827, I=1393.082827, J=1393.082827, K=1393.082827, L=1393.082827, M=1393.082827, N=1393.082827, O=1393.082827, P=1393.082827, Q=1393.082827, R=1393.082827, S=1393.082827, T=1393.082827, U=1393.082827, V=1393.082827, W=1393.082827
[42] B="Change in ln(income) due to program"
    C:W  =ln(C41+C40)-ln(C41)   <- as written in C42  fmt #,##0.00
        values: C=-0.002591046597, D=-0.002436314149, E=-0.002436314149, F=-0.002436314149, G=-0.002436314149, H=-0.001136099824, I=-0.001136099824, J=-0.001136099824, K=-0.001136099824, L=-0.001136099824, M=0.0992495011, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[43] B="GiveWell discount rate" [note]
    C  entered values: C=0.065  fmt 0.0%
[44] B="Discount"
    C:W  =1/(1+$C$43)^C20   <- as written in C44  fmt #,##0.00
        values: C=1, D=0.9389671362, E=0.8816592828, F=0.8278490918, G=0.7773230909, H=0.7298808365, I=0.6853341188, J=0.6435062148, K=0.6042311876, L=0.5673532278, M=0.5327260355, N=0.5002122399, O=0.4696828544, P=0.4410167647, Q=0.4141002485, R=0.3888265244, S=0.3650953281, T=0.3428125147, U=0.3218896851, V=0.3022438358, W=0.2837970289
[45] B="Present value of change in ln(income)"
    C:W  =C44*C42   <- as written in C45  fmt #,##0.000
        values: C=-0.002591046597, D=-0.002287618919, E=-0.002147998985, F=-0.002016900456, G=-0.001893803245, H=-0.0008292174896, I=-0.0007786079715, J=-0.0007310872972, K=-0.0006864669457, L=-0.0006445699021, M=0.05287279325, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[47] B="Household members" [note]
    C:W  entered values: C=5, D=5, E=5, F=5, G=4, H=4, I=4, J=4, K=3, L=3, M=3, N=3, O=3, P=3, Q=3, R=3, S=3, T=3, U=3, V=3, W=3  fmt #,##0
[48] B="Present value of change in ln(income) after accounting for household multiplier"
    C:W  =C47*C45   <- as written in C48  fmt #,##0.00
        values: C=-0.01295523299, D=-0.0114380946, E=-0.01073999493, F=-0.01008450228, G=-0.007575212978, H=-0.003316869959, I=-0.003114431886, J=-0.002924349189, K=-0.002059400837, L=-0.001933709706, M=0.1586183797, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[49] B="Total present value of change in ln(income) after accounting for household multiplier, 15 year"
    C  =sum(C48:R48)   <- as written in C49  fmt #,##0.000
        values: C=0.0924765804
[50] B="Total present value of change in ln(income), 10 years"
    C  =sum(C48:M48)   <- as written in C50  fmt #,##0.00
        values: C=0.0924765804
```
