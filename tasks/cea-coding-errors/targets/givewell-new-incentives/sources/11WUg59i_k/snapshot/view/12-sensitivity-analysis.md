# Sensitivity analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="New Incentives – current states of operation" | AG="New Incentives – prospective states"
[2] F="Nigeria" | I="Nigeria" | L="Nigeria" | O="Nigeria" | R="Nigeria" | U="Nigeria" | X="Nigeria" | AA="Nigeria" | AD="Nigeria" | AG="Nigeria" | AJ="Nigeria" | AM="Nigeria" | AP="Nigeria"
[3] A="Simple CEA" | F="Bauchi" | I="Gombe" | L="Jigawa" | O="Kaduna" | R="Kano" | U="Katsina" | X="Kebbi" | AA="Sokoto" | AD="Zamfara" | AG="Adamawa" | AJ="Niger" | AM="Taraba" | AP="Yobe"
[4] F="25th" | G="Best guess" | H="75th" | I="25th" | J="Best guess" | K="75th" | L="25th" | M="Best guess" | N="75th" | O="25th" | P="Best guess" | Q="75th" | R="25th" | S="Best guess" | T="75th" | U="25th" | V="Best guess" | W="75th" | X="25th" | Y="Best guess" | Z="75th" | AA="25th" | AB="Best guess" | AC="75th" | AD="25th" | AE="Best guess" | AF="75th" | AG="25th" | AH="Best guess" | AI="75th" | AJ="25th" | AK="Best guess" | AL="75th" | AM="25th" | AN="Best guess" | AO="75th" | AP="25th" | AQ="Best guess" | AR="75th"
[6] A="GiveWell's 25th and 75th percentile values for key inputs"
[8] C="Under-five mortality benefits"
[9] E="Cost per child reached"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  entered values: F=16.5, H=26, I=16.5, K=26, L=16.5, N=26, O=16.5, Q=26, R=16.5, T=26, U=16.5, W=26, X=16.5, Z=26, AA=16.5, AC=26, AD=16.5, AF=26, AG=16.5, AI=26, AJ=16.5, AL=26, AM=16.5, AO=26, AP=16.5, AR=26  fmt "$"#,##0.00
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ  ='Simple CEA'!$H$10   <- as written in G9  fmt "$"#,##0.00
        values: G=21.27455, J=21.27455, M=21.27455, P=21.27455, S=21.27455, V=21.27455, Y=21.27455, AB=21.27455, AE=21.27455, AH=21.27455, AK=21.27455, AN=21.27455, AQ=21.27455
[10] E="Proportion of reached children who would be vaccinated in the absence of the program"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  entered values: F=0.62, H=0.87, I=0.76, K=0.94, L=0.71, N=0.91, O=0.81, Q=0.96, R=0.69, T=0.9, U=0.59, W=0.85, X=0.44, Z=0.78, AA=0.31, AC=0.73, AD=0.55, AF=0.83, AG=0.89, AI=0.99, AJ=0.71, AL=0.91, AM=0.81, AO=0.96, AP=0.82, AR=0.97  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AT$39,MATCH($E10,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AT$2,0)),INDEX('Simple CEA'!$H$7:$AT$39,MATCH($E10,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AT$3,0)))   <- as written in G10  fmt 0%
        values: G=0.742839458, J=0.8423463699, M=0.7978559561, P=0.878932448, S=0.7853784959, V=0.713116576, Y=0.5977437181, AB=0.5024244507, AE=0.681979258, AH=0.9394589735, AK=0.8001622205, AN=0.8784412605, AQ=0.8904777931
[11] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  entered values: F=0.0371, H=0.0793, I=0.0272, K=0.0589, L=0.0403, N=0.0811, O=0.0166, Q=0.0396, R=0.0235, T=0.0549, U=0.0286, W=0.0605, X=0.0286, Z=0.0645, AA=0.0412, AC=0.0874, AD=0.0498, AF=0.0999, AG=0.0229, AI=0.0549, AJ=0.0154, AL=0.0356, AM=0.0241, AO=0.0544, AP=0.0191, AR=0.0461  fmt 0.00%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AT$39,MATCH($E11,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AT$2,0)),INDEX('Simple CEA'!$H$7:$AT$39,MATCH($E11,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AT$3,0)))   <- as written in G11  fmt 0.00%
        values: G=0.06054672743, J=0.04511526194, M=0.06133996053, P=0.02916813329, S=0.04180462245, V=0.04439009848, Y=0.04917387969, AB=0.06646582697, AE=0.07748245322, AH=0.04147298771, AK=0.02594518189, AN=0.04154140477, AQ=0.03346554251
[12] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  entered values: F=0.38, H=0.68, I=0.37, K=0.66, L=0.4, N=0.7, O=0.38, Q=0.68, R=0.37, T=0.66, U=0.39, W=0.69, X=0.39, Z=0.69, AA=0.38, AC=0.68, AD=0.39, AF=0.69, AG=0.37, AI=0.66, AJ=0.37, AL=0.66, AM=0.36, AO=0.65, AP=0.39, AR=0.69  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AT$39,MATCH($E12,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AT$2,0)),INDEX('Simple CEA'!$H$7:$AT$39,MATCH($E12,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AT$3,0)))   <- as written in G12  fmt 0%
        values: G=0.5287084837, J=0.5247627397, M=0.5454354393, P=0.5307904056, S=0.5176692163, V=0.5381405824, Y=0.538858141, AB=0.531109417, AE=0.5387587382, AH=0.5192446133, AK=0.5222842187, AN=0.5114832602, AQ=0.5424146878
[14] C="Adjustments for other benefits"
[15] E="Adjustment to account for mortalities averted after age 5"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  entered values: F=0.1, H=0.44, I=0.08, K=0.4, L=0.11, N=0.47, O=0.09, Q=0.41, R=0.08, T=0.38, U=0.13, W=0.52, X=0.13, Z=0.53, AA=0.12, AC=0.49, AD=0.09, AF=0.42, AG=0.07, AI=0.37, AJ=0.15, AL=0.57, AM=0.09, AO=0.41, AP=0.19, AR=0.65  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AT$39,MATCH($E15,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AT$2,0)),INDEX('Simple CEA'!$H$7:$AT$39,MATCH($E15,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AT$3,0)))   <- as written in G15  fmt 0%
        values: G=0.293301004, J=0.2595881992, M=0.3063399285, P=0.2680135127, S=0.2547956114, V=0.3491284534, Y=0.3564076893, AB=0.3294559618, AE=0.2830226022, AH=0.2433719871, AK=0.3922732005, AN=0.2687365316, AQ=0.4504581992
[16] E="Adjustment to account for developmental benefits (long-term income increases)"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  entered values: F=0.05, H=0.6, I=0.05, K=0.6, L=0.05, N=0.58, O=0.05, Q=0.6, R=0.05, T=0.6, U=0.05, W=0.58, X=0.05, Z=0.58, AA=0.05, AC=0.58, AD=0.05, AF=0.6, AG=0.05, AI=0.6, AJ=0.04, AL=0.56, AM=0.05, AO=0.6, AP=0.04, AR=0.54  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AT$39,MATCH($E16,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AT$2,0)),INDEX('Simple CEA'!$H$7:$AT$39,MATCH($E16,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AT$3,0)))   <- as written in G16  fmt 0%
        values: G=0.2559366722, J=0.2621242633, M=0.2535306558, P=0.2611903988, S=0.2642293825, V=0.247381241, Y=0.2464007895, AB=0.2505782577, AE=0.2581354983, AH=0.2643506979, AK=0.2407988113, AN=0.260408582, AQ=0.2332480744
[17] E="Adjustment to account for consumption benefits"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  entered values: F=0.02, H=0.05, I=0.04, K=0.08, L=0.02, N=0.05, O=0.08, Q=0.16, R=0.03, T=0.07, U=0.02, W=0.05, X=0.01, Z=0.03, AA=0, AC=0.02, AD=0.01, AF=0.03, AG=0.12, AI=0.22, AJ=0.05, AL=0.11, AM=0.06, AO=0.12, AP=0.07, AR=0.13  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AT$39,MATCH($E17,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AT$2,0)),INDEX('Simple CEA'!$H$7:$AT$39,MATCH($E17,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AT$3,0)))   <- as written in G17  fmt 0%
        values: G=0.02681981767, J=0.06043844961, M=0.03238139158, P=0.1196383637, S=0.04867273078, V=0.03109529236, Y=0.019900993, AB=0.0122802777, AE=0.01673476444, AH=0.1749760987, AK=0.07665975244, AN=0.08682661605, AQ=0.1008433589
[19] C="Additional adjustments"
[20] E="Adjustment for additional program benefits and downsides"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  entered values: F=0.14, H=0.5, I=0.14, K=0.5, L=0.14, N=0.5, O=0.14, Q=0.5, R=0.14, T=0.5, U=0.14, W=0.5, X=0.14, Z=0.5, AA=0.14, AC=0.5, AD=0.14, AF=0.5, AG=0.14, AI=0.5, AJ=0.14, AL=0.5, AM=0.14, AO=0.5, AP=0.14, AR=0.5  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ  ='Simple CEA'!$H$35   <- as written in G20  fmt 0%
        values: G=0.328, J=0.328, M=0.328, P=0.328, S=0.328, V=0.328, Y=0.328, AB=0.328, AE=0.328, AH=0.328, AK=0.328, AN=0.328, AQ=0.328
[21] E="Adjustment for grantee-level factors"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  entered values: F=-0.13, H=-0.03, I=-0.13, K=-0.03, L=-0.13, N=-0.03, O=-0.13, Q=-0.03, R=-0.13, T=-0.03, U=-0.13, W=-0.03, X=-0.13, Z=-0.03, AA=-0.13, AC=-0.03, AD=-0.13, AF=-0.03, AG=-0.13, AI=-0.03, AJ=-0.13, AL=-0.03, AM=-0.13, AO=-0.03, AP=-0.13, AR=-0.03  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ  ='Simple CEA'!$H$36   <- as written in G21  fmt 0%
        values: G=-0.07, J=-0.07, M=-0.07, P=-0.07, S=-0.07, V=-0.07, Y=-0.07, AB=-0.07, AE=-0.07, AH=-0.07, AK=-0.07, AN=-0.07, AQ=-0.07
