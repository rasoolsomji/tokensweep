# Moral weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Moral weights"
[3] A="GiveDirectly"
    B  =IMPORTRANGE("docs.google.com/spreadsheets/d/18ROI6dRdKsNfXg5gIyBa1_7eYOjowfbw5n65zkrLnvc/edit","GiveDirectly!B87")   <- Google-only formula recovered from the export wrapper, as in B3; the stored result is all the export keeps  fmt #,##0.00000
        values: B=0.00335453394
[5] A="Value assigned to averting the death of an individual under 5 (Low SDI countries)" [note]
    B  =B22   <- as written in B5  fmt #,##0.0
        values: B=111.501298
[6] A="Value assigned to averting the death of an individual under 5 (Mali)" [note]
    B  =B27   <- as written in B6  fmt #,##0.0
        values: B=113.5648682
[7] A="Value assigned to averting the death of an individual under 5 (Burkina Faso)" [note]
    B  =B32   <- as written in B7  fmt #,##0.0
        values: B=112.7637347
[8] A="Value assigned to averting the death of an individual under 5 (Cote d'Ivoire)" [note]
    B  =B37   <- as written in B8  fmt #,##0.0
        values: B=112.4491271
[9] A="Value assigned to averting the death of an individual aged 5 - 14 (Mali)"
    B  =SUMPRODUCT(H46:I46, (H48:I48))   <- as written in B9  fmt #,##0.0
        values: B=133.9519972
[10] A="Value assigned to averting the death of an individual aged 5 - 14 (Burkina Faso)"
    B  =SUMPRODUCT(H52:I52, (H54:I54))   <- as written in B10  fmt #,##0.0
        values: B=133.9434927
[11] A="Value assigned to averting the death of an individual aged 5 - 14 (Cote d'Ivoire)"
    B  =SUMPRODUCT(H58:I58, (H60:I60))   <- as written in B11  fmt #,##0.0
        values: B=133.9546726
[12] A="Value assigned to averting the death of an individual 5 or older (Low SDI countries)" [note]
    B  =B43   <- as written in B12  fmt #,##0.0
        values: B=57.38869996
[13] A="Value assigned to averting the death of an individual 5 or older (Mali)" [note]
    B  =B49   <- as written in B13  fmt #,##0.0
        values: B=73.01882853
[14] A="Value assigned to averting the death of an individual 5 or older (Burkina Faso)" [note]
    B  =B55   <- as written in B14  fmt #,##0.0
        values: B=70.46051988
[15] A="Value assigned to averting the death of an individual 5 or older (Cote d'Ivoire)" [note]
    B  =B61   <- as written in B15  fmt #,##0.0
        values: B=75.71554231
[16] A="Value of averting one year of life lost to disease/disability (YLD)" [note]
    B  entered values: B=2.3  fmt #,##0.0
[18] A="Under-five mortality"
[19] A="Low SDI countries" | C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[20] A="Moral weight"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[21] A="% in each age bracket"
    D  =J67/sum(J67:J70)   <- as written in D21  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.02279714075
    E  =J68/sum(J67:J70)   <- as written in E21  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.03222460414
    F  =J69/sum(J67:J70)   <- as written in F21  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.5046336064
    G  =J70/sum(J67:J70)   <- as written in G21  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.4403446487
[22] A="Value assigned to averting the death of an individual under 5"
    B  =SUMPRODUCT(C20:X20,C21:X21)   <- as written in B22  fmt #,##0.0
        values: B=111.501298
[24] A="Mali" | C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[25] A="Moral weight"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[26] A="% in each age bracket"
    D  =J92/sum(J92:J95)   <- as written in D26  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.01800550997
    E  =J93/sum(J92:J95)   <- as written in E26  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.01913482988
    F  =J94/sum(J92:J95)   <- as written in F26  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.4559894859
    G  =J95/sum(J92:J95)   <- as written in G26  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.5068701743
[27] A="Value assigned to averting the death of an individual under 5"
    B  =SUMPRODUCT(C25:X25,C26:X26)   <- as written in B27  fmt #,##0.0
        values: B=113.5648682
[29] A="Burkina Faso" | C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[30] A="Moral weight"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[31] A="% in each age bracket"
    D  =J117/sum(J117:J120)   <- as written in D31  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.01429116154
    E  =J118/sum(J117:J120)   <- as written in E31  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.02577101055
    F  =J119/sum(J117:J120)   <- as written in F31  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.4815316636
    G  =J120/sum(J117:J120)   <- as written in G31  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.4784061643
[32] A="Value assigned to averting the death of an individual under 5"
    B  =SUMPRODUCT(C30:X30,C31:X31)   <- as written in B32  fmt #,##0.0
        values: B=112.7637347
[34] A="Cote d'Ivoire" | C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[35] A="Moral weight"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[36] A="% in each age bracket"
    D  =J142/sum(J142:J145)   <- as written in D36  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.0184034631
    E  =J143/sum(J142:J145)   <- as written in E36  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.02583123005
    F  =J144/sum(J142:J145)   <- as written in F36  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.4865062012
    G  =J145/sum(J142:J145)   <- as written in G36  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.4692591057
[37] A="Value assigned to averting the death of an individual under 5"
    B  =SUMPRODUCT(C35:X35,C36:X36)   <- as written in B37  fmt #,##0.0
        values: B=112.4491271
[39] A="Over-five mortality"
[40] A="Low SDI countries" | C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[41] A="Moral weight"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[42] A="% in each age bracket"
    H  =J72/sum(J72:J88)   <- as written in H42  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.08479865457
    I  =J73/sum(J72:J88)   <- as written in I42  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.04452419031
    J  =J74/sum(J72:J88)   <- as written in J42  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.03817362146
    K  =J75/sum(J72:J88)   <- as written in K42  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.03484118038
    L  =J76/sum(J72:J88)   <- as written in L42  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.03051376726
    M  =J77/sum(J72:J88)   <- as written in M42  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.02811135884
    N  =J78/sum(J72:J88)   <- as written in N42  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.0284776459
    O  =J79/sum(J72:J88)   <- as written in O42  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.02916289371
    P  =J80/sum(J72:J88)   <- as written in P42  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.03219017344
    Q  =J81/sum(J72:J88)   <- as written in Q42  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.03908353642
    R  =J82/sum(J72:J88)   <- as written in R42  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.04965386549
    S  =J83/sum(J72:J88)   <- as written in S42  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.06598953617
    T  =J84/sum(J72:J88)   <- as written in T42  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.08009692287
    U  =J85/sum(J72:J88)   <- as written in U42  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.1083067037
    V  =J86/sum(J72:J88)   <- as written in V42  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.1048052405
    W  =J87/sum(J72:J88)   <- as written in W42  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.09825800116
    X  =J88/sum(J72:J88)   <- as written in X42  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.1030127078
[43] A="Value assigned to averting the death of an individual over 5"
    B  =SUMPRODUCT(C41:X41,C42:X42)   <- as written in B43  fmt #,##0.0
        values: B=57.38869996
