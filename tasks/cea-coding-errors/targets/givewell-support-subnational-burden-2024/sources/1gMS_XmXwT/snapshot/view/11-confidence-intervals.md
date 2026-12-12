# Confidence intervals

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="Against Malaria Foundation"
[2] F="Chad" | I="DRC" | L="DRC" | O="DRC" | R="Nigeria" | U="Zambia"
[3] A="Simple CEA" | L="Ituri" | O="Kasai Oriental" | R="PMI states"
[4] F="25th" | G="Best guess" | H="75th" | I="25th" | J="Best guess" | K="75th" | L="25th" | M="Best guess" | N="75th" | O="25th" | P="Best guess" | Q="75th" | R="25th" | S="Best guess" | T="75th" | U="25th" | V="Best guess" | W="75th"
[5] A="Final cost-effectiveness estimate (pulled from "Main calcs" sheet)"
    F  ='Main CEA'!I239   <- as written in F5  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: F=11.173963
    I  ='Main CEA'!J239   <- as written in I5  (pattern 2 of 6 in this row)  fmt #,##0.0
        values: I=12.00897935
    L  ='Main CEA'!K239   <- as written in L5  (pattern 3 of 6 in this row)  fmt #,##0.0
        values: L=18.47067358
    O  ='Main CEA'!L239   <- as written in O5  (pattern 4 of 6 in this row)  fmt #,##0.0
        values: O=12.76175008
    R  ='Main CEA'!M239   <- as written in R5  (pattern 5 of 6 in this row)  fmt #,##0.0
        values: R=14.76606736
    U  ='Main CEA'!N239   <- as written in U5  (pattern 6 of 6 in this row)  fmt #,##0.0
        values: U=9.16033271
    G:H,J:K,M:N,P:Q,S:T  EMPTY (no value, no formula)
[6] A="Uncertainty level about each input"
[8] C="Under-five mortality benefits"
[9] E="Cost per person under age five reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  entered values: F=-0.25, H=0.25, I=-0.25, K=0.25, L=-0.25, N=0.25, O=-0.25, Q=0.25, R=-0.25, T=0.25, U=-0.25, W=0.25  fmt 0%
[10] E="Proportion of reached children who would have slept under ITNs in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  entered values: F=-0.35, H=0.35, I=-0.35, K=0.35, L=-0.35, N=0.35, O=-0.35, Q=0.35, R=-0.35, T=0.35, U=-0.35, W=0.35  fmt 0%
[11] E="Years of effective coverage provided by nets" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  entered values: F=-0.3, H=0.3, I=-0.3, K=0.3, L=-0.3, N=0.3, O=-0.3, Q=0.3, R=-0.3, T=0.3, U=-0.3, W=0.3  fmt 0%
[12] E="Malaria-attributable mortality rate among people under five" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  entered values: F=-0.8, H=0.8, I=-0.6, K=0.6, L=-0.6, N=0.6, O=-0.6, Q=0.6, R=-0.5, T=0.5, U=-0.5, W=0.5  fmt 0%
[13] E="Effect of ITN distributions on deaths related to malaria" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  entered values: F=-0.4, H=0.4, I=-0.2, K=0.2, L=-0.2, N=0.2, O=-0.2, Q=0.2, R=-0.2, T=0.2, U=-0.2, W=0.2  fmt 0%
[15] C="Adjustments for other benefits"
[16] E="Adjustment to account for mortalities averted among people age 5 and older" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  entered values: F=-0.5, H=0.5, I=-0.5, K=0.5, L=-0.5, N=0.5, O=-0.5, Q=0.5, R=-0.5, T=0.5, U=-0.5, W=0.5  fmt 0%
[17] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  entered values: F=-0.55, H=0.55, I=-0.55, K=0.55, L=-0.55, N=0.55, O=-0.55, Q=0.55, R=-0.55, T=0.55, U=-0.55, W=0.55  fmt 0%
[19] C="Additional adjustments"
[20] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  entered values: F=-0.2, H=0.2, I=-0.2, K=0.2, L=-0.2, N=0.2, O=-0.2, Q=0.2, R=-0.25, T=0.25, U=-0.35, W=0.35  fmt 0%
[21] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  entered values: F=1, H=-1, I=1, K=-1, L=1, N=-1, O=1, Q=-1, R=1, T=-1, U=1, W=-1  fmt 0%
[22] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  entered values: F=1.5, H=-1.5, I=0.8, K=-0.8, L=0.8, N=-0.8, O=0.8, Q=-0.8, R=0.8, T=-0.8, U=0.7, W=-0.7  fmt 0%
[24] A="GiveWell's 25th and 75th percentile values for key inputs" [note]
[26] C="Under-five mortality benefits"
[27] E="Cost per person under age five reached"
    F,I,L,O,R,U  =G27*(1+F9)   <- as written in F27  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: F=12.90505283, I=13.31868747, L=14.54856627, O=13.31868747, R=15.15057821, U=13.19869763
    G,J,M,P,S,V  =IF(F$3="",INDEX('Simple CEA'!$H$7:$O$41,MATCH($E27,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$O$2,0)),INDEX('Simple CEA'!$H$7:$O$41,MATCH($E27,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$O$3,0)))   <- as written in G27  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: G=17.2067371, J=17.75824997, M=19.39808836, P=17.75824997, S=20.20077095, V=17.59826351
    H,K,N,Q,T,W  =G27*(1+H9)   <- as written in H27  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: H=21.50842138, K=22.19781246, N=24.24761045, Q=22.19781246, T=25.25096369, W=21.99782939
[28] E="Proportion of reached children who would have slept under ITNs in the absence of the program"
    F,I,L,O,R,U  =G28*(1+F10)   <- as written in F28  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.1748802517, I=0.1748012551, L=0.1748012551, O=0.1748012551, R=0.1443871061, U=0.1801994407
    G,J,M,P,S,V  =IF(F$3="",INDEX('Simple CEA'!$H$7:$O$41,MATCH($E28,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$O$2,0)),INDEX('Simple CEA'!$H$7:$O$41,MATCH($E28,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$O$3,0)))   <- as written in G28  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.269046541, J=0.2689250079, M=0.2689250079, P=0.2689250079, S=0.2221340094, V=0.2772299087
    H,K,N,Q,T,W  =G28*(1+H10)   <- as written in H28  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.3632128304, K=0.3630487607, N=0.3630487607, Q=0.3630487607, T=0.2998809127, W=0.3742603768
