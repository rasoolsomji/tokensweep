# Sensitivity analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="New Incentives – current states of operation" | AG="New Incentives – prospective states"
[2] F="Nigeria" | I="Nigeria" | L="Nigeria" | O="Nigeria" | R="Nigeria" | U="Nigeria" | X="Nigeria" | AA="Nigeria" | AD="Nigeria" | AG="Nigeria" | AJ="Nigeria" | AM="Nigeria" | AP="Nigeria" | AS="Nigeria" | AV="Nigeria" | AY="Nigeria"
[3] A="Simple CEA" | F="Bauchi" | I="Gombe" | L="Jigawa" | O="Kaduna - cohort 17" | R="Kano" | U="Katsina" | X="Kebbi" | AA="Sokoto" | AD="Zamfara" | AG="Adamawa" | AJ="Kaduna" | AM="Niger" | AP="Niger - cohorts 32 & 36" | AS="Niger - cohort 34" | AV="Taraba" | AY="Yobe"
[4] F="25th" | G="Best guess" | H="75th" | I="25th" | J="Best guess" | K="75th" | L="25th" | M="Best guess" | N="75th" | O="25th" | P="Best guess" | Q="75th" | R="25th" | S="Best guess" | T="75th" | U="25th" | V="Best guess" | W="75th" | X="25th" | Y="Best guess" | Z="75th" | AA="25th" | AB="Best guess" | AC="75th" | AD="25th" | AE="Best guess" | AF="75th" | AG="25th" | AH="Best guess" | AI="75th" | AJ="25th" | AK="Best guess" | AL="75th" | AM="25th" | AN="Best guess" | AO="75th" | AP="25th" | AQ="Best guess" | AR="75th" | AS="25th" | AT="Best guess" | AU="75th" | AV="25th" | AW="Best guess" | AX="75th" | AY="25th" | AZ="Best guess" | BA="75th"
[5] A="Final cost-effectiveness estimate (pulled from "Main calcs" sheet)"
    G  ='Main CEA'!I242   <- as written in G5  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: G=21.39114891
    J  ='Main CEA'!J242   <- as written in J5  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=10.77619826
    M,AN,AW  ='Main CEA'!K242   <- as written in M5  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: M=19.52561827, AN=7.815409297, AW=6.646152192
    P,AK,AQ,AT,AZ  ='Main CEA'!L242   <- as written in P5  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: P=9.693123654, AK=5.48021291, AQ=9.477277401, AT=2.36596712, AZ=11.50633892
    S  ='Main CEA'!M242   <- as written in S5  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: S=13.30715077
    V  ='Main CEA'!N242   <- as written in V5  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: V=17.80064461
    Y  ='Main CEA'!O242   <- as written in Y5  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: Y=31.36997896
    AB  ='Main CEA'!P242   <- as written in AB5  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: AB=41.54799237
    AE  ='Main CEA'!Q242   <- as written in AE5  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: AE=32.68178926
    AH  ='Main CEA'!S242   <- as written in AH5  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AH=4.131099056
    H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY  EMPTY (no value, no formula)
[6] A="Uncertainty level about each input"
[8] C="Under-five mortality benefits"
[9] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-0.2, H=0.2, I=-0.2, K=0.2, L=-0.2, N=0.2, O=-0.2, Q=0.2, R=-0.2, T=0.2, U=-0.2, W=0.2, X=-0.2, Z=0.2, AA=-0.2, AC=0.2, AD=-0.2, AF=0.2, AG=-0.2, AI=0.2, AJ=-0.2, AL=0.2, AM=-0.2, AO=0.2, AP=-0.2, AR=0.2, AS=-0.2, AU=0.2, AV=-0.2, AX=0.2, AY=-0.2, BA=0.2  fmt 0%
[10] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-0.15, H=0.15, I=-0.1, K=0.1, L=-0.1, N=0.15, O=-0.1, Q=0.15, R=-0.1, T=0.15, U=-0.15, W=0.2, X=-0.3, Z=0.35, AA=-0.4, AC=0.45, AD=-0.2, AF=0.2, AG=-0.05, AI=0.05, AJ=-0.1, AL=0.1, AM=-0.1, AO=0.1, AP=-0.1, AR=0.1, AS=-0.1, AU=0.1, AV=-0.1, AX=0.1, AY=-0.1, BA=0.15  fmt 0%
[11] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-0.4, H=0.3, I=-0.4, K=0.3, L=-0.4, N=0.3, O=-0.4, Q=0.3, R=-0.4, T=0.3, U=-0.4, W=0.3, X=-0.4, Z=0.3, AA=-0.4, AC=0.3, AD=-0.4, AF=0.3, AG=-0.4, AI=0.3, AJ=-0.4, AL=0.3, AM=-0.4, AO=0.3, AP=-0.4, AR=0.3, AS=-0.4, AU=0.3, AV=-0.4, AX=0.3, AY=-0.4, BA=0.3  fmt 0%
[12] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-0.3, H=0.3, I=-0.3, K=0.3, L=-0.3, N=0.3, O=-0.3, Q=0.3, R=-0.3, T=0.3, U=-0.3, W=0.3, X=-0.3, Z=0.3, AA=-0.3, AC=0.3, AD=-0.3, AF=0.3, AG=-0.3, AI=0.3, AJ=-0.3, AL=0.3, AM=-0.3, AO=0.3, AP=-0.3, AR=0.3, AS=-0.3, AU=0.3, AV=-0.3, AX=0.3, AY=-0.3, BA=0.3  fmt 0%
[14] C="Adjustments for other benefits"
[15] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-0.65, H=0.5, I=-0.65, K=0.5, L=-0.65, N=0.5, O=-0.65, Q=0.5, R=-0.65, T=0.5, U=-0.65, W=0.5, X=-0.65, Z=0.5, AA=-0.65, AC=0.5, AD=-0.65, AF=0.5, AG=-0.65, AI=0.5, AJ=-0.65, AL=0.5, AM=-0.65, AO=0.5, AP=-0.65, AR=0.5, AS=-0.65, AU=0.5, AV=-0.65, AX=0.5, AY=-0.65, BA=0.5  fmt 0%
[16] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-0.8, H=1.3, I=-0.8, K=1.3, L=-0.8, N=1.3, O=-0.8, Q=1.3, R=-0.8, T=1.3, U=-0.8, W=1.3, X=-0.8, Z=1.3, AA=-0.8, AC=1.3, AD=-0.8, AF=1.3, AG=-0.8, AI=1.3, AJ=-0.8, AL=1.3, AM=-0.8, AO=1.3, AP=-0.8, AR=1.3, AS=-0.8, AU=1.3, AV=-0.8, AX=1.3, AY=-0.8, BA=1.3  fmt 0%
[17] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-0.5, H=0.5, I=-0.5, K=0.5, L=-0.5, N=0.5, O=-0.5, Q=0.5, R=-0.5, T=0.5, U=-0.5, W=0.5, X=-0.5, Z=0.5, AA=-0.5, AC=0.5, AD=-0.5, AF=0.5, AG=-0.5, AI=0.5, AJ=-0.5, AL=0.5, AM=-0.5, AO=0.5, AP=-0.5, AR=0.5, AS=-0.5, AU=0.5, AV=-0.5, AX=0.5, AY=-0.5, BA=0.5  fmt 0%
[19] C="Additional adjustments"
[20] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-0.55, H=0.5, I=-0.55, K=0.5, L=-0.55, N=0.5, O=-0.55, Q=0.5, R=-0.55, T=0.5, U=-0.55, W=0.5, X=-0.55, Z=0.5, AA=-0.55, AC=0.5, AD=-0.55, AF=0.5, AG=-0.55, AI=0.5, AJ=-0.55, AL=0.5, AM=-0.55, AO=0.5, AP=-0.55, AR=0.5, AS=-0.55, AU=0.5, AV=-0.55, AX=0.5, AY=-0.55, BA=0.5  fmt 0%
[21] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=0.85, H=-0.55, I=0.85, K=-0.55, L=0.85, N=-0.55, O=0.85, Q=-0.55, R=0.85, T=-0.55, U=0.85, W=-0.55, X=0.85, Z=-0.55, AA=0.85, AC=-0.55, AD=0.85, AF=-0.55, AG=0.85, AI=-0.55, AJ=0.85, AL=-0.55, AM=0.85, AO=-0.55, AP=0.85, AR=-0.55, AS=0.85, AU=-0.55, AV=0.85, AX=-0.55, AY=0.85, BA=-0.55  fmt 0%
[22] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=0.8, H=-0.6, I=0.95, K=-0.55, L=0.8, N=-0.55, O=0.9, Q=-0.55, R=0.9, T=-0.55, U=0.8, W=-0.55, X=0.75, Z=-0.6, AA=0.85, AC=-0.5, AD=0.75, AF=-0.6, AG=1.2, AI=-0.55, AJ=0.95, AL=-0.6, AM=0.75, AO=-0.65, AP=0.75, AR=-0.65, AS=0.75, AU=-0.65, AV=0.8, AX=-0.65, AY=0.85, BA=-0.65  fmt 0%
[24] A="GiveWell's 25th and 75th percentile values for key inputs"
[26] C="Under-five mortality benefits"
[27] E="Cost per child reached"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G27*(1+F9)   <- as written in F27  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: F=14.57007199, I=14.57007199, L=14.57007199, O=14.57007199, R=14.57007199, U=14.57007199, X=14.57007199, AA=14.57007199, AD=14.57007199, AG=14.57007199, AJ=14.57007199, AM=14.57007199, AP=14.57007199, AS=14.57007199, AV=14.57007199, AY=14.57007199
    G,J,M,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  ='Simple CEA'!$H$10   <- as written in G27  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: G=18.21258998, J=18.21258998, M=18.21258998, S=18.21258998, V=18.21258998, Y=18.21258998, AB=18.21258998, AE=18.21258998, AH=18.21258998, AK=18.21258998, AN=18.21258998, AQ=18.21258998, AT=18.21258998, AW=18.21258998, AZ=18.21258998
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G27*(1+H9)   <- as written in H27  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: H=21.85510798, K=21.85510798, N=21.85510798, Q=21.85510798, T=21.85510798, W=21.85510798, Z=21.85510798, AC=21.85510798, AF=21.85510798, AI=21.85510798, AL=21.85510798, AO=21.85510798, AR=21.85510798, AU=21.85510798, AX=21.85510798, BA=21.85510798
    P  ='Simple CEA'!H10   <- as written in P27  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: P=18.21258998