[45] A="Mali" | C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[46] A="Moral weight"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[47] A="% in each age bracket"
    H  =J97/sum(J97:J113)   <- as written in H47  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.1569220125
    I  =J98/sum(J97:J113)   <- as written in I47  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.06409562009
    J  =J99/sum(J97:J113)   <- as written in J47  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.04462748962
    K  =J100/sum(J97:J113)   <- as written in K47  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.04210949166
    L  =J101/sum(J97:J113)   <- as written in L47  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.03974577289
    M  =J102/sum(J97:J113)   <- as written in M47  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.03401995317
    N  =J103/sum(J97:J113)   <- as written in N47  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.03372829543
    O  =J104/sum(J97:J113)   <- as written in O47  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.03431928374
    P  =J105/sum(J97:J113)   <- as written in P47  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.03877670475
    Q  =J106/sum(J97:J113)   <- as written in Q47  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.04540320065
    R  =J107/sum(J97:J113)   <- as written in R47  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.05838656861
    S  =J108/sum(J97:J113)   <- as written in S47  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.06927967462
    T  =J109/sum(J97:J113)   <- as written in T47  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.07011955185
    U  =J110/sum(J97:J113)   <- as written in U47  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.08016251234
    V  =J111/sum(J97:J113)   <- as written in V47  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.07542073268
    W  =J112/sum(J97:J113)   <- as written in W47  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.06089038155
    X  =J113/sum(J97:J113)   <- as written in X47  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.05199275382
[48] A="% in each age bracket (5 - 14 year olds only)"
    H  =SUM(H47/(H47+I47))   <- as written in H48  (pattern 1 of 2 in this row)  fmt 0.00%
        values: H=0.7099977077
    I  =SUM(I47/(H47+I47))   <- as written in I48  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.2900022923
[49] A="Value assigned to averting the death of an individual over 5"
    B  =SUMPRODUCT(C46:X46,C47:X47)   <- as written in B49  fmt #,##0.0
        values: B=73.01882853
[51] A="Burkina Faso" | C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[52] A="Moral weight"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[53] A="% in each age bracket"
    H  =J122/sum(J122:J138)   <- as written in H53  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.1580680781
    I  =J123/sum(J122:J138)   <- as written in I53  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.06680843692
    J  =J124/sum(J122:J138)   <- as written in J53  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.03990893002
    K  =J125/sum(J122:J138)   <- as written in K53  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.03423856946
    L  =J126/sum(J122:J138)   <- as written in L53  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.03348381942
    M  =J127/sum(J122:J138)   <- as written in M53  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.03320700693
    N  =J128/sum(J122:J138)   <- as written in N53  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.03532628796
    O  =J129/sum(J122:J138)   <- as written in O53  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.03363282779
    P  =J130/sum(J122:J138)   <- as written in P53  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.03498123007
    Q  =J131/sum(J122:J138)   <- as written in Q53  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.04062855569
    R  =J132/sum(J122:J138)   <- as written in R53  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.05181431625
    S  =J133/sum(J122:J138)   <- as written in S53  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.06182937413
    T  =J134/sum(J122:J138)   <- as written in T53  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.06586624815
    U  =J135/sum(J122:J138)   <- as written in U53  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.07631633037
    V  =J136/sum(J122:J138)   <- as written in V53  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.08693061276
    W  =J137/sum(J122:J138)   <- as written in W53  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.06804169595
    X  =J138/sum(J122:J138)   <- as written in X53  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.07891767998
[54] A="% in each age bracket (5 - 14 year olds only)"
    H  =SUM(H53/(H53+I53))   <- as written in H54  (pattern 1 of 2 in this row)  fmt 0.00%
        values: H=0.7029105645
    I  =SUM(I53/(H53+I53))   <- as written in I54  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.2970894355
[55] A="Value assigned to averting the death of an individual over 5"
    B  =SUMPRODUCT(C52:X52,C53:X53)   <- as written in B55  fmt #,##0.0
        values: B=70.46051988
[57] A="Cote d'Ivoire" | C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[58] A="Moral weight"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[59] A="% in each age bracket"
    H  =J147/sum(J147:J163)   <- as written in H59  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.1600209421
    I  =J148/sum(J147:J163)   <- as written in I59  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.06465588289
    J  =J149/sum(J147:J163)   <- as written in J59  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.04082778265
    K  =J150/sum(J147:J163)   <- as written in K59  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.03961423176
    L  =J151/sum(J147:J163)   <- as written in L59  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.04114661527
    M  =J152/sum(J147:J163)   <- as written in M59  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.04220341965
    N  =J153/sum(J147:J163)   <- as written in N59  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.04586918019
    O  =J154/sum(J147:J163)   <- as written in O59  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.04579571734
    P  =J155/sum(J147:J163)   <- as written in P59  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.04581351514
    Q  =J156/sum(J147:J163)   <- as written in Q59  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.04869613148
    R  =J157/sum(J147:J163)   <- as written in R59  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.05760297176
    S  =J158/sum(J147:J163)   <- as written in S59  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.06506140423
    T  =J159/sum(J147:J163)   <- as written in T59  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.06158509889
    U  =J160/sum(J147:J163)   <- as written in U59  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.06526499846
    V  =J161/sum(J147:J163)   <- as written in V59  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.06357844725
    W  =J162/sum(J147:J163)   <- as written in W59  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.05051002196
    X  =J163/sum(J147:J163)   <- as written in X59  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.06175363896
[60] A="% in each age bracket (5 - 14 year olds only)"
    H  =SUM(H59/(H59+I59))   <- as written in H60  (pattern 1 of 2 in this row)  fmt 0.00%
        values: H=0.7122271828
    I  =SUM(I59/(H59+I59))   <- as written in I60  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.2877728172
[61] A="Value assigned to averting the death of an individual under 5"
    B  =SUMPRODUCT(C58:X58,C59:X59)   <- as written in B61  fmt #,##0.0
        values: B=75.71554231
