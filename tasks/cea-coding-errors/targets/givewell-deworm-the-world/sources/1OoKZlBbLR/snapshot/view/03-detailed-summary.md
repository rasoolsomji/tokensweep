# Detailed summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="India" | O="Kenya" | P="Vietnam" | Q="Nigeria" | AE="Pakistan"
[2] C="Madhya Pradesh" | D="Rajasthan" | E="Bihar" | F="Chhattisgarh" | G="Jharkhand" | H="Karnataka" | I="Telangana" | J="Tripura" | K="Uttar Pradesh" | L="Haryana" [note] | M="Uttarakhand" [note] | N="Overall" [note] | Q:R="Cross River" | S:T="Rivers" | U:V="Oyo" | W:X="Ogun" | Y="Lagos" | Z="Cross River (Overall)" | AA="Rivers (Overall)" | AB="Oyo (Overall)" | AC="Ogun (Overall)" | AD="Overall" | AE="Islamabad Capital Territory (ICT)" | AF="Khyber Pakhtunkhwa (KP)" | AG="Punjab" | AH="Overall"
[3] A="Costs, 2014-2021" [note]
[4] B="Total costs for treatment rounds supported by Deworm the World" | L:M="-"
    C:K  =sumif('2019 Costs by treatment round'!$C$2:$AM$2,C2,'2019 Costs by treatment round'!$C$48:$AM$48)   <- as written in C4  (pattern 1 of 16 in this row)  fmt "$"#,##0
        values: C=20549775.6, D=20562547.25, E=27053139.64, F=7844343.707, G=6571826.767, H=4383661.046, I=9633655.115, J=2042535.939, K=27110655.94
    N  =sum(C4:K4)   <- as written in N4  (pattern 2 of 16 in this row)  fmt "$"#,##0
        values: N=125752141
    O  ='Costs by treatment round'!BH48   <- as written in O4  (pattern 3 of 16 in this row)  fmt "$"#,##0
        values: O=21471522.6
    P  ='2019 Costs by treatment round'!BJ48   <- as written in P4  (pattern 4 of 16 in this row)  fmt "$"#,##0
        values: P=1975286.218
    Q:R  =sumif('Costs by treatment round'!$BT$2:$CX$2,Q2,'Costs by treatment round'!$BT$48:$CX$48)*(Q12/sum($Q$12:$R$12))   <- as written in Q4  (pattern 5 of 16 in this row)  fmt "$"#,##0
        values: Q=2386089.669, R=291888.2355
    S:T  =sumif('Costs by treatment round'!$BT$2:$CX$2,S2,'Costs by treatment round'!$BT$48:$CX$48)*(S12/sum($S$12:$T$12))   <- as written in S4  (pattern 6 of 16 in this row)  fmt "$"#,##0
        values: S=2205053.082, T=741948.7303
    U:V  =sumif('Costs by treatment round'!$BT$2:$CX$2,U2,'Costs by treatment round'!$BT$48:$CX$48)*(U12/sum($U$12:$V$12))   <- as written in U4  (pattern 7 of 16 in this row)  fmt "$"#,##0
        values: U=2081027.917, V=1750767.238
    W:X  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,W2,'2019 Costs by treatment round'!$BM$48:$CH$48)*(W12/sum($W$12:$X$12))   <- as written in W4  (pattern 8 of 16 in this row)  fmt "$"#,##0
        values: W=1930278.37, X=264572.3032
    Y  ='Costs by treatment round'!CW48   <- as written in Y4  (pattern 9 of 16 in this row)  fmt "$"#,##0
        values: Y=598514.23
    Z  =sum(Q4:R4)   <- as written in Z4  (pattern 10 of 16 in this row)  fmt "$"#,##0
        values: Z=2677977.904
    AA  =sum(S4:T4)   <- as written in AA4  (pattern 11 of 16 in this row)  fmt "$"#,##0
        values: AA=2947001.812
    AB  =sum(U4:V4)   <- as written in AB4  (pattern 12 of 16 in this row)  fmt "$"#,##0
        values: AB=3831795.155
    AC  =sum(W4:X4)   <- as written in AC4  (pattern 13 of 16 in this row)  fmt "$"#,##0
        values: AC=2194850.673
    AD  =sum(Q4:Y4)   <- as written in AD4  (pattern 14 of 16 in this row)  fmt "$"#,##0
        values: AD=12250139.77
    AE:AG  =sumif('Costs by treatment round'!$DD$2:$DR$2,AE2,'Costs by treatment round'!$DD$48:$DR$48)   <- as written in AE4  (pattern 15 of 16 in this row)  fmt "$"#,##0
        values: AE=353265.7061, AF=4594315.078, AG=1325888.571
    AH  =sum(AE4:AG4)   <- as written in AH4  (pattern 16 of 16 in this row)  fmt "$"#,##0
        values: AH=6273469.355
