# Malawi

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Program Information" [note]
[2] B="Country/Program" | C="Malawi" | G="Tree Products Usage and Price"
[3] B="Program Model" | C="Seedlings" | H="Annual Value Sources" | K="Full Cut Tree Value Source" | L="Uncut Trees"
[4] B="Species" | C="Albizia Lebbeck" | H="Firewood" | I="Poles" | J="TImber" | K="Trader Sales"
[5] B="Discount Rate" | G="Unit" | H="bundle" | I="poles" | J="bundle" | K:L="Tree"
    C  entered values: C=0.075  fmt 0.00%
[6] B="Exchange Rate" | G="Unit Price (Local)"
    C  entered values: C=740
    H:K  entered values: H=212, I=1661, J=2953, K=6000  fmt #,##0.00
    D:F  EMPTY (no value, no formula)
[7] G="Unit Price (USD)"
    H:L  =H6/$C$6   <- as written in H7  fmt "$"#,##0.00
        values: H=0.2864864865, I=2.244594595, J=3.990540541, K=8.108108108, L=0
[8] G="% trees farmer uses for this product in a given year"
    H:K  entered values: H=0.5, I=0.1, J=0.1, K=0.5  fmt 0%
    L  =1-K8   <- as written in L8  fmt 0%
        values: L=0.5
[9] B="IMPACT" | G="Year product start getting used"
    H:K  entered values: H=6, I=7, J=10, K=12
[10] B="NPV/Albizia Lebbeck Tree" | G="Unit / Tree/Year"
    C  =(npv(C5, D38:W38)+C38)   <- as written in C10  fmt "$"#,##0.00
        values: C=4.782544936
    H:J  entered values: H=3.5, I=3.5, J=3.5  fmt #,##0.00
    D:F  EMPTY (no value, no formula)
[12] G="Farmer Costs Per Tree"
[13] G="Input Costs per tree" | I="Labour Costs per tree" | K="Land Opportunity Cost per tree"
[14] G="Cost of Seedlings" | I="Maint.Day/Tree/Yr" | K="Land per Tree (m2)"
    H  entered values: H=0  fmt "$"#,##0.00
    J  entered values: J=0.5  fmt #,##0.00
    L  entered values: L=1  fmt 0.00
[15] G="Other Input Costs" | I="Labor Cost / Day" | K="Profit (acre) of alt. crop"
    H,L  entered values: H=0, L=106.63  fmt "$"#,##0.00
    J  =(1916/2)/C6   <- as written in J15  fmt "$"#,##0.00
        values: J=1.294594595
[16] K="% of trees displacing productive land"
    L  entered values: L=0.15  fmt 0%
[17] G="Total Input Costs (USD)" | I="Labour Cost (USD)" | K="Land Opp Cost (USD)"
    H  =H14+H15   <- as written in H17  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=0
    J  =J14*J15   <- as written in J17  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: J=0.6472972973
    L  =(L15/4047*L14)*L16   <- as written in L17  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: L=0.003952186805
[19] B="Year --->"
    C:W  entered values: C=0, D=1, E=2, F=3, G=4, H=5, I=6, J=7, K=8, L=9, M=10, N=11, O=12, P=13, Q=14, R=15, S=16, T=17, U=18, V=19, W=20  fmt #,##0
[20] B="QUANTITY PER TREE"
[21] B="Trader Sale (tree)"
    C:W  =if(C$19=$K$9,($K$8), 0)   <- as written in C21  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0.5, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[22] B="Firewood (bundle)"
    C:W  =if(and(C$19>=$H$9,C$19<=$K$9),($H$8*$H$10), if(C$19>$K$9, ($L$8*$H$8*$H$10), 0))   <- as written in C22  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=1.75, J=1.75, K=1.75, L=1.75, M=1.75, N=1.75, O=1.75, P=0.875, Q=0.875, R=0.875, S=0.875, T=0.875, U=0.875, V=0.875, W=0.875