[22] E="Adjustment for funging"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  entered values: F=-0.17, H=-0.04, I=-0.17, K=-0.04, L=-0.17, N=-0.04, O=-0.15, Q=-0.03, R=-0.17, T=-0.04, U=-0.17, W=-0.04, X=-0.17, Z=-0.04, AA=-0.18, AC=-0.05, AD=-0.17, AF=-0.04, AG=-0.15, AI=-0.03, AJ=-0.15, AL=-0.03, AM=-0.15, AO=-0.03, AP=-0.15, AR=-0.03  fmt 0%
    G,J,M,P,S,V,Y,AB,AE,AH,AK,AN,AQ  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AT$39,MATCH($E22,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AT$2,0)),INDEX('Simple CEA'!$H$7:$AT$39,MATCH($E22,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AT$3,0)))   <- as written in G22  fmt 0%
        values: G=-0.09454246312, J=-0.08809133855, M=-0.0934462414, P=-0.07767313257, S=-0.09030202996, V=-0.09369868863, Y=-0.0959228956, AB=-0.09746520692, AE=-0.09656088237, AH=-0.06888392591, AK=-0.08512270297, AN=-0.0833072569, AQ=-0.08085934145
[24] A="Cost-effectiveness ranges from sensitivity analysis" [note]
[26] C="Under-five mortality benefits"
[27] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,AP  ='Simple CEA'!I122   <- as written in F27  (pattern 1 of 22 in this row)  fmt #,##0.0
        values: F=30.68549404, AP=8.668196893
    H,AR  ='Simple CEA'!I140   <- as written in H27  (pattern 2 of 22 in this row)  fmt #,##0.0
        values: H=19.4734866, AR=5.500971105
    I,AJ  ='Simple CEA'!J122   <- as written in I27  (pattern 3 of 22 in this row)  fmt #,##0.0
        values: I=13.92598613, AJ=10.73829324
    K,AL  ='Simple CEA'!J140   <- as written in K27  (pattern 4 of 22 in this row)  fmt #,##0.0
        values: K=8.837645045, AL=6.814686095
    L  ='Simple CEA'!K122   <- as written in L27  (pattern 5 of 22 in this row)  fmt #,##0.0
        values: L=25.65832423
    N  ='Simple CEA'!K140   <- as written in N27  (pattern 6 of 22 in this row)  fmt #,##0.0
        values: N=16.2831673
    O  ='Simple CEA'!L122   <- as written in O27  (pattern 7 of 22 in this row)  fmt #,##0.0
        values: O=7.29372483
    Q  ='Simple CEA'!L140   <- as written in Q27  (pattern 8 of 22 in this row)  fmt #,##0.0
        values: Q=4.628709988
    R  ='Simple CEA'!M122   <- as written in R27  (pattern 9 of 22 in this row)  fmt #,##0.0
        values: R=16.92832141
    T  ='Simple CEA'!M140   <- as written in T27  (pattern 10 of 22 in this row)  fmt #,##0.0
        values: T=10.74297321
    U  ='Simple CEA'!N122   <- as written in U27  (pattern 11 of 22 in this row)  fmt #,##0.0
        values: U=26.21258131
    W  ='Simple CEA'!N140   <- as written in W27  (pattern 12 of 22 in this row)  fmt #,##0.0
        values: W=16.63490737
    X  ='Simple CEA'!O122   <- as written in X27  (pattern 13 of 22 in this row)  fmt #,##0.0
        values: X=40.65648897
    Z  ='Simple CEA'!O140   <- as written in Z27  (pattern 14 of 22 in this row)  fmt #,##0.0
        values: Z=25.80123339
    AA  ='Simple CEA'!P122   <- as written in AA27  (pattern 15 of 22 in this row)  fmt #,##0.0
        values: AA=66.18433923
    AC  ='Simple CEA'!P140   <- as written in AC27  (pattern 16 of 22 in this row)  fmt #,##0.0
        values: AC=42.00159989
    AD  ='Simple CEA'!Q122   <- as written in AD27  (pattern 17 of 22 in this row)  fmt #,##0.0
        values: AD=49.12825617
    AF  ='Simple CEA'!Q140   <- as written in AF27  (pattern 18 of 22 in this row)  fmt #,##0.0
        values: AF=31.17754718
    AG  ='Simple CEA'!S122   <- as written in AG27  (pattern 19 of 22 in this row)  fmt #,##0.0
        values: AG=5.448459563
    AI  ='Simple CEA'!S140   <- as written in AI27  (pattern 20 of 22 in this row)  fmt #,##0.0
        values: AI=3.457676261
    AM  ='Simple CEA'!AR122   <- as written in AM27  (pattern 21 of 22 in this row)  fmt #,##0.0
        values: AM=9.935308694
    AO  ='Simple CEA'!AR140   <- as written in AO27  (pattern 22 of 22 in this row)  fmt #,##0.0
        values: AO=6.305099748
[28] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,AP  ='Simple CEA'!I123   <- as written in F28  (pattern 1 of 22 in this row)  fmt #,##0.0
        values: F=35.16705055, AP=11.04899171
    H,AR  ='Simple CEA'!I141   <- as written in H28  (pattern 2 of 22 in this row)  fmt #,##0.0
        values: H=12.03083308, AR=1.841498619
    I,AJ  ='Simple CEA'!J123   <- as written in I28  (pattern 3 of 22 in this row)  fmt #,##0.0
        values: I=16.44208111, AJ=12.08590632
    K,AL  ='Simple CEA'!J141   <- as written in K28  (pattern 4 of 22 in this row)  fmt #,##0.0
        values: K=4.110520279, AL=3.750798513
    L  ='Simple CEA'!K123   <- as written in L28  (pattern 5 of 22 in this row)  fmt #,##0.0
        values: L=28.54886841
    N  ='Simple CEA'!K141   <- as written in N28  (pattern 6 of 22 in this row)  fmt #,##0.0
        values: N=8.859993644
    O  ='Simple CEA'!L123   <- as written in O28  (pattern 7 of 22 in this row)  fmt #,##0.0
        values: O=8.877665477
    Q  ='Simple CEA'!L141   <- as written in Q28  (pattern 8 of 22 in this row)  fmt #,##0.0
        values: Q=1.868982206
    R  ='Simple CEA'!M123   <- as written in R28  (pattern 9 of 22 in this row)  fmt #,##0.0
        values: R=18.96382407
    T  ='Simple CEA'!M141   <- as written in T28  (pattern 10 of 22 in this row)  fmt #,##0.0
        values: T=6.117362603
    U  ='Simple CEA'!N123   <- as written in U28  (pattern 11 of 22 in this row)  fmt #,##0.0
        values: U=29.05438943
    W  ='Simple CEA'!N141   <- as written in W28  (pattern 12 of 22 in this row)  fmt #,##0.0
        values: W=10.62965467
    X  ='Simple CEA'!O123   <- as written in X28  (pattern 13 of 22 in this row)  fmt #,##0.0
        values: X=43.89738244
    Z  ='Simple CEA'!O141   <- as written in Z28  (pattern 14 of 22 in this row)  fmt #,##0.0
        values: Z=17.24540025
    AA  ='Simple CEA'!P123   <- as written in AA28  (pattern 15 of 22 in this row)  fmt #,##0.0
        values: AA=71.18178239
    AC  ='Simple CEA'!P141   <- as written in AC28  (pattern 16 of 22 in this row)  fmt #,##0.0
        values: AC=27.85374093
    AD  ='Simple CEA'!Q123   <- as written in AD28  (pattern 17 of 22 in this row)  fmt #,##0.0
        values: AD=53.91529399
    AF  ='Simple CEA'!Q141   <- as written in AF28  (pattern 18 of 22 in this row)  fmt #,##0.0
        values: AF=20.36799995
    AG  ='Simple CEA'!S123   <- as written in AG28  (pattern 19 of 22 in this row)  fmt #,##0.0
        values: AG=7.677860174
    AI  ='Simple CEA'!S141   <- as written in AI28  (pattern 20 of 22 in this row)  fmt #,##0.0
        values: AI=0.6979872886
    AM  ='Simple CEA'!AR123   <- as written in AM28  (pattern 21 of 22 in this row)  fmt #,##0.0
        values: AM=12.04404418
    AO  ='Simple CEA'!AR141   <- as written in AO28  (pattern 22 of 22 in this row)  fmt #,##0.0
        values: AO=2.535588248
[29] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,AP  ='Simple CEA'!I124   <- as written in F29  (pattern 1 of 22 in this row)  fmt #,##0.0
        values: F=14.58276632, AP=3.836964903
    H,AR  ='Simple CEA'!I142   <- as written in H29  (pattern 2 of 22 in this row)  fmt #,##0.0
        values: H=31.17017168, AR=9.260946702
    I,AJ  ='Simple CEA'!J124   <- as written in I29  (pattern 3 of 22 in this row)  fmt #,##0.0
        values: I=6.511708347, AJ=4.943366637
    K,AL  ='Simple CEA'!J142   <- as written in K29  (pattern 4 of 22 in this row)  fmt #,##0.0
        values: K=14.10072138, AL=11.42752288
    L  ='Simple CEA'!K124   <- as written in L29  (pattern 5 of 22 in this row)  fmt #,##0.0
        values: L=13.07414823
    N  ='Simple CEA'!K142   <- as written in N29  (pattern 6 of 22 in this row)  fmt #,##0.0
        values: N=26.31050673
    O  ='Simple CEA'!L124   <- as written in O29  (pattern 7 of 22 in this row)  fmt #,##0.0
        values: O=3.219381087
    Q  ='Simple CEA'!L142   <- as written in Q29  (pattern 8 of 22 in this row)  fmt #,##0.0
        values: Q=7.679969339
    R  ='Simple CEA'!M124   <- as written in R29  (pattern 9 of 22 in this row)  fmt #,##0.0
        values: R=7.380418939
    T  ='Simple CEA'!M142   <- as written in T29  (pattern 10 of 22 in this row)  fmt #,##0.0
        values: T=17.24191488
    U  ='Simple CEA'!N124   <- as written in U29  (pattern 11 of 22 in this row)  fmt #,##0.0
        values: U=13.09825005
    W  ='Simple CEA'!N142   <- as written in W29  (pattern 12 of 22 in this row)  fmt #,##0.0
        values: W=27.70783664
    X  ='Simple CEA'!O124   <- as written in X29  (pattern 13 of 22 in this row)  fmt #,##0.0
        values: X=18.33939444
    Z  ='Simple CEA'!O142   <- as written in Z29  (pattern 14 of 22 in this row)  fmt #,##0.0
        values: Z=41.35982313
    AA  ='Simple CEA'!P124   <- as written in AA29  (pattern 15 of 22 in this row)  fmt #,##0.0
        values: AA=31.81834615
    AC  ='Simple CEA'!P142   <- as written in AC29  (pattern 16 of 22 in this row)  fmt #,##0.0
        values: AC=67.49814208
    AD  ='Simple CEA'!Q124   <- as written in AD29  (pattern 17 of 22 in this row)  fmt #,##0.0
        values: AD=24.48955482
    AF  ='Simple CEA'!Q142   <- as written in AF29  (pattern 18 of 22 in this row)  fmt #,##0.0
        values: AF=49.12663709
    AG  ='Simple CEA'!S124   <- as written in AG29  (pattern 19 of 22 in this row)  fmt #,##0.0
        values: AG=2.333283194
    AI  ='Simple CEA'!S142   <- as written in AI29  (pattern 20 of 22 in this row)  fmt #,##0.0
        values: AI=5.59376626
    AM  ='Simple CEA'!AR124   <- as written in AM29  (pattern 21 of 22 in this row)  fmt #,##0.0
        values: AM=4.470342423
    AO  ='Simple CEA'!AR142   <- as written in AO29  (pattern 22 of 22 in this row)  fmt #,##0.0
        values: AO=10.09073144
