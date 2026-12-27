# Sensitivity analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="New Incentives – current states of operation" | AG="New Incentives – prospective states"
[2] F="Nigeria" | I="Nigeria" | L="Nigeria" | O="Nigeria" | R="Nigeria" | U="Nigeria" | X="Nigeria" | AA="Nigeria" | AD="Nigeria" | AG="Nigeria" | AJ="Nigeria" | AM="Nigeria" | AP="Nigeria" | AS="Nigeria"
[3] A="Simple CEA" | F="Bauchi" | I="Gombe" | L="Jigawa" | O="Kaduna - cohort 17" | R="Kano" | U="Katsina" | X="Kebbi" | AA="Sokoto" | AD="Zamfara" | AG="Adamawa" | AJ="Kaduna" | AM="Niger" | AP="Taraba" | AS="Yobe"
[4] F="25th" | G="Best guess" | H="75th" | I="25th" | J="Best guess" | K="75th" | L="25th" | M="Best guess" | N="75th" | O="25th" | P="Best guess" | Q="75th" | R="25th" | S="Best guess" | T="75th" | U="25th" | V="Best guess" | W="75th" | X="25th" | Y="Best guess" | Z="75th" | AA="25th" | AB="Best guess" | AC="75th" | AD="25th" | AE="Best guess" | AF="75th" | AG="25th" | AH="Best guess" | AI="75th" | AJ="25th" | AK="Best guess" | AL="75th" | AM="25th" | AN="Best guess" | AO="75th" | AP="25th" | AQ="Best guess" | AR="75th" | AS="25th" | AT="Best guess" | AU="75th"
[5] A="Final cost-effectiveness estimate (pulled from "Main calcs" sheet)"
    G,AQ  ='Main CEA'!I241   <- as written in G5  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: G=22.84069637, AQ=8.951685244
    J,AT  ='Main CEA'!J241   <- as written in J5  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=11.3466175, AT=7.395039127
    M,AN  ='Main CEA'!K241   <- as written in M5  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: M=20.72350597, AN=8.049410915
    P,AK  ='Main CEA'!L241   <- as written in P5  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: P=10.27405629, AK=6.626278622
    S  ='Main CEA'!M241   <- as written in S5  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: S=14.12772103
    V  ='Main CEA'!N241   <- as written in V5  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: V=19.07404439
    Y  ='Main CEA'!O241   <- as written in Y5  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: Y=34.10761469
    AB  ='Main CEA'!P241   <- as written in AB5  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: AB=45.35421795
    AE  ='Main CEA'!Q241   <- as written in AE5  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: AE=35.21032538
    AH  ='Main CEA'!S241   <- as written in AH5  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AH=4.884027219
    H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS  EMPTY (no value, no formula)
[6] A="Uncertainty level about each input"
[8] C="Under-five mortality benefits"
[9] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=-0.2, H=0.2, I=-0.2, K=0.2, L=-0.2, N=0.2, O=-0.2, Q=0.2, R=-0.2, T=0.2, U=-0.2, W=0.2, X=-0.2, Z=0.2, AA=-0.2, AC=0.2, AD=-0.2, AF=0.2, AG=-0.2, AI=0.2, AJ=-0.2, AL=0.2, AM=-0.2, AO=0.2, AP=-0.2, AR=0.2, AS=-0.2, AU=0.2  fmt 0%
[10] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=-0.15, H=0.15, I=-0.1, K=0.1, L=-0.1, N=0.15, O=-0.1, Q=0.15, R=-0.1, T=0.15, U=-0.15, W=0.2, X=-0.3, Z=0.35, AA=-0.4, AC=0.45, AD=-0.2, AF=0.2, AG=-0.05, AI=0.05, AJ=-0.1, AL=0.1, AM=-0.1, AO=0.1, AP=-0.1, AR=0.1, AS=-0.05, AU=0.05  fmt 0%
[11] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=-0.4, H=0.3, I=-0.4, K=0.3, L=-0.4, N=0.3, O=-0.4, Q=0.3, R=-0.4, T=0.3, U=-0.4, W=0.3, X=-0.4, Z=0.3, AA=-0.4, AC=0.3, AD=-0.4, AF=0.3, AG=-0.4, AI=0.3, AJ=-0.4, AL=0.3, AM=-0.4, AO=0.3, AP=-0.4, AR=0.3, AS=-0.4, AU=0.3  fmt 0%
[12] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=-0.3, H=0.3, I=-0.3, K=0.3, L=-0.3, N=0.3, O=-0.3, Q=0.3, R=-0.3, T=0.3, U=-0.3, W=0.3, X=-0.3, Z=0.3, AA=-0.3, AC=0.3, AD=-0.3, AF=0.3, AG=-0.3, AI=0.3, AJ=-0.3, AL=0.3, AM=-0.3, AO=0.3, AP=-0.3, AR=0.3, AS=-0.3, AU=0.3  fmt 0%
[14] C="Adjustments for other benefits"
[15] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=-0.65, H=0.5, I=-0.65, K=0.5, L=-0.65, N=0.5, O=-0.65, Q=0.5, R=-0.65, T=0.5, U=-0.65, W=0.5, X=-0.65, Z=0.5, AA=-0.65, AC=0.5, AD=-0.65, AF=0.5, AG=-0.65, AI=0.5, AJ=-0.65, AL=0.5, AM=-0.65, AO=0.5, AP=-0.65, AR=0.5, AS=-0.65, AU=0.5  fmt 0%
[16] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=-0.8, H=1.3, I=-0.8, K=1.3, L=-0.8, N=1.3, O=-0.8, Q=1.3, R=-0.8, T=1.3, U=-0.8, W=1.3, X=-0.8, Z=1.3, AA=-0.8, AC=1.3, AD=-0.8, AF=1.3, AG=-0.8, AI=1.3, AJ=-0.8, AL=1.3, AM=-0.8, AO=1.3, AP=-0.8, AR=1.3, AS=-0.8, AU=1.3  fmt 0%
[17] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=-0.5, H=0.5, I=-0.5, K=0.5, L=-0.5, N=0.5, O=-0.5, Q=0.5, R=-0.5, T=0.5, U=-0.5, W=0.5, X=-0.5, Z=0.5, AA=-0.5, AC=0.5, AD=-0.5, AF=0.5, AG=-0.5, AI=0.5, AJ=-0.5, AL=0.5, AM=-0.5, AO=0.5, AP=-0.5, AR=0.5, AS=-0.5, AU=0.5  fmt 0%
[19] C="Additional adjustments"
[20] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=-0.55, H=0.5, I=-0.55, K=0.5, L=-0.55, N=0.5, O=-0.55, Q=0.5, R=-0.55, T=0.5, U=-0.55, W=0.5, X=-0.55, Z=0.5, AA=-0.55, AC=0.5, AD=-0.55, AF=0.5, AG=-0.55, AI=0.5, AJ=-0.55, AL=0.5, AM=-0.55, AO=0.5, AP=-0.55, AR=0.5, AS=-0.55, AU=0.5  fmt 0%
[21] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=0.85, H=-0.55, I=0.85, K=-0.55, L=0.85, N=-0.55, O=0.85, Q=-0.55, R=0.85, T=-0.55, U=0.85, W=-0.55, X=0.85, Z=-0.55, AA=0.85, AC=-0.55, AD=0.85, AF=-0.55, AG=0.85, AI=-0.55, AJ=0.85, AL=-0.55, AM=0.85, AO=-0.55, AP=0.85, AR=-0.55, AS=0.85, AU=-0.55  fmt 0%
[22] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=0.8, H=-0.6, I=0.95, K=-0.55, L=0.8, N=-0.55, O=0.9, Q=-0.55, R=0.9, T=-0.55, U=0.8, W=-0.55, X=0.75, Z=-0.6, AA=0.85, AC=-0.5, AD=0.75, AF=-0.6, AG=1.2, AI=-0.55, AJ=0.95, AL=-0.6, AM=0.75, AO=-0.65, AP=0.8, AR=-0.65, AS=0.85, AU=-0.65  fmt 0%
[24] A="GiveWell's 25th and 75th percentile values for key inputs"
[26] C="Under-five mortality benefits"
[27] E="Cost per child reached"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =G27*(1+F9)   <- as written in F27  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: F=14.57007199, I=14.57007199, L=14.57007199, O=14.57007199, R=14.57007199, U=14.57007199, X=14.57007199, AA=14.57007199, AD=14.57007199, AG=14.57007199, AJ=14.57007199, AM=14.57007199, AP=14.57007199, AS=14.57007199
    G,J,M,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  ='Simple CEA'!$H$10   <- as written in G27  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: G=18.21258998, J=18.21258998, M=18.21258998, S=18.21258998, V=18.21258998, Y=18.21258998, AB=18.21258998, AE=18.21258998, AH=18.21258998, AK=18.21258998, AN=18.21258998, AQ=18.21258998, AT=18.21258998
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =G27*(1+H9)   <- as written in H27  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: H=21.85510798, K=21.85510798, N=21.85510798, Q=21.85510798, T=21.85510798, W=21.85510798, Z=21.85510798, AC=21.85510798, AF=21.85510798, AI=21.85510798, AL=21.85510798, AO=21.85510798, AR=21.85510798, AU=21.85510798
    P  ='Simple CEA'!H10   <- as written in P27  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: P=18.21258998