[64] A="GBD data for mortality from enteric infections"
[65] A="Low SDI countries" | C="Age" | D="Measure" | E="Unit" | F="Forecast Scenario" | G="Value (2021)" | H="Lower (2021)" | I="Upper (2021)" | J="Value (2022)" | K="Lower (2022)" | L="Upper (2022)"
[66] A="Under-five mortality"
[67] C="0 to 6 days (early neonatal)" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=6049.611628, H=4281.94222, I=8631.883219, J=5752.074586, K=4028.412586, L=8290.410374  fmt #,##0.0
[68] C="7 to 27 days (late neonatal)" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=8350.692934, H=6108.444774, I=11401.75763, J=8130.770808, K=5848.678859, L=11197.3007  fmt #,##0.0
[69] C="28 to 364 days (post neonatal)" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=130431.5701, H=94711.20923, I=174234.1504, J=127326.9387, K=92231.03008, L=169104.7013  fmt #,##0.0
[70] C="1 to 4" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=121979.9908, H=80463.03984, I=172952.4465, J=111105.8308, K=70787.39429, L=158556.604  fmt #,##0.0
[72] A="Over-five mortality" | C="5 to 9" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=23587.68744, H=16202.19805, I=32916.40132, J=23844.996, K=16078.16453, L=33193.44961  fmt #,##0.0
[73] C="10 to 14" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=12454.49226, H=8679.038093, I=17544.20756, J=12519.99982, K=8657.822915, L=17593.28382  fmt #,##0.0
[74] C="15 to 19" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=10773.798, H=7039.605009, I=16041.60698, J=10734.24874, K=6901.23654, L=16119.54957  fmt #,##0.0
[75] C="20 to 24" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=9585.133234, H=5998.862233, I=14724.62505, J=9797.181465, K=6148.095995, L=15128.35805  fmt #,##0.0
[76] C="25 to 29" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=8382.309791, H=5298.386013, I=13209.75802, J=8580.332577, K=5328.468899, L=13691.39818  fmt #,##0.0
[77] C="30 to 34" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=7917.213143, H=4884.692407, I=12629.12886, J=7904.786255, K=4770.746719, L=12518.29667  fmt #,##0.0
[78] C="35 to 39" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=7975.095679, H=4653.877672, I=13015.42424, J=8007.78451, K=4557.701862, L=13066.0343  fmt #,##0.0
[79] C="40 to 44" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=8215.068212, H=4831.582207, I=13384.95857, J=8200.473078, K=4720.467552, L=13349.89394  fmt #,##0.0
[80] C="45 to 49" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=8990.87035, H=5239.151448, I=15169.58886, J=9051.730371, K=5194.632247, L=15512.73599  fmt #,##0.0
[81] C="50 to 54" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=10911.28103, H=6240.581155, I=18739.35134, J=10990.11269, K=6243.214024, L=18340.75359  fmt #,##0.0
[82] C="55 to 59" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=14016.5906, H=8265.432118, I=22991.43189, J=13962.44115, K=8138.307129, L=22927.62017  fmt #,##0.0
[83] C="60 to 64" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=18638.98054, H=10617.29052, I=30696.00964, J=18555.95745, K=10648.07398, L=30634.76564  fmt #,##0.0
[84] C="65 to 69" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=22775.47187, H=13152.32358, I=38225.75578, J=22522.89043, K=13046.83453, L=38597.08173  fmt #,##0.0
[85] C="70 to 74" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=30871.84807, H=17320.05146, I=52345.21081, J=30455.3525, K=17158.16895, L=52514.39179  fmt #,##0.0
[86] C="75 to 79" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=29411.14861, H=17585.63377, I=48619.20428, J=29470.75698, K=17564.20193, L=49742.31106  fmt #,##0.0
[87] C="80 to 84" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=27778.05344, H=16585.62893, I=46050.61479, J=27629.70305, K=16496.93601, L=46444.96222  fmt #,##0.0
[88] C="85 plus" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=28458.13853, H=17246.7861, I=46317.00888, J=28966.70494, K=17722.74448, L=47997.36622  fmt #,##0.0
[90] A="Mali" | C="Age" | D="Measure" | E="Unit" | F="Forecast Scenario" | G="Value (2021)" | H="Lower (2021)" | I="Upper (2021)" | J="Value (2022)" | K="Lower (2022)" | L="Upper (2022)"
[91] A="Under-five mortality"
[92] C="0 to 6 days (early neonatal)" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=123.8037413, H=69.82265466, I=201.6413051, J=120.7567673, K=69.07808515, L=198.6923689  fmt #,##0.0
[93] C="7 to 27 days (late neonatal)" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=130.0849443, H=78.61701628, I=200.2521572, J=128.3307278, K=77.40214742, L=195.8266464  fmt #,##0.0
[94] C="28 to 364 days (post neonatal)" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=3076.497034, H=2008.931103, I=4393.214754, J=3058.164769, K=1981.64171, L=4403.084318  fmt #,##0.0
[95] C="1 to 4" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=3385.776693, H=1969.541132, I=5373.895437, J=3399.40406, K=1920.799476, L=5473.184737  fmt #,##0.0
[97] A="Over-five mortality" | C="5 to 9" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=974.0907033, H=579.5227882, I=1468.354379, J=1009.87234, K=610.2677786, L=1525.791458  fmt #,##0.0
[98] C="10 to 14" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=402.0342959, H=238.4767534, I=610.4414255, J=412.4876606, K=241.8622927, L=633.4978967  fmt #,##0.0
[99] C="15 to 19" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=280.5575583, H=157.0018459, I=470.6906137, J=287.2004166, K=157.2946492, L=489.5865873  fmt #,##0.0
[100] C="20 to 24" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=262.988542, H=138.512092, I=455.4449485, J=270.995829, K=142.2825112, L=474.2406026  fmt #,##0.0
[101] C="25 to 29" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=248.7843577, H=129.0897653, I=434.6651391, J=255.7841059, K=131.6647605, L=450.3242588  fmt #,##0.0
[102] C="30 to 34" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=214.1862548, H=113.7556027, I=385.3742832, J=218.9355665, K=115.1470353, L=397.1418527  fmt #,##0.0
[103] C="35 to 39" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=213.9738462, H=109.782487, I=381.088559, J=217.0586018, K=110.1885009, L=395.2495512  fmt #,##0.0
[104] C="40 to 44" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=219.4236812, H=105.1892772, I=416.4471846, J=220.8619098, K=105.7582514, L=427.9799296  fmt #,##0.0
[105] C="45 to 49" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=247.531147, H=119.5683353, I=471.3612864, J=249.5476634, K=120.3023952, L=482.1149046  fmt #,##0.0
[106] C="50 to 54" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=291.8976473, H=137.8917583, I=570.3512881, J=292.1925085, K=138.0930066, L=575.326303  fmt #,##0.0
[107] C="55 to 59" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=375.8401815, H=172.4912254, I=752.7290542, J=375.7470333, K=170.5088135, L=744.6172867  fmt #,##0.0
[108] C="60 to 64" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=447.4036372, H=201.0890594, I=877.8691468, J=445.8496676, K=201.8844893, L=881.6138015  fmt #,##0.0
[109] C="65 to 69" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=453.1276905, H=199.8160918, I=888.1417603, J=451.2547014, K=199.1923306, L=896.7174398  fmt #,##0.0
[110] C="70 to 74" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=520.4214627, H=219.5386645, I=1038.443594, J=515.8862202, K=215.1311634, L=1033.78346  fmt #,##0.0
[111] C="75 to 79" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=487.2642327, H=202.8460442, I=967.6078251, J=485.3704752, K=199.6356721, L=961.1643065  fmt #,##0.0
[112] C="80 to 84" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=408.2668608, H=173.6785329, I=806.7904724, J=391.8603331, K=166.1035859, L=767.2892564  fmt #,##0.0
[113] C="85 plus" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=339.3299219, H=144.2301191, I=657.8552015, J=334.5996085, K=139.4518331, L=647.6648228  fmt #,##0.0
[115] A="Burkina Faso" | C="Age" | D="Measure" | E="Unit" | F="Forecast Scenario" | G="Value (2021)" | H="Lower (2021)" | I="Upper (2021)" | J="Value (2022)" | K="Lower (2022)" | L="Upper (2022)"
[116] A="Under-five mortality"
[117] C="0 to 6 days (early neonatal)" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=146.7622328, H=81.89447626, I=254.5037738, J=145.2796038, K=80.00482452, L=253.2287952  fmt #,##0.0
[118] C="7 to 27 days (late neonatal)" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=265.0001251, H=150.7694312, I=454.0826923, J=261.980259, K=147.3802811, L=455.1268712  fmt #,##0.0
[119] C="28 to 364 days (post neonatal)" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=5015.848602, H=3384.939193, I=7152.14644, J=4895.104508, K=3225.10444, L=7039.200275  fmt #,##0.0
[120] C="1 to 4" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=5036.960099, H=3181.991954, I=7650.166538, J=4863.331633, K=3046.783178, L=7456.888539  fmt #,##0.0
[122] A="Over-five mortality" | C="5 to 9" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=946.9942937, H=645.8666927, I=1320.867633, J=941.4259598, K=638.3931815, L=1315.083525  fmt #,##0.0
[123] C="10 to 14" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=398.0940239, H=255.3787641, I=582.8923101, J=397.8994215, K=257.5737555, L=582.7611483  fmt #,##0.0
[124] C="15 to 19" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=237.6041066, H=143.8317427, I=370.5166896, J=237.6906406, K=143.485598, L=372.6788072  fmt #,##0.0
[125] C="20 to 24" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=199.2296719, H=117.0260817, I=320.8908294, J=203.9189601, K=119.4106829, L=329.28682  fmt #,##0.0
[126] C="25 to 29" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=197.5208303, H=115.4676453, I=320.9361477, J=199.4238002, K=116.6119231, L=326.4074943  fmt #,##0.0
[127] C="30 to 34" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=198.3950053, H=117.9196182, I=325.4609005, J=197.7751532, K=117.8553298, L=323.0568573  fmt #,##0.0
[128] C="35 to 39" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=208.3629792, H=124.6946832, I=328.6302768, J=210.3972221, K=124.0481195, L=340.7097702  fmt #,##0.0
[129] C="40 to 44" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=195.0234759, H=114.4173983, I=317.5981086, J=200.3112681, K=116.7865687, L=326.7975548  fmt #,##0.0
[130] C="45 to 49" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=206.0399967, H=117.5612265, I=342.3048173, J=208.3421174, K=118.3749639, L=345.5031295  fmt #,##0.0
[131] C="50 to 54" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=239.9347276, H=133.8977666, I=387.2673809, J=241.9766058, K=135.4894683, L=393.4744344  fmt #,##0.0
[132] C="55 to 59" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=308.1065918, H=168.9906999, I=500.3666991, J=308.5970487, K=170.5802941, L=505.3173866  fmt #,##0.0
[133] C="60 to 64" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=366.318681, H=201.0852742, I=586.4820485, J=368.2449902, K=197.9533292, L=590.261256  fmt #,##0.0
[134] C="65 to 69" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=391.9408381, H=209.9282243, I=651.4928342, J=392.2879092, K=208.0839561, L=664.3293471  fmt #,##0.0
[135] C="70 to 74" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=467.992434, H=254.7373434, I=768.1373905, J=454.5267799, K=243.7806327, L=736.7384406  fmt #,##0.0
[136] C="75 to 79" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=511.2905371, H=288.6612611, I=846.0426711, J=517.7435983, K=289.8744889, L=861.1410766  fmt #,##0.0
[137] C="80 to 84" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=406.0545806, H=218.0778819, I=664.9886376, J=405.2444976, K=218.1906967, L=665.0844398  fmt #,##0.0
[138] C="85 plus" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=471.7663204, H=257.5510075, I=753.9647953, J=470.0199654, K=255.6093404, L=754.8405783  fmt #,##0.0
[140] A="Cote d'Ivoire" | C="Age" | D="Measure" | E="Unit" | F="Forecast Scenario" | G="Value (2021)" | H="Lower (2021)" | I="Upper (2021)" | J="Value (2022)" | K="Lower (2022)" | L="Upper (2022)"
[141] A="Under-five mortality"
[142] C="0 to 6 days (early neonatal)" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=89.52670902, H=49.75030131, I=151.1921869, J=84.63878798, K=47.20899343, L=145.8731817  fmt #,##0.0
[143] C="7 to 27 days (late neonatal)" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=126.3798569, H=70.68003445, I=232.1301905, J=118.7995972, K=66.84211441, L=219.0699387  fmt #,##0.0
[144] C="28 to 364 days (post neonatal)" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=2399.238306, H=1457.297491, I=3912.52278, J=2237.475359, K=1345.599107, L=3641.381928  fmt #,##0.0
[145] C="1 to 4" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=2309.103396, H=1318.565564, I=3689.51575, J=2158.154785, K=1236.077252, L=3494.551175  fmt #,##0.0
[146] A="Over-five mortality"
[147] C="5 to 9" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=614.8091017, H=377.5440836, I=912.5268245, J=601.1653175, K=365.2390288, L=900.730646  fmt #,##0.0
[148] C="10 to 14" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=242.6801322, H=147.8604587, I=367.0960267, J=242.8986722, K=146.6330185, L=367.6905356  fmt #,##0.0
[149] C="15 to 19" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=152.4424492, H=85.33778169, I=239.5980128, J=153.3814674, K=85.41445386, L=243.7361334  fmt #,##0.0
[150] C="20 to 24" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=147.115694, H=78.48268199, I=232.8156982, J=148.8224097, K=78.63614974, L=237.1482486  fmt #,##0.0
[151] C="25 to 29" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=155.4473436, H=85.1551569, I=250.0942184, J=154.5792551, K=84.15528063, L=250.1968234  fmt #,##0.0
[152] C="30 to 34" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=161.5647037, H=88.02329584, I=259.5457431, J=158.5494488, K=85.8928613, L=254.1954383  fmt #,##0.0
[153] C="35 to 39" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=173.5154216, H=90.92599283, I=287.7571097, J=172.3209469, K=90.28211675, L=284.9835051  fmt #,##0.0
[154] C="40 to 44" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=170.5431508, H=87.58019271, I=294.378618, J=172.0449623, K=88.46961258, L=301.636331  fmt #,##0.0
[155] C="45 to 49" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=169.1353278, H=86.45618705, I=296.497466, J=172.1118249, K=87.59068638, L=303.1038443  fmt #,##0.0
[156] C="50 to 54" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=180.6834342, H=90.92831235, I=313.8821018, J=182.9412135, K=92.30792797, L=319.8637245  fmt #,##0.0
[157] C="55 to 59" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=216.4426261, H=108.6611464, I=369.6299324, J=216.4023555, K=108.3478055, L=371.0555181  fmt #,##0.0
[158] C="60 to 64" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=242.6910491, H=123.8377127, I=414.0774085, J=244.4221313, K=123.1464171, L=422.7327205  fmt #,##0.0
[159] C="65 to 69" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=228.2693998, H=115.4162219, I=384.9993372, J=231.3623769, K=113.4801557, L=392.2050213  fmt #,##0.0
[160] C="70 to 74" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=243.6631023, H=120.4014024, I=420.6320976, J=245.1869924, K=118.8656334, L=424.9386565  fmt #,##0.0
[161] C="75 to 79" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=241.1870687, H=117.7553618, I=424.9587029, J=238.8509711, K=117.6115098, L=425.0262753  fmt #,##0.0
[162] C="80 to 84" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=191.9270623, H=95.66330491, I=335.0983962, J=189.7556219, K=95.41939231, L=332.3500635  fmt #,##0.0
[163] C="85 plus" | D="Deaths" | E="Number" | F="Past estimate"
    G:L  entered values: G=234.3163014, H=113.0759185, I=397.8807194, J=231.9955468, K=110.6576869, L=396.1823295  fmt #,##0.0
