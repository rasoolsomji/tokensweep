# AMF monitoring data (copied fro

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Country" | C="Campaign" | D="Months after campaign" | E="Households surveyed" | F="Sleeping spaces in surveyed households" | G="People living in surveyed households" | H="Nets reported received" | I="AMF nets hung" | J="Total nets hung correctly" | K="Total nets hung incorrectly" | L="Households with correctly hung nets" | M="Households with incorrectly hung nets" | N="People sleeping under nets" | O="Children under 5 sleeping under nets" | P="Children 5-18 sleeping under nets" | Q="Sleeping spaces per household" | R="People per household" | S="People per sleeping space" | T="People per AMF net received" | U="Adjusted people per AMF net received" | V="Proportion of received nets hung" | W="Total nets hung" | X="Proportion of hung nets that are AMF nets" | Y="Proportion of households with hung nets" | Z="Implied people sleeping under AMF nets" | AA="Overall proportion of people sleeping under nets" | AB="Implied people sleeping under each AMF net" | AC="Proportion of people using nets under 5" | AD="Proportion of people using nets 5-18" | AE="Implied proportion of people using nets 5-14" | AF="Proportion of population under age 5 (IHME)" | AG="Implied adjustment for net usage among children under 5" | AI="Months since distribution" | AJ="Proportion of received nets hung" | AK="# of PDMs"
[3] B="DRC" | C="North Ubangi, 2015" | J:M="-"
    D,AI  entered values: D=12, AI=6
    E:I,N:P  entered values: E=9964, F=35317, G=70861, H=31196, I=20084, N=44697, O=11180, P=12629  fmt #,##0
    Q  =F3/E3   <- as written in Q3  (pattern 1 of 18 in this row)  fmt 0.0
        values: Q=3.544460056
    R  =G3/E3   <- as written in R3  (pattern 2 of 18 in this row)  fmt 0.0
        values: R=7.111702128
    S  =G3/F3   <- as written in S3  (pattern 3 of 18 in this row)  fmt 0.0
        values: S=2.0064275
    T  =G3/H3   <- as written in T3  (pattern 4 of 18 in this row)  fmt 0.0
        values: T=2.271477112
    U  =T3/'AMF PDMs'!C$5   <- as written in U3  (pattern 5 of 18 in this row)  fmt 0.0
        values: U=70.92433709
    V  =I3/H3   <- as written in V3  (pattern 6 of 18 in this row)  fmt 0%
        values: V=0.6438004872
    W  =IF(J3="-","-",(SUM(J3:K3)))   <- as written in W3  (pattern 7 of 18 in this row)  fmt #,##0
        values: W=-
    X  =IFERROR(I3/W3,"-")   <- as written in X3  (pattern 8 of 18 in this row)  fmt 0%
        values: X=-
    Y  =IF(L3="-","-",SUM(L3:M3)/E3)   <- as written in Y3  (pattern 9 of 18 in this row)  fmt 0%
        values: Y=-
    Z  =IFERROR(N3*X3,"-")   <- as written in Z3  (pattern 10 of 18 in this row)  fmt #,##0
        values: Z=-
    AA  =N3/G3   <- as written in AA3  (pattern 11 of 18 in this row)  fmt 0%
        values: AA=0.6307700992
    AB  =IFERROR(Z3/I3,"-")   <- as written in AB3  (pattern 12 of 18 in this row)  fmt 0.0
        values: AB=-
    AC  =O3/N3   <- as written in AC3  (pattern 13 of 18 in this row)  fmt 0%
        values: AC=0.250128644
    AD  =P3/N3   <- as written in AD3  (pattern 14 of 18 in this row)  fmt 0%
        values: AD=0.2825469271
    AE  =AD3*(10/13)   <- as written in AE3  (pattern 15 of 18 in this row)  fmt 0%
        values: AE=0.2173437901
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC3-AF3)/AF3   <- as written in AG3  (pattern 16 of 18 in this row)  fmt 0%
        values: AG=0.6085443343
    AJ  =AVERAGE(FILTER(V$3:V$66,D$3:D$66=AI3))   <- Google-only formula recovered from the export wrapper, as in AJ3; the stored result is all the export keeps  (pattern 17 of 18 in this row)  fmt 0%
        values: AJ=0.8642311535
    AK  =COUNT(FILTER(D$3:D$66,D$3:D$66=AI3))   <- Google-only formula recovered from the export wrapper, as in AK3; the stored result is all the export keeps  (pattern 18 of 18 in this row)
        values: AK=5
    AH  EMPTY (no value, no formula)
[4] B="DRC" | C="North Ubangi, 2015" | J:M="-"
    D,AI  entered values: D=18, AI=9
    E:I,N:P  entered values: E=9235, F=30992, G=63078, H=27291, I=16395, N=39111, O=10022, P=10899  fmt #,##0
    Q  =F4/E4   <- as written in Q4  (pattern 1 of 18 in this row)  fmt 0.0
        values: Q=3.355928533
    R  =G4/E4   <- as written in R4  (pattern 2 of 18 in this row)  fmt 0.0
        values: R=6.830319437
    S  =G4/F4   <- as written in S4  (pattern 3 of 18 in this row)  fmt 0.0
        values: S=2.035299432
    T  =G4/H4   <- as written in T4  (pattern 4 of 18 in this row)  fmt 0.0
        values: T=2.311311421
    U  =T4/'AMF PDMs'!C$5   <- as written in U4  (pattern 5 of 18 in this row)  fmt 0.0
        values: U=72.16811891
    V  =I4/H4   <- as written in V4  (pattern 6 of 18 in this row)  fmt 0%
        values: V=0.6007474992
    W  =IF(J4="-","-",(SUM(J4:K4)))   <- as written in W4  (pattern 7 of 18 in this row)  fmt #,##0
        values: W=-
    X  =IFERROR(I4/W4,"-")   <- as written in X4  (pattern 8 of 18 in this row)  fmt 0%
        values: X=-
    Y  =IF(L4="-","-",SUM(L4:M4)/E4)   <- as written in Y4  (pattern 9 of 18 in this row)  fmt 0%
        values: Y=-
    Z  =IFERROR(N4*X4,"-")   <- as written in Z4  (pattern 10 of 18 in this row)  fmt #,##0
        values: Z=-
    AA  =N4/G4   <- as written in AA4  (pattern 11 of 18 in this row)  fmt 0%
        values: AA=0.6200418529
    AB  =IFERROR(Z4/I4,"-")   <- as written in AB4  (pattern 12 of 18 in this row)  fmt 0.0
        values: AB=-
    AC  =O4/N4   <- as written in AC4  (pattern 13 of 18 in this row)  fmt 0%
        values: AC=0.2562450462
    AD  =P4/N4   <- as written in AD4  (pattern 14 of 18 in this row)  fmt 0%
        values: AD=0.2786684053
    AE  =AD4*(10/13)   <- as written in AE4  (pattern 15 of 18 in this row)  fmt 0%
        values: AE=0.2143603118
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC4-AF4)/AF4   <- as written in AG4  (pattern 16 of 18 in this row)  fmt 0%
        values: AG=0.6478781103
    AJ  =AVERAGE(FILTER(V$3:V$66,D$3:D$66=AI4))   <- Google-only formula recovered from the export wrapper, as in AJ4; the stored result is all the export keeps  (pattern 17 of 18 in this row)  fmt 0%
        values: AJ=0.7710107465
    AK  =COUNT(FILTER(D$3:D$66,D$3:D$66=AI4))   <- Google-only formula recovered from the export wrapper, as in AK4; the stored result is all the export keeps  (pattern 18 of 18 in this row)
        values: AK=15
    AH  EMPTY (no value, no formula)
[5] B="DRC" | C="North Ubangi, 2015" | J:M="-"
    D,AI  entered values: D=24, AI=12
    E:I,N:P  entered values: E=20044, F=63546, G=129002, H=55834, I=17074, N=44571, O=11858, P=10069  fmt #,##0
    Q  =F5/E5   <- as written in Q5  (pattern 1 of 18 in this row)  fmt 0.0
        values: Q=3.170325284
    R  =G5/E5   <- as written in R5  (pattern 2 of 18 in this row)  fmt 0.0
        values: R=6.43594093
    S  =G5/F5   <- as written in S5  (pattern 3 of 18 in this row)  fmt 0.0
        values: S=2.030056967
    T  =G5/H5   <- as written in T5  (pattern 4 of 18 in this row)  fmt 0.0
        values: T=2.310455995
    U  =T5/'AMF PDMs'!C$5   <- as written in U5  (pattern 5 of 18 in this row)  fmt 0.0
        values: U=72.14140917
    V  =I5/H5   <- as written in V5  (pattern 6 of 18 in this row)  fmt 0%
        values: V=0.3057993337
    W  =IF(J5="-","-",(SUM(J5:K5)))   <- as written in W5  (pattern 7 of 18 in this row)  fmt #,##0
        values: W=-
    X  =IFERROR(I5/W5,"-")   <- as written in X5  (pattern 8 of 18 in this row)  fmt 0%
        values: X=-
    Y  =IF(L5="-","-",SUM(L5:M5)/E5)   <- as written in Y5  (pattern 9 of 18 in this row)  fmt 0%
        values: Y=-
    Z  =IFERROR(N5*X5,"-")   <- as written in Z5  (pattern 10 of 18 in this row)  fmt #,##0
        values: Z=-
    AA  =N5/G5   <- as written in AA5  (pattern 11 of 18 in this row)  fmt 0%
        values: AA=0.3455062712
    AB  =IFERROR(Z5/I5,"-")   <- as written in AB5  (pattern 12 of 18 in this row)  fmt 0.0
        values: AB=-
    AC  =O5/N5   <- as written in AC5  (pattern 13 of 18 in this row)  fmt 0%
        values: AC=0.2660474299
    AD  =P5/N5   <- as written in AD5  (pattern 14 of 18 in this row)  fmt 0%
        values: AD=0.2259092235
    AE  =AD5*(10/13)   <- as written in AE5  (pattern 15 of 18 in this row)  fmt 0%
        values: AE=0.1737763258
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC5-AF5)/AF5   <- as written in AG5  (pattern 16 of 18 in this row)  fmt 0%
        values: AG=0.7109159482
    AJ  =AVERAGE(FILTER(V$3:V$66,D$3:D$66=AI5))   <- Google-only formula recovered from the export wrapper, as in AJ5; the stored result is all the export keeps  (pattern 17 of 18 in this row)  fmt 0%
        values: AJ=0.812723974
    AK  =COUNT(FILTER(D$3:D$66,D$3:D$66=AI5))   <- Google-only formula recovered from the export wrapper, as in AK5; the stored result is all the export keeps  (pattern 18 of 18 in this row)
        values: AK=6
    AH  EMPTY (no value, no formula)
[6] B="DRC" | C="North Ubangi, 2015" | J:M="-"
    D,AI  entered values: D=6, AI=18
    E:I,N:P  entered values: E=6499, F=18298, G=39402, H=16127, I=15508, N=34847, O=8372, P=11283  fmt #,##0
    Q  =F6/E6   <- as written in Q6  (pattern 1 of 18 in this row)  fmt 0.0
        values: Q=2.815510078
    R  =G6/E6   <- as written in R6  (pattern 2 of 18 in this row)  fmt 0.0
        values: R=6.062778889
    S  =G6/F6   <- as written in S6  (pattern 3 of 18 in this row)  fmt 0.0
        values: S=2.153350093
    T  =G6/H6   <- as written in T6  (pattern 4 of 18 in this row)  fmt 0.0
        values: T=2.443231847
    U  =T6/'AMF PDMs'!C$5   <- as written in U6  (pattern 5 of 18 in this row)  fmt 0.0
        values: U=76.28718694
    V  =I6/H6   <- as written in V6  (pattern 6 of 18 in this row)  fmt 0%
        values: V=0.9616171638
    W  =IF(J6="-","-",(SUM(J6:K6)))   <- as written in W6  (pattern 7 of 18 in this row)  fmt #,##0
        values: W=-
    X  =IFERROR(I6/W6,"-")   <- as written in X6  (pattern 8 of 18 in this row)  fmt 0%
        values: X=-
    Y  =IF(L6="-","-",SUM(L6:M6)/E6)   <- as written in Y6  (pattern 9 of 18 in this row)  fmt 0%
        values: Y=-
    Z  =IFERROR(N6*X6,"-")   <- as written in Z6  (pattern 10 of 18 in this row)  fmt #,##0
        values: Z=-
    AA  =N6/G6   <- as written in AA6  (pattern 11 of 18 in this row)  fmt 0%
        values: AA=0.8843967311
    AB  =IFERROR(Z6/I6,"-")   <- as written in AB6  (pattern 12 of 18 in this row)  fmt 0.0
        values: AB=-
    AC  =O6/N6   <- as written in AC6  (pattern 13 of 18 in this row)  fmt 0%
        values: AC=0.2402502367
    AD  =P6/N6   <- as written in AD6  (pattern 14 of 18 in this row)  fmt 0%
        values: AD=0.3237868396
    AE  =AD6*(10/13)   <- as written in AE6  (pattern 15 of 18 in this row)  fmt 0%
        values: AE=0.2490667997
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC6-AF6)/AF6   <- as written in AG6  (pattern 16 of 18 in this row)  fmt 0%
        values: AG=0.5450175997
    AJ  =AVERAGE(FILTER(V$3:V$66,D$3:D$66=AI6))   <- Google-only formula recovered from the export wrapper, as in AJ6; the stored result is all the export keeps  (pattern 17 of 18 in this row)  fmt 0%
        values: AJ=0.6853624652
    AK  =COUNT(FILTER(D$3:D$66,D$3:D$66=AI6))   <- Google-only formula recovered from the export wrapper, as in AK6; the stored result is all the export keeps  (pattern 18 of 18 in this row)
        values: AK=19
    AH  EMPTY (no value, no formula)