[5] B="Total costs covered by Deworm the World" | L:M="-"
    C:K  =sumif('2019 Costs by treatment round'!$C$2:$AM$2,C2,'2019 Costs by treatment round'!$C$37:$AM$37)   <- as written in C5  (pattern 1 of 16 in this row)  fmt "$"#,##0
        values: C=2091103.536, D=1649368.527, E=2586912.749, F=1617382.66, G=996822.0001, H=267221.6715, I=1587657.79, J=682481.9315, K=2904380.54
    N  =sum(C5:K5)   <- as written in N5  (pattern 2 of 16 in this row)  fmt "$"#,##0
        values: N=14383331.4
    O  ='Costs by treatment round'!BH37   <- as written in O5  (pattern 3 of 16 in this row)  fmt "$"#,##0
        values: O=13094113.2
    P  ='2019 Costs by treatment round'!BJ41   <- as written in P5  (pattern 4 of 16 in this row)  fmt "$"#,##0
        values: P=401974.746
    Q:R  =sumif('Costs by treatment round'!$BT$2:$CX$2,Q2,'Costs by treatment round'!$BT$37:$CX$37)*(Q12/sum($Q$12:$R$12))   <- as written in Q5  (pattern 5 of 16 in this row)  fmt "$"#,##0
        values: Q=1406365.101, R=172039.397
    S:T  =sumif('Costs by treatment round'!$BT$2:$CX$2,S2,'Costs by treatment round'!$BT$37:$CX$37)*(S12/sum($S$12:$T$12))   <- as written in S5  (pattern 6 of 16 in this row)  fmt "$"#,##0
        values: S=1371709.941, T=461548.2762
    U:V  =sumif('Costs by treatment round'!$BT$2:$CX$2,U2,'Costs by treatment round'!$BT$37:$CX$37)*(U12/sum($U$12:$V$12))   <- as written in U5  (pattern 7 of 16 in this row)  fmt "$"#,##0
        values: U=1266179.749, V=1065236.08
    W:X  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,W2,'2019 Costs by treatment round'!$BM$37:$CH$37)*(W12/sum($W$12:$X$12))   <- as written in W5  (pattern 8 of 16 in this row)  fmt "$"#,##0
        values: W=1210352.716, X=165896.1789
    Y  ='Costs by treatment round'!CW37   <- as written in Y5  (pattern 9 of 16 in this row)  fmt "$"#,##0
        values: Y=403120
    Z  =sum(Q5:R5)   <- as written in Z5  (pattern 10 of 16 in this row)  fmt "$"#,##0
        values: Z=1578404.498
    AA  =sum(S5:T5)   <- as written in AA5  (pattern 11 of 16 in this row)  fmt "$"#,##0
        values: AA=1833258.217
    AB  =sum(U5:V5)   <- as written in AB5  (pattern 12 of 16 in this row)  fmt "$"#,##0
        values: AB=2331415.829
    AC  =sum(W5:X5)   <- as written in AC5  (pattern 13 of 16 in this row)  fmt "$"#,##0
        values: AC=1376248.895
    AD  =sum(Q5:Y5)   <- as written in AD5  (pattern 14 of 16 in this row)  fmt "$"#,##0
        values: AD=7522447.439
    AE:AG  =sumif('Costs by treatment round'!$DD$2:$DR$2,AE2,'Costs by treatment round'!$DD$37:$DR$37)   <- as written in AE5  (pattern 15 of 16 in this row)  fmt "$"#,##0
        values: AE=241276.3943, AF=1928228.745, AG=349154
    AH  =sum(AE5:AG5)   <- as written in AH5  (pattern 16 of 16 in this row)  fmt "$"#,##0
        values: AH=2518659.139
[6] B="Total costs covered by Deworm the World's partners (excluding donated drugs)" | L:M="-"
    C:K  =sumif('2019 Costs by treatment round'!$C$2:$AM$2,C2,'2019 Costs by treatment round'!$C$42:$AM$42)-C7   <- as written in C6  (pattern 1 of 20 in this row)  fmt "$"#,##0
        values: C=2272.727273, D=0, E=0, F=0, G=26470.90474, H=5823.599043, I=75, J=0, K=0
    N  =sum(C6:K6)   <- as written in N6  (pattern 2 of 20 in this row)  fmt "$"#,##0
        values: N=34642.23106
    O  ='Costs by treatment round'!BH42-'Costs by treatment round'!BH13   <- as written in O6  (pattern 3 of 20 in this row)  fmt "$"#,##0
        values: O=494288.5024
    P  ='2019 Costs by treatment round'!BJ42-'2019 Costs by treatment round'!BJ13   <- as written in P6  (pattern 4 of 20 in this row)  fmt "$"#,##0
        values: P=271132.8923
    Q  =(sumif('Costs by treatment round'!BT2:CX2,Q2,'Costs by treatment round'!BT42:CX42)-sumif('Costs by treatment round'!BT2:CX2,Q2,'Costs by treatment round'!BT13:CX13))*(Q12/sum(Q12:R12))   <- as written in Q6  (pattern 5 of 20 in this row)  fmt "$"#,##0
        values: Q=83965.94385
    R  =(sumif('Costs by treatment round'!BT2:CX2,R2,'Costs by treatment round'!BT42:CX42)-sumif('Costs by treatment round'!BT2:CX2,R2,'Costs by treatment round'!BT13:CX13))*(R12/sum(Q12:R12))   <- as written in R6  (pattern 6 of 20 in this row)  fmt "$"#,##0
        values: R=10271.47953
    S  =(sumif('Costs by treatment round'!BT2:CX2,S2,'Costs by treatment round'!BT42:CX42)-sumif('Costs by treatment round'!BT2:CX2,S2,'Costs by treatment round'!BT13:CX13))*(S12/sum(S12:T12))   <- as written in S6  (pattern 7 of 20 in this row)  fmt "$"#,##0
        values: S=50966.83649
    T  =(sumif('Costs by treatment round'!BT2:CX2,T2,'Costs by treatment round'!BT42:CX42)-sumif('Costs by treatment round'!BT2:CX2,T2,'Costs by treatment round'!BT13:CX13))*(T12/sum(S12:T12))   <- as written in T6  (pattern 8 of 20 in this row)  fmt "$"#,##0
        values: T=17149.14708
    U  =(sumif('Costs by treatment round'!BT2:CX2,U2,'Costs by treatment round'!BT42:CX42)-sumif('Costs by treatment round'!BT2:CX2,U2,'Costs by treatment round'!BT13:CX13))*(U12/sum(U12:V12))   <- as written in U6  (pattern 9 of 20 in this row)  fmt "$"#,##0
        values: U=18733.24821
    V  =(sumif('Costs by treatment round'!BT2:CX2,V2,'Costs by treatment round'!BT42:CX42)-sumif('Costs by treatment round'!BT2:CX2,V2,'Costs by treatment round'!BT13:CX13))*(V12/sum(U12:V12))   <- as written in V6  (pattern 10 of 20 in this row)  fmt "$"#,##0
        values: V=15760.26777
    W  =(sumif('2019 Costs by treatment round'!BM2:CH2,W2,'2019 Costs by treatment round'!BM42:CH42)-sumif('2019 Costs by treatment round'!$BM$2:$CH$2,W2,'2019 Costs by treatment round'!$BM$13:$CH$13))*(W12/sum(W12:X12))   <- as written in W6  (pattern 11 of 20 in this row)  fmt "$"#,##0
        values: W=0
    X  =(sumif('2019 Costs by treatment round'!BM2:CH2,X2,'2019 Costs by treatment round'!BM42:CH42)-sumif('2019 Costs by treatment round'!$BM$2:$CH$2,X2,'2019 Costs by treatment round'!$BM$13:$CH$13))*(X12/sum(W12:X12))   <- as written in X6  (pattern 12 of 20 in this row)  fmt "$"#,##0
        values: X=0
    Y  ='Costs by treatment round'!CW42-'Costs by treatment round'!CW13   <- as written in Y6  (pattern 13 of 20 in this row)  fmt "$"#,##0
        values: Y=0
    Z  =sum(Q6:R6)   <- as written in Z6  (pattern 14 of 20 in this row)  fmt "$"#,##0
        values: Z=94237.42339
    AA  =sum(S6:T6)   <- as written in AA6  (pattern 15 of 20 in this row)  fmt "$"#,##0
        values: AA=68115.98358
    AB  =sum(U6:V6)   <- as written in AB6  (pattern 16 of 20 in this row)  fmt "$"#,##0
        values: AB=34493.51598
    AC  =sum(W6:X6)   <- as written in AC6  (pattern 17 of 20 in this row)  fmt "$"#,##0
        values: AC=0
    AD  =sum(Q6:Y6)   <- as written in AD6  (pattern 18 of 20 in this row)  fmt "$"#,##0
        values: AD=196846.9229
    AE:AG  =sumif('Costs by treatment round'!$DD$2:$DR$2,AE2,'Costs by treatment round'!$DD$42:$DR$42)-AE7   <- as written in AE6  (pattern 19 of 20 in this row)  fmt "$"#,##0
        values: AE=0, AF=1084880, AG=529700
    AH  =sum(AE6:AG6)   <- as written in AH6  (pattern 20 of 20 in this row)  fmt "$"#,##0
        values: AH=1614580
