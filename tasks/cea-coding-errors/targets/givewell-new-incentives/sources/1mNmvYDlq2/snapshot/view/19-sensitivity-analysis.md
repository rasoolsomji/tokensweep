# Sensitivity analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="New Incentives – current states of operation" | AG="New Incentives – prospective states"
[2] F="Nigeria" | I="Nigeria" | L="Nigeria" | O="Nigeria" | R="Nigeria" | U="Nigeria" | X="Nigeria" | AA="Nigeria" | AD="Nigeria" | AG="Nigeria" | AJ="Nigeria" | AM="Nigeria" | AP="Nigeria" | AS="Nigeria"
[3] A="Simple CEA" | F="Bauchi" | I="Gombe" | L="Jigawa" | O="Kaduna - cohort 17" | R="Kano" | U="Katsina" | X="Kebbi" | AA="Sokoto" | AD="Zamfara" | AG="Adamawa" | AJ="Kaduna" | AM="Niger" | AP="Taraba" | AS="Yobe"
[4] F="25th" | G="Best guess" | H="75th" | I="25th" | J="Best guess" | K="75th" | L="25th" | M="Best guess" | N="75th" | O="25th" | P="Best guess" | Q="75th" | R="25th" | S="Best guess" | T="75th" | U="25th" | V="Best guess" | W="75th" | X="25th" | Y="Best guess" | Z="75th" | AA="25th" | AB="Best guess" | AC="75th" | AD="25th" | AE="Best guess" | AF="75th" | AG="25th" | AH="Best guess" | AI="75th" | AJ="25th" | AK="Best guess" | AL="75th" | AM="25th" | AN="Best guess" | AO="75th" | AP="25th" | AQ="Best guess" | AR="75th" | AS="25th" | AT="Best guess" | AU="75th"
[6] A="GiveWell's 25th and 75th percentile values for key inputs"
[8] C="Under-five mortality benefits"
[9] E="Cost per child reached"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=14.5, H=22.5, I=14.5, K=22.5, L=14.5, N=22.5, O=14.5, Q=22.5, R=14.5, T=22.5, U=14.5, W=22.5, X=14.5, Z=22.5, AA=14.5, AC=22.5, AD=14.5, AF=22.5, AG=14.5, AI=22.5, AJ=14.5, AL=22.5, AM=14.5, AO=22.5, AP=14.5, AR=22.5, AS=14.5, AU=22.5  fmt "$"#,##0.00
    G,J,M,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  ='Simple CEA'!$H$10   <- as written in G9  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: G=18.21258998, J=18.21258998, M=18.21258998, S=18.21258998, V=18.21258998, Y=18.21258998, AB=18.21258998, AE=18.21258998, AH=18.21258998, AK=18.21258998, AN=18.21258998, AQ=18.21258998, AT=18.21258998
    P  ='Simple CEA'!H10   <- as written in P9  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: P=18.21258998
[10] E="Proportion of reached children who would be vaccinated in the absence of the program"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=0.69, H=0.91, I=0.79, K=0.95, L=0.76, N=0.94, O=0.72, Q=0.91, R=0.72, T=0.91, U=0.69, W=0.91, X=0.53, Z=0.83, AA=0.49, AC=0.8, AD=0.65, AF=0.89, AG=0.89, AI=0.99, AJ=0.82, AL=0.97, AM=0.73, AO=0.93, AP=0.83, AR=0.96, AS=0.84, AU=0.98  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E10,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AU$2,0)),INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E10,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AU$3,0)))   <- as written in G10  fmt 0%
        values: G=0.8068644934, J=0.873783553, M=0.8511985772, P=0.8330159572, S=0.8310453289, V=0.798570142, Y=0.6852418016, AB=0.6551857772, AE=0.7821874207, AH=0.948877036, AK=0.8992541501, AN=0.8579651119, AQ=0.900574034, AT=0.9194190639
[11] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=0.0371, H=0.0793, I=0.0272, K=0.0589, L=0.0403, N=0.0811, O=0.0166, Q=0.0396, R=0.0235, T=0.0549, U=0.0286, W=0.0605, X=0.0286, Z=0.0645, AA=0.0412, AC=0.0874, AD=0.0498, AF=0.0999, AG=0.0229, AI=0.0549, AJ=0.0166, AL=0.0396, AM=0.0154, AO=0.0356, AP=0.0241, AR=0.0544, AS=0.0191, AU=0.0461  fmt 0.00%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E11,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AU$2,0)),INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E11,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AU$3,0)))   <- as written in G11  fmt 0.00%
        values: G=0.06146510577, J=0.04589055486, M=0.06904244281, P=0.03139966188, S=0.04422112944, V=0.04733083875, Y=0.05480458283, AB=0.06823283483, AE=0.08272276375, AH=0.04286965859, AK=0.03139966188, AN=0.0273732153, AQ=0.04549388773, AT=0.03999342442
[12] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=0.38, H=0.68, I=0.37, K=0.66, L=0.4, N=0.7, O=0.38, Q=0.68, R=0.37, T=0.66, U=0.39, W=0.69, X=0.39, Z=0.69, AA=0.38, AC=0.68, AD=0.39, AF=0.69, AG=0.37, AI=0.66, AJ=0.38, AL=0.68, AM=0.37, AO=0.66, AP=0.36, AR=0.65, AS=0.39, AU=0.69  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E12,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AU$2,0)),INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E12,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AU$3,0)))   <- as written in G12  fmt 0%
        values: G=0.5298261631, J=0.5260729942, M=0.5548040201, P=0.5367910036, S=0.522561876, V=0.5441534681, Y=0.5488202783, AB=0.5341168779, AE=0.5458465425, AH=0.5220805793, AK=0.5367910036, AN=0.5272879093, AQ=0.5191449309, AT=0.5583475557
[14] C="Adjustments for other benefits"
[15] E="Adjustment to account for mortalities averted after age 5"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=0.06, H=0.31, I=0.05, K=0.33, L=0.05, N=0.33, O=0.05, Q=0.33, R=0.05, T=0.33, U=0.07, W=0.39, X=0.07, Z=0.38, AA=0.07, AC=0.38, AD=0.05, AF=0.33, AG=0.05, AI=0.32, AJ=0.05, AL=0.33, AM=0.08, AO=0.41, AP=0.05, AR=0.33, AS=0.07, AU=0.4  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E15,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AU$2,0)),INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E15,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AU$3,0)))   <- as written in G15  fmt 0%
        values: G=0.1853112047, J=0.1731718362, M=0.1705662901, P=0.1714762576, S=0.1651809815, V=0.2058216601, Y=0.2016963709, AB=0.2022712759, AE=0.1705523426, AH=0.1641651454, AK=0.1714762576, AN=0.2457165103, AQ=0.1691622224, AT=0.2351152587
[16] E="Adjustment to account for developmental benefits (long-term income increases)"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=0.05, H=0.6, I=0.05, K=0.6, L=0.05, N=0.58, O=0.05, Q=0.6, R=0.05, T=0.6, U=0.05, W=0.58, X=0.05, Z=0.58, AA=0.05, AC=0.58, AD=0.05, AF=0.6, AG=0.05, AI=0.6, AJ=0.05, AL=0.6, AM=0.04, AO=0.56, AP=0.05, AR=0.6, AS=0.04, AU=0.54  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E16,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AU$2,0)),INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E16,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AU$3,0)))   <- as written in G16  fmt 0%
        values: G=0.2790562053, J=0.2812036396, M=0.2813337127, P=0.2816311907, S=0.2837793421, V=0.2758284781, Y=0.2764684004, AB=0.2767403788, AE=0.2820590367, AH=0.2818728666, AK=0.2816311907, AN=0.2683006153, AQ=0.2813434142, AT=0.2707782102