[28] E="Proportion of reached children who would be vaccinated in the absence of the program"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =G28*(1+F10)   <- as written in F28  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.6858348194, I=0.7864051977, L=0.7660787195, O=0.7497143615, R=0.747940796, U=0.6787846207, X=0.4796692611, AA=0.3931114663, AD=0.6257499366, AG=0.9014331842, AJ=0.8093287351, AM=0.7721686007, AP=0.8105166306, AS=0.8734481107
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E28,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AU$2,0)),INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E28,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AU$3,0)))   <- as written in G28  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.8068644934, J=0.873783553, M=0.8511985772, P=0.8330159572, S=0.8310453289, V=0.798570142, Y=0.6852418016, AB=0.6551857772, AE=0.7821874207, AH=0.948877036, AK=0.8992541501, AN=0.8579651119, AQ=0.900574034, AT=0.9194190639
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =G28*(1+H10)   <- as written in H28  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.9278941674, K=0.9611619083, N=0.9788783638, Q=0.9579683508, T=0.9557021282, W=0.9582841704, Z=0.9250764322, AC=0.950019377, AF=0.9386249049, AI=0.9963208878, AL=0.9891795651, AO=0.9437616231, AR=0.9906314374, AU=0.9653900171
[29] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =G29*(1+F11)   <- as written in F29  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.03687906346, I=0.02753433292, L=0.04142546569, O=0.01883979713, R=0.02653267767, U=0.02839850325, X=0.0328827497, AA=0.0409397009, AD=0.04963365825, AG=0.02572179515, AJ=0.01883979713, AM=0.01642392918, AP=0.02729633264, AS=0.02399605465
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E29,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AU$2,0)),INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E29,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AU$3,0)))   <- as written in G29  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.06146510577, J=0.04589055486, M=0.06904244281, P=0.03139966188, S=0.04422112944, V=0.04733083875, Y=0.05480458283, AB=0.06823283483, AE=0.08272276375, AH=0.04286965859, AK=0.03139966188, AN=0.0273732153, AQ=0.04549388773, AT=0.03999342442
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =G29*(1+H11)   <- as written in H29  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.0799046375, K=0.05965772132, N=0.08975517566, Q=0.04081956045, T=0.05748746828, W=0.06153009037, Z=0.07124595768, AC=0.08870268527, AF=0.1075395929, AI=0.05573055617, AL=0.04081956045, AO=0.03558517989, AR=0.05914205404, AU=0.05199145175
[30] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =G30*(1+F12)   <- as written in F30  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.3708783142, I=0.3682510959, L=0.388362814, O=0.3757537025, R=0.3657933132, U=0.3809074277, X=0.3841741948, AA=0.3738818145, AD=0.3820925798, AG=0.3654564055, AJ=0.3757537025, AM=0.3691015365, AP=0.3634014516, AS=0.390843289
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E30,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AU$2,0)),INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E30,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AU$3,0)))   <- as written in G30  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.5298261631, J=0.5260729942, M=0.5548040201, P=0.5367910036, S=0.522561876, V=0.5441534681, Y=0.5488202783, AB=0.5341168779, AE=0.5458465425, AH=0.5220805793, AK=0.5367910036, AN=0.5272879093, AQ=0.5191449309, AT=0.5583475557
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =G30*(1+H12)   <- as written in H30  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.688774012, K=0.6838948924, N=0.7212452261, Q=0.6978283047, T=0.6793304388, W=0.7073995085, Z=0.7134663618, AC=0.6943519412, AF=0.7096005053, AI=0.6787047532, AL=0.6978283047, AO=0.6854742821, AR=0.6748884102, AU=0.7258518225
[32] C="Adjustments for other benefits"
[33] E="Adjustment to account for mortalities averted after age 5"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =G33*(1+F15)   <- as written in F33  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.06485892163, I=0.06061014266, L=0.05969820153, O=0.06001669017, R=0.05781334352, U=0.07203758102, X=0.07059372983, AA=0.07079494656, AD=0.05969331989, AG=0.05745780089, AJ=0.06001669017, AM=0.08600077862, AP=0.05920677784, AS=0.08229034056
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E33,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AU$2,0)),INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E33,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AU$3,0)))   <- as written in G33  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.1853112047, J=0.1731718362, M=0.1705662901, P=0.1714762576, S=0.1651809815, V=0.2058216601, Y=0.2016963709, AB=0.2022712759, AE=0.1705523426, AH=0.1641651454, AK=0.1714762576, AN=0.2457165103, AQ=0.1691622224, AT=0.2351152587
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =G33*(1+H15)   <- as written in H33  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.277966807, K=0.2597577542, N=0.2558494351, Q=0.2572143864, T=0.2477714722, W=0.3087324901, Z=0.3025445564, AC=0.3034069138, AF=0.2558285138, AI=0.2462477181, AL=0.2572143864, AO=0.3685747655, AR=0.2537433336, AU=0.3526728881
[34] E="Adjustment to account for developmental benefits (long-term income increases)"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =G34*(1+F16)   <- as written in F34  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.05581124106, I=0.05624072791, L=0.05626674255, O=0.05632623814, R=0.05675586843, U=0.05516569562, X=0.05529368008, AA=0.05534807575, AD=0.05641180735, AG=0.05637457333, AJ=0.05632623814, AM=0.05366012306, AP=0.05626868285, AS=0.05415564205
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E34,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AU$2,0)),INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E34,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AU$3,0)))   <- as written in G34  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.2790562053, J=0.2812036396, M=0.2813337127, P=0.2816311907, S=0.2837793421, V=0.2758284781, Y=0.2764684004, AB=0.2767403788, AE=0.2820590367, AH=0.2818728666, AK=0.2816311907, AN=0.2683006153, AQ=0.2813434142, AT=0.2707782102
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =G34*(1+H16)   <- as written in H34  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.6418292721, K=0.646768371, N=0.6470675393, Q=0.6477517386, T=0.6526924869, W=0.6344054996, Z=0.6358773209, AC=0.6365028711, AF=0.6487357845, AI=0.6483075933, AL=0.6477517386, AO=0.6170914152, AR=0.6470898527, AU=0.6227898835
[35] E="Adjustment to account for consumption benefits"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =G35*(1+F17)   <- as written in F35  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.02031415666, I=0.04229411219, L=0.02265812011, O=0.0458398557, R=0.03316831783, U=0.0242705798, X=0.01333877903, AA=0.01004211105, AD=0.01312404023, AG=0.1134440799, AJ=0.07597855825, AM=0.05980464123, AP=0.05506341835, AS=0.06858706311
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E35,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AU$2,0)),INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E35,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AU$3,0)))   <- as written in G35  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.04062831332, J=0.08458822438, M=0.04531624022, P=0.0916797114, S=0.06633663567, V=0.04854115961, Y=0.02667755807, AB=0.02008422211, AE=0.02624808045, AH=0.2268881597, AK=0.1519571165, AN=0.1196092825, AQ=0.1101268367, AT=0.1371741262
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =G35*(1+H17)   <- as written in H35  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.06094246998, K=0.1268823366, N=0.06797436033, Q=0.1375195671, T=0.0995049535, W=0.07281173941, Z=0.0400163371, AC=0.03012633316, AF=0.03937212068, AI=0.3403322396, AL=0.2279356747, AO=0.1794139237, AR=0.165190255, AU=0.2057611893
[37] C="Additional adjustments"
[38] E="Adjustment for additional program benefits and downsides"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =G38*(1+F20)   <- as written in F38  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.22635, I=0.22635, L=0.22635, O=0.22635, R=0.22635, U=0.22635, X=0.22635, AA=0.22635, AD=0.22635, AG=0.22635, AJ=0.22635, AM=0.22635, AP=0.22635, AS=0.22635
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  ='Simple CEA'!$H$35   <- as written in G38  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.503, J=0.503, M=0.503, P=0.503, S=0.503, V=0.503, Y=0.503, AB=0.503, AE=0.503, AH=0.503, AK=0.503, AN=0.503, AQ=0.503, AT=0.503
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =G38*(1+H20)   <- as written in H38  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.7545, K=0.7545, N=0.7545, Q=0.7545, T=0.7545, W=0.7545, Z=0.7545, AC=0.7545, AF=0.7545, AI=0.7545, AL=0.7545, AO=0.7545, AR=0.7545, AU=0.7545
[39] E="Adjustment for grantee-level factors"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =G39*(1+F21)   <- as written in F39  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.1295, I=-0.1295, L=-0.1295, O=-0.1295, R=-0.1295, U=-0.1295, X=-0.1295, AA=-0.1295, AD=-0.1295, AG=-0.1295, AJ=-0.1295, AM=-0.1295, AP=-0.1295, AS=-0.1295
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  ='Simple CEA'!$H$36   <- as written in G39  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.07, J=-0.07, M=-0.07, P=-0.07, S=-0.07, V=-0.07, Y=-0.07, AB=-0.07, AE=-0.07, AH=-0.07, AK=-0.07, AN=-0.07, AQ=-0.07, AT=-0.07
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =G39*(1+H21)   <- as written in H39  (pattern 3 of 3 in this row)  fmt 0%
        values: H=-0.0315, K=-0.0315, N=-0.0315, Q=-0.0315, T=-0.0315, W=-0.0315, Z=-0.0315, AC=-0.0315, AF=-0.0315, AI=-0.0315, AL=-0.0315, AO=-0.0315, AR=-0.0315, AU=-0.0315
