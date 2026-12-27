# Moral weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Moral weights" | B="GiveWell 2020"
[3] A="Value assigned to averting the death of an individual under 5 (Low SDI countries)" [note]
    B  =B21   <- as written in B3  fmt 0
        values: B=113.1556534
[4] A="Value assigned to averting the death of an individual under 5 (Kenya)" [note]
    B  =B29   <- as written in B4  fmt 0
        values: B=107.9874399
[5] A="Value assigned to averting the death of an individual under 5 (Uganda)" [note]
    B  =B37   <- as written in B5  fmt 0
        values: B=111.4184423
[6] A="Value assigned to averting the death of an individual under 5 (Malawi)" [note]
    B  =B45   <- as written in B6  fmt 0
        values: B=112.9244859
[7] A="Value assigned to averting the death of an individual 5 or older (Low SDI countries)" [note]
    B  =B53   <- as written in B7  fmt 0
        values: B=59.20490102
[8] A="Value assigned to averting the death of an individual 5 or older (malaria reference)" [note]
    B  entered values: B=83.1  fmt 0
[9] A="Value assigned to averting the death of an individual 5 or older (Kenya)" [note]
    B  =B61   <- as written in B9  fmt 0
        values: B=68.40005376
[10] A="Value assigned to averting the death of an individual 5 or older (Uganda)" [note]
    B  =B69   <- as written in B10  fmt 0
        values: B=70.6723783
[11] A="Value assigned to averting the death of an individual 5 or older (Malawi)" [note]
    B  =B77   <- as written in B11  fmt 0
        values: B=66.07771501
[12] A="Value assigned to averting the death of an individual 5 or older (Sub-Saharan Africa)" [note]
    B  =B85   <- as written in B12  fmt 0
        values: B=67.7720015
[13] A="Value of averting one year of life lost to disease/disability (YLD)" [note]
    B  entered values: B=2.3  fmt 0.0
[15] A="Low SDI countries under 5"
[16] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[17] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[19] A="% in each age bracket"
    D  =$H193/sum($H$193:$H$196)   <- as written in D19  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.02099654491
    E  =$H194/sum($H$193:$H$196)   <- as written in E19  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.04556448501
    F  =$H195/sum($H$193:$H$196)   <- as written in F19  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.4239337454
    G  =$H196/sum($H$193:$H$196)   <- as written in G19  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.5095052247
[21] A="Value of preventing death"
    B  =SUMPRODUCT(C17:X17,C19:X19)   <- as written in B21  fmt #,##0
        values: B=113.1556534
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[23] A="Kenya under 5"
[24] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[25] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[27] A="% in each age bracket"
    D  =$H164/sum($H$164:$H$167)   <- as written in D27  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.06895421041
    E  =$H165/sum($H$164:$H$167)   <- as written in E27  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.09503949095
    F  =$H166/sum($H$164:$H$167)   <- as written in F27  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.4598334907
    G  =$H167/sum($H$164:$H$167)   <- as written in G27  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.3761728079
[29] A="Value of preventing death"
    B  =SUMPRODUCT(C25:X25,C27:X27)   <- as written in B29  fmt #,##0
        values: B=107.9874399
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[31] A="Uganda under 5"
[32] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[33] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[35] A="% in each age bracket"
    D  =$H160/sum($H$160:$H$163)   <- as written in D35  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.03158763346
    E  =$H161/sum($H$160:$H$163)   <- as written in E35  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.05441371806
    F  =$H162/sum($H$160:$H$163)   <- as written in F35  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.457604172
    G  =$H163/sum($H$160:$H$163)   <- as written in G35  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.4563944765
[37] A="Value of preventing death"
    B  =SUMPRODUCT(C33:X33,C35:X35)   <- as written in B37  fmt #,##0
        values: B=111.4184423
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[39] A="Malawi under 5"
[40] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[41] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[43] A="% in each age bracket"
    D  =$H172/sum($H$172:$H$175)   <- as written in D43  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.02134948439
    E  =$H173/sum($H$172:$H$175)   <- as written in E43  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.04160428799
    F  =$H174/sum($H$172:$H$175)   <- as written in F43  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.4384164684
    G  =$H175/sum($H$172:$H$175)   <- as written in G43  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.4986297593
