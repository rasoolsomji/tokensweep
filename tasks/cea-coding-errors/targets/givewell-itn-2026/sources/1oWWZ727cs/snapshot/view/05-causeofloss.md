# CauseOfLoss

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="Share of nets given away after..." | J="Share of nets being discarded after.." | N="Share of nets with unknown fate after.."
[2] B="Net brand" | C="Net type" | D="Timing of campaign" | E="Number of nets in arm at baseline" | F="~6 months" [note] | G="12 months" | H="24 months" | I="36 months" | J="~6 months" [note] | K="12 months" | L="24 months" | M="36 months" | N="~6 months" [note] | O="12 months" | P="24 months" | Q="36 months"
[3] A="Benin" [note] | B="Interceptor G2" | C="Dual AI" | D="2020-23"
    E  entered values: E=820
    F  =109/E3   <- as written in F3  (pattern 1 of 4 in this row)  fmt 0%
        values: F=0.1329268293
    G  =201/E3   <- as written in G3  (pattern 2 of 4 in this row)  fmt 0%
        values: G=0.2451219512
    H  =271/E3   <- as written in H3  (pattern 3 of 4 in this row)  fmt 0%
        values: H=0.3304878049
    I  =540/E3   <- as written in I3  (pattern 4 of 4 in this row)  fmt 0%
        values: I=0.6585365854
[4] A="Benin" [note] | B="Royal Guard" | C="Dual AI" | D="2020-23"
    E  entered values: E=816
    F  =178/E4   <- as written in F4  (pattern 1 of 4 in this row)  fmt 0%
        values: F=0.2181372549
    G  =278/E4   <- as written in G4  (pattern 2 of 4 in this row)  fmt 0%
        values: G=0.3406862745
    H  =238/E4   <- as written in H4  (pattern 3 of 4 in this row)  fmt 0%
        values: H=0.2916666667
    I  =333/E4   <- as written in I4  (pattern 4 of 4 in this row)  fmt 0%
        values: I=0.4080882353
[5] A="Benin" [note] | B="Interceptor" | C="Standard" | D="2022-23"
    E  entered values: E=792
    F  =110/E5   <- as written in F5  (pattern 1 of 4 in this row)  fmt 0%
        values: F=0.1388888889
    G  =216/E5   <- as written in G5  (pattern 2 of 4 in this row)  fmt 0%
        values: G=0.2727272727
    H  =216/E5   <- as written in H5  (pattern 3 of 4 in this row)  fmt 0%
        values: H=0.2727272727
    I  =495/E5   <- as written in I5  (pattern 4 of 4 in this row)  fmt 0%
        values: I=0.625
[6] A="DRC" [note] | B="DuraNet" | C="Standard" | D="2016-19"
    E  entered values: E=409
    F:Q  entered values: F=0.076, G=0.162, H=0.234, I=0.287, J=0.002, K=0.015, L=0.117, M=0.259, N=0, O=0.032, P=0.033, Q=0.028  fmt 0%
[7] A="DRC" [note] | B="DawaPlus 2" | C="Standard"
    E  entered values: E=394
    F:Q  entered values: F=0.043, G=0.136, H=0.215, I=0.202, J=0, K=0.101, L=0.328, M=0.478, N=0, O=0.093, P=0.085, Q=0.081  fmt 0%
[8] A="Ghana" [note] | B="Olyset" | C="Standard" | D="2018-21"
    E  entered values: E=360
    F:Q  entered values: F=0.072, G=0.11, H=0.146, I=0.225, J=0.003, K=0.028, L=0.214, M=0.293, N=0, O=0.101, P=0.146, Q=0.18  fmt 0%
[9] A="Ghana" [note] | B="DawaPlus" | C="Standard" | D="2018-21"
    E  entered values: E=295
    F:Q  entered values: F=0.024, G=0.047, H=0.088, I=0.125, J=0, K=0.012, L=0.155, M=0.243, N=0.014, O=0.031, P=0.04, Q=0.051  fmt 0%