[7] B="DRC" | C="Equateur, 2019"
    D,AI  entered values: D=9, AI=24
    E:P  entered values: E=5612, F=14372, G=31229, H=14264, I=12451, J=12942, K=0, L=5225, M=0, N=27073, O=6324, P=8025  fmt #,##0
    Q  =F7/E7   <- as written in Q7  (pattern 1 of 18 in this row)  fmt 0.0
        values: Q=2.560940841
    R  =G7/E7   <- as written in R7  (pattern 2 of 18 in this row)  fmt 0.0
        values: R=5.564682823
    S  =G7/F7   <- as written in S7  (pattern 3 of 18 in this row)  fmt 0.0
        values: S=2.17290565
    T  =G7/H7   <- as written in T7  (pattern 4 of 18 in this row)  fmt 0.0
        values: T=2.189357824
    U  =T7/'AMF PDMs'!C$5   <- as written in U7  (pattern 5 of 18 in this row)  fmt 0.0
        values: U=68.36025397
    V  =I7/H7   <- as written in V7  (pattern 6 of 18 in this row)  fmt 0%
        values: V=0.8728968031
    W  =IF(J7="-","-",(SUM(J7:K7)))   <- as written in W7  (pattern 7 of 18 in this row)  fmt #,##0
        values: W=12942
    X  =IFERROR(I7/W7,"-")   <- as written in X7  (pattern 8 of 18 in this row)  fmt 0%
        values: X=0.9620615052
    Y  =IF(L7="-","-",SUM(L7:M7)/E7)   <- as written in Y7  (pattern 9 of 18 in this row)  fmt 0%
        values: Y=0.9310406272
    Z  =IFERROR(N7*MIN(X7,1),"-")   <- as written in Z7  (pattern 10 of 18 in this row)  fmt #,##0
        values: Z=26045.89113
    AA  =N7/G7   <- as written in AA7  (pattern 11 of 18 in this row)  fmt 0%
        values: AA=0.8669185693
    AB  =IFERROR(Z7/I7,"-")   <- as written in AB7  (pattern 12 of 18 in this row)  fmt 0.0
        values: AB=2.091871426
    AC  =O7/N7   <- as written in AC7  (pattern 13 of 18 in this row)  fmt 0%
        values: AC=0.2335906623
    AD  =P7/N7   <- as written in AD7  (pattern 14 of 18 in this row)  fmt 0%
        values: AD=0.2964207882
    AE  =AD7*(10/13)   <- as written in AE7  (pattern 15 of 18 in this row)  fmt 0%
        values: AE=0.228015991
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC7-AF7)/AF7   <- as written in AG7  (pattern 16 of 18 in this row)  fmt 0%
        values: AG=0.5021907542
    AJ  =AVERAGE(FILTER(V$3:V$66,D$3:D$66=AI7))   <- Google-only formula recovered from the export wrapper, as in AJ7; the stored result is all the export keeps  (pattern 17 of 18 in this row)  fmt 0%
        values: AJ=0.6333905251
    AK  =COUNT(FILTER(D$3:D$66,D$3:D$66=AI7))   <- Google-only formula recovered from the export wrapper, as in AK7; the stored result is all the export keeps  (pattern 18 of 18 in this row)
        values: AK=9
    AH  EMPTY (no value, no formula)
[8] B="DRC" | C="Equateur, 2019"
    D,AI  entered values: D=18, AI=27
    E:P  entered values: E=7414, F=18907, G=43198, H=19114, I=12348, J=13751, K=0, L=5875, M=0, N=32224, O=6192, P=10491  fmt #,##0
    Q  =F8/E8   <- as written in Q8  (pattern 1 of 18 in this row)  fmt 0.0
        values: Q=2.550175344
    R  =G8/E8   <- as written in R8  (pattern 2 of 18 in this row)  fmt 0.0
        values: R=5.826544376
    S  =G8/F8   <- as written in S8  (pattern 3 of 18 in this row)  fmt 0.0
        values: S=2.284762257
    T  =G8/H8   <- as written in T8  (pattern 4 of 18 in this row)  fmt 0.0
        values: T=2.260018834
    U  =T8/'AMF PDMs'!C$5   <- as written in U8  (pattern 5 of 18 in this row)  fmt 0.0
        values: U=70.56656514
    V  =I8/H8   <- as written in V8  (pattern 6 of 18 in this row)  fmt 0%
        values: V=0.6460186251
    W  =IF(J8="-","-",(SUM(J8:K8)))   <- as written in W8  (pattern 7 of 18 in this row)  fmt #,##0
        values: W=13751
    X  =IFERROR(I8/W8,"-")   <- as written in X8  (pattern 8 of 18 in this row)  fmt 0%
        values: X=0.8979710567
    Y  =IF(L8="-","-",SUM(L8:M8)/E8)   <- as written in Y8  (pattern 9 of 18 in this row)  fmt 0%
        values: Y=0.7924197464
    Z  =IFERROR(N8*MIN(X8,1),"-")   <- as written in Z8  (pattern 10 of 18 in this row)  fmt #,##0
        values: Z=28936.21933
    AA  =N8/G8   <- as written in AA8  (pattern 11 of 18 in this row)  fmt 0%
        values: AA=0.7459604611
    AB  =IFERROR(Z8/I8,"-")   <- as written in AB8  (pattern 12 of 18 in this row)  fmt 0.0
        values: AB=2.343393208
    AC  =O8/N8   <- as written in AC8  (pattern 13 of 18 in this row)  fmt 0%
        values: AC=0.1921549156
    AD  =P8/N8   <- as written in AD8  (pattern 14 of 18 in this row)  fmt 0%
        values: AD=0.3255647964
    AE  =AD8*(10/13)   <- as written in AE8  (pattern 15 of 18 in this row)  fmt 0%
        values: AE=0.2504344588
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC8-AF8)/AF8   <- as written in AG8  (pattern 16 of 18 in this row)  fmt 0%
        values: AG=0.2357229298
    AJ  =AVERAGE(FILTER(V$3:V$66,D$3:D$66=AI8))   <- Google-only formula recovered from the export wrapper, as in AJ8; the stored result is all the export keeps  (pattern 17 of 18 in this row)  fmt 0%
        values: AJ=0.4145200598
    AK  =COUNT(FILTER(D$3:D$66,D$3:D$66=AI8))   <- Google-only formula recovered from the export wrapper, as in AK8; the stored result is all the export keeps  (pattern 18 of 18 in this row)
        values: AK=5
    AH  EMPTY (no value, no formula)
[9] B="DRC" | C="Equateur, 2019"
    D,AI  entered values: D=27, AI=30
    E:P  entered values: E=7980, F=20503, G=44357, H=20596, I=6044, J=9253, K=299, L=3549, M=118, N=21895, O=3606, P=7095  fmt #,##0
    Q  =F9/E9   <- as written in Q9  (pattern 1 of 18 in this row)  fmt 0.0
        values: Q=2.569298246
    R  =G9/E9   <- as written in R9  (pattern 2 of 18 in this row)  fmt 0.0
        values: R=5.558521303
    S  =G9/F9   <- as written in S9  (pattern 3 of 18 in this row)  fmt 0.0
        values: S=2.163439497
    T  =G9/H9   <- as written in T9  (pattern 4 of 18 in this row)  fmt 0.0
        values: T=2.153670616
    U  =T9/'AMF PDMs'!C$5   <- as written in U9  (pattern 5 of 18 in this row)  fmt 0.0
        values: U=67.24596074
    V  =I9/H9   <- as written in V9  (pattern 6 of 18 in this row)  fmt 0%
        values: V=0.2934550398
    W  =IF(J9="-","-",(SUM(J9:K9)))   <- as written in W9  (pattern 7 of 18 in this row)  fmt #,##0
        values: W=9552
    X  =IFERROR(I9/W9,"-")   <- as written in X9  (pattern 8 of 18 in this row)  fmt 0%
        values: X=0.6327470687
    Y  =IF(L9="-","-",SUM(L9:M9)/E9)   <- as written in Y9  (pattern 9 of 18 in this row)  fmt 0%
        values: Y=0.4595238095
    Z  =IFERROR(N9*MIN(X9,1),"-")   <- as written in Z9  (pattern 10 of 18 in this row)  fmt #,##0
        values: Z=13853.99707
    AA  =N9/G9   <- as written in AA9  (pattern 11 of 18 in this row)  fmt 0%
        values: AA=0.4936086751
    AB  =IFERROR(Z9/I9,"-")   <- as written in AB9  (pattern 12 of 18 in this row)  fmt 0.0
        values: AB=2.292190117
    AC  =O9/N9   <- as written in AC9  (pattern 13 of 18 in this row)  fmt 0%
        values: AC=0.1646951359
    AD  =P9/N9   <- as written in AD9  (pattern 14 of 18 in this row)  fmt 0%
        values: AD=0.324046586
    AE  =AD9*(10/13)   <- as written in AE9  (pattern 15 of 18 in this row)  fmt 0%
        values: AE=0.2492666046
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC9-AF9)/AF9   <- as written in AG9  (pattern 16 of 18 in this row)  fmt 0%
        values: AG=0.0591327066
    AJ  =AVERAGE(FILTER(V$3:V$66,D$3:D$66=AI9))   <- Google-only formula recovered from the export wrapper, as in AJ9; the stored result is all the export keeps  (pattern 17 of 18 in this row)  fmt 0%
        values: AJ=0.4665407626
    AK  =COUNT(FILTER(D$3:D$66,D$3:D$66=AI9))   <- Google-only formula recovered from the export wrapper, as in AK9; the stored result is all the export keeps  (pattern 18 of 18 in this row)
        values: AK=2
    AH  EMPTY (no value, no formula)