[45] A="Value of preventing death"
    B  =SUMPRODUCT(C41:X41,C43:X43)   <- as written in B45  fmt #,##0
        values: B=112.9244859
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[47] A="Low SDI countries over 5"
[48] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[49] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[51] A="% in each age bracket"
    H  =$H176/sum($H$176:$H$192)   <- as written in H51  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.09784617292
    I  =$H177/sum($H$176:$H$192)   <- as written in I51  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.05050908035
    J  =$H178/sum($H$176:$H$192)   <- as written in J51  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.04096238621
    K  =$H179/sum($H$176:$H$192)   <- as written in K51  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.03479025344
    L  =$H180/sum($H$176:$H$192)   <- as written in L51  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.02847490101
    M  =$H181/sum($H$176:$H$192)   <- as written in M51  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.02645548809
    N  =$H182/sum($H$176:$H$192)   <- as written in N51  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.02722159882
    O  =$H183/sum($H$176:$H$192)   <- as written in O51  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.02902568784
    P  =$H184/sum($H$176:$H$192)   <- as written in P51  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.03265980885
    Q  =$H185/sum($H$176:$H$192)   <- as written in Q51  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.03897034739
    R  =$H186/sum($H$176:$H$192)   <- as written in R51  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.04688773566
    S  =$H187/sum($H$176:$H$192)   <- as written in S51  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.06473581019
    T  =$H188/sum($H$176:$H$192)   <- as written in T51  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.07704741935
    U  =$H189/sum($H$176:$H$192)   <- as written in U51  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.09420825285
    V  =$H190/sum($H$176:$H$192)   <- as written in V51  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.1000494503
    W  =$H191/sum($H$176:$H$192)   <- as written in W51  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.1018212993
    X  =$H192/sum($H$176:$H$192)   <- as written in X51  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.1083343074
[53] A="Value of preventing death"
    B  =SUMPRODUCT(C49:X49,C51:X51)   <- as written in B53  fmt #,##0
        values: B=59.20490102
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[55] A="Kenya over 5"
[56] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[57] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[59] A="% in each age bracket"
    H  =$H126/SUM($H$126:$H$142)   <- as written in H59  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.09145176114
    I  =$H127/SUM($H$126:$H$142)   <- as written in I59  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.05724747796
    J  =$H128/SUM($H$126:$H$142)   <- as written in J59  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.06169103782
    K  =$H129/SUM($H$126:$H$142)   <- as written in K59  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.05197942092
    L  =$H130/SUM($H$126:$H$142)   <- as written in L59  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.04019978978
    M  =$H131/SUM($H$126:$H$142)   <- as written in M59  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.03730391158
    N  =$H132/SUM($H$126:$H$142)   <- as written in N59  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.03748868404
    O  =$H133/SUM($H$126:$H$142)   <- as written in O59  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.03843948807
    P  =$H134/SUM($H$126:$H$142)   <- as written in P59  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.04192458184
    Q  =$H135/SUM($H$126:$H$142)   <- as written in Q59  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.04536601324
    R  =$H136/SUM($H$126:$H$142)   <- as written in R59  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.05404625
    S  =$H137/SUM($H$126:$H$142)   <- as written in S59  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.07441503385
    T  =$H138/SUM($H$126:$H$142)   <- as written in T59  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.07495247207
    U  =$H139/SUM($H$126:$H$142)   <- as written in U59  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.07713444329
    V  =$H140/SUM($H$126:$H$142)   <- as written in V59  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.07483791873
    W  =$H141/SUM($H$126:$H$142)   <- as written in W59  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.06438659299
    X  =$H142/SUM($H$126:$H$142)   <- as written in X59  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.07713512269
[61] A="Value of preventing death"
    B  =SUMPRODUCT(C57:X57,C59:X59)   <- as written in B61  fmt #,##0
        values: B=68.40005376
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[63] A="Uganda over 5"
[64] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[65] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[67] A="% in each age bracket"
    H  =$H109/SUM($H$109:$H$125)   <- as written in H67  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.1117946219
    I  =$H110/SUM($H$109:$H$125)   <- as written in I67  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.06016085572
    J  =$H111/SUM($H$109:$H$125)   <- as written in J67  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.06213842288
    K  =$H112/SUM($H$109:$H$125)   <- as written in K67  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.05418792928
    L  =$H113/SUM($H$109:$H$125)   <- as written in L67  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.04259509372
    M  =$H114/SUM($H$109:$H$125)   <- as written in M67  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.0380923329
    N  =$H115/SUM($H$109:$H$125)   <- as written in N67  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.03520624591
    O  =$H116/SUM($H$109:$H$125)   <- as written in O67  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.03710857565
    P  =$H117/SUM($H$109:$H$125)   <- as written in P67  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.04068586173
    Q  =$H118/SUM($H$109:$H$125)   <- as written in Q67  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.04371491987
    R  =$H119/SUM($H$109:$H$125)   <- as written in R67  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.05015718521
    S  =$H120/SUM($H$109:$H$125)   <- as written in S67  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.06428447949
    T  =$H121/SUM($H$109:$H$125)   <- as written in T67  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.06485639275
    U  =$H122/SUM($H$109:$H$125)   <- as written in U67  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.06965287165
    V  =$H123/SUM($H$109:$H$125)   <- as written in V67  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.07578220143
    W  =$H124/SUM($H$109:$H$125)   <- as written in W67  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.06942645769
    X  =$H125/SUM($H$109:$H$125)   <- as written in X67  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.08015555216
