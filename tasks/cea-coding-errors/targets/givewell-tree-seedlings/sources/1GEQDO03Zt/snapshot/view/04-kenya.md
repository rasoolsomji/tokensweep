# Kenya

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Program Information" [note]
[2] B="Country/Program" | C="Kenya Agroforestry" | G="Tree Products Usage and Price"
[3] B="Program Model" | C="Ongoing use" | H="Annual Ongoing Value Sources Sale" | J="Annual Ongoing Value Sources Self Use" | L="Intended Full Tree Usage" | M="Actual Full Tree Usage" | P="Uncut Trees"
[4] B="Species" | C="Grevillea" | H="Firewood" | I="Poles" | J="Firewood" | K="Poles" | L="Trader Sales" | M="Firewood" | N="Poles" | O="Timber"
[5] B="Discount Rate" | G="Unit" | H="Sticks" | I="Pole" | J="Sticks" | K="Pole" | L:P="Tree"
    C  entered values: C=0.075  fmt 0.00%
[6] B="Exchange Rate" | G="Unit Price (Local)"
    C,H,J:K  entered values: C=108, H=8.05, J=8.05, K=165
    L  entered values: L=1987  fmt #,##0
    M:O  entered values: M=8.05, N=165, O=150.70192  fmt #,##0.00
    D:F,I  EMPTY (no value, no formula)
[7] B="Impact Adjustment?" | G="Unit Price (USD)"
    C  entered values: C=0  fmt 0%
    H,J:P  =H6/$C$6   <- as written in H7  fmt "$"#,##0.00
        values: H=0.07453703704, J=0.07453703704, K=1.527777778, L=18.39814815, M=0.07453703704, N=1.527777778, O=1.395388148, P=0
    D:F,I  EMPTY (no value, no formula)
[8] G="% trees farmer uses for this product"
    H,J,L:N  entered values: H=0.067227129, J=0.3201233555, L=0.3371644074, M=0.04841175941, N=0.012  fmt 0%
    K,O  entered values: K=0.001697939104, O=0.006  fmt 0.0%
    P  =1-L8-M8-N8-O8   <- as written in P8  fmt 0%
        values: P=0.5964238332
    I  EMPTY (no value, no formula)
[9] B="IMPACT" | G="Year product start getting used"
    H,J:M  entered values: H=4, J=4, K=5, L=7, M=4  fmt 0
    N:O  entered values: N=5, O=4
    I  EMPTY (no value, no formula)
[10] B="NPV/Tree" | G="Unit / Tree/Year"
    C  =(npv(C5, D51:W51)+C51)   <- as written in C10  fmt "$"#,##0.00
        values: C=8.965232985
    H,J:K,M:O  entered values: H=66.7, J=58.1671, K=6.7126, M=95.9, N=12.9833, O=17.6167  fmt #,##0.0
    D:F,I,L  EMPTY (no value, no formula)
[11] G="Wait period between two harvests"
    H,J:K  entered values: H=3.8, J=3.85, K=5.4  fmt #,##0.0
    I  EMPTY (no value, no formula)
[13] G="Farmer Costs Per Tree"
[14] G="Input Costs per tree" | I="Labour Costs per tree" | K="Land Opportunity Cost per tree"
[15] G="Cost of Seedlings" | I="Maint.Day/Tree/Yr" | K="Land per Tree (m2)"
    H  =0.5/C6   <- as written in H15  fmt "$"#,##0.000
        values: H=0.00462962963
    J  entered values: J=0.29  fmt #,##0.00
    L  entered values: L=1  fmt 0.00
[16] G="Other Input Costs" | I="Labor Cost / Day" | K="Profit (acre) of alt. crop (MAIZE)"
    H,L  entered values: H=0, L=332.7  fmt "$"#,##0.00
    J  =(400/C6)*50%   <- as written in J16  fmt "$"#,##0.00
        values: J=1.851851852
[17] K="% of trees displacing productive crop"
    L  entered values: L=0.33  fmt 0%
[18] G="Total Input Costs (USD)" | I="Total Labour Cost (USD)" | K="Land Opp Cost (USD)"
    H  =H15+H16   <- as written in H18  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=0.00462962963
    J  =J15*J16   <- as written in J18  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: J=0.537037037
    L  =(L16/4047*L15)*L17   <- as written in L18  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: L=0.02712898443
