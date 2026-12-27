# Burundi

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Program Information" [note]
[2] B="Country/Program" | C="Burundi" | G="Tree Products Usage and Price"
[3] B="Program Model" | C="Seedlings" | H="Annual Value Sources Sale" | J="Annual Value Sources Self Use" | L="Full Tree Usage Full Cut Tree Value Source" | N="Uncut Trees"
[4] B="Species" | C="Grevillea" | H="Bean poles" | I="Firewood & Coal" | J="Bean poles" | K="Firewood & Coal" | L="Woodboards" | M="Trader Sales /Other Full cut"
[5] B="Discount Rate" | G="Unit" | H:K="bundle" | M:N="Tree"
    C  entered values: C=0.075  fmt 0.00%
[6] B="Exchange Rate" | G="Unit Price (Local)"
    C,H:M  entered values: C=1951, H=1735, I=1785.714286, J=1735, K=1785.714286, L=16766.66667, M=5658.394002  fmt #,##0
    D:F  EMPTY (no value, no formula)
[7] G="Unit Price (USD)"
    H:N  =H6/$C$6   <- as written in H7  fmt "$"#,##0.00
        values: H=0.8892875448, I=0.9152815407, J=0.8892875448, K=0.9152815407, L=8.593883479, M=2.900253205, N=0
[8] G="% trees farmer uses for this product in a given year"
    H:M  entered values: H=0.80769, I=1, J=0.80769, K=1, L=0.05769, M=0.84231  fmt 0%
    N  =1-M8-L8   <- as written in N8  fmt 0%
        values: N=0.1
[9] B="IMPACT" | G="Year product start getting used"
    H:M  entered values: H=2, I=2, J=2, K=2, L=7, M=8
[10] B="NPV/Grevillea Tree" | G="Unit / Tree/Year"
    C  =npv(C5,D44:W44)+C44   <- as written in C10  fmt "$"#,##0.00
        values: C=5.815746872
    H:L  entered values: H=0.668024, I=0.007599, J=0, K=0.896587, L=1  fmt #,##0.00
    D:F  EMPTY (no value, no formula)
[12] G="Farmer Costs Per Tree"
[13] G="Input Costs per tree" | I="Labour Costs per tree" | K="Land Opportunity Cost per tree"
[14] G="Cost of seedlings" | I="Maint.Day/Tree/Yr" | K="Land per Tree (m2)"
    H  entered values: H=0  fmt "$"#,##0.00
    J  entered values: J=0.51785  fmt #,##0.00
    L  entered values: L=1  fmt 0.00
[15] G="Other input costs" | I="Labor Cost / Day" | K="Profit (acre) of alt. crop"
    H,J,L  entered values: H=0.15, J=0.52696, L=287  fmt "$"#,##0.00
[16] I="Tree harvesting costs" | K="% of trees displacing productive land"
    J  =0.167748*50%   <- as written in J16  fmt "$"#,##0.00
        values: J=0.083874
    L  entered values: L=0.6035  fmt 0%
[17] G="Total Input Costs (USD)" | I="Labour Cost (USD)" | K="Land Opp Cost (USD)"
    H  =H15+H14   <- as written in H17  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=0.15
    J  =(J15*J14)+J16   <- as written in J17  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: J=0.356760236
    L  =(L15/4047*L14)*L16   <- as written in L17  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: L=0.04279824561
[20] B="Year --->"
    C:W  entered values: C=0, D=1, E=2, F=3, G=4, H=5, I=6, J=7, K=8, L=9, M=10, N=11, O=12, P=13, Q=14, R=15, S=16, T=17, U=18, V=19, W=20  fmt #,##0
[22] B="QUANTITY PER TREE"
[23] B="Full Tree Use - Woodboards"
    C:I,K:T  =if(C$20=$L$9,($L$8*L10), 0)   <- as written in C23  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0
    J  =if(J$20=$L$9,($L$8*L10), 0)   <- as written in J23  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: J=0.05769
    U:W  =if(U$20=$L$9,($L$8*AG10), 0)   <- as written in U23  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: U=0, V=0, W=0
[24] B="Full Tree - Trader Sale"
    C:W  =IF(C$20=$M$9,($M$8), 0)   <- as written in C24  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0.84231, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[25] B="Bean Poles - Sale (bundle)"
    C:W  =IF(AND(C$20>=$H$9,C$20<=$M$9),($H$8*$H$10), IF(C$20>$M$9, ($N$8*$H$8*$H$10), 0))   <- as written in C25  fmt #,##0.0
        values: C=0, D=0, E=0.5395563046, F=0.5395563046, G=0.5395563046, H=0.5395563046, I=0.5395563046, J=0.5395563046, K=0.5395563046, L=0.05395563046, M=0.05395563046, N=0.05395563046, O=0.05395563046, P=0.05395563046, Q=0.05395563046, R=0.05395563046, S=0.05395563046, T=0.05395563046, U=0.05395563046, V=0.05395563046, W=0.05395563046