[40] E="Adjustment for funging"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =G40*(1+F22)   <- as written in F40  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.1697186374, I=-0.1727502748, L=-0.1685837441, O=-0.1666559279, R=-0.1727075022, U=-0.1678089199, X=-0.1683473439, AA=-0.1796711226, AD=-0.1684517047, AG=-0.1604784057, AJ=-0.1573673882, AM=-0.1476484804, AP=-0.1538760956, AS=-0.1523515943
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E40,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AU$2,0)),INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E40,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AU$3,0)))   <- as written in G40  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.09428813187, J=-0.08858988449, M=-0.09365763561, P=-0.08771364624, S=-0.09089868535, V=-0.0932271777, Y=-0.09619848225, AB=-0.09711952572, AE=-0.09625811697, AH=-0.07294472986, AK=-0.08070122472, AN=-0.08437056021, AQ=-0.08548671979, AT=-0.08235221314
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =G40*(1+H22)   <- as written in H40  (pattern 3 of 3 in this row)  fmt 0%
        values: H=-0.03771525275, K=-0.03986544802, N=-0.04214593603, Q=-0.03947114081, T=-0.04090440841, W=-0.04195222996, Z=-0.0384793929, AC=-0.04855976286, AF=-0.03850324679, AI=-0.03282512844, AL=-0.03228048989, AO=-0.02952969607, AR=-0.02992035193, AU=-0.0288232746
[42] A="Cost-effectiveness ranges from sensitivity analysis" [note]
[44] C="Under-five mortality benefits"
[45] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I122   <- as written in F45  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=28.55087046, AP=11.18960656
    H,AR  ='Simple CEA'!I140   <- as written in H45  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=19.03391364, AR=7.459737704
    I,AS  ='Simple CEA'!J122   <- as written in I45  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=14.18327187, AS=9.243798909
    K,AU  ='Simple CEA'!J140   <- as written in K45  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=9.455514583, AU=6.162532606
    L,O,AM  ='Simple CEA'!K122   <- as written in L45  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=25.90438246, O=23.84255549, AM=10.06176364
    N,Q,AO  ='Simple CEA'!K140   <- as written in N45  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=17.26958831, Q=15.89503699, AO=6.707842429
    R  ='Simple CEA'!M122   <- as written in R45  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=17.65965128
    T  ='Simple CEA'!M140   <- as written in T45  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=11.77310086
    U  ='Simple CEA'!N122   <- as written in U45  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=23.84255549
    W  ='Simple CEA'!N140   <- as written in W45  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=15.89503699
    X  ='Simple CEA'!O122   <- as written in X45  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=42.63451836
    Z  ='Simple CEA'!O140   <- as written in Z45  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=28.42301224
    AA  ='Simple CEA'!P122   <- as written in AA45  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=56.69277243
    AC  ='Simple CEA'!P140   <- as written in AC45  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=37.79518162
    AD  ='Simple CEA'!Q122   <- as written in AD45  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=44.01290672
    AF  ='Simple CEA'!Q140   <- as written in AF45  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=29.34193781
    AG  ='Simple CEA'!S122   <- as written in AG45  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=6.105034024
    AI  ='Simple CEA'!S140   <- as written in AI45  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=4.070022683
    AJ  ='Simple CEA'!AG122   <- as written in AJ45  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=8.282848277
    AL  ='Simple CEA'!AG140   <- as written in AL45  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=5.521898852
