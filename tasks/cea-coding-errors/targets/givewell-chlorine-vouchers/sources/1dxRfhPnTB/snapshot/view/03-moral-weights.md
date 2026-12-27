# Moral weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Moral weights" | B="GiveWell 2020"
[3] A="Value assigned to averting the death of an individual under 5 (Kenya)" [note]
    B  =B19   <- as written in B3  fmt 0
        values: B=107.9874399
[4] A="Value assigned to averting the death of an individual under 5 (Uganda)" [note]
    B  =B27   <- as written in B4  fmt 0
        values: B=111.4184423
[5] A="Value assigned to averting the death of an individual under 5 (Malawi)" [note]
    B  =B35   <- as written in B5  fmt 0
        values: B=112.9244859
[6] A="Value assigned to averting the death of an individual 5 or older (malaria reference)" [note]
    B  entered values: B=83.1  fmt 0
[7] A="Value assigned to averting the death of an individual 5 or older (Kenya)" [note]
    B  =B43   <- as written in B7  fmt 0
        values: B=68.40005376
[8] A="Value assigned to averting the death of an individual 5 or older (Uganda)" [note]
    B  =B51   <- as written in B8  fmt 0
        values: B=70.6723783
[9] A="Value assigned to averting the death of an individual 5 or older (Malawi)" [note]
    B  =B59   <- as written in B9  fmt 0
        values: B=66.07771501
[10] A="Value assigned to averting the death of an individual 5 or older (Sub-Saharan Africa)" [note]
    B  =B67   <- as written in B10  fmt 0
        values: B=67.7720015
[11] A="Value of averting one year of life lost to disease/disability (YLD)" [note]
    B  entered values: B=2.3  fmt 0.0
[13] A="Kenya under 5"
[14] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[15] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[17] A="% in each age bracket"
    D  =$H146/sum($H$146:$H$149)   <- as written in D17  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.06895421041
    E  =$H147/sum($H$146:$H$149)   <- as written in E17  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.09503949095
    F  =$H148/sum($H$146:$H$149)   <- as written in F17  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.4598334907
    G  =$H149/sum($H$146:$H$149)   <- as written in G17  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.3761728079
[19] A="Value of preventing death"
    B  =SUMPRODUCT(C15:X15,C17:X17)   <- as written in B19  fmt #,##0
        values: B=107.9874399
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[21] A="Uganda under 5"
[22] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[23] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[25] A="% in each age bracket"
    D  =$H142/sum($H$142:$H$145)   <- as written in D25  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.03158763346
    E  =$H143/sum($H$142:$H$145)   <- as written in E25  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.05441371806
    F  =$H144/sum($H$142:$H$145)   <- as written in F25  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.457604172
    G  =$H145/sum($H$142:$H$145)   <- as written in G25  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.4563944765
[27] A="Value of preventing death"
    B  =SUMPRODUCT(C23:X23,C25:X25)   <- as written in B27  fmt #,##0
        values: B=111.4184423
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[29] A="Malawi under 5"
[30] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[31] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[33] A="% in each age bracket"
    D  =$H154/sum($H$154:$H$157)   <- as written in D33  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.02134948439
    E  =$H155/sum($H$154:$H$157)   <- as written in E33  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.04160428799
    F  =$H156/sum($H$154:$H$157)   <- as written in F33  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.4384164684
    G  =$H157/sum($H$154:$H$157)   <- as written in G33  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.4986297593