[21] B="Year --->"
    C:W  entered values: C=0, D=1, E=2, F=3, G=4, H=5, I=6, J=7, K=8, L=9, M=10, N=11, O=12, P=13, Q=14, R=15, S=16, T=17, U=18, V=19, W=20  fmt #,##0
[22] B="Assumed inflation rate" [note]
    C  entered values: C=1  fmt #,##0.00
[23] B="Inflation"
    C  entered values: C=1  fmt #,##0
    D:W  =C23*$C22   <- as written in D23  fmt #,##0.00
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1
[24] B="QUANTITY PER TREE"
[25] B="Full Tree - Trader Sale"
    C:W  =if(C$21=$L$9,($L$8), 0)   <- as written in C25  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0.3371644074, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[26] B="Full Tree Firewood"
    C:W  =if(C$21=$M$9,($M$8*$M$10), 0)   <- as written in C26  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=4.642687727, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[27] B="Full Tree Poles"
    C:W  =if(C$21=$N$9,($N$8*$N$10), 0)   <- as written in C27  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0, H=0.1557996, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[28] B="Full Tree Timber"
    C:W  =if(C$21=$O$9,($O$8*$O$10), 0)   <- as written in C28  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0.1057002, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[29] B="Ongoing Firewood - Sale"
    C  =if(and(C$21>=$H$9,C$21<=$L$9),($H$8*$H$10), if(and(C$21>=$H$9,C$21>=$L$9), ($P$8*$H$8*$H$10), 0))   <- as written in C29  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: C=0
    D:W  =if(and(D$21>=$H$9,D$21<=$L$9),($H$8*$H$10), if(and(D$21>=$H$9,D$21>$L$9), ($P$8*$H$8*$H$10), 0))   <- as written in D29  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: D=0, E=0, F=0, G=4.484049504, H=4.484049504, I=4.484049504, J=4.484049504, K=2.674393994, L=2.674393994, M=2.674393994, N=2.674393994, O=2.674393994, P=2.674393994, Q=2.674393994, R=2.674393994, S=2.674393994, T=2.674393994, U=2.674393994, V=2.674393994, W=2.674393994
[30] B="Ongoing Poles - Sale"
    C:W  =if(and(C$21>=$I$9,C$21<=$L$9),($I$8*$I$10), if(and(C$21>=$I$9,C$21>=$L$9), ($P$8*$I$8*$I$10), 0))   <- as written in C30  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[31] B="Ongoing Firewood- Self Use"
    C:W  =if(and(C$21>=$J$9,C$21<=$L$9),($J$8*$J$10), if(and(C$21>=$J$9,C$21>=$L$9), ($P$8*$J$8*$J$10), 0))   <- as written in C31  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=18.62064723, H=18.62064723, I=18.62064723, J=18.62064723, K=11.1057978, L=11.1057978, M=11.1057978, N=11.1057978, O=11.1057978, P=11.1057978, Q=11.1057978, R=11.1057978, S=11.1057978, T=11.1057978, U=11.1057978, V=11.1057978, W=11.1057978
[32] B="Ongoing Poles - Self Use"
    C:W  =if(and(C$21>=$K$9,C$21<=$L$9),($K$8*$K$10), if(and(C$21>=$K$9,C$21>=$L$9), ($P$8*$K$8*$K$10), 0))   <- as written in C32  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0, H=0.01139758603, I=0.01139758603, J=0.01139758603, K=0.00679779195, L=0.00679779195, M=0.00679779195, N=0.00679779195, O=0.00679779195, P=0.00679779195, Q=0.00679779195, R=0.00679779195, S=0.00679779195, T=0.00679779195, U=0.00679779195, V=0.00679779195, W=0.00679779195
