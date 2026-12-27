# Detailed summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="India" | O="Kenya" | P="Vietnam" | Q="Nigeria" | AG="Pakistan"
[2] C="Madhya Pradesh" | D="Rajasthan" | E="Bihar" | F="Chhattisgarh" | G="Jharkhand" | H="Karnataka" | I="Telangana" | J="Tripura" | K="Uttar Pradesh" | L="Haryana" [note] | M="Uttarakhand" [note] | N="Overall" [note] | Q:R="Cross River" | S:T="Rivers" | U:V="Oyo" | W:X="Ogun" | Y:Z="Lagos" | AA="Cross River (Overall)" | AB="Rivers (Overall)" | AC="Oyo (Overall)" | AD="Ogun (Overall)" | AE="Lagos (Overall)" | AF="Overall" | AG="Islamabad Capital Territory (ICT)" | AH="Khyber Pakhtunkhwa (KP)" | AI="Punjab" | AJ="Overall"
[3] A="Costs, select years analyzed from 2014-2022" [note]
[4] B="Total costs for treatment rounds supported by Deworm the World" | L:M="-"
    C:K  =sumif('2019 Costs by treatment round'!$C$2:$AM$2,C2,'2019 Costs by treatment round'!$C$48:$AM$48)   <- as written in C4  (pattern 1 of 17 in this row)  fmt "$"#,##0
        values: C=20549775.6, D=20562547.25, E=27053139.64, F=7844343.707, G=6571826.767, H=4383661.046, I=9633655.115, J=2042535.939, K=27110655.94
    N  =sum(C4:K4)   <- as written in N4  (pattern 2 of 17 in this row)  fmt "$"#,##0
        values: N=125752141
    O  ='Costs by treatment round'!BI48   <- as written in O4  (pattern 3 of 17 in this row)  fmt "$"#,##0
        values: O=21471522.6
    P  ='2019 Costs by treatment round'!BJ48   <- as written in P4  (pattern 4 of 17 in this row)  fmt "$"#,##0
        values: P=1975286.218
    Q:R  =sumif('Costs by treatment round'!$BU$2:$DG$2,Q2,'Costs by treatment round'!$BU$48:$DG$48)*(Q12/sum($Q$12:$R$12))   <- as written in Q4  (pattern 5 of 17 in this row)  fmt "$"#,##0
        values: Q=2808037.993, R=291295.6254
    S:T  =sumif('Costs by treatment round'!$BU$2:$DG$2,S2,'Costs by treatment round'!$BU$48:$DG$48)*(S12/sum($S$12:$T$12))   <- as written in S4  (pattern 6 of 17 in this row)  fmt "$"#,##0
        values: S=3260899.299, T=850342.5125
    U:V  =sumif('Costs by treatment round'!$BU$2:$CY$2,U2,'Costs by treatment round'!$BU$48:$CY$48)*(U12/sum($U$12:$V$12))   <- as written in U4  (pattern 7 of 17 in this row)  fmt "$"#,##0
        values: U=2081027.917, V=1750767.238
    W:X  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,W2,'2019 Costs by treatment round'!$BM$48:$CH$48)*(W12/sum($W$12:$X$12))   <- as written in W4  (pattern 8 of 17 in this row)  fmt "$"#,##0
        values: W=1930278.37, X=264572.3032
    Y:Z  =sumif('Costs by treatment round'!$BU$2:$DG$2,Y2,'Costs by treatment round'!$BU$48:$DG$48)*(Y12/sum($Y$12:$Z$12))   <- as written in Y4  (pattern 9 of 17 in this row)  fmt "$"#,##0
        values: Y=1106498.864, Z=428188.2234
    AA  =sum(Q4:R4)   <- as written in AA4  (pattern 10 of 17 in this row)  fmt "$"#,##0
        values: AA=3099333.619
    AB  =sum(S4:T4)   <- as written in AB4  (pattern 11 of 17 in this row)  fmt "$"#,##0
        values: AB=4111241.812
    AC  =sum(U4:V4)   <- as written in AC4  (pattern 12 of 17 in this row)  fmt "$"#,##0
        values: AC=3831795.155
    AD  =sum(W4:X4)   <- as written in AD4  (pattern 13 of 17 in this row)  fmt "$"#,##0
        values: AD=2194850.673
    AE  =sum(Y4:Z4)   <- as written in AE4  (pattern 14 of 17 in this row)  fmt "$"#,##0
        values: AE=1534687.087
    AF  =sum(Q4:Z4)   <- as written in AF4  (pattern 15 of 17 in this row)  fmt "$"#,##0
        values: AF=14771908.35
    AG:AI  =sumif('Costs by treatment round'!$DM$2:$EH$2,AG2,'Costs by treatment round'!$DM$48:$EH$48)   <- as written in AG4  (pattern 16 of 17 in this row)  fmt "$"#,##0
        values: AG=353265.7061, AH=6030761.041, AI=1008233.582
    AJ  =sum(AG4:AI4)   <- as written in AJ4  (pattern 17 of 17 in this row)  fmt "$"#,##0
        values: AJ=7392260.33
[5] B="Total costs covered by Deworm the World" | L:M="-"
    C:K  =sumif('2019 Costs by treatment round'!$C$2:$AM$2,C2,'2019 Costs by treatment round'!$C$37:$AM$37)   <- as written in C5  (pattern 1 of 17 in this row)  fmt "$"#,##0
        values: C=2091103.536, D=1649368.527, E=2586912.749, F=1617382.66, G=996822.0001, H=267221.6715, I=1587657.79, J=682481.9315, K=2904380.54
    N  =sum(C5:K5)   <- as written in N5  (pattern 2 of 17 in this row)  fmt "$"#,##0
        values: N=14383331.4
    O  ='Costs by treatment round'!BI37   <- as written in O5  (pattern 3 of 17 in this row)  fmt "$"#,##0
        values: O=13094113.2
    P  ='2019 Costs by treatment round'!BJ41   <- as written in P5  (pattern 4 of 17 in this row)  fmt "$"#,##0
        values: P=401974.746
    Q:R  =sumif('Costs by treatment round'!$BU$2:$DG$2,Q2,'Costs by treatment round'!$BU$37:$DG$37)*(Q12/sum($Q$12:$R$12))   <- as written in Q5  (pattern 5 of 17 in this row)  fmt "$"#,##0
        values: Q=1677540.556, R=174021.9422
    S:T  =sumif('Costs by treatment round'!$BU$2:$DG$2,S2,'Costs by treatment round'!$BU$37:$DG$37)*(S12/sum($S$12:$T$12))   <- as written in S5  (pattern 6 of 17 in this row)  fmt "$"#,##0
        values: S=2050427.595, T=534688.6219
    U:V  =sumif('Costs by treatment round'!$BU$2:$CY$2,U2,'Costs by treatment round'!$BU$37:$CY$37)*(U12/sum($U$12:$V$12))   <- as written in U5  (pattern 7 of 17 in this row)  fmt "$"#,##0
        values: U=1266179.749, V=1065236.08
    W:X  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,W2,'2019 Costs by treatment round'!$BM$37:$CH$37)*(W12/sum($W$12:$X$12))   <- as written in W5  (pattern 8 of 17 in this row)  fmt "$"#,##0
        values: W=1210352.716, X=165896.1789
    Y:Z  =sumif('Costs by treatment round'!$BU$2:$DG$2,Y2,'Costs by treatment round'!$BU$37:$DG$37)*(Y12/sum($Y$12:$Z$12))   <- as written in Y5  (pattern 9 of 17 in this row)  fmt "$"#,##0
        values: Y=728258.5891, Z=281818.4109
    AA  =sum(Q5:R5)   <- as written in AA5  (pattern 10 of 17 in this row)  fmt "$"#,##0
        values: AA=1851562.498
    AB  =sum(S5:T5)   <- as written in AB5  (pattern 11 of 17 in this row)  fmt "$"#,##0
        values: AB=2585116.217
    AC  =sum(U5:V5)   <- as written in AC5  (pattern 12 of 17 in this row)  fmt "$"#,##0
        values: AC=2331415.829
    AD  =sum(W5:X5)   <- as written in AD5  (pattern 13 of 17 in this row)  fmt "$"#,##0
        values: AD=1376248.895
    AE  =sum(Y5:Z5)   <- as written in AE5  (pattern 14 of 17 in this row)  fmt "$"#,##0
        values: AE=1010077
    AF  =sum(Q5:Z5)   <- as written in AF5  (pattern 15 of 17 in this row)  fmt "$"#,##0
        values: AF=9154420.439
    AG:AI  =sumif('Costs by treatment round'!$DM$2:$EH$2,AG2,'Costs by treatment round'!$DM$37:$EH$37)   <- as written in AG5  (pattern 16 of 17 in this row)  fmt "$"#,##0
        values: AG=241276.3943, AH=1801050.943, AI=126791.1658
    AJ  =sum(AG5:AI5)   <- as written in AJ5  (pattern 17 of 17 in this row)  fmt "$"#,##0
        values: AJ=2169118.503
