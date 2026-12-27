# IRC Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="IRC" [note] | B="DRC" | C="Burkina Faso" | D="Somalia" | E="Niger" | F="Chad (Guera)" | G="total"
[2] A="Total one-year country and HQ budget (allocated proportionally to country budget), USD"
    B  =sum(H12,H22)/15*12   <- as written in B2  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: B=1392608.32
    C  =sum(H9,H19,H29)/27*12   <- as written in C2  (pattern 2 of 6 in this row)  fmt "$"#,##0
        values: C=1624040.556
    D  =sum(H10,H20)/15*12   <- as written in D2  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: D=1226063.52
    E  =sum(H8,H18,H28)/27*12   <- as written in E2  (pattern 4 of 6 in this row)  fmt "$"#,##0
        values: E=1644340.556
    F  =sum(H11,H21,H31)/27*12   <- as written in F2  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: F=1183990.911
    G  =sum(B2:F2)   <- as written in G2  (pattern 6 of 6 in this row)  fmt "$"#,##0
        values: G=7071043.862
[4] A="IRC, Consolidated Extension Budgets, 2023-2026"
[5] A="3 Months BUDGET" | E="GW Data Collect° Costs" | F="% HQ LOE" | G="HQ COST SPLIT" | H="CALCULATION COST FOR CE" | I="TARGET" | J="Y4 CE"
[6] A="COUNTRY" | B="BUDGET DIRECT" | C="ICR" | D="TOTAL"
[7] A="HQ"
    B:D  entered values: B=133850, C=14871, D=148721  fmt #,##0
    E  entered values: E=0
[8] A="NIGER"
    B:D  entered values: B=259971, C=28693, D=288664  fmt #,##0
    E,I  entered values: E=0, I=3851
    F  entered values: F=0.2  fmt 0%
    G  =F8*$D$7   <- as written in G8  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=29744.2
    H  =D8+G8   <- as written in H8  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=318408.2
    J  entered values: J=82.68  fmt "$"#,##0.00
[9] A="BURKINA FASO"
    B:D  entered values: B=273094, C=23448, D=296542  fmt #,##0
    E,I  entered values: E=0, I=3395
    F  entered values: F=0.25  fmt 0%
    G  =F9*$D$7   <- as written in G9  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=37180.25
    H  =D9+G9   <- as written in H9  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=333722.25
    J  entered values: J=98.31  fmt "$"#,##0.00
[10] A="SOMALIA"
    B:D  entered values: B=189571, C=20840, D=210411  fmt #,##0
    E,I  entered values: E=0, I=2855
    F  entered values: F=0.2  fmt 0%
    G  =F10*$D$7   <- as written in G10  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=29744.2
    H  =D10+G10   <- as written in H10  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=240155.2
    J  entered values: J=84.13  fmt "$"#,##0.00
[11] A="CHAD"
    B:D  entered values: B=205769, C=21588, D=227357  fmt #,##0
    E,I  entered values: E=0, I=3985
    F  entered values: F=0.15  fmt 0%
    G  =F11*$D$7   <- as written in G11  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=22308.15
    H  =D11+G11   <- as written in H11  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=249665.15
    J  entered values: J=62.65  fmt "$"#,##0.00
[12] A="DRC"
    B:D  entered values: B=248758, C=27637, D=276395  fmt #,##0
    E,I  entered values: E=0, I=2644
    F  entered values: F=0.2  fmt 0%
    G  =F12*$D$7   <- as written in G12  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=29744.2
    H  =D12+G12   <- as written in H12  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=306139.2
    J  entered values: J=115.81  fmt "$"#,##0.00
[13] A="TOTAL"
    D,G,I  entered values: D=1448090, G=148721, I=16729  fmt #,##0
    E  entered values: E=0
    F  entered values: F=1  fmt 0%
    H  =sum(H8:H12)   <- as written in H13  fmt #,##0
        values: H=1448090
[15] A="Y4 BUDGET" | E="GW Data Collect° Costs" | F="% HQ LOE" | G="HQ COST SPLIT" [note] | H="CALCULATION COST FOR CE" [note] | I="TARGET" | J="Y4 CE"
[16] A="COUNTRY" | B="BUDGET DIRECT" | C="ICR" | D="TOTAL"
[17] A="HQ"
    B:E  entered values: B=950064, C=105052, D=1055116, E=87313  fmt #,##0
[18] A="NIGER"
    B:E,I  entered values: B=1409349, C=154593, D=1563941, E=60993, I=15404  fmt #,##0
    F  entered values: F=0.2  fmt 0%
    G  =$D$17*F18   <- as written in G18  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=211023.2
    H  =D18+G18   <- as written in H18  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=1774964.2
    J  entered values: J=110.13  fmt "$"#,##0.00