[10] B="DRC" | C="Haut Katanga, 2019"
    D  entered values: D=9
    E:P  entered values: E=21385, F=55703, G=132713, H=51844, I=42813, J=44930, K=1767, L=18117, M=718, N=109035, O=23151, P=37168  fmt #,##0
    Q  =F10/E10   <- as written in Q10  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.604769698
    R  =G10/E10   <- as written in R10  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=6.20589198
    S  =G10/F10   <- as written in S10  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=2.382510816
    T  =G10/H10   <- as written in T10  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.559852635
    U  =T10/'AMF PDMs'!C$5   <- as written in U10  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=79.92854085
    V  =I10/H10   <- as written in V10  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8258043361
    W  =IF(J10="-","-",(SUM(J10:K10)))   <- as written in W10  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=46697
    X  =IFERROR(I10/W10,"-")   <- as written in X10  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.916825492
    Y  =IF(L10="-","-",SUM(L10:M10)/E10)   <- as written in Y10  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.8807575403
    Z  =IFERROR(N10*MIN(X10,1),"-")   <- as written in Z10  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=99966.06752
    AA  =N10/G10   <- as written in AA10  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.8215849239
    AB  =IFERROR(Z10/I10,"-")   <- as written in AB10  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.33494657
    AC  =O10/N10   <- as written in AC10  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2123263172
    AD  =P10/N10   <- as written in AD10  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3408813684
    AE  =AD10*(10/13)   <- as written in AE10  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2622164372
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC10-AF10)/AF10   <- as written in AG10  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.3654425546
[11] B="DRC" | C="Haut Katanga, 2019"
    D  entered values: D=18
    E:P  entered values: E=21088, F=53890, G=124146, H=49921, I=33263, J=36467, K=1282, L=15639, M=461, N=87741, O=16966, P=29580  fmt #,##0
    Q  =F11/E11   <- as written in Q11  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.555481791
    R  =G11/E11   <- as written in R11  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.887044765
    S  =G11/F11   <- as written in S11  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=2.303692707
    T  =G11/H11   <- as written in T11  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.486849222
    U  =T11/'AMF PDMs'!C$5   <- as written in U11  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=77.64909077
    V  =I11/H11   <- as written in V11  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.6663127742
    W  =IF(J11="-","-",(SUM(J11:K11)))   <- as written in W11  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=37749
    X  =IFERROR(I11/W11,"-")   <- as written in X11  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.8811624149
    Y  =IF(L11="-","-",SUM(L11:M11)/E11)   <- as written in Y11  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.7634673748
    Z  =IFERROR(N11*MIN(X11,1),"-")   <- as written in Z11  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=77314.07145
    AA  =N11/G11   <- as written in AA11  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.7067565608
    AB  =IFERROR(Z11/I11,"-")   <- as written in AB11  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.324326472
    AC  =O11/N11   <- as written in AC11  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1933645616
    AD  =P11/N11   <- as written in AD11  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3371285944
    AE  =AD11*(10/13)   <- as written in AE11  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.259329688
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC11-AF11)/AF11   <- as written in AG11  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.2435020039
[12] B="DRC" | C="Haut Lomami, 2020"
    D  entered values: D=9
    E:P  entered values: E=11667, F=29080, G=72186, H=34518, I=22847, J=22891, K=584, L=10129, M=260, N=55718, O=10668, P=20008  fmt #,##0
    Q  =F12/E12   <- as written in Q12  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.492500214
    R  =G12/E12   <- as written in R12  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=6.187194652
    S  =G12/F12   <- as written in S12  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=2.482324622
    T  =G12/H12   <- as written in T12  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.091256736
    U  =T12/'AMF PDMs'!C$5   <- as written in U12  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=65.29715701
    V  =I12/H12   <- as written in V12  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.6618865519
    W  =IF(J12="-","-",(SUM(J12:K12)))   <- as written in W12  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=23475
    X  =IFERROR(I12/W12,"-")   <- as written in X12  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9732481363
    Y  =IF(L12="-","-",SUM(L12:M12)/E12)   <- as written in Y12  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.8904602726
    Z  =IFERROR(N12*MIN(X12,1),"-")   <- as written in Z12  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=54227.43966
    AA  =N12/G12   <- as written in AA12  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.771867121
    AB  =IFERROR(Z12/I12,"-")   <- as written in AB12  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.373503727
    AC  =O12/N12   <- as written in AC12  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1914641588
    AD  =P12/N12   <- as written in AD12  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3590940091
    AE  =AD12*(10/13)   <- as written in AE12  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2762261609
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC12-AF12)/AF12   <- as written in AG12  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.231280764
[13] B="DRC" | C="Tanganyika, 2020"
    D  entered values: D=9
    E:P  entered values: E=8352, F=20367, G=47758, H=21270, I=17989, J=17947, K=1589, L=5823, M=530, N=43828, O=11473, P=15196  fmt #,##0
    Q  =F13/E13   <- as written in Q13  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.438577586
    R  =G13/E13   <- as written in R13  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.718151341
    S  =G13/F13   <- as written in S13  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=2.344871606
    T  =G13/H13   <- as written in T13  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.24532205
    U  =T13/'AMF PDMs'!C$5   <- as written in U13  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=70.10767445
    V  =I13/H13   <- as written in V13  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.845745181
    W  =IF(J13="-","-",(SUM(J13:K13)))   <- as written in W13  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=19536
    X  =IFERROR(I13/W13,"-")   <- as written in X13  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9208128583
    Y  =IF(L13="-","-",SUM(L13:M13)/E13)   <- as written in Y13  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.7606561303
    Z  =IFERROR(N13*MIN(X13,1),"-")   <- as written in Z13  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=40357.38595
    AA  =N13/G13   <- as written in AA13  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.9177101219
    AB  =IFERROR(Z13/I13,"-")   <- as written in AB13  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.243447993
    AC  =O13/N13   <- as written in AC13  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2617732956
    AD  =P13/N13   <- as written in AD13  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3467189924
    AE  =AD13*(10/13)   <- as written in AE13  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2667069172
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC13-AF13)/AF13   <- as written in AG13  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.6834295538
[14] B="DRC" | C="Haut Uele, 2021"
    D  entered values: D=9
    E:P  entered values: E=5978, F=14626, G=31267, H=15036, I=12306, J=13867, K=662, L=5270, M=210, N=27161, O=6580, P=8362  fmt #,##0
    Q  =F14/E14   <- as written in Q14  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.446637671
    R  =G14/E14   <- as written in R14  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.230344597
    S  =G14/F14   <- as written in S14  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=2.137768358
    T  =G14/H14   <- as written in T14  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.079475924
    U  =T14/'AMF PDMs'!C$5   <- as written in U14  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=64.92931433
    V  =I14/H14   <- as written in V14  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8184357542
    W  =IF(J14="-","-",(SUM(J14:K14)))   <- as written in W14  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=14529
    X  =IFERROR(I14/W14,"-")   <- as written in X14  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.8469956638
    Y  =IF(L14="-","-",SUM(L14:M14)/E14)   <- as written in Y14  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.9166945467
    Z  =IFERROR(N14*MIN(X14,1),"-")   <- as written in Z14  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=23005.24923
    AA  =N14/G14   <- as written in AA14  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.8686794384
    AB  =IFERROR(Z14/I14,"-")   <- as written in AB14  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.869433547
    AC  =O14/N14   <- as written in AC14  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2422591215
    AD  =P14/N14   <- as written in AD14  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3078678988
    AE  =AD14*(10/13)   <- as written in AE14  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2368214606
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC14-AF14)/AF14   <- as written in AG14  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.5579364729
[15] B="DRC" | C="Ituri, 2021"
    D  entered values: D=9
    E:P  entered values: E=11700, F=27319, G=57542, H=30168, I=23061, J=24234, K=2899, L=9142, M=871, N=49931, O=11719, P=15753  fmt #,##0
    Q  =F15/E15   <- as written in Q15  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.334957265
    R  =G15/E15   <- as written in R15  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.918119658
    S  =G15/F15   <- as written in S15  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=2.106299645
    T  =G15/H15   <- as written in T15  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.907385309
    U  =T15/'AMF PDMs'!C$5   <- as written in U15  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=59.55597697
    V  =I15/H15   <- as written in V15  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.7644192522
    W  =IF(J15="-","-",(SUM(J15:K15)))   <- as written in W15  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=27133
    X  =IFERROR(I15/W15,"-")   <- as written in X15  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.8499244462
    Y  =IF(L15="-","-",SUM(L15:M15)/E15)   <- as written in Y15  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.8558119658
    Z  =IFERROR(N15*MIN(X15,1),"-")   <- as written in Z15  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=42437.57753
    AA  =N15/G15   <- as written in AA15  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.8677313962
    AB  =IFERROR(Z15/I15,"-")   <- as written in AB15  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.840231452
    AC  =O15/N15   <- as written in AC15  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2347038914
    AD  =P15/N15   <- as written in AD15  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3154953836
    AE  =AD15*(10/13)   <- as written in AE15  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2426887566
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC15-AF15)/AF15   <- as written in AG15  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.5093497837
[16] B="DRC" | C="Kinshasa, 2020"
    D  entered values: D=9
    E:P  entered values: E=17433, F=49523, G=109642, H=53118, I=38531, J=40281, K=4274, L=13370, M=1233, N=88772, O=13717, P=26920  fmt #,##0
    Q  =F16/E16   <- as written in Q16  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.840761774
    R  =G16/E16   <- as written in R16  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=6.289336316
    S  =G16/F16   <- as written in S16  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=2.21396119
    T  =G16/H16   <- as written in T16  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.06412139
    U  =T16/'AMF PDMs'!C$5   <- as written in U16  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=64.44988614
    V  =I16/H16   <- as written in V16  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.7253849919
    W  =IF(J16="-","-",(SUM(J16:K16)))   <- as written in W16  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=44555
    X  =IFERROR(I16/W16,"-")   <- as written in X16  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.8647963192
    Y  =IF(L16="-","-",SUM(L16:M16)/E16)   <- as written in Y16  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.8376642001
    Z  =IFERROR(N16*MIN(X16,1),"-")   <- as written in Z16  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=76769.69884
    AA  =N16/G16   <- as written in AA16  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.8096532351
    AB  =IFERROR(Z16/I16,"-")   <- as written in AB16  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.99241387
    AC  =O16/N16   <- as written in AC16  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1545194431
    AD  =P16/N16   <- as written in AD16  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3032487721
    AE  =AD16*(10/13)   <- as written in AE16  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2332682863
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC16-AF16)/AF16   <- as written in AG16  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=-0.006305832362
[17] B="DRC" | C="Kinshasa, 2020"
    D  entered values: D=18
    E:P  entered values: E=14148, F=38134, G=84408, H=41486, I=24410, J=27521, K=251, L=11005, M=86, N=59537, O=9617, P=17461  fmt #,##0
    Q  =F17/E17   <- as written in Q17  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.695363302
    R  =G17/E17   <- as written in R17  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.966072943
    S  =G17/F17   <- as written in S17  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=2.213457807
    T  =G17/H17   <- as written in T17  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.034614087
    U  =T17/'AMF PDMs'!C$5   <- as written in U17  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=63.52855353
    V  =I17/H17   <- as written in V17  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.5883912645
    W  =IF(J17="-","-",(SUM(J17:K17)))   <- as written in W17  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=27772
    X  =IFERROR(I17/W17,"-")   <- as written in X17  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.8789428201
    Y  =IF(L17="-","-",SUM(L17:M17)/E17)   <- as written in Y17  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.7839270568
    Z  =IFERROR(N17*MIN(X17,1),"-")   <- as written in Z17  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=52329.61868
    AA  =N17/G17   <- as written in AA17  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.7053478343
    AB  =IFERROR(Z17/I17,"-")   <- as written in AB17  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.143777906
    AC  =O17/N17   <- as written in AC17  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.161529805
    AD  =P17/N17   <- as written in AD17  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.2932798092
    AE  =AD17*(10/13)   <- as written in AE17  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2255998532
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC17-AF17)/AF17   <- as written in AG17  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.038776881
[18] B="DRC" | C="Kongo Central, 2020"
    D  entered values: D=9
    E:P  entered values: E=13820, F=31410, G=67969, H=34815, I=28439, J=31056, K=1338, L=12595, M=527, N=63459, O=12313, P=20613  fmt #,##0
    Q  =F18/E18   <- as written in Q18  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.272793054
    R  =G18/E18   <- as written in R18  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.918162084
    S  =G18/F18   <- as written in S18  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=2.163928685
    T  =G18/H18   <- as written in T18  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.952290679
    U  =T18/'AMF PDMs'!C$5   <- as written in U18  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=60.95809703
    V  =I18/H18   <- as written in V18  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8168605486
    W  =IF(J18="-","-",(SUM(J18:K18)))   <- as written in W18  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=32394
    X  =IFERROR(I18/W18,"-")   <- as written in X18  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.8779094894
    Y  =IF(L18="-","-",SUM(L18:M18)/E18)   <- as written in Y18  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.9494934877
    Z  =IFERROR(N18*MIN(X18,1),"-")   <- as written in Z18  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=55711.25829
    AA  =N18/G18   <- as written in AA18  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.9336462211
    AB  =IFERROR(Z18/I18,"-")   <- as written in AB18  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.958973884
    AC  =O18/N18   <- as written in AC18  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1940307915
    AD  =P18/N18   <- as written in AD18  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.324823902
    AE  =AD18*(10/13)   <- as written in AE18  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.24986454
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC18-AF18)/AF18   <- as written in AG18  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.2477864407
[19] B="DRC" | C="Kongo Central, 2020"
    D  entered values: D=18
    E:P  entered values: E=14198, F=30232, G=64136, H=33346, I=24027, J=29192, K=1003, L=11485, M=389, N=59008, O=10009, P=18835  fmt #,##0
    Q  =F19/E19   <- as written in Q19  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.129313988
    R  =G19/E19   <- as written in R19  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.517255952
    S  =G19/F19   <- as written in S19  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=2.121460704
    T  =G19/H19   <- as written in T19  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.923349127
    U  =T19/'AMF PDMs'!C$5   <- as written in U19  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=60.05442938
    V  =I19/H19   <- as written in V19  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.7205361962
    W  =IF(J19="-","-",(SUM(J19:K19)))   <- as written in W19  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=30195
    X  =IFERROR(I19/W19,"-")   <- as written in X19  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.7957277695
    Y  =IF(L19="-","-",SUM(L19:M19)/E19)   <- as written in Y19  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.8363149739
    Z  =IFERROR(N19*MIN(X19,1),"-")   <- as written in Z19  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=46954.30422
    AA  =N19/G19   <- as written in AA19  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.9200449046
    AB  =IFERROR(Z19/I19,"-")   <- as written in AB19  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.954230833
    AC  =O19/N19   <- as written in AC19  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1696210683
    AD  =P19/N19   <- as written in AD19  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3191940076
    AE  =AD19*(10/13)   <- as written in AE19  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.245533852
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC19-AF19)/AF19   <- as written in AG19  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.09081072881
[20] B="DRC" | C="Tshopo, 2021"
    D  entered values: D=9
    E:P  entered values: E=11060, F=27861, G=60224, H=30592, I=24620, J=26572, K=2008, L=9535, M=738, N=54696, O=11631, P=18507  fmt #,##0
    Q  =F20/E20   <- as written in Q20  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.519077758
    R  =G20/E20   <- as written in R20  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.445207957
    S  =G20/F20   <- as written in S20  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=2.161587883
    T  =G20/H20   <- as written in T20  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.968619247
    U  =T20/'AMF PDMs'!C$5   <- as written in U20  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=61.46793833
    V  =I20/H20   <- as written in V20  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8047855649
    W  =IF(J20="-","-",(SUM(J20:K20)))   <- as written in W20  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=28580
    X  =IFERROR(I20/W20,"-")   <- as written in X20  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.8614415675
    Y  =IF(L20="-","-",SUM(L20:M20)/E20)   <- as written in Y20  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.9288426763
    Z  =IFERROR(N20*MIN(X20,1),"-")   <- as written in Z20  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=47117.40798
    AA  =N20/G20   <- as written in AA20  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.9082093518
    AB  =IFERROR(Z20/I20,"-")   <- as written in AB20  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.913785864
    AC  =O20/N20   <- as written in AC20  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2126480913
    AD  =P20/N20   <- as written in AD20  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3383611233
    AE  =AD20*(10/13)   <- as written in AE20  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2602777872
    AF  entered values: AF=0.1555  fmt 0%
    AG  =(AC20-AF20)/AF20   <- as written in AG20  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.367511841
[21] B="Ghana" | C="Greater Accra, 2016"
    D  entered values: D=6
    E:P  entered values: E=21180, F=51387, G=87743, H=38330, I=32269, J=32853, K=422, L=15314, M=188, N=58395, O=8957, P=18760  fmt #,##0
    Q  =F21/E21   <- as written in Q21  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.426203966
    R  =G21/E21   <- as written in R21  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.14272899
    S  =G21/F21   <- as written in S21  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.707494113
    T  =G21/H21   <- as written in T21  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.289146882
    U  =T21/'AMF PDMs'!C$5   <- as written in U21  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=71.47605593
    V  =I21/H21   <- as written in V21  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8418732064
    W  =IF(J21="-","-",(SUM(J21:K21)))   <- as written in W21  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=33275
    X  =IFERROR(I21/W21,"-")   <- as written in X21  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9697670924
    Y  =IF(L21="-","-",SUM(L21:M21)/E21)   <- as written in Y21  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.7319169027
    Z  =IFERROR(N21*MIN(X21,1),"-")   <- as written in Z21  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=56629.54936
    AA  =N21/G21   <- as written in AA21  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.6655231756
    AB  =IFERROR(Z21/I21,"-")   <- as written in AB21  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.754921112
    AC  =O21/N21   <- as written in AC21  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1533864201
    AD  =P21/N21   <- as written in AD21  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3212603819
    AE  =AD21*(10/13)   <- as written in AE21  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2471233707
    AF  entered values: AF=0.1259  fmt 0%
    AG  =(AC21-AF21)/AF21   <- as written in AG21  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.2183194604
[22] B="Ghana" | C="Greater Accra, 2016"
    D  entered values: D=12
    E:P  entered values: E=33876, F=80845, G=141429, H=59081, I=51060, J=50988, K=557, L=24770, M=264, N=93097, O=15688, P=28295  fmt #,##0
    Q  =F22/E22   <- as written in Q22  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.386497816
    R  =G22/E22   <- as written in R22  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.174902586
    S  =G22/F22   <- as written in S22  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.749384625
    T  =G22/H22   <- as written in T22  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.393815271
    U  =T22/'AMF PDMs'!C$5   <- as written in U22  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=74.7442095
    V  =I22/H22   <- as written in V22  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8642372336
    W  =IF(J22="-","-",(SUM(J22:K22)))   <- as written in W22  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=51545
    X  =IFERROR(I22/W22,"-")   <- as written in X22  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.990590746
    Y  =IF(L22="-","-",SUM(L22:M22)/E22)   <- as written in Y22  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.7389892549
    Z  =IFERROR(N22*MIN(X22,1),"-")   <- as written in Z22  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=92221.02668
    AA  =N22/G22   <- as written in AA22  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.6582596214
    AB  =IFERROR(Z22/I22,"-")   <- as written in AB22  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.806130566
    AC  =O22/N22   <- as written in AC22  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1685124118
    AD  =P22/N22   <- as written in AD22  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3039303092
    AE  =AD22*(10/13)   <- as written in AE22  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2337925456
    AF  entered values: AF=0.1259  fmt 0%
    AG  =(AC22-AF22)/AF22   <- as written in AG22  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.3384623653
[23] B="Ghana" | C="Greater Accra, 2016"
    D  entered values: D=18
    E:P  entered values: E=28627, F=68086, G=121717, H=52238, I=43630, J=43364, K=465, L=21281, M=265, N=81270, O=13804, P=24757  fmt #,##0
    Q  =F23/E23   <- as written in Q23  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.378384043
    R  =G23/E23   <- as written in R23  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.2518252
    S  =G23/F23   <- as written in S23  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.787694974
    T  =G23/H23   <- as written in T23  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.330047092
    U  =T23/'AMF PDMs'!C$5   <- as written in U23  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=72.75311932
    V  =I23/H23   <- as written in V23  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8352157433
    W  =IF(J23="-","-",(SUM(J23:K23)))   <- as written in W23  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=43829
    X  =IFERROR(I23/W23,"-")   <- as written in X23  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9954596272
    Y  =IF(L23="-","-",SUM(L23:M23)/E23)   <- as written in Y23  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.7526461033
    Z  =IFERROR(N23*MIN(X23,1),"-")   <- as written in Z23  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=80901.0039
    AA  =N23/G23   <- as written in AA23  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.6676963777
    AB  =IFERROR(Z23/I23,"-")   <- as written in AB23  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.854251751
    AC  =O23/N23   <- as written in AC23  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1698535745
    AD  =P23/N23   <- as written in AD23  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3046265535
    AE  =AD23*(10/13)   <- as written in AE23  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.234328118
    AF  entered values: AF=0.1259  fmt 0%
    AG  =(AC23-AF23)/AF23   <- as written in AG23  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.3491149683