[29] E="Years of coverage provided by ITNs"
    F,I,L,O,R,U  =G29*(1+F11)   <- as written in F29  (pattern 1 of 3 in this row)  fmt 0.0
        values: F=1.097324543, I=1.030457744, L=1.030457744, O=1.030457744, R=0.8228913158, U=1.101733677
    G,J,M,P,S,V  =IF(F$3="",INDEX('Simple CEA'!$H$7:$O$41,MATCH($E29,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$O$2,0)),INDEX('Simple CEA'!$H$7:$O$41,MATCH($E29,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$O$3,0)))   <- as written in G29  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: G=1.56760649, J=1.472082491, M=1.472082491, P=1.472082491, S=1.175559023, V=1.573905253
    H,K,N,Q,T,W  =G29*(1+H11)   <- as written in H29  (pattern 3 of 3 in this row)  fmt 0.0
        values: H=2.037888437, K=1.913707238, N=1.913707238, Q=1.913707238, T=1.528226729, W=2.046076828
[30] E="Malaria-attributable mortality rate among people under age five"
    F,I,L,O,R,U  =G30*(1+F12)   <- as written in F30  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.0009377889318, I=0.002111125051, L=0.004446381211, O=0.002327867223, R=0.003406924213, U=0.001278491743
    G,J,M,P,S,V  =IF(F$3="",INDEX('Simple CEA'!$H$7:$O$41,MATCH($E30,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$O$2,0)),INDEX('Simple CEA'!$H$7:$O$41,MATCH($E30,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$O$3,0)))   <- as written in G30  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.004688944659, J=0.005277812627, M=0.01111595303, P=0.005819668057, S=0.006813848427, V=0.002556983486
    H,K,N,Q,T,W  =G30*(1+H12)   <- as written in H30  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.008440100386, K=0.008444500203, N=0.01778552484, Q=0.009311468891, T=0.01022077264, W=0.003835475229
[31] E="Effect of ITN distributions on deaths related to malaria"
    F,I,L,O,R,U  =G31*(1+F13)   <- as written in F31  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.3078673406, I=0.4021773807, L=0.4021773807, O=0.4021773807, R=0.4414971883, U=0.4191409446
    G,J,M,P,S,V  =IF(F$3="",INDEX('Simple CEA'!$H$7:$O$41,MATCH($E31,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$O$2,0)),INDEX('Simple CEA'!$H$7:$O$41,MATCH($E31,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$O$3,0)))   <- as written in G31  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.5131122343, J=0.5027217259, M=0.5027217259, P=0.5027217259, S=0.5518714854, V=0.5239261808
    H,K,N,Q,T,W  =G31*(1+H13)   <- as written in H31  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.718357128, K=0.603266071, N=0.603266071, Q=0.603266071, T=0.6622457825, W=0.628711417
[33] C="Adjustments for other benefits"
[34] E="Adjustment to account for mortalities averted among people age 5 and older"
    F,I,L,O,R,U  =G34*(1+F16)   <- as written in F34  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.1778658357, I=0.1327561578, L=0.1327561578, O=0.1327561578, R=0.2055348438, U=0.2458919813
    G,J,M,P,S,V  =IF(F$3="",INDEX('Simple CEA'!$H$7:$O$41,MATCH($E34,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$O$2,0)),INDEX('Simple CEA'!$H$7:$O$41,MATCH($E34,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$O$3,0)))   <- as written in G34  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.3557316713, J=0.2655123156, M=0.2655123156, P=0.2655123156, S=0.4110696876, V=0.4917839626
    H,K,N,Q,T,W  =G34*(1+H16)   <- as written in H34  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.533597507, K=0.3982684734, N=0.3982684734, Q=0.3982684734, T=0.6166045314, W=0.7376759439
[35] E="Adjustment to account for developmental benefits (long-term income increases)"
    F,I,L,O,R,U  =G35*(1+F17)   <- as written in F35  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.09703386513, I=0.2493434469, L=0.1183873294, O=0.2261276725, R=0.1896567471, U=0.2863332808
    G,J,M,P,S,V  =IF(F$3="",INDEX('Simple CEA'!$H$7:$O$41,MATCH($E35,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$O$2,0)),INDEX('Simple CEA'!$H$7:$O$41,MATCH($E35,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$O$3,0)))   <- as written in G35  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.2156308114, J=0.5540965486, M=0.2630829541, P=0.5025059389, S=0.421459438, V=0.6362961796
    H,K,N,Q,T,W  =G35*(1+H17)   <- as written in H35  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.3342277577, K=0.8588496503, N=0.4077785789, Q=0.7788842052, T=0.6532621288, W=0.9862590784
[37] C="Additional adjustments"
[38] E="Adjustment for additional program benefits and downsides"
    F,I,L,O,R,U  =G38*(1+F20)   <- as written in F38  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.4232, I=0.4232, L=0.4232, O=0.4232, R=0.39675, U=0.34385
    G,J,M,P,S,V  =IF(F$3="",INDEX('Simple CEA'!$H$7:$O$41,MATCH($E38,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$O$2,0)),INDEX('Simple CEA'!$H$7:$O$41,MATCH($E38,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$O$3,0)))   <- as written in G38  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.529, J=0.529, M=0.529, P=0.529, S=0.529, V=0.529
    H,K,N,Q,T,W  =G38*(1+H20)   <- as written in H38  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.6348, K=0.6348, N=0.6348, Q=0.6348, T=0.66125, W=0.71415
[39] E="Adjustment for grantee-level factors"
    F,I,L,O,R,U  =G39*(1+F21)   <- as written in F39  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.08, I=-0.4, L=-0.4, O=-0.4, R=-0.08, U=-0.08
    G,J,M,P,S,V  =IF(F$3="",INDEX('Simple CEA'!$H$7:$O$41,MATCH($E39,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$O$2,0)),INDEX('Simple CEA'!$H$7:$O$41,MATCH($E39,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$O$3,0)))   <- as written in G39  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.04, J=-0.2, M=-0.2, P=-0.2, S=-0.04, V=-0.04
    H,K,N,Q,T,W  =G39*(1+H21)   <- as written in H39  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0, K=0, N=0, Q=0, T=0, W=0