[23] B="Poles (poles)"
    C:W  =if(and(C$19>=$I$9,C$19<=$K$9),($I$8*$I$10), if(C$19>$K$9, ($L$8*$I$8*$I$10), 0))   <- as written in C23  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0.35, K=0.35, L=0.35, M=0.35, N=0.35, O=0.35, P=0.175, Q=0.175, R=0.175, S=0.175, T=0.175, U=0.175, V=0.175, W=0.175
[24] B="Timber (bundle)"
    C:W  =if(and(C$19>=$J$9,C$19<=$K$9),($J$8*$J$10), if(C$19>$K$9, ($L$8*$J$8*$J$10), 0))   <- as written in C24  fmt #,##0.0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0.35, N=0.35, O=0.35, P=0.175, Q=0.175, R=0.175, S=0.175, T=0.175, U=0.175, V=0.175, W=0.175
[25] B="REVENUE PER TREE"
[26] B="Trader Sale"
    C:W  =C21*$K$7   <- as written in C26  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=4.054054054, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0
[27] B="Firewood"
    C:W  =C22*$H$7   <- as written in C27  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0.5013513514, J=0.5013513514, K=0.5013513514, L=0.5013513514, M=0.5013513514, N=0.5013513514, O=0.5013513514, P=0.2506756757, Q=0.2506756757, R=0.2506756757, S=0.2506756757, T=0.2506756757, U=0.2506756757, V=0.2506756757, W=0.2506756757
[28] B="Poles"
    C:W  =C23*$I$7   <- as written in C28  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0.7856081081, K=0.7856081081, L=0.7856081081, M=0.7856081081, N=0.7856081081, O=0.7856081081, P=0.3928040541, Q=0.3928040541, R=0.3928040541, S=0.3928040541, T=0.3928040541, U=0.3928040541, V=0.3928040541, W=0.3928040541
[29] B="Timber"
    C:W  =C24*$J$7   <- as written in C29  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=1.396689189, N=1.396689189, O=1.396689189, P=0.6983445946, Q=0.6983445946, R=0.6983445946, S=0.6983445946, T=0.6983445946, U=0.6983445946, V=0.6983445946, W=0.6983445946
[30] B="TOTAL REVENUE"
    C:W  =SUM(C26:C29)   <- as written in C30  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0.5013513514, J=1.286959459, K=1.286959459, L=1.286959459, M=2.683648649, N=2.683648649, O=6.737702703, P=1.341824324, Q=1.341824324, R=1.341824324, S=1.341824324, T=1.341824324, U=1.341824324, V=1.341824324, W=1.341824324
[31] B="COST PER TREE"
[32] B="Input Costs (one time)"
    C  =-H17   <- as written in C32  fmt #,##0.00
        values: C=0
[33] B="Labour Costs"
    C:W  =ifs($K$9=0,$J$17 ,$K$9>C$19,$J$17 ,$K$9<=C$19,$J$17*$L$8)   <- as written in C33  fmt "$"#,##0.00
        values: C=0.6472972973, D=0.6472972973, E=0.6472972973, F=0.6472972973, G=0.6472972973, H=0.6472972973, I=0.6472972973, J=0.6472972973, K=0.6472972973, L=0.6472972973, M=0.6472972973, N=0.6472972973, O=0.3236486486, P=0.3236486486, Q=0.3236486486, R=0.3236486486, S=0.3236486486, T=0.3236486486, U=0.3236486486, V=0.3236486486, W=0.3236486486
[34] B="Land Opportunity Costs"
    C:W  =ifs($K$9=0,$L$17,$K$9>C$19,$L$17,$K$9<=C$19,$L$17*$L$8)   <- as written in C34  fmt "$"#,##0.00
        values: C=0.003952186805, D=0.003952186805, E=0.003952186805, F=0.003952186805, G=0.003952186805, H=0.003952186805, I=0.003952186805, J=0.003952186805, K=0.003952186805, L=0.003952186805, M=0.003952186805, N=0.003952186805, O=0.001976093403, P=0.001976093403, Q=0.001976093403, R=0.001976093403, S=0.001976093403, T=0.001976093403, U=0.001976093403, V=0.001976093403, W=0.001976093403
