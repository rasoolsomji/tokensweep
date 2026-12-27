# Household size extrapolation

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Extrapolation of the household size in Kenya (for resource sharing multiplier)"
[2] A="Data source: https://globaldatalab.org/areadata/table/hhsize/KEN/"
[3] B="Exponential decay model on # of co-livers" | G="Exponential decay model on # of co-livers - last 3 values only"
[4] B="slope" | C="intercept" | G="slope" | H="intercept"
[5] A="coefficient" | F="coefficient"
    B  =LINEST(H14:H19, E14:E19, TRUE, TRUE)   <- as written in B5  (pattern 1 of 2 in this row)
        values: B=-0.0168537902
    C,H  entered values: C=1.802215241, H=2.16799865
    G  =LINEST(H17:H19, E17:E19, TRUE, TRUE)   <- as written in G5  (pattern 2 of 2 in this row)
        values: G=-0.03237832624
    D:E  EMPTY (no value, no formula)
[6] A="standard errors" | F="standard errors"
    B:C,G:H  entered values: B=0.004674754604, C=0.07709802802, G=0.01277018084, H=0.2862154322
    D:E  EMPTY (no value, no formula)
[7] A="R2" | F="R2"
    B:C,G:H  entered values: B=0.764678611, C=0.1111504217, G=0.8653846745, H=0.1268476062
    D:E  EMPTY (no value, no formula)
[8]
    B:C,G:H  entered values: B=12.99802987, C=4, G=6.428574693, H=1
    D:F  EMPTY (no value, no formula)
[9]
    B:C,G:H  entered values: B=0.1605830713, C=0.04941766494, G=0.103437793, H=0.01609031519
    D:F  EMPTY (no value, no formula)
[10] A="functional form: ln(size)=slope*timeindex+intercept" | F="functional form: ln(size)=slope*timeindex+intercept"
[13] E="Time index" | F="Year" | G="Data points" | H="ln(datapoints-1)"
[14]
    E,G  entered values: E=0, G=7.01
    F  =E14+1993   <- as written in F14  (pattern 1 of 2 in this row)
        values: F=1993
    H  =ln(G14-1)   <- as written in H14  (pattern 2 of 2 in this row)
        values: H=1.793424749
[15]
    E,G  entered values: E=5, G=6.13
    F  =E15+1993   <- as written in F15  (pattern 1 of 2 in this row)
        values: F=1998
    H  =ln(G15-1)   <- as written in H15  (pattern 2 of 2 in this row)
        values: H=1.635105659
[16]
    E,G  entered values: E=10, G=6.14
    F  =E16+1993   <- as written in F16  (pattern 1 of 2 in this row)
        values: F=2003
    H  =ln(G16-1)   <- as written in H16  (pattern 2 of 2 in this row)
        values: H=1.637053079
[17]
    E,G  entered values: E=15, G=6.07
    F  =E17+1993   <- as written in F17  (pattern 1 of 2 in this row)
        values: F=2008
    H  =ln(G17-1)   <- as written in H17  (pattern 2 of 2 in this row)
        values: H=1.623340818
[18]
    E,G  entered values: E=21, G=5.91
    F  =E18+1993   <- as written in F18  (pattern 1 of 2 in this row)
        values: F=2014
    H  =ln(G18-1)   <- as written in H18  (pattern 2 of 2 in this row)
        values: H=1.591273942
[19]
    E,G  entered values: E=29, G=4.27
    F  =E19+1993   <- as written in F19  (pattern 1 of 2 in this row)
        values: F=2022
    H  =ln(G19-1)   <- as written in H19  (pattern 2 of 2 in this row)
        values: H=1.184789985
[26] A="Time index" | B="Time index | data point" | C="Year" | D="Data points" | E="ln(datapoints)" | F="Linear intrapolation" | G="Exponential decay since 1993" | H="Exponential decay since 2008" | I="ln(rural-1)" | J="Expected ln(rural-1), ED" | K="Expected ln(rural), exponential decay since 2008" | L="Total" | M="Urban" | N="Poor" | O="Nonpoor" | P="Lowest 25%" | Q="Second 25%" | R="Third 25%" | S="Highest 25%" | T="Central" | U="Coast" | V="Eastern" | W="Nairobi" | X="North Eastern" | Y="Nyanza" | Z="Rift Valley" | AA="Western"
[27]
    A:D,F,L:W,Y:AA  entered values: A=0, B=0, C=1993, D=7.01, F=7.01, L=6.79, M=5.39, N=6.85, O=6.42, P=6.96, Q=7.06, R=6.81, S=6.21, T=5.94, U=9.25, V=7.21, W=4.35, Y=6.17, Z=6.69, AA=7.1
    E  =ln(D27)   <- as written in E27  (pattern 1 of 4 in this row)
        values: E=1.947337701
    G  =exp(J27)+1   <- as written in G27  (pattern 2 of 4 in this row)
        values: G=7.063063748
    I  =ln(F27)   <- as written in I27  (pattern 3 of 4 in this row)
        values: I=1.947337701
    J  =B$5*A27+C$5   <- as written in J27  (pattern 4 of 4 in this row)
        values: J=1.802215241
    H,K,X  EMPTY (no value, no formula)
[28]
    A  =A27+1   <- as written in A28  (pattern 1 of 4 in this row)
        values: A=1
    C,F,L:W,Y:AA  entered values: C=1994, F=6.83, L=6.61, M=5.3, N=6.67, O=6.21, P=6.8, Q=6.88, R=6.62, S=6.03, T=5.72, U=8.74, V=7.05, W=4.39, Y=6.11, Z=6.61, AA=6.87
    G  =exp(J28)+1   <- as written in G28  (pattern 2 of 4 in this row)
        values: G=6.961734433
    I  =ln(F28)   <- as written in I28  (pattern 3 of 4 in this row)
        values: I=1.921324674
    J  =B$5*A28+C$5   <- as written in J28  (pattern 4 of 4 in this row)
        values: J=1.785361451
    B,D:E,H,K,X  EMPTY (no value, no formula)
[29]
    A  =A28+1   <- as written in A29  (pattern 1 of 4 in this row)
        values: A=2
    C,F,L:W,Y:AA  entered values: C=1995, F=6.66, L=6.44, M=5.22, N=6.49, O=6.01, P=6.65, Q=6.7, R=6.43, S=5.84, T=5.5, U=8.23, V=6.89, W=4.43, Y=6.05, Z=6.52, AA=6.64
    G  =exp(J29)+1   <- as written in G29  (pattern 2 of 4 in this row)
        values: G=6.862098591
    I  =ln(F29)   <- as written in I29  (pattern 3 of 4 in this row)
        values: I=1.896119485
    J  =B$5*A29+C$5   <- as written in J29  (pattern 4 of 4 in this row)
        values: J=1.768507661
    B,D:E,H,K,X  EMPTY (no value, no formula)
