# Effects WHO Step-by-Step

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Purpose of sheet: to calculate the DALYs per person reached in this intervention. Methods: This used a conversion from PHQ-9 Scores in both the treatment and control groups into to disability weights (see "Conversion" Tab). Results in Final 4 Columns" | F="Country" | G="Population" | H:J="Treatment PHQ-9" | K:M="Control PHQ-9" | N="Treatment vs Control PHQ-9 Scores" | P:Q="Treatment DW" | R:S="Control DW" | U="Expected Years of Effect" | W="DALY per person in Treatment Group" | X="DALY per person in Control" | Z="Net DALY per person reached" | AB="Sample size" | AC="Overall Weight of Study" | AD="Weight due to Sample Size" | AE="Weight due to External Validity" [note] | AG="Net DALYS Effects Per Person (weighted)"
[2] A="Study" | B="Url" | C="Outcome Measure" | D="Follow up (months)" | H="pre" | I="post" | J="Difference" | K="pre" | L="post" | M:N="Difference" | P="Pre" | Q="Post" | R="Pre" | S="Post" | AG="0 months (lower)" | AH="3 months (Lower)" | AI="0 months (Multiple imputation)" | AJ="3 months (Multiple imputation)"
[3] G="Refugees"
    A  ='HLI data on Kaya Guides'!A4   <- as written in A3  (pattern 1 of 22 in this row)
        values: A=Cuijpers et al. 2022a
    B  ='HLI data on Kaya Guides'!H4   <- as written in B3  (pattern 2 of 22 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:E  ='HLI data on Kaya Guides'!B4   <- as written in C3  (pattern 3 of 22 in this row)
        values: C=PHQ-9, D=0, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R4   <- as written in F3  (pattern 4 of 22 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC4   <- as written in H3  (pattern 5 of 22 in this row)  fmt #,##0.00
        values: H=16.3
    I  ='HLI data on Kaya Guides'!BT4   <- as written in I3  (pattern 6 of 22 in this row)  fmt #,##0.00
        values: I=10.76
    J,M  =H3-I3   <- as written in J3  (pattern 7 of 22 in this row)  fmt #,##0.00
        values: J=5.54, M=2.91
    K  ='HLI data on Kaya Guides'!BE4   <- as written in K3  (pattern 8 of 22 in this row)  fmt #,##0.00
        values: K=16.48
    L  ='HLI data on Kaya Guides'!BV4   <- as written in L3  (pattern 9 of 22 in this row)  fmt #,##0.00
        values: L=13.57
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H3,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P3  (pattern 10 of 22 in this row)  fmt 0.00
        values: P=0.449920662, Q=0.2992238851
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K3,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R3  (pattern 11 of 22 in this row)  fmt 0.00
        values: R=0.449920662, S=0.3961870202
    U  =Effects!$F$51   <- as written in U3  (pattern 12 of 22 in this row)
        values: U=1
    W  =(P3-Q3)*U3   <- as written in W3  (pattern 13 of 22 in this row)  fmt 0.00
        values: W=0.1506967769
    X  =(R3-S3)   <- as written in X3  (pattern 14 of 22 in this row)  fmt 0.00
        values: X=0.05373364177
    Z  =(W3-X3)   <- as written in Z3  (pattern 15 of 22 in this row)  fmt 0.000
        values: Z=0.09696313515
    AB  ='HLI data on Kaya Guides'!BA4+'HLI data on Kaya Guides'!BB4   <- as written in AB3  (pattern 16 of 22 in this row)  fmt #,##0
        values: AB=569
    AC  =AD3*0.65+AE3*0.35   <- as written in AC3  (pattern 17 of 22 in this row)  fmt 0.00%
        values: AC=0.2737021531
    AD  =AB3/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD3  (pattern 18 of 22 in this row)  fmt 0.00%
        values: AD=0.3403110048
    AE  entered values: AE=0.15  fmt 0%
    AG  =(Z3*AC3)+(Z15*AC15)+(Z30*AC30)+(Z42*AC42)   <- as written in AG3  (pattern 19 of 22 in this row)  fmt 0.000
        values: AG=0.1068400666
    AH  =Z6*AC6+Z15*AC15+Z27*AC27+Z39*AC39   <- as written in AH3  (pattern 20 of 22 in this row)  fmt 0.000
        values: AH=0.1252543677
    AI  =Z9*AC9+Z24*AC24+Z36*AC36+Z42*AC42   <- as written in AI3  (pattern 21 of 22 in this row)  fmt 0.000
        values: AI=0.131847122
    AJ  =Z12*AC12+Z21*AC21+Z33*AC33+Z39*AC39   <- as written in AJ3  (pattern 22 of 22 in this row)  fmt 0.000
        values: AJ=0.1252543677
    N:O,T,V,Y,AA,AF  EMPTY (no value, no formula)
[4] G="Refugees"
    A  ='HLI data on Kaya Guides'!A5   <- as written in A4  (pattern 1 of 16 in this row)
        values: A=Cuijpers et al. 2022a
    B  ='HLI data on Kaya Guides'!H5   <- as written in B4  (pattern 2 of 16 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:E  ='HLI data on Kaya Guides'!B5   <- as written in C4  (pattern 3 of 16 in this row)
        values: C=WHOQOL-BREF-psychological, D=0, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R5   <- as written in F4  (pattern 4 of 16 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC5   <- as written in H4  (pattern 5 of 16 in this row)  fmt #,##0.00
        values: H=7.64
    I  ='HLI data on Kaya Guides'!BT5   <- as written in I4  (pattern 6 of 16 in this row)  fmt #,##0.00
        values: I=11.43
    J,M  =H4-I4   <- as written in J4  (pattern 7 of 16 in this row)  fmt #,##0.00
        values: J=-3.79, M=-1.24
    K  ='HLI data on Kaya Guides'!BE5   <- as written in K4  (pattern 8 of 16 in this row)  fmt #,##0.00
        values: K=7.44
    L  ='HLI data on Kaya Guides'!BV5   <- as written in L4  (pattern 9 of 16 in this row)  fmt #,##0.00
        values: L=8.68
    U  =Effects!$F$51   <- as written in U4  (pattern 10 of 16 in this row)
        values: U=1
    W  =(P4-Q4)*U4   <- as written in W4  (pattern 11 of 16 in this row)  fmt 0.00
        values: W=0
    X  =(R4-S4)*U4   <- as written in X4  (pattern 12 of 16 in this row)  fmt 0.00
        values: X=0
    Z  =(W4-X4)   <- as written in Z4  (pattern 13 of 16 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA5+'HLI data on Kaya Guides'!BB5   <- as written in AB4  (pattern 14 of 16 in this row)  fmt #,##0
        values: AB=569
    AC  =AD4*0.65+AE4*0.35   <- as written in AC4  (pattern 15 of 16 in this row)  fmt 0.00%
        values: AC=0.2737021531
    AD  =AB4/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD4  (pattern 16 of 16 in this row)  fmt 0.00%
        values: AD=0.3403110048
    AE  entered values: AE=0.15  fmt 0%
    N:T,V,Y,AA  EMPTY (no value, no formula)
[5] G="Refugees"
    A  ='HLI data on Kaya Guides'!A6   <- as written in A5  (pattern 1 of 16 in this row)
        values: A=Cuijpers et al. 2022a
    B  ='HLI data on Kaya Guides'!H6   <- as written in B5  (pattern 2 of 16 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:E  ='HLI data on Kaya Guides'!B6   <- as written in C5  (pattern 3 of 16 in this row)
        values: C=GAD-7, D=0, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R6   <- as written in F5  (pattern 4 of 16 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC6   <- as written in H5  (pattern 5 of 16 in this row)  fmt #,##0.00
        values: H=15.13
    I  ='HLI data on Kaya Guides'!BT6   <- as written in I5  (pattern 6 of 16 in this row)  fmt #,##0.00
        values: I=10.36
    J,M  =H5-I5   <- as written in J5  (pattern 7 of 16 in this row)  fmt #,##0.00
        values: J=4.77, M=2.34
    K  ='HLI data on Kaya Guides'!BE6   <- as written in K5  (pattern 8 of 16 in this row)  fmt #,##0.00
        values: K=15.74
    L  ='HLI data on Kaya Guides'!BV6   <- as written in L5  (pattern 9 of 16 in this row)  fmt #,##0.00
        values: L=13.4
    U  =Effects!$F$51   <- as written in U5  (pattern 10 of 16 in this row)
        values: U=1
    W  =(P5-Q5)*U5   <- as written in W5  (pattern 11 of 16 in this row)  fmt 0.00
        values: W=0
    X  =(R5-S5)*U5   <- as written in X5  (pattern 12 of 16 in this row)  fmt 0.00
        values: X=0
    Z  =(W5-X5)   <- as written in Z5  (pattern 13 of 16 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA6+'HLI data on Kaya Guides'!BB6   <- as written in AB5  (pattern 14 of 16 in this row)  fmt #,##0
        values: AB=569
    AC  =AD5*0.65+AE5*0.35   <- as written in AC5  (pattern 15 of 16 in this row)  fmt 0.00%
        values: AC=0.2737021531
    AD  =AB5/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD5  (pattern 16 of 16 in this row)  fmt 0.00%
        values: AD=0.3403110048
    AE  entered values: AE=0.15  fmt 0%
    N:T,V,Y,AA  EMPTY (no value, no formula)
[6] G="Refugees"
    A  ='HLI data on Kaya Guides'!A7   <- as written in A6  (pattern 1 of 18 in this row)
        values: A=Cuijpers et al. 2022a
    B  ='HLI data on Kaya Guides'!H7   <- as written in B6  (pattern 2 of 18 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:E  ='HLI data on Kaya Guides'!B7   <- as written in C6  (pattern 3 of 18 in this row)
        values: C=PHQ-9, D=3, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R7   <- as written in F6  (pattern 4 of 18 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC7   <- as written in H6  (pattern 5 of 18 in this row)  fmt #,##0.00
        values: H=16.3
    I  ='HLI data on Kaya Guides'!BT7   <- as written in I6  (pattern 6 of 18 in this row)  fmt #,##0.00
        values: I=9.29
    J,M  =H6-I6   <- as written in J6  (pattern 7 of 18 in this row)  fmt #,##0.00
        values: J=7.01, M=3.62
    K  ='HLI data on Kaya Guides'!BE7   <- as written in K6  (pattern 8 of 18 in this row)  fmt #,##0.00
        values: K=16.48
    L  ='HLI data on Kaya Guides'!BV7   <- as written in L6  (pattern 9 of 18 in this row)  fmt #,##0.00
        values: L=12.86
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H6,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P6  (pattern 10 of 18 in this row)  fmt 0.00
        values: P=0.449920662, Q=0.208591855
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K6,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R6  (pattern 11 of 18 in this row)  fmt 0.00
        values: R=0.449920662, S=0.3638659752
    U  =Effects!$F$51   <- as written in U6  (pattern 12 of 18 in this row)
        values: U=1
    W  =(P6-Q6)*U6   <- as written in W6  (pattern 13 of 18 in this row)  fmt 0.00
        values: W=0.241328807
    X  =(R6-S6)*U6   <- as written in X6  (pattern 14 of 18 in this row)  fmt 0.00
        values: X=0.08605468682
    Z  =(W6-X6)   <- as written in Z6  (pattern 15 of 18 in this row)  fmt 0.000
        values: Z=0.1552741202
    AB  ='HLI data on Kaya Guides'!BA7+'HLI data on Kaya Guides'!BB7   <- as written in AB6  (pattern 16 of 18 in this row)  fmt #,##0
        values: AB=569
    AC  =AD6*0.65+AE6*0.35   <- as written in AC6  (pattern 17 of 18 in this row)  fmt 0.00%
        values: AC=0.2737021531
    AD  =AB6/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD6  (pattern 18 of 18 in this row)  fmt 0.00%
        values: AD=0.3403110048
    AE  entered values: AE=0.15  fmt 0%
    N:O,T,V,Y,AA  EMPTY (no value, no formula)
[7] G="Refugees"
    A  ='HLI data on Kaya Guides'!A8   <- as written in A7  (pattern 1 of 16 in this row)
        values: A=Cuijpers et al. 2022a
    B  ='HLI data on Kaya Guides'!H8   <- as written in B7  (pattern 2 of 16 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:E  ='HLI data on Kaya Guides'!B8   <- as written in C7  (pattern 3 of 16 in this row)
        values: C=WHOQOL-BREF-psychological, D=3, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R8   <- as written in F7  (pattern 4 of 16 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC8   <- as written in H7  (pattern 5 of 16 in this row)  fmt #,##0.00
        values: H=7.64
    I  ='HLI data on Kaya Guides'!BT8   <- as written in I7  (pattern 6 of 16 in this row)  fmt #,##0.00
        values: I=12.43
    J,M  =H7-I7   <- as written in J7  (pattern 7 of 16 in this row)  fmt #,##0.00
        values: J=-4.79, M=-1.75
    K  ='HLI data on Kaya Guides'!BE8   <- as written in K7  (pattern 8 of 16 in this row)  fmt #,##0.00
        values: K=7.44
    L  ='HLI data on Kaya Guides'!BV8   <- as written in L7  (pattern 9 of 16 in this row)  fmt #,##0.00
        values: L=9.19
    U  =Effects!$F$51   <- as written in U7  (pattern 10 of 16 in this row)
        values: U=1
    W  =(P7-Q7)*U7   <- as written in W7  (pattern 11 of 16 in this row)  fmt 0.00
        values: W=0
    X  =(R7-S7)*U7   <- as written in X7  (pattern 12 of 16 in this row)  fmt 0.00
        values: X=0
    Z  =(W7-X7)   <- as written in Z7  (pattern 13 of 16 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA8+'HLI data on Kaya Guides'!BB8   <- as written in AB7  (pattern 14 of 16 in this row)  fmt #,##0
        values: AB=569
    AC  =AD7*0.65+AE7*0.35   <- as written in AC7  (pattern 15 of 16 in this row)  fmt 0.00%
        values: AC=0.2737021531
    AD  =AB7/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD7  (pattern 16 of 16 in this row)  fmt 0.00%
        values: AD=0.3403110048
    AE  entered values: AE=0.15  fmt 0%
    N:T,V,Y,AA  EMPTY (no value, no formula)
[8] G="Refugees"
    A  ='HLI data on Kaya Guides'!A9   <- as written in A8  (pattern 1 of 16 in this row)
        values: A=Cuijpers et al. 2022a
    B  ='HLI data on Kaya Guides'!H9   <- as written in B8  (pattern 2 of 16 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:E  ='HLI data on Kaya Guides'!B9   <- as written in C8  (pattern 3 of 16 in this row)
        values: C=GAD-7, D=3, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R9   <- as written in F8  (pattern 4 of 16 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC9   <- as written in H8  (pattern 5 of 16 in this row)  fmt #,##0.00
        values: H=15.13
    I  ='HLI data on Kaya Guides'!BT9   <- as written in I8  (pattern 6 of 16 in this row)  fmt #,##0.00
        values: I=9.83
    J,M  =H8-I8   <- as written in J8  (pattern 7 of 16 in this row)  fmt #,##0.00
        values: J=5.3, M=3.05
    K  ='HLI data on Kaya Guides'!BE9   <- as written in K8  (pattern 8 of 16 in this row)  fmt #,##0.00
        values: K=15.74
    L  ='HLI data on Kaya Guides'!BV9   <- as written in L8  (pattern 9 of 16 in this row)  fmt #,##0.00
        values: L=12.69
    U  =Effects!$F$51   <- as written in U8  (pattern 10 of 16 in this row)
        values: U=1
    W  =(P8-Q8)*U8   <- as written in W8  (pattern 11 of 16 in this row)  fmt 0.00
        values: W=0
    X  =(R8-S8)*U8   <- as written in X8  (pattern 12 of 16 in this row)  fmt 0.00
        values: X=0
    Z  =(W8-X8)   <- as written in Z8  (pattern 13 of 16 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA9+'HLI data on Kaya Guides'!BB9   <- as written in AB8  (pattern 14 of 16 in this row)  fmt #,##0
        values: AB=569
    AC  =AD8*0.65+AE8*0.35   <- as written in AC8  (pattern 15 of 16 in this row)  fmt 0.00%
        values: AC=0.2737021531
    AD  =AB8/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD8  (pattern 16 of 16 in this row)  fmt 0.00%
        values: AD=0.3403110048
    AE  entered values: AE=0.15  fmt 0%
    N:T,V,Y,AA  EMPTY (no value, no formula)
[9] G="Refugees"
    A  ='HLI data on Kaya Guides'!A10   <- as written in A9  (pattern 1 of 23 in this row)
        values: A=Cuijpers et al. 2022a
    B  ='HLI data on Kaya Guides'!H10   <- as written in B9  (pattern 2 of 23 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:E  ='HLI data on Kaya Guides'!B10   <- as written in C9  (pattern 3 of 23 in this row)
        values: C=PHQ-9, D=0, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R10   <- as written in F9  (pattern 4 of 23 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC10   <- as written in H9  (pattern 5 of 23 in this row)  fmt #,##0.00
        values: H=16.3
    I  ='HLI data on Kaya Guides'!BT10   <- as written in I9  (pattern 6 of 23 in this row)  fmt #,##0.00
        values: I=10.76
    J,M  =H9-I9   <- as written in J9  (pattern 7 of 23 in this row)  fmt #,##0.00
        values: J=5.54, M=2.91
    K  ='HLI data on Kaya Guides'!BE10   <- as written in K9  (pattern 8 of 23 in this row)  fmt #,##0.00
        values: K=16.48
    L  ='HLI data on Kaya Guides'!BV10   <- as written in L9  (pattern 9 of 23 in this row)  fmt #,##0.00
        values: L=13.57
    N  =J9-M9   <- as written in N9  (pattern 10 of 23 in this row)  fmt #,##0.00
        values: N=2.63
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H9,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P9  (pattern 11 of 23 in this row)  fmt 0.00
        values: P=0.449920662, Q=0.2992238851
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K9,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R9  (pattern 12 of 23 in this row)  fmt 0.00
        values: R=0.449920662, S=0.3961870202
    U  =Effects!$F$51   <- as written in U9  (pattern 13 of 23 in this row)
        values: U=1
    W  =(P9-Q9)*U9   <- as written in W9  (pattern 14 of 23 in this row)  fmt 0.00
        values: W=0.1506967769
    X  =(R9-S9)*U9   <- as written in X9  (pattern 15 of 23 in this row)  fmt 0.00
        values: X=0.05373364177
    Z  =(W9-X9)   <- as written in Z9  (pattern 16 of 23 in this row)  fmt 0.000
        values: Z=0.09696313515
    AB  ='HLI data on Kaya Guides'!BA10+'HLI data on Kaya Guides'!BB10   <- as written in AB9  (pattern 17 of 23 in this row)  fmt #,##0
        values: AB=569
    AC  =AD9*0.65+AE9*0.35   <- as written in AC9  (pattern 18 of 23 in this row)  fmt 0.00%
        values: AC=0.2737021531
    AD  =AB9/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD9  (pattern 19 of 23 in this row)  fmt 0.00%
        values: AD=0.3403110048
    AE  entered values: AE=0.15  fmt 0%
    AG  =(Z3*AC3)+(Z15*AC15)+(Z30*AC30)+(Z42*AC42)   <- as written in AG9  (pattern 20 of 23 in this row)  fmt 0.000
        values: AG=0.1068400666
    AH  =Z6*AC6+Z15*AC15+Z27*AC27+Z39*AC39   <- as written in AH9  (pattern 21 of 23 in this row)  fmt 0.000
        values: AH=0.1252543677
    AI  =Z9*AC9+Z24*AC24+Z36*AC36+Z42*AC42   <- as written in AI9  (pattern 22 of 23 in this row)  fmt 0.000
        values: AI=0.131847122
    AJ  =Z12*AC12+Z21*AC21+Z33*AC33+Z39*AC39   <- as written in AJ9  (pattern 23 of 23 in this row)  fmt 0.000
        values: AJ=0.1252543677
    O,T,V,Y,AA,AF  EMPTY (no value, no formula)
[10] G="Refugees"
    A  ='HLI data on Kaya Guides'!A11   <- as written in A10  (pattern 1 of 17 in this row)
        values: A=Cuijpers et al. 2022a
    B  ='HLI data on Kaya Guides'!H11   <- as written in B10  (pattern 2 of 17 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:E  ='HLI data on Kaya Guides'!B11   <- as written in C10  (pattern 3 of 17 in this row)
        values: C=WHOQOL-BREF-psychological, D=0, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R11   <- as written in F10  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC11   <- as written in H10  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=7.64
    I  ='HLI data on Kaya Guides'!BT11   <- as written in I10  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=11.43
    J,M  =H10-I10   <- as written in J10  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=-3.79, M=-1.24
    K  ='HLI data on Kaya Guides'!BE11   <- as written in K10  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=7.44
    L  ='HLI data on Kaya Guides'!BV11   <- as written in L10  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=8.68
    N  =J10-M10   <- as written in N10  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=-2.55
    U  =Effects!$F$51   <- as written in U10  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P10-Q10)*U10   <- as written in W10  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R10-S10)*U10   <- as written in X10  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W10-X10)   <- as written in Z10  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA11+'HLI data on Kaya Guides'!BB11   <- as written in AB10  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=569
    AC  =AD10*0.65+AE10*0.35   <- as written in AC10  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.2737021531
    AD  =AB10/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD10  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.3403110048
    AE  entered values: AE=0.15  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[11] G="Refugees"
    A  ='HLI data on Kaya Guides'!A12   <- as written in A11  (pattern 1 of 17 in this row)
        values: A=Cuijpers et al. 2022a
    B  ='HLI data on Kaya Guides'!H12   <- as written in B11  (pattern 2 of 17 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:E  ='HLI data on Kaya Guides'!B12   <- as written in C11  (pattern 3 of 17 in this row)
        values: C=GAD-7, D=0, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R12   <- as written in F11  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC12   <- as written in H11  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=15.13
    I  ='HLI data on Kaya Guides'!BT12   <- as written in I11  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=10.36
    J,M  =H11-I11   <- as written in J11  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=4.77, M=2.34
    K  ='HLI data on Kaya Guides'!BE12   <- as written in K11  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=15.74
    L  ='HLI data on Kaya Guides'!BV12   <- as written in L11  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=13.4
    N  =J11-M11   <- as written in N11  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=2.43
    U  =Effects!$F$51   <- as written in U11  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P11-Q11)*U11   <- as written in W11  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R11-S11)*U11   <- as written in X11  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W11-X11)   <- as written in Z11  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA12+'HLI data on Kaya Guides'!BB12   <- as written in AB11  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=569
    AC  =AD11*0.65+AE11*0.35   <- as written in AC11  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.2737021531
    AD  =AB11/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD11  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.3403110048
    AE  entered values: AE=0.15  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[12] G="Refugees"
    A  ='HLI data on Kaya Guides'!A13   <- as written in A12  (pattern 1 of 19 in this row)
        values: A=Cuijpers et al. 2022a
    B  ='HLI data on Kaya Guides'!H13   <- as written in B12  (pattern 2 of 19 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:E  ='HLI data on Kaya Guides'!B13   <- as written in C12  (pattern 3 of 19 in this row)
        values: C=PHQ-9, D=3, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R13   <- as written in F12  (pattern 4 of 19 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC13   <- as written in H12  (pattern 5 of 19 in this row)  fmt #,##0.00
        values: H=16.3
    I  ='HLI data on Kaya Guides'!BT13   <- as written in I12  (pattern 6 of 19 in this row)  fmt #,##0.00
        values: I=9.29
    J,M  =H12-I12   <- as written in J12  (pattern 7 of 19 in this row)  fmt #,##0.00
        values: J=7.01, M=3.62
    K  ='HLI data on Kaya Guides'!BE13   <- as written in K12  (pattern 8 of 19 in this row)  fmt #,##0.00
        values: K=16.48
    L  ='HLI data on Kaya Guides'!BV13   <- as written in L12  (pattern 9 of 19 in this row)  fmt #,##0.00
        values: L=12.86
    N  =J12-M12   <- as written in N12  (pattern 10 of 19 in this row)  fmt #,##0.00
        values: N=3.39
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H12,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P12  (pattern 11 of 19 in this row)  fmt 0.00
        values: P=0.449920662, Q=0.208591855
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K12,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R12  (pattern 12 of 19 in this row)  fmt 0.00
        values: R=0.449920662, S=0.3638659752
    U  =Effects!$F$51   <- as written in U12  (pattern 13 of 19 in this row)
        values: U=1
    W  =(P12-Q12)*U12   <- as written in W12  (pattern 14 of 19 in this row)  fmt 0.00
        values: W=0.241328807
    X  =(R12-S12)*U12   <- as written in X12  (pattern 15 of 19 in this row)  fmt 0.00
        values: X=0.08605468682
    Z  =(W12-X12)   <- as written in Z12  (pattern 16 of 19 in this row)  fmt 0.000
        values: Z=0.1552741202
    AB  ='HLI data on Kaya Guides'!BA13+'HLI data on Kaya Guides'!BB13   <- as written in AB12  (pattern 17 of 19 in this row)  fmt #,##0
        values: AB=569
    AC  =AD12*0.65+AE12*0.35   <- as written in AC12  (pattern 18 of 19 in this row)  fmt 0.00%
        values: AC=0.2737021531
    AD  =AB12/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD12  (pattern 19 of 19 in this row)  fmt 0.00%
        values: AD=0.3403110048
    AE  entered values: AE=0.15  fmt 0%
    O,T,V,Y,AA  EMPTY (no value, no formula)
[13] G="Refugees"
    A  ='HLI data on Kaya Guides'!A14   <- as written in A13  (pattern 1 of 17 in this row)
        values: A=Cuijpers et al. 2022a
    B  ='HLI data on Kaya Guides'!H14   <- as written in B13  (pattern 2 of 17 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:E  ='HLI data on Kaya Guides'!B14   <- as written in C13  (pattern 3 of 17 in this row)
        values: C=WHOQOL-BREF-psychological, D=3, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R14   <- as written in F13  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC14   <- as written in H13  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=7.64
    I  ='HLI data on Kaya Guides'!BT14   <- as written in I13  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=12.43
    J,M  =H13-I13   <- as written in J13  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=-4.79, M=-1.75
    K  ='HLI data on Kaya Guides'!BE14   <- as written in K13  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=7.44
    L  ='HLI data on Kaya Guides'!BV14   <- as written in L13  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=9.19
    N  =J13-M13   <- as written in N13  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=-3.04
    U  =Effects!$F$51   <- as written in U13  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P13-Q13)*U13   <- as written in W13  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R13-S13)*U13   <- as written in X13  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W13-X13)   <- as written in Z13  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA14+'HLI data on Kaya Guides'!BB14   <- as written in AB13  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=569
    AC  =AD13*0.65+AE13*0.35   <- as written in AC13  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.2737021531
    AD  =AB13/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD13  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.3403110048
    AE  entered values: AE=0.15  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[14] G="Refugees"
    A  ='HLI data on Kaya Guides'!A15   <- as written in A14  (pattern 1 of 17 in this row)
        values: A=Cuijpers et al. 2022a
    B  ='HLI data on Kaya Guides'!H15   <- as written in B14  (pattern 2 of 17 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:E  ='HLI data on Kaya Guides'!B15   <- as written in C14  (pattern 3 of 17 in this row)
        values: C=GAD-7, D=3, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R15   <- as written in F14  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC15   <- as written in H14  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=15.13
    I  ='HLI data on Kaya Guides'!BT15   <- as written in I14  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=9.83
    J,M  =H14-I14   <- as written in J14  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=5.3, M=3.05
    K  ='HLI data on Kaya Guides'!BE15   <- as written in K14  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=15.74
    L  ='HLI data on Kaya Guides'!BV15   <- as written in L14  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=12.69
    N  =J14-M14   <- as written in N14  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=2.25
    U  =Effects!$F$51   <- as written in U14  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P14-Q14)*U14   <- as written in W14  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R14-S14)*U14   <- as written in X14  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W14-X14)   <- as written in Z14  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA15+'HLI data on Kaya Guides'!BB15   <- as written in AB14  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=569
    AC  =AD14*0.65+AE14*0.35   <- as written in AC14  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.2737021531
    AD  =AB14/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD14  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.3403110048
    AE  entered values: AE=0.15  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[15] G="General Population"
    A  ='HLI data on Kaya Guides'!A16   <- as written in A15  (pattern 1 of 19 in this row)
        values: A=Cuijpers et al. 2022b
    B  ='HLI data on Kaya Guides'!H16   <- as written in B15  (pattern 2 of 19 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/35577536…
    C:E  ='HLI data on Kaya Guides'!B16   <- as written in C15  (pattern 3 of 19 in this row)
        values: C=PHQ-9, D=3, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R16   <- as written in F15  (pattern 4 of 19 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC16   <- as written in H15  (pattern 5 of 19 in this row)  fmt #,##0.00
        values: H=16.47
    I  ='HLI data on Kaya Guides'!BT16   <- as written in I15  (pattern 6 of 19 in this row)  fmt #,##0.00
        values: I=9.11
    J,M  =H15-I15   <- as written in J15  (pattern 7 of 19 in this row)  fmt #,##0.00
        values: J=7.36, M=4.2
    K  ='HLI data on Kaya Guides'!BE16   <- as written in K15  (pattern 8 of 19 in this row)  fmt #,##0.00
        values: K=16.29
    L  ='HLI data on Kaya Guides'!BV16   <- as written in L15  (pattern 9 of 19 in this row)  fmt #,##0.00
        values: L=12.09
    N  =J15-M15   <- as written in N15  (pattern 10 of 19 in this row)  fmt #,##0.00
        values: N=3.16
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H15,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P15  (pattern 11 of 19 in this row)  fmt 0.00
        values: P=0.449920662, Q=0.208591855
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K15,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R15  (pattern 12 of 19 in this row)  fmt 0.00
        values: R=0.449920662, S=0.3315449301
    U  =Effects!$F$51   <- as written in U15  (pattern 13 of 19 in this row)
        values: U=1
    W  =(P15-Q15)*U15   <- as written in W15  (pattern 14 of 19 in this row)  fmt 0.00
        values: W=0.241328807
    X  =(R15-S15)*U15   <- as written in X15  (pattern 15 of 19 in this row)  fmt 0.00
        values: X=0.1183757319
    Z  =(W15-X15)   <- as written in Z15  (pattern 16 of 19 in this row)  fmt 0.000
        values: Z=0.1229530751
    AB  ='HLI data on Kaya Guides'!BA16+'HLI data on Kaya Guides'!BB16   <- as written in AB15  (pattern 17 of 19 in this row)  fmt #,##0
        values: AB=680
    AC  =AD15*0.65+AE15*0.35   <- as written in AC15  (pattern 18 of 19 in this row)  fmt 0.00%
        values: AC=0.386854067
    AD  =AB15/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD15  (pattern 19 of 19 in this row)  fmt 0.00%
        values: AD=0.4066985646
    AE  entered values: AE=0.35  fmt 0%
    O,T,V,Y,AA  EMPTY (no value, no formula)
[16] G="Refugees"
    A  ='HLI data on Kaya Guides'!A17   <- as written in A16  (pattern 1 of 17 in this row)
        values: A=Cuijpers et al. 2022b
    B  ='HLI data on Kaya Guides'!H17   <- as written in B16  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/35577536…
    C:E  ='HLI data on Kaya Guides'!B17   <- as written in C16  (pattern 3 of 17 in this row)
        values: C=WHOQOL-BREF-psychological, D=3, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R17   <- as written in F16  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC17   <- as written in H16  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=6.49
    I  ='HLI data on Kaya Guides'!BT17   <- as written in I16  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=11.31
    J,M  =H16-I16   <- as written in J16  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=-4.82, M=-1.8
    K  ='HLI data on Kaya Guides'!BE17   <- as written in K16  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=7.02
    L  ='HLI data on Kaya Guides'!BV17   <- as written in L16  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=8.82
    N  =J16-M16   <- as written in N16  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=-3.02
    U  =Effects!$F$51   <- as written in U16  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P16-Q16)*U16   <- as written in W16  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R16-S16)*U16   <- as written in X16  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W16-X16)   <- as written in Z16  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA17+'HLI data on Kaya Guides'!BB17   <- as written in AB16  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=680
    AC  =AD16*0.65+AE16*0.35   <- as written in AC16  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.386854067
    AD  =AB16/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD16  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.4066985646
    AE  entered values: AE=0.35  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[17] G="Refugees"
    A  ='HLI data on Kaya Guides'!A18   <- as written in A17  (pattern 1 of 17 in this row)
        values: A=Cuijpers et al. 2022b
    B  ='HLI data on Kaya Guides'!H18   <- as written in B17  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/35577536…
    C:E  ='HLI data on Kaya Guides'!B18   <- as written in C17  (pattern 3 of 17 in this row)
        values: C=GAD-7, D=3, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R18   <- as written in F17  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC18   <- as written in H17  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=15.92
    I  ='HLI data on Kaya Guides'!BT18   <- as written in I17  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=9.99
    J,M  =H17-I17   <- as written in J17  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=5.93, M=3.03
    K  ='HLI data on Kaya Guides'!BE18   <- as written in K17  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=15.92
    L  ='HLI data on Kaya Guides'!BV18   <- as written in L17  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=12.89
    N  =J17-M17   <- as written in N17  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=2.9
    U  =Effects!$F$51   <- as written in U17  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P17-Q17)*U17   <- as written in W17  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R17-S17)*U17   <- as written in X17  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W17-X17)   <- as written in Z17  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA18+'HLI data on Kaya Guides'!BB18   <- as written in AB17  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=680
    AC  =AD17*0.65+AE17*0.35   <- as written in AC17  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.386854067
    AD  =AB17/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD17  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.4066985646
    AE  entered values: AE=0.35  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[18] G="General Population"
    A  ='HLI data on Kaya Guides'!A19   <- as written in A18  (pattern 1 of 19 in this row)
        values: A=Cuijpers et al. 2022b
    B  ='HLI data on Kaya Guides'!H19   <- as written in B18  (pattern 2 of 19 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/35577536…
    C:E  ='HLI data on Kaya Guides'!B19   <- as written in C18  (pattern 3 of 19 in this row)
        values: C=PHQ-9, D=0, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R19   <- as written in F18  (pattern 4 of 19 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC19   <- as written in H18  (pattern 5 of 19 in this row)  fmt #,##0.00
        values: H=16.47
    I  ='HLI data on Kaya Guides'!BT19   <- as written in I18  (pattern 6 of 19 in this row)  fmt #,##0.00
        values: I=9.34
    J,M  =H18-I18   <- as written in J18  (pattern 7 of 19 in this row)  fmt #,##0.00
        values: J=7.13, M=2.72
    K  ='HLI data on Kaya Guides'!BE19   <- as written in K18  (pattern 8 of 19 in this row)  fmt #,##0.00
        values: K=16.29
    L  ='HLI data on Kaya Guides'!BV19   <- as written in L18  (pattern 9 of 19 in this row)  fmt #,##0.00
        values: L=13.57
    N  =J18-M18   <- as written in N18  (pattern 10 of 19 in this row)  fmt #,##0.00
        values: N=4.41
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H18,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P18  (pattern 11 of 19 in this row)  fmt 0.00
        values: P=0.449920662, Q=0.208591855
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K18,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R18  (pattern 12 of 19 in this row)  fmt 0.00
        values: R=0.449920662, S=0.3961870202
    U  =Effects!$F$51   <- as written in U18  (pattern 13 of 19 in this row)
        values: U=1
    W  =(P18-Q18)*U18   <- as written in W18  (pattern 14 of 19 in this row)  fmt 0.00
        values: W=0.241328807
    X  =(R18-S18)*U18   <- as written in X18  (pattern 15 of 19 in this row)  fmt 0.00
        values: X=0.05373364177
    Z  =(W18-X18)   <- as written in Z18  (pattern 16 of 19 in this row)  fmt 0.000
        values: Z=0.1875951652
    AB  ='HLI data on Kaya Guides'!BA19+'HLI data on Kaya Guides'!BB19   <- as written in AB18  (pattern 17 of 19 in this row)  fmt #,##0
        values: AB=680
    AC  =AD18*0.65+AE18*0.35   <- as written in AC18  (pattern 18 of 19 in this row)  fmt 0.00%
        values: AC=0.386854067
    AD  =AB18/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD18  (pattern 19 of 19 in this row)  fmt 0.00%
        values: AD=0.4066985646
    AE  entered values: AE=0.35  fmt 0%
    O,T,V,Y,AA  EMPTY (no value, no formula)
[19] G="Refugees"
    A  ='HLI data on Kaya Guides'!A20   <- as written in A19  (pattern 1 of 17 in this row)
        values: A=Cuijpers et al. 2022b
    B  ='HLI data on Kaya Guides'!H20   <- as written in B19  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/35577536…
    C:E  ='HLI data on Kaya Guides'!B20   <- as written in C19  (pattern 3 of 17 in this row)
        values: C=WHOQOL-BREF-psychological, D=0, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R20   <- as written in F19  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC20   <- as written in H19  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=6.49
    I  ='HLI data on Kaya Guides'!BT20   <- as written in I19  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=10.42
    J,M  =H19-I19   <- as written in J19  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=-3.93, M=-1.48
    K  ='HLI data on Kaya Guides'!BE20   <- as written in K19  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=7.02
    L  ='HLI data on Kaya Guides'!BV20   <- as written in L19  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=8.5
    N  =J19-M19   <- as written in N19  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=-2.45
    U  =Effects!$F$51   <- as written in U19  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P19-Q19)*U19   <- as written in W19  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R19-S19)*U19   <- as written in X19  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W19-X19)   <- as written in Z19  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA20+'HLI data on Kaya Guides'!BB20   <- as written in AB19  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=680
    AC  =AD19*0.65+AE19*0.35   <- as written in AC19  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.386854067
    AD  =AB19/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD19  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.4066985646
    AE  entered values: AE=0.35  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[20] G="Refugees"
    A  ='HLI data on Kaya Guides'!A21   <- as written in A20  (pattern 1 of 17 in this row)
        values: A=Cuijpers et al. 2022b
    B  ='HLI data on Kaya Guides'!H21   <- as written in B20  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/35577536…
    C:E  ='HLI data on Kaya Guides'!B21   <- as written in C20  (pattern 3 of 17 in this row)
        values: C=GAD-7, D=0, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R21   <- as written in F20  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC21   <- as written in H20  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=15.92
    I  ='HLI data on Kaya Guides'!BT21   <- as written in I20  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=10.08
    J,M  =H20-I20   <- as written in J20  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=5.84, M=1.62
    K  ='HLI data on Kaya Guides'!BE21   <- as written in K20  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=15.92
    L  ='HLI data on Kaya Guides'!BV21   <- as written in L20  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=14.3
    N  =J20-M20   <- as written in N20  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=4.22
    U  =Effects!$F$51   <- as written in U20  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P20-Q20)*U20   <- as written in W20  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R20-S20)*U20   <- as written in X20  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W20-X20)   <- as written in Z20  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA21+'HLI data on Kaya Guides'!BB21   <- as written in AB20  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=680
    AC  =AD20*0.65+AE20*0.35   <- as written in AC20  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.386854067
    AD  =AB20/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD20  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.4066985646
    AE  entered values: AE=0.35  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[21] G="General Population"
    A  ='HLI data on Kaya Guides'!A22   <- as written in A21  (pattern 1 of 19 in this row)
        values: A=Cuijpers et al. 2022b
    B  ='HLI data on Kaya Guides'!H22   <- as written in B21  (pattern 2 of 19 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/35577536…
    C:E  ='HLI data on Kaya Guides'!B22   <- as written in C21  (pattern 3 of 19 in this row)
        values: C=PHQ-9, D=3, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R22   <- as written in F21  (pattern 4 of 19 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC22   <- as written in H21  (pattern 5 of 19 in this row)  fmt #,##0.00
        values: H=16.47
    I  ='HLI data on Kaya Guides'!BT22   <- as written in I21  (pattern 6 of 19 in this row)  fmt #,##0.00
        values: I=9.11
    J,M  =H21-I21   <- as written in J21  (pattern 7 of 19 in this row)  fmt #,##0.00
        values: J=7.36, M=4.2
    K  ='HLI data on Kaya Guides'!BE22   <- as written in K21  (pattern 8 of 19 in this row)  fmt #,##0.00
        values: K=16.29
    L  ='HLI data on Kaya Guides'!BV22   <- as written in L21  (pattern 9 of 19 in this row)  fmt #,##0.00
        values: L=12.09
    N  =J21-M21   <- as written in N21  (pattern 10 of 19 in this row)  fmt #,##0.00
        values: N=3.16
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H21,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P21  (pattern 11 of 19 in this row)  fmt 0.00
        values: P=0.449920662, Q=0.208591855
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K21,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R21  (pattern 12 of 19 in this row)  fmt 0.00
        values: R=0.449920662, S=0.3315449301
    U  =Effects!$F$51   <- as written in U21  (pattern 13 of 19 in this row)
        values: U=1
    W  =(P21-Q21)*U21   <- as written in W21  (pattern 14 of 19 in this row)  fmt 0.00
        values: W=0.241328807
    X  =(R21-S21)*U21   <- as written in X21  (pattern 15 of 19 in this row)  fmt 0.00
        values: X=0.1183757319
    Z  =(W21-X21)   <- as written in Z21  (pattern 16 of 19 in this row)  fmt 0.000
        values: Z=0.1229530751
    AB  ='HLI data on Kaya Guides'!BA22+'HLI data on Kaya Guides'!BB22   <- as written in AB21  (pattern 17 of 19 in this row)  fmt #,##0
        values: AB=680
    AC  =AD21*0.65+AE21*0.35   <- as written in AC21  (pattern 18 of 19 in this row)  fmt 0.00%
        values: AC=0.386854067
    AD  =AB21/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD21  (pattern 19 of 19 in this row)  fmt 0.00%
        values: AD=0.4066985646
    AE  entered values: AE=0.35  fmt 0%
    O,T,V,Y,AA  EMPTY (no value, no formula)
[22] G="Refugees"
    A  ='HLI data on Kaya Guides'!A23   <- as written in A22  (pattern 1 of 17 in this row)
        values: A=Cuijpers et al. 2022b
    B  ='HLI data on Kaya Guides'!H23   <- as written in B22  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/35577536…
    C:E  ='HLI data on Kaya Guides'!B23   <- as written in C22  (pattern 3 of 17 in this row)
        values: C=WHOQOL-BREF-psychological, D=3, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R23   <- as written in F22  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC23   <- as written in H22  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=6.49
    I  ='HLI data on Kaya Guides'!BT23   <- as written in I22  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=11.31
    J,M  =H22-I22   <- as written in J22  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=-4.82, M=-1.8
    K  ='HLI data on Kaya Guides'!BE23   <- as written in K22  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=7.02
    L  ='HLI data on Kaya Guides'!BV23   <- as written in L22  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=8.82
    N  =J22-M22   <- as written in N22  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=-3.02
    U  =Effects!$F$51   <- as written in U22  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P22-Q22)*U22   <- as written in W22  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R22-S22)*U22   <- as written in X22  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W22-X22)   <- as written in Z22  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA23+'HLI data on Kaya Guides'!BB23   <- as written in AB22  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=680
    AC  =AD22*0.65+AE22*0.35   <- as written in AC22  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.386854067
    AD  =AB22/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD22  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.4066985646
    AE  entered values: AE=0.35  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[23] G="Refugees"
    A  ='HLI data on Kaya Guides'!A24   <- as written in A23  (pattern 1 of 17 in this row)
        values: A=Cuijpers et al. 2022b
    B  ='HLI data on Kaya Guides'!H24   <- as written in B23  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/35577536…
    C:E  ='HLI data on Kaya Guides'!B24   <- as written in C23  (pattern 3 of 17 in this row)
        values: C=GAD-7, D=3, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R24   <- as written in F23  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC24   <- as written in H23  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=15.92
    I  ='HLI data on Kaya Guides'!BT24   <- as written in I23  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=9.99
    J,M  =H23-I23   <- as written in J23  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=5.93, M=3.03
    K  ='HLI data on Kaya Guides'!BE24   <- as written in K23  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=15.92
    L  ='HLI data on Kaya Guides'!BV24   <- as written in L23  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=12.89
    N  =J23-M23   <- as written in N23  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=2.9
    U  =Effects!$F$51   <- as written in U23  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P23-Q23)*U23   <- as written in W23  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R23-S23)*U23   <- as written in X23  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W23-X23)   <- as written in Z23  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA24+'HLI data on Kaya Guides'!BB24   <- as written in AB23  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=680
    AC  =AD23*0.65+AE23*0.35   <- as written in AC23  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.386854067
    AD  =AB23/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD23  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.4066985646
    AE  entered values: AE=0.35  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[24] G="General Population"
    A  ='HLI data on Kaya Guides'!A25   <- as written in A24  (pattern 1 of 19 in this row)
        values: A=Cuijpers et al. 2022b
    B  ='HLI data on Kaya Guides'!H25   <- as written in B24  (pattern 2 of 19 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/35577536…
    C:E  ='HLI data on Kaya Guides'!B25   <- as written in C24  (pattern 3 of 19 in this row)
        values: C=PHQ-9, D=0, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R25   <- as written in F24  (pattern 4 of 19 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC25   <- as written in H24  (pattern 5 of 19 in this row)  fmt #,##0.00
        values: H=16.47
    I  ='HLI data on Kaya Guides'!BT25   <- as written in I24  (pattern 6 of 19 in this row)  fmt #,##0.00
        values: I=9.34
    J,M  =H24-I24   <- as written in J24  (pattern 7 of 19 in this row)  fmt #,##0.00
        values: J=7.13, M=2.72
    K  ='HLI data on Kaya Guides'!BE25   <- as written in K24  (pattern 8 of 19 in this row)  fmt #,##0.00
        values: K=16.29
    L  ='HLI data on Kaya Guides'!BV25   <- as written in L24  (pattern 9 of 19 in this row)  fmt #,##0.00
        values: L=13.57
    N  =J24-M24   <- as written in N24  (pattern 10 of 19 in this row)  fmt #,##0.00
        values: N=4.41
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H24,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P24  (pattern 11 of 19 in this row)  fmt 0.00
        values: P=0.449920662, Q=0.208591855
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K24,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R24  (pattern 12 of 19 in this row)  fmt 0.00
        values: R=0.449920662, S=0.3961870202
    U  =Effects!$F$51   <- as written in U24  (pattern 13 of 19 in this row)
        values: U=1
    W  =(P24-Q24)*U24   <- as written in W24  (pattern 14 of 19 in this row)  fmt 0.00
        values: W=0.241328807
    X  =(R24-S24)*U24   <- as written in X24  (pattern 15 of 19 in this row)  fmt 0.00
        values: X=0.05373364177
    Z  =(W24-X24)   <- as written in Z24  (pattern 16 of 19 in this row)  fmt 0.000
        values: Z=0.1875951652
    AB  ='HLI data on Kaya Guides'!BA25+'HLI data on Kaya Guides'!BB25   <- as written in AB24  (pattern 17 of 19 in this row)  fmt #,##0
        values: AB=680
    AC  =AD24*0.65+AE24*0.35   <- as written in AC24  (pattern 18 of 19 in this row)  fmt 0.00%
        values: AC=0.386854067
    AD  =AB24/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD24  (pattern 19 of 19 in this row)  fmt 0.00%
        values: AD=0.4066985646
    AE  entered values: AE=0.35  fmt 0%
    O,T,V,Y,AA  EMPTY (no value, no formula)
[25] G="Refugees"
    A  ='HLI data on Kaya Guides'!A26   <- as written in A25  (pattern 1 of 17 in this row)
        values: A=Cuijpers et al. 2022b
    B  ='HLI data on Kaya Guides'!H26   <- as written in B25  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/35577536…
    C:E  ='HLI data on Kaya Guides'!B26   <- as written in C25  (pattern 3 of 17 in this row)
        values: C=WHOQOL-BREF-psychological, D=0, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R26   <- as written in F25  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC26   <- as written in H25  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=6.49
    I  ='HLI data on Kaya Guides'!BT26   <- as written in I25  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=10.42
    J,M  =H25-I25   <- as written in J25  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=-3.93, M=-1.48
    K  ='HLI data on Kaya Guides'!BE26   <- as written in K25  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=7.02
    L  ='HLI data on Kaya Guides'!BV26   <- as written in L25  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=8.5
    N  =J25-M25   <- as written in N25  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=-2.45
    U  =Effects!$F$51   <- as written in U25  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P25-Q25)*U25   <- as written in W25  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R25-S25)*U25   <- as written in X25  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W25-X25)   <- as written in Z25  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA26+'HLI data on Kaya Guides'!BB26   <- as written in AB25  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=680
    AC  =AD25*0.65+AE25*0.35   <- as written in AC25  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.386854067
    AD  =AB25/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD25  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.4066985646
    AE  entered values: AE=0.35  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[26] G="Refugees"
    A  ='HLI data on Kaya Guides'!A27   <- as written in A26  (pattern 1 of 17 in this row)
        values: A=Cuijpers et al. 2022b
    B  ='HLI data on Kaya Guides'!H27   <- as written in B26  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/35577536…
    C:E  ='HLI data on Kaya Guides'!B27   <- as written in C26  (pattern 3 of 17 in this row)
        values: C=GAD-7, D=0, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R27   <- as written in F26  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC27   <- as written in H26  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=15.92
    I  ='HLI data on Kaya Guides'!BT27   <- as written in I26  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=10.08
    J,M  =H26-I26   <- as written in J26  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=5.84, M=1.62
    K  ='HLI data on Kaya Guides'!BE27   <- as written in K26  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=15.92
    L  ='HLI data on Kaya Guides'!BV27   <- as written in L26  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=14.3
    N  =J26-M26   <- as written in N26  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=4.22
    U  =Effects!$F$51   <- as written in U26  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P26-Q26)*U26   <- as written in W26  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R26-S26)*U26   <- as written in X26  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W26-X26)   <- as written in Z26  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA27+'HLI data on Kaya Guides'!BB27   <- as written in AB26  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=680
    AC  =AD26*0.65+AE26*0.35   <- as written in AC26  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.386854067
    AD  =AB26/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD26  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.4066985646
    AE  entered values: AE=0.35  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[27] G="Refugees"
    A  ='HLI data on Kaya Guides'!A28   <- as written in A27  (pattern 1 of 19 in this row)
        values: A=Heim et al. 2021
    B  ='HLI data on Kaya Guides'!H28   <- as written in B27  (pattern 2 of 19 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    C:E  ='HLI data on Kaya Guides'!B28   <- as written in C27  (pattern 3 of 19 in this row)
        values: C=PHQ-9, D=3, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R28   <- as written in F27  (pattern 4 of 19 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC28   <- as written in H27  (pattern 5 of 19 in this row)  fmt #,##0.00
        values: H=16.52
    I  ='HLI data on Kaya Guides'!BT28   <- as written in I27  (pattern 6 of 19 in this row)  fmt #,##0.00
        values: I=8.33
    J,M  =H27-I27   <- as written in J27  (pattern 7 of 19 in this row)  fmt #,##0.00
        values: J=8.19, M=4.1
    K  ='HLI data on Kaya Guides'!BE28   <- as written in K27  (pattern 8 of 19 in this row)  fmt #,##0.00
        values: K=17.18
    L  ='HLI data on Kaya Guides'!BV28   <- as written in L27  (pattern 9 of 19 in this row)  fmt #,##0.00
        values: L=13.08
    N  =J27-M27   <- as written in N27  (pattern 10 of 19 in this row)  fmt #,##0.00
        values: N=4.09
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H27,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P27  (pattern 11 of 19 in this row)  fmt 0.00
        values: P=0.5036543037, Q=0.1770137373
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K27,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R27  (pattern 12 of 19 in this row)  fmt 0.00
        values: R=0.5036543037, S=0.3638659752
    U  =Effects!$F$51   <- as written in U27  (pattern 13 of 19 in this row)
        values: U=1
    W  =(P27-Q27)*U27   <- as written in W27  (pattern 14 of 19 in this row)  fmt 0.00
        values: W=0.3266405665
    X  =(R27-S27)*U27   <- as written in X27  (pattern 15 of 19 in this row)  fmt 0.00
        values: X=0.1397883286
    Z  =(W27-X27)   <- as written in Z27  (pattern 16 of 19 in this row)  fmt 0.000
        values: Z=0.1868522379
    AB  ='HLI data on Kaya Guides'!BA28+'HLI data on Kaya Guides'!BB28   <- as written in AB27  (pattern 17 of 19 in this row)  fmt #,##0
        values: AB=138
    AC  =AD27*0.65+AE27*0.35   <- as written in AC27  (pattern 18 of 19 in this row)  fmt 0.00%
        values: AC=0.1761483254
    AD  =AB27/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD27  (pattern 19 of 19 in this row)  fmt 0.00%
        values: AD=0.08253588517
    AE  entered values: AE=0.35  fmt 0%
    O,T,V,Y,AA  EMPTY (no value, no formula)
[28] G="Refugees"
    A  ='HLI data on Kaya Guides'!A29   <- as written in A28  (pattern 1 of 17 in this row)
        values: A=Heim et al. 2021
    B  ='HLI data on Kaya Guides'!H29   <- as written in B28  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    C:E  ='HLI data on Kaya Guides'!B29   <- as written in C28  (pattern 3 of 17 in this row)
        values: C=WHOQOL-BREF-psychological, D=3, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R29   <- as written in F28  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC29   <- as written in H28  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=5.79
    I  ='HLI data on Kaya Guides'!BT29   <- as written in I28  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=11.53
    J,M  =H28-I28   <- as written in J28  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=-5.74, M=-1.21
    K  ='HLI data on Kaya Guides'!BE29   <- as written in K28  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=6.37
    L  ='HLI data on Kaya Guides'!BV29   <- as written in L28  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=7.58
    N  =J28-M28   <- as written in N28  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=-4.53
    U  =Effects!$F$51   <- as written in U28  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P28-Q28)*U28   <- as written in W28  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R28-S28)*U28   <- as written in X28  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W28-X28)   <- as written in Z28  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA29+'HLI data on Kaya Guides'!BB29   <- as written in AB28  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=138
    AC  =AD28*0.65+AE28*0.35   <- as written in AC28  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.1761483254
    AD  =AB28/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD28  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.08253588517
    AE  entered values: AE=0.35  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[29] G="Refugees"
    A  ='HLI data on Kaya Guides'!A30   <- as written in A29  (pattern 1 of 17 in this row)
        values: A=Heim et al. 2021
    B  ='HLI data on Kaya Guides'!H30   <- as written in B29  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    C:E  ='HLI data on Kaya Guides'!B30   <- as written in C29  (pattern 3 of 17 in this row)
        values: C=GAD-7, D=3, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R30   <- as written in F29  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC30   <- as written in H29  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=14.99
    I  ='HLI data on Kaya Guides'!BT30   <- as written in I29  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=8.32
    J,M  =H29-I29   <- as written in J29  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=6.67, M=2.12
    K  ='HLI data on Kaya Guides'!BE30   <- as written in K29  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=14.04
    L  ='HLI data on Kaya Guides'!BV30   <- as written in L29  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=11.92
    N  =J29-M29   <- as written in N29  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=4.55
    U  =Effects!$F$51   <- as written in U29  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P29-Q29)*U29   <- as written in W29  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R29-S29)*U29   <- as written in X29  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W29-X29)   <- as written in Z29  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA30+'HLI data on Kaya Guides'!BB30   <- as written in AB29  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=138
    AC  =AD29*0.65+AE29*0.35   <- as written in AC29  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.1761483254
    AD  =AB29/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD29  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.08253588517
    AE  entered values: AE=0.35  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[30] G="Refugees"
    A  ='HLI data on Kaya Guides'!A31   <- as written in A30  (pattern 1 of 19 in this row)
        values: A=Heim et al. 2021
    B  ='HLI data on Kaya Guides'!H31   <- as written in B30  (pattern 2 of 19 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    C:E  ='HLI data on Kaya Guides'!B31   <- as written in C30  (pattern 3 of 19 in this row)
        values: C=PHQ-9, D=0, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R31   <- as written in F30  (pattern 4 of 19 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC31   <- as written in H30  (pattern 5 of 19 in this row)  fmt #,##0.00
        values: H=16.52
    I  ='HLI data on Kaya Guides'!BT31   <- as written in I30  (pattern 6 of 19 in this row)  fmt #,##0.00
        values: I=7.56
    J,M  =H30-I30   <- as written in J30  (pattern 7 of 19 in this row)  fmt #,##0.00
        values: J=8.96, M=5.43
    K  ='HLI data on Kaya Guides'!BE31   <- as written in K30  (pattern 8 of 19 in this row)  fmt #,##0.00
        values: K=17.18
    L  ='HLI data on Kaya Guides'!BV31   <- as written in L30  (pattern 9 of 19 in this row)  fmt #,##0.00
        values: L=11.75
    N  =J30-M30   <- as written in N30  (pattern 10 of 19 in this row)  fmt #,##0.00
        values: N=3.53
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H30,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P30  (pattern 11 of 19 in this row)  fmt 0.00
        values: P=0.5036543037, Q=0.1770137373
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K30,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R30  (pattern 12 of 19 in this row)  fmt 0.00
        values: R=0.5036543037, S=0.3315449301
    U  =Effects!$F$51   <- as written in U30  (pattern 13 of 19 in this row)
        values: U=1
    W  =(P30-Q30)*U30   <- as written in W30  (pattern 14 of 19 in this row)  fmt 0.00
        values: W=0.3266405665
    X  =(R30-S30)*U30   <- as written in X30  (pattern 15 of 19 in this row)  fmt 0.00
        values: X=0.1721093736
    Z  =(W30-X30)   <- as written in Z30  (pattern 16 of 19 in this row)  fmt 0.000
        values: Z=0.1545311928
    AB  ='HLI data on Kaya Guides'!BA31+'HLI data on Kaya Guides'!BB31   <- as written in AB30  (pattern 17 of 19 in this row)  fmt #,##0
        values: AB=138
    AC  =AD30*0.65+AE30*0.35   <- as written in AC30  (pattern 18 of 19 in this row)  fmt 0.00%
        values: AC=0.1761483254
    AD  =AB30/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD30  (pattern 19 of 19 in this row)  fmt 0.00%
        values: AD=0.08253588517
    AE  entered values: AE=0.35  fmt 0%
    O,T,V,Y,AA  EMPTY (no value, no formula)
[31] G="Refugees"
    A  ='HLI data on Kaya Guides'!A32   <- as written in A31  (pattern 1 of 17 in this row)
        values: A=Heim et al. 2021
    B  ='HLI data on Kaya Guides'!H32   <- as written in B31  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    C:E  ='HLI data on Kaya Guides'!B32   <- as written in C31  (pattern 3 of 17 in this row)
        values: C=WHOQOL-BREF-psychological, D=0, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R32   <- as written in F31  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC32   <- as written in H31  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=5.79
    I  ='HLI data on Kaya Guides'!BT32   <- as written in I31  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=26.26
    J,M  =H31-I31   <- as written in J31  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=-20.47, M=-21.58
    K  ='HLI data on Kaya Guides'!BE32   <- as written in K31  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=6.37
    L  ='HLI data on Kaya Guides'!BV32   <- as written in L31  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=27.95
    N  =J31-M31   <- as written in N31  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=1.11
    U  =Effects!$F$51   <- as written in U31  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P31-Q31)*U31   <- as written in W31  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R31-S31)*U31   <- as written in X31  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W31-X31)   <- as written in Z31  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA32+'HLI data on Kaya Guides'!BB32   <- as written in AB31  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=138
    AC  =AD31*0.65+AE31*0.35   <- as written in AC31  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.1761483254
    AD  =AB31/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD31  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.08253588517
    AE  entered values: AE=0.35  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[32] G="Refugees"
    A  ='HLI data on Kaya Guides'!A33   <- as written in A32  (pattern 1 of 17 in this row)
        values: A=Heim et al. 2021
    B  ='HLI data on Kaya Guides'!H33   <- as written in B32  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    C:E  ='HLI data on Kaya Guides'!B33   <- as written in C32  (pattern 3 of 17 in this row)
        values: C=GAD-7, D=0, E=Lower lee bound
    F  ='HLI data on Kaya Guides'!R33   <- as written in F32  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC33   <- as written in H32  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=14.99
    I  ='HLI data on Kaya Guides'!BT33   <- as written in I32  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=8.13
    J,M  =H32-I32   <- as written in J32  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=6.86, M=2.87
    K  ='HLI data on Kaya Guides'!BE33   <- as written in K32  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=14.04
    L  ='HLI data on Kaya Guides'!BV33   <- as written in L32  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=11.17
    N  =J32-M32   <- as written in N32  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=3.99
    U  =Effects!$F$51   <- as written in U32  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P32-Q32)*U32   <- as written in W32  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R32-S32)*U32   <- as written in X32  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W32-X32)   <- as written in Z32  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA33+'HLI data on Kaya Guides'!BB33   <- as written in AB32  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=138
    AC  =AD32*0.65+AE32*0.35   <- as written in AC32  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.1761483254
    AD  =AB32/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD32  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.08253588517
    AE  entered values: AE=0.35  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[33] G="Refugees"
    A  ='HLI data on Kaya Guides'!A34   <- as written in A33  (pattern 1 of 19 in this row)
        values: A=Heim et al. 2021
    B  ='HLI data on Kaya Guides'!H34   <- as written in B33  (pattern 2 of 19 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    C:E  ='HLI data on Kaya Guides'!B34   <- as written in C33  (pattern 3 of 19 in this row)
        values: C=PHQ-9, D=3, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R34   <- as written in F33  (pattern 4 of 19 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC34   <- as written in H33  (pattern 5 of 19 in this row)  fmt #,##0.00
        values: H=16.52
    I  ='HLI data on Kaya Guides'!BT34   <- as written in I33  (pattern 6 of 19 in this row)  fmt #,##0.00
        values: I=8.33
    J,M  =H33-I33   <- as written in J33  (pattern 7 of 19 in this row)  fmt #,##0.00
        values: J=8.19, M=4.1
    K  ='HLI data on Kaya Guides'!BE34   <- as written in K33  (pattern 8 of 19 in this row)  fmt #,##0.00
        values: K=17.18
    L  ='HLI data on Kaya Guides'!BV34   <- as written in L33  (pattern 9 of 19 in this row)  fmt #,##0.00
        values: L=13.08
    N  =J33-M33   <- as written in N33  (pattern 10 of 19 in this row)  fmt #,##0.00
        values: N=4.09
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H33,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P33  (pattern 11 of 19 in this row)  fmt 0.00
        values: P=0.5036543037, Q=0.1770137373
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K33,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R33  (pattern 12 of 19 in this row)  fmt 0.00
        values: R=0.5036543037, S=0.3638659752
    U  =Effects!$F$51   <- as written in U33  (pattern 13 of 19 in this row)
        values: U=1
    W  =(P33-Q33)*U33   <- as written in W33  (pattern 14 of 19 in this row)  fmt 0.00
        values: W=0.3266405665
    X  =(R33-S33)*U33   <- as written in X33  (pattern 15 of 19 in this row)  fmt 0.00
        values: X=0.1397883286
    Z  =(W33-X33)   <- as written in Z33  (pattern 16 of 19 in this row)  fmt 0.000
        values: Z=0.1868522379
    AB  ='HLI data on Kaya Guides'!BA34+'HLI data on Kaya Guides'!BB34   <- as written in AB33  (pattern 17 of 19 in this row)  fmt #,##0
        values: AB=138
    AC  =AD33*0.65+AE33*0.35   <- as written in AC33  (pattern 18 of 19 in this row)  fmt 0.00%
        values: AC=0.1761483254
    AD  =AB33/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD33  (pattern 19 of 19 in this row)  fmt 0.00%
        values: AD=0.08253588517
    AE  entered values: AE=0.35  fmt 0%
    O,T,V,Y,AA  EMPTY (no value, no formula)
[34] G="Refugees"
    A  ='HLI data on Kaya Guides'!A35   <- as written in A34  (pattern 1 of 17 in this row)
        values: A=Heim et al. 2021
    B  ='HLI data on Kaya Guides'!H35   <- as written in B34  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    C:E  ='HLI data on Kaya Guides'!B35   <- as written in C34  (pattern 3 of 17 in this row)
        values: C=WHOQOL-BREF-psychological, D=3, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R35   <- as written in F34  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC35   <- as written in H34  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=5.79
    I  ='HLI data on Kaya Guides'!BT35   <- as written in I34  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=11.53
    J,M  =H34-I34   <- as written in J34  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=-5.74, M=-1.21
    K  ='HLI data on Kaya Guides'!BE35   <- as written in K34  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=6.37
    L  ='HLI data on Kaya Guides'!BV35   <- as written in L34  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=7.58
    N  =J34-M34   <- as written in N34  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=-4.53
    U  =Effects!$F$51   <- as written in U34  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P34-Q34)*U34   <- as written in W34  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R34-S34)*U34   <- as written in X34  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W34-X34)   <- as written in Z34  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA35+'HLI data on Kaya Guides'!BB35   <- as written in AB34  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=138
    AC  =AD34*0.65+AE34*0.35   <- as written in AC34  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.1761483254
    AD  =AB34/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD34  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.08253588517
    AE  entered values: AE=0.35  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[35] G="Refugees"
    A  ='HLI data on Kaya Guides'!A36   <- as written in A35  (pattern 1 of 17 in this row)
        values: A=Heim et al. 2021
    B  ='HLI data on Kaya Guides'!H36   <- as written in B35  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    C:E  ='HLI data on Kaya Guides'!B36   <- as written in C35  (pattern 3 of 17 in this row)
        values: C=GAD-7, D=3, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R36   <- as written in F35  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC36   <- as written in H35  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=14.99
    I  ='HLI data on Kaya Guides'!BT36   <- as written in I35  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=8.32
    J,M  =H35-I35   <- as written in J35  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=6.67, M=2.12
    K  ='HLI data on Kaya Guides'!BE36   <- as written in K35  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=14.04
    L  ='HLI data on Kaya Guides'!BV36   <- as written in L35  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=11.92
    N  =J35-M35   <- as written in N35  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=4.55
    U  =Effects!$F$51   <- as written in U35  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P35-Q35)*U35   <- as written in W35  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R35-S35)*U35   <- as written in X35  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W35-X35)   <- as written in Z35  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA36+'HLI data on Kaya Guides'!BB36   <- as written in AB35  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=138
    AC  =AD35*0.65+AE35*0.35   <- as written in AC35  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.1761483254
    AD  =AB35/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD35  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.08253588517
    AE  entered values: AE=0.35  fmt 0%
    O:T,V,Y,AA  EMPTY (no value, no formula)
