# Calculations 2023 RFMF differen

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Why is there so much more 2023 RFMF?"
[3] A="Overall"
[4] B="2020 projection" [note] | C="2021 projection" | D="Difference"
[5] A="2021 spending opportunities"
    B  entered values: B=42423903  fmt "$"#,##0
    C  ='Source 2021-24 projections'!E15   <- as written in C5  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=59353052.14
    D  =C5-B5   <- as written in D5  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=16929149.14
[6] A="2022 spending opportunities"
    B  entered values: B=48506443  fmt "$"#,##0
    C  ='Spending opportunities'!J37   <- as written in C6  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=63367459.36
    D  =C6-B6   <- as written in D6  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=14861016.36
[7] A="2023 spending opportunities"
    B  entered values: B=50254763  fmt "$"#,##0
    C  ='Spending opportunities'!J38   <- as written in C7  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=61853309.63
    D  =C7-B7   <- as written in D7  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=11598546.63
[8] A="Total"
    B:D  =SUM(B5:B7)   <- as written in B8  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=141185109, C=184573821.1, D=43388712.13
    E  =D11+D15+D32   <- as written in E8  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=43983499.52
[10] A="Borno" | B="2020 projection" | C="2021 projection" | D="Difference"
[11] A="2021 spending opportunities"
    B  entered values: B=0  fmt "$"#,##0
    C  ='Source 2021-24 projections'!E14   <- as written in C11  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=8418095.193
    D  =C11-B11   <- as written in D11  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=8418095.193
[13] A="East Africa"
[14] B="2020 included" | C="2021 included" | D="Difference"
[15] A="2021-23 spending opportunities"
    B  =176103+627477   <- as written in B15  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=803580
    C  ='Spending opportunities'!J53+'Spending opportunities'!J54+'Spending opportunities'!J55+'Source 2021-24 projections'!E5+'Source 2021-24 projections'!E8   <- as written in C15  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=17104676.75
    D  =C15-B15   <- as written in D15  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=16301096.75
[17] A="Sahel"
[18]
    B,K,T  entered values: B=2021, K=2022, T=2023
    C:J,L:S  EMPTY (no value, no formula)
[19] B="Target population" | E="Budget" | H="Cost per child" | K="Target population" | N="Budget" | Q="Cost per child" | T="Target population" | W="Budget" | Z="Cost per child"
[20] B="2020 projection" | C="2021 projection" | D="Difference" | E="2020 projection" | F="2021 projection" | G="Difference" | H="2020 projection" | I="2021 projection" | J="Difference" | K="2020 projection" | L="2021 projection" | M="Difference" | N="2020 projection" | O="2021 projection" | P="Difference" | Q="2020 projection" | R="2021 projection" | S="Difference" | T="2020 projection" | U="2021 projection" | V="Difference" | W="2020 projection" | X="2021 projection" | Y="Difference" | Z="2020 projection" | AA="2021 projection" | AB="Difference"
[21] A="Burkina Faso"
    B  ='From 2020 Source 2020-23 Projec'!G3   <- as written in B21  (pattern 1 of 13 in this row)  fmt #,##0
        values: B=1830183.158
    C,F  ='Source 2021-24 projections'!B3   <- as written in C21  (pattern 2 of 13 in this row)  fmt #,##0
        values: C=2020000, F=8795932
    D,G,J,M,P,S,V,Y,AB  =C21-B21   <- as written in D21  (pattern 3 of 13 in this row)  fmt #,##0
        values: D=189816.8416, G=1605240.949, J=0.4254756447, M=201250.9805, P=2348635.739, S=0.7566040325, V=213961.0119, Y=2306151.883, AB=0.6815520621
    E  ='From 2020 Source 2020-23 Projec'!H3   <- as written in E21  (pattern 4 of 13 in this row)  fmt "$"#,##0
        values: E=7190691.051
    H:I,Q:R,Z:AA  =E21/B21   <- as written in H21  (pattern 5 of 13 in this row)  fmt [$$]#,##0.00
        values: H=3.928946137, I=4.354421782, Q=3.81281775, R=4.569421782, Z=3.88786972, AA=4.569421782
    K  ='From 2020 Source 2020-23 Projec'!J3   <- as written in K21  (pattern 6 of 13 in this row)  fmt #,##0
        values: K=1888749.019
    L  ='Source 2021-24 projections'!G3   <- as written in L21  (pattern 7 of 13 in this row)  fmt #,##0
        values: L=2090000
    N  ='From 2020 Source 2020-23 Projec'!K3   <- as written in N21  (pattern 8 of 13 in this row)  fmt "$"#,##0
        values: N=7201455.786
    O  ='Source 2021-24 projections'!H3   <- as written in O21  (pattern 9 of 13 in this row)  fmt "$"#,##0
        values: O=9550091.525
    T  ='From 2020 Source 2020-23 Projec'!M3   <- as written in T21  (pattern 10 of 13 in this row)  fmt #,##0
        values: T=1949188.988
    U  ='Source 2021-24 projections'!J3   <- as written in U21  (pattern 11 of 13 in this row)  fmt #,##0
        values: U=2163150
    W  ='From 2020 Source 2020-23 Projec'!N3   <- as written in W21  (pattern 12 of 13 in this row)  fmt "$"#,##0
        values: W=7578192.845
    X  ='Source 2021-24 projections'!K3   <- as written in X21  (pattern 13 of 13 in this row)  fmt "$"#,##0
        values: X=9884344.728