[30]
    A  =A29+1   <- as written in A30  (pattern 1 of 4 in this row)
        values: A=3
    C,F,L:W,Y:AA  entered values: C=1996, F=6.48, L=6.26, M=5.13, N=6.32, O=5.8, P=6.49, Q=6.53, R=6.24, S=5.66, T=5.29, U=7.71, V=6.72, W=4.46, Y=6, Z=6.44, AA=6.42
    G  =exp(J30)+1   <- as written in G30  (pattern 2 of 4 in this row)
        values: G=6.764127919
    I  =ln(F30)   <- as written in I30  (pattern 3 of 4 in this row)
        values: I=1.86872051
    J  =B$5*A30+C$5   <- as written in J30  (pattern 4 of 4 in this row)
        values: J=1.751653871
    B,D:E,H,K,X  EMPTY (no value, no formula)
[31]
    A  =A30+1   <- as written in A31  (pattern 1 of 4 in this row)
        values: A=4
    C,F,L:W,Y:AA  entered values: C=1997, F=6.31, L=6.09, M=5.05, N=6.14, O=5.6, P=6.34, Q=6.35, R=6.05, S=5.47, T=5.07, U=7.2, V=6.56, W=4.5, Y=5.94, Z=6.35, AA=6.19
    G  =exp(J31)+1   <- as written in G31  (pattern 2 of 4 in this row)
        values: G=6.667794587
    I  =ln(F31)   <- as written in I31  (pattern 3 of 4 in this row)
        values: I=1.842135677
    J  =B$5*A31+C$5   <- as written in J31  (pattern 4 of 4 in this row)
        values: J=1.73480008
    B,D:E,H,K,X  EMPTY (no value, no formula)
[32]
    A  =A31+1   <- as written in A32  (pattern 1 of 5 in this row)
        values: A=5
    B:D,F,L:W,Y:AA  entered values: B=5, C=1998, D=6.13, F=6.13, L=5.91, M=4.96, N=5.96, O=5.39, P=6.18, Q=6.17, R=5.86, S=5.29, T=4.85, U=6.69, V=6.4, W=4.54, Y=5.88, Z=6.27, AA=5.96
    E  =ln(G15)   <- as written in E32  (pattern 2 of 5 in this row)
        values: E=1.81319475
    G  =exp(J32)+1   <- as written in G32  (pattern 3 of 5 in this row)
        values: G=6.573071233
    I  =ln(F32)   <- as written in I32  (pattern 4 of 5 in this row)
        values: I=1.81319475
    J  =B$5*A32+C$5   <- as written in J32  (pattern 5 of 5 in this row)
        values: J=1.71794629
    H,K,X  EMPTY (no value, no formula)
[33]
    A  =A32+1   <- as written in A33  (pattern 1 of 4 in this row)
        values: A=6
    C,F,L:W,Y:AA  entered values: C=1999, F=6.13, L=5.91, M=4.97, N=5.96, O=5.44, P=6.24, Q=6.15, R=5.87, S=5.19, T=4.9, U=6.63, V=6.39, W=4.56, Y=5.89, Z=6.25, AA=5.96
    G  =exp(J33)+1   <- as written in G33  (pattern 2 of 4 in this row)
        values: G=6.479930947
    I  =ln(F33)   <- as written in I33  (pattern 3 of 4 in this row)
        values: I=1.81319475
    J  =B$5*A33+C$5   <- as written in J33  (pattern 4 of 4 in this row)
        values: J=1.7010925
    B,D:E,H,K,X  EMPTY (no value, no formula)
[34]
    A  =A33+1   <- as written in A34  (pattern 1 of 4 in this row)
        values: A=7
    C,F,L:W,Y:AA  entered values: C=2000, F=6.13, L=5.91, M=4.99, N=5.96, O=5.49, P=6.3, Q=6.14, R=5.88, S=5.09, T=4.96, U=6.58, V=6.38, W=4.58, Y=5.9, Z=6.23, AA=5.96
    G  =exp(J34)+1   <- as written in G34  (pattern 2 of 4 in this row)
        values: G=6.388347275
    I  =ln(F34)   <- as written in I34  (pattern 3 of 4 in this row)
        values: I=1.81319475
    J  =B$5*A34+C$5   <- as written in J34  (pattern 4 of 4 in this row)
        values: J=1.68423871
    B,D:E,H,K,X  EMPTY (no value, no formula)
[35]
    A  =A34+1   <- as written in A35  (pattern 1 of 4 in this row)
        values: A=8
    C,F,L:W,Y:AA  entered values: C=2001, F=6.14, L=5.92, M=5, N=5.95, O=5.53, P=6.36, Q=6.12, R=5.89, S=5, T=5.01, U=6.52, V=6.36, W=4.61, Y=5.9, Z=6.21, AA=5.96
    G  =exp(J35)+1   <- as written in G35  (pattern 2 of 4 in this row)
        values: G=6.2982942
    I  =ln(F35)   <- as written in I35  (pattern 3 of 4 in this row)
        values: I=1.814824742
    J  =B$5*A35+C$5   <- as written in J35  (pattern 4 of 4 in this row)
        values: J=1.66738492
    B,D:E,H,K,X  EMPTY (no value, no formula)
[36]
    A  =A35+1   <- as written in A36  (pattern 1 of 4 in this row)
        values: A=9
    C,F,L:W,Y:AA  entered values: C=2002, F=6.14, L=5.92, M=5.02, N=5.95, O=5.58, P=6.42, Q=6.11, R=5.9, S=4.9, T=5.07, U=6.47, V=6.35, W=4.63, Y=5.91, Z=6.19, AA=5.96
    G  =exp(J36)+1   <- as written in G36  (pattern 2 of 4 in this row)
        values: G=6.209746142
    I  =ln(F36)   <- as written in I36  (pattern 3 of 4 in this row)
        values: I=1.814824742
    J  =B$5*A36+C$5   <- as written in J36  (pattern 4 of 4 in this row)
        values: J=1.650531129
    B,D:E,H,K,X  EMPTY (no value, no formula)
[37]
    A  =A36+1   <- as written in A37  (pattern 1 of 5 in this row)
        values: A=10
    B:D,F,L:AA  entered values: B=10, C=2003, D=6.14, F=6.14, L=5.92, M=5.03, N=5.95, O=5.63, P=6.48, Q=6.09, R=5.91, S=4.8, T=5.12, U=6.41, V=6.34, W=4.65, X=6.83, Y=5.92, Z=6.17, AA=5.96
    E  =ln(D37)   <- as written in E37  (pattern 2 of 5 in this row)
        values: E=1.814824742
    G  =exp(J37)+1   <- as written in G37  (pattern 3 of 5 in this row)
        values: G=6.122677949
    I  =ln(F37)   <- as written in I37  (pattern 4 of 5 in this row)
        values: I=1.814824742
    J  =B$5*A37+C$5   <- as written in J37  (pattern 5 of 5 in this row)
        values: J=1.633677339
    H,K  EMPTY (no value, no formula)