[33] B="REVENUE PER TREE"
[34] B="Trader Sale"
    C:W  =C25*$L$7   <- as written in C34  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=6.203200717, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[35] B="Full Tree Firewood"
    C:W  =C26*$M$7   <- as written in C35  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0.3460521871, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[36] B="Full Tree Poles"
    C:W  =C27*$N$7   <- as written in C36  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0.2380271667, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[37] B="Full Tree Timber"
    C:W  =C28*$O$7   <- as written in C37  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0.1474928063, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[38] B="Firewood - Sale"
    C:W  =C29*$H$7   <- as written in C38  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0.334227764, H=0.334227764, I=0.334227764, J=0.334227764, K=0.1993414042, L=0.1993414042, M=0.1993414042, N=0.1993414042, O=0.1993414042, P=0.1993414042, Q=0.1993414042, R=0.1993414042, S=0.1993414042, T=0.1993414042, U=0.1993414042, V=0.1993414042, W=0.1993414042
[39] B="Poles - Sale"
    C:W  =C30*$I$7   <- as written in C39  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[40] B="Firewood- Self Use"
    C:W  =C31*$J$7   <- as written in C40  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=1.387927872, H=1.387927872, I=1.387927872, J=1.387927872, K=0.8277932619, L=0.8277932619, M=0.8277932619, N=0.8277932619, O=0.8277932619, P=0.8277932619, Q=0.8277932619, R=0.8277932619, S=0.8277932619, T=0.8277932619, U=0.8277932619, V=0.8277932619, W=0.8277932619
[41] B="Poles - Self Use"
    C:W  =C32*$K$7   <- as written in C41  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0.01741297866, I=0.01741297866, J=0.01741297866, K=0.01038551548, L=0.01038551548, M=0.01038551548, N=0.01038551548, O=0.01038551548, P=0.01038551548, Q=0.01038551548, R=0.01038551548, S=0.01038551548, T=0.01038551548, U=0.01038551548, V=0.01038551548, W=0.01038551548
[42] B="TOTAL REVENUE"
    C:W  =SUM(C34:C41)   <- as written in C42  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=2.21570063, H=1.977595782, I=1.739568615, J=7.942769332, K=1.037520182, L=1.037520182, M=1.037520182, N=1.037520182, O=1.037520182, P=1.037520182, Q=1.037520182, R=1.037520182, S=1.037520182, T=1.037520182, U=1.037520182, V=1.037520182, W=1.037520182
[43] B="Total revenue, adjusted for inflation"
    C:W  =C42*C23   <- as written in C43  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=2.21570063, H=1.977595782, I=1.739568615, J=7.942769332, K=1.037520182, L=1.037520182, M=1.037520182, N=1.037520182, O=1.037520182, P=1.037520182, Q=1.037520182, R=1.037520182, S=1.037520182, T=1.037520182, U=1.037520182, V=1.037520182, W=1.037520182
[44] B="COST PER TREE"
[45] B="Input Costs (one time)"
    C  =H18   <- as written in C45  fmt "$"#,##0.00
        values: C=0.00462962963
[46] B="Labour Costs"
    C:W  =ifs($L$9=0,$J$18 ,$L$9>C$21,$J$18 ,$L$9<=C$21,$J$18*$P$8)   <- as written in C46  fmt "$"#,##0.00
        values: C=0.537037037, D=0.537037037, E=0.537037037, F=0.537037037, G=0.537037037, H=0.537037037, I=0.537037037, J=0.3203016882, K=0.3203016882, L=0.3203016882, M=0.3203016882, N=0.3203016882, O=0.3203016882, P=0.3203016882, Q=0.3203016882, R=0.3203016882, S=0.3203016882, T=0.3203016882, U=0.3203016882, V=0.3203016882, W=0.3203016882
[47] B="Land Opportunity Costs"
    C:W  =ifs($L$9=0,$L$18,$L$9>C$21,$L$18,$L$9<=C$21,$L$18*$P$8)   <- as written in C47  fmt "$"#,##0.00
        values: C=0.02712898443, D=0.02712898443, E=0.02712898443, F=0.02712898443, G=0.02712898443, H=0.02712898443, I=0.02712898443, J=0.01618037289, K=0.01618037289, L=0.01618037289, M=0.01618037289, N=0.01618037289, O=0.01618037289, P=0.01618037289, Q=0.01618037289, R=0.01618037289, S=0.01618037289, T=0.01618037289, U=0.01618037289, V=0.01618037289, W=0.01618037289
