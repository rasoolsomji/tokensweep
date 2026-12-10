# Confidence intervals

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] F="Chad" | I="Cote d'Ivoire" | L="DRC" | O="DRC" | R="DRC" | U="Nigeria" | X="Nigeria" | AA="Zambia" | AD="Nigeria" | AG="Nigeria" | AJ="Nigeria" | AM="Nigeria" | AP="Nigeria" | AS="Nigeria" | AV="Nigeria" | AY="Nigeria" | BB="Nigeria" | BE="Nigeria" | BH="Nigeria" | BK="Nigeria" | BN="Nigeria"
[3] A="Simple CEA" | O="Ituri" | R="Kasai Oriental" | U="GF states" | X="PMI states" | AD="Abia" | AG="Anambra" | AJ="Bayelsa" | AM="Borno" | AP="Edo" | AS="Ekiti" | AV="Enugu" | AY="FCT" | BB="Imo" | BE="Kogi" | BH="Lagos" | BK="Ondo" | BN="Rivers"
[4] F="25th" | G="Best guess" | H="75th" | I="25th" | J="Best guess" | K="75th" | L="25th" | M="Best guess" | N="75th" | O="25th" | P="Best guess" | Q="75th" | R="25th" | S="Best guess" | T="75th" | U="25th" | V="Best guess" | W="75th" | X="25th" | Y="Best guess" | Z="75th" | AA="25th" | AB="Best guess" | AC="75th" | AD="25th" | AE="Best guess" | AF="75th" | AG="25th" | AH="Best guess" | AI="75th" | AJ="25th" | AK="Best guess" | AL="75th" | AM="25th" | AN="Best guess" | AO="75th" | AP="25th" | AQ="Best guess" | AR="75th" | AS="25th" | AT="Best guess" | AU="75th" | AV="25th" | AW="Best guess" | AX="75th" | AY="25th" | AZ="Best guess" | BA="75th" | BB="25th" | BC="Best guess" | BD="75th" | BE="25th" | BF="Best guess" | BG="75th" | BH="25th" | BI="Best guess" | BJ="75th" | BK="25th" | BL="Best guess" | BM="75th" | BN="25th" | BO="Best guess" | BP="75th"
[5] A="Final cost-effectiveness estimate (pulled from "Main calcs" sheet)"
    F  ='Main CEA'!I239   <- as written in F5  (pattern 1 of 21 in this row)  fmt #,##0.0
        values: F=14.52683054
    I  ='Main CEA'!J239   <- as written in I5  (pattern 2 of 21 in this row)  fmt #,##0.0
        values: I=15.40929352
    L  ='Main CEA'!K239   <- as written in L5  (pattern 3 of 21 in this row)  fmt #,##0.0
        values: L=16.31792191
    O  ='Main CEA'!L239   <- as written in O5  (pattern 4 of 21 in this row)  fmt #,##0.0
        values: O=17.46647272
    R  ='Main CEA'!M239   <- as written in R5  (pattern 5 of 21 in this row)  fmt #,##0.0
        values: R=13.7276516
    U  ='Main CEA'!N239   <- as written in U5  (pattern 6 of 21 in this row)  fmt #,##0.0
        values: U=23.88780109
    X  ='Main CEA'!O239   <- as written in X5  (pattern 7 of 21 in this row)  fmt #,##0.0
        values: X=15.23918852
    AA  ='Main CEA'!P239   <- as written in AA5  (pattern 8 of 21 in this row)  fmt #,##0.0
        values: AA=8.24394875
    AD  ='Main CEA'!Q239   <- as written in AD5  (pattern 9 of 21 in this row)  fmt #,##0.0
        values: AD=19.48647881
    AG  ='Main CEA'!R239   <- as written in AG5  (pattern 10 of 21 in this row)  fmt #,##0.0
        values: AG=7.089429813
    AJ  ='Main CEA'!S239   <- as written in AJ5  (pattern 11 of 21 in this row)  fmt #,##0.0
        values: AJ=14.57148898
    AM  ='Main CEA'!T239   <- as written in AM5  (pattern 12 of 21 in this row)  fmt #,##0.0
        values: AM=18.03925933
    AP  ='Main CEA'!U239   <- as written in AP5  (pattern 13 of 21 in this row)  fmt #,##0.0
        values: AP=9.861695031
    AS  ='Main CEA'!V239   <- as written in AS5  (pattern 14 of 21 in this row)  fmt #,##0.0
        values: AS=15.12989594
    AV  ='Main CEA'!W239   <- as written in AV5  (pattern 15 of 21 in this row)  fmt #,##0.0
        values: AV=9.489055484
    AY  ='Main CEA'!X239   <- as written in AY5  (pattern 16 of 21 in this row)  fmt #,##0.0
        values: AY=14.90790508
    BB  ='Main CEA'!Y239   <- as written in BB5  (pattern 17 of 21 in this row)  fmt #,##0.0
        values: BB=9.908934222
    BE  ='Main CEA'!Z239   <- as written in BE5  (pattern 18 of 21 in this row)  fmt #,##0.0
        values: BE=18.45043611
    BH  ='Main CEA'!AA239   <- as written in BH5  (pattern 19 of 21 in this row)  fmt #,##0.0
        values: BH=5.976111583
    BK  ='Main CEA'!AB239   <- as written in BK5  (pattern 20 of 21 in this row)  fmt #,##0.0
        values: BK=11.28997602
    BN  ='Main CEA'!AC239   <- as written in BN5  (pattern 21 of 21 in this row)  fmt #,##0.0
        values: BN=13.44414222
    G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z,AB:AC,AE:AF,AH:AI,AK:AL,AN:AO,AQ:AR,AT:AU,AW:AX,AZ:BA,BC:BD,BF:BG,BI:BJ,BL:BM  EMPTY (no value, no formula)