[38]
    A  =A37+1   <- as written in A38  (pattern 1 of 4 in this row)
        values: A=11
    C,F,L:AA  entered values: C=2004, F=6.13, L=5.89, M=4.9, N=5.94, O=5.5, P=6.46, Q=6.12, R=5.83, S=4.7, T=5.05, U=6.29, V=6.22, W=4.56, X=6.75, Y=5.92, Z=6.13, AA=6.06
    G  =exp(J38)+1   <- as written in G38  (pattern 2 of 4 in this row)
        values: G=6.037064888
    I  =ln(F38)   <- as written in I38  (pattern 3 of 4 in this row)
        values: I=1.81319475
    J  =B$5*A38+C$5   <- as written in J38  (pattern 4 of 4 in this row)
        values: J=1.616823549
    B,D:E,H,K  EMPTY (no value, no formula)
[39]
    A  =A38+1   <- as written in A39  (pattern 1 of 4 in this row)
        values: A=12
    C,F,L:AA  entered values: C=2005, F=6.11, L=5.85, M=4.78, N=5.93, O=5.36, P=6.43, Q=6.15, R=5.75, S=4.6, T=4.98, U=6.17, V=6.1, W=4.46, X=6.67, Y=5.91, Z=6.09, AA=6.17
    G  =exp(J39)+1   <- as written in G39  (pattern 2 of 4 in this row)
        values: G=5.952882641
    I  =ln(F39)   <- as written in I39  (pattern 3 of 4 in this row)
        values: I=1.809926773
    J  =B$5*A39+C$5   <- as written in J39  (pattern 4 of 4 in this row)
        values: J=1.599969759
    B,D:E,H,K  EMPTY (no value, no formula)
[40]
    A  =A39+1   <- as written in A40  (pattern 1 of 4 in this row)
        values: A=13
    C,F,L:AA  entered values: C=2006, F=6.1, L=5.82, M=4.65, N=5.91, O=5.23, P=6.41, Q=6.17, R=5.67, S=4.5, T=4.92, U=6.05, V=5.97, W=4.37, X=6.58, Y=5.91, Z=6.06, AA=6.27
    G  =exp(J40)+1   <- as written in G40  (pattern 2 of 4 in this row)
        values: G=5.870107295
    I  =ln(F40)   <- as written in I40  (pattern 3 of 4 in this row)
        values: I=1.808288771
    J  =B$5*A40+C$5   <- as written in J40  (pattern 4 of 4 in this row)
        values: J=1.583115969
    B,D:E,H,K  EMPTY (no value, no formula)
[41]
    A  =A40+1   <- as written in A41  (pattern 1 of 4 in this row)
        values: A=14
    C,F,L:AA  entered values: C=2007, F=6.08, L=5.78, M=4.53, N=5.9, O=5.09, P=6.38, Q=6.2, R=5.59, S=4.4, T=4.85, U=5.93, V=5.85, W=4.27, X=6.5, Y=5.9, Z=6.02, AA=6.38
    G  =exp(J41)+1   <- as written in G41  (pattern 2 of 4 in this row)
        values: G=5.788715336
    I  =ln(F41)   <- as written in I41  (pattern 3 of 4 in this row)
        values: I=1.805004696
    J  =B$5*A41+C$5   <- as written in J41  (pattern 4 of 4 in this row)
        values: J=1.566262178
    B,D:E,H,K  EMPTY (no value, no formula)
[42]
    A  =A41+1   <- as written in A42  (pattern 1 of 6 in this row)
        values: A=15
    B:D,F,L:AA  entered values: B=15, C=2008, D=6.07, F=6.07, L=5.75, M=4.4, N=5.89, O=4.96, P=6.36, Q=6.23, R=5.51, S=4.3, T=4.78, U=5.81, V=5.73, W=4.18, X=6.42, Y=5.9, Z=5.98, AA=6.48
    E  =ln(D42)   <- as written in E42  (pattern 2 of 6 in this row)
        values: E=1.803358605
    G:H  =exp(J42)+1   <- as written in G42  (pattern 3 of 6 in this row)
        values: G=5.708683646, H=6.378038714
    I  =ln(F42)   <- as written in I42  (pattern 4 of 6 in this row)
        values: I=1.803358605
    J  =B$5*A42+C$5   <- as written in J42  (pattern 5 of 6 in this row)
        values: J=1.549408388
    K  =G$5*A42+H$5   <- as written in K42  (pattern 6 of 6 in this row)
        values: K=1.682323756
[43]
    A  =A42+1   <- as written in A43  (pattern 1 of 5 in this row)
        values: A=16
    C,F,L:AA  entered values: C=2009, F=6.04, L=5.7, M=4.44, N=5.87, O=4.93, P=6.32, Q=6.14, R=5.44, S=4.36, T=4.71, U=5.86, V=5.67, W=4.17, X=6.56, Y=5.87, Z=5.93, AA=6.42
    G:H  =exp(J43)+1   <- as written in G43  (pattern 2 of 5 in this row)
        values: G=5.62998949, H=6.206695691
    I  =ln(F43)   <- as written in I43  (pattern 3 of 5 in this row)
        values: I=1.798404012
    J  =B$5*A43+C$5   <- as written in J43  (pattern 4 of 5 in this row)
        values: J=1.532554598
    K  =G$5*A43+H$5   <- as written in K43  (pattern 5 of 5 in this row)
        values: K=1.64994543
    B,D:E  EMPTY (no value, no formula)
[44]
    A  =A43+1   <- as written in A44  (pattern 1 of 5 in this row)
        values: A=17
    C,F,L:AA  entered values: C=2010, F=6.02, L=5.66, M=4.48, N=5.84, O=4.9, P=6.29, Q=6.05, R=5.38, S=4.42, T=4.64, U=5.9, V=5.61, W=4.15, X=6.69, Y=5.84, Z=5.87, AA=6.35
    G:H  =exp(J44)+1   <- as written in G44  (pattern 2 of 5 in this row)
        values: G=5.552610514, H=6.040811615
    I  =ln(F44)   <- as written in I44  (pattern 3 of 5 in this row)
        values: I=1.795087259
    J  =B$5*A44+C$5   <- as written in J44  (pattern 4 of 5 in this row)
        values: J=1.515700808
    K  =G$5*A44+H$5   <- as written in K44  (pattern 5 of 5 in this row)
        values: K=1.617567104
    B,D:E  EMPTY (no value, no formula)
[45]
    A  =A44+1   <- as written in A45  (pattern 1 of 5 in this row)
        values: A=18
    C,F,L:AA  entered values: C=2011, F=5.99, L=5.61, M=4.52, N=5.82, O=4.87, P=6.25, Q=5.97, R=5.31, S=4.48, T=4.57, U=5.95, V=5.56, W=4.14, X=6.83, Y=5.81, Z=5.82, AA=6.29
    G:H  =exp(J45)+1   <- as written in G45  (pattern 2 of 5 in this row)
        values: G=5.47652474, H=5.880212567
    I  =ln(F45)   <- as written in I45  (pattern 3 of 5 in this row)
        values: I=1.790091412
    J  =B$5*A45+C$5   <- as written in J45  (pattern 4 of 5 in this row)
        values: J=1.498847018
    K  =G$5*A45+H$5   <- as written in K45  (pattern 5 of 5 in this row)
        values: K=1.585188778
    B,D:E  EMPTY (no value, no formula)