[10] A="Burkina Faso" [note] | B="Interceptor G2" | C="Dual AI" | D="2019-22"
    E  entered values: E=307
    F:Q  entered values: F=0.042, G=0.181, H=0.384, I=0.48, J=0, K=0.014, L=0.139, M=0.203, N=0, O=0, P=0.009, Q=0.02  fmt 0%
[11] A="Burkina Faso" [note] | B="Interceptor" | C="Standard"
    E  entered values: E=293
    F:Q  entered values: F=0.038, G=0.116, H=0.168, I=0.18, J=0, K=0.097, L=0.26, M=0.414, N=0, O=0.043, P=0.046, Q=0.046  fmt 0%
[12] A="Burkina Faso" [note] | B="PermaNet 3" | C="PBO"
    E  entered values: E=359
    F:Q  entered values: F=0.033, G=0.072, H=0.137, I=0.157, J=0, K=0.051, L=0.159, M=0.31, N=0, O=0.024, P=0.041, Q=0.072  fmt 0%
[13] A="Burundi" [note] | B="PermaNet 3" | C="PBO" | D="2020-22"
    E  entered values: E=348
    F:H,J:L,N:P  entered values: F=0.06, G=0.131, H=0.201, J=0.034, K=0.095, L=0.164, N=0.023, O=0.042, P=0.05  fmt 0%
    I,M  EMPTY (no value, no formula)
[14] A="Burundi" [note] | B="Yorkool" | C="Standard"
    E  entered values: E=352
    F:H,J:L,N:P  entered values: F=0.134, G=0.155, H=0.218, J=0.165, K=0.19, L=0.304, N=0.026, O=0.032, P=0.05  fmt 0%
    I,M  EMPTY (no value, no formula)
[15] A="Rwanda" [note] | B="PermaNet 3" | C="PBO" | D="2020-23"
    E  entered values: E=530
    F:Q  entered values: F=0.051, G=0.097, H=0.16, I=0.345, J=0.002, K=0.014, L=0.017, M=0.04, N=0.011, O=0.014, P=0.015, Q=0.044  fmt 0%
[16] A="Rwanda" [note] | B="Yahe LN" | C="Standard"
    E  entered values: E=536
    F:Q  entered values: F=0.049, G=0.1, H=0.153, I=0.256, J=0.004, K=0.008, L=0.01, M=0.048, N=0.007, O=0.012, P=0.016, Q=0.066  fmt 0%
[17] A="Rwanda" [note] | B="Interceptor G2" | C="Dual AI"
    E  entered values: E=556
    F:Q  entered values: F=0.023, G=0.068, H=0.202, I=0.345, J=0.002, K=0.035, L=0.051, M=0.072, N=0.011, O=0.021, P=0.022, Q=0.085  fmt 0%
[18] A="Rwanda" [note] | B="Olyset" | C="Standard"
    E  entered values: E=508
    F:Q  entered values: F=0.02, G=0.063, H=0.164, I=0.302, J=0.004, K=0.021, L=0.042, M=0.071, N=0.016, O=0.023, P=0.025, Q=0.059  fmt 0%