[6] A="Uncertainty level about each input"
[8] C="Under-five mortality benefits"
[9] E="Cost per person under age five reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP  entered values: F=-0.25, H=0.25, I=-0.25, K=0.25, L=-0.25, N=0.25, O=-0.25, Q=0.25, R=-0.25, T=0.25, U=-0.25, W=0.25, X=-0.25, Z=0.25, AA=-0.25, AC=0.25, AD=-0.25, AF=0.25, AG=-0.25, AI=0.25, AJ=-0.25, AL=0.25, AM=-0.25, AO=0.25, AP=-0.25, AR=0.25, AS=-0.25, AU=0.25, AV=-0.25, AX=0.25, AY=-0.25, BA=0.25, BB=-0.25, BD=0.25, BE=-0.25, BG=0.25, BH=-0.25, BJ=0.25, BK=-0.25, BM=0.25, BN=-0.25, BP=0.25  fmt 0%
[10] E="Proportion of reached children who would have slept under ITNs in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP  entered values: F=-0.35, H=0.35, I=-0.35, K=0.35, L=-0.25, N=0.25, O=-0.35, Q=0.35, R=-0.35, T=0.35, U=-0.35, W=0.35, X=-0.35, Z=0.35, AA=-0.35, AC=0.35, AD=-0.35, AF=0.35, AG=-0.35, AI=0.35, AJ=-0.35, AL=0.35, AM=-0.35, AO=0.35, AP=-0.35, AR=0.35, AS=-0.35, AU=0.35, AV=-0.35, AX=0.35, AY=-0.35, BA=0.35, BB=-0.35, BD=0.35, BE=-0.35, BG=0.35, BH=-0.35, BJ=0.35, BK=-0.35, BM=0.35, BN=-0.35, BP=0.35  fmt 0%
[11] E="Years of effective coverage provided by nets" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP  entered values: F=-0.3, H=0.3, I=-0.3, K=0.3, L=-0.3, N=0.3, O=-0.3, Q=0.3, R=-0.3, T=0.3, U=-0.3, W=0.3, X=-0.3, Z=0.3, AA=-0.3, AC=0.3, AD=-0.3, AF=0.3, AG=-0.3, AI=0.3, AJ=-0.3, AL=0.3, AM=-0.3, AO=0.3, AP=-0.3, AR=0.3, AS=-0.3, AU=0.3, AV=-0.3, AX=0.3, AY=-0.3, BA=0.3, BB=-0.3, BD=0.3, BE=-0.3, BG=0.3, BH=-0.3, BJ=0.3, BK=-0.3, BM=0.3, BN=-0.3, BP=0.3  fmt 0%
[12] E="Malaria-attributable mortality rate among people under five" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP  entered values: F=-0.8, H=0.8, I=-0.8, K=0.8, L=-0.5, N=0.5, O=-0.6, Q=0.6, R=-0.6, T=0.6, U=-0.5, W=0.5, X=-0.5, Z=0.5, AA=-0.5, AC=0.5, AD=-0.5, AF=0.5, AG=-0.5, AI=0.5, AJ=-0.5, AL=0.5, AM=-0.5, AO=0.5, AP=-0.5, AR=0.5, AS=-0.5, AU=0.5, AV=-0.5, AX=0.5, AY=-0.5, BA=0.5, BB=-0.5, BD=0.5, BE=-0.5, BG=0.5, BH=-0.5, BJ=0.5, BK=-0.5, BM=0.5, BN=-0.5, BP=0.5  fmt 0%
[13] E="Effect of ITN distributions on deaths related to malaria" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP  entered values: F=-0.4, H=0.4, I=-0.4, K=0.4, L=-0.3, N=0.3, O=-0.2, Q=0.2, R=-0.2, T=0.2, U=-0.2, W=0.2, X=-0.2, Z=0.2, AA=-0.2, AC=0.2, AD=-0.2, AF=0.2, AG=-0.2, AI=0.2, AJ=-0.2, AL=0.2, AM=-0.2, AO=0.2, AP=-0.2, AR=0.2, AS=-0.2, AU=0.2, AV=-0.2, AX=0.2, AY=-0.2, BA=0.2, BB=-0.2, BD=0.2, BE=-0.2, BG=0.2, BH=-0.2, BJ=0.2, BK=-0.2, BM=0.2, BN=-0.2, BP=0.2  fmt 0%
[15] C="Adjustments for other benefits"
[16] E="Adjustment to account for mortalities averted among people age 5 and older" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP  entered values: F=-0.5, H=0.5, I=-0.5, K=0.5, L=-0.5, N=0.5, O=-0.5, Q=0.5, R=-0.5, T=0.5, U=-0.5, W=0.5, X=-0.5, Z=0.5, AA=-0.5, AC=0.5, AD=-0.5, AF=0.5, AG=-0.5, AI=0.5, AJ=-0.5, AL=0.5, AM=-0.5, AO=0.5, AP=-0.5, AR=0.5, AS=-0.5, AU=0.5, AV=-0.5, AX=0.5, AY=-0.5, BA=0.5, BB=-0.5, BD=0.5, BE=-0.5, BG=0.5, BH=-0.5, BJ=0.5, BK=-0.5, BM=0.5, BN=-0.5, BP=0.5  fmt 0%
[17] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP  entered values: F=-0.55, H=0.55, I=-0.55, K=0.55, L=-0.55, N=0.55, O=-0.55, Q=0.55, R=-0.55, T=0.55, U=-0.55, W=0.55, X=-0.55, Z=0.55, AA=-0.55, AC=0.55, AD=-0.55, AF=0.55, AG=-0.55, AI=0.55, AJ=-0.55, AL=0.55, AM=-0.55, AO=0.55, AP=-0.55, AR=0.55, AS=-0.55, AU=0.55, AV=-0.55, AX=0.55, AY=-0.55, BA=0.55, BB=-0.55, BD=0.55, BE=-0.55, BG=0.55, BH=-0.55, BJ=0.55, BK=-0.55, BM=0.55, BN=-0.55, BP=0.55  fmt 0%
[19] C="Additional adjustments"
[20] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP  entered values: F=-0.2, H=0.2, I=-0.2, K=0.2, L=-0.3, N=0.3, O=-0.2, Q=0.2, R=-0.2, T=0.2, U=-0.25, W=0.25, X=-0.25, Z=0.25, AA=-0.35, AC=0.35, AD=-0.35, AF=0.35, AG=-0.35, AI=0.35, AJ=-0.35, AL=0.35, AM=-0.35, AO=0.35, AP=-0.35, AR=0.35, AS=-0.35, AU=0.35, AV=-0.35, AX=0.35, AY=-0.35, BA=0.35, BB=-0.35, BD=0.35, BE=-0.35, BG=0.35, BH=-0.35, BJ=0.35, BK=-0.35, BM=0.35, BN=-0.35, BP=0.35  fmt 0%
[21] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP  entered values: F=1, H=-1, I=1, K=-1, L=1, N=-1, O=1, Q=-1, R=1, T=-1, U=1, W=-1, X=1, Z=-1, AA=1, AC=-1, AD=1, AF=-1, AG=1, AI=-1, AJ=1, AL=-1, AM=1, AO=-1, AP=1, AR=-1, AS=1, AU=-1, AV=1, AX=-1, AY=1, BA=-1, BB=1, BD=-1, BE=1, BG=-1, BH=1, BJ=-1, BK=1, BM=-1, BN=1, BP=-1  fmt 0%
[22] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP  entered values: F=1.5, H=-1.5, I=1.5, K=-1.5, L=1, N=-0.5, O=0.8, Q=-0.8, R=0.8, T=-0.8, U=0.7, W=-0.7, X=0.8, Z=-0.8, AA=0.7, AC=-0.7, AD=0.8, AF=-0.8, AG=0.8, AI=-0.8, AJ=0.8, AL=-0.8, AM=0.8, AO=-0.8, AP=0.8, AR=-0.8, AS=0.8, AU=-0.8, AV=0.8, AX=-0.8, AY=0.8, BA=-0.8, BB=0.8, BD=-0.8, BE=0.8, BG=-0.8, BH=0.8, BJ=-0.8, BK=0.8, BM=-0.8, BN=0.8, BP=-0.8  fmt 0%
[24] A="GiveWell's 25th and 75th percentile values for key inputs" [note]
[26] C="Under-five mortality benefits"
[27] E="Cost per person under age five reached"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN  =G27*(1+F9)   <- as written in F27  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: F=12.75574365, I=17.11028727, L=14.43389603, O=17.57204707, R=12.94676735, U=12.70196709, X=15.50218217, AA=12.83476888, AD=23.03832772, AG=35.65693401, AJ=15.5520432, AM=11.94122839, AP=27.57185278, AS=22.75086767, AV=30.04880388, AY=18.62073251, BB=43.63786267, BE=18.87503683, BH=32.06092857, BK=27.11782176, BN=24.97721003
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL,BO  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E27,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$AD$2,0)),INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E27,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$AD$3,0)))   <- as written in G27  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: G=17.00765821, J=22.81371636, M=19.24519471, P=23.4293961, S=17.26235647, V=16.93595612, Y=20.66957622, AB=17.11302517, AE=30.7177703, AH=47.54257868, AK=20.73605761, AN=15.92163785, AQ=36.76247038, AT=30.33449023, AW=40.06507184, AZ=24.82764335, BC=58.1838169, BF=25.16671578, BI=42.74790475, BL=36.15709569, BO=33.30294671
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP  =G27*(1+H9)   <- as written in H27  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: H=21.25957276, K=28.51714545, N=24.05649339, Q=29.28674512, T=21.57794558, W=21.16994515, Z=25.83697028, AC=21.39128146, AF=38.39721287, AI=59.42822335, AL=25.92007201, AO=19.90204732, AR=45.95308797, AU=37.91811279, AX=50.0813398, BA=31.03455418, BD=72.72977112, BG=31.45839472, BJ=53.43488094, BM=45.19636961, BP=41.62868339
[28] E="Proportion of reached children who would have slept under ITNs in the absence of the program"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN  =G28*(1+F10)   <- as written in F28  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.1682436399, I=0.1640823706, L=0.1895015381, O=0.1505200785, R=0.1697620691, U=0.1543687013, X=0.136010403, AA=0.1725156254, AD=0.1612557378, AG=0.1340039256, AJ=0.1460600742, AM=0.2936425917, AP=0.1042524488, AS=0.1198886261, AV=0.1163257877, AY=0.2094641456, BB=0.07005323767, BE=0.1479341121, BH=0.1486761497, BK=0.1385275619, BN=0.1319008888
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL,BO  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E28,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$AD$2,0)),INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E28,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$AD$3,0)))   <- as written in G28  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.258836369, J=0.2524344162, M=0.2526687174, P=0.2315693515, S=0.2611724141, V=0.2374903097, Y=0.2092467739, AB=0.2654086544, AE=0.2480857505, AH=0.2061598855, AK=0.2247078064, AN=0.4517578334, AQ=0.1603883828, AT=0.1844440402, AW=0.1789627504, AZ=0.3222525317, BC=0.1077742118, BF=0.2275909417, BI=0.228732538, BL=0.213119326, BO=0.2029244444
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP  =G28*(1+H10)   <- as written in H28  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.3494290982, K=0.3407864619, N=0.3158358968, Q=0.3126186245, T=0.352582759, W=0.3206119181, Z=0.2824831448, AC=0.3583016834, AF=0.3349157631, AI=0.2783158454, AL=0.3033555386, AO=0.6098730751, AR=0.2165243168, AU=0.2489994542, AX=0.241599713, BA=0.4350409178, BD=0.1454951859, BG=0.3072477713, BJ=0.3087889262, BM=0.28771109, BP=0.2739479999
[29] E="Years of coverage provided by ITNs"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN  =G29*(1+F11)   <- as written in F29  (pattern 1 of 3 in this row)  fmt 0.0
        values: F=1.028212659, I=1.085672169, L=0.9507863059, O=1.018426216, R=1.018426216, U=1.235377925, X=0.8194673161, AA=1.085672169, AD=1.235377925, AG=1.235347783, AJ=1.235347783, AM=1.235347783, AP=1.235347783, AS=1.235347783, AV=1.235347783, AY=1.235347783, BB=1.235347783, BE=1.235347783, BH=1.235347783, BK=1.235347783, BN=1.235347783
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL,BO  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E29,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$AD$2,0)),INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E29,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$AD$3,0)))   <- as written in G29  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: G=1.468875228, J=1.550960241, M=1.358266151, P=1.454894594, S=1.454894594, V=1.764825608, Y=1.170667594, AB=1.550960241, AE=1.764825608, AH=1.764782548, AK=1.764782548, AN=1.764782548, AQ=1.764782548, AT=1.764782548, AW=1.764782548, AZ=1.764782548, BC=1.764782548, BF=1.764782548, BI=1.764782548, BL=1.764782548, BO=1.764782548
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP  =G29*(1+H11)   <- as written in H29  (pattern 3 of 3 in this row)  fmt 0.0
        values: H=1.909537796, K=2.016248313, N=1.765745997, Q=1.891362973, T=1.891362973, W=2.29427329, Z=1.521867873, AC=2.016248313, AF=2.29427329, AI=2.294217312, AL=2.294217312, AO=2.294217312, AR=2.294217312, AU=2.294217312, AX=2.294217312, BA=2.294217312, BD=2.294217312, BG=2.294217312, BJ=2.294217312, BM=2.294217312, BP=2.294217312