[46]
    A  =A45+1   <- as written in A46  (pattern 1 of 5 in this row)
        values: A=19
    C,F,L:AA  entered values: C=2012, F=5.96, L=5.56, M=4.55, N=5.79, O=4.83, P=6.21, Q=5.88, R=5.24, S=4.53, T=4.49, U=6, V=5.5, W=4.12, X=6.96, Y=5.78, Z=5.76, AA=6.23
    G:H  =exp(J46)+1   <- as written in G46  (pattern 2 of 5 in this row)
        values: G=5.401710553, H=5.724730165
    I  =ln(F46)   <- as written in I46  (pattern 3 of 5 in this row)
        values: I=1.785070481
    J  =B$5*A46+C$5   <- as written in J46  (pattern 4 of 5 in this row)
        values: J=1.481993227
    K  =G$5*A46+H$5   <- as written in K46  (pattern 5 of 5 in this row)
        values: K=1.552810451
    B,D:E  EMPTY (no value, no formula)
[47]
    A  =A46+1   <- as written in A47  (pattern 1 of 5 in this row)
        values: A=20
    C,F,L:AA  entered values: C=2013, F=5.94, L=5.52, M=4.59, N=5.77, O=4.8, P=6.18, Q=5.79, R=5.18, S=4.59, T=4.42, U=6.04, V=5.44, W=4.11, X=7.1, Y=5.75, Z=5.71, AA=6.16
    G:H  =exp(J47)+1   <- as written in G47  (pattern 2 of 5 in this row)
        values: G=5.328146703, H=5.574201396
    I  =ln(F47)   <- as written in I47  (pattern 3 of 5 in this row)
        values: I=1.781709133
    J  =B$5*A47+C$5   <- as written in J47  (pattern 4 of 5 in this row)
        values: J=1.465139437
    K  =G$5*A47+H$5   <- as written in K47  (pattern 5 of 5 in this row)
        values: K=1.520432125
    B,D:E  EMPTY (no value, no formula)
[48]
    A  =A47+1   <- as written in A48  (pattern 1 of 6 in this row)
        values: A=21
    B:D,F,L:AA  entered values: B=21, C=2014, D=5.91, F=5.91, L=5.47, M=4.63, N=5.74, O=4.77, P=6.14, Q=5.7, R=5.11, S=4.65, T=4.35, U=6.09, V=5.38, W=4.09, X=7.23, Y=5.72, Z=5.65, AA=6.1
    E  =ln(D48)   <- as written in E48  (pattern 2 of 6 in this row)
        values: E=1.776645831
    G:H  =exp(J48)+1   <- as written in G48  (pattern 3 of 6 in this row)
        values: G=5.255812293, H=5.428468437
    I  =ln(F48)   <- as written in I48  (pattern 4 of 6 in this row)
        values: I=1.776645831
    J  =B$5*A48+C$5   <- as written in J48  (pattern 5 of 6 in this row)
        values: J=1.448285647
    K  =G$5*A48+H$5   <- as written in K48  (pattern 6 of 6 in this row)
        values: K=1.488053799
[49]
    A  =A48+1   <- as written in A49  (pattern 1 of 5 in this row)
        values: A=22
    C,F,L:AA  entered values: C=2015, F=5.71, L=5.27, M=4.45, N=5.52, O=4.64, P=5.95, Q=5.51, R=4.89, S=4.49, T=4.19, U=5.83, V=5.17, W=3.97, X=7.11, Y=5.54, Z=5.45, AA=5.91
    G:H  =exp(J49)+1   <- as written in G49  (pattern 2 of 5 in this row)
        values: G=5.184686777, H=5.287378495
    I  =ln(F49)   <- as written in I49  (pattern 3 of 5 in this row)
        values: I=1.742219024
    J  =B$5*A49+C$5   <- as written in J49  (pattern 4 of 5 in this row)
        values: J=1.431431857
    K  =G$5*A49+H$5   <- as written in K49  (pattern 5 of 5 in this row)
        values: K=1.455675473
    B,D:E  EMPTY (no value, no formula)
[50]
    A  =A49+1   <- as written in A50  (pattern 1 of 5 in this row)
        values: A=23
    C,F,L:AA  entered values: C=2016, F=5.5, L=5.07, M=4.28, N=5.3, O=4.5, P=5.75, Q=5.31, R=4.66, S=4.33, T=4.03, U=5.58, V=4.96, W=3.86, X=6.99, Y=5.35, Z=5.26, AA=5.72
    G:H  =exp(J50)+1   <- as written in G50  (pattern 2 of 5 in this row)
        values: G=5.11474995, H=5.150783645
    I  =ln(F50)   <- as written in I50  (pattern 3 of 5 in this row)
        values: I=1.704748092
    J  =B$5*A50+C$5   <- as written in J50  (pattern 4 of 5 in this row)
        values: J=1.414578067
    K  =G$5*A50+H$5   <- as written in K50  (pattern 5 of 5 in this row)
        values: K=1.423297146
    B,D:E  EMPTY (no value, no formula)
[51]
    A  =A50+1   <- as written in A51  (pattern 1 of 5 in this row)
        values: A=24
    C,F,L:AA  entered values: C=2017, F=5.3, L=4.86, M=4.1, N=5.07, O=4.37, P=5.56, Q=5.12, R=4.44, S=4.16, T=3.87, U=5.32, V=4.74, W=3.74, X=6.87, Y=5.17, Z=5.06, AA=5.52
    G:H  =exp(J51)+1   <- as written in G51  (pattern 2 of 5 in this row)
        values: G=5.045981946, H=5.018540674
    I  =ln(F51)   <- as written in I51  (pattern 3 of 5 in this row)
        values: I=1.667706821
    J  =B$5*A51+C$5   <- as written in J51  (pattern 4 of 5 in this row)
        values: J=1.397724276
    K  =G$5*A51+H$5   <- as written in K51  (pattern 5 of 5 in this row)
        values: K=1.39091882
    B,D:E  EMPTY (no value, no formula)
[52]
    A  =A51+1   <- as written in A52  (pattern 1 of 5 in this row)
        values: A=25
    C,F,L:AA  entered values: C=2018, F=5.09, L=4.66, M=3.93, N=4.85, O=4.24, P=5.36, Q=4.92, R=4.22, S=4, T=3.72, U=5.07, V=4.53, W=3.62, X=6.76, Y=4.98, Z=4.86, AA=5.33
    G:H  =exp(J52)+1   <- as written in G52  (pattern 2 of 5 in this row)
        values: G=4.978363231, H=4.890510932
    I  =ln(F52)   <- as written in I52  (pattern 3 of 5 in this row)
        values: I=1.627277831
    J  =B$5*A52+C$5   <- as written in J52  (pattern 4 of 5 in this row)
        values: J=1.380870486
    K  =G$5*A52+H$5   <- as written in K52  (pattern 5 of 5 in this row)
        values: K=1.358540494
    B,D:E  EMPTY (no value, no formula)