[35] A="Value of preventing death"
    B  =SUMPRODUCT(C31:X31,C33:X33)   <- as written in B35  fmt #,##0
        values: B=112.9244859
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[37] A="Kenya over 5"
[38] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[39] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[41] A="% in each age bracket"
    H  =$H108/SUM($H$108:$H$124)   <- as written in H41  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.09145176114
    I  =$H109/SUM($H$108:$H$124)   <- as written in I41  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.05724747796
    J  =$H110/SUM($H$108:$H$124)   <- as written in J41  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.06169103782
    K  =$H111/SUM($H$108:$H$124)   <- as written in K41  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.05197942092
    L  =$H112/SUM($H$108:$H$124)   <- as written in L41  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.04019978978
    M  =$H113/SUM($H$108:$H$124)   <- as written in M41  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.03730391158
    N  =$H114/SUM($H$108:$H$124)   <- as written in N41  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.03748868404
    O  =$H115/SUM($H$108:$H$124)   <- as written in O41  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.03843948807
    P  =$H116/SUM($H$108:$H$124)   <- as written in P41  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.04192458184
    Q  =$H117/SUM($H$108:$H$124)   <- as written in Q41  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.04536601324
    R  =$H118/SUM($H$108:$H$124)   <- as written in R41  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.05404625
    S  =$H119/SUM($H$108:$H$124)   <- as written in S41  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.07441503385
    T  =$H120/SUM($H$108:$H$124)   <- as written in T41  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.07495247207
    U  =$H121/SUM($H$108:$H$124)   <- as written in U41  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.07713444329
    V  =$H122/SUM($H$108:$H$124)   <- as written in V41  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.07483791873
    W  =$H123/SUM($H$108:$H$124)   <- as written in W41  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.06438659299
    X  =$H124/SUM($H$108:$H$124)   <- as written in X41  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.07713512269
[43] A="Value of preventing death"
    B  =SUMPRODUCT(C39:X39,C41:X41)   <- as written in B43  fmt #,##0
        values: B=68.40005376
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[45] A="Uganda over 5"
[46] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[47] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[49] A="% in each age bracket"
    H  =$H91/SUM($H$91:$H$107)   <- as written in H49  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.1117946219
    I  =$H92/SUM($H$91:$H$107)   <- as written in I49  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.06016085572
    J  =$H93/SUM($H$91:$H$107)   <- as written in J49  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.06213842288
    K  =$H94/SUM($H$91:$H$107)   <- as written in K49  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.05418792928
    L  =$H95/SUM($H$91:$H$107)   <- as written in L49  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.04259509372
    M  =$H96/SUM($H$91:$H$107)   <- as written in M49  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.0380923329
    N  =$H97/SUM($H$91:$H$107)   <- as written in N49  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.03520624591
    O  =$H98/SUM($H$91:$H$107)   <- as written in O49  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.03710857565
    P  =$H99/SUM($H$91:$H$107)   <- as written in P49  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.04068586173
    Q  =$H100/SUM($H$91:$H$107)   <- as written in Q49  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.04371491987
    R  =$H101/SUM($H$91:$H$107)   <- as written in R49  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.05015718521
    S  =$H102/SUM($H$91:$H$107)   <- as written in S49  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.06428447949
    T  =$H103/SUM($H$91:$H$107)   <- as written in T49  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.06485639275
    U  =$H104/SUM($H$91:$H$107)   <- as written in U49  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.06965287165
    V  =$H105/SUM($H$91:$H$107)   <- as written in V49  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.07578220143
    W  =$H106/SUM($H$91:$H$107)   <- as written in W49  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.06942645769
    X  =$H107/SUM($H$91:$H$107)   <- as written in X49  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.08015555216
[51] A="Value of preventing death"
    B  =SUMPRODUCT(C47:X47,C49:X49)   <- as written in B51  fmt #,##0
        values: B=70.6723783
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[53] A="Malawi over 5"
[54] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[55] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[57] A="% in each age bracket"
    H  =$H125/SUM($H$125:$H$141)   <- as written in H57  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.09093610513
    I  =$H126/SUM($H$125:$H$141)   <- as written in I57  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.04444264488
    J  =$H127/SUM($H$125:$H$141)   <- as written in J57  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.05398355778
    K  =$H128/SUM($H$125:$H$141)   <- as written in K57  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.05002952419
    L  =$H129/SUM($H$125:$H$141)   <- as written in L57  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.04070897832
    M  =$H130/SUM($H$125:$H$141)   <- as written in M57  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.04010152123
    N  =$H131/SUM($H$125:$H$141)   <- as written in N57  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.03907847571
    O  =$H132/SUM($H$125:$H$141)   <- as written in O57  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.04041631765
    P  =$H133/SUM($H$125:$H$141)   <- as written in P57  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.0427977788
    Q  =$H134/SUM($H$125:$H$141)   <- as written in Q57  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.04200567289
    R  =$H135/SUM($H$125:$H$141)   <- as written in R57  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.04831219302
    S  =$H136/SUM($H$125:$H$141)   <- as written in S57  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.07236098252
    T  =$H137/SUM($H$125:$H$141)   <- as written in T57  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.08182584898
    U  =$H138/SUM($H$125:$H$141)   <- as written in U57  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.082401855
    V  =$H139/SUM($H$125:$H$141)   <- as written in V57  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.07854821337
    W  =$H140/SUM($H$125:$H$141)   <- as written in W57  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.06707821275
    X  =$H141/SUM($H$125:$H$141)   <- as written in X57  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.0849721178