[28] E="Proportion of reached children who would be vaccinated in the absence of the program"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G28*(1+F10)   <- as written in F28  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.6966160445, I=0.7925759056, L=0.7740278171, O=0.7589015909, R=0.7573141228, U=0.6906903369, X=0.4975875066, AA=0.4107872406, AD=0.6384796512, AG=0.9029251932, AJ=0.8137392698, AM=0.7589131061, AP=0.7307303434, AS=0.8058848952, AV=0.8149960358, AY=0.7689492921
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E28,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AW$2,0)),INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E28,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AW$3,0)))   <- as written in G28  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.8195482876, J=0.8806398951, M=0.8600309078, P=0.8432239898, S=0.8414601364, V=0.8125768669, Y=0.7108392952, AB=0.684645401, AE=0.798099564, AH=0.9504475718, AK=0.9041547442, AN=0.8432367845, AQ=0.8119226038, AT=0.8954276613, AW=0.9055511509, AZ=0.8543881023
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G28*(1+H10)   <- as written in H28  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.9424805308, K=0.9687038846, N=0.989035544, Q=0.9697075883, T=0.9676791569, W=0.9750922403, Z=0.9596330485, AC=0.9927358315, AF=0.9577194768, AI=0.9979699504, AL=0.9945702186, AO=0.927560463, AR=0.8931148642, AU=0.9849704274, AX=0.996106266, BA=0.9825463176
[29] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G29*(1+F11)   <- as written in F29  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.03685120543, I=0.02750675299, L=0.04136547509, O=0.01880658965, R=0.02650570812, U=0.02836873356, X=0.03283591597, AA=0.04092438155, AD=0.04959140748, AG=0.02567643601, AJ=0.01880658965, AM=0.01640480374, AP=0.01640480374, AS=0.01640480374, AV=0.02725613456, AY=0.0239473825
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E29,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AW$2,0)),INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E29,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AW$3,0)))   <- as written in G29  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.06141867571, J=0.04584458832, M=0.06894245848, P=0.03134431609, S=0.0441761802, V=0.0472812226, Y=0.05472652662, AB=0.06820730259, AE=0.08265234581, AH=0.04279406002, AK=0.03134431609, AN=0.02734133957, AQ=0.02734133957, AT=0.02734133957, AW=0.04542689094, AZ=0.03991230417
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G29*(1+H11)   <- as written in H29  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.07984427842, K=0.05959796482, N=0.08962519603, Q=0.04074761092, T=0.05742903426, W=0.06146558938, Z=0.0711444846, AC=0.08866949336, AF=0.1074480496, AI=0.05563227803, AL=0.04074761092, AO=0.03554374143, AR=0.03554374143, AU=0.03554374143, AX=0.05905495822, BA=0.05188599543
[30] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G30*(1+F12)   <- as written in F30  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.3708250345, I=0.3681851618, L=0.3882759411, O=0.3756513694, R=0.3657284039, U=0.3808358216, X=0.3840818607, AA=0.3738502893, AD=0.3820276777, AG=0.3653378508, AJ=0.3756513694, AM=0.3690233318, AP=0.3690233318, AS=0.3690233318, AV=0.3633080115, AY=0.3907162744
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E30,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AW$2,0)),INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E30,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AW$3,0)))   <- as written in G30  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.5297500493, J=0.5259788026, M=0.5546799159, P=0.5366448134, S=0.5224691484, V=0.5440511737, Y=0.5486883724, AB=0.5340718418, AE=0.5457538253, AH=0.5219112154, AK=0.5366448134, AN=0.5271761883, AQ=0.5271761883, AT=0.5271761883, AW=0.519011445, AZ=0.5581661063
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G30*(1+H12)   <- as written in H30  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.6886750641, K=0.6837724433, N=0.7210838906, Q=0.6976382575, T=0.6792098929, W=0.7072665258, Z=0.7132948841, AC=0.6942933944, AF=0.7094799728, AI=0.67848458, AL=0.6976382575, AO=0.6853290449, AR=0.6853290449, AU=0.6853290449, AX=0.6747148786, BA=0.7256159382
[32] C="Adjustments for other benefits"
[33] E="Adjustment to account for mortalities averted after age 5"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G33*(1+F15)   <- as written in F33  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.06490506506, I=0.06066707451, L=0.05977953757, O=0.06011674462, R=0.05786681611, U=0.07210971806, X=0.07069040002, AA=0.07081968064, AD=0.05974110686, AG=0.05755756955, AJ=0.06011674462, AM=0.08609872233, AP=0.08609872233, AS=0.08609872233, AV=0.05929015621, AY=0.08245623166
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E33,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AW$2,0)),INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E33,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AW$3,0)))   <- as written in G33  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.185443043, J=0.1733344986, M=0.1707986788, P=0.1717621275, S=0.1653337603, V=0.2060277659, Y=0.2019725715, AB=0.2023419447, AE=0.1706888767, AH=0.1644501987, AK=0.1717621275, AN=0.2459963495, AQ=0.2459963495, AT=0.2459963495, AW=0.1694004463, AZ=0.2355892333
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G33*(1+H15)   <- as written in H33  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.2781645645, K=0.2600017479, N=0.2561980182, Q=0.2576431912, T=0.2480006405, W=0.3090416488, Z=0.3029588572, AC=0.303512917, AF=0.2560333151, AI=0.2466752981, AL=0.2576431912, AO=0.3689945243, AR=0.3689945243, AU=0.3689945243, AX=0.2541006695, BA=0.35338385
[34] E="Adjustment to account for developmental benefits (long-term income increases)"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G34*(1+F16)   <- as written in F34  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.05580710659, I=0.05623567827, L=0.05625960037, O=0.05631768709, R=0.05675126461, U=0.05515942854, X=0.05528536157, AA=0.05534582715, AD=0.05640756543, AG=0.05636582555, AJ=0.05631768709, AM=0.05365172641, AP=0.05365172641, AS=0.05365172641, AV=0.05626132744, AY=0.05414199693
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E34,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AW$2,0)),INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E34,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AW$3,0)))   <- as written in G34  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.279035533, J=0.2811783914, M=0.2812980019, P=0.2815884354, S=0.2837563231, V=0.2757971427, Y=0.2764268078, AB=0.2767291357, AE=0.2820378272, AH=0.2818291278, AK=0.2815884354, AN=0.2682586321, AQ=0.2682586321, AT=0.2682586321, AW=0.2813066372, AZ=0.2707099847
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G34*(1+H16)   <- as written in H34  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.6417817258, K=0.6467103002, N=0.6469854043, Q=0.6476534015, T=0.652639543, W=0.6343334282, Z=0.635781658, AC=0.6364770122, AF=0.6486870025, AI=0.6482069939, AL=0.6476534015, AO=0.6169948538, AR=0.6169948538, AU=0.6169948538, AX=0.6470052656, BA=0.6226329647
[35] E="Adjustment to account for consumption benefits"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G35*(1+F17)   <- as written in F35  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.0217595149, I=0.04477112594, L=0.02412410706, O=0.04891382139, R=0.03538545277, U=0.02611285745, X=0.01454090985, AA=0.01098470708, AD=0.01417142139, AG=0.1172597207, AJ=0.08000932019, AM=0.05425011193, AP=0.04521767186, AS=0.08132573194, AV=0.05805531989, AY=0.03803271169
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E35,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AW$2,0)),INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E35,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AW$3,0)))   <- as written in G35  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.04351902981, J=0.08954225187, M=0.04824821412, P=0.09782764278, S=0.07077090555, V=0.05222571491, Y=0.0290818197, AB=0.02196941417, AE=0.02834284278, AH=0.2345194415, AK=0.1600186404, AN=0.1085002239, AQ=0.09043534372, AT=0.1626514639, AW=0.1161106398, AZ=0.07606542337
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G35*(1+H17)   <- as written in H35  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.06527854471, K=0.1343133778, N=0.07237232118, Q=0.1467414642, T=0.1061563583, W=0.07833857236, Z=0.04362272955, AC=0.03295412125, AF=0.04251426417, AI=0.3517791622, AL=0.2400279606, AO=0.1627503358, AR=0.1356530156, AU=0.2439771958, AX=0.1741659597, BA=0.1140981351
[37] C="Additional adjustments"
[38] E="Adjustment for additional program benefits and downsides"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G38*(1+F20)   <- as written in F38  (pattern 1 of 12 in this row)  fmt 0%
        values: F=0.22635, I=0.22635, L=0.22635, O=0.22635, R=0.22635, U=0.22635, X=0.22635, AA=0.22635, AD=0.22635, AG=0.13935, AJ=0.13935, AM=0.15885, AP=0.17685, AS=0.13935, AV=0.08235, AY=0.17685
    G  ='Simple CEA'!I35   <- as written in G38  (pattern 2 of 12 in this row)  fmt 0%
        values: G=0.503
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G38*(1+H20)   <- as written in H38  (pattern 3 of 12 in this row)  fmt 0%
        values: H=0.7545, K=0.7545, N=0.7545, Q=0.7545, T=0.7545, W=0.7545, Z=0.7545, AC=0.7545, AF=0.7545, AI=0.4645, AL=0.4645, AO=0.5295, AR=0.5895, AU=0.4645, AX=0.2745, BA=0.5895
    J  ='Simple CEA'!J$35   <- as written in J38  (pattern 4 of 12 in this row)  fmt 0%
        values: J=0.503
    M,AN,AW  ='Simple CEA'!K$35   <- as written in M38  (pattern 5 of 12 in this row)  fmt 0%
        values: M=0.503, AN=0.353, AW=0.183
    P,AK,AQ,AT,AZ  ='Simple CEA'!L$35   <- as written in P38  (pattern 6 of 12 in this row)  fmt 0%
        values: P=0.503, AK=0.3096666667, AQ=0.393, AT=0.3096666667, AZ=0.393
    S  ='Simple CEA'!M$35   <- as written in S38  (pattern 7 of 12 in this row)  fmt 0%
        values: S=0.503
    V  ='Simple CEA'!N$35   <- as written in V38  (pattern 8 of 12 in this row)  fmt 0%
        values: V=0.503
    Y  ='Simple CEA'!O$35   <- as written in Y38  (pattern 9 of 12 in this row)  fmt 0%
        values: Y=0.503
    AB  ='Simple CEA'!P$35   <- as written in AB38  (pattern 10 of 12 in this row)  fmt 0%
        values: AB=0.503
    AE  ='Simple CEA'!Q$35   <- as written in AE38  (pattern 11 of 12 in this row)  fmt 0%
        values: AE=0.503
    AH  ='Simple CEA'!R$35   <- as written in AH38  (pattern 12 of 12 in this row)  fmt 0%
        values: AH=0.3096666667