[17] E="Adjustment to account for consumption benefits"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=0.02, H=0.06, I=0.05, K=0.11, L=0.03, N=0.07, O=0.05, Q=0.12, R=0.05, T=0.1, U=0.03, W=0.07, X=0.01, Z=0.05, AA=0, AC=0.05, AD=0.02, AF=0.05, AG=0.15, AI=0.28, AJ=0.1, AL=0.2, AM=0.08, AO=0.16, AP=0.07, AR=0.14, AS=0.09, AU=0.19  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E17,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AU$2,0)),INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E17,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AU$3,0)))   <- as written in G17  fmt 0%
        values: G=0.04062831332, J=0.08458822438, M=0.04531624022, P=0.0916797114, S=0.06633663567, V=0.04854115961, Y=0.02667755807, AB=0.02008422211, AE=0.02624808045, AH=0.2268881597, AK=0.1519571165, AN=0.1196092825, AQ=0.1101268367, AT=0.1371741262
[19] C="Additional adjustments"
[20] E="Adjustment for additional program benefits and downsides"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=0.3, H=0.7, I=0.3, K=0.7, L=0.3, N=0.7, O=0.3, Q=0.7, R=0.3, T=0.7, U=0.3, W=0.7, X=0.3, Z=0.7, AA=0.3, AC=0.7, AD=0.3, AF=0.7, AG=0.3, AI=0.7, AJ=0.3, AL=0.7, AM=0.3, AO=0.7, AP=0.3, AR=0.7, AS=0.3, AU=0.7  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  ='Simple CEA'!$H$35   <- as written in G20  fmt 0%
        values: G=0.503, J=0.503, M=0.503, P=0.503, S=0.503, V=0.503, Y=0.503, AB=0.503, AE=0.503, AH=0.503, AK=0.503, AN=0.503, AQ=0.503, AT=0.503
[21] E="Adjustment for grantee-level factors"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=-0.13, H=-0.03, I=-0.13, K=-0.03, L=-0.13, N=-0.03, O=-0.13, Q=-0.03, R=-0.13, T=-0.03, U=-0.13, W=-0.03, X=-0.13, Z=-0.03, AA=-0.13, AC=-0.03, AD=-0.13, AF=-0.03, AG=-0.13, AI=-0.03, AJ=-0.13, AL=-0.03, AM=-0.13, AO=-0.03, AP=-0.13, AR=-0.03, AS=-0.13, AU=-0.03  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  ='Simple CEA'!$H$36   <- as written in G21  fmt 0%
        values: G=-0.07, J=-0.07, M=-0.07, P=-0.07, S=-0.07, V=-0.07, Y=-0.07, AB=-0.07, AE=-0.07, AH=-0.07, AK=-0.07, AN=-0.07, AQ=-0.07, AT=-0.07
[22] E="Adjustment for funging"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  entered values: F=-0.17, H=-0.04, I=-0.17, K=-0.04, L=-0.17, N=-0.04, O=-0.17, Q=-0.04, R=-0.17, T=-0.04, U=-0.17, W=-0.04, X=-0.17, Z=-0.04, AA=-0.18, AC=-0.05, AD=-0.17, AF=-0.04, AG=-0.15, AI=-0.03, AJ=-0.15, AL=-0.03, AM=-0.15, AO=-0.03, AP=-0.15, AR=-0.03, AS=-0.15, AU=-0.03  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E22,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AU$2,0)),INDEX('Simple CEA'!$H$7:$AU$39,MATCH($E22,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AU$3,0)))   <- as written in G22  fmt 0%
        values: G=-0.09428813187, J=-0.08858988449, M=-0.09365763561, P=-0.08771364624, S=-0.09089868535, V=-0.0932271777, Y=-0.09619848225, AB=-0.09711952572, AE=-0.09625811697, AH=-0.07294472986, AK=-0.08070122472, AN=-0.08437056021, AQ=-0.08548671979, AT=-0.08235221314
[24] A="Cost-effectiveness ranges from sensitivity analysis" [note]
[26] C="Under-five mortality benefits"
[27] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I122   <- as written in F27  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=28.688844, AP=11.2436809
    H,AR  ='Simple CEA'!I140   <- as written in H27  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=18.48836613, AR=7.24592769
    I,AS  ='Simple CEA'!J122   <- as written in I27  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=14.25181326, AS=9.288470037
    K,AU  ='Simple CEA'!J140   <- as written in K27  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=9.184501877, AU=5.985902913
    L,O,AM  ='Simple CEA'!K122   <- as written in L27  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=26.02956671, O=23.95777585, AM=10.11038763
    N,Q,AO  ='Simple CEA'!K140   <- as written in N27  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=16.77460966, Q=15.43945555, AO=6.515583139
    R  ='Simple CEA'!M122   <- as written in R27  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=17.74499245
    T  ='Simple CEA'!M140   <- as written in T27  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=11.4356618
    U  ='Simple CEA'!N122   <- as written in U27  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=23.95777585
    W  ='Simple CEA'!N140   <- as written in W27  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=15.43945555
    X  ='Simple CEA'!O122   <- as written in X27  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=42.84055184
    Z  ='Simple CEA'!O140   <- as written in Z27  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=27.60835563
    AA  ='Simple CEA'!P122   <- as written in AA27  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=56.96674314
    AC  ='Simple CEA'!P140   <- as written in AC27  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=36.71190114
    AD  ='Simple CEA'!Q122   <- as written in AD27  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=44.22560133
    AF  ='Simple CEA'!Q140   <- as written in AF27  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=28.50094308
    AG  ='Simple CEA'!S122   <- as written in AG27  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=6.134536912
    AI  ='Simple CEA'!S140   <- as written in AI27  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=3.953368232
    AJ  ='Simple CEA'!AG122   <- as written in AJ27  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=8.322875563
    AL  ='Simple CEA'!AG140   <- as written in AL27  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=5.363630919
[28] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I123   <- as written in F28  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=36.66138867, AP=15.30572498
    H,AR  ='Simple CEA'!I141   <- as written in H28  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=10.64362897, AR=3.601347053
    I,AS  ='Simple CEA'!J123   <- as written in I28  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=18.87859887, AS=14.68345142
    K,AU  ='Simple CEA'!J141   <- as written in K28  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=4.494904493, AU=1.835431428
    L,O,AM  ='Simple CEA'!K123   <- as written in L28  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=33.42469002, O=29.3549021, AM=15.30145851
    N,Q,AO  ='Simple CEA'!K141   <- as written in N28  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=8.356172506, Q=8.522390933, AO=3.967044799
    R  ='Simple CEA'!M123   <- as written in R28  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=23.41315491
    T  ='Simple CEA'!M141   <- as written in T28  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=7.525656935
    U  ='Simple CEA'!N123   <- as written in U28  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=29.3549021
    W  ='Simple CEA'!N141   <- as written in W28  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=8.522390933
    X  ='Simple CEA'!O123   <- as written in X28  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=50.92982164
    Z  ='Simple CEA'!O141   <- as written in Z28  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=18.42142485
    AA  ='Simple CEA'!P123   <- as written in AA28  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=67.08148802
    AC  ='Simple CEA'!P141   <- as written in AC28  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=26.30646589
    AD  ='Simple CEA'!Q123   <- as written in AD28  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=56.57898145
    AF  ='Simple CEA'!Q141   <- as written in AF28  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=17.7819656
    AG  ='Simple CEA'!S123   <- as written in AG28  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=10.50883893
    AI  ='Simple CEA'!S141   <- as written in AI28  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=0.9553489939
    AJ  ='Simple CEA'!AG123   <- as written in AJ28  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=11.83900035
    AL  ='Simple CEA'!AG141   <- as written in AL28  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=1.973166724