[30] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,AP  ='Simple CEA'!I125   <- as written in F30  (pattern 1 of 22 in this row)  fmt #,##0.0
        values: F=17.10503625, AP=4.83376458
    H,AR  ='Simple CEA'!I143   <- as written in H30  (pattern 2 of 22 in this row)  fmt #,##0.0
        values: H=30.60901223, AR=8.552045027
    I,AJ  ='Simple CEA'!J125   <- as written in I30  (pattern 3 of 22 in this row)  fmt #,##0.0
        values: I=7.61532168, AJ=5.900022144
    K,AL  ='Simple CEA'!J143   <- as written in K30  (pattern 4 of 22 in this row)  fmt #,##0.0
        values: K=13.58408732, AL=10.52436383
    L  ='Simple CEA'!K125   <- as written in L30  (pattern 5 of 22 in this row)  fmt #,##0.0
        values: L=14.59380333
    N  ='Simple CEA'!K143   <- as written in N30  (pattern 6 of 22 in this row)  fmt #,##0.0
        values: N=25.53915582
    O  ='Simple CEA'!L125   <- as written in O30  (pattern 7 of 22 in this row)  fmt #,##0.0
        values: O=4.049799
    Q  ='Simple CEA'!L143   <- as written in Q30  (pattern 8 of 22 in this row)  fmt #,##0.0
        values: Q=7.247008736
    R  ='Simple CEA'!M125   <- as written in R30  (pattern 9 of 22 in this row)  fmt #,##0.0
        values: R=9.383974997
    T  ='Simple CEA'!M143   <- as written in T30  (pattern 10 of 22 in this row)  fmt #,##0.0
        values: T=16.73898243
    U  ='Simple CEA'!N125   <- as written in U30  (pattern 11 of 22 in this row)  fmt #,##0.0
        values: U=14.73337405
    W  ='Simple CEA'!N143   <- as written in W30  (pattern 12 of 22 in this row)  fmt #,##0.0
        values: W=26.06673871
    X  ='Simple CEA'!O125   <- as written in X30  (pattern 13 of 22 in this row)  fmt #,##0.0
        values: X=22.82146873
    Z  ='Simple CEA'!O143   <- as written in Z30  (pattern 14 of 22 in this row)  fmt #,##0.0
        values: Z=40.37644468
    AA  ='Simple CEA'!P125   <- as written in AA30  (pattern 15 of 22 in this row)  fmt #,##0.0
        values: AA=36.72640285
    AC  ='Simple CEA'!P143   <- as written in AC30  (pattern 16 of 22 in this row)  fmt #,##0.0
        values: AC=65.72093141
    AD  ='Simple CEA'!Q125   <- as written in AD30  (pattern 17 of 22 in this row)  fmt #,##0.0
        values: AD=27.5819642
    AF  ='Simple CEA'!Q143   <- as written in AF30  (pattern 18 of 22 in this row)  fmt #,##0.0
        values: AF=48.79885974
    AG  ='Simple CEA'!S125   <- as written in AG30  (pattern 19 of 22 in this row)  fmt #,##0.0
        values: AG=3.01111275
    AI  ='Simple CEA'!S143   <- as written in AI30  (pattern 20 of 22 in this row)  fmt #,##0.0
        values: AI=5.371174094
    AM  ='Simple CEA'!AR125   <- as written in AM30  (pattern 21 of 22 in this row)  fmt #,##0.0
        values: AM=5.423454525
    AO  ='Simple CEA'!AR143   <- as written in AO30  (pattern 22 of 22 in this row)  fmt #,##0.0
        values: AO=9.792348448
[32] C="Adjustments for other benefits"
    F  ='Simple CEA'!I127   <- as written in F32  fmt #,##0.0
        values: F=
[33] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,AP  ='Simple CEA'!I128   <- as written in F33  (pattern 1 of 22 in this row)  fmt #,##0.0
        values: F=20.24182901, AP=5.51561664
    H,AR  ='Simple CEA'!I146   <- as written in H33  (pattern 2 of 22 in this row)  fmt #,##0.0
        values: H=26.49839434, AR=7.647703744
    I,AJ  ='Simple CEA'!J128   <- as written in I33  (pattern 3 of 22 in this row)  fmt #,##0.0
        values: I=9.260718695, AJ=6.879109109
    K,AL  ='Simple CEA'!J146   <- as written in K33  (pattern 4 of 22 in this row)  fmt #,##0.0
        values: K=12.00463535, AL=9.391479392
    L  ='Simple CEA'!K128   <- as written in L33  (pattern 5 of 22 in this row)  fmt #,##0.0
        values: L=16.9090274
    N  ='Simple CEA'!K146   <- as written in N33  (pattern 6 of 22 in this row)  fmt #,##0.0
        values: N=22.39303629
    O  ='Simple CEA'!L128   <- as written in O33  (pattern 7 of 22 in this row)  fmt #,##0.0
        values: O=4.862678452
    Q  ='Simple CEA'!L146   <- as written in Q33  (pattern 8 of 22 in this row)  fmt #,##0.0
        values: Q=6.290253778
    R  ='Simple CEA'!M128   <- as written in R33  (pattern 9 of 22 in this row)  fmt #,##0.0
        values: R=11.30025444
    T  ='Simple CEA'!M146   <- as written in T33  (pattern 10 of 22 in this row)  fmt #,##0.0
        values: T=14.43921401
    U  ='Simple CEA'!N128   <- as written in U33  (pattern 11 of 22 in this row)  fmt #,##0.0
        values: U=17.02779818
    W  ='Simple CEA'!N146   <- as written in W33  (pattern 12 of 22 in this row)  fmt #,##0.0
        values: W=22.90464887
    X  ='Simple CEA'!O128   <- as written in X33  (pattern 13 of 22 in this row)  fmt #,##0.0
        values: X=26.26888462
    Z  ='Simple CEA'!O146   <- as written in Z33  (pattern 14 of 22 in this row)  fmt #,##0.0
        values: Z=35.56760484
    AA  ='Simple CEA'!P128   <- as written in AA33  (pattern 15 of 22 in this row)  fmt #,##0.0
        values: AA=43.24370197
    AC  ='Simple CEA'!P146   <- as written in AC33  (pattern 16 of 22 in this row)  fmt #,##0.0
        values: AC=57.52956781
    AD  ='Simple CEA'!Q128   <- as written in AD33  (pattern 17 of 22 in this row)  fmt #,##0.0
        values: AD=32.37032809
    AF  ='Simple CEA'!Q146   <- as written in AF33  (pattern 18 of 22 in this row)  fmt #,##0.0
        values: AF=42.17051917
    AG  ='Simple CEA'!S128   <- as written in AG33  (pattern 19 of 22 in this row)  fmt #,##0.0
        values: AG=3.636469862
    AI  ='Simple CEA'!S146   <- as written in AI33  (pattern 20 of 22 in this row)  fmt #,##0.0
        values: AI=4.656040852
    AM  ='Simple CEA'!AR128   <- as written in AM33  (pattern 21 of 22 in this row)  fmt #,##0.0
        values: AM=6.620030341
    AO  ='Simple CEA'!AR146   <- as written in AO33  (pattern 22 of 22 in this row)  fmt #,##0.0
        values: AO=8.563525487
[34] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,AP  ='Simple CEA'!I129   <- as written in F34  (pattern 1 of 22 in this row)  fmt #,##0.0
        values: F=19.89657113, AP=5.669375497
    H,AR  ='Simple CEA'!I147   <- as written in H34  (pattern 2 of 22 in this row)  fmt #,##0.0
        values: H=30.31858458, AR=8.395036794
    I,AJ  ='Simple CEA'!J129   <- as written in I34  (pattern 3 of 22 in this row)  fmt #,##0.0
        values: I=8.985385268, AJ=6.980568475
    K,AL  ='Simple CEA'!J147   <- as written in K34  (pattern 4 of 22 in this row)  fmt #,##0.0
        values: K=13.69201565, AL=10.47085271
    L  ='Simple CEA'!K129   <- as written in L34  (pattern 5 of 22 in this row)  fmt #,##0.0
        values: L=16.66887117
    N  ='Simple CEA'!K147   <- as written in N34  (pattern 6 of 22 in this row)  fmt #,##0.0
        values: N=25.08268234
    O  ='Simple CEA'!L129   <- as written in O34  (pattern 7 of 22 in this row)  fmt #,##0.0
        values: O=4.709573503
    Q  ='Simple CEA'!L147   <- as written in Q34  (pattern 8 of 22 in this row)  fmt #,##0.0
        values: Q=7.176492957
    R  ='Simple CEA'!M129   <- as written in R34  (pattern 9 of 22 in this row)  fmt #,##0.0
        values: R=10.90437748
    T  ='Simple CEA'!M147   <- as written in T34  (pattern 10 of 22 in this row)  fmt #,##0.0
        values: T=16.61619426
    U  ='Simple CEA'!N129   <- as written in U34  (pattern 11 of 22 in this row)  fmt #,##0.0
        values: U=17.11289331
    W  ='Simple CEA'!N147   <- as written in W34  (pattern 12 of 22 in this row)  fmt #,##0.0
        values: W=25.75082993
    X  ='Simple CEA'!O129   <- as written in X34  (pattern 13 of 22 in this row)  fmt #,##0.0
        values: X=26.56348282
    Z  ='Simple CEA'!O147   <- as written in Z34  (pattern 14 of 22 in this row)  fmt #,##0.0
        values: Z=39.97171701
    AA  ='Simple CEA'!P129   <- as written in AA34  (pattern 15 of 22 in this row)  fmt #,##0.0
        values: AA=43.09801064
    AC  ='Simple CEA'!P147   <- as written in AC34  (pattern 16 of 22 in this row)  fmt #,##0.0
        values: AC=64.85224459
    AD  ='Simple CEA'!Q129   <- as written in AD34  (pattern 17 of 22 in this row)  fmt #,##0.0
        values: AD=31.79924387
    AF  ='Simple CEA'!Q147   <- as written in AF34  (pattern 18 of 22 in this row)  fmt #,##0.0
        values: AF=48.45599067
    AG  ='Simple CEA'!S129   <- as written in AG34  (pattern 19 of 22 in this row)  fmt #,##0.0
        values: AG=3.509288232
    AI  ='Simple CEA'!S147   <- as written in AI34  (pattern 20 of 22 in this row)  fmt #,##0.0
        values: AI=5.347486829
    AM  ='Simple CEA'!AR129   <- as written in AM34  (pattern 21 of 22 in this row)  fmt #,##0.0
        values: AM=6.41922908
    AO  ='Simple CEA'!AR147   <- as written in AO34  (pattern 22 of 22 in this row)  fmt #,##0.0
        values: AO=9.781682407