[35] B="TOTAL COSTS"
    C:W  =SUM(C32:C34)   <- as written in C35  fmt "$"#,##0.00
        values: C=0.6512494841, D=0.6512494841, E=0.6512494841, F=0.6512494841, G=0.6512494841, H=0.6512494841, I=0.6512494841, J=0.6512494841, K=0.6512494841, L=0.6512494841, M=0.6512494841, N=0.6512494841, O=0.3256247421, P=0.3256247421, Q=0.3256247421, R=0.3256247421, S=0.3256247421, T=0.3256247421, U=0.3256247421, V=0.3256247421, W=0.3256247421
[37] B="PROFIT PER TREE"
[38] B="PROFIT PER TREE"
    C:W  =C30-C35   <- as written in C38  fmt "$"#,##0.00
        values: C=-0.6512494841, D=-0.6512494841, E=-0.6512494841, F=-0.6512494841, G=-0.6512494841, H=-0.6512494841, I=-0.1498981328, J=0.6357099754, K=0.6357099754, L=0.6357099754, M=2.032399165, N=2.032399165, O=6.412077961, P=1.016199582, Q=1.016199582, R=1.016199582, S=1.016199582, T=1.016199582, U=1.016199582, V=1.016199582, W=1.016199582
[39] B="All profit (including ongoing)"
[40] B="Incremental trees" [note]
    C:W  entered values: C=4.71, D=4.71, E=4.71, F=4.71, G=4.71, H=4.71, I=4.71, J=4.71, K=4.71, L=4.71, M=4.71, N=4.71, O=4.71, P=4.71, Q=4.71, R=4.71, S=4.71, T=4.71, U=4.71, V=4.71, W=4.71  fmt #,##0
[41] B="Discount for substitution" [note]
    C:W  ='Substitution Evidence'!$B$22*(3.56/4.71)   <- as written in C41  fmt 0%
        values: C=0.6883711939, D=0.6883711939, E=0.6883711939, F=0.6883711939, G=0.6883711939, H=0.6883711939, I=0.6883711939, J=0.6883711939, K=0.6883711939, L=0.6883711939, M=0.6883711939, N=0.6883711939, O=0.6883711939, P=0.6883711939, Q=0.6883711939, R=0.6883711939, S=0.6883711939, T=0.6883711939, U=0.6883711939, V=0.6883711939, W=0.6883711939
[42] B="Adjusted incremental trees"
    C:W  =C40*C41   <- as written in C42  fmt #,##0
        values: C=3.242228323, D=3.242228323, E=3.242228323, F=3.242228323, G=3.242228323, H=3.242228323, I=3.242228323, J=3.242228323, K=3.242228323, L=3.242228323, M=3.242228323, N=3.242228323, O=3.242228323, P=3.242228323, Q=3.242228323, R=3.242228323, S=3.242228323, T=3.242228323, U=3.242228323, V=3.242228323, W=3.242228323
[43] B="Adjusted profit"
    C:W  =C42*C38   <- as written in C43  fmt #,##0
        values: C=-2.111499523, D=-2.111499523, E=-2.111499523, F=-2.111499523, G=-2.111499523, H=-2.111499523, I=-0.4860039716, J=2.061116887, K=2.061116887, L=2.061116887, M=6.589502135, N=6.589502135, O=20.78942077, P=3.294751068, Q=3.294751068, R=3.294751068, S=3.294751068, T=3.294751068, U=3.294751068, V=3.294751068, W=3.294751068