[39] E="Adjustment for grantee-level factors"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G39*(1+F21)   <- as written in F39  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.1295, I=-0.1295, L=-0.1295, O=-0.1295, R=-0.1295, U=-0.1295, X=-0.1295, AA=-0.1295, AD=-0.1295, AG=-0.1295, AJ=-0.1295, AM=-0.1295, AP=-0.1295, AS=-0.1295, AV=-0.1295, AY=-0.1295
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  ='Simple CEA'!$H$36   <- as written in G39  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.07, J=-0.07, M=-0.07, P=-0.07, S=-0.07, V=-0.07, Y=-0.07, AB=-0.07, AE=-0.07, AH=-0.07, AK=-0.07, AN=-0.07, AQ=-0.07, AT=-0.07, AW=-0.07, AZ=-0.07
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G39*(1+H21)   <- as written in H39  (pattern 3 of 3 in this row)  fmt 0%
        values: H=-0.0315, K=-0.0315, N=-0.0315, Q=-0.0315, T=-0.0315, W=-0.0315, Z=-0.0315, AC=-0.0315, AF=-0.0315, AI=-0.0315, AL=-0.0315, AO=-0.0315, AR=-0.0315, AU=-0.0315, AX=-0.0315, BA=-0.0315
[40] E="Adjustment for funging"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G40*(1+F22)   <- as written in F40  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.1690176229, I=-0.1715542805, L=-0.1678791065, O=-0.1652299978, R=-0.1716279843, U=-0.1669294758, X=-0.1677647301, AA=-0.1791816837, AD=-0.167943513, AG=-0.149830752, AJ=-0.1498369313, AM=-0.1471619315, AP=-0.1520897829, AS=-0.1352119474, AV=-0.1451938067, AY=-0.1643569806
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E40,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AW$2,0)),INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E40,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AW$3,0)))   <- as written in G40  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.09389867936, J=-0.08797655412, M=-0.0932661703, P=-0.08696315673, S=-0.09033051804, V=-0.09273859768, Y=-0.09586556005, AB=-0.09685496419, AE=-0.09596772173, AH=-0.06810488729, AK=-0.07683945196, AN=-0.08409253229, AQ=-0.08690844739, AT=-0.07726396994, AW=-0.08066322593, AZ=-0.08884161115
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G40*(1+H22)   <- as written in H40  (pattern 3 of 3 in this row)  fmt 0%
        values: H=-0.03755947174, K=-0.03958944936, N=-0.04196977663, Q=-0.03913342053, T=-0.04064873312, W=-0.04173236896, Z=-0.03834622402, AC=-0.04842748209, AF=-0.03838708869, AI=-0.03064719928, AL=-0.03073578078, AO=-0.0294323863, AR=-0.03041795659, AU=-0.02704238948, AX=-0.02823212908, BA=-0.0310945639
[42] A="Cost-effectiveness ranges from sensitivity analysis" [note]
[44] C="Under-five mortality benefits"
[45] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F  ='Simple CEA'!I122   <- as written in F45  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=26.73893613
    H  ='Simple CEA'!I140   <- as written in H45  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=17.82595742
    I  ='Simple CEA'!J122   <- as written in I45  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=13.47024782
    K  ='Simple CEA'!J140   <- as written in K45  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=8.980165216
    L,O,AM,AV  ='Simple CEA'!K122   <- as written in L45  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=24.40702284, O=22.25080576, AM=9.769261621, AV=8.30769024
    N,Q,AO,AX  ='Simple CEA'!K140   <- as written in N45  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=16.27134856, Q=14.83387051, AO=6.51284108, AX=5.53846016
    R,AS  ='Simple CEA'!M122   <- as written in R45  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=16.63393847, AS=6.926901894
    T,AU  ='Simple CEA'!M140   <- as written in T45  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=11.08929231, AU=4.617934596
    U  ='Simple CEA'!N122   <- as written in U45  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=22.25080576
    W  ='Simple CEA'!N140   <- as written in W45  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=14.83387051
    X  ='Simple CEA'!O122   <- as written in X45  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=39.2124737
    Z  ='Simple CEA'!O140   <- as written in Z45  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=26.14164913
    AA  ='Simple CEA'!P122   <- as written in AA45  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=51.93499046
    AC  ='Simple CEA'!P140   <- as written in AC45  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=34.62332698
    AD  ='Simple CEA'!Q122   <- as written in AD45  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=40.85223658
    AF  ='Simple CEA'!Q140   <- as written in AF45  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=27.23482439
    AG  ='Simple CEA'!S122   <- as written in AG45  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=5.16387382
    AI  ='Simple CEA'!S140   <- as written in AI45  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=3.442582547
    AJ,AP,AY  ='Simple CEA'!AG122   <- as written in AJ45  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=6.850266138, AP=11.93958128, AY=14.38292365
    AL,AR,BA  ='Simple CEA'!AG140   <- as written in AL45  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=4.566844092, AR=7.959720851, BA=9.588615769
[46] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F  ='Simple CEA'!I123   <- as written in F46  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=35.9638115
    H  ='Simple CEA'!I141   <- as written in H46  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=6.818486315
    I  ='Simple CEA'!J123   <- as written in I46  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=18.72688673
    K  ='Simple CEA'!J141   <- as written in K46  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=2.825509784
    L,O,AM,AV  ='Simple CEA'!K123   <- as written in L46  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=31.52300637, O=29.37690399, AM=12.01935509, AV=13.01831112
    N,Q,AO,AX  ='Simple CEA'!K141   <- as written in N46  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=1.52953612, Q=2.365632091, AO=3.611463502, AX=0.2739932661
    R,AS  ='Simple CEA'!M123   <- as written in R46  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=20.37000339, AS=10.28659245
    T,AU  ='Simple CEA'!M141   <- as written in T46  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=2.712871848, AU=0.7964505799
    U  ='Simple CEA'!N123   <- as written in U46  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=29.37690399
    W  ='Simple CEA'!N141   <- as written in W46  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=2.365632091
    X  ='Simple CEA'!O123   <- as written in X46  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=54.50487941
    Z  ='Simple CEA'!O141   <- as written in Z46  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=4.379261765
    AA  ='Simple CEA'!P123   <- as written in AA46  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=77.62882581
    AC  ='Simple CEA'!P141   <- as written in AC46  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=0.9570547572
    AD  ='Simple CEA'!Q123   <- as written in AD46  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=58.51959554
    AF  ='Simple CEA'!Q141   <- as written in AF46  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=6.843982989
    AG  ='Simple CEA'!S123   <- as written in AG46  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=8.092956438
    AI  ='Simple CEA'!S141   <- as written in AI46  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=0.1692416748
    AJ,AP,AY  ='Simple CEA'!AG123   <- as written in AJ46  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=10.64996332, AP=13.67508064, AY=18.25776462
    AL,AR,BA  ='Simple CEA'!AG141   <- as written in AL46  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=0.3104625027, AR=5.4282494, BA=1.379200382
[47] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F  ='Simple CEA'!I124   <- as written in F47  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=12.83468934
    H  ='Simple CEA'!I142   <- as written in H47  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=27.80849358
    I  ='Simple CEA'!J124   <- as written in I47  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=6.465718956
    K  ='Simple CEA'!J142   <- as written in K47  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=14.00905774
    L,O,AM,AV  ='Simple CEA'!K124   <- as written in L47  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=11.71537096, O=10.68038676, AM=4.689245578, AV=3.987691315
    N,Q,AO,AX  ='Simple CEA'!K142   <- as written in N47  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=25.38330375, Q=23.14083799, AO=10.16003209, AX=8.63999785
    R,AS  ='Simple CEA'!M124   <- as written in R47  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=7.984290464, AS=3.324912909
    T,AU  ='Simple CEA'!M142   <- as written in T47  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=17.29929601, AU=7.20397797
    U  ='Simple CEA'!N124   <- as written in U47  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=10.68038676
    W  ='Simple CEA'!N142   <- as written in W47  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=23.14083799
    X  ='Simple CEA'!O124   <- as written in X47  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=18.82198737
    Z  ='Simple CEA'!O142   <- as written in Z47  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=40.78097264
    AA  ='Simple CEA'!P124   <- as written in AA47  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=24.92879542
    AC  ='Simple CEA'!P142   <- as written in AC47  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=54.01239008
    AD  ='Simple CEA'!Q124   <- as written in AD47  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=19.60907356
    AF  ='Simple CEA'!Q142   <- as written in AF47  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=42.48632604
    AG  ='Simple CEA'!S124   <- as written in AG47  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=2.478659434
    AI  ='Simple CEA'!S142   <- as written in AI47  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=5.370428773
    AJ,AP,AY  ='Simple CEA'!AG124   <- as written in AJ47  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=3.288127746, AP=5.730999013, AY=6.903803354
    AL,AR,BA  ='Simple CEA'!AG142   <- as written in AL47  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=7.124276783, AR=12.41716453, BA=14.9582406