[24] B="Ghana" | C="Greater Accra, 2016"
    D  entered values: D=24
    E:P  entered values: E=29885, F=69150, G=125939, H=53928, I=44990, J=42348, K=721, L=21622, M=670, N=81351, O=14682, P=24097  fmt #,##0
    Q  =F24/E24   <- as written in Q24  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.313869834
    R  =G24/E24   <- as written in R24  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.214120796
    S  =G24/F24   <- as written in S24  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.821243673
    T  =G24/H24   <- as written in T24  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.33531746
    U  =T24/'AMF PDMs'!C$5   <- as written in U24  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=72.91768068
    V  =I24/H24   <- as written in V24  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8342604955
    W  =IF(J24="-","-",(SUM(J24:K24)))   <- as written in W24  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=43069
    X  =IFERROR(I24/W24,"-")   <- as written in X24  (pattern 8 of 16 in this row)  fmt 0%
        values: X=1.044602847
    Y  =IF(L24="-","-",SUM(L24:M24)/E24)   <- as written in Y24  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.7459260499
    Z  =IFERROR(N24*MIN(X24,1),"-")   <- as written in Z24  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=81351
    AA  =N24/G24   <- as written in AA24  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.6459555817
    AB  =IFERROR(Z24/I24,"-")   <- as written in AB24  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.808201823
    AC  =O24/N24   <- as written in AC24  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1804771914
    AD  =P24/N24   <- as written in AD24  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.2962102494
    AE  =AD24*(10/13)   <- as written in AE24  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.227854038
    AF  entered values: AF=0.1259  fmt 0%
    AG  =(AC24-AF24)/AF24   <- as written in AG24  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.4334963577
[25] B="Ghana" | C="Northern, 2016"
    D  entered values: D=6
    E:P  entered values: E=20950, F=69624, G=128985, H=64825, I=58331, J=58900, K=689, L=20005, M=247, N=116230, O=26078, P=40081  fmt #,##0
    Q  =F25/E25   <- as written in Q25  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=3.323341289
    R  =G25/E25   <- as written in R25  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=6.156801909
    S  =G25/F25   <- as written in S25  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.852593933
    T  =G25/H25   <- as written in T25  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.989741612
    U  =T25/'AMF PDMs'!C$5   <- as written in U25  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=62.1274606
    V  =I25/H25   <- as written in V25  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8998225993
    W  =IF(J25="-","-",(SUM(J25:K25)))   <- as written in W25  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=59589
    X  =IFERROR(I25/W25,"-")   <- as written in X25  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9788887211
    Y  =IF(L25="-","-",SUM(L25:M25)/E25)   <- as written in Y25  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.9666825776
    Z  =IFERROR(N25*MIN(X25,1),"-")   <- as written in Z25  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=113776.2361
    AA  =N25/G25   <- as written in AA25  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.9011125325
    AB  =IFERROR(Z25/I25,"-")   <- as written in AB25  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.950527782
    AC  =O25/N25   <- as written in AC25  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2243654822
    AD  =P25/N25   <- as written in AD25  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3448421234
    AE  =AD25*(10/13)   <- as written in AE25  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2652631718
    AF  entered values: AF=0.1259  fmt 0%
    AG  =(AC25-AF25)/AF25   <- as written in AG25  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.7820927898
[26] B="Ghana" | C="Northern, 2016"
    D  entered values: D=12
    E:P  entered values: E=23977, F=70191, G=130414, H=68013, I=58892, J=58996, K=730, L=22192, M=296, N=111592, O=23802, P=38537  fmt #,##0
    Q  =F26/E26   <- as written in Q26  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.927430454
    R  =G26/E26   <- as written in R26  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.439129165
    S  =G26/F26   <- as written in S26  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.857987491
    T  =G26/H26   <- as written in T26  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.917486363
    U  =T26/'AMF PDMs'!C$5   <- as written in U26  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=59.87137111
    V  =I26/H26   <- as written in V26  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8658932851
    W  =IF(J26="-","-",(SUM(J26:K26)))   <- as written in W26  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=59726
    X  =IFERROR(I26/W26,"-")   <- as written in X26  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9860362321
    Y  =IF(L26="-","-",SUM(L26:M26)/E26)   <- as written in Y26  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.9378988197
    Z  =IFERROR(N26*MIN(X26,1),"-")   <- as written in Z26  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=110033.7552
    AA  =N26/G26   <- as written in AA26  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.8556750042
    AB  =IFERROR(Z26/I26,"-")   <- as written in AB26  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.868399022
    AC  =O26/N26   <- as written in AC26  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2132948598
    AD  =P26/N26   <- as written in AD26  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3453383755
    AE  =AD26*(10/13)   <- as written in AE26  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2656449042
    AF  entered values: AF=0.1259  fmt 0%
    AG  =(AC26-AF26)/AF26   <- as written in AG26  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.6941609201
[27] B="Ghana" | C="Northern, 2016"
    D  entered values: D=18
    E:P  entered values: E=24186, F=68295, G=128046, H=66737, I=60064, J=55691, K=554, L=23120, M=252, N=105618, O=23020, P=35905  fmt #,##0
    Q  =F27/E27   <- as written in Q27  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.823741007
    R  =G27/E27   <- as written in R27  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.294219797
    S  =G27/F27   <- as written in S27  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.874895673
    T  =G27/H27   <- as written in T27  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.918665808
    U  =T27/'AMF PDMs'!C$5   <- as written in U27  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=59.90819795
    V  =I27/H27   <- as written in V27  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.9000104889
    W  =IF(J27="-","-",(SUM(J27:K27)))   <- as written in W27  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=56245
    X  =IFERROR(I27/W27,"-")   <- as written in X27  (pattern 8 of 16 in this row)  fmt 0%
        values: X=1.067899369
    Y  =IF(L27="-","-",SUM(L27:M27)/E27)   <- as written in Y27  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.966344166
    Z  =IFERROR(N27*MIN(X27,1),"-")   <- as written in Z27  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=105618
    AA  =N27/G27   <- as written in AA27  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.8248441966
    AB  =IFERROR(Z27/I27,"-")   <- as written in AB27  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.758424347
    AC  =O27/N27   <- as written in AC27  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2179552728
    AD  =P27/N27   <- as written in AD27  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3399515234
    AE  =AD27*(10/13)   <- as written in AE27  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2615011719
    AF  entered values: AF=0.1259  fmt 0%
    AG  =(AC27-AF27)/AF27   <- as written in AG27  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.7311777027
[28] B="Ghana" | C="Northern, 2016"
    D  entered values: D=24
    E:P  entered values: E=24117, F=74013, G=141447, H=69573, I=59930, J=52278, K=370, L=22093, M=445, N=102979, O=24073, P=34300  fmt #,##0
    Q  =F28/E28   <- as written in Q28  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=3.068914044
    R  =G28/E28   <- as written in R28  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.865032964
    S  =G28/F28   <- as written in S28  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.91111021
    T  =G28/H28   <- as written in T28  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.033073175
    U  =T28/'AMF PDMs'!C$5   <- as written in U28  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=63.48044028
    V  =I28/H28   <- as written in V28  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8613973812
    W  =IF(J28="-","-",(SUM(J28:K28)))   <- as written in W28  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=52648
    X  =IFERROR(I28/W28,"-")   <- as written in X28  (pattern 8 of 16 in this row)  fmt 0%
        values: X=1.138314846
    Y  =IF(L28="-","-",SUM(L28:M28)/E28)   <- as written in Y28  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.9345275117
    Z  =IFERROR(N28*MIN(X28,1),"-")   <- as written in Z28  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=102979
    AA  =N28/G28   <- as written in AA28  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.7280394777
    AB  =IFERROR(Z28/I28,"-")   <- as written in AB28  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.718321375
    AC  =O28/N28   <- as written in AC28  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2337661077
    AD  =P28/N28   <- as written in AD28  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3330776178
    AE  =AD28*(10/13)   <- as written in AE28  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2562135521
    AF  entered values: AF=0.1259  fmt 0%
    AG  =(AC28-AF28)/AF28   <- as written in AG28  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.8567601879
[29] B="Ghana" | C="Upper West, 2016"
    D  entered values: D=6
    E:P  entered values: E=10660, F=25216, G=43933, H=23913, I=19015, J=19365, K=303, L=8840, M=149, N=34023, O=5287, P=12361  fmt #,##0
    Q  =F29/E29   <- as written in Q29  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.365478424
    R  =G29/E29   <- as written in R29  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.121294559
    S  =G29/F29   <- as written in S29  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.742266815
    T  =G29/H29   <- as written in T29  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.837201522
    U  =T29/'AMF PDMs'!C$5   <- as written in U29  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=57.36456658
    V  =I29/H29   <- as written in V29  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.795174173
    W  =IF(J29="-","-",(SUM(J29:K29)))   <- as written in W29  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=19668
    X  =IFERROR(I29/W29,"-")   <- as written in X29  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9667988611
    Y  =IF(L29="-","-",SUM(L29:M29)/E29)   <- as written in Y29  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.8432457786
    Z  =IFERROR(N29*MIN(X29,1),"-")   <- as written in Z29  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=32893.39765
    AA  =N29/G29   <- as written in AA29  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.7744292445
    AB  =IFERROR(Z29/I29,"-")   <- as written in AB29  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.729865772
    AC  =O29/N29   <- as written in AC29  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1553948799
    AD  =P29/N29   <- as written in AD29  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3633130529
    AE  =AD29*(10/13)   <- as written in AE29  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2794715792
    AF  entered values: AF=0.1259  fmt 0%
    AG  =(AC29-AF29)/AF29   <- as written in AG29  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.2342722791
[30] B="Ghana" | C="Upper West, 2016"
    D  entered values: D=12
    E:P  entered values: E=11321, F=27864, G=49663, H=25976, I=23144, J=22064, K=311, L=10282, M=153, N=41165, O=6699, P=14757  fmt #,##0
    Q  =F30/E30   <- as written in Q30  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.461266673
    R  =G30/E30   <- as written in R30  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.386803286
    S  =G30/F30   <- as written in S30  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.78233563
    T  =G30/H30   <- as written in T30  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.911880197
    U  =T30/'AMF PDMs'!C$5   <- as written in U30  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=59.69632484
    V  =I30/H30   <- as written in V30  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8909762858
    W  =IF(J30="-","-",(SUM(J30:K30)))   <- as written in W30  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=22375
    X  =IFERROR(I30/W30,"-")   <- as written in X30  (pattern 8 of 16 in this row)  fmt 0%
        values: X=1.034368715
    Y  =IF(L30="-","-",SUM(L30:M30)/E30)   <- as written in Y30  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.9217383623
    Z  =IFERROR(N30*MIN(X30,1),"-")   <- as written in Z30  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=41165
    AA  =N30/G30   <- as written in AA30  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.8288866963
    AB  =IFERROR(Z30/I30,"-")   <- as written in AB30  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.778646733
    AC  =O30/N30   <- as written in AC30  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1627353334
    AD  =P30/N30   <- as written in AD30  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3584841492
    AE  =AD30*(10/13)   <- as written in AE30  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2757570378
    AF  entered values: AF=0.1259  fmt 0%
    AG  =(AC30-AF30)/AF30   <- as written in AG30  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.2925761193
[31] B="Ghana" | C="Upper West, 2016"
    D  entered values: D=18
    E:P  entered values: E=11301, F=27552, G=48302, H=25158, I=21334, J=19436, K=442, L=9818, M=178, N=35669, O=6099, P=12470  fmt #,##0
    Q  =F31/E31   <- as written in Q31  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.438014335
    R  =G31/E31   <- as written in R31  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.274135032
    S  =G31/F31   <- as written in S31  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.75312137
    T  =G31/H31   <- as written in T31  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.919945942
    U  =T31/'AMF PDMs'!C$5   <- as written in U31  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=59.94816871
    V  =I31/H31   <- as written in V31  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.848000636
    W  =IF(J31="-","-",(SUM(J31:K31)))   <- as written in W31  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=19878
    X  =IFERROR(I31/W31,"-")   <- as written in X31  (pattern 8 of 16 in this row)  fmt 0%
        values: X=1.073246806
    Y  =IF(L31="-","-",SUM(L31:M31)/E31)   <- as written in Y31  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.8845234935
    Z  =IFERROR(N31*MIN(X31,1),"-")   <- as written in Z31  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=35669
    AA  =N31/G31   <- as written in AA31  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.7384580349
    AB  =IFERROR(Z31/I31,"-")   <- as written in AB31  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.671932127
    AC  =O31/N31   <- as written in AC31  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1709888138
    AD  =P31/N31   <- as written in AD31  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.349603297
    AE  =AD31*(10/13)   <- as written in AE31  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2689256131
    AF  entered values: AF=0.1259  fmt 0%
    AG  =(AC31-AF31)/AF31   <- as written in AG31  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.3581319604
[32] B="Ghana"
    C:D  entered values: C=2018, D=9
    E:P  entered values: E=27870, F=73336, G=135471, H=71676, I=50679, J=53287, K=1628, L=22438, M=643, N=109890, O=20141, P=35753  fmt #,##0
    Q  =F32/E32   <- as written in Q32  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.631359885
    R  =G32/E32   <- as written in R32  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.860818084
    S  =G32/F32   <- as written in S32  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.847264645
    T  =G32/H32   <- as written in T32  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.890046878
    U  =T32/'AMF PDMs'!C$5   <- as written in U32  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=59.01460381
    V  =I32/H32   <- as written in V32  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.7070567554
    W  =IF(J32="-","-",(SUM(J32:K32)))   <- as written in W32  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=54915
    X  =IFERROR(I32/W32,"-")   <- as written in X32  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9228626058
    Y  =IF(L32="-","-",SUM(L32:M32)/E32)   <- as written in Y32  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.8281664873
    Z  =IFERROR(N32*MIN(X32,1),"-")   <- as written in Z32  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=101413.3718
    AA  =N32/G32   <- as written in AA32  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.8111699183
    AB  =IFERROR(Z32/I32,"-")   <- as written in AB32  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.001092598
    AC  =O32/N32   <- as written in AC32  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1832832833
    AD  =P32/N32   <- as written in AD32  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3253526254
    AE  =AD32*(10/13)   <- as written in AE32  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2502712503
    AF  entered values: AF=0.1259  fmt 0%
    AG  =(AC32-AF32)/AF32   <- as written in AG32  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.455784617