[19] A="BURKINA FASO"
    B:E,I  entered values: B=1346536, C=117041, D=1463577, E=71395, I=13578  fmt #,##0
    F  entered values: F=0.25  fmt 0%
    G  =$D$17*F19   <- as written in G19  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=263779
    H  =D19+G19   <- as written in H19  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=1727356
    J  entered values: J=120.35  fmt "$"#,##0.00
[20] A="SOMALIA"
    B:D,I  entered values: B=974056, C=107344, D=1081401, I=11418  fmt #,##0
    E  entered values: E=0
    F  entered values: F=0.2  fmt 0%
    G  =$D$17*F20   <- as written in G20  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=211023.2
    H  =D20+G20   <- as written in H20  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=1292424.2
    J  entered values: J=111.66  fmt "$"#,##0.00
[21] A="CHAD"
    B:E,I  entered values: B=999454, C=98234, D=1097688, E=38496, I=15941  fmt #,##0
    F  entered values: F=0.15  fmt 0%
    G  =$D$17*F21   <- as written in G21  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=158267.4
    H  =D21+G21   <- as written in H21  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=1255955.4
    J  entered values: J=75.55  fmt "$"#,##0.00
[22] A="DRC"
    B:D,I  entered values: B=1101250, C=122349, D=1223598, I=10574  fmt #,##0
    E  entered values: E=0
    F  entered values: F=0.2  fmt 0%
    G  =$D$17*F22   <- as written in G22  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=211023.2
    H  =D22+G22   <- as written in H22  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=1434621.2
    J  entered values: J=134.02  fmt "$"#,##0.00
[23] A="TOTAL"
    D:E,I  entered values: D=7485323, E=258197, I=66915  fmt #,##0
    F  entered values: F=1  fmt 0%
    G:H  =sum(G18:G22)   <- as written in G23  fmt #,##0
        values: G=1055116, H=7485321
[25] A="Y5 BUDGET" | E="GW Data Collect° Costs" | F="% HQ LOE" | G="HQ COST SPLIT" | H="CALCULATION COST FOR CE" | I="TARGET" | J="Y5 CE"
[26] A="COUNTRY" | B="BUDGET DIRECT" | C="ICR" | D="TOTAL"
[27] A="HQ"
    B:D  entered values: B=859339, C=95473, D=954811  fmt #,##0
    E  entered values: E=0
[28] A="NIGER"
    B:D  entered values: B=1145743, C=126466, D=1272210  fmt #,##0
    E,I  entered values: E=0, I=16174
    F  entered values: F=0.35  fmt 0%
    G  =F28*$D$27   <- as written in G28  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=334183.85
    H  =sum(D28,G28)   <- as written in H28  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=1606393.85
    J  entered values: J=99.32  fmt "$"#,##0.00
[29] A="BURKINA FASO"
    B:D,G  entered values: B=1111099, C=95211, D=1206311, G=386702  fmt #,##0
    E,I  entered values: E=0, I=14257
    F  entered values: F=0.45  fmt 0%
    H  =sum(D29,G29)   <- as written in H29  fmt #,##0
        values: H=1593013
    J  entered values: J=111.74  fmt "$"#,##0.00
[30] A="SOMALIA" | J="$ -"
    B:E,G,I  entered values: B=0, C=0, D=0, E=0, G=0, I=0
    H  =sum(D30,G30)   <- as written in H30  fmt #,##0
        values: H=0
    F  EMPTY (no value, no formula)
[31] A="CHAD"
    B:D,G  entered values: B=894384, C=92107, D=986491, G=171868  fmt #,##0
    E,I  entered values: E=0, I=16738
    F  entered values: F=0.2  fmt 0%
    H  =sum(D31,G31)   <- as written in H31  fmt #,##0
        values: H=1158359
    J  entered values: J=69.21  fmt "$"#,##0.00
[32] A="DRC" | J="$ -"
    B:E,G,I  entered values: B=0, C=0, D=0, E=0, G=0, I=0
    H  =sum(D32,G32)   <- as written in H32  fmt #,##0
        values: H=0
    F  EMPTY (no value, no formula)
[33] A="TOTAL"
    D,G,I  entered values: D=4419822, G=892754, I=47169  fmt #,##0
    F  entered values: F=1  fmt 0%
    H  =sum(H28:H32)   <- as written in H33  fmt #,##0
        values: H=4357765.85
    E  EMPTY (no value, no formula)
```