[46] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I123   <- as written in F46  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=37.15397353, AP=17.05988435
    H,AR  ='Simple CEA'!I141   <- as written in H46  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=8.527419209, AR=0.8434861352
    I,AS  ='Simple CEA'!J123   <- as written in I46  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=19.20176474, AS=11.61386574
    K,AU  ='Simple CEA'!J141   <- as written in K46  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=3.491470262, AU=3.176212514
    L,O,AM  ='Simple CEA'!K123   <- as written in L46  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=32.57810955, O=30.41692262, AM=12.91167668
    N,Q,AO  ='Simple CEA'!K141   <- as written in N46  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=2.9416006, Q=3.950206752, AO=3.187145151
    R  ='Simple CEA'!M123   <- as written in R46  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=21.07678996
    T  ='Simple CEA'!M141   <- as written in T46  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=3.704117622
    U  ='Simple CEA'!N123   <- as written in U46  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=30.41692262
    W  ='Simple CEA'!N141   <- as written in W46  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=3.950206752
    X  ='Simple CEA'!O123   <- as written in X46  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=56.38372707
    Z  ='Simple CEA'!O141   <- as written in Z46  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=8.118816904
    AA  ='Simple CEA'!P123   <- as written in AA46  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=79.82546255
    AC  ='Simple CEA'!P141   <- as written in AC46  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=6.574067771
    AD  ='Simple CEA'!Q123   <- as written in AD46  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=60.49910685
    AF  ='Simple CEA'!Q141   <- as written in AF46  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=9.921543908
    AG  ='Simple CEA'!S123   <- as written in AG46  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=9.416570828
    AI  ='Simple CEA'!S141   <- as written in AI46  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=0.3514836108
    AJ  ='Simple CEA'!AG123   <- as written in AJ46  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=12.54087317
    AL  ='Simple CEA'!AG141   <- as written in AL46  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=0.71168407
[47] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I124   <- as written in F47  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=13.70441782, AP=5.371011147
    H,AR  ='Simple CEA'!I142   <- as written in H47  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=29.69290528, AR=11.63719082
    I,AS  ='Simple CEA'!J124   <- as written in I47  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=6.807970499, AS=4.437023476
    K,AU  ='Simple CEA'!J142   <- as written in K47  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=14.75060275, AU=9.613550865
    L,O,AM  ='Simple CEA'!K124   <- as written in L47  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=12.43410358, O=11.44442663, AM=4.829646549
    N,Q,AO  ='Simple CEA'!K142   <- as written in N47  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=26.94055776, Q=24.79625771, AO=10.46423419
    R  ='Simple CEA'!M124   <- as written in R47  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=8.476632616
    T  ='Simple CEA'!M142   <- as written in T47  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=18.36603733
    U  ='Simple CEA'!N124   <- as written in U47  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=11.44442663
    W  ='Simple CEA'!N142   <- as written in W47  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=24.79625771
    X  ='Simple CEA'!O124   <- as written in X47  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=20.46456881
    Z  ='Simple CEA'!O142   <- as written in Z47  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=44.33989909
    AA  ='Simple CEA'!P124   <- as written in AA47  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=27.21253077
    AC  ='Simple CEA'!P142   <- as written in AC47  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=58.96048333
    AD  ='Simple CEA'!Q124   <- as written in AD47  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=21.12619523
    AF  ='Simple CEA'!Q142   <- as written in AF47  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=45.77342299
    AG  ='Simple CEA'!S124   <- as written in AG47  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=2.930416332
    AI  ='Simple CEA'!S142   <- as written in AI47  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=6.349235385
    AJ  ='Simple CEA'!AG124   <- as written in AJ47  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=3.975767173
    AL  ='Simple CEA'!AG142   <- as written in AL47  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=8.614162209
[48] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I125   <- as written in F48  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=15.98848746, AP=6.266179671
    H,AR  ='Simple CEA'!I143   <- as written in H48  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=29.69290528, AR=11.63719082
    I,AS  ='Simple CEA'!J125   <- as written in I48  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=7.942632249, AS=5.176527389
    K,AU  ='Simple CEA'!J143   <- as written in K48  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=14.75060275, AU=9.613550865
    L,O,AM  ='Simple CEA'!K125   <- as written in L48  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=14.50645418, O=13.35183107, AM=5.634587641
    N,Q,AO  ='Simple CEA'!K143   <- as written in N48  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=26.94055776, Q=24.79625771, AO=10.46423419
    R  ='Simple CEA'!M125   <- as written in R48  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=9.889404719
    T  ='Simple CEA'!M143   <- as written in T48  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=18.36603733
    U  ='Simple CEA'!N125   <- as written in U48  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=13.35183107
    W  ='Simple CEA'!N143   <- as written in W48  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=24.79625771
    X  ='Simple CEA'!O125   <- as written in X48  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=23.87533028
    Z  ='Simple CEA'!O143   <- as written in Z48  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=44.33989909
    AA  ='Simple CEA'!P125   <- as written in AA48  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=31.74795256
    AC  ='Simple CEA'!P143   <- as written in AC48  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=58.96048333
    AD  ='Simple CEA'!Q125   <- as written in AD48  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=24.64722776
    AF  ='Simple CEA'!Q143   <- as written in AF48  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=45.77342299
    AG  ='Simple CEA'!S125   <- as written in AG48  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=3.418819053
    AI  ='Simple CEA'!S143   <- as written in AI48  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=6.349235385
    AJ  ='Simple CEA'!AG125   <- as written in AJ48  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=4.638395035
    AL  ='Simple CEA'!AG143   <- as written in AL48  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=8.614162209
[50] C="Adjustments for other benefits"
    F  ='Simple CEA'!I127   <- as written in F50  fmt #,##0.0
        values: F=
[51] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I128   <- as written in F51  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=20.51960634, AP=8.109811883
    H,AR  ='Simple CEA'!I146   <- as written in H51  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=24.62615024, AR=9.599280138
    I,AS  ='Simple CEA'!J128   <- as written in I51  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=10.25794963, AS=6.480026345
    K,AU  ='Simple CEA'!J146   <- as written in K51  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=12.18405432, AU=8.098895114
    L,O,AM  ='Simple CEA'!K128   <- as written in L51  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=18.76071624, O=16.95780818, AM=7.017380318
    N,Q,AO  ='Simple CEA'!K146   <- as written in N51  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=22.23334423, Q=20.7019184, AO=8.843280606
    R  ='Simple CEA'!M128   <- as written in R51  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=12.82589748
    T  ='Simple CEA'!M146   <- as written in T51  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=15.12912375
    U  ='Simple CEA'!N128   <- as written in U51  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=16.95780818
    W  ='Simple CEA'!N146   <- as written in W51  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=20.7019184
    X  ='Simple CEA'!O128   <- as written in X51  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=30.38654298
    Z  ='Simple CEA'!O146   <- as written in Z51  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=36.96997754
    AA  ='Simple CEA'!P128   <- as written in AA51  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=40.39443373
    AC  ='Simple CEA'!P146   <- as written in AC51  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=49.16943657
    AD  ='Simple CEA'!Q128   <- as written in AD51  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=31.87567547
    AF  ='Simple CEA'!Q146   <- as written in AF51  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=37.77544069
    AG  ='Simple CEA'!S128   <- as written in AG51  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=4.436357422
    AI  ='Simple CEA'!S146   <- as written in AI51  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=5.228388602
    AJ  ='Simple CEA'!AG128   <- as written in AJ51  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=5.995824403
    AL  ='Simple CEA'!AG146   <- as written in AL51  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=7.111243406