[7] B="Total costs of donated drugs" | L:M="-"
    C:K  =sumif('2019 Costs by treatment round'!$C$2:$AM$2,C2,'2019 Costs by treatment round'!$C$13:$AM$13)   <- as written in C7  (pattern 1 of 16 in this row)  fmt "$"#,##0
        values: C=474620.9305, D=613425.2473, E=1699108.364, F=138521.9598, G=158641.9697, H=65118.51408, I=0, J=65430.49697, K=852870.4801
    N  =sum(C7:K7)   <- as written in N7  (pattern 2 of 16 in this row)  fmt "$"#,##0
        values: N=4067737.962
    O  ='Costs by treatment round'!BH13   <- as written in O7  (pattern 3 of 16 in this row)  fmt "$"#,##0
        values: O=1231700.763
    P  ='2019 Costs by treatment round'!BJ13   <- as written in P7  (pattern 4 of 16 in this row)  fmt "$"#,##0
        values: P=131621.2932
    Q,S,U  =sumif('Costs by treatment round'!$BT$2:$CX$2,Q2,'Costs by treatment round'!$BT$13:$CX$13)*(Q12/sum(Q12:R12))   <- as written in Q7  (pattern 5 of 16 in this row)  fmt "$"#,##0
        values: Q=176333.5809, S=120860.3666, U=171806.3042
    R,T,V  =sumif('Costs by treatment round'!$BT$2:$CX$2,R2,'Costs by treatment round'!$BT$13:$CX$13)*(R12/sum(Q12:R12))   <- as written in R7  (pattern 6 of 16 in this row)  fmt "$"#,##0
        values: R=21570.73075, T=40666.6834, V=144540.5158
    W  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,W2,'2019 Costs by treatment round'!$BM$13:$CH$13)*(W12/sum(W12:X12))   <- as written in W7  (pattern 7 of 16 in this row)  fmt "$"#,##0
        values: W=140842.0319
    X  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,X2,'2019 Costs by treatment round'!$BM$13:$CH$13)*(X12/sum(W12:X12))   <- as written in X7  (pattern 8 of 16 in this row)  fmt "$"#,##0
        values: X=19304.41813
    Y  ='Costs by treatment round'!CW13   <- as written in Y7  (pattern 9 of 16 in this row)  fmt "$"#,##0
        values: Y=15840
    Z  =sum(Q7:R7)   <- as written in Z7  (pattern 10 of 16 in this row)  fmt "$"#,##0
        values: Z=197904.3117
    AA  =sum(S7:T7)   <- as written in AA7  (pattern 11 of 16 in this row)  fmt "$"#,##0
        values: AA=161527.05
    AB  =sum(U7:V7)   <- as written in AB7  (pattern 12 of 16 in this row)  fmt "$"#,##0
        values: AB=316346.82
    AC  =sum(W7:X7)   <- as written in AC7  (pattern 13 of 16 in this row)  fmt "$"#,##0
        values: AC=160146.45
    AD  =sum(Q7:Y7)   <- as written in AD7  (pattern 14 of 16 in this row)  fmt "$"#,##0
        values: AD=851764.6317
    AE:AG  =sumif('Costs by treatment round'!$DD$2:$DR$2,AE2,'Costs by treatment round'!$DD$13:$DR$13)   <- as written in AE7  (pattern 15 of 16 in this row)  fmt "$"#,##0
        values: AE=6009.6, AF=202912.11, AG=49268
    AH  =sum(AE7:AG7)   <- as written in AH7  (pattern 16 of 16 in this row)  fmt "$"#,##0
        values: AH=258189.71
[8] B="Total government financial costs" | L:M="-"
    C:K  =sumif('2019 Costs by treatment round'!$C$2:$AM$2,C2,'2019 Costs by treatment round'!$C$43:$AM$43)   <- as written in C8  (pattern 1 of 16 in this row)  fmt "$"#,##0
        values: C=3320963.444, D=1972169.856, E=2519941.986, F=1156889.432, G=1170045.209, H=674750.0973, I=1827305.661, J=707348.3972, K=4837686.281
    N  =sum(C8:K8)   <- as written in N8  (pattern 2 of 16 in this row)  fmt "$"#,##0
        values: N=18187100.36
    O  ='Costs by treatment round'!BH43   <- as written in O8  (pattern 3 of 16 in this row)  fmt "$"#,##0
        values: O=209963.6487
    P  ='2019 Costs by treatment round'!BJ43   <- as written in P8  (pattern 4 of 16 in this row)  fmt "$"#,##0
        values: P=577971.4208
    Q,S,U  =sumif('Costs by treatment round'!$BT$2:$CX$2,Q2,'Costs by treatment round'!$BT$43:$CX$43)*(Q12/sum(Q12:R12))   <- as written in Q8  (pattern 5 of 16 in this row)  fmt "$"#,##0
        values: Q=3597.875123, S=0, U=0
    R,T,V  =sumif('Costs by treatment round'!$BT$2:$CX$2,R2,'Costs by treatment round'!$BT$43:$CX$43)*(R12/sum(Q12:R12))   <- as written in R8  (pattern 6 of 16 in this row)  fmt "$"#,##0
        values: R=440.1248768, T=0, V=0
    W  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,W2,'2019 Costs by treatment round'!$BM$43:$CH$43)*(W12/sum(W12:X12))   <- as written in W8  (pattern 7 of 16 in this row)  fmt "$"#,##0
        values: W=0
    X  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,X2,'2019 Costs by treatment round'!$BM$43:$CH$43)*(X12/sum(W12:X12))   <- as written in X8  (pattern 8 of 16 in this row)  fmt "$"#,##0
        values: X=0
    Y  ='Costs by treatment round'!CW43   <- as written in Y8  (pattern 9 of 16 in this row)  fmt "$"#,##0
        values: Y=0
    Z  =sum(Q8:R8)   <- as written in Z8  (pattern 10 of 16 in this row)  fmt "$"#,##0
        values: Z=4038
    AA  =sum(S8:T8)   <- as written in AA8  (pattern 11 of 16 in this row)  fmt "$"#,##0
        values: AA=0
    AB  =sum(U8:V8)   <- as written in AB8  (pattern 12 of 16 in this row)  fmt "$"#,##0
        values: AB=0
    AC  =sum(W8:X8)   <- as written in AC8  (pattern 13 of 16 in this row)  fmt "$"#,##0
        values: AC=0
    AD  =sum(Q8:Y8)   <- as written in AD8  (pattern 14 of 16 in this row)  fmt "$"#,##0
        values: AD=4038
    AE:AG  =sumif('Costs by treatment round'!$DD$2:$DR$2,AE2,'Costs by treatment round'!$DD$43:$DR$43)   <- as written in AE8  (pattern 15 of 16 in this row)  fmt "$"#,##0
        values: AE=0, AF=0, AG=0
    AH  =sum(AE8:AG8)   <- as written in AH8  (pattern 16 of 16 in this row)  fmt "$"#,##0
        values: AH=0