[48] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F  ='Simple CEA'!I125   <- as written in F48  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=14.97380424
    H  ='Simple CEA'!I143   <- as written in H48  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=27.80849358
    I  ='Simple CEA'!J125   <- as written in I48  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=7.543338782
    K  ='Simple CEA'!J143   <- as written in K48  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=14.00905774
    L,O,AM,AV  ='Simple CEA'!K125   <- as written in L48  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=13.66793279, O=12.46045122, AM=5.470786508, AV=4.652306534
    N,Q,AO,AX  ='Simple CEA'!K143   <- as written in N48  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=25.38330375, Q=23.14083799, AO=10.16003209, AX=8.63999785
    R,AS  ='Simple CEA'!M125   <- as written in R48  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=9.315005542, AS=3.879065061
    T,AU  ='Simple CEA'!M143   <- as written in T48  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=17.29929601, AU=7.20397797
    U  ='Simple CEA'!N125   <- as written in U48  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=12.46045122
    W  ='Simple CEA'!N143   <- as written in W48  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=23.14083799
    X  ='Simple CEA'!O125   <- as written in X48  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=21.95898527
    Z  ='Simple CEA'!O143   <- as written in Z48  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=40.78097264
    AA  ='Simple CEA'!P125   <- as written in AA48  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=29.08359466
    AC  ='Simple CEA'!P143   <- as written in AC48  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=54.01239008
    AD  ='Simple CEA'!Q125   <- as written in AD48  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=22.87725248
    AF  ='Simple CEA'!Q143   <- as written in AF48  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=42.48632604
    AG  ='Simple CEA'!S125   <- as written in AG48  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=2.891769339
    AI  ='Simple CEA'!S143   <- as written in AI48  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=5.370428773
    AJ,AP,AY  ='Simple CEA'!AG125   <- as written in AJ48  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=3.836149037, AP=6.686165515, AY=8.054437246
    AL,AR,BA  ='Simple CEA'!AG143   <- as written in AL48  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=7.124276783, AR=12.41716453, BA=14.9582406
[50] C="Adjustments for other benefits"
    F  ='Simple CEA'!I127   <- as written in F50  fmt #,##0.0
        values: F=
[51] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F  ='Simple CEA'!I128   <- as written in F51  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=19.21605846
    H  ='Simple CEA'!I146   <- as written in H51  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=23.0642954
    I  ='Simple CEA'!J128   <- as written in I51  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=9.741432384
    K  ='Simple CEA'!J146   <- as written in K51  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=11.57217201
    L,O,AM,AV  ='Simple CEA'!K128   <- as written in L51  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=17.67413226, O=15.82405033, AM=6.812464623, AV=6.020353093
    N,Q,AO,AX  ='Simple CEA'!K146   <- as written in N51  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=20.94983828, Q=19.32110174, AO=8.586905199, AX=7.127536114
    R,AS  ='Simple CEA'!M128   <- as written in R51  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=12.07996687, AS=4.830382882
    T,AU  ='Simple CEA'!M146   <- as written in T51  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=14.25113839, AU=6.088551233
    U  ='Simple CEA'!N128   <- as written in U51  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=15.82405033
    W  ='Simple CEA'!N146   <- as written in W51  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=19.32110174
    X  ='Simple CEA'!O128   <- as written in X51  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=27.94367868
    Z  ='Simple CEA'!O146   <- as written in Z51  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=34.00559456
    AA  ='Simple CEA'!P128   <- as written in AA51  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=37.00312388
    AC  ='Simple CEA'!P146   <- as written in AC51  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=45.04404506
    AD  ='Simple CEA'!Q128   <- as written in AD51  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=29.58449185
    AF  ='Simple CEA'!Q146   <- as written in AF51  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=35.06432574
    AG  ='Simple CEA'!S128   <- as written in AG51  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=3.751877996
    AI  ='Simple CEA'!S146   <- as written in AI51  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=4.422807564
    AJ,AP,AY  ='Simple CEA'!AG128   <- as written in AJ51  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=4.958058751, AP=8.325908162, AY=10.08029848
    AL,AR,BA  ='Simple CEA'!AG146   <- as written in AL51  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=5.881869956, AR=10.49455491, BA=12.60329311
[52] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F  ='Simple CEA'!I129   <- as written in F52  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=17.6577792
    H  ='Simple CEA'!I147   <- as written in H52  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=27.45787468
    I  ='Simple CEA'!J129   <- as written in I52  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=8.884168789
    K  ='Simple CEA'!J147   <- as written in K52  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=13.85074615
    L,O,AM,AV  ='Simple CEA'!K129   <- as written in L52  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=16.09627247, O=14.7221822, AM=6.492933925, AV=5.478839594
    N,Q,AO,AX  ='Simple CEA'!K147   <- as written in N52  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=25.0983052, Q=22.80314601, AO=9.964431775, AX=8.543035163
    R,AS  ='Simple CEA'!M129   <- as written in R52  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=10.9540636, AS=4.603819413
    T,AU  ='Simple CEA'!M147   <- as written in T52  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=17.13091743, AU=7.065287431
    U  ='Simple CEA'!N129   <- as written in U52  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=14.7221822
    W  ='Simple CEA'!N147   <- as written in W52  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=22.80314601
    X  ='Simple CEA'!O129   <- as written in X52  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=25.93511777
    Z  ='Simple CEA'!O147   <- as written in Z52  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=40.20162839
    AA  ='Simple CEA'!P129   <- as written in AA52  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=34.34362007
    AC  ='Simple CEA'!P147   <- as written in AC52  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=53.25509735
    AD  ='Simple CEA'!Q129   <- as written in AD52  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=26.93000838
    AF  ='Simple CEA'!Q147   <- as written in AF52  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=42.0284332
    AG  ='Simple CEA'!S129   <- as written in AG52  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=3.404472383
    AI  ='Simple CEA'!S147   <- as written in AI52  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=5.311867401
    AJ,AP,AY  ='Simple CEA'!AG129   <- as written in AJ52  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=4.516930448, AP=7.935391162, AY=9.545305566
    AL,AR,BA  ='Simple CEA'!AG147   <- as written in AL52  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=7.045546911, AR=12.17811004, BA=14.69301813
[53] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F  ='Simple CEA'!I130   <- as written in F53  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=20.94509952
    H  ='Simple CEA'!I148   <- as written in H53  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=21.83719829
    I  ='Simple CEA'!J130   <- as written in I53  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=10.33338613
    K  ='Simple CEA'!J148   <- as written in K53  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=11.21901039
    L,O,AM,AV  ='Simple CEA'!K130   <- as written in L53  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=19.07626086, O=17.35888987, AM=7.432922383, AV=6.300447673
    N,Q,AO,AX  ='Simple CEA'!K148   <- as written in N53  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=19.97497569, Q=18.24239935, AO=8.19789621, AX=6.991856711
    R,AS  ='Simple CEA'!M130   <- as written in R53  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=12.86739326, AS=5.153900369
    T,AU  ='Simple CEA'!M148   <- as written in T53  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=13.74690829, AU=5.929142661
    U  ='Simple CEA'!N130   <- as written in U53  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=17.35888987
    W  ='Simple CEA'!N148   <- as written in W53  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=18.24239935
    X  ='Simple CEA'!O130   <- as written in X53  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=30.92672165
    Z  ='Simple CEA'!O148   <- as written in Z53  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=31.81323626
    AA  ='Simple CEA'!P130   <- as written in AA53  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=41.10141098
    AC  ='Simple CEA'!P148   <- as written in AC53  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=41.99457377
    AD  ='Simple CEA'!Q130   <- as written in AD53  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=32.23140697
    AF  ='Simple CEA'!Q148   <- as written in AF53  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=33.13217156
    AG  ='Simple CEA'!S130   <- as written in AG53  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=3.738710322
    AI  ='Simple CEA'!S148   <- as written in AI53  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=4.523487791
    AJ,AP,AY  ='Simple CEA'!AG130   <- as written in AJ53  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=5.102229235, AP=9.155580965, AY=11.09965615
    AL,AR,BA  ='Simple CEA'!AG148   <- as written in AL53  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=5.858196586, AR=9.947749079, BA=11.9130217
[55] C="Additional adjustments"
[56] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F  ='Simple CEA'!I133   <- as written in F56  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=17.45378274
    H  ='Simple CEA'!I151   <- as written in H56  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=24.97057269
    I  ='Simple CEA'!J133   <- as written in I56  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=8.79267514
    K  ='Simple CEA'!J151   <- as written in K56  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=12.5794011
    L,O,AM,AV  ='Simple CEA'!K133   <- as written in L56  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=15.93163138, O=14.52416535, AM=6.693929832, AV=6.080695541
    N,Q,AO,AX  ='Simple CEA'!K151   <- as written in N56  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=22.79287908, Q=20.77926212, AO=8.834936082, AX=7.160203693
    R,AS  ='Simple CEA'!M133   <- as written in R56  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=10.85776737, AS=4.666468986
    T,AU  ='Simple CEA'!M151   <- as written in T56  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=15.53386296, AU=5.998195313
    U  ='Simple CEA'!N133   <- as written in U56  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=14.52416535
    W  ='Simple CEA'!N151   <- as written in W56  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=20.77926212
    X  ='Simple CEA'!O133   <- as written in X56  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=25.59585741
    Z  ='Simple CEA'!O151   <- as written in Z56  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=36.61918036
    AA  ='Simple CEA'!P133   <- as written in AA56  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=33.90045272
    AC  ='Simple CEA'!P151   <- as written in AC56  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=48.50030114
    AD  ='Simple CEA'!Q133   <- as written in AD56  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=26.66620909
    AF  ='Simple CEA'!Q151   <- as written in AF56  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=38.15049851
    AG  ='Simple CEA'!S133   <- as written in AG56  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=3.59386692
    AI  ='Simple CEA'!S151   <- as written in AI56  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=4.619491907
    AJ,AP,AY  ='Simple CEA'!AG133   <- as written in AJ56  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=4.767534166, AP=8.042665341, AY=9.720915263
    AL,AR,BA  ='Simple CEA'!AG151   <- as written in AL56  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=6.128102678, AR=10.92348291, BA=13.12945134