[166] A="Value assigned to averting the death of an individual under 5 (Low SDI countries)" [note]
    B  =B184   <- as written in B166  fmt 0
        values: B=113.1556534
[167] A="Value assigned to averting the death of an individual under 5 (Kenya)" [note]
    B  =B192   <- as written in B167  fmt 0
        values: B=107.9874399
[168] A="Value assigned to averting the death of an individual under 5 (Uganda)" [note]
    B  =B200   <- as written in B168  fmt 0
        values: B=111.4184423
[169] A="Value assigned to averting the death of an individual under 5 (Malawi)" [note]
    B  =B208   <- as written in B169  fmt 0
        values: B=112.9244859
[170] A="Value assigned to averting the death of an individual 5 or older (Low SDI countries)" [note]
    B  =B216   <- as written in B170  fmt 0
        values: B=59.20490102
[171] A="Value assigned to averting the death of an individual 5 or older (malaria reference)" [note]
    B  entered values: B=83.1  fmt 0
[172] A="Value assigned to averting the death of an individual 5 or older (Kenya)" [note]
    B  =B224   <- as written in B172  fmt 0
        values: B=68.40005376
[173] A="Value assigned to averting the death of an individual 5 or older (Uganda)" [note]
    B  =B232   <- as written in B173  fmt 0
        values: B=70.6723783