[6] B="Total costs covered by Deworm the World's partners (excluding donated drugs)" | L:M="-"
    C:K  =sumif('2019 Costs by treatment round'!$C$2:$AM$2,C2,'2019 Costs by treatment round'!$C$42:$AM$42)-C7   <- as written in C6  (pattern 1 of 22 in this row)  fmt "$"#,##0
        values: C=2272.727273, D=0, E=0, F=0, G=26470.90474, H=5823.599043, I=75, J=0, K=0
    N  =sum(C6:K6)   <- as written in N6  (pattern 2 of 22 in this row)  fmt "$"#,##0
        values: N=34642.23106
    O  ='Costs by treatment round'!BI42-'Costs by treatment round'!BI13   <- as written in O6  (pattern 3 of 22 in this row)  fmt "$"#,##0
        values: O=494288.5024
    P  ='2019 Costs by treatment round'!BJ42-'2019 Costs by treatment round'!BJ13   <- as written in P6  (pattern 4 of 22 in this row)  fmt "$"#,##0
        values: P=271132.8923
    Q  =(sumif('Costs by treatment round'!BU2:DG2,Q2,'Costs by treatment round'!BU42:DG42)-sumif('Costs by treatment round'!BU2:DG2,Q2,'Costs by treatment round'!BU13:DG13))*(Q12/sum(Q12:R12))   <- as written in Q6  (pattern 5 of 22 in this row)  fmt "$"#,##0
        values: Q=90707.73374
    R  =(sumif('Costs by treatment round'!BU2:DG2,R2,'Costs by treatment round'!BU42:DG42)-sumif('Costs by treatment round'!BU2:DG2,R2,'Costs by treatment round'!BU13:DG13))*(R12/sum(Q12:R12))   <- as written in R6  (pattern 6 of 22 in this row)  fmt "$"#,##0
        values: R=9409.689646
    S  =(sumif('Costs by treatment round'!BU2:DG2,S2,'Costs by treatment round'!BU42:DG42)-sumif('Costs by treatment round'!BU2:DG2,S2,'Costs by treatment round'!BU13:DG13))*(S12/sum(S12:T12))   <- as written in S6  (pattern 7 of 22 in this row)  fmt "$"#,##0
        values: S=63561.17802
    T  =(sumif('Costs by treatment round'!BU2:DG2,T2,'Costs by treatment round'!BU42:DG42)-sumif('Costs by treatment round'!BU2:DG2,T2,'Costs by treatment round'!BU13:DG13))*(T12/sum(S12:T12))   <- as written in T6  (pattern 8 of 22 in this row)  fmt "$"#,##0
        values: T=16574.80555
    U  =(sumif('Costs by treatment round'!BU2:CY2,U2,'Costs by treatment round'!BU42:CY42)-sumif('Costs by treatment round'!BU2:CY2,U2,'Costs by treatment round'!BU13:CY13))*(U12/sum(U12:V12))   <- as written in U6  (pattern 9 of 22 in this row)  fmt "$"#,##0
        values: U=18733.24821
    V  =(sumif('Costs by treatment round'!BU2:CY2,V2,'Costs by treatment round'!BU42:CY42)-sumif('Costs by treatment round'!BU2:CY2,V2,'Costs by treatment round'!BU13:CY13))*(V12/sum(U12:V12))   <- as written in V6  (pattern 10 of 22 in this row)  fmt "$"#,##0
        values: V=15760.26777
    W  =(sumif('2019 Costs by treatment round'!BM2:CH2,W2,'2019 Costs by treatment round'!BM42:CH42)-sumif('2019 Costs by treatment round'!$BM$2:$CH$2,W2,'2019 Costs by treatment round'!$BM$13:$CH$13))*(W12/sum(W12:X12))   <- as written in W6  (pattern 11 of 22 in this row)  fmt "$"#,##0
        values: W=0
    X  =(sumif('2019 Costs by treatment round'!BM2:CH2,X2,'2019 Costs by treatment round'!BM42:CH42)-sumif('2019 Costs by treatment round'!$BM$2:$CH$2,X2,'2019 Costs by treatment round'!$BM$13:$CH$13))*(X12/sum(W12:X12))   <- as written in X6  (pattern 12 of 22 in this row)  fmt "$"#,##0
        values: X=0
    Y  =(sumif('Costs by treatment round'!BU2:DG2,Y2,'Costs by treatment round'!BU42:DG42)-sumif('Costs by treatment round'!BU2:DG2,Y2,'Costs by treatment round'!BU13:DG13))*(Y12/sum(Y12:Z12))   <- as written in Y6  (pattern 13 of 22 in this row)  fmt "$"#,##0
        values: Y=0
    Z  =(sumif('Costs by treatment round'!BU2:DG2,Z2,'Costs by treatment round'!BU42:DG42)-sumif('Costs by treatment round'!BU2:DG2,Z2,'Costs by treatment round'!BU13:DG13))*(Z12/sum(Y12:Z12))   <- as written in Z6  (pattern 14 of 22 in this row)  fmt "$"#,##0
        values: Z=0
    AA  =sum(Q6:R6)   <- as written in AA6  (pattern 15 of 22 in this row)  fmt "$"#,##0
        values: AA=100117.4234
    AB  =sum(S6:T6)   <- as written in AB6  (pattern 16 of 22 in this row)  fmt "$"#,##0
        values: AB=80135.98358
    AC  =sum(U6:V6)   <- as written in AC6  (pattern 17 of 22 in this row)  fmt "$"#,##0
        values: AC=34493.51598
    AD  =sum(W6:X6)   <- as written in AD6  (pattern 18 of 22 in this row)  fmt "$"#,##0
        values: AD=0
    AE  =sum(Y6:Z6)   <- as written in AE6  (pattern 19 of 22 in this row)  fmt "$"#,##0
        values: AE=0
    AF  =sum(Q6:Z6)   <- as written in AF6  (pattern 20 of 22 in this row)  fmt "$"#,##0
        values: AF=214746.9229
    AG:AI  =sumif('Costs by treatment round'!$DM$2:$EH$2,AG2,'Costs by treatment round'!$DM$42:$EH$42)-AG7   <- as written in AG6  (pattern 21 of 22 in this row)  fmt "$"#,##0
        values: AG=0, AH=2052199.959, AI=529704.1817
    AJ  =sum(AG6:AI6)   <- as written in AJ6  (pattern 22 of 22 in this row)  fmt "$"#,##0
        values: AJ=2581904.141
