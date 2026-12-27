# Detailed summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="India" | O="Kenya" | P="Vietnam" | Q="Nigeria" | AC="Pakistan" [note]
[2] C="Madhya Pradesh" | D="Rajasthan" | E="Bihar" | F="Chhattisgarh" | G="Jharkhand" | H="Karnataka" | I="Telangana" | J="Tripura" | K="Uttar Pradesh" | L="Haryana" [note] | M="Uttarakhand" [note] | N="Overall" [note] | Q:R="Cross River" | S:T="Rivers" | U="Oyo" | V="Ogun" | W="Lagos" | X="Forward-looking estimate for districts with one treatment round per year" | Y="Forward-looking estimate for districts with two treatment rounds per year" | Z="Cross River (Overall)" | AA="Rivers (Overall)" | AB="Overall" [note]
[3] A="Costs, 2014-2018"
[4] B="Total costs for treatment rounds supported by Deworm the World" | L:M="-" | W:Y="-" | AC="-"
    C:K  =sumif('Costs by treatment round'!$C$2:$AJ$2,C2,'Costs by treatment round'!$C$48:$AJ$48)   <- as written in C4  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: C=20549775.6, D=20562547.25, E=27053139.64, F=7844343.707, G=6571826.767, H=4383661.046, I=9633655.115, J=2042535.939, K=27110655.94
    N  =sum(C4:K4)   <- as written in N4  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: N=125752141
    O  ='Costs by treatment round'!AW48   <- as written in O4  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: O=17878115.88
    P  ='Costs by treatment round'!BF48   <- as written in P4  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: P=1975286.218
    Q:R  =sumif('Costs by treatment round'!$BI$2:$BU$2,Q2,'Costs by treatment round'!$BI$48:$BU$48)*(Q12/sum($Q$12:$R$12))   <- as written in Q4  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: Q=1892173.08, R=304904.0711
    S:T  =sumif('Costs by treatment round'!$BI$2:$BU$2,S2,'Costs by treatment round'!$BI$48:$BU$48)*(S12/sum($S$12:$T$12))   <- as written in S4  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: S=1519189.604, T=448736.1263
    U:V  =sumif('Costs by treatment round'!$BI$2:$BU$2,U2,'Costs by treatment round'!$BI$48:$BU$48)   <- as written in U4  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: U=1727113.286, V=1269044.075
    Z  =sum(Q4:R4)   <- as written in Z4  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: Z=2197077.151
    AA  =sum(S4:T4)   <- as written in AA4  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: AA=1967925.731
    AB  =sum(Q4:V4)   <- as written in AB4  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: AB=7161160.243
[5] B="Total costs covered by Deworm the World" | L:M="-" | W:Y="-" | AC="-"
    C:K  =sumif('Costs by treatment round'!$C$2:$AJ$2,C2,'Costs by treatment round'!$C$37:$AJ$37)   <- as written in C5  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: C=2091103.536, D=1649368.527, E=2586912.749, F=1617382.66, G=996822.0001, H=267221.6715, I=1587657.79, J=682481.9315, K=2904380.54
    N  =sum(C5:K5)   <- as written in N5  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: N=14383331.4
    O  ='Costs by treatment round'!AW37   <- as written in O5  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: O=10915412.2
    P  ='Costs by treatment round'!BF41   <- as written in P5  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: P=401974.746
    Q:R  =sumif('Costs by treatment round'!$BI$2:$BU$2,Q2,'Costs by treatment round'!$BI$37:$BU$37)*(Q12/sum($Q$12:$R$12))   <- as written in Q5  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: Q=1113276.853, R=179393.0208
    S:T  =sumif('Costs by treatment round'!$BI$2:$BU$2,S2,'Costs by treatment round'!$BI$37:$BU$37)*(S12/sum($S$12:$T$12))   <- as written in S5  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: S=936101.7278, T=276504.4349
    U:V  =sumif('Costs by treatment round'!$BI$2:$BU$2,U2,'Costs by treatment round'!$BI$37:$BU$37)   <- as written in U5  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: U=1059794.996, V=836291.6067
    Z  =sum(Q5:R5)   <- as written in Z5  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: Z=1292669.874
    AA  =sum(S5:T5)   <- as written in AA5  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: AA=1212606.163
    AB  =sum(Q5:V5)   <- as written in AB5  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: AB=4401362.64
[6] B="Total costs covered by Deworm the World's partners (excluding donated drugs)" | L:M="-" | W:Y="-" | AC="-"
    C:K  =sumif('Costs by treatment round'!$C$2:$AJ$2,C2,'Costs by treatment round'!$C$42:$AJ$42)-C7   <- as written in C6  (pattern 1 of 12 in this row)  fmt "$"#,##0
        values: C=2272.727273, D=0, E=0, F=0, G=26470.90474, H=5823.599043, I=75, J=0, K=0
    N  =sum(C6:K6)   <- as written in N6  (pattern 2 of 12 in this row)  fmt "$"#,##0
        values: N=34642.23106
    O  ='Costs by treatment round'!AW42-'Costs by treatment round'!AW13   <- as written in O6  (pattern 3 of 12 in this row)  fmt "$"#,##0
        values: O=384401.5024
    P  ='Costs by treatment round'!BF42-'Costs by treatment round'!BF13   <- as written in P6  (pattern 4 of 12 in this row)  fmt "$"#,##0
        values: P=271132.8923
    Q  =(sumif('Costs by treatment round'!BI2:BT2,Q2,'Costs by treatment round'!BI42:BU42)-sumif('Costs by treatment round'!BI2:BT2,Q2,'Costs by treatment round'!BI13:BT13))*(Q12/sum(Q12:R12))   <- as written in Q6  (pattern 5 of 12 in this row)  fmt "$"#,##0
        values: Q=71032.17222
    R  =(sumif('Costs by treatment round'!BI2:BT2,Q2,'Costs by treatment round'!BI42:BU42)-sumif('Costs by treatment round'!BI2:BT2,Q2,'Costs by treatment round'!BI13:BT13))*(R12/sum(Q12:R12))   <- as written in R6  (pattern 6 of 12 in this row)  fmt "$"#,##0
        values: R=11446.09799
    S  =(sumif('Costs by treatment round'!BI2:BU2,S2,'Costs by treatment round'!BI42:BU42)-sumif('Costs by treatment round'!$BI$2:$BU$2,S2,'Costs by treatment round'!$BI$13:$BU$13))*(S12/sum(S12:T12))   <- as written in S6  (pattern 7 of 12 in this row)  fmt "$"#,##0
        values: S=37118.00556
    T  =(sumif('Costs by treatment round'!BI2:BU2,T2,'Costs by treatment round'!BI42:BU42)-sumif('Costs by treatment round'!$BI$2:$BU$2,T2,'Costs by treatment round'!$BI$13:$BU$13))*(T12/sum(S12:T12))   <- as written in T6  (pattern 8 of 12 in this row)  fmt "$"#,##0
        values: T=10963.8652
    U:V  =(sumif('Costs by treatment round'!$BI$2:$BU$2,U$2,'Costs by treatment round'!$BI$42:$BU$42)-U7)   <- as written in U6  (pattern 9 of 12 in this row)  fmt "$"#,##0
        values: U=0, V=0
    Z  =sum(Q6:R6)   <- as written in Z6  (pattern 10 of 12 in this row)  fmt "$"#,##0
        values: Z=82478.27021
    AA  =sum(S6:T6)   <- as written in AA6  (pattern 11 of 12 in this row)  fmt "$"#,##0
        values: AA=48081.87076
    AB  =sum(Q6:V6)   <- as written in AB6  (pattern 12 of 12 in this row)  fmt "$"#,##0
        values: AB=130560.141