[22] A="Chad"
    B  ='From 2020 Source 2020-23 Projec'!G4   <- as written in B22  (pattern 1 of 13 in this row)  fmt #,##0
        values: B=1063678.487
    C,F  ='Source 2021-24 projections'!B4   <- as written in C22  (pattern 2 of 13 in this row)  fmt #,##0
        values: C=1080000, F=4983966.278
    D,G,J,M,P,S,V,Y,AB  =C22-B22   <- as written in D22  (pattern 3 of 13 in this row)  fmt #,##0
        values: D=16321.51252, G=-119765.6457, J=-0.1834068247, M=-77716.19908, P=-1024025.523, S=-0.5633287982, V=-76843.11745, Y=-1088059.867, AB=-0.6033287982
    E  ='From 2020 Source 2020-23 Projec'!H4   <- as written in E22  (pattern 4 of 13 in this row)  fmt "$"#,##0
        values: E=5103731.924
    H:I,Q:R,Z:AA  =E22/B22   <- as written in H22  (pattern 5 of 13 in this row)  fmt [$$]#,##0.00
        values: H=4.798190415, I=4.614783591, Q=5.058112389, R=4.494783591, Z=5.058112389, AA=4.454783591
    K  ='From 2020 Source 2020-23 Projec'!J4   <- as written in K22  (pattern 6 of 13 in this row)  fmt #,##0
        values: K=1197716.199
    L  ='Source 2021-24 projections'!G4   <- as written in L22  (pattern 7 of 13 in this row)  fmt #,##0
        values: L=1120000
    N  ='From 2020 Source 2020-23 Projec'!K4   <- as written in N22  (pattern 8 of 13 in this row)  fmt "$"#,##0
        values: N=6058183.145
    O  ='Source 2021-24 projections'!H4   <- as written in O22  (pattern 9 of 13 in this row)  fmt "$"#,##0
        values: O=5034157.622
    T  ='From 2020 Source 2020-23 Projec'!M4   <- as written in T22  (pattern 10 of 13 in this row)  fmt #,##0
        values: T=1236043.117
    U  ='Source 2021-24 projections'!J4   <- as written in U22  (pattern 11 of 13 in this row)  fmt #,##0
        values: U=1159200
    W  ='From 2020 Source 2020-23 Projec'!N4   <- as written in W22  (pattern 12 of 13 in this row)  fmt "$"#,##0
        values: W=6252045.006
    X  ='Source 2021-24 projections'!K4   <- as written in X22  (pattern 13 of 13 in this row)  fmt "$"#,##0
        values: X=5163985.138