[7] B="Total costs of donated drugs" | L:M="-"
    C:K  =sumif('2019 Costs by treatment round'!$C$2:$AM$2,C2,'2019 Costs by treatment round'!$C$13:$AM$13)   <- as written in C7  (pattern 1 of 18 in this row)  fmt "$"#,##0
        values: C=474620.9305, D=613425.2473, E=1699108.364, F=138521.9598, G=158641.9697, H=65118.51408, I=0, J=65430.49697, K=852870.4801
    N  =sum(C7:K7)   <- as written in N7  (pattern 2 of 18 in this row)  fmt "$"#,##0
        values: N=4067737.962
    O  ='Costs by treatment round'!BI13   <- as written in O7  (pattern 3 of 18 in this row)  fmt "$"#,##0
        values: O=1231700.763
    P  ='2019 Costs by treatment round'!BJ13   <- as written in P7  (pattern 4 of 18 in this row)  fmt "$"#,##0
        values: P=131621.2932
    Q,S,Y  =sumif('Costs by treatment round'!$BU$2:$DG$2,Q2,'Costs by treatment round'!$BU$13:$DG$13)*(Q12/sum(Q12:R12))   <- as written in Q7  (pattern 5 of 18 in this row)  fmt "$"#,##0
        values: Q=193719.5516, S=168640.7225, Y=46290.64364
    R,T,Z  =sumif('Costs by treatment round'!$BU$2:$DG$2,R2,'Costs by treatment round'!$BU$13:$DG$13)*(R12/sum(Q12:R12))   <- as written in R7  (pattern 6 of 18 in this row)  fmt "$"#,##0
        values: R=20095.76012, T=43976.32753, Z=17913.35636
    U  =sumif('Costs by treatment round'!$BU$2:$CY$2,U2,'Costs by treatment round'!$BU$13:$CY$13)*(U12/sum(U12:V12))   <- as written in U7  (pattern 7 of 18 in this row)  fmt "$"#,##0
        values: U=171806.3042
    V  =sumif('Costs by treatment round'!$BU$2:$CY$2,V2,'Costs by treatment round'!$BU$13:$CY$13)*(V12/sum(U12:V12))   <- as written in V7  (pattern 8 of 18 in this row)  fmt "$"#,##0
        values: V=144540.5158
    W  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,W2,'2019 Costs by treatment round'!$BM$13:$CH$13)*(W12/sum(W12:X12))   <- as written in W7  (pattern 9 of 18 in this row)  fmt "$"#,##0
        values: W=140842.0319
    X  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,X2,'2019 Costs by treatment round'!$BM$13:$CH$13)*(X12/sum(W12:X12))   <- as written in X7  (pattern 10 of 18 in this row)  fmt "$"#,##0
        values: X=19304.41813
    AA  =sum(Q7:R7)   <- as written in AA7  (pattern 11 of 18 in this row)  fmt "$"#,##0
        values: AA=213815.3117
    AB  =sum(S7:T7)   <- as written in AB7  (pattern 12 of 18 in this row)  fmt "$"#,##0
        values: AB=212617.05
    AC  =sum(U7:V7)   <- as written in AC7  (pattern 13 of 18 in this row)  fmt "$"#,##0
        values: AC=316346.82
    AD  =sum(W7:X7)   <- as written in AD7  (pattern 14 of 18 in this row)  fmt "$"#,##0
        values: AD=160146.45
    AE  =sum(Y7:Z7)   <- as written in AE7  (pattern 15 of 18 in this row)  fmt "$"#,##0
        values: AE=64204
    AF  =sum(Q7:Z7)   <- as written in AF7  (pattern 16 of 18 in this row)  fmt "$"#,##0
        values: AF=967129.6317
    AG:AI  =sumif('Costs by treatment round'!$DM$2:$EH$2,AG2,'Costs by treatment round'!$DM$13:$EH$13)   <- as written in AG7  (pattern 17 of 18 in this row)  fmt "$"#,##0
        values: AG=6009.6, AH=359566.5274, AI=49268.16
    AJ  =sum(AG7:AI7)   <- as written in AJ7  (pattern 18 of 18 in this row)  fmt "$"#,##0
        values: AJ=414844.2874
[8] B="Total government financial costs" | L:M="-"
    C:K  =sumif('2019 Costs by treatment round'!$C$2:$AM$2,C2,'2019 Costs by treatment round'!$C$43:$AM$43)   <- as written in C8  (pattern 1 of 18 in this row)  fmt "$"#,##0
        values: C=3320963.444, D=1972169.856, E=2519941.986, F=1156889.432, G=1170045.209, H=674750.0973, I=1827305.661, J=707348.3972, K=4837686.281
    N  =sum(C8:K8)   <- as written in N8  (pattern 2 of 18 in this row)  fmt "$"#,##0
        values: N=18187100.36
    O  ='Costs by treatment round'!BI43   <- as written in O8  (pattern 3 of 18 in this row)  fmt "$"#,##0
        values: O=209963.6487
    P  ='2019 Costs by treatment round'!BJ43   <- as written in P8  (pattern 4 of 18 in this row)  fmt "$"#,##0
        values: P=577971.4208
    Q,S,Y  =sumif('Costs by treatment round'!$BU$2:$DG$2,Q2,'Costs by treatment round'!$BU$43:$DG$43)*(Q12/sum(Q12:R12))   <- as written in Q8  (pattern 5 of 18 in this row)  fmt "$"#,##0
        values: Q=3658.482375, S=0, Y=0
    R,T,Z  =sumif('Costs by treatment round'!$BU$2:$DG$2,R2,'Costs by treatment round'!$BU$43:$DG$43)*(R12/sum(Q12:R12))   <- as written in R8  (pattern 6 of 18 in this row)  fmt "$"#,##0
        values: R=379.5176254, T=0, Z=0
    U  =sumif('Costs by treatment round'!$BU$2:$CY$2,U2,'Costs by treatment round'!$BU$43:$CY$43)*(U12/sum(U12:V12))   <- as written in U8  (pattern 7 of 18 in this row)  fmt "$"#,##0
        values: U=0
    V  =sumif('Costs by treatment round'!$BU$2:$CY$2,V2,'Costs by treatment round'!$BU$43:$CY$43)*(V12/sum(U12:V12))   <- as written in V8  (pattern 8 of 18 in this row)  fmt "$"#,##0
        values: V=0
    W  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,W2,'2019 Costs by treatment round'!$BM$43:$CH$43)*(W12/sum(W12:X12))   <- as written in W8  (pattern 9 of 18 in this row)  fmt "$"#,##0
        values: W=0
    X  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,X2,'2019 Costs by treatment round'!$BM$43:$CH$43)*(X12/sum(W12:X12))   <- as written in X8  (pattern 10 of 18 in this row)  fmt "$"#,##0
        values: X=0
    AA  =sum(Q8:R8)   <- as written in AA8  (pattern 11 of 18 in this row)  fmt "$"#,##0
        values: AA=4038
    AB  =sum(S8:T8)   <- as written in AB8  (pattern 12 of 18 in this row)  fmt "$"#,##0
        values: AB=0
    AC  =sum(U8:V8)   <- as written in AC8  (pattern 13 of 18 in this row)  fmt "$"#,##0
        values: AC=0
    AD  =sum(W8:X8)   <- as written in AD8  (pattern 14 of 18 in this row)  fmt "$"#,##0
        values: AD=0
    AE  =sum(Y8:Z8)   <- as written in AE8  (pattern 15 of 18 in this row)  fmt "$"#,##0
        values: AE=0
    AF  =sum(Q8:Z8)   <- as written in AF8  (pattern 16 of 18 in this row)  fmt "$"#,##0
        values: AF=4038
    AG:AI  =sumif('Costs by treatment round'!$DM$2:$EH$2,AG2,'Costs by treatment round'!$DM$43:$EH$43)   <- as written in AG8  (pattern 17 of 18 in this row)  fmt "$"#,##0
        values: AG=0, AH=0, AI=0
    AJ  =sum(AG8:AI8)   <- as written in AJ8  (pattern 18 of 18 in this row)  fmt "$"#,##0
        values: AJ=0