[52] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I129   <- as written in F52  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=18.85410812, AP=7.3792745
    H,AR  ='Simple CEA'!I147   <- as written in H52  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=29.31890228, AR=11.5068527
    I,AS  ='Simple CEA'!J129   <- as written in I52  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=9.354297129, AS=6.134447503
    K,AU  ='Simple CEA'!J147   <- as written in K52  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=14.5841381, AU=9.443500516
    L,O,AM  ='Simple CEA'!K129   <- as written in L52  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=17.08341077, O=15.77506512, AM=6.687171159
    N,Q,AO  ='Simple CEA'!K147   <- as written in N52  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=26.63866067, Q=24.43488571, AO=10.26305052
    R  ='Simple CEA'!M129   <- as written in R52  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=11.62937556
    T  ='Simple CEA'!M147   <- as written in T52  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=18.18753241
    U  ='Simple CEA'!N129   <- as written in U52  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=15.77506512
    W  ='Simple CEA'!N147   <- as written in W52  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=24.43488571
    X  ='Simple CEA'!O129   <- as written in X52  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=28.19776048
    Z  ='Simple CEA'!O147   <- as written in Z52  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=43.71112776
    AA  ='Simple CEA'!P129   <- as written in AA52  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=37.48960042
    AC  ='Simple CEA'!P147   <- as written in AC52  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=58.13422143
    AD  ='Simple CEA'!Q129   <- as written in AD52  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=29.01317522
    AF  ='Simple CEA'!Q147   <- as written in AF52  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=45.28069439
    AG  ='Simple CEA'!S129   <- as written in AG52  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=4.024862609
    AI  ='Simple CEA'!S147   <- as written in AI52  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=6.280169712
    AJ  ='Simple CEA'!AG129   <- as written in AJ52  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=5.461408883
    AL  ='Simple CEA'!AG147   <- as written in AL52  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=8.519191948
[53] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I130   <- as written in F53  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=22.39482201, AP=8.507672566
    H,AR  ='Simple CEA'!I148   <- as written in H53  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=23.28657073, AR=9.395697922
    I,AS  ='Simple CEA'!J130   <- as written in I53  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=10.90414993, AS=6.94901771
    K,AU  ='Simple CEA'!J148   <- as written in K53  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=11.78908507, AU=7.841060544
    L,O,AM  ='Simple CEA'!K130   <- as written in L53  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=20.27430632, O=18.63253753, AM=7.619446517
    N,Q,AO  ='Simple CEA'!K148   <- as written in N53  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=21.17270562, Q=19.51555125, AO=8.479375314
    R  ='Simple CEA'!M130   <- as written in R53  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=13.68827937
    T  ='Simple CEA'!M148   <- as written in T53  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=14.56716269
    U  ='Simple CEA'!N130   <- as written in U53  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=18.63253753
    W  ='Simple CEA'!N148   <- as written in W53  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=19.51555125
    X  ='Simple CEA'!O130   <- as written in X53  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=33.66448244
    Z  ='Simple CEA'!O148   <- as written in Z53  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=34.55074693
    AA  ='Simple CEA'!P130   <- as written in AA53  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=44.90773315
    AC  ='Simple CEA'!P148   <- as written in AC53  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=45.80070274
    AD  ='Simple CEA'!Q130   <- as written in AD53  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=34.76004271
    AF  ='Simple CEA'!Q148   <- as written in AF53  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=35.66060805
    AG  ='Simple CEA'!S130   <- as written in AG53  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=4.432426175
    AI  ='Simple CEA'!S148   <- as written in AI53  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=5.335628263
    AJ  ='Simple CEA'!AG130   <- as written in AJ53  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=6.18923536
    AL  ='Simple CEA'!AG148   <- as written in AL53  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=7.063321884
[55] C="Additional adjustments"
[56] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I133   <- as written in F56  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=18.63651896, AP=7.303991483
    H,AR  ='Simple CEA'!I151   <- as written in H56  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=26.66267584, AR=10.44958866
    I,AS  ='Simple CEA'!J133   <- as written in I56  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=9.258100047, AS=6.033869749
    K,AU  ='Simple CEA'!J151   <- as written in K56  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=13.24526973, AU=8.632465834
    L,O,AM  ='Simple CEA'!K133   <- as written in L56  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=16.90902964, O=15.56317654, AM=6.567794462
    N,Q,AO  ='Simple CEA'!K151   <- as written in N56  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=24.19121173, Q=22.26574244, AO=9.396334964
    R  ='Simple CEA'!M133   <- as written in R56  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=11.52729919
    T  ='Simple CEA'!M151   <- as written in T56  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=16.49174088
    U  ='Simple CEA'!N133   <- as written in U56  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=15.56317654
    W  ='Simple CEA'!N151   <- as written in W56  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=22.26574244
    X  ='Simple CEA'!O133   <- as written in X56  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=27.82958967
    Z  ='Simple CEA'!O151   <- as written in Z56  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=39.81491016
    AA  ='Simple CEA'!P133   <- as written in AA56  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=37.00608462
    AC  ='Simple CEA'!P151   <- as written in AC56  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=52.94343006
    AD  ='Simple CEA'!Q133   <- as written in AD56  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=28.72932969
    AF  ='Simple CEA'!Q151   <- as written in AF56  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=41.10213964
    AG  ='Simple CEA'!S133   <- as written in AG56  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=3.985047758
    AI  ='Simple CEA'!S151   <- as written in AI56  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=5.701281275
    AJ  ='Simple CEA'!AG133   <- as written in AJ56  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=5.406611303
    AL  ='Simple CEA'!AG151   <- as written in AL56  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=7.735067094
[57] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I134   <- as written in F57  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=21.379383, AP=8.378969898
    H,AR  ='Simple CEA'!I152   <- as written in H57  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=23.78625208, AR=9.322265762
    I,AS  ='Simple CEA'!J134   <- as written in I57  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=10.62067799, AS=6.921915656
    K,AU  ='Simple CEA'!J152   <- as written in K57  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=11.81634306, AU=7.701177844
    L,O,AM  ='Simple CEA'!K134   <- as written in L57  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=19.39764725, O=17.85371574, AM=7.534421722
    N,Q,AO  ='Simple CEA'!K152   <- as written in N57  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=21.58141455, Q=19.86366881, AO=8.382639217
    R  ='Simple CEA'!M134   <- as written in R57  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=13.2238507
    T  ='Simple CEA'!M152   <- as written in T57  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=14.71257829
    U  ='Simple CEA'!N134   <- as written in U57  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=17.85371574
    W  ='Simple CEA'!N152   <- as written in W57  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=19.86366881
    X  ='Simple CEA'!O134   <- as written in X57  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=31.92546084
    Z  ='Simple CEA'!O152   <- as written in Z57  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=35.51959658
    AA  ='Simple CEA'!P134   <- as written in AA57  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=42.45252336
    AC  ='Simple CEA'!P152   <- as written in AC57  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=47.23178503
    AD  ='Simple CEA'!Q134   <- as written in AD57  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=32.95762176
    AF  ='Simple CEA'!Q152   <- as written in AF57  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=36.66795713
    AG  ='Simple CEA'!S134   <- as written in AG57  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=4.57155451
    AI  ='Simple CEA'!S152   <- as written in AI57  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=5.086215443
    AJ  ='Simple CEA'!AG134   <- as written in AJ57  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=6.202339291
    AL  ='Simple CEA'!AG152   <- as written in AL57  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=6.900592307
