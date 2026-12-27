# 2019 Nigeria - No. of children 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Nigeria"
[2] B="Cross River" | L="Rivers" | U="Oyo" | AA="Ogun"
[3] E="Round 2, 2017" | Y="November 2019 and March 2020"
    B:C,G,I,K:M,O,Q,S,W,AB:AC,AE  entered values: B=42522, C=42887, G=43221, I=43374, K=43739, L=42887, M=43252, O=43405, Q=43647, S=43770, W=43647, AB=43252, AC=43617, AE=43770  fmt mmmm yyyy
    U:V  entered values: U=2017, V=2018
    AA  entered values: AA=43070  fmt mmm yyyy
    D,F,H,J,N,P,R,T,X,Z,AD  EMPTY (no value, no formula)
[4] A="Treatment rounds per year" [note]
    B,E:K,M:T  entered values: B=1, E=1, F=2, G=1, H=2, I=1, J=2, K=1, M=1, N=2, O=1, P=2, Q=1, R=2, S=1, T=2  fmt #,##0
    C:D,L,U:AF  entered values: C=1, D=2, L=1, U=1, V=1, W=1, X=2, Y=1, Z=2, AA=1, AB=1, AC=1, AD=2, AE=1, AF=2
[5] A="Total children reported dewormed"
    B  ='2019 Nigeria targets and treatm'!N32   <- as written in B5  (pattern 1 of 29 in this row)  fmt #,##0
        values: B=492306.5506
    C  =sum(if('2019 Nigeria targets and treatm'!T14:T31>'2019 Nigeria targets and treatm'!U14:U31,'2019 Nigeria targets and treatm'!T14:T31,'2019 Nigeria targets and treatm'!U14:U31))-'2019 Nigeria targets and treatm'!T28   <- as written in C5  (pattern 2 of 29 in this row)  fmt #,##0
        values: C=592101
    D,F  ='2019 Nigeria targets and treatm'!T28   <- as written in D5  (pattern 3 of 29 in this row)  fmt #,##0
        values: D=70575, F=67530
    E  ='2019 Nigeria targets and treatm'!V22   <- as written in E5  (pattern 4 of 29 in this row)  fmt #,##0
        values: E=45925
    G  =sum(if('2019 Nigeria targets and treatm'!AC14:AC31>'2019 Nigeria targets and treatm'!AD14:AD31,'2019 Nigeria targets and treatm'!AC14:AC31,'2019 Nigeria targets and treatm'!AD14:AD31))-'2019 Nigeria targets and treatm'!AC28   <- as written in G5  (pattern 5 of 29 in this row)  fmt #,##0
        values: G=448113
    H,J  ='2019 Nigeria targets and treatm'!AC28   <- as written in H5  (pattern 6 of 29 in this row)  fmt #,##0
        values: H=72430, J=51560
    I  ='2019 Nigeria targets and treatm'!AE22   <- as written in I5  (pattern 7 of 29 in this row)  fmt #,##0
        values: I=60093
    K  ='2019 Nigeria targets and treatm'!AT32   <- as written in K5  (pattern 8 of 29 in this row)  fmt #,##0
        values: K=594529
    L  ='2019 Nigeria targets and treatm'!S60   <- as written in L5  (pattern 9 of 29 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: L=1284401
    M  =sum('2019 Nigeria targets and treatm'!AC39:AC40,'2019 Nigeria targets and treatm'!AC42,'2019 Nigeria targets and treatm'!AC44:AC45,'2019 Nigeria targets and treatm'!AC49,'2019 Nigeria targets and treatm'!AC51:AC52,'2019 Nigeria targets and treatm'!AC58:AC59)   <- as written in M5  (pattern 10 of 29 in this row)  fmt #,##0
        values: M=776602
    N  =sumif('2019 Nigeria targets and treatm'!AF37:AF59,">0",'2019 Nigeria targets and treatm'!AC37:AC59)   <- as written in N5  (pattern 11 of 29 in this row)  fmt #,##0
        values: N=341714
    O  ='2019 Nigeria targets and treatm'!AF41+'2019 Nigeria targets and treatm'!AF50+'2019 Nigeria targets and treatm'!AF55+'2019 Nigeria targets and treatm'!AF56   <- as written in O5  (pattern 12 of 29 in this row)  fmt #,##0
        values: O=219485
    P  =sumif('2019 Nigeria targets and treatm'!AC37:AC59,">0",'2019 Nigeria targets and treatm'!AF37:AF59)   <- as written in P5  (pattern 13 of 29 in this row)  fmt #,##0
        values: P=299298
    Q  =sum('2019 Nigeria targets and treatm'!AP39:AP40,'2019 Nigeria targets and treatm'!AP42,'2019 Nigeria targets and treatm'!AP44:AP45,'2019 Nigeria targets and treatm'!AP47,'2019 Nigeria targets and treatm'!AP50:AP56,'2019 Nigeria targets and treatm'!AP59)   <- as written in Q5  (pattern 14 of 29 in this row)  fmt #,##0
        values: Q=876674
    R  =sumif('2019 Nigeria targets and treatm'!AW37:AW59,">0",'2019 Nigeria targets and treatm'!AP37:AP59)   <- as written in R5  (pattern 15 of 29 in this row)  fmt #,##0
        values: R=213372
    S  =sum('2019 Nigeria targets and treatm'!AW41,'2019 Nigeria targets and treatm'!AW43,'2019 Nigeria targets and treatm'!AW38)   <- as written in S5  (pattern 16 of 29 in this row)  fmt #,##0
        values: S=177452
    T  =sumif('2019 Nigeria targets and treatm'!AP37:AP59,">0",'2019 Nigeria targets and treatm'!AW37:AW59)   <- as written in T5  (pattern 17 of 29 in this row)  fmt #,##0
        values: T=221624
    U  ='2019 Nigeria targets and treatm'!V98   <- as written in U5  (pattern 18 of 29 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=976941
    V  ='2019 Nigeria targets and treatm'!AC98   <- as written in V5  (pattern 19 of 29 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: V=748629
    W  =sum('2019 Nigeria targets and treatm'!AP87,'2019 Nigeria targets and treatm'!AP89,'2019 Nigeria targets and treatm'!AP94)   <- as written in W5  (pattern 20 of 29 in this row)  fmt #,##0
        values: W=137754
    X  =sumif('2019 Nigeria targets and treatm'!AW65:AW97,">0",'2019 Nigeria targets and treatm'!AP65:AP97)   <- as written in X5  (pattern 21 of 29 in this row)  fmt #,##0
        values: X=617403
    Y  =sum('2019 Nigeria targets and treatm'!BA68,'2019 Nigeria targets and treatm'!BA70:BA78,'2019 Nigeria targets and treatm'!BA81:BA83,'2019 Nigeria targets and treatm'!BA85:BA86,'2019 Nigeria targets and treatm'!BA88,'2019 Nigeria targets and treatm'!BA91:BA92,'2019 Nigeria targets and treatm'!BA95,'2019 Nigeria targets and treatm'!BA97)   <- as written in Y5  (pattern 22 of 29 in this row)  fmt #,##0
        values: Y=838757
    Z  =sumif('2019 Nigeria targets and treatm'!AP65:AP97,">0",'2019 Nigeria targets and treatm'!BA65:BA97)   <- as written in Z5  (pattern 23 of 29 in this row)  fmt #,##0
        values: Z=758411
    AA  ='2019 Nigeria targets and treatm'!U123   <- as written in AA5  (pattern 24 of 29 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: AA=410030
    AB  ='2019 Nigeria targets and treatm'!AE123   <- as written in AB5  (pattern 25 of 29 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: AB=166678
    AC  =sum('2019 Nigeria targets and treatm'!AT108,'2019 Nigeria targets and treatm'!AT110,'2019 Nigeria targets and treatm'!AT112:AT117,'2019 Nigeria targets and treatm'!AT121)   <- as written in AC5  (pattern 26 of 29 in this row)  fmt #,##0
        values: AC=330756
    AD  =sumif('2019 Nigeria targets and treatm'!BA103:BA122,">0",'2019 Nigeria targets and treatm'!AT103:AT121)   <- as written in AD5  (pattern 27 of 29 in this row)  fmt #,##0
        values: AD=86544
    AE  =sum('2019 Nigeria targets and treatm'!BA103:BA107,'2019 Nigeria targets and treatm'!BA109,'2019 Nigeria targets and treatm'!BA118:BA119,'2019 Nigeria targets and treatm'!BA122)   <- as written in AE5  (pattern 28 of 29 in this row)  fmt #,##0
        values: AE=469285
    AF  =sumif('2019 Nigeria targets and treatm'!AT103:AT122,">0",'2019 Nigeria targets and treatm'!BA103:BA122)   <- as written in AF5  (pattern 29 of 29 in this row)  fmt #,##0
        values: AF=78019
[6] A="Targeted population"
    B  ='2019 Nigeria targets and treatm'!K32   <- as written in B6  (pattern 1 of 31 in this row)  fmt #,##0
        values: B=609696.2295
    C  ='2019 Nigeria targets and treatm'!S32-'2019 Nigeria targets and treatm'!S28-'2019 Nigeria targets and treatm'!S22   <- as written in C6  (pattern 2 of 31 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=675820.9884
    D  ='2019 Nigeria targets and treatm'!S28   <- as written in D6  (pattern 3 of 31 in this row)  fmt #,##0
        values: D=70700.89734
    E  ='2019 Nigeria targets and treatm'!S22   <- as written in E6  (pattern 4 of 31 in this row)  fmt #,##0
        values: E=65905.79792
    F  ='2019 Nigeria targets and treatm'!S28   <- as written in F6  (pattern 5 of 31 in this row)  fmt #,##0
        values: F=70700.89734
    G  ='2019 Nigeria targets and treatm'!AB32-'2019 Nigeria targets and treatm'!AB28   <- as written in G6  (pattern 6 of 31 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=571938.0729
    H  ='2019 Nigeria targets and treatm'!AB28   <- as written in H6  (pattern 7 of 31 in this row)  fmt #,##0
        values: H=72468.41977
    I  ='2019 Nigeria targets and treatm'!AB22   <- as written in I6  (pattern 8 of 31 in this row)  fmt #,##0
        values: I=67553.44287
    J  ='2019 Nigeria targets and treatm'!AB28   <- as written in J6  (pattern 9 of 31 in this row)  fmt #,##0
        values: J=72468.41977
    K  ='2019 Nigeria targets and treatm'!AO32   <- as written in K6  (pattern 10 of 31 in this row)  fmt #,##0
        values: K=660516.655
    L  ='2019 Nigeria targets and treatm'!R60   <- as written in L6  (pattern 11 of 31 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: L=1859961.09
    M  =sum('2019 Nigeria targets and treatm'!AB39:AB40,'2019 Nigeria targets and treatm'!AB42,'2019 Nigeria targets and treatm'!AB44:AB45,'2019 Nigeria targets and treatm'!AB49,'2019 Nigeria targets and treatm'!AB51:AB52,'2019 Nigeria targets and treatm'!AB58:AB59)   <- as written in M6  (pattern 12 of 31 in this row)  fmt #,##0
        values: M=1003039
    N  =sum('2019 Nigeria targets and treatm'!AB37:AB38,'2019 Nigeria targets and treatm'!AB43,'2019 Nigeria targets and treatm'!AB46,'2019 Nigeria targets and treatm'!AB48)   <- as written in N6  (pattern 13 of 31 in this row)  fmt #,##0
        values: N=412653
    O  ='2019 Nigeria targets and treatm'!AE41+'2019 Nigeria targets and treatm'!AE50+'2019 Nigeria targets and treatm'!AE55+'2019 Nigeria targets and treatm'!AE56   <- as written in O6  (pattern 14 of 31 in this row)  fmt #,##0
        values: O=285101
    P  =sumif('2019 Nigeria targets and treatm'!AC37:AC59,">0",'2019 Nigeria targets and treatm'!AE37:AE59)   <- as written in P6  (pattern 15 of 31 in this row)  fmt #,##0
        values: P=412653
    Q  =sum('2019 Nigeria targets and treatm'!AO39:AO40,'2019 Nigeria targets and treatm'!AO42,'2019 Nigeria targets and treatm'!AO44:AO45,'2019 Nigeria targets and treatm'!AO47,'2019 Nigeria targets and treatm'!AO50:AO56,'2019 Nigeria targets and treatm'!AO59)   <- as written in Q6  (pattern 16 of 31 in this row)  fmt #,##0
        values: Q=1167615
    R  =sumif('2019 Nigeria targets and treatm'!AW37:AW59,">0",'2019 Nigeria targets and treatm'!AO37:AO59)   <- as written in R6  (pattern 17 of 31 in this row)  fmt #,##0
        values: R=275483
    S  =sum('2019 Nigeria targets and treatm'!AV41,'2019 Nigeria targets and treatm'!AV43,'2019 Nigeria targets and treatm'!AV38)   <- as written in S6  (pattern 18 of 31 in this row)  fmt #,##0
        values: S=228932.0696
    T  =sumif('2019 Nigeria targets and treatm'!AP37:AP59,">0",'2019 Nigeria targets and treatm'!AV37:AV59)   <- as written in T6  (pattern 19 of 31 in this row)  fmt #,##0
        values: T=275482.3724
    U  ='2019 Nigeria targets and treatm'!S98   <- as written in U6  (pattern 20 of 31 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=2029929.142
    V  ='2019 Nigeria targets and treatm'!AB98   <- as written in V6  (pattern 21 of 31 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: V=901993.5334
    W  =sum('2019 Nigeria targets and treatm'!AO87,'2019 Nigeria targets and treatm'!AO89,'2019 Nigeria targets and treatm'!AO94)   <- as written in W6  (pattern 22 of 31 in this row)  fmt #,##0
        values: W=155993
    X  =sumif('2019 Nigeria targets and treatm'!AW65:AW97,">0",'2019 Nigeria targets and treatm'!AO65:AO97)   <- as written in X6  (pattern 23 of 31 in this row)  fmt #,##0
        values: X=768549
    Y  =sum('2019 Nigeria targets and treatm'!AV68,'2019 Nigeria targets and treatm'!AV70:AV78,'2019 Nigeria targets and treatm'!AV81:AV83,'2019 Nigeria targets and treatm'!AV85:AV86,'2019 Nigeria targets and treatm'!AV88,'2019 Nigeria targets and treatm'!AV91:AV92,'2019 Nigeria targets and treatm'!AV95,'2019 Nigeria targets and treatm'!AV97)   <- as written in Y6  (pattern 24 of 31 in this row)  fmt #,##0
        values: Y=1156134
    Z  =sumif('2019 Nigeria targets and treatm'!AP65:AP97,">0",'2019 Nigeria targets and treatm'!AV65:AV97)   <- as written in Z6  (pattern 25 of 31 in this row)  fmt #,##0
        values: Z=924542
    AA  ='2019 Nigeria targets and treatm'!R123   <- as written in AA6  (pattern 26 of 31 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: AA=1369644.541
    AB  ='2019 Nigeria targets and treatm'!AB123   <- as written in AB6  (pattern 27 of 31 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: AB=262211.683
    AC  =sum('2019 Nigeria targets and treatm'!AO108,'2019 Nigeria targets and treatm'!AO110,'2019 Nigeria targets and treatm'!AO112:AO117,'2019 Nigeria targets and treatm'!AO121)   <- as written in AC6  (pattern 28 of 31 in this row)  fmt #,##0
        values: AC=396467
    AD  =sumif('2019 Nigeria targets and treatm'!BA103:BA122,">0",'2019 Nigeria targets and treatm'!AO103:AO121)   <- as written in AD6  (pattern 29 of 31 in this row)  fmt #,##0
        values: AD=137901
    AE  =sum('2019 Nigeria targets and treatm'!AV103:AV107,'2019 Nigeria targets and treatm'!AV109,'2019 Nigeria targets and treatm'!AV118:AV119,'2019 Nigeria targets and treatm'!AV122)   <- as written in AE6  (pattern 30 of 31 in this row)  fmt #,##0
        values: AE=701371
    AF  =sumif('2019 Nigeria targets and treatm'!AT103:AT122,">0",'2019 Nigeria targets and treatm'!AV103:AV122)   <- as written in AF6  (pattern 31 of 31 in this row)  fmt #,##0
        values: AF=137901
[7] A="Coverage rate from survey" | B:H="N/A" | L:N="N/A" | S:U="N/A" | W:X="N/A" | AA:AB="N/A" | AE:AF="N/A"
    I:J,O:P,V  entered values: I=0.77, J=0.77, O=0.88, P=0.88, V=0.68  fmt 0%
    K  =(0.81*1048+0.85*795)/sum(1048,795)   <- as written in K7  (pattern 1 of 4 in this row)  fmt 0%
        values: K=0.8272544764
    Q:R  =(0.66*705+0.87*650)/sum(705,650)   <- as written in Q7  (pattern 2 of 4 in this row)  fmt 0%
        values: Q=0.7607380074, R=0.7607380074
    Y:Z  =(0.71*865+0.63*855+0.91*747+0.93*745)/sum(865,855,747,745)   <- as written in Y7  (pattern 3 of 4 in this row)  fmt 0%
        values: Y=0.78624533, Z=0.78624533
    AC:AD  =(0.8*1108+0.76*1079)/sum(1108,1079)   <- as written in AC7  (pattern 4 of 4 in this row)  fmt 0%
        values: AC=0.7802652035, AD=0.7802652035
[8] A="Adjustment factor"
    B:H,L:N,S:U,W:X,AA:AB,AE:AF  =median($K$8,$O$8:$R$8,$V$8,$Y$8:$Z$8,$AC$8:$AD$8,$I$8:$J$8)   <- as written in B8  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.9976933053, C=0.9976933053, D=0.9976933053, E=0.9976933053, F=0.9976933053, G=0.9976933053, H=0.9976933053, L=0.9976933053, M=0.9976933053, N=0.9976933053, S=0.9976933053, T=0.9976933053, U=0.9976933053, W=0.9976933053, X=0.9976933053, AA=0.9976933053, AB=0.9976933053, AE=0.9976933053, AF=0.9976933053
    I:K,O:R,V,Y:Z,AC:AD  =1-((I5/I6)-(I7))/(I5/I6)   <- as written in I8  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: I=0.8655941792, J=1.082247541, K=0.919072677, O=1.143079846, P=1.213287894, Q=1.013203435, R=0.9821831753, V=0.8193051601, Y=1.083752456, Z=0.9584734793, AC=0.9352797967, AD=1.243290717
[9] A="Adjusted number of children dewormed"
    B:AF  =B5*B8   <- as written in B9  fmt #,##0
        values: B=491170.9497, C=590735.2038, D=70412.20502, E=45819.06505, F=67374.22891, G=447079.3401, H=72262.92611, I=52016.15101, J=55800.68322, K=546415.3596, L=1281438.279, M=774810.6163, N=340925.7701, O=250888.88, P=363134.64, Q=888249.1085, R=209570.3885, S=177042.6724, T=221112.7811, U=974687.4954, V=613355.6027, W=137436.2436, X=615978.8398, Y=909004.9584, Z=726916.8299, AA=409084.186, AB=166293.5247, AC=309349.4044, AD=107599.3518, AE=468202.5028, AF=77839.03399
[11] A="Sources" | B:J="See "Nigeria targets and treatment numbers" sheet" | L:P="See "Nigeria targets and treatment numbers" sheet" | U:V="See "Nigeria targets and treatment numbers" sheet" | AA:AB="See "Nigeria targets and treatment numbers" sheet"
[12] K="Deworm the World monitoring summary [2020]" | Q:R="Deworm the World monitoring summary [2020]" | Y:Z="Deworm the World monitoring summary [2020]" | AC:AD="Deworm the World monitoring summary [2020]"
    I:J,O:P,V  =HYPERLINK("https://docs.google.com/spreadsheets/d/12szMyVeL4pnm5V3d99nNuSLNcTKiTksbcbX8fg0bFMw/edit?usp=sharing","Deworm the World monitoring summary [2019]")   <- as written in I12
        values: I=Deworm the World monitoring summary [201…, J=Deworm the World monitoring summary [201…, O=Deworm the World monitoring summary [201…, P=Deworm the World monitoring summary [201…, V=Deworm the World monitoring summary [201…
    L:N,S:U  EMPTY (no value, no formula)
```