[33] B="Ghana"
    C:D  entered values: C=2018, D=18
    E:P  entered values: E=26708, F=71157, G=127032, H=67040, I=40867, J=43164, K=1101, L=18937, M=541, N=82918, O=12714, P=26954  fmt #,##0
    Q  =F33/E33   <- as written in Q33  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.6642579
    R  =G33/E33   <- as written in R33  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.756327692
    S  =G33/F33   <- as written in S33  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.785235465
    T  =G33/H33   <- as written in T33  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.894868735
    U  =T33/'AMF PDMs'!C$5   <- as written in U33  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=59.16516093
    V  =I33/H33   <- as written in V33  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.6095912888
    W  =IF(J33="-","-",(SUM(J33:K33)))   <- as written in W33  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=44265
    X  =IFERROR(I33/W33,"-")   <- as written in X33  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9232350616
    Y  =IF(L33="-","-",SUM(L33:M33)/E33)   <- as written in Y33  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.7292945934
    Z  =IFERROR(N33*MIN(X33,1),"-")   <- as written in Z33  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=76552.80483
    AA  =N33/G33   <- as written in AA33  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.6527331696
    AB  =IFERROR(Z33/I33,"-")   <- as written in AB33  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.873218118
    AC  =O33/N33   <- as written in AC33  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1533322077
    AD  =P33/N33   <- as written in AD33  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3250681396
    AE  =AD33*(10/13)   <- as written in AE33  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2500524151
    AF  entered values: AF=0.1259  fmt 0%
    AG  =(AC33-AF33)/AF33   <- as written in AG33  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.217888862
[34] B="Ghana"
    C:D  entered values: C=2018, D=27
    E:P  entered values: E=26684, F=73192, G=129932, H=68640, I=34222, J=38241, K=0, L=16443, M=0, N=71472, O=10329, P=23763  fmt #,##0
    Q  =F34/E34   <- as written in Q34  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.742917104
    R  =G34/E34   <- as written in R34  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.869284965
    S  =G34/F34   <- as written in S34  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.775221336
    T  =G34/H34   <- as written in T34  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.892948718
    U  =T34/'AMF PDMs'!C$5   <- as written in U34  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=59.10521054
    V  =I34/H34   <- as written in V34  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.4985722611
    W  =IF(J34="-","-",(SUM(J34:K34)))   <- as written in W34  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=38241
    X  =IFERROR(I34/W34,"-")   <- as written in X34  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.894903376
    Y  =IF(L34="-","-",SUM(L34:M34)/E34)   <- as written in Y34  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.6162119622
    Z  =IFERROR(N34*MIN(X34,1),"-")   <- as written in Z34  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=63960.53409
    AA  =N34/G34   <- as written in AA34  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.5500723455
    AB  =IFERROR(Z34/I34,"-")   <- as written in AB34  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.868988782
    AC  =O34/N34   <- as written in AC34  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.144518133
    AD  =P34/N34   <- as written in AD34  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3324798522
    AE  =AD34*(10/13)   <- as written in AE34  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2557537325
    AF  entered values: AF=0.1259  fmt 0%
    AG  =(AC34-AF34)/AF34   <- as written in AG34  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.1478803255
[35] B="Guinea"
    C:D  entered values: C=2019, D=9
    E:P  entered values: E=19513, F=68526, G=139224, H=66745, I=54496, J=51525, K=2325, L=16356, M=795, N=119018, O=30719, P=36517  fmt #,##0
    Q  =F35/E35   <- as written in Q35  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=3.511812638
    R  =G35/E35   <- as written in R35  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=7.134935684
    S  =G35/F35   <- as written in S35  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=2.031695999
    T  =G35/H35   <- as written in T35  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.085909057
    U  =T35/'AMF PDMs'!C$5   <- as written in U35  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=65.13018171
    V  =I35/H35   <- as written in V35  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8164806353
    W  =IF(J35="-","-",(SUM(J35:K35)))   <- as written in W35  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=53850
    X  =IFERROR(I35/W35,"-")   <- as written in X35  (pattern 8 of 16 in this row)  fmt 0%
        values: X=1.011996286
    Y  =IF(L35="-","-",SUM(L35:M35)/E35)   <- as written in Y35  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.8789524932
    Z  =IFERROR(N35*MIN(X35,1),"-")   <- as written in Z35  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=119018
    AA  =N35/G35   <- as written in AA35  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.854866977
    AB  =IFERROR(Z35/I35,"-")   <- as written in AB35  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.183976806
    AC  =O35/N35   <- as written in AC35  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2581038162
    AD  =P35/N35   <- as written in AD35  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3068191366
    AE  =AD35*(10/13)   <- as written in AE35  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2360147205
    AF  entered values: AF=0.1695  fmt 0%
    AG  =(AC35-AF35)/AF35   <- as written in AG35  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.5227363789
[36] B="Guinea"
    C:D  entered values: C=2019, D=18
    E:P  entered values: E=21106, F=80843, G=159037, H=77693, I=60861, J=58191, K=1758, L=17673, M=619, N=127579, O=33248, P=39157  fmt #,##0
    Q  =F36/E36   <- as written in Q36  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=3.830332607
    R  =G36/E36   <- as written in R36  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=7.53515588
    S  =G36/F36   <- as written in S36  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.967232785
    T  =G36/H36   <- as written in T36  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.046992651
    U  =T36/'AMF PDMs'!C$5   <- as written in U36  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=63.91506037
    V  =I36/H36   <- as written in V36  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.7833524256
    W  =IF(J36="-","-",(SUM(J36:K36)))   <- as written in W36  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=59949
    X  =IFERROR(I36/W36,"-")   <- as written in X36  (pattern 8 of 16 in this row)  fmt 0%
        values: X=1.015212931
    Y  =IF(L36="-","-",SUM(L36:M36)/E36)   <- as written in Y36  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.866672984
    Z  =IFERROR(N36*MIN(X36,1),"-")   <- as written in Z36  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=127579
    AA  =N36/G36   <- as written in AA36  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.802196973
    AB  =IFERROR(Z36/I36,"-")   <- as written in AB36  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.096235685
    AC  =O36/N36   <- as written in AC36  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2606071532
    AD  =P36/N36   <- as written in AD36  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3069235532
    AE  =AD36*(10/13)   <- as written in AE36  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.236095041
    AF  entered values: AF=0.1695  fmt 0%
    AG  =(AC36-AF36)/AF36   <- as written in AG36  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.5375053287
[37] B="Guinea"
    C:D  entered values: C=2019, D=27
    E:P  entered values: E=19921, F=85580, G=166662, H=79690, I=38278, J=37419, K=1427, L=13480, M=583, N=83271, O=20851, P=24763  fmt #,##0
    Q  =F37/E37   <- as written in Q37  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=4.295969078
    R  =G37/E37   <- as written in R37  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=8.366146278
    S  =G37/F37   <- as written in S37  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.947440991
    T  =G37/H37   <- as written in T37  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.091379094
    U  =T37/'AMF PDMs'!C$5   <- as written in U37  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=65.30097751
    V  =I37/H37   <- as written in V37  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.4803363032
    W  =IF(J37="-","-",(SUM(J37:K37)))   <- as written in W37  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=38846
    X  =IFERROR(I37/W37,"-")   <- as written in X37  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9853781599
    Y  =IF(L37="-","-",SUM(L37:M37)/E37)   <- as written in Y37  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.7059384569
    Z  =IFERROR(N37*MIN(X37,1),"-")   <- as written in Z37  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=82053.42475
    AA  =N37/G37   <- as written in AA37  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.4996399899
    AB  =IFERROR(Z37/I37,"-")   <- as written in AB37  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.143618391
    AC  =O37/N37   <- as written in AC37  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2503992987
    AD  =P37/N37   <- as written in AD37  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.2973784391
    AE  =AD37*(10/13)   <- as written in AE37  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2287526454
    AF  entered values: AF=0.1695  fmt 0%
    AG  =(AC37-AF37)/AF37   <- as written in AG37  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.4772819981
[38] B="Malawi" | C="Dowa, 2015"
    D  entered values: D=30
    E:P  entered values: E=8516, F=18812, G=39132, H=17360, I=4027, J=5435, K=54, L=2927, M=30, N=12734, O=2660, P=2877  fmt #,##0
    Q  =F38/E38   <- as written in Q38  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.209018318
    R  =G38/E38   <- as written in R38  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.595115078
    S  =G38/F38   <- as written in S38  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=2.080161599
    T  =G38/H38   <- as written in T38  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.254147465
    U  =T38/'AMF PDMs'!C$5   <- as written in U38  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=70.3832382
    V  =I38/H38   <- as written in V38  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.2319700461
    W  =IF(J38="-","-",(SUM(J38:K38)))   <- as written in W38  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=5489
    X  =IFERROR(I38/W38,"-")   <- as written in X38  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.7336491164
    Y  =IF(L38="-","-",SUM(L38:M38)/E38)   <- as written in Y38  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.3472287459
    Z  =IFERROR(N38*MIN(X38,1),"-")   <- as written in Z38  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=9342.287848
    AA  =N38/G38   <- as written in AA38  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.325411428
    AB  =IFERROR(Z38/I38,"-")   <- as written in AB38  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.319912552
    AC  =O38/N38   <- as written in AC38  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2088895869
    AD  =P38/N38   <- as written in AD38  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.2259305796
    AE  =AD38*(10/13)   <- as written in AE38  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.1737927535
    AF  entered values: AF=0.1402  fmt 0%
    AG  =(AC38-AF38)/AF38   <- as written in AG38  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.4899399924
[39] B="Malawi" | C="Balaka, 2015"
    D  entered values: D=18
    E:P  entered values: E=6271, F=15340, G=28698, H=16167, I=9768, J=10550, K=31, L=4843, M=18, N=20749, O=3544, P=8013  fmt #,##0
    Q  =F39/E39   <- as written in Q39  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.446180832
    R  =G39/E39   <- as written in R39  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.57630362
    S  =G39/F39   <- as written in S39  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.870795306
    T  =G39/H39   <- as written in T39  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.775097421
    U  =T39/'AMF PDMs'!C$5   <- as written in U39  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=55.42543534
    V  =I39/H39   <- as written in V39  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.604193728
    W  =IF(J39="-","-",(SUM(J39:K39)))   <- as written in W39  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=10581
    X  =IFERROR(I39/W39,"-")   <- as written in X39  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9231641622
    Y  =IF(L39="-","-",SUM(L39:M39)/E39)   <- as written in Y39  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.7751554776
    Z  =IFERROR(N39*MIN(X39,1),"-")   <- as written in Z39  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=19154.7332
    AA  =N39/G39   <- as written in AA39  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.7230120566
    AB  =IFERROR(Z39/I39,"-")   <- as written in AB39  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.960967772
    AC  =O39/N39   <- as written in AC39  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1708034122
    AD  =P39/N39   <- as written in AD39  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3861872861
    AE  =AD39*(10/13)   <- as written in AE39  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2970671432
    AF  entered values: AF=0.1402  fmt 0%
    AG  =(AC39-AF39)/AF39   <- as written in AG39  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.2182839673
[40] B="Malawi" | C="Balaka, 2015"
    D  entered values: D=24
    E:P  entered values: E=5811, F=14636, G=27405, H=15113, I=7438, J=8587, K=51, L=4039, M=21, N=17580, O=3131, P=6805  fmt #,##0
    Q  =F40/E40   <- as written in Q40  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.518671485
    R  =G40/E40   <- as written in R40  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.716055756
    S  =G40/F40   <- as written in S40  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.872437825
    T  =G40/H40   <- as written in T40  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.813339509
    U  =T40/'AMF PDMs'!C$5   <- as written in U40  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=56.61950186
    V  =I40/H40   <- as written in V40  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.4921590684
    W  =IF(J40="-","-",(SUM(J40:K40)))   <- as written in W40  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=8638
    X  =IFERROR(I40/W40,"-")   <- as written in X40  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.8610789535
    Y  =IF(L40="-","-",SUM(L40:M40)/E40)   <- as written in Y40  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.6986749269
    Z  =IFERROR(N40*MIN(X40,1),"-")   <- as written in Z40  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=15137.768
    AA  =N40/G40   <- as written in AA40  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.6414887794
    AB  =IFERROR(Z40/I40,"-")   <- as written in AB40  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.035193332
    AC  =O40/N40   <- as written in AC40  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1781001138
    AD  =P40/N40   <- as written in AD40  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3870875995
    AE  =AD40*(10/13)   <- as written in AE40  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.297759692
    AF  entered values: AF=0.1402  fmt 0%
    AG  =(AC40-AF40)/AF40   <- as written in AG40  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.2703289142
[41] B="Malawi" | C="Ntcheu, 2015"
    D  entered values: D=18
    E:P  entered values: E=8543, F=17599, G=33293, H=19491, I=9778, J=10565, K=136, L=5197, M=64, N=21416, O=3732, P=7275  fmt #,##0
    Q  =F41/E41   <- as written in Q41  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.060049163
    R  =G41/E41   <- as written in R41  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=3.897108744
    S  =G41/F41   <- as written in S41  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.891755213
    T  =G41/H41   <- as written in T41  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.708121697
    U  =T41/'AMF PDMs'!C$5   <- as written in U41  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=53.33419314
    V  =I41/H41   <- as written in V41  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.5016674363
    W  =IF(J41="-","-",(SUM(J41:K41)))   <- as written in W41  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=10701
    X  =IFERROR(I41/W41,"-")   <- as written in X41  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9137463788
    Y  =IF(L41="-","-",SUM(L41:M41)/E41)   <- as written in Y41  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.6158258223
    Z  =IFERROR(N41*MIN(X41,1),"-")   <- as written in Z41  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=19568.79245
    AA  =N41/G41   <- as written in AA41  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.6432583426
    AB  =IFERROR(Z41/I41,"-")   <- as written in AB41  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.001308289
    AC  =O41/N41   <- as written in AC41  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1742622338
    AD  =P41/N41   <- as written in AD41  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3396992903
    AE  =AD41*(10/13)   <- as written in AE41  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2613071463
    AF  entered values: AF=0.1402  fmt 0%
    AG  =(AC41-AF41)/AF41   <- as written in AG41  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.2429545923
[42] B="Malawi" | C="Ntcheu, 2015"
    D  entered values: D=24
    E:P  entered values: E=8800, F=20601, G=37401, H=21801, I=7403, J=7941, K=62, L=4095, M=29, N=15850, O=2758, P=5132  fmt #,##0
    Q  =F42/E42   <- as written in Q42  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.341022727
    R  =G42/E42   <- as written in R42  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.250113636
    S  =G42/F42   <- as written in S42  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.815494393
    T  =G42/H42   <- as written in T42  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.715563506
    U  =T42/'AMF PDMs'!C$5   <- as written in U42  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=53.56655532
    V  =I42/H42   <- as written in V42  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.3395715793
    W  =IF(J42="-","-",(SUM(J42:K42)))   <- as written in W42  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=8003
    X  =IFERROR(I42/W42,"-")   <- as written in X42  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9250281145
    Y  =IF(L42="-","-",SUM(L42:M42)/E42)   <- as written in Y42  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.4686363636
    Z  =IFERROR(N42*MIN(X42,1),"-")   <- as written in Z42  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=14661.69561
    AA  =N42/G42   <- as written in AA42  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.4237854603
    AB  =IFERROR(Z42/I42,"-")   <- as written in AB42  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.98050731
    AC  =O42/N42   <- as written in AC42  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1740063091
    AD  =P42/N42   <- as written in AD42  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.323785489
    AE  =AD42*(10/13)   <- as written in AE42  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2490657607
    AF  entered values: AF=0.1402  fmt 0%
    AG  =(AC42-AF42)/AF42   <- as written in AG42  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.2411291665