[53]
    A  =A52+1   <- as written in A53  (pattern 1 of 5 in this row)
        values: A=26
    C,F,L:AA  entered values: C=2019, F=4.89, L=4.46, M=3.75, N=4.63, O=4.1, P=5.17, Q=4.73, R=3.99, S=3.84, T=3.56, U=4.81, V=4.32, W=3.5, X=6.64, Y=4.8, Z=4.66, AA=5.14
    G:H  =exp(J53)+1   <- as written in G53  (pattern 2 of 5 in this row)
        values: G=4.911874599, H=4.766560187
    I  =ln(F53)   <- as written in I53  (pattern 3 of 5 in this row)
        values: I=1.587192303
    J  =B$5*A53+C$5   <- as written in J53  (pattern 4 of 5 in this row)
        values: J=1.364016696
    K  =G$5*A53+H$5   <- as written in K53  (pattern 5 of 5 in this row)
        values: K=1.326162168
    B,D:E  EMPTY (no value, no formula)
[54]
    A  =A53+1   <- as written in A54  (pattern 1 of 5 in this row)
        values: A=27
    C,F,L:AA  entered values: C=2020, F=4.68, L=4.26, M=3.57, N=4.41, O=3.97, P=4.97, Q=4.53, R=3.77, S=3.68, T=3.4, U=4.55, V=4.11, W=3.39, X=6.52, Y=4.61, Z=4.47, AA=4.95
    G:H  =exp(J54)+1   <- as written in G54  (pattern 2 of 5 in this row)
        values: G=4.846497161, H=4.646558483
    I  =ln(F54)   <- as written in I54  (pattern 3 of 5 in this row)
        values: I=1.54329811
    J  =B$5*A54+C$5   <- as written in J54  (pattern 4 of 5 in this row)
        values: J=1.347162906
    K  =G$5*A54+H$5   <- as written in K54  (pattern 5 of 5 in this row)
        values: K=1.293783841
    B,D:E  EMPTY (no value, no formula)
[55]
    A  =A54+1   <- as written in A55  (pattern 1 of 5 in this row)
        values: A=28
    C,F,L:AA  entered values: C=2021, F=4.48, L=4.05, M=3.4, N=4.18, O=3.83, P=4.78, Q=4.34, R=3.54, S=3.51, T=3.24, U=4.3, V=3.89, W=3.27, X=6.4, Y=4.43, Z=4.27, AA=4.75
    G:H  =exp(J55)+1   <- as written in G55  (pattern 2 of 5 in this row)
        values: G=4.782212348, H=4.530380005
    I  =ln(F55)   <- as written in I55  (pattern 3 of 5 in this row)
        values: I=1.499623046
    J  =B$5*A55+C$5   <- as written in J55  (pattern 4 of 5 in this row)
        values: J=1.330309116
    K  =G$5*A55+H$5   <- as written in K55  (pattern 5 of 5 in this row)
        values: K=1.261405515
    B,D:E  EMPTY (no value, no formula)
[56]
    A  =A55+1   <- as written in A56  (pattern 1 of 6 in this row)
        values: A=29
    B:D,F,L:AA  entered values: B=29, C=2022, D=4.27, F=4.27, L=3.85, M=3.22, N=3.96, O=3.7, P=4.58, Q=4.14, R=3.32, S=3.35, T=3.08, U=4.04, V=3.68, W=3.15, X=6.28, Y=4.24, Z=4.07, AA=4.56
    E  =ln(D56)   <- as written in E56  (pattern 2 of 6 in this row)
        values: E=1.451613827
    G:H  =exp(J56)+1   <- as written in G56  (pattern 3 of 6 in this row)
        values: G=4.719001899, H=4.417902945
    I  =ln(F56)   <- as written in I56  (pattern 4 of 6 in this row)
        values: I=1.451613827
    J  =B$5*A56+C$5   <- as written in J56  (pattern 5 of 6 in this row)
        values: J=1.313455325
    K  =G$5*A56+H$5   <- as written in K56  (pattern 6 of 6 in this row)
        values: K=1.229027189
[57]
    A  =A56+1   <- as written in A57  (pattern 1 of 4 in this row)
        values: A=30
    C  entered values: C=2023
    G:H  =exp(J57)+1   <- as written in G57  (pattern 2 of 4 in this row)
        values: G=4.656847858, H=4.309009377
    J  =B$5*A57+C$5   <- as written in J57  (pattern 3 of 4 in this row)
        values: J=1.296601535
    K  =G$5*A57+H$5   <- as written in K57  (pattern 4 of 4 in this row)
        values: K=1.196648863
    B,D:F,I  EMPTY (no value, no formula)
[58]
    A,C  =A57+1   <- as written in A58  (pattern 1 of 4 in this row)
        values: A=31, C=2024
    G:H  =exp(J58)+1   <- as written in G58  (pattern 2 of 4 in this row)
        values: G=4.59573257, H=4.203585132
    J  =B$5*A58+C$5   <- as written in J58  (pattern 3 of 4 in this row)
        values: J=1.279747745
    K  =G$5*A58+H$5   <- as written in K58  (pattern 4 of 4 in this row)
        values: K=1.164270537
    B,D:F,I  EMPTY (no value, no formula)
[59]
    A,C  =A58+1   <- as written in A59  (pattern 1 of 4 in this row)
        values: A=32, C=2025
    G:H  =exp(J59)+1   <- as written in G59  (pattern 2 of 4 in this row)
        values: G=4.535638675, H=4.101519679
    J  =B$5*A59+C$5   <- as written in J59  (pattern 3 of 4 in this row)
        values: J=1.262893955
    K  =G$5*A59+H$5   <- as written in K59  (pattern 4 of 4 in this row)
        values: K=1.13189221
    B,D:F,I  EMPTY (no value, no formula)
[60]
    A,C  =A59+1   <- as written in A60  (pattern 1 of 4 in this row)
        values: A=33, C=2026
    G:H  =exp(J60)+1   <- as written in G60  (pattern 2 of 4 in this row)
        values: G=4.476549103, H=4.002706006
    J  =B$5*A60+C$5   <- as written in J60  (pattern 3 of 4 in this row)
        values: J=1.246040165
    K  =G$5*A60+H$5   <- as written in K60  (pattern 4 of 4 in this row)
        values: K=1.099513884
    B,D:F,I  EMPTY (no value, no formula)
[61]
    A,C  =A60+1   <- as written in A61  (pattern 1 of 4 in this row)
        values: A=34, C=2027
    G:H  =exp(J61)+1   <- as written in G61  (pattern 2 of 4 in this row)
        values: G=4.418447069, H=3.907040513
    J  =B$5*A61+C$5   <- as written in J61  (pattern 3 of 4 in this row)
        values: J=1.229186374
    K  =G$5*A61+H$5   <- as written in K61  (pattern 4 of 4 in this row)
        values: K=1.067135558
    B,D:F,I  EMPTY (no value, no formula)
