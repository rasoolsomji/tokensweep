# Confidence intervals

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="New Incentives – current states of operation" | AG="New Incentives – prospective states"
[2] F="Nigeria" | I="Nigeria" | L="Nigeria" | O="Nigeria" | R="Nigeria" | U="Nigeria" | X="Nigeria" | AA="Nigeria" | AD="Nigeria" | AG="Nigeria" | AJ="Nigeria" | AM="Nigeria" | AP="Nigeria" | AS="Nigeria" | AV="Nigeria" | AY="Nigeria"
[3] A="Simple CEA" | F="Bauchi" | I="Gombe" | L="Jigawa" | O="Kaduna - cohort 17" | R="Kano" | U="Katsina" | X="Kebbi" | AA="Sokoto" | AD="Zamfara" | AG="Adamawa" | AJ="Kaduna" | AM="Niger" | AP="Niger - cohorts 32 & 36" | AS="Niger - cohort 34" | AV="Taraba" | AY="Yobe"
[4] F="25th" | G="Best guess" | H="75th" | I="25th" | J="Best guess" | K="75th" | L="25th" | M="Best guess" | N="75th" | O="25th" | P="Best guess" | Q="75th" | R="25th" | S="Best guess" | T="75th" | U="25th" | V="Best guess" | W="75th" | X="25th" | Y="Best guess" | Z="75th" | AA="25th" | AB="Best guess" | AC="75th" | AD="25th" | AE="Best guess" | AF="75th" | AG="25th" | AH="Best guess" | AI="75th" | AJ="25th" | AK="Best guess" | AL="75th" | AM="25th" | AN="Best guess" | AO="75th" | AP="25th" | AQ="Best guess" | AR="75th" | AS="25th" | AT="Best guess" | AU="75th" | AV="25th" | AW="Best guess" | AX="75th" | AY="25th" | AZ="Best guess" | BA="75th"
[5] A="Final cost-effectiveness estimate (pulled from "Main calcs" sheet)"
    G  ='Main CEA'!I242   <- as written in G5  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: G=20.03960646
    J  ='Main CEA'!J242   <- as written in J5  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=10.02083846
    M,AN,AW  ='Main CEA'!K242   <- as written in M5  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: M=18.1775049, AN=7.304670065, AW=6.395027811
    P,AK,AQ,AZ  ='Main CEA'!L242   <- as written in P5  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: P=9.002767152, AK=5.190946506, AQ=8.772466493, AZ=11.47196265
    S,AT  ='Main CEA'!M242   <- as written in S5  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: S=12.61282684, AT=5.309486223
    V  ='Main CEA'!N242   <- as written in V5  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: V=16.80973361
    Y  ='Main CEA'!O242   <- as written in Y5  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: Y=29.03701301
    AB  ='Main CEA'!P242   <- as written in AB5  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: AB=38.57993882
    AE  ='Main CEA'!Q242   <- as written in AE5  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: AE=31.32991169
    AH  ='Main CEA'!S242   <- as written in AH5  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AH=3.935219868
    H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY  EMPTY (no value, no formula)