[43] B="Malawi"
    C:D  entered values: C=2018, D=9
    E:P  entered values: E=23033, F=51697, G=100389, H=52617, I=36466, J=37738, K=1408, L=17576, M=745, N=92303, O=15035, P=36175  fmt #,##0
    Q  =F43/E43   <- as written in Q43  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.244475318
    R  =G43/E43   <- as written in R43  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.358485651
    S  =G43/F43   <- as written in S43  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.941872836
    T  =G43/H43   <- as written in T43  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.907919494
    U  =T43/'AMF PDMs'!C$5   <- as written in U43  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=59.5726563
    V  =I43/H43   <- as written in V43  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.6930459737
    W  =IF(J43="-","-",(SUM(J43:K43)))   <- as written in W43  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=39146
    X  =IFERROR(I43/W43,"-")   <- as written in X43  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9315383436
    Y  =IF(L43="-","-",SUM(L43:M43)/E43)   <- as written in Y43  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.7954239569
    Z  =IFERROR(N43*MIN(X43,1),"-")   <- as written in Z43  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=85983.78373
    AA  =N43/G43   <- as written in AA43  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.9194533266
    AB  =IFERROR(Z43/I43,"-")   <- as written in AB43  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.357916518
    AC  =O43/N43   <- as written in AC43  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1628874468
    AD  =P43/N43   <- as written in AD43  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3919157557
    AE  =AD43*(10/13)   <- as written in AE43  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.3014736582
    AF  entered values: AF=0.1402  fmt 0%
    AG  =(AC43-AF43)/AF43   <- as written in AG43  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.161822017
[44] B="Malawi"
    C:D  entered values: C=2018, D=18
    E:P  entered values: E=22206, F=51775, G=98229, H=50186, I=28204, J=29930, K=703, L=14852, M=390, N=56266, O=9390, P=19943  fmt #,##0
    Q  =F44/E44   <- as written in Q44  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.331577051
    R  =G44/E44   <- as written in R44  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.42353418
    S  =G44/F44   <- as written in S44  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.897228392
    T  =G44/H44   <- as written in T44  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.957298848
    U  =T44/'AMF PDMs'!C$5   <- as written in U44  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=61.11447152
    V  =I44/H44   <- as written in V44  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.5619893994
    W  =IF(J44="-","-",(SUM(J44:K44)))   <- as written in W44  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=30633
    X  =IFERROR(I44/W44,"-")   <- as written in X44  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9207064277
    Y  =IF(L44="-","-",SUM(L44:M44)/E44)   <- as written in Y44  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.6863910655
    Z  =IFERROR(N44*MIN(X44,1),"-")   <- as written in Z44  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=51804.46786
    AA  =N44/G44   <- as written in AA44  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.5728043653
    AB  =IFERROR(Z44/I44,"-")   <- as written in AB44  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.836777332
    AC  =O44/N44   <- as written in AC44  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1668858636
    AD  =P44/N44   <- as written in AD44  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3544414033
    AE  =AD44*(10/13)   <- as written in AE44  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2726472333
    AF  entered values: AF=0.1402  fmt 0%
    AG  =(AC44-AF44)/AF44   <- as written in AG44  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.190341395
[45] B="Malawi"
    C:D  entered values: C=2018, D=27
    E:P  entered values: E=22161, F=52668, G=100458, H=51477, I=24325, J=23874, K=560, L=13558, M=338, N=47119, O=7530, P=16882  fmt #,##0
    Q  =F45/E45   <- as written in Q45  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.376607554
    R  =G45/E45   <- as written in R45  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.533098687
    S  =G45/F45   <- as written in S45  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.907382092
    T  =G45/H45   <- as written in T45  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.951512326
    U  =T45/'AMF PDMs'!C$5   <- as written in U45  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=60.93379382
    V  =I45/H45   <- as written in V45  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.4725411349
    W  =IF(J45="-","-",(SUM(J45:K45)))   <- as written in W45  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=24434
    X  =IFERROR(I45/W45,"-")   <- as written in X45  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.995539003
    Y  =IF(L45="-","-",SUM(L45:M45)/E45)   <- as written in Y45  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.6270475159
    Z  =IFERROR(N45*MIN(X45,1),"-")   <- as written in Z45  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=46908.80228
    AA  =N45/G45   <- as written in AA45  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.4690417886
    AB  =IFERROR(Z45/I45,"-")   <- as written in AB45  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.928419416
    AC  =O45/N45   <- as written in AC45  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1598081453
    AD  =P45/N45   <- as written in AD45  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3582843439
    AE  =AD45*(10/13)   <- as written in AE45  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2756033415
    AF  entered values: AF=0.1402  fmt 0%
    AG  =(AC45-AF45)/AF45   <- as written in AG45  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.1398583833
[46] B="Papua New Guinea" | AF:AG="-"
    C:D  entered values: C=2017, D=18
    E:P  entered values: E=1484, F=4728, G=7626, H=4281, I=2629, J=2585, K=131, L=1190, M=70, N=5448, O=1101, P=1825  fmt #,##0
    Q  =F46/E46   <- as written in Q46  (pattern 1 of 15 in this row)  fmt 0.0
        values: Q=3.185983827
    R  =G46/E46   <- as written in R46  (pattern 2 of 15 in this row)  fmt 0.0
        values: R=5.138814016
    S  =G46/F46   <- as written in S46  (pattern 3 of 15 in this row)  fmt 0.0
        values: S=1.612944162
    T  =G46/H46   <- as written in T46  (pattern 4 of 15 in this row)  fmt 0.0
        values: T=1.781359495
    U  =T46/'AMF PDMs'!C$5   <- as written in U46  (pattern 5 of 15 in this row)  fmt 0.0
        values: U=55.62096163
    V  =I46/H46   <- as written in V46  (pattern 6 of 15 in this row)  fmt 0%
        values: V=0.6141088531
    W  =IF(J46="-","-",(SUM(J46:K46)))   <- as written in W46  (pattern 7 of 15 in this row)  fmt #,##0
        values: W=2716
    X  =IFERROR(I46/W46,"-")   <- as written in X46  (pattern 8 of 15 in this row)  fmt 0%
        values: X=0.9679675994
    Y  =IF(L46="-","-",SUM(L46:M46)/E46)   <- as written in Y46  (pattern 9 of 15 in this row)  fmt 0%
        values: Y=0.8490566038
    Z  =IFERROR(N46*MIN(X46,1),"-")   <- as written in Z46  (pattern 10 of 15 in this row)  fmt #,##0
        values: Z=5273.487482
    AA  =N46/G46   <- as written in AA46  (pattern 11 of 15 in this row)  fmt 0%
        values: AA=0.7143981117
    AB  =IFERROR(Z46/I46,"-")   <- as written in AB46  (pattern 12 of 15 in this row)  fmt 0.0
        values: AB=2.005891016
    AC  =O46/N46   <- as written in AC46  (pattern 13 of 15 in this row)  fmt 0%
        values: AC=0.202092511
    AD  =P46/N46   <- as written in AD46  (pattern 14 of 15 in this row)  fmt 0%
        values: AD=0.3349853157
    AE  =AD46*(10/13)   <- as written in AE46  (pattern 15 of 15 in this row)  fmt 0%
        values: AE=0.2576810121
[47] B="Papua New Guinea" | AF:AG="-"
    C:D  entered values: C=2017, D=24
    E:P  entered values: E=4162, F=13322, G=23346, H=12395, I=8755, J=7256, K=128, L=3483, M=76, N=14133, O=2755, P=4809  fmt #,##0
    Q  =F47/E47   <- as written in Q47  (pattern 1 of 15 in this row)  fmt 0.0
        values: Q=3.200864969
    R  =G47/E47   <- as written in R47  (pattern 2 of 15 in this row)  fmt 0.0
        values: R=5.609322441
    S  =G47/F47   <- as written in S47  (pattern 3 of 15 in this row)  fmt 0.0
        values: S=1.752439574
    T  =G47/H47   <- as written in T47  (pattern 4 of 15 in this row)  fmt 0.0
        values: T=1.883501412
    U  =T47/'AMF PDMs'!C$5   <- as written in U47  (pattern 5 of 15 in this row)  fmt 0.0
        values: U=58.81022895
    V  =I47/H47   <- as written in V47  (pattern 6 of 15 in this row)  fmt 0%
        values: V=0.7063331989
    W  =IF(J47="-","-",(SUM(J47:K47)))   <- as written in W47  (pattern 7 of 15 in this row)  fmt #,##0
        values: W=7384
    X  =IFERROR(I47/W47,"-")   <- as written in X47  (pattern 8 of 15 in this row)  fmt 0%
        values: X=1.185671723
    Y  =IF(L47="-","-",SUM(L47:M47)/E47)   <- as written in Y47  (pattern 9 of 15 in this row)  fmt 0%
        values: Y=0.8551177319
    Z  =IFERROR(N47*MIN(X47,1),"-")   <- as written in Z47  (pattern 10 of 15 in this row)  fmt #,##0
        values: Z=14133
    AA  =N47/G47   <- as written in AA47  (pattern 11 of 15 in this row)  fmt 0%
        values: AA=0.6053713698
    AB  =IFERROR(Z47/I47,"-")   <- as written in AB47  (pattern 12 of 15 in this row)  fmt 0.0
        values: AB=1.614277556
    AC  =O47/N47   <- as written in AC47  (pattern 13 of 15 in this row)  fmt 0%
        values: AC=0.1949338428
    AD  =P47/N47   <- as written in AD47  (pattern 14 of 15 in this row)  fmt 0%
        values: AD=0.3402674591
    AE  =AD47*(10/13)   <- as written in AE47  (pattern 15 of 15 in this row)  fmt 0%
        values: AE=0.2617441993
[48] B="Papua New Guinea" | AF:AG="-"
    C:F,H:I,O:P  entered values: C=2017, D=26, E=396, F=899, H=989, I=624, O=192, P=399
    G,J:N  entered values: G=1943, J=636, K=3, L=316, M=2, N=1246  fmt #,##0
    Q  =F48/E48   <- as written in Q48  (pattern 1 of 15 in this row)  fmt 0.0
        values: Q=2.27020202
    R  =G48/E48   <- as written in R48  (pattern 2 of 15 in this row)  fmt 0.0
        values: R=4.906565657
    S  =G48/F48   <- as written in S48  (pattern 3 of 15 in this row)  fmt 0.0
        values: S=2.161290323
    T  =G48/H48   <- as written in T48  (pattern 4 of 15 in this row)  fmt 0.0
        values: T=1.964610718
    U  =T48/'AMF PDMs'!C$5   <- as written in U48  (pattern 5 of 15 in this row)  fmt 0.0
        values: U=61.34277648
    V  =I48/H48   <- as written in V48  (pattern 6 of 15 in this row)  fmt 0%
        values: V=0.6309403438
    W  =IF(J48="-","-",(SUM(J48:K48)))   <- as written in W48  (pattern 7 of 15 in this row)  fmt #,##0
        values: W=639
    X  =IFERROR(I48/W48,"-")   <- as written in X48  (pattern 8 of 15 in this row)  fmt 0%
        values: X=0.9765258216
    Y  =IF(L48="-","-",SUM(L48:M48)/E48)   <- as written in Y48  (pattern 9 of 15 in this row)  fmt 0%
        values: Y=0.803030303
    Z  =IFERROR(N48*MIN(X48,1),"-")   <- as written in Z48  (pattern 10 of 15 in this row)  fmt #,##0
        values: Z=1216.751174
    AA  =N48/G48   <- as written in AA48  (pattern 11 of 15 in this row)  fmt 0%
        values: AA=0.6412763767
    AB  =IFERROR(Z48/I48,"-")   <- as written in AB48  (pattern 12 of 15 in this row)  fmt 0.0
        values: AB=1.949921753
    AC  =O48/N48   <- as written in AC48  (pattern 13 of 15 in this row)  fmt 0%
        values: AC=0.1540930979
    AD  =P48/N48   <- as written in AD48  (pattern 14 of 15 in this row)  fmt 0%
        values: AD=0.3202247191
    AE  =AD48*(10/13)   <- as written in AE48  (pattern 15 of 15 in this row)  fmt 0%
        values: AE=0.246326707
[49] B="Papua New Guinea" | AF:AG="-"
    C:D  entered values: C=2018, D=13
    E:P  entered values: E=1417, F=3781, G=7182, H=3793, I=2730, J=2864, K=33, L=1220, M=8, N=5707, O=1061, P=1951  fmt #,##0
    Q  =F49/E49   <- as written in Q49  (pattern 1 of 15 in this row)  fmt 0.0
        values: Q=2.668313338
    R  =G49/E49   <- as written in R49  (pattern 2 of 15 in this row)  fmt 0.0
        values: R=5.068454481
    S  =G49/F49   <- as written in S49  (pattern 3 of 15 in this row)  fmt 0.0
        values: S=1.899497487
    T  =G49/H49   <- as written in T49  (pattern 4 of 15 in this row)  fmt 0.0
        values: T=1.893488004
    U  =T49/'AMF PDMs'!C$5   <- as written in U49  (pattern 5 of 15 in this row)  fmt 0.0
        values: U=59.12204915
    V  =I49/H49   <- as written in V49  (pattern 6 of 15 in this row)  fmt 0%
        values: V=0.7197469022
    W  =IF(J49="-","-",(SUM(J49:K49)))   <- as written in W49  (pattern 7 of 15 in this row)  fmt #,##0
        values: W=2897
    X  =IFERROR(I49/W49,"-")   <- as written in X49  (pattern 8 of 15 in this row)  fmt 0%
        values: X=0.9423541595
    Y  =IF(L49="-","-",SUM(L49:M49)/E49)   <- as written in Y49  (pattern 9 of 15 in this row)  fmt 0%
        values: Y=0.8666196189
    Z  =IFERROR(N49*MIN(X49,1),"-")   <- as written in Z49  (pattern 10 of 15 in this row)  fmt #,##0
        values: Z=5378.015188
    AA  =N49/G49   <- as written in AA49  (pattern 11 of 15 in this row)  fmt 0%
        values: AA=0.7946254525
    AB  =IFERROR(Z49/I49,"-")   <- as written in AB49  (pattern 12 of 15 in this row)  fmt 0.0
        values: AB=1.969968933
    AC  =O49/N49   <- as written in AC49  (pattern 13 of 15 in this row)  fmt 0%
        values: AC=0.1859120378
    AD  =P49/N49   <- as written in AD49  (pattern 14 of 15 in this row)  fmt 0%
        values: AD=0.3418608726
    AE  =AD49*(10/13)   <- as written in AE49  (pattern 15 of 15 in this row)  fmt 0%
        values: AE=0.262969902