[57] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F  ='Simple CEA'!I134   <- as written in F57  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=20.0225754
    H  ='Simple CEA'!I152   <- as written in H57  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=22.27669647
    I  ='Simple CEA'!J134   <- as written in I57  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=10.08675332
    K  ='Simple CEA'!J152   <- as written in K57  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=11.22230969
    L,O,AM,AV  ='Simple CEA'!K134   <- as written in L57  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=18.27639861, O=16.66178616, AM=7.315391175, AV=6.22094138
    N,Q,AO,AX  ='Simple CEA'!K152   <- as written in N57  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=20.33393688, Q=18.53755301, AO=8.138950434, AX=6.9212886
    R,AS  ='Simple CEA'!M134   <- as written in R57  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=12.4557793, AS=5.186983311
    T,AU  ='Simple CEA'!M152   <- as written in T57  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=13.8580382, AU=5.770928589
    U  ='Simple CEA'!N134   <- as written in U57  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=16.66178616
    W  ='Simple CEA'!N152   <- as written in W57  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=18.53755301
    X  ='Simple CEA'!O134   <- as written in X57  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=29.36297493
    Z  ='Simple CEA'!O152   <- as written in Z57  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=32.66862862
    AA  ='Simple CEA'!P134   <- as written in AA57  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=38.88981436
    AC  ='Simple CEA'!P152   <- as written in AC57  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=43.2679899
    AD  ='Simple CEA'!Q134   <- as written in AD57  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=30.59085758
    AF  ='Simple CEA'!Q152   <- as written in AF57  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=34.03474506
    AG  ='Simple CEA'!S134   <- as written in AG57  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=3.866797558
    AI  ='Simple CEA'!S152   <- as written in AI57  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=4.302117673
    AJ,AP,AY  ='Simple CEA'!AG134   <- as written in AJ57  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=5.129597138, AP=8.940563873, AY=10.77018068
    AL,AR,BA  ='Simple CEA'!AG152   <- as written in AL57  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=5.707081939, AR=9.947083412, BA=11.98267661
[58] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F  ='Simple CEA'!I135   <- as written in F58  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=19.53537078
    H  ='Simple CEA'!I153   <- as written in H58  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=22.7829825
    I  ='Simple CEA'!J135   <- as written in I58  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=9.728437742
    K  ='Simple CEA'!J153   <- as written in K58  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=11.38279645
    L,O,AM,AV  ='Simple CEA'!K135   <- as written in L58  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=17.85547999, O=16.26061014, AM=7.217798998, AV=6.143135983
    N,Q,AO,AX  ='Simple CEA'!K153   <- as written in N58  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=20.67383834, Q=18.8594183, AO=8.333338222, AX=7.054852862
    R,AS  ='Simple CEA'!M135   <- as written in R58  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=12.03986596, AS=5.157350958
    T,AU  ='Simple CEA'!M153   <- as written in T58  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=14.08160261, AU=5.874469331
    U  ='Simple CEA'!N135   <- as written in U58  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=16.26061014
    W  ='Simple CEA'!N153   <- as written in W58  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=18.8594183
    X  ='Simple CEA'!O135   <- as written in X58  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=28.74873394
    Z  ='Simple CEA'!O153   <- as written in Z58  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=33.46697497
    AA  ='Simple CEA'!P135   <- as written in AA58  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=37.60236884
    AC  ='Simple CEA'!P153   <- as written in AC58  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=43.86894739
    AD  ='Simple CEA'!Q135   <- as written in AD58  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=29.99126829
    AF  ='Simple CEA'!Q153   <- as written in AF58  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=34.83420604
    AG  ='Simple CEA'!S135   <- as written in AG58  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=3.74487812
    AI  ='Simple CEA'!S153   <- as written in AI58  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=4.308116985
    AJ,AP,AY  ='Simple CEA'!AG135   <- as written in AJ58  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=5.005140881, AP=8.794997449, AY=10.48625879
    AL,AR,BA  ='Simple CEA'!AG153   <- as written in AL58  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=5.780258402, AR=10.20744359, BA=12.2864002
