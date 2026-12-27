# Baseline Data Representation

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="There is a narrative accompanying the analysis in this workbook called the DSW Baseline Data Report."
[4] B="Malawi"
[5] B="Cluster" | C="Likangala" | F="Domasi" | G="Mayaka" | H="Thondwe" | I="Chingale" | J="Matawale" | K="City" | L="Total"
[6] B="Installation Round" | C="Zomba 1" | D="Zomba 2" | E="Zomba 3" | F="Zomba 4" | G="Zomba 5" | H="Zomba 6" | I="Zomba 7" | J="Zomba 8" | K="Zomba 9"
[7] B="Year(s) of installation (pulled from dispenser database)" | E:F="2014-2016" | G:H="2015-2016"
    C:D,I:K  entered values: C=2013, D=2014, I=2015, J=2015, K=2016
[8] B="Number of water points listed for installation (estimate based on dispenser database)"
    C:E,H:K  entered values: C=21, D=64, E=589, H=671, I=512, J=235, K=236
    F  =739-10   <- as written in F8  (pattern 1 of 3 in this row)
        values: F=729
    G  =763-12   <- as written in G8  (pattern 2 of 3 in this row)
        values: G=751
    L  =sumif(C8:K8,"<>n/a")   <- as written in L8  (pattern 3 of 3 in this row)
        values: L=3808
[9] B="Number of water points installed through the end 2016 (per the dispenser database)"
    C:K  entered values: C=21, D=64, E=589, F=729, G=751, H=671, I=511, J=235, K=235
    L  =sumif(C9:K9,"<>n/a")   <- as written in L9
        values: L=3806
[10] B="Number of water points sampled" | C="n/a" | E:K="n/a"
    D  entered values: D=15
    L  =sumif(C10:K10,"<>n/a")   <- as written in L10
        values: L=15
[11] B="Number of water points interviewed" | C="n/a" | E:K="n/a"
    D  entered values: D=15
    L  =sumif(C11:K11,"<>n/a")   <- as written in L11
        values: L=15
[12] B="Number of households interviewed" | C="n/a" | E:K="n/a"
    D  entered values: D=117
    L  =sumif(C12:K12,"<>n/a")   <- as written in L12
        values: L=117
[14] B="Uganda"
[15] B="District" | C="Kibuku" | D="Budaka" | E="Manafwa" | F="Namisindwa" | G="Mbale" | H="Sironko" | I="Namutumba" | J="Butaleja" | K="Pallisa" | L="Butebo" | M="Tororo" | N="Total"
[16] B="Installation Round" | C="Kibuku" | E="Manafwa" | G="Mbale" | H="Sironko" | I="Namutumba" | J="Butaleja" | K="Pallisa" | M="Tororo"
[17] B="Year(s) of installation (pulled from dispenser database)" | C="2012-2014" | D="2013-2014" | G="2014-2015" | I:J="2014-2015" | M="2015-2016"
    E,H,K:L  entered values: E=2014, H=2014, K=2015, L=2015
    F  EMPTY (no value, no formula)
[18] B="Number of water points listed for installation (estimate based on dispenser database)"
    C  =367-3   <- as written in C18  (pattern 1 of 6 in this row)
        values: C=364
    D  =500-5   <- as written in D18  (pattern 2 of 6 in this row)
        values: D=495
    E:F,J:M  entered values: E=400, F=577, J=438, K=521, L=328, M=700
    G  =917-11   <- as written in G18  (pattern 3 of 6 in this row)
        values: G=906
    H  =785-16   <- as written in H18  (pattern 4 of 6 in this row)
        values: H=769
    I  =477-3   <- as written in I18  (pattern 5 of 6 in this row)
        values: I=474
    N  =sumif(C18:M18,"<>n/a")   <- as written in N18  (pattern 6 of 6 in this row)
        values: N=5972