[9] B="Total costs of government staff time" | L:M="-"
    C:K  =sumif('2019 Costs by treatment round'!$C$2:$AM$2,C2,'2019 Costs by treatment round'!$C$44:$AM$44)   <- as written in C9  (pattern 1 of 18 in this row)  fmt "$"#,##0
        values: C=14660814.97, D=16327583.62, E=20247176.54, F=4931549.656, G=4219846.683, H=3370747.165, I=6218616.664, J=587275.1132, K=18515718.64
    N  =sum(C9:K9)   <- as written in N9  (pattern 2 of 18 in this row)  fmt "$"#,##0
        values: N=89079329.05
    O  ='Costs by treatment round'!BI44   <- as written in O9  (pattern 3 of 18 in this row)  fmt "$"#,##0
        values: O=6441456.479
    P  ='2019 Costs by treatment round'!BJ44   <- as written in P9  (pattern 4 of 18 in this row)  fmt "$"#,##0
        values: P=592585.8653
    Q,S,Y  =sumif('Costs by treatment round'!$BU$2:$DG$2,Q2,'Costs by treatment round'!$BU$44:$DG$44)*(Q12/sum(Q12:R12))   <- as written in Q9  (pattern 5 of 18 in this row)  fmt "$"#,##0
        values: Q=842411.6698, S=978269.8041, Y=331949.631
    R,T,Z  =sumif('Costs by treatment round'!$BU$2:$DG$2,R2,'Costs by treatment round'!$BU$44:$DG$44)*(R12/sum(Q12:R12))   <- as written in R9  (pattern 6 of 18 in this row)  fmt "$"#,##0
        values: R=87388.71582, T=255102.7575, Z=128456.4561
    U  =sumif('Costs by treatment round'!$BU$2:$CY$2,U2,'Costs by treatment round'!$BU$44:$CY$44)*(U12/sum(U12:V12))   <- as written in U9  (pattern 7 of 18 in this row)  fmt "$"#,##0
        values: U=624308.6163
    V  =sumif('Costs by treatment round'!$BU$2:$CY$2,V2,'Costs by treatment round'!$BU$44:$CY$44)*(V12/sum(U12:V12))   <- as written in V9  (pattern 8 of 18 in this row)  fmt "$"#,##0
        values: V=525230.3743
    W  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,W2,'2019 Costs by treatment round'!$BM$44:$CH$44)*(W12/sum(W12:X12))   <- as written in W9  (pattern 9 of 18 in this row)  fmt "$"#,##0
        values: W=579083.6218
    X  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,X2,'2019 Costs by treatment round'!$BM$44:$CH$44)*(X12/sum(W12:X12))   <- as written in X9  (pattern 10 of 18 in this row)  fmt "$"#,##0
        values: X=79371.70615
    AA  =sum(Q9:R9)   <- as written in AA9  (pattern 11 of 18 in this row)  fmt "$"#,##0
        values: AA=929800.3856
    AB  =sum(S9:T9)   <- as written in AB9  (pattern 12 of 18 in this row)  fmt "$"#,##0
        values: AB=1233372.562
    AC  =sum(U9:V9)   <- as written in AC9  (pattern 13 of 18 in this row)  fmt "$"#,##0
        values: AC=1149538.991
    AD  =sum(W9:X9)   <- as written in AD9  (pattern 14 of 18 in this row)  fmt "$"#,##0
        values: AD=658455.3279
    AE  =sum(Y9:Z9)   <- as written in AE9  (pattern 15 of 18 in this row)  fmt "$"#,##0
        values: AE=460406.0871
    AF  =sum(Q9:Z9)   <- as written in AF9  (pattern 16 of 18 in this row)  fmt "$"#,##0
        values: AF=4431573.353
    AG:AI  =sumif('Costs by treatment round'!$DM$2:$EH$2,AG2,'Costs by treatment round'!$DM$44:$EH$44)   <- as written in AG9  (pattern 17 of 18 in this row)  fmt "$"#,##0
        values: AG=105979.7118, AH=1817943.612, AI=302470.0746
    AJ  =sum(AG9:AI9)   <- as written in AJ9  (pattern 18 of 18 in this row)  fmt "$"#,##0
        values: AJ=2226393.399
[10] B="Total check" | L:N="-"
    C:K,O:AJ  =if(sum(C5:C9)=C4,"PASS","FAIL")   <- as written in C10
        values: C=PASS, D=PASS, E=PASS, F=PASS, G=PASS, H=PASS, I=PASS, J=PASS, K=PASS, O=PASS, P=PASS, Q=PASS, R=PASS, S=PASS, T=PASS, U=PASS, V=PASS, W=PASS, X=PASS, Y=PASS, Z=PASS, AA=PASS, AB=PASS, AC=PASS, AD=PASS, AE=PASS, AF=PASS, AG=PASS, AH=PASS, AI=PASS, AJ=PASS