[26] B="Firewood and Coal - Sale (bundle)"
    C:W  =IF(AND(C$20>=$I$9,C$20<=$M$9),($I$8*$I$10), IF(C$20>$M$9, ($N$8*$I$8*$I$10), 0))   <- as written in C26  fmt #,##0.0
        values: C=0, D=0, E=0.007599, F=0.007599, G=0.007599, H=0.007599, I=0.007599, J=0.007599, K=0.007599, L=0.0007599, M=0.0007599, N=0.0007599, O=0.0007599, P=0.0007599, Q=0.0007599, R=0.0007599, S=0.0007599, T=0.0007599, U=0.0007599, V=0.0007599, W=0.0007599
[27] B="Bean Poles - Self Use (bundle)"
    C:W  =IF(AND(C$20>=$J$9,C$20<=$M$9),($J$8*$J$10), IF(C$20>$M$9, ($N$8*$J$8*$J$10), 0))   <- as written in C27  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[28] B="Firewood and Coal - Self Use (bundle)"
    C:W  =IF(AND(C$20>=$K$9,C$20<=$M$9),($K$8*$K$10), IF(C$20>$M$9, ($N$8*$K$8*$K$10), 0))   <- as written in C28  fmt #,##0.0
        values: C=0, D=0, E=0.896587, F=0.896587, G=0.896587, H=0.896587, I=0.896587, J=0.896587, K=0.896587, L=0.0896587, M=0.0896587, N=0.0896587, O=0.0896587, P=0.0896587, Q=0.0896587, R=0.0896587, S=0.0896587, T=0.0896587, U=0.0896587, V=0.0896587, W=0.0896587
[29] B="REVENUE PER TREE"
[30] B="Full Tree Use - Woodboards"
    C:W  =C23*$L$7   <- as written in C30  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0.4957811379, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[31] B="Full Tree - Trader Sale"
    C:W  =C24*$M$7   <- as written in C31  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=2.442912277, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[32] B="Bean Poles - Sale"
    C:W  =C25*$H$7   <- as written in C32  fmt "$"#,##0.00
        values: C=0, D=0, E=0.4798207014, F=0.4798207014, G=0.4798207014, H=0.4798207014, I=0.4798207014, J=0.4798207014, K=0.4798207014, L=0.04798207014, M=0.04798207014, N=0.04798207014, O=0.04798207014, P=0.04798207014, Q=0.04798207014, R=0.04798207014, S=0.04798207014, T=0.04798207014, U=0.04798207014, V=0.04798207014, W=0.04798207014
[33] B="Firewood and Coal - Sale"
    C:W  =C26*$I$7   <- as written in C33  fmt "$"#,##0.00
        values: C=0, D=0, E=0.006955224428, F=0.006955224428, G=0.006955224428, H=0.006955224428, I=0.006955224428, J=0.006955224428, K=0.006955224428, L=0.0006955224428, M=0.0006955224428, N=0.0006955224428, O=0.0006955224428, P=0.0006955224428, Q=0.0006955224428, R=0.0006955224428, S=0.0006955224428, T=0.0006955224428, U=0.0006955224428, V=0.0006955224428, W=0.0006955224428
[34] B="Bean Poles - Self Use"
    C:W  =C27*$J$7   <- as written in C34  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[35] B="Firewood and Coal - Self Use"
    C:W  =C28*$K$7   <- as written in C35  fmt "$"#,##0.00
        values: C=0, D=0, E=0.8206295308, F=0.8206295308, G=0.8206295308, H=0.8206295308, I=0.8206295308, J=0.8206295308, K=0.8206295308, L=0.08206295308, M=0.08206295308, N=0.08206295308, O=0.08206295308, P=0.08206295308, Q=0.08206295308, R=0.08206295308, S=0.08206295308, T=0.08206295308, U=0.08206295308, V=0.08206295308, W=0.08206295308
[36] B="TOTAL REVENUE"
    C:W  =SUM(C30:C35)   <- as written in C36  fmt "$"#,##0.00
        values: C=0, D=0, E=1.307405457, F=1.307405457, G=1.307405457, H=1.307405457, I=1.307405457, J=1.803186594, K=3.750317733, L=0.1307405457, M=0.1307405457, N=0.1307405457, O=0.1307405457, P=0.1307405457, Q=0.1307405457, R=0.1307405457, S=0.1307405457, T=0.1307405457, U=0.1307405457, V=0.1307405457, W=0.1307405457