[48] B="TOTAL COSTS"
    C:W  =SUM(C45:C47)   <- as written in C48  fmt "$"#,##0.00
        values: C=0.5687956511, D=0.5641660215, E=0.5641660215, F=0.5641660215, G=0.5641660215, H=0.5641660215, I=0.5641660215, J=0.3364820611, K=0.3364820611, L=0.3364820611, M=0.3364820611, N=0.3364820611, O=0.3364820611, P=0.3364820611, Q=0.3364820611, R=0.3364820611, S=0.3364820611, T=0.3364820611, U=0.3364820611, V=0.3364820611, W=0.3364820611
[49] B="Total costs, adjusted for inflation"
    C:W  =C48*C23   <- as written in C49  fmt "$"#,##0.00
        values: C=0.5687956511, D=0.5641660215, E=0.5641660215, F=0.5641660215, G=0.5641660215, H=0.5641660215, I=0.5641660215, J=0.3364820611, K=0.3364820611, L=0.3364820611, M=0.3364820611, N=0.3364820611, O=0.3364820611, P=0.3364820611, Q=0.3364820611, R=0.3364820611, S=0.3364820611, T=0.3364820611, U=0.3364820611, V=0.3364820611, W=0.3364820611
[50] B="PROFIT PER TREE"
[51] B="PROFIT PER TREE"
    C:W  =C42-C48   <- as written in C51  fmt "$"#,##0.00
        values: C=-0.5687956511, D=-0.5641660215, E=-0.5641660215, F=-0.5641660215, G=1.651534608, H=1.41342976, I=1.175402594, J=7.606287271, K=0.7010381205, L=0.7010381205, M=0.7010381205, N=0.7010381205, O=0.7010381205, P=0.7010381205, Q=0.7010381205, R=0.7010381205, S=0.7010381205, T=0.7010381205, U=0.7010381205, V=0.7010381205, W=0.7010381205
[52] B="Profit per tree, adjusted for inflation"
    C:W  =C43-C49   <- as written in C52  fmt "$"#,##0.00
        values: C=-0.5687956511, D=-0.5641660215, E=-0.5641660215, F=-0.5641660215, G=1.651534608, H=1.41342976, I=1.175402594, J=7.606287271, K=0.7010381205, L=0.7010381205, M=0.7010381205, N=0.7010381205, O=0.7010381205, P=0.7010381205, Q=0.7010381205, R=0.7010381205, S=0.7010381205, T=0.7010381205, U=0.7010381205, V=0.7010381205, W=0.7010381205
[53] B="All profit (including ongoing)"
[54] B="Incremental trees" [note]
    C:W  entered values: C=8, D=8, E=8, F=8, G=8, H=8, I=8, J=8, K=8, L=8, M=8, N=8, O=8, P=8, Q=8, R=8, S=8, T=8, U=8, V=8, W=8  fmt #,##0
[55] B="Discount for substitution" [note]
    C:W  ='Substitution Evidence'!$B$22   <- as written in C55  fmt 0%
        values: C=0.910738293, D=0.910738293, E=0.910738293, F=0.910738293, G=0.910738293, H=0.910738293, I=0.910738293, J=0.910738293, K=0.910738293, L=0.910738293, M=0.910738293, N=0.910738293, O=0.910738293, P=0.910738293, Q=0.910738293, R=0.910738293, S=0.910738293, T=0.910738293, U=0.910738293, V=0.910738293, W=0.910738293
[56] B="Adjusted incremental trees"
    C:W  =C54*C55   <- as written in C56  fmt #,##0
        values: C=7.285906344, D=7.285906344, E=7.285906344, F=7.285906344, G=7.285906344, H=7.285906344, I=7.285906344, J=7.285906344, K=7.285906344, L=7.285906344, M=7.285906344, N=7.285906344, O=7.285906344, P=7.285906344, Q=7.285906344, R=7.285906344, S=7.285906344, T=7.285906344, U=7.285906344, V=7.285906344, W=7.285906344