[40] E="Adjustment for funging"
    F,I,L,O,R,U  =G40*(1+F22)   <- as written in F40  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.4109290518, I=-0.1773396377, L=-0.2108702355, O=-0.1830816354, R=-0.2646376921, U=-0.243162688
    G,J,M,P,S,V  =IF(F$3="",INDEX('Simple CEA'!$H$7:$O$41,MATCH($E40,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$O$2,0)),INDEX('Simple CEA'!$H$7:$O$41,MATCH($E40,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$O$3,0)))   <- as written in G40  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.1643716207, J=-0.09852202095, M=-0.1171501309, P=-0.1017120197, S=-0.1470209401, V=-0.1430368753
    H,K,N,Q,T,W  =G40*(1+H22)   <- as written in H40  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.08218581035, K=-0.01970440419, N=-0.02343002617, Q=-0.02034240393, T=-0.02940418802, W=-0.04291106259
[42] A="Cost-effectiveness ranges from sensitivity analysis" [note]
[44] C="Under-five mortality benefits"
[45] E="Cost per person under age five reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  ='Simple CEA'!I120   <- as written in F45  (pattern 1 of 12 in this row)  fmt #,##0.0
        values: F=14.89861733
    H  ='Simple CEA'!I138   <- as written in H45  (pattern 2 of 12 in this row)  fmt #,##0.0
        values: H=8.939170399
    I  ='Simple CEA'!J120   <- as written in I45  (pattern 3 of 12 in this row)  fmt #,##0.0
        values: I=16.01197247
    K  ='Simple CEA'!J138   <- as written in K45  (pattern 4 of 12 in this row)  fmt #,##0.0
        values: K=9.607183479
    L  ='Simple CEA'!K120   <- as written in L45  (pattern 5 of 12 in this row)  fmt #,##0.0
        values: L=24.62756478
    N  ='Simple CEA'!K138   <- as written in N45  (pattern 6 of 12 in this row)  fmt #,##0.0
        values: N=14.77653887
    O  ='Simple CEA'!L120   <- as written in O45  (pattern 7 of 12 in this row)  fmt #,##0.0
        values: O=17.01566677
    Q  ='Simple CEA'!L138   <- as written in Q45  (pattern 8 of 12 in this row)  fmt #,##0.0
        values: Q=10.20940006
    R  ='Simple CEA'!M120   <- as written in R45  (pattern 9 of 12 in this row)  fmt #,##0.0
        values: R=19.68808981
    T  ='Simple CEA'!M138   <- as written in T45  (pattern 10 of 12 in this row)  fmt #,##0.0
        values: T=11.81285389
    U  ='Simple CEA'!N120   <- as written in U45  (pattern 11 of 12 in this row)  fmt #,##0.0
        values: U=12.21377695
    W  ='Simple CEA'!N138   <- as written in W45  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: W=7.328266168
[46] E="Proportion of reached children who would have slept under ITNs in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  ='Simple CEA'!I121   <- as written in F46  (pattern 1 of 12 in this row)  fmt #,##0.0
        values: F=12.61346728
    H  ='Simple CEA'!I139   <- as written in H46  (pattern 2 of 12 in this row)  fmt #,##0.0
        values: H=9.734458718
    I  ='Simple CEA'!J121   <- as written in I46  (pattern 3 of 12 in this row)  fmt #,##0.0
        values: I=13.55510008
    K  ='Simple CEA'!J139   <- as written in K46  (pattern 4 of 12 in this row)  fmt #,##0.0
        values: K=10.46285862
    L  ='Simple CEA'!K121   <- as written in L46  (pattern 5 of 12 in this row)  fmt #,##0.0
        values: L=20.84871843
    N  ='Simple CEA'!K139   <- as written in N46  (pattern 6 of 12 in this row)  fmt #,##0.0
        values: N=16.09262874
    O  ='Simple CEA'!L121   <- as written in O46  (pattern 7 of 12 in this row)  fmt #,##0.0
        values: O=14.40478782
    Q  ='Simple CEA'!L139   <- as written in Q46  (pattern 8 of 12 in this row)  fmt #,##0.0
        values: Q=11.11871233
    R  ='Simple CEA'!M121   <- as written in R46  (pattern 9 of 12 in this row)  fmt #,##0.0
        values: R=16.24192056
    T  ='Simple CEA'!M139   <- as written in T46  (pattern 10 of 12 in this row)  fmt #,##0.0
        values: T=13.29021416
    U  ='Simple CEA'!N121   <- as written in U46  (pattern 11 of 12 in this row)  fmt #,##0.0
        values: U=10.39008942
    W  ='Simple CEA'!N139   <- as written in W46  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: W=7.930575999
[47] E="Years of effective coverage provided by nets" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  ='Simple CEA'!I122   <- as written in F47  (pattern 1 of 12 in this row)  fmt #,##0.0
        values: F=7.821774099
    H  ='Simple CEA'!I140   <- as written in H47  (pattern 2 of 12 in this row)  fmt #,##0.0
        values: H=14.5261519
    I  ='Simple CEA'!J122   <- as written in I47  (pattern 3 of 12 in this row)  fmt #,##0.0
        values: I=8.406285544
    K  ='Simple CEA'!J140   <- as written in K47  (pattern 4 of 12 in this row)  fmt #,##0.0
        values: K=15.61167315
    L  ='Simple CEA'!K122   <- as written in L47  (pattern 5 of 12 in this row)  fmt #,##0.0
        values: L=12.92947151
    N  ='Simple CEA'!K140   <- as written in N47  (pattern 6 of 12 in this row)  fmt #,##0.0
        values: N=24.01187566
    O  ='Simple CEA'!L122   <- as written in O47  (pattern 7 of 12 in this row)  fmt #,##0.0
        values: O=8.933225053
    Q  ='Simple CEA'!L140   <- as written in Q47  (pattern 8 of 12 in this row)  fmt #,##0.0
        values: Q=16.5902751
    R  ='Simple CEA'!M122   <- as written in R47  (pattern 9 of 12 in this row)  fmt #,##0.0
        values: R=10.33624715
    T  ='Simple CEA'!M140   <- as written in T47  (pattern 10 of 12 in this row)  fmt #,##0.0
        values: T=19.19588757
    U  ='Simple CEA'!N122   <- as written in U47  (pattern 11 of 12 in this row)  fmt #,##0.0
        values: U=6.412232897
    W  ='Simple CEA'!N140   <- as written in W47  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: W=11.90843252
