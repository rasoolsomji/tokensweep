# Nigeria - No. of children dewor

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Nigeria"
[2] B="Cross River" | M="Rivers" | AD="Oyo" | AR="Ogun" | BD="Lagos"
[3] E="Round 2, 2017" | AH="November 2019 and March 2020"
    B:C,G,I,K:N,P,R,T,V,X,Z,AB,AF,AJ,AL,AN,AP:AQ,AS:AT,AV,AX,AZ:BE,BG  entered values: B=42522, C=42887, G=43221, I=43374, K=43739, L=44835, M=42887, N=43252, P=43405, R=43647, T=43770, V=44197, X=44470, Z=44682, AB=44866, AF=43647, AJ=44136, AL=44378, AN=44501, AP=44682, AQ=44866, AS=43252, AT=43617, AV=43770, AX=44136, AZ=44348, BA=44593, BB=44682, BC=44866, BD=44317, BE=44682, BG=44866  fmt mmmm yyyy
    AD:AE  entered values: AD=2017, AE=2018
    AR  entered values: AR=43070  fmt mmm yyyy
    D,F,H,J,O,Q,S,U,W,Y,AA,AC,AG,AI,AK,AM,AO,AU,AW,AY,BF  EMPTY (no value, no formula)
[4] A="Treatment rounds per year" [note] | V="Analysis not conducted for this round of deworming because the deworming campaign was heavily disrupted by the coronavirus pandemic and data was therefore not comparable to previous years." [note] | X="Analysis not conducted for this deworming campaign because only 1 round of deworming was conducted rather than the 2 planned (due to covid-related disruption). We therefore think the data is likely to be less generalizable to estimate future cost per child." [note] | AJ="Analysis not conducted for this round of deworming because the deworming campaign was heavily disrupted by the coronavirus pandemic and data was therefore not comparable to previous years." [note] | AP="Analysis not conducted for these rounds of deworming as we don't expect updating our cost per child estimate for this state would change our assessment that its cost-effectiveness is >10x cash." | AX="Analysis not conducted for this round of deworming because the deworming campaign was heavily disrupted by the coronavirus pandemic and data was therefore not comparable to previous years." [note] | AZ="Analysis not conducted for this round of deworming because the campaign round planned for November 2021 was delayed to February 2022 and comprehensive data is not yet available." [note] | BB="Analysis not conducted for these rounds of deworming as we don't expect updating our cost per child estimate for this state would change our assessment that its cost-effectiveness is >10x cash."
    B,E:L,N:U  entered values: B=1, E=1, F=2, G=1, H=2, I=1, J=2, K=1, L=1, N=1, O=2, P=1, Q=2, R=1, S=2, T=1, U=2  fmt #,##0
    C:D,M,Z:AI,AL:AO,AR:AW,BD:BH  entered values: C=1, D=2, M=1, Z=1, AA=2, AB=1, AC=2, AD=1, AE=1, AF=1, AG=2, AH=1, AI=2, AL=1, AM=2, AN=1, AO=2, AR=1, AS=1, AT=1, AU=2, AV=1, AW=2, BD=1, BE=1, BF=2, BG=1, BH=2
    W,Y,AK,AQ,AY,BA,BC  EMPTY (no value, no formula)