[36] G="Refugees"
    A  ='HLI data on Kaya Guides'!A37   <- as written in A36  (pattern 1 of 19 in this row)
        values: A=Heim et al. 2021
    B  ='HLI data on Kaya Guides'!H37   <- as written in B36  (pattern 2 of 19 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    C:E  ='HLI data on Kaya Guides'!B37   <- as written in C36  (pattern 3 of 19 in this row)
        values: C=PHQ-9, D=0, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R37   <- as written in F36  (pattern 4 of 19 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC37   <- as written in H36  (pattern 5 of 19 in this row)  fmt #,##0.00
        values: H=16.52
    I  ='HLI data on Kaya Guides'!BT37   <- as written in I36  (pattern 6 of 19 in this row)  fmt #,##0.00
        values: I=7.56
    J,M  =H36-I36   <- as written in J36  (pattern 7 of 19 in this row)  fmt #,##0.00
        values: J=8.96, M=5.43
    K  ='HLI data on Kaya Guides'!BE37   <- as written in K36  (pattern 8 of 19 in this row)  fmt #,##0.00
        values: K=17.18
    L  ='HLI data on Kaya Guides'!BV37   <- as written in L36  (pattern 9 of 19 in this row)  fmt #,##0.00
        values: L=11.75
    N  =J36-M36   <- as written in N36  (pattern 10 of 19 in this row)  fmt #,##0.00
        values: N=3.53
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H36,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P36  (pattern 11 of 19 in this row)  fmt 0.00
        values: P=0.5036543037, Q=0.1770137373
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K36,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R36  (pattern 12 of 19 in this row)  fmt 0.00
        values: R=0.5036543037, S=0.3315449301
    U  =Effects!$F$51   <- as written in U36  (pattern 13 of 19 in this row)
        values: U=1
    W  =(P36-Q36)*U36   <- as written in W36  (pattern 14 of 19 in this row)  fmt 0.00
        values: W=0.3266405665
    X  =(R36-S36)*U36   <- as written in X36  (pattern 15 of 19 in this row)  fmt 0.00
        values: X=0.1721093736
    Z  =(W36-X36)   <- as written in Z36  (pattern 16 of 19 in this row)  fmt 0.000
        values: Z=0.1545311928
    AB  ='HLI data on Kaya Guides'!BA37+'HLI data on Kaya Guides'!BB37   <- as written in AB36  (pattern 17 of 19 in this row)  fmt #,##0
        values: AB=138
    AC  =AD36*0.65+AE36*0.35   <- as written in AC36  (pattern 18 of 19 in this row)  fmt 0.00%
        values: AC=0.1761483254
    AD  =AB36/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD36  (pattern 19 of 19 in this row)  fmt 0.00%
        values: AD=0.08253588517
    AE  entered values: AE=0.35  fmt 0%
    O,T,V,Y,AA  EMPTY (no value, no formula)
[37]
    A  ='HLI data on Kaya Guides'!A38   <- as written in A37  (pattern 1 of 17 in this row)
        values: A=Heim et al. 2021
    B  ='HLI data on Kaya Guides'!H38   <- as written in B37  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    C:E  ='HLI data on Kaya Guides'!B38   <- as written in C37  (pattern 3 of 17 in this row)
        values: C=WHOQOL-BREF-psychological, D=0, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R38   <- as written in F37  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC38   <- as written in H37  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=5.79
    I  ='HLI data on Kaya Guides'!BT38   <- as written in I37  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=26.26
    J,M  =H37-I37   <- as written in J37  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=-20.47, M=-21.58
    K  ='HLI data on Kaya Guides'!BE38   <- as written in K37  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=6.37
    L  ='HLI data on Kaya Guides'!BV38   <- as written in L37  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=27.95
    N  =J37-M37   <- as written in N37  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=1.11
    U  =Effects!$F$51   <- as written in U37  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P37-Q37)*U37   <- as written in W37  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R37-S37)*U37   <- as written in X37  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W37-X37)   <- as written in Z37  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA38+'HLI data on Kaya Guides'!BB38   <- as written in AB37  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=138
    AC  =AD37*0.65+AE37*0.35   <- as written in AC37  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.1761483254
    AD  =AB37/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD37  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.08253588517
    AE  entered values: AE=0.35  fmt 0%
    G,O:T,V,Y,AA  EMPTY (no value, no formula)