[35] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,AP  ='Simple CEA'!I130   <- as written in F35  (pattern 1 of 22 in this row)  fmt #,##0.0
        values: F=23.64082408, AP=6.534473183
    H,AR  ='Simple CEA'!I148   <- as written in H35  (pattern 2 of 22 in this row)  fmt #,##0.0
        values: H=24.33614243, AR=6.90089224
    I,AJ  ='Simple CEA'!J130   <- as written in I35  (pattern 3 of 22 in this row)  fmt #,##0.0
        values: I=10.59247367, AJ=8.122124486
    K,AL  ='Simple CEA'!J148   <- as written in K35  (pattern 4 of 22 in this row)  fmt #,##0.0
        values: K=10.9998765, AL=8.586245885
    L  ='Simple CEA'!K130   <- as written in L35  (pattern 5 of 22 in this row)  fmt #,##0.0
        values: L=19.661283
    N  ='Simple CEA'!K148   <- as written in N35  (pattern 6 of 22 in this row)  fmt #,##0.0
        values: N=20.23955603
    O  ='Simple CEA'!L130   <- as written in O35  (pattern 7 of 22 in this row)  fmt #,##0.0
        values: O=5.456559822
    Q  ='Simple CEA'!L148   <- as written in Q35  (pattern 8 of 22 in this row)  fmt #,##0.0
        values: Q=5.860749438
    R  ='Simple CEA'!M130   <- as written in R35  (pattern 9 of 22 in this row)  fmt #,##0.0
        values: R=12.89539672
    T  ='Simple CEA'!M148   <- as written in T35  (pattern 10 of 22 in this row)  fmt #,##0.0
        values: T=13.39618883
    U  ='Simple CEA'!N130   <- as written in U35  (pattern 11 of 22 in this row)  fmt #,##0.0
        values: U=20.11104881
    W  ='Simple CEA'!N148   <- as written in W35  (pattern 12 of 22 in this row)  fmt #,##0.0
        values: W=20.70255024
    X  ='Simple CEA'!O130   <- as written in X35  (pattern 13 of 22 in this row)  fmt #,##0.0
        values: X=31.22603137
    Z  ='Simple CEA'!O148   <- as written in Z35  (pattern 14 of 22 in this row)  fmt #,##0.0
        values: Z=31.84436863
    AA  ='Simple CEA'!P130   <- as written in AA35  (pattern 15 of 22 in this row)  fmt #,##0.0
        values: AA=50.70818
    AC  ='Simple CEA'!P148   <- as written in AC35  (pattern 16 of 22 in this row)  fmt #,##0.0
        values: AC=51.7223436
    AD  ='Simple CEA'!Q130   <- as written in AD35  (pattern 17 of 22 in this row)  fmt #,##0.0
        values: AD=37.85023768
    AF  ='Simple CEA'!Q148   <- as written in AF35  (pattern 18 of 22 in this row)  fmt #,##0.0
        values: AF=38.59974733
    AG  ='Simple CEA'!S130   <- as written in AG35  (pattern 19 of 22 in this row)  fmt #,##0.0
        values: AG=4.027970525
    AI  ='Simple CEA'!S148   <- as written in AI35  (pattern 20 of 22 in this row)  fmt #,##0.0
        values: AI=4.387610751
    AM  ='Simple CEA'!AR130   <- as written in AM35  (pattern 21 of 22 in this row)  fmt #,##0.0
        values: AM=7.515372765
    AO  ='Simple CEA'!AR148   <- as written in AO35  (pattern 22 of 22 in this row)  fmt #,##0.0
        values: AO=7.940771223
[37] C="Additional adjustments"
[38] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,AP  ='Simple CEA'!I133   <- as written in F38  (pattern 1 of 22 in this row)  fmt #,##0.0
        values: F=20.42976908, AP=5.77110672
    H,AR  ='Simple CEA'!I151   <- as written in H38  (pattern 2 of 22 in this row)  fmt #,##0.0
        values: H=26.8812751, AR=7.593561473
    I,AJ  ='Simple CEA'!J133   <- as written in I38  (pattern 3 of 22 in this row)  fmt #,##0.0
        values: I=9.271634358, AJ=7.149334175
    K,AL  ='Simple CEA'!J151   <- as written in K38  (pattern 4 of 22 in this row)  fmt #,##0.0
        values: K=12.19951889, AL=9.407018651
    L  ='Simple CEA'!K133   <- as written in L38  (pattern 5 of 22 in this row)  fmt #,##0.0
        values: L=17.0827831
    N  ='Simple CEA'!K151   <- as written in N38  (pattern 6 of 22 in this row)  fmt #,##0.0
        values: N=22.47734619
    O  ='Simple CEA'!L133   <- as written in O38  (pattern 7 of 22 in this row)  fmt #,##0.0
        values: O=4.856011567
    Q  ='Simple CEA'!L151   <- as written in Q38  (pattern 8 of 22 in this row)  fmt #,##0.0
        values: Q=6.389488904
    R  ='Simple CEA'!M133   <- as written in R38  (pattern 9 of 22 in this row)  fmt #,##0.0
        values: R=11.27052727
    T  ='Simple CEA'!M151   <- as written in T38  (pattern 10 of 22 in this row)  fmt #,##0.0
        values: T=14.82964115
    U  ='Simple CEA'!N133   <- as written in U38  (pattern 11 of 22 in this row)  fmt #,##0.0
        values: U=17.45179603
    W  ='Simple CEA'!N151   <- as written in W38  (pattern 12 of 22 in this row)  fmt #,##0.0
        values: W=22.96288952
    X  ='Simple CEA'!O133   <- as written in X38  (pattern 13 of 22 in this row)  fmt #,##0.0
        values: X=27.06825186
    Z  ='Simple CEA'!O151   <- as written in Z38  (pattern 14 of 22 in this row)  fmt #,##0.0
        values: Z=35.61612087
    AA  ='Simple CEA'!P133   <- as written in AA38  (pattern 15 of 22 in this row)  fmt #,##0.0
        values: AA=44.06416808
    AC  ='Simple CEA'!P151   <- as written in AC38  (pattern 16 of 22 in this row)  fmt #,##0.0
        values: AC=57.97916853
    AD  ='Simple CEA'!Q133   <- as written in AD38  (pattern 17 of 22 in this row)  fmt #,##0.0
        values: AD=32.70857974
    AF  ='Simple CEA'!Q151   <- as written in AF38  (pattern 18 of 22 in this row)  fmt #,##0.0
        values: AF=43.03760492
    AG  ='Simple CEA'!S133   <- as written in AG38  (pattern 19 of 22 in this row)  fmt #,##0.0
        values: AG=3.627472009
    AI  ='Simple CEA'!S151   <- as written in AI38  (pattern 20 of 22 in this row)  fmt #,##0.0
        values: AI=4.772989485
    AM  ='Simple CEA'!AR133   <- as written in AM38  (pattern 21 of 22 in this row)  fmt #,##0.0
        values: AM=6.614723624
    AO  ='Simple CEA'!AR151   <- as written in AO38  (pattern 22 of 22 in this row)  fmt #,##0.0
        values: AO=8.703583716
[39] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,AP  ='Simple CEA'!I134   <- as written in F39  (pattern 1 of 22 in this row)  fmt #,##0.0
        values: F=22.2634767, AP=6.289101924
    H,AR  ='Simple CEA'!I152   <- as written in H39  (pattern 2 of 22 in this row)  fmt #,##0.0
        values: H=24.82249701, AR=7.011987203
    I,AJ  ='Simple CEA'!J134   <- as written in I39  (pattern 3 of 22 in this row)  fmt #,##0.0
        values: I=10.1038252, AJ=7.791034458
    K,AL  ='Simple CEA'!J152   <- as written in K39  (pattern 4 of 22 in this row)  fmt #,##0.0
        values: K=11.26518441, AL=8.68655566
    L  ='Simple CEA'!K134   <- as written in L39  (pattern 5 of 22 in this row)  fmt #,##0.0
        values: L=18.61607648
    N  ='Simple CEA'!K152   <- as written in N39  (pattern 6 of 22 in this row)  fmt #,##0.0
        values: N=20.75585539
    O  ='Simple CEA'!L134   <- as written in O39  (pattern 7 of 22 in this row)  fmt #,##0.0
        values: O=5.291870896
    Q  ='Simple CEA'!L152   <- as written in Q39  (pattern 8 of 22 in this row)  fmt #,##0.0
        values: Q=5.900131918
    R  ='Simple CEA'!M134   <- as written in R39  (pattern 9 of 22 in this row)  fmt #,##0.0
        values: R=12.28213204
    T  ='Simple CEA'!M152   <- as written in T39  (pattern 10 of 22 in this row)  fmt #,##0.0
        values: T=13.69387135
    U  ='Simple CEA'!N134   <- as written in U39  (pattern 11 of 22 in this row)  fmt #,##0.0
        values: U=19.01821078
    W  ='Simple CEA'!N152   <- as written in W39  (pattern 12 of 22 in this row)  fmt #,##0.0
        values: W=21.20421202
    X  ='Simple CEA'!O134   <- as written in X39  (pattern 13 of 22 in this row)  fmt #,##0.0
        values: X=29.49780746
    Z  ='Simple CEA'!O152   <- as written in Z39  (pattern 14 of 22 in this row)  fmt #,##0.0
        values: Z=32.88836004
    AA  ='Simple CEA'!P134   <- as written in AA39  (pattern 15 of 22 in this row)  fmt #,##0.0
        values: AA=48.01922018
    AC  ='Simple CEA'!P152   <- as written in AC39  (pattern 16 of 22 in this row)  fmt #,##0.0
        values: AC=53.53867077
    AD  ='Simple CEA'!Q134   <- as written in AD39  (pattern 17 of 22 in this row)  fmt #,##0.0
        values: AD=35.64439228
    AF  ='Simple CEA'!Q152   <- as written in AF39  (pattern 18 of 22 in this row)  fmt #,##0.0
        values: AF=39.74144886
    AG  ='Simple CEA'!S134   <- as written in AG39  (pattern 19 of 22 in this row)  fmt #,##0.0
        values: AG=3.953061743
    AI  ='Simple CEA'!S152   <- as written in AI39  (pattern 20 of 22 in this row)  fmt #,##0.0
        values: AI=4.407436656
    AM  ='Simple CEA'!AR134   <- as written in AM39  (pattern 21 of 22 in this row)  fmt #,##0.0
        values: AM=7.208439055
    AO  ='Simple CEA'!AR152   <- as written in AO39  (pattern 22 of 22 in this row)  fmt #,##0.0
        values: AO=8.036995268