[19] A="Nigeria" [note] | B="DawaPlus 2" | C="Standard" | D="2015-18"
    E  =415+373+410   <- as written in E19  (pattern 1 of 13 in this row)
        values: E=1198
    F  =average(0.106,0.035,0.09)   <- as written in F19  (pattern 2 of 13 in this row)  fmt 0%
        values: F=0.077
    G  =average(0.19,0.0047,0.293)   <- as written in G19  (pattern 3 of 13 in this row)  fmt 0%
        values: G=0.1625666667
    H  =average(0.271,0.127,0.339)   <- as written in H19  (pattern 4 of 13 in this row)  fmt 0%
        values: H=0.2456666667
    I  =average(0.308,0.194)   <- as written in I19  (pattern 5 of 13 in this row)  fmt 0%
        values: I=0.251
    J  =average(0,0.3%,0.2%)   <- as written in J19  (pattern 6 of 13 in this row)  fmt 0%
        values: J=0.001666666667
    K  =average(1.3%, 0.3%,2.8%)   <- as written in K19  (pattern 7 of 13 in this row)  fmt 0%
        values: K=0.01466666667
    L  =average(10.1%,1.7%,10.1%)   <- as written in L19  (pattern 8 of 13 in this row)  fmt 0%
        values: L=0.073
    M  =average(20%,8.5%)   <- as written in M19  (pattern 9 of 13 in this row)  fmt 0%
        values: M=0.1425
    N  =average(1%,0.3%,0%)   <- as written in N19  (pattern 10 of 13 in this row)  fmt 0%
        values: N=0.004333333333
    O  =average(1.5%,0.3%,0%)   <- as written in O19  (pattern 11 of 13 in this row)  fmt 0%
        values: O=0.006
    P  =average(2.5%,0%,1.4%)   <- as written in P19  (pattern 12 of 13 in this row)  fmt 0%
        values: P=0.013
    Q  =average(1.4%,0%)   <- as written in Q19  (pattern 13 of 13 in this row)  fmt 0%
        values: Q=0.007
[21] F="Of total attrition, share of nets given away after..."
[22] F="~6 months" [note] | G="12 months" | H="24 months" | I="36 months"
[23] A="Benin" [note] | B="Interceptor G2" | C="Dual AI" | D="2020-23"
    E  entered values: E=820
    F  =109/122   <- as written in F23  (pattern 1 of 4 in this row)  fmt 0%
        values: F=0.893442623
    G  =201/247   <- as written in G23  (pattern 2 of 4 in this row)  fmt 0%
        values: G=0.8137651822
    H  =271/359   <- as written in H23  (pattern 3 of 4 in this row)  fmt 0%
        values: H=0.7548746518
    I  =540/655   <- as written in I23  (pattern 4 of 4 in this row)  fmt 0%
        values: I=0.8244274809
[24] A="Benin" [note] | B="Royal Guard" | C="Dual AI" | D="2020-23"
    E  entered values: E=816
    F  =178/181   <- as written in F24  (pattern 1 of 4 in this row)  fmt 0%
        values: F=0.9834254144
    G  =278/351   <- as written in G24  (pattern 2 of 4 in this row)  fmt 0%
        values: G=0.792022792
    H  =238/540   <- as written in H24  (pattern 3 of 4 in this row)  fmt 0%
        values: H=0.4407407407
    I  =333/756   <- as written in I24  (pattern 4 of 4 in this row)  fmt 0%
        values: I=0.4404761905
[25] A="Benin" [note] | B="Interceptor" | C="Standard" | D="2022-23"
    E  entered values: E=792
    F:G  entered values: F=0.85, G=0.6  fmt 0%
    H  =216/372   <- as written in H25  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.5806451613
    I  =495/638   <- as written in I25  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.775862069
[26] A="DRC" [note] | B="DuraNet" | C="Standard" | D="2016-19"
    E  entered values: E=409
    F:I  =F6/SUM(F6,J6,N6)   <- as written in F26  fmt 0%
        values: F=0.9743589744, G=0.7751196172, H=0.609375, I=0.5
[27] A="DRC" [note] | B="DawaPlus 2" | C="Standard"
    E  entered values: E=394
    F:I  =F7/SUM(F7,J7,N7)   <- as written in F27  fmt 0%
        values: F=1, G=0.4121212121, H=0.3423566879, I=0.2654402102
[28] A="Ghana" [note] | B="Olyset" | C="Standard" | D="2018-21"
    E  entered values: E=360
    F:I  =F8/SUM(F8,J8,N8)   <- as written in F28  fmt 0%
        values: F=0.96, G=0.460251046, H=0.2885375494, I=0.3223495702
[29] A="Ghana" [note] | B="DawaPlus" | C="Standard" | D="2018-21"
    E  entered values: E=295
    F:I  =F9/SUM(F9,J9,N9)   <- as written in F29  fmt 0%
        values: F=0.6315789474, G=0.5222222222, H=0.3109540636, I=0.2983293556