[19] B="Number of water points installed through the end 2016 (per the dispenser database)"
    C,E:F  entered values: C=362, E=400, F=576
    D  =D18-15   <- as written in D19  (pattern 1 of 9 in this row)
        values: D=480
    G  =G18-43   <- as written in G19  (pattern 2 of 9 in this row)
        values: G=863
    H  =H18-37   <- as written in H19  (pattern 3 of 9 in this row)
        values: H=732
    I  =I18-27   <- as written in I19  (pattern 4 of 9 in this row)
        values: I=447
    J  =J18-39   <- as written in J19  (pattern 5 of 9 in this row)
        values: J=399
    K  =K18-7   <- as written in K19  (pattern 6 of 9 in this row)
        values: K=514
    L  =L18-16   <- as written in L19  (pattern 7 of 9 in this row)
        values: L=312
    M  =M18-54   <- as written in M19  (pattern 8 of 9 in this row)
        values: M=646
    N  =sumif(C19:M19,"<>n/a")   <- as written in N19  (pattern 9 of 9 in this row)
        values: N=5731
[20] B="Number of water points sampled" | C:D="n/a" | E="not able to locate" | G:N="n/a"
[21] B="Number of water points interviewed" | C:D="n/a" | G:M="n/a"
    E  entered values: E=49
    N  =sumif(C21:M21,"<>n/a")   <- as written in N21
        values: N=49
[22] B="Number of households interviewed" | C:D="n/a" | G:M="n/a"
    E  entered values: E=393
    N  =sumif(C22:M22,"<>n/a")   <- as written in N22
        values: N=393
[24] B="Kenya"
[25] B="County" | C="Busia" | D:E="Kakamega" | F="Bungoma" | G="Vihiga" | H="Busia" | I="Bungoma" | J="Kakamega" | K="Bungoma" | L="Kakamega" | M:O="Siaya" | P="Kilifi" | Q="Kakamega" | R="Vihiga" | S="Kakamega" | T="Busia" | U="Migori" | V="Homabay" | W:X="Migori" | Y="Bungoma" | AA:AC="Busia" | AD="Uasin Gishu" | AF:AG="Homabay" | AH:AI="Trans Nzoia" | AJ="Bungoma" | AK="Kakamega" | AL="Total"
[26] B="Installation rounds" | C="BSA" | E="1AF" | H="KKM*" | K="KKM2*" | N="UJA" | O="SYA" | P="KLF" | Q="VHG" | S="LGR" | T="BSA2" | U="MGR" | V="RNG" | X="KRA" | Y="BGM" | Z="BGM2" | AA="AMG" | AB="BSA3" | AC="BSA4" | AD="UGS*" | AE="UGS5*" | AF="HMB2" | AG="HMB3" | AH="TNZ2" | AI="TNZ3" | AJ="WSB/WASH 75"
[27] B="Year(s) of installation (pulled from dispenser database)" | C="2010-2016" | D="2009-2011, 2014-2015" | E="2010-2016" | G="2011-2014" | I="2012, 2014" | J="2009, 2011-2016" | L="2010-2016" | N="2012-2014, 2016" | O="2010, 2012-2016" | Q="2011-2014, 2016" | R="2011-2014, 2017" | T="2008, 2010, 2014-2016" | U:V="2014-2015" | X="2014-2015" | Y="2011, 2013-2015" | Z="2015-2016" | AG:AH="2015-2016" | AJ="2013-2016"
    F,H,K,M,P,S,W,AA:AF,AI  entered values: F=2010, H=2011, K=2011, M=2013, P=2014, S=2014, W=2014, AA=2015, AB=2015, AC=2015, AD=2015, AE=2015, AF=2015, AI=2015