[38]
    A  ='HLI data on Kaya Guides'!A39   <- as written in A38  (pattern 1 of 17 in this row)
        values: A=Heim et al. 2021
    B  ='HLI data on Kaya Guides'!H39   <- as written in B38  (pattern 2 of 17 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    C:E  ='HLI data on Kaya Guides'!B39   <- as written in C38  (pattern 3 of 17 in this row)
        values: C=GAD-7, D=0, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R39   <- as written in F38  (pattern 4 of 17 in this row)
        values: F=Lebanon
    H  ='HLI data on Kaya Guides'!BC39   <- as written in H38  (pattern 5 of 17 in this row)  fmt #,##0.00
        values: H=14.99
    I  ='HLI data on Kaya Guides'!BT39   <- as written in I38  (pattern 6 of 17 in this row)  fmt #,##0.00
        values: I=8.13
    J,M  =H38-I38   <- as written in J38  (pattern 7 of 17 in this row)  fmt #,##0.00
        values: J=6.86, M=2.87
    K  ='HLI data on Kaya Guides'!BE39   <- as written in K38  (pattern 8 of 17 in this row)  fmt #,##0.00
        values: K=14.04
    L  ='HLI data on Kaya Guides'!BV39   <- as written in L38  (pattern 9 of 17 in this row)  fmt #,##0.00
        values: L=11.17
    N  =J38-M38   <- as written in N38  (pattern 10 of 17 in this row)  fmt #,##0.00
        values: N=3.99
    U  =Effects!$F$51   <- as written in U38  (pattern 11 of 17 in this row)
        values: U=1
    W  =(P38-Q38)*U38   <- as written in W38  (pattern 12 of 17 in this row)  fmt 0.00
        values: W=0
    X  =(R38-S38)*U38   <- as written in X38  (pattern 13 of 17 in this row)  fmt 0.00
        values: X=0
    Z  =(W38-X38)   <- as written in Z38  (pattern 14 of 17 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA39+'HLI data on Kaya Guides'!BB39   <- as written in AB38  (pattern 15 of 17 in this row)  fmt #,##0
        values: AB=138
    AC  =AD38*0.65+AE38*0.35   <- as written in AC38  (pattern 16 of 17 in this row)  fmt 0.00%
        values: AC=0.1761483254
    AD  =AB38/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD38  (pattern 17 of 17 in this row)  fmt 0.00%
        values: AD=0.08253588517
    AE  entered values: AE=0.35  fmt 0%
    G,O:T,V,Y,AA  EMPTY (no value, no formula)
[39] G="Students"
    A  ='HLI data on Kaya Guides'!A40   <- as written in A39  (pattern 1 of 20 in this row)
        values: A=Li et al. 2024
    B  ='HLI data on Kaya Guides'!H40   <- as written in B39  (pattern 2 of 20 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/38378687…
    C:E  ='HLI data on Kaya Guides'!B40   <- as written in C39  (pattern 3 of 20 in this row)
        values: C=PHQ-9, D=3, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R40   <- as written in F39  (pattern 4 of 20 in this row)
        values: F=China
    H  ='HLI data on Kaya Guides'!BC40   <- as written in H39  (pattern 5 of 20 in this row)  fmt #,##0.00
        values: H=10.12
    I  =H39-J39   <- as written in I39  (pattern 6 of 20 in this row)  fmt #,##0.00
        values: I=4.928333333
    J  =M39+N39   <- as written in J39  (pattern 7 of 20 in this row)  fmt #,##0.00
        values: J=5.191666667
    K  ='HLI data on Kaya Guides'!BE40   <- as written in K39  (pattern 8 of 20 in this row)
        values: K=10.73
    L  =K39-average(M9,M24,M36)   <- as written in L39  (pattern 9 of 20 in this row)  fmt #,##0.00
        values: L=7.043333333
    M  =K39-L39   <- as written in M39  (pattern 10 of 20 in this row)  fmt #,##0.00
        values: M=3.686666667
    N  ='Effects in SDs WHO Step-by-Step'!H15*(average('HLI data on Kaya Guides'!BF4,'HLI data on Kaya Guides'!BD4))   <- as written in N39  (pattern 11 of 20 in this row)
        values: N=1.505
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H39,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P39  (pattern 12 of 20 in this row)  fmt 0.00
        values: P=0.26690284, Q=0.0991711325
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K39,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R39  (pattern 13 of 20 in this row)  fmt 0.00
        values: R=0.2992238851, S=0.1454356196
    U  =Effects!$F$51   <- as written in U39  (pattern 14 of 20 in this row)
        values: U=1
    W  =(P39-Q39)*U39   <- as written in W39  (pattern 15 of 20 in this row)  fmt 0.00
        values: W=0.1677317075
    X  =(R39-S39)*U39   <- as written in X39  (pattern 16 of 20 in this row)  fmt 0.00
        values: X=0.1537882655
    Z  =(W39-X39)   <- as written in Z39  (pattern 17 of 20 in this row)  fmt 0.000
        values: Z=0.01394344205
    AB  ='HLI data on Kaya Guides'!BA40+'HLI data on Kaya Guides'!BB40   <- as written in AB39  (pattern 18 of 20 in this row)  fmt #,##0
        values: AB=285
    AC  =AD39*0.65+AE39*0.35   <- as written in AC39  (pattern 19 of 20 in this row)  fmt 0.00%
        values: AC=0.1632954545
    AD  =AB39/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD39  (pattern 20 of 20 in this row)  fmt 0.00%
        values: AD=0.1704545455
    AE  entered values: AE=0.15  fmt 0%
    O,T,V,Y,AA  EMPTY (no value, no formula)
[40] G="Students"
    A  ='HLI data on Kaya Guides'!A41   <- as written in A40  (pattern 1 of 16 in this row)
        values: A=Li et al. 2024
    B  ='HLI data on Kaya Guides'!H41   <- as written in B40  (pattern 2 of 16 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/38378687…
    C:E  ='HLI data on Kaya Guides'!B41   <- as written in C40  (pattern 3 of 16 in this row)
        values: C=WHOQOL-BREF-psychological, D=3, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R41   <- as written in F40  (pattern 4 of 16 in this row)
        values: F=China
    H  ='HLI data on Kaya Guides'!BC41   <- as written in H40  (pattern 5 of 16 in this row)  fmt #,##0.00
        values: H=11.8
    I  ='HLI data on Kaya Guides'!BT41   <- as written in I40  (pattern 6 of 16 in this row)  fmt #,##0.00
        values: I=
    J,M  =H40-I40   <- as written in J40  (pattern 7 of 16 in this row)  fmt #,##0.00
        values: J=11.8, M=10.65
    K  ='HLI data on Kaya Guides'!BE41   <- as written in K40  (pattern 8 of 16 in this row)
        values: K=10.65
    N  =J40-M40   <- as written in N40  (pattern 9 of 16 in this row)  fmt #,##0.00
        values: N=1.15
    U  =Effects!$F$51   <- as written in U40  (pattern 10 of 16 in this row)
        values: U=1
    W  =(P40-Q40)*U40   <- as written in W40  (pattern 11 of 16 in this row)  fmt 0.00
        values: W=0
    X  =(R40-S40)*U40   <- as written in X40  (pattern 12 of 16 in this row)  fmt 0.00
        values: X=0
    Z  =(W40-X40)   <- as written in Z40  (pattern 13 of 16 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA41+'HLI data on Kaya Guides'!BB41   <- as written in AB40  (pattern 14 of 16 in this row)  fmt #,##0
        values: AB=285
    AC  =AD40*0.65+AE40*0.35   <- as written in AC40  (pattern 15 of 16 in this row)  fmt 0.00%
        values: AC=0.1632954545
    AD  =AB40/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD40  (pattern 16 of 16 in this row)  fmt 0.00%
        values: AD=0.1704545455
    AE  entered values: AE=0.15  fmt 0%
    L,O:T,V,Y,AA  EMPTY (no value, no formula)
[41] G="Students"
    A  ='HLI data on Kaya Guides'!A42   <- as written in A41  (pattern 1 of 16 in this row)
        values: A=Li et al. 2024
    B  ='HLI data on Kaya Guides'!H42   <- as written in B41  (pattern 2 of 16 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/38378687…
    C:E  ='HLI data on Kaya Guides'!B42   <- as written in C41  (pattern 3 of 16 in this row)
        values: C=GAD-7, D=3, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R42   <- as written in F41  (pattern 4 of 16 in this row)
        values: F=China
    H  ='HLI data on Kaya Guides'!BC42   <- as written in H41  (pattern 5 of 16 in this row)  fmt #,##0.00
        values: H=8.08
    I  ='HLI data on Kaya Guides'!BT42   <- as written in I41  (pattern 6 of 16 in this row)  fmt #,##0.00
        values: I=
    J,M  =H41-I41   <- as written in J41  (pattern 7 of 16 in this row)  fmt #,##0.00
        values: J=8.08, M=8.54
    K  ='HLI data on Kaya Guides'!BE42   <- as written in K41  (pattern 8 of 16 in this row)  fmt #,##0.00
        values: K=8.54
    N  =J41-M41   <- as written in N41  (pattern 9 of 16 in this row)  fmt #,##0.00
        values: N=-0.46
    U  =Effects!$F$51   <- as written in U41  (pattern 10 of 16 in this row)
        values: U=1
    W  =(P41-Q41)*U41   <- as written in W41  (pattern 11 of 16 in this row)  fmt 0.00
        values: W=0
    X  =(R41-S41)*U41   <- as written in X41  (pattern 12 of 16 in this row)  fmt 0.00
        values: X=0
    Z  =(W41-X41)   <- as written in Z41  (pattern 13 of 16 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA42+'HLI data on Kaya Guides'!BB42   <- as written in AB41  (pattern 14 of 16 in this row)  fmt #,##0
        values: AB=285
    AC  =AD41*0.65+AE41*0.35   <- as written in AC41  (pattern 15 of 16 in this row)  fmt 0.00%
        values: AC=0.1632954545
    AD  =AB41/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD41  (pattern 16 of 16 in this row)  fmt 0.00%
        values: AD=0.1704545455
    AE  entered values: AE=0.15  fmt 0%
    L,O:T,V,Y,AA  EMPTY (no value, no formula)
[42] G="Students"
    A  ='HLI data on Kaya Guides'!A43   <- as written in A42  (pattern 1 of 19 in this row)
        values: A=Li et al. 2024
    B  ='HLI data on Kaya Guides'!H43   <- as written in B42  (pattern 2 of 19 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/38378687…
    C:E  ='HLI data on Kaya Guides'!B43   <- as written in C42  (pattern 3 of 19 in this row)
        values: C=PHQ-9, D=0, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R43   <- as written in F42  (pattern 4 of 19 in this row)
        values: F=China
    H  ='HLI data on Kaya Guides'!BC43   <- as written in H42  (pattern 5 of 19 in this row)  fmt #,##0.00
        values: H=10.12
    I  =M42+N42   <- as written in I42  (pattern 6 of 19 in this row)  fmt #,##0.00
        values: I=4.001333333
    J,M  =H42-I42   <- as written in J42  (pattern 7 of 19 in this row)  fmt #,##0.00
        values: J=6.118666667, M=3.313333333
    K  ='HLI data on Kaya Guides'!BE43   <- as written in K42  (pattern 8 of 19 in this row)
        values: K=10.73
    L  =K42-average(M12,M21,M35)   <- as written in L42  (pattern 9 of 19 in this row)  fmt #,##0.00
        values: L=7.416666667
    N  ='Effects in SDs WHO Step-by-Step'!H16*(average('HLI data on Kaya Guides'!BF4,'HLI data on Kaya Guides'!BD4))   <- as written in N42  (pattern 10 of 19 in this row)
        values: N=0.688
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H42,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P42  (pattern 11 of 19 in this row)  fmt 0.00
        values: P=0.26690284, Q=0.079336906
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K42,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R42  (pattern 12 of 19 in this row)  fmt 0.00
        values: R=0.2992238851, S=0.1454356196
    U  =Effects!$F$51   <- as written in U42  (pattern 13 of 19 in this row)
        values: U=1
    W  =(P42-Q42)*U42   <- as written in W42  (pattern 14 of 19 in this row)  fmt 0.00
        values: W=0.187565934
    X  =(R42-S42)*U42   <- as written in X42  (pattern 15 of 19 in this row)  fmt 0.00
        values: X=0.1537882655
    Z  =(W42-X42)   <- as written in Z42  (pattern 16 of 19 in this row)  fmt 0.000
        values: Z=0.03377766855
    AB  ='HLI data on Kaya Guides'!BA43+'HLI data on Kaya Guides'!BB43   <- as written in AB42  (pattern 17 of 19 in this row)  fmt #,##0
        values: AB=285
    AC  =AD42*0.65+AE42*0.35   <- as written in AC42  (pattern 18 of 19 in this row)  fmt 0.00%
        values: AC=0.1632954545
    AD  =AB42/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD42  (pattern 19 of 19 in this row)  fmt 0.00%
        values: AD=0.1704545455
    AE  entered values: AE=0.15  fmt 0%
    O,T,V,Y,AA  EMPTY (no value, no formula)
[43] G="Students"
    A  ='HLI data on Kaya Guides'!A44   <- as written in A43  (pattern 1 of 16 in this row)
        values: A=Li et al. 2024
    B  ='HLI data on Kaya Guides'!H44   <- as written in B43  (pattern 2 of 16 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/38378687…
    C:E  ='HLI data on Kaya Guides'!B44   <- as written in C43  (pattern 3 of 16 in this row)
        values: C=WHOQOL-BREF-psychological, D=0, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R44   <- as written in F43  (pattern 4 of 16 in this row)
        values: F=China
    H  ='HLI data on Kaya Guides'!BC44   <- as written in H43  (pattern 5 of 16 in this row)  fmt #,##0.00
        values: H=11.8
    I  ='HLI data on Kaya Guides'!BT44   <- as written in I43  (pattern 6 of 16 in this row)  fmt #,##0.00
        values: I=
    J,M  =H43-I43   <- as written in J43  (pattern 7 of 16 in this row)  fmt #,##0.00
        values: J=11.8, M=10.65
    K  ='HLI data on Kaya Guides'!BE44   <- as written in K43  (pattern 8 of 16 in this row)
        values: K=10.65
    L  ='HLI data on Kaya Guides'!BV44   <- as written in L43  (pattern 9 of 16 in this row)  fmt #,##0.00
        values: L=
    U  =Effects!$F$51   <- as written in U43  (pattern 10 of 16 in this row)
        values: U=1
    W  =(P43-Q43)*U43   <- as written in W43  (pattern 11 of 16 in this row)  fmt 0.00
        values: W=0
    X  =(R43-S43)*U43   <- as written in X43  (pattern 12 of 16 in this row)  fmt 0.00
        values: X=0
    Z  =(W43-X43)*U43   <- as written in Z43  (pattern 13 of 16 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA44+'HLI data on Kaya Guides'!BB44   <- as written in AB43  (pattern 14 of 16 in this row)  fmt #,##0
        values: AB=285
    AC  =AD43*0.65+AE43*0.35   <- as written in AC43  (pattern 15 of 16 in this row)  fmt 0.00%
        values: AC=0.1632954545
    AD  =AB43/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD43  (pattern 16 of 16 in this row)  fmt 0.00%
        values: AD=0.1704545455
    AE  entered values: AE=0.15  fmt 0%
    N:T,V,Y,AA  EMPTY (no value, no formula)
[44] G="Students"
    A  ='HLI data on Kaya Guides'!A45   <- as written in A44  (pattern 1 of 16 in this row)
        values: A=Li et al. 2024
    B  ='HLI data on Kaya Guides'!H45   <- as written in B44  (pattern 2 of 16 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/38378687…
    C:E  ='HLI data on Kaya Guides'!B45   <- as written in C44  (pattern 3 of 16 in this row)
        values: C=GAD-7, D=0, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R45   <- as written in F44  (pattern 4 of 16 in this row)
        values: F=China
    H  ='HLI data on Kaya Guides'!BC45   <- as written in H44  (pattern 5 of 16 in this row)  fmt #,##0.00
        values: H=8.08
    I  ='HLI data on Kaya Guides'!BT45   <- as written in I44  (pattern 6 of 16 in this row)  fmt #,##0.00
        values: I=
    J,M  =H44-I44   <- as written in J44  (pattern 7 of 16 in this row)  fmt #,##0.00
        values: J=8.08, M=8.54
    K  ='HLI data on Kaya Guides'!BE45   <- as written in K44  (pattern 8 of 16 in this row)  fmt #,##0.00
        values: K=8.54
    L  ='HLI data on Kaya Guides'!BV45   <- as written in L44  (pattern 9 of 16 in this row)  fmt #,##0.00
        values: L=
    U  =Effects!$F$51   <- as written in U44  (pattern 10 of 16 in this row)
        values: U=1
    W  =(P44-Q44)*U44   <- as written in W44  (pattern 11 of 16 in this row)  fmt 0.00
        values: W=0
    X  =(R44-S44)*U44   <- as written in X44  (pattern 12 of 16 in this row)  fmt 0.00
        values: X=0
    Z  =(W44-X44)*U44   <- as written in Z44  (pattern 13 of 16 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA45+'HLI data on Kaya Guides'!BB45   <- as written in AB44  (pattern 14 of 16 in this row)  fmt #,##0
        values: AB=285
    AC  =AD44*0.65+AE44*0.35   <- as written in AC44  (pattern 15 of 16 in this row)  fmt 0.00%
        values: AC=0.1632954545
    AD  =AB44/($AB$3+$AB$15+$AB$27+$AB$39)   <- as written in AD44  (pattern 16 of 16 in this row)  fmt 0.00%
        values: AD=0.1704545455
    AE  entered values: AE=0.15  fmt 0%
    N:T,V,Y,AA  EMPTY (no value, no formula)
[45]
    A  ='HLI data on Kaya Guides'!A46   <- as written in A45  (pattern 1 of 16 in this row)
        values: A=Buchert et al. 2024
    B  ='HLI data on Kaya Guides'!H46   <- as written in B45  (pattern 2 of 16 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:E  ='HLI data on Kaya Guides'!B46   <- as written in C45  (pattern 3 of 16 in this row)
        values: C=HSCL-25-depression, D=0, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R46   <- as written in F45  (pattern 4 of 16 in this row)
        values: F=Egypt
    H  ='HLI data on Kaya Guides'!BC46   <- as written in H45  (pattern 5 of 16 in this row)  fmt #,##0.00
        values: H=2.46
    I  ='HLI data on Kaya Guides'!BT46   <- as written in I45  (pattern 6 of 16 in this row)  fmt #,##0.00
        values: I=2.29
    J,M  =H45-I45   <- as written in J45  (pattern 7 of 16 in this row)  fmt #,##0.00
        values: J=0.17, M=0.03
    K  ='HLI data on Kaya Guides'!BE46   <- as written in K45  (pattern 8 of 16 in this row)  fmt #,##0.00
        values: K=2.39
    L  ='HLI data on Kaya Guides'!BV46   <- as written in L45  (pattern 9 of 16 in this row)  fmt #,##0.00
        values: L=2.36
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H45,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P45  (pattern 10 of 16 in this row)  fmt 0.00
        values: P=0.039668453, Q=0.039668453
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K45,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R45  (pattern 11 of 16 in this row)  fmt 0.00
        values: R=0.039668453, S=0.039668453
    U  =Effects!$F$51   <- as written in U45  (pattern 12 of 16 in this row)
        values: U=1
    W  =(P45-Q45)*U45   <- as written in W45  (pattern 13 of 16 in this row)  fmt 0.00
        values: W=0
    X  =(R45-S45)*U45   <- as written in X45  (pattern 14 of 16 in this row)  fmt 0.00
        values: X=0
    Z  =(W45-X45)*U45   <- as written in Z45  (pattern 15 of 16 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA46+'HLI data on Kaya Guides'!BB46   <- as written in AB45  (pattern 16 of 16 in this row)  fmt #,##0
        values: AB=538
    G,N:O,T,V,Y,AA  EMPTY (no value, no formula)
[46]
    A  ='HLI data on Kaya Guides'!A47   <- as written in A46  (pattern 1 of 16 in this row)
        values: A=Buchert et al. 2024
    B  ='HLI data on Kaya Guides'!H47   <- as written in B46  (pattern 2 of 16 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:E  ='HLI data on Kaya Guides'!B47   <- as written in C46  (pattern 3 of 16 in this row)
        values: C=HSCL-25-depression, D=3, E=Multiple imputation specification
    F  ='HLI data on Kaya Guides'!R47   <- as written in F46  (pattern 4 of 16 in this row)
        values: F=Egypt
    H  ='HLI data on Kaya Guides'!BC47   <- as written in H46  (pattern 5 of 16 in this row)  fmt #,##0.00
        values: H=2.46
    I  ='HLI data on Kaya Guides'!BT47   <- as written in I46  (pattern 6 of 16 in this row)  fmt #,##0.00
        values: I=2.18
    J,M  =H46-I46   <- as written in J46  (pattern 7 of 16 in this row)  fmt #,##0.00
        values: J=0.28, M=0.13
    K  ='HLI data on Kaya Guides'!BE47   <- as written in K46  (pattern 8 of 16 in this row)  fmt #,##0.00
        values: K=2.39
    L  ='HLI data on Kaya Guides'!BV47   <- as written in L46  (pattern 9 of 16 in this row)  fmt #,##0.00
        values: L=2.26
    P:Q  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(H46,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in P46  (pattern 10 of 16 in this row)  fmt 0.00
        values: P=0.039668453, Q=0.039668453
    R:S  =INDEX('Conversion DW PHQ-9'!$E:$E, MATCH(ROUND(K46,0), 'Conversion DW PHQ-9'!$A:$A, 0))   <- as written in R46  (pattern 11 of 16 in this row)  fmt 0.00
        values: R=0.039668453, S=0.039668453
    U  =Effects!$F$51   <- as written in U46  (pattern 12 of 16 in this row)
        values: U=1
    W  =(P46-Q46)*U46   <- as written in W46  (pattern 13 of 16 in this row)  fmt 0.00
        values: W=0
    X  =(R46-S46)*U46   <- as written in X46  (pattern 14 of 16 in this row)  fmt 0.00
        values: X=0
    Z  =(W46-X46)*U46   <- as written in Z46  (pattern 15 of 16 in this row)  fmt 0.000
        values: Z=0
    AB  ='HLI data on Kaya Guides'!BA47+'HLI data on Kaya Guides'!BB47   <- as written in AB46  (pattern 16 of 16 in this row)  fmt #,##0
        values: AB=538
    G,N:O,T,V,Y,AA  EMPTY (no value, no formula)
[47]
    A  ='HLI data on Kaya Guides'!A48   <- as written in A47
        values: A=
[48]
    A  ='HLI data on Kaya Guides'!A49   <- as written in A48
        values: A=
```