[48] E="Malaria-attributable mortality rate among people under five" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  ='Simple CEA'!I123   <- as written in F48  (pattern 1 of 12 in this row)  fmt #,##0.0
        values: F=2.2347926
    H  ='Simple CEA'!I141   <- as written in H48  (pattern 2 of 12 in this row)  fmt #,##0.0
        values: H=20.1131334
    I  ='Simple CEA'!J123   <- as written in I48  (pattern 3 of 12 in this row)  fmt #,##0.0
        values: I=4.80359174
    K  ='Simple CEA'!J141   <- as written in K48  (pattern 4 of 12 in this row)  fmt #,##0.0
        values: K=19.21436696
    L  ='Simple CEA'!K123   <- as written in L48  (pattern 5 of 12 in this row)  fmt #,##0.0
        values: L=7.388269434
    N  ='Simple CEA'!K141   <- as written in N48  (pattern 6 of 12 in this row)  fmt #,##0.0
        values: N=29.55307773
    O  ='Simple CEA'!L123   <- as written in O48  (pattern 7 of 12 in this row)  fmt #,##0.0
        values: O=5.10470003
    Q  ='Simple CEA'!L141   <- as written in Q48  (pattern 8 of 12 in this row)  fmt #,##0.0
        values: Q=20.41880012
    R  ='Simple CEA'!M123   <- as written in R48  (pattern 9 of 12 in this row)  fmt #,##0.0
        values: R=7.383033679
    T  ='Simple CEA'!M141   <- as written in T48  (pattern 10 of 12 in this row)  fmt #,##0.0
        values: T=22.14910104
    U  ='Simple CEA'!N123   <- as written in U48  (pattern 11 of 12 in this row)  fmt #,##0.0
        values: U=4.580166355
    W  ='Simple CEA'!N141   <- as written in W48  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: W=13.74049907
[49] E="Effect of ITN distributions on deaths related to malaria" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  ='Simple CEA'!I124   <- as written in F49  (pattern 1 of 12 in this row)  fmt #,##0.0
        values: F=6.704377799
    H  ='Simple CEA'!I142   <- as written in H49  (pattern 2 of 12 in this row)  fmt #,##0.0
        values: H=15.6435482
    I  ='Simple CEA'!J124   <- as written in I49  (pattern 3 of 12 in this row)  fmt #,##0.0
        values: I=9.607183479
    K  ='Simple CEA'!J142   <- as written in K49  (pattern 4 of 12 in this row)  fmt #,##0.0
        values: K=14.41077522
    L  ='Simple CEA'!K124   <- as written in L49  (pattern 5 of 12 in this row)  fmt #,##0.0
        values: L=14.77653887
    N  ='Simple CEA'!K142   <- as written in N49  (pattern 6 of 12 in this row)  fmt #,##0.0
        values: N=22.1648083
    O  ='Simple CEA'!L124   <- as written in O49  (pattern 7 of 12 in this row)  fmt #,##0.0
        values: O=10.20940006
    Q  ='Simple CEA'!L142   <- as written in Q49  (pattern 8 of 12 in this row)  fmt #,##0.0
        values: Q=15.31410009
    R  ='Simple CEA'!M124   <- as written in R49  (pattern 9 of 12 in this row)  fmt #,##0.0
        values: R=11.81285389
    T  ='Simple CEA'!M142   <- as written in T49  (pattern 10 of 12 in this row)  fmt #,##0.0
        values: T=17.71928083
    U  ='Simple CEA'!N124   <- as written in U49  (pattern 11 of 12 in this row)  fmt #,##0.0
        values: U=7.328266168
    W  ='Simple CEA'!N142   <- as written in W49  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: W=10.99239925
[50]
    F  ='Simple CEA'!I125   <- as written in F50  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: F=
    H  ='Simple CEA'!I143   <- as written in H50  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: H=
    I  ='Simple CEA'!J125   <- as written in I50  (pattern 3 of 7 in this row)  fmt #,##0.0
        values: I=
    K  ='Simple CEA'!J143   <- as written in K50  (pattern 4 of 7 in this row)  fmt #,##0.0
        values: K=
    T  ='Simple CEA'!M143   <- as written in T50  (pattern 5 of 7 in this row)  fmt #,##0.0
        values: T=
    U  ='Simple CEA'!N125   <- as written in U50  (pattern 6 of 7 in this row)  fmt #,##0.0
        values: U=
    W  ='Simple CEA'!N143   <- as written in W50  (pattern 7 of 7 in this row)  fmt #,##0.0
        values: W=
    G,J,L:S,V  EMPTY (no value, no formula)
[51] C="Adjustments for other benefits"
    F  ='Simple CEA'!I126   <- as written in F51  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: F=
    H  ='Simple CEA'!I144   <- as written in H51  (pattern 2 of 6 in this row)  fmt #,##0.0
        values: H=
    I  ='Simple CEA'!J126   <- as written in I51  (pattern 3 of 6 in this row)  fmt #,##0.0
        values: I=
    T  ='Simple CEA'!M144   <- as written in T51  (pattern 4 of 6 in this row)  fmt #,##0.0
        values: T=
    U  ='Simple CEA'!N126   <- as written in U51  (pattern 5 of 6 in this row)  fmt #,##0.0
        values: U=
    W  ='Simple CEA'!N144   <- as written in W51  (pattern 6 of 6 in this row)  fmt #,##0.0
        values: W=
    G,J:S,V  EMPTY (no value, no formula)