[23] A="Nigeria"
    B  ='From 2020 Source 2020-23 Projec'!G6   <- as written in B23  (pattern 1 of 13 in this row)  fmt #,##0
        values: B=5139557.457
    C,F  ='Source 2021-24 projections'!B6   <- as written in C23  (pattern 2 of 13 in this row)  fmt #,##0
        values: C=6080000, F=24830900
    D,G,J,M,P,S,V,Y,AB  =C23-B23   <- as written in D23  (pattern 3 of 13 in this row)  fmt #,##0
        values: D=940442.5431, G=5688717.909, J=0.3595489956, M=955976.7044, P=6212381.572, S=0.3544601617, V=972567.959, Y=6848846.81, AB=0.4129005097
    E  ='From 2020 Source 2020-23 Projec'!H6   <- as written in E23  (pattern 4 of 13 in this row)  fmt "$"#,##0
        values: E=19142182.09
    H:I,Q:R,Z:AA  =E23/B23   <- as written in H23  (pattern 5 of 13 in this row)  fmt [$$]#,##0.00
        values: H=3.72448061, I=4.084029605, Q=3.902982597, R=4.257442759, Z=3.981042249, AA=4.393942759
    K  ='From 2020 Source 2020-23 Projec'!J6   <- as written in K23  (pattern 6 of 13 in this row)  fmt #,##0
        values: K=6044023.296
    L  ='Source 2021-24 projections'!G6   <- as written in L23  (pattern 7 of 13 in this row)  fmt #,##0
        values: L=7000000
    N  ='From 2020 Source 2020-23 Projec'!K6   <- as written in N23  (pattern 8 of 13 in this row)  fmt "$"#,##0
        values: N=23589717.74
    O  ='Source 2021-24 projections'!H6   <- as written in O23  (pattern 9 of 13 in this row)  fmt "$"#,##0
        values: O=29802099.31
    T  ='From 2020 Source 2020-23 Projec'!M6   <- as written in T23  (pattern 10 of 13 in this row)  fmt #,##0
        values: T=6237432.041
    U  ='Source 2021-24 projections'!J6   <- as written in U23  (pattern 11 of 13 in this row)  fmt #,##0
        values: U=7210000
    W  ='From 2020 Source 2020-23 Projec'!N6   <- as written in W23  (pattern 12 of 13 in this row)  fmt "$"#,##0
        values: W=24831480.48
    X  ='Source 2021-24 projections'!K6   <- as written in X23  (pattern 13 of 13 in this row)  fmt "$"#,##0
        values: X=31680327.29
[24] A="Togo"
    B  ='From 2020 Source 2020-23 Projec'!G7   <- as written in B24  (pattern 1 of 13 in this row)  fmt #,##0
        values: B=490647.4833
    C,F  ='Source 2021-24 projections'!B7   <- as written in C24  (pattern 2 of 13 in this row)  fmt #,##0
        values: C=490000, F=1187202
    D,G,J,M,P,S,V,Y,AB  =C24-B24   <- as written in D24  (pattern 3 of 13 in this row)  fmt #,##0
        values: D=-647.4833292, G=-700179.2953, J=-1.423854308, M=-5366.907829, P=-438569.3878, S=-0.83996939, V=-10527.91506, Y=-464840.7755, AB=-0.83996939
    E  ='From 2020 Source 2020-23 Projec'!H7   <- as written in E24  (pattern 4 of 13 in this row)  fmt "$"#,##0
        values: E=1887381.295
    H:I,Q:R,Z:AA  =E24/B24   <- as written in H24  (pattern 5 of 13 in this row)  fmt [$$]#,##0.00
        values: H=3.846715533, I=2.422861224, Q=3.462830615, R=2.622861224, Z=3.462830615, AA=2.622861224
    K  ='From 2020 Source 2020-23 Projec'!J7   <- as written in K24  (pattern 6 of 13 in this row)  fmt #,##0
        values: K=505366.9078
    L  ='Source 2021-24 projections'!G7   <- as written in L24  (pattern 7 of 13 in this row)  fmt #,##0
        values: L=500000
    N  ='From 2020 Source 2020-23 Projec'!K7   <- as written in N24  (pattern 8 of 13 in this row)  fmt "$"#,##0
        values: N=1750000
    O  ='Source 2021-24 projections'!H7   <- as written in O24  (pattern 9 of 13 in this row)  fmt "$"#,##0
        values: O=1311430.612
    T  ='From 2020 Source 2020-23 Projec'!M7   <- as written in T24  (pattern 10 of 13 in this row)  fmt #,##0
        values: T=520527.9151
    U  ='Source 2021-24 projections'!J7   <- as written in U24  (pattern 11 of 13 in this row)  fmt #,##0
        values: U=510000
    W  ='From 2020 Source 2020-23 Projec'!N7   <- as written in W24  (pattern 12 of 13 in this row)  fmt "$"#,##0
        values: W=1802500
    X  ='Source 2021-24 projections'!K7   <- as written in X24  (pattern 13 of 13 in this row)  fmt "$"#,##0
        values: X=1337659.224