[40] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,AP  ='Simple CEA'!I135   <- as written in F40  (pattern 1 of 22 in this row)  fmt #,##0.0
        values: F=21.7145367, AP=6.178278037
    H,AR  ='Simple CEA'!I153   <- as written in H40  (pattern 2 of 22 in this row)  fmt #,##0.0
        values: H=25.30550714, AR=7.123403639
    I,AJ  ='Simple CEA'!J135   <- as written in I40  (pattern 3 of 22 in this row)  fmt #,##0.0
        values: I=9.763752275, AJ=7.670940865
    K,AL  ='Simple CEA'!J153   <- as written in K40  (pattern 4 of 22 in this row)  fmt #,##0.0
        values: K=11.40943292, AL=8.886909491
    L  ='Simple CEA'!K135   <- as written in L40  (pattern 5 of 22 in this row)  fmt #,##0.0
        values: L=18.1390173
    N  ='Simple CEA'!K153   <- as written in N40  (pattern 6 of 22 in this row)  fmt #,##0.0
        values: N=21.12934008
    O  ='Simple CEA'!L135   <- as written in O40  (pattern 7 of 22 in this row)  fmt #,##0.0
        values: O=5.168470957
    Q  ='Simple CEA'!L153   <- as written in Q40  (pattern 8 of 22 in this row)  fmt #,##0.0
        values: Q=5.978720155
    R  ='Simple CEA'!M135   <- as written in R40  (pattern 9 of 22 in this row)  fmt #,##0.0
        values: R=11.89028896
    T  ='Simple CEA'!M153   <- as written in T40  (pattern 10 of 22 in this row)  fmt #,##0.0
        values: T=13.91110915
    U  ='Simple CEA'!N135   <- as written in U40  (pattern 11 of 22 in this row)  fmt #,##0.0
        values: U=18.50437717
    W  ='Simple CEA'!N153   <- as written in W40  (pattern 12 of 22 in this row)  fmt #,##0.0
        values: W=21.6145002
    X  ='Simple CEA'!O135   <- as written in X40  (pattern 13 of 22 in this row)  fmt #,##0.0
        values: X=28.79310564
    Z  ='Simple CEA'!O153   <- as written in Z40  (pattern 14 of 22 in this row)  fmt #,##0.0
        values: Z=33.59991256
    AA  ='Simple CEA'!P135   <- as written in AA40  (pattern 15 of 22 in this row)  fmt #,##0.0
        values: AA=46.42226715
    AC  ='Simple CEA'!P153   <- as written in AC40  (pattern 16 of 22 in this row)  fmt #,##0.0
        values: AC=54.15380698
    AD  ='Simple CEA'!Q135   <- as written in AD40  (pattern 17 of 22 in this row)  fmt #,##0.0
        values: AD=34.88344388
    AF  ='Simple CEA'!Q153   <- as written in AF40  (pattern 18 of 22 in this row)  fmt #,##0.0
        values: AF=40.58195604
    AG  ='Simple CEA'!S135   <- as written in AG40  (pattern 19 of 22 in this row)  fmt #,##0.0
        values: AG=3.832691456
    AI  ='Simple CEA'!S153   <- as written in AI40  (pattern 20 of 22 in this row)  fmt #,##0.0
        values: AI=4.41407349
    AM  ='Simple CEA'!AR135   <- as written in AM40  (pattern 21 of 22 in this row)  fmt #,##0.0
        values: AM=7.103268394
    AO  ='Simple CEA'!AR153   <- as written in AO40  (pattern 22 of 22 in this row)  fmt #,##0.0
        values: AO=8.1869924