[6] A="Uncertainty level about each input"
[8] C="Under-five mortality benefits"
[9] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-0.2, H=0.2, I=-0.2, K=0.2, L=-0.2, N=0.2, O=-0.2, Q=0.2, R=-0.2, T=0.2, U=-0.2, W=0.2, X=-0.2, Z=0.2, AA=-0.2, AC=0.2, AD=-0.2, AF=0.2, AG=-0.2, AI=0.2, AJ=-0.2, AL=0.2, AM=-0.2, AO=0.2, AP=-0.2, AR=0.2, AS=-0.2, AU=0.2, AV=-0.2, AX=0.2, AY=-0.2, BA=0.2  fmt 0%
[10] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-0.15, H=0.15, I=-0.1, K=0.1, L=-0.15, N=0.15, O=-0.15, Q=0.15, R=-0.15, T=0.15, U=-0.2, W=0.2, X=-0.3, Z=0.3, AA=-0.4, AC=0.4, AD=-0.2, AF=0.2, AG=-0.05, AI=0.05, AJ=-0.1, AL=0.1, AM=-0.1, AO=0.1, AP=-0.1, AR=0.1, AS=-0.1, AU=0.1, AV=-0.1, AX=0.1, AY=-0.15, BA=0.15  fmt 0%
[11] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-0.35, H=0.35, I=-0.35, K=0.35, L=-0.35, N=0.35, O=-0.35, Q=0.35, R=-0.35, T=0.35, U=-0.35, W=0.35, X=-0.35, Z=0.35, AA=-0.35, AC=0.35, AD=-0.35, AF=0.35, AG=-0.35, AI=0.35, AJ=-0.35, AL=0.35, AM=-0.35, AO=0.35, AP=-0.35, AR=0.35, AS=-0.35, AU=0.35, AV=-0.35, AX=0.35, AY=-0.35, BA=0.35  fmt 0%
[12] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-0.2, H=0.2, I=-0.2, K=0.2, L=-0.2, N=0.2, O=-0.2, Q=0.2, R=-0.2, T=0.2, U=-0.2, W=0.2, X=-0.2, Z=0.2, AA=-0.2, AC=0.2, AD=-0.2, AF=0.2, AG=-0.2, AI=0.2, AJ=-0.2, AL=0.2, AM=-0.2, AO=0.2, AP=-0.2, AR=0.2, AS=-0.2, AU=0.2, AV=-0.2, AX=0.2, AY=-0.2, BA=0.2  fmt 0%
[14] C="Adjustments for other benefits"
[15] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-0.6, H=0.6, I=-0.6, K=0.6, L=-0.6, N=0.6, O=-0.6, Q=0.6, R=-0.6, T=0.6, U=-0.6, W=0.6, X=-0.6, Z=0.6, AA=-0.6, AC=0.6, AD=-0.6, AF=0.6, AG=-0.6, AI=0.6, AJ=-0.6, AL=0.6, AM=-0.6, AO=0.6, AP=-0.6, AR=0.6, AS=-0.6, AU=0.6, AV=-0.6, AX=0.6, AY=-0.6, BA=0.6  fmt 0%
[16] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-1, H=1, I=-1, K=1, L=-1, N=1, O=-1, Q=1, R=-1, T=1, U=-1, W=1, X=-1, Z=1, AA=-1, AC=1, AD=-1, AF=1, AG=-1, AI=1, AJ=-1, AL=1, AM=-1, AO=1, AP=-1, AR=1, AS=-1, AU=1, AV=-1, AX=1, AY=-1, BA=1  fmt 0%
[17] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-0.5, H=0.5, I=-0.5, K=0.5, L=-0.5, N=0.5, O=-0.5, Q=0.5, R=-0.5, T=0.5, U=-0.5, W=0.5, X=-0.5, Z=0.5, AA=-0.5, AC=0.5, AD=-0.5, AF=0.5, AG=-0.5, AI=0.5, AJ=-0.5, AL=0.5, AM=-0.5, AO=0.5, AP=-0.5, AR=0.5, AS=-0.5, AU=0.5, AV=-0.5, AX=0.5, AY=-0.5, BA=0.5  fmt 0%
[19] C="Additional adjustments"
[20] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=-0.55, H=0.55, I=-0.55, K=0.55, L=-0.55, N=0.55, O=-0.55, Q=0.55, R=-0.55, T=0.55, U=-0.55, W=0.55, X=-0.55, Z=0.55, AA=-0.55, AC=0.55, AD=-0.55, AF=0.55, AG=-0.55, AI=0.55, AJ=-0.55, AL=0.55, AM=-0.55, AO=0.55, AP=-0.55, AR=0.55, AS=-0.55, AU=0.55, AV=-0.55, AX=0.55, AY=-0.55, BA=0.55  fmt 0%
[21] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=0.7, H=-0.7, I=0.7, K=-0.7, L=0.7, N=-0.7, O=0.7, Q=-0.7, R=0.7, T=-0.7, U=0.7, W=-0.7, X=0.7, Z=-0.7, AA=0.7, AC=-0.7, AD=0.7, AF=-0.7, AG=0.7, AI=-0.7, AJ=0.7, AL=-0.7, AM=0.7, AO=-0.7, AP=0.7, AR=-0.7, AS=0.7, AU=-0.7, AV=0.7, AX=-0.7, AY=0.7, BA=-0.7  fmt 0%
[22] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA  entered values: F=0.7, H=-0.7, I=0.7, K=-0.7, L=0.7, N=-0.7, O=0.7, Q=-0.7, R=0.7, T=-0.7, U=0.7, W=-0.7, X=0.7, Z=-0.7, AA=0.7, AC=-0.7, AD=0.7, AF=-0.7, AG=0.7, AI=-0.7, AJ=0.7, AL=-0.7, AM=0.7, AO=-0.7, AP=0.7, AR=-0.7, AS=0.7, AU=-0.7, AV=0.7, AX=-0.7, AY=0.7, BA=-0.7  fmt 0%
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
        values: F=0.692558289, I=0.7920423145, L=0.729119993, O=0.7159752485, R=0.707456005, U=0.6483833026, X=0.5035289776, AA=0.4108121793, AD=0.6355057576, AG=0.8998615072, AJ=0.8122349476, AM=0.7565183762, AP=0.7294654957, AS=0.8018732483, AV=0.8109773084, AY=0.7207371277
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E28,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AW$2,0)),INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E28,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AW$3,0)))   <- as written in G28  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.8147744577, J=0.8800470161, M=0.8577882271, P=0.8423238217, S=0.8323011824, V=0.8104791282, Y=0.7193271108, AB=0.6846869654, AE=0.7943821971, AH=0.9472226391, AK=0.9024832751, AN=0.8405759735, AQ=0.8105172175, AT=0.8909702759, AW=0.9010858983, AZ=0.8479260325
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G28*(1+H10)   <- as written in H28  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.9369906263, K=0.9680517177, N=0.9864564612, Q=0.968672395, T=0.9571463598, W=0.9725749539, Z=0.935125244, AC=0.9585617516, AF=0.9532586365, AI=0.9945837711, AL=0.9927316026, AO=0.9246335709, AR=0.8915689392, AU=0.9800673035, AX=0.9911944881, BA=0.9751149374
[29] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age five"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G29*(1+F11)   <- as written in F29  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.03674776638, I=0.02729496367, L=0.04111092574, O=0.01848611297, R=0.02601600689, U=0.02854303973, X=0.03328681591, AA=0.04134497694, AD=0.05055237122, AG=0.02478051421, AJ=0.01848611297, AM=0.01624327668, AP=0.01624327668, AS=0.01624327668, AV=0.02666786588, AY=0.02432191935
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E29,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AW$2,0)),INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E29,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AW$3,0)))   <- as written in G29  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.0565350252, J=0.0419922518, M=0.06324757807, P=0.02844017379, S=0.04002462599, V=0.04391236882, Y=0.05121048602, AB=0.06360765684, AE=0.0777728788, AH=0.03812386802, AK=0.02844017379, AN=0.02498965644, AQ=0.02498965644, AT=0.02498965644, AW=0.04102748597, AZ=0.03741833747
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G29*(1+H11)   <- as written in H29  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.07632228402, K=0.05668953993, N=0.08538423039, Q=0.03839423462, T=0.05403324508, W=0.0592816979, Z=0.06913415613, AC=0.08587033673, AF=0.1049933864, AI=0.05146722182, AL=0.03839423462, AO=0.03373603619, AR=0.03373603619, AU=0.03373603619, AX=0.05538710605, BA=0.05051475558
[30] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G30*(1+F12)   <- as written in F30  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.4180448395, I=0.4219071499, L=0.4406740009, O=0.4349696419, R=0.4127624751, U=0.436657667, X=0.4465951619, AA=0.4240096179, AD=0.4356937212, AG=0.4116105761, AJ=0.4349696419, AM=0.4242347904, AP=0.4242347904, AS=0.4242347904, AV=0.4130661535, AY=0.4577481956
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E30,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AW$2,0)),INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E30,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AW$3,0)))   <- as written in G30  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.5225560494, J=0.5273839374, M=0.5508425012, P=0.5437120524, S=0.5159530939, V=0.5458220838, Y=0.5582439524, AB=0.5300120224, AE=0.5446171515, AH=0.5145132201, AK=0.5437120524, AN=0.530293488, AQ=0.530293488, AT=0.530293488, AW=0.5163326919, AZ=0.5721852444
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G30*(1+H12)   <- as written in H30  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.6270672593, K=0.6328607249, N=0.6610110014, Q=0.6524544628, T=0.6191437127, W=0.6549865005, Z=0.6698927429, AC=0.6360144269, AF=0.6535405818, AI=0.6174158641, AL=0.6524544628, AO=0.6363521856, AR=0.6363521856, AU=0.6363521856, AX=0.6195992303, BA=0.6866222933
[32] C="Adjustments for other benefits"
[33] E="Adjustment to account for mortalities averted after age five"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G33*(1+F15)   <- as written in F33  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.07312254183, I=0.06732902998, L=0.066644687, O=0.06591725601, R=0.06435204177, U=0.07933162945, X=0.07697334302, AA=0.07899231083, AD=0.06560207696, AG=0.06466227868, AJ=0.06591725601, AM=0.09392417671, AP=0.09392417671, AS=0.09392417671, AV=0.06614720596, AY=0.08749394037
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E33,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AW$2,0)),INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E33,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AW$3,0)))   <- as written in G33  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.1828063546, J=0.1683225749, M=0.1666117175, P=0.16479314, S=0.1608801044, V=0.1983290736, Y=0.1924333576, AB=0.1974807771, AE=0.1640051924, AH=0.1616556967, AK=0.16479314, AN=0.2348104418, AQ=0.2348104418, AT=0.2348104418, AW=0.1653680149, AZ=0.2187348509
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G33*(1+H15)   <- as written in H33  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.2924901673, K=0.2693161199, N=0.266578748, Q=0.2636690241, T=0.2574081671, W=0.3173265178, Z=0.3078933721, AC=0.3159692433, AF=0.2624083078, AI=0.2586491147, AL=0.2636690241, AO=0.3756967068, AR=0.3756967068, AU=0.3756967068, AX=0.2645888238, BA=0.3499757615
[34] E="Adjustment to account for developmental benefits (long-term income increases)"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G34*(1+F16)   <- as written in F34  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0, I=0, L=0, O=0, R=0, U=0, X=0, AA=0, AD=0, AG=0, AJ=0, AM=0, AP=0, AS=0, AV=0, AY=0
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E34,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AW$2,0)),INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E34,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AW$3,0)))   <- as written in G34  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.2802178229, J=0.2827472661, M=0.2828406239, P=0.2837290535, S=0.2849654572, V=0.2779754152, Y=0.2789453801, AB=0.278460293, AE=0.2838368371, AH=0.2827747483, AK=0.2837290535, AN=0.2707726727, AQ=0.2707726727, AT=0.2707726727, AW=0.2824303698, AZ=0.2739450561
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G34*(1+H16)   <- as written in H34  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.5604356459, K=0.5654945322, N=0.5656812478, Q=0.567458107, T=0.5699309144, W=0.5559508305, Z=0.5578907601, AC=0.5569205861, AF=0.5676736742, AI=0.5655494967, AL=0.567458107, AO=0.5415453454, AR=0.5415453454, AU=0.5415453454, AX=0.5648607396, BA=0.5478901123
[35] E="Adjustment to account for consumption benefits"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G35*(1+F17)   <- as written in F35  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.02337739471, I=0.04865572952, L=0.02612396193, O=0.05313191965, R=0.03749718347, U=0.02784526551, X=0.0158298015, AA=0.0119028822, AD=0.01488332683, AG=0.1255671332, AJ=0.08590975588, AM=0.05843142252, AP=0.04916210606, AS=0.08543883542, AV=0.06185650014, AY=0.03831854647
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E35,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AW$2,0)),INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E35,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AW$3,0)))   <- as written in G35  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.04675478943, J=0.09731145904, M=0.05224792387, P=0.1062638393, S=0.07499436694, V=0.05569053102, Y=0.03165960299, AB=0.02380576441, AE=0.02976665367, AH=0.2511342664, AK=0.1718195118, AN=0.116862845, AQ=0.09832421212, AT=0.1708776708, AW=0.1237130003, AZ=0.07663709294
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G35*(1+H17)   <- as written in H35  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.07013218414, K=0.1459671886, N=0.0783718858, Q=0.1593957589, T=0.1124915504, W=0.08353579654, Z=0.04748940449, AC=0.03570864661, AF=0.0446499805, AI=0.3767013996, AL=0.2577292676, AO=0.1752942675, AR=0.1474863182, AU=0.2563165063, AX=0.1855695004, BA=0.1149556394
[37] C="Additional adjustments"
[38] E="Adjustment for additional program benefits and downsides"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G38*(1+F20)   <- as written in F38  (pattern 1 of 12 in this row)  fmt 0%
        values: F=0.22635, I=0.22635, L=0.22635, O=0.22635, R=0.22635, U=0.22635, X=0.22635, AA=0.22635, AD=0.22635, AG=0.14235, AJ=0.14235, AM=0.15885, AP=0.17685, AS=0.14235, AV=0.09135, AY=0.17685
    G  ='Simple CEA'!I35   <- as written in G38  (pattern 2 of 12 in this row)  fmt 0%
        values: G=0.503
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G38*(1+H20)   <- as written in H38  (pattern 3 of 12 in this row)  fmt 0%
        values: H=0.77965, K=0.77965, N=0.77965, Q=0.77965, T=0.77965, W=0.77965, Z=0.77965, AC=0.77965, AF=0.77965, AI=0.4903166667, AL=0.4903166667, AO=0.54715, AR=0.60915, AU=0.4903166667, AX=0.31465, BA=0.60915
    J  ='Simple CEA'!J$35   <- as written in J38  (pattern 4 of 12 in this row)  fmt 0%
        values: J=0.503
    M,AN,AW  ='Simple CEA'!K$35   <- as written in M38  (pattern 5 of 12 in this row)  fmt 0%
        values: M=0.503, AN=0.353, AW=0.203
    P,AK,AQ,AT,AZ  ='Simple CEA'!L$35   <- as written in P38  (pattern 6 of 12 in this row)  fmt 0%
        values: P=0.503, AK=0.3163333333, AQ=0.393, AT=0.3163333333, AZ=0.393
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
        values: AH=0.3163333333