[11] A="Treatment rounds"
[12] B="Total adjusted child-rounds of deworming delivered, select years analyzed from 2014-2022"
    C  =sum('India - No. of children deworme'!W34:Z34)   <- as written in C12  (pattern 1 of 29 in this row)  fmt #,##0
        values: C=57539568.76
    D  =sum('India - No. of children deworme'!AA34:AD34)   <- as written in D12  (pattern 2 of 29 in this row)  fmt #,##0
        values: D=64081166.2
    E  =sum('India - No. of children deworme'!C34:H34)   <- as written in E12  (pattern 3 of 29 in this row)  fmt #,##0
        values: E=158928928.5
    F  =sum('India - No. of children deworme'!I34:N34)   <- as written in F12  (pattern 4 of 29 in this row)  fmt #,##0
        values: F=38709886.34
    G  =sum('India - No. of children deworme'!Q34:T34)   <- as written in G12  (pattern 5 of 29 in this row)  fmt #,##0
        values: G=33123418.98
    H  =sum('India - No. of children deworme'!U34:V34)   <- as written in H12  (pattern 6 of 29 in this row)  fmt #,##0
        values: H=26458466.15
    I  =sum('India - No. of children deworme'!AE34:AJ34)   <- as written in I12  (pattern 7 of 29 in this row)  fmt #,##0
        values: I=48812637.22
    J  =sum('India - No. of children deworme'!AK34:AO34)   <- as written in J12  (pattern 8 of 29 in this row)  fmt #,##0
        values: J=4609778.766
    K  =sum('India - No. of children deworme'!AP34:AU34)   <- as written in K12  (pattern 9 of 29 in this row)  fmt #,##0
        values: K=145337959.5
    L  =sum('India - No. of children deworme'!O34:P34)   <- as written in L12  (pattern 10 of 29 in this row)  fmt #,##0
        values: L=13200812.01
    M  =sum('India - No. of children deworme'!AV34:AW34)   <- as written in M12  (pattern 11 of 29 in this row)  fmt #,##0
        values: M=5043570.705
    N  =sum(C12:K12)   <- as written in N12  (pattern 12 of 29 in this row)  fmt #,##0
        values: N=577601810.4
    O  =sum('Kenya - No. of children deworme'!C15:I15)   <- as written in O12  (pattern 13 of 29 in this row)  fmt #,##0
        values: O=33157049.66
    P  =sum('Vietnam - no. of children dewor'!B7:E7)   <- as written in P12  (pattern 14 of 29 in this row)  fmt #,##0
        values: P=2911742.768
    Q:R  =sumif('Nigeria - No. of children dewor'!$B$4:$L$4,Q14,'Nigeria - No. of children dewor'!$B$9:$L$9)   <- as written in Q12  (pattern 15 of 29 in this row)  fmt #,##0
        values: Q=2562747.109, R=265850.0433
    S:T  =sumif('Nigeria - No. of children dewor'!$M$4:$AC$4,S14,'Nigeria - No. of children dewor'!$M$9:$AC$9)   <- as written in S12  (pattern 16 of 29 in this row)  fmt #,##0
        values: S=4898630.906, T=1277412.68
    U:V  =sumif('Nigeria - No. of children dewor'!$AD$4:$AO$4,U14,'Nigeria - No. of children dewor'!$AD$9:$AO$9)   <- as written in U12  (pattern 17 of 29 in this row)  fmt #,##0
        values: U=3415282.843, V=2873274.914
    W:X  =sumif('2019 Nigeria - No. of children '!$AA$4:$AF$4,W14,'2019 Nigeria - No. of children '!$AA$9:$AF$9)   <- as written in W12  (pattern 18 of 29 in this row)  fmt #,##0
        values: W=1352929.618, X=185438.3858
    Y:Z  =sumif('Nigeria - No. of children dewor'!$BD$4:$BH$4,Y14,'Nigeria - No. of children dewor'!$BD$9:$BH$9)   <- as written in Y12  (pattern 19 of 29 in this row)  fmt #,##0
        values: Y=1154757.228, Z=446863.04
    AA  =sum(Q12:R12)   <- as written in AA12  (pattern 20 of 29 in this row)  fmt #,##0
        values: AA=2828597.153
    AB  =sum(S12:T12)   <- as written in AB12  (pattern 21 of 29 in this row)  fmt #,##0
        values: AB=6176043.586
    AC  =sum(U12:V12)   <- as written in AC12  (pattern 22 of 29 in this row)  fmt #,##0
        values: AC=6288557.758
    AD  =sum(W12:X12)   <- as written in AD12  (pattern 23 of 29 in this row)  fmt #,##0
        values: AD=1538368.004
    AE  =sum(Y12:Z12)   <- as written in AE12  (pattern 24 of 29 in this row)  fmt #,##0
        values: AE=1601620.268
    AF  =sum(Q12:Z12)   <- as written in AF12  (pattern 25 of 29 in this row)  fmt #,##0
        values: AF=18433186.77
    AG  =sum('Pakistan - No. of children dewo'!B8:C8)   <- as written in AG12  (pattern 26 of 29 in this row)  fmt #,##0
        values: AG=307898.387
    AH  =sum('Pakistan - No. of children dewo'!G8:I8)   <- as written in AH12  (pattern 27 of 29 in this row)  fmt #,##0
        values: AH=10802561.34
    AI  =sum('Pakistan - No. of children dewo'!J8)   <- as written in AI12  (pattern 28 of 29 in this row)  fmt #,##0
        values: AI=1519633.074
    AJ  =sum(AG12:AI12)   <- as written in AJ12  (pattern 29 of 29 in this row)  fmt #,##0
        values: AJ=12630092.8
[13] B="Total check" | C:N="-" | Q:AF="-"
    O  =if(O12=sum('Kenya - No. of children deworme'!C15:I15),"PASS","FAIL")   <- as written in O13  (pattern 1 of 6 in this row)
        values: O=PASS
    P  =if(P12=sum('Vietnam - no. of children dewor'!B7:E7),"PASS","FAIL")   <- as written in P13  (pattern 2 of 6 in this row)
        values: P=PASS
    AG  =if(AG12=sum('Pakistan - No. of children dewo'!B8:C8),"PASS","FAIL")   <- as written in AG13  (pattern 3 of 6 in this row)
        values: AG=PASS
    AH  =if(AH12=sum('Pakistan - No. of children dewo'!G8:I8),"PASS","FAIL")   <- as written in AH13  (pattern 4 of 6 in this row)
        values: AH=PASS
    AI  =if(AI12=sum('Pakistan - No. of children dewo'!J8),"PASS","FAIL")   <- as written in AI13  (pattern 5 of 6 in this row)
        values: AI=PASS
    AJ  =if(AJ12=sum('Pakistan - No. of children dewo'!B8:J8),"PASS","FAIL")   <- as written in AJ13  (pattern 6 of 6 in this row)
        values: AJ=PASS
[14] B="Expected treatment rounds per year for future programs" [note] | N="-" | AA:AF="-"
    C:M,O:Z,AG:AJ  entered values: C=1, D=1, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2, M=2, O=1, P=1, Q=1, R=2, S=1, T=2, U=1, V=2, W=1, X=2, Y=1, Z=2, AG=1, AH=1, AI=1, AJ=1
[15] B="Total children dewormed per year"
    C:M,O:X,Z,AG:AI  =C12/C14   <- as written in C15  (pattern 1 of 10 in this row)  fmt #,##0
        values: C=57539568.76, D=64081166.2, E=79464464.25, F=19354943.17, G=16561709.49, H=13229233.07, I=24406318.61, J=2304889.383, K=72668979.75, L=6600406.006, M=2521785.352, O=33157049.66, P=2911742.768, Q=2562747.109, R=132925.0216, S=4898630.906, T=638706.3399, U=3415282.843, V=1436637.457, W=1352929.618, X=92719.19291, Z=223431.52, AG=307898.387, AH=10802561.34, AI=1519633.074
    N  =sum(C15:M15)   <- as written in N15  (pattern 2 of 10 in this row)  fmt #,##0
        values: N=358733464
    Y  =Y12   <- as written in Y15  (pattern 3 of 10 in this row)  fmt #,##0
        values: Y=1154757.228
    AA  =sum(Q15:R15)   <- as written in AA15  (pattern 4 of 10 in this row)  fmt #,##0
        values: AA=2695672.131
    AB  =sum(S15:T15)   <- as written in AB15  (pattern 5 of 10 in this row)  fmt #,##0
        values: AB=5537337.246
    AC  =sum(U15:V15)   <- as written in AC15  (pattern 6 of 10 in this row)  fmt #,##0
        values: AC=4851920.301
    AD  =sum(W15:X15)   <- as written in AD15  (pattern 7 of 10 in this row)  fmt #,##0
        values: AD=1445648.811
    AE  =sum(Y15:Z15)   <- as written in AE15  (pattern 8 of 10 in this row)  fmt #,##0
        values: AE=1378188.748
    AF  =sum(Q15:Z15)   <- as written in AF15  (pattern 9 of 10 in this row)  fmt #,##0
        values: AF=15908767.24
    AJ  =sum(AG15:AI15)   <- as written in AJ15  (pattern 10 of 10 in this row)  fmt #,##0
        values: AJ=12630092.8