[42] A="Percentage change in cost-effectiveness from sensitivity analysis"
[44] C="Under-five mortality benefits"
[45] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H  =IFERROR((F27-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F45  (pattern 1 of 13 in this row)  fmt 0%
        values: F=0.2893666667, H=-0.1817480769
    I,K  =IFERROR((I27-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I45  (pattern 2 of 13 in this row)  fmt 0%
        values: I=0.2893666667, K=-0.1817480769
    L,N  =IFERROR((L27-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L45  (pattern 3 of 13 in this row)  fmt 0%
        values: L=0.2893666667, N=-0.1817480769
    O,Q  =IFERROR((O27-'Simple CEA'!$L$41)/'Simple CEA'!$L$41,"-")   <- as written in O45  (pattern 4 of 13 in this row)  fmt 0%
        values: O=0.2893666667, Q=-0.1817480769
    R,T  =IFERROR((R27-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R45  (pattern 5 of 13 in this row)  fmt 0%
        values: R=0.2893666667, T=-0.1817480769
    U,W  =IFERROR((U27-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U45  (pattern 6 of 13 in this row)  fmt 0%
        values: U=0.2893666667, W=-0.1817480769
    X,Z  =IFERROR((X27-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X45  (pattern 7 of 13 in this row)  fmt 0%
        values: X=0.2893666667, Z=-0.1817480769
    AA,AC  =IFERROR((AA27-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA45  (pattern 8 of 13 in this row)  fmt 0%
        values: AA=0.2893666667, AC=-0.1817480769
    AD,AF  =IFERROR((AD27-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD45  (pattern 9 of 13 in this row)  fmt 0%
        values: AD=0.2893666667, AF=-0.1817480769
    AG,AI  =IFERROR((AG27-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG45  (pattern 10 of 13 in this row)  fmt 0%
        values: AG=0.2893666667, AI=-0.1817480769
    AJ,AL  =IFERROR((AJ27-'Simple CEA'!$AK$41)/'Simple CEA'!$AK$41,"-")   <- as written in AJ45  (pattern 11 of 13 in this row)  fmt 0%
        values: AJ=0.2893666667, AL=-0.1817480769
    AM,AO  =IFERROR((AM27-'Simple CEA'!$AR$41)/'Simple CEA'!$AR$41,"-")   <- as written in AM45  (pattern 12 of 13 in this row)  fmt 0%
        values: AM=0.2893666667, AO=-0.1817480769
    AP,AR  =IFERROR((AP27-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP45  (pattern 13 of 13 in this row)  fmt 0%
        values: AP=0.2893666667, AR=-0.1817480769
[46] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H  =IFERROR((F28-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F46  (pattern 1 of 13 in this row)  fmt 0%
        values: F=0.4776761516, H=-0.4944792113
    I,K  =IFERROR((I28-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I46  (pattern 2 of 13 in this row)  fmt 0%
        values: I=0.5223246038, K=-0.6194188491
    L,N  =IFERROR((L28-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L46  (pattern 3 of 13 in this row)  fmt 0%
        values: L=0.4346205527, N=-0.5547729319
    O,Q  =IFERROR((O28-'Simple CEA'!$L$41)/'Simple CEA'!$L$41,"-")   <- as written in O46  (pattern 4 of 13 in this row)  fmt 0%
        values: O=0.5693717834, Q=-0.6696059403
    R,T  =IFERROR((R28-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R46  (pattern 5 of 13 in this row)  fmt 0%
        values: R=0.4444032595, T=-0.5340634647
    U,W  =IFERROR((U28-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U46  (pattern 6 of 13 in this row)  fmt 0%
        values: U=0.429151933, W=-0.4771395367
    X,Z  =IFERROR((X28-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X46  (pattern 7 of 13 in this row)  fmt 0%
        values: X=0.3921473081, Z=-0.4530849861
    AA,AC  =IFERROR((AA28-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA46  (pattern 8 of 13 in this row)  fmt 0%
        values: AA=0.3867240884, AC=-0.457368835
    AD,AF  =IFERROR((AD28-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD46  (pattern 9 of 13 in this row)  fmt 0%
        values: AD=0.4150020441, AF=-0.4654436722
    AG,AI  =IFERROR((AG28-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG46  (pattern 10 of 13 in this row)  fmt 0%
        values: AG=0.8169497022, AI=-0.8348227543
    AJ,AL  =IFERROR((AJ28-'Simple CEA'!$AK$41)/'Simple CEA'!$AK$41,"-")   <- as written in AJ46  (pattern 11 of 13 in this row)  fmt 0%
        values: AJ=0.4511770535, AL=-0.5496347075
    AM,AO  =IFERROR((AM28-'Simple CEA'!$AR$41)/'Simple CEA'!$AR$41,"-")   <- as written in AM46  (pattern 12 of 13 in this row)  fmt 0%
        values: AM=0.5630303569, AO=-0.6709409775
    AP,AR  =IFERROR((AP28-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP46  (pattern 13 of 13 in this row)  fmt 0%
        values: AP=0.6435023094, AR=-0.7260829484
[47] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H  =IFERROR((F29-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F47  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.3872501195, H=0.3097322243
    I,K  =IFERROR((I29-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I47  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.3970998098, K=0.3055448971
    L,N  =IFERROR((L29-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L47  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.3430057722, N=0.3221397487
    O,Q  =IFERROR((O29-'Simple CEA'!$L$41)/'Simple CEA'!$L$41,"-")   <- as written in O47  (pattern 4 of 13 in this row)  fmt 0%
        values: O=-0.4308857604, Q=0.3576460174
    R,T  =IFERROR((R29-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R47  (pattern 5 of 13 in this row)  fmt 0%
        values: R=-0.4378612071, T=0.3132519035
    U,W  =IFERROR((U29-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U47  (pattern 6 of 13 in this row)  fmt 0%
        values: U=-0.355712175, W=0.3629165529
    X,Z  =IFERROR((X29-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X47  (pattern 7 of 13 in this row)  fmt 0%
        values: X=-0.4183904101, Z=0.3116719773
    AA,AC  =IFERROR((AA29-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA47  (pattern 8 of 13 in this row)  fmt 0%
        values: AA=-0.3801325903, AC=0.3149614468
    AD,AF  =IFERROR((AD29-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD47  (pattern 9 of 13 in this row)  fmt 0%
        values: AD=-0.3572738352, AF=0.289324174
    AG,AI  =IFERROR((AG29-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG47  (pattern 10 of 13 in this row)  fmt 0%
        values: AG=-0.4478333666, AI=0.3237531954
    AJ,AL  =IFERROR((AJ29-'Simple CEA'!$AK$41)/'Simple CEA'!$AK$41,"-")   <- as written in AJ47  (pattern 11 of 13 in this row)  fmt 0%
        values: AJ=-0.4064408542, AL=0.3721237395
    AM,AO  =IFERROR((AM29-'Simple CEA'!$AR$41)/'Simple CEA'!$AR$41,"-")   <- as written in AM47  (pattern 12 of 13 in this row)  fmt 0%
        values: AM=-0.4198559213, AO=0.3095368415
    AP,AR  =IFERROR((AP29-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP47  (pattern 13 of 13 in this row)  fmt 0%
        values: AP=-0.4292636972, AR=0.377536312
[48] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H  =IFERROR((F30-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F48  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.2812674437, H=0.2861529955
    I,K  =IFERROR((I30-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I48  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.2949194522, K=0.2577112474
    L,N  =IFERROR((L30-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L48  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.2666409786, N=0.2833782875
    O,Q  =IFERROR((O30-'Simple CEA'!$L$41)/'Simple CEA'!$L$41,"-")   <- as written in O48  (pattern 4 of 13 in this row)  fmt 0%
        values: O=-0.2840865321, Q=0.281108311
    R,T  =IFERROR((R30-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R48  (pattern 5 of 13 in this row)  fmt 0%
        values: R=-0.2852578666, T=0.2749454271
    U,W  =IFERROR((U30-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U48  (pattern 6 of 13 in this row)  fmt 0%
        values: U=-0.2752823095, W=0.282192837
    X,Z  =IFERROR((X30-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X48  (pattern 7 of 13 in this row)  fmt 0%
        values: X=-0.2762473639, Z=0.280485433
    AA,AC  =IFERROR((AA30-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA48  (pattern 8 of 13 in this row)  fmt 0%
        values: AA=-0.2845165462, AC=0.2803388121
    AD,AF  =IFERROR((AD30-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD48  (pattern 9 of 13 in this row)  fmt 0%
        values: AD=-0.2761138291, AF=0.2807216869
    AG,AI  =IFERROR((AG30-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG48  (pattern 10 of 13 in this row)  fmt 0%
        values: AG=-0.2874264066, AI=0.2710772207
    AJ,AL  =IFERROR((AJ30-'Simple CEA'!$AK$41)/'Simple CEA'!$AK$41,"-")   <- as written in AJ48  (pattern 11 of 13 in this row)  fmt 0%
        values: AJ=-0.2915734638, AL=0.2636797673
    AM,AO  =IFERROR((AM30-'Simple CEA'!$AR$41)/'Simple CEA'!$AR$41,"-")   <- as written in AM48  (pattern 12 of 13 in this row)  fmt 0%
        values: AM=-0.2961646489, AO=0.2708138283
    AP,AR  =IFERROR((AP30-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP48  (pattern 13 of 13 in this row)  fmt 0%
        values: AP=-0.2809929215, AR=0.2720894466
[50] C="Adjustments for other benefits"
[51] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H  =IFERROR((F33-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F51  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.1494632753, H=0.1134298941
    I,K  =IFERROR((I33-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I51  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.1425769147, K=0.1114743699
    L,N  =IFERROR((L33-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L51  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.150297732, N=0.125281382
    O,Q  =IFERROR((O33-'Simple CEA'!$L$41)/'Simple CEA'!$L$41,"-")   <- as written in O51  (pattern 4 of 13 in this row)  fmt 0%
        values: O=-0.1403877095, Q=0.1119755317
    R,T  =IFERROR((R33-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R51  (pattern 5 of 13 in this row)  fmt 0%
        values: R=-0.1393020583, T=0.09978070333
    U,W  =IFERROR((U33-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U51  (pattern 6 of 13 in this row)  fmt 0%
        values: U=-0.1624222311, W=0.1266532821
    X,Z  =IFERROR((X33-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X51  (pattern 7 of 13 in this row)  fmt 0%
        values: X=-0.1669171379, Z=0.1279794505
    AA,AC  =IFERROR((AA33-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA51  (pattern 8 of 13 in this row)  fmt 0%
        values: AA=-0.1575501316, AC=0.1207591999
    AD,AF  =IFERROR((AD33-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD51  (pattern 9 of 13 in this row)  fmt 0%
        values: AD=-0.1504436491, AF=0.1067614846
    AG,AI  =IFERROR((AG33-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG51  (pattern 10 of 13 in this row)  fmt 0%
        values: AG=-0.1394369416, AI=0.1018424206
    AJ,AL  =IFERROR((AJ33-'Simple CEA'!$AK$41)/'Simple CEA'!$AK$41,"-")   <- as written in AJ51  (pattern 11 of 13 in this row)  fmt 0%
        values: AJ=-0.1740126869, AL=0.1276522448
    AM,AO  =IFERROR((AM33-'Simple CEA'!$AR$41)/'Simple CEA'!$AR$41,"-")   <- as written in AM51  (pattern 12 of 13 in this row)  fmt 0%
        values: AM=-0.1408775795, AO=0.1113418467
    AP,AR  =IFERROR((AP33-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP51  (pattern 13 of 13 in this row)  fmt 0%
        values: AP=-0.1795696004, AR=0.1375715625
[52] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H  =IFERROR((F34-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F52  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.1639705861, H=0.2739495831
    I,K  =IFERROR((I34-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I52  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.1680692381, K=0.2677040182
    L,N  =IFERROR((L34-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L52  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.1623659181, N=0.2604398566
    O,Q  =IFERROR((O34-'Simple CEA'!$L$41)/'Simple CEA'!$L$41,"-")   <- as written in O52  (pattern 4 of 13 in this row)  fmt 0%
        values: O=-0.1674532244, Q=0.2686427057
    R,T  =IFERROR((R34-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R52  (pattern 5 of 13 in this row)  fmt 0%
        values: R=-0.1694545195, T=0.2655931132
    U,W  =IFERROR((U34-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U52  (pattern 6 of 13 in this row)  fmt 0%
        values: U=-0.1582364994, W=0.2666536485
    X,Z  =IFERROR((X34-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X52  (pattern 7 of 13 in this row)  fmt 0%
        values: X=-0.1575743462, Z=0.2676500314
    AA,AC  =IFERROR((AA34-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA52  (pattern 8 of 13 in this row)  fmt 0%
        values: AA=-0.1603884095, AC=0.2634155362
    AD,AF  =IFERROR((AD34-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD52  (pattern 9 of 13 in this row)  fmt 0%
        values: AD=-0.1654317031, AF=0.271723119
    AG,AI  =IFERROR((AG34-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG52  (pattern 10 of 13 in this row)  fmt 0%
        values: AG=-0.1695342109, AI=0.2654716786
    AJ,AL  =IFERROR((AJ34-'Simple CEA'!$AK$41)/'Simple CEA'!$AK$41,"-")   <- as written in AJ52  (pattern 11 of 13 in this row)  fmt 0%
        values: AJ=-0.1618302737, AL=0.2572545894
    AM,AO  =IFERROR((AM34-'Simple CEA'!$AR$41)/'Simple CEA'!$AR$41,"-")   <- as written in AM52  (pattern 12 of 13 in this row)  fmt 0%
        values: AM=-0.1669368053, AO=0.26942963
    AP,AR  =IFERROR((AP34-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP52  (pattern 13 of 13 in this row)  fmt 0%
        values: AP=-0.1566984603, AR=0.2487349723
[53] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H  =IFERROR((F35-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F53  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.006641688787, H=0.02257473213
    I,K  =IFERROR((I35-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I53  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.01927358407, K=0.01844666269
    L,N  =IFERROR((L35-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L53  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.01199304024, N=0.01706598799
    O,Q  =IFERROR((O35-'Simple CEA'!$L$41)/'Simple CEA'!$L$41,"-")   <- as written in O53  (pattern 4 of 13 in this row)  fmt 0%
        values: O=-0.03540282739, Q=0.03604881502
    R,T  =IFERROR((R35-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R53  (pattern 5 of 13 in this row)  fmt 0%
        values: R=-0.01780606116, T=0.02033739278
    U,W  =IFERROR((U35-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U53  (pattern 6 of 13 in this row)  fmt 0%
        values: U=-0.01076068569, W=0.01833458826
    X,Z  =IFERROR((X35-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X53  (pattern 7 of 13 in this row)  fmt 0%
        values: X=-0.009707798177, Z=0.009901948394
    AA,AC  =IFERROR((AA35-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA53  (pattern 8 of 13 in this row)  fmt 0%
        values: AA=-0.01213130195, AC=0.007626072015
    AD,AF  =IFERROR((AD35-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD53  (pattern 9 of 13 in this row)  fmt 0%
        values: AD=-0.006623914791, AF=0.01304689878
    AG,AI  =IFERROR((AG35-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG53  (pattern 10 of 13 in this row)  fmt 0%
        values: AG=-0.04678912088, AI=0.03831899333
    AJ,AL  =IFERROR((AJ35-'Simple CEA'!$AK$41)/'Simple CEA'!$AK$41,"-")   <- as written in AJ53  (pattern 11 of 13 in this row)  fmt 0%
        values: AJ=-0.02476153899, AL=0.03096637307
    AM,AO  =IFERROR((AM35-'Simple CEA'!$AR$41)/'Simple CEA'!$AR$41,"-")   <- as written in AM53  (pattern 12 of 13 in this row)  fmt 0%
        values: AM=-0.02468343677, AO=0.03052316115
    AP,AR  =IFERROR((AP35-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP53  (pattern 13 of 13 in this row)  fmt 0%
        values: AP=-0.02801793611, AR=0.02648573102
[55] C="Additional adjustments"
[56] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H  =IFERROR((F38-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F56  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.1415662651, H=0.1295180723
    I,K  =IFERROR((I38-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I56  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.1415662651, K=0.1295180723
    L,N  =IFERROR((L38-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L56  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.1415662651, N=0.1295180723
    O,Q  =IFERROR((O38-'Simple CEA'!$L$41)/'Simple CEA'!$L$41,"-")   <- as written in O56  (pattern 4 of 13 in this row)  fmt 0%
        values: O=-0.1415662651, Q=0.1295180723
    R,T  =IFERROR((R38-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R56  (pattern 5 of 13 in this row)  fmt 0%
        values: R=-0.1415662651, T=0.1295180723
    U,W  =IFERROR((U38-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U56  (pattern 6 of 13 in this row)  fmt 0%
        values: U=-0.1415662651, W=0.1295180723
    X,Z  =IFERROR((X38-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X56  (pattern 7 of 13 in this row)  fmt 0%
        values: X=-0.1415662651, Z=0.1295180723
    AA,AC  =IFERROR((AA38-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA56  (pattern 8 of 13 in this row)  fmt 0%
        values: AA=-0.1415662651, AC=0.1295180723
    AD,AF  =IFERROR((AD38-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD56  (pattern 9 of 13 in this row)  fmt 0%
        values: AD=-0.1415662651, AF=0.1295180723
    AG,AI  =IFERROR((AG38-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG56  (pattern 10 of 13 in this row)  fmt 0%
        values: AG=-0.1415662651, AI=0.1295180723
    AJ,AL  =IFERROR((AJ38-'Simple CEA'!$AK$41)/'Simple CEA'!$AK$41,"-")   <- as written in AJ56  (pattern 11 of 13 in this row)  fmt 0%
        values: AJ=-0.1415662651, AL=0.1295180723
    AM,AO  =IFERROR((AM38-'Simple CEA'!$AR$41)/'Simple CEA'!$AR$41,"-")   <- as written in AM56  (pattern 12 of 13 in this row)  fmt 0%
        values: AM=-0.1415662651, AO=0.1295180723
    AP,AR  =IFERROR((AP38-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP56  (pattern 13 of 13 in this row)  fmt 0%
        values: AP=-0.1415662651, AR=0.1295180723
[57] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H  =IFERROR((F39-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F57  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.06451612903, H=0.04301075269
    I,K  =IFERROR((I39-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I57  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.06451612903, K=0.04301075269
    L,N  =IFERROR((L39-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L57  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.06451612903, N=0.04301075269
    O,Q  =IFERROR((O39-'Simple CEA'!$L$41)/'Simple CEA'!$L$41,"-")   <- as written in O57  (pattern 4 of 13 in this row)  fmt 0%
        values: O=-0.06451612903, Q=0.04301075269
    R,T  =IFERROR((R39-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R57  (pattern 5 of 13 in this row)  fmt 0%
        values: R=-0.06451612903, T=0.04301075269
    U,W  =IFERROR((U39-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U57  (pattern 6 of 13 in this row)  fmt 0%
        values: U=-0.06451612903, W=0.04301075269
    X,Z  =IFERROR((X39-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X57  (pattern 7 of 13 in this row)  fmt 0%
        values: X=-0.06451612903, Z=0.04301075269
    AA,AC  =IFERROR((AA39-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA57  (pattern 8 of 13 in this row)  fmt 0%
        values: AA=-0.06451612903, AC=0.04301075269
    AD,AF  =IFERROR((AD39-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD57  (pattern 9 of 13 in this row)  fmt 0%
        values: AD=-0.06451612903, AF=0.04301075269
    AG,AI  =IFERROR((AG39-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG57  (pattern 10 of 13 in this row)  fmt 0%
        values: AG=-0.06451612903, AI=0.04301075269
    AJ,AL  =IFERROR((AJ39-'Simple CEA'!$AK$41)/'Simple CEA'!$AK$41,"-")   <- as written in AJ57  (pattern 11 of 13 in this row)  fmt 0%
        values: AJ=-0.06451612903, AL=0.04301075269
    AM,AO  =IFERROR((AM39-'Simple CEA'!$AR$41)/'Simple CEA'!$AR$41,"-")   <- as written in AM57  (pattern 12 of 13 in this row)  fmt 0%
        values: AM=-0.06451612903, AO=0.04301075269
    AP,AR  =IFERROR((AP39-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP57  (pattern 13 of 13 in this row)  fmt 0%
        values: AP=-0.06451612903, AR=0.04301075269
[58] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H  =IFERROR((F40-'Simple CEA'!$I$41)/'Simple CEA'!$I$41,"-")   <- as written in F58  (pattern 1 of 13 in this row)  fmt 0%
        values: F=-0.08758191192, H=0.06330624347
    I,K  =IFERROR((I40-'Simple CEA'!$J$41)/'Simple CEA'!$J$41,"-")   <- as written in I58  (pattern 2 of 13 in this row)  fmt 0%
        values: I=-0.09600249439, K=0.05636630336
    L,N  =IFERROR((L40-'Simple CEA'!$K$41)/'Simple CEA'!$K$41,"-")   <- as written in L58  (pattern 3 of 13 in this row)  fmt 0%
        values: L=-0.08848901989, N=0.06177888068
    O,Q  =IFERROR((O40-'Simple CEA'!$L$41)/'Simple CEA'!$L$41,"-")   <- as written in O58  (pattern 4 of 13 in this row)  fmt 0%
        values: O=-0.08633046559, Q=0.05690338704
    R,T  =IFERROR((R40-'Simple CEA'!$M$41)/'Simple CEA'!$M$41,"-")   <- as written in R58  (pattern 5 of 13 in this row)  fmt 0%
        values: R=-0.09436134473, T=0.05955693963
    U,W  =IFERROR((U40-'Simple CEA'!$N$41)/'Simple CEA'!$N$41,"-")   <- as written in U58  (pattern 6 of 13 in this row)  fmt 0%
        values: U=-0.08979101212, W=0.0631923556
    X,Z  =IFERROR((X40-'Simple CEA'!$O$41)/'Simple CEA'!$O$41,"-")   <- as written in X58  (pattern 7 of 13 in this row)  fmt 0%
        values: X=-0.08686481329, Z=0.06557669774
    AA,AC  =IFERROR((AA40-'Simple CEA'!$P$41)/'Simple CEA'!$P$41,"-")   <- as written in AA58  (pattern 8 of 13 in this row)  fmt 0%
        values: AA=-0.09562708404, AC=0.0549944958
    AD,AF  =IFERROR((AD40-'Simple CEA'!$Q$41)/'Simple CEA'!$Q$41,"-")   <- as written in AD58  (pattern 9 of 13 in this row)  fmt 0%
        values: AD=-0.08448715126, AF=0.06506978812
    AG,AI  =IFERROR((AG40-'Simple CEA'!$S$41)/'Simple CEA'!$S$41,"-")   <- as written in AG58  (pattern 10 of 13 in this row)  fmt 0%
        values: AG=-0.09300150791, AI=0.04458134573
    AJ,AL  =IFERROR((AJ40-'Simple CEA'!$AK$41)/'Simple CEA'!$AK$41,"-")   <- as written in AJ58  (pattern 11 of 13 in this row)  fmt 0%
        values: AJ=-0.07893598819, AL=0.06706760655
    AM,AO  =IFERROR((AM40-'Simple CEA'!$AR$41)/'Simple CEA'!$AR$41,"-")   <- as written in AM58  (pattern 12 of 13 in this row)  fmt 0%
        values: AM=-0.07816477846, AO=0.0624768113
    AP,AR  =IFERROR((AP40-'Simple CEA'!$AS$41)/'Simple CEA'!$AS$41,"-")   <- as written in AP58  (pattern 13 of 13 in this row)  fmt 0%
        values: AP=-0.08100082909, AR=0.05958359251
[60] A="Uncertainty level about each input"
[62] C="Under-five mortality benefits"
[63] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP  =IFERROR((F9-G9)/G9,"-")   <- as written in F63  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.2244254285, I=-0.2244254285, L=-0.2244254285, O=-0.2244254285, R=-0.2244254285, U=-0.2244254285, X=-0.2244254285, AA=-0.2244254285, AD=-0.2244254285, AG=-0.2244254285, AJ=-0.2244254285, AM=-0.2244254285, AP=-0.2244254285
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR  =IFERROR((H9-G9)/G9,"-")   <- as written in H63  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2221175066, K=0.2221175066, N=0.2221175066, Q=0.2221175066, T=0.2221175066, W=0.2221175066, Z=0.2221175066, AC=0.2221175066, AF=0.2221175066, AI=0.2221175066, AL=0.2221175066, AO=0.2221175066, AR=0.2221175066
[64] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP  =IFERROR((F10-G10)/G10,"-")   <- as written in F64  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.1653647456, I=-0.09775832464, L=-0.1101150595, O=-0.07842746977, R=-0.1214427139, U=-0.1726457919, X=-0.2638985795, AA=-0.3829918119, AD=-0.1935238593, AG=-0.05264623036, AJ=-0.1126799269, AM=-0.07791216507, AP=-0.07914604231
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR  =IFERROR((H10-G10)/G10,"-")   <- as written in H64  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.1711817279, K=0.1159304932, N=0.1405567547, Q=0.0922341099, T=0.1459442863, W=0.1919509778, Z=0.3049070637, AC=0.4529547655, AF=0.2170458123, AI=0.05379801341, AL=0.1372693895, AO=0.0928448414, AR=0.08930285239
[65] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP  =IFERROR((F11-G11)/G11,"-")   <- as written in F65  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.3872501195, I=-0.3970998098, L=-0.3430057722, O=-0.4308857604, R=-0.4378612071, U=-0.355712175, X=-0.4183904101, AA=-0.3801325903, AD=-0.3572738352, AG=-0.4478333666, AJ=-0.4064408542, AM=-0.4198559213, AP=-0.4292636972
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR  =IFERROR((H11-G11)/G11,"-")   <- as written in H65  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.3097322243, K=0.3055448971, N=0.3221397487, Q=0.3576460174, T=0.3132519035, W=0.3629165529, Z=0.3116719773, AC=0.3149614468, AF=0.289324174, AI=0.3237531954, AL=0.3721237395, AO=0.3095368415, AR=0.377536312
[66] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP  =IFERROR((F12-G12)/G12,"-")   <- as written in F66  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.2812674437, I=-0.2949194522, L=-0.2666409786, O=-0.2840865321, R=-0.2852578666, U=-0.2752823095, X=-0.2762473639, AA=-0.2845165462, AD=-0.2761138291, AG=-0.2874264066, AJ=-0.2915734638, AM=-0.2961646489, AP=-0.2809929215
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR  =IFERROR((H12-G12)/G12,"-")   <- as written in H66  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2861529955, K=0.2577112474, N=0.2833782875, Q=0.281108311, T=0.2749454271, W=0.282192837, Z=0.280485433, AC=0.2803388121, AF=0.2807216869, AI=0.2710772207, AL=0.2636797673, AO=0.2708138283, AR=0.2720894466
[67]
    F,H  =ABS(AVERAGE(F75,I75,L75,O75,R75,U75,X75,AA75,AD75,AG75,AJ75,AM75,AP75))   <- as written in F67  fmt 0%
        values: F=0.8571428571, H=0.5714285714
[68] C="Adjustments for other benefits"
    G  =AVERAGE(F67,H67)   <- as written in G68  fmt 0.0%
        values: G=0.7142857143
[69] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP  =IFERROR((F15-G15)/G15,"-")   <- as written in F69  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.6590533322, I=-0.691819581, L=-0.6409217677, O=-0.6641960359, R=-0.6860228496, U=-0.6276442131, X=-0.6352491713, AA=-0.6357631553, AD=-0.6820041958, AG=-0.7123744568, AJ=-0.6176134393, AM=-0.6650994955, AP=-0.5782072558
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR  =IFERROR((H15-G15)/G15,"-")   <- as written in H69  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.5001653384, K=0.5409020952, N=0.5342433563, Q=0.5297736143, T=0.4913914646, W=0.4894231475, Z=0.4870610707, AC=0.4873004493, AF=0.4839804197, AI=0.5203064429, AL=0.4530689306, AO=0.5256578538, AR=0.4429751777
[70] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP  =IFERROR((F16-G16)/G16,"-")   <- as written in F70  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.8046391728, I=-0.8092507753, L=-0.8027851904, O=-0.8085687674, R=-0.8107704771, U=-0.7978828153, X=-0.7970785723, AA=-0.8004615386, AD=-0.8063032774, AG=-0.810857318, AJ=-0.8338862232, AM=-0.8079940392, AP=-0.8285087665
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR  =IFERROR((H16-G16)/G16,"-")   <- as written in H70  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1.344329927, K=1.288990696, N=1.287691791, Q=1.297174792, T=1.270754275, W=1.344559343, Z=1.353888561, AC=1.314646152, AF=1.324360671, AI=1.269712184, AL=1.325592876, AO=1.30407153, AR=1.315131653
[71] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP  =IFERROR((F17-G17)/G17,"-")   <- as written in F71  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.2542827753, I=-0.3381696543, L=-0.3823613184, O=-0.33131817, R=-0.3836384456, U=-0.3568158238, X=-0.4975125111, AA=-1, AD=-0.4024415442, AG=-0.3141920475, AJ=-0.347767265, AM=-0.3089676561, AP=-0.3058541409
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR  =IFERROR((H17-G17)/G17,"-")   <- as written in H71  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.8642930618, K=0.3236606913, N=0.5440967039, Q=0.33736366, T=0.4381769603, W=0.6079604405, Z=0.5074624668, AC=0.6286276649, AF=0.7926753675, AI=0.2573145796, AL=0.434912017, AO=0.3820646877, AR=0.2891280241
[73] C="Additional adjustments"
[74] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP  =IFERROR((F20-G20)/G20,"-")   <- as written in F74  (pattern 1 of 2 in this row)  fmt 0%
        values: F=-0.5731707317, I=-0.5731707317, L=-0.5731707317, O=-0.5731707317, R=-0.5731707317, U=-0.5731707317, X=-0.5731707317, AA=-0.5731707317, AD=-0.5731707317, AG=-0.5731707317, AJ=-0.5731707317, AM=-0.5731707317, AP=-0.5731707317
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR  =IFERROR((H20-G20)/G20,"-")   <- as written in H74  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.5243902439, K=0.5243902439, N=0.5243902439, Q=0.5243902439, T=0.5243902439, W=0.5243902439, Z=0.5243902439, AC=0.5243902439, AF=0.5243902439, AI=0.5243902439, AL=0.5243902439, AO=0.5243902439, AR=0.5243902439
[75] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP  =IFERROR((F21-G21)/G21,"-")   <- as written in F75  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.8571428571, I=0.8571428571, L=0.8571428571, O=0.8571428571, R=0.8571428571, U=0.8571428571, X=0.8571428571, AA=0.8571428571, AD=0.8571428571, AG=0.8571428571, AJ=0.8571428571, AM=0.8571428571, AP=0.8571428571
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR  =IFERROR((H21-G21)/G21,"-")   <- as written in H75  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.5714285714, K=-0.5714285714, N=-0.5714285714, Q=-0.5714285714, T=-0.5714285714, W=-0.5714285714, Z=-0.5714285714, AC=-0.5714285714, AF=-0.5714285714, AI=-0.5714285714, AL=-0.5714285714, AO=-0.5714285714, AR=-0.5714285714
[76] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP  =IFERROR((F22-G22)/G22,"-")   <- as written in F76  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.7981338161, I=0.9298151533, L=0.8192277982, O=0.9311696985, R=0.8825711899, U=0.8143263528, X=0.7722567583, AA=0.8468128852, AD=0.7605472923, AG=1.177576234, AJ=0.7621620879, AM=0.8005634273, AP=0.8550732335
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR  =IFERROR((H22-G22)/G22,"-")   <- as written in H76  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.5769096903, K=-0.5459258463, N=-0.5719464004, Q=-0.6137660603, T=-0.557042073, W=-0.5730996817, Z=-0.5829984098, AC=-0.4869964208, AF=-0.5857535783, AI=-0.5644847531, AL=-0.6475675824, AO=-0.6398873145, AR=-0.6289853533
[78] A="Ratio of difference in cost-effectiveness value to difference in input value"
[80] C="Under-five mortality benefits"
[81] E="Cost per child reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  =IFERROR(ABS(F45)/ABS(F63),"-")   <- as written in F81  fmt #,##0.0
        values: F=1.289366667, H=0.8182519231, I=1.289366667, K=0.8182519231, L=1.289366667, N=0.8182519231, O=1.289366667, Q=0.8182519231, R=1.289366667, T=0.8182519231, U=1.289366667, W=0.8182519231, X=1.289366667, Z=0.8182519231, AA=1.289366667, AC=0.8182519231, AD=1.289366667, AF=0.8182519231, AG=1.289366667, AI=0.8182519231, AJ=1.289366667, AL=0.8182519231, AM=1.289366667, AO=0.8182519231, AP=1.289366667, AR=0.8182519231
[82] E="Proportion of reached children who would be vaccinated in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  =IFERROR(ABS(F46)/ABS(F64),"-")   <- as written in F82  fmt #,##0.0
        values: F=2.888621452, H=2.888621452, I=5.343019182, K=5.343019182, L=3.946967423, N=3.946967423, O=7.259851492, Q=7.259851492, R=3.659365353, T=3.659365353, U=2.485736422, W=2.485736422, X=1.485977336, Z=1.485977336, AA=1.009745056, AC=1.009745056, AD=2.144448987, AF=2.144448987, AG=15.51772457, AI=15.51772457, AJ=4.004058805, AL=4.004058805, AM=7.226475563, AO=7.226475563, AP=8.130568386, AR=8.130568386
[83] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  =IFERROR(ABS(F47)/ABS(F65),"-")   <- as written in F83  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=1, Q=1, R=1, T=1, U=1, W=1, X=1, Z=1, AA=1, AC=1, AD=1, AF=1, AG=1, AI=1, AJ=1, AL=1, AM=1, AO=1, AP=1, AR=1
[84] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  =IFERROR(ABS(F48)/ABS(F66),"-")   <- as written in F84  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=1, Q=1, R=1, T=1, U=1, W=1, X=1, Z=1, AA=1, AC=1, AD=1, AF=1, AG=1, AI=1, AJ=1, AL=1, AM=1, AO=1, AP=1, AR=1
[86] C="Adjustments for other benefits"
[87] E="Adjustment to account for mortalities averted after age 5" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  =IFERROR(ABS(F51)/ABS(F69),"-")   <- as written in F87  fmt #,##0.0
        values: F=0.2267847958, H=0.2267847958, I=0.2060897358, K=0.2060897358, L=0.2345024613, N=0.2345024613, O=0.2113648711, Q=0.2113648711, R=0.2030574614, T=0.2030574614, U=0.2587807355, W=0.2587807355, X=0.2627585291, Z=0.2627585291, AA=0.2478126175, AC=0.2478126175, AD=0.2205905038, AF=0.2205905038, AG=0.1957354594, AI=0.1957354594, AJ=0.2817501625, AL=0.2817501625, AM=0.2118142931, AO=0.2118142931, AP=0.3105626894, AR=0.3105626894
[88] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  =IFERROR(ABS(F52)/ABS(F70),"-")   <- as written in F88  fmt #,##0.0
        values: F=0.2037815105, H=0.2037815105, I=0.2076849886, K=0.2076849886, L=0.2022532553, N=0.2022532553, O=0.2070983089, Q=0.2070983089, R=0.2090043043, T=0.2090043043, U=0.1983204757, W=0.1983204757, X=0.1976898535, Z=0.1976898535, AA=0.2003699138, AC=0.2003699138, AD=0.2051730506, AF=0.2051730506, AG=0.2090802009, AI=0.2090802009, AJ=0.1940675709, AL=0.1940675709, AM=0.2066064812, AO=0.2066064812, AP=0.1891331349, AR=0.1891331349
[89] E="Adjustment to account for consumption benefits" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  =IFERROR(ABS(F53)/ABS(F71),"-")   <- as written in F89  fmt #,##0.0
        values: F=0.02611930273, H=0.02611930273, I=0.05699383084, K=0.05699383084, L=0.03136572573, N=0.03136572573, O=0.1068544698, Q=0.1068544698, R=0.04641365161, T=0.04641365161, U=0.03015753499, W=0.03015753499, X=0.01951267146, Z=0.01951267146, AA=0.01213130195, AC=0.01213130195, AD=0.01645932157, AF=0.01645932157, AG=0.1489188579, AI=0.1489188579, AJ=0.07120146571, AL=0.07120146571, AM=0.07989003468, AO=0.07989003468, AP=0.09160554777, AR=0.09160554777
[91] C="Additional adjustments"
[92] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  =IFERROR(ABS(F56)/ABS(F74),"-")   <- as written in F92  fmt #,##0.0
        values: F=0.2469879518, H=0.2469879518, I=0.2469879518, K=0.2469879518, L=0.2469879518, N=0.2469879518, O=0.2469879518, Q=0.2469879518, R=0.2469879518, T=0.2469879518, U=0.2469879518, W=0.2469879518, X=0.2469879518, Z=0.2469879518, AA=0.2469879518, AC=0.2469879518, AD=0.2469879518, AF=0.2469879518, AG=0.2469879518, AI=0.2469879518, AJ=0.2469879518, AL=0.2469879518, AM=0.2469879518, AO=0.2469879518, AP=0.2469879518, AR=0.2469879518
[93] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  =IFERROR(ABS(F57)/ABS(F75),"-")   <- as written in F93  fmt #,##0.0
        values: F=0.0752688172, H=0.0752688172, I=0.0752688172, K=0.0752688172, L=0.0752688172, N=0.0752688172, O=0.0752688172, Q=0.0752688172, R=0.0752688172, T=0.0752688172, U=0.0752688172, W=0.0752688172, X=0.0752688172, Z=0.0752688172, AA=0.0752688172, AC=0.0752688172, AD=0.0752688172, AF=0.0752688172, AG=0.0752688172, AI=0.0752688172, AJ=0.0752688172, AL=0.0752688172, AM=0.0752688172, AO=0.0752688172, AP=0.0752688172, AR=0.0752688172
[94] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR  =IFERROR(ABS(F58)/ABS(F76),"-")   <- as written in F94  fmt #,##0.0
        values: F=0.1097333682, H=0.1097333682, I=0.1032490104, K=0.1032490104, L=0.1080151578, N=0.1080151578, O=0.09271185019, Q=0.09271185019, R=0.1069164117, T=0.1069164117, U=0.1102641611, W=0.1102641611, X=0.1124817781, Z=0.1124817781, AA=0.1129258727, AC=0.1129258727, AD=0.1110873079, AF=0.1110873079, AG=0.07897705914, AI=0.07897705914, AJ=0.1035685052, AL=0.1035685052, AM=0.09763720875, AO=0.09763720875, AP=0.09472969791, AR=0.09472969791
```