[52] E="Adjustment to account for mortalities averted among people age 5 and older" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  ='Simple CEA'!I127   <- as written in F52  (pattern 1 of 12 in this row)  fmt #,##0.0
        values: F=9.707989821
    H  ='Simple CEA'!I145   <- as written in H52  (pattern 2 of 12 in this row)  fmt #,##0.0
        values: H=12.63993618
    I  ='Simple CEA'!J127   <- as written in I52  (pattern 3 of 12 in this row)  fmt #,##0.0
        values: I=10.74920026
    K  ='Simple CEA'!J145   <- as written in K52  (pattern 4 of 12 in this row)  fmt #,##0.0
        values: K=13.26875844
    L  ='Simple CEA'!K127   <- as written in L52  (pattern 5 of 12 in this row)  fmt #,##0.0
        values: L=16.53304277
    N  ='Simple CEA'!K145   <- as written in N52  (pattern 6 of 12 in this row)  fmt #,##0.0
        values: N=20.4083044
    O  ='Simple CEA'!L127   <- as written in O52  (pattern 7 of 12 in this row)  fmt #,##0.0
        values: O=11.423003
    Q  ='Simple CEA'!L145   <- as written in Q52  (pattern 8 of 12 in this row)  fmt #,##0.0
        values: Q=14.10049715
    R  ='Simple CEA'!M127   <- as written in R52  (pattern 9 of 12 in this row)  fmt #,##0.0
        values: R=12.61525838
    T  ='Simple CEA'!M145   <- as written in T52  (pattern 10 of 12 in this row)  fmt #,##0.0
        values: T=16.91687633
    U  ='Simple CEA'!N127   <- as written in U52  (pattern 11 of 12 in this row)  fmt #,##0.0
        values: U=7.650427512
    W  ='Simple CEA'!N145   <- as written in W52  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: W=10.67023791
[53] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  ='Simple CEA'!I128   <- as written in F53  (pattern 1 of 12 in this row)  fmt #,##0.0
        values: F=10.08383113
    H  ='Simple CEA'!I146   <- as written in H53  (pattern 2 of 12 in this row)  fmt #,##0.0
        values: H=12.26409487
    I  ='Simple CEA'!J128   <- as written in I53  (pattern 3 of 12 in this row)  fmt #,##0.0
        values: I=9.654058924
    K  ='Simple CEA'!J146   <- as written in K53  (pattern 4 of 12 in this row)  fmt #,##0.0
        values: K=14.36389977
    L  ='Simple CEA'!K128   <- as written in L53  (pattern 5 of 12 in this row)  fmt #,##0.0
        values: L=16.35471941
    N  ='Simple CEA'!K146   <- as written in N53  (pattern 6 of 12 in this row)  fmt #,##0.0
        values: N=20.58662776
    O  ='Simple CEA'!L128   <- as written in O53  (pattern 7 of 12 in this row)  fmt #,##0.0
        values: O=10.41429156
    Q  ='Simple CEA'!L146   <- as written in Q53  (pattern 8 of 12 in this row)  fmt #,##0.0
        values: Q=15.10920859
    R  ='Simple CEA'!M128   <- as written in R53  (pattern 9 of 12 in this row)  fmt #,##0.0
        values: R=12.3581097
    T  ='Simple CEA'!M146   <- as written in T53  (pattern 10 of 12 in this row)  fmt #,##0.0
        values: T=17.17402502
    U  ='Simple CEA'!N128   <- as written in U53  (pattern 11 of 12 in this row)  fmt #,##0.0
        values: U=7.201166253
    W  ='Simple CEA'!N146   <- as written in W53  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: W=11.11949917
[55] C="Additional adjustments"
[56] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  ='Simple CEA'!I131   <- as written in F56  (pattern 1 of 12 in this row)  fmt #,##0.0
        values: F=10.40077445
    H  ='Simple CEA'!I149   <- as written in H56  (pattern 2 of 12 in this row)  fmt #,##0.0
        values: H=11.94715154
    I  ='Simple CEA'!J131   <- as written in I56  (pattern 3 of 12 in this row)  fmt #,##0.0
        values: I=11.17801139
    K  ='Simple CEA'!J149   <- as written in K56  (pattern 4 of 12 in this row)  fmt #,##0.0
        values: K=12.83994731
    L  ='Simple CEA'!K131   <- as written in L56  (pattern 5 of 12 in this row)  fmt #,##0.0
        values: L=17.19258512
    N  ='Simple CEA'!K149   <- as written in N56  (pattern 6 of 12 in this row)  fmt #,##0.0
        values: N=19.74876205
    O  ='Simple CEA'!L131   <- as written in O56  (pattern 7 of 12 in this row)  fmt #,##0.0
        values: O=11.87869373
    Q  ='Simple CEA'!L149   <- as written in Q56  (pattern 8 of 12 in this row)  fmt #,##0.0
        values: Q=13.64480642
    R  ='Simple CEA'!M131   <- as written in R56  (pattern 9 of 12 in this row)  fmt #,##0.0
        values: R=13.48888462
    T  ='Simple CEA'!M149   <- as written in T56  (pattern 10 of 12 in this row)  fmt #,##0.0
        values: T=16.0432501
    U  ='Simple CEA'!N131   <- as written in U56  (pattern 11 of 12 in this row)  fmt #,##0.0
        values: U=8.051087713
    W  ='Simple CEA'!N149   <- as written in W56  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: W=10.26957771
[57] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  ='Simple CEA'!I132   <- as written in F57  (pattern 1 of 12 in this row)  fmt #,##0.0
        values: F=10.70838121
    H  ='Simple CEA'!I150   <- as written in H57  (pattern 2 of 12 in this row)  fmt #,##0.0
        values: H=11.63954479
    I  ='Simple CEA'!J132   <- as written in I57  (pattern 3 of 12 in this row)  fmt #,##0.0
        values: I=9.006734512
    K  ='Simple CEA'!J150   <- as written in K57  (pattern 4 of 12 in this row)  fmt #,##0.0
        values: K=15.01122419
    L  ='Simple CEA'!K132   <- as written in L57  (pattern 5 of 12 in this row)  fmt #,##0.0
        values: L=13.85300519
    N  ='Simple CEA'!K150   <- as written in N57  (pattern 6 of 12 in this row)  fmt #,##0.0
        values: N=23.08834198
    O  ='Simple CEA'!L132   <- as written in O57  (pattern 7 of 12 in this row)  fmt #,##0.0
        values: O=9.571312556
    Q  ='Simple CEA'!L150   <- as written in Q57  (pattern 8 of 12 in this row)  fmt #,##0.0
        values: Q=15.95218759
    R  ='Simple CEA'!M132   <- as written in R57  (pattern 9 of 12 in this row)  fmt #,##0.0
        values: R=14.15081455
    T  ='Simple CEA'!M150   <- as written in T57  (pattern 10 of 12 in this row)  fmt #,##0.0
        values: T=15.38132017
    U  ='Simple CEA'!N132   <- as written in U57  (pattern 11 of 12 in this row)  fmt #,##0.0
        values: U=8.778652181
    W  ='Simple CEA'!N150   <- as written in W57  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: W=9.54201324