[174] A="Value assigned to averting the death of an individual 5 or older (Malawi)" [note]
    B  =B240   <- as written in B174  fmt 0
        values: B=66.07771501
[175] A="Value assigned to averting the death of an individual 5 or older (Sub-Saharan Africa)" [note]
    B  =B248   <- as written in B175  fmt 0
        values: B=67.7720015
[176] A="Value of averting one year of life lost to disease/disability (YLD)" [note]
    B  entered values: B=2.3  fmt 0.0
[178] A="Low SDI countries under 5"
[179] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[180] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[182] A="% in each age bracket"
    D  =$H356/ sum($H$356:$H$359)   <- as written in D182  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.02099654491
    E  =$H357/sum($H$356:$H$359)   <- as written in E182  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.04556448501
    F  =$H358/sum($H$356:$H$359)   <- as written in F182  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.4239337454
    G  =$H359/sum($H$356:$H$359)   <- as written in G182  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.5095052247
[184] A="Value of preventing death"
    B  =SUMPRODUCT(C180:X180,C182:X182)   <- as written in B184  fmt #,##0
        values: B=113.1556534
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[186] A="Kenya under 5"
[187] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[188] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[190] A="% in each age bracket"
    D  =$H327/sum($H$327:$H$330)   <- as written in D190  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.06895421041
    E  =$H328/sum($H$327:$H$330)   <- as written in E190  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.09503949095
    F  =$H329/sum($H$327:$H$330)   <- as written in F190  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.4598334907
    G  =$H330/sum($H$327:$H$330)   <- as written in G190  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.3761728079
[192] A="Value of preventing death"
    B  =SUMPRODUCT(C188:X188,C190:X190)   <- as written in B192  fmt #,##0
        values: B=107.9874399
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[194] A="Uganda under 5"
[195] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[196] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[198] A="% in each age bracket"
    D  =$H323/sum($H$323:$H$326)   <- as written in D198  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.03158763346
    E  =$H324/sum($H$323:$H$326)   <- as written in E198  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.05441371806
    F  =$H325/sum($H$323:$H$326)   <- as written in F198  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.457604172
    G  =$H326/sum($H$323:$H$326)   <- as written in G198  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.4563944765
[200] A="Value of preventing death"
    B  =SUMPRODUCT(C196:X196,C198:X198)   <- as written in B200  fmt #,##0
        values: B=111.4184423
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[202] A="Malawi under 5"
[203] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[204] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[206] A="% in each age bracket"
    D  =$H335/sum($H$335:$H$338)   <- as written in D206  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.02134948439
    E  =$H336/sum($H$335:$H$338)   <- as written in E206  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.04160428799
    F  =$H337/sum($H$335:$H$338)   <- as written in F206  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.4384164684
    G  =$H338/sum($H$335:$H$338)   <- as written in G206  (pattern 4 of 4 in this row)  fmt 0.00%
        values: G=0.4986297593
[208] A="Value of preventing death"
    B  =SUMPRODUCT(C204:X204,C206:X206)   <- as written in B208  fmt #,##0
        values: B=112.9244859
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[210] A="Low SDI countries over 5"
[211] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[212] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[214] A="% in each age bracket"
    H  =$H339/sum($H$339:$H$355)   <- as written in H214  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.09784617292
    I  =$H340/sum($H$339:$H$355)   <- as written in I214  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.05050908035
    J  =$H341/sum($H$339:$H$355)   <- as written in J214  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.04096238621
    K  =$H342/sum($H$339:$H$355)   <- as written in K214  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.03479025344
    L  =$H343/sum($H$339:$H$355)   <- as written in L214  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.02847490101
    M  =$H344/sum($H$339:$H$355)   <- as written in M214  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.02645548809
    N  =$H345/sum($H$339:$H$355)   <- as written in N214  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.02722159882
    O  =$H346/sum($H$339:$H$355)   <- as written in O214  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.02902568784
    P  =$H347/sum($H$339:$H$355)   <- as written in P214  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.03265980885
    Q  =$H348/sum($H$339:$H$355)   <- as written in Q214  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.03897034739
    R  =$H349/sum($H$339:$H$355)   <- as written in R214  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.04688773566
    S  =$H350/sum($H$339:$H$355)   <- as written in S214  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.06473581019
    T  =$H351/sum($H$339:$H$355)   <- as written in T214  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.07704741935
    U  =$H352/sum($H$339:$H$355)   <- as written in U214  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.09420825285
    V  =$H353/sum($H$339:$H$355)   <- as written in V214  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.1000494503
    W  =$H354/sum($H$339:$H$355)   <- as written in W214  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.1018212993
    X  =$H355/sum($H$339:$H$355)   <- as written in X214  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.1083343074