[37] B="COST PER TREE"
[38] B="Input Costs (one time)"
    C  =H17   <- as written in C38  fmt "$"#,##0.00
        values: C=0.15
[39] B="Labour Costs"
    C:W  =IFS($M$9=0,$J$17,$M$9>C$20,$J$17,$M$9<=C$20,$J$17*$N$8)   <- as written in C39  fmt "$"#,##0.00
        values: C=0.356760236, D=0.356760236, E=0.356760236, F=0.356760236, G=0.356760236, H=0.356760236, I=0.356760236, J=0.356760236, K=0.0356760236, L=0.0356760236, M=0.0356760236, N=0.0356760236, O=0.0356760236, P=0.0356760236, Q=0.0356760236, R=0.0356760236, S=0.0356760236, T=0.0356760236, U=0.0356760236, V=0.0356760236, W=0.0356760236
[40] B="Land Opportunity Costs"
    C:W  =IFS($M$9=0,$L$17,$M$9>C$20,$L$17,$M$9<=C$20,$L$17*$N$8)   <- as written in C40  fmt "$"#,##0.00
        values: C=0.04279824561, D=0.04279824561, E=0.04279824561, F=0.04279824561, G=0.04279824561, H=0.04279824561, I=0.04279824561, J=0.04279824561, K=0.004279824561, L=0.004279824561, M=0.004279824561, N=0.004279824561, O=0.004279824561, P=0.004279824561, Q=0.004279824561, R=0.004279824561, S=0.004279824561, T=0.004279824561, U=0.004279824561, V=0.004279824561, W=0.004279824561
[41] B="TOTAL COSTS"
    C:W  =SUM(C38:C40)   <- as written in C41  fmt #,##0.00
        values: C=0.5495584816, D=0.3995584816, E=0.3995584816, F=0.3995584816, G=0.3995584816, H=0.3995584816, I=0.3995584816, J=0.3995584816, K=0.03995584816, L=0.03995584816, M=0.03995584816, N=0.03995584816, O=0.03995584816, P=0.03995584816, Q=0.03995584816, R=0.03995584816, S=0.03995584816, T=0.03995584816, U=0.03995584816, V=0.03995584816, W=0.03995584816
[43] B="PROFIT PER TREE"
[44] B="PROFIT PER TREE"
    C:W  =C36-C41   <- as written in C44  fmt "$"#,##0.00
        values: C=-0.5495584816, D=-0.3995584816, E=0.907846975, F=0.907846975, G=0.907846975, H=0.907846975, I=0.907846975, J=1.403628113, K=3.710361885, L=0.0907846975, M=0.0907846975, N=0.0907846975, O=0.0907846975, P=0.0907846975, Q=0.0907846975, R=0.0907846975, S=0.0907846975, T=0.0907846975, U=0.0907846975, V=0.0907846975, W=0.0907846975
[45] B="Incremental trees" [note]
    C:W  entered values: C=13.1, D=13.1, E=13.1, F=13.1, G=13.1, H=13.1, I=13.1, J=13.1, K=13.1, L=13.1, M=13.1, N=13.1, O=13.1, P=13.1, Q=13.1, R=13.1, S=13.1, T=13.1, U=13.1, V=13.1, W=13.1  fmt #,##0
[46] B="Discount for substitution" [note]
    C:W  ='Substitution Evidence'!$B$22   <- as written in C46  fmt 0%
        values: C=0.910738293, D=0.910738293, E=0.910738293, F=0.910738293, G=0.910738293, H=0.910738293, I=0.910738293, J=0.910738293, K=0.910738293, L=0.910738293, M=0.910738293, N=0.910738293, O=0.910738293, P=0.910738293, Q=0.910738293, R=0.910738293, S=0.910738293, T=0.910738293, U=0.910738293, V=0.910738293, W=0.910738293
[47] B="Adjusted incremental trees"
    C:W  =C45*C46   <- as written in C47  fmt #,##0
        values: C=11.93067164, D=11.93067164, E=11.93067164, F=11.93067164, G=11.93067164, H=11.93067164, I=11.93067164, J=11.93067164, K=11.93067164, L=11.93067164, M=11.93067164, N=11.93067164, O=11.93067164, P=11.93067164, Q=11.93067164, R=11.93067164, S=11.93067164, T=11.93067164, U=11.93067164, V=11.93067164, W=11.93067164