[60] A="Percentage change in cost-effectiveness from sensitivity analysis"
[62] C="Under-five mortality benefits"
[63] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H  =IFERROR((F45-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F63  (pattern 1 of 15 in this row)  fmt 0%
        values: F=0.25, H=-0.1666666667
    I,K  =IFERROR((I45-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I63  (pattern 2 of 15 in this row)  fmt 0%
        values: I=0.25, K=-0.1666666667
    L,N:O,Q  =IFERROR((L45-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L63  (pattern 3 of 15 in this row)  fmt 0%
        values: L=0.25, N=-0.1666666667, O=0.1395698435, Q=-0.240286771
    R,T  =IFERROR((R45-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R63  (pattern 4 of 15 in this row)  fmt 0%
        values: R=0.25, T=-0.1666666667
    U,W  =IFERROR((U45-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U63  (pattern 5 of 15 in this row)  fmt 0%
        values: U=0.25, W=-0.1666666667
    X,Z  =IFERROR((X45-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X63  (pattern 6 of 15 in this row)  fmt 0%
        values: X=0.25, Z=-0.1666666667
    AA,AC  =IFERROR((AA45-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA63  (pattern 7 of 15 in this row)  fmt 0%
        values: AA=0.25, AC=-0.1666666667
    AD,AF  =IFERROR((AD45-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD63  (pattern 8 of 15 in this row)  fmt 0%
        values: AD=0.25, AF=-0.1666666667
    AG,AI  =IFERROR((AG45-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG63  (pattern 9 of 15 in this row)  fmt 0%
        values: AG=0.25, AI=-0.1666666667
    AJ,AL  =IFERROR((AJ45-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ63  (pattern 10 of 15 in this row)  fmt 0%
        values: AJ=0.25, AL=-0.1666666667
    AM,AO  =IFERROR((AM45-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM63  (pattern 11 of 15 in this row)  fmt 0%
        values: AM=0.25, AO=-0.1666666667
    AP,AR  =IFERROR((AP45-'Simple CEA'!$AM$41)/'Simple CEA'!$AM$41,"-")   <- as written in AP63  (pattern 12 of 15 in this row)  fmt 0%
        values: AP=0.259811312, AR=-0.160125792
    AS,AU  =IFERROR((AS45-'Simple CEA'!$AN$41)/'Simple CEA'!$AN$41,"-")   <- as written in AS63  (pattern 13 of 15 in this row)  fmt 0%
        values: AS=0.25, AU=-0.1666666667
    AV,AX  =IFERROR((AV45-'Simple CEA'!$AU$41)/'Simple CEA'!$AU$41,"-")   <- as written in AV63  (pattern 14 of 15 in this row)  fmt 0%
        values: AV=0.25, AX=-0.1666666667
    AY,BA  =IFERROR((AY45-'Simple CEA'!$AV$41)/'Simple CEA'!$AV$41,"-")   <- as written in AY63  (pattern 15 of 15 in this row)  fmt 0%
        values: AY=0.25, BA=-0.1666666667
[64] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H  =IFERROR((F46-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F64  (pattern 1 of 15 in this row)  fmt 0%
        values: F=0.6812473073, H=-0.6812473073
    I,K  =IFERROR((I46-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I64  (pattern 2 of 15 in this row)  fmt 0%
        values: I=0.7378008722, K=-0.7378008722
    L,N:O,Q  =IFERROR((L46-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L64  (pattern 3 of 15 in this row)  fmt 0%
        values: L=0.6144434422, N=-0.9216651632, O=0.5045313078, Q=-0.8788447025
    R,T  =IFERROR((R46-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R64  (pattern 4 of 15 in this row)  fmt 0%
        values: R=0.5307561879, T=-0.7961342819
    U,W  =IFERROR((U46-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U64  (pattern 5 of 15 in this row)  fmt 0%
        values: U=0.6503281, W=-0.8671041334
    X,Z  =IFERROR((X46-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X64  (pattern 6 of 15 in this row)  fmt 0%
        values: X=0.7374853672, Z=-0.8603995951
    AA,AC  =IFERROR((AA46-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA64  (pattern 7 of 15 in this row)  fmt 0%
        values: AA=0.8684134028, AC=-0.9769650782
    AD,AF  =IFERROR((AD46-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD64  (pattern 8 of 15 in this row)  fmt 0%
        values: AD=0.7905872615, AF=-0.7905872615
    AG,AI  =IFERROR((AG46-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG64  (pattern 9 of 15 in this row)  fmt 0%
        values: AG=0.9590322884, AI=-0.9590322884
    AJ,AL  =IFERROR((AJ46-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ64  (pattern 10 of 15 in this row)  fmt 0%
        values: AJ=0.9433484597, AL=-0.9433484597
    AM,AO  =IFERROR((AM46-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM64  (pattern 11 of 15 in this row)  fmt 0%
        values: AM=0.5379047514, AO=-0.5379047514
    AP,AR  =IFERROR((AP46-'Simple CEA'!$AM$41)/'Simple CEA'!$AM$41,"-")   <- as written in AP64  (pattern 12 of 15 in this row)  fmt 0%
        values: AP=0.4429334569, AR=-0.4272353577
    AS,AU  =IFERROR((AS46-'Simple CEA'!$AN$41)/'Simple CEA'!$AN$41,"-")   <- as written in AS64  (pattern 13 of 15 in this row)  fmt 0%
        values: AS=0.8562758301, AU=-0.8562758301
    AV,AX  =IFERROR((AV46-'Simple CEA'!$AU$41)/'Simple CEA'!$AU$41,"-")   <- as written in AV64  (pattern 14 of 15 in this row)  fmt 0%
        values: AV=0.9587741511, AX=-0.9587741511
    AY,BA  =IFERROR((AY46-'Simple CEA'!$AV$41)/'Simple CEA'!$AV$41,"-")   <- as written in AY64  (pattern 15 of 15 in this row)  fmt 0%
        values: AY=0.5867570684, BA=-0.8801356026
[65] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H  =IFERROR((F47-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F65  (pattern 1 of 15 in this row)  fmt 0%
        values: F=-0.4, H=0.3
    I,K  =IFERROR((I47-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I65  (pattern 2 of 15 in this row)  fmt 0%
        values: I=-0.4, K=0.3
    L,N:O,Q  =IFERROR((L47-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L65  (pattern 3 of 15 in this row)  fmt 0%
        values: L=-0.4, N=0.3, O=-0.4530064751, Q=0.1851526372
    R,T  =IFERROR((R47-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R65  (pattern 4 of 15 in this row)  fmt 0%
        values: R=-0.4, T=0.3
    U,W  =IFERROR((U47-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U65  (pattern 5 of 15 in this row)  fmt 0%
        values: U=-0.4, W=0.3
    X,Z  =IFERROR((X47-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X65  (pattern 6 of 15 in this row)  fmt 0%
        values: X=-0.4, Z=0.3
    AA,AC  =IFERROR((AA47-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA65  (pattern 7 of 15 in this row)  fmt 0%
        values: AA=-0.4, AC=0.3
    AD,AF  =IFERROR((AD47-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD65  (pattern 8 of 15 in this row)  fmt 0%
        values: AD=-0.4, AF=0.3
    AG,AI  =IFERROR((AG47-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG65  (pattern 9 of 15 in this row)  fmt 0%
        values: AG=-0.4, AI=0.3
    AJ,AL  =IFERROR((AJ47-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ65  (pattern 10 of 15 in this row)  fmt 0%
        values: AJ=-0.4, AL=0.3
    AM,AO  =IFERROR((AM47-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM65  (pattern 11 of 15 in this row)  fmt 0%
        values: AM=-0.4, AO=0.3
    AP,AR  =IFERROR((AP47-'Simple CEA'!$AM$41)/'Simple CEA'!$AM$41,"-")   <- as written in AP65  (pattern 12 of 15 in this row)  fmt 0%
        values: AP=-0.3952905702, AR=0.3102037645
    AS,AU  =IFERROR((AS47-'Simple CEA'!$AN$41)/'Simple CEA'!$AN$41,"-")   <- as written in AS65  (pattern 13 of 15 in this row)  fmt 0%
        values: AS=-0.4, AU=0.3
    AV,AX  =IFERROR((AV47-'Simple CEA'!$AU$41)/'Simple CEA'!$AU$41,"-")   <- as written in AV65  (pattern 14 of 15 in this row)  fmt 0%
        values: AV=-0.4, AX=0.3
    AY,BA  =IFERROR((AY47-'Simple CEA'!$AV$41)/'Simple CEA'!$AV$41,"-")   <- as written in AY65  (pattern 15 of 15 in this row)  fmt 0%
        values: AY=-0.4, BA=0.3
[66] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H  =IFERROR((F48-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F66  (pattern 1 of 15 in this row)  fmt 0%
        values: F=-0.3, H=0.3
    I,K  =IFERROR((I48-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I66  (pattern 2 of 15 in this row)  fmt 0%
        values: I=-0.3, K=0.3
    L,N:O,Q  =IFERROR((L48-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L66  (pattern 3 of 15 in this row)  fmt 0%
        values: L=-0.3, N=0.3, O=-0.3618408876, Q=0.1851526372
    R,T  =IFERROR((R48-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R66  (pattern 4 of 15 in this row)  fmt 0%
        values: R=-0.3, T=0.3
    U,W  =IFERROR((U48-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U66  (pattern 5 of 15 in this row)  fmt 0%
        values: U=-0.3, W=0.3
    X,Z  =IFERROR((X48-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X66  (pattern 6 of 15 in this row)  fmt 0%
        values: X=-0.3, Z=0.3
    AA,AC  =IFERROR((AA48-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA66  (pattern 7 of 15 in this row)  fmt 0%
        values: AA=-0.3, AC=0.3
    AD,AF  =IFERROR((AD48-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD66  (pattern 8 of 15 in this row)  fmt 0%
        values: AD=-0.3, AF=0.3
    AG,AI  =IFERROR((AG48-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG66  (pattern 9 of 15 in this row)  fmt 0%
        values: AG=-0.3, AI=0.3
    AJ,AL  =IFERROR((AJ48-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ66  (pattern 10 of 15 in this row)  fmt 0%
        values: AJ=-0.3, AL=0.3
    AM,AO  =IFERROR((AM48-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM66  (pattern 11 of 15 in this row)  fmt 0%
        values: AM=-0.3, AO=0.3
    AP,AR  =IFERROR((AP48-'Simple CEA'!$AM$41)/'Simple CEA'!$AM$41,"-")   <- as written in AP66  (pattern 12 of 15 in this row)  fmt 0%
        values: AP=-0.2945056653, AR=0.3102037645
    AS,AU  =IFERROR((AS48-'Simple CEA'!$AN$41)/'Simple CEA'!$AN$41,"-")   <- as written in AS66  (pattern 13 of 15 in this row)  fmt 0%
        values: AS=-0.3, AU=0.3
    AV,AX  =IFERROR((AV48-'Simple CEA'!$AU$41)/'Simple CEA'!$AU$41,"-")   <- as written in AV66  (pattern 14 of 15 in this row)  fmt 0%
        values: AV=-0.3, AX=0.3
    AY,BA  =IFERROR((AY48-'Simple CEA'!$AV$41)/'Simple CEA'!$AV$41,"-")   <- as written in AY66  (pattern 15 of 15 in this row)  fmt 0%
        values: AY=-0.3, BA=0.3
[68] C="Adjustments for other benefits"
[69] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H  =IFERROR((F51-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F69  (pattern 1 of 15 in this row)  fmt 0%
        values: F=-0.1016817963, H=0.07821676635
    I,K  =IFERROR((I51-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I69  (pattern 2 of 15 in this row)  fmt 0%
        values: I=-0.09602327744, K=0.07386405957
    L,N:O,Q  =IFERROR((L51-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L69  (pattern 3 of 15 in this row)  fmt 0%
        values: L=-0.09482342543, N=0.07294109648, O=-0.1895749414, Q=-0.01047426662
    R,T  =IFERROR((R51-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R69  (pattern 4 of 15 in this row)  fmt 0%
        values: R=-0.09221988401, T=0.07093837232
    U,W  =IFERROR((U51-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U69  (pattern 5 of 15 in this row)  fmt 0%
        values: U=-0.1110406009, W=0.08541584685
    X,Z  =IFERROR((X51-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X69  (pattern 6 of 15 in this row)  fmt 0%
        values: X=-0.1092222689, Z=0.08401712996
    AA,AC  =IFERROR((AA51-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA69  (pattern 7 of 15 in this row)  fmt 0%
        values: AA=-0.1093884021, AC=0.08414492466
    AD,AF  =IFERROR((AD51-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD69  (pattern 8 of 15 in this row)  fmt 0%
        values: AD=-0.09477135393, AF=0.07290104149
    AG,AI  =IFERROR((AG51-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG69  (pattern 9 of 15 in this row)  fmt 0%
        values: AG=-0.09179665157, AI=0.0706128089
    AJ,AL  =IFERROR((AJ51-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ69  (pattern 10 of 15 in this row)  fmt 0%
        values: AJ=-0.09527990387, AL=0.07329223375
    AM,AO  =IFERROR((AM51-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM69  (pattern 11 of 15 in this row)  fmt 0%
        values: AM=-0.1283291297, AO=0.09871471518
    AP,AR  =IFERROR((AP51-'Simple CEA'!$AM$41)/'Simple CEA'!$AM$41,"-")   <- as written in AP69  (pattern 12 of 15 in this row)  fmt 0%
        values: AP=-0.1214873418, AR=0.1073385815
    AS,AU  =IFERROR((AS51-'Simple CEA'!$AN$41)/'Simple CEA'!$AN$41,"-")   <- as written in AS69  (pattern 13 of 15 in this row)  fmt 0%
        values: AS=-0.1283291297, AU=0.09871471518
    AV,AX  =IFERROR((AV51-'Simple CEA'!$AU$41)/'Simple CEA'!$AU$41,"-")   <- as written in AV69  (pattern 14 of 15 in this row)  fmt 0%
        values: AV=-0.09415961013, AX=0.07243046933
    AY,BA  =IFERROR((AY51-'Simple CEA'!$AV$41)/'Simple CEA'!$AV$41,"-")   <- as written in AY69  (pattern 15 of 15 in this row)  fmt 0%
        values: AY=-0.1239352023, BA=0.09533477104
[70] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H  =IFERROR((F52-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F70  (pattern 1 of 15 in this row)  fmt 0%
        values: F=-0.1745287137, H=0.2836091598
    I,K  =IFERROR((I52-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I70  (pattern 2 of 15 in this row)  fmt 0%
        values: I=-0.1755748572, K=0.2853091429
    L,N:O,Q  =IFERROR((L52-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L70  (pattern 3 of 15 in this row)  fmt 0%
        values: L=-0.1756331479, N=0.2854038654, O=-0.2460068614, Q=0.1678578211
    R,T  =IFERROR((R52-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R70  (pattern 4 of 15 in this row)  fmt 0%
        values: R=-0.1768287753, T=0.2873467599
    U,W  =IFERROR((U52-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U70  (pattern 5 of 15 in this row)  fmt 0%
        values: U=-0.1729410631, W=0.2810292275
    X,Z  =IFERROR((X52-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X70  (pattern 6 of 15 in this row)  fmt 0%
        values: X=-0.1732503931, Z=0.2815318889
    AA,AC  =IFERROR((AA52-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA70  (pattern 7 of 15 in this row)  fmt 0%
        values: AA=-0.1733988067, AC=0.2817730609
    AD,AF  =IFERROR((AD52-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD70  (pattern 8 of 15 in this row)  fmt 0%
        values: AD=-0.1759934512, AF=0.2859893581
    AG,AI  =IFERROR((AG52-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG70  (pattern 9 of 15 in this row)  fmt 0%
        values: AG=-0.1758918543, AI=0.2858242633
    AJ,AL  =IFERROR((AJ52-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ70  (pattern 10 of 15 in this row)  fmt 0%
        values: AJ=-0.1757746419, AL=0.2856337932
    AM,AO  =IFERROR((AM52-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM70  (pattern 11 of 15 in this row)  fmt 0%
        values: AM=-0.169213834, AO=0.2749724803
    AP,AR  =IFERROR((AP52-'Simple CEA'!$AM$41)/'Simple CEA'!$AM$41,"-")   <- as written in AP70  (pattern 12 of 15 in this row)  fmt 0%
        values: AP=-0.1626929522, AR=0.2849798025
    AS,AU  =IFERROR((AS52-'Simple CEA'!$AN$41)/'Simple CEA'!$AN$41,"-")   <- as written in AS70  (pattern 13 of 15 in this row)  fmt 0%
        values: AS=-0.169213834, AU=0.2749724803
    AV,AX  =IFERROR((AV52-'Simple CEA'!$AU$41)/'Simple CEA'!$AU$41,"-")   <- as written in AV70  (pattern 14 of 15 in this row)  fmt 0%
        values: AV=-0.1756373558, AX=0.2854107032
    AY,BA  =IFERROR((AY52-'Simple CEA'!$AV$41)/'Simple CEA'!$AV$41,"-")   <- as written in AY70  (pattern 15 of 15 in this row)  fmt 0%
        values: AY=-0.1704306965, BA=0.2769498818
[71] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H  =IFERROR((F53-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F71  (pattern 1 of 15 in this row)  fmt 0%
        values: F=-0.02085205376, H=0.02085205376
    I,K  =IFERROR((I53-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I71  (pattern 2 of 15 in this row)  fmt 0%
        values: I=-0.04109168402, K=0.04109168402
    L,N:O,Q  =IFERROR((L53-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L71  (pattern 3 of 15 in this row)  fmt 0%
        values: L=-0.02301373542, N=0.02301373542, O=-0.1109684914, Q=-0.06571975899
    R,T  =IFERROR((R53-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R71  (pattern 4 of 15 in this row)  fmt 0%
        values: R=-0.03304670737, T=0.03304670737
    U,W  =IFERROR((U53-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U71  (pattern 5 of 15 in this row)  fmt 0%
        values: U=-0.02481678321, W=0.02481678321
    X,Z  =IFERROR((X53-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X71  (pattern 6 of 15 in this row)  fmt 0%
        values: X=-0.0141299842, Z=0.0141299842
    AA,AC  =IFERROR((AA53-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA71  (pattern 7 of 15 in this row)  fmt 0%
        values: AA=-0.01074856736, AC=0.01074856736
    AD,AF  =IFERROR((AD53-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD71  (pattern 8 of 15 in this row)  fmt 0%
        values: AD=-0.0137808334, AF=0.0137808334
    AG,AI  =IFERROR((AG53-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG71  (pattern 9 of 15 in this row)  fmt 0%
        values: AG=-0.09498410215, AI=0.09498410215
    AJ,AL  =IFERROR((AJ53-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ71  (pattern 10 of 15 in this row)  fmt 0%
        values: AJ=-0.06897244355, AL=0.06897244355
    AM,AO  =IFERROR((AM53-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM71  (pattern 11 of 15 in this row)  fmt 0%
        values: AM=-0.04894010011, AO=0.04894010011
    AP,AR  =IFERROR((AP53-'Simple CEA'!$AM$41)/'Simple CEA'!$AM$41,"-")   <- as written in AP71  (pattern 12 of 15 in this row)  fmt 0%
        values: AP=-0.03394397175, AR=0.04964207097
    AS,AU  =IFERROR((AS53-'Simple CEA'!$AN$41)/'Simple CEA'!$AN$41,"-")   <- as written in AS71  (pattern 13 of 15 in this row)  fmt 0%
        values: AS=-0.06994850518, AU=0.06994850518
    AV,AX  =IFERROR((AV53-'Simple CEA'!$AU$41)/'Simple CEA'!$AU$41,"-")   <- as written in AV71  (pattern 14 of 15 in this row)  fmt 0%
        values: AV=-0.05201573914, AX=0.05201573914
    AY,BA  =IFERROR((AY53-'Simple CEA'!$AV$41)/'Simple CEA'!$AV$41,"-")   <- as written in AY71  (pattern 15 of 15 in this row)  fmt 0%
        values: AY=-0.03534423731, BA=0.03534423731
[73] C="Additional adjustments"
[74] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H  =IFERROR((F56-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F74  (pattern 1 of 15 in this row)  fmt 0%
        values: F=-0.1840652029, H=0.1673320027
    I,K  =IFERROR((I56-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I74  (pattern 2 of 15 in this row)  fmt 0%
        values: I=-0.1840652029, K=0.1673320027
    L,N:O,Q  =IFERROR((L56-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L74  (pattern 3 of 15 in this row)  fmt 0%
        values: L=-0.1840652029, N=0.1673320027, O=-0.2561482488, Q=0.06420507807
    R,T  =IFERROR((R56-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R74  (pattern 4 of 15 in this row)  fmt 0%
        values: R=-0.1840652029, T=0.1673320027
    U,W  =IFERROR((U56-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U74  (pattern 5 of 15 in this row)  fmt 0%
        values: U=-0.1840652029, W=0.1673320027
    X,Z  =IFERROR((X56-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X74  (pattern 6 of 15 in this row)  fmt 0%
        values: X=-0.1840652029, Z=0.1673320027
    AA,AC  =IFERROR((AA56-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA74  (pattern 7 of 15 in this row)  fmt 0%
        values: AA=-0.1840652029, AC=0.1673320027
    AD,AF  =IFERROR((AD56-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD74  (pattern 8 of 15 in this row)  fmt 0%
        values: AD=-0.1840652029, AF=0.1673320027
    AG,AI  =IFERROR((AG56-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG74  (pattern 9 of 15 in this row)  fmt 0%
        values: AG=-0.1300458132, AI=0.1182234665
    AJ,AL  =IFERROR((AJ56-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ74  (pattern 10 of 15 in this row)  fmt 0%
        values: AJ=-0.1300458132, AL=0.1182234665
    AM,AO  =IFERROR((AM56-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM74  (pattern 11 of 15 in this row)  fmt 0%
        values: AM=-0.143495935, AO=0.13045085
    AP,AR  =IFERROR((AP56-'Simple CEA'!$AM$41)/'Simple CEA'!$AM$41,"-")   <- as written in AP74  (pattern 12 of 15 in this row)  fmt 0%
        values: AP=-0.1513738598, AR=0.152597149
    AS,AU  =IFERROR((AS56-'Simple CEA'!$AN$41)/'Simple CEA'!$AN$41,"-")   <- as written in AS74  (pattern 13 of 15 in this row)  fmt 0%
        values: AS=-0.1579083518, AU=0.08240946046
    AV,AX  =IFERROR((AV56-'Simple CEA'!$AU$41)/'Simple CEA'!$AU$41,"-")   <- as written in AV74  (pattern 14 of 15 in this row)  fmt 0%
        values: AV=-0.08508030431, AX=0.07734573119
    AY,BA  =IFERROR((AY56-'Simple CEA'!$AV$41)/'Simple CEA'!$AV$41,"-")   <- as written in AY74  (pattern 15 of 15 in this row)  fmt 0%
        values: AY=-0.1551687006, BA=0.1410624551
[75] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H  =IFERROR((F57-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F75  (pattern 1 of 15 in this row)  fmt 0%
        values: F=-0.06397849462, H=0.04139784946
    I,K  =IFERROR((I57-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I75  (pattern 2 of 15 in this row)  fmt 0%
        values: I=-0.06397849462, K=0.04139784946
    L,N:O,Q  =IFERROR((L57-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L75  (pattern 3 of 15 in this row)  fmt 0%
        values: L=-0.06397849462, N=0.04139784946, O=-0.1466704957, Q=-0.05060353253
    R,T  =IFERROR((R57-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R75  (pattern 4 of 15 in this row)  fmt 0%
        values: R=-0.06397849462, T=0.04139784946
    U,W  =IFERROR((U57-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U75  (pattern 5 of 15 in this row)  fmt 0%
        values: U=-0.06397849462, W=0.04139784946
    X,Z  =IFERROR((X57-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X75  (pattern 6 of 15 in this row)  fmt 0%
        values: X=-0.06397849462, Z=0.04139784946
    AA,AC  =IFERROR((AA57-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA75  (pattern 7 of 15 in this row)  fmt 0%
        values: AA=-0.06397849462, AC=0.04139784946
    AD,AF  =IFERROR((AD57-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD75  (pattern 8 of 15 in this row)  fmt 0%
        values: AD=-0.06397849462, AF=0.04139784946
    AG,AI  =IFERROR((AG57-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG75  (pattern 9 of 15 in this row)  fmt 0%
        values: AG=-0.06397849462, AI=0.04139784946
    AJ,AL  =IFERROR((AJ57-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ75  (pattern 10 of 15 in this row)  fmt 0%
        values: AJ=-0.06397849462, AL=0.04139784946
    AM,AO  =IFERROR((AM57-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM75  (pattern 11 of 15 in this row)  fmt 0%
        values: AM=-0.06397849462, AO=0.04139784946
    AP,AR  =IFERROR((AP57-'Simple CEA'!$AM$41)/'Simple CEA'!$AM$41,"-")   <- as written in AP75  (pattern 12 of 15 in this row)  fmt 0%
        values: AP=-0.05663161539, AR=0.04957183285
    AS,AU  =IFERROR((AS57-'Simple CEA'!$AN$41)/'Simple CEA'!$AN$41,"-")   <- as written in AS75  (pattern 13 of 15 in this row)  fmt 0%
        values: AS=-0.06397849462, AU=0.04139784946
    AV,AX  =IFERROR((AV57-'Simple CEA'!$AU$41)/'Simple CEA'!$AU$41,"-")   <- as written in AV75  (pattern 14 of 15 in this row)  fmt 0%
        values: AV=-0.06397849462, AX=0.04139784946
    AY,BA  =IFERROR((AY57-'Simple CEA'!$AV$41)/'Simple CEA'!$AV$41,"-")   <- as written in AY75  (pattern 15 of 15 in this row)  fmt 0%
        values: AY=-0.06397849462, BA=0.04139784946
[76] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H  =IFERROR((F58-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F76  (pattern 1 of 15 in this row)  fmt 0%
        values: F=-0.08675448592, H=0.06506586444
    I,K  =IFERROR((I58-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I76  (pattern 2 of 15 in this row)  fmt 0%
        values: I=-0.09722914266, K=0.05629055627
    L,N:O,Q  =IFERROR((L58-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L76  (pattern 3 of 15 in this row)  fmt 0%
        values: L=-0.08553574391, N=0.05880582394, O=-0.1672166324, Q=-0.0341192765
    R,T  =IFERROR((R58-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R76  (pattern 4 of 15 in this row)  fmt 0%
        values: R=-0.0952333703, T=0.05819817074
    U,W  =IFERROR((U58-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U76  (pattern 5 of 15 in this row)  fmt 0%
        values: U=-0.08651565725, W=0.05947951436
    X,Z  =IFERROR((X58-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X76  (pattern 6 of 15 in this row)  fmt 0%
        values: X=-0.08355903002, Z=0.06684722402
    AA,AC  =IFERROR((AA58-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA76  (pattern 7 of 15 in this row)  fmt 0%
        values: AA=-0.09496544361, AC=0.05586202565
    AD,AF  =IFERROR((AD58-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD76  (pattern 8 of 15 in this row)  fmt 0%
        values: AD=-0.08232477584, AF=0.06585982067
    AG,AI  =IFERROR((AG58-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG76  (pattern 9 of 15 in this row)  fmt 0%
        values: AG=-0.09349108582, AI=0.042850081
    AJ,AL  =IFERROR((AJ58-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ76  (pattern 10 of 15 in this row)  fmt 0%
        values: AJ=-0.0866886081, AL=0.05475069986
    AM,AO  =IFERROR((AM58-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM76  (pattern 11 of 15 in this row)  fmt 0%
        values: AM=-0.07646564316, AO=0.06627022407
    AP,AR  =IFERROR((AP58-'Simple CEA'!$AM$41)/'Simple CEA'!$AM$41,"-")   <- as written in AP76  (pattern 12 of 15 in this row)  fmt 0%
        values: AP=-0.07199113455, AR=0.07704387588
    AS,AU  =IFERROR((AS58-'Simple CEA'!$AN$41)/'Simple CEA'!$AN$41,"-")   <- as written in AS76  (pattern 13 of 15 in this row)  fmt 0%
        values: AS=-0.06932582605, AU=0.06008238258
    AV,AX  =IFERROR((AV58-'Simple CEA'!$AU$41)/'Simple CEA'!$AU$41,"-")   <- as written in AV76  (pattern 14 of 15 in this row)  fmt 0%
        values: AV=-0.07568532804, AX=0.06149432903
    AY,BA  =IFERROR((AY58-'Simple CEA'!$AV$41)/'Simple CEA'!$AV$41,"-")   <- as written in AY76  (pattern 15 of 15 in this row)  fmt 0%
        values: AY=-0.08865375334, BA=0.06779404667
[78] A="Ratio of difference in cost-effectiveness value to difference in input value"
[80] C="Under-five mortality benefits"
[81] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  =IFERROR(ABS(F63)/ABS(F9),"-")   <- as written in F81  fmt #,##0.0
        values: F=1.25, H=0.8333333333, I=1.25, K=0.8333333333, L=1.25, N=0.8333333333, O=0.6978492175, Q=1.201433855, R=1.25, T=0.8333333333, U=1.25, W=0.8333333333, X=1.25, Z=0.8333333333, AA=1.25, AC=0.8333333333, AD=1.25, AF=0.8333333333, AG=1.25, AI=0.8333333333, AJ=1.25, AL=0.8333333333, AM=1.25, AO=0.8333333333, AP=1.29905656, AR=0.80062896, AS=1.25, AU=0.8333333333, AV=1.25, AX=0.8333333333, AY=1.25, BA=0.8333333333
[82] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  =IFERROR(ABS(F64)/ABS(F10),"-")   <- as written in F82  fmt #,##0.0
        values: F=4.541648715, H=4.541648715, I=7.378008722, K=7.378008722, L=6.144434422, N=6.144434422, O=5.045313078, Q=5.858964683, R=5.307561879, T=5.307561879, U=4.335520667, W=4.335520667, X=2.458284557, Z=2.458284557, AA=2.171033507, AC=2.171033507, AD=3.952936307, AF=3.952936307, AG=19.18064577, AI=19.18064577, AJ=9.433484597, AL=9.433484597, AM=5.379047514, AO=5.379047514, AP=4.429334569, AR=4.272353577, AS=8.562758301, AU=8.562758301, AV=9.587741511, AX=9.587741511, AY=5.867570684, BA=5.867570684
[83] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  =IFERROR(ABS(F65)/ABS(F11),"-")   <- as written in F83  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=1.132516188, Q=0.6171754575, R=1, T=1, U=1, W=1, X=1, Z=1, AA=1, AC=1, AD=1, AF=1, AG=1, AI=1, AJ=1, AL=1, AM=1, AO=1, AP=0.9882264256, AR=1.034012548, AS=1, AU=1, AV=1, AX=1, AY=1, BA=1
[84] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  =IFERROR(ABS(F66)/ABS(F12),"-")   <- as written in F84  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=1.206136292, Q=0.6171754575, R=1, T=1, U=1, W=1, X=1, Z=1, AA=1, AC=1, AD=1, AF=1, AG=1, AI=1, AJ=1, AL=1, AM=1, AO=1, AP=0.9816855509, AR=1.034012548, AS=1, AU=1, AV=1, AX=1, AY=1, BA=1
[86] C="Adjustments for other benefits"
[87] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  =IFERROR(ABS(F69)/ABS(F15),"-")   <- as written in F87  fmt #,##0.0
        values: F=0.1564335327, H=0.1564335327, I=0.1477281191, K=0.1477281191, L=0.145882193, N=0.145882193, O=0.2916537559, Q=0.02094853324, R=0.1418767446, T=0.1418767446, U=0.1708316937, W=0.1708316937, X=0.1680342599, Z=0.1680342599, AA=0.1682898493, AC=0.1682898493, AD=0.145802083, AF=0.145802083, AG=0.1412256178, AI=0.1412256178, AJ=0.1465844675, AL=0.1465844675, AM=0.1974294304, AO=0.1974294304, AP=0.1869036028, AR=0.214677163, AS=0.1974294304, AU=0.1974294304, AV=0.1448609387, AX=0.1448609387, AY=0.1906695421, BA=0.1906695421
[88] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  =IFERROR(ABS(F70)/ABS(F16),"-")   <- as written in F88  fmt #,##0.0
        values: F=0.2181608921, H=0.2181608921, I=0.2194685715, K=0.2194685715, L=0.2195414349, N=0.2195414349, O=0.3075085767, Q=0.1291214008, R=0.2210359692, T=0.2210359692, U=0.2161763289, W=0.2161763289, X=0.2165629914, Z=0.2165629914, AA=0.2167485083, AC=0.2167485083, AD=0.219991814, AF=0.219991814, AG=0.2198648179, AI=0.2198648179, AJ=0.2197183024, AL=0.2197183024, AM=0.2115172925, AO=0.2115172925, AP=0.2033661902, AR=0.2192152327, AS=0.2115172925, AU=0.2115172925, AV=0.2195466948, AX=0.2195466948, AY=0.2130383706, BA=0.2130383706
[89] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  =IFERROR(ABS(F71)/ABS(F17),"-")   <- as written in F89  fmt #,##0.0
        values: F=0.04170410751, H=0.04170410751, I=0.08218336803, K=0.08218336803, L=0.04602747085, N=0.04602747085, O=0.2219369828, Q=0.131439518, R=0.06609341473, T=0.06609341473, U=0.04963356642, W=0.04963356642, X=0.02825996839, Z=0.02825996839, AA=0.02149713471, AC=0.02149713471, AD=0.02756166679, AF=0.02756166679, AG=0.1899682043, AI=0.1899682043, AJ=0.1379448871, AL=0.1379448871, AM=0.09788020022, AO=0.09788020022, AP=0.0678879435, AR=0.09928414194, AS=0.1398970104, AU=0.1398970104, AV=0.1040314783, AX=0.1040314783, AY=0.07068847462, BA=0.07068847462
[91] C="Additional adjustments"
[92] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  =IFERROR(ABS(F74)/ABS(F20),"-")   <- as written in F92  fmt #,##0.0
        values: F=0.3346640053, H=0.3346640053, I=0.3346640053, K=0.3346640053, L=0.3346640053, N=0.3346640053, O=0.4657240887, Q=0.1284101561, R=0.3346640053, T=0.3346640053, U=0.3346640053, W=0.3346640053, X=0.3346640053, Z=0.3346640053, AA=0.3346640053, AC=0.3346640053, AD=0.3346640053, AF=0.3346640053, AG=0.2364469331, AI=0.2364469331, AJ=0.2364469331, AL=0.2364469331, AM=0.2609016999, AO=0.2609016999, AP=0.2752251996, AR=0.3051942981, AS=0.2871060942, AU=0.1648189209, AV=0.1546914624, AX=0.1546914624, AY=0.2821249103, BA=0.2821249103
[93] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  =IFERROR(ABS(F75)/ABS(F21),"-")   <- as written in F93  fmt #,##0.0
        values: F=0.0752688172, H=0.0752688172, I=0.0752688172, K=0.0752688172, L=0.0752688172, N=0.0752688172, O=0.1725535243, Q=0.09200642279, R=0.0752688172, T=0.0752688172, U=0.0752688172, W=0.0752688172, X=0.0752688172, Z=0.0752688172, AA=0.0752688172, AC=0.0752688172, AD=0.0752688172, AF=0.0752688172, AG=0.0752688172, AI=0.0752688172, AJ=0.0752688172, AL=0.0752688172, AM=0.0752688172, AO=0.0752688172, AP=0.06662542987, AR=0.09013060518, AS=0.0752688172, AU=0.0752688172, AV=0.0752688172, AX=0.0752688172, AY=0.0752688172, BA=0.0752688172
[94] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  =IFERROR(ABS(F76)/ABS(F22),"-")   <- as written in F94  fmt #,##0.0
        values: F=0.1084431074, H=0.1084431074, I=0.102346466, K=0.102346466, L=0.1069196799, N=0.1069196799, O=0.1857962582, Q=0.06203504819, R=0.1058148559, T=0.1058148559, U=0.1081445716, W=0.1081445716, X=0.11141204, Z=0.11141204, AA=0.1117240513, AC=0.1117240513, AD=0.1097663678, AF=0.1097663678, AG=0.07790923818, AI=0.07790923818, AJ=0.09125116643, AL=0.09125116643, AM=0.1019541909, AO=0.1019541909, AP=0.0959881794, AR=0.1185290398, AS=0.09243443473, AU=0.09243443473, AV=0.09460666005, AX=0.09460666005, AY=0.1042985333, BA=0.1042985333
```