[7] B="Total costs of donated drugs" | L:M="-" | W:Y="-" | AC="-"
    C:K  =sumif('Costs by treatment round'!$C$2:$AJ$2,C2,'Costs by treatment round'!$C$13:$AJ$13)   <- as written in C7  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: C=474620.9305, D=613425.2473, E=1699108.364, F=138521.9598, G=158641.9697, H=65118.51408, I=0, J=65430.49697, K=852870.4801
    N  =sum(C7:K7)   <- as written in N7  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: N=4067737.962
    O  ='Costs by treatment round'!AW13   <- as written in O7  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: O=1155332.763
    P  ='Costs by treatment round'!BF13   <- as written in P7  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: P=131621.2932
    Q,S  =sumif('Costs by treatment round'!$BI$2:$BU$2,Q2,'Costs by treatment round'!$BI$13:$BU$13)*(Q12/sum(Q12:R12))   <- as written in Q7  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: Q=136734.2544, S=90212.97584
    R,T  =sumif('Costs by treatment round'!$BI$2:$BU$2,R2,'Costs by treatment round'!$BI$13:$BU$13)*(R12/sum(Q12:R12))   <- as written in R7  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: R=22033.30725, T=26646.98416
    U:V  =sumif('Costs by treatment round'!$BI$2:$BU$2,U2,'Costs by treatment round'!$BI$13:$BU$13)   <- as written in U7  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: U=149184.16, V=52039.12
    Z  =sum(Q7:R7)   <- as written in Z7  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: Z=158767.5617
    AA  =sum(S7:T7)   <- as written in AA7  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: AA=116859.96
    AB  =sum(Q7:V7)   <- as written in AB7  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: AB=476850.8017
[8] B="Total government financial costs" | L:M="-" | W:Y="-" | AC="-"
    C:K  =sumif('Costs by treatment round'!$C$2:$AJ$2,C2,'Costs by treatment round'!$C$43:$AJ$43)   <- as written in C8  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: C=3320963.444, D=1972169.856, E=2519941.986, F=1156889.432, G=1170045.209, H=674750.0973, I=1827305.661, J=707348.3972, K=4837686.281
    N  =sum(C8:K8)   <- as written in N8  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: N=18187100.36
    O  ='Costs by treatment round'!AW43   <- as written in O8  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: O=59534.64869
    P  ='Costs by treatment round'!BF43   <- as written in P8  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: P=577971.4208
    Q,S  =sumif('Costs by treatment round'!$BI$2:$BU$2,Q2,'Costs by treatment round'!$BI$43:$BU$43)*(Q12/sum(Q12:R12))   <- as written in Q8  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: Q=3477.617931, S=0
    R,T  =sumif('Costs by treatment round'!$BI$2:$BU$2,R2,'Costs by treatment round'!$BI$43:$BU$43)*(R12/sum(Q12:R12))   <- as written in R8  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: R=560.3820687, T=0
    U:V  =sumif('Costs by treatment round'!$BI$2:$BU$2,U2,'Costs by treatment round'!$BI$43:$BU$43)   <- as written in U8  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: U=0, V=0
    Z  =sum(Q8:R8)   <- as written in Z8  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: Z=4038
    AA  =sum(S8:T8)   <- as written in AA8  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: AA=0
    AB  =sum(Q8:V8)   <- as written in AB8  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: AB=4038
[9] B="Total costs of government staff time" | L:M="-" | W:Y="-" | AC="-"
    C:K  =sumif('Costs by treatment round'!$C$2:$AJ$2,C2,'Costs by treatment round'!$C$44:$AJ$44)   <- as written in C9  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: C=14660814.97, D=16327583.62, E=20247176.54, F=4931549.656, G=4219846.683, H=3370747.165, I=6218616.664, J=587275.1132, K=18515718.64
    N  =sum(C9:K9)   <- as written in N9  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: N=89079329.05
    O  ='Costs by treatment round'!AW44   <- as written in O9  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: O=5363434.764
    P  ='Costs by treatment round'!BF44   <- as written in P9  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: P=592585.8653
    Q,S  =sumif('Costs by treatment round'!$BI$2:$BU$2,Q2,'Costs by treatment round'!$BI$44:$BU$44)*(Q12/sum(Q12:R12))   <- as written in Q9  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: Q=567652.1824, S=455756.8952
    R,T  =sumif('Costs by treatment round'!$BI$2:$BU$2,R2,'Costs by treatment round'!$BI$44:$BU$44)*(R12/sum(Q12:R12))   <- as written in R9  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: R=91471.26296, T=134620.842
    U:V  =sumif('Costs by treatment round'!$BI$2:$BU$2,U2,'Costs by treatment round'!$BI$44:$BU$44)   <- as written in U9  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: U=518134.1299, V=380713.3486
    Z  =sum(Q9:R9)   <- as written in Z9  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: Z=659123.4453
    AA  =sum(S9:T9)   <- as written in AA9  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: AA=590377.7372
    AB  =sum(Q9:V9)   <- as written in AB9  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: AB=2148348.661