[48] B="Adjusted profit"
    C:W  =C44*C47   <- as written in C48  fmt #,##0
        values: C=-6.55660179, D=-4.767001045, E=10.83122416, F=10.83122416, G=10.83122416, H=10.83122416, I=10.83122416, J=16.74622612, K=44.26710931, L=1.083122416, M=1.083122416, N=1.083122416, O=1.083122416, P=1.083122416, Q=1.083122416, R=1.083122416, S=1.083122416, T=1.083122416, U=1.083122416, V=1.083122416, W=1.083122416
[49] B="Household Annual Income (Mean)" [note]
    C  ='Household Income'!$G$3*12   <- as written in C49  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=799.4614253
    D:W  =C49   <- as written in D49  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=799.4614253, E=799.4614253, F=799.4614253, G=799.4614253, H=799.4614253, I=799.4614253, J=799.4614253, K=799.4614253, L=799.4614253, M=799.4614253, N=799.4614253, O=799.4614253, P=799.4614253, Q=799.4614253, R=799.4614253, S=799.4614253, T=799.4614253, U=799.4614253, V=799.4614253, W=799.4614253
[50] B="Change in ln(income) due to program"
    C:W  =ln(C49+C48)-ln(C49)   <- as written in C50  fmt #,##0.00
        values: C=-0.008235088943, D=-0.005980613821, E=0.01345719546, F=0.01345719546, G=0.01345719546, H=0.01345719546, I=0.01345719546, J=0.02073051479, K=0.05389251882, L=0.001353898172, M=0.001353898172, N=0.001353898172, O=0.001353898172, P=0.001353898172, Q=0.001353898172, R=0.001353898172, S=0.001353898172, T=0.001353898172, U=0.001353898172, V=0.001353898172, W=0.001353898172
[51] B="GiveWell discount rate" [note]
    C  entered values: C=0.065  fmt 0.0%
[52] B="Discount"
    C:W  =1/(1+$C$51)^C20   <- as written in C52  fmt #,##0.00
        values: C=1, D=0.9389671362, E=0.8816592828, F=0.8278490918, G=0.7773230909, H=0.7298808365, I=0.6853341188, J=0.6435062148, K=0.6042311876, L=0.5673532278, M=0.5327260355, N=0.5002122399, O=0.4696828544, P=0.4410167647, Q=0.4141002485, R=0.3888265244, S=0.3650953281, T=0.3428125147, U=0.3218896851, V=0.3022438358, W=0.2837970289
[53] B="Present value of change in ln(income)"
    C:W  =C52*C50   <- as written in C53  fmt #,##0.000
        values: C=-0.008235088943, D=-0.005615599832, E=0.0118646613, F=0.01114052704, G=0.01046058877, H=0.00982214908, I=0.009222675193, J=0.0133402151, K=0.03256354065, L=0.0007681384981, M=0.0007212568057, N=0.0006772364373, O=0.000635902758, P=0.0005970917916, Q=0.0005606495696, R=0.0005264315207, S=0.0004943018974, T=0.000464133237, U=0.0004358058563, V=0.0004092073768, W=0.0003842322787
[55] B="Household members" [note]
    C:F  entered values: C=4.8, D=4.8, E=4.8, F=4.8  fmt #,##0.0
    G,K  =F55-1   <- as written in G55  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: G=3.8, K=2.8
    H:J,L:W  =G55   <- as written in H55  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: H=3.8, I=3.8, J=3.8, L=2.8, M=2.8, N=2.8, O=2.8, P=2.8, Q=2.8, R=2.8, S=2.8, T=2.8, U=2.8, V=2.8, W=2.8
[56] B="Present value of change in ln(income) after accounting for household multiplier"
    C:W  =C55*C53   <- as written in C56  fmt #,##0.00
        values: C=-0.03952842693, D=-0.02695487919, E=0.05695037423, F=0.05347452979, G=0.03975023733, H=0.0373241665, I=0.03504616573, J=0.05069281739, K=0.09117791383, L=0.002150787795, M=0.002019519056, N=0.001896262024, O=0.001780527722, P=0.001671857016, Q=0.001569818795, R=0.001474008258, S=0.001384045313, T=0.001299573064, U=0.001220256398, V=0.001145780655, W=0.00107585038
[57] B="Total present value of change in ln(income) after accounting for household multiplier, 15 year"
    C  =sum(C56:R56)   <- as written in C57  fmt #,##0.000
        values: C=0.3104956794
[58] B="Total present value of change in ln(income), 10 years"
    C  =sum(C56:M56)   <- as written in C58  fmt #,##0.00
        values: C=0.3021032055
```