[29] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I124   <- as written in F29  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=13.78651878, AP=4.742079105
    H,AR  ='Simple CEA'!I142   <- as written in H29  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=29.4682194, AR=10.70411217
    I,AS  ='Simple CEA'!J124   <- as written in I29  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=6.72530539, AS=3.531711759
    K,AU  ='Simple CEA'!J142   <- as written in K29  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=14.56325322, AU=8.52418388
    L,O,AM  ='Simple CEA'!K124   <- as written in L29  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=12.09628826, O=11.52562862, AM=4.528548318
    N,Q,AO  ='Simple CEA'!K142   <- as written in N29  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=24.34265454, Q=24.38113746, AO=10.46859222
    R  ='Simple CEA'!M124   <- as written in R29  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=7.507755869
    T  ='Simple CEA'!M142   <- as written in T29  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=17.53939563
    U  ='Simple CEA'!N124   <- as written in U29  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=11.52562862
    W  ='Simple CEA'!N142   <- as written in W29  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=24.38113746
    X  ='Simple CEA'!O124   <- as written in X29  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=17.7992009
    Z  ='Simple CEA'!O142   <- as written in Z29  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=40.14155448
    AA  ='Simple CEA'!P124   <- as written in AA29  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=27.38555102
    AC  ='Simple CEA'!P142   <- as written in AC29  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=58.09459124
    AD  ='Simple CEA'!Q124   <- as written in AD29  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=21.19699735
    AF  ='Simple CEA'!Q142   <- as written in AF29  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=42.52168745
    AG  ='Simple CEA'!S124   <- as written in AG29  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=2.608936647
    AI  ='Simple CEA'!S142   <- as written in AI29  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=6.25461231
    AJ  ='Simple CEA'!AG124   <- as written in AJ29  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=3.503102216
    AL  ='Simple CEA'!AG142   <- as written in AL29  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=8.356798057
[30] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I125   <- as written in F30  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=16.38172145, AP=6.207527987
    H,AR  ='Simple CEA'!I143   <- as written in H30  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=29.31465944, AR=11.20803664
    I,AS  ='Simple CEA'!J125   <- as written in I30  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=7.980353527, AS=5.16535844
    K,AU  ='Simple CEA'!J143   <- as written in K30  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=14.23522521, AU=9.138711086
    L,O,AM  ='Simple CEA'!K125   <- as written in L30  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=14.94113613, O=13.67055022, AM=5.648303301
    N,Q,AO  ='Simple CEA'!K143   <- as written in N30  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=26.14698822, Q=24.18635808, AO=10.07535183
    R  ='Simple CEA'!M125   <- as written in R30  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=10.0031346
    T  ='Simple CEA'!M143   <- as written in T30  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=17.84342928
    U  ='Simple CEA'!N125   <- as written in U30  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=13.67055022
    W  ='Simple CEA'!N143   <- as written in W30  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=24.18635808
    X  ='Simple CEA'!O125   <- as written in X30  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=24.23738745
    Z  ='Simple CEA'!O143   <- as written in Z30  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=42.88153165
    AA  ='Simple CEA'!P125   <- as written in AA30  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=32.26747466
    AC  ='Simple CEA'!P143   <- as written in AC30  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=57.74179675
    AD  ='Simple CEA'!Q125   <- as written in AD30  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=25.15730306
    AF  ='Simple CEA'!Q143   <- as written in AF30  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=44.50907465
    AG  ='Simple CEA'!S125   <- as written in AG30  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=3.461324061
    AI  ='Simple CEA'!S143   <- as written in AI30  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=6.174253731
    AJ  ='Simple CEA'!AG125   <- as written in AJ30  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=4.690812363
    AL  ='Simple CEA'!AG143   <- as written in AL30  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=8.394085282
[32] C="Adjustments for other benefits"
    F  ='Simple CEA'!I127   <- as written in F32  fmt #,##0.0
        values: F=
[33] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I128   <- as written in F33  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=20.42597594, AP=8.03932023
    H,AR  ='Simple CEA'!I146   <- as written in H33  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=25.2434231, AR=10.18313896
    I,AS  ='Simple CEA'!J128   <- as written in I33  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=10.15533105, AS=6.406440055
    K,AU  ='Simple CEA'!J146   <- as written in K33  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=12.86341933, AU=8.382258016
    L,O,AM  ='Simple CEA'!K128   <- as written in L33  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=18.58902093, O=16.92557712, AM=6.978605258
    N,Q,AO  ='Simple CEA'!K146   <- as written in N33  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=23.54609318, Q=21.98743196, AO=9.110956864
    R  ='Simple CEA'!M128   <- as written in R33  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=12.73116135
    T  ='Simple CEA'!M146   <- as written in T33  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=16.12613771
    U  ='Simple CEA'!N128   <- as written in U33  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=16.92557712
    W  ='Simple CEA'!N146   <- as written in W33  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=21.98743196
    X  ='Simple CEA'!O128   <- as written in X33  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=30.36969121
    Z  ='Simple CEA'!O146   <- as written in Z33  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=39.16838679
    AA  ='Simple CEA'!P128   <- as written in AA33  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=40.36444534
    AC  ='Simple CEA'!P146   <- as written in AC33  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=52.05881736
    AD  ='Simple CEA'!Q128   <- as written in AD33  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=31.58409949
    AF  ='Simple CEA'!Q146   <- as written in AF33  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=40.00652602
    AG  ='Simple CEA'!S128   <- as written in AG33  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=4.405069676
    AI  ='Simple CEA'!S146   <- as written in AI33  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=5.537801879
    AJ  ='Simple CEA'!AG128   <- as written in AJ33  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=5.939166507
    AL  ='Simple CEA'!AG146   <- as written in AL33  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=7.522944242
[34] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I129   <- as written in F34  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=18.75033411, AP=7.335480404
    H,AR  ='Simple CEA'!I147   <- as written in H34  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=28.57193768, AR=11.1778749
    I,AS  ='Simple CEA'!J129   <- as written in I34  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=9.299027888, AS=6.052071581
    K,AU  ='Simple CEA'!J147   <- as written in K34  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=14.16994726, AU=8.96172138
    L,O,AM  ='Simple CEA'!K129   <- as written in L34  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=16.98205632, O=15.69783631, AM=6.600475669
    N,Q,AO  ='Simple CEA'!K147   <- as written in N34  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=25.55395141, Q=23.62150607, AO=9.900713503
    R  ='Simple CEA'!M129   <- as written in R34  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=11.55502865
    T  ='Simple CEA'!M147   <- as written in T34  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=17.6076627
    U  ='Simple CEA'!N129   <- as written in U34  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=15.69783631
    W  ='Simple CEA'!N147   <- as written in W34  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=23.62150607
    X  ='Simple CEA'!O129   <- as written in X34  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=28.05631178
    Z  ='Simple CEA'!O147   <- as written in Z34  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=42.21806916
    AA  ='Simple CEA'!P129   <- as written in AA34  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=37.29961834
    AC  ='Simple CEA'!P147   <- as written in AC34  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=56.12704474
    AD  ='Simple CEA'!Q129   <- as written in AD34  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=28.83708206
    AF  ='Simple CEA'!Q147   <- as written in AF34  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=43.94222028
    AG  ='Simple CEA'!S129   <- as written in AG34  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=4.000575029
    AI  ='Simple CEA'!S147   <- as written in AI34  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=6.096114329
    AJ  ='Simple CEA'!AG129   <- as written in AJ34  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=5.428701021
    AL  ='Simple CEA'!AG147   <- as written in AL34  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=8.272306317