[50] B="Papua New Guinea" | AF:AG="-"
    C:D  entered values: C=2018, D=24
    E:P  entered values: E=10291, F=31767, G=57426, H=31506, I=18010, J=12220, K=39, L=8085, M=21, N=25190, O=4659, P=8975  fmt #,##0
    Q  =F50/E50   <- as written in Q50  (pattern 1 of 15 in this row)  fmt 0.0
        values: Q=3.086872024
    R  =G50/E50   <- as written in R50  (pattern 2 of 15 in this row)  fmt 0.0
        values: R=5.580215722
    S  =G50/F50   <- as written in S50  (pattern 3 of 15 in this row)  fmt 0.0
        values: S=1.807724998
    T  =G50/H50   <- as written in T50  (pattern 4 of 15 in this row)  fmt 0.0
        values: T=1.822700438
    U  =T50/'AMF PDMs'!C$5   <- as written in U50  (pattern 5 of 15 in this row)  fmt 0.0
        values: U=56.91178642
    V  =I50/H50   <- as written in V50  (pattern 6 of 15 in this row)  fmt 0%
        values: V=0.5716371485
    W  =IF(J50="-","-",(SUM(J50:K50)))   <- as written in W50  (pattern 7 of 15 in this row)  fmt #,##0
        values: W=12259
    X  =IFERROR(I50/W50,"-")   <- as written in X50  (pattern 8 of 15 in this row)  fmt 0%
        values: X=1.469124725
    Y  =IF(L50="-","-",SUM(L50:M50)/E50)   <- as written in Y50  (pattern 9 of 15 in this row)  fmt 0%
        values: Y=0.7876785541
    Z  =IFERROR(N50*MIN(X50,1),"-")   <- as written in Z50  (pattern 10 of 15 in this row)  fmt #,##0
        values: Z=25190
    AA  =N50/G50   <- as written in AA50  (pattern 11 of 15 in this row)  fmt 0%
        values: AA=0.4386514819
    AB  =IFERROR(Z50/I50,"-")   <- as written in AB50  (pattern 12 of 15 in this row)  fmt 0.0
        values: AB=1.398667407
    AC  =O50/N50   <- as written in AC50  (pattern 13 of 15 in this row)  fmt 0%
        values: AC=0.184954347
    AD  =P50/N50   <- as written in AD50  (pattern 14 of 15 in this row)  fmt 0%
        values: AD=0.3562921794
    AE  =AD50*(10/13)   <- as written in AE50  (pattern 15 of 15 in this row)  fmt 0%
        values: AE=0.2740709073
[51] B="Papua New Guinea" | AF:AG="-"
    C:D  entered values: C=2019, D=13
    E:P  entered values: E=5114, F=16574, G=28736, H=14864, I=7925, J=8376, K=55, L=3540, M=28, N=16618, O=2795, P=5621  fmt #,##0
    Q  =F51/E51   <- as written in Q51  (pattern 1 of 15 in this row)  fmt 0.0
        values: Q=3.240907313
    R  =G51/E51   <- as written in R51  (pattern 2 of 15 in this row)  fmt 0.0
        values: R=5.619084865
    S  =G51/F51   <- as written in S51  (pattern 3 of 15 in this row)  fmt 0.0
        values: S=1.733799928
    T  =G51/H51   <- as written in T51  (pattern 4 of 15 in this row)  fmt 0.0
        values: T=1.933261572
    U  =T51/'AMF PDMs'!C$5   <- as written in U51  (pattern 5 of 15 in this row)  fmt 0.0
        values: U=60.36393439
    V  =I51/H51   <- as written in V51  (pattern 6 of 15 in this row)  fmt 0%
        values: V=0.5331673843
    W  =IF(J51="-","-",(SUM(J51:K51)))   <- as written in W51  (pattern 7 of 15 in this row)  fmt #,##0
        values: W=8431
    X  =IFERROR(I51/W51,"-")   <- as written in X51  (pattern 8 of 15 in this row)  fmt 0%
        values: X=0.9399833946
    Y  =IF(L51="-","-",SUM(L51:M51)/E51)   <- as written in Y51  (pattern 9 of 15 in this row)  fmt 0%
        values: Y=0.6976926085
    Z  =IFERROR(N51*MIN(X51,1),"-")   <- as written in Z51  (pattern 10 of 15 in this row)  fmt #,##0
        values: Z=15620.64405
    AA  =N51/G51   <- as written in AA51  (pattern 11 of 15 in this row)  fmt 0%
        values: AA=0.5782989978
    AB  =IFERROR(Z51/I51,"-")   <- as written in AB51  (pattern 12 of 15 in this row)  fmt 0.0
        values: AB=1.971059186
    AC  =O51/N51   <- as written in AC51  (pattern 13 of 15 in this row)  fmt 0%
        values: AC=0.1681911181
    AD  =P51/N51   <- as written in AD51  (pattern 14 of 15 in this row)  fmt 0%
        values: AD=0.3382476832
    AE  =AD51*(10/13)   <- as written in AE51  (pattern 15 of 15 in this row)  fmt 0%
        values: AE=0.2601905256
[52] B="Togo" | J:M="-"
    C:D  entered values: C=2017, D=18
    E:I,N:P  entered values: E=14052, F=36389, G=65130, H=36888, I=30884, N=66193, O=13053, P=23155  fmt #,##0
    Q  =F52/E52   <- as written in Q52  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.589595787
    R  =G52/E52   <- as written in R52  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.634927412
    S  =G52/F52   <- as written in S52  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.789826596
    T  =G52/H52   <- as written in T52  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.765614834
    U  =T52/'AMF PDMs'!C$5   <- as written in U52  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=55.12935216
    V  =I52/H52   <- as written in V52  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8372370419
    W  =IF(J52="-","-",(SUM(J52:K52)))   <- as written in W52  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=-
    X  =IFERROR(I52/W52,"-")   <- as written in X52  (pattern 8 of 16 in this row)  fmt 0%
        values: X=-
    Y  =IF(L52="-","-",SUM(L52:M52)/E52)   <- as written in Y52  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=-
    Z  =IFERROR(N52*MIN(X52,1),"-")   <- as written in Z52  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=66193
    AA  =N52/G52   <- as written in AA52  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=1.016321204
    AB  =IFERROR(Z52/I52,"-")   <- as written in AB52  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.143278073
    AC  =O52/N52   <- as written in AC52  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1971960781
    AD  =P52/N52   <- as written in AD52  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3498104029
    AE  =AD52*(10/13)   <- as written in AE52  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2690849253
    AF  entered values: AF=0.1407  fmt 0%
    AG  =(AC52-AF52)/AF52   <- as written in AG52  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.4015357366
[53] B="Togo"
    C:D  entered values: C=2017, D=24
    E:P  entered values: E=15150, F=39315, G=69593, H=39240, I=33623, J=33473, K=809, L=13755, M=381, N=59171, O=10407, P=19926  fmt #,##0
    Q  =F53/E53   <- as written in Q53  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.595049505
    R  =G53/E53   <- as written in R53  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.59359736
    S  =G53/F53   <- as written in S53  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.770138624
    T  =G53/H53   <- as written in T53  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.773521916
    U  =T53/'AMF PDMs'!C$5   <- as written in U53  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=55.37624198
    V  =I53/H53   <- as written in V53  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8568552497
    W  =IF(J53="-","-",(SUM(J53:K53)))   <- as written in W53  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=34282
    X  =IFERROR(I53/W53,"-")   <- as written in X53  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9807770842
    Y  =IF(L53="-","-",SUM(L53:M53)/E53)   <- as written in Y53  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.9330693069
    Z  =IFERROR(N53*MIN(X53,1),"-")   <- as written in Z53  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=58033.56085
    AA  =N53/G53   <- as written in AA53  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.850243559
    AB  =IFERROR(Z53/I53,"-")   <- as written in AB53  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.726007818
    AC  =O53/N53   <- as written in AC53  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1758800764
    AD  =P53/N53   <- as written in AD53  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3367528012
    AE  =AD53*(10/13)   <- as written in AE53  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2590406163
    AF  entered values: AF=0.1407  fmt 0%
    AG  =(AC53-AF53)/AF53   <- as written in AG53  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.2500360795
[54] B="Togo"
    C:D  entered values: C=2020, D=9
    E:P  entered values: E=22113, F=54713, G=97372, H=57375, I=39427, J=53720, K=2912, L=18057, M=523, N=81678, O=12362, P=30118  fmt #,##0
    Q  =F54/E54   <- as written in Q54  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.474245919
    R  =G54/E54   <- as written in R54  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.403382626
    S  =G54/F54   <- as written in S54  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.779686729
    T  =G54/H54   <- as written in T54  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.697115468
    U  =T54/'AMF PDMs'!C$5   <- as written in U54  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=52.99053594
    V  =I54/H54   <- as written in V54  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.6871808279
    W  =IF(J54="-","-",(SUM(J54:K54)))   <- as written in W54  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=56632
    X  =IFERROR(I54/W54,"-")   <- as written in X54  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.6961964967
    Y  =IF(L54="-","-",SUM(L54:M54)/E54)   <- as written in Y54  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.8402297291
    Z  =IFERROR(N54*MIN(X54,1),"-")   <- as written in Z54  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=56863.93746
    AA  =N54/G54   <- as written in AA54  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.8388243027
    AB  =IFERROR(Z54/I54,"-")   <- as written in AB54  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.442258794
    AC  =O54/N54   <- as written in AC54  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1513504248
    AD  =P54/N54   <- as written in AD54  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3687406646
    AE  =AD54*(10/13)   <- as written in AE54  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.283646665
    AF  entered values: AF=0.1407  fmt 0%
    AG  =(AC54-AF54)/AF54   <- as written in AG54  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.07569598322
[55] B="Togo"
    C:D  entered values: C=2020, D=18
    E:P  entered values: E=23474, F=56634, G=97885, H=57634, I=38176, J=47977, K=3205, L=17383, M=776, N=74015, O=11078, P=26262  fmt #,##0
    Q  =F55/E55   <- as written in Q55  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.412626736
    R  =G55/E55   <- as written in R55  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.169932691
    S  =G55/F55   <- as written in S55  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.728378712
    T  =G55/H55   <- as written in T55  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.698389839
    U  =T55/'AMF PDMs'!C$5   <- as written in U55  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=53.03032675
    V  =I55/H55   <- as written in V55  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.6623867856
    W  =IF(J55="-","-",(SUM(J55:K55)))   <- as written in W55  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=51182
    X  =IFERROR(I55/W55,"-")   <- as written in X55  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.745887226
    Y  =IF(L55="-","-",SUM(L55:M55)/E55)   <- as written in Y55  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.7735792792
    Z  =IFERROR(N55*MIN(X55,1),"-")   <- as written in Z55  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=55206.84303
    AA  =N55/G55   <- as written in AA55  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.756142412
    AB  =IFERROR(Z55/I55,"-")   <- as written in AB55  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.446113868
    AC  =O55/N55   <- as written in AC55  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1496723637
    AD  =P55/N55   <- as written in AD55  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3548199689
    AE  =AD55*(10/13)   <- as written in AE55  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2729384376
    AF  entered values: AF=0.1407  fmt 0%
    AG  =(AC55-AF55)/AF55   <- as written in AG55  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.06376946489
[56] B="Uganda"
    C:D  entered values: C=2017, D=6
    E:P  entered values: E=21100, F=56837, G=102511, H=57198, I=47055, J=47127, K=1176, L=19196, M=492, N=86869, O=17837, P=30298  fmt #,##0
    Q  =F56/E56   <- as written in Q56  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.693696682
    R  =G56/E56   <- as written in R56  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.858341232
    S  =G56/F56   <- as written in S56  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.803596249
    T  =G56/H56   <- as written in T56  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.792213014
    U  =T56/'AMF PDMs'!C$5   <- as written in U56  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=55.95985065
    V  =I56/H56   <- as written in V56  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8226686248
    W  =IF(J56="-","-",(SUM(J56:K56)))   <- as written in W56  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=48303
    X  =IFERROR(I56/W56,"-")   <- as written in X56  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9741630955
    Y  =IF(L56="-","-",SUM(L56:M56)/E56)   <- as written in Y56  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.9330805687
    Z  =IFERROR(N56*MIN(X56,1),"-")   <- as written in Z56  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=84624.57394
    AA  =N56/G56   <- as written in AA56  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.8474114973
    AB  =IFERROR(Z56/I56,"-")   <- as written in AB56  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.798418318
    AC  =O56/N56   <- as written in AC56  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2053321668
    AD  =P56/N56   <- as written in AD56  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3487780451
    AE  =AD56*(10/13)   <- as written in AE56  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2682908039
    AF  entered values: AF=0.1724  fmt 0%
    AG  =(AC56-AF56)/AF56   <- as written in AG56  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.1910218493
[57] B="Uganda"
    C:D  entered values: C=2017, D=9
    E:P  entered values: E=34968, F=93726, G=175435, H=98977, I=80347, J=78841, K=2444, L=31840, M=980, N=150486, O=32737, P=50252  fmt #,##0
    Q  =F57/E57   <- as written in Q57  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.680336307
    R  =G57/E57   <- as written in R57  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.017015557
    S  =G57/F57   <- as written in S57  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.871785844
    T  =G57/H57   <- as written in T57  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.772482496
    U  =T57/'AMF PDMs'!C$5   <- as written in U57  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=55.34378723
    V  =I57/H57   <- as written in V57  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8117744527
    W  =IF(J57="-","-",(SUM(J57:K57)))   <- as written in W57  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=81285
    X  =IFERROR(I57/W57,"-")   <- as written in X57  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9884603555
    Y  =IF(L57="-","-",SUM(L57:M57)/E57)   <- as written in Y57  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.9385724091
    Z  =IFERROR(N57*MIN(X57,1),"-")   <- as written in Z57  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=148749.4451
    AA  =N57/G57   <- as written in AA57  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.8577877846
    AB  =IFERROR(Z57/I57,"-")   <- as written in AB57  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.851337885
    AC  =O57/N57   <- as written in AC57  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2175418311
    AD  =P57/N57   <- as written in AD57  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3339313956
    AE  =AD57*(10/13)   <- as written in AE57  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2568703043
    AF  entered values: AF=0.1724  fmt 0%
    AG  =(AC57-AF57)/AF57   <- as written in AG57  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.2618435681