[62]
    A,C  =A61+1   <- as written in A62  (pattern 1 of 4 in this row)
        values: A=35, C=2028
    G:H  =exp(J62)+1   <- as written in G62  (pattern 2 of 4 in this row)
        values: G=4.361316068, H=3.8144229
    J  =B$5*A62+C$5   <- as written in J62  (pattern 3 of 4 in this row)
        values: J=1.212332584
    K  =G$5*A62+H$5   <- as written in K62  (pattern 4 of 4 in this row)
        values: K=1.034757232
    B,D:F,I  EMPTY (no value, no formula)
[63]
    A,C  =A62+1   <- as written in A63  (pattern 1 of 4 in this row)
        values: A=36, C=2029
    G:H  =exp(J63)+1   <- as written in G63  (pattern 2 of 4 in this row)
        values: G=4.305139873, H=3.724756061
    J  =B$5*A63+C$5   <- as written in J63  (pattern 3 of 4 in this row)
        values: J=1.195478794
    K  =G$5*A63+H$5   <- as written in K63  (pattern 4 of 4 in this row)
        values: K=1.002378905
    B,D:F,I  EMPTY (no value, no formula)
[64]
    A,C  =A63+1   <- as written in A64  (pattern 1 of 4 in this row)
        values: A=37, C=2030
    G:H  =exp(J64)+1   <- as written in G64  (pattern 2 of 4 in this row)
        values: G=4.249902526, H=3.637945987
    J  =B$5*A64+C$5   <- as written in J64  (pattern 3 of 4 in this row)
        values: J=1.178625004
    K  =G$5*A64+H$5   <- as written in K64  (pattern 4 of 4 in this row)
        values: K=0.9700005791
    B,D:F,I  EMPTY (no value, no formula)
[65]
    A,C  =A64+1   <- as written in A65  (pattern 1 of 4 in this row)
        values: A=38, C=2031
    G:H  =exp(J65)+1   <- as written in G65  (pattern 2 of 4 in this row)
        values: G=4.195588336, H=3.553901661
    J  =B$5*A65+C$5   <- as written in J65  (pattern 3 of 4 in this row)
        values: J=1.161771214
    K  =G$5*A65+H$5   <- as written in K65  (pattern 4 of 4 in this row)
        values: K=0.9376222528
    B,D:F,I  EMPTY (no value, no formula)
[66]
    A,C  =A65+1   <- as written in A66  (pattern 1 of 4 in this row)
        values: A=39, C=2032
    G:H  =exp(J66)+1   <- as written in G66  (pattern 2 of 4 in this row)
        values: G=4.142181876, H=3.472534966
    J  =B$5*A66+C$5   <- as written in J66  (pattern 3 of 4 in this row)
        values: J=1.144917424
    K  =G$5*A66+H$5   <- as written in K66  (pattern 4 of 4 in this row)
        values: K=0.9052439266
    B,D:F,I  EMPTY (no value, no formula)
[67]
    A,C  =A66+1   <- as written in A67  (pattern 1 of 4 in this row)
        values: A=40, C=2033
    G:H  =exp(J67)+1   <- as written in G67  (pattern 2 of 4 in this row)
        values: G=4.089667974, H=3.393760596
    J  =B$5*A67+C$5   <- as written in J67  (pattern 3 of 4 in this row)
        values: J=1.128063633
    K  =G$5*A67+H$5   <- as written in K67  (pattern 4 of 4 in this row)
        values: K=0.8728656003
    B,D:F,I  EMPTY (no value, no formula)
[68]
    A,C  =A67+1   <- as written in A68  (pattern 1 of 4 in this row)
        values: A=41, C=2034
    G:H  =exp(J68)+1   <- as written in G68  (pattern 2 of 4 in this row)
        values: G=4.038031714, H=3.317495957
    J  =B$5*A68+C$5   <- as written in J68  (pattern 3 of 4 in this row)
        values: J=1.111209843
    K  =G$5*A68+H$5   <- as written in K68  (pattern 4 of 4 in this row)
        values: K=0.8404872741
    B,D:F,I  EMPTY (no value, no formula)
[69]
    A,C  =A68+1   <- as written in A69  (pattern 1 of 4 in this row)
        values: A=42, C=2035
    G:H  =exp(J69)+1   <- as written in G69  (pattern 2 of 4 in this row)
        values: G=3.987258428, H=3.243661092
    J  =B$5*A69+C$5   <- as written in J69  (pattern 3 of 4 in this row)
        values: J=1.094356053
    K  =G$5*A69+H$5   <- as written in K69  (pattern 4 of 4 in this row)
        values: K=0.8081089478
    B,D:F,I  EMPTY (no value, no formula)
[70]
    A,C  =A69+1   <- as written in A70  (pattern 1 of 4 in this row)
        values: A=43, C=2036
    G:H  =exp(J70)+1   <- as written in G70  (pattern 2 of 4 in this row)
        values: G=3.937333693, H=3.172178588
    J  =B$5*A70+C$5   <- as written in J70  (pattern 3 of 4 in this row)
        values: J=1.077502263
    K  =G$5*A70+H$5   <- as written in K70  (pattern 4 of 4 in this row)
        values: K=0.7757306216
    B,D:F,I  EMPTY (no value, no formula)
[71]
    A,C  =A70+1   <- as written in A71  (pattern 1 of 4 in this row)
        values: A=44, C=2037
    G:H  =exp(J71)+1   <- as written in G71  (pattern 2 of 4 in this row)
        values: G=3.888243329, H=3.1029735
    J  =B$5*A71+C$5   <- as written in J71  (pattern 3 of 4 in this row)
        values: J=1.060648473
    K  =G$5*A71+H$5   <- as written in K71  (pattern 4 of 4 in this row)
        values: K=0.7433522954
    B,D:F,I  EMPTY (no value, no formula)
[72]
    A,C  =A71+1   <- as written in A72  (pattern 1 of 4 in this row)
        values: A=45, C=2038
    G:H  =exp(J72)+1   <- as written in G72  (pattern 2 of 4 in this row)
        values: G=3.83997339, H=3.035973268
    J  =B$5*A72+C$5   <- as written in J72  (pattern 3 of 4 in this row)
        values: J=1.043794682
    K  =G$5*A72+H$5   <- as written in K72  (pattern 4 of 4 in this row)
        values: K=0.7109739691
    B,D:F,I  EMPTY (no value, no formula)
[73]
    A,C  =A72+1   <- as written in A73  (pattern 1 of 4 in this row)
        values: A=46, C=2039
    G:H  =exp(J73)+1   <- as written in G73  (pattern 2 of 4 in this row)
        values: G=3.792510165, H=2.971107649
    J  =B$5*A73+C$5   <- as written in J73  (pattern 3 of 4 in this row)
        values: J=1.026940892
    K  =G$5*A73+H$5   <- as written in K73  (pattern 4 of 4 in this row)
        values: K=0.6785956429
    B,D:F,I  EMPTY (no value, no formula)