[5] A="Total children reported dewormed"
    B  ='2019 Nigeria targets and treatm'!N32   <- as written in B5  (pattern 1 of 42 in this row)  fmt #,##0
        values: B=492306.5506
    C  =sum(if('2019 Nigeria targets and treatm'!T14:T31>'2019 Nigeria targets and treatm'!U14:U31,'2019 Nigeria targets and treatm'!T14:T31,'2019 Nigeria targets and treatm'!U14:U31))-'2019 Nigeria targets and treatm'!T28   <- as written in C5  (pattern 2 of 42 in this row)  fmt #,##0
        values: C=592101
    D,F  ='2019 Nigeria targets and treatm'!T28   <- as written in D5  (pattern 3 of 42 in this row)  fmt #,##0
        values: D=70575, F=67530
    E  ='2019 Nigeria targets and treatm'!V22   <- as written in E5  (pattern 4 of 42 in this row)  fmt #,##0
        values: E=45925
    G  =sum(if('2019 Nigeria targets and treatm'!AC14:AC31>'2019 Nigeria targets and treatm'!AD14:AD31,'2019 Nigeria targets and treatm'!AC14:AC31,'2019 Nigeria targets and treatm'!AD14:AD31))-'2019 Nigeria targets and treatm'!AC28   <- as written in G5  (pattern 5 of 42 in this row)  fmt #,##0
        values: G=448113
    H,J  ='2019 Nigeria targets and treatm'!AC28   <- as written in H5  (pattern 6 of 42 in this row)  fmt #,##0
        values: H=72430, J=51560
    I  ='2019 Nigeria targets and treatm'!AE22   <- as written in I5  (pattern 7 of 42 in this row)  fmt #,##0
        values: I=60093
    K  ='2019 Nigeria targets and treatm'!AT32   <- as written in K5  (pattern 8 of 42 in this row)  fmt #,##0
        values: K=594529
    L  ='2022 Nigeria targets and treatm'!BE37   <- as written in L5  (pattern 9 of 42 in this row)  fmt #,##0
        values: L=530357
    M  ='2019 Nigeria targets and treatm'!S60   <- as written in M5  (pattern 10 of 42 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: M=1284401
    N  =sum('2019 Nigeria targets and treatm'!AC39:AC40,'2019 Nigeria targets and treatm'!AC42,'2019 Nigeria targets and treatm'!AC44:AC45,'2019 Nigeria targets and treatm'!AC49,'2019 Nigeria targets and treatm'!AC51:AC52,'2019 Nigeria targets and treatm'!AC58:AC59)   <- as written in N5  (pattern 11 of 42 in this row)  fmt #,##0
        values: N=776602
    O  =sumif('2019 Nigeria targets and treatm'!AF37:AF59,">0",'2019 Nigeria targets and treatm'!AC37:AC59)   <- as written in O5  (pattern 12 of 42 in this row)  fmt #,##0
        values: O=341714
    P  ='2019 Nigeria targets and treatm'!AF41+'2019 Nigeria targets and treatm'!AF50+'2019 Nigeria targets and treatm'!AF55+'2019 Nigeria targets and treatm'!AF56   <- as written in P5  (pattern 13 of 42 in this row)  fmt #,##0
        values: P=219485
    Q  =sumif('2019 Nigeria targets and treatm'!AC37:AC59,">0",'2019 Nigeria targets and treatm'!AF37:AF59)   <- as written in Q5  (pattern 14 of 42 in this row)  fmt #,##0
        values: Q=299298
    R  =sum('2019 Nigeria targets and treatm'!AP39:AP40,'2019 Nigeria targets and treatm'!AP42,'2019 Nigeria targets and treatm'!AP44:AP45,'2019 Nigeria targets and treatm'!AP47,'2019 Nigeria targets and treatm'!AP50:AP56,'2019 Nigeria targets and treatm'!AP59)   <- as written in R5  (pattern 15 of 42 in this row)  fmt #,##0
        values: R=876674
    S  =sumif('2019 Nigeria targets and treatm'!AW37:AW59,">0",'2019 Nigeria targets and treatm'!AP37:AP59)   <- as written in S5  (pattern 16 of 42 in this row)  fmt #,##0
        values: S=213372
    T  =sum('2019 Nigeria targets and treatm'!AW41,'2019 Nigeria targets and treatm'!AW43,'2019 Nigeria targets and treatm'!AW38)   <- as written in T5  (pattern 17 of 42 in this row)  fmt #,##0
        values: T=177452
    U  =sumif('2019 Nigeria targets and treatm'!AP37:AP59,">0",'2019 Nigeria targets and treatm'!AW37:AW59)   <- as written in U5  (pattern 18 of 42 in this row)  fmt #,##0
        values: U=221624
    Z  =sum('2022 Nigeria targets and treatm'!CN43,'2022 Nigeria targets and treatm'!CN45:CN49,'2022 Nigeria targets and treatm'!CN52,'2022 Nigeria targets and treatm'!CN54:CN56,'2022 Nigeria targets and treatm'!CN58:CN61,'2022 Nigeria targets and treatm'!CN64)   <- as written in Z5  (pattern 19 of 42 in this row)  fmt #,##0
        values: Z=1181172
    AA  =sumif('2022 Nigeria targets and treatm'!CR42:CR64,">0",'2022 Nigeria targets and treatm'!CN42:CN64)   <- as written in AA5  (pattern 20 of 42 in this row)  fmt #,##0
        values: AA=72000
    AB  =sum('2022 Nigeria targets and treatm'!CR42,'2022 Nigeria targets and treatm'!CR44,'2022 Nigeria targets and treatm'!CR50,'2022 Nigeria targets and treatm'!CR53,'2022 Nigeria targets and treatm'!CR57)   <- as written in AB5  (pattern 21 of 42 in this row)  fmt #,##0
        values: AB=385663
    AC  ='2022 Nigeria targets and treatm'!CR51   <- as written in AC5  (pattern 22 of 42 in this row)  fmt #,##0
        values: AC=64178
    AD  ='2019 Nigeria targets and treatm'!V98   <- as written in AD5  (pattern 23 of 42 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: AD=976941
    AE  ='2019 Nigeria targets and treatm'!AC98   <- as written in AE5  (pattern 24 of 42 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: AE=748629
    AF  =sumif('2021 Nigeria targets and treatm'!AN66:AN98, "1", '2021 Nigeria targets and treatm'!AP66:AP98)   <- as written in AF5  (pattern 25 of 42 in this row)
        values: AF=0
    AG  =sumif('2021 Nigeria targets and treatm'!AN66:AN98, "2", '2021 Nigeria targets and treatm'!AP66:AP98)   <- as written in AG5  (pattern 26 of 42 in this row)  fmt #,##0
        values: AG=755157
    AH  =sum('2019 Nigeria targets and treatm'!BA68,'2019 Nigeria targets and treatm'!BA70:BA78,'2019 Nigeria targets and treatm'!BA81:BA83,'2019 Nigeria targets and treatm'!BA85:BA86,'2019 Nigeria targets and treatm'!BA88,'2019 Nigeria targets and treatm'!BA91:BA92,'2019 Nigeria targets and treatm'!BA95,'2019 Nigeria targets and treatm'!BA97)   <- as written in AH5  (pattern 27 of 42 in this row)  fmt #,##0
        values: AH=838757
    AI  =sumif('2019 Nigeria targets and treatm'!AP65:AP97,">0",'2019 Nigeria targets and treatm'!BA65:BA97)   <- as written in AI5  (pattern 28 of 42 in this row)  fmt #,##0
        values: AI=758411
    AL  =sumif('2021 Nigeria targets and treatm'!BV66:BV98, "1", '2021 Nigeria targets and treatm'!BX66:BX98)   <- as written in AL5  (pattern 29 of 42 in this row)  fmt #,##0
        values: AL=0
    AM  =sumif('2021 Nigeria targets and treatm'!BV66:BV98, "2", '2021 Nigeria targets and treatm'!BX66:BX98)   <- as written in AM5  (pattern 30 of 42 in this row)  fmt #,##0
        values: AM=641877
    AN  =sumif('2021 Nigeria targets and treatm'!BV66:BV98, "1", '2021 Nigeria targets and treatm'!CD66:CD98)   <- as written in AN5  (pattern 31 of 42 in this row)  fmt #,##0
        values: AN=950778
    AO  =sumif('2021 Nigeria targets and treatm'!BV66:BV98, "2", '2021 Nigeria targets and treatm'!CD66:CD98)   <- as written in AO5  (pattern 32 of 42 in this row)  fmt #,##0
        values: AO=854870
    AR  ='2019 Nigeria targets and treatm'!U123   <- as written in AR5  (pattern 33 of 42 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: AR=410030
    AS  ='2019 Nigeria targets and treatm'!AE123   <- as written in AS5  (pattern 34 of 42 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: AS=166678
    AT  =sum('2019 Nigeria targets and treatm'!AT108,'2019 Nigeria targets and treatm'!AT110,'2019 Nigeria targets and treatm'!AT112:AT117,'2019 Nigeria targets and treatm'!AT121)   <- as written in AT5  (pattern 35 of 42 in this row)  fmt #,##0
        values: AT=330756
    AU  =sumif('2019 Nigeria targets and treatm'!BA103:BA122,">0",'2019 Nigeria targets and treatm'!AT103:AT121)   <- as written in AU5  (pattern 36 of 42 in this row)  fmt #,##0
        values: AU=86544
    AV  =sum('2019 Nigeria targets and treatm'!BA103:BA107,'2019 Nigeria targets and treatm'!BA109,'2019 Nigeria targets and treatm'!BA118:BA119,'2019 Nigeria targets and treatm'!BA122)   <- as written in AV5  (pattern 37 of 42 in this row)  fmt #,##0
        values: AV=469285
    AW  =sumif('2019 Nigeria targets and treatm'!AT103:AT122,">0",'2019 Nigeria targets and treatm'!BA103:BA122)   <- as written in AW5  (pattern 38 of 42 in this row)  fmt #,##0
        values: AW=78019
    BD  ='2021 Nigeria targets and treatm'!BX149   <- as written in BD5  (pattern 39 of 42 in this row)  fmt #,##0
        values: BD=528010
    BE  entered values: BE=0  fmt #,##0
    BF  =sum('2022 Nigeria targets and treatm'!CS136,'2022 Nigeria targets and treatm'!CS141,'2022 Nigeria targets and treatm'!CS149)   <- as written in BF5  (pattern 40 of 42 in this row)  fmt #,##0
        values: BF=423584
    BG  =sum('2022 Nigeria targets and treatm'!CW134,'2022 Nigeria targets and treatm'!CW137:CW139,'2022 Nigeria targets and treatm'!CW146:CW147,'2022 Nigeria targets and treatm'!CW151)   <- as written in BG5  (pattern 41 of 42 in this row)  fmt #,##0
        values: BG=799972
    BH  =sum('2022 Nigeria targets and treatm'!CW136,'2022 Nigeria targets and treatm'!CW141,'2022 Nigeria targets and treatm'!CW149)   <- as written in BH5  (pattern 42 of 42 in this row)  fmt #,##0
        values: BH=388557
    V:Y,AJ:AK,AP:AQ,AX:BC  EMPTY (no value, no formula)
[6] A="Targeted population"
    B  ='2019 Nigeria targets and treatm'!K32   <- as written in B6  (pattern 1 of 44 in this row)  fmt #,##0
        values: B=609696.2295
    C  ='2019 Nigeria targets and treatm'!S32-'2019 Nigeria targets and treatm'!S28-'2019 Nigeria targets and treatm'!S22   <- as written in C6  (pattern 2 of 44 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=675820.9884
    D  ='2019 Nigeria targets and treatm'!S28   <- as written in D6  (pattern 3 of 44 in this row)  fmt #,##0
        values: D=70700.89734
    E  ='2019 Nigeria targets and treatm'!S22   <- as written in E6  (pattern 4 of 44 in this row)  fmt #,##0
        values: E=65905.79792
    F  ='2019 Nigeria targets and treatm'!S28   <- as written in F6  (pattern 5 of 44 in this row)  fmt #,##0
        values: F=70700.89734
    G  ='2019 Nigeria targets and treatm'!AB32-'2019 Nigeria targets and treatm'!AB28   <- as written in G6  (pattern 6 of 44 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=571938.0729
    H  ='2019 Nigeria targets and treatm'!AB28   <- as written in H6  (pattern 7 of 44 in this row)  fmt #,##0
        values: H=72468.41977
    I  ='2019 Nigeria targets and treatm'!AB22   <- as written in I6  (pattern 8 of 44 in this row)  fmt #,##0
        values: I=67553.44287
    J  ='2019 Nigeria targets and treatm'!AB28   <- as written in J6  (pattern 9 of 44 in this row)  fmt #,##0
        values: J=72468.41977
    K  ='2019 Nigeria targets and treatm'!AO32   <- as written in K6  (pattern 10 of 44 in this row)  fmt #,##0
        values: K=660516.655
    L  ='2022 Nigeria targets and treatm'!AZ37   <- as written in L6  (pattern 11 of 44 in this row)  fmt #,##0
        values: L=608611
    M  ='2019 Nigeria targets and treatm'!R60   <- as written in M6  (pattern 12 of 44 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: M=1859961.09
    N  =sum('2019 Nigeria targets and treatm'!AB39:AB40,'2019 Nigeria targets and treatm'!AB42,'2019 Nigeria targets and treatm'!AB44:AB45,'2019 Nigeria targets and treatm'!AB49,'2019 Nigeria targets and treatm'!AB51:AB52,'2019 Nigeria targets and treatm'!AB58:AB59)   <- as written in N6  (pattern 13 of 44 in this row)  fmt #,##0
        values: N=1003039
    O  =sum('2019 Nigeria targets and treatm'!AB37:AB38,'2019 Nigeria targets and treatm'!AB43,'2019 Nigeria targets and treatm'!AB46,'2019 Nigeria targets and treatm'!AB48)   <- as written in O6  (pattern 14 of 44 in this row)  fmt #,##0
        values: O=412653
    P  ='2019 Nigeria targets and treatm'!AE41+'2019 Nigeria targets and treatm'!AE50+'2019 Nigeria targets and treatm'!AE55+'2019 Nigeria targets and treatm'!AE56   <- as written in P6  (pattern 15 of 44 in this row)  fmt #,##0
        values: P=285101
    Q  =sumif('2019 Nigeria targets and treatm'!AC37:AC59,">0",'2019 Nigeria targets and treatm'!AE37:AE59)   <- as written in Q6  (pattern 16 of 44 in this row)  fmt #,##0
        values: Q=412653
    R  =sum('2019 Nigeria targets and treatm'!AO39:AO40,'2019 Nigeria targets and treatm'!AO42,'2019 Nigeria targets and treatm'!AO44:AO45,'2019 Nigeria targets and treatm'!AO47,'2019 Nigeria targets and treatm'!AO50:AO56,'2019 Nigeria targets and treatm'!AO59)   <- as written in R6  (pattern 17 of 44 in this row)  fmt #,##0
        values: R=1167615
    S  =sumif('2019 Nigeria targets and treatm'!AW37:AW59,">0",'2019 Nigeria targets and treatm'!AO37:AO59)   <- as written in S6  (pattern 18 of 44 in this row)  fmt #,##0
        values: S=275483
    T  =sum('2019 Nigeria targets and treatm'!AV41,'2019 Nigeria targets and treatm'!AV43,'2019 Nigeria targets and treatm'!AV38)   <- as written in T6  (pattern 19 of 44 in this row)  fmt #,##0
        values: T=228932.0696
    U  =sumif('2019 Nigeria targets and treatm'!AP37:AP59,">0",'2019 Nigeria targets and treatm'!AV37:AV59)   <- as written in U6  (pattern 20 of 44 in this row)  fmt #,##0
        values: U=275482.3724
    Z  =sum('2022 Nigeria targets and treatm'!CM43,'2022 Nigeria targets and treatm'!CM45:CM49,'2022 Nigeria targets and treatm'!CM52,'2022 Nigeria targets and treatm'!CM54:CM56,'2022 Nigeria targets and treatm'!CM58:CM61,'2022 Nigeria targets and treatm'!CM64)   <- as written in Z6  (pattern 21 of 44 in this row)  fmt #,##0
        values: Z=1281718
    AA  =sumif('2022 Nigeria targets and treatm'!CR42:CR64,">0",'2022 Nigeria targets and treatm'!CM42:CM64)   <- as written in AA6  (pattern 22 of 44 in this row)  fmt #,##0
        values: AA=83923
    AB  =sum('2022 Nigeria targets and treatm'!CQ42,'2022 Nigeria targets and treatm'!CQ44,'2022 Nigeria targets and treatm'!CQ50,'2022 Nigeria targets and treatm'!CQ53,'2022 Nigeria targets and treatm'!CQ57)   <- as written in AB6  (pattern 23 of 44 in this row)  fmt #,##0
        values: AB=513813
    AC  ='2022 Nigeria targets and treatm'!CQ51   <- as written in AC6  (pattern 24 of 44 in this row)  fmt #,##0
        values: AC=83923
    AD  ='2019 Nigeria targets and treatm'!S98   <- as written in AD6  (pattern 25 of 44 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: AD=2029929.142
    AE  ='2019 Nigeria targets and treatm'!AB98   <- as written in AE6  (pattern 26 of 44 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: AE=901993.5334
    AF  =sumif('2021 Nigeria targets and treatm'!AN66:AN98, "1", '2021 Nigeria targets and treatm'!AO66:AO98)   <- as written in AF6  (pattern 27 of 44 in this row)
        values: AF=0
    AG  =sumif('2019 Nigeria targets and treatm'!AW65:AW97,">0",'2019 Nigeria targets and treatm'!AO65:AO97)   <- as written in AG6  (pattern 28 of 44 in this row)  fmt #,##0
        values: AG=768549
    AH  =sum('2019 Nigeria targets and treatm'!AV68,'2019 Nigeria targets and treatm'!AV70:AV78,'2019 Nigeria targets and treatm'!AV81:AV83,'2019 Nigeria targets and treatm'!AV85:AV86,'2019 Nigeria targets and treatm'!AV88,'2019 Nigeria targets and treatm'!AV91:AV92,'2019 Nigeria targets and treatm'!AV95,'2019 Nigeria targets and treatm'!AV97)   <- as written in AH6  (pattern 29 of 44 in this row)  fmt #,##0
        values: AH=1156134
    AI  =sumif('2019 Nigeria targets and treatm'!AP65:AP97,">0",'2019 Nigeria targets and treatm'!AV65:AV97)   <- as written in AI6  (pattern 30 of 44 in this row)  fmt #,##0
        values: AI=924542
    AL  =sumif('2021 Nigeria targets and treatm'!BV66:BV98, "1", '2021 Nigeria targets and treatm'!BW66:BW98)   <- as written in AL6  (pattern 31 of 44 in this row)  fmt #,##0
        values: AL=0
    AM  =sumif('2021 Nigeria targets and treatm'!BV66:BV98, "2", '2021 Nigeria targets and treatm'!BW66:BW98)   <- as written in AM6  (pattern 32 of 44 in this row)  fmt #,##0
        values: AM=807457
    AN  =sumif('2021 Nigeria targets and treatm'!BV66:BV98, "1", '2021 Nigeria targets and treatm'!CC66:CC98)   <- as written in AN6  (pattern 33 of 44 in this row)  fmt #,##0
        values: AN=1169735
    AO  =sumif('2021 Nigeria targets and treatm'!BV66:BV98,"2",'2021 Nigeria targets and treatm'!CC66:CC98)   <- as written in AO6  (pattern 34 of 44 in this row)  fmt #,##0
        values: AO=971348
    AR  ='2019 Nigeria targets and treatm'!R123   <- as written in AR6  (pattern 35 of 44 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: AR=1369644.541
    AS  ='2019 Nigeria targets and treatm'!AB123   <- as written in AS6  (pattern 36 of 44 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: AS=262211.683
    AT  =sum('2019 Nigeria targets and treatm'!AO108,'2019 Nigeria targets and treatm'!AO110,'2019 Nigeria targets and treatm'!AO112:AO117,'2019 Nigeria targets and treatm'!AO121)   <- as written in AT6  (pattern 37 of 44 in this row)  fmt #,##0
        values: AT=396467
    AU  =sumif('2019 Nigeria targets and treatm'!BA103:BA122,">0",'2019 Nigeria targets and treatm'!AO103:AO121)   <- as written in AU6  (pattern 38 of 44 in this row)  fmt #,##0
        values: AU=137901
    AV  =sum('2019 Nigeria targets and treatm'!AV103:AV107,'2019 Nigeria targets and treatm'!AV109,'2019 Nigeria targets and treatm'!AV118:AV119,'2019 Nigeria targets and treatm'!AV122)   <- as written in AV6  (pattern 39 of 44 in this row)  fmt #,##0
        values: AV=701371
    AW  =sumif('2019 Nigeria targets and treatm'!AT103:AT122,">0",'2019 Nigeria targets and treatm'!AV103:AV122)   <- as written in AW6  (pattern 40 of 44 in this row)  fmt #,##0
        values: AW=137901
    BD  ='2021 Nigeria targets and treatm'!BW149   <- as written in BD6  (pattern 41 of 44 in this row)  fmt #,##0
        values: BD=1333166
    BE  entered values: BE=0
    BF  =sum('2022 Nigeria targets and treatm'!CR136,'2022 Nigeria targets and treatm'!CR141,'2022 Nigeria targets and treatm'!CR149)   <- as written in BF6  (pattern 42 of 44 in this row)  fmt #,##0
        values: BF=429676
    BG  =sum('2022 Nigeria targets and treatm'!CV134,'2022 Nigeria targets and treatm'!CV137:CV139,'2022 Nigeria targets and treatm'!CV146:CV147,'2022 Nigeria targets and treatm'!CV151)   <- as written in BG6  (pattern 43 of 44 in this row)  fmt #,##0
        values: BG=900818
    BH  =sum('2022 Nigeria targets and treatm'!CV136,'2022 Nigeria targets and treatm'!CV141,'2022 Nigeria targets and treatm'!CV149)   <- as written in BH6  (pattern 44 of 44 in this row)  fmt #,##0
        values: BH=429676
    V:Y,AJ:AK,AP:AQ,AX:BC  EMPTY (no value, no formula)
[7] A="Coverage rate from survey" | B:H="N/A" | M:O="N/A" | T:U="N/A" | AD="N/A" | AF:AG="N/A" | AL:AM="N/A" | AR:AS="N/A" | AV:AW="N/A" | BE="N/A"
    I:J,L,P:Q,Z:AC,AE,BF:BH  entered values: I=0.77, J=0.77, L=0.64, P=0.88, Q=0.88, Z=0.85, AA=0.85, AB=0.85, AC=0.85, AE=0.68, BF=0.52, BG=0.52, BH=0.52  fmt 0%
    K  =(0.81*1048+0.85*795)/sum(1048,795)   <- as written in K7  (pattern 1 of 6 in this row)  fmt 0%
        values: K=0.8272544764
    R:S  =(0.66*705+0.87*650)/sum(705,650)   <- as written in R7  (pattern 2 of 6 in this row)  fmt 0%
        values: R=0.7607380074, S=0.7607380074
    AH:AI  =(0.71*865+0.63*855+0.91*747+0.93*745)/sum(865,855,747,745)   <- as written in AH7  (pattern 3 of 6 in this row)  fmt 0%
        values: AH=0.78624533, AI=0.78624533
    AN:AO  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1rvdlW8zYqVWeC_boJpYBxSWu2AFc7rtUsqtbnmEwHZs/", "'Results (Nigeria, Pakistan, Kenya 2021 CV)'!G17")   <- Google-only formula recovered from the export wrapper, as in AN7; the stored result is all the export keeps  (pattern 4 of 6 in this row)  fmt 0%
        values: AN=0.784993855, AO=0.784993855
    AT:AU  =(0.8*1108+0.76*1079)/sum(1108,1079)   <- as written in AT7  (pattern 5 of 6 in this row)  fmt 0%
        values: AT=0.7802652035, AU=0.7802652035
    BD  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1rvdlW8zYqVWeC_boJpYBxSWu2AFc7rtUsqtbnmEwHZs/", "'Results (Nigeria, Pakistan, Kenya 2021 CV)'!G15")   <- Google-only formula recovered from the export wrapper, as in BD7; the stored result is all the export keeps  (pattern 6 of 6 in this row)  fmt 0.00%
        values: BD=0.5945803602
    V:Y,AJ:AK,AP:AQ,AX:BC  EMPTY (no value, no formula)
[8] A="Adjustment factor" | BE="N/A"
    B:H,M:O,T:U,AD,AF:AG,AR:AS,AV:AW  =median($K$8,$P$8:$S$8,$AE$8,$AH$8:$AI$8,$AT$8:$AU$8,$I$8:$J$8)   <- as written in B8  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.9976933053, C=0.9976933053, D=0.9976933053, E=0.9976933053, F=0.9976933053, G=0.9976933053, H=0.9976933053, M=0.9976933053, N=0.9976933053, O=0.9976933053, T=0.9976933053, U=0.9976933053, AD=0.9976933053, AF=0.9976933053, AG=0.9976933053, AR=0.9976933053, AS=0.9976933053, AV=0.9976933053, AW=0.9976933053
    I:L,P:S,Z:AC,AE,AH:AI,AN:AO,AT:AU,BD,BF:BH  =1-((I5/I6)-(I7))/(I5/I6)   <- as written in I8  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: I=0.8655941792, J=1.082247541, K=0.919072677, L=0.7344317884, P=1.143079846, Q=1.213287894, R=1.013203435, S=0.9821831753, Z=0.9223553386, AA=0.9907576389, AB=1.132442184, AC=1.111510954, AE=0.8193051601, AH=1.083752456, AI=0.9584734793, AN=0.9657720172, AO=0.8919510698, AT=0.9352797967, AU=1.243290717, BD=1.501248689, BF=0.5274786583, BG=0.5855521943, BH=0.5750289404
    AL:AM  =median($K$8,$P$8:$S$8,$AE$8,$AH$8:$AI$8,$AT$8:$AU$8,$I$8:$J$8, $AN$8:$AO$8, $BD$8)   <- as written in AL8  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: AL=0.9821831753, AM=0.9821831753
    V:Y,AJ:AK,AP:AQ,AX:BC  EMPTY (no value, no formula)
[9] A="Adjusted number of children dewormed"
    B:U,Z:AI,AL:AO,AR:AW,BF:BH  =B5*B8   <- as written in B9  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=491170.9497, C=590735.2038, D=70412.20502, E=45819.06505, F=67374.22891, G=447079.3401, H=72262.92611, I=52016.15101, J=55800.68322, K=546415.3596, L=389511.04, M=1281438.279, N=774810.6163, O=340925.7701, P=250888.88, Q=363134.64, R=888249.1085, S=209570.3885, T=177042.6724, U=221112.7811, Z=1089460.3, AA=71334.55, AB=436741.05, AC=71334.55, AD=974687.4954, AE=613355.6027, AF=0, AG=753415.0834, AH=909004.9584, AI=726916.8299, AL=0, AM=630440.79, AN=918234.787, AO=762502.211, AR=409084.186, AS=166293.5247, AT=309349.4044, AU=107599.3518, AV=468202.5028, AW=77839.03399, BF=223431.52, BG=468425.36, BH=223431.52
    BD  =(sumif('2021 Nigeria targets and treatm'!BV129:BV148, "1",'2021 Nigeria targets and treatm'!BX129:BX148)+sum(sumif('2021 Nigeria targets and treatm'!BV129:BV148, "2",'2021 Nigeria targets and treatm'!BX129:BX148)/2))*BD8   <- as written in BD9  (pattern 2 of 2 in this row)  fmt #,##0
        values: BD=686331.8683
    BE  entered values: BE=0  fmt #,##0
    V:Y,AJ:AK,AP:AQ,AX:BC  EMPTY (no value, no formula)
[11] A="Sources" | B="Nigeria targets and treatment numbers' sheet" | M="Nigeria targets and treatment numbers' sheet" | V="Cost per Child Analysis Guide 2020: Deworm the World Initiative, p. 14 (unpublished)" | X="Cost per Child Analysis Guide 2021: Deworm the World Initiative, p. 18." | Z="Deworm the World monitoring summary [2023] (unpublished)" [note] | AJ="Cost per Child Analysis Guide 2020: Deworm the World Initiative (unpublished)" | AL="Cost per Child Analysis Guide 2021: Deworm the World Initiative." | AX="Cost per Child Analysis Guide 2020: Deworm the World Initiative (unpublished)" | AZ="Cost per Child Analysis Guide 2021: Deworm the World Initiative." | BD="Deworm the World monitoring summary [2022], 'Results (Nigeria, Pakistan, Kenya 2021 CV)' sheet" | BF="Deworm the World monitoring summary [2023] (unpublished)" [note]
[12] K="Deworm the World monitoring summary [2020]" | L="Deworm the World monitoring summary [2023] (unpublished)" [note] | R="Deworm the World monitoring summary [2020]" | AF="Deworm the World monitoring summary [2020]" | AL="Deworm the World monitoring summary [2022], 'Results (Nigeria, Pakistan, Kenya 2021 CV)' sheet" | AT="Deworm the World monitoring summary [2020]" | BD="Nigeria targets and treatment numbers' sheet"
    I:J,P,AE  =HYPERLINK("https://docs.google.com/spreadsheets/d/12szMyVeL4pnm5V3d99nNuSLNcTKiTksbcbX8fg0bFMw/edit?usp=sharing","Deworm the World monitoring summary [2019]")   <- as written in I12
        values: I=Deworm the World monitoring summary [201…, J=Deworm the World monitoring summary [201…, P=Deworm the World monitoring summary [201…, AE=Deworm the World monitoring summary [201…
    M:O,Q,S:AD  EMPTY (no value, no formula)
[13] AD="Nigeria targets and treatment numbers' sheet" | AR="Nigeria targets and treatment numbers' sheet"
```