[58] B="Uganda"
    C:D  entered values: C=2017, D=12
    E:P  entered values: E=58960, F=163087, G=307910, H=172929, I=138612, J=138133, K=4127, L=54242, M=1646, N=263347, O=58007, P=92997  fmt #,##0
    Q  =F58/E58   <- as written in Q58  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.766061737
    R  =G58/E58   <- as written in R58  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.222354138
    S  =G58/F58   <- as written in S58  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.888010694
    T  =G58/H58   <- as written in T58  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.780557339
    U  =T58/'AMF PDMs'!C$5   <- as written in U58  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=55.59591518
    V  =I58/H58   <- as written in V58  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.8015543952
    W  =IF(J58="-","-",(SUM(J58:K58)))   <- as written in W58  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=142260
    X  =IFERROR(I58/W58,"-")   <- as written in X58  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9743568115
    Y  =IF(L58="-","-",SUM(L58:M58)/E58)   <- as written in Y58  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.9478968792
    Z  =IFERROR(N58*MIN(X58,1),"-")   <- as written in Z58  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=256593.9432
    AA  =N58/G58   <- as written in AA58  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.8552726446
    AB  =IFERROR(Z58/I58,"-")   <- as written in AB58  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.851166878
    AC  =O58/N58   <- as written in AC58  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2202683152
    AD  =P58/N58   <- as written in AD58  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3531348373
    AE  =AD58*(10/13)   <- as written in AE58  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2716421825
    AF  entered values: AF=0.1724  fmt 0%
    AG  =(AC58-AF58)/AF58   <- as written in AG58  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.2776584408
[59] B="Uganda"
    C:D  entered values: C=2017, D=18
    E:P  entered values: E=114715, F=321037, G=591345, H=329927, I=260226, J=259042, K=7749, L=103466, M=3419, N=488633, O=104745, P=171382  fmt #,##0
    Q  =F59/E59   <- as written in Q59  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.798561653
    R  =G59/E59   <- as written in R59  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.154905636
    S  =G59/F59   <- as written in S59  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.841983946
    T  =G59/H59   <- as written in T59  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.792351035
    U  =T59/'AMF PDMs'!C$5   <- as written in U59  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=55.96416019
    V  =I59/H59   <- as written in V59  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.7887381148
    W  =IF(J59="-","-",(SUM(J59:K59)))   <- as written in W59  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=266791
    X  =IFERROR(I59/W59,"-")   <- as written in X59  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9753927231
    Y  =IF(L59="-","-",SUM(L59:M59)/E59)   <- as written in Y59  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.931743887
    Z  =IFERROR(N59*MIN(X59,1),"-")   <- as written in Z59  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=476609.0725
    AA  =N59/G59   <- as written in AA59  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.8263078237
    AB  =IFERROR(Z59/I59,"-")   <- as written in AB59  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.831519804
    AC  =O59/N59   <- as written in AC59  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2143633361
    AD  =P59/N59   <- as written in AD59  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3507376702
    AE  =AD59*(10/13)   <- as written in AE59  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2697982078
    AF  entered values: AF=0.1724  fmt 0%
    AG  =(AC59-AF59)/AF59   <- as written in AG59  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.2434068218
[60] B="Uganda"
    C:D  entered values: C=2017, D=24
    E:P  entered values: E=58763, F=167607, G=313948, H=171141, I=125361, J=125940, K=4063, L=51397, M=1768, N=262492, O=52833, P=84164  fmt #,##0
    Q  =F60/E60   <- as written in Q60  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.852253969
    R  =G60/E60   <- as written in R60  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.342613549
    S  =G60/F60   <- as written in S60  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.873119858
    T  =G60/H60   <- as written in T60  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.834440607
    U  =T60/'AMF PDMs'!C$5   <- as written in U60  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=57.2783601
    V  =I60/H60   <- as written in V60  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.7325012709
    W  =IF(J60="-","-",(SUM(J60:K60)))   <- as written in W60  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=130003
    X  =IFERROR(I60/W60,"-")   <- as written in X60  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9642931317
    Y  =IF(L60="-","-",SUM(L60:M60)/E60)   <- as written in Y60  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.9047359733
    Z  =IFERROR(N60*MIN(X60,1),"-")   <- as written in Z60  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=253119.2327
    AA  =N60/G60   <- as written in AA60  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.8361002459
    AB  =IFERROR(Z60/I60,"-")   <- as written in AB60  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.019122636
    AC  =O60/N60   <- as written in AC60  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2012747055
    AD  =P60/N60   <- as written in AD60  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3206345336
    AE  =AD60*(10/13)   <- as written in AE60  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2466419489
    AF  entered values: AF=0.1724  fmt 0%
    AG  =(AC60-AF60)/AF60   <- as written in AG60  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.1674866909
[61] B="Uganda"
    C:D  entered values: C=2017, D=30
    E:P  entered values: E=100700, F=293420, G=539705, H=289884, I=203241, J=204541, K=7101, L=84320, M=3041, N=390870, O=82729, P=134327  fmt #,##0
    Q  =F61/E61   <- as written in Q61  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.913803376
    R  =G61/E61   <- as written in R61  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.359533267
    S  =G61/F61   <- as written in S61  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.839359962
    T  =G61/H61   <- as written in T61  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.861796443
    U  =T61/'AMF PDMs'!C$5   <- as written in U61  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=58.13251552
    V  =I61/H61   <- as written in V61  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.7011114791
    W  =IF(J61="-","-",(SUM(J61:K61)))   <- as written in W61  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=211642
    X  =IFERROR(I61/W61,"-")   <- as written in X61  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9603056104
    Y  =IF(L61="-","-",SUM(L61:M61)/E61)   <- as written in Y61  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.8675372393
    Z  =IFERROR(N61*MIN(X61,1),"-")   <- as written in Z61  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=375354.6539
    AA  =N61/G61   <- as written in AA61  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.7242289769
    AB  =IFERROR(Z61/I61,"-")   <- as written in AB61  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.846845144
    AC  =O61/N61   <- as written in AC61  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2116534909
    AD  =P61/N61   <- as written in AD61  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3436615755
    AE  =AD61*(10/13)   <- as written in AE61  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.264355058
    AF  entered values: AF=0.1724  fmt 0%
    AG  =(AC61-AF61)/AF61   <- as written in AG61  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.2276884625
[62] B="Uganda"
    C:D  entered values: C=2020, D=9
    E:P  entered values: E=61228, F=161445, G=307995, H=161457, I=115184, J=130606, K=7873, L=50391, M=2388, N=237816, O=57484, P=79098  fmt #,##0
    Q  =F62/E62   <- as written in Q62  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.636783824
    R  =G62/E62   <- as written in R62  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.030296596
    S  =G62/F62   <- as written in S62  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.907739478
    T  =G62/H62   <- as written in T62  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.907597689
    U  =T62/'AMF PDMs'!C$5   <- as written in U62  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=59.56260829
    V  =I62/H62   <- as written in V62  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.7134035688
    W  =IF(J62="-","-",(SUM(J62:K62)))   <- as written in W62  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=138479
    X  =IFERROR(I62/W62,"-")   <- as written in X62  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.8317795478
    Y  =IF(L62="-","-",SUM(L62:M62)/E62)   <- as written in Y62  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.8620075782
    Z  =IFERROR(N62*MIN(X62,1),"-")   <- as written in Z62  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=197810.4849
    AA  =N62/G62   <- as written in AA62  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.7721424049
    AB  =IFERROR(Z62/I62,"-")   <- as written in AB62  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.717343424
    AC  =O62/N62   <- as written in AC62  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2417162849
    AD  =P62/N62   <- as written in AD62  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3326016752
    AE  =AD62*(10/13)   <- as written in AE62  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2558474425
    AF  entered values: AF=0.1724  fmt 0%
    AG  =(AC62-AF62)/AF62   <- as written in AG62  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.4020666175
[63] B="Uganda"
    C:D  entered values: C=2020, D=18
    E:P  entered values: E=62270, F=162291, G=307762, H=158188, I=105461, J=118194, K=6656, L=45157, M=2084, N=219232, O=54119, P=68982  fmt #,##0
    Q  =F63/E63   <- as written in Q63  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.606246989
    R  =G63/E63   <- as written in R63  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=4.942379958
    S  =G63/F63   <- as written in S63  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.896359009
    T  =G63/H63   <- as written in T63  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=1.945545806
    U  =T63/'AMF PDMs'!C$5   <- as written in U63  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=60.7474959
    V  =I63/H63   <- as written in V63  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.666681417
    W  =IF(J63="-","-",(SUM(J63:K63)))   <- as written in W63  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=124850
    X  =IFERROR(I63/W63,"-")   <- as written in X63  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.844701642
    Y  =IF(L63="-","-",SUM(L63:M63)/E63)   <- as written in Y63  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.758647824
    Z  =IFERROR(N63*MIN(X63,1),"-")   <- as written in Z63  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=185185.6304
    AA  =N63/G63   <- as written in AA63  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.7123426544
    AB  =IFERROR(Z63/I63,"-")   <- as written in AB63  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=1.755963156
    AC  =O63/N63   <- as written in AC63  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2468572106
    AD  =P63/N63   <- as written in AD63  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3146529704
    AE  =AD63*(10/13)   <- as written in AE63  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2420407464
    AF  entered values: AF=0.1724  fmt 0%
    AG  =(AC63-AF63)/AF63   <- as written in AG63  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.4318863725
[64] B="Zambia"
    C:D  entered values: C=2018, D=12
    E:P  entered values: E=15260, F=41480, G=82850, H=31228, I=25291, J=26252, K=603, L=12457, M=289, N=56175, O=10243, P=18952  fmt #,##0
    Q  =F64/E64   <- as written in Q64  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.718217562
    R  =G64/E64   <- as written in R64  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.429226737
    S  =G64/F64   <- as written in S64  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.99734812
    T  =G64/H64   <- as written in T64  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.65306776
    U  =T64/'AMF PDMs'!C$5   <- as written in U64  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=82.83907906
    V  =I64/H64   <- as written in V64  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.809882157
    W  =IF(J64="-","-",(SUM(J64:K64)))   <- as written in W64  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=26855
    X  =IFERROR(I64/W64,"-")   <- as written in X64  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9417613107
    Y  =IF(L64="-","-",SUM(L64:M64)/E64)   <- as written in Y64  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.8352555701
    Z  =IFERROR(N64*MIN(X64,1),"-")   <- as written in Z64  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=52903.44163
    AA  =N64/G64   <- as written in AA64  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.678032589
    AB  =IFERROR(Z64/I64,"-")   <- as written in AB64  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.091789239
    AC  =O64/N64   <- as written in AC64  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.182340899
    AD  =P64/N64   <- as written in AD64  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3373742768
    AE  =AD64*(10/13)   <- as written in AE64  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2595186745
    AF  entered values: AF=0.1546  fmt 0%
    AG  =(AC64-AF64)/AF64   <- as written in AG64  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.179436604
[65] B="Zambia"
    C:D  entered values: C=2018, D=18
    E:P  entered values: E=15919, F=45218, G=88657, H=31641, I=18564, J=19214, K=771, L=9977, M=338, N=42732, O=7611, P=13876  fmt #,##0
    Q  =F65/E65   <- as written in Q65  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.840505057
    R  =G65/E65   <- as written in R65  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.569256863
    S  =G65/F65   <- as written in S65  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=1.96065726
    T  =G65/H65   <- as written in T65  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.801965804
    U  =T65/'AMF PDMs'!C$5   <- as written in U65  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=87.48825427
    V  =I65/H65   <- as written in V65  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.5867071205
    W  =IF(J65="-","-",(SUM(J65:K65)))   <- as written in W65  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=19985
    X  =IFERROR(I65/W65,"-")   <- as written in X65  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9288966725
    Y  =IF(L65="-","-",SUM(L65:M65)/E65)   <- as written in Y65  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.6479678372
    Z  =IFERROR(N65*MIN(X65,1),"-")   <- as written in Z65  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=39693.61261
    AA  =N65/G65   <- as written in AA65  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.4819923977
    AB  =IFERROR(Z65/I65,"-")   <- as written in AB65  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.138203653
    AC  =O65/N65   <- as written in AC65  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.1781100814
    AD  =P65/N65   <- as written in AD65  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.3247215202
    AE  =AD65*(10/13)   <- as written in AE65  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.2497857847
    AF  entered values: AF=0.1546  fmt 0%
    AG  =(AC65-AF65)/AF65   <- as written in AG65  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.1520703845
[66] B="Zambia"
    C:D  entered values: C=2018, D=27
    E:P  entered values: E=5938, F=15679, G=31651, H=11352, I=3720, J=3927, K=39, L=2507, M=20, N=9421, O=1892, P=2423  fmt #,##0
    Q  =F66/E66   <- as written in Q66  (pattern 1 of 16 in this row)  fmt 0.0
        values: Q=2.64045133
    R  =G66/E66   <- as written in R66  (pattern 2 of 16 in this row)  fmt 0.0
        values: R=5.330245874
    S  =G66/F66   <- as written in S66  (pattern 3 of 16 in this row)  fmt 0.0
        values: S=2.018687416
    T  =G66/H66   <- as written in T66  (pattern 4 of 16 in this row)  fmt 0.0
        values: T=2.788143058
    U  =T66/'AMF PDMs'!C$5   <- as written in U66  (pattern 5 of 16 in this row)  fmt 0.0
        values: U=87.05665447
    V  =I66/H66   <- as written in V66  (pattern 6 of 16 in this row)  fmt 0%
        values: V=0.3276955603
    W  =IF(J66="-","-",(SUM(J66:K66)))   <- as written in W66  (pattern 7 of 16 in this row)  fmt #,##0
        values: W=3966
    X  =IFERROR(I66/W66,"-")   <- as written in X66  (pattern 8 of 16 in this row)  fmt 0%
        values: X=0.9379727685
    Y  =IF(L66="-","-",SUM(L66:M66)/E66)   <- as written in Y66  (pattern 9 of 16 in this row)  fmt 0%
        values: Y=0.425564163
    Z  =IFERROR(N66*MIN(X66,1),"-")   <- as written in Z66  (pattern 10 of 16 in this row)  fmt #,##0
        values: Z=8836.641452
    AA  =N66/G66   <- as written in AA66  (pattern 11 of 16 in this row)  fmt 0%
        values: AA=0.2976525228
    AB  =IFERROR(Z66/I66,"-")   <- as written in AB66  (pattern 12 of 16 in this row)  fmt 0.0
        values: AB=2.375441251
    AC  =O66/N66   <- as written in AC66  (pattern 13 of 16 in this row)  fmt 0%
        values: AC=0.2008279376
    AD  =P66/N66   <- as written in AD66  (pattern 14 of 16 in this row)  fmt 0%
        values: AD=0.257191381
    AE  =AD66*(10/13)   <- as written in AE66  (pattern 15 of 16 in this row)  fmt 0%
        values: AE=0.1978395238
    AF  entered values: AF=0.1546  fmt 0%
    AG  =(AC66-AF66)/AF66   <- as written in AG66  (pattern 16 of 16 in this row)  fmt 0%
        values: AG=0.2990164139
```