[10] B="Total check" | L:N="-" | W:AC="-"
    C:K,O:V  =if(sum(C5:C9)=C4,"PASS","FAIL")   <- as written in C10
        values: C=PASS, D=PASS, E=PASS, F=PASS, G=PASS, H=PASS, I=PASS, J=PASS, K=PASS, O=PASS, P=PASS, Q=PASS, R=PASS, S=PASS, T=PASS, U=PASS, V=PASS
[11] A="Treatment rounds"
[12] B="Total adjusted child-rounds of deworming delivered, 2014-2018" | W="-" | AC="-"
    C  =sum('India - No. of children deworme'!W34:Z34)   <- as written in C12  (pattern 1 of 23 in this row)  fmt #,##0
        values: C=57539568.76
    D  =sum('India - No. of children deworme'!AA34:AD34)   <- as written in D12  (pattern 2 of 23 in this row)  fmt #,##0
        values: D=64081166.2
    E  =sum('India - No. of children deworme'!C34:H34)   <- as written in E12  (pattern 3 of 23 in this row)  fmt #,##0
        values: E=158928928.5
    F  =sum('India - No. of children deworme'!I34:N34)   <- as written in F12  (pattern 4 of 23 in this row)  fmt #,##0
        values: F=38709886.34
    G  =sum('India - No. of children deworme'!Q34:T34)   <- as written in G12  (pattern 5 of 23 in this row)  fmt #,##0
        values: G=33123418.98
    H  =sum('India - No. of children deworme'!U34:V34)   <- as written in H12  (pattern 6 of 23 in this row)  fmt #,##0
        values: H=26458466.15
    I  =sum('India - No. of children deworme'!AE34:AJ34)   <- as written in I12  (pattern 7 of 23 in this row)  fmt #,##0
        values: I=48812637.22
    J  =sum('India - No. of children deworme'!AK34:AO34)   <- as written in J12  (pattern 8 of 23 in this row)  fmt #,##0
        values: J=4609778.766
    K  =sum('India - No. of children deworme'!AP34:AU34)   <- as written in K12  (pattern 9 of 23 in this row)  fmt #,##0
        values: K=145337959.5
    L  =sum('India - No. of children deworme'!O34:P34)   <- as written in L12  (pattern 10 of 23 in this row)  fmt #,##0
        values: L=13200812.01
    M  =sum('India - No. of children deworme'!AV34:AW34)   <- as written in M12  (pattern 11 of 23 in this row)  fmt #,##0
        values: M=5043570.705
    N  =sum(C12:K12)   <- as written in N12  (pattern 12 of 23 in this row)  fmt #,##0
        values: N=577601810.4
    O  =sum('Kenya - No. of children deworme'!C15:F15)   <- as written in O12  (pattern 13 of 23 in this row)  fmt #,##0
        values: O=27270487.62
    P  =sum('Vietnam - no. of children dewor'!B7:E7)   <- as written in P12  (pattern 14 of 23 in this row)  fmt #,##0
        values: P=2911742.768
    Q  =sumif('Nigeria - No. of children dewor'!B4:J4,Q14,'Nigeria - No. of children dewor'!B9:J9)   <- as written in Q12  (pattern 15 of 23 in this row)  fmt #,##0
        values: Q=1760284.967
    R  =sumif('Nigeria - No. of children dewor'!B4:J4,R14,'Nigeria - No. of children dewor'!B9:J9)   <- as written in R12  (pattern 16 of 23 in this row)  fmt #,##0
        values: R=283651.6693
    S:T  =sumif('Nigeria - No. of children dewor'!$K$4:$O$4,S14,'Nigeria - No. of children dewor'!$K$9:$O$9)   <- as written in S12  (pattern 17 of 23 in this row)  fmt #,##0
        values: S=2481404.309, T=732953.7763
    U  =sum('Nigeria - No. of children dewor'!P9:Q9)   <- as written in U12  (pattern 18 of 23 in this row)  fmt #,##0
        values: U=1670647.598
    V  =sum('Nigeria - No. of children dewor'!R9:S9)   <- as written in V12  (pattern 19 of 23 in this row)  fmt #,##0
        values: V=624140.815
    X:Y  =sumif($Q$14:$W$14,X14,$Q$12:$V$12)   <- as written in X12  (pattern 20 of 23 in this row)  fmt #,##0
        values: X=6536477.689, Y=1016605.446
    Z  =sum(Q12:R12)   <- as written in Z12  (pattern 21 of 23 in this row)  fmt #,##0
        values: Z=2043936.636
    AA  =sum(S12:T12)   <- as written in AA12  (pattern 22 of 23 in this row)  fmt #,##0
        values: AA=3214358.085
    AB  =sum(Q12:V12)   <- as written in AB12  (pattern 23 of 23 in this row)  fmt #,##0
        values: AB=7553083.135
[13] B="Total check" | C:N="-" | Q:X="-" | Z:AC="-"
    O  =if(O12=sum('Kenya - No. of children deworme'!C15:F15),"PASS","FAIL")   <- as written in O13  (pattern 1 of 3 in this row)
        values: O=PASS
    P  =if(P12=sum('Vietnam - no. of children dewor'!B7:E7),"PASS","FAIL")   <- as written in P13  (pattern 2 of 3 in this row)
        values: P=PASS
    Y  =if(sum(X12:Y12)=sum('Nigeria - No. of children dewor'!B9:S9),"PASS","FAIL")   <- as written in Y13  (pattern 3 of 3 in this row)
        values: Y=PASS
[14] B="Expected treatment rounds per year for future programs" [note] | N="-" | Z:AB="-"
    C:M,O:Y,AC  entered values: C=1, D=1, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2, M=2, O=1, P=1, Q=1, R=2, S=1, T=2, U=1, V=1, W=1, X=1, Y=2, AC=1
[15] B="Total children dewormed per year" | W="-"
    C:M,O:V  =C12/C14   <- as written in C15  (pattern 1 of 5 in this row)  fmt #,##0
        values: C=57539568.76, D=64081166.2, E=79464464.25, F=19354943.17, G=16561709.49, H=13229233.07, I=24406318.61, J=2304889.383, K=72668979.75, L=6600406.006, M=2521785.352, O=27270487.62, P=2911742.768, Q=1760284.967, R=141825.8347, S=2481404.309, T=366476.8881, U=1670647.598, V=624140.815
    N  =sum(C15:M15)   <- as written in N15  (pattern 2 of 5 in this row)  fmt #,##0
        values: N=358733464
    Z  =sum(Q15:R15)   <- as written in Z15  (pattern 3 of 5 in this row)  fmt #,##0
        values: Z=1902110.802
    AA  =sum(S15:T15)   <- as written in AA15  (pattern 4 of 5 in this row)  fmt #,##0
        values: AA=2847881.197
    AB  =sum(Q15:V15)   <- as written in AB15  (pattern 5 of 5 in this row)  fmt #,##0
        values: AB=7044780.412
    X:Y  EMPTY (no value, no formula)