[30] A="Burkina Faso" [note] | B="Interceptor G2" | C="Dual AI" | D="2019-22"
    E  entered values: E=307
    F:I  =F10/SUM(F10,J10,N10)   <- as written in F30  fmt 0%
        values: F=1, G=0.9282051282, H=0.7218045113, I=0.6827880512
[31] A="Burkina Faso" [note] | B="Interceptor" | C="Standard"
    E  entered values: E=293
    F:I  =F11/SUM(F11,J11,N11)   <- as written in F31  fmt 0%
        values: F=1, G=0.453125, H=0.3544303797, I=0.28125
[32] A="Burkina Faso" [note] | B="PermaNet 3" | C="PBO"
    E  entered values: E=369
    F:I  =F12/SUM(F12,J12,N12)   <- as written in F32  fmt 0%
        values: F=1, G=0.4897959184, H=0.4065281899, I=0.2912801484
[33] A="Burundi" [note] | B="PermaNet 3" | C="PBO" | D="2020-22" | I="N/A"
    E  entered values: E=348
    F  =F13/13.8%   <- as written in F33  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.4347826087
    G:H  =G13/SUM(G13,K13,O13)   <- as written in G33  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.4888059701, H=0.4843373494
[34] A="Burundi" [note] | B="Yorkool" | C="Standard" | I="N/A"
    E  entered values: E=352
    F  =F14/33.2%   <- as written in F34  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.4036144578
    G:H  =G14/SUM(G14,K14,O14)   <- as written in G34  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.4111405836, H=0.3811188811
[35] A="Rwanda" [note] | B="PermaNet 3" | C="PBO" | D="2020-23"
    E  entered values: E=530
    F  =F15/7.1%   <- as written in F35  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.7183098592
    G:I  =G15/SUM(G15,K15,O15)   <- as written in G35  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.776, H=0.8333333333, I=0.8041958042
[36] A="Rwanda" [note] | B="Yahe LN" | C="Standard"
    E  entered values: E=536
    F:I  =F16/SUM(F16,J16,N16)   <- as written in F36  fmt 0%
        values: F=0.8166666667, G=0.8333333333, H=0.8547486034, I=0.6918918919
[37] A="Rwanda" [note] | B="Interceptor G2" | C="Dual AI"
    E  entered values: E=556
    F  =F17/4%   <- as written in F37  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.575
    G:I  =G17/SUM(G17,K17,O17)   <- as written in G37  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.5483870968, H=0.7345454545, I=0.687250996
[38] A="Rwanda" [note] | B="Olyset" | C="Standard"
    E  entered values: E=508
    F  =F18/3.9%   <- as written in F38  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.5128205128
    G:I  =G18/SUM(G18,K18,O18)   <- as written in G38  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.5887850467, H=0.70995671, I=0.6990740741
[39] A="Nigeria" [note] | B="DawaPlus 2" | C="Standard" | D="2015-18"
    E  =415+373+410   <- as written in E39  (pattern 1 of 2 in this row)
        values: E=1198
    F:I  =F19/SUM(F19,J19,N19)   <- as written in F39  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.9277108434, G=0.8872112061, H=0.7407035176, I=0.6267166042
[41] A="WEIGHTED AVERAGE" [note]
    F:H  =AVERAGE.WEIGHTED(F26:F39,$E26:$E39)   <- Google-only formula recovered from the export wrapper, as in F41; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.7895977098, G=0.6564310752, H=0.6063705844
    I  =SUMPRODUCT(I26:I39,$E26:$E39)/(SUM(E26:E32)+SUM(E35:E39))   <- as written in I41  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.5556501321
[42] A="MEDIAN"
    F:I  =MEDIAN(F26:F39)   <- as written in F42  fmt 0%
        values: F=0.872188755, G=0.5353046595, H=0.5468561747, I=0.5633583021
```