[35] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I130   <- as written in F35  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=22.3879266, AP=8.628116081
    H,AR  ='Simple CEA'!I148   <- as written in H35  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=23.26588451, AR=9.192572273
    I,AS  ='Simple CEA'!J130   <- as written in I35  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=10.98476648, AS=7.088265959
    K,AU  ='Simple CEA'!J148   <- as written in K35  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=11.61246742, AU=7.738565588
    L,O,AM  ='Simple CEA'!K130   <- as written in L35  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=20.41985987, O=18.73676159, AM=7.764640687
    N,Q,AO  ='Simple CEA'!K148   <- as written in N35  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=21.21286414, Q=19.46440281, AO=8.339799257
    R  ='Simple CEA'!M130   <- as written in R35  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=13.91127959
    T  ='Simple CEA'!M148   <- as written in T35  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=14.57372148
    U  ='Simple CEA'!N130   <- as written in U35  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=18.73676159
    W  ='Simple CEA'!N148   <- as written in W35  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=19.46440281
    X  ='Simple CEA'!O130   <- as written in X35  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=33.55356369
    Z  ='Simple CEA'!O148   <- as written in Z35  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=34.8824177
    AA  ='Simple CEA'!P130   <- as written in AA35  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=44.46124836
    AC  ='Simple CEA'!P148   <- as written in AC35  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=46.68431078
    AD  ='Simple CEA'!Q130   <- as written in AD35  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=34.99595524
    AF  ='Simple CEA'!Q148   <- as written in AF35  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=36.02524804
    AG  ='Simple CEA'!S130   <- as written in AG35  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=4.577948901
    AI  ='Simple CEA'!S148   <- as written in AI35  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=5.095456168
    AJ  ='Simple CEA'!AG130   <- as written in AJ35  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=6.327411307
    AL  ='Simple CEA'!AG148   <- as written in AL35  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=6.902630517
[37] C="Additional adjustments"
[38] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I133   <- as written in F38  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=19.75575867, AP=7.742641928
    H,AR  ='Simple CEA'!I151   <- as written in H38  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=25.83445365, AR=10.12499329
    I,AS  ='Simple CEA'!J133   <- as written in I38  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=9.814106952, AS=6.396241427
    K,AU  ='Simple CEA'!J151   <- as written in K38  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=12.83383217, AU=8.364315713
    L,O,AM  ='Simple CEA'!K133   <- as written in L38  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=17.92452279, O=16.49784279, AM=6.962231663
    N,Q,AO  ='Simple CEA'!K151   <- as written in N38  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=23.43976058, Q=21.57410211, AO=9.104456791
    R  ='Simple CEA'!M133   <- as written in R38  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=12.21958572
    T  ='Simple CEA'!M151   <- as written in T38  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=15.97945825
    U  ='Simple CEA'!N133   <- as written in U38  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=16.49784279
    W  ='Simple CEA'!N151   <- as written in W38  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=21.57410211
    X  ='Simple CEA'!O133   <- as written in X38  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=29.50093087
    Z  ='Simple CEA'!O151   <- as written in Z38  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=38.57814036
    AA  ='Simple CEA'!P133   <- as written in AA38  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=39.22853182
    AC  ='Simple CEA'!P151   <- as written in AC38  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=51.29884931
    AD  ='Simple CEA'!Q133   <- as written in AD38  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=30.45470592
    AF  ='Simple CEA'!Q151   <- as written in AF38  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=39.82538466
    AG  ='Simple CEA'!S133   <- as written in AG38  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=4.22437484
    AI  ='Simple CEA'!S151   <- as written in AI38  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=5.524182484
    AJ  ='Simple CEA'!AG133   <- as written in AJ38  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=5.731312181
    AL  ='Simple CEA'!AG151   <- as written in AL38  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=7.494792852
[39] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I134   <- as written in F39  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=21.36710306, AP=8.374157164
    H,AR  ='Simple CEA'!I152   <- as written in H39  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=23.82309191, AR=9.336703964
    I,AS  ='Simple CEA'!J134   <- as written in I39  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=10.61457766, AS=6.917939829
    K,AU  ='Simple CEA'!J152   <- as written in K39  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=11.83464406, AU=7.713105326
    L,O,AM  ='Simple CEA'!K134   <- as written in L39  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=19.38650558, O=17.84346088, AM=7.530094082
    N,Q,AO  ='Simple CEA'!K152   <- as written in N39  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=21.61483956, Q=19.8944334, AO=8.395622138
    R  ='Simple CEA'!M134   <- as written in R39  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=13.21625515
    T  ='Simple CEA'!M152   <- as written in T39  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=14.73536494
    U  ='Simple CEA'!N134   <- as written in U39  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=17.84346088
    W  ='Simple CEA'!N152   <- as written in W39  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=19.8944334
    X  ='Simple CEA'!O134   <- as written in X39  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=31.90712342
    Z  ='Simple CEA'!O152   <- as written in Z39  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=35.57460887
    AA  ='Simple CEA'!P134   <- as written in AA39  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=42.42813937
    AC  ='Simple CEA'!P152   <- as written in AC39  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=47.304937
    AD  ='Simple CEA'!Q134   <- as written in AD39  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=32.93869148
    AF  ='Simple CEA'!Q152   <- as written in AF39  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=36.72474797
    AG  ='Simple CEA'!S134   <- as written in AG39  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=4.568928689
    AI  ='Simple CEA'!S152   <- as written in AI39  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=5.094092906
    AJ  ='Simple CEA'!AG134   <- as written in AJ39  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=6.198776775
    AL  ='Simple CEA'!AG152   <- as written in AL39  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=6.911279853
[40] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,AP  ='Simple CEA'!I135   <- as written in F40  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=20.84244119, AP=8.281571228
    H,AR  ='Simple CEA'!I153   <- as written in H40  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: H=24.27351719, AR=9.528038338
    I,AS  ='Simple CEA'!J135   <- as written in I40  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: I=10.27101083, AS=6.81717132
    K,AU  ='Simple CEA'!J153   <- as written in K40  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: K=11.98859674, AU=7.842247528
    L,O,AM  ='Simple CEA'!K135   <- as written in L40  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: L=18.90891154, O=17.36519817, AM=7.416386526
    N,Q,AO  ='Simple CEA'!K153   <- as written in N40  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: N=21.99890329, Q=20.25880039, AO=8.573838532
    R  ='Simple CEA'!M135   <- as written in R40  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: R=12.8174995
    T  ='Simple CEA'!M153   <- as written in T40  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: T=14.97079871
    U  ='Simple CEA'!N135   <- as written in U40  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: U=17.36519817
    W  ='Simple CEA'!N153   <- as written in W40  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: W=20.25880039
    X  ='Simple CEA'!O135   <- as written in X40  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: X=31.18094689
    Z  ='Simple CEA'!O153   <- as written in Z40  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: Z=36.33621774
    AA  ='Simple CEA'!P135   <- as written in AA40  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AA=41.01657917
    AC  ='Simple CEA'!P153   <- as written in AC40  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AC=47.82026901
    AD  ='Simple CEA'!Q135   <- as written in AD40  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AD=32.23941759
    AF  ='Simple CEA'!Q153   <- as written in AF40  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AF=37.47684843
    AG  ='Simple CEA'!S135   <- as written in AG40  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: AG=4.454673104
    AI  ='Simple CEA'!S153   <- as written in AI40  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: AI=5.123316452
    AJ  ='Simple CEA'!AG135   <- as written in AJ40  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: AJ=6.084950028
    AL  ='Simple CEA'!AG153   <- as written in AL40  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: AL=7.022332125