[28] B="Number of water points listed for installation (estimate based on dispenser database)"
    C  =277-4   <- as written in C28  (pattern 1 of 27 in this row)  fmt #,##0
        values: C=273
    D  entered values: D=27  fmt #,##0
    E  =986-17   <- as written in E28  (pattern 2 of 27 in this row)  fmt #,##0
        values: E=969
    F:I,K,M,P  entered values: F=15, G=33, H=26, I=13, K=2, M=16, P=85
    J  =189-44   <- as written in J28  (pattern 3 of 27 in this row)
        values: J=145
    L  =1383-4   <- as written in L28  (pattern 4 of 27 in this row)
        values: L=1379
    N  =1182-2   <- as written in N28  (pattern 5 of 27 in this row)
        values: N=1180
    O  =2081-143   <- as written in O28  (pattern 6 of 27 in this row)
        values: O=1938
    Q  =51-1   <- as written in Q28  (pattern 7 of 27 in this row)
        values: Q=50
    R  =1768-3   <- as written in R28  (pattern 8 of 27 in this row)
        values: R=1765
    S  =1444-1   <- as written in S28  (pattern 9 of 27 in this row)
        values: S=1443
    T  =1073-10   <- as written in T28  (pattern 10 of 27 in this row)
        values: T=1063
    U  =1067-5   <- as written in U28  (pattern 11 of 27 in this row)
        values: U=1062
    V  =773-10   <- as written in V28  (pattern 12 of 27 in this row)
        values: V=763
    W  =865-5   <- as written in W28  (pattern 13 of 27 in this row)
        values: W=860
    X  =718-5   <- as written in X28  (pattern 14 of 27 in this row)
        values: X=713
    Y  =225   <- as written in Y28  (pattern 15 of 27 in this row)
        values: Y=225
    Z  =761-5   <- as written in Z28  (pattern 16 of 27 in this row)
        values: Z=756
    AA  =504-10   <- as written in AA28  (pattern 17 of 27 in this row)
        values: AA=494
    AB  =1073-4   <- as written in AB28  (pattern 18 of 27 in this row)
        values: AB=1069
    AC  =215   <- as written in AC28  (pattern 19 of 27 in this row)
        values: AC=215
    AD  =457-1   <- as written in AD28  (pattern 20 of 27 in this row)
        values: AD=456
    AF  =409-3   <- as written in AF28  (pattern 21 of 27 in this row)
        values: AF=406
    AG  =420-1   <- as written in AG28  (pattern 22 of 27 in this row)
        values: AG=419
    AH  =697-2   <- as written in AH28  (pattern 23 of 27 in this row)
        values: AH=695
    AI  =529-3   <- as written in AI28  (pattern 24 of 27 in this row)
        values: AI=526
    AJ  =525-5   <- as written in AJ28  (pattern 25 of 27 in this row)
        values: AJ=520
    AK  =717-4   <- as written in AK28  (pattern 26 of 27 in this row)
        values: AK=713
    AL  =sumif(C28:AK28,"<>n/a")   <- as written in AL28  (pattern 27 of 27 in this row)
        values: AL=20314
    AE  EMPTY (no value, no formula)