[57] B="Adjusted profit"
    C:W  =C56*C52   <- as written in C57  fmt #,##0
        values: C=-4.144191843, D=-4.110460795, E=-4.110460795, F=-4.110460795, G=12.03292648, H=10.29811686, I=8.563873214, J=55.41869669, K=5.107698089, L=5.107698089, M=5.107698089, N=5.107698089, O=5.107698089, P=5.107698089, Q=5.107698089, R=5.107698089, S=5.107698089, T=5.107698089, U=5.107698089, V=5.107698089, W=5.107698089
[58] B="Household Annual Income (Mean)" [note]
    C  ='Household Income'!$G$5*12   <- as written in C58  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1470.263563
    D:W  =$C58*D23   <- as written in D58  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=1470.263563, E=1470.263563, F=1470.263563, G=1470.263563, H=1470.263563, I=1470.263563, J=1470.263563, K=1470.263563, L=1470.263563, M=1470.263563, N=1470.263563, O=1470.263563, P=1470.263563, Q=1470.263563, R=1470.263563, S=1470.263563, T=1470.263563, U=1470.263563, V=1470.263563, W=1470.263563
[59] B="Change in ln(income) due to program"
    C:W  =ln(C58+C57)-ln(C58)   <- as written in C59  fmt #,##0.00
        values: C=-0.00282265269, D=-0.002799645928, E=-0.002799645928, F=-0.002799645928, G=0.008150887966, H=0.006979849919, I=0.005807821656, J=0.03700001414, K=0.003467981276, L=0.003467981276, M=0.003467981276, N=0.003467981276, O=0.003467981276, P=0.003467981276, Q=0.003467981276, R=0.003467981276, S=0.003467981276, T=0.003467981276, U=0.003467981276, V=0.003467981276, W=0.003467981276
[60] B="GiveWell discount rate" [note]
    C  entered values: C=0.065  fmt 0.0%
[61] B="Discount"
    C:W  =1/(1+$C$60)^C21   <- as written in C61  fmt #,##0.00
        values: C=1, D=0.9389671362, E=0.8816592828, F=0.8278490918, G=0.7773230909, H=0.7298808365, I=0.6853341188, J=0.6435062148, K=0.6042311876, L=0.5673532278, M=0.5327260355, N=0.5002122399, O=0.4696828544, P=0.4410167647, Q=0.4141002485, R=0.3888265244, S=0.3650953281, T=0.3428125147, U=0.3218896851, V=0.3022438358, W=0.2837970289
[62] B="Present value of change in ln(income)"
    C:W  =C61*C59   <- as written in C62  fmt #,##0.000
        values: C=-0.00282265269, D=-0.002628775519, E=-0.002468333821, F=-0.002317684339, G=0.006335873427, H=0.005094458698, I=0.003980298337, J=0.02380973905, K=0.002095462445, L=0.001967570371, M=0.001847483917, N=0.001734726682, O=0.001628851345, P=0.001529437882, Q=0.001436091908, R=0.001348443106, S=0.001266143762, T=0.001188867382, U=0.001116307401, V=0.001048175963, W=0.0009842027826
[64] B="Household members" [note]
    C:W  entered values: C=5, D=5, E=5, F=5, G=4, H=4, I=4, J=4, K=3, L=3, M=3, N=3, O=3, P=3, Q=3, R=3, S=3, T=3, U=3, V=3, W=3  fmt #,##0
[65] B="Present value of change in ln(income) after accounting for household multiplier"
    C:W  =C64*C62   <- as written in C65  fmt #,##0.00
        values: C=-0.01411326345, D=-0.0131438776, E=-0.0123416691, F=-0.01158842169, G=0.02534349371, H=0.02037783479, I=0.01592119335, J=0.09523895618, K=0.006286387336, L=0.005902711113, M=0.00554245175, N=0.005204180047, O=0.004886554034, P=0.004588313647, Q=0.004308275725, R=0.004045329319, S=0.003798431286, T=0.003566602146, U=0.003348922203, V=0.00314452789, W=0.002952608348
[66] B="Total present value of change in ln(income) after accounting for household multiplier, 15 years"
    C  =sum(C65:R65)   <- as written in C66  fmt #,##0.000
        values: C=0.1464584492
[67] B="Total present value of change in ln(income), 10 years"
    C  =sum(C65:M65)   <- as written in C67  fmt #,##0.00
        values: C=0.1234257964
```