[9] B="Total costs of government staff time" | L:M="-"
    C:K  =sumif('2019 Costs by treatment round'!$C$2:$AM$2,C2,'2019 Costs by treatment round'!$C$44:$AM$44)   <- as written in C9  (pattern 1 of 16 in this row)  fmt "$"#,##0
        values: C=14660814.97, D=16327583.62, E=20247176.54, F=4931549.656, G=4219846.683, H=3370747.165, I=6218616.664, J=587275.1132, K=18515718.64
    N  =sum(C9:K9)   <- as written in N9  (pattern 2 of 16 in this row)  fmt "$"#,##0
        values: N=89079329.05
    O  ='Costs by treatment round'!BH44   <- as written in O9  (pattern 3 of 16 in this row)  fmt "$"#,##0
        values: O=6441456.479
    P  ='2019 Costs by treatment round'!BJ44   <- as written in P9  (pattern 4 of 16 in this row)  fmt "$"#,##0
        values: P=592585.8653
    Q,S,U  =sumif('Costs by treatment round'!$BT$2:$CX$2,Q2,'Costs by treatment round'!$BT$44:$CX$44)*(Q12/sum(Q12:R12))   <- as written in Q9  (pattern 5 of 16 in this row)  fmt "$"#,##0
        values: Q=715827.1679, S=661515.938, U=624308.6163
    R,T,V  =sumif('Costs by treatment round'!$BT$2:$CX$2,R2,'Costs by treatment round'!$BT$44:$CX$44)*(R12/sum(Q12:R12))   <- as written in R9  (pattern 6 of 16 in this row)  fmt "$"#,##0
        values: R=87566.50336, T=222584.6236, V=525230.3743
    W  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,W2,'2019 Costs by treatment round'!$BM$44:$CH$44)*(W12/sum(W12:X12))   <- as written in W9  (pattern 7 of 16 in this row)  fmt "$"#,##0
        values: W=579083.6218
    X  =sumif('2019 Costs by treatment round'!$BM$2:$CH$2,X2,'2019 Costs by treatment round'!$BM$44:$CH$44)*(X12/sum(W12:X12))   <- as written in X9  (pattern 8 of 16 in this row)  fmt "$"#,##0
        values: X=79371.70615
    Y  ='Costs by treatment round'!CW44   <- as written in Y9  (pattern 9 of 16 in this row)  fmt "$"#,##0
        values: Y=179554.23
    Z  =sum(Q9:R9)   <- as written in Z9  (pattern 10 of 16 in this row)  fmt "$"#,##0
        values: Z=803393.6713
    AA  =sum(S9:T9)   <- as written in AA9  (pattern 11 of 16 in this row)  fmt "$"#,##0
        values: AA=884100.5616
    AB  =sum(U9:V9)   <- as written in AB9  (pattern 12 of 16 in this row)  fmt "$"#,##0
        values: AB=1149538.991
    AC  =sum(W9:X9)   <- as written in AC9  (pattern 13 of 16 in this row)  fmt "$"#,##0
        values: AC=658455.3279
    AD  =sum(Q9:Y9)   <- as written in AD9  (pattern 14 of 16 in this row)  fmt "$"#,##0
        values: AD=3675042.781
    AE:AG  =sumif('Costs by treatment round'!$DD$2:$DR$2,AE2,'Costs by treatment round'!$DD$44:$DR$44)   <- as written in AE9  (pattern 15 of 16 in this row)  fmt "$"#,##0
        values: AE=105979.7118, AF=1378294.223, AG=397766.5714
    AH  =sum(AE9:AG9)   <- as written in AH9  (pattern 16 of 16 in this row)  fmt "$"#,##0
        values: AH=1882040.507
[10] B="Total check" | L:N="-"
    C:K,O:AH  =if(sum(C5:C9)=C4,"PASS","FAIL")   <- as written in C10
        values: C=PASS, D=PASS, E=PASS, F=PASS, G=PASS, H=PASS, I=PASS, J=PASS, K=PASS, O=PASS, P=PASS, Q=PASS, R=PASS, S=PASS, T=PASS, U=PASS, V=PASS, W=PASS, X=PASS, Y=PASS, Z=PASS, AA=PASS, AB=PASS, AC=PASS, AD=PASS, AE=PASS, AF=PASS, AG=PASS, AH=PASS