[216] A="Value of preventing death"
    B  =SUMPRODUCT(C212:X212,C214:X214)   <- as written in B216  fmt #,##0
        values: B=59.20490102
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[218] A="Kenya over 5"
[219] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[220] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[222] A="% in each age bracket"
    H  =$H289/SUM($H$289:$H$305)   <- as written in H222  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.09145176114
    I  =$H290/SUM($H$289:$H$305)   <- as written in I222  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.05724747796
    J  =$H291/SUM($H$289:$H$305)   <- as written in J222  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.06169103782
    K  =$H292/SUM($H$289:$H$305)   <- as written in K222  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.05197942092
    L  =$H293/SUM($H$289:$H$305)   <- as written in L222  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.04019978978
    M  =$H294/SUM($H$289:$H$305)   <- as written in M222  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.03730391158
    N  =$H295/SUM($H$289:$H$305)   <- as written in N222  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.03748868404
    O  =$H296/SUM($H$289:$H$305)   <- as written in O222  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.03843948807
    P  =$H297/SUM($H$289:$H$305)   <- as written in P222  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.04192458184
    Q  =$H298/SUM($H$289:$H$305)   <- as written in Q222  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.04536601324
    R  =$H299/SUM($H$289:$H$305)   <- as written in R222  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.05404625
    S  =$H300/SUM($H$289:$H$305)   <- as written in S222  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.07441503385
    T  =$H301/SUM($H$289:$H$305)   <- as written in T222  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.07495247207
    U  =$H302/SUM($H$289:$H$305)   <- as written in U222  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.07713444329
    V  =$H303/SUM($H$289:$H$305)   <- as written in V222  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.07483791873
    W  =$H304/SUM($H$289:$H$305)   <- as written in W222  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.06438659299
    X  =$H305/SUM($H$289:$H$305)   <- as written in X222  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.07713512269
[224] A="Value of preventing death"
    B  =SUMPRODUCT(C220:X220,C222:X222)   <- as written in B224  fmt #,##0
        values: B=68.40005376
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[226] A="Uganda over 5"
[227] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[228] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[230] A="% in each age bracket"
    H  =$H272/SUM($H$272:$H$288)   <- as written in H230  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.1117946219
    I  =$H273/SUM($H$272:$H$288)   <- as written in I230  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.06016085572
    J  =$H274/SUM($H$272:$H$288)   <- as written in J230  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.06213842288
    K  =$H275/SUM($H$272:$H$288)   <- as written in K230  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.05418792928
    L  =$H276/SUM($H$272:$H$288)   <- as written in L230  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.04259509372
    M  =$H277/SUM($H$272:$H$288)   <- as written in M230  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.0380923329
    N  =$H278/SUM($H$272:$H$288)   <- as written in N230  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.03520624591
    O  =$H279/SUM($H$272:$H$288)   <- as written in O230  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.03710857565
    P  =$H280/SUM($H$272:$H$288)   <- as written in P230  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.04068586173
    Q  =$H281/SUM($H$272:$H$288)   <- as written in Q230  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.04371491987
    R  =$H282/SUM($H$272:$H$288)   <- as written in R230  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.05015718521
    S  =$H283/SUM($H$272:$H$288)   <- as written in S230  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.06428447949
    T  =$H284/SUM($H$272:$H$288)   <- as written in T230  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.06485639275
    U  =$H285/SUM($H$272:$H$288)   <- as written in U230  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.06965287165
    V  =$H286/SUM($H$272:$H$288)   <- as written in V230  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.07578220143
    W  =$H287/SUM($H$272:$H$288)   <- as written in W230  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.06942645769
    X  =$H288/SUM($H$272:$H$288)   <- as written in X230  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.08015555216
[232] A="Value of preventing death"
    B  =SUMPRODUCT(C228:X228,C230:X230)   <- as written in B232  fmt #,##0
        values: B=70.6723783
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[234] A="Malawi over 5"
[235] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[236] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[238] A="% in each age bracket"
    H  =$H306/SUM($H$306:$H$322)   <- as written in H238  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.09093610513
    I  =$H307/SUM($H$306:$H$322)   <- as written in I238  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.04444264488
    J  =$H308/SUM($H$306:$H$322)   <- as written in J238  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.05398355778
    K  =$H309/SUM($H$306:$H$322)   <- as written in K238  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.05002952419
    L  =$H310/SUM($H$306:$H$322)   <- as written in L238  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.04070897832
    M  =$H311/SUM($H$306:$H$322)   <- as written in M238  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.04010152123
    N  =$H312/SUM($H$306:$H$322)   <- as written in N238  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.03907847571
    O  =$H313/SUM($H$306:$H$322)   <- as written in O238  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.04041631765
    P  =$H314/SUM($H$306:$H$322)   <- as written in P238  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.0427977788
    Q  =$H315/SUM($H$306:$H$322)   <- as written in Q238  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.04200567289
    R  =$H316/SUM($H$306:$H$322)   <- as written in R238  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.04831219302
    S  =$H317/SUM($H$306:$H$322)   <- as written in S238  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.07236098252
    T  =$H318/SUM($H$306:$H$322)   <- as written in T238  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.08182584898
    U  =$H319/SUM($H$306:$H$322)   <- as written in U238  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.082401855
    V  =$H320/SUM($H$306:$H$322)   <- as written in V238  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.07854821337
    W  =$H321/SUM($H$306:$H$322)   <- as written in W238  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.06707821275
    X  =$H322/SUM($H$306:$H$322)   <- as written in X238  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.0849721178
[240] A="Value of preventing death"
    B  =SUMPRODUCT(C236:X236,C238:X238)   <- as written in B240  fmt #,##0
        values: B=66.07771501
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[242] A="Sub-Saharan Africa over 5"
[243] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[244] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[246] A="% in each age bracket"
    H  =$H255/SUM($H$255:$H$271)   <- as written in H246  (pattern 1 of 17 in this row)  fmt 0.00%
        values: H=0.1162539345
    I  =$H256/SUM($H$255:$H$271)   <- as written in I246  (pattern 2 of 17 in this row)  fmt 0.00%
        values: I=0.05201603377
    J  =$H257/SUM($H$255:$H$271)   <- as written in J246  (pattern 3 of 17 in this row)  fmt 0.00%
        values: J=0.04381356078
    K  =$H258/SUM($H$255:$H$271)   <- as written in K246  (pattern 4 of 17 in this row)  fmt 0.00%
        values: K=0.0409011031
    L  =$H259/SUM($H$255:$H$271)   <- as written in L246  (pattern 5 of 17 in this row)  fmt 0.00%
        values: L=0.0369371751
    M  =$H260/SUM($H$255:$H$271)   <- as written in M246  (pattern 6 of 17 in this row)  fmt 0.00%
        values: M=0.03661420045
    N  =$H261/SUM($H$255:$H$271)   <- as written in N246  (pattern 7 of 17 in this row)  fmt 0.00%
        values: N=0.03754598088
    O  =$H262/SUM($H$255:$H$271)   <- as written in O246  (pattern 8 of 17 in this row)  fmt 0.00%
        values: O=0.04064939837
    P  =$H263/SUM($H$255:$H$271)   <- as written in P246  (pattern 9 of 17 in this row)  fmt 0.00%
        values: P=0.04478841257
    Q  =$H264/SUM($H$255:$H$271)   <- as written in Q246  (pattern 10 of 17 in this row)  fmt 0.00%
        values: Q=0.04993439235
    R  =$H265/SUM($H$255:$H$271)   <- as written in R246  (pattern 11 of 17 in this row)  fmt 0.00%
        values: R=0.0584242032
    S  =$H266/SUM($H$255:$H$271)   <- as written in S246  (pattern 12 of 17 in this row)  fmt 0.00%
        values: S=0.07126602046
    T  =$H267/SUM($H$255:$H$271)   <- as written in T246  (pattern 13 of 17 in this row)  fmt 0.00%
        values: T=0.07080150681
    U  =$H268/SUM($H$255:$H$271)   <- as written in U246  (pattern 14 of 17 in this row)  fmt 0.00%
        values: U=0.0719933467
    V  =$H269/SUM($H$255:$H$271)   <- as written in V246  (pattern 15 of 17 in this row)  fmt 0.00%
        values: V=0.07757667537
    W  =$H270/SUM($H$255:$H$271)   <- as written in W246  (pattern 16 of 17 in this row)  fmt 0.00%
        values: W=0.0702178495
    X  =$H271/SUM($H$255:$H$271)   <- as written in X246  (pattern 17 of 17 in this row)  fmt 0.00%
        values: X=0.0802662061