[74]
    A,C  =A73+1   <- as written in A74  (pattern 1 of 4 in this row)
        values: A=47, C=2040
    G:H  =exp(J74)+1   <- as written in G74  (pattern 2 of 4 in this row)
        values: G=3.745840173, H=2.908308632
    J  =B$5*A74+C$5   <- as written in J74  (pattern 3 of 4 in this row)
        values: J=1.010087102
    K  =G$5*A74+H$5   <- as written in K74  (pattern 4 of 4 in this row)
        values: K=0.6462173166
    B,D:F,I  EMPTY (no value, no formula)
[75]
    A,C  =A74+1   <- as written in A75  (pattern 1 of 4 in this row)
        values: A=48, C=2041
    G:H  =exp(J75)+1   <- as written in G75  (pattern 2 of 4 in this row)
        values: G=3.699950155, H=2.847510377
    J  =B$5*A75+C$5   <- as written in J75  (pattern 3 of 4 in this row)
        values: J=0.9932333117
    K  =G$5*A75+H$5   <- as written in K75  (pattern 4 of 4 in this row)
        values: K=0.6138389904
    B,D:F,I  EMPTY (no value, no formula)
[76]
    A,C  =A75+1   <- as written in A76  (pattern 1 of 4 in this row)
        values: A=49, C=2042
    G:H  =exp(J76)+1   <- as written in G76  (pattern 2 of 4 in this row)
        values: G=3.654827077, H=2.788649139
    J  =B$5*A76+C$5   <- as written in J76  (pattern 3 of 4 in this row)
        values: J=0.9763795215
    K  =G$5*A76+H$5   <- as written in K76  (pattern 4 of 4 in this row)
        values: K=0.5814606642
    B,D:F,I  EMPTY (no value, no formula)
[77]
    A,C  =A76+1   <- as written in A77  (pattern 1 of 4 in this row)
        values: A=50, C=2043
    G:H  =exp(J77)+1   <- as written in G77  (pattern 2 of 4 in this row)
        values: G=3.610458121, H=2.731663207
    J  =B$5*A77+C$5   <- as written in J77  (pattern 3 of 4 in this row)
        values: J=0.9595257313
    K  =G$5*A77+H$5   <- as written in K77  (pattern 4 of 4 in this row)
        values: K=0.5490823379
    B,D:F,I  EMPTY (no value, no formula)
[78]
    A,C  =A77+1   <- as written in A78  (pattern 1 of 4 in this row)
        values: A=51, C=2044
    G:H  =exp(J78)+1   <- as written in G78  (pattern 2 of 4 in this row)
        values: G=3.566830684, H=2.676492833
    J  =B$5*A78+C$5   <- as written in J78  (pattern 3 of 4 in this row)
        values: J=0.9426719411
    K  =G$5*A78+H$5   <- as written in K78  (pattern 4 of 4 in this row)
        values: K=0.5167040117
    B,D:F,I  EMPTY (no value, no formula)
[79]
    A,C  =A78+1   <- as written in A79  (pattern 1 of 4 in this row)
        values: A=52, C=2045
    G:H  =exp(J79)+1   <- as written in G79  (pattern 2 of 4 in this row)
        values: G=3.523932373, H=2.623080173
    J  =B$5*A79+C$5   <- as written in J79  (pattern 3 of 4 in this row)
        values: J=0.9258181509
    K  =G$5*A79+H$5   <- as written in K79  (pattern 4 of 4 in this row)
        values: K=0.4843256854
    B,D:F,I  EMPTY (no value, no formula)
[80]
    A,C  =A79+1   <- as written in A80  (pattern 1 of 4 in this row)
        values: A=53, C=2046
    G:H  =exp(J80)+1   <- as written in G80  (pattern 2 of 4 in this row)
        values: G=3.481751003, H=2.571369228
    J  =B$5*A80+C$5   <- as written in J80  (pattern 3 of 4 in this row)
        values: J=0.9089643607
    K  =G$5*A80+H$5   <- as written in K80  (pattern 4 of 4 in this row)
        values: K=0.4519473592
    B,D:F,I  EMPTY (no value, no formula)
[81]
    A,C  =A80+1   <- as written in A81  (pattern 1 of 4 in this row)
        values: A=54, C=2047
    G:H  =exp(J81)+1   <- as written in G81  (pattern 2 of 4 in this row)
        values: G=3.440274592, H=2.521305782
    J  =B$5*A81+C$5   <- as written in J81  (pattern 3 of 4 in this row)
        values: J=0.8921105705
    K  =G$5*A81+H$5   <- as written in K81  (pattern 4 of 4 in this row)
        values: K=0.4195690329
    B,D:F,I  EMPTY (no value, no formula)
[82]
    A,C  =A81+1   <- as written in A82  (pattern 1 of 4 in this row)
        values: A=55, C=2048
    G:H  =exp(J82)+1   <- as written in G82  (pattern 2 of 4 in this row)
        values: G=3.399491357, H=2.472837344
    J  =B$5*A82+C$5   <- as written in J82  (pattern 3 of 4 in this row)
        values: J=0.8752567803
    K  =G$5*A82+H$5   <- as written in K82  (pattern 4 of 4 in this row)
        values: K=0.3871907067
    B,D:F,I  EMPTY (no value, no formula)
[83]
    A,C  =A82+1   <- as written in A83  (pattern 1 of 4 in this row)
        values: A=56, C=2049
    G:H  =exp(J83)+1   <- as written in G83  (pattern 2 of 4 in this row)
        values: G=3.359389715, H=2.4259131
    J  =B$5*A83+C$5   <- as written in J83  (pattern 3 of 4 in this row)
        values: J=0.8584029901
    K  =G$5*A83+H$5   <- as written in K83  (pattern 4 of 4 in this row)
        values: K=0.3548123805
    B,D:F,I  EMPTY (no value, no formula)
[84]
    A,C  =A83+1   <- as written in A84  (pattern 1 of 4 in this row)
        values: A=57, C=2050
    G:H  =exp(J84)+1   <- as written in G84  (pattern 2 of 4 in this row)
        values: G=3.319958273, H=2.380483851
    J  =B$5*A84+C$5   <- as written in J84  (pattern 3 of 4 in this row)
        values: J=0.8415491999
    K  =G$5*A84+H$5   <- as written in K84  (pattern 4 of 4 in this row)
        values: K=0.3224340542
    B,D:F,I  EMPTY (no value, no formula)
[85]
    A,C  =A84+1   <- as written in A85  (pattern 1 of 4 in this row)
        values: A=58, C=2051
    G:H  =exp(J85)+1   <- as written in G85  (pattern 2 of 4 in this row)
        values: G=3.281185833, H=2.336501966
    J  =B$5*A85+C$5   <- as written in J85  (pattern 3 of 4 in this row)
        values: J=0.8246954097
    K  =G$5*A85+H$5   <- as written in K85  (pattern 4 of 4 in this row)
        values: K=0.290055728
    B,D:F,I  EMPTY (no value, no formula)