[25] A="Total/average"
    B:G,K:P,T:Y  =sum(B21+B22+B23+B24)   <- as written in B25  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=8524066.586, C=9670000, D=1145933.414, E=33323986.36, F=39798000.28, G=6474013.917, K=9635855.422, L=10710000, M=1074144.578, N=38599356.67, O=45697779.07, P=7098422.4, T=9943192.062, U=11042350, V=1099157.938, W=40464218.33, X=48066316.38, Y=7602098.05
    H:J,Q:S,Z:AB  =average(H21,H22,H23,H24)   <- as written in H25  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: H=4.074583174, I=3.869024051, J=-0.2055591232, Q=4.059185838, R=3.986127339, S=-0.07305849853, Z=4.097463743, AA=4.010252339, AB=-0.08721140411
[26] A="Proportion of year's total budget"
    E  =E25/'From 2020 Source 2020-23 Projec'!H14   <- as written in E26  (pattern 1 of 6 in this row)  fmt 0%
        values: E=0.7481552861
    F  =F25/'Source 2021-24 projections'!E15   <- as written in F26  (pattern 2 of 6 in this row)  fmt 0%
        values: F=0.6705299701
    N  =N25/'From 2020 Source 2020-23 Projec'!K14   <- as written in N26  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.6944708826
    O  =O25/'Source 2021-24 projections'!H15   <- as written in O26  (pattern 4 of 6 in this row)  fmt 0%
        values: O=0.7211552985
    W  =W25/'From 2020 Source 2020-23 Projec'!N14   <- as written in W26  (pattern 5 of 6 in this row)  fmt 0%
        values: W=0.5685049013
    X  =X25/'Source 2021-24 projections'!K15   <- as written in X26  (pattern 6 of 6 in this row)  fmt 0%
        values: X=0.6524005794
    G:M,P:V  EMPTY (no value, no formula)
[27] A="Above-country/research/external relations"
    E:F  =B45   <- as written in E27  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: E=4106324.984, F=2662775.601
    N:O  =E45   <- as written in N27  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: N=5396901.979, O=3114267.581
    W:X  =H45   <- as written in W27  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: W=6240432.079, X=3620896.679
    G:M,P:V  EMPTY (no value, no formula)
[28] A="Overhead"
    E:F,N:O,W:X  entered values: E=0.12, F=0.12, N=0.12, O=0.12, W=0.12, X=0.12  fmt 0%
    G:M,P:V  EMPTY (no value, no formula)
[29] A="2021-23 spending opportunities"
    E:F,N:O,W:X  =(E25+(E26*E27))*(1+E28)   <- as written in E29  fmt "$"#,##0
        values: E=40763693.72, F=46573487.66, N=47429029.7, O=53696887.59, W=49293366.7, X=56480022.45
    G:M,P:V  EMPTY (no value, no formula)
[31] B="2020 projection" | C="2021 projection" | D="Difference"
[32] A="2021-23 spending opportunities"
    B:C  =E29+N29+W29   <- as written in B32  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=137486090.1, C=156750397.7
    D  =C32-B32   <- as written in D32  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=19264307.58
[34] A="Additional children targeted in Sahel, 2021-23" | D="Additional children targeted in Nigeria, 2021-23" | I="Additional children targeted in BF, 2021-23" | N="Additional children targeted in Chad, 2021-23" | S="Additional children targeted in Togo, 2021-23"
    B  =D25+M25+V25   <- as written in B34  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=3319235.93
    G  =D23+M23+V23   <- as written in G34  (pattern 2 of 5 in this row)  fmt #,##0
        values: G=2868987.207
    L  =D21+M21+V21   <- as written in L34  (pattern 3 of 5 in this row)  fmt #,##0
        values: L=605028.8341
    Q  =D22+M22+V22   <- as written in Q34  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: Q=-138237.804
    V  =D24+M24+V24   <- as written in V34  (pattern 5 of 5 in this row)  fmt #,##0
        values: V=-16542.30622
    C,E:F,H,J:K,M,O:P,R,T:U  EMPTY (no value, no formula)