[248] A="Value of preventing death"
    B  =SUMPRODUCT(C244:X244,C246:X246)   <- as written in B248  fmt #,##0
        values: B=67.7720015
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[252] A="GBD data" [note]
[254] A="measure" | B="location" | C="sex" | D="age" | E="cause" | F="metric" | G="year" | H="val" | I="upper" | J="lower"
[255] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="5 to 9" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=31711.74, I=44172.62, J=22845.46
[256] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="10 to 14" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=14188.93, I=19769.38, J=10036.62
[257] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="15 to 19" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=11951.46, I=17858.92, J=8026.263
[258] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="20 to 24" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=11157, I=16946.38, J=7211.808
[259] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="25 to 29" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=10075.72, I=15604.45, J=6465.784
[260] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="30 to 34" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=9987.619, I=15836.47, J=6419.897
[261] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="35 to 39" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=10241.79, I=16103.97, J=6587.959
[262] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="40 to 44" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=11088.34, I=17905.91, J=7032.376
[263] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="45 to 49" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=12217.38, I=19575.53, J=7793.059
[264] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="50 to 54" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=13621.1, I=22430.69, J=8409.627
[265] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="55 to 59" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=15936.95, I=25911.77, J=9942.258
[266] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="60 to 64" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=19439.94, I=30982.75, J=11913.31
[267] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="65 to 69" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=19313.23, I=31844.76, J=11630.48
[268] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="70 to 74" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=19638.34, I=32337.9, J=11666.37
[269] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="75 to 79" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=21161.36, I=35454.73, J=12233.08
[270] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="80 to 84" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=19154.02, I=32270.26, J=11094.15
[271] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="85 plus" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=21895.01, I=38390.7, J=12791.87
[272] A="Deaths" | B="Uganda" | C="Both" | D="5 to 9" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=780.6872, I=1372.728, J=421.7773
[273] A="Deaths" | B="Uganda" | C="Both" | D="10 to 14" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=420.1169, I=690.1588, J=233.7401
[274] A="Deaths" | B="Uganda" | C="Both" | D="15 to 19" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=433.9267, I=763.6959, J=224.6774
[275] A="Deaths" | B="Uganda" | C="Both" | D="20 to 24" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=378.4066, I=746.4625, J=178.392
[276] A="Deaths" | B="Uganda" | C="Both" | D="25 to 29" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=297.4512, I=534.3811, J=139.5141
[277] A="Deaths" | B="Uganda" | C="Both" | D="30 to 34" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=266.0074, I=485.5955, J=124.2225
[278] A="Deaths" | B="Uganda" | C="Both" | D="35 to 39" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=245.8532, I=454.4765, J=112.9999
[279] A="Deaths" | B="Uganda" | C="Both" | D="40 to 44" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=259.1376, I=482.479, J=110.8677
[280] A="Deaths" | B="Uganda" | C="Both" | D="45 to 49" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=284.1186, I=523.8817, J=123.5307
[281] A="Deaths" | B="Uganda" | C="Both" | D="50 to 54" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=305.2712, I=555.7323, J=134.6674
[282] A="Deaths" | B="Uganda" | C="Both" | D="55 to 59" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=350.259, I=625.2253, J=161.6615
[283] A="Deaths" | B="Uganda" | C="Both" | D="60 to 64" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=448.9131, I=824.8917, J=204.4079
[284] A="Deaths" | B="Uganda" | C="Both" | D="65 to 69" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=452.9069, I=821.789, J=206.8778
[285] A="Deaths" | B="Uganda" | C="Both" | D="70 to 74" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=486.4018, I=882.2831, J=222.0346
[286] A="Deaths" | B="Uganda" | C="Both" | D="75 to 79" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=529.2043, I=1010.668, J=250.993
[287] A="Deaths" | B="Uganda" | C="Both" | D="80 to 84" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=484.8207, I=918.9482, J=232.909
[288] A="Deaths" | B="Uganda" | C="Both" | D="85 plus" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=559.7444, I=1166.957, J=250.344
[289] A="Deaths" | B="Kenya" | C="Both" | D="5 to 9" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=1211.471, I=1721.13, J=852.4953
[290] A="Deaths" | B="Kenya" | C="Both" | D="10 to 14" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=758.3633, I=1099.768, J=511.0669
[291] A="Deaths" | B="Kenya" | C="Both" | D="15 to 19" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=817.2276, I=1252.097, J=518.6371
[292] A="Deaths" | B="Kenya" | C="Both" | D="20 to 24" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=688.5768, I=1098.855, J=437.7363
[293] A="Deaths" | B="Kenya" | C="Both" | D="25 to 29" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=532.5308, I=841.9466, J=334.7631
[294] A="Deaths" | B="Kenya" | C="Both" | D="30 to 34" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=494.1688, I=788.8952, J=314.3372
[295] A="Deaths" | B="Kenya" | C="Both" | D="35 to 39" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=496.6165, I=820.0051, J=312.4588
[296] A="Deaths" | B="Kenya" | C="Both" | D="40 to 44" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=509.2119, I=876.0441, J=312.0849
[297] A="Deaths" | B="Kenya" | C="Both" | D="45 to 49" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=555.3793, I=982.5313, J=327.7457
[298] A="Deaths" | B="Kenya" | C="Both" | D="50 to 54" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=600.9683, I=1091.831, J=339.9703
[299] A="Deaths" | B="Kenya" | C="Both" | D="55 to 59" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=715.9563, I=1285.669, J=403.4205
[300] A="Deaths" | B="Kenya" | C="Both" | D="60 to 64" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=985.7837, I=1754.217, J=517.7824
[301] A="Deaths" | B="Kenya" | C="Both" | D="65 to 69" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=992.9032, I=1787.687, J=502.8543
[302] A="Deaths" | B="Kenya" | C="Both" | D="70 to 74" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=1021.808, I=1783.861, J=493.302
[303] A="Deaths" | B="Kenya" | C="Both" | D="75 to 79" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=991.3857, I=1680.864, J=484.5635
[304] A="Deaths" | B="Kenya" | C="Both" | D="80 to 84" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=852.9359, I=1471.556, J=427.6247
[305] A="Deaths" | B="Kenya" | C="Both" | D="85 plus" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=1021.817, I=1833.761, J=530.1551
[306] A="Deaths" | B="Malawi" | C="Both" | D="5 to 9" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=477.3622, I=816.2582, J=276.3716
[307] A="Deaths" | B="Malawi" | C="Both" | D="10 to 14" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=233.2983, I=382.1484, J=135.6561
[308] A="Deaths" | B="Malawi" | C="Both" | D="15 to 19" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=283.3826, I=487.8986, J=152.9403
[309] A="Deaths" | B="Malawi" | C="Both" | D="20 to 24" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=262.6262, I=472.7968, J=138.6381
[310] A="Deaths" | B="Malawi" | C="Both" | D="25 to 29" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=213.6987, I=366.3898, J=114.2085
[311] A="Deaths" | B="Malawi" | C="Both" | D="30 to 34" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=210.5099, I=357.7727, J=112.8233
[312] A="Deaths" | B="Malawi" | C="Both" | D="35 to 39" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=205.1395, I=360.6593, J=111.2683
[313] A="Deaths" | B="Malawi" | C="Both" | D="40 to 44" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=212.1624, I=381.562, J=106.9842
[314] A="Deaths" | B="Malawi" | C="Both" | D="45 to 49" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=224.6637, I=395.841, J=117.7612
[315] A="Deaths" | B="Malawi" | C="Both" | D="50 to 54" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=220.5056, I=389.2317, J=114.696
[316] A="Deaths" | B="Malawi" | C="Both" | D="55 to 59" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=253.6112, I=440.7194, J=132.6534
[317] A="Deaths" | B="Malawi" | C="Both" | D="60 to 64" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=379.8535, I=636.8218, J=200.0799
[318] A="Deaths" | B="Malawi" | C="Both" | D="65 to 69" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=429.5386, I=738.9769, J=225.9602
[319] A="Deaths" | B="Malawi" | C="Both" | D="70 to 74" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=432.5623, I=704.9248, J=233.8974
[320] A="Deaths" | B="Malawi" | C="Both" | D="75 to 79" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=412.3329, I=704.0689, J=216.4557
[321] A="Deaths" | B="Malawi" | C="Both" | D="80 to 84" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=352.122, I=611.4111, J=181.9131
[322] A="Deaths" | B="Malawi" | C="Both" | D="85 plus" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=446.0547, I=818.9077, J=229.657
[323] A="Deaths" | B="Uganda" | C="Both" | D="Early Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=149.9941463, I=324.1622862, J=59.01805376
[324] A="Deaths" | B="Uganda" | C="Both" | D="Late Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=258.3840033, I=604.4135699, J=85.95106763
[325] A="Deaths" | B="Uganda" | C="Both" | D="Post Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=2172.937305, I=4044.598363, J=902.8824446
[326] A="Deaths" | B="Uganda" | C="Both" | D="1 to 4" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=2167.193056, I=4005.703162, J=996.9093509
[327] A="Deaths" | B="Kenya" | C="Both" | D="Early Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=637.9846233, I=963.2247227, J=347.9167142
[328] A="Deaths" | B="Kenya" | C="Both" | D="Late Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=879.3333064, I=1264.183742, J=505.1790467
[329] A="Deaths" | B="Kenya" | C="Both" | D="Post Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=4254.514621, I=5980.468029, J=2821.291949
[330] A="Deaths" | B="Kenya" | C="Both" | D="1 to 4" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=3480.461392, I=4779.22137, J=2375.539858
[331] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="Early Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=7777.223996, I=9875.909912, J=6041.766913
[332] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="Late Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=17471.59065, I=22906.32929, J=12693.74593
[333] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="Post Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=176793.2139, I=230756.0685, J=135270.2771
[334] A="Deaths" | B="Sub-Saharan Africa" | C="Both" | D="1 to 4" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=208102.6995, I=282809.2695, J=147486.6946
[335] A="Deaths" | B="Malawi" | C="Both" | D="Early Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=69.87584405, I=121.5446725, J=35.65575758
[336] A="Deaths" | B="Malawi" | C="Both" | D="Late Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=136.1688501, I=255.1241629, J=65.32491605
[337] A="Deaths" | B="Malawi" | C="Both" | D="Post Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=1434.916189, I=2376.83122, J=767.8501066
[338] A="Deaths" | B="Malawi" | C="Both" | D="1 to 4" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=1631.991418, I=2670.503491, J=935.9762792
[339] A="Deaths" | B="Low SDI" | C="Both" | D="5 to 9" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=37602.75, I=50640.06, J=27375.27
[340] A="Deaths" | B="Low SDI" | C="Both" | D="10 to 14" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=19410.88, I=26634.59, J=13825.97
[341] A="Deaths" | B="Low SDI" | C="Both" | D="15 to 19" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=15742.04, I=22609.74, J=10647.01
[342] A="Deaths" | B="Low SDI" | C="Both" | D="20 to 24" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=13370.06, I=19333.03, J=8863.012
[343] A="Deaths" | B="Low SDI" | C="Both" | D="25 to 29" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=10943.04, I=16469.29, J=7246.551
[344] A="Deaths" | B="Low SDI" | C="Both" | D="30 to 34" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=10166.97, I=15400.94, J=6630.316
[345] A="Deaths" | B="Low SDI" | C="Both" | D="35 to 39" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=10461.39, I=16563.65, J=6849.088
[346] A="Deaths" | B="Low SDI" | C="Both" | D="40 to 44" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=11154.71, I=17737.82, J=7126.709
[347] A="Deaths" | B="Low SDI" | C="Both" | D="45 to 49" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=12551.32, I=20085.49, J=8015.796
[348] A="Deaths" | B="Low SDI" | C="Both" | D="50 to 54" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=14976.49, I=25183.86, J=9375.69
[349] A="Deaths" | B="Low SDI" | C="Both" | D="55 to 59" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=18019.18, I=29020.1, J=11210.37
[350] A="Deaths" | B="Low SDI" | C="Both" | D="60 to 64" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=24878.28, I=40201.04, J=15223.45
[351] A="Deaths" | B="Low SDI" | C="Both" | D="65 to 69" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=29609.69, I=49431.74, J=17987.39
[352] A="Deaths" | B="Low SDI" | C="Both" | D="70 to 74" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=36204.68, I=58665.14, J=21515.68
[353] A="Deaths" | B="Low SDI" | C="Both" | D="75 to 79" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=38449.48, I=63549.48, J=23190.37
[354] A="Deaths" | B="Low SDI" | C="Both" | D="80 to 84" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=39130.41, I=63326.86, J=23017.24
[355] A="Deaths" | B="Low SDI" | C="Both" | D="85 plus" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=41633.39, I=64880.7, J=24839.91
[356] A="Deaths" | B="Low SDI" | C="Both" | D="Early Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=8133.941, I=10351.06, J=6263.63
[357] A="Deaths" | B="Low SDI" | C="Both" | D="Late Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=17651.42, I=22936.06, J=13235.45
[358] A="Deaths" | B="Low SDI" | C="Both" | D="Post Neonatal" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=164229.5, I=212714.3, J=125699.7
[359] A="Deaths" | B="Low SDI" | C="Both" | D="1 to 4" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2019, H=197379.4, I=263770.9, J=143817.9
```