[11] A="Treatment rounds"
[12] B="Total adjusted child-rounds of deworming delivered, 2014-2021"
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
    Q:R  =sumif('Nigeria - No. of children dewor'!$B$4:$K$4,Q14,'Nigeria - No. of children dewor'!$B$9:$K$9)   <- as written in Q12  (pattern 15 of 29 in this row)  fmt #,##0
        values: Q=2173236.069, R=265850.0433
    S  =sumif('Nigeria - No. of children dewor'!$L$4:$V$4,S14,'Nigeria - No. of children dewor'!$L$9:$V$9)   <- as written in S12  (pattern 16 of 29 in this row)  fmt #,##0
        values: S=3372429.556
    T  =sumif('2019 Nigeria - No. of children '!$L$4:$T$4,T14,'2019 Nigeria - No. of children '!$L$9:$T$9)   <- as written in T12  (pattern 17 of 29 in this row)  fmt #,##0
        values: T=1134743.58
    U:V  =sumif('Nigeria - No. of children dewor'!$Y$4:$AJ$4,U14,'Nigeria - No. of children dewor'!$Y$9:$AJ$9)   <- as written in U12  (pattern 18 of 29 in this row)  fmt #,##0
        values: U=3415282.843, V=2873274.914
    W:X  =sumif('2019 Nigeria - No. of children '!$AA$4:$AF$4,W14,'2019 Nigeria - No. of children '!$AA$9:$AF$9)   <- as written in W12  (pattern 19 of 29 in this row)  fmt #,##0
        values: W=1352929.618, X=185438.3858
    Y  ='Nigeria - No. of children dewor'!AU9   <- as written in Y12  (pattern 20 of 29 in this row)  fmt #,##0
        values: Y=792674.3205
    Z  =sum(Q12:R12)   <- as written in Z12  (pattern 21 of 29 in this row)  fmt #,##0
        values: Z=2439086.113
    AA  =sum(S12:T12)   <- as written in AA12  (pattern 22 of 29 in this row)  fmt #,##0
        values: AA=4507173.136
    AB  =sum(U12:V12)   <- as written in AB12  (pattern 23 of 29 in this row)  fmt #,##0
        values: AB=6288557.758
    AC  =sum(W12:X12)   <- as written in AC12  (pattern 24 of 29 in this row)  fmt #,##0
        values: AC=1538368.004
    AD  =sum(Q12:Y12)   <- as written in AD12  (pattern 25 of 29 in this row)  fmt #,##0
        values: AD=15565859.33
    AE  =sum('Pakistan - No. of children dewo'!B8:C8)   <- as written in AE12  (pattern 26 of 29 in this row)  fmt #,##0
        values: AE=307898.387
    AF  =sum('Pakistan - No. of children dewo'!F8:G8)   <- as written in AF12  (pattern 27 of 29 in this row)  fmt #,##0
        values: AF=6621942.238
    AG  =sum('Pakistan - No. of children dewo'!H8)   <- as written in AG12  (pattern 28 of 29 in this row)  fmt #,##0
        values: AG=1519633.074
    AH  =sum(AE12:AG12)   <- as written in AH12  (pattern 29 of 29 in this row)  fmt #,##0
        values: AH=8449473.699
[13] B="Total check" | C:N="-" | Q:AD="-"
    O  =if(O12=sum('Kenya - No. of children deworme'!C15:I15),"PASS","FAIL")   <- as written in O13  (pattern 1 of 6 in this row)
        values: O=PASS
    P  =if(P12=sum('Vietnam - no. of children dewor'!B7:E7),"PASS","FAIL")   <- as written in P13  (pattern 2 of 6 in this row)
        values: P=PASS
    AE  =if(AE12=sum('Pakistan - No. of children dewo'!B8:C8),"PASS","FAIL")   <- as written in AE13  (pattern 3 of 6 in this row)
        values: AE=PASS
    AF  =if(AF12=sum('Pakistan - No. of children dewo'!F8:G8),"PASS","FAIL")   <- as written in AF13  (pattern 4 of 6 in this row)
        values: AF=PASS
    AG  =if(AG12=sum('Pakistan - No. of children dewo'!H8),"PASS","FAIL")   <- as written in AG13  (pattern 5 of 6 in this row)
        values: AG=PASS
    AH  =if(AH12=sum('Pakistan - No. of children dewo'!B8:H8),"PASS","FAIL")   <- as written in AH13  (pattern 6 of 6 in this row)
        values: AH=PASS
[14] B="Expected treatment rounds per year for future programs" [note] | N="-" | Z:AD="-"
    C:M,O:Y,AE:AH  entered values: C=1, D=1, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2, M=2, O=1, P=1, Q=1, R=2, S=1, T=2, U=1, V=2, W=1, X=2, Y=2, AE=1, AF=1, AG=1, AH=1
[15] B="Total children dewormed per year"
    C:M,O:X,AE:AG  =C12/C14   <- as written in C15  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=57539568.76, D=64081166.2, E=79464464.25, F=19354943.17, G=16561709.49, H=13229233.07, I=24406318.61, J=2304889.383, K=72668979.75, L=6600406.006, M=2521785.352, O=33157049.66, P=2911742.768, Q=2173236.069, R=132925.0216, S=3372429.556, T=567371.7899, U=3415282.843, V=1436637.457, W=1352929.618, X=92719.19291, AE=307898.387, AF=6621942.238, AG=1519633.074
    N  =sum(C15:M15)   <- as written in N15  (pattern 2 of 9 in this row)  fmt #,##0
        values: N=358733464
    Y  =Y12   <- as written in Y15  (pattern 3 of 9 in this row)  fmt #,##0
        values: Y=792674.3205
    Z  =sum(Q15:R15)   <- as written in Z15  (pattern 4 of 9 in this row)  fmt #,##0
        values: Z=2306161.091
    AA  =sum(S15:T15)   <- as written in AA15  (pattern 5 of 9 in this row)  fmt #,##0
        values: AA=3939801.346
    AB  =sum(U15:V15)   <- as written in AB15  (pattern 6 of 9 in this row)  fmt #,##0
        values: AB=4851920.301
    AC  =sum(W15:X15)   <- as written in AC15  (pattern 7 of 9 in this row)  fmt #,##0
        values: AC=1445648.811
    AD  =sum(Q15:Y15)   <- as written in AD15  (pattern 8 of 9 in this row)  fmt #,##0
        values: AD=13336205.87
    AH  =sum(AE15:AG15)   <- as written in AH15  (pattern 9 of 9 in this row)  fmt #,##0
        values: AH=8449473.699