[58] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I135   <- as written in F58  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=20.84986716, AP=8.241309348
    H,AR  ='Simple CEA'!I153   <- as written in H58  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=24.33381827, AR=9.52886566
    I,AS  ='Simple CEA'!J135   <- as written in I58  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=10.23467365, AS=6.797083292
    K,AU  ='Simple CEA'!J153   <- as written in K58  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=11.99037446, AU=7.852299471
    L,O,AM  ='Simple CEA'!K135   <- as written in L58  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=18.94257476, O=17.41396828, AM=7.439067952
    N,Q,AO  ='Simple CEA'!K153   <- as written in N58  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=21.94789618, Q=20.21534672, AO=8.578374817
    R  ='Simple CEA'!M135   <- as written in R58  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=12.77265287
    T  ='Simple CEA'!M153   <- as written in T58  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=14.95581823
    U  ='Simple CEA'!N135   <- as written in U58  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=17.41396828
    W  ='Simple CEA'!N153   <- as written in W58  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=20.21534672
    X  ='Simple CEA'!O135   <- as written in X58  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=31.2464845
    Z  ='Simple CEA'!O153   <- as written in Z58  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=36.39651883
    AA  ='Simple CEA'!P135   <- as written in AA58  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=41.03379132
    AC  ='Simple CEA'!P153   <- as written in AC58  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=47.89564537
    AD  ='Simple CEA'!Q135   <- as written in AD58  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=32.3017952
    AF  ='Simple CEA'!Q153   <- as written in AF58  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=37.53714952
    AG  ='Simple CEA'!S135   <- as written in AG58  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=4.396287135
    AI  ='Simple CEA'!S153   <- as written in AI58  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=5.107574758
    AJ  ='Simple CEA'!AG135   <- as written in AJ58  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=6.027399546
    AL  ='Simple CEA'!AG153   <- as written in AL58  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=7.004518038