[42] A="Percentage change in cost-effectiveness from sensitivity analysis"
[44] C="Under-five mortality benefits"
[45] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F27-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F45  (pattern 1 of 13 in this row)  fmt 0%
        values: F=0.2560406886, H=-0.1905515562
    I,K  =IFERROR((I27-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I45  (pattern 2 of 13 in this row)  fmt 0%
        values: I=0.2560406886, K=-0.1905515562
    L,N:O,Q  =IFERROR((L27-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L45  (pattern 3 of 13 in this row)  fmt 0%
        values: L=0.2560406886, N=-0.1905515562, O=0.1560676985, Q=-0.2549785943
    R,T  =IFERROR((R27-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R45  (pattern 4 of 13 in this row)  fmt 0%
        values: R=0.2560406886, T=-0.1905515562
    U,W  =IFERROR((U27-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U45  (pattern 5 of 13 in this row)  fmt 0%
        values: U=0.2560406886, W=-0.1905515562
    X,Z  =IFERROR((X27-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X45  (pattern 6 of 13 in this row)  fmt 0%
        values: X=0.2560406886, Z=-0.1905515562
    AA,AC  =IFERROR((AA27-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA45  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=0.2560406886, AC=-0.1905515562
    AD,AF  =IFERROR((AD27-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD45  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=0.2560406886, AF=-0.1905515562
    AG,AI  =IFERROR((AG27-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG45  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=0.2560406886, AI=-0.1905515562
    AJ,AL  =IFERROR((AJ27-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ45  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=0.2560406886, AL=-0.1905515562
    AM,AO  =IFERROR((AM27-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM45  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=0.2560406886, AO=-0.1905515562
    AP,AR  =IFERROR((AP27-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP45  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=0.2560406886, AR=-0.1905515562
    AS,AU  =IFERROR((AS27-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS45  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=0.2560406886, AU=-0.1905515562
[46] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F28-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F46  (pattern 1 of 13 in this row)  fmt 0%
        values: F=0.6050906715, H=-0.5340059341
    I,K  =IFERROR((I28-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I46  (pattern 2 of 13 in this row)  fmt 0%
        values: I=0.6638085203, K=-0.6038551142
    L,N:O,Q  =IFERROR((L28-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L46  (pattern 3 of 13 in this row)  fmt 0%
        values: L=0.6128878035, N=-0.5967780491, O=0.4165026972, Q=-0.5887572815
    R,T  =IFERROR((R28-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R46  (pattern 4 of 13 in this row)  fmt 0%
        values: R=0.6572492382, T=-0.4673127449
    U,W  =IFERROR((U28-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U46  (pattern 5 of 13 in this row)  fmt 0%
        values: U=0.5389972624, W=-0.5531943432
    X,Z  =IFERROR((X28-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X46  (pattern 6 of 13 in this row)  fmt 0%
        values: X=0.493209716, Z=-0.4599028687
    AA,AC  =IFERROR((AA28-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA46  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=0.4790573194, AC=-0.4199775218
    AD,AF  =IFERROR((AD28-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD46  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=0.6068860724, AF=-0.494978663
    AG,AI  =IFERROR((AG28-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG46  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=1.151674932, AI=-0.804393188
    AJ,AL  =IFERROR((AJ28-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ46  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=0.7866740928, AL=-0.7022209845
    AM,AO  =IFERROR((AM28-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM46  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=0.9009414071, AO=-0.5071633389
    AP,AR  =IFERROR((AP28-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP46  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=0.7098149186, AR=-0.5976906074
    AS,AU  =IFERROR((AS28-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS46  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=0.9855813025, AU=-0.7518023372
[47] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F29-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F47  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.3964054965, H=0.2901629144
    I,K  =IFERROR((I29-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I47  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.4072854408, K=0.2834885125
    L,N:O,Q  =IFERROR((L29-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L47  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.4163010699, N=0.1746397824, O=-0.4438378991, Q=0.1764967519
    R,T  =IFERROR((R29-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R47  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.4685798329, T=0.241487965
    U,W  =IFERROR((U29-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U47  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.395742802, W=0.2782363803
    X,Z  =IFERROR((X29-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X47  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.4781458316, Z=0.1769088764
    AA,AC  =IFERROR((AA29-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA47  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.3961851343, AC=0.2809082346
    AD,AF  =IFERROR((AD29-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD47  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.3979891659, AF=0.2076482394
    AG,AI  =IFERROR((AG29-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG47  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.4658226645, AI=0.280626014
    AJ,AL  =IFERROR((AJ29-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ47  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.4713318869, AL=0.261160077
    AM,AO  =IFERROR((AM29-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM47  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.4374062443, AO=0.3005414093
    AP,AR  =IFERROR((AP29-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP47  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.4702585071, AR=0.1957650295
    AS,AU  =IFERROR((AS29-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS47  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.5224214911, AU=0.15268949
[48] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F30-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F48  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.2827836251, H=0.2834398287
    I,K  =IFERROR((I30-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I48  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.2966755487, K=0.254578751
    L,N:O,Q  =IFERROR((L30-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L48  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.2790246906, N=0.2617067914, O=-0.3403360301, Q=0.167097793
    R,T  =IFERROR((R30-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R48  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.2919498781, T=0.2630083256
    U,W  =IFERROR((U30-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U48  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.2832904266, W=0.2680246299
    X,Z  =IFERROR((X30-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X48  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.289384858, Z=0.2572421743
    AA,AC  =IFERROR((AA30-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA48  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.2885452309, AC=0.2731295868
    AD,AF  =IFERROR((AD30-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD48  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.2855134738, AF=0.2640915463
    AG,AI  =IFERROR((AG30-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG48  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.2912971395, AI=0.2641726701
    AJ,AL  =IFERROR((AJ30-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ48  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.2920894772, AL=0.2667872513
    AM,AO  =IFERROR((AM30-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM48  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.2982960666, AO=0.2516880975
    AP,AR  =IFERROR((AP30-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP48  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.306552027, AR=0.2520588401
    AS,AU  =IFERROR((AS30-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS48  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.3015103299, AU=0.2357894163
[50] C="Adjustments for other benefits"
[51] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F33-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F51  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.1057200878, H=0.1051949858
    I,K  =IFERROR((I33-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I51  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.1049904476, K=0.1336787664
    L,N:O,Q  =IFERROR((L33-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L51  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.1029982591, N=0.1362022051, O=-0.1832667145, Q=0.06098996908
    R,T  =IFERROR((R33-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R51  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.09885243865, T=0.1414535777
    U,W  =IFERROR((U33-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U51  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.1126382653, W=0.1527409451
    X,Z  =IFERROR((X33-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X51  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.1095920518, Z=0.1483766061
    AA,AC  =IFERROR((AA33-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA51  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.1100178292, AC=0.1478274726
    AD,AF  =IFERROR((AD33-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD51  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.1029875711, AF=0.1362157433
    AG,AI  =IFERROR((AG33-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG51  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.09806610846, AI=0.1338597494
    AJ,AL  =IFERROR((AJ33-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ51  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.1036950231, AL=0.1353196374
    AM,AO  =IFERROR((AM33-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM51  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.1330290712, AO=0.1318787126
    AP,AR  =IFERROR((AP33-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP51  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.1019210338, AR=0.1375666905
    AS,AU  =IFERROR((AS33-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS51  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.1336840895, AU=0.1334974531
[52] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F34-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F52  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.1790822048, H=0.2509223546
    I,K  =IFERROR((I34-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I52  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.1804581508, K=0.248825675
    L,N:O,Q  =IFERROR((L34-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L52  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.1805413457, N=0.2330901656, O=-0.2425105899, Q=0.1398412075
    R,T  =IFERROR((R34-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R52  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.1821024334, T=0.2463201015
    U,W  =IFERROR((U34-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U52  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.1770053592, W=0.2384109832
    X,Z  =IFERROR((X34-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X52  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.177417945, Z=0.23779014
    AA,AC  =IFERROR((AA34-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA52  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.177593176, AC=0.237526459
    AD,AF  =IFERROR((AD34-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD52  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.1810049538, AF=0.2479924513
    AG,AI  =IFERROR((AG34-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG52  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.1808860088, AI=0.2481737009
    AJ,AL  =IFERROR((AJ34-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ52  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.1807315493, AL=0.2484090678
    AM,AO  =IFERROR((AM34-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM52  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.1800051285, AO=0.2299923072
    AP,AR  =IFERROR((AP34-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP52  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.1805475501, AR=0.2486894475
    AS,AU  =IFERROR((AS34-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS52  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.1816038459, AU=0.2118558436
[53] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F35-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F53  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.01982294068, H=0.01861537538
    I,K  =IFERROR((I35-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I53  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.03189065085, K=0.02342988338
    L,N:O,Q  =IFERROR((L35-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L53  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.01465225511, N=0.02361367673, O=-0.09586912487, Q=-0.06075724622
    R,T  =IFERROR((R35-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R53  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.01532033611, T=0.03156917169
    U,W  =IFERROR((U35-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U53  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.01768281525, W=0.02046542493
    X,Z  =IFERROR((X35-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X53  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.01624420241, Z=0.02271642323
    AA,AC  =IFERROR((AA35-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA53  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.01968878811, AC=0.02932677248
    AD,AF  =IFERROR((AD35-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD53  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.006088274922, AF=0.02314442287
    AG,AI  =IFERROR((AG35-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG53  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.06266924912, AI=0.04328987923
    AJ,AL  =IFERROR((AJ35-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ53  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.04510334261, AL=0.04170544443
    AM,AO  =IFERROR((AM35-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM53  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.03537777248, AO=0.03607572585
    AP,AR  =IFERROR((AP35-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP53  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.036146173, AR=0.02690968484
    AS,AU  =IFERROR((AS35-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS53  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.04148364365, AU=0.04645363675
[55] C="Additional adjustments"
[56] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F38-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F56  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.1350632069, H=0.131071191
    I,K  =IFERROR((I38-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I56  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.1350632069, K=0.131071191
    L,N:O,Q  =IFERROR((L38-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L56  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.1350632069, N=0.131071191, O=-0.2039067708, Q=0.04104499197
    R,T  =IFERROR((R38-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R56  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.1350632069, T=0.131071191
    U,W  =IFERROR((U38-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U56  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.1350632069, W=0.131071191
    X,Z  =IFERROR((X38-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X56  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.1350632069, Z=0.131071191
    AA,AC  =IFERROR((AA38-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA56  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.1350632069, AC=0.131071191
    AD,AF  =IFERROR((AD38-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD56  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.1350632069, AF=0.131071191
    AG,AI  =IFERROR((AG38-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG56  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.1350632069, AI=0.131071191
    AJ,AL  =IFERROR((AJ38-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ56  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.1350632069, AL=0.131071191
    AM,AO  =IFERROR((AM38-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM56  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.1350632069, AO=0.131071191
    AP,AR  =IFERROR((AP38-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP56  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.1350632069, AR=0.131071191
    AS,AU  =IFERROR((AS38-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS56  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.1350632069, AU=0.131071191
[57] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F39-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F57  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.06451612903, H=0.04301075269
    I,K  =IFERROR((I39-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I57  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.06451612903, K=0.04301075269
    L,N:O,Q  =IFERROR((L39-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L57  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.06451612903, N=0.04301075269, O=-0.1389747995, Q=-0.04000638568
    R,T  =IFERROR((R39-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R57  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.06451612903, T=0.04301075269
    U,W  =IFERROR((U39-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U57  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.06451612903, W=0.04301075269
    X,Z  =IFERROR((X39-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X57  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.06451612903, Z=0.04301075269
    AA,AC  =IFERROR((AA39-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA57  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.06451612903, AC=0.04301075269
    AD,AF  =IFERROR((AD39-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD57  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.06451612903, AF=0.04301075269
    AG,AI  =IFERROR((AG39-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG57  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.06451612903, AI=0.04301075269
    AJ,AL  =IFERROR((AJ39-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ57  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.06451612903, AL=0.04301075269
    AM,AO  =IFERROR((AM39-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM57  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.06451612903, AO=0.04301075269
    AP,AR  =IFERROR((AP39-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP57  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.06451612903, AR=0.04301075269
    AS,AU  =IFERROR((AS39-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS57  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.06451612903, AU=0.04301075269
[58] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H  =IFERROR((F40-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F58  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.08748661368, H=0.06273104782
    I,K  =IFERROR((I40-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I58  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.09479535834, K=0.05657890894
    L,N:O,Q  =IFERROR((L40-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L58  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.08756213522, N=0.06154351103, O=-0.1620530718, Q=-0.02242408133
    R,T  =IFERROR((R40-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R58  (pattern 4 of 13 in this row)  fmt 0%
        values: R=-0.09274118044, T=0.05967541985
    U,W  =IFERROR((U40-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U58  (pattern 5 of 13 in this row)  fmt 0%
        values: U=-0.0895901355, W=0.06211351777
    X,Z  =IFERROR((X40-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X58  (pattern 6 of 13 in this row)  fmt 0%
        values: X=-0.08580687397, Z=0.06534033759
    AA,AC  =IFERROR((AA40-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA58  (pattern 7 of 13 in this row)  fmt 0%
        values: AA=-0.09563914831, AC=0.0543731361
    AD,AF  =IFERROR((AD40-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD58  (pattern 8 of 13 in this row)  fmt 0%
        values: AD=-0.08437603913, AF=0.0643709773
    AG,AI  =IFERROR((AG40-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG58  (pattern 9 of 13 in this row)  fmt 0%
        values: AG=-0.08790985314, AI=0.04899424645
    AJ,AL  =IFERROR((AJ40-'Simple CEA'!$AG$41)/'Simple CEA'!$AG$41,"-")   <- as written in AJ58  (pattern 10 of 13 in this row)  fmt 0%
        values: AJ=-0.08169420947, AL=0.05977012518
    AM,AO  =IFERROR((AM40-'Simple CEA'!$AL$41)/'Simple CEA'!$AL$41,"-")   <- as written in AM58  (pattern 11 of 13 in this row)  fmt 0%
        values: AM=-0.07864232498, AO=0.06515105536
    AP,AR  =IFERROR((AP40-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP58  (pattern 12 of 13 in this row)  fmt 0%
        values: AP=-0.07485897879, AR=0.06438487032
    AS,AU  =IFERROR((AS40-'Simple CEA'!$AT$41)/'Simple CEA'!$AT$41,"-")   <- as written in AS58  (pattern 13 of 13 in this row)  fmt 0%
        values: AS=-0.07814263006, AU=0.06047410882
[60] A="Uncertainty level about each input"
[62] C="Under-five mortality benefits"
[63] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =IFERROR((F9-G9)/G9,"-")   <- as written in F63  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.2038474477, I=-0.2038474477, L=-0.2038474477, O=-0.2038474477, R=-0.2038474477, U=-0.2038474477, X=-0.2038474477, AA=-0.2038474477, AD=-0.2038474477, AG=-0.2038474477, AJ=-0.2038474477, AM=-0.2038474477, AP=-0.2038474477, AS=-0.2038474477
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =IFERROR((H9-G9)/G9,"-")   <- as written in H63  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2354091328, K=0.2354091328, N=0.2354091328, Q=0.2354091328, T=0.2354091328, W=0.2354091328, Z=0.2354091328, AC=0.2354091328, AF=0.2354091328, AI=0.2354091328, AL=0.2354091328, AO=0.2354091328, AR=0.2354091328, AU=0.2354091328
[64] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =IFERROR((F10-G10)/G10,"-")   <- as written in F64  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.1448378189, I=-0.09588593499, L=-0.1071413647, O=-0.1356708191, R=-0.1336212659, U=-0.1359556742, X=-0.2265503962, AA=-0.2521205175, AD=-0.1689971192, AG=-0.0620491737, AJ=-0.0881332047, AM=-0.1491495518, AP=-0.0783656105, AS=-0.08637961409
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =IFERROR((H10-G10)/G10,"-")   <- as written in H64  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1278225866, K=0.08722577438, N=0.1043251542, Q=0.09241604812, T=0.09500645557, W=0.1395367196, Z=0.2112512664, AC=0.2210277265, AF=0.1378347138, AI=0.04333855959, AL=0.07867169688, AO=0.08396016, AR=0.06598676376, AU=0.06589045023
[65] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =IFERROR((F11-G11)/G11,"-")   <- as written in F65  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.3964054965, I=-0.4072854408, L=-0.4163010699, O=-0.4713318869, R=-0.4685798329, U=-0.395742802, X=-0.4781458316, AA=-0.3961851343, AD=-0.3979891659, AG=-0.4658226645, AJ=-0.4713318869, AM=-0.4374062443, AP=-0.4702585071, AS=-0.5224214911
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =IFERROR((H11-G11)/G11,"-")   <- as written in H65  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2901629144, K=0.2834885125, N=0.1746397824, Q=0.261160077, T=0.241487965, W=0.2782363803, Z=0.1769088764, AC=0.2809082346, AF=0.2076482394, AI=0.280626014, AL=0.261160077, AO=0.3005414093, AR=0.1957650295, AU=0.15268949
[66] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =IFERROR((F12-G12)/G12,"-")   <- as written in F66  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.2827836251, I=-0.2966755487, L=-0.2790246906, O=-0.2920894772, R=-0.2919498781, U=-0.2832904266, X=-0.289384858, AA=-0.2885452309, AD=-0.2855134738, AG=-0.2912971395, AJ=-0.2920894772, AM=-0.2982960666, AP=-0.306552027, AS=-0.3015103299
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =IFERROR((H12-G12)/G12,"-")   <- as written in H66  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2834398287, K=0.254578751, N=0.2617067914, Q=0.2667872513, T=0.2630083256, W=0.2680246299, Z=0.2572421743, AC=0.2731295868, AF=0.2640915463, AI=0.2641726701, AL=0.2667872513, AO=0.2516880975, AR=0.2520588401, AU=0.2357894163
[67]
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =IFERROR((F13-G13)/G13,"-")   <- as written in F67  (pattern 1 of 2 in this row)
        values: F=-, I=-, L=-, O=-, R=-, U=-, X=-, AA=-, AD=-, AG=-, AJ=-, AM=-, AP=-, AS=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =IFERROR((H13-G13)/G13,"-")   <- as written in H67  (pattern 2 of 2 in this row)
        values: H=-, K=-, N=-, Q=-, T=-, W=-, Z=-, AC=-, AF=-, AI=-, AL=-, AO=-, AR=-, AU=-
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  EMPTY (no value, no formula)
[68] C="Adjustments for other benefits"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =IFERROR((F14-G14)/G14,"-")   <- as written in F68  (pattern 1 of 2 in this row)
        values: F=-, I=-, L=-, O=-, R=-, U=-, X=-, AA=-, AD=-, AG=-, AJ=-, AM=-, AP=-, AS=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =IFERROR((H14-G14)/G14,"-")   <- as written in H68  (pattern 2 of 2 in this row)
        values: H=-, K=-, N=-, Q=-, T=-, W=-, Z=-, AC=-, AF=-, AI=-, AL=-, AO=-, AR=-, AU=-
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  EMPTY (no value, no formula)
[69] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =IFERROR((F15-G15)/G15,"-")   <- as written in F69  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.6762203337, I=-0.7112694471, L=-0.7068588408, O=-0.7084144435, R=-0.6973017138, U=-0.6598997405, X=-0.6529436813, AA=-0.6539301011, AD=-0.7068348681, AG=-0.6954286498, AJ=-0.7084144435, AM=-0.6744215523, AP=-0.7044257323, AS=-0.7022736832
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =IFERROR((H15-G15)/G15,"-")   <- as written in H69  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.6728616091, K=0.905621649, N=0.9347316507, Q=0.9244646727, T=0.9978086886, W=0.8948443031, Z=0.884020016, AC=0.8786651655, AF=0.9348898706, AI=0.9492566415, AL=0.9244646727, AO=0.6685895443, AR=0.9507901666, AU=0.7012932387
[70] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =IFERROR((F16-G16)/G16,"-")   <- as written in F70  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.8208246258, I=-0.822192913, L=-0.8222751212, O=-0.8224628463, R=-0.8238067661, U=-0.8187279271, X=-0.819147505, AA=-0.8193252455, AD=-0.8227321465, AG=-0.8226150655, AJ=-0.8224628463, AM=-0.8509134988, AP=-0.8222812496, AS=-0.8522776262
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =IFERROR((H16-G16)/G16,"-")   <- as written in H70  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1.15010449, K=1.133685044, N=1.061608594, Q=1.130445845, T=1.114318807, W=1.102756046, Z=1.097888942, AC=1.095827153, AF=1.127214242, AI=1.128619215, AL=1.130445845, AO=1.087211017, AR=1.132625004, AU=0.9942520468
[71] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =IFERROR((F17-G17)/G17,"-")   <- as written in F71  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.5077324564, I=-0.4089011755, L=-0.337985679, O=-0.4546230651, R=-0.2462686795, U=-0.3819677931, X=-0.6251530978, AA=-1, AD=-0.2380395193, AG=-0.3388813229, AJ=-0.3419196, AM=-0.3311555897, AP=-0.3643692845, AS=-0.3438995933
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =IFERROR((H17-G17)/G17,"-")   <- as written in H71  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.4768026309, K=0.3004174139, N=0.5447000823, Q=0.3089046438, T=0.507462641, W=0.4420751495, Z=0.874234511, AC=1.489516384, AF=0.9049012019, AI=0.2340881972, AL=0.3161607999, AO=0.3376888206, AR=0.2712614309, AU=0.3851008585
[72]
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =IFERROR((F18-G18)/G18,"-")   <- as written in F72  (pattern 1 of 2 in this row)
        values: F=-, I=-, L=-, O=-, R=-, U=-, X=-, AA=-, AD=-, AG=-, AJ=-, AM=-, AP=-, AS=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =IFERROR((H18-G18)/G18,"-")   <- as written in H72  (pattern 2 of 2 in this row)
        values: H=-, K=-, N=-, Q=-, T=-, W=-, Z=-, AC=-, AF=-, AI=-, AL=-, AO=-, AR=-, AU=-
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  EMPTY (no value, no formula)
[73] C="Additional adjustments"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =IFERROR((F19-G19)/G19,"-")   <- as written in F73  (pattern 1 of 2 in this row)
        values: F=-, I=-, L=-, O=-, R=-, U=-, X=-, AA=-, AD=-, AG=-, AJ=-, AM=-, AP=-, AS=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =IFERROR((H19-G19)/G19,"-")   <- as written in H73  (pattern 2 of 2 in this row)
        values: H=-, K=-, N=-, Q=-, T=-, W=-, Z=-, AC=-, AF=-, AI=-, AL=-, AO=-, AR=-, AU=-
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ,AT  EMPTY (no value, no formula)
[74] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =IFERROR((F20-G20)/G20,"-")   <- as written in F74  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.4035785288, I=-0.4035785288, L=-0.4035785288, O=-0.4035785288, R=-0.4035785288, U=-0.4035785288, X=-0.4035785288, AA=-0.4035785288, AD=-0.4035785288, AG=-0.4035785288, AJ=-0.4035785288, AM=-0.4035785288, AP=-0.4035785288, AS=-0.4035785288
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =IFERROR((H20-G20)/G20,"-")   <- as written in H74  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.3916500994, K=0.3916500994, N=0.3916500994, Q=0.3916500994, T=0.3916500994, W=0.3916500994, Z=0.3916500994, AC=0.3916500994, AF=0.3916500994, AI=0.3916500994, AL=0.3916500994, AO=0.3916500994, AR=0.3916500994, AU=0.3916500994
[75] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =IFERROR((F21-G21)/G21,"-")   <- as written in F75  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.8571428571, I=0.8571428571, L=0.8571428571, O=0.8571428571, R=0.8571428571, U=0.8571428571, X=0.8571428571, AA=0.8571428571, AD=0.8571428571, AG=0.8571428571, AJ=0.8571428571, AM=0.8571428571, AP=0.8571428571, AS=0.8571428571
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =IFERROR((H21-G21)/G21,"-")   <- as written in H75  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.5714285714, K=-0.5714285714, N=-0.5714285714, Q=-0.5714285714, T=-0.5714285714, W=-0.5714285714, Z=-0.5714285714, AC=-0.5714285714, AF=-0.5714285714, AI=-0.5714285714, AL=-0.5714285714, AO=-0.5714285714, AR=-0.5714285714, AU=-0.5714285714
[76] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS  =IFERROR((F22-G22)/G22,"-")   <- as written in F76  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.8029840726, I=0.9189549798, L=0.8151216277, O=0.9381248788, R=0.8702140668, U=0.8235025901, X=0.7671796479, AA=0.8533863162, AD=0.7660848286, AG=1.056351436, AJ=0.8587078513, AM=0.7778713289, AP=0.7546585056, AS=0.8214446738
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU  =IFERROR((H22-G22)/G22,"-")   <- as written in H76  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.5757684535, K=-0.5484811812, N=-0.5729125582, Q=-0.5439706167, T=-0.5599496313, W=-0.570940567, Z=-0.584193024, AC=-0.4851704677, AF=-0.5844506286, AI=-0.5887297128, AL=-0.6282584297, AO=-0.6444257342, AR=-0.6490682989, AU=-0.6357110652
[78] A="Ratio of difference in cost-effectiveness value to difference in input value"
[80] C="Under-five mortality benefits"
[81] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F45)/ABS(F63),"-")   <- as written in F81  fmt #,##0.0
        values: F=1.256040689, H=0.8094484438, I=1.256040689, K=0.8094484438, L=1.256040689, N=0.8094484438, O=0.7656102653, Q=1.083129576, R=1.256040689, T=0.8094484438, U=1.256040689, W=0.8094484438, X=1.256040689, Z=0.8094484438, AA=1.256040689, AC=0.8094484438, AD=1.256040689, AF=0.8094484438, AG=1.256040689, AI=0.8094484438, AJ=1.256040689, AL=0.8094484438, AM=1.256040689, AO=0.8094484438, AP=1.256040689, AR=0.8094484438, AS=1.256040689, AU=0.8094484438
[82] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F46)/ABS(F64),"-")   <- as written in F82  fmt #,##0.0
        values: F=4.177711843, H=4.177711843, I=6.922897716, K=6.922897716, L=5.720365848, N=5.720365848, O=3.069950488, Q=6.370725577, R=4.918747279, T=4.918747279, U=3.964507298, W=3.964507298, X=2.177041949, Z=2.177041949, AA=1.900112391, AC=1.900112391, AD=3.591103064, AF=3.591103064, AG=18.5606812, AI=18.5606812, AJ=8.925967182, AL=8.925967182, AM=6.04052373, AO=6.04052373, AP=9.057734815, AR=9.057734815, AS=11.40988314, AU=11.40988314
[83] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F47)/ABS(F65),"-")   <- as written in F83  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=0.9416674565, Q=0.6758182717, R=1, T=1, U=1, W=1, X=1, Z=1, AA=1, AC=1, AD=1, AF=1, AG=1, AI=1, AJ=1, AL=1, AM=1, AO=1, AP=1, AR=1, AS=1, AU=1
[84] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F48)/ABS(F66),"-")   <- as written in F84  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=1.165177306, Q=0.6263335003, R=1, T=1, U=1, W=1, X=1, Z=1, AA=1, AC=1, AD=1, AF=1, AG=1, AI=1, AJ=1, AL=1, AM=1, AO=1, AP=1, AR=1, AS=1, AU=1
[86] C="Adjustments for other benefits"
[87] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F51)/ABS(F69),"-")   <- as written in F87  fmt #,##0.0
        values: F=0.1563397055, H=0.1563397055, I=0.1476099501, K=0.1476099501, L=0.1457126278, N=0.1457126278, O=0.2586998559, Q=0.06597328257, R=0.1417642273, T=0.1417642273, U=0.1706899676, W=0.1706899676, X=0.1678430391, Z=0.1678430391, AA=0.1682409619, AC=0.1682409619, AD=0.1457024486, AF=0.1457024486, AG=0.1410153414, AI=0.1410153414, AJ=0.1463762125, AL=0.1463762125, AM=0.19724914, AO=0.19724914, AP=0.1446866989, AR=0.1446866989, AS=0.1903589621, AU=0.1903589621
[88] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F52)/ABS(F70),"-")   <- as written in F88  fmt #,##0.0
        values: F=0.2181735284, H=0.2181735284, I=0.2194839531, K=0.2194839531, L=0.2195631863, N=0.2195631863, O=0.2948590213, Q=0.123704473, R=0.2210499366, T=0.2210499366, U=0.2161955802, W=0.2161955802, X=0.216588519, Z=0.216588519, AA=0.2167554057, AC=0.2167554057, AD=0.2200047179, AF=0.2200047179, AG=0.219891437, AI=0.219891437, AJ=0.2197443326, AL=0.2197443326, AM=0.2115433928, AO=0.2115433928, AP=0.2195690953, AR=0.2195690953, AS=0.213080621, AU=0.213080621
[89] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F53)/ABS(F71),"-")   <- as written in F89  fmt #,##0.0
        values: F=0.0390420987, H=0.0390420987, I=0.07799109605, K=0.07799109605, L=0.04335170399, N=0.04335170399, O=0.2108760691, Q=0.1966860889, R=0.06220984392, T=0.06220984392, U=0.04629399539, W=0.04629399539, X=0.02598435883, Z=0.02598435883, AA=0.01968878811, AC=0.01968878811, AD=0.02557674012, AF=0.02557674012, AG=0.1849297818, AI=0.1849297818, AJ=0.1319121296, AL=0.1319121296, AM=0.1068312708, AO=0.1068312708, AP=0.09920203084, AR=0.09920203084, AS=0.120627196, AU=0.120627196
[91] C="Additional adjustments"
[92] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F56)/ABS(F74),"-")   <- as written in F92  fmt #,##0.0
        values: F=0.3346640053, H=0.3346640053, I=0.3346640053, K=0.3346640053, L=0.3346640053, N=0.3346640053, O=0.5052468263, Q=0.1048001572, R=0.3346640053, T=0.3346640053, U=0.3346640053, W=0.3346640053, X=0.3346640053, Z=0.3346640053, AA=0.3346640053, AC=0.3346640053, AD=0.3346640053, AF=0.3346640053, AG=0.3346640053, AI=0.3346640053, AJ=0.3346640053, AL=0.3346640053, AM=0.3346640053, AO=0.3346640053, AP=0.3346640053, AR=0.3346640053, AS=0.3346640053, AU=0.3346640053
[93] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F57)/ABS(F75),"-")   <- as written in F93  fmt #,##0.0
        values: F=0.0752688172, H=0.0752688172, I=0.0752688172, K=0.0752688172, L=0.0752688172, N=0.0752688172, O=0.1621372661, Q=0.07001117493, R=0.0752688172, T=0.0752688172, U=0.0752688172, W=0.0752688172, X=0.0752688172, Z=0.0752688172, AA=0.0752688172, AC=0.0752688172, AD=0.0752688172, AF=0.0752688172, AG=0.0752688172, AI=0.0752688172, AJ=0.0752688172, AL=0.0752688172, AM=0.0752688172, AO=0.0752688172, AP=0.0752688172, AR=0.0752688172, AS=0.0752688172, AU=0.0752688172
[94] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU  =IFERROR(ABS(F58)/ABS(F76),"-")   <- as written in F94  fmt #,##0.0
        values: F=0.1089518667, H=0.1089518667, I=0.1031556066, K=0.1031556066, L=0.1074221714, N=0.1074221714, O=0.1727414712, Q=0.04122296433, R=0.1065728353, T=0.1065728353, U=0.1087915649, W=0.1087915649, X=0.1118471719, Z=0.1118471719, AA=0.1120701686, AC=0.1120701686, AD=0.11013929, AF=0.11013929, AG=0.08322027135, AI=0.08322027135, AJ=0.09513620884, AL=0.09513620884, AM=0.1010994004, AO=0.1010994004, AP=0.09919583259, AR=0.09919583259, AS=0.09512829354, AU=0.09512829354
```