[30] E="Malaria-attributable mortality rate among people under age five"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN  =G30*(1+F12)   <- as written in F30  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.001224783854, I=0.0009381867881, L=0.004620753289, O=0.005443044903, R=0.002849662505, U=0.003528987591, X=0.00373201586, AA=0.001144789603, AD=0.004944492659, AG=0.002574211657, AJ=0.002103404348, AM=0.003772588465, AP=0.002492649513, AS=0.003630362694, AV=0.00285591026, AY=0.00276156627, BB=0.004121177175, BE=0.003578271605, BH=0.002068851799, BK=0.003026339523, BN=0.003644780368
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL,BO  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E30,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$AD$2,0)),INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E30,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$AD$3,0)))   <- as written in G30  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.006123919272, J=0.004690933941, M=0.009241506578, P=0.01360761226, S=0.007124156264, V=0.007057975181, Y=0.007464031721, AB=0.002289579206, AE=0.009888985319, AH=0.005148423314, AK=0.004206808695, AN=0.00754517693, AQ=0.004985299026, AT=0.007260725388, AW=0.00571182052, AZ=0.00552313254, BC=0.00824235435, BF=0.007156543211, BI=0.004137703598, BL=0.006052679047, BO=0.007289560735
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP  =G30*(1+H12)   <- as written in H30  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.01102305469, K=0.008443681093, N=0.01386225987, Q=0.02177217961, T=0.01139865002, W=0.01058696277, Z=0.01119604758, AC=0.003434368809, AF=0.01483347798, AI=0.007722634971, AL=0.006310213043, AO=0.01131776539, AR=0.007477948539, AU=0.01089108808, AX=0.008567730779, BA=0.008284698809, BD=0.01236353153, BG=0.01073481482, BJ=0.006206555397, BM=0.00907901857, BP=0.0109343411
[31] E="Effect of ITN distributions on deaths related to malaria"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN  =G31*(1+F13)   <- as written in F31  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.3388151366, I=0.3276274261, L=0.354263045, O=0.3835701382, R=0.3837693012, U=0.5080142054, X=0.4383739536, AA=0.4053634732, AD=0.4625328369, AG=0.3964728693, AJ=0.4347140564, AM=0.4625328369, AP=0.4063864897, AS=0.4029431897, AV=0.3986827484, AY=0.4882291056, BB=0.4025166317, BE=0.4882291056, BH=0.3981020127, BK=0.4090434839, BN=0.4062682869
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL,BO  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E31,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$AD$2,0)),INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E31,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$AD$3,0)))   <- as written in G31  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.5646918944, J=0.5460457102, M=0.5060900643, P=0.4794626727, S=0.4797116265, V=0.6350177567, Y=0.5479674419, AB=0.5067043415, AE=0.5781660461, AH=0.4955910866, AK=0.5433925705, AN=0.5781660461, AQ=0.5079831122, AT=0.5036789872, AW=0.4983534355, AZ=0.610286382, BC=0.5031457896, BF=0.610286382, BI=0.4976275159, BL=0.5113043549, BO=0.5078353586
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP  =G31*(1+H13)   <- as written in H31  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.7905686522, K=0.7644639943, N=0.6579170836, Q=0.5753552073, T=0.5756539518, W=0.762021308, Z=0.6575609303, AC=0.6080452098, AF=0.6937992553, AI=0.5947093039, AL=0.6520710846, AO=0.6937992553, AR=0.6095797346, AU=0.6044147846, AX=0.5980241226, BA=0.7323436584, BD=0.6037749475, BG=0.7323436584, BJ=0.5971530191, BM=0.6135652259, BP=0.6094024304
[33] C="Adjustments for other benefits"
[34] E="Adjustment to account for mortalities averted among people age 5 and older"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN  =G34*(1+F16)   <- as written in F34  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.1776481912, I=0.2302532648, L=0.1123140223, O=0.1123140223, R=0.1123140223, U=0.1967858462, X=0.1958336604, AA=0.1997890304, AD=0.1941074846, AG=0.2607227613, AJ=0.1984795571, AM=0.1641218024, AP=0.2430600715, AS=0.2159682789, AV=0.2582547984, AY=0.231240964, BB=0.2527243644, BE=0.2816559341, BH=0.296894305, BK=0.2190026263, BN=0.2321136759
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL,BO  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E34,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$AD$2,0)),INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E34,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$AD$3,0)))   <- as written in G34  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.3552963824, J=0.4605065296, M=0.2246280445, P=0.2246280445, S=0.2246280445, V=0.3935716923, Y=0.3916673209, AB=0.3995780608, AE=0.3882149692, AH=0.5214455227, AK=0.3969591141, AN=0.3282436049, AQ=0.486120143, AT=0.4319365578, AW=0.5165095967, AZ=0.4624819279, BC=0.5054487288, BF=0.5633118682, BI=0.59378861, BL=0.4380052527, BO=0.4642273518
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP  =G34*(1+H16)   <- as written in H34  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.5329445736, K=0.6907597945, N=0.3369420668, Q=0.3369420668, T=0.3369420668, W=0.5903575385, Z=0.5875009813, AC=0.5993670912, AF=0.5823224538, AI=0.782168284, AL=0.5954386712, AO=0.4923654073, AR=0.7291802144, AU=0.6479048366, AX=0.7747643951, BA=0.6937228919, BD=0.7581730933, BG=0.8449678024, BJ=0.890682915, BM=0.657007879, BP=0.6963410277
[35] E="Adjustment to account for developmental benefits (long-term income increases)"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN  =G35*(1+F17)   <- as written in F35  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.08207301459, I=0.2763236674, L=0.145040996, O=0.09610167724, R=0.1835605948, U=0.1880928886, X=0.1782552177, AA=0.3357300573, AD=0.1258022545, AG=0.1641331663, AJ=0.2478945732, AM=0.1645627828, AP=0.2010204701, AS=0.1648871372, AV=0.1580924515, AY=0.1837083165, BB=0.137359952, BE=0.148733794, BH=0.1130020441, BK=0.2134697047, BN=0.1417931751
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL,BO  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E35,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$AD$2,0)),INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E35,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$AD$3,0)))   <- as written in G35  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.1823844769, J=0.6140525942, M=0.3223133244, P=0.2135592828, S=0.4079124329, V=0.417984197, Y=0.396122706, AB=0.746066794, AE=0.2795605656, AH=0.3647403695, AK=0.5508768293, AN=0.3656950728, AQ=0.4467121557, AT=0.3664158605, AW=0.3513165589, AZ=0.4082407034, BC=0.3052443377, BF=0.3305195421, BI=0.2511156536, BL=0.4743771216, BO=0.3150959446
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP  =G35*(1+H17)   <- as written in H35  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.2826959391, K=0.951781521, N=0.4995856528, Q=0.3310168883, T=0.632264271, W=0.6478755053, Z=0.6139901943, AC=1.156403531, AF=0.4333188767, AI=0.5653475727, AL=0.8538590855, AO=0.5668273629, AR=0.6924038414, AU=0.5679445838, AX=0.5445406662, BA=0.6327730903, BD=0.4731287235, BG=0.5123052903, BJ=0.3892292631, BM=0.7352845385, BP=0.4883987141
[37] C="Additional adjustments"
[38] E="Adjustment for additional program benefits and downsides"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN  =G38*(1+F20)   <- as written in F38  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.404, I=0.404, L=0.3535, O=0.404, R=0.404, U=0.34125, X=0.37875, AA=0.32825, AD=0.32825, AG=0.32825, AJ=0.32825, AM=0.32825, AP=0.32825, AS=0.32825, AV=0.32825, AY=0.32825, BB=0.32825, BE=0.32825, BH=0.32825, BK=0.32825, BN=0.32825
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL,BO  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E38,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$AD$2,0)),INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E38,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$AD$3,0)))   <- as written in G38  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.505, J=0.505, M=0.505, P=0.505, S=0.505, V=0.455, Y=0.505, AB=0.505, AE=0.505, AH=0.505, AK=0.505, AN=0.505, AQ=0.505, AT=0.505, AW=0.505, AZ=0.505, BC=0.505, BF=0.505, BI=0.505, BL=0.505, BO=0.505
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP  =G38*(1+H20)   <- as written in H38  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.606, K=0.606, N=0.6565, Q=0.606, T=0.606, W=0.56875, Z=0.63125, AC=0.68175, AF=0.68175, AI=0.68175, AL=0.68175, AO=0.68175, AR=0.68175, AU=0.68175, AX=0.68175, BA=0.68175, BD=0.68175, BG=0.68175, BJ=0.68175, BM=0.68175, BP=0.68175
[39] E="Adjustment for grantee-level factors"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN  =G39*(1+F21)   <- as written in F39  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.08, I=-0.08, L=-0.24, O=-0.5, R=-0.4, U=-0.08, X=-0.08, AA=-0.08, AD=-0.08, AG=-0.08, AJ=-0.08, AM=-0.38, AP=-0.08, AS=-0.08, AV=-0.08, AY=-0.08, BB=-0.08, BE=-0.38, BH=-0.08, BK=-0.08, BN=-0.08
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL,BO  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E39,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$AD$2,0)),INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E39,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$AD$3,0)))   <- as written in G39  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.04, J=-0.04, M=-0.12, P=-0.25, S=-0.2, V=-0.04, Y=-0.04, AB=-0.04, AE=-0.04, AH=-0.04, AK=-0.04, AN=-0.19, AQ=-0.04, AT=-0.04, AW=-0.04, AZ=-0.04, BC=-0.04, BF=-0.19, BI=-0.04, BL=-0.04, BO=-0.04
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP  =G39*(1+H21)   <- as written in H39  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0, K=0, N=0, Q=0, T=0, W=0, Z=0, AC=0, AF=0, AI=0, AL=0, AO=0, AR=0, AU=0, AX=0, BA=0, BD=0, BG=0, BJ=0, BM=0, BP=0
[40] E="Adjustment for funging"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN  =G40*(1+F22)   <- as written in F40  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.4631057611, I=0, L=-0.2247225679, O=-0.06712214443, R=-0.1888633998, U=-0.5146425404, X=-0.2670579758, AA=-0.2181093596, AD=-0.210338377, AG=-0.1675031379, AJ=-0.2022320671, AM=-0.2084139248, AP=-0.186695185, AS=-0.2034227757, AV=-0.184791012, AY=-0.2029589297, BB=-0.1869261018, BE=-0.2089955573, BH=-0.1545903061, BK=-0.1928050381, BN=-0.1995214842
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL,BO  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E40,'Simple CEA'!$E$7:$E$41,0),MATCH(F$2,'Simple CEA'!$H$2:$AD$2,0)),INDEX('Simple CEA'!$H$7:$AD$41,MATCH($E40,'Simple CEA'!$E$7:$E$41,0),MATCH(F$3,'Simple CEA'!$H$3:$AD$3,0)))   <- as written in G40  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.1852423045, J=0, M=-0.1123612839, P=-0.03729008024, S=-0.104924111, V=-0.3027309061, Y=-0.1483655421, AB=-0.1282996233, AE=-0.1168546539, AH=-0.09305729884, AK=-0.1123511484, AN=-0.1157855138, AQ=-0.1037195472, AT=-0.1130126532, AW=-0.1026616734, AZ=-0.1127549609, BC=-0.1038478343, BF=-0.1161086429, BI=-0.08588350338, BL=-0.10711391, BO=-0.110845269
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP  =G40*(1+H22)   <- as written in H40  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.09262115223, K=0, N=-0.05618064197, Q=-0.007458016048, T=-0.0209848222, W=-0.09081927183, Z=-0.02967310842, AC=-0.03848988698, AF=-0.02337093078, AI=-0.01861145977, AL=-0.02247022968, AO=-0.02315710276, AR=-0.02074390944, AU=-0.02260253064, AX=-0.02053233467, BA=-0.02255099219, BD=-0.02076956687, BG=-0.02322172859, BJ=-0.01717670068, BM=-0.02142278201, BP=-0.0221690538
```