[29] B="Number of water points installed through the end 2016 (per the dispenser database)"
    C,X  =C28-5   <- as written in C29  (pattern 1 of 22 in this row)  fmt #,##0
        values: C=268, X=708
    D  =D28-0   <- as written in D29  (pattern 2 of 22 in this row)  fmt #,##0
        values: D=27
    E  =E28-3   <- as written in E29  (pattern 3 of 22 in this row)  fmt #,##0
        values: E=966
    F:I,K,M,P  entered values: F=15, G=33, H=26, I=12, K=2, M=16, P=85
    J  =J28-2   <- as written in J29  (pattern 4 of 22 in this row)
        values: J=143
    L  =L28-12   <- as written in L29  (pattern 5 of 22 in this row)
        values: L=1367
    N  =N28-16   <- as written in N29  (pattern 6 of 22 in this row)
        values: N=1164
    O,W  =O28-19   <- as written in O29  (pattern 7 of 22 in this row)
        values: O=1919, W=841
    Q  =Q28   <- as written in Q29  (pattern 8 of 22 in this row)
        values: Q=50
    R,AC  =R28-1   <- as written in R29  (pattern 9 of 22 in this row)
        values: R=1764, AC=214
    S  =S28-13   <- as written in S29  (pattern 10 of 22 in this row)
        values: S=1430
    T  =T28-22   <- as written in T29  (pattern 11 of 22 in this row)
        values: T=1041
    U:V  =U28-11   <- as written in U29  (pattern 12 of 22 in this row)
        values: U=1051, V=752
    Y,AF,AK  =Y28-4   <- as written in Y29  (pattern 13 of 22 in this row)
        values: Y=221, AF=402, AK=709
    Z  =Z28-57   <- as written in Z29  (pattern 14 of 22 in this row)
        values: Z=699
    AA  =AA28-8   <- as written in AA29  (pattern 15 of 22 in this row)
        values: AA=486
    AB  =AB28-10   <- as written in AB29  (pattern 16 of 22 in this row)
        values: AB=1059
    AD  =AD28-23   <- as written in AD29  (pattern 17 of 22 in this row)
        values: AD=433
    AG  =AG28-17   <- as written in AG29  (pattern 18 of 22 in this row)
        values: AG=402
    AH  =AH28-20   <- as written in AH29  (pattern 19 of 22 in this row)
        values: AH=675
    AI  =AI28-6   <- as written in AI29  (pattern 20 of 22 in this row)
        values: AI=520
    AJ  =AJ28-7   <- as written in AJ29  (pattern 21 of 22 in this row)
        values: AJ=513
    AL  =sumif(C29:AK29,"<>n/a")   <- as written in AL29  (pattern 22 of 22 in this row)
        values: AL=20013
    AE  EMPTY (no value, no formula)
[30] B="Number of dispensers installed to date (used for weighting in analysis)"
    C,E,H,N:Q,S:V,X:AD,AF:AJ  entered values: C=346, E=1086, H=1703, N=1210, O=2142, P=85, Q=1826, S=1488, T=1204, U=1158, V=1737, X=728, Y=226, Z=808, AA=578, AB=1193, AC=252, AD=473, AF=449, AG=448, AH=706, AI=553, AJ=1384
    AL  =sumif(C30:AK30,"<>n/a")   <- as written in AL30
        values: AL=21783
    D,F:G,I:M,R,W,AE,AK  EMPTY (no value, no formula)
[31] B="Number of water points sampled" | C="n/a" | E:G="n/a" | N:Q="n/a" | S="not able to locate" | U:V="not able to locate" | Y="n/a" | Z:AA="not able to locate" | AC="n/a" | AD="not able to locate" | AF:AG="n/a" | AH:AJ="not able to locate" | AL="n/a"
    H,T,X,AB  entered values: H=10, T=10, X=10, AB=10
    I:M,R,W  EMPTY (no value, no formula)
[32] B="Number of water points interviewed" | C="n/a" | E:G="n/a" | N:Q="n/a" | Y="n/a" | AC="n/a" | AF:AG="n/a"
    H,S:V,X,Z:AB,AD,AH:AJ  entered values: H=10, S=25, T=9, U=10, V=18, X=7, Z=10, AA=10, AB=10, AD=9, AH=5, AI=7, AJ=13
    AL  =sumif(C32:AK32,"<>n/a")   <- as written in AL32
        values: AL=143
    I:M,R,W,AE,AK  EMPTY (no value, no formula)
[33] B="Number of households interviewed" | C="n/a" | E:G="n/a" | N:Q="n/a" | Y="n/a" | AC="n/a" | AF:AG="n/a"
    H,S:V,X,Z:AB,AD,AH:AJ  entered values: H=80, S=197, T=72, U=74, V=118, X=58, Z=78, AA=78, AB=78, AD=52, AH=28, AI=49, AJ=105
    AL  =sumif(C33:AK33,"<>n/a")   <- as written in AL33
        values: AL=1067
    I:M,R,W,AE,AK  EMPTY (no value, no formula)
[37] B="*These installation rounds were combined because the data was collected together in the same sample."
[38] B="Note: All data from the database was pulled in August 2021."
```