[58] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  ='Simple CEA'!I133   <- as written in F58  (pattern 1 of 12 in this row)  fmt #,##0.0
        values: F=7.862171852
    H  ='Simple CEA'!I151   <- as written in H58  (pattern 2 of 12 in this row)  fmt #,##0.0
        values: H=14.48575415
    I  ='Simple CEA'!J133   <- as written in I58  (pattern 3 of 12 in this row)  fmt #,##0.0
        values: I=10.95236713
    K  ='Simple CEA'!J151   <- as written in K58  (pattern 4 of 12 in this row)  fmt #,##0.0
        values: K=13.06559157
    L  ='Simple CEA'!K133   <- as written in L58  (pattern 5 of 12 in this row)  fmt #,##0.0
        values: L=16.50182218
    N  ='Simple CEA'!K151   <- as written in N58  (pattern 6 of 12 in this row)  fmt #,##0.0
        values: N=20.43952499
    O  ='Simple CEA'!L133   <- as written in O58  (pattern 7 of 12 in this row)  fmt #,##0.0
        values: O=11.59886434
    Q  ='Simple CEA'!L151   <- as written in Q58  (pattern 8 of 12 in this row)  fmt #,##0.0
        values: Q=13.92463581
    R  ='Simple CEA'!M133   <- as written in R58  (pattern 9 of 12 in this row)  fmt #,##0.0
        values: R=12.72330668
    T  ='Simple CEA'!M151   <- as written in T58  (pattern 10 of 12 in this row)  fmt #,##0.0
        values: T=16.80882804
    U  ='Simple CEA'!N133   <- as written in U58  (pattern 11 of 12 in this row)  fmt #,##0.0
        values: U=8.083682718
    W  ='Simple CEA'!N151   <- as written in W58  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: W=10.2369827