[16] A="Cost per child dewormed per year estimates (forward-looking)"
[17] B="Total cost per child dewormed per year"
    C:K,O:V  =C4/(C$12/C$14)   <- as written in C17  (pattern 1 of 11 in this row)  fmt "$"#,##0.00
        values: C=0.357141634, D=0.3208828502, E=0.3404432396, F=0.4052889042, G=0.3968084798, H=0.3313616913, I=0.3947197146, J=0.886175256, K=0.3730705459, O=0.6555847527, P=0.6783862364, Q=1.074924297, R=2.149848593, S=0.612229776, T=1.224459552, U=1.033798683, V=2.033265643
    L  =sumproduct(E17:K17,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L17  (pattern 2 of 11 in this row)  fmt "$"#,##0.00
        values: L=0.3712426796
    M  =sumproduct(E17:K17,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M17  (pattern 3 of 11 in this row)  fmt "$"#,##0.00
        values: M=0.3712426796
    N  =N4/$N$15   <- as written in N17  (pattern 4 of 11 in this row)  fmt "$"#,##0.00
        values: N=0.3505447738
    W  =sumproduct({Q17,S17,U17:V17},{Q$12,S$12,U$12:V$12})/sum(Q$12,S$12,U$12:V$12)   <- as written in W17  (pattern 5 of 11 in this row)  fmt "$"#,##0.00
        values: W=0.9802710804
    X  =sumproduct({Q17,S17,U17:V17},{Q$27,S$27,U$27:V$27})/sum(Q$27,S$27,U$27:V$27)   <- as written in X17  (pattern 6 of 11 in this row)  fmt "$"#,##0.00
        values: X=0.9820786466
    Y  =sumproduct(if($Q$14:$W$14=2,Q17:W17),if($Q$14:$W$14=2,$Q$27:$W$27))/sum(if($Q$14:$W$14=2,$Q$27:$W$27))   <- as written in Y17  (pattern 7 of 11 in this row)  fmt "$"#,##0.00
        values: Y=1.286386041
    Z  =Z4/$Z$15   <- as written in Z17  (pattern 8 of 11 in this row)  fmt "$"#,##0.00
        values: Z=1.155073169
    AA  =AA4/$AA$15   <- as written in AA17  (pattern 9 of 11 in this row)  fmt "$"#,##0.00
        values: AA=0.6910139835
    AB  =AB4/$AB$15   <- as written in AB17  (pattern 10 of 11 in this row)  fmt "$"#,##0.00
        values: AB=1.016520008
    AC  =sumproduct({Q17,S17,U17:V17},{Q$12,S$12,U$12:V$12})/sum(Q$12,S$12,U$12:V$12)   <- as written in AC17  (pattern 11 of 11 in this row)  fmt "$"#,##0.00
        values: AC=0.9802710804
[18] B="Deworm the World's costs per child dewormed per year"
    C:K,O:V  =C5/(C$12/C$14)   <- as written in C18  (pattern 1 of 11 in this row)  fmt "$"#,##0.00
        values: C=0.03634200919, D=0.0257387408, E=0.03255433449, F=0.08356431977, G=0.06018835196, H=0.02019933204, I=0.06505109663, J=0.2961018158, K=0.03996726732, O=0.4002646508, P=0.1380529731, Q=0.632441266, R=1.264882532, S=0.3772467567, T=0.7544935135, U=0.6343617875, V=1.339908538
    L  =sumproduct(E18:K18,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L18  (pattern 2 of 11 in this row)  fmt "$"#,##0.00
        values: L=0.04668114496
    M  =sumproduct(E18:K18,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M18  (pattern 3 of 11 in this row)  fmt "$"#,##0.00
        values: M=0.04668114496
    N  =N5/$N$15   <- as written in N18  (pattern 4 of 11 in this row)  fmt "$"#,##0.00
        values: N=0.04009475794
    W  =sumproduct({Q18,S18,U18:V18},{Q$12,S$12,U$12:V$12})/sum(Q$12,S$12,U$12:V$12)   <- as written in W18  (pattern 5 of 11 in this row)  fmt "$"#,##0.00
        values: W=0.6036072288
    X  =sumproduct({Q18,S18,U18:V18},{Q$27,S$27,U$27:V$27})/sum(Q$27,S$27,U$27:V$27)   <- as written in X18  (pattern 6 of 11 in this row)  fmt "$"#,##0.00
        values: X=0.6127010703
    Y  =sumproduct(if($Q$14:$W$14=2,Q18:W18),if($Q$14:$W$14=2,$Q$27:$W$27))/sum(if($Q$14:$W$14=2,$Q$27:$W$27))   <- as written in Y18  (pattern 7 of 11 in this row)  fmt "$"#,##0.00
        values: Y=0.7886484454
    Z  =Z5/$Z$15   <- as written in Z18  (pattern 8 of 11 in this row)  fmt "$"#,##0.00
        values: Z=0.6795975675
    AA  =AA5/$AA$15   <- as written in AA18  (pattern 9 of 11 in this row)  fmt "$"#,##0.00
        values: AA=0.4257923975
    AB  =AB5/$AB$15   <- as written in AB18  (pattern 10 of 11 in this row)  fmt "$"#,##0.00
        values: AB=0.6247693161
    AC  =sumproduct({Q18,S18,U18:V18},{Q$12,S$12,U$12:V$12})/sum(Q$12,S$12,U$12:V$12)   <- as written in AC18  (pattern 11 of 11 in this row)  fmt "$"#,##0.00
        values: AC=0.6036072288
[19] B="Deworm the World's partners' costs per child dewormed per year (excluding donated drugs)"
    C:K,O:V  =C6/(C$12/C$14)   <- as written in C19  (pattern 1 of 11 in this row)  fmt "$"#,##0.00
        values: C=3.949851071e-05, D=0, E=0, F=0, G=0.001598319591, H=0.0004402068518, I=3.072974716e-06, J=0, K=0, O=0.01409587932, P=0.09311704844, Q=0.04035265514, R=0.08070531028, S=0.01495846744, T=0.02991693488, U=0, V=0
    L  =sumproduct(E19:K19,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L19  (pattern 2 of 11 in this row)  fmt "$"#,##0.00
        values: L=0.0001419774001
    M  =sumproduct(E19:K19,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M19  (pattern 3 of 11 in this row)  fmt "$"#,##0.00
        values: M=0.0001419774001
    N  =N6/$N$15   <- as written in N19  (pattern 4 of 11 in this row)  fmt "$"#,##0.00
        values: N=9.65681614e-05
    W  =sumproduct({Q19,S19,U19:V19},{Q$12,S$12,U$12:V$12})/sum(Q$12,S$12,U$12:V$12)   <- as written in W19  (pattern 5 of 11 in this row)  fmt "$"#,##0.00
        values: W=0.01654563557
    X  =sumproduct({Q19,S19,U19:V19},{Q$27,S$27,U$27:V$27})/sum(Q$27,S$27,U$27:V$27)   <- as written in X19  (pattern 6 of 11 in this row)  fmt "$"#,##0.00
        values: X=0.008264100068
    Y  =sumproduct(if($Q$14:$W$14=2,Q19:W19),if($Q$14:$W$14=2,$Q$27:$W$27))/sum(if($Q$14:$W$14=2,$Q$27:$W$27))   <- as written in Y19  (pattern 7 of 11 in this row)  fmt "$"#,##0.00
        values: Y=0.03331566299
    Z  =Z6/$Z$15   <- as written in Z19  (pattern 8 of 11 in this row)  fmt "$"#,##0.00
        values: Z=0.04336144358
    AA  =AA6/$AA$15   <- as written in AA19  (pattern 9 of 11 in this row)  fmt "$"#,##0.00
        values: AA=0.01688338362
    AB  =AB6/$AB$15   <- as written in AB19  (pattern 10 of 11 in this row)  fmt "$"#,##0.00
        values: AB=0.01853289007
    AC  =sumproduct({Q19,S19,U19:V19},{Q$12,S$12,U$12:V$12})/sum(Q$12,S$12,U$12:V$12)   <- as written in AC19  (pattern 11 of 11 in this row)  fmt "$"#,##0.00
        values: AC=0.01654563557
[20] B="Costs of donated drugs per child dewormed per year"
    C:K,O:V  =C7/(C$12/C$14)   <- as written in C20  (pattern 1 of 11 in this row)  fmt "$"#,##0.00
        values: C=0.008248600759, D=0.009572629271, E=0.0213819898, F=0.007156929299, G=0.009578840262, H=0.004922319663, I=0, J=0.02838769507, K=0.01173637614, O=0.04236568041, P=0.045203613, Q=0.07767734031, R=0.1553546806, S=0.03635561344, T=0.07271122687, U=0.08929720439, V=0.08337721032
    L  =sumproduct(E20:K20,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L20  (pattern 2 of 11 in this row)  fmt "$"#,##0.00
        values: L=0.01306936601
    M  =sumproduct(E20:K20,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M20  (pattern 3 of 11 in this row)  fmt "$"#,##0.00
        values: M=0.01306936601
    N  =N7/$N$15   <- as written in N20  (pattern 4 of 11 in this row)  fmt "$"#,##0.00
        values: N=0.01133916506
    W  =sumproduct({Q20,S20,U20:V20},{Q$12,S$12,U$12:V$12})/sum(Q$12,S$12,U$12:V$12)   <- as written in W20  (pattern 5 of 11 in this row)  fmt "$"#,##0.00
        values: W=0.06550477652
    X  =sumproduct({Q20,S20,U20:V20},{Q$27,S$27,U$27:V$27})/sum(Q$27,S$27,U$27:V$27)   <- as written in X20  (pattern 6 of 11 in this row)  fmt "$"#,##0.00
        values: X=0.06638388872
    Y  =sumproduct(if($Q$14:$W$14=2,Q20:W20),if($Q$14:$W$14=2,$Q$27:$W$27))/sum(if($Q$14:$W$14=2,$Q$27:$W$27))   <- as written in Y20  (pattern 7 of 11 in this row)  fmt "$"#,##0.00
        values: Y=0.07824167803
    Z  =Z7/$Z$15   <- as written in Z20  (pattern 8 of 11 in this row)  fmt "$"#,##0.00
        values: Z=0.08346914466
    AA  =AA7/$AA$15   <- as written in AA20  (pattern 9 of 11 in this row)  fmt "$"#,##0.00
        values: AA=0.04103400104
    AB  =AB7/$AB$15   <- as written in AB20  (pattern 10 of 11 in this row)  fmt "$"#,##0.00
        values: AB=0.06768852594
    AC  =sumproduct({Q20,S20,U20:V20},{Q$12,S$12,U$12:V$12})/sum(Q$12,S$12,U$12:V$12)   <- as written in AC20  (pattern 11 of 11 in this row)  fmt "$"#,##0.00
        values: AC=0.06550477652
[21] B="Government financial costs per child dewormed per year"
    C:K,O:V  =C8/(C$12/C$14)   <- as written in C21  (pattern 1 of 11 in this row)  fmt "$"#,##0.00
        values: C=0.05771616847, D=0.03077612305, E=0.03171155823, F=0.05977229804, G=0.07064761096, H=0.05100447573, I=0.07487018793, J=0.3068903881, K=0.06657154535, O=0.002183116398, P=0.198496731, Q=0.001975599404, R=0.003951198807, S=0, T=0, U=0, V=0
    L  =sumproduct(E21:K21,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L21  (pattern 2 of 11 in this row)  fmt "$"#,##0.00
        values: L=0.05655483421
    M  =sumproduct(E21:K21,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M21  (pattern 3 of 11 in this row)  fmt "$"#,##0.00
        values: M=0.05655483421
    N  =N8/$N$15   <- as written in N21  (pattern 4 of 11 in this row)  fmt "$"#,##0.00
        values: N=0.05069808698
    W  =sumproduct({Q21,S21,U21:V21},{Q$12,S$12,U$12:V$12})/sum(Q$12,S$12,U$12:V$12)   <- as written in W21  (pattern 5 of 11 in this row)  fmt "$"#,##0.00
        values: W=0.0005320324029
    X  =sumproduct({Q21,S21,U21:V21},{Q$27,S$27,U$27:V$27})/sum(Q$27,S$27,U$27:V$27)   <- as written in X21  (pattern 6 of 11 in this row)  fmt "$"#,##0.00
        values: X=0.0001059232459
    Y  =sumproduct(if($Q$14:$W$14=2,Q21:W21),if($Q$14:$W$14=2,$Q$27:$W$27))/sum(if($Q$14:$W$14=2,$Q$27:$W$27))   <- as written in Y21  (pattern 7 of 11 in this row)  fmt "$"#,##0.00
        values: Y=0.0002644118926
    Z  =Z8/$Z$15   <- as written in Z21  (pattern 8 of 11 in this row)  fmt "$"#,##0.00
        values: Z=0.002122904721
    AA  =AA8/$AA$15   <- as written in AA21  (pattern 9 of 11 in this row)  fmt "$"#,##0.00
        values: AA=0
    AB  =AB8/$AB$15   <- as written in AB21  (pattern 10 of 11 in this row)  fmt "$"#,##0.00
        values: AB=0.0005731903287
    AC  =sumproduct({Q21,S21,U21:V21},{Q$12,S$12,U$12:V$12})/sum(Q$12,S$12,U$12:V$12)   <- as written in AC21  (pattern 11 of 11 in this row)  fmt "$"#,##0.00
        values: AC=0.0005320324029
[22] B="Government staff time costs per child dewormed per year"
    C  =C17-sum(C18:C21)   <- as written in C22  (pattern 1 of 12 in this row)  fmt "$"#,##0.00
        values: C=0.254795357
    D:K,O:V  =D9/(D$12/D$14)   <- as written in D22  (pattern 2 of 12 in this row)  fmt "$"#,##0.00
        values: D=0.254795357, E=0.254795357, F=0.254795357, G=0.254795357, H=0.254795357, I=0.254795357, J=0.254795357, K=0.254795357, O=0.1966754258, P=0.2035158709, Q=0.3224774357, R=0.6449548715, S=0.1836689384, T=0.3673378768, U=0.3101396911, V=0.6099798946
    L  =sumproduct(E22:K22,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in L22  (pattern 3 of 12 in this row)  fmt "$"#,##0.00
        values: L=0.254795357
    M  =sumproduct(E22:K22,$E$12:$K$12)/sum($E$12:$K$12)   <- as written in M22  (pattern 4 of 12 in this row)  fmt "$"#,##0.00
        values: M=0.254795357
    N  =N9/$N$15   <- as written in N22  (pattern 5 of 12 in this row)  fmt "$"#,##0.00
        values: N=0.2483161957
    W  =sumproduct({Q22,S22,U22:V22},{Q$12,S$12,U$12:V$12})/sum(Q$12,S$12,U$12:V$12)   <- as written in W22  (pattern 6 of 12 in this row)  fmt "$"#,##0.00
        values: W=0.2940814071
    X  =sumproduct({Q22,S22,U22:V22},{Q$27,S$27,U$27:V$27})/sum(Q$27,S$27,U$27:V$27)   <- as written in X22  (pattern 7 of 12 in this row)  fmt "$"#,##0.00
        values: X=0.2946236642
    Y  =sumproduct(if($Q$14:$W$14=2,Q22:W22),if($Q$14:$W$14=2,$Q$27:$W$27))/sum(if($Q$14:$W$14=2,$Q$27:$W$27))   <- as written in Y22  (pattern 8 of 12 in this row)  fmt "$"#,##0.00
        values: Y=0.3859158423
    Z  =Z9/$Z$15   <- as written in Z22  (pattern 9 of 12 in this row)  fmt "$"#,##0.00
        values: Z=0.3465221083
    AA  =AA9/$AA$15   <- as written in AA22  (pattern 10 of 12 in this row)  fmt "$"#,##0.00
        values: AA=0.2073042014
    AB  =AB9/$AB$15   <- as written in AB22  (pattern 11 of 12 in this row)  fmt "$"#,##0.00
        values: AB=0.304956086
    AC  =sumproduct({Q22,S22,U22:V22},{Q$12,S$12,U$12:V$12})/sum(Q$12,S$12,U$12:V$12)   <- as written in AC22  (pattern 12 of 12 in this row)  fmt "$"#,##0.00
        values: AC=0.2940814071
[23] A="Weights for weighted averages"
[24] B="Additional spending opportunities, 2020-2022" | N="-" | X:AB="-"
    C  =sum('Spending opportunities'!L10:L12)+sum('Spending opportunities'!$L$15:$L$16)/counta($E$2:$M$2)   <- as written in C24  (pattern 1 of 13 in this row)  fmt "$"#,##0
        values: C=928105.4585
    D  =sum('Spending opportunities'!L5:L7)+sum('Spending opportunities'!$L$15:$L$16)/counta($E$2:$M$2)   <- as written in D24  (pattern 2 of 13 in this row)  fmt "$"#,##0
        values: D=735368.6042
    E:G,I:K  =sum('Spending opportunities'!$L$15:$L$16)/counta($E$2:$M$2)   <- as written in E24  (pattern 3 of 13 in this row)  fmt "$"#,##0
        values: E=326597.2857, F=326597.2857, G=326597.2857, I=326597.2857, J=326597.2857, K=326597.2857
    H  =sum('Spending opportunities'!L8:L9)+sum('Spending opportunities'!$L$15:$L$16)/counta($E$2:$M$2)   <- as written in H24  (pattern 4 of 13 in this row)  fmt "$"#,##0
        values: H=680457.0347
    L  =sum('Spending opportunities'!L3:L4)+sum('Spending opportunities'!$L$15:$L$16)/counta($E$2:$M$2)   <- as written in L24  (pattern 5 of 13 in this row)  fmt "$"#,##0
        values: L=657847.9342
    M  =sum('Spending opportunities'!L13:L14)+sum('Spending opportunities'!$L$15:$L$16)/counta($E$2:$M$2)   <- as written in M24  (pattern 6 of 13 in this row)  fmt "$"#,##0
        values: M=601664.6714
    O  ='Spending opportunities'!L17   <- as written in O24  (pattern 7 of 13 in this row)  fmt "$"#,##0
        values: O=2758648.34
    P:R  entered values: P=0, Q=0, R=0  fmt "$"#,##0
    S  =sum('Spending opportunities'!L21:L22)*(S12/sum(S12:T12))   <- as written in S24  (pattern 8 of 13 in this row)  fmt "$"#,##0
        values: S=1035101.321
    T  =sum('Spending opportunities'!L21:L22)*(T12/sum(S12:T12))   <- as written in T24  (pattern 9 of 13 in this row)  fmt "$"#,##0
        values: T=305746.7979
    U  ='Spending opportunities'!L19+'Spending opportunities'!L20   <- as written in U24  (pattern 10 of 13 in this row)  fmt "$"#,##0
        values: U=2038790.329
    V  ='Spending opportunities'!L18   <- as written in V24  (pattern 11 of 13 in this row)  fmt "$"#,##0
        values: V=723707.4905
    W  =sum('Spending opportunities'!L23:L25)   <- as written in W24  (pattern 12 of 13 in this row)  fmt "$"#,##0
        values: W=2407175.83
    AC  ='Spending opportunities'!L26   <- as written in AC24  (pattern 13 of 13 in this row)  fmt "$"#,##0
        values: AC=1796916.685
[25] B="Committed funding, 2020-2022" | N="-" | W:AB="-" | AD="Total check:"
    C  ='Existing Funding Pipeline'!H18+sum('Existing Funding Pipeline'!H13:H14,'Existing Funding Pipeline'!H19,'Existing Funding Pipeline'!H21)/counta(C2:M2)   <- as written in C25  (pattern 1 of 20 in this row)  fmt "$"#,##0
        values: C=1169873.201
    D  ='Existing Funding Pipeline'!H15+'Existing Funding Pipeline'!H9+'Existing Funding Pipeline'!H16+sum('Existing Funding Pipeline'!H13:H14,'Existing Funding Pipeline'!H19,'Existing Funding Pipeline'!H21)/counta(C2:M2)   <- as written in D25  (pattern 2 of 20 in this row)  fmt "$"#,##0
        values: D=1517869.279
    E  =sum('Existing Funding Pipeline'!H13:H14,'Existing Funding Pipeline'!H19,'Existing Funding Pipeline'!H21)/counta(C2:M2)   <- as written in E25  (pattern 3 of 20 in this row)  fmt "$"#,##0
        values: E=514887.8948
    F  =sum('Existing Funding Pipeline'!H13:H14,'Existing Funding Pipeline'!H19,'Existing Funding Pipeline'!H21)/counta(C2:M2)   <- as written in F25  (pattern 4 of 20 in this row)  fmt "$"#,##0
        values: F=514887.8948
    G  =sum('Existing Funding Pipeline'!H13:H14,'Existing Funding Pipeline'!H19,'Existing Funding Pipeline'!H21)/counta(C2:M2)   <- as written in G25  (pattern 5 of 20 in this row)  fmt "$"#,##0
        values: G=514887.8948
    H  ='Existing Funding Pipeline'!H17+sum('Existing Funding Pipeline'!H13:H14,'Existing Funding Pipeline'!H19,'Existing Funding Pipeline'!H21)/counta(C2:M2)   <- as written in H25  (pattern 6 of 20 in this row)  fmt "$"#,##0
        values: H=1451001.402
    I  =sum('Existing Funding Pipeline'!H13:H14,'Existing Funding Pipeline'!H19,'Existing Funding Pipeline'!H21)/counta(C2:M2)   <- as written in I25  (pattern 7 of 20 in this row)  fmt "$"#,##0
        values: I=514887.8948
    J  =sum('Existing Funding Pipeline'!H13:H14,'Existing Funding Pipeline'!H19,'Existing Funding Pipeline'!H21)/counta(C2:M2)   <- as written in J25  (pattern 8 of 20 in this row)  fmt "$"#,##0
        values: J=514887.8948
    K  =sum('Existing Funding Pipeline'!H13:H14,'Existing Funding Pipeline'!H19,'Existing Funding Pipeline'!H21)/counta(C2:M2)   <- as written in K25  (pattern 9 of 20 in this row)  fmt "$"#,##0
        values: K=514887.8948
    L  ='Existing Funding Pipeline'!H12+sum('Existing Funding Pipeline'!H13:H14,'Existing Funding Pipeline'!H19,'Existing Funding Pipeline'!H21)/counta(C2:M2)   <- as written in L25  (pattern 10 of 20 in this row)  fmt "$"#,##0
        values: L=1353626.961
    M  ='Existing Funding Pipeline'!H20+sum('Existing Funding Pipeline'!H13:H14,'Existing Funding Pipeline'!H19,'Existing Funding Pipeline'!H21)/counta(C2:M2)   <- as written in M25  (pattern 11 of 20 in this row)  fmt "$"#,##0
        values: M=1199813.777
    O  ='Existing Funding Pipeline'!H22   <- as written in O25  (pattern 12 of 20 in this row)  fmt "$"#,##0
        values: O=7429574.448
    Q  ='Existing Funding Pipeline'!H23*(Q12/sum(Q12:R12))+'Existing Funding Pipeline'!H27/counta(Q2,S2,U2:V2)*(Q12/sum(Q12:R12))   <- as written in Q25  (pattern 13 of 20 in this row)  fmt "$"#,##0
        values: Q=508713.9132
    R  ='Existing Funding Pipeline'!H23*(R12/sum(Q12:R12))+'Existing Funding Pipeline'!H27/counta(Q2,S2,U2:V2)*R12/sum(Q12:R12)   <- as written in R25  (pattern 14 of 20 in this row)  fmt "$"#,##0
        values: R=81973.97205
    S  ='Existing Funding Pipeline'!H26*(S12/sum(S12:T12))+'Existing Funding Pipeline'!H27/counta(Q2,S2,U2:V2)*(S12/sum(S12:T12))   <- as written in S25  (pattern 15 of 20 in this row)  fmt "$"#,##0
        values: S=1168842.631
    T  ='Existing Funding Pipeline'!H26*(T12/sum(S12:T12))+'Existing Funding Pipeline'!H27/counta(Q2,S2,U2:V2)*T12/sum(S12:T12)   <- as written in T25  (pattern 16 of 20 in this row)  fmt "$"#,##0
        values: T=345251.1213
    U  ='Existing Funding Pipeline'!H25+'Existing Funding Pipeline'!H27/counta(Q2,S2,U2:V2)   <- as written in U25  (pattern 17 of 20 in this row)  fmt "$"#,##0
        values: U=1798174.85
    V  ='Existing Funding Pipeline'!H24+'Existing Funding Pipeline'!H27/counta(Q2,S2,U2:V2)   <- as written in V25  (pattern 18 of 20 in this row)  fmt "$"#,##0
        values: V=1395282.377
    AC  ='Existing Funding Pipeline'!H28   <- as written in AC25  (pattern 19 of 20 in this row)  fmt "$"#,##0
        values: AC=9673934.953
    AE  =if(sum(C25:AC25)=sum('Existing Funding Pipeline'!H9,'Existing Funding Pipeline'!H12:H28),"PASS","FAIL")   <- as written in AE25  (pattern 20 of 20 in this row)  fmt "$"#,##0
        values: AE=PASS
    P  EMPTY (no value, no formula)
[26] B="Total spending, if fully funded, 2020-2022" | N="-" | X:AB="-"
    C:M,O,Q:W,AC  =sum(C24:C25)   <- as written in C26  fmt "$"#,##0
        values: C=2097978.66, D=2253237.883, E=841485.1805, F=841485.1805, G=841485.1805, H=2131458.437, I=841485.1805, J=841485.1805, K=841485.1805, L=2011474.896, M=1801478.448, O=10188222.79, Q=508713.9132, R=81973.97205, S=2203943.951, T=650997.9192, U=3836965.179, V=2118989.867, W=2407175.83, AC=11470851.64
    P  EMPTY (no value, no formula)
[27] B="Number of treatment-years effectively covered by Deworm the World, 2020-2022" | N="-" | X:AB="-"
    C:M  =C26/C17   <- as written in C27  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=5874360.367, D=7021995.353, E=2471734.148, F=2076260.1, G=2120633.059, H=6432422.615, I=2131854.958, J=949569.7096, K=2255565.844, L=5418221.034, M=4852562.885
    O,Q:W,AC  =sum(O24:O25)/O17   <- as written in O27  (pattern 2 of 2 in this row)  fmt #,##0
        values: O=15540664.64, Q=473255.5724, R=38130.11405, S=3599864.034, T=531661.4322, U=3711520.669, V=1042160.858, W=2455622.611, AC=11701713.81
    P  entered values: P=0
[29] A="Percentage of costs covered by funder"
[30] B="Deworm the World"
    C:AC  =C18/C$17   <- as written in C30  fmt 0%
        values: C=0.1017579742, D=0.08021226682, E=0.09562338359, F=0.2061845733, G=0.1516811132, H=0.06095856151, I=0.1648032622, J=0.3341346013, K=0.107130589, L=0.1257429372, M=0.1257429372, N=0.1143784216, O=0.6105460036, P=0.2035020254, Q=0.58835889, R=0.58835889, S=0.6161849219, T=0.6161849219, U=0.6136221664, V=0.6589933502, W=0.6157554179, X=0.623881878, Y=0.6130729194, Z=0.58835889, AA=0.6161849219, AB=0.6146158569, AC=0.6157554179
[31] B="Other philanthropic actors"
    C:AC  =C19/C$17   <- as written in C31  fmt 0%
        values: C=0.0001105962088, D=0, E=0, F=0, G=0.004027937083, H=0.001328478407, I=7.785207079e-06, J=0, K=0, L=0.0003824382482, M=0.0003824382482, N=0.0002754802485, O=0.02150123117, P=0.137262585, Q=0.03753999725, R=0.03753999725, S=0.02443276695, T=0.02443276695, U=0, V=0, W=0.01687863276, X=0.008414906583, Y=0.0258986509, Z=0.03753999725, AA=0.02443276695, AB=0.0182317022, AC=0.01687863276
[32] B="Drug donations"
    C:AC  =C20/C$17   <- as written in C32  fmt 0%
        values: C=0.02309616123, D=0.02983216232, E=0.06280632808, F=0.01765883355, G=0.02413970656, H=0.01485482417, I=0, J=0.03203395138, K=0.03145886554, L=0.03520437365, M=0.03520437365, N=0.03234726605, O=0.06462273601, P=0.06663403615, Q=0.07226307988, R=0.07226307988, S=0.05938230197, T=0.05938230197, U=0.0863777502, V=0.04100655053, W=0.06682312458, X=0.06759528776, Y=0.06082285998, Z=0.07226307988, AA=0.05938230197, AB=0.06658848364, AC=0.06682312458
[33] B="Government financial costs"
    C:AC  =C21/C$17   <- as written in C33  fmt 0%
        values: C=0.1616058252, D=0.09591077563, E=0.09314785711, F=0.1474807167, G=0.1780395696, H=0.1539238755, I=0.1896793729, J=0.3463089112, K=0.1784422439, L=0.1523392576, M=0.1523392576, N=0.1446265663, O=0.003330029243, P=0.2926013535, Q=0.001837896315, R=0.001837896315, S=0, T=0, U=0, V=0, W=0.0005427400783, X=0.0001078561745, Y=0.0002055463012, Z=0.001837896315, AA=0, AB=0.0005638751072, AC=0.0005427400783
[34] B="Government staff time"
    C:AB  =C22/C$17   <- as written in C34  fmt 0%
        values: C=0.7134294431, D=0.7940447952, E=0.7484224312, F=0.6286758765, G=0.6421116735, H=0.7689342604, I=0.6455095797, J=0.2875225361, K=0.6829683015, L=0.6863309932, M=0.6863309932, N=0.7083722657, O=0.3, P=0.3, Q=0.3000001365, R=0.3000001365, S=0.3000000091, T=0.3000000091, U=0.3000000834, V=0.3000000993, W=0.3000000846, X=0.3000000715, Y=0.3000000234, Z=0.3000001365, AA=0.3000000091, AB=0.3000000821
    AC  entered values: AC=0.3000000846  fmt 0%
[35] B="Total government"
    C:AC  =sum(C33:C34)   <- as written in C35  fmt 0%
        values: C=0.8750352683, D=0.8899555709, E=0.8415702883, F=0.7761565931, G=0.8201512431, H=0.9228581359, I=0.8351889526, J=0.6338314473, K=0.8614105454, L=0.8386702509, M=0.8386702509, N=0.8529988321, O=0.3033300292, P=0.5926013535, Q=0.3018380329, R=0.3018380329, S=0.3000000091, T=0.3000000091, U=0.3000000834, V=0.3000000993, W=0.3005428247, X=0.3001079277, Y=0.3002055697, Z=0.3018380329, AA=0.3000000091, AB=0.3005639572, AC=0.3005428247
```