[69] A="Value of preventing death"
    B  =SUMPRODUCT(C65:X65,C67:X67)   <- as written in B69  fmt #,##0
        values: B=70.6723783
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[71] A="Malawi over 5"
[72] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[73] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[75] A="% in each age bracket"
    H  =$H143/SUM($H$143:$H$159)   <- as written in H75  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.09093610513
    I  =$H144/SUM($H$143:$H$159)   <- as written in I75  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.04444264488
    J  =$H145/SUM($H$143:$H$159)   <- as written in J75  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.05398355778
    K  =$H146/SUM($H$143:$H$159)   <- as written in K75  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.05002952419
    L  =$H147/SUM($H$143:$H$159)   <- as written in L75  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.04070897832
    M  =$H148/SUM($H$143:$H$159)   <- as written in M75  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.04010152123
    N  =$H149/SUM($H$143:$H$159)   <- as written in N75  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.03907847571
    O  =$H150/SUM($H$143:$H$159)   <- as written in O75  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.04041631765
    P  =$H151/SUM($H$143:$H$159)   <- as written in P75  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.0427977788
    Q  =$H152/SUM($H$143:$H$159)   <- as written in Q75  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.04200567289
    R  =$H153/SUM($H$143:$H$159)   <- as written in R75  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.04831219302
    S  =$H154/SUM($H$143:$H$159)   <- as written in S75  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.07236098252
    T  =$H155/SUM($H$143:$H$159)   <- as written in T75  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.08182584898
    U  =$H156/SUM($H$143:$H$159)   <- as written in U75  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.082401855
    V  =$H157/SUM($H$143:$H$159)   <- as written in V75  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.07854821337
    W  =$H158/SUM($H$143:$H$159)   <- as written in W75  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.06707821275
    X  =$H159/SUM($H$143:$H$159)   <- as written in X75  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.0849721178
[77] A="Value of preventing death"
    B  =SUMPRODUCT(C73:X73,C75:X75)   <- as written in B77  fmt #,##0
        values: B=66.07771501
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[79] A="Sub-Saharan Africa over 5"
[80] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[81] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[83] A="% in each age bracket"
    H  =$H92/SUM($H$92:$H$108)   <- as written in H83  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.1162539345
    I  =$H93/SUM($H$92:$H$108)   <- as written in I83  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.05201603377
    J  =$H94/SUM($H$92:$H$108)   <- as written in J83  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.04381356078
    K  =$H95/SUM($H$92:$H$108)   <- as written in K83  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.0409011031
    L  =$H96/SUM($H$92:$H$108)   <- as written in L83  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.0369371751
    M  =$H97/SUM($H$92:$H$108)   <- as written in M83  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.03661420045
    N  =$H98/SUM($H$92:$H$108)   <- as written in N83  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.03754598088
    O  =$H99/SUM($H$92:$H$108)   <- as written in O83  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.04064939837
    P  =$H100/SUM($H$92:$H$108)   <- as written in P83  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.04478841257
    Q  =$H101/SUM($H$92:$H$108)   <- as written in Q83  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.04993439235
    R  =$H102/SUM($H$92:$H$108)   <- as written in R83  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.0584242032
    S  =$H103/SUM($H$92:$H$108)   <- as written in S83  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.07126602046
    T  =$H104/SUM($H$92:$H$108)   <- as written in T83  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.07080150681
    U  =$H105/SUM($H$92:$H$108)   <- as written in U83  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.0719933467
    V  =$H106/SUM($H$92:$H$108)   <- as written in V83  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.07757667537
    W  =$H107/SUM($H$92:$H$108)   <- as written in W83  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.0702178495
    X  =$H108/SUM($H$92:$H$108)   <- as written in X83  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.0802662061