[39] E="Adjustment for grantee-level factors"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G39*(1+F21)   <- as written in F39  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.119, I=-0.119, L=-0.119, O=-0.119, R=-0.119, U=-0.119, X=-0.119, AA=-0.119, AD=-0.119, AG=-0.119, AJ=-0.119, AM=-0.119, AP=-0.119, AS=-0.119, AV=-0.119, AY=-0.119
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  ='Simple CEA'!$H$36   <- as written in G39  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.07, J=-0.07, M=-0.07, P=-0.07, S=-0.07, V=-0.07, Y=-0.07, AB=-0.07, AE=-0.07, AH=-0.07, AK=-0.07, AN=-0.07, AQ=-0.07, AT=-0.07, AW=-0.07, AZ=-0.07
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G39*(1+H21)   <- as written in H39  (pattern 3 of 3 in this row)  fmt 0%
        values: H=-0.021, K=-0.021, N=-0.021, Q=-0.021, T=-0.021, W=-0.021, Z=-0.021, AC=-0.021, AF=-0.021, AI=-0.021, AL=-0.021, AO=-0.021, AR=-0.021, AU=-0.021, AX=-0.021, BA=-0.021
[40] E="Adjustment for funging"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY  =G40*(1+F22)   <- as written in F40  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.1588909969, I=-0.1479439363, L=-0.1576506273, O=-0.1461097483, R=-0.1526493243, U=-0.1568798539, X=-0.1623675674, AA=-0.1642169293, AD=-0.1628107245, AG=-0.112998131, AJ=-0.1283611434, AM=-0.1410910889, AP=-0.1459767522, AS=-0.129679221, AV=-0.1357904607, AY=-0.1508983235
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT,AW,AZ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E40,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AW$2,0)),INDEX('Simple CEA'!$H$7:$AW$39,MATCH($E40,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AW$3,0)))   <- as written in G40  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.0934652923, J=-0.08702584485, M=-0.0927356631, P=-0.08594691079, S=-0.08979372015, V=-0.092282267, Y=-0.09551033376, AB=-0.09659819372, AE=-0.09577101439, AH=-0.06646948879, AK=-0.07550655492, AN=-0.08299475815, AQ=-0.08586867779, AT=-0.07628189469, AW=-0.07987674156, AZ=-0.08876371968
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA  =G40*(1+H22)   <- as written in H40  (pattern 3 of 3 in this row)  fmt 0%
        values: H=-0.02803958769, K=-0.02610775346, N=-0.02782069893, Q=-0.02578407324, T=-0.02693811605, W=-0.0276846801, Z=-0.02865310013, AC=-0.02897945812, AF=-0.02873130432, AI=-0.01994084664, AL=-0.02265196648, AO=-0.02489842745, AR=-0.02576060334, AU=-0.02288456841, AX=-0.02396302247, BA=-0.0266291159
```