[59] A="Value of preventing death"
    B  =SUMPRODUCT(C55:X55,C57:X57)   <- as written in B59  fmt #,##0
        values: B=66.07771501
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[61] A="Sub-Saharan Africa over 5"
[62] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[63] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[65] A="% in each age bracket"
    H  =$H74/SUM($H$74:$H$90)   <- as written in H65  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.1162539345
    I  =$H75/SUM($H$74:$H$90)   <- as written in I65  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.05201603377
    J  =$H76/SUM($H$74:$H$90)   <- as written in J65  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.04381356078
    K  =$H77/SUM($H$74:$H$90)   <- as written in K65  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.0409011031
    L  =$H78/SUM($H$74:$H$90)   <- as written in L65  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.0369371751
    M  =$H79/SUM($H$74:$H$90)   <- as written in M65  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.03661420045
    N  =$H80/SUM($H$74:$H$90)   <- as written in N65  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.03754598088
    O  =$H81/SUM($H$74:$H$90)   <- as written in O65  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.04064939837
    P  =$H82/SUM($H$74:$H$90)   <- as written in P65  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.04478841257
    Q  =$H83/SUM($H$74:$H$90)   <- as written in Q65  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.04993439235
    R  =$H84/SUM($H$74:$H$90)   <- as written in R65  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.0584242032
    S  =$H85/SUM($H$74:$H$90)   <- as written in S65  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.07126602046
    T  =$H86/SUM($H$74:$H$90)   <- as written in T65  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.07080150681
    U  =$H87/SUM($H$74:$H$90)   <- as written in U65  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.0719933467
    V  =$H88/SUM($H$74:$H$90)   <- as written in V65  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.07757667537
    W  =$H89/SUM($H$74:$H$90)   <- as written in W65  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.0702178495
    X  =$H90/SUM($H$74:$H$90)   <- as written in X65  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.0802662061