[60] A="Percentage change in cost-effectiveness from sensitivity analysis"
[62] C="Under-five mortality benefits"
[63] E="Cost per person under age five reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  =(F45-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in F63  (pattern 1 of 7 in this row)  fmt 0%
        values: F=0.3333333333
    H:I  =(H45-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in H63  (pattern 2 of 7 in this row)  fmt 0%
        values: H=-0.2, I=0.3333333333
    K:L  =(K45-'Simple CEA'!J$40)/'Simple CEA'!J$40   <- as written in K63  (pattern 3 of 7 in this row)  fmt 0%
        values: K=-0.2, L=0.3333333333
    N:O  =(N45-'Simple CEA'!K$40)/'Simple CEA'!K$40   <- as written in N63  (pattern 4 of 7 in this row)  fmt 0%
        values: N=-0.2, O=0.3333333333
    Q:R  =(Q45-'Simple CEA'!L$40)/'Simple CEA'!L$40   <- as written in Q63  (pattern 5 of 7 in this row)  fmt 0%
        values: Q=-0.2, R=0.3333333333
    T:U  =(T45-'Simple CEA'!M$40)/'Simple CEA'!M$40   <- as written in T63  (pattern 6 of 7 in this row)  fmt 0%
        values: T=-0.2, U=0.3333333333
    W  =(W45-'Simple CEA'!N$40)/'Simple CEA'!N$40   <- as written in W63  (pattern 7 of 7 in this row)  fmt 0%
        values: W=-0.2
[64] E="Proportion of reached children who would have slept under ITNs in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  =(F46-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in F64  (pattern 1 of 7 in this row)  fmt 0%
        values: F=0.1288266554
    H:I  =(H46-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in H64  (pattern 2 of 7 in this row)  fmt 0%
        values: H=-0.1288266554, I=0.1287470558
    K:L  =(K46-'Simple CEA'!J$40)/'Simple CEA'!J$40   <- as written in K64  (pattern 3 of 7 in this row)  fmt 0%
        values: K=-0.1287470558, L=0.1287470558
    N:O  =(N46-'Simple CEA'!K$40)/'Simple CEA'!K$40   <- as written in N64  (pattern 4 of 7 in this row)  fmt 0%
        values: N=-0.1287470558, O=0.1287470558
    Q:R  =(Q46-'Simple CEA'!L$40)/'Simple CEA'!L$40   <- as written in Q64  (pattern 5 of 7 in this row)  fmt 0%
        values: Q=-0.1287470558, R=0.09994896837
    T:U  =(T46-'Simple CEA'!M$40)/'Simple CEA'!M$40   <- as written in T64  (pattern 6 of 7 in this row)  fmt 0%
        values: T=-0.09994896837, U=0.1342480399
    W  =(W46-'Simple CEA'!N$40)/'Simple CEA'!N$40   <- as written in W64  (pattern 7 of 7 in this row)  fmt 0%
        values: W=-0.1342480399
[65] E="Years of effective coverage provided by nets" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  =(F47-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in F65  (pattern 1 of 7 in this row)  fmt 0%
        values: F=-0.3
    H:I  =(H47-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in H65  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.3, I=-0.3
    K:L  =(K47-'Simple CEA'!J$40)/'Simple CEA'!J$40   <- as written in K65  (pattern 3 of 7 in this row)  fmt 0%
        values: K=0.3, L=-0.3
    N:O  =(N47-'Simple CEA'!K$40)/'Simple CEA'!K$40   <- as written in N65  (pattern 4 of 7 in this row)  fmt 0%
        values: N=0.3, O=-0.3
    Q:R  =(Q47-'Simple CEA'!L$40)/'Simple CEA'!L$40   <- as written in Q65  (pattern 5 of 7 in this row)  fmt 0%
        values: Q=0.3, R=-0.3
    T:U  =(T47-'Simple CEA'!M$40)/'Simple CEA'!M$40   <- as written in T65  (pattern 6 of 7 in this row)  fmt 0%
        values: T=0.3, U=-0.3
    W  =(W47-'Simple CEA'!N$40)/'Simple CEA'!N$40   <- as written in W65  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.3
[66] E="Malaria-attributable mortality rate among people under five" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  =(F48-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in F66  (pattern 1 of 7 in this row)  fmt 0%
        values: F=-0.8
    H:I  =(H48-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in H66  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.8, I=-0.6
    K:L  =(K48-'Simple CEA'!J$40)/'Simple CEA'!J$40   <- as written in K66  (pattern 3 of 7 in this row)  fmt 0%
        values: K=0.6, L=-0.6
    N:O  =(N48-'Simple CEA'!K$40)/'Simple CEA'!K$40   <- as written in N66  (pattern 4 of 7 in this row)  fmt 0%
        values: N=0.6, O=-0.6
    Q:R  =(Q48-'Simple CEA'!L$40)/'Simple CEA'!L$40   <- as written in Q66  (pattern 5 of 7 in this row)  fmt 0%
        values: Q=0.6, R=-0.5
    T:U  =(T48-'Simple CEA'!M$40)/'Simple CEA'!M$40   <- as written in T66  (pattern 6 of 7 in this row)  fmt 0%
        values: T=0.5, U=-0.5
    W  =(W48-'Simple CEA'!N$40)/'Simple CEA'!N$40   <- as written in W66  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.5
[67] E="Effect of ITN distributions on deaths related to malaria" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  =(F49-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in F67  (pattern 1 of 7 in this row)  fmt 0%
        values: F=-0.4
    H:I  =(H49-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in H67  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.4, I=-0.2
    K:L  =(K49-'Simple CEA'!J$40)/'Simple CEA'!J$40   <- as written in K67  (pattern 3 of 7 in this row)  fmt 0%
        values: K=0.2, L=-0.2
    N:O  =(N49-'Simple CEA'!K$40)/'Simple CEA'!K$40   <- as written in N67  (pattern 4 of 7 in this row)  fmt 0%
        values: N=0.2, O=-0.2
    Q:R  =(Q49-'Simple CEA'!L$40)/'Simple CEA'!L$40   <- as written in Q67  (pattern 5 of 7 in this row)  fmt 0%
        values: Q=0.2, R=-0.2
    T:U  =(T49-'Simple CEA'!M$40)/'Simple CEA'!M$40   <- as written in T67  (pattern 6 of 7 in this row)  fmt 0%
        values: T=0.2, U=-0.2
    W  =(W49-'Simple CEA'!N$40)/'Simple CEA'!N$40   <- as written in W67  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.2
[69] C="Adjustments for other benefits"
[70] E="Adjustment to account for mortalities averted among people age 5 and older" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  =(F52-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in F70  (pattern 1 of 7 in this row)  fmt 0%
        values: F=-0.1311954566
    H:I  =(H52-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in H70  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.1311954566, I=-0.1049030943
    K:L  =(K52-'Simple CEA'!J$40)/'Simple CEA'!J$40   <- as written in K70  (pattern 3 of 7 in this row)  fmt 0%
        values: K=0.1049030943, L=-0.1049030943
    N:O  =(N52-'Simple CEA'!K$40)/'Simple CEA'!K$40   <- as written in N70  (pattern 4 of 7 in this row)  fmt 0%
        values: N=0.1049030943, O=-0.1049030943
    Q:R  =(Q52-'Simple CEA'!L$40)/'Simple CEA'!L$40   <- as written in Q70  (pattern 5 of 7 in this row)  fmt 0%
        values: Q=0.1049030943, R=-0.1456588896
    T:U  =(T52-'Simple CEA'!M$40)/'Simple CEA'!M$40   <- as written in T70  (pattern 6 of 7 in this row)  fmt 0%
        values: T=0.1456588896, U=-0.164830825
    W  =(W52-'Simple CEA'!N$40)/'Simple CEA'!N$40   <- as written in W70  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.164830825
[71] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  =(F53-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in F71  (pattern 1 of 7 in this row)  fmt 0%
        values: F=-0.09756000355
    H:I  =(H53-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in H71  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.09756000355, I=-0.1960966338
    K:L  =(K53-'Simple CEA'!J$40)/'Simple CEA'!J$40   <- as written in K71  (pattern 3 of 7 in this row)  fmt 0%
        values: K=0.1960966338, L=-0.1145574994
    N:O  =(N53-'Simple CEA'!K$40)/'Simple CEA'!K$40   <- as written in N71  (pattern 4 of 7 in this row)  fmt 0%
        values: N=0.1145574994, O=-0.1839448745
    Q:R  =(Q53-'Simple CEA'!L$40)/'Simple CEA'!L$40   <- as written in Q71  (pattern 5 of 7 in this row)  fmt 0%
        values: Q=0.1839448745, R=-0.1630737288
    T:U  =(T53-'Simple CEA'!M$40)/'Simple CEA'!M$40   <- as written in T71  (pattern 6 of 7 in this row)  fmt 0%
        values: T=0.1630737288, U=-0.2138750326
    W  =(W53-'Simple CEA'!N$40)/'Simple CEA'!N$40   <- as written in W71  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.2138750326
[73] C="Additional adjustments"
[74] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  =(F56-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in F74  (pattern 1 of 7 in this row)  fmt 0%
        values: F=-0.06919555265
    H:I  =(H56-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in H74  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.06919555265, I=-0.06919555265
    K:L  =(K56-'Simple CEA'!J$40)/'Simple CEA'!J$40   <- as written in K74  (pattern 3 of 7 in this row)  fmt 0%
        values: K=0.06919555265, L=-0.06919555265
    N:O  =(N56-'Simple CEA'!K$40)/'Simple CEA'!K$40   <- as written in N74  (pattern 4 of 7 in this row)  fmt 0%
        values: N=0.06919555265, O=-0.06919555265
    Q:R  =(Q56-'Simple CEA'!L$40)/'Simple CEA'!L$40   <- as written in Q74  (pattern 5 of 7 in this row)  fmt 0%
        values: Q=0.06919555265, R=-0.08649444081
    T:U  =(T56-'Simple CEA'!M$40)/'Simple CEA'!M$40   <- as written in T74  (pattern 6 of 7 in this row)  fmt 0%
        values: T=0.08649444081, U=-0.1210922171
    W  =(W56-'Simple CEA'!N$40)/'Simple CEA'!N$40   <- as written in W74  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1210922171
[75] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  =(F57-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in F75  (pattern 1 of 7 in this row)  fmt 0%
        values: F=-0.04166666667
    H:I  =(H57-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in H75  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.04166666667, I=-0.25
    K:L  =(K57-'Simple CEA'!J$40)/'Simple CEA'!J$40   <- as written in K75  (pattern 3 of 7 in this row)  fmt 0%
        values: K=0.25, L=-0.25
    N:O  =(N57-'Simple CEA'!K$40)/'Simple CEA'!K$40   <- as written in N75  (pattern 4 of 7 in this row)  fmt 0%
        values: N=0.25, O=-0.25
    Q:R  =(Q57-'Simple CEA'!L$40)/'Simple CEA'!L$40   <- as written in Q75  (pattern 5 of 7 in this row)  fmt 0%
        values: Q=0.25, R=-0.04166666667
    T:U  =(T57-'Simple CEA'!M$40)/'Simple CEA'!M$40   <- as written in T75  (pattern 6 of 7 in this row)  fmt 0%
        values: T=0.04166666667, U=-0.04166666667
    W  =(W57-'Simple CEA'!N$40)/'Simple CEA'!N$40   <- as written in W75  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.04166666667
[76] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F  =(F58-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in F76  (pattern 1 of 7 in this row)  fmt 0%
        values: F=-0.2963846531
    H:I  =(H58-'Simple CEA'!I$40)/'Simple CEA'!I$40   <- as written in H76  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.2963846531, I=-0.08798518083
    K:L  =(K58-'Simple CEA'!J$40)/'Simple CEA'!J$40   <- as written in K76  (pattern 3 of 7 in this row)  fmt 0%
        values: K=0.08798518083, L=-0.1065933734
    N:O  =(N58-'Simple CEA'!K$40)/'Simple CEA'!K$40   <- as written in N76  (pattern 4 of 7 in this row)  fmt 0%
        values: N=0.1065933734, O=-0.09112274783
    Q:R  =(Q58-'Simple CEA'!L$40)/'Simple CEA'!L$40   <- as written in Q76  (pattern 5 of 7 in this row)  fmt 0%
        values: Q=0.09112274783, R=-0.1383415525
    T:U  =(T58-'Simple CEA'!M$40)/'Simple CEA'!M$40   <- as written in T76  (pattern 6 of 7 in this row)  fmt 0%
        values: T=0.1383415525, U=-0.1175339397
    W  =(W58-'Simple CEA'!N$40)/'Simple CEA'!N$40   <- as written in W76  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1175339397
[78] A="Ratio of difference in cost-effectiveness value to difference in input value"
[80] C="Under-five mortality benefits"
[81] E="Cost per person under age five reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  =ABS(F63)/ABS(F9)   <- as written in F81  fmt #,##0.0
        values: F=1.333333333, H=0.8, I=1.333333333, K=0.8, L=1.333333333, N=0.8, O=1.333333333, Q=0.8, R=1.333333333, T=0.8, U=1.333333333, W=0.8
[82] E="Proportion of reached children who would have slept under ITNs in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  =ABS(F64)/ABS(F10)   <- as written in F82  fmt #,##0.0
        values: F=0.3680761582, H=0.3680761582, I=0.3678487307, K=0.3678487307, L=0.3678487307, N=0.3678487307, O=0.3678487307, Q=0.3678487307, R=0.285568481, T=0.285568481, U=0.3835658283, W=0.3835658283
[83] E="Years of effective coverage provided by nets" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  =ABS(F65)/ABS(F11)   <- as written in F83  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=1, Q=1, R=1, T=1, U=1, W=1
[84] E="Malaria-attributable mortality rate among people under five" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  =ABS(F66)/ABS(F12)   <- as written in F84  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=1, Q=1, R=1, T=1, U=1, W=1
[85] E="Effect of ITN distributions on deaths related to malaria" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  =ABS(F67)/ABS(F13)   <- as written in F85  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=1, Q=1, R=1, T=1, U=1, W=1
[87] C="Adjustments for other benefits"
[88] E="Adjustment to account for mortalities averted among people age 5 and older" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  =ABS(F70)/ABS(F16)   <- as written in F88  fmt #,##0.0
        values: F=0.2623909132, H=0.2623909132, I=0.2098061886, K=0.2098061886, L=0.2098061886, N=0.2098061886, O=0.2098061886, Q=0.2098061886, R=0.2913177792, T=0.2913177792, U=0.32966165, W=0.32966165
[89] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  =ABS(F71)/ABS(F17)   <- as written in F89  fmt #,##0.0
        values: F=0.1773818246, H=0.1773818246, I=0.3565393341, K=0.3565393341, L=0.2082863626, N=0.2082863626, O=0.3344452264, Q=0.3344452264, R=0.2964976887, T=0.2964976887, U=0.3888636957, W=0.3888636957
[91] C="Additional adjustments"
[92] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  =ABS(F74)/ABS(F20)   <- as written in F92  fmt #,##0.0
        values: F=0.3459777632, H=0.3459777632, I=0.3459777632, K=0.3459777632, L=0.3459777632, N=0.3459777632, O=0.3459777632, Q=0.3459777632, R=0.3459777632, T=0.3459777632, U=0.3459777632, W=0.3459777632
[93] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  =ABS(F75)/ABS(F21)   <- as written in F93  fmt #,##0.0
        values: F=0.04166666667, H=0.04166666667, I=0.25, K=0.25, L=0.25, N=0.25, O=0.25, Q=0.25, R=0.04166666667, T=0.04166666667, U=0.04166666667, W=0.04166666667
[94] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,H:I,K:L,N:O,Q:R,T:U,W  =ABS(F76)/ABS(F22)   <- as written in F94  fmt #,##0.0
        values: F=0.1975897687, H=0.1975897687, I=0.109981476, K=0.109981476, L=0.1332417167, N=0.1332417167, O=0.1139034348, Q=0.1139034348, R=0.1729269406, T=0.1729269406, U=0.1679056281, W=0.1679056281
```