[86]
    A,C  =A85+1   <- as written in A86  (pattern 1 of 4 in this row)
        values: A=59, C=2052
    G:H  =exp(J86)+1   <- as written in G86  (pattern 2 of 4 in this row)
        values: G=3.243061378, H=2.293921335
    J  =B$5*A86+C$5   <- as written in J86  (pattern 3 of 4 in this row)
        values: J=0.8078416195
    K  =G$5*A86+H$5   <- as written in K86  (pattern 4 of 4 in this row)
        values: K=0.2576774017
    B,D:F,I  EMPTY (no value, no formula)
[87]
    A,C  =A86+1   <- as written in A87  (pattern 1 of 4 in this row)
        values: A=60, C=2053
    G:H  =exp(J87)+1   <- as written in G87  (pattern 2 of 4 in this row)
        values: G=3.205574081, H=2.252697311
    J  =B$5*A87+C$5   <- as written in J87  (pattern 3 of 4 in this row)
        values: J=0.7909878293
    K  =G$5*A87+H$5   <- as written in K87  (pattern 4 of 4 in this row)
        values: K=0.2252990755
    B,D:F,I  EMPTY (no value, no formula)
[88]
    A,C  =A87+1   <- as written in A88  (pattern 1 of 4 in this row)
        values: A=61, C=2054
    G:H  =exp(J88)+1   <- as written in G88  (pattern 2 of 4 in this row)
        values: G=3.168713293, H=2.212786675
    J  =B$5*A88+C$5   <- as written in J88  (pattern 3 of 4 in this row)
        values: J=0.7741340391
    K  =G$5*A88+H$5   <- as written in K88  (pattern 4 of 4 in this row)
        values: K=0.1929207492
    B,D:F,I  EMPTY (no value, no formula)
[89]
    A,C  =A88+1   <- as written in A89  (pattern 1 of 4 in this row)
        values: A=62, C=2055
    G:H  =exp(J89)+1   <- as written in G89  (pattern 2 of 4 in this row)
        values: G=3.132468543, H=2.174147583
    J  =B$5*A89+C$5   <- as written in J89  (pattern 3 of 4 in this row)
        values: J=0.7572802489
    K  =G$5*A89+H$5   <- as written in K89  (pattern 4 of 4 in this row)
        values: K=0.160542423
    B,D:F,I  EMPTY (no value, no formula)
[90]
    A,C  =A89+1   <- as written in A90  (pattern 1 of 4 in this row)
        values: A=63, C=2056
    G:H  =exp(J90)+1   <- as written in G90  (pattern 2 of 4 in this row)
        values: G=3.096829535, H=2.136739523
    J  =B$5*A90+C$5   <- as written in J90  (pattern 3 of 4 in this row)
        values: J=0.7404264588
    K  =G$5*A90+H$5   <- as written in K90  (pattern 4 of 4 in this row)
        values: K=0.1281640968
    B,D:F,I  EMPTY (no value, no formula)
[91]
    A,C  =A90+1   <- as written in A91  (pattern 1 of 4 in this row)
        values: A=64, C=2057
    G:H  =exp(J91)+1   <- as written in G91  (pattern 2 of 4 in this row)
        values: G=3.061786147, H=2.100523274
    J  =B$5*A91+C$5   <- as written in J91  (pattern 3 of 4 in this row)
        values: J=0.7235726686
    K  =G$5*A91+H$5   <- as written in K91  (pattern 4 of 4 in this row)
        values: K=0.09578577052
    B,D:F,I  EMPTY (no value, no formula)
[92]
    A,C  =A91+1   <- as written in A92  (pattern 1 of 4 in this row)
        values: A=65, C=2058
    G:H  =exp(J92)+1   <- as written in G92  (pattern 2 of 4 in this row)
        values: G=3.027328423, H=2.065460867
    J  =B$5*A92+C$5   <- as written in J92  (pattern 3 of 4 in this row)
        values: J=0.7067188784
    K  =G$5*A92+H$5   <- as written in K92  (pattern 4 of 4 in this row)
        values: K=0.06340744428
    B,D:F,I  EMPTY (no value, no formula)
[93]
    A,C  =A92+1   <- as written in A93  (pattern 1 of 4 in this row)
        values: A=66, C=2059
    G:H  =exp(J93)+1   <- as written in G93  (pattern 2 of 4 in this row)
        values: G=2.993446576, H=2.031515539
    J  =B$5*A93+C$5   <- as written in J93  (pattern 3 of 4 in this row)
        values: J=0.6898650882
    K  =G$5*A93+H$5   <- as written in K93  (pattern 4 of 4 in this row)
        values: K=0.03102911804
    B,D:F,I  EMPTY (no value, no formula)
[94]
    A,C  =A93+1   <- as written in A94  (pattern 1 of 4 in this row)
        values: A=67, C=2060
    G:H  =exp(J94)+1   <- as written in G94  (pattern 2 of 4 in this row)
        values: G=2.960130981, H=1.998651702
    J  =B$5*A94+C$5   <- as written in J94  (pattern 3 of 4 in this row)
        values: J=0.673011298
    K  =G$5*A94+H$5   <- as written in K94  (pattern 4 of 4 in this row)
        values: K=-0.001349208204
    B,D:F,I  EMPTY (no value, no formula)
[95]
    A,C  =A94+1   <- as written in A95  (pattern 1 of 4 in this row)
        values: A=68, C=2061
    G:H  =exp(J95)+1   <- as written in G95  (pattern 2 of 4 in this row)
        values: G=2.927372175, H=1.966834898
    J  =B$5*A95+C$5   <- as written in J95  (pattern 3 of 4 in this row)
        values: J=0.6561575078
    K  =G$5*A95+H$5   <- as written in K95  (pattern 4 of 4 in this row)
        values: K=-0.03372753445
    B,D:F,I  EMPTY (no value, no formula)
[96]
    A,C  =A95+1   <- as written in A96  (pattern 1 of 4 in this row)
        values: A=69, C=2062
    G:H  =exp(J96)+1   <- as written in G96  (pattern 2 of 4 in this row)
        values: G=2.895160853, H=1.93603177
    J  =B$5*A96+C$5   <- as written in J96  (pattern 3 of 4 in this row)
        values: J=0.6393037176
    K  =G$5*A96+H$5   <- as written in K96  (pattern 4 of 4 in this row)
        values: K=-0.06610586069
    B,D:F,I  EMPTY (no value, no formula)
[97]
    A,C  =A96+1   <- as written in A97  (pattern 1 of 4 in this row)
        values: A=70, C=2063
    G:H  =exp(J97)+1   <- as written in G97  (pattern 2 of 4 in this row)
        values: G=2.863487864, H=1.906210022
    J  =B$5*A97+C$5   <- as written in J97  (pattern 3 of 4 in this row)
        values: J=0.6224499274
    K  =G$5*A97+H$5   <- as written in K97  (pattern 4 of 4 in this row)
        values: K=-0.09848418693
    B,D:F,I  EMPTY (no value, no formula)
```