[16] A="Cost per child dewormed per year estimates"
[17] B="Total cost per child dewormed per year"
    C:K,O:Z  =C4/(C$12/C$14)   <- as written in C17  (pattern 1 of 14 in this row)  fmt "$"#,##0.00
        values: C=0.357141634, D=0.3208828502, E=0.3404432396, F=0.4052889042, G=0.3968084798, H=0.3313616913, I=0.3947197146, J=0.886175256, K=0.3730705459, O=0.6475703603, P=0.6783862364, Q=1.095714042, R=2.191428084, S=0.6656756473, T=1.331351295, U=0.6093281326, V=1.218656265, W=1.42673968, X=2.85347936, Y=0.9582090821, Z=1.916418164
    L  =sumproduct(E17:K17,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L17  (pattern 2 of 14 in this row)  fmt "$"#,##0.00
        values: L=0.3712426796
    M  =sumproduct(E17:K17,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M17  (pattern 3 of 14 in this row)  fmt "$"#,##0.00
        values: M=0.3712426796
    N  =N4/$N$15   <- as written in N17  (pattern 4 of 14 in this row)  fmt "$"#,##0.00
        values: N=0.3505447738
    AA  =AA4/$AA$15   <- as written in AA17  (pattern 5 of 14 in this row)  fmt "$"#,##0.00
        values: AA=1.149744282
    AB  =AB4/$AB$15   <- as written in AB17  (pattern 6 of 14 in this row)  fmt "$"#,##0.00
        values: AB=0.7424582663
    AC  =AC4/$AC$15   <- as written in AC17  (pattern 7 of 14 in this row)  fmt "$"#,##0.00
        values: AC=0.7897481652
    AD  =AD4/$AD$15   <- as written in AD17  (pattern 8 of 14 in this row)  fmt "$"#,##0.00
        values: AD=1.518246103
    AE  =AE4/$AE$15   <- as written in AE17  (pattern 9 of 14 in this row)  fmt "$"#,##0.00
        values: AE=1.113553633
    AF  =AF4/$AF$15   <- as written in AF17  (pattern 10 of 14 in this row)  fmt "$"#,##0.00
        values: AF=0.9285388444
    AG  =AG4/$AG$15   <- as written in AG17  (pattern 11 of 14 in this row)  fmt "$"#,##0.00
        values: AG=1.147345101
    AH  =AH4/$AH$15   <- as written in AH17  (pattern 12 of 14 in this row)  fmt "$"#,##0.00
        values: AH=0.5582714
    AI  =AI4/$AI$15   <- as written in AI17  (pattern 13 of 14 in this row)  fmt "$"#,##0.00
        values: AI=0.6634717282
    AJ  =AJ4/$AJ$15   <- as written in AJ17  (pattern 14 of 14 in this row)  fmt "$"#,##0.00
        values: AJ=0.5852894707
[18] B="Deworm the World's costs per child dewormed per year"
    C:K,O:Z  =C5/(C$12/C$14)   <- as written in C18  (pattern 1 of 14 in this row)  fmt "$"#,##0.00
        values: C=0.03634200919, D=0.0257387408, E=0.03255433449, F=0.08356431977, G=0.06018835196, H=0.02019933204, I=0.06505109663, J=0.2961018158, K=0.03996726732, O=0.3949118917, P=0.1380529731, Q=0.6545868493, R=1.309173699, S=0.418571563, T=0.8371431259, U=0.3707393521, V=0.7414787042, W=0.8946161723, X=1.789232345, Y=0.6306594765, Z=1.261318953
    L  =sumproduct(E18:K18,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L18  (pattern 2 of 14 in this row)  fmt "$"#,##0.00
        values: L=0.04668114496
    M  =sumproduct(E18:K18,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M18  (pattern 3 of 14 in this row)  fmt "$"#,##0.00
        values: M=0.04668114496
    N  =N5/$N$15   <- as written in N18  (pattern 4 of 14 in this row)  fmt "$"#,##0.00
        values: N=0.04009475794
    AA  =AA5/$AA$15   <- as written in AA18  (pattern 5 of 14 in this row)  fmt "$"#,##0.00
        values: AA=0.6868648738
    AB  =AB5/$AB$15   <- as written in AB18  (pattern 6 of 14 in this row)  fmt "$"#,##0.00
        values: AB=0.4668518643
    AC  =AC5/$AC$15   <- as written in AC18  (pattern 7 of 14 in this row)  fmt "$"#,##0.00
        values: AC=0.4805140407
    AD  =AD5/$AD$15   <- as written in AD18  (pattern 8 of 14 in this row)  fmt "$"#,##0.00
        values: AD=0.9519939316
    AE  =AE5/$AE$15   <- as written in AE18  (pattern 9 of 14 in this row)  fmt "$"#,##0.00
        values: AE=0.7329017896
    AF  =AF5/$AF$15   <- as written in AF18  (pattern 10 of 14 in this row)  fmt "$"#,##0.00
        values: AF=0.5754324205
    AG  =AG5/$AG$15   <- as written in AG18  (pattern 11 of 14 in this row)  fmt "$"#,##0.00
        values: AG=0.7836234434
    AH  =AH5/$AH$15   <- as written in AH18  (pattern 12 of 14 in this row)  fmt "$"#,##0.00
        values: AH=0.1667244356
    AI  =AI5/$AI$15   <- as written in AI18  (pattern 13 of 14 in this row)  fmt "$"#,##0.00
        values: AI=0.08343538184
    AJ  =AJ5/$AJ$15   <- as written in AJ18  (pattern 14 of 14 in this row)  fmt "$"#,##0.00
        values: AJ=0.1717420875
[19] B="Deworm the World's partners' costs per child dewormed per year (excluding donated drugs)"
    C:K,O:Z  =C6/(C$12/C$14)   <- as written in C19  (pattern 1 of 14 in this row)  fmt "$"#,##0.00
        values: C=3.949851071e-05, D=0, E=0, F=0, G=0.001598319591, H=0.0004402068518, I=3.072974716e-06, J=0, K=0, O=0.0149074935, P=0.09311704844, Q=0.03539472678, R=0.07078945356, S=0.01297529437, T=0.02595058874, U=0.005485123507, V=0.01097024701, W=0, X=0, Y=0, Z=0
    L  =sumproduct(E19:K19,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L19  (pattern 2 of 14 in this row)  fmt "$"#,##0.00
        values: L=0.0001419774001
    M  =sumproduct(E19:K19,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M19  (pattern 3 of 14 in this row)  fmt "$"#,##0.00
        values: M=0.0001419774001
    N  =N6/$N$15   <- as written in N19  (pattern 4 of 14 in this row)  fmt "$"#,##0.00
        values: N=9.65681614e-05
    AA  =AA6/$AA$15   <- as written in AA19  (pattern 5 of 14 in this row)  fmt "$"#,##0.00
        values: AA=0.03714005952
    AB  =AB6/$AB$15   <- as written in AB19  (pattern 6 of 14 in this row)  fmt "$"#,##0.00
        values: AB=0.0144719348
    AC  =AC6/$AC$15   <- as written in AC19  (pattern 7 of 14 in this row)  fmt "$"#,##0.00
        values: AC=0.007109250326
    AD  =AD6/$AD$15   <- as written in AD19  (pattern 8 of 14 in this row)  fmt "$"#,##0.00
        values: AD=0
    AE  =AE6/$AE$15   <- as written in AE19  (pattern 9 of 14 in this row)  fmt "$"#,##0.00
        values: AE=0
    AF  =AF6/$AF$15   <- as written in AF19  (pattern 10 of 14 in this row)  fmt "$"#,##0.00
        values: AF=0.01349865265
    AG  =AG6/$AG$15   <- as written in AG19  (pattern 11 of 14 in this row)  fmt "$"#,##0.00
        values: AG=0
    AH  =AH6/$AH$15   <- as written in AH19  (pattern 12 of 14 in this row)  fmt "$"#,##0.00
        values: AH=0.1899734605
    AI  =AI6/$AI$15   <- as written in AI19  (pattern 13 of 14 in this row)  fmt "$"#,##0.00
        values: AI=0.3485737384
    AJ  =AJ6/$AJ$15   <- as written in AJ19  (pattern 14 of 14 in this row)  fmt "$"#,##0.00
        values: AJ=0.2044247958
[20] B="Costs of donated drugs per child dewormed per year"
    C:K,O:Z  =C7/(C$12/C$14)   <- as written in C20  (pattern 1 of 14 in this row)  fmt "$"#,##0.00
        values: C=0.008248600759, D=0.009572629271, E=0.0213819898, F=0.007156929299, G=0.009578840262, H=0.004922319663, I=0, J=0.02838769507, K=0.01173637614, O=0.0371474777, P=0.045203613, Q=0.07559058436, R=0.1511811687, S=0.03442609286, T=0.06885218572, U=0.05030514661, V=0.1006102932, W=0.1041015216, X=0.2082030432, Y=0.04008690529, Z=0.08017381057
    L  =sumproduct(E20:K20,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L20  (pattern 2 of 14 in this row)  fmt "$"#,##0.00
        values: L=0.01306936601
    M  =sumproduct(E20:K20,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M20  (pattern 3 of 14 in this row)  fmt "$"#,##0.00
        values: M=0.01306936601
    N  =N7/$N$15   <- as written in N20  (pattern 4 of 14 in this row)  fmt "$"#,##0.00
        values: N=0.01133916506
    AA  =AA7/$AA$15   <- as written in AA20  (pattern 5 of 14 in this row)  fmt "$"#,##0.00
        values: AA=0.07931799614
    AB  =AB7/$AB$15   <- as written in AB20  (pattern 6 of 14 in this row)  fmt "$"#,##0.00
        values: AB=0.03839698406
    AC  =AC7/$AC$15   <- as written in AC20  (pattern 7 of 14 in this row)  fmt "$"#,##0.00
        values: AC=0.06520033315
    AD  =AD7/$AD$15   <- as written in AD20  (pattern 8 of 14 in this row)  fmt "$"#,##0.00
        values: AD=0.1107782532
    AE  =AE7/$AE$15   <- as written in AE20  (pattern 9 of 14 in this row)  fmt "$"#,##0.00
        values: AE=0.04658578158
    AF  =AF7/$AF$15   <- as written in AF20  (pattern 10 of 14 in this row)  fmt "$"#,##0.00
        values: AF=0.06079224224
    AG  =AG7/$AG$15   <- as written in AG20  (pattern 11 of 14 in this row)  fmt "$"#,##0.00
        values: AG=0.01951812758
    AH  =AH7/$AH$15   <- as written in AH20  (pattern 12 of 14 in this row)  fmt "$"#,##0.00
        values: AH=0.03328530301
    AI  =AI7/$AI$15   <- as written in AI20  (pattern 13 of 14 in this row)  fmt "$"#,##0.00
        values: AI=0.03242108956
    AJ  =AJ7/$AJ$15   <- as written in AJ20  (pattern 14 of 14 in this row)  fmt "$"#,##0.00
        values: AJ=0.03284570383
[21] B="Government financial costs per child dewormed per year"
    C:K,O:Z  =C8/(C$12/C$14)   <- as written in C21  (pattern 1 of 14 in this row)  fmt "$"#,##0.00
        values: C=0.05771616847, D=0.03077612305, E=0.03171155823, F=0.05977229804, G=0.07064761096, H=0.05100447573, I=0.07487018793, J=0.3068903881, K=0.06657154535, O=0.006332398414, P=0.198496731, Q=0.001427562775, R=0.00285512555, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
    L  =sumproduct(E21:K21,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L21  (pattern 2 of 14 in this row)  fmt "$"#,##0.00
        values: L=0.05655483421
    M  =sumproduct(E21:K21,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M21  (pattern 3 of 14 in this row)  fmt "$"#,##0.00
        values: M=0.05655483421
    N  =N8/$N$15   <- as written in N21  (pattern 4 of 14 in this row)  fmt "$"#,##0.00
        values: N=0.05069808698
    AA  =AA8/$AA$15   <- as written in AA21  (pattern 5 of 14 in this row)  fmt "$"#,##0.00
        values: AA=0.001497956652
    AB  =AB8/$AB$15   <- as written in AB21  (pattern 6 of 14 in this row)  fmt "$"#,##0.00
        values: AB=0
    AC  =AC8/$AC$15   <- as written in AC21  (pattern 7 of 14 in this row)  fmt "$"#,##0.00
        values: AC=0
    AD  =AD8/$AD$15   <- as written in AD21  (pattern 8 of 14 in this row)  fmt "$"#,##0.00
        values: AD=0
    AE  =AE8/$AE$15   <- as written in AE21  (pattern 9 of 14 in this row)  fmt "$"#,##0.00
        values: AE=0
    AF  =AF8/$AF$15   <- as written in AF21  (pattern 10 of 14 in this row)  fmt "$"#,##0.00
        values: AF=0.0002538223069
    AG  =AG8/$AG$15   <- as written in AG21  (pattern 11 of 14 in this row)  fmt "$"#,##0.00
        values: AG=0
    AH  =AH8/$AH$15   <- as written in AH21  (pattern 12 of 14 in this row)  fmt "$"#,##0.00
        values: AH=0
    AI  =AI8/$AI$15   <- as written in AI21  (pattern 13 of 14 in this row)  fmt "$"#,##0.00
        values: AI=0
    AJ  =AJ8/$AJ$15   <- as written in AJ21  (pattern 14 of 14 in this row)  fmt "$"#,##0.00
        values: AJ=0
[22] B="Government staff time costs per child dewormed per year"
    C  =C17-sum(C18:C21)   <- as written in C22  (pattern 1 of 15 in this row)  fmt "$"#,##0.00
        values: C=0.254795357
    D:K,O:Z  =D9/(D$12/D$14)   <- as written in D22  (pattern 2 of 15 in this row)  fmt "$"#,##0.00
        values: D=0.254795357, E=0.254795357, F=0.254795357, G=0.254795357, H=0.254795357, I=0.254795357, J=0.254795357, K=0.254795357, O=0.194271099, P=0.2035158709, Q=0.3287143186, R=0.6574286372, S=0.1997026971, T=0.3994053942, U=0.1827985104, V=0.3655970208, W=0.4280219858, X=0.8560439717, Y=0.2874627003, Z=0.5749254006
    L  =sumproduct(E22:K22,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L22  (pattern 3 of 15 in this row)  fmt "$"#,##0.00
        values: L=0.254795357
    M  =sumproduct(E22:K22,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M22  (pattern 4 of 15 in this row)  fmt "$"#,##0.00
        values: M=0.254795357
    N  =N9/$N$15   <- as written in N22  (pattern 5 of 15 in this row)  fmt "$"#,##0.00
        values: N=0.2483161957
    AA  =AA9/$AA$15   <- as written in AA22  (pattern 6 of 15 in this row)  fmt "$"#,##0.00
        values: AA=0.3449233959
    AB  =AB9/$AB$15   <- as written in AB22  (pattern 7 of 15 in this row)  fmt "$"#,##0.00
        values: AB=0.2227374832
    AC  =AC9/$AC$15   <- as written in AC22  (pattern 8 of 15 in this row)  fmt "$"#,##0.00
        values: AC=0.2369245411
    AD  =AD9/$AD$15   <- as written in AD22  (pattern 9 of 15 in this row)  fmt "$"#,##0.00
        values: AD=0.455473918
    AE  =AE9/$AE$15   <- as written in AE22  (pattern 10 of 15 in this row)  fmt "$"#,##0.00
        values: AE=0.3340660615
    AF  =AF9/$AF$15   <- as written in AF22  (pattern 11 of 15 in this row)  fmt "$"#,##0.00
        values: AF=0.2785617067
    AG  =AG9/$AG$15   <- as written in AG22  (pattern 12 of 15 in this row)  fmt "$"#,##0.00
        values: AG=0.3442035304
    AH  =AH9/$AH$15   <- as written in AH22  (pattern 13 of 15 in this row)  fmt "$"#,##0.00
        values: AH=0.1682882009
    AI  =AI9/$AI$15   <- as written in AI22  (pattern 14 of 15 in this row)  fmt "$"#,##0.00
        values: AI=0.1990415185
    AJ  =AJ9/$AJ$15   <- as written in AJ22  (pattern 15 of 15 in this row)  fmt "$"#,##0.00
        values: AJ=0.1762768837
[24] A="Percentage of costs covered by funder"
[25] B="Deworm the World"
    C:AJ  =C18/C$17   <- as written in C25  fmt 0%
        values: C=0.1017579742, D=0.08021226682, E=0.09562338359, F=0.2061845733, G=0.1516811132, H=0.06095856151, I=0.1648032622, J=0.3341346013, K=0.107130589, L=0.1257429372, M=0.1257429372, N=0.1143784216, O=0.6098362678, P=0.2035020254, Q=0.5974066447, R=0.5974066447, S=0.6287920621, T=0.6287920621, U=0.6084395784, V=0.6084395784, W=0.6270353205, X=0.6270353205, Y=0.6581647871, Z=0.6581647871, AA=0.5974066447, AB=0.6287920621, AC=0.6084395784, AD=0.6270353205, AE=0.6581647871, AF=0.6197181992, AG=0.6829884421, AH=0.2986440567, AI=0.1257557455, AJ=0.2934310219
[26] B="Other philanthropic actors"
    C:AJ  =C19/C$17   <- as written in C26  fmt 0%
        values: C=0.0001105962088, D=0, E=0, F=0, G=0.004027937083, H=0.001328478407, I=7.785207079e-06, J=0, K=0, L=0.0003824382482, M=0.0003824382482, N=0.0002754802485, O=0.02302065446, P=0.137262585, Q=0.03230288691, R=0.03230288691, S=0.01949191686, T=0.01949191686, U=0.009001920662, V=0.009001920662, W=0, X=0, Y=0, Z=0, AA=0.03230288691, AB=0.01949191686, AC=0.009001920662, AD=0, AE=0, AF=0.01453752067, AG=0, AH=0.3402887206, AI=0.5253784352, AJ=0.3492712683
[27] B="Drug donations"
    C:AJ  =C20/C$17   <- as written in C27  fmt 0%
        values: C=0.02309616123, D=0.02983216232, E=0.06280632808, F=0.01765883355, G=0.02413970656, H=0.01485482417, I=0, J=0.03203395138, K=0.03145886554, L=0.03520437365, M=0.03520437365, N=0.03234726605, O=0.05736438846, P=0.06663403615, Q=0.06898751086, R=0.06898751086, S=0.05171601665, T=0.05171601665, U=0.08255838509, V=0.08255838509, W=0.07296462213, X=0.07296462213, Y=0.0418352383, Z=0.0418352383, AA=0.06898751086, AB=0.05171601665, AC=0.08255838509, AD=0.07296462213, AE=0.0418352383, AF=0.06547086599, AG=0.01701155786, AH=0.05962208168, AI=0.04886581926, AJ=0.0561187335
[28] B="Government financial costs"
    C:AJ  =C21/C$17   <- as written in C28  fmt 0%
        values: C=0.1616058252, D=0.09591077563, E=0.09314785711, F=0.1474807167, G=0.1780395696, H=0.1539238755, I=0.1896793729, J=0.3463089112, K=0.1784422439, L=0.1523392576, M=0.1523392576, N=0.1446265663, O=0.009778703292, P=0.2926013535, Q=0.00130286071, R=0.00130286071, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0.00130286071, AB=0, AC=0, AD=0, AE=0, AF=0.000273356692, AG=0, AH=0, AI=0, AJ=0
[29] B="Government staff time"
    C:AJ  =C22/C$17   <- as written in C29  fmt 0%
        values: C=0.7134294431, D=0.7940447952, E=0.7484224312, F=0.6286758765, G=0.6421116735, H=0.7689342604, I=0.6455095797, J=0.2875225361, K=0.6829683015, L=0.6863309932, M=0.6863309932, N=0.7083722657, O=0.299999986, P=0.3, Q=0.3000000968, R=0.3000000968, S=0.3000000044, T=0.3000000044, U=0.3000001159, V=0.3000001159, W=0.3000000574, X=0.3000000574, Y=0.2999999746, Z=0.2999999746, AA=0.3000000968, AB=0.3000000044, AC=0.3000001159, AD=0.3000000574, AE=0.2999999746, AF=0.3000000575, AG=0.3, AH=0.301445141, AI=0.3, AJ=0.3011789763
[30] B="Total government"
    C:AJ  =sum(C28:C29)   <- as written in C30  fmt 0%
        values: C=0.8750352683, D=0.8899555709, E=0.8415702883, F=0.7761565931, G=0.8201512431, H=0.9228581359, I=0.8351889526, J=0.6338314473, K=0.8614105454, L=0.8386702509, M=0.8386702509, N=0.8529988321, O=0.3097786893, P=0.5926013535, Q=0.3013029575, R=0.3013029575, S=0.3000000044, T=0.3000000044, U=0.3000001159, V=0.3000001159, W=0.3000000574, X=0.3000000574, Y=0.2999999746, Z=0.2999999746, AA=0.3013029575, AB=0.3000000044, AC=0.3000001159, AD=0.3000000574, AE=0.2999999746, AF=0.3002734142, AG=0.3, AH=0.301445141, AI=0.3, AJ=0.3011789763
```