[35] A="Average cost per child projected in Sahel (2020)" | D="Average cost per child projected in Nigeria (2020)" | I="Average cost per child projected in BF (2020)" | N="Average cost per child projected in Chad (2020)" | S="Average cost per child projected in Togo (2020)"
    B  =AVERAGE(H25,Q25,Z25)   <- as written in B35  (pattern 1 of 5 in this row)  fmt [$$]#,##0.00
        values: B=4.077077585
    G  =average(H23,Q23,Z23)   <- as written in G35  (pattern 2 of 5 in this row)  fmt [$$]#,##0.00
        values: G=3.869501819
    L  =average(H21,Q21,Z21)   <- as written in L35  (pattern 3 of 5 in this row)  fmt [$$]#,##0.00
        values: L=3.876544536
    Q  =average(H22,Q22,Z22)   <- as written in Q35  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: Q=4.971471731
    V  =average(H24,Q24,Z24)   <- as written in V35  (pattern 5 of 5 in this row)  fmt [$$]#,##0.00
        values: V=3.590792254
    C,E:F,H,J:K,M,O:P,R,T:U  EMPTY (no value, no formula)
[36] A="Average cost per child projected in Sahel (2021)" | D="Average cost per child projected in Nigeria (2021)" | I="Average cost per child projected in BF (2021)" | N="Average cost per child projected in Chad (2021)" | S="Average cost per child projected in Togo (2021)"
    B  =average(I25,R25,AA25)   <- as written in B36  (pattern 1 of 5 in this row)  fmt [$$]#,##0.00
        values: B=3.955134576
    G  =average(I23,R23,AA23)   <- as written in G36  (pattern 2 of 5 in this row)  fmt [$$]#,##0.00
        values: G=4.245138374
    L  =average(I21,R21,AA21)   <- as written in L36  (pattern 3 of 5 in this row)  fmt [$$]#,##0.00
        values: L=4.497755116
    Q  =average(I22,R22,AA22)   <- as written in Q36  (pattern 4 of 5 in this row)  fmt [$$]#,##0.00
        values: Q=4.521450257
    V  =average(I24,R24,AA24)   <- as written in V36  (pattern 5 of 5 in this row)  fmt [$$]#,##0.00
        values: V=2.556194558
    C,E:F,H,J:K,M,O:P,R,T:U  EMPTY (no value, no formula)
[38] A="Above-country/research/external relations"
[39]
    B,E,H  entered values: B=2021, E=2022, H=2023
    C:D,F:G  EMPTY (no value, no formula)
[40] B="Budget" | E="Budget" | H="Budget"
[41] B="2020 projection" | C="2021 projection" | D="Difference" | E="2020 projection" | F="2021 projection" | G="Difference" | H="2020 projection" | I="2021 projection" | J="Difference"
[42] A="Above-country"
    B,E,H  ='From 2020 Source 2020-23 Projec'!H10   <- as written in B42  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=2659625.521, E=3538316.241, H=4248804.82
    C,F,I  ='Source 2021-24 projections'!E10   <- as written in C42  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=940112.601, F=1069276.423, I=1243226.328
    D,G,J  =C42-B42   <- as written in D42  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-1719512.92, G=-2469039.818, J=-3005578.492
[43] A="Research"
    B,E,H  ='From 2020 Source 2020-23 Projec'!H11   <- as written in B43  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=1197359.57, E=1526868.59, H=1593301.807
    C,F,I  ='Source 2021-24 projections'!E11   <- as written in C43  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=1427733, F=1635992.927, I=1902136.281
    D,G,J  =C43-B43   <- as written in D43  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=230373.4297, G=109124.3365, J=308834.4739
[44] A="External relations"
    B,E,H  ='From 2020 Source 2020-23 Projec'!H12   <- as written in B44  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=249339.8926, E=331717.1476, H=398325.4518
    C,F,I  ='Source 2021-24 projections'!E12   <- as written in C44  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=294930, F=408998.2317, I=475534.0703
    D,G,J  =C44-B44   <- as written in D44  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=45590.10743, G=77281.08412, J=77208.61847
[45] A="Total"
    B:J  =SUM(B42:B44)   <- as written in B45  fmt "$"#,##0
        values: B=4106324.984, C=2662775.601, D=-1443549.383, E=5396901.979, F=3114267.581, G=-2282634.397, H=6240432.079, I=3620896.679, J=-2619535.4
```