[44] B="Household Annual Income (Mean)" [note]
    C:W  ='Household Income'!$G$6*12   <- as written in C44  fmt #,##0
        values: C=912.8614346, D=912.8614346, E=912.8614346, F=912.8614346, G=912.8614346, H=912.8614346, I=912.8614346, J=912.8614346, K=912.8614346, L=912.8614346, M=912.8614346, N=912.8614346, O=912.8614346, P=912.8614346, Q=912.8614346, R=912.8614346, S=912.8614346, T=912.8614346, U=912.8614346, V=912.8614346, W=912.8614346
[45] B="Change in ln(income) due to program"
    C:W  =ln(C44+C43)-ln(C44)   <- as written in C45  fmt #,##0.00
        values: C=-0.002315735141, D=-0.002315735141, E=-0.002315735141, F=-0.002315735141, G=-0.002315735141, H=-0.002315735141, I=-0.0005325379871, J=0.002255318765, K=0.002255318765, L=0.002255318765, M=0.007192584241, N=0.007192584241, O=0.02251845208, P=0.003602758765, Q=0.003602758765, R=0.003602758765, S=0.003602758765, T=0.003602758765, U=0.003602758765, V=0.003602758765, W=0.003602758765
[46] B="GiveWell discount rate" [note]
    C  entered values: C=0.065  fmt 0.0%
[47] B="Discount"
    C:W  =1/(1+$C$46)^C19   <- as written in C47  fmt #,##0.00
        values: C=1, D=0.9389671362, E=0.8816592828, F=0.8278490918, G=0.7773230909, H=0.7298808365, I=0.6853341188, J=0.6435062148, K=0.6042311876, L=0.5673532278, M=0.5327260355, N=0.5002122399, O=0.4696828544, P=0.4410167647, Q=0.4141002485, R=0.3888265244, S=0.3650953281, T=0.3428125147, U=0.3218896851, V=0.3022438358, W=0.2837970289
[48] B="Present value of change in ln(income)"
    C:W  =C47*C45   <- as written in C48  fmt #,##0.000
        values: C=-0.002315735141, D=-0.002174399194, E=-0.002041689384, F=-0.001917079233, G=-0.001800074398, H=-0.001690210702, I=-0.0003649664521, J=0.001451311642, K=0.001362733936, L=0.001279562381, M=0.003831676888, N=0.003597818674, O=0.01057653085, P=0.001588877014, Q=0.0014919033, R=0.001400848169, S=0.001315350393, T=0.001235070792, U=0.001159690884, V=0.001088911629, W=0.001022452233
[50] B="Household members" [note]
    C:F  entered values: C=4.5, D=4.5, E=4.5, F=4.5  fmt #,##0.0
    G,K  =F50-1   <- as written in G50  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: G=3.5, K=2.5
    H:J,L:W  =G50   <- as written in H50  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: H=3.5, I=3.5, J=3.5, L=2.5, M=2.5, N=2.5, O=2.5, P=2.5, Q=2.5, R=2.5, S=2.5, T=2.5, U=2.5, V=2.5, W=2.5
[51] B="Present value of change in ln(income) after accounting for household multiplier"
    C:W  =C50*C48   <- as written in C51  fmt #,##0.00
        values: C=-0.01042080814, D=-0.009784796371, E=-0.009187602226, F=-0.008626856551, G=-0.006300260392, H=-0.005915737457, I=-0.001277382582, J=0.005079590746, K=0.003406834839, L=0.003198905953, M=0.009579192219, N=0.008994546685, O=0.02644132712, P=0.003972192536, Q=0.00372975825, R=0.003502120422, S=0.003288375983, T=0.00308767698, U=0.002899227211, V=0.002722279071, W=0.002556130583
[52] B="Total present value of change in ln(income) after accounting for household multiplier, 15 year"
    C  =sum(C51:R51)   <- as written in C52  fmt #,##0.00
        values: C=0.01639102506
[53] B="Total present value of change in ln(income), 10 years"
    C  =sum(C51:M51)   <- as written in C53  fmt #,##0.00
        values: C=-0.03024891996
```
