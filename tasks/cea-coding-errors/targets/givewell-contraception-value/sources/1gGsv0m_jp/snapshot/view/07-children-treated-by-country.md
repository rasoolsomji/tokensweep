# Children treated by country

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: MiracleFeet Budget. Highlighted cells indicate calculations or additions made by GiveWell."
[3] F="2028 / Exit year" [note] | G="Total - Grant Period" | J="3 country budget (with exit year) (FY July 1 - June 30)"
    B:E  entered values: B=2024, C=2025, D=2026, E=2027
[4] A="Philippines infants enrolled" | Q="Total - Grant Period" | S="Cost breakdown by country and budget type" [note] | Y="Total - Grant Period"
    B:F  =L30   <- as written in B4  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=773, C=1147.5, D=1681.5, E=1900, F=1900
    G  =SUM(B4:F4)   <- as written in G4  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=7402
    K:P,T:X  entered values: K=2023, L=2024, M=2025, N=2026, O=2027, P=2028, T=2024, U=2025, V=2026, W=2027, X=2028
    H:J,R  EMPTY (no value, no formula)
[5] A="Adjusted # of infants enrolled" | J="Country Budget" | S="Philippines country + program management budgets"
    B:F  =B4*'Cost-effectiveness analysis (CE'!$B$5   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=579.75, C=860.625, D=1261.125, E=1425, F=1425
    G,Y  =SUM(B5:F5)   <- as written in G5  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=5551.5, Y=1993314
    T:X  =SUM(L6,L13)   <- as written in T5  (pattern 3 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: T=293233, U=352152, V=430541, W=458694, X=458694
    H:I,K:R  EMPTY (no value, no formula)
[6] A="Philippines budget (including overhead costs)" | J="Philippines" | S="Philippines Total Budget (including overhead costs)"
    B:F  =T6   <- as written in B6  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=346014.94, C=415539.36, D=508038.38, E=541258.92, F=541258.92
    G,Q,Y  =SUM(B6:F6)   <- as written in G6  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: G=2352110.52, Q=1748230, Y=2352110.52
    K  entered values: K=206700  fmt "$"#,##0
    L:O  entered values: L=245000, M=305000, N=382230, O=408000  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    P  =O6   <- as written in P6  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: P=408000
    T:X  =T5*1.18   <- as written in T6  (pattern 4 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: T=346014.94, U=415539.36, V=508038.38, W=541258.92, X=541258.92
    H:I,R  EMPTY (no value, no formula)
[7] A="Philippines cost per infant enrolled (unadjusted)" | J="Chad" | S="Chad country + program management budgets"
    B:G  =B6/B4   <- as written in B7  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=447.6260543, C=362.1258039, D=302.1340351, E=284.8731158, F=284.8731158, G=317.76689
    K:O  entered values: K=26250, L=112830.4, M=145000, N=197830.4, O=212830.4  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    P  =O7   <- as written in P7  (pattern 2 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: P=212830.4
    Q,Y  =SUM(L7:P7)   <- as written in Q7  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: Q=881321.6, Y=1102257.6
    T:X  =SUM(L7,L14)   <- as written in T7  (pattern 4 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: T=163807.4, U=187309, V=239842.4, W=255649.4, X=255649.4
    H:I,R  EMPTY (no value, no formula)
[8] A="Philippines cost per infant enrolled (adjusted)" | J="Côte d'Ivoire" | K="-" | S="Chad Total Budget (including overhead costs)"
    B:G  =B6/B5   <- as written in B8  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=596.8347391, C=482.8344052, D=402.8453801, E=379.8308211, F=379.8308211, G=423.6891867
    L:O  entered values: L=140000, M=202000, N=245000, O=266000  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    P  =O8   <- as written in P8  (pattern 2 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: P=266000
    Q,Y  =SUM(L8:P8)   <- as written in Q8  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: Q=1119000, Y=1300663.968
    T:X  =T7*1.18   <- as written in T8  (pattern 4 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: T=193292.732, U=221024.62, V=283014.032, W=301666.292, X=301666.292
    H:I,R  EMPTY (no value, no formula)
[9] J="Total" | S="Cote d'Ivoire country + program management budgets"
    K:O  entered values: K=232950, L=497830.4, M=652000, N=825060.4, O=886830.4  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    P  =O9   <- as written in P9  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: P=886830.4
    Q,Y  =SUM(L9:P9)   <- as written in Q9  (pattern 2 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: Q=3748551.6, Y=1320175
    T:X  =SUM(L8,L15)   <- as written in T9  (pattern 3 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: T=181078, U=240304, V=284309, W=307242, X=307242
    R  EMPTY (no value, no formula)
[10] A="Chad infants enrolled" | S="Cote d'Ivoire Total Budget (including overhead costs)"
    B:F  =L33   <- as written in B10  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=209.95, C=323.25, D=532.8, E=649.9, F=649.9
    G,Y  =SUM(B10:F10)   <- as written in G10  (pattern 2 of 4 in this row)  fmt #,##0
        values: G=2365.8, Y=1557806.5
    P  =O10   <- as written in P10  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: P=
    T:X  =T9*1.18   <- as written in T10  (pattern 4 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: T=213672.04, U=283558.72, V=335484.62, W=362545.56, X=362545.56
    H:O,Q:R  EMPTY (no value, no formula)
[11] A="Adjusted # of infants enrolled" | S="M&E costs"
    B:F  =B10*'Cost-effectiveness analysis (CE'!$C$5   <- as written in B11  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=157.4625, C=242.4375, D=399.6, E=487.425, F=487.425
    G,Y  =SUM(B11:F11)   <- as written in G11  (pattern 2 of 5 in this row)  fmt #,##0
        values: G=1774.35, Y=300000
    P  =O11   <- as written in P11  (pattern 3 of 5 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: P=
    T  =SUM(K19,L19)   <- as written in T11  (pattern 4 of 5 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: T=125000
    U:X  =M19   <- as written in U11  (pattern 5 of 5 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: U=25000, V=25000, W=125000, X=-
    H:O,Q:R  EMPTY (no value, no formula)
[12] A="Chad budget (including overhead costs)" | J="Program Management Budget" | S="Total M&E costs (including overhead)" | X="-"
    B:F  =T8   <- as written in B12  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=193292.732, C=221024.62, D=283014.032, E=301666.292, F=301666.292
    G,Y  =SUM(B12:F12)   <- as written in G12  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: G=1300663.968, Y=354000
    P  =O12   <- as written in P12  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: P=
    T:W  =T11*1.18   <- as written in T12  (pattern 4 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: T=147500, U=29500, V=29500, W=147500
    H:I,K:O,Q:R  EMPTY (no value, no formula)
[13] A="Chad cost per infant enrolled (unadjusted)" | J="Philippines"
    B:G  =B12/B10   <- as written in B13  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=920.6607859, C=683.7575251, D=531.1824925, E=464.173399, F=464.173399, G=549.7776515
    K  entered values: K=45913  fmt "$"#,##0
    L:O  entered values: L=48233, M=47152, N=48311, O=50694  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    P  =O13   <- as written in P13  (pattern 2 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: P=50694
    Q  =SUM(L13:P13)   <- as written in Q13  (pattern 3 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: Q=245084
    H:I  EMPTY (no value, no formula)
[14] A="Chad cost per infant enrolled (adjusted)" | J="Chad" | S="Total Budget"
    B:G  =B12/(B10*'Cost-effectiveness analysis (CE'!$C$5)   <- as written in B14  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=1227.547715, C=911.6767002, D=708.2433233, E=618.8978653, F=618.8978653, G=733.0368687
    K:O  entered values: K=48205, L=50977, M=42309, N=42012, O=42819  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    P  =O14   <- as written in P14  (pattern 2 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: P=42819
    Q,Y  =SUM(L14:P14)   <- as written in Q14  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: Q=220936, Y=5564580.988
    T:X  =SUM(T6,T8,T10,T12)   <- as written in T14  (pattern 4 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: T=900479.712, U=949622.7, V=1156037.032, W=1352970.772, X=1205470.772
    H:I,R  EMPTY (no value, no formula)
[15] J="Côte d'Ivoire" | K="-" | S="Total Budget without M&E"
    L:O  entered values: L=41078, M=38304, N=39309, O=41242  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    P  =O15   <- as written in P15  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: P=41242
    Q,Y  =SUM(L15:P15)   <- as written in Q15  (pattern 2 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: Q=201175, Y=5210580.988
    T:X  =SUM(T6,T8,T10)   <- as written in T15  (pattern 3 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: T=752979.712, U=920122.7, V=1126537.032, W=1205470.772, X=1205470.772
    R  EMPTY (no value, no formula)
[16] A="Cote d'Ivoire infants enrolled"
    B:F  =L36   <- as written in B16  (pattern 1 of 3 in this row)  fmt 0
        values: B=287.3, C=497.25, D=729, E=882.7, F=882.7
    G  =SUM(B16:F16)   <- as written in G16  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=3278.95
    P  =O16   <- as written in P16  (pattern 3 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: P=
    H:O  EMPTY (no value, no formula)
[17] A="Adjusted # of infants enrolled" | J="Total"
    B:F  =B16*'Cost-effectiveness analysis (CE'!$D$5   <- as written in B17  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=215.475, C=372.9375, D=546.75, E=662.025, F=662.025
    G,Q  =SUM(B17:F17)   <- as written in G17  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=2459.2125, Q=667195
    K  entered values: K=94118  fmt "$"#,##0
    L:O  entered values: L=140288, M=127765, N=129632, O=134755  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    P  =O17   <- as written in P17  (pattern 3 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: P=134755
    H:I  EMPTY (no value, no formula)
[18] A="Cote d'Ivoire budget (including overhead costs)"
    B:F  =T10   <- as written in B18  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=213672.04, C=283558.72, D=335484.62, E=362545.56, F=362545.56
    G  =SUM(B18:F18)   <- as written in G18  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=1557806.5
[19] A="Cote d'Ivoire cost per infant enrolled (unadjusted)" | J="Incremental study costs" | P="-" [note]
    B:G  =B18/B16   <- as written in B19  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=743.7244692, C=570.2538361, D=460.1983813, E=410.7234168, F=410.7234168, G=475.0930938
    K:O  entered values: K=100000, L=25000, M=25000, N=25000, O=125000  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    Q  =SUM(K19:P19)   <- as written in Q19  (pattern 2 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: Q=300000
    H:I  EMPTY (no value, no formula)
[20] A="Cote d'Ivoire cost per infant enrolled (adjusted)" | J="MF overhead (programming)" [note]
    B:G  =B18/(B16*'Cost-effectiveness analysis (CE'!$D$5)   <- as written in B20  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=991.6326256, C=760.3384481, D=613.5978418, E=547.6312224, F=547.6312224, G=633.4574584
    K:P  =SUM(K9, K17)*0.18   <- as written in K20  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=58872.24, L=114861.312, M=140357.7, N=171844.632, O=183885.372, P=183885.372
    Q  =SUM(L20:P20)   <- as written in Q20  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: Q=794834.388
    H:I  EMPTY (no value, no formula)
[21] J="MF overhead (M&E)" [note] | P="-"
    K:O  =K19*0.18   <- as written in K21  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: K=18000, L=4500, M=4500, N=4500, O=22500
    Q  =SUM(K21:P21)   <- as written in Q21  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: Q=54000
[22] D="Total infants enrolled" | J="Grant Total"
    G  =sum(G4,G10,G16)   <- as written in G22  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: G=13046.75
    K  =SUM(K19,K21)   <- as written in K22  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: K=118000
    L:P  =SUM(L19:L21)   <- as written in L22  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: L=144361.312, M=169857.7, N=201344.632, O=331385.372, P=183885.372
    Q  =SUM(K22:P22)   <- as written in Q22  (pattern 4 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: Q=1148834.388
    H:I  EMPTY (no value, no formula)
[23] D="Total grant amount (excluding enhanced M&E)"
    G  =sum(G6,G12,G18)   <- as written in G23  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=5210580.988
[24] D="Total cost per infant enrolled" | J="Grant total, with Exit Funding and M&E"
    G  =G23/G22   <- as written in G24  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=399.3776985
    Q  =SUM(Q9,Q17,Q22)   <- as written in Q24  (pattern 2 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: Q=5564580.988
[25] J="Grant total, with Exit Funding but no M&E"
    Q  =SUM(Q9,Q17,Q20)   <- as written in Q25  fmt "$"#,##0
        values: Q=5210580.988
[26] D="Total grant amount (including enhanced M&E)"
    G  =G23+300000*1.18   <- as written in G26  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=5564580.988
[29] J="# Infants" | Q="Total - Five Year Grant Period"
    K:P  entered values: K=2023, L=2024, M=2025, N=2026, O=2027, P=2028
[30] J="Philippines"
    K  entered values: K=560  fmt 0
    L:O  entered values: L=773, M=1147.5, N=1681.5, O=1900  fmt #,##0
    P  =O30   <- as written in P30  (pattern 1 of 2 in this row)  fmt #,##0
        values: P=1900
    Q  =sum(L30:P30)   <- as written in Q30  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=7402
[31] J="Year on year growth, #"
    L:P  =L30-K30   <- as written in L31  fmt #,##0
        values: L=213, M=374.5, N=534, O=218.5, P=0
[32] J="Year-on-year growth, Philippines"
    L:O  =L30/K30   <- as written in L32  fmt 0%
        values: L=1.380357143, M=1.484476067, N=1.465359477, O=1.129943503
[33] J="Chad" | K="-"
    L:O  entered values: L=209.95, M=323.25, N=532.8, O=649.9  fmt 0
    P  =O33   <- as written in P33  (pattern 1 of 2 in this row)  fmt #,##0
        values: P=649.9
    Q  =sum(L33:P33)   <- as written in Q33  (pattern 2 of 2 in this row)  fmt 0
        values: Q=2365.8
[34] J="Year on year growth, #"
    M:P  =M33-L33   <- as written in M34  fmt #,##0
        values: M=113.3, N=209.55, O=117.1, P=0
[35] J="Year-on-year growth, Chad"
    M:O  =M33/L33   <- as written in M35  fmt 0%
        values: M=1.539652298, N=1.648259861, O=1.219782282
[36] J="Côte d'Ivoire" | K="-"
    L:O  entered values: L=287.3, M=497.25, N=729, O=882.7  fmt 0
    P  =O36   <- as written in P36  (pattern 1 of 2 in this row)  fmt #,##0
        values: P=882.7
    Q  =sum(L36:P36)   <- as written in Q36  (pattern 2 of 2 in this row)  fmt 0
        values: Q=3278.95
[37] J="Year on year growth, #"
    M:P  =M36-L36   <- as written in M37  fmt #,##0
        values: M=209.95, N=231.75, O=153.7, P=0
[38] J="Year-on-year growth, Cote d'Ivoire"
    M:O  =M36/L36   <- as written in M38  fmt 0%
        values: M=1.730769231, N=1.466063348, O=1.210836763
[39] J="Total"
    K  entered values: K=605  fmt 0
    L:O  entered values: L=1270.25, M=1968, N=2943.3, O=3432.6  fmt #,##0
    P  =O39   <- as written in P39  (pattern 1 of 2 in this row)  fmt #,##0
        values: P=3432.6
    Q  =sum(L39:P39)   <- as written in Q39  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=13046.75
[41] J="# Neglected Cases"
[42] J="Philippines"
    K:O  entered values: K=240, L=257, M=202.5, N=88.5, O=100  fmt 0
    P  =O42   <- as written in P42  fmt 0
        values: P=100
[43] J="Chad"
    L:O  entered values: L=113.05, M=107.75, N=59.2, O=20.1  fmt 0
    P  =O43   <- as written in P43  fmt 0
        values: P=20.1
[44] J="Côte d'Ivoire" | K="-"
    L:O  entered values: L=154.7, M=165.75, N=81, O=27.3  fmt 0
    P  =O44   <- as written in P44  fmt 0
        values: P=27.3
[45] J="Total"
    K:O  entered values: K=270, L=524.75, M=476, N=228.7, O=147.4  fmt 0
    P  =SUM(P42:P44)   <- as written in P45  (pattern 1 of 2 in this row)  fmt 0
        values: P=147.4
    Q  =SUM(L45:P45)   <- as written in Q45  (pattern 2 of 2 in this row)  fmt 0
        values: Q=1524.25
[48] J="Growth in number of infants treated over time (with adjustment for optimism in targets)"
[49] Q="Average increase"
    K  entered values: K=2023
    L:P  =L29   <- as written in L49
        values: L=2024, M=2025, N=2026, O=2027, P=2028
[50] J="Philippines"
    K  =K30   <- as written in K50  (pattern 1 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: K=560
    L:P  =L30*'Cost-effectiveness analysis (CE'!$B$5   <- as written in L50  (pattern 2 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: L=579.75, M=860.625, N=1261.125, O=1425, P=1425
    Q  =(O50-K50)/5   <- as written in Q50  (pattern 3 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: Q=173
[51] J="Chad"
    L:P  =L33*'Cost-effectiveness analysis (CE'!$C$5   <- as written in L51  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: L=157.4625, M=242.4375, N=399.6, O=487.425, P=487.425
    Q  =O51/5   <- as written in Q51  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: Q=97.485
[52] J="Côte d'Ivoire"
    L:P  =L36*'Cost-effectiveness analysis (CE'!$D$5   <- as written in L52  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: L=215.475, M=372.9375, N=546.75, O=662.025, P=662.025
    Q  =O52/5   <- as written in Q52  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: Q=132.405
```