[85] A="Value of preventing death"
    B  =SUMPRODUCT(C81:X81,C83:X83)   <- as written in B85  fmt #,##0
        values: B=67.7720015
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[89] A="GBD data" [note]
[91] A="measure" | B="location" | C="sex" | D="age" | E="cause" | F="metric" | G="year" | H="val" | I="upper" | J="lower"
[92] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="5 to 9" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=31711.74, I=44172.62, J=22845.46
[93] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="10 to 14" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=14188.93, I=19769.38, J=10036.62
[94] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="15 to 19" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=11951.46, I=17858.92, J=8026.263
[95] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="20 to 24" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=11157, I=16946.38, J=7211.808
[96] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="25 to 29" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=10075.72, I=15604.45, J=6465.784
[97] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="30 to 34" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=9987.619, I=15836.47, J=6419.897
[98] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="35 to 39" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=10241.79, I=16103.97, J=6587.959
[99] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="40 to 44" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=11088.34, I=17905.91, J=7032.376
[100] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="45 to 49" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=12217.38, I=19575.53, J=7793.059
[101] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="50 to 54" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=13621.1, I=22430.69, J=8409.627
[102] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="55 to 59" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=15936.95, I=25911.77, J=9942.258
[103] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="60 to 64" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=19439.94, I=30982.75, J=11913.31
[104] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="65 to 69" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=19313.23, I=31844.76, J=11630.48
[105] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="70 to 74" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=19638.34, I=32337.9, J=11666.37
[106] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="75 to 79" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=21161.36, I=35454.73, J=12233.08
[107] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="80 to 84" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=19154.02, I=32270.26, J=11094.15
[108] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="85 plus" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=21895.01, I=38390.7, J=12791.87
[109] A="Deaths" | B="Uganda" | C="Both" | D="5 to 9" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=780.6872, I=1372.728, J=421.7773
[110] A="Deaths" | B="Uganda" | C="Both" | D="10 to 14" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=420.1169, I=690.1588, J=233.7401
[111] A="Deaths" | B="Uganda" | C="Both" | D="15 to 19" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=433.9267, I=763.6959, J=224.6774
[112] A="Deaths" | B="Uganda" | C="Both" | D="20 to 24" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=378.4066, I=746.4625, J=178.392
[113] A="Deaths" | B="Uganda" | C="Both" | D="25 to 29" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=297.4512, I=534.3811, J=139.5141
[114] A="Deaths" | B="Uganda" | C="Both" | D="30 to 34" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=266.0074, I=485.5955, J=124.2225
[115] A="Deaths" | B="Uganda" | C="Both" | D="35 to 39" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=245.8532, I=454.4765, J=112.9999
[116] A="Deaths" | B="Uganda" | C="Both" | D="40 to 44" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=259.1376, I=482.479, J=110.8677
[117] A="Deaths" | B="Uganda" | C="Both" | D="45 to 49" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=284.1186, I=523.8817, J=123.5307
[118] A="Deaths" | B="Uganda" | C="Both" | D="50 to 54" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=305.2712, I=555.7323, J=134.6674
[119] A="Deaths" | B="Uganda" | C="Both" | D="55 to 59" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=350.259, I=625.2253, J=161.6615
[120] A="Deaths" | B="Uganda" | C="Both" | D="60 to 64" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=448.9131, I=824.8917, J=204.4079
[121] A="Deaths" | B="Uganda" | C="Both" | D="65 to 69" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=452.9069, I=821.789, J=206.8778
[122] A="Deaths" | B="Uganda" | C="Both" | D="70 to 74" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=486.4018, I=882.2831, J=222.0346
[123] A="Deaths" | B="Uganda" | C="Both" | D="75 to 79" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=529.2043, I=1010.668, J=250.993
[124] A="Deaths" | B="Uganda" | C="Both" | D="80 to 84" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=484.8207, I=918.9482, J=232.909
[125] A="Deaths" | B="Uganda" | C="Both" | D="85 plus" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=559.7444, I=1166.957, J=250.344
[126] A="Deaths" | B="Kenya" | C="Both" | D="5 to 9" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=1211.471, I=1721.13, J=852.4953
[127] A="Deaths" | B="Kenya" | C="Both" | D="10 to 14" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=758.3633, I=1099.768, J=511.0669
[128] A="Deaths" | B="Kenya" | C="Both" | D="15 to 19" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=817.2276, I=1252.097, J=518.6371
[129] A="Deaths" | B="Kenya" | C="Both" | D="20 to 24" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=688.5768, I=1098.855, J=437.7363
[130] A="Deaths" | B="Kenya" | C="Both" | D="25 to 29" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=532.5308, I=841.9466, J=334.7631
[131] A="Deaths" | B="Kenya" | C="Both" | D="30 to 34" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=494.1688, I=788.8952, J=314.3372
[132] A="Deaths" | B="Kenya" | C="Both" | D="35 to 39" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=496.6165, I=820.0051, J=312.4588
[133] A="Deaths" | B="Kenya" | C="Both" | D="40 to 44" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=509.2119, I=876.0441, J=312.0849
[134] A="Deaths" | B="Kenya" | C="Both" | D="45 to 49" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=555.3793, I=982.5313, J=327.7457
[135] A="Deaths" | B="Kenya" | C="Both" | D="50 to 54" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=600.9683, I=1091.831, J=339.9703
[136] A="Deaths" | B="Kenya" | C="Both" | D="55 to 59" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=715.9563, I=1285.669, J=403.4205
[137] A="Deaths" | B="Kenya" | C="Both" | D="60 to 64" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=985.7837, I=1754.217, J=517.7824
[138] A="Deaths" | B="Kenya" | C="Both" | D="65 to 69" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=992.9032, I=1787.687, J=502.8543
[139] A="Deaths" | B="Kenya" | C="Both" | D="70 to 74" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=1021.808, I=1783.861, J=493.302
[140] A="Deaths" | B="Kenya" | C="Both" | D="75 to 79" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=991.3857, I=1680.864, J=484.5635
[141] A="Deaths" | B="Kenya" | C="Both" | D="80 to 84" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=852.9359, I=1471.556, J=427.6247
[142] A="Deaths" | B="Kenya" | C="Both" | D="85 plus" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=1021.817, I=1833.761, J=530.1551
[143] A="Deaths" | B="Malawi" | C="Both" | D="5 to 9" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=477.3622, I=816.2582, J=276.3716
[144] A="Deaths" | B="Malawi" | C="Both" | D="10 to 14" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=233.2983, I=382.1484, J=135.6561
[145] A="Deaths" | B="Malawi" | C="Both" | D="15 to 19" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=283.3826, I=487.8986, J=152.9403
[146] A="Deaths" | B="Malawi" | C="Both" | D="20 to 24" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=262.6262, I=472.7968, J=138.6381
[147] A="Deaths" | B="Malawi" | C="Both" | D="25 to 29" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=213.6987, I=366.3898, J=114.2085
[148] A="Deaths" | B="Malawi" | C="Both" | D="30 to 34" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=210.5099, I=357.7727, J=112.8233
[149] A="Deaths" | B="Malawi" | C="Both" | D="35 to 39" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=205.1395, I=360.6593, J=111.2683
[150] A="Deaths" | B="Malawi" | C="Both" | D="40 to 44" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=212.1624, I=381.562, J=106.9842
[151] A="Deaths" | B="Malawi" | C="Both" | D="45 to 49" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=224.6637, I=395.841, J=117.7612
[152] A="Deaths" | B="Malawi" | C="Both" | D="50 to 54" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=220.5056, I=389.2317, J=114.696
[153] A="Deaths" | B="Malawi" | C="Both" | D="55 to 59" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=253.6112, I=440.7194, J=132.6534
[154] A="Deaths" | B="Malawi" | C="Both" | D="60 to 64" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=379.8535, I=636.8218, J=200.0799
[155] A="Deaths" | B="Malawi" | C="Both" | D="65 to 69" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=429.5386, I=738.9769, J=225.9602
[156] A="Deaths" | B="Malawi" | C="Both" | D="70 to 74" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=432.5623, I=704.9248, J=233.8974
[157] A="Deaths" | B="Malawi" | C="Both" | D="75 to 79" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=412.3329, I=704.0689, J=216.4557
[158] A="Deaths" | B="Malawi" | C="Both" | D="80 to 84" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=352.122, I=611.4111, J=181.9131
[159] A="Deaths" | B="Malawi" | C="Both" | D="85 plus" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=446.0547, I=818.9077, J=229.657
[160] A="Deaths" | B="Uganda" | C="Both" | D="Early Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=149.9941463, I=324.1622862, J=59.01805376
[161] A="Deaths" | B="Uganda" | C="Both" | D="Late Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=258.3840033, I=604.4135699, J=85.95106763
[162] A="Deaths" | B="Uganda" | C="Both" | D="Post Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=2172.937305, I=4044.598363, J=902.8824446
[163] A="Deaths" | B="Uganda" | C="Both" | D="1 to 4" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=2167.193056, I=4005.703162, J=996.9093509
[164] A="Deaths" | B="Kenya" | C="Both" | D="Early Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=637.9846233, I=963.2247227, J=347.9167142
[165] A="Deaths" | B="Kenya" | C="Both" | D="Late Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=879.3333064, I=1264.183742, J=505.1790467
[166] A="Deaths" | B="Kenya" | C="Both" | D="Post Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=4254.514621, I=5980.468029, J=2821.291949
[167] A="Deaths" | B="Kenya" | C="Both" | D="1 to 4" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=3480.461392, I=4779.22137, J=2375.539858
[168] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="Early Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=7777.223996, I=9875.909912, J=6041.766913
[169] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="Late Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=17471.59065, I=22906.32929, J=12693.74593
[170] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="Post Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=176793.2139, I=230756.0685, J=135270.2771
[171] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="1 to 4" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=208102.6995, I=282809.2695, J=147486.6946
[172] A="Deaths" | B="Malawi" | C="Both" | D="Early Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=69.87584405, I=121.5446725, J=35.65575758
[173] A="Deaths" | B="Malawi" | C="Both" | D="Late Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=136.1688501, I=255.1241629, J=65.32491605
[174] A="Deaths" | B="Malawi" | C="Both" | D="Post Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=1434.916189, I=2376.83122, J=767.8501066
[175] A="Deaths" | B="Malawi" | C="Both" | D="1 to 4" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=1631.991418, I=2670.503491, J=935.9762792
[176] A="Deaths" | B="Low SDI" | C="Both" | D="5 to 9" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=37602.75, I=50640.06, J=27375.27
[177] A="Deaths" | B="Low SDI" | C="Both" | D="10 to 14" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=19410.88, I=26634.59, J=13825.97
[178] A="Deaths" | B="Low SDI" | C="Both" | D="15 to 19" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=15742.04, I=22609.74, J=10647.01
[179] A="Deaths" | B="Low SDI" | C="Both" | D="20 to 24" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=13370.06, I=19333.03, J=8863.012
[180] A="Deaths" | B="Low SDI" | C="Both" | D="25 to 29" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=10943.04, I=16469.29, J=7246.551
[181] A="Deaths" | B="Low SDI" | C="Both" | D="30 to 34" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=10166.97, I=15400.94, J=6630.316
[182] A="Deaths" | B="Low SDI" | C="Both" | D="35 to 39" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=10461.39, I=16563.65, J=6849.088
[183] A="Deaths" | B="Low SDI" | C="Both" | D="40 to 44" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=11154.71, I=17737.82, J=7126.709
[184] A="Deaths" | B="Low SDI" | C="Both" | D="45 to 49" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=12551.32, I=20085.49, J=8015.796
[185] A="Deaths" | B="Low SDI" | C="Both" | D="50 to 54" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=14976.49, I=25183.86, J=9375.69
[186] A="Deaths" | B="Low SDI" | C="Both" | D="55 to 59" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=18019.18, I=29020.1, J=11210.37
[187] A="Deaths" | B="Low SDI" | C="Both" | D="60 to 64" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=24878.28, I=40201.04, J=15223.45
[188] A="Deaths" | B="Low SDI" | C="Both" | D="65 to 69" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=29609.69, I=49431.74, J=17987.39
[189] A="Deaths" | B="Low SDI" | C="Both" | D="70 to 74" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=36204.68, I=58665.14, J=21515.68
[190] A="Deaths" | B="Low SDI" | C="Both" | D="75 to 79" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=38449.48, I=63549.48, J=23190.37
[191] A="Deaths" | B="Low SDI" | C="Both" | D="80 to 84" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=39130.41, I=63326.86, J=23017.24
[192] A="Deaths" | B="Low SDI" | C="Both" | D="85 plus" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=41633.39, I=64880.7, J=24839.91
[193] A="Deaths" | B="Low SDI" | C="Both" | D="Early Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=8133.941, I=10351.06, J=6263.63
[194] A="Deaths" | B="Low SDI" | C="Both" | D="Late Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=17651.42, I=22936.06, J=13235.45
[195] A="Deaths" | B="Low SDI" | C="Both" | D="Post Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=164229.5, I=212714.3, J=125699.7
[196] A="Deaths" | B="Low SDI" | C="Both" | D="1 to 4" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=197379.4, I=263770.9, J=143817.9
```