[67] A="Value of preventing death"
    B  =SUMPRODUCT(C63:X63,C65:X65)   <- as written in B67  fmt #,##0
        values: B=67.7720015
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[71] A="GBD data" [note]
[73] A="measure" | B="location" | C="sex" | D="age" | E="cause" | F="metric" | G="year" | H="val" | I="upper" | J="lower"
[74] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="5 to 9" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=31711.74, I=44172.62, J=22845.46
[75] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="10 to 14" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=14188.93, I=19769.38, J=10036.62
[76] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="15 to 19" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=11951.46, I=17858.92, J=8026.263
[77] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="20 to 24" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=11157, I=16946.38, J=7211.808
[78] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="25 to 29" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=10075.72, I=15604.45, J=6465.784
[79] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="30 to 34" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=9987.619, I=15836.47, J=6419.897
[80] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="35 to 39" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=10241.79, I=16103.97, J=6587.959
[81] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="40 to 44" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=11088.34, I=17905.91, J=7032.376
[82] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="45 to 49" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=12217.38, I=19575.53, J=7793.059
[83] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="50 to 54" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=13621.1, I=22430.69, J=8409.627
[84] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="55 to 59" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=15936.95, I=25911.77, J=9942.258
[85] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="60 to 64" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=19439.94, I=30982.75, J=11913.31
[86] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="65 to 69" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=19313.23, I=31844.76, J=11630.48
[87] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="70 to 74" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=19638.34, I=32337.9, J=11666.37
[88] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="75 to 79" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=21161.36, I=35454.73, J=12233.08
[89] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="80 to 84" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=19154.02, I=32270.26, J=11094.15
[90] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="85 plus" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=21895.01, I=38390.7, J=12791.87
[91] A="Deaths" | B="Uganda" | C="Both" | D="5 to 9" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=780.6872, I=1372.728, J=421.7773
[92] A="Deaths" | B="Uganda" | C="Both" | D="10 to 14" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=420.1169, I=690.1588, J=233.7401
[93] A="Deaths" | B="Uganda" | C="Both" | D="15 to 19" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=433.9267, I=763.6959, J=224.6774
[94] A="Deaths" | B="Uganda" | C="Both" | D="20 to 24" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=378.4066, I=746.4625, J=178.392
[95] A="Deaths" | B="Uganda" | C="Both" | D="25 to 29" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=297.4512, I=534.3811, J=139.5141
[96] A="Deaths" | B="Uganda" | C="Both" | D="30 to 34" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=266.0074, I=485.5955, J=124.2225
[97] A="Deaths" | B="Uganda" | C="Both" | D="35 to 39" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=245.8532, I=454.4765, J=112.9999
[98] A="Deaths" | B="Uganda" | C="Both" | D="40 to 44" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=259.1376, I=482.479, J=110.8677
[99] A="Deaths" | B="Uganda" | C="Both" | D="45 to 49" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=284.1186, I=523.8817, J=123.5307
[100] A="Deaths" | B="Uganda" | C="Both" | D="50 to 54" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=305.2712, I=555.7323, J=134.6674
[101] A="Deaths" | B="Uganda" | C="Both" | D="55 to 59" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=350.259, I=625.2253, J=161.6615
[102] A="Deaths" | B="Uganda" | C="Both" | D="60 to 64" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=448.9131, I=824.8917, J=204.4079
[103] A="Deaths" | B="Uganda" | C="Both" | D="65 to 69" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=452.9069, I=821.789, J=206.8778
[104] A="Deaths" | B="Uganda" | C="Both" | D="70 to 74" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=486.4018, I=882.2831, J=222.0346
[105] A="Deaths" | B="Uganda" | C="Both" | D="75 to 79" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=529.2043, I=1010.668, J=250.993
[106] A="Deaths" | B="Uganda" | C="Both" | D="80 to 84" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=484.8207, I=918.9482, J=232.909
[107] A="Deaths" | B="Uganda" | C="Both" | D="85 plus" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=559.7444, I=1166.957, J=250.344
[108] A="Deaths" | B="Kenya" | C="Both" | D="5 to 9" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=1211.471, I=1721.13, J=852.4953
[109] A="Deaths" | B="Kenya" | C="Both" | D="10 to 14" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=758.3633, I=1099.768, J=511.0669
[110] A="Deaths" | B="Kenya" | C="Both" | D="15 to 19" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=817.2276, I=1252.097, J=518.6371
[111] A="Deaths" | B="Kenya" | C="Both" | D="20 to 24" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=688.5768, I=1098.855, J=437.7363
[112] A="Deaths" | B="Kenya" | C="Both" | D="25 to 29" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=532.5308, I=841.9466, J=334.7631
[113] A="Deaths" | B="Kenya" | C="Both" | D="30 to 34" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=494.1688, I=788.8952, J=314.3372
[114] A="Deaths" | B="Kenya" | C="Both" | D="35 to 39" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=496.6165, I=820.0051, J=312.4588
[115] A="Deaths" | B="Kenya" | C="Both" | D="40 to 44" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=509.2119, I=876.0441, J=312.0849
[116] A="Deaths" | B="Kenya" | C="Both" | D="45 to 49" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=555.3793, I=982.5313, J=327.7457
[117] A="Deaths" | B="Kenya" | C="Both" | D="50 to 54" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=600.9683, I=1091.831, J=339.9703
[118] A="Deaths" | B="Kenya" | C="Both" | D="55 to 59" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=715.9563, I=1285.669, J=403.4205
[119] A="Deaths" | B="Kenya" | C="Both" | D="60 to 64" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=985.7837, I=1754.217, J=517.7824
[120] A="Deaths" | B="Kenya" | C="Both" | D="65 to 69" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=992.9032, I=1787.687, J=502.8543
[121] A="Deaths" | B="Kenya" | C="Both" | D="70 to 74" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=1021.808, I=1783.861, J=493.302
[122] A="Deaths" | B="Kenya" | C="Both" | D="75 to 79" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=991.3857, I=1680.864, J=484.5635
[123] A="Deaths" | B="Kenya" | C="Both" | D="80 to 84" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=852.9359, I=1471.556, J=427.6247
[124] A="Deaths" | B="Kenya" | C="Both" | D="85 plus" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=1021.817, I=1833.761, J=530.1551
[125] A="Deaths" | B="Malawi" | C="Both" | D="5 to 9" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=477.3622, I=816.2582, J=276.3716
[126] A="Deaths" | B="Malawi" | C="Both" | D="10 to 14" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=233.2983, I=382.1484, J=135.6561
[127] A="Deaths" | B="Malawi" | C="Both" | D="15 to 19" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=283.3826, I=487.8986, J=152.9403
[128] A="Deaths" | B="Malawi" | C="Both" | D="20 to 24" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=262.6262, I=472.7968, J=138.6381
[129] A="Deaths" | B="Malawi" | C="Both" | D="25 to 29" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=213.6987, I=366.3898, J=114.2085
[130] A="Deaths" | B="Malawi" | C="Both" | D="30 to 34" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=210.5099, I=357.7727, J=112.8233
[131] A="Deaths" | B="Malawi" | C="Both" | D="35 to 39" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=205.1395, I=360.6593, J=111.2683
[132] A="Deaths" | B="Malawi" | C="Both" | D="40 to 44" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=212.1624, I=381.562, J=106.9842
[133] A="Deaths" | B="Malawi" | C="Both" | D="45 to 49" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=224.6637, I=395.841, J=117.7612
[134] A="Deaths" | B="Malawi" | C="Both" | D="50 to 54" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=220.5056, I=389.2317, J=114.696
[135] A="Deaths" | B="Malawi" | C="Both" | D="55 to 59" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=253.6112, I=440.7194, J=132.6534
[136] A="Deaths" | B="Malawi" | C="Both" | D="60 to 64" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=379.8535, I=636.8218, J=200.0799
[137] A="Deaths" | B="Malawi" | C="Both" | D="65 to 69" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=429.5386, I=738.9769, J=225.9602
[138] A="Deaths" | B="Malawi" | C="Both" | D="70 to 74" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=432.5623, I=704.9248, J=233.8974
[139] A="Deaths" | B="Malawi" | C="Both" | D="75 to 79" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=412.3329, I=704.0689, J=216.4557
[140] A="Deaths" | B="Malawi" | C="Both" | D="80 to 84" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=352.122, I=611.4111, J=181.9131
[141] A="Deaths" | B="Malawi" | C="Both" | D="85 plus" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=446.0547, I=818.9077, J=229.657
[142] A="Deaths" | B="Uganda" | C="Both" | D="Early Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=149.9941463, I=324.1622862, J=59.01805376
[143] A="Deaths" | B="Uganda" | C="Both" | D="Late Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=258.3840033, I=604.4135699, J=85.95106763
[144] A="Deaths" | B="Uganda" | C="Both" | D="Post Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=2172.937305, I=4044.598363, J=902.8824446
[145] A="Deaths" | B="Uganda" | C="Both" | D="1 to 4" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=2167.193056, I=4005.703162, J=996.9093509
[146] A="Deaths" | B="Kenya" | C="Both" | D="Early Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=637.9846233, I=963.2247227, J=347.9167142
[147] A="Deaths" | B="Kenya" | C="Both" | D="Late Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=879.3333064, I=1264.183742, J=505.1790467
[148] A="Deaths" | B="Kenya" | C="Both" | D="Post Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=4254.514621, I=5980.468029, J=2821.291949
[149] A="Deaths" | B="Kenya" | C="Both" | D="1 to 4" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=3480.461392, I=4779.22137, J=2375.539858
[150] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="Early Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=7777.223996, I=9875.909912, J=6041.766913
[151] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="Late Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=17471.59065, I=22906.32929, J=12693.74593
[152] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="Post Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=176793.2139, I=230756.0685, J=135270.2771
[153] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="1 to 4" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=208102.6995, I=282809.2695, J=147486.6946
[154] A="Deaths" | B="Malawi" | C="Both" | D="Early Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=69.87584405, I=121.5446725, J=35.65575758
[155] A="Deaths" | B="Malawi" | C="Both" | D="Late Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=136.1688501, I=255.1241629, J=65.32491605
[156] A="Deaths" | B="Malawi" | C="Both" | D="Post Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=1434.916189, I=2376.83122, J=767.8501066
[157] A="Deaths" | B="Malawi" | C="Both" | D="1 to 4" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=1631.991418, I=2670.503491, J=935.9762792
```