[16] A="Cost per child dewormed per year estimates"
[17] B="Total cost per child dewormed per year"
    C:K,O:X  =C4/(C$12/C$14)   <- as written in C17  (pattern 1 of 14 in this row)  fmt "$"#,##0.00
        values: C=0.357141634, D=0.3208828502, E=0.3404432396, F=0.4052889042, G=0.3968084798, H=0.3313616913, I=0.3947197146, J=0.886175256, K=0.3730705459, O=0.6475703603, P=0.6783862364, Q=1.097943156, R=2.195886312, S=0.6538470396, T=1.307694079, U=0.6093281326, V=1.218656265, W=1.42673968, X=2.85347936
    L  =sumproduct(E17:K17,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L17  (pattern 2 of 14 in this row)  fmt "$"#,##0.00
        values: L=0.3712426796
    M  =sumproduct(E17:K17,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M17  (pattern 3 of 14 in this row)  fmt "$"#,##0.00
        values: M=0.3712426796
    N  =N4/$N$15   <- as written in N17  (pattern 4 of 14 in this row)  fmt "$"#,##0.00
        values: N=0.3505447738
    Y  =Y4/Y$15   <- as written in Y17  (pattern 5 of 14 in this row)  fmt "$"#,##0.00
        values: Y=0.7550569188
    Z  =Z4/$Z$15   <- as written in Z17  (pattern 6 of 14 in this row)  fmt "$"#,##0.00
        values: Z=1.161227598
    AA  =AA4/$AA$15   <- as written in AA17  (pattern 7 of 14 in this row)  fmt "$"#,##0.00
        values: AA=0.7480077174
    AB  =AB4/$AB$15   <- as written in AB17  (pattern 8 of 14 in this row)  fmt "$"#,##0.00
        values: AB=0.7897481652
    AC  =AC4/$AC$15   <- as written in AC17  (pattern 9 of 14 in this row)  fmt "$"#,##0.00
        values: AC=1.518246103
    AD  =AD4/$AD$15   <- as written in AD17  (pattern 10 of 14 in this row)  fmt "$"#,##0.00
        values: AD=0.9185625878
    AE  =AE4/$AE$15   <- as written in AE17  (pattern 11 of 14 in this row)  fmt "$"#,##0.00
        values: AE=1.147345101
    AF  =AF4/$AF$15   <- as written in AF17  (pattern 12 of 14 in this row)  fmt "$"#,##0.00
        values: AF=0.6938017447
    AG  =AG4/$AG$15   <- as written in AG17  (pattern 13 of 14 in this row)  fmt "$"#,##0.00
        values: AG=0.8725057343
    AH  =AH4/$AH$15   <- as written in AH17  (pattern 14 of 14 in this row)  fmt "$"#,##0.00
        values: AH=0.742468653
[18] B="Deworm the World's costs per child dewormed per year"
    C:K,O:X  =C5/(C$12/C$14)   <- as written in C18  (pattern 1 of 14 in this row)  fmt "$"#,##0.00
        values: C=0.03634200919, D=0.0257387408, E=0.03255433449, F=0.08356431977, G=0.06018835196, H=0.02019933204, I=0.06505109663, J=0.2961018158, K=0.03996726732, O=0.3949118917, P=0.1380529731, Q=0.6471294678, R=1.294258936, S=0.4067423552, T=0.8134847105, U=0.3707393521, V=0.7414787042, W=0.8946161723, X=1.789232345
    L  =sumproduct(E18:K18,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L18  (pattern 2 of 14 in this row)  fmt "$"#,##0.00
        values: L=0.04668114496
    M  =sumproduct(E18:K18,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M18  (pattern 3 of 14 in this row)  fmt "$"#,##0.00
        values: M=0.04668114496
    N  =N5/$N$15   <- as written in N18  (pattern 4 of 14 in this row)  fmt "$"#,##0.00
        values: N=0.04009475794
    Y  =Y5/Y$15   <- as written in Y18  (pattern 5 of 14 in this row)  fmt "$"#,##0.00
        values: Y=0.5085569062
    Z  =Z5/$Z$15   <- as written in Z18  (pattern 6 of 14 in this row)  fmt "$"#,##0.00
        values: Z=0.68442942
    AA  =AA5/$AA$15   <- as written in AA18  (pattern 7 of 14 in this row)  fmt "$"#,##0.00
        values: AA=0.4653174248
    AB  =AB5/$AB$15   <- as written in AB18  (pattern 8 of 14 in this row)  fmt "$"#,##0.00
        values: AB=0.4805140407
    AC  =AC5/$AC$15   <- as written in AC18  (pattern 9 of 14 in this row)  fmt "$"#,##0.00
        values: AC=0.9519939316
    AD  =AD5/$AD$15   <- as written in AD18  (pattern 10 of 14 in this row)  fmt "$"#,##0.00
        values: AD=0.5640620363
    AE  =AE5/$AE$15   <- as written in AE18  (pattern 11 of 14 in this row)  fmt "$"#,##0.00
        values: AE=0.7836234434
    AF  =AF5/$AF$15   <- as written in AF18  (pattern 12 of 14 in this row)  fmt "$"#,##0.00
        values: AF=0.2911877929
    AG  =AG5/$AG$15   <- as written in AG18  (pattern 13 of 14 in this row)  fmt "$"#,##0.00
        values: AG=0.2297620432
    AH  =AH5/$AH$15   <- as written in AH18  (pattern 14 of 14 in this row)  fmt "$"#,##0.00
        values: AH=0.2980847362
[19] B="Deworm the World's partners' costs per child dewormed per year (excluding donated drugs)"
    C:K,O:X  =C6/(C$12/C$14)   <- as written in C19  (pattern 1 of 14 in this row)  fmt "$"#,##0.00
        values: C=3.949851071e-05, D=0, E=0, F=0, G=0.001598319591, H=0.0004402068518, I=3.072974716e-06, J=0, K=0, O=0.0149074935, P=0.09311704844, Q=0.03863636585, R=0.0772727317, S=0.01511279499, T=0.03022558997, U=0.005485123507, V=0.01097024701, W=0, X=0
    L  =sumproduct(E19:K19,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L19  (pattern 2 of 14 in this row)  fmt "$"#,##0.00
        values: L=0.0001419774001
    M  =sumproduct(E19:K19,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M19  (pattern 3 of 14 in this row)  fmt "$"#,##0.00
        values: M=0.0001419774001
    N  =N6/$N$15   <- as written in N19  (pattern 4 of 14 in this row)  fmt "$"#,##0.00
        values: N=9.65681614e-05
    Y  =Y6/Y$15   <- as written in Y19  (pattern 5 of 14 in this row)  fmt "$"#,##0.00
        values: Y=0
    Z  =Z6/$Z$15   <- as written in Z19  (pattern 6 of 14 in this row)  fmt "$"#,##0.00
        values: Z=0.04086333073
    AA  =AA6/$AA$15   <- as written in AA19  (pattern 7 of 14 in this row)  fmt "$"#,##0.00
        values: AA=0.01728919242
    AB  =AB6/$AB$15   <- as written in AB19  (pattern 8 of 14 in this row)  fmt "$"#,##0.00
        values: AB=0.007109250326
    AC  =AC6/$AC$15   <- as written in AC19  (pattern 9 of 14 in this row)  fmt "$"#,##0.00
        values: AC=0
    AD  =AD6/$AD$15   <- as written in AD19  (pattern 10 of 14 in this row)  fmt "$"#,##0.00
        values: AD=0.01476033925
    AE  =AE6/$AE$15   <- as written in AE19  (pattern 11 of 14 in this row)  fmt "$"#,##0.00
        values: AE=0
    AF  =AF6/$AF$15   <- as written in AF19  (pattern 12 of 14 in this row)  fmt "$"#,##0.00
        values: AF=0.1638310878
    AG  =AG6/$AG$15   <- as written in AG19  (pattern 13 of 14 in this row)  fmt "$"#,##0.00
        values: AG=0.3485709866
    AH  =AH6/$AH$15   <- as written in AH19  (pattern 14 of 14 in this row)  fmt "$"#,##0.00
        values: AH=0.1910864579
[20] B="Costs of donated drugs per child dewormed per year"
    C:K,O:X  =C7/(C$12/C$14)   <- as written in C20  (pattern 1 of 14 in this row)  fmt "$"#,##0.00
        values: C=0.008248600759, D=0.009572629271, E=0.0213819898, F=0.007156929299, G=0.009578840262, H=0.004922319663, I=0, J=0.02838769507, K=0.01173637614, O=0.0371474777, P=0.045203613, Q=0.08113871448, R=0.162277429, S=0.03583777351, T=0.07167554701, U=0.05030514661, V=0.1006102932, W=0.1041015216, X=0.2082030432
    L  =sumproduct(E20:K20,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L20  (pattern 2 of 14 in this row)  fmt "$"#,##0.00
        values: L=0.01306936601
    M  =sumproduct(E20:K20,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M20  (pattern 3 of 14 in this row)  fmt "$"#,##0.00
        values: M=0.01306936601
    N  =N7/$N$15   <- as written in N20  (pattern 4 of 14 in this row)  fmt "$"#,##0.00
        values: N=0.01133916506
    Y  =Y7/Y$15   <- as written in Y20  (pattern 5 of 14 in this row)  fmt "$"#,##0.00
        values: Y=0.01998298619
    Z  =Z7/$Z$15   <- as written in Z20  (pattern 6 of 14 in this row)  fmt "$"#,##0.00
        values: Z=0.08581547597
    AA  =AA7/$AA$15   <- as written in AA20  (pattern 7 of 14 in this row)  fmt "$"#,##0.00
        values: AA=0.04099878035
    AB  =AB7/$AB$15   <- as written in AB20  (pattern 8 of 14 in this row)  fmt "$"#,##0.00
        values: AB=0.06520033315
    AC  =AC7/$AC$15   <- as written in AC20  (pattern 9 of 14 in this row)  fmt "$"#,##0.00
        values: AC=0.1107782532
    AD  =AD7/$AD$15   <- as written in AD20  (pattern 10 of 14 in this row)  fmt "$"#,##0.00
        values: AD=0.06386858752
    AE  =AE7/$AE$15   <- as written in AE20  (pattern 11 of 14 in this row)  fmt "$"#,##0.00
        values: AE=0.01951812758
    AF  =AF7/$AF$15   <- as written in AF20  (pattern 12 of 14 in this row)  fmt "$"#,##0.00
        values: AF=0.03064238598
    AG  =AG7/$AG$15   <- as written in AG20  (pattern 13 of 14 in this row)  fmt "$"#,##0.00
        values: AG=0.03242098427
    AH  =AH7/$AH$15   <- as written in AH20  (pattern 14 of 14 in this row)  fmt "$"#,##0.00
        values: AH=0.03055689848
[21] B="Government financial costs per child dewormed per year"
    C:K,O:X  =C8/(C$12/C$14)   <- as written in C21  (pattern 1 of 14 in this row)  fmt "$"#,##0.00
        values: C=0.05771616847, D=0.03077612305, E=0.03171155823, F=0.05977229804, G=0.07064761096, H=0.05100447573, I=0.07487018793, J=0.3068903881, K=0.06657154535, O=0.006332398414, P=0.198496731, Q=0.001655538105, R=0.003311076209, S=0, T=0, U=0, V=0, W=0, X=0
    L  =sumproduct(E21:K21,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L21  (pattern 2 of 14 in this row)  fmt "$"#,##0.00
        values: L=0.05655483421
    M  =sumproduct(E21:K21,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M21  (pattern 3 of 14 in this row)  fmt "$"#,##0.00
        values: M=0.05655483421
    N  =N8/$N$15   <- as written in N21  (pattern 4 of 14 in this row)  fmt "$"#,##0.00
        values: N=0.05069808698
    Y  =Y8/Y$15   <- as written in Y21  (pattern 5 of 14 in this row)  fmt "$"#,##0.00
        values: Y=0
    Z  =Z8/$Z$15   <- as written in Z21  (pattern 6 of 14 in this row)  fmt "$"#,##0.00
        values: Z=0.001750961811
    AA  =AA8/$AA$15   <- as written in AA21  (pattern 7 of 14 in this row)  fmt "$"#,##0.00
        values: AA=0
    AB  =AB8/$AB$15   <- as written in AB21  (pattern 8 of 14 in this row)  fmt "$"#,##0.00
        values: AB=0
    AC  =AC8/$AC$15   <- as written in AC21  (pattern 9 of 14 in this row)  fmt "$"#,##0.00
        values: AC=0
    AD  =AD8/$AD$15   <- as written in AD21  (pattern 10 of 14 in this row)  fmt "$"#,##0.00
        values: AD=0.000302784768
    AE  =AE8/$AE$15   <- as written in AE21  (pattern 11 of 14 in this row)  fmt "$"#,##0.00
        values: AE=0
    AF  =AF8/$AF$15   <- as written in AF21  (pattern 12 of 14 in this row)  fmt "$"#,##0.00
        values: AF=0
    AG  =AG8/$AG$15   <- as written in AG21  (pattern 13 of 14 in this row)  fmt "$"#,##0.00
        values: AG=0
    AH  =AH8/$AH$15   <- as written in AH21  (pattern 14 of 14 in this row)  fmt "$"#,##0.00
        values: AH=0
[22] B="Government staff time costs per child dewormed per year"
    C  =C17-sum(C18:C21)   <- as written in C22  (pattern 1 of 15 in this row)  fmt "$"#,##0.00
        values: C=0.254795357
    D:K,O:X  =D9/(D$12/D$14)   <- as written in D22  (pattern 2 of 15 in this row)  fmt "$"#,##0.00
        values: D=0.254795357, E=0.254795357, F=0.254795357, G=0.254795357, H=0.254795357, I=0.254795357, J=0.254795357, K=0.254795357, O=0.194271099, P=0.2035158709, Q=0.3293830698, R=0.6587661396, S=0.1961541159, T=0.3923082317, U=0.1827985104, V=0.3655970208, W=0.4280219858, X=0.8560439717
    L  =sumproduct(E22:K22,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L22  (pattern 3 of 15 in this row)  fmt "$"#,##0.00
        values: L=0.254795357
    M  =sumproduct(E22:K22,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M22  (pattern 4 of 15 in this row)  fmt "$"#,##0.00
        values: M=0.254795357
    N  =N9/$N$15   <- as written in N22  (pattern 5 of 15 in this row)  fmt "$"#,##0.00
        values: N=0.2483161957
    Y  =Y9/Y$15   <- as written in Y22  (pattern 6 of 15 in this row)  fmt "$"#,##0.00
        values: Y=0.2265170264
    Z  =Z9/$Z$15   <- as written in Z22  (pattern 7 of 15 in this row)  fmt "$"#,##0.00
        values: Z=0.3483684095
    AA  =AA9/$AA$15   <- as written in AA22  (pattern 8 of 15 in this row)  fmt "$"#,##0.00
        values: AA=0.2244023198
    AB  =AB9/$AB$15   <- as written in AB22  (pattern 9 of 15 in this row)  fmt "$"#,##0.00
        values: AB=0.2369245411
    AC  =AC9/$AC$15   <- as written in AC22  (pattern 10 of 15 in this row)  fmt "$"#,##0.00
        values: AC=0.455473918
    AD  =AD9/$AD$15   <- as written in AD22  (pattern 11 of 15 in this row)  fmt "$"#,##0.00
        values: AD=0.27556884
    AE  =AE9/$AE$15   <- as written in AE22  (pattern 12 of 15 in this row)  fmt "$"#,##0.00
        values: AE=0.3442035304
    AF  =AF9/$AF$15   <- as written in AF22  (pattern 13 of 15 in this row)  fmt "$"#,##0.00
        values: AF=0.2081404781
    AG  =AG9/$AG$15   <- as written in AG22  (pattern 14 of 15 in this row)  fmt "$"#,##0.00
        values: AG=0.2617517203
    AH  =AH9/$AH$15   <- as written in AH22  (pattern 15 of 15 in this row)  fmt "$"#,##0.00
        values: AH=0.2227405604
[24] A="Percentage of costs covered by funder"
[25] B="Deworm the World"
    C:AH  =C18/C$17   <- as written in C25  fmt 0%
        values: C=0.1017579742, D=0.08021226682, E=0.09562338359, F=0.2061845733, G=0.1516811132, H=0.06095856151, I=0.1648032622, J=0.3341346013, K=0.107130589, L=0.1257429372, M=0.1257429372, N=0.1143784216, O=0.6098362678, P=0.2035020254, Q=0.5894016136, R=0.5894016136, S=0.6220757006, T=0.6220757006, U=0.6084395784, V=0.6084395784, W=0.6270353205, X=0.6270353205, Y=0.673534529, Z=0.5894016136, AA=0.6220757006, AB=0.6084395784, AC=0.6270353205, AD=0.6140703353, AE=0.6829884421, AF=0.4196988478, AG=0.2633358546, AH=0.4014778739
[26] B="Other philanthropic actors"
    C:AH  =C19/C$17   <- as written in C26  fmt 0%
        values: C=0.0001105962088, D=0, E=0, F=0, G=0.004027937083, H=0.001328478407, I=7.785207079e-06, J=0, K=0, L=0.0003824382482, M=0.0003824382482, N=0.0002754802485, O=0.02302065446, P=0.137262585, Q=0.03518976883, R=0.03518976883, S=0.02311365514, T=0.02311365514, U=0.009001920662, V=0.009001920662, W=0, X=0, Y=0, Z=0.03518976883, AA=0.02311365514, AB=0.009001920662, AC=0, AD=0.01606895322, AE=0, AF=0.2361353067, AG=0.3995056684, AH=0.2573663644
[27] B="Drug donations"
    C:AH  =C20/C$17   <- as written in C27  fmt 0%
        values: C=0.02309616123, D=0.02983216232, E=0.06280632808, F=0.01765883355, G=0.02413970656, H=0.01485482417, I=0, J=0.03203395138, K=0.03145886554, L=0.03520437365, M=0.03520437365, N=0.03234726605, O=0.05736438846, P=0.06663403615, Q=0.07390065144, R=0.07390065144, S=0.05481063817, T=0.05481063817, U=0.08255838509, V=0.08255838509, W=0.07296462213, X=0.07296462213, Y=0.02646553617, Z=0.07390065144, AA=0.05481063817, AB=0.08255838509, AC=0.07296462213, AD=0.06953101331, AE=0.01701155786, AF=0.04416591082, AG=0.03715847701, AH=0.04115580955
[28] B="Government financial costs"
    C:AH  =C21/C$17   <- as written in C28  fmt 0%
        values: C=0.1616058252, D=0.09591077563, E=0.09314785711, F=0.1474807167, G=0.1780395696, H=0.1539238755, I=0.1896793729, J=0.3463089112, K=0.1784422439, L=0.1523392576, M=0.1523392576, N=0.1446265663, O=0.009778703292, P=0.2926013535, Q=0.001507854114, R=0.001507854114, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0.001507854114, AA=0, AB=0, AC=0, AD=0.0003296288919, AE=0, AF=0, AG=0, AH=0
[29] B="Government staff time"
    C:AH  =C22/C$17   <- as written in C29  fmt 0%
        values: C=0.7134294431, D=0.7940447952, E=0.7484224312, F=0.6286758765, G=0.6421116735, H=0.7689342604, I=0.6455095797, J=0.2875225361, K=0.6829683015, L=0.6863309932, M=0.6863309932, N=0.7083722657, O=0.299999986, P=0.3, Q=0.300000112, R=0.300000112, S=0.3000000061, T=0.3000000061, U=0.3000001159, V=0.3000001159, W=0.3000000574, X=0.3000000574, Y=0.2999999348, Z=0.300000112, AA=0.3000000061, AB=0.3000001159, AC=0.3000000574, AD=0.3000000693, AE=0.3, AF=0.2999999347, AG=0.3, AH=0.2999999522
[30] B="Total government"
    C:AH  =sum(C28:C29)   <- as written in C30  fmt 0%
        values: C=0.8750352683, D=0.8899555709, E=0.8415702883, F=0.7761565931, G=0.8201512431, H=0.9228581359, I=0.8351889526, J=0.6338314473, K=0.8614105454, L=0.8386702509, M=0.8386702509, N=0.8529988321, O=0.3097786893, P=0.5926013535, Q=0.3015079661, R=0.3015079661, S=0.3000000061, T=0.3000000061, U=0.3000001159, V=0.3000001159, W=0.3000000574, X=0.3000000574, Y=0.2999999348, Z=0.3015079661, AA=0.3000000061, AB=0.3000001159, AC=0.3000000574, AD=0.3003296982, AE=0.3, AF=0.2999999347, AG=0.3, AH=0.2999999522
```