[60] A="Percentage change in cost-effectiveness from sensitivity analysis"
[62] C="Under-five mortality benefits"
[63] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F45-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F63  (pattern 1 of 13 in this row)  fmt 0%
        values: F=0.25, H=-0.1666666667
    I,K  =IFERROR((I45-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I63  (pattern 2 of 13 in this row)  fmt 0%
        values: I=0.25, K=-0.1666666667
    L,N:O,Q  =IFERROR((L45-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L63  (pattern 3 of 13 in this row)  fmt 0%
        values: L=0.25, N=-0.1666666667, O=0.150507811, Q=-0.2329947927
    R,T  =IFERROR((R45-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R63  (pattern 4 of 13 in this row)  fmt 0%
        values: R=0.25, T=-0.1666666667
    U,W  =IFERROR((U45-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U63  (pattern 5 of 13 in this row)  fmt 0%
        values: U=0.25, W=-0.1666666667
    X,Z  =IFERROR((X45-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X63  (pattern 6 of 13 in this row)  fmt 0%
        values: X=0.25, Z=-0.1666666667
    AA,AC  =IFERROR((AA45-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA63  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=0.25, AC=-0.1666666667
    AD,AF  =IFERROR((AD45-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD63  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=0.25, AF=-0.1666666667
    AG,AI  =IFERROR((AG45-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG63  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=0.25, AI=-0.1666666667
    AJ,AL  =IFERROR((AJ45-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ63  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=0.25, AL=-0.1666666667
    AM,AO  =IFERROR((AM45-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM63  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=0.25, AO=-0.1666666667
    AP,AR  =IFERROR((AP45-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP63  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=0.25, AR=-0.1666666667
    AS,AU  =IFERROR((AS45-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS63  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=0.25, AU=-0.1666666667
[64] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F46-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F64  (pattern 1 of 13 in this row)  fmt 0%
        values: F=0.6266567765, H=-0.6266567765
    I,K  =IFERROR((I46-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I64  (pattern 2 of 13 in this row)  fmt 0%
        values: I=0.6922897716, K=-0.6922897716
    L,N:O,Q  =IFERROR((L46-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L64  (pattern 3 of 13 in this row)  fmt 0%
        values: L=0.5720365848, N=-0.8580548772, O=0.4677498424, Q=-0.8093852093
    R,T  =IFERROR((R46-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R64  (pattern 4 of 13 in this row)  fmt 0%
        values: R=0.4918747279, T=-0.7378120919
    U,W  =IFERROR((U46-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U64  (pattern 5 of 13 in this row)  fmt 0%
        values: U=0.5946760947, W=-0.7929014596
    X,Z  =IFERROR((X46-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X64  (pattern 6 of 13 in this row)  fmt 0%
        values: X=0.6531125847, Z=-0.7619646821
    AA,AC  =IFERROR((AA46-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA64  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=0.7600449564, AC=-0.8550505759
    AD,AF  =IFERROR((AD46-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD64  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=0.7182206128, AF=-0.7182206128
    AG,AI  =IFERROR((AG46-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG64  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=0.9280340598, AI=-0.9280340598
    AJ,AL  =IFERROR((AJ46-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ64  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=0.8925967182, AL=-0.8925967182
    AM,AO  =IFERROR((AM46-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM64  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=0.604052373, AO=-0.604052373
    AP,AR  =IFERROR((AP46-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP64  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=0.9057734815, AR=-0.9057734815
    AS,AU  =IFERROR((AS46-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS64  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=0.570494157, AU=-0.570494157
[65] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F47-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F65  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.4, H=0.3
    I,K  =IFERROR((I47-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I65  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.4, K=0.3
    L,N:O,Q  =IFERROR((L47-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L65  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.4, N=0.3, O=-0.4477562507, Q=0.1965281234
    R,T  =IFERROR((R47-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R65  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.4, T=0.3
    U,W  =IFERROR((U47-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U65  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.4, W=0.3
    X,Z  =IFERROR((X47-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X65  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.4, Z=0.3
    AA,AC  =IFERROR((AA47-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA65  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.4, AC=0.3
    AD,AF  =IFERROR((AD47-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD65  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.4, AF=0.3
    AG,AI  =IFERROR((AG47-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG65  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.4, AI=0.3
    AJ,AL  =IFERROR((AJ47-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ65  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.4, AL=0.3
    AM,AO  =IFERROR((AM47-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM65  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.4, AO=0.3
    AP,AR  =IFERROR((AP47-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP65  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.4, AR=0.3
    AS,AU  =IFERROR((AS47-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS65  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.4, AU=0.3
[66] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F48-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F66  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.3, H=0.3
    I,K  =IFERROR((I48-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I66  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.3, K=0.3
    L,N:O,Q  =IFERROR((L48-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L66  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.3, N=0.3, O=-0.3557156259, Q=0.1965281234
    R,T  =IFERROR((R48-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R66  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.3, T=0.3
    U,W  =IFERROR((U48-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U66  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.3, W=0.3
    X,Z  =IFERROR((X48-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X66  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.3, Z=0.3
    AA,AC  =IFERROR((AA48-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA66  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.3, AC=0.3
    AD,AF  =IFERROR((AD48-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD66  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.3, AF=0.3
    AG,AI  =IFERROR((AG48-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG66  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.3, AI=0.3
    AJ,AL  =IFERROR((AJ48-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ66  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.3, AL=0.3
    AM,AO  =IFERROR((AM48-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM66  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.3, AO=0.3
    AP,AR  =IFERROR((AP48-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP66  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.3, AR=0.3
    AS,AU  =IFERROR((AS48-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS66  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.3, AU=0.3
[68] C="Adjustments for other benefits"
[69] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F51-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F69  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.1016208086, H=0.07816985275
    I,K  =IFERROR((I51-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I69  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.09594646755, K=0.07380497504
    L,N:O,Q  =IFERROR((L51-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L69  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.09471320804, N=0.07285631388, O=-0.1817114245, Q=-0.001041694837
    R,T  =IFERROR((R51-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R69  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.09214674773, T=0.07088211364
    U,W  =IFERROR((U51-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U69  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.1109484789, W=0.08534498379
    X,Z  =IFERROR((X51-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X69  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.1090979754, Z=0.08392151953
    AA,AC  =IFERROR((AA51-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA69  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.1093566252, AC=0.08412048094
    AD,AF  =IFERROR((AD51-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD69  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.0947065916, AF=0.07285122431
    AG,AI  =IFERROR((AG51-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG69  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.0916599719, AI=0.07050767069
    AJ,AL  =IFERROR((AJ51-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ69  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.09514453812, AL=0.07318810625
    AM,AO  =IFERROR((AM51-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM69  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.128211941, AO=0.09862456999
    AP,AR  =IFERROR((AP51-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP69  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.09404635426, AR=0.07234334943
    AS,AU  =IFERROR((AS51-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS69  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.1237333254, AU=0.09517948105
[70] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F52-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F70  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.1745388227, H=0.2836255869
    I,K  =IFERROR((I52-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I70  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.1755871625, K=0.2853291391
    L,N:O,Q  =IFERROR((L52-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L70  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.1756505491, N=0.2854321422, O=-0.2387839616, Q=0.1790903407
    R,T  =IFERROR((R52-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R70  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.1768399493, T=0.2873649175
    U,W  =IFERROR((U52-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U70  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.1729564642, W=0.2810542543
    X,Z  =IFERROR((X52-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X70  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.1732708152, Z=0.2815650747
    AA,AC  =IFERROR((AA52-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA70  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.1734043246, AC=0.2817820274
    AD,AF  =IFERROR((AD52-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD70  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.1760037743, AF=0.2860061333
    AG,AI  =IFERROR((AG52-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG70  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.1759131496, AI=0.285858868
    AJ,AL  =IFERROR((AJ52-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ70  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.1757954661, AL=0.2856676324
    AM,AO  =IFERROR((AM52-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM70  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.1692347143, AO=0.2750064107
    AP,AR  =IFERROR((AP52-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP70  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.1756552762, AR=0.2854398239
    AS,AU  =IFERROR((AS52-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS70  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.1704644968, AU=0.2770048073
[71] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F53-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F71  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.01952104935, H=0.01952104935
    I,K  =IFERROR((I53-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I71  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.03899554803, K=0.03899554803
    L,N:O,Q  =IFERROR((L53-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L71  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.02167585199, N=0.02167585199, O=-0.1008983925, Q=-0.0582891099
    R,T  =IFERROR((R53-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R71  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.03110492196, T=0.03110492196
    U,W  =IFERROR((U53-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U71  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.02314699769, W=0.02314699769
    X,Z  =IFERROR((X53-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X71  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.01299217941, Z=0.01299217941
    AA,AC  =IFERROR((AA53-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA71  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.009844394057, AC=0.009844394057
    AD,AF  =IFERROR((AD53-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD71  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.01278837006, AF=0.01278837006
    AG,AI  =IFERROR((AG53-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG71  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.09246489092, AI=0.09246489092
    AJ,AL  =IFERROR((AJ53-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ71  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.06595606482, AL=0.06595606482
    AM,AO  =IFERROR((AM53-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM71  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.05341563541, AO=0.05341563541
    AP,AR  =IFERROR((AP53-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP71  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.04960101542, AR=0.04960101542
    AS,AU  =IFERROR((AS53-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS71  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.06031359801, AU=0.06031359801
[73] C="Additional adjustments"
[74] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F56-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F74  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.1840652029, H=0.1673320027
    I,K  =IFERROR((I56-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I74  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.1840652029, K=0.1673320027
    L,N:O,Q  =IFERROR((L56-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L74  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.1840652029, N=0.1673320027, O=-0.2490085142, Q=0.07441966966
    R,T  =IFERROR((R56-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R74  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.1840652029, T=0.1673320027
    U,W  =IFERROR((U56-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U74  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.1840652029, W=0.1673320027
    X,Z  =IFERROR((X56-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X74  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.1840652029, Z=0.1673320027
    AA,AC  =IFERROR((AA56-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA74  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.1840652029, AC=0.1673320027
    AD,AF  =IFERROR((AD56-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD74  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.1840652029, AF=0.1673320027
    AG,AI  =IFERROR((AG56-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG74  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.1840652029, AI=0.1673320027
    AJ,AL  =IFERROR((AJ56-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ74  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.1840652029, AL=0.1673320027
    AM,AO  =IFERROR((AM56-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM74  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.1840652029, AO=0.1673320027
    AP,AR  =IFERROR((AP56-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP74  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.1840652029, AR=0.1673320027
    AS,AU  =IFERROR((AS56-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS74  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.1840652029, AU=0.1673320027
[75] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F57-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F75  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.06397849462, H=0.04139784946
    I,K  =IFERROR((I57-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I75  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.06397849462, K=0.04139784946
    L,N:O,Q  =IFERROR((L57-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L75  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.06397849462, N=0.04139784946, O=-0.1384799575, Q=-0.04149091188
    R,T  =IFERROR((R57-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R75  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.06397849462, T=0.04139784946
    U,W  =IFERROR((U57-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U75  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.06397849462, W=0.04139784946
    X,Z  =IFERROR((X57-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X75  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.06397849462, Z=0.04139784946
    AA,AC  =IFERROR((AA57-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA75  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.06397849462, AC=0.04139784946
    AD,AF  =IFERROR((AD57-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD75  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.06397849462, AF=0.04139784946
    AG,AI  =IFERROR((AG57-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG75  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.06397849462, AI=0.04139784946
    AJ,AL  =IFERROR((AJ57-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ75  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.06397849462, AL=0.04139784946
    AM,AO  =IFERROR((AM57-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM75  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.06397849462, AO=0.04139784946
    AP,AR  =IFERROR((AP57-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP75  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.06397849462, AR=0.04139784946
    AS,AU  =IFERROR((AS57-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS75  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.06397849462, AU=0.04139784946
[76] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F58-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F76  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.0871614934, H=0.06537112005
    I,K  =IFERROR((I58-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I76  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.09799782623, K=0.05673558361
    L,N:O,Q  =IFERROR((L58-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L76  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.08593773714, N=0.05908219428, O=-0.1596997002, Q=-0.02452091132
    R,T  =IFERROR((R58-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R76  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.09591555179, T=0.05861505943
    U,W  =IFERROR((U58-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U76  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.08703325194, W=0.05983536071
    X,Z  =IFERROR((X58-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X76  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.08388537894, Z=0.06710830315
    AA,AC  =IFERROR((AA58-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA76  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.09525964327, AC=0.05603508428
    AD,AF  =IFERROR((AD58-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD76  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.08260446753, AF=0.06608357403
    AG,AI  =IFERROR((AG58-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG76  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.09986432561, AI=0.04577114924
    AJ,AL  =IFERROR((AJ58-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ76  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.0903793984, AL=0.0570817253
    AM,AO  =IFERROR((AM58-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM76  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.07582455033, AO=0.06571461029
    AP,AR  =IFERROR((AP58-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP76  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.07935666607, AR=0.06447729118
    AS,AU  =IFERROR((AS58-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS76  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.08085904951, AU=0.0618333908
[78] A="Ratio of difference in cost-effectiveness value to difference in input value"
[80] C="Under-five mortality benefits"
[81] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F63)/ABS(F9),"-")   <- as written in F81  fmt #,##0.0
        values: F=1.25, H=0.8333333333, I=1.25, K=0.8333333333, L=1.25, N=0.8333333333, O=0.7525390549, Q=1.164973963, R=1.25, T=0.8333333333, U=1.25, W=0.8333333333, X=1.25, Z=0.8333333333, AA=1.25, AC=0.8333333333, AD=1.25, AF=0.8333333333, AG=1.25, AI=0.8333333333, AJ=1.25, AL=0.8333333333, AM=1.25, AO=0.8333333333, AP=1.25, AR=0.8333333333, AS=1.25, AU=0.8333333333
[82] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F64)/ABS(F10),"-")   <- as written in F82  fmt #,##0.0
        values: F=4.177711843, H=4.177711843, I=6.922897716, K=6.922897716, L=5.720365848, N=5.720365848, O=4.677498424, Q=5.395901396, R=4.918747279, T=4.918747279, U=3.964507298, W=3.964507298, X=2.177041949, Z=2.177041949, AA=1.900112391, AC=1.900112391, AD=3.591103064, AF=3.591103064, AG=18.5606812, AI=18.5606812, AJ=8.925967182, AL=8.925967182, AM=6.04052373, AO=6.04052373, AP=9.057734815, AR=9.057734815, AS=11.40988314, AU=11.40988314
[83] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F65)/ABS(F11),"-")   <- as written in F83  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=1.119390627, Q=0.6550937447, R=1, T=1, U=1, W=1, X=1, Z=1, AA=1, AC=1, AD=1, AF=1, AG=1, AI=1, AJ=1, AL=1, AM=1, AO=1, AP=1, AR=1, AS=1, AU=1
[84] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F66)/ABS(F12),"-")   <- as written in F84  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=1.185718753, Q=0.6550937447, R=1, T=1, U=1, W=1, X=1, Z=1, AA=1, AC=1, AD=1, AF=1, AG=1, AI=1, AJ=1, AL=1, AM=1, AO=1, AP=1, AR=1, AS=1, AU=1
[86] C="Adjustments for other benefits"
[87] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F69)/ABS(F15),"-")   <- as written in F87  fmt #,##0.0
        values: F=0.1563397055, H=0.1563397055, I=0.1476099501, K=0.1476099501, L=0.1457126278, N=0.1457126278, O=0.2795560377, Q=0.002083389673, R=0.1417642273, T=0.1417642273, U=0.1706899676, W=0.1706899676, X=0.1678430391, Z=0.1678430391, AA=0.1682409619, AC=0.1682409619, AD=0.1457024486, AF=0.1457024486, AG=0.1410153414, AI=0.1410153414, AJ=0.1463762125, AL=0.1463762125, AM=0.19724914, AO=0.19724914, AP=0.1446866989, AR=0.1446866989, AS=0.1903589621, AU=0.1903589621
[88] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F70)/ABS(F16),"-")   <- as written in F88  fmt #,##0.0
        values: F=0.2181735284, H=0.2181735284, I=0.2194839531, K=0.2194839531, L=0.2195631863, N=0.2195631863, O=0.298479952, Q=0.1377618005, R=0.2210499366, T=0.2210499366, U=0.2161955802, W=0.2161955802, X=0.216588519, Z=0.216588519, AA=0.2167554057, AC=0.2167554057, AD=0.2200047179, AF=0.2200047179, AG=0.219891437, AI=0.219891437, AJ=0.2197443326, AL=0.2197443326, AM=0.2115433928, AO=0.2115433928, AP=0.2195690953, AR=0.2195690953, AS=0.213080621, AU=0.213080621
[89] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F71)/ABS(F17),"-")   <- as written in F89  fmt #,##0.0
        values: F=0.0390420987, H=0.0390420987, I=0.07799109605, K=0.07799109605, L=0.04335170399, N=0.04335170399, O=0.2017967851, Q=0.1165782198, R=0.06220984392, T=0.06220984392, U=0.04629399539, W=0.04629399539, X=0.02598435883, Z=0.02598435883, AA=0.01968878811, AC=0.01968878811, AD=0.02557674012, AF=0.02557674012, AG=0.1849297818, AI=0.1849297818, AJ=0.1319121296, AL=0.1319121296, AM=0.1068312708, AO=0.1068312708, AP=0.09920203084, AR=0.09920203084, AS=0.120627196, AU=0.120627196
[91] C="Additional adjustments"
[92] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F74)/ABS(F20),"-")   <- as written in F92  fmt #,##0.0
        values: F=0.3346640053, H=0.3346640053, I=0.3346640053, K=0.3346640053, L=0.3346640053, N=0.3346640053, O=0.452742753, Q=0.1488393393, R=0.3346640053, T=0.3346640053, U=0.3346640053, W=0.3346640053, X=0.3346640053, Z=0.3346640053, AA=0.3346640053, AC=0.3346640053, AD=0.3346640053, AF=0.3346640053, AG=0.3346640053, AI=0.3346640053, AJ=0.3346640053, AL=0.3346640053, AM=0.3346640053, AO=0.3346640053, AP=0.3346640053, AR=0.3346640053, AS=0.3346640053, AU=0.3346640053
[93] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F75)/ABS(F21),"-")   <- as written in F93  fmt #,##0.0
        values: F=0.0752688172, H=0.0752688172, I=0.0752688172, K=0.0752688172, L=0.0752688172, N=0.0752688172, O=0.162917597, Q=0.07543802161, R=0.0752688172, T=0.0752688172, U=0.0752688172, W=0.0752688172, X=0.0752688172, Z=0.0752688172, AA=0.0752688172, AC=0.0752688172, AD=0.0752688172, AF=0.0752688172, AG=0.0752688172, AI=0.0752688172, AJ=0.0752688172, AL=0.0752688172, AM=0.0752688172, AO=0.0752688172, AP=0.0752688172, AR=0.0752688172, AS=0.0752688172, AU=0.0752688172
[94] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F76)/ABS(F22),"-")   <- as written in F94  fmt #,##0.0
        values: F=0.1089518667, H=0.1089518667, I=0.1031556066, K=0.1031556066, L=0.1074221714, N=0.1074221714, O=0.1774441113, Q=0.04458347513, R=0.1065728353, T=0.1065728353, U=0.1087915649, W=0.1087915649, X=0.1118471719, Z=0.1118471719, AA=0.1120701686, AC=0.1120701686, AD=0.11013929, AF=0.11013929, AG=0.08322027135, AI=0.08322027135, AJ=0.09513620884, AL=0.09513620884, AM=0.1010994004, AO=0.1010994004, AP=0.09919583259, AR=0.09919583259, AS=0.09512829354, AU=0.09512829354
```
