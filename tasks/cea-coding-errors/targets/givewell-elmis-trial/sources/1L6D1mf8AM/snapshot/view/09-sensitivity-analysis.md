# Sensitivity analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="Helen Keller International" | AA="Helen Keller International" | AY="Helen Keller International" | CO="Nutrition International"
[2] F="Burkina Faso" | I="Cameroon" | L="Côte d'Ivoire" | O="DRC" | R="Guinea" | U="Madagascar" | X="Mali" | AA="Niger" | AD="Nigeria" | AG="Nigeria" | AJ="Nigeria" | AM="Nigeria" | AP="Nigeria" | AS="Nigeria" | AV="Nigeria" | AY="Nigeria" | BB="Nigeria" | BE="Nigeria" | BH="Nigeria" | BK="Nigeria" | BN="Nigeria" | BQ="Nigeria" | BT="Nigeria" | BW="Nigeria" | BZ="Nigeria" | CC="Nigeria" | CF="Nigeria" | CI="Nigeria" | CL="Nigeria" | CO="Angola" | CR="Chad" | CU="Togo" | CX="Uganda"
[3] A="Simple CEA" | AD="Adamawa" | AG="Akwa Ibom" | AJ="Anambra" | AM="Benue" | AP="Delta" | AS="Ebonyi" | AV="Edo" | AY="Ekiti" | BB="Imo" | BE="Kogi" | BH="Nasarawa" | BK="Ogun" | BN="Osun" | BQ="Rivers" | BT="Taraba" | BW="Kaduna" | BZ="Niger" | CC="Plateau" | CF="Sokoto" | CI="Kebbi" | CL="FCT (Abuja)"
[4] F="25th" | G="Best guess" | H="75th" | I="25th" | J="Best guess" | K="75th" | L="25th" | M="Best guess" | N="75th" | O="25th" | P="Best guess" | Q="75th" | R="25th" | S="Best guess" | T="75th" | U="25th" | V="Best guess" | W="75th" | X="25th" | Y="Best guess" | Z="75th" | AA="25th" | AB="Best guess" | AC="75th" | AD="25th" | AE="Best guess" | AF="75th" | AG="25th" | AH="Best guess" | AI="75th" | AJ="25th" | AK="Best guess" | AL="75th" | AM="25th" | AN="Best guess" | AO="75th" | AP="25th" | AQ="Best guess" | AR="75th" | AS="25th" | AT="Best guess" | AU="75th" | AV="25th" | AW="Best guess" | AX="75th" | AY="25th" | AZ="Best guess" | BA="75th" | BB="25th" | BC="Best guess" | BD="75th" | BE="25th" | BF="Best guess" | BG="75th" | BH="25th" | BI="Best guess" | BJ="75th" | BK="25th" | BL="Best guess" | BM="75th" | BN="25th" | BO="Best guess" | BP="75th" | BQ="25th" | BR="Best guess" | BS="75th" | BT="25th" | BU="Best guess" | BV="75th" | BW="25th" | BX="Best guess" | BY="75th" | BZ="25th" | CA="Best guess" | CB="75th" | CC="25th" | CD="Best guess" | CE="75th" | CF="25th" | CG="Best guess" | CH="75th" | CI="25th" | CJ="Best guess" | CK="75th" | CL="25th" | CM="Best guess" | CN="75th" | CO="25th" | CP="Best guess" | CQ="75th" | CR="25th" | CS="Best guess" | CT="75th" | CU="25th" | CV="Best guess" | CW="75th" | CX="25th" | CY="Best guess" | CZ="75th"
[5] A="Uncertainty level about each input"
[7] C="Under-five mortality benefits"
[8] E="Cost per person under age five reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  entered values: F=-0.55, H=0.5, I=-0.55, K=0.8, L=-0.55, N=0.8, O=-0.35, Q=0.8, R=-0.55, T=0.7, U=-0.55, W=0.8, X=-0.55, Z=0.8, AA=-0.2, AC=0.8, AD=-0.45, AF=0.8, AG=-0.45, AI=0.8, AJ=-0.45, AL=0.8, AM=-0.45, AO=0.8, AP=-0.45, AR=0.8, AS=-0.45, AU=0.8, AV=-0.45, AX=0.8, AY=-0.45, BA=0.75, BB=-0.45, BD=0.8, BE=-0.45, BG=0.8, BH=-0.35, BJ=0.75, BK=-0.45, BM=0.8, BN=-0.45, BP=0.8, BQ=-0.45, BS=0.8, BT=-0.45, BV=0.8, BW=-0.4, BY=0.8, BZ=-0.45, CB=0.8, CC=-0.45, CE=0.8, CF=-0.45, CH=0.8, CI=-0.45, CK=0.8, CL=-0.4, CN=0.8, CO=-0.55, CQ=0.8, CR=-0.55, CT=0.8, CU=-0.55, CW=0.8, CX=-0.55, CZ=0.8  fmt 0%
[9] E="Proportion of reached children who would have received VAS in the absence of the program" [note] | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  entered values: F=-0.4, H=0.4, I=-0.35, K=0.4, L=-0.4, N=0.4, O=-0.25, Q=0.4, R=-0.2, T=0.4, U=-0.25, W=0.25, X=-0.3, Z=0.4, AA=0, AC=0.4, AD=-0.35, AF=0.35, AG=-0.35, AI=0.35, AJ=-0.35, AL=0.35, AM=-0.35, AO=0.35, AP=-0.35, AR=0.35, AS=-0.35, AU=0.35, AV=-0.35, AX=0.35, AY=-0.35, BA=0.35, BB=-0.35, BD=0.35, BE=-0.35, BG=0.35, BH=-0.35, BJ=0.35, BK=-0.35, BM=0.35, BN=-0.35, BP=0.35, BQ=-0.35, BS=0.35, BT=-0.35, BV=0.35, BW=-0.25, BY=0.25, BZ=-0.25, CB=0.25, CC=-0.25, CE=0.25, CF=-0.25, CH=0.25, CI=-0.25, CK=0.25, CL=-0.25, CN=0.25, CO=-0.4, CQ=0.4, CR=-0.4, CT=0.8, CU=-0.4, CW=0.4, CX=-0.4, CZ=0.4  fmt 0%
[10] E="Mortality rate among people under age five" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  entered values: F=-0.25, H=0.25, I=-0.25, K=0.25, L=-0.25, N=0.25, O=-0.25, Q=0.25, R=-0.25, T=0.25, U=-0.25, W=0.25, X=-0.25, Z=0.25, AA=-0.25, AC=0.25, AD=-0.25, AF=0.25, AG=-0.25, AI=0.25, AJ=-0.25, AL=0.25, AM=-0.25, AO=0.25, AP=-0.25, AR=0.25, AS=-0.25, AU=0.25, AV=-0.25, AX=0.25, AY=-0.25, BA=0.25, BB=-0.25, BD=0.25, BE=-0.25, BG=0.25, BH=-0.25, BJ=0.25, BK=-0.25, BM=0.25, BN=-0.25, BP=0.25, BQ=-0.25, BS=0.25, BT=-0.25, BV=0.25, BW=-0.25, BY=0.25, BZ=-0.25, CB=0.25, CC=-0.25, CE=0.25, CF=-0.25, CH=0.25, CI=-0.25, CK=0.25, CL=-0.25, CN=0.25, CO=-0.25, CQ=0.25, CR=-0.25, CT=0.25, CU=-0.25, CW=0.25, CX=-0.25, CZ=0.25  fmt 0%
[11] E="Effect of VAS on under-five mortality" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  entered values: F=-0.8, H=0.75, I=-0.8, K=0.75, L=-0.8, N=0.75, O=-0.8, Q=0.75, R=-0.8, T=0.75, U=-0.8, W=0.75, X=-0.8, Z=0.75, AA=-0.8, AC=0.75, AD=-0.8, AF=0.75, AG=-0.8, AI=0.75, AJ=-0.8, AL=0.75, AM=-0.8, AO=0.75, AP=-0.8, AR=0.75, AS=-0.8, AU=0.75, AV=-0.8, AX=0.75, AY=-0.8, BA=0.75, BB=-0.8, BD=0.75, BE=-0.8, BG=0.75, BH=-0.8, BJ=0.75, BK=-0.8, BM=0.75, BN=-0.8, BP=0.75, BQ=-0.8, BS=0.75, BT=-0.8, BV=0.75, BW=-0.8, BY=0.75, BZ=-0.8, CB=0.75, CC=-0.8, CE=0.75, CF=-0.8, CH=0.75, CI=-0.8, CK=0.75, CL=-0.8, CN=0.75, CO=-0.8, CQ=0.8, CR=-0.8, CT=0.75, CU=-0.8, CW=0.8, CX=-0.8, CZ=0.8  fmt 0%
[13] C="Adjustments for other benefits"
[14] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  entered values: F=-0.8, H=1.45, I=-0.8, K=1.45, L=-0.8, N=1.45, O=-0.8, Q=1.45, R=-0.8, T=1.45, U=-0.8, W=1.45, X=-0.8, Z=1.45, AA=-0.8, AC=1.45, AD=-0.8, AF=1.45, AG=-0.8, AI=1.45, AJ=-0.8, AL=1.45, AM=-0.8, AO=1.45, AP=-0.8, AR=1.45, AS=-0.8, AU=1.45, AV=-0.8, AX=1.45, AY=-0.8, BA=1.45, BB=-0.8, BD=1.45, BE=-0.8, BG=1.45, BH=-0.8, BJ=1.45, BK=-0.8, BM=1.45, BN=-0.8, BP=1.45, BQ=-0.8, BS=1.45, BT=-0.8, BV=1.45, BW=-0.8, BY=1.45, BZ=-0.8, CB=1.45, CC=-0.8, CE=1.45, CF=-0.8, CH=1.45, CI=-0.8, CK=1.45, CL=-0.8, CN=1.45, CO=-1, CQ=1, CR=-0.8, CT=1.45, CU=-1, CW=1, CX=-1, CZ=1  fmt 0%
[16] C="Additional adjustments"
[17] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  entered values: F=-0.3, H=0.25, I=-0.3, K=0.25, L=-0.3, N=0.25, O=-0.3, Q=0.25, R=-0.3, T=0.25, U=-0.3, W=0.25, X=-0.3, Z=0.25, AA=-0.3, AC=0.25, AD=-0.3, AF=0.25, AG=-0.3, AI=0.25, AJ=-0.3, AL=0.25, AM=-0.3, AO=0.25, AP=-0.3, AR=0.25, AS=-0.3, AU=0.25, AV=-0.3, AX=0.25, AY=-0.3, BA=0.25, BB=-0.3, BD=0.25, BE=-0.3, BG=0.25, BH=-0.3, BJ=0.25, BK=-0.3, BM=0.25, BN=-0.3, BP=0.25, BQ=-0.3, BS=0.25, BT=-0.3, BV=0.25, BW=-0.3, BY=0.25, BZ=-0.3, CB=0.25, CC=-0.3, CE=0.25, CF=-0.3, CH=0.25, CI=-0.3, CK=0.25, CL=-0.3, CN=0.25, CO=-0.3, CQ=0.3, CR=-0.3, CT=0.25, CU=-0.3, CW=0.3, CX=-0.3, CZ=0.3  fmt 0%
[18] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  entered values: F=0.8, H=-0.55, I=0.8, K=-0.55, L=0.8, N=-0.55, O=0.8, Q=-0.55, R=0.8, T=-0.55, U=0.8, W=-0.55, X=0.8, Z=-0.55, AA=0.8, AC=-0.55, AD=0.8, AF=-0.55, AG=0.8, AI=-0.55, AJ=0.8, AL=-0.55, AM=0.8, AO=-0.55, AP=0.8, AR=-0.55, AS=0.8, AU=-0.55, AV=0.8, AX=-0.55, AY=0.8, BA=-0.55, BB=0.8, BD=-0.55, BE=0.8, BG=-0.55, BH=0.8, BJ=-0.55, BK=0.8, BM=-0.55, BN=0.8, BP=-0.55, BQ=0.8, BS=-0.55, BT=0.8, BV=-0.55, BW=0.8, BY=-0.55, BZ=0.8, CB=-0.55, CC=0.8, CE=-0.55, CF=0.8, CH=-0.55, CI=0.8, CK=-0.55, CL=0.8, CN=-0.55, CO=0.7, CQ=-0.7, CR=0.8, CT=-0.55, CU=0.7, CW=-0.7, CX=0.7, CZ=-0.7  fmt 0%
[19] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" [note] | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  entered values: F=0.5, H=-0.8, I=0.5, K=-0.8, L=0.5, N=-0.8, O=0.5, Q=-0.8, R=0.5, T=-0.8, U=0.5, W=-0.8, X=0.5, Z=-0.8, AA=0.5, AC=-0.8, AD=0.5, AF=-0.8, AG=0.5, AI=-0.8, AJ=0.5, AL=-0.8, AM=0.5, AO=-0.8, AP=0.5, AR=-0.8, AS=0.5, AU=-0.8, AV=0.5, AX=-0.8, AY=0.5, BA=-0.8, BB=0.5, BD=-0.8, BE=0.5, BG=-0.8, BH=0.5, BJ=-0.8, BK=0.5, BM=-0.8, BN=0.5, BP=-0.8, BQ=0.5, BS=-0.8, BT=0.5, BV=-0.8, BW=0.5, BY=-0.8, BZ=0.5, CB=-0.8, CC=0.5, CE=-0.8, CF=0.5, CH=-0.8, CI=0.5, CK=-0.8, CL=0.5, CN=-0.8, CO=0.65, CQ=-0.65, CR=0.15, CT=-0.8, CU=0.65, CW=-0.65, CX=0.65, CZ=-0.65  fmt 0%
[21] A="GiveWell's 25th and 75th percentile values for key inputs" [note]
[23] C="Under-five mortality benefits"
[24] E="Cost per person under age five reached"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN,BQ,BT,BW,BZ,CC,CF,CI,CL,CO,CR,CU,CX  =G24*(1+F8)   <- as written in F24  (pattern 1 of 35 in this row)  fmt "$"#,##0.00
        values: F=1.054107507, I=0.7767442718, L=0.5498738895, O=0.502254294, R=0.9187890026, U=0.5297149325, X=0.5573932143, AA=0.4905068066, AD=0.5833932075, AG=0.5621, AJ=0.5421966784, AM=0.6063394194, AP=0.5421966784, AS=0.7332931294, AV=0.5421966784, AY=0.72072, BB=0.5421966784, BE=0.5421966784, BH=0.5098808309, BK=0.5421966784, BN=0.5421966784, BQ=0.5421966784, BT=0.6564460567, BW=0.4929137901, BZ=0.4970183631, CC=0.544982697, CF=0.5567518996, CI=0.5720092397, CL=0.5002248395, CO=0.9613674, CR=0.6111, CU=0.686385, CX=0.6409116
    G  ='Simple CEA'!$I10   <- as written in G24  (pattern 2 of 35 in this row)  fmt "$"#,##0.00
        values: G=2.342461127
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP,BS,BV,BY,CB,CE,CH,CK,CN,CQ,CT,CW,CZ  =G24*(1+H8)   <- as written in H24  (pattern 3 of 35 in this row)  fmt "$"#,##0.00
        values: H=3.513691691, K=3.106977087, N=2.199495558, Q=1.390858045, T=3.470980677, W=2.11885973, Z=2.229572857, AC=1.103640315, AF=1.909286861, AI=1.8396, AL=1.774461857, AO=1.984383554, AR=1.774461857, AU=2.399868424, AX=1.774461857, BA=2.2932, BD=1.774461857, BG=1.774461857, BJ=1.372756083, BM=1.774461857, BP=1.774461857, BS=1.774461857, BV=2.148368913, BY=1.47874137, CB=1.626605552, CE=1.783579736, CH=1.822097126, CK=1.872030239, CN=1.500674519, CQ=3.8454696, CT=2.4444, CW=2.74554, CZ=2.5636464
    J  ='Simple CEA'!$J10   <- as written in J24  (pattern 4 of 35 in this row)  fmt "$"#,##0.00
        values: J=1.726098382
    M  ='Simple CEA'!$K10   <- as written in M24  (pattern 5 of 35 in this row)  fmt "$"#,##0.00
        values: M=1.221941977
    P  ='Simple CEA'!$L10   <- as written in P24  (pattern 6 of 35 in this row)  fmt "$"#,##0.00
        values: P=0.7726989139
    S  ='Simple CEA'!$M10   <- as written in S24  (pattern 7 of 35 in this row)  fmt "$"#,##0.00
        values: S=2.041753339
    V  ='Simple CEA'!$N10   <- as written in V24  (pattern 8 of 35 in this row)  fmt "$"#,##0.00
        values: V=1.177144295
    Y  ='Simple CEA'!$O10   <- as written in Y24  (pattern 9 of 35 in this row)  fmt "$"#,##0.00
        values: Y=1.238651587
    AB  ='Simple CEA'!$P10   <- as written in AB24  (pattern 10 of 35 in this row)  fmt "$"#,##0.00
        values: AB=0.6131335083
    AE  ='Simple CEA'!$Q10   <- as written in AE24  (pattern 11 of 35 in this row)  fmt "$"#,##0.00
        values: AE=1.060714923
    AH  ='Simple CEA'!$R10   <- as written in AH24  (pattern 12 of 35 in this row)  fmt "$"#,##0.00
        values: AH=1.022
    AK  ='Simple CEA'!$S10   <- as written in AK24  (pattern 13 of 35 in this row)  fmt "$"#,##0.00
        values: AK=0.9858121425
    AN  ='Simple CEA'!$T10   <- as written in AN24  (pattern 14 of 35 in this row)  fmt "$"#,##0.00
        values: AN=1.102435308
    AQ  ='Simple CEA'!$U10   <- as written in AQ24  (pattern 15 of 35 in this row)  fmt "$"#,##0.00
        values: AQ=0.9858121425
    AT  ='Simple CEA'!$V10   <- as written in AT24  (pattern 16 of 35 in this row)  fmt "$"#,##0.00
        values: AT=1.333260235
    AW  ='Simple CEA'!$W10   <- as written in AW24  (pattern 17 of 35 in this row)  fmt "$"#,##0.00
        values: AW=0.9858121425
    AZ  ='Simple CEA'!$X10   <- as written in AZ24  (pattern 18 of 35 in this row)  fmt "$"#,##0.00
        values: AZ=1.3104
    BC  ='Simple CEA'!$Y10   <- as written in BC24  (pattern 19 of 35 in this row)  fmt "$"#,##0.00
        values: BC=0.9858121425
    BF  ='Simple CEA'!$Z10   <- as written in BF24  (pattern 20 of 35 in this row)  fmt "$"#,##0.00
        values: BF=0.9858121425
    BI  ='Simple CEA'!$AA10   <- as written in BI24  (pattern 21 of 35 in this row)  fmt "$"#,##0.00
        values: BI=0.7844320475
    BL  ='Simple CEA'!$AB10   <- as written in BL24  (pattern 22 of 35 in this row)  fmt "$"#,##0.00
        values: BL=0.9858121425
    BO  ='Simple CEA'!$AC10   <- as written in BO24  (pattern 23 of 35 in this row)  fmt "$"#,##0.00
        values: BO=0.9858121425
    BR  ='Simple CEA'!$AD10   <- as written in BR24  (pattern 24 of 35 in this row)  fmt "$"#,##0.00
        values: BR=0.9858121425
    BU  ='Simple CEA'!$AE10   <- as written in BU24  (pattern 25 of 35 in this row)  fmt "$"#,##0.00
        values: BU=1.193538285
    BX  ='Simple CEA'!$AF10   <- as written in BX24  (pattern 26 of 35 in this row)  fmt "$"#,##0.00
        values: BX=0.8215229835
    CA  ='Simple CEA'!$AG10   <- as written in CA24  (pattern 27 of 35 in this row)  fmt "$"#,##0.00
        values: CA=0.9036697511
    CD  ='Simple CEA'!$AH10   <- as written in CD24  (pattern 28 of 35 in this row)  fmt "$"#,##0.00
        values: CD=0.9908776309
    CG  ='Simple CEA'!$AI10   <- as written in CG24  (pattern 29 of 35 in this row)  fmt "$"#,##0.00
        values: CG=1.012276181
    CJ  ='Simple CEA'!$AJ10   <- as written in CJ24  (pattern 30 of 35 in this row)  fmt "$"#,##0.00
        values: CJ=1.040016799
    CM  ='Simple CEA'!$AK10   <- as written in CM24  (pattern 31 of 35 in this row)  fmt "$"#,##0.00
        values: CM=0.8337080659
    CP  ='Simple CEA'!$AL10   <- as written in CP24  (pattern 32 of 35 in this row)  fmt "$"#,##0.00
        values: CP=2.136372
    CS  ='Simple CEA'!$AM10   <- as written in CS24  (pattern 33 of 35 in this row)  fmt "$"#,##0.00
        values: CS=1.358
    CV  ='Simple CEA'!$AN10   <- as written in CV24  (pattern 34 of 35 in this row)  fmt "$"#,##0.00
        values: CV=1.5253
    CY  ='Simple CEA'!$AO10   <- as written in CY24  (pattern 35 of 35 in this row)  fmt "$"#,##0.00
        values: CY=1.424248
[25] E="Proportion of reached children who would have received VAS in the absence of the program"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN,BQ,BT,BW,BZ,CC,CF,CI,CL,CO,CR,CU,CX  =G25*(1+F9)   <- as written in F25  (pattern 1 of 35 in this row)  fmt 0%
        values: F=0.174, I=0.14625, L=0.24, O=0.15, R=0.1464, U=0.2475, X=0.1498, AA=0.15, AD=0.2968333333, AG=0.2968333333, AJ=0.2968333333, AM=0.2968333333, AP=0.2968333333, AS=0.2968333333, AV=0.2968333333, AY=0.2968333333, BB=0.2968333333, BE=0.2968333333, BH=0.2968333333, BK=0.2968333333, BN=0.2968333333, BQ=0.2968333333, BT=0.2968333333, BW=0.3225, BZ=0.3, CC=0.3975, CF=0.285, CI=0.3225, CL=0.4275, CO=0.18, CR=0.06, CU=0.18, CX=0.18
    G  ='Simple CEA'!$I12   <- as written in G25  (pattern 2 of 35 in this row)  fmt 0%
        values: G=0.29
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP,BS,BV,BY,CB,CE,CH,CK,CN,CQ,CT,CW,CZ  =G25*(1+H9)   <- as written in H25  (pattern 3 of 35 in this row)  fmt 0%
        values: H=0.406, K=0.315, N=0.56, Q=0.28, T=0.2562, W=0.4125, Z=0.2996, AC=0.21, AF=0.6165, AI=0.6165, AL=0.6165, AO=0.6165, AR=0.6165, AU=0.6165, AX=0.6165, BA=0.6165, BD=0.6165, BG=0.6165, BJ=0.6165, BM=0.6165, BP=0.6165, BS=0.6165, BV=0.6165, BY=0.5375, CB=0.5, CE=0.6625, CH=0.475, CK=0.5375, CN=0.7125, CQ=0.42, CT=0.18, CW=0.42, CZ=0.42
    J  ='Simple CEA'!$J12   <- as written in J25  (pattern 4 of 35 in this row)  fmt 0%
        values: J=0.225
    M  ='Simple CEA'!$K12   <- as written in M25  (pattern 5 of 35 in this row)  fmt 0%
        values: M=0.4
    P  ='Simple CEA'!$L12   <- as written in P25  (pattern 6 of 35 in this row)  fmt 0%
        values: P=0.2
    S  ='Simple CEA'!$M12   <- as written in S25  (pattern 7 of 35 in this row)  fmt 0%
        values: S=0.183
    V  ='Simple CEA'!$N12   <- as written in V25  (pattern 8 of 35 in this row)  fmt 0%
        values: V=0.33
    Y  ='Simple CEA'!$O12   <- as written in Y25  (pattern 9 of 35 in this row)  fmt 0%
        values: Y=0.214
    AB  ='Simple CEA'!$P12   <- as written in AB25  (pattern 10 of 35 in this row)  fmt 0%
        values: AB=0.15
    AE  ='Simple CEA'!$Q12   <- as written in AE25  (pattern 11 of 35 in this row)  fmt 0%
        values: AE=0.4566666667
    AH  ='Simple CEA'!$R12   <- as written in AH25  (pattern 12 of 35 in this row)  fmt 0%
        values: AH=0.4566666667
    AK  ='Simple CEA'!$S12   <- as written in AK25  (pattern 13 of 35 in this row)  fmt 0%
        values: AK=0.4566666667
    AN  ='Simple CEA'!$T12   <- as written in AN25  (pattern 14 of 35 in this row)  fmt 0%
        values: AN=0.4566666667
    AQ  ='Simple CEA'!$U12   <- as written in AQ25  (pattern 15 of 35 in this row)  fmt 0%
        values: AQ=0.4566666667
    AT  ='Simple CEA'!$V12   <- as written in AT25  (pattern 16 of 35 in this row)  fmt 0%
        values: AT=0.4566666667
    AW  ='Simple CEA'!$W12   <- as written in AW25  (pattern 17 of 35 in this row)  fmt 0%
        values: AW=0.4566666667
    AZ  ='Simple CEA'!$X12   <- as written in AZ25  (pattern 18 of 35 in this row)  fmt 0%
        values: AZ=0.4566666667
    BC  ='Simple CEA'!$Y12   <- as written in BC25  (pattern 19 of 35 in this row)  fmt 0%
        values: BC=0.4566666667
    BF  ='Simple CEA'!$Z12   <- as written in BF25  (pattern 20 of 35 in this row)  fmt 0%
        values: BF=0.4566666667
    BI  ='Simple CEA'!$AA12   <- as written in BI25  (pattern 21 of 35 in this row)  fmt 0%
        values: BI=0.4566666667
    BL  ='Simple CEA'!$AB12   <- as written in BL25  (pattern 22 of 35 in this row)  fmt 0%
        values: BL=0.4566666667
    BO  ='Simple CEA'!$AC12   <- as written in BO25  (pattern 23 of 35 in this row)  fmt 0%
        values: BO=0.4566666667
    BR  ='Simple CEA'!$AD12   <- as written in BR25  (pattern 24 of 35 in this row)  fmt 0%
        values: BR=0.4566666667
    BU  ='Simple CEA'!$AE12   <- as written in BU25  (pattern 25 of 35 in this row)  fmt 0%
        values: BU=0.4566666667
    BX  ='Simple CEA'!$AF12   <- as written in BX25  (pattern 26 of 35 in this row)  fmt 0%
        values: BX=0.43
    CA  ='Simple CEA'!$AG12   <- as written in CA25  (pattern 27 of 35 in this row)  fmt 0%
        values: CA=0.4
    CD  ='Simple CEA'!$AH12   <- as written in CD25  (pattern 28 of 35 in this row)  fmt 0%
        values: CD=0.53
    CG  ='Simple CEA'!$AI12   <- as written in CG25  (pattern 29 of 35 in this row)  fmt 0%
        values: CG=0.38
    CJ  ='Simple CEA'!$AJ12   <- as written in CJ25  (pattern 30 of 35 in this row)  fmt 0%
        values: CJ=0.43
    CM  ='Simple CEA'!$AK12   <- as written in CM25  (pattern 31 of 35 in this row)  fmt 0%
        values: CM=0.57
    CP  ='Simple CEA'!$AL12   <- as written in CP25  (pattern 32 of 35 in this row)  fmt 0%
        values: CP=0.3
    CS  ='Simple CEA'!$AM12   <- as written in CS25  (pattern 33 of 35 in this row)  fmt 0%
        values: CS=0.1
    CV  ='Simple CEA'!$AN12   <- as written in CV25  (pattern 34 of 35 in this row)  fmt 0%
        values: CV=0.3
    CY  ='Simple CEA'!$AO12   <- as written in CY25  (pattern 35 of 35 in this row)  fmt 0%
        values: CY=0.3
[26] E="Mortality rate among people under age five"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN,BQ,BT,BW,BZ,CC,CF,CI,CL,CO,CR,CU,CX  =G26*(1+F10)   <- as written in F26  (pattern 1 of 35 in this row)  fmt 0.00%
        values: F=0.005935323263, I=0.005980815544, L=0.005241018637, O=0.006000516874, R=0.008279605895, U=0.004193576799, X=0.008539660545, AA=0.01082096044, AD=0.009077913012, AG=0.005995004098, AJ=0.003472058882, AM=0.004560643793, AP=0.004920909927, AS=0.004769765392, AV=0.005623666228, AY=0.005419687436, BB=0.004711461306, BE=0.006141601817, BH=0.006325583514, BK=0.003749771257, BN=0.003391708766, BQ=0.005797153427, BT=0.01056808416, BW=0.0107179196, BZ=0.008132840339, CC=0.005309479347, CF=0.01822890087, CI=0.01755143146, CL=0.004050059444, CO=0.004810099205, CR=0.01116026011, CU=0.004724654263, CX=0.004826970801
    G  ='Simple CEA'!$I14   <- as written in G26  (pattern 2 of 35 in this row)  fmt 0.00%
        values: G=0.00791376435
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP,BS,BV,BY,CB,CE,CH,CK,CN,CQ,CT,CW,CZ  =G26*(1+H10)   <- as written in H26  (pattern 3 of 35 in this row)  fmt 0.00%
        values: H=0.009892205438, K=0.009968025906, N=0.008735031062, Q=0.01000086146, T=0.01379934316, W=0.006989294665, Z=0.01423276757, AC=0.01803493407, AF=0.01512985502, AI=0.009991673497, AL=0.005786764804, AO=0.007601072989, AR=0.008201516545, AU=0.007949608987, AX=0.009372777046, BA=0.009032812393, BD=0.00785243551, BG=0.01023600303, BJ=0.01054263919, BM=0.006249618762, BP=0.005652847944, BS=0.009661922378, BV=0.0176134736, BY=0.01786319933, CB=0.0135547339, CE=0.008849132245, CH=0.03038150145, CK=0.02925238577, CN=0.006750099073, CQ=0.008016832009, CT=0.01860043352, CW=0.007874423771, CZ=0.008044951335
    J  ='Simple CEA'!$J14   <- as written in J26  (pattern 4 of 35 in this row)  fmt 0.00%
        values: J=0.007974420725
    M  ='Simple CEA'!$K14   <- as written in M26  (pattern 5 of 35 in this row)  fmt 0.00%
        values: M=0.00698802485
    P  ='Simple CEA'!$L14   <- as written in P26  (pattern 6 of 35 in this row)  fmt 0.00%
        values: P=0.008000689165
    S  ='Simple CEA'!$M14   <- as written in S26  (pattern 7 of 35 in this row)  fmt 0.00%
        values: S=0.01103947453
    V  ='Simple CEA'!$N14   <- as written in V26  (pattern 8 of 35 in this row)  fmt 0.00%
        values: V=0.005591435732
    Y  ='Simple CEA'!$O14   <- as written in Y26  (pattern 9 of 35 in this row)  fmt 0.00%
        values: Y=0.01138621406
    AB  ='Simple CEA'!$P14   <- as written in AB26  (pattern 10 of 35 in this row)  fmt 0.00%
        values: AB=0.01442794725
    AE  ='Simple CEA'!$Q14   <- as written in AE26  (pattern 11 of 35 in this row)  fmt 0.00%
        values: AE=0.01210388402
    AH  ='Simple CEA'!$R14   <- as written in AH26  (pattern 12 of 35 in this row)  fmt 0.00%
        values: AH=0.007993338797
    AK  ='Simple CEA'!$S14   <- as written in AK26  (pattern 13 of 35 in this row)  fmt 0.00%
        values: AK=0.004629411843
    AN  ='Simple CEA'!$T14   <- as written in AN26  (pattern 14 of 35 in this row)  fmt 0.00%
        values: AN=0.006080858391
    AQ  ='Simple CEA'!$U14   <- as written in AQ26  (pattern 15 of 35 in this row)  fmt 0.00%
        values: AQ=0.006561213236
    AT  ='Simple CEA'!$V14   <- as written in AT26  (pattern 16 of 35 in this row)  fmt 0.00%
        values: AT=0.00635968719
    AW  ='Simple CEA'!$W14   <- as written in AW26  (pattern 17 of 35 in this row)  fmt 0.00%
        values: AW=0.007498221637
    AZ  ='Simple CEA'!$X14   <- as written in AZ26  (pattern 18 of 35 in this row)  fmt 0.00%
        values: AZ=0.007226249914
    BC  ='Simple CEA'!$Y14   <- as written in BC26  (pattern 19 of 35 in this row)  fmt 0.00%
        values: BC=0.006281948408
    BF  ='Simple CEA'!$Z14   <- as written in BF26  (pattern 20 of 35 in this row)  fmt 0.00%
        values: BF=0.008188802422
    BI  ='Simple CEA'!$AA14   <- as written in BI26  (pattern 21 of 35 in this row)  fmt 0.00%
        values: BI=0.008434111352
    BL  ='Simple CEA'!$AB14   <- as written in BL26  (pattern 22 of 35 in this row)  fmt 0.00%
        values: BL=0.00499969501
    BO  ='Simple CEA'!$AC14   <- as written in BO26  (pattern 23 of 35 in this row)  fmt 0.00%
        values: BO=0.004522278355
    BR  ='Simple CEA'!$AD14   <- as written in BR26  (pattern 24 of 35 in this row)  fmt 0.00%
        values: BR=0.007729537902
    BU  ='Simple CEA'!$AE14   <- as written in BU26  (pattern 25 of 35 in this row)  fmt 0.00%
        values: BU=0.01409077888
    BX  ='Simple CEA'!$AF14   <- as written in BX26  (pattern 26 of 35 in this row)  fmt 0.00%
        values: BX=0.01429055947
    CA  ='Simple CEA'!$AG14   <- as written in CA26  (pattern 27 of 35 in this row)  fmt 0.00%
        values: CA=0.01084378712
    CD  ='Simple CEA'!$AH14   <- as written in CD26  (pattern 28 of 35 in this row)  fmt 0.00%
        values: CD=0.007079305796
    CG  ='Simple CEA'!$AI14   <- as written in CG26  (pattern 29 of 35 in this row)  fmt 0.00%
        values: CG=0.02430520116
    CJ  ='Simple CEA'!$AJ14   <- as written in CJ26  (pattern 30 of 35 in this row)  fmt 0.00%
        values: CJ=0.02340190862
    CM  ='Simple CEA'!$AK14   <- as written in CM26  (pattern 31 of 35 in this row)  fmt 0.00%
        values: CM=0.005400079258
    CP  ='Simple CEA'!$AL14   <- as written in CP26  (pattern 32 of 35 in this row)  fmt 0.00%
        values: CP=0.006413465607
    CS  ='Simple CEA'!$AM14   <- as written in CS26  (pattern 33 of 35 in this row)  fmt 0.00%
        values: CS=0.01488034682
    CV  ='Simple CEA'!$AN14   <- as written in CV26  (pattern 34 of 35 in this row)  fmt 0.00%
        values: CV=0.006299539017
    CY  ='Simple CEA'!$AO14   <- as written in CY26  (pattern 35 of 35 in this row)  fmt 0.00%
        values: CY=0.006435961068
[27] E="Effect of VAS on under-five mortality"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN,BQ,BT,BW,BZ,CC,CF,CI,CL,CO,CR,CU,CX  =G27*(1+F11)   <- as written in F27  (pattern 1 of 35 in this row)  fmt 0.0%
        values: F=0.01567631485, I=0.01018744976, L=0.006782246144, O=0.01643307354, R=0.01097084001, U=0.01613144258, X=0.01265933709, AA=0.02220464449, AD=0.005453402187, AG=0.003508212396, AJ=0.00260917086, AM=0.004796114387, AP=0.002693217301, AS=0.005878428827, AV=0.002761236069, AY=0.00357074363, BB=0.003627305784, BE=0.003557904701, BH=0.005315105467, BK=0.003330515507, BN=0.002883981975, BQ=0.003970618582, BT=0.00737088574, BW=0.004577264753, BZ=0.005932551516, CC=0.00493438616, CF=0.01088732942, CI=0.008418276137, CL=0.003571399182, CO=0.009837584594, CR=0.01860803517, CU=0.01006618317, CX=0.009384563585
    G  ='Simple CEA'!$I15   <- as written in G27  (pattern 2 of 35 in this row)  fmt 0.0%
        values: G=0.07838157426
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP,BS,BV,BY,CB,CE,CH,CK,CN,CQ,CT,CW,CZ  =G27*(1+H11)   <- as written in H27  (pattern 3 of 35 in this row)  fmt 0.0%
        values: H=0.1371677549, K=0.08914018536, N=0.05934465376, Q=0.1437893935, T=0.09599485008, W=0.1411501226, Z=0.1107691995, AC=0.1942906393, AF=0.04771726914, AI=0.03069685846, AL=0.02283024502, AO=0.04196600088, AR=0.02356565138, AU=0.05143625224, AX=0.0241608156, BA=0.03124400676, BD=0.03173892561, BG=0.03113166613, BJ=0.04650717283, BM=0.02914201069, BP=0.02523484228, BS=0.0347429126, BV=0.06449525023, BY=0.04005106659, CB=0.05190982577, CE=0.0431758789, CH=0.0952641324, CK=0.0736599162, CN=0.03124974284, CQ=0.08853826135, CT=0.1628203077, CW=0.09059564854, CZ=0.08446107226
    J  ='Simple CEA'!$J15   <- as written in J27  (pattern 4 of 35 in this row)  fmt 0.0%
        values: J=0.05093724878
    M  ='Simple CEA'!$K15   <- as written in M27  (pattern 5 of 35 in this row)  fmt 0.0%
        values: M=0.03391123072
    P  ='Simple CEA'!$L15   <- as written in P27  (pattern 6 of 35 in this row)  fmt 0.0%
        values: P=0.0821653677
    S  ='Simple CEA'!$M15   <- as written in S27  (pattern 7 of 35 in this row)  fmt 0.0%
        values: S=0.05485420005
    V  ='Simple CEA'!$N15   <- as written in V27  (pattern 8 of 35 in this row)  fmt 0.0%
        values: V=0.08065721292
    Y  ='Simple CEA'!$O15   <- as written in Y27  (pattern 9 of 35 in this row)  fmt 0.0%
        values: Y=0.06329668544
    AB  ='Simple CEA'!$P15   <- as written in AB27  (pattern 10 of 35 in this row)  fmt 0.0%
        values: AB=0.1110232225
    AE  ='Simple CEA'!$Q15   <- as written in AE27  (pattern 11 of 35 in this row)  fmt 0.0%
        values: AE=0.02726701094
    AH  ='Simple CEA'!$R15   <- as written in AH27  (pattern 12 of 35 in this row)  fmt 0.0%
        values: AH=0.01754106198
    AK  ='Simple CEA'!$S15   <- as written in AK27  (pattern 13 of 35 in this row)  fmt 0.0%
        values: AK=0.0130458543
    AN  ='Simple CEA'!$T15   <- as written in AN27  (pattern 14 of 35 in this row)  fmt 0.0%
        values: AN=0.02398057193
    AQ  ='Simple CEA'!$U15   <- as written in AQ27  (pattern 15 of 35 in this row)  fmt 0.0%
        values: AQ=0.0134660865
    AT  ='Simple CEA'!$V15   <- as written in AT27  (pattern 16 of 35 in this row)  fmt 0.0%
        values: AT=0.02939214414
    AW  ='Simple CEA'!$W15   <- as written in AW27  (pattern 17 of 35 in this row)  fmt 0.0%
        values: AW=0.01380618035
    AZ  ='Simple CEA'!$X15   <- as written in AZ27  (pattern 18 of 35 in this row)  fmt 0.0%
        values: AZ=0.01785371815
    BC  ='Simple CEA'!$Y15   <- as written in BC27  (pattern 19 of 35 in this row)  fmt 0.0%
        values: BC=0.01813652892
    BF  ='Simple CEA'!$Z15   <- as written in BF27  (pattern 20 of 35 in this row)  fmt 0.0%
        values: BF=0.01778952351
    BI  ='Simple CEA'!$AA15   <- as written in BI27  (pattern 21 of 35 in this row)  fmt 0.0%
        values: BI=0.02657552733
    BL  ='Simple CEA'!$AB15   <- as written in BL27  (pattern 22 of 35 in this row)  fmt 0.0%
        values: BL=0.01665257754
    BO  ='Simple CEA'!$AC15   <- as written in BO27  (pattern 23 of 35 in this row)  fmt 0.0%
        values: BO=0.01441990987
    BR  ='Simple CEA'!$AD15   <- as written in BR27  (pattern 24 of 35 in this row)  fmt 0.0%
        values: BR=0.01985309291
    BU  ='Simple CEA'!$AE15   <- as written in BU27  (pattern 25 of 35 in this row)  fmt 0.0%
        values: BU=0.0368544287
    BX  ='Simple CEA'!$AF15   <- as written in BX27  (pattern 26 of 35 in this row)  fmt 0.0%
        values: BX=0.02288632376
    CA  ='Simple CEA'!$AG15   <- as written in CA27  (pattern 27 of 35 in this row)  fmt 0.0%
        values: CA=0.02966275758
    CD  ='Simple CEA'!$AH15   <- as written in CD27  (pattern 28 of 35 in this row)  fmt 0.0%
        values: CD=0.0246719308
    CG  ='Simple CEA'!$AI15   <- as written in CG27  (pattern 29 of 35 in this row)  fmt 0.0%
        values: CG=0.05443664709
    CJ  ='Simple CEA'!$AJ15   <- as written in CJ27  (pattern 30 of 35 in this row)  fmt 0.0%
        values: CJ=0.04209138069
    CM  ='Simple CEA'!$AK15   <- as written in CM27  (pattern 31 of 35 in this row)  fmt 0.0%
        values: CM=0.01785699591
    CP  ='Simple CEA'!$AL15   <- as written in CP27  (pattern 32 of 35 in this row)  fmt 0.0%
        values: CP=0.04918792297
    CS  ='Simple CEA'!$AM15   <- as written in CS27  (pattern 33 of 35 in this row)  fmt 0.0%
        values: CS=0.09304017585
    CV  ='Simple CEA'!$AN15   <- as written in CV27  (pattern 34 of 35 in this row)  fmt 0.0%
        values: CV=0.05033091586
    CY  ='Simple CEA'!$AO15   <- as written in CY27  (pattern 35 of 35 in this row)  fmt 0.0%
        values: CY=0.04692281792
[29] C="Adjustments for other benefits"
[30] E="Adjustment to account for developmental benefits (long-term income increases)"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN,BQ,BT,BW,BZ,CC,CF,CI,CL,CO,CR,CU,CX  =G30*(1+F14)   <- as written in F30  (pattern 1 of 35 in this row)  fmt 0%
        values: F=0.0490352, I=0.0490352, L=0.0490352, O=0.0490352, R=0.0490352, U=0.0490352, X=0.0490352, AA=0.0490352, AD=0.0490352, AG=0.0490352, AJ=0.0490352, AM=0.0490352, AP=0.0490352, AS=0.0490352, AV=0.0490352, AY=0.0490352, BB=0.0490352, BE=0.0490352, BH=0.0490352, BK=0.0490352, BN=0.0490352, BQ=0.0490352, BT=0.0490352, BW=0.0490352, BZ=0.0490352, CC=0.0490352, CF=0.0490352, CI=0.0490352, CL=0.0490352, CO=0, CR=0.0490352, CU=0, CX=0
    G  ='Simple CEA'!$I24   <- as written in G30  (pattern 2 of 35 in this row)  fmt 0%
        values: G=0.245176
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP,BS,BV,BY,CB,CE,CH,CK,CN,CQ,CT,CW,CZ  =G30*(1+H14)   <- as written in H30  (pattern 3 of 35 in this row)  fmt 0%
        values: H=0.6006812, K=0.6006812, N=0.6006812, Q=0.6006812, T=0.6006812, W=0.6006812, Z=0.6006812, AC=0.6006812, AF=0.6006812, AI=0.6006812, AL=0.6006812, AO=0.6006812, AR=0.6006812, AU=0.6006812, AX=0.6006812, BA=0.6006812, BD=0.6006812, BG=0.6006812, BJ=0.6006812, BM=0.6006812, BP=0.6006812, BS=0.6006812, BV=0.6006812, BY=0.6006812, CB=0.6006812, CE=0.6006812, CH=0.6006812, CK=0.6006812, CN=0.6006812, CQ=0.490352, CT=0.6006812, CW=0.490352, CZ=0.490352
    J  ='Simple CEA'!$J24   <- as written in J30  (pattern 4 of 35 in this row)  fmt 0%
        values: J=0.245176
    M  ='Simple CEA'!$K24   <- as written in M30  (pattern 5 of 35 in this row)  fmt 0%
        values: M=0.245176
    P  ='Simple CEA'!$L24   <- as written in P30  (pattern 6 of 35 in this row)  fmt 0%
        values: P=0.245176
    S  ='Simple CEA'!$M24   <- as written in S30  (pattern 7 of 35 in this row)  fmt 0%
        values: S=0.245176
    V  ='Simple CEA'!$N24   <- as written in V30  (pattern 8 of 35 in this row)  fmt 0%
        values: V=0.245176
    Y  ='Simple CEA'!$O24   <- as written in Y30  (pattern 9 of 35 in this row)  fmt 0%
        values: Y=0.245176
    AB  ='Simple CEA'!$P24   <- as written in AB30  (pattern 10 of 35 in this row)  fmt 0%
        values: AB=0.245176
    AE  ='Simple CEA'!$Q24   <- as written in AE30  (pattern 11 of 35 in this row)  fmt 0%
        values: AE=0.245176
    AH  ='Simple CEA'!$R24   <- as written in AH30  (pattern 12 of 35 in this row)  fmt 0%
        values: AH=0.245176
    AK  ='Simple CEA'!$S24   <- as written in AK30  (pattern 13 of 35 in this row)  fmt 0%
        values: AK=0.245176
    AN  ='Simple CEA'!$T24   <- as written in AN30  (pattern 14 of 35 in this row)  fmt 0%
        values: AN=0.245176
    AQ  ='Simple CEA'!$U24   <- as written in AQ30  (pattern 15 of 35 in this row)  fmt 0%
        values: AQ=0.245176
    AT  ='Simple CEA'!$V24   <- as written in AT30  (pattern 16 of 35 in this row)  fmt 0%
        values: AT=0.245176
    AW  ='Simple CEA'!$W24   <- as written in AW30  (pattern 17 of 35 in this row)  fmt 0%
        values: AW=0.245176
    AZ  ='Simple CEA'!$X24   <- as written in AZ30  (pattern 18 of 35 in this row)  fmt 0%
        values: AZ=0.245176
    BC  ='Simple CEA'!$Y24   <- as written in BC30  (pattern 19 of 35 in this row)  fmt 0%
        values: BC=0.245176
    BF  ='Simple CEA'!$Z24   <- as written in BF30  (pattern 20 of 35 in this row)  fmt 0%
        values: BF=0.245176
    BI  ='Simple CEA'!$AA24   <- as written in BI30  (pattern 21 of 35 in this row)  fmt 0%
        values: BI=0.245176
    BL  ='Simple CEA'!$AB24   <- as written in BL30  (pattern 22 of 35 in this row)  fmt 0%
        values: BL=0.245176
    BO  ='Simple CEA'!$AC24   <- as written in BO30  (pattern 23 of 35 in this row)  fmt 0%
        values: BO=0.245176
    BR  ='Simple CEA'!$AD24   <- as written in BR30  (pattern 24 of 35 in this row)  fmt 0%
        values: BR=0.245176
    BU  ='Simple CEA'!$AE24   <- as written in BU30  (pattern 25 of 35 in this row)  fmt 0%
        values: BU=0.245176
    BX  ='Simple CEA'!$AF24   <- as written in BX30  (pattern 26 of 35 in this row)  fmt 0%
        values: BX=0.245176
    CA  ='Simple CEA'!$AG24   <- as written in CA30  (pattern 27 of 35 in this row)  fmt 0%
        values: CA=0.245176
    CD  ='Simple CEA'!$AH24   <- as written in CD30  (pattern 28 of 35 in this row)  fmt 0%
        values: CD=0.245176
    CG  ='Simple CEA'!$AI24   <- as written in CG30  (pattern 29 of 35 in this row)  fmt 0%
        values: CG=0.245176
    CJ  ='Simple CEA'!$AJ24   <- as written in CJ30  (pattern 30 of 35 in this row)  fmt 0%
        values: CJ=0.245176
    CM  ='Simple CEA'!$AK24   <- as written in CM30  (pattern 31 of 35 in this row)  fmt 0%
        values: CM=0.245176
    CP  ='Simple CEA'!$AL24   <- as written in CP30  (pattern 32 of 35 in this row)  fmt 0%
        values: CP=0.245176
    CS  ='Simple CEA'!$AM24   <- as written in CS30  (pattern 33 of 35 in this row)  fmt 0%
        values: CS=0.245176
    CV  ='Simple CEA'!$AN24   <- as written in CV30  (pattern 34 of 35 in this row)  fmt 0%
        values: CV=0.245176
    CY  ='Simple CEA'!$AO24   <- as written in CY30  (pattern 35 of 35 in this row)  fmt 0%
        values: CY=0.245176
[32] C="Supplemental adjustments"
[33] E="Adjustment for additional program benefits and downsides"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN,BQ,BT,BW,BZ,CC,CF,CI,CL,CO,CR,CU,CX  =G33*(1+F17)   <- as written in F33  (pattern 1 of 35 in this row)  fmt 0%
        values: F=0.3955, I=0.3955, L=0.3955, O=0.3955, R=0.3955, U=0.3955, X=0.3955, AA=0.3955, AD=0.3955, AG=0.3955, AJ=0.3955, AM=0.3955, AP=0.3955, AS=0.3955, AV=0.3955, AY=0.3955, BB=0.3955, BE=0.3955, BH=0.3955, BK=0.3955, BN=0.3955, BQ=0.3955, BT=0.3955, BW=0.3955, BZ=0.3955, CC=0.3955, CF=0.3955, CI=0.3955, CL=0.3955, CO=0.2695, CR=0.2695, CU=0.2695, CX=0.2695
    G  ='Simple CEA'!$I31   <- as written in G33  (pattern 2 of 35 in this row)  fmt 0%
        values: G=0.565
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP,BS,BV,BY,CB,CE,CH,CK,CN,CQ,CT,CW,CZ  =G33*(1+H17)   <- as written in H33  (pattern 3 of 35 in this row)  fmt 0%
        values: H=0.70625, K=0.70625, N=0.70625, Q=0.70625, T=0.70625, W=0.70625, Z=0.70625, AC=0.70625, AF=0.70625, AI=0.70625, AL=0.70625, AO=0.70625, AR=0.70625, AU=0.70625, AX=0.70625, BA=0.70625, BD=0.70625, BG=0.70625, BJ=0.70625, BM=0.70625, BP=0.70625, BS=0.70625, BV=0.70625, BY=0.70625, CB=0.70625, CE=0.70625, CH=0.70625, CK=0.70625, CN=0.70625, CQ=0.5005, CT=0.48125, CW=0.5005, CZ=0.5005
    J  ='Simple CEA'!$J31   <- as written in J33  (pattern 4 of 35 in this row)  fmt 0%
        values: J=0.565
    M  ='Simple CEA'!$K31   <- as written in M33  (pattern 5 of 35 in this row)  fmt 0%
        values: M=0.565
    P  ='Simple CEA'!$L31   <- as written in P33  (pattern 6 of 35 in this row)  fmt 0%
        values: P=0.565
    S  ='Simple CEA'!$M31   <- as written in S33  (pattern 7 of 35 in this row)  fmt 0%
        values: S=0.565
    V  ='Simple CEA'!$N31   <- as written in V33  (pattern 8 of 35 in this row)  fmt 0%
        values: V=0.565
    Y  ='Simple CEA'!$O31   <- as written in Y33  (pattern 9 of 35 in this row)  fmt 0%
        values: Y=0.565
    AB  ='Simple CEA'!$P31   <- as written in AB33  (pattern 10 of 35 in this row)  fmt 0%
        values: AB=0.565
    AE  ='Simple CEA'!$Q31   <- as written in AE33  (pattern 11 of 35 in this row)  fmt 0%
        values: AE=0.565
    AH  ='Simple CEA'!$R31   <- as written in AH33  (pattern 12 of 35 in this row)  fmt 0%
        values: AH=0.565
    AK  ='Simple CEA'!$S31   <- as written in AK33  (pattern 13 of 35 in this row)  fmt 0%
        values: AK=0.565
    AN  ='Simple CEA'!$T31   <- as written in AN33  (pattern 14 of 35 in this row)  fmt 0%
        values: AN=0.565
    AQ  ='Simple CEA'!$U31   <- as written in AQ33  (pattern 15 of 35 in this row)  fmt 0%
        values: AQ=0.565
    AT  ='Simple CEA'!$V31   <- as written in AT33  (pattern 16 of 35 in this row)  fmt 0%
        values: AT=0.565
    AW  ='Simple CEA'!$W31   <- as written in AW33  (pattern 17 of 35 in this row)  fmt 0%
        values: AW=0.565
    AZ  ='Simple CEA'!$X31   <- as written in AZ33  (pattern 18 of 35 in this row)  fmt 0%
        values: AZ=0.565
    BC  ='Simple CEA'!$Y31   <- as written in BC33  (pattern 19 of 35 in this row)  fmt 0%
        values: BC=0.565
    BF  ='Simple CEA'!$Z31   <- as written in BF33  (pattern 20 of 35 in this row)  fmt 0%
        values: BF=0.565
    BI  ='Simple CEA'!$AA31   <- as written in BI33  (pattern 21 of 35 in this row)  fmt 0%
        values: BI=0.565
    BL  ='Simple CEA'!$AB31   <- as written in BL33  (pattern 22 of 35 in this row)  fmt 0%
        values: BL=0.565
    BO  ='Simple CEA'!$AC31   <- as written in BO33  (pattern 23 of 35 in this row)  fmt 0%
        values: BO=0.565
    BR  ='Simple CEA'!$AD31   <- as written in BR33  (pattern 24 of 35 in this row)  fmt 0%
        values: BR=0.565
    BU  ='Simple CEA'!$AE31   <- as written in BU33  (pattern 25 of 35 in this row)  fmt 0%
        values: BU=0.565
    BX  ='Simple CEA'!$AF31   <- as written in BX33  (pattern 26 of 35 in this row)  fmt 0%
        values: BX=0.565
    CA  ='Simple CEA'!$AG31   <- as written in CA33  (pattern 27 of 35 in this row)  fmt 0%
        values: CA=0.565
    CD  ='Simple CEA'!$AH31   <- as written in CD33  (pattern 28 of 35 in this row)  fmt 0%
        values: CD=0.565
    CG  ='Simple CEA'!$AI31   <- as written in CG33  (pattern 29 of 35 in this row)  fmt 0%
        values: CG=0.565
    CJ  ='Simple CEA'!$AJ31   <- as written in CJ33  (pattern 30 of 35 in this row)  fmt 0%
        values: CJ=0.565
    CM  ='Simple CEA'!$AK31   <- as written in CM33  (pattern 31 of 35 in this row)  fmt 0%
        values: CM=0.565
    CP  ='Simple CEA'!$AL31   <- as written in CP33  (pattern 32 of 35 in this row)  fmt 0%
        values: CP=0.385
    CS  ='Simple CEA'!$AM31   <- as written in CS33  (pattern 33 of 35 in this row)  fmt 0%
        values: CS=0.385
    CV  ='Simple CEA'!$AN31   <- as written in CV33  (pattern 34 of 35 in this row)  fmt 0%
        values: CV=0.385
    CY  ='Simple CEA'!$AO31   <- as written in CY33  (pattern 35 of 35 in this row)  fmt 0%
        values: CY=0.385
[34] E="Adjustment for grantee-level factors"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN,BQ,BT,BW,BZ,CC,CF,CI,CL,CO,CR,CU,CX  =G34*(1+F18)   <- as written in F34  (pattern 1 of 35 in this row)  fmt 0%
        values: F=-0.072, I=-0.252, L=-0.162, O=-0.072, R=-0.126, U=-0.072, X=-0.216, AA=-0.252, AD=-0.252, AG=-0.252, AJ=-0.252, AM=-0.252, AP=-0.252, AS=-0.252, AV=-0.252, AY=-0.252, BB=-0.252, BE=-0.252, BH=-0.252, BK=-0.252, BN=-0.252, BQ=-0.252, BT=-0.252, BW=-0.252, BZ=-0.252, CC=-0.252, CF=-0.252, CI=-0.252, CL=-0.252, CO=-0.408, CR=-0.432, CU=-0.408, CX=-0.408
    G  ='Simple CEA'!$I32   <- as written in G34  (pattern 2 of 35 in this row)  fmt 0%
        values: G=-0.04
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP,BS,BV,BY,CB,CE,CH,CK,CN,CQ,CT,CW,CZ  =G34*(1+H18)   <- as written in H34  (pattern 3 of 35 in this row)  fmt 0%
        values: H=-0.018, K=-0.063, N=-0.0405, Q=-0.018, T=-0.0315, W=-0.018, Z=-0.054, AC=-0.063, AF=-0.063, AI=-0.063, AL=-0.063, AO=-0.063, AR=-0.063, AU=-0.063, AX=-0.063, BA=-0.063, BD=-0.063, BG=-0.063, BJ=-0.063, BM=-0.063, BP=-0.063, BS=-0.063, BV=-0.063, BY=-0.063, CB=-0.063, CE=-0.063, CH=-0.063, CK=-0.063, CN=-0.063, CQ=-0.072, CT=-0.108, CW=-0.072, CZ=-0.072
    J  ='Simple CEA'!$J32   <- as written in J34  (pattern 4 of 35 in this row)  fmt 0%
        values: J=-0.14
    M  ='Simple CEA'!$K32   <- as written in M34  (pattern 5 of 35 in this row)  fmt 0%
        values: M=-0.09
    P  ='Simple CEA'!$L32   <- as written in P34  (pattern 6 of 35 in this row)  fmt 0%
        values: P=-0.04
    S  ='Simple CEA'!$M32   <- as written in S34  (pattern 7 of 35 in this row)  fmt 0%
        values: S=-0.07
    V  ='Simple CEA'!$N32   <- as written in V34  (pattern 8 of 35 in this row)  fmt 0%
        values: V=-0.04
    Y  ='Simple CEA'!$O32   <- as written in Y34  (pattern 9 of 35 in this row)  fmt 0%
        values: Y=-0.12
    AB  ='Simple CEA'!$P32   <- as written in AB34  (pattern 10 of 35 in this row)  fmt 0%
        values: AB=-0.14
    AE  ='Simple CEA'!$Q32   <- as written in AE34  (pattern 11 of 35 in this row)  fmt 0%
        values: AE=-0.14
    AH  ='Simple CEA'!$R32   <- as written in AH34  (pattern 12 of 35 in this row)  fmt 0%
        values: AH=-0.14
    AK  ='Simple CEA'!$S32   <- as written in AK34  (pattern 13 of 35 in this row)  fmt 0%
        values: AK=-0.14
    AN  ='Simple CEA'!$T32   <- as written in AN34  (pattern 14 of 35 in this row)  fmt 0%
        values: AN=-0.14
    AQ  ='Simple CEA'!$U32   <- as written in AQ34  (pattern 15 of 35 in this row)  fmt 0%
        values: AQ=-0.14
    AT  ='Simple CEA'!$V32   <- as written in AT34  (pattern 16 of 35 in this row)  fmt 0%
        values: AT=-0.14
    AW  ='Simple CEA'!$W32   <- as written in AW34  (pattern 17 of 35 in this row)  fmt 0%
        values: AW=-0.14
    AZ  ='Simple CEA'!$X32   <- as written in AZ34  (pattern 18 of 35 in this row)  fmt 0%
        values: AZ=-0.14
    BC  ='Simple CEA'!$Y32   <- as written in BC34  (pattern 19 of 35 in this row)  fmt 0%
        values: BC=-0.14
    BF  ='Simple CEA'!$Z32   <- as written in BF34  (pattern 20 of 35 in this row)  fmt 0%
        values: BF=-0.14
    BI  ='Simple CEA'!$AA32   <- as written in BI34  (pattern 21 of 35 in this row)  fmt 0%
        values: BI=-0.14
    BL  ='Simple CEA'!$AB32   <- as written in BL34  (pattern 22 of 35 in this row)  fmt 0%
        values: BL=-0.14
    BO  ='Simple CEA'!$AC32   <- as written in BO34  (pattern 23 of 35 in this row)  fmt 0%
        values: BO=-0.14
    BR  ='Simple CEA'!$AD32   <- as written in BR34  (pattern 24 of 35 in this row)  fmt 0%
        values: BR=-0.14
    BU  ='Simple CEA'!$AE32   <- as written in BU34  (pattern 25 of 35 in this row)  fmt 0%
        values: BU=-0.14
    BX  ='Simple CEA'!$AF32   <- as written in BX34  (pattern 26 of 35 in this row)  fmt 0%
        values: BX=-0.14
    CA  ='Simple CEA'!$AG32   <- as written in CA34  (pattern 27 of 35 in this row)  fmt 0%
        values: CA=-0.14
    CD  ='Simple CEA'!$AH32   <- as written in CD34  (pattern 28 of 35 in this row)  fmt 0%
        values: CD=-0.14
    CG  ='Simple CEA'!$AI32   <- as written in CG34  (pattern 29 of 35 in this row)  fmt 0%
        values: CG=-0.14
    CJ  ='Simple CEA'!$AJ32   <- as written in CJ34  (pattern 30 of 35 in this row)  fmt 0%
        values: CJ=-0.14
    CM  ='Simple CEA'!$AK32   <- as written in CM34  (pattern 31 of 35 in this row)  fmt 0%
        values: CM=-0.14
    CP  ='Simple CEA'!$AL32   <- as written in CP34  (pattern 32 of 35 in this row)  fmt 0%
        values: CP=-0.24
    CS  ='Simple CEA'!$AM32   <- as written in CS34  (pattern 33 of 35 in this row)  fmt 0%
        values: CS=-0.24
    CV  ='Simple CEA'!$AN32   <- as written in CV34  (pattern 34 of 35 in this row)  fmt 0%
        values: CV=-0.24
    CY  ='Simple CEA'!$AO32   <- as written in CY34  (pattern 35 of 35 in this row)  fmt 0%
        values: CY=-0.24
[35] E="Adjustment for funging"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK,BN,BQ,BT,BW,BZ,CC,CF,CI,CL,CO,CR,CU,CX  =G35*(1+F19)   <- as written in F35  (pattern 1 of 35 in this row)  fmt 0%
        values: F=-0.6469414753, I=-0.327333212, L=-0.2309841046, O=-0.4894466798, R=-0.3646239196, U=-0.4270719811, X=-0.5646023104, AA=-0.5925404851, AD=-0.2510071301, AG=-0.2353734158, AJ=-0.05117597665, AM=-0.1847541821, AP=-0.1299153589, AS=-0.1912712513, AV=-0.1548360307, AY=-0.1451687144, BB=-0.1681008149, BE=-0.2453684313, BH=-0.3079597804, BK=-0.1195047932, BN=-0.06955313001, BQ=-0.2020715357, BT=-0.264964513, BW=-0.3291343804, BZ=-0.3262658203, CC=-0.2493692284, CF=-0.289779325, CI=-0.2846579327, CL=-0.1657311028, CO=-0.2699773104, CR=-0.7939836658, CU=-0.4331166603, CX=-0.633980022
    G  ='Simple CEA'!$I34   <- as written in G35  (pattern 2 of 35 in this row)  fmt 0%
        values: G=-0.4312943169
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM,BP,BS,BV,BY,CB,CE,CH,CK,CN,CQ,CT,CW,CZ  =G35*(1+H19)   <- as written in H35  (pattern 3 of 35 in this row)  fmt 0%
        values: H=-0.08625886337, K=-0.04364442827, N=-0.03079788061, Q=-0.0652595573, T=-0.04861652261, W=-0.05694293081, Z=-0.07528030806, AC=-0.07900539802, AF=-0.03346761735, AI=-0.03138312211, AL=-0.006823463553, AO=-0.02463389094, AR=-0.01732204785, AU=-0.02550283351, AX=-0.0206448041, BA=-0.01935582859, BD=-0.02241344199, BG=-0.03271579084, BJ=-0.04106130405, BM=-0.01593397242, BP=-0.009273750668, BS=-0.02694287142, BV=-0.03532860174, BY=-0.04388458405, CB=-0.04350210937, CE=-0.03324923045, CH=-0.03863724334, CK=-0.03795439102, CN=-0.02209748037, CQ=-0.05726791432, CT=-0.1380841158, CW=-0.09187323098, CZ=-0.1344806107
    J  ='Simple CEA'!$J34   <- as written in J35  (pattern 4 of 35 in this row)  fmt 0%
        values: J=-0.2182221413
    M  ='Simple CEA'!$K34   <- as written in M35  (pattern 5 of 35 in this row)  fmt 0%
        values: M=-0.153989403
    P  ='Simple CEA'!$L34   <- as written in P35  (pattern 6 of 35 in this row)  fmt 0%
        values: P=-0.3262977865
    S  ='Simple CEA'!$M34   <- as written in S35  (pattern 7 of 35 in this row)  fmt 0%
        values: S=-0.243082613
    V  ='Simple CEA'!$N34   <- as written in V35  (pattern 8 of 35 in this row)  fmt 0%
        values: V=-0.284714654
    Y  ='Simple CEA'!$O34   <- as written in Y35  (pattern 9 of 35 in this row)  fmt 0%
        values: Y=-0.3764015403
    AB  ='Simple CEA'!$P34   <- as written in AB35  (pattern 10 of 35 in this row)  fmt 0%
        values: AB=-0.3950269901
    AE  ='Simple CEA'!$Q34   <- as written in AE35  (pattern 11 of 35 in this row)  fmt 0%
        values: AE=-0.1673380867
    AH  ='Simple CEA'!$R34   <- as written in AH35  (pattern 12 of 35 in this row)  fmt 0%
        values: AH=-0.1569156105
    AK  ='Simple CEA'!$S34   <- as written in AK35  (pattern 13 of 35 in this row)  fmt 0%
        values: AK=-0.03411731776
    AN  ='Simple CEA'!$T34   <- as written in AN35  (pattern 14 of 35 in this row)  fmt 0%
        values: AN=-0.1231694547
    AQ  ='Simple CEA'!$U34   <- as written in AQ35  (pattern 15 of 35 in this row)  fmt 0%
        values: AQ=-0.08661023924
    AT  ='Simple CEA'!$V34   <- as written in AT35  (pattern 16 of 35 in this row)  fmt 0%
        values: AT=-0.1275141675
    AW  ='Simple CEA'!$W34   <- as written in AW35  (pattern 17 of 35 in this row)  fmt 0%
        values: AW=-0.1032240205
    AZ  ='Simple CEA'!$X34   <- as written in AZ35  (pattern 18 of 35 in this row)  fmt 0%
        values: AZ=-0.09677914294
    BC  ='Simple CEA'!$Y34   <- as written in BC35  (pattern 19 of 35 in this row)  fmt 0%
        values: BC=-0.11206721
    BF  ='Simple CEA'!$Z34   <- as written in BF35  (pattern 20 of 35 in this row)  fmt 0%
        values: BF=-0.1635789542
    BI  ='Simple CEA'!$AA34   <- as written in BI35  (pattern 21 of 35 in this row)  fmt 0%
        values: BI=-0.2053065202
    BL  ='Simple CEA'!$AB34   <- as written in BL35  (pattern 22 of 35 in this row)  fmt 0%
        values: BL=-0.07966986212
    BO  ='Simple CEA'!$AC34   <- as written in BO35  (pattern 23 of 35 in this row)  fmt 0%
        values: BO=-0.04636875334
    BR  ='Simple CEA'!$AD34   <- as written in BR35  (pattern 24 of 35 in this row)  fmt 0%
        values: BR=-0.1347143571
    BU  ='Simple CEA'!$AE34   <- as written in BU35  (pattern 25 of 35 in this row)  fmt 0%
        values: BU=-0.1766430087
    BX  ='Simple CEA'!$AF34   <- as written in BX35  (pattern 26 of 35 in this row)  fmt 0%
        values: BX=-0.2194229203
    CA  ='Simple CEA'!$AG34   <- as written in CA35  (pattern 27 of 35 in this row)  fmt 0%
        values: CA=-0.2175105468
    CD  ='Simple CEA'!$AH34   <- as written in CD35  (pattern 28 of 35 in this row)  fmt 0%
        values: CD=-0.1662461523
    CG  ='Simple CEA'!$AI34   <- as written in CG35  (pattern 29 of 35 in this row)  fmt 0%
        values: CG=-0.1931862167
    CJ  ='Simple CEA'!$AJ34   <- as written in CJ35  (pattern 30 of 35 in this row)  fmt 0%
        values: CJ=-0.1897719551
    CM  ='Simple CEA'!$AK34   <- as written in CM35  (pattern 31 of 35 in this row)  fmt 0%
        values: CM=-0.1104874018
    CP  ='Simple CEA'!$AL34   <- as written in CP35  (pattern 32 of 35 in this row)  fmt 0%
        values: CP=-0.1636226123
    CS  ='Simple CEA'!$AM34   <- as written in CS35  (pattern 33 of 35 in this row)  fmt 0%
        values: CS=-0.6904205789
    CV  ='Simple CEA'!$AN34   <- as written in CV35  (pattern 34 of 35 in this row)  fmt 0%
        values: CV=-0.2624949456
    CY  ='Simple CEA'!$AO34   <- as written in CY35  (pattern 35 of 35 in this row)  fmt 0%
        values: CY=-0.3842303164
[37] A="Cost-effectiveness ranges from sensitivity analysis" [note]
[39] C="Under-five mortality benefits"
[40] E="Cost per person under age five reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F  ='Simple CEA'!I110   <- as written in F40  (pattern 1 of 66 in this row)  fmt #,##0.0
        values: F=15.22586862
    H  ='Simple CEA'!I126   <- as written in H40  (pattern 2 of 66 in this row)  fmt #,##0.0
        values: H=4.567760587
    I  ='Simple CEA'!J110   <- as written in I40  (pattern 3 of 66 in this row)  fmt #,##0.0
        values: I=17.94853014
    K  ='Simple CEA'!J126   <- as written in K40  (pattern 4 of 66 in this row)  fmt #,##0.0
        values: K=4.487132536
    L  ='Simple CEA'!K110   <- as written in L40  (pattern 5 of 66 in this row)  fmt #,##0.0
        values: L=12.66772152
    N  ='Simple CEA'!K126   <- as written in N40  (pattern 6 of 66 in this row)  fmt #,##0.0
        values: N=3.16693038
    O  ='Simple CEA'!L110   <- as written in O40  (pattern 7 of 66 in this row)  fmt #,##0.0
        values: O=45.96985583
    Q  ='Simple CEA'!L126   <- as written in Q40  (pattern 8 of 66 in this row)  fmt #,##0.0
        values: Q=16.60022572
    R  ='Simple CEA'!M110   <- as written in R40  (pattern 9 of 66 in this row)  fmt #,##0.0
        values: R=25.34499673
    T  ='Simple CEA'!M126   <- as written in T40  (pattern 10 of 66 in this row)  fmt #,##0.0
        values: T=6.708969722
    U  ='Simple CEA'!N110   <- as written in U40  (pattern 11 of 66 in this row)  fmt #,##0.0
        values: U=26.10288355
    W  ='Simple CEA'!N126   <- as written in W40  (pattern 12 of 66 in this row)  fmt #,##0.0
        values: W=6.525720888
    X  ='Simple CEA'!O110   <- as written in X40  (pattern 13 of 66 in this row)  fmt #,##0.0
        values: X=37.61736133
    Z  ='Simple CEA'!O126   <- as written in Z40  (pattern 14 of 66 in this row)  fmt #,##0.0
        values: Z=9.404340333
    AA  ='Simple CEA'!P110   <- as written in AA40  (pattern 15 of 66 in this row)  fmt #,##0.0
        values: AA=98.91337465
    AC  ='Simple CEA'!P126   <- as written in AC40  (pattern 16 of 66 in this row)  fmt #,##0.0
        values: AC=43.96149984
    AD  ='Simple CEA'!Q110   <- as written in AD40  (pattern 17 of 66 in this row)  fmt #,##0.0
        values: AD=14.20592841
    AF  ='Simple CEA'!Q126   <- as written in AF40  (pattern 18 of 66 in this row)  fmt #,##0.0
        values: AF=4.340700346
    AG  ='Simple CEA'!R110   <- as written in AG40  (pattern 19 of 66 in this row)  fmt #,##0.0
        values: AG=5.863049073
    AI  ='Simple CEA'!R126   <- as written in AI40  (pattern 20 of 66 in this row)  fmt #,##0.0
        values: AI=1.791487217
    AJ  ='Simple CEA'!S110   <- as written in AJ40  (pattern 21 of 66 in this row)  fmt #,##0.0
        values: AJ=2.491696403
    AL  ='Simple CEA'!S126   <- as written in AL40  (pattern 22 of 66 in this row)  fmt #,##0.0
        values: AL=0.7613516788
    AM  ='Simple CEA'!T110   <- as written in AM40  (pattern 23 of 66 in this row)  fmt #,##0.0
        values: AM=5.82054418
    AO  ='Simple CEA'!T126   <- as written in AO40  (pattern 24 of 66 in this row)  fmt #,##0.0
        values: AO=1.77849961
    AP  ='Simple CEA'!U110   <- as written in AP40  (pattern 25 of 66 in this row)  fmt #,##0.0
        values: AP=3.821263965
    AR  ='Simple CEA'!U126   <- as written in AR40  (pattern 26 of 66 in this row)  fmt #,##0.0
        values: AR=1.167608434
    AS  ='Simple CEA'!V110   <- as written in AS40  (pattern 27 of 66 in this row)  fmt #,##0.0
        values: AS=6.240398007
    AU  ='Simple CEA'!V126   <- as written in AU40  (pattern 28 of 66 in this row)  fmt #,##0.0
        values: AU=1.90678828
    AV  ='Simple CEA'!W110   <- as written in AV40  (pattern 29 of 66 in this row)  fmt #,##0.0
        values: AV=4.542556817
    AX  ='Simple CEA'!W126   <- as written in AX40  (pattern 30 of 66 in this row)  fmt #,##0.0
        values: AX=1.388003472
    AY  ='Simple CEA'!X110   <- as written in AY40  (pattern 31 of 66 in this row)  fmt #,##0.0
        values: AY=4.330212296
    BA  ='Simple CEA'!X126   <- as written in BA40  (pattern 32 of 66 in this row)  fmt #,##0.0
        values: BA=1.360923865
    BB  ='Simple CEA'!Y110   <- as written in BB40  (pattern 33 of 66 in this row)  fmt #,##0.0
        values: BB=5.037636445
    BD  ='Simple CEA'!Y126   <- as written in BD40  (pattern 34 of 66 in this row)  fmt #,##0.0
        values: BD=1.539277803
    BE  ='Simple CEA'!Z110   <- as written in BE40  (pattern 35 of 66 in this row)  fmt #,##0.0
        values: BE=6.327945817
    BG  ='Simple CEA'!Z126   <- as written in BG40  (pattern 36 of 66 in this row)  fmt #,##0.0
        values: BG=1.933539
    BH  ='Simple CEA'!AA110   <- as written in BH40  (pattern 37 of 66 in this row)  fmt #,##0.0
        values: BH=10.36351818
    BJ  ='Simple CEA'!AA126   <- as written in BJ40  (pattern 38 of 66 in this row)  fmt #,##0.0
        values: BJ=3.849306753
    BK  ='Simple CEA'!AB110   <- as written in BK40  (pattern 39 of 66 in this row)  fmt #,##0.0
        values: BK=3.578927164
    BM  ='Simple CEA'!AB126   <- as written in BM40  (pattern 40 of 66 in this row)  fmt #,##0.0
        values: BM=1.093561078
    BN  ='Simple CEA'!AC110   <- as written in BN40  (pattern 41 of 66 in this row)  fmt #,##0.0
        values: BN=2.720725643
    BP  ='Simple CEA'!AC126   <- as written in BP40  (pattern 42 of 66 in this row)  fmt #,##0.0
        values: BP=0.8313328354
    BQ  ='Simple CEA'!AD110   <- as written in BQ40  (pattern 43 of 66 in this row)  fmt #,##0.0
        values: BQ=6.917081003
    BS  ='Simple CEA'!AD126   <- as written in BS40  (pattern 44 of 66 in this row)  fmt #,##0.0
        values: BS=2.113552529
    BT  ='Simple CEA'!AE110   <- as written in BT40  (pattern 45 of 66 in this row)  fmt #,##0.0
        values: BT=20.06494933
    BV  ='Simple CEA'!AE126   <- as written in BV40  (pattern 46 of 66 in this row)  fmt #,##0.0
        values: BV=6.130956739
    BW  ='Simple CEA'!AF110   <- as written in BW40  (pattern 47 of 66 in this row)  fmt #,##0.0
        values: BW=16.67320262
    BY  ='Simple CEA'!AF126   <- as written in BY40  (pattern 48 of 66 in this row)  fmt #,##0.0
        values: BY=5.557734206
    BZ  ='Simple CEA'!AG110   <- as written in BZ40  (pattern 49 of 66 in this row)  fmt #,##0.0
        values: BZ=17.10852249
    CB  ='Simple CEA'!AG126   <- as written in CB40  (pattern 50 of 66 in this row)  fmt #,##0.0
        values: CB=5.227604093
    CC  ='Simple CEA'!AH110   <- as written in CC40  (pattern 51 of 66 in this row)  fmt #,##0.0
        values: CC=6.534765398
    CE  ='Simple CEA'!AH126   <- as written in CE40  (pattern 52 of 66 in this row)  fmt #,##0.0
        values: CE=1.996733871
    CF  ='Simple CEA'!AI110   <- as written in CF40  (pattern 53 of 66 in this row)  fmt #,##0.0
        values: CF=69.53886808
    CH  ='Simple CEA'!AI126   <- as written in CH40  (pattern 54 of 66 in this row)  fmt #,##0.0
        values: CH=21.24798747
    CI  ='Simple CEA'!AJ110   <- as written in CI40  (pattern 55 of 66 in this row)  fmt #,##0.0
        values: CI=46.19889226
    CK  ='Simple CEA'!AJ126   <- as written in CK40  (pattern 56 of 66 in this row)  fmt #,##0.0
        values: CK=14.11632819
    CL  ='Simple CEA'!AK110   <- as written in CL40  (pattern 57 of 66 in this row)  fmt #,##0.0
        values: CL=3.448646351
    CN  ='Simple CEA'!AK126   <- as written in CN40  (pattern 58 of 66 in this row)  fmt #,##0.0
        values: CN=1.149548784
    CO  ='Simple CEA'!AL110   <- as written in CO40  (pattern 59 of 66 in this row)  fmt #,##0.0
        values: CO=8.201785937
    CQ  ='Simple CEA'!AL126   <- as written in CQ40  (pattern 60 of 66 in this row)  fmt #,##0.0
        values: CQ=2.050446484
    CR  ='Simple CEA'!AM110   <- as written in CR40  (pattern 61 of 66 in this row)  fmt #,##0.0
        values: CR=28.92450797
    CT  ='Simple CEA'!AM126   <- as written in CT40  (pattern 62 of 66 in this row)  fmt #,##0.0
        values: CT=7.231126993
    CU  ='Simple CEA'!AN110   <- as written in CU40  (pattern 63 of 66 in this row)  fmt #,##0.0
        values: CU=#REF!
    CW  ='Simple CEA'!AN126   <- as written in CW40  (pattern 64 of 66 in this row)  fmt #,##0.0
        values: CW=#REF!
    CX  ='Simple CEA'!AO110   <- as written in CX40  (pattern 65 of 66 in this row)  fmt #,##0.0
        values: CX=#REF!
    CZ  ='Simple CEA'!AO126   <- as written in CZ40  (pattern 66 of 66 in this row)  fmt #,##0.0
        values: CZ=#REF!
[41] E="Proportion of reached children who would have received VAS in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F  ='Simple CEA'!I111   <- as written in F41  (pattern 1 of 66 in this row)  fmt #,##0.0
        values: F=7.971063898
    H  ='Simple CEA'!I127   <- as written in H41  (pattern 2 of 66 in this row)  fmt #,##0.0
        values: H=5.732217864
    I  ='Simple CEA'!J111   <- as written in I41  (pattern 3 of 66 in this row)  fmt #,##0.0
        values: I=8.89754958
    K  ='Simple CEA'!J127   <- as written in K41  (pattern 4 of 66 in this row)  fmt #,##0.0
        values: K=7.138883118
    L  ='Simple CEA'!K111   <- as written in L41  (pattern 5 of 66 in this row)  fmt #,##0.0
        values: L=7.220601266
    N  ='Simple CEA'!K127   <- as written in N41  (pattern 6 of 66 in this row)  fmt #,##0.0
        values: N=4.180348101
    O  ='Simple CEA'!L111   <- as written in O41  (pattern 7 of 66 in this row)  fmt #,##0.0
        values: O=31.74793168
    Q  ='Simple CEA'!L127   <- as written in Q41  (pattern 8 of 66 in this row)  fmt #,##0.0
        values: Q=26.89236566
    R  ='Simple CEA'!M111   <- as written in R41  (pattern 9 of 66 in this row)  fmt #,##0.0
        values: R=11.91618133
    T  ='Simple CEA'!M127   <- as written in T41  (pattern 10 of 66 in this row)  fmt #,##0.0
        values: T=10.38338293
    U  ='Simple CEA'!N111   <- as written in U41  (pattern 11 of 66 in this row)  fmt #,##0.0
        values: U=13.19267006
    W  ='Simple CEA'!N127   <- as written in W41  (pattern 12 of 66 in this row)  fmt #,##0.0
        values: W=10.29992513
    X  ='Simple CEA'!O111   <- as written in X41  (pattern 13 of 66 in this row)  fmt #,##0.0
        values: X=18.31046599
    Z  ='Simple CEA'!O127   <- as written in Z41  (pattern 14 of 66 in this row)  fmt #,##0.0
        values: Z=15.08427474
    AA  ='Simple CEA'!P111   <- as written in AA41  (pattern 15 of 66 in this row)  fmt #,##0.0
        values: AA=79.13069972
    AC  ='Simple CEA'!P127   <- as written in AC41  (pattern 16 of 66 in this row)  fmt #,##0.0
        values: AC=73.54500327
    AD  ='Simple CEA'!Q111   <- as written in AD41  (pattern 17 of 66 in this row)  fmt #,##0.0
        values: AD=10.1117014
    AF  ='Simple CEA'!Q127   <- as written in AF41  (pattern 18 of 66 in this row)  fmt #,##0.0
        values: AF=5.514819844
    AG  ='Simple CEA'!R111   <- as written in AG41  (pattern 19 of 66 in this row)  fmt #,##0.0
        values: AG=4.173285958
    AI  ='Simple CEA'!R127   <- as written in AI41  (pattern 20 of 66 in this row)  fmt #,##0.0
        values: AI=2.276068023
    AJ  ='Simple CEA'!S111   <- as written in AJ41  (pattern 21 of 66 in this row)  fmt #,##0.0
        values: AJ=1.773575742
    AL  ='Simple CEA'!S127   <- as written in AL41  (pattern 22 of 66 in this row)  fmt #,##0.0
        values: AL=0.9672903016
    AM  ='Simple CEA'!T111   <- as written in AM41  (pattern 23 of 66 in this row)  fmt #,##0.0
        values: AM=4.143031209
    AO  ='Simple CEA'!T127   <- as written in AO41  (pattern 24 of 66 in this row)  fmt #,##0.0
        values: AO=2.259567389
    AP  ='Simple CEA'!U111   <- as written in AP41  (pattern 25 of 66 in this row)  fmt #,##0.0
        values: AP=2.719954591
    AR  ='Simple CEA'!U127   <- as written in AR41  (pattern 26 of 66 in this row)  fmt #,##0.0
        values: AR=1.48343577
    AS  ='Simple CEA'!V111   <- as written in AS41  (pattern 27 of 66 in this row)  fmt #,##0.0
        values: AS=4.441880845
    AU  ='Simple CEA'!V127   <- as written in AU41  (pattern 28 of 66 in this row)  fmt #,##0.0
        values: AU=2.422556962
    AV  ='Simple CEA'!W111   <- as written in AV41  (pattern 29 of 66 in this row)  fmt #,##0.0
        values: AV=3.233366861
    AX  ='Simple CEA'!W127   <- as written in AX41  (pattern 30 of 66 in this row)  fmt #,##0.0
        values: AX=1.763445638
    AY  ='Simple CEA'!X111   <- as written in AY41  (pattern 31 of 66 in this row)  fmt #,##0.0
        values: AY=3.082221203
    BA  ='Simple CEA'!X127   <- as written in BA41  (pattern 32 of 66 in this row)  fmt #,##0.0
        values: BA=1.681012323
    BB  ='Simple CEA'!Y111   <- as written in BB41  (pattern 33 of 66 in this row)  fmt #,##0.0
        values: BB=3.585761807
    BD  ='Simple CEA'!Y127   <- as written in BD41  (pattern 34 of 66 in this row)  fmt #,##0.0
        values: BD=1.955638283
    BE  ='Simple CEA'!Z111   <- as written in BE41  (pattern 35 of 66 in this row)  fmt #,##0.0
        values: BE=4.504196893
    BG  ='Simple CEA'!Z127   <- as written in BG41  (pattern 36 of 66 in this row)  fmt #,##0.0
        values: BG=2.456543506
    BH  ='Simple CEA'!AA111   <- as written in BH41  (pattern 37 of 66 in this row)  fmt #,##0.0
        values: BH=8.717912295
    BJ  ='Simple CEA'!AA127   <- as written in BJ41  (pattern 38 of 66 in this row)  fmt #,##0.0
        values: BJ=4.754661339
    BK  ='Simple CEA'!AB111   <- as written in BK41  (pattern 39 of 66 in this row)  fmt #,##0.0
        values: BK=2.547460594
    BM  ='Simple CEA'!AB127   <- as written in BM41  (pattern 40 of 66 in this row)  fmt #,##0.0
        values: BM=1.389359286
    BN  ='Simple CEA'!AC111   <- as written in BN41  (pattern 41 of 66 in this row)  fmt #,##0.0
        values: BN=1.93659749
    BP  ='Simple CEA'!AC127   <- as written in BP41  (pattern 42 of 66 in this row)  fmt #,##0.0
        values: BP=1.056200717
    BQ  ='Simple CEA'!AD111   <- as written in BQ41  (pattern 43 of 66 in this row)  fmt #,##0.0
        values: BQ=4.923540065
    BS  ='Simple CEA'!AD127   <- as written in BS41  (pattern 44 of 66 in this row)  fmt #,##0.0
        values: BS=2.685249038
    BT  ='Simple CEA'!AE111   <- as written in BT41  (pattern 45 of 66 in this row)  fmt #,##0.0
        values: BT=14.28212014
    BV  ='Simple CEA'!AE127   <- as written in BV41  (pattern 46 of 66 in this row)  fmt #,##0.0
        values: BV=7.789324117
    BW  ='Simple CEA'!AF111   <- as written in BW41  (pattern 47 of 66 in this row)  fmt #,##0.0
        values: BW=11.89062608
    BY  ='Simple CEA'!AF127   <- as written in BY41  (pattern 48 of 66 in this row)  fmt #,##0.0
        values: BY=8.117217063
    BZ  ='Simple CEA'!AG111   <- as written in BZ41  (pattern 49 of 66 in this row)  fmt #,##0.0
        values: BZ=10.97796859
    CB  ='Simple CEA'!AG127   <- as written in CB41  (pattern 50 of 66 in this row)  fmt #,##0.0
        values: CB=7.841406139
    CC  ='Simple CEA'!AH111   <- as written in CC41  (pattern 51 of 66 in this row)  fmt #,##0.0
        values: CC=4.607357199
    CE  ='Simple CEA'!AH127   <- as written in CE41  (pattern 52 of 66 in this row)  fmt #,##0.0
        values: CE=2.580884738
    CF  ='Simple CEA'!AI111   <- as written in CF41  (pattern 53 of 66 in this row)  fmt #,##0.0
        values: CF=44.10670947
    CH  ='Simple CEA'!AI127   <- as written in CH41  (pattern 54 of 66 in this row)  fmt #,##0.0
        values: CH=32.38604542
    CI  ='Simple CEA'!AJ111   <- as written in CI41  (pattern 55 of 66 in this row)  fmt #,##0.0
        values: CI=30.20151268
    CK  ='Simple CEA'!AJ127   <- as written in CK41  (pattern 56 of 66 in this row)  fmt #,##0.0
        values: CK=20.61726881
    CL  ='Simple CEA'!AK111   <- as written in CL41  (pattern 57 of 66 in this row)  fmt #,##0.0
        values: CL=2.754907027
    CN  ='Simple CEA'!AK127   <- as written in CN41  (pattern 58 of 66 in this row)  fmt #,##0.0
        values: CN=1.383468594
    CO  ='Simple CEA'!AL111   <- as written in CO41  (pattern 59 of 66 in this row)  fmt #,##0.0
        values: CO=4.323512872
    CQ  ='Simple CEA'!AL127   <- as written in CQ41  (pattern 60 of 66 in this row)  fmt #,##0.0
        values: CQ=3.058094471
    CR  ='Simple CEA'!AM111   <- as written in CR41  (pattern 61 of 66 in this row)  fmt #,##0.0
        values: CR=13.59451875
    CT  ='Simple CEA'!AM127   <- as written in CT41  (pattern 62 of 66 in this row)  fmt #,##0.0
        values: CT=11.85904827
    CU  ='Simple CEA'!AN111   <- as written in CU41  (pattern 63 of 66 in this row)  fmt #,##0.0
        values: CU=#REF!
    CW  ='Simple CEA'!AN127   <- as written in CW41  (pattern 64 of 66 in this row)  fmt #,##0.0
        values: CW=#REF!
    CX  ='Simple CEA'!AO111   <- as written in CX41  (pattern 65 of 66 in this row)  fmt #,##0.0
        values: CX=#REF!
    CZ  ='Simple CEA'!AO127   <- as written in CZ41  (pattern 66 of 66 in this row)  fmt #,##0.0
        values: CZ=#REF!
[42] E="Mortality rate among people under age five" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F  ='Simple CEA'!I112   <- as written in F42  (pattern 1 of 66 in this row)  fmt #,##0.0
        values: F=5.138730661
    H  ='Simple CEA'!I128   <- as written in H42  (pattern 2 of 66 in this row)  fmt #,##0.0
        values: H=8.564551101
    I  ='Simple CEA'!J112   <- as written in I42  (pattern 3 of 66 in this row)  fmt #,##0.0
        values: I=6.057628923
    K  ='Simple CEA'!J128   <- as written in K42  (pattern 4 of 66 in this row)  fmt #,##0.0
        values: K=10.09604821
    L  ='Simple CEA'!K112   <- as written in L42  (pattern 5 of 66 in this row)  fmt #,##0.0
        values: L=4.275356013
    N  ='Simple CEA'!K128   <- as written in N42  (pattern 6 of 66 in this row)  fmt #,##0.0
        values: N=7.125593354
    O  ='Simple CEA'!L112   <- as written in O42  (pattern 7 of 66 in this row)  fmt #,##0.0
        values: O=22.41030472
    Q  ='Simple CEA'!L128   <- as written in Q42  (pattern 8 of 66 in this row)  fmt #,##0.0
        values: Q=37.35050786
    R  ='Simple CEA'!M112   <- as written in R42  (pattern 9 of 66 in this row)  fmt #,##0.0
        values: R=8.553936395
    T  ='Simple CEA'!M128   <- as written in T42  (pattern 10 of 66 in this row)  fmt #,##0.0
        values: T=14.25656066
    U  ='Simple CEA'!N112   <- as written in U42  (pattern 11 of 66 in this row)  fmt #,##0.0
        values: U=8.809723198
    W  ='Simple CEA'!N128   <- as written in W42  (pattern 12 of 66 in this row)  fmt #,##0.0
        values: W=14.682872
    X  ='Simple CEA'!O112   <- as written in X42  (pattern 13 of 66 in this row)  fmt #,##0.0
        values: X=12.69585945
    Z  ='Simple CEA'!O128   <- as written in Z42  (pattern 14 of 66 in this row)  fmt #,##0.0
        values: Z=21.15976575
    AA  ='Simple CEA'!P112   <- as written in AA42  (pattern 15 of 66 in this row)  fmt #,##0.0
        values: AA=59.34802479
    AC  ='Simple CEA'!P128   <- as written in AC42  (pattern 16 of 66 in this row)  fmt #,##0.0
        values: AC=98.91337465
    AD  ='Simple CEA'!Q112   <- as written in AD42  (pattern 17 of 66 in this row)  fmt #,##0.0
        values: AD=5.859945467
    AF  ='Simple CEA'!Q128   <- as written in AF42  (pattern 18 of 66 in this row)  fmt #,##0.0
        values: AF=9.766575778
    AG  ='Simple CEA'!R112   <- as written in AG42  (pattern 19 of 66 in this row)  fmt #,##0.0
        values: AG=2.418507743
    AI  ='Simple CEA'!R128   <- as written in AI42  (pattern 20 of 66 in this row)  fmt #,##0.0
        values: AI=4.030846238
    AJ  ='Simple CEA'!S112   <- as written in AJ42  (pattern 21 of 66 in this row)  fmt #,##0.0
        values: AJ=1.027824766
    AL  ='Simple CEA'!S128   <- as written in AL42  (pattern 22 of 66 in this row)  fmt #,##0.0
        values: AL=1.713041277
    AM  ='Simple CEA'!T112   <- as written in AM42  (pattern 23 of 66 in this row)  fmt #,##0.0
        values: AM=2.400974474
    AO  ='Simple CEA'!T128   <- as written in AO42  (pattern 24 of 66 in this row)  fmt #,##0.0
        values: AO=4.001624124
    AP  ='Simple CEA'!U112   <- as written in AP42  (pattern 25 of 66 in this row)  fmt #,##0.0
        values: AP=1.576271386
    AR  ='Simple CEA'!U128   <- as written in AR42  (pattern 26 of 66 in this row)  fmt #,##0.0
        values: AR=2.627118976
    AS  ='Simple CEA'!V112   <- as written in AS42  (pattern 27 of 66 in this row)  fmt #,##0.0
        values: AS=2.574164178
    AU  ='Simple CEA'!V128   <- as written in AU42  (pattern 28 of 66 in this row)  fmt #,##0.0
        values: AU=4.290273629
    AV  ='Simple CEA'!W112   <- as written in AV42  (pattern 29 of 66 in this row)  fmt #,##0.0
        values: AV=1.873804687
    AX  ='Simple CEA'!W128   <- as written in AX42  (pattern 30 of 66 in this row)  fmt #,##0.0
        values: AX=3.123007812
    AY  ='Simple CEA'!X112   <- as written in AY42  (pattern 31 of 66 in this row)  fmt #,##0.0
        values: AY=1.786212572
    BA  ='Simple CEA'!X128   <- as written in BA42  (pattern 32 of 66 in this row)  fmt #,##0.0
        values: BA=2.977020954
    BB  ='Simple CEA'!Y112   <- as written in BB42  (pattern 33 of 66 in this row)  fmt #,##0.0
        values: BB=2.078025034
    BD  ='Simple CEA'!Y128   <- as written in BD42  (pattern 34 of 66 in this row)  fmt #,##0.0
        values: BD=3.463375056
    BE  ='Simple CEA'!Z112   <- as written in BE42  (pattern 35 of 66 in this row)  fmt #,##0.0
        values: BE=2.61027765
    BG  ='Simple CEA'!Z128   <- as written in BG42  (pattern 36 of 66 in this row)  fmt #,##0.0
        values: BG=4.350462749
    BH  ='Simple CEA'!AA112   <- as written in BH42  (pattern 37 of 66 in this row)  fmt #,##0.0
        values: BH=5.052215113
    BJ  ='Simple CEA'!AA128   <- as written in BJ42  (pattern 38 of 66 in this row)  fmt #,##0.0
        values: BJ=8.420358522
    BK  ='Simple CEA'!AB112   <- as written in BK42  (pattern 39 of 66 in this row)  fmt #,##0.0
        values: BK=1.476307455
    BM  ='Simple CEA'!AB128   <- as written in BM42  (pattern 40 of 66 in this row)  fmt #,##0.0
        values: BM=2.460512425
    BN  ='Simple CEA'!AC112   <- as written in BN42  (pattern 41 of 66 in this row)  fmt #,##0.0
        values: BN=1.122299328
    BP  ='Simple CEA'!AC128   <- as written in BP42  (pattern 42 of 66 in this row)  fmt #,##0.0
        values: BP=1.87049888
    BQ  ='Simple CEA'!AD112   <- as written in BQ42  (pattern 43 of 66 in this row)  fmt #,##0.0
        values: BQ=2.853295914
    BS  ='Simple CEA'!AD128   <- as written in BS42  (pattern 44 of 66 in this row)  fmt #,##0.0
        values: BS=4.755493189
    BT  ='Simple CEA'!AE112   <- as written in BT42  (pattern 45 of 66 in this row)  fmt #,##0.0
        values: BT=8.276791598
    BV  ='Simple CEA'!AE128   <- as written in BV42  (pattern 46 of 66 in this row)  fmt #,##0.0
        values: BV=13.79465266
    BW  ='Simple CEA'!AF112   <- as written in BW42  (pattern 47 of 66 in this row)  fmt #,##0.0
        values: BW=7.502941177
    BY  ='Simple CEA'!AF128   <- as written in BY42  (pattern 48 of 66 in this row)  fmt #,##0.0
        values: BY=12.50490196
    BZ  ='Simple CEA'!AG112   <- as written in BZ42  (pattern 49 of 66 in this row)  fmt #,##0.0
        values: BZ=7.057265525
    CB  ='Simple CEA'!AG128   <- as written in CB42  (pattern 50 of 66 in this row)  fmt #,##0.0
        values: CB=11.76210921
    CC  ='Simple CEA'!AH112   <- as written in CC42  (pattern 51 of 66 in this row)  fmt #,##0.0
        values: CC=2.695590726
    CE  ='Simple CEA'!AH128   <- as written in CE42  (pattern 52 of 66 in this row)  fmt #,##0.0
        values: CE=4.492651211
    CF  ='Simple CEA'!AI112   <- as written in CF42  (pattern 53 of 66 in this row)  fmt #,##0.0
        values: CF=28.68478308
    CH  ='Simple CEA'!AI128   <- as written in CH42  (pattern 54 of 66 in this row)  fmt #,##0.0
        values: CH=47.80797181
    CI  ='Simple CEA'!AJ112   <- as written in CI42  (pattern 55 of 66 in this row)  fmt #,##0.0
        values: CI=19.05704306
    CK  ='Simple CEA'!AJ128   <- as written in CK42  (pattern 56 of 66 in this row)  fmt #,##0.0
        values: CK=31.76173843
    CL  ='Simple CEA'!AK112   <- as written in CL42  (pattern 57 of 66 in this row)  fmt #,##0.0
        values: CL=1.551890858
    CN  ='Simple CEA'!AK128   <- as written in CN42  (pattern 58 of 66 in this row)  fmt #,##0.0
        values: CN=2.586484763
    CO  ='Simple CEA'!AL112   <- as written in CO42  (pattern 59 of 66 in this row)  fmt #,##0.0
        values: CO=2.768102754
    CQ  ='Simple CEA'!AL128   <- as written in CQ42  (pattern 60 of 66 in this row)  fmt #,##0.0
        values: CQ=4.613504589
    CR  ='Simple CEA'!AM112   <- as written in CR42  (pattern 61 of 66 in this row)  fmt #,##0.0
        values: CR=9.762021441
    CT  ='Simple CEA'!AM128   <- as written in CT42  (pattern 62 of 66 in this row)  fmt #,##0.0
        values: CT=16.27003574
    CU  ='Simple CEA'!AN112   <- as written in CU42  (pattern 63 of 66 in this row)  fmt #,##0.0
        values: CU=#REF!
    CW  ='Simple CEA'!AN128   <- as written in CW42  (pattern 64 of 66 in this row)  fmt #,##0.0
        values: CW=#REF!
    CX  ='Simple CEA'!AO112   <- as written in CX42  (pattern 65 of 66 in this row)  fmt #,##0.0
        values: CX=#REF!
    CZ  ='Simple CEA'!AO128   <- as written in CZ42  (pattern 66 of 66 in this row)  fmt #,##0.0
        values: CZ=#REF!
[43] E="Effect of VAS on under-five mortality" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F  ='Simple CEA'!I113   <- as written in F43  (pattern 1 of 66 in this row)  fmt #,##0.0
        values: F=1.370328176
    H  ='Simple CEA'!I129   <- as written in H43  (pattern 2 of 66 in this row)  fmt #,##0.0
        values: H=11.99037154
    I  ='Simple CEA'!J113   <- as written in I43  (pattern 3 of 66 in this row)  fmt #,##0.0
        values: I=1.615367713
    K  ='Simple CEA'!J129   <- as written in K43  (pattern 4 of 66 in this row)  fmt #,##0.0
        values: K=14.13446749
    L  ='Simple CEA'!K113   <- as written in L43  (pattern 5 of 66 in this row)  fmt #,##0.0
        values: L=1.140094937
    N  ='Simple CEA'!K129   <- as written in N43  (pattern 6 of 66 in this row)  fmt #,##0.0
        values: N=9.975830696
    O  ='Simple CEA'!L113   <- as written in O43  (pattern 7 of 66 in this row)  fmt #,##0.0
        values: O=5.976081258
    Q  ='Simple CEA'!L129   <- as written in Q43  (pattern 8 of 66 in this row)  fmt #,##0.0
        values: Q=52.29071101
    R  ='Simple CEA'!M113   <- as written in R43  (pattern 9 of 66 in this row)  fmt #,##0.0
        values: R=2.281049705
    T  ='Simple CEA'!M129   <- as written in T43  (pattern 10 of 66 in this row)  fmt #,##0.0
        values: T=19.95918492
    U  ='Simple CEA'!N113   <- as written in U43  (pattern 11 of 66 in this row)  fmt #,##0.0
        values: U=2.34925952
    W  ='Simple CEA'!N129   <- as written in W43  (pattern 12 of 66 in this row)  fmt #,##0.0
        values: W=20.5560208
    X  ='Simple CEA'!O113   <- as written in X43  (pattern 13 of 66 in this row)  fmt #,##0.0
        values: X=3.38556252
    Z  ='Simple CEA'!O129   <- as written in Z43  (pattern 14 of 66 in this row)  fmt #,##0.0
        values: Z=29.62367205
    AA  ='Simple CEA'!P113   <- as written in AA43  (pattern 15 of 66 in this row)  fmt #,##0.0
        values: AA=15.82613994
    AC  ='Simple CEA'!P129   <- as written in AC43  (pattern 16 of 66 in this row)  fmt #,##0.0
        values: AC=138.4787245
    AD  ='Simple CEA'!Q113   <- as written in AD43  (pattern 17 of 66 in this row)  fmt #,##0.0
        values: AD=1.562652125
    AF  ='Simple CEA'!Q129   <- as written in AF43  (pattern 18 of 66 in this row)  fmt #,##0.0
        values: AF=13.67320609
    AG  ='Simple CEA'!R113   <- as written in AG43  (pattern 19 of 66 in this row)  fmt #,##0.0
        values: AG=0.6449353981
    AI  ='Simple CEA'!R129   <- as written in AI43  (pattern 20 of 66 in this row)  fmt #,##0.0
        values: AI=5.643184733
    AJ  ='Simple CEA'!S113   <- as written in AJ43  (pattern 21 of 66 in this row)  fmt #,##0.0
        values: AJ=0.2740866044
    AL  ='Simple CEA'!S129   <- as written in AL43  (pattern 22 of 66 in this row)  fmt #,##0.0
        values: AL=2.398257788
    AM  ='Simple CEA'!T113   <- as written in AM43  (pattern 23 of 66 in this row)  fmt #,##0.0
        values: AM=0.6402598598
    AO  ='Simple CEA'!T129   <- as written in AO43  (pattern 24 of 66 in this row)  fmt #,##0.0
        values: AO=5.602273773
    AP  ='Simple CEA'!U113   <- as written in AP43  (pattern 25 of 66 in this row)  fmt #,##0.0
        values: AP=0.4203390362
    AR  ='Simple CEA'!U129   <- as written in AR43  (pattern 26 of 66 in this row)  fmt #,##0.0
        values: AR=3.677966567
    AS  ='Simple CEA'!V113   <- as written in AS43  (pattern 27 of 66 in this row)  fmt #,##0.0
        values: AS=0.6864437807
    AU  ='Simple CEA'!V129   <- as written in AU43  (pattern 28 of 66 in this row)  fmt #,##0.0
        values: AU=6.006383081
    AV  ='Simple CEA'!W113   <- as written in AV43  (pattern 29 of 66 in this row)  fmt #,##0.0
        values: AV=0.4996812499
    AX  ='Simple CEA'!W129   <- as written in AX43  (pattern 30 of 66 in this row)  fmt #,##0.0
        values: AX=4.372210936
    AY  ='Simple CEA'!X113   <- as written in AY43  (pattern 31 of 66 in this row)  fmt #,##0.0
        values: AY=0.4763233526
    BA  ='Simple CEA'!X129   <- as written in BA43  (pattern 32 of 66 in this row)  fmt #,##0.0
        values: BA=4.167829335
    BB  ='Simple CEA'!Y113   <- as written in BB43  (pattern 33 of 66 in this row)  fmt #,##0.0
        values: BB=0.554140009
    BD  ='Simple CEA'!Y129   <- as written in BD43  (pattern 34 of 66 in this row)  fmt #,##0.0
        values: BD=4.848725079
    BE  ='Simple CEA'!Z113   <- as written in BE43  (pattern 35 of 66 in this row)  fmt #,##0.0
        values: BE=0.6960740399
    BG  ='Simple CEA'!Z129   <- as written in BG43  (pattern 36 of 66 in this row)  fmt #,##0.0
        values: BG=6.090647849
    BH  ='Simple CEA'!AA113   <- as written in BH43  (pattern 37 of 66 in this row)  fmt #,##0.0
        values: BH=1.347257363
    BJ  ='Simple CEA'!AA129   <- as written in BJ43  (pattern 38 of 66 in this row)  fmt #,##0.0
        values: BJ=11.78850193
    BK  ='Simple CEA'!AB113   <- as written in BK43  (pattern 39 of 66 in this row)  fmt #,##0.0
        values: BK=0.393681988
    BM  ='Simple CEA'!AB129   <- as written in BM43  (pattern 40 of 66 in this row)  fmt #,##0.0
        values: BM=3.444717395
    BN  ='Simple CEA'!AC113   <- as written in BN43  (pattern 41 of 66 in this row)  fmt #,##0.0
        values: BN=0.2992798208
    BP  ='Simple CEA'!AC129   <- as written in BP43  (pattern 42 of 66 in this row)  fmt #,##0.0
        values: BP=2.618698432
    BQ  ='Simple CEA'!AD113   <- as written in BQ43  (pattern 43 of 66 in this row)  fmt #,##0.0
        values: BQ=0.7608789103
    BS  ='Simple CEA'!AD129   <- as written in BS43  (pattern 44 of 66 in this row)  fmt #,##0.0
        values: BS=6.657690465
    BT  ='Simple CEA'!AE113   <- as written in BT43  (pattern 45 of 66 in this row)  fmt #,##0.0
        values: BT=2.207144426
    BV  ='Simple CEA'!AE129   <- as written in BV43  (pattern 46 of 66 in this row)  fmt #,##0.0
        values: BV=19.31251373
    BW  ='Simple CEA'!AF113   <- as written in BW43  (pattern 47 of 66 in this row)  fmt #,##0.0
        values: BW=2.000784314
    BY  ='Simple CEA'!AF129   <- as written in BY43  (pattern 48 of 66 in this row)  fmt #,##0.0
        values: BY=17.50686275
    BZ  ='Simple CEA'!AG113   <- as written in BZ43  (pattern 49 of 66 in this row)  fmt #,##0.0
        values: BZ=1.881937473
    CB  ='Simple CEA'!AG129   <- as written in CB43  (pattern 50 of 66 in this row)  fmt #,##0.0
        values: CB=16.46695289
    CC  ='Simple CEA'!AH113   <- as written in CC43  (pattern 51 of 66 in this row)  fmt #,##0.0
        values: CC=0.7188241937
    CE  ='Simple CEA'!AH129   <- as written in CE43  (pattern 52 of 66 in this row)  fmt #,##0.0
        values: CE=6.289711695
    CF  ='Simple CEA'!AI113   <- as written in CF43  (pattern 53 of 66 in this row)  fmt #,##0.0
        values: CF=7.649275489
    CH  ='Simple CEA'!AI129   <- as written in CH43  (pattern 54 of 66 in this row)  fmt #,##0.0
        values: CH=66.93116053
    CI  ='Simple CEA'!AJ113   <- as written in CI43  (pattern 55 of 66 in this row)  fmt #,##0.0
        values: CI=5.081878149
    CK  ='Simple CEA'!AJ129   <- as written in CK43  (pattern 56 of 66 in this row)  fmt #,##0.0
        values: CK=44.4664338
    CL  ='Simple CEA'!AK113   <- as written in CL43  (pattern 57 of 66 in this row)  fmt #,##0.0
        values: CL=0.4138375621
    CN  ='Simple CEA'!AK129   <- as written in CN43  (pattern 58 of 66 in this row)  fmt #,##0.0
        values: CN=3.621078668
    CO  ='Simple CEA'!AL113   <- as written in CO43  (pattern 59 of 66 in this row)  fmt #,##0.0
        values: CO=0.7381607343
    CQ  ='Simple CEA'!AL129   <- as written in CQ43  (pattern 60 of 66 in this row)  fmt #,##0.0
        values: CQ=6.643446609
    CR  ='Simple CEA'!AM113   <- as written in CR43  (pattern 61 of 66 in this row)  fmt #,##0.0
        values: CR=2.603205718
    CT  ='Simple CEA'!AM129   <- as written in CT43  (pattern 62 of 66 in this row)  fmt #,##0.0
        values: CT=22.77805003
    CU  ='Simple CEA'!AN113   <- as written in CU43  (pattern 63 of 66 in this row)  fmt #,##0.0
        values: CU=#REF!
    CW  ='Simple CEA'!AN129   <- as written in CW43  (pattern 64 of 66 in this row)  fmt #,##0.0
        values: CW=#REF!
    CX  ='Simple CEA'!AO113   <- as written in CX43  (pattern 65 of 66 in this row)  fmt #,##0.0
        values: CX=#REF!
    CZ  ='Simple CEA'!AO129   <- as written in CZ43  (pattern 66 of 66 in this row)  fmt #,##0.0
        values: CZ=#REF!
[45] C="Adjustments for other benefits"
[46] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F  ='Simple CEA'!I116   <- as written in F46  (pattern 1 of 66 in this row)  fmt #,##0.0
        values: F=5.772366687
    H  ='Simple CEA'!I132   <- as written in H46  (pattern 2 of 66 in this row)  fmt #,##0.0
        values: H=8.807825357
    I  ='Simple CEA'!J116   <- as written in I46  (pattern 3 of 66 in this row)  fmt #,##0.0
        values: I=6.804570566
    K  ='Simple CEA'!J132   <- as written in K46  (pattern 4 of 66 in this row)  fmt #,##0.0
        values: K=10.38282431
    L  ='Simple CEA'!K116   <- as written in L46  (pattern 5 of 66 in this row)  fmt #,##0.0
        values: L=4.802532814
    N  ='Simple CEA'!K132   <- as written in N46  (pattern 6 of 66 in this row)  fmt #,##0.0
        values: N=7.327994321
    O  ='Simple CEA'!L116   <- as written in O46  (pattern 7 of 66 in this row)  fmt #,##0.0
        values: O=25.17362846
    Q  ='Simple CEA'!L132   <- as written in Q46  (pattern 8 of 66 in this row)  fmt #,##0.0
        values: Q=38.41144111
    R  ='Simple CEA'!M116   <- as written in R46  (pattern 9 of 66 in this row)  fmt #,##0.0
        values: R=9.608687583
    T  ='Simple CEA'!M132   <- as written in T46  (pattern 10 of 66 in this row)  fmt #,##0.0
        values: T=14.66151524
    U  ='Simple CEA'!N116   <- as written in U46  (pattern 11 of 66 in this row)  fmt #,##0.0
        values: U=9.896014418
    W  ='Simple CEA'!N132   <- as written in W46  (pattern 12 of 66 in this row)  fmt #,##0.0
        values: W=15.09993586
    X  ='Simple CEA'!O116   <- as written in X46  (pattern 13 of 66 in this row)  fmt #,##0.0
        values: X=14.26133436
    Z  ='Simple CEA'!O132   <- as written in Z46  (pattern 14 of 66 in this row)  fmt #,##0.0
        values: Z=21.7608044
    AA  ='Simple CEA'!P116   <- as written in AA46  (pattern 15 of 66 in this row)  fmt #,##0.0
        values: AA=66.66598891
    AC  ='Simple CEA'!P132   <- as written in AC46  (pattern 16 of 66 in this row)  fmt #,##0.0
        values: AC=101.7229881
    AD  ='Simple CEA'!Q116   <- as written in AD46  (pattern 17 of 66 in this row)  fmt #,##0.0
        values: AD=6.582511565
    AF  ='Simple CEA'!Q132   <- as written in AF46  (pattern 18 of 66 in this row)  fmt #,##0.0
        values: AF=10.04399329
    AG  ='Simple CEA'!R116   <- as written in AG46  (pattern 19 of 66 in this row)  fmt #,##0.0
        values: AG=2.716724119
    AI  ='Simple CEA'!R132   <- as written in AI46  (pattern 20 of 66 in this row)  fmt #,##0.0
        values: AI=4.14534157
    AJ  ='Simple CEA'!S116   <- as written in AJ46  (pattern 21 of 66 in this row)  fmt #,##0.0
        values: AJ=1.154561668
    AL  ='Simple CEA'!S132   <- as written in AL46  (pattern 22 of 66 in this row)  fmt #,##0.0
        values: AL=1.761699851
    AM  ='Simple CEA'!T116   <- as written in AM46  (pattern 23 of 66 in this row)  fmt #,##0.0
        values: AM=2.697028894
    AO  ='Simple CEA'!T132   <- as written in AO46  (pattern 24 of 66 in this row)  fmt #,##0.0
        values: AO=4.115289407
    AP  ='Simple CEA'!U116   <- as written in AP46  (pattern 25 of 66 in this row)  fmt #,##0.0
        values: AP=1.770635014
    AR  ='Simple CEA'!U132   <- as written in AR46  (pattern 26 of 66 in this row)  fmt #,##0.0
        values: AR=2.701741733
    AS  ='Simple CEA'!V116   <- as written in AS46  (pattern 27 of 66 in this row)  fmt #,##0.0
        values: AS=2.891573917
    AU  ='Simple CEA'!V132   <- as written in AU46  (pattern 28 of 66 in this row)  fmt #,##0.0
        values: AU=4.412137941
    AV  ='Simple CEA'!W116   <- as written in AV46  (pattern 29 of 66 in this row)  fmt #,##0.0
        values: AV=2.10485594
    AX  ='Simple CEA'!W132   <- as written in AX46  (pattern 30 of 66 in this row)  fmt #,##0.0
        values: AX=3.211716186
    AY  ='Simple CEA'!X116   <- as written in AY46  (pattern 31 of 66 in this row)  fmt #,##0.0
        values: AY=2.006463197
    BA  ='Simple CEA'!X132   <- as written in BA46  (pattern 32 of 66 in this row)  fmt #,##0.0
        values: BA=3.061582602
    BB  ='Simple CEA'!Y116   <- as written in BB46  (pattern 33 of 66 in this row)  fmt #,##0.0
        values: BB=2.334257869
    BD  ='Simple CEA'!Y132   <- as written in BD46  (pattern 34 of 66 in this row)  fmt #,##0.0
        values: BD=3.56175149
    BE  ='Simple CEA'!Z116   <- as written in BE46  (pattern 35 of 66 in this row)  fmt #,##0.0
        values: BE=2.932140395
    BG  ='Simple CEA'!Z132   <- as written in BG46  (pattern 36 of 66 in this row)  fmt #,##0.0
        values: BG=4.47403672
    BH  ='Simple CEA'!AA116   <- as written in BH46  (pattern 37 of 66 in this row)  fmt #,##0.0
        values: BH=5.675183258
    BJ  ='Simple CEA'!AA132   <- as written in BJ46  (pattern 38 of 66 in this row)  fmt #,##0.0
        values: BJ=8.659537018
    BK  ='Simple CEA'!AB116   <- as written in BK46  (pattern 39 of 66 in this row)  fmt #,##0.0
        values: BK=1.658344937
    BM  ='Simple CEA'!AB132   <- as written in BM46  (pattern 40 of 66 in this row)  fmt #,##0.0
        values: BM=2.530402758
    BN  ='Simple CEA'!AC116   <- as written in BN46  (pattern 41 of 66 in this row)  fmt #,##0.0
        values: BN=1.260685504
    BP  ='Simple CEA'!AC132   <- as written in BP46  (pattern 42 of 66 in this row)  fmt #,##0.0
        values: BP=1.923630003
    BQ  ='Simple CEA'!AD116   <- as written in BQ46  (pattern 43 of 66 in this row)  fmt #,##0.0
        values: BQ=3.205124255
    BS  ='Simple CEA'!AD132   <- as written in BS46  (pattern 44 of 66 in this row)  fmt #,##0.0
        values: BS=4.890571964
    BT  ='Simple CEA'!AE116   <- as written in BT46  (pattern 45 of 66 in this row)  fmt #,##0.0
        values: BT=9.297369185
    BV  ='Simple CEA'!AE132   <- as written in BV46  (pattern 46 of 66 in this row)  fmt #,##0.0
        values: BV=14.18648684
    BW  ='Simple CEA'!AF116   <- as written in BW46  (pattern 47 of 66 in this row)  fmt #,##0.0
        values: BW=8.428098409
    BY  ='Simple CEA'!AF132   <- as written in BY46  (pattern 48 of 66 in this row)  fmt #,##0.0
        values: BY=12.86010105
    BZ  ='Simple CEA'!AG116   <- as written in BZ46  (pattern 49 of 66 in this row)  fmt #,##0.0
        values: BZ=7.927468301
    CB  ='Simple CEA'!AG132   <- as written in CB46  (pattern 50 of 66 in this row)  fmt #,##0.0
        values: CB=12.09620942
    CC  ='Simple CEA'!AH116   <- as written in CC46  (pattern 51 of 66 in this row)  fmt #,##0.0
        values: CC=3.027973081
    CE  ='Simple CEA'!AH132   <- as written in CE46  (pattern 52 of 66 in this row)  fmt #,##0.0
        values: CE=4.620264015
    CF  ='Simple CEA'!AI116   <- as written in CF46  (pattern 53 of 66 in this row)  fmt #,##0.0
        values: CF=32.22178729
    CH  ='Simple CEA'!AI132   <- as written in CH46  (pattern 54 of 66 in this row)  fmt #,##0.0
        values: CH=49.1659471
    CI  ='Simple CEA'!AJ116   <- as written in CI46  (pattern 55 of 66 in this row)  fmt #,##0.0
        values: CI=21.40688971
    CK  ='Simple CEA'!AJ132   <- as written in CK46  (pattern 56 of 66 in this row)  fmt #,##0.0
        values: CK=32.66392387
    CL  ='Simple CEA'!AK116   <- as written in CL46  (pattern 57 of 66 in this row)  fmt #,##0.0
        values: CL=1.743248222
    CN  ='Simple CEA'!AK132   <- as written in CN46  (pattern 58 of 66 in this row)  fmt #,##0.0
        values: CN=2.659953314
    CO  ='Simple CEA'!AL116   <- as written in CO46  (pattern 59 of 66 in this row)  fmt #,##0.0
        values: CO=2.964081922
    CQ  ='Simple CEA'!AL132   <- as written in CQ46  (pattern 60 of 66 in this row)  fmt #,##0.0
        values: CQ=4.417525421
    CR  ='Simple CEA'!AM116   <- as written in CR46  (pattern 61 of 66 in this row)  fmt #,##0.0
        values: CR=10.96573669
    CT  ='Simple CEA'!AM132   <- as written in CT46  (pattern 62 of 66 in this row)  fmt #,##0.0
        values: CT=16.73218265
    CU  ='Simple CEA'!AN116   <- as written in CU46  (pattern 63 of 66 in this row)  fmt #,##0.0
        values: CU=#REF!
    CW  ='Simple CEA'!AN132   <- as written in CW46  (pattern 64 of 66 in this row)  fmt #,##0.0
        values: CW=#REF!
    CX  ='Simple CEA'!AO116   <- as written in CX46  (pattern 65 of 66 in this row)  fmt #,##0.0
        values: CX=#REF!
    CZ  ='Simple CEA'!AO132   <- as written in CZ46  (pattern 66 of 66 in this row)  fmt #,##0.0
        values: CZ=#REF!
[48] C="Supplemental adjustments"
[49] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F  ='Simple CEA'!I119   <- as written in F49  (pattern 1 of 66 in this row)  fmt #,##0.0
        values: F=6.109562204
    H  ='Simple CEA'!I135   <- as written in H49  (pattern 2 of 66 in this row)  fmt #,##0.0
        values: H=7.470039778
    I  ='Simple CEA'!J119   <- as written in I49  (pattern 3 of 66 in this row)  fmt #,##0.0
        values: I=7.202062758
    K  ='Simple CEA'!J135   <- as written in K49  (pattern 4 of 66 in this row)  fmt #,##0.0
        values: K=8.805818403
    L  ='Simple CEA'!K119   <- as written in L49  (pattern 5 of 66 in this row)  fmt #,##0.0
        values: L=5.083075029
    N  ='Simple CEA'!K135   <- as written in N49  (pattern 6 of 66 in this row)  fmt #,##0.0
        values: N=6.214974395
    O  ='Simple CEA'!L119   <- as written in O49  (pattern 7 of 66 in this row)  fmt #,##0.0
        values: O=26.64415781
    Q  ='Simple CEA'!L135   <- as written in Q49  (pattern 8 of 66 in this row)  fmt #,##0.0
        values: Q=32.57728002
    R  ='Simple CEA'!M119   <- as written in R49  (pattern 9 of 66 in this row)  fmt #,##0.0
        values: R=10.16998359
    T  ='Simple CEA'!M135   <- as written in T49  (pattern 10 of 66 in this row)  fmt #,##0.0
        values: T=12.43463597
    U  ='Simple CEA'!N119   <- as written in U49  (pattern 11 of 66 in this row)  fmt #,##0.0
        values: U=10.47409476
    W  ='Simple CEA'!N135   <- as written in W49  (pattern 12 of 66 in this row)  fmt #,##0.0
        values: W=12.80646663
    X  ='Simple CEA'!O119   <- as written in X49  (pattern 13 of 66 in this row)  fmt #,##0.0
        values: X=15.09441692
    Z  ='Simple CEA'!O135   <- as written in Z49  (pattern 14 of 66 in this row)  fmt #,##0.0
        values: Z=18.45564233
    AA  ='Simple CEA'!P119   <- as written in AA49  (pattern 15 of 66 in this row)  fmt #,##0.0
        values: AA=70.56031403
    AC  ='Simple CEA'!P135   <- as written in AC49  (pattern 16 of 66 in this row)  fmt #,##0.0
        values: AC=86.27268779
    AD  ='Simple CEA'!Q119   <- as written in AD49  (pattern 17 of 66 in this row)  fmt #,##0.0
        values: AD=6.967032076
    AF  ='Simple CEA'!Q135   <- as written in AF49  (pattern 18 of 66 in this row)  fmt #,##0.0
        values: AF=8.518451078
    AG  ='Simple CEA'!R119   <- as written in AG49  (pattern 19 of 66 in this row)  fmt #,##0.0
        values: AG=2.875422837
    AI  ='Simple CEA'!R135   <- as written in AI49  (pattern 20 of 66 in this row)  fmt #,##0.0
        values: AI=3.515722118
    AJ  ='Simple CEA'!S119   <- as written in AJ49  (pattern 21 of 66 in this row)  fmt #,##0.0
        values: AJ=1.222005931
    AL  ='Simple CEA'!S135   <- as written in AL49  (pattern 22 of 66 in this row)  fmt #,##0.0
        values: AL=1.494122264
    AM  ='Simple CEA'!T119   <- as written in AM49  (pattern 23 of 66 in this row)  fmt #,##0.0
        values: AM=2.854577106
    AO  ='Simple CEA'!T135   <- as written in AO49  (pattern 24 of 66 in this row)  fmt #,##0.0
        values: AO=3.490234459
    AP  ='Simple CEA'!U119   <- as written in AP49  (pattern 25 of 66 in this row)  fmt #,##0.0
        values: AP=1.874067492
    AR  ='Simple CEA'!U135   <- as written in AR49  (pattern 26 of 66 in this row)  fmt #,##0.0
        values: AR=2.291384922
    AS  ='Simple CEA'!V119   <- as written in AS49  (pattern 27 of 66 in this row)  fmt #,##0.0
        values: AS=3.060486569
    AU  ='Simple CEA'!V135   <- as written in AU49  (pattern 28 of 66 in this row)  fmt #,##0.0
        values: AU=3.741995849
    AV  ='Simple CEA'!W119   <- as written in AV49  (pattern 29 of 66 in this row)  fmt #,##0.0
        values: AV=2.22781209
    AX  ='Simple CEA'!W135   <- as written in AX49  (pattern 30 of 66 in this row)  fmt #,##0.0
        values: AX=2.723901382
    AY  ='Simple CEA'!X119   <- as written in AY49  (pattern 31 of 66 in this row)  fmt #,##0.0
        values: AY=2.123671689
    BA  ='Simple CEA'!X135   <- as written in BA49  (pattern 32 of 66 in this row)  fmt #,##0.0
        values: BA=2.596570992
    BB  ='Simple CEA'!Y119   <- as written in BB49  (pattern 33 of 66 in this row)  fmt #,##0.0
        values: BB=2.470614641
    BD  ='Simple CEA'!Y135   <- as written in BD49  (pattern 34 of 66 in this row)  fmt #,##0.0
        values: BD=3.020771215
    BE  ='Simple CEA'!Z119   <- as written in BE49  (pattern 35 of 66 in this row)  fmt #,##0.0
        values: BE=3.103422756
    BG  ='Simple CEA'!Z135   <- as written in BG49  (pattern 36 of 66 in this row)  fmt #,##0.0
        values: BG=3.794493069
    BH  ='Simple CEA'!AA119   <- as written in BH49  (pattern 37 of 66 in this row)  fmt #,##0.0
        values: BH=6.00670176
    BJ  ='Simple CEA'!AA135   <- as written in BJ49  (pattern 38 of 66 in this row)  fmt #,##0.0
        values: BJ=7.344274366
    BK  ='Simple CEA'!AB119   <- as written in BK49  (pattern 39 of 66 in this row)  fmt #,##0.0
        values: BK=1.755217937
    BM  ='Simple CEA'!AB135   <- as written in BM49  (pattern 40 of 66 in this row)  fmt #,##0.0
        values: BM=2.146069943
    BN  ='Simple CEA'!AC119   <- as written in BN49  (pattern 41 of 66 in this row)  fmt #,##0.0
        values: BN=1.334329041
    BP  ='Simple CEA'!AC135   <- as written in BP49  (pattern 42 of 66 in this row)  fmt #,##0.0
        values: BP=1.631457489
    BQ  ='Simple CEA'!AD119   <- as written in BQ49  (pattern 43 of 66 in this row)  fmt #,##0.0
        values: BQ=3.392353097
    BS  ='Simple CEA'!AD135   <- as written in BS49  (pattern 44 of 66 in this row)  fmt #,##0.0
        values: BS=4.14776243
    BT  ='Simple CEA'!AE119   <- as written in BT49  (pattern 45 of 66 in this row)  fmt #,##0.0
        values: BT=9.840479382
    BV  ='Simple CEA'!AE135   <- as written in BV49  (pattern 46 of 66 in this row)  fmt #,##0.0
        values: BV=12.03175775
    BW  ='Simple CEA'!AF119   <- as written in BW49  (pattern 47 of 66 in this row)  fmt #,##0.0
        values: BW=8.920429745
    BY  ='Simple CEA'!AF135   <- as written in BY49  (pattern 48 of 66 in this row)  fmt #,##0.0
        values: BY=10.90683142
    BZ  ='Simple CEA'!AG119   <- as written in BZ49  (pattern 49 of 66 in this row)  fmt #,##0.0
        values: BZ=8.390555093
    CB  ='Simple CEA'!AG135   <- as written in CB49  (pattern 50 of 66 in this row)  fmt #,##0.0
        values: CB=10.25896426
    CC  ='Simple CEA'!AH119   <- as written in CC49  (pattern 51 of 66 in this row)  fmt #,##0.0
        values: CC=3.204853554
    CE  ='Simple CEA'!AH135   <- as written in CE49  (pattern 52 of 66 in this row)  fmt #,##0.0
        values: CE=3.918510481
    CF  ='Simple CEA'!AI119   <- as written in CF49  (pattern 53 of 66 in this row)  fmt #,##0.0
        values: CF=34.10403816
    CH  ='Simple CEA'!AI135   <- as written in CH49  (pattern 54 of 66 in this row)  fmt #,##0.0
        values: CH=41.69832685
    CI  ='Simple CEA'!AJ119   <- as written in CI49  (pattern 55 of 66 in this row)  fmt #,##0.0
        values: CI=22.65738325
    CK  ='Simple CEA'!AJ135   <- as written in CK49  (pattern 56 of 66 in this row)  fmt #,##0.0
        values: CK=27.70273033
    CL  ='Simple CEA'!AK119   <- as written in CL49  (pattern 57 of 66 in this row)  fmt #,##0.0
        values: CL=1.845080888
    CN  ='Simple CEA'!AK135   <- as written in CN49  (pattern 58 of 66 in this row)  fmt #,##0.0
        values: CN=2.255943579
    CO  ='Simple CEA'!AL119   <- as written in CO49  (pattern 59 of 66 in this row)  fmt #,##0.0
        values: CO=3.383014629
    CQ  ='Simple CEA'!AL135   <- as written in CQ49  (pattern 60 of 66 in this row)  fmt #,##0.0
        values: CQ=3.998592714
    CR  ='Simple CEA'!AM119   <- as written in CR49  (pattern 61 of 66 in this row)  fmt #,##0.0
        values: CR=11.93057638
    CT  ='Simple CEA'!AM135   <- as written in CT49  (pattern 62 of 66 in this row)  fmt #,##0.0
        values: CT=13.92057209
    CU  ='Simple CEA'!AN119   <- as written in CU49  (pattern 63 of 66 in this row)  fmt #,##0.0
        values: CU=#REF!
    CW  ='Simple CEA'!AN135   <- as written in CW49  (pattern 64 of 66 in this row)  fmt #,##0.0
        values: CW=#REF!
    CX  ='Simple CEA'!AO119   <- as written in CX49  (pattern 65 of 66 in this row)  fmt #,##0.0
        values: CX=#REF!
    CZ  ='Simple CEA'!AO135   <- as written in CZ49  (pattern 66 of 66 in this row)  fmt #,##0.0
        values: CZ=#REF!
[50] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F  ='Simple CEA'!I120   <- as written in F50  (pattern 1 of 66 in this row)  fmt #,##0.0
        values: F=6.623252851
    H  ='Simple CEA'!I136   <- as written in H50  (pattern 2 of 66 in this row)  fmt #,##0.0
        values: H=7.008657651
    I  ='Simple CEA'!J120   <- as written in I50  (pattern 3 of 66 in this row)  fmt #,##0.0
        values: I=7.024971216
    K  ='Simple CEA'!J136   <- as written in K50  (pattern 4 of 66 in this row)  fmt #,##0.0
        values: K=8.799997366
    L  ='Simple CEA'!K120   <- as written in L50  (pattern 5 of 66 in this row)  fmt #,##0.0
        values: L=5.249448115
    N  ='Simple CEA'!K136   <- as written in N50  (pattern 6 of 66 in this row)  fmt #,##0.0
        values: N=6.010555449
    O  ='Simple CEA'!L120   <- as written in O50  (pattern 7 of 66 in this row)  fmt #,##0.0
        values: O=28.88439275
    Q  ='Simple CEA'!L136   <- as written in Q50  (pattern 8 of 66 in this row)  fmt #,##0.0
        values: Q=30.5651656
    R  ='Simple CEA'!M120   <- as written in R50  (pattern 9 of 66 in this row)  fmt #,##0.0
        values: R=10.71848087
    T  ='Simple CEA'!M136   <- as written in T50  (pattern 10 of 66 in this row)  fmt #,##0.0
        values: T=11.87740129
    U  ='Simple CEA'!N120   <- as written in U50  (pattern 11 of 66 in this row)  fmt #,##0.0
        values: U=11.35475434
    W  ='Simple CEA'!N136   <- as written in W50  (pattern 12 of 66 in this row)  fmt #,##0.0
        values: W=12.01548358
    X  ='Simple CEA'!O120   <- as written in X50  (pattern 13 of 66 in this row)  fmt #,##0.0
        values: X=15.08114213
    Z  ='Simple CEA'!O136   <- as written in Z50  (pattern 14 of 66 in this row)  fmt #,##0.0
        values: Z=18.19739854
    AA  ='Simple CEA'!P120   <- as written in AA50  (pattern 15 of 66 in this row)  fmt #,##0.0
        values: AA=68.82530627
    AC  ='Simple CEA'!P136   <- as written in AC50  (pattern 16 of 66 in this row)  fmt #,##0.0
        values: AC=86.21565772
    AD  ='Simple CEA'!Q120   <- as written in AD50  (pattern 17 of 66 in this row)  fmt #,##0.0
        values: AD=6.795719704
    AF  ='Simple CEA'!Q136   <- as written in AF50  (pattern 18 of 66 in this row)  fmt #,##0.0
        values: AF=8.512820004
    AG  ='Simple CEA'!R120   <- as written in AG50  (pattern 19 of 66 in this row)  fmt #,##0.0
        values: AG=2.804719057
    AI  ='Simple CEA'!R136   <- as written in AI50  (pattern 20 of 66 in this row)  fmt #,##0.0
        values: AI=3.51339807
    AJ  ='Simple CEA'!S120   <- as written in AJ50  (pattern 21 of 66 in this row)  fmt #,##0.0
        values: AJ=1.191958024
    AL  ='Simple CEA'!S136   <- as written in AL50  (pattern 22 of 66 in this row)  fmt #,##0.0
        values: AL=1.493134583
    AM  ='Simple CEA'!T120   <- as written in AM50  (pattern 23 of 66 in this row)  fmt #,##0.0
        values: AM=2.784385902
    AO  ='Simple CEA'!T136   <- as written in AO50  (pattern 24 of 66 in this row)  fmt #,##0.0
        values: AO=3.487927259
    AP  ='Simple CEA'!U120   <- as written in AP50  (pattern 25 of 66 in this row)  fmt #,##0.0
        values: AP=1.827986041
    AR  ='Simple CEA'!U136   <- as written in AR50  (pattern 26 of 66 in this row)  fmt #,##0.0
        values: AR=2.289870215
    AS  ='Simple CEA'!V120   <- as written in AS50  (pattern 27 of 66 in this row)  fmt #,##0.0
        values: AS=2.985232256
    AU  ='Simple CEA'!V136   <- as written in AU50  (pattern 28 of 66 in this row)  fmt #,##0.0
        values: AU=3.739522224
    AV  ='Simple CEA'!W120   <- as written in AV50  (pattern 29 of 66 in this row)  fmt #,##0.0
        values: AV=2.173032412
    AX  ='Simple CEA'!W136   <- as written in AX50  (pattern 30 of 66 in this row)  fmt #,##0.0
        values: AX=2.722100762
    AY  ='Simple CEA'!X120   <- as written in AY50  (pattern 31 of 66 in this row)  fmt #,##0.0
        values: AY=2.071452719
    BA  ='Simple CEA'!X136   <- as written in BA50  (pattern 32 of 66 in this row)  fmt #,##0.0
        values: BA=2.594854543
    BB  ='Simple CEA'!Y120   <- as written in BB50  (pattern 33 of 66 in this row)  fmt #,##0.0
        values: BB=2.40986469
    BD  ='Simple CEA'!Y136   <- as written in BD50  (pattern 34 of 66 in this row)  fmt #,##0.0
        values: BD=3.018774351
    BE  ='Simple CEA'!Z120   <- as written in BE50  (pattern 35 of 66 in this row)  fmt #,##0.0
        values: BE=3.027112685
    BG  ='Simple CEA'!Z136   <- as written in BG50  (pattern 36 of 66 in this row)  fmt #,##0.0
        values: BG=3.791984741
    BH  ='Simple CEA'!AA120   <- as written in BH50  (pattern 37 of 66 in this row)  fmt #,##0.0
        values: BH=5.859002953
    BJ  ='Simple CEA'!AA136   <- as written in BJ50  (pattern 38 of 66 in this row)  fmt #,##0.0
        values: BJ=7.339419474
    BK  ='Simple CEA'!AB120   <- as written in BK50  (pattern 39 of 66 in this row)  fmt #,##0.0
        values: BK=1.712058878
    BM  ='Simple CEA'!AB136   <- as written in BM50  (pattern 40 of 66 in this row)  fmt #,##0.0
        values: BM=2.144651295
    BN  ='Simple CEA'!AC120   <- as written in BN50  (pattern 41 of 66 in this row)  fmt #,##0.0
        values: BN=1.30151922
    BP  ='Simple CEA'!AC136   <- as written in BP50  (pattern 42 of 66 in this row)  fmt #,##0.0
        values: BP=1.630379024
    BQ  ='Simple CEA'!AD120   <- as written in BQ50  (pattern 43 of 66 in this row)  fmt #,##0.0
        values: BQ=3.308938517
    BS  ='Simple CEA'!AD136   <- as written in BS50  (pattern 44 of 66 in this row)  fmt #,##0.0
        values: BS=4.145020575
    BT  ='Simple CEA'!AE120   <- as written in BT50  (pattern 45 of 66 in this row)  fmt #,##0.0
        values: BT=9.598511806
    BV  ='Simple CEA'!AE136   <- as written in BV50  (pattern 46 of 66 in this row)  fmt #,##0.0
        values: BV=12.02380423
    BW  ='Simple CEA'!AF120   <- as written in BW50  (pattern 47 of 66 in this row)  fmt #,##0.0
        values: BW=8.701085272
    BY  ='Simple CEA'!AF136   <- as written in BY50  (pattern 48 of 66 in this row)  fmt #,##0.0
        values: BY=10.89962152
    BZ  ='Simple CEA'!AG120   <- as written in BZ50  (pattern 49 of 66 in this row)  fmt #,##0.0
        values: BZ=8.18423971
    CB  ='Simple CEA'!AG136   <- as written in CB50  (pattern 50 of 66 in this row)  fmt #,##0.0
        values: CB=10.25218263
    CC  ='Simple CEA'!AH120   <- as written in CC50  (pattern 51 of 66 in this row)  fmt #,##0.0
        values: CC=3.126049401
    CE  ='Simple CEA'!AH136   <- as written in CE50  (pattern 52 of 66 in this row)  fmt #,##0.0
        values: CE=3.915920172
    CF  ='Simple CEA'!AI120   <- as written in CF50  (pattern 53 of 66 in this row)  fmt #,##0.0
        values: CF=33.26545387
    CH  ='Simple CEA'!AI136   <- as written in CH50  (pattern 54 of 66 in this row)  fmt #,##0.0
        values: CH=41.6707624
    CI  ='Simple CEA'!AJ120   <- as written in CI50  (pattern 55 of 66 in this row)  fmt #,##0.0
        values: CI=22.10026079
    CK  ='Simple CEA'!AJ136   <- as written in CK50  (pattern 56 of 66 in this row)  fmt #,##0.0
        values: CK=27.68441759
    CL  ='Simple CEA'!AK120   <- as written in CL50  (pattern 57 of 66 in this row)  fmt #,##0.0
        values: CL=1.799712189
    CN  ='Simple CEA'!AK136   <- as written in CN50  (pattern 58 of 66 in this row)  fmt #,##0.0
        values: CN=2.254452301
    CO  ='Simple CEA'!AL120   <- as written in CO50  (pattern 59 of 66 in this row)  fmt #,##0.0
        values: CO=2.874941807
    CQ  ='Simple CEA'!AL136   <- as written in CQ50  (pattern 60 of 66 in this row)  fmt #,##0.0
        values: CQ=4.506665536
    CR  ='Simple CEA'!AM120   <- as written in CR50  (pattern 61 of 66 in this row)  fmt #,##0.0
        values: CR=9.727768734
    CT  ='Simple CEA'!AM136   <- as written in CT50  (pattern 62 of 66 in this row)  fmt #,##0.0
        values: CT=15.27670724
    CU  ='Simple CEA'!AN120   <- as written in CU50  (pattern 63 of 66 in this row)  fmt #,##0.0
        values: CU=#REF!
    CW  ='Simple CEA'!AN136   <- as written in CW50  (pattern 64 of 66 in this row)  fmt #,##0.0
        values: CW=#REF!
    CX  ='Simple CEA'!AO120   <- as written in CX50  (pattern 65 of 66 in this row)  fmt #,##0.0
        values: CX=#REF!
    CZ  ='Simple CEA'!AO136   <- as written in CZ50  (pattern 66 of 66 in this row)  fmt #,##0.0
        values: CZ=#REF!
[51] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F  ='Simple CEA'!I121   <- as written in F51  (pattern 1 of 66 in this row)  fmt #,##0.0
        values: F=4.167005846
    H  ='Simple CEA'!I137   <- as written in H51  (pattern 2 of 66 in this row)  fmt #,##0.0
        values: H=11.14705694
    I  ='Simple CEA'!J121   <- as written in I51  (pattern 3 of 66 in this row)  fmt #,##0.0
        values: I=6.896449212
    K  ='Simple CEA'!J137   <- as written in K51  (pattern 4 of 66 in this row)  fmt #,##0.0
        values: K=9.965461528
    L  ='Simple CEA'!K121   <- as written in L51  (pattern 5 of 66 in this row)  fmt #,##0.0
        values: L=5.138148742
    N  ='Simple CEA'!K137   <- as written in N51  (pattern 6 of 66 in this row)  fmt #,##0.0
        values: N=6.60019619
    O  ='Simple CEA'!L121   <- as written in O51  (pattern 7 of 66 in this row)  fmt #,##0.0
        values: O=22.52784794
    Q  ='Simple CEA'!L137   <- as written in Q51  (pattern 8 of 66 in this row)  fmt #,##0.0
        values: Q=41.64449965
    R  ='Simple CEA'!M121   <- as written in R51  (pattern 9 of 66 in this row)  fmt #,##0.0
        values: R=9.516078062
    T  ='Simple CEA'!M137   <- as written in T51  (pattern 10 of 66 in this row)  fmt #,##0.0
        values: T=14.42792127
    U  ='Simple CEA'!N121   <- as written in U51  (pattern 11 of 66 in this row)  fmt #,##0.0
        values: U=9.326662165
    W  ='Simple CEA'!N137   <- as written in W51  (pattern 12 of 66 in this row)  fmt #,##0.0
        values: W=15.61771429
    X  ='Simple CEA'!O121   <- as written in X51  (pattern 13 of 66 in this row)  fmt #,##0.0
        values: X=11.70355008
    Z  ='Simple CEA'!O137   <- as written in Z51  (pattern 14 of 66 in this row)  fmt #,##0.0
        values: Z=25.28663263
    AA  ='Simple CEA'!P121   <- as written in AA51  (pattern 15 of 66 in this row)  fmt #,##0.0
        values: AA=53.11325127
    AC  ='Simple CEA'!P137   <- as written in AC51  (pattern 16 of 66 in this row)  fmt #,##0.0
        values: AC=120.7586172
    AD  ='Simple CEA'!Q121   <- as written in AD51  (pattern 17 of 66 in this row)  fmt #,##0.0
        values: AD=6.974224923
    AF  ='Simple CEA'!Q137   <- as written in AF51  (pattern 18 of 66 in this row)  fmt #,##0.0
        values: AF=9.155717743
    AG  ='Simple CEA'!R121   <- as written in AG51  (pattern 19 of 66 in this row)  fmt #,##0.0
        values: AG=2.877763337
    AI  ='Simple CEA'!R137   <- as written in AI51  (pattern 20 of 66 in this row)  fmt #,##0.0
        values: AI=3.779738836
    AJ  ='Simple CEA'!S121   <- as written in AJ51  (pattern 21 of 66 in this row)  fmt #,##0.0
        values: AJ=1.336750772
    AL  ='Simple CEA'!S137   <- as written in AL51  (pattern 22 of 66 in this row)  fmt #,##0.0
        values: AL=1.424324622
    AM  ='Simple CEA'!T121   <- as written in AM51  (pattern 23 of 66 in this row)  fmt #,##0.0
        values: AM=2.938758764
    AO  ='Simple CEA'!T137   <- as written in AO51  (pattern 24 of 66 in this row)  fmt #,##0.0
        values: AO=3.621364154
    AP  ='Simple CEA'!U121   <- as written in AP51  (pattern 25 of 66 in this row)  fmt #,##0.0
        values: AP=1.976605161
    AR  ='Simple CEA'!U137   <- as written in AR51  (pattern 26 of 66 in this row)  fmt #,##0.0
        values: AR=2.301839212
    AS  ='Simple CEA'!V121   <- as written in AS51  (pattern 27 of 66 in this row)  fmt #,##0.0
        values: AS=3.144125993
    AU  ='Simple CEA'!V137   <- as written in AU51  (pattern 28 of 66 in this row)  fmt #,##0.0
        values: AU=3.89316756
    AV  ='Simple CEA'!W121   <- as written in AV51  (pattern 29 of 66 in this row)  fmt #,##0.0
        values: AV=2.323727346
    AX  ='Simple CEA'!W137   <- as written in AX51  (pattern 30 of 66 in this row)  fmt #,##0.0
        values: AX=2.777892495
    AY  ='Simple CEA'!X121   <- as written in AY51  (pattern 31 of 66 in this row)  fmt #,##0.0
        values: AY=2.228069679
    BA  ='Simple CEA'!X137   <- as written in BA51  (pattern 32 of 66 in this row)  fmt #,##0.0
        values: BA=2.627292097
    BB  ='Simple CEA'!Y121   <- as written in BB51  (pattern 33 of 66 in this row)  fmt #,##0.0
        values: BB=2.561984417
    BD  ='Simple CEA'!Y137   <- as written in BD51  (pattern 34 of 66 in this row)  fmt #,##0.0
        values: BD=3.104645049
    BE  ='Simple CEA'!Z121   <- as written in BE51  (pattern 35 of 66 in this row)  fmt #,##0.0
        values: BE=3.090841011
    BG  ='Simple CEA'!Z137   <- as written in BG51  (pattern 36 of 66 in this row)  fmt #,##0.0
        values: BG=4.103616901
    BH  ='Simple CEA'!AA121   <- as written in BH51  (pattern 37 of 66 in this row)  fmt #,##0.0
        values: BH=5.790941082
    BJ  ='Simple CEA'!AA137   <- as written in BJ51  (pattern 38 of 66 in this row)  fmt #,##0.0
        values: BJ=8.248839993
    BK  ='Simple CEA'!AB121   <- as written in BK51  (pattern 39 of 66 in this row)  fmt #,##0.0
        values: BK=1.859980576
    BM  ='Simple CEA'!AB137   <- as written in BM51  (pattern 40 of 66 in this row)  fmt #,##0.0
        values: BM=2.141896924
    BN  ='Simple CEA'!AC121   <- as written in BN51  (pattern 41 of 66 in this row)  fmt #,##0.0
        values: BN=1.446971094
    BP  ='Simple CEA'!AC137   <- as written in BP51  (pattern 42 of 66 in this row)  fmt #,##0.0
        values: BP=1.57548392
    BQ  ='Simple CEA'!AD121   <- as written in BQ51  (pattern 43 of 66 in this row)  fmt #,##0.0
        values: BQ=3.46646711
    BS  ='Simple CEA'!AD137   <- as written in BS51  (pattern 44 of 66 in this row)  fmt #,##0.0
        values: BS=4.345078457
    BT  ='Simple CEA'!AE121   <- as written in BT51  (pattern 45 of 66 in this row)  fmt #,##0.0
        values: BT=9.797191317
    BV  ='Simple CEA'!AE137   <- as written in BV51  (pattern 46 of 66 in this row)  fmt #,##0.0
        values: BV=13.01737143
    BW  ='Simple CEA'!AF121   <- as written in BW51  (pattern 47 of 66 in this row)  fmt #,##0.0
        values: BW=8.52713382
    BY  ='Simple CEA'!AF137   <- as written in BY51  (pattern 48 of 66 in this row)  fmt #,##0.0
        values: BY=12.36678197
    BZ  ='Simple CEA'!AG121   <- as written in BZ51  (pattern 49 of 66 in this row)  fmt #,##0.0
        values: BZ=8.031938651
    CB  ='Simple CEA'!AG137   <- as written in CB51  (pattern 50 of 66 in this row)  fmt #,##0.0
        values: CB=11.61408531
    CC  ='Simple CEA'!AH121   <- as written in CC51  (pattern 51 of 66 in this row)  fmt #,##0.0
        values: CC=3.185633319
    CE  ='Simple CEA'!AH137   <- as written in CE51  (pattern 52 of 66 in this row)  fmt #,##0.0
        values: CE=4.247701209
    CF  ='Simple CEA'!AI121   <- as written in CF51  (pattern 53 of 66 in this row)  fmt #,##0.0
        values: CF=33.60320214
    CH  ='Simple CEA'!AI137   <- as written in CH51  (pattern 54 of 66 in this row)  fmt #,##0.0
        values: CH=45.67545793
    CI  ='Simple CEA'!AJ121   <- as written in CI51  (pattern 55 of 66 in this row)  fmt #,##0.0
        values: CI=22.37083878
    CK  ='Simple CEA'!AJ137   <- as written in CK51  (pattern 56 of 66 in this row)  fmt #,##0.0
        values: CK=30.27107389
    CL  ='Simple CEA'!AK121   <- as written in CL51  (pattern 57 of 66 in this row)  fmt #,##0.0
        values: CL=1.906208892
    CN  ='Simple CEA'!AK137   <- as written in CN51  (pattern 58 of 66 in this row)  fmt #,##0.0
        values: CN=2.32995408
    CO  ='Simple CEA'!AL121   <- as written in CO51  (pattern 59 of 66 in this row)  fmt #,##0.0
        values: CO=3.180809341
    CQ  ='Simple CEA'!AL137   <- as written in CQ51  (pattern 60 of 66 in this row)  fmt #,##0.0
        values: CQ=4.200798002
    CR  ='Simple CEA'!AM121   <- as written in CR51  (pattern 61 of 66 in this row)  fmt #,##0.0
        values: CR=8.607765003
    CT  ='Simple CEA'!AM137   <- as written in CT51  (pattern 62 of 66 in this row)  fmt #,##0.0
        values: CT=36.52676771
    CU  ='Simple CEA'!AN121   <- as written in CU51  (pattern 63 of 66 in this row)  fmt #,##0.0
        values: CU=#REF!
    CW  ='Simple CEA'!AN137   <- as written in CW51  (pattern 64 of 66 in this row)  fmt #,##0.0
        values: CW=#REF!
    CX  ='Simple CEA'!AO121   <- as written in CX51  (pattern 65 of 66 in this row)  fmt #,##0.0
        values: CX=#REF!
    CZ  ='Simple CEA'!AO137   <- as written in CZ51  (pattern 66 of 66 in this row)  fmt #,##0.0
        values: CZ=#REF!
[53] A="Percentage change in cost-effectiveness from sensitivity analysis"
[55] C="Under-five mortality benefits"
[56] E="Cost per person under age five reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H  =IFERROR((F40-'Simple CEA'!$I$37)/'Simple CEA'!$I$37,"-")   <- as written in F56  (pattern 1 of 33 in this row)  fmt 0%
        values: F=1.222222222, H=-0.3333333333
    I,K  =IFERROR((I40-'Simple CEA'!$J$37)/'Simple CEA'!$J$37,"-")   <- as written in I56  (pattern 2 of 33 in this row)  fmt 0%
        values: I=1.222222222, K=-0.4444444444
    L,N  =IFERROR((L40-'Simple CEA'!$K$37)/'Simple CEA'!$K$37,"-")   <- as written in L56  (pattern 3 of 33 in this row)  fmt 0%
        values: L=1.222222222, N=-0.4444444444
    O,Q  =IFERROR((O40-'Simple CEA'!$L$37)/'Simple CEA'!$L$37,"-")   <- as written in O56  (pattern 4 of 33 in this row)  fmt 0%
        values: O=0.5384615385, Q=-0.4444444444
    R,T  =IFERROR((R40-'Simple CEA'!$M$37)/'Simple CEA'!$M$37,"-")   <- as written in R56  (pattern 5 of 33 in this row)  fmt 0%
        values: R=1.222222222, T=-0.4117647059
    U,W  =IFERROR((U40-'Simple CEA'!$N$37)/'Simple CEA'!$N$37,"-")   <- as written in U56  (pattern 6 of 33 in this row)  fmt 0%
        values: U=1.222222222, W=-0.4444444444
    X,Z  =IFERROR((X40-'Simple CEA'!$O$37)/'Simple CEA'!$O$37,"-")   <- as written in X56  (pattern 7 of 33 in this row)  fmt 0%
        values: X=1.222222222, Z=-0.4444444444
    AA,AC  =IFERROR((AA40-'Simple CEA'!$P$37)/'Simple CEA'!$P$37,"-")   <- as written in AA56  (pattern 8 of 33 in this row)  fmt 0%
        values: AA=0.25, AC=-0.4444444444
    AD,AF  =IFERROR((AD40-'Simple CEA'!$Q$37)/'Simple CEA'!$Q$37,"-")   <- as written in AD56  (pattern 9 of 33 in this row)  fmt 0%
        values: AD=0.8181818182, AF=-0.4444444444
    AG,AI  =IFERROR((AG40-'Simple CEA'!$R$37)/'Simple CEA'!$R$37,"-")   <- as written in AG56  (pattern 10 of 33 in this row)  fmt 0%
        values: AG=0.8181818182, AI=-0.4444444444
    AJ,AL  =IFERROR((AJ40-'Simple CEA'!$S$37)/'Simple CEA'!$S$37,"-")   <- as written in AJ56  (pattern 11 of 33 in this row)  fmt 0%
        values: AJ=0.8181818182, AL=-0.4444444444
    AM,AO  =IFERROR((AM40-'Simple CEA'!$T$37)/'Simple CEA'!$T$37,"-")   <- as written in AM56  (pattern 12 of 33 in this row)  fmt 0%
        values: AM=0.8181818182, AO=-0.4444444444
    AP,AR  =IFERROR((AP40-'Simple CEA'!$U$37)/'Simple CEA'!$U$37,"-")   <- as written in AP56  (pattern 13 of 33 in this row)  fmt 0%
        values: AP=0.8181818182, AR=-0.4444444444
    AS,AU  =IFERROR((AS40-'Simple CEA'!$V$37)/'Simple CEA'!$V$37,"-")   <- as written in AS56  (pattern 14 of 33 in this row)  fmt 0%
        values: AS=0.8181818182, AU=-0.4444444444
    AV,AX  =IFERROR((AV40-'Simple CEA'!$W$37)/'Simple CEA'!$W$37,"-")   <- as written in AV56  (pattern 15 of 33 in this row)  fmt 0%
        values: AV=0.8181818182, AX=-0.4444444444
    AY,BA  =IFERROR((AY40-'Simple CEA'!$X$37)/'Simple CEA'!$X$37,"-")   <- as written in AY56  (pattern 16 of 33 in this row)  fmt 0%
        values: AY=0.8181818182, BA=-0.4285714286
    BB,BD  =IFERROR((BB40-'Simple CEA'!$Y$37)/'Simple CEA'!$Y$37,"-")   <- as written in BB56  (pattern 17 of 33 in this row)  fmt 0%
        values: BB=0.8181818182, BD=-0.4444444444
    BE,BG  =IFERROR((BE40-'Simple CEA'!$Z$37)/'Simple CEA'!$Z$37,"-")   <- as written in BE56  (pattern 18 of 33 in this row)  fmt 0%
        values: BE=0.8181818182, BG=-0.4444444444
    BH,BJ  =IFERROR((BH40-'Simple CEA'!$AA$37)/'Simple CEA'!$AA$37,"-")   <- as written in BH56  (pattern 19 of 33 in this row)  fmt 0%
        values: BH=0.5384615385, BJ=-0.4285714286
    BK,BM  =IFERROR((BK40-'Simple CEA'!$AB$37)/'Simple CEA'!$AB$37,"-")   <- as written in BK56  (pattern 20 of 33 in this row)  fmt 0%
        values: BK=0.8181818182, BM=-0.4444444444
    BN,BP  =IFERROR((BN40-'Simple CEA'!$AC$37)/'Simple CEA'!$AC$37,"-")   <- as written in BN56  (pattern 21 of 33 in this row)  fmt 0%
        values: BN=0.8181818182, BP=-0.4444444444
    BQ,BS  =IFERROR((BQ40-'Simple CEA'!$AD$37)/'Simple CEA'!$AD$37,"-")   <- as written in BQ56  (pattern 22 of 33 in this row)  fmt 0%
        values: BQ=0.8181818182, BS=-0.4444444444
    BT,BV  =IFERROR((BT40-'Simple CEA'!$AE$37)/'Simple CEA'!$AE$37,"-")   <- as written in BT56  (pattern 23 of 33 in this row)  fmt 0%
        values: BT=0.8181818182, BV=-0.4444444444
    BW,BY  =IFERROR((BW40-'Simple CEA'!$AF$37)/'Simple CEA'!$AF$37,"-")   <- as written in BW56  (pattern 24 of 33 in this row)  fmt 0%
        values: BW=0.6666666667, BY=-0.4444444444
    BZ,CB  =IFERROR((BZ40-'Simple CEA'!$AG$37)/'Simple CEA'!$AG$37,"-")   <- as written in BZ56  (pattern 25 of 33 in this row)  fmt 0%
        values: BZ=0.8181818182, CB=-0.4444444444
    CC,CE  =IFERROR((CC40-'Simple CEA'!$AH$37)/'Simple CEA'!$AH$37,"-")   <- as written in CC56  (pattern 26 of 33 in this row)  fmt 0%
        values: CC=0.8181818182, CE=-0.4444444444
    CF,CH  =IFERROR((CF40-'Simple CEA'!$AI$37)/'Simple CEA'!$AI$37,"-")   <- as written in CF56  (pattern 27 of 33 in this row)  fmt 0%
        values: CF=0.8181818182, CH=-0.4444444444
    CI,CK  =IFERROR((CI40-'Simple CEA'!$AJ$37)/'Simple CEA'!$AJ$37,"-")   <- as written in CI56  (pattern 28 of 33 in this row)  fmt 0%
        values: CI=0.8181818182, CK=-0.4444444444
    CL,CN  =IFERROR((CL40-'Simple CEA'!$AK$37)/'Simple CEA'!$AK$37,"-")   <- as written in CL56  (pattern 29 of 33 in this row)  fmt 0%
        values: CL=0.6666666667, CN=-0.4444444444
    CO,CQ  =IFERROR((CO40-'Simple CEA'!$AL$37)/'Simple CEA'!$AL$37,"-")   <- as written in CO56  (pattern 30 of 33 in this row)  fmt 0%
        values: CO=1.222222222, CQ=-0.4444444444
    CR,CT  =IFERROR((CR40-'Simple CEA'!$AM$37)/'Simple CEA'!$AM$37,"-")   <- as written in CR56  (pattern 31 of 33 in this row)  fmt 0%
        values: CR=1.222222222, CT=-0.4444444444
    CU,CW  =IFERROR((CU40-'Simple CEA'!$AN$37)/'Simple CEA'!$AN$37,"-")   <- as written in CU56  (pattern 32 of 33 in this row)  fmt 0%
        values: CU=-, CW=-
    CX,CZ  =IFERROR((CX40-'Simple CEA'!$AO$37)/'Simple CEA'!$AO$37,"-")   <- as written in CX56  (pattern 33 of 33 in this row)  fmt 0%
        values: CX=-, CZ=-
[57] E="Proportion of reached children who would have received VAS in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H  =IFERROR((F41-'Simple CEA'!$I$37)/'Simple CEA'!$I$37,"-")   <- as written in F57  (pattern 1 of 33 in this row)  fmt 0%
        values: F=0.1633802817, H=-0.1633802817
    I,K  =IFERROR((I41-'Simple CEA'!$J$37)/'Simple CEA'!$J$37,"-")   <- as written in I57  (pattern 2 of 33 in this row)  fmt 0%
        values: I=0.1016129032, K=-0.1161290323
    L,N  =IFERROR((L41-'Simple CEA'!$K$37)/'Simple CEA'!$K$37,"-")   <- as written in L57  (pattern 3 of 33 in this row)  fmt 0%
        values: L=0.2666666667, N=-0.2666666667
    O,Q  =IFERROR((O41-'Simple CEA'!$L$37)/'Simple CEA'!$L$37,"-")   <- as written in O57  (pattern 4 of 33 in this row)  fmt 0%
        values: O=0.0625, Q=-0.1
    R,T  =IFERROR((R41-'Simple CEA'!$M$37)/'Simple CEA'!$M$37,"-")   <- as written in R57  (pattern 5 of 33 in this row)  fmt 0%
        values: R=0.04479804162, T=-0.08959608323
    U,W  =IFERROR((U41-'Simple CEA'!$N$37)/'Simple CEA'!$N$37,"-")   <- as written in U57  (pattern 6 of 33 in this row)  fmt 0%
        values: U=0.1231343284, W=-0.1231343284
    X,Z  =IFERROR((X41-'Simple CEA'!$O$37)/'Simple CEA'!$O$37,"-")   <- as written in X57  (pattern 7 of 33 in this row)  fmt 0%
        values: X=0.08167938931, Z=-0.1089058524
    AA,AC  =IFERROR((AA41-'Simple CEA'!$P$37)/'Simple CEA'!$P$37,"-")   <- as written in AA57  (pattern 8 of 33 in this row)  fmt 0%
        values: AA=0, AC=-0.07058823529
    AD,AF  =IFERROR((AD41-'Simple CEA'!$Q$37)/'Simple CEA'!$Q$37,"-")   <- as written in AD57  (pattern 9 of 33 in this row)  fmt 0%
        values: AD=0.2941717791, AF=-0.2941717791
    AG,AI  =IFERROR((AG41-'Simple CEA'!$R$37)/'Simple CEA'!$R$37,"-")   <- as written in AG57  (pattern 10 of 33 in this row)  fmt 0%
        values: AG=0.2941717791, AI=-0.2941717791
    AJ,AL  =IFERROR((AJ41-'Simple CEA'!$S$37)/'Simple CEA'!$S$37,"-")   <- as written in AJ57  (pattern 11 of 33 in this row)  fmt 0%
        values: AJ=0.2941717791, AL=-0.2941717791
    AM,AO  =IFERROR((AM41-'Simple CEA'!$T$37)/'Simple CEA'!$T$37,"-")   <- as written in AM57  (pattern 12 of 33 in this row)  fmt 0%
        values: AM=0.2941717791, AO=-0.2941717791
    AP,AR  =IFERROR((AP41-'Simple CEA'!$U$37)/'Simple CEA'!$U$37,"-")   <- as written in AP57  (pattern 13 of 33 in this row)  fmt 0%
        values: AP=0.2941717791, AR=-0.2941717791
    AS,AU  =IFERROR((AS41-'Simple CEA'!$V$37)/'Simple CEA'!$V$37,"-")   <- as written in AS57  (pattern 14 of 33 in this row)  fmt 0%
        values: AS=0.2941717791, AU=-0.2941717791
    AV,AX  =IFERROR((AV41-'Simple CEA'!$W$37)/'Simple CEA'!$W$37,"-")   <- as written in AV57  (pattern 15 of 33 in this row)  fmt 0%
        values: AV=0.2941717791, AX=-0.2941717791
    AY,BA  =IFERROR((AY41-'Simple CEA'!$X$37)/'Simple CEA'!$X$37,"-")   <- as written in AY57  (pattern 16 of 33 in this row)  fmt 0%
        values: AY=0.2941717791, BA=-0.2941717791
    BB,BD  =IFERROR((BB41-'Simple CEA'!$Y$37)/'Simple CEA'!$Y$37,"-")   <- as written in BB57  (pattern 17 of 33 in this row)  fmt 0%
        values: BB=0.2941717791, BD=-0.2941717791
    BE,BG  =IFERROR((BE41-'Simple CEA'!$Z$37)/'Simple CEA'!$Z$37,"-")   <- as written in BE57  (pattern 18 of 33 in this row)  fmt 0%
        values: BE=0.2941717791, BG=-0.2941717791
    BH,BJ  =IFERROR((BH41-'Simple CEA'!$AA$37)/'Simple CEA'!$AA$37,"-")   <- as written in BH57  (pattern 19 of 33 in this row)  fmt 0%
        values: BH=0.2941717791, BJ=-0.2941717791
    BK,BM  =IFERROR((BK41-'Simple CEA'!$AB$37)/'Simple CEA'!$AB$37,"-")   <- as written in BK57  (pattern 20 of 33 in this row)  fmt 0%
        values: BK=0.2941717791, BM=-0.2941717791
    BN,BP  =IFERROR((BN41-'Simple CEA'!$AC$37)/'Simple CEA'!$AC$37,"-")   <- as written in BN57  (pattern 21 of 33 in this row)  fmt 0%
        values: BN=0.2941717791, BP=-0.2941717791
    BQ,BS  =IFERROR((BQ41-'Simple CEA'!$AD$37)/'Simple CEA'!$AD$37,"-")   <- as written in BQ57  (pattern 22 of 33 in this row)  fmt 0%
        values: BQ=0.2941717791, BS=-0.2941717791
    BT,BV  =IFERROR((BT41-'Simple CEA'!$AE$37)/'Simple CEA'!$AE$37,"-")   <- as written in BT57  (pattern 23 of 33 in this row)  fmt 0%
        values: BT=0.2941717791, BV=-0.2941717791
    BW,BY  =IFERROR((BW41-'Simple CEA'!$AF$37)/'Simple CEA'!$AF$37,"-")   <- as written in BW57  (pattern 24 of 33 in this row)  fmt 0%
        values: BW=0.1885964912, BY=-0.1885964912
    BZ,CB  =IFERROR((BZ41-'Simple CEA'!$AG$37)/'Simple CEA'!$AG$37,"-")   <- as written in BZ57  (pattern 25 of 33 in this row)  fmt 0%
        values: BZ=0.1666666667, CB=-0.1666666667
    CC,CE  =IFERROR((CC41-'Simple CEA'!$AH$37)/'Simple CEA'!$AH$37,"-")   <- as written in CC57  (pattern 26 of 33 in this row)  fmt 0%
        values: CC=0.2819148936, CE=-0.2819148936
    CF,CH  =IFERROR((CF41-'Simple CEA'!$AI$37)/'Simple CEA'!$AI$37,"-")   <- as written in CF57  (pattern 27 of 33 in this row)  fmt 0%
        values: CF=0.1532258065, CH=-0.1532258065
    CI,CK  =IFERROR((CI41-'Simple CEA'!$AJ$37)/'Simple CEA'!$AJ$37,"-")   <- as written in CI57  (pattern 28 of 33 in this row)  fmt 0%
        values: CI=0.1885964912, CK=-0.1885964912
    CL,CN  =IFERROR((CL41-'Simple CEA'!$AK$37)/'Simple CEA'!$AK$37,"-")   <- as written in CL57  (pattern 29 of 33 in this row)  fmt 0%
        values: CL=0.3313953488, CN=-0.3313953488
    CO,CQ  =IFERROR((CO41-'Simple CEA'!$AL$37)/'Simple CEA'!$AL$37,"-")   <- as written in CO57  (pattern 30 of 33 in this row)  fmt 0%
        values: CO=0.1714285714, CQ=-0.1714285714
    CR,CT  =IFERROR((CR41-'Simple CEA'!$AM$37)/'Simple CEA'!$AM$37,"-")   <- as written in CR57  (pattern 31 of 33 in this row)  fmt 0%
        values: CR=0.04444444444, CT=-0.08888888889
    CU,CW  =IFERROR((CU41-'Simple CEA'!$AN$37)/'Simple CEA'!$AN$37,"-")   <- as written in CU57  (pattern 32 of 33 in this row)  fmt 0%
        values: CU=-, CW=-
    CX,CZ  =IFERROR((CX41-'Simple CEA'!$AO$37)/'Simple CEA'!$AO$37,"-")   <- as written in CX57  (pattern 33 of 33 in this row)  fmt 0%
        values: CX=-, CZ=-
[58] E="Mortality rate among people under age five" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H  =IFERROR((F42-'Simple CEA'!$I$37)/'Simple CEA'!$I$37,"-")   <- as written in F58  (pattern 1 of 33 in this row)  fmt 0%
        values: F=-0.25, H=0.25
    I,K  =IFERROR((I42-'Simple CEA'!$J$37)/'Simple CEA'!$J$37,"-")   <- as written in I58  (pattern 2 of 33 in this row)  fmt 0%
        values: I=-0.25, K=0.25
    L,N  =IFERROR((L42-'Simple CEA'!$K$37)/'Simple CEA'!$K$37,"-")   <- as written in L58  (pattern 3 of 33 in this row)  fmt 0%
        values: L=-0.25, N=0.25
    O,Q  =IFERROR((O42-'Simple CEA'!$L$37)/'Simple CEA'!$L$37,"-")   <- as written in O58  (pattern 4 of 33 in this row)  fmt 0%
        values: O=-0.25, Q=0.25
    R,T  =IFERROR((R42-'Simple CEA'!$M$37)/'Simple CEA'!$M$37,"-")   <- as written in R58  (pattern 5 of 33 in this row)  fmt 0%
        values: R=-0.25, T=0.25
    U,W  =IFERROR((U42-'Simple CEA'!$N$37)/'Simple CEA'!$N$37,"-")   <- as written in U58  (pattern 6 of 33 in this row)  fmt 0%
        values: U=-0.25, W=0.25
    X,Z  =IFERROR((X42-'Simple CEA'!$O$37)/'Simple CEA'!$O$37,"-")   <- as written in X58  (pattern 7 of 33 in this row)  fmt 0%
        values: X=-0.25, Z=0.25
    AA,AC  =IFERROR((AA42-'Simple CEA'!$P$37)/'Simple CEA'!$P$37,"-")   <- as written in AA58  (pattern 8 of 33 in this row)  fmt 0%
        values: AA=-0.25, AC=0.25
    AD,AF  =IFERROR((AD42-'Simple CEA'!$Q$37)/'Simple CEA'!$Q$37,"-")   <- as written in AD58  (pattern 9 of 33 in this row)  fmt 0%
        values: AD=-0.25, AF=0.25
    AG,AI  =IFERROR((AG42-'Simple CEA'!$R$37)/'Simple CEA'!$R$37,"-")   <- as written in AG58  (pattern 10 of 33 in this row)  fmt 0%
        values: AG=-0.25, AI=0.25
    AJ,AL  =IFERROR((AJ42-'Simple CEA'!$S$37)/'Simple CEA'!$S$37,"-")   <- as written in AJ58  (pattern 11 of 33 in this row)  fmt 0%
        values: AJ=-0.25, AL=0.25
    AM,AO  =IFERROR((AM42-'Simple CEA'!$T$37)/'Simple CEA'!$T$37,"-")   <- as written in AM58  (pattern 12 of 33 in this row)  fmt 0%
        values: AM=-0.25, AO=0.25
    AP,AR  =IFERROR((AP42-'Simple CEA'!$U$37)/'Simple CEA'!$U$37,"-")   <- as written in AP58  (pattern 13 of 33 in this row)  fmt 0%
        values: AP=-0.25, AR=0.25
    AS,AU  =IFERROR((AS42-'Simple CEA'!$V$37)/'Simple CEA'!$V$37,"-")   <- as written in AS58  (pattern 14 of 33 in this row)  fmt 0%
        values: AS=-0.25, AU=0.25
    AV,AX  =IFERROR((AV42-'Simple CEA'!$W$37)/'Simple CEA'!$W$37,"-")   <- as written in AV58  (pattern 15 of 33 in this row)  fmt 0%
        values: AV=-0.25, AX=0.25
    AY,BA  =IFERROR((AY42-'Simple CEA'!$X$37)/'Simple CEA'!$X$37,"-")   <- as written in AY58  (pattern 16 of 33 in this row)  fmt 0%
        values: AY=-0.25, BA=0.25
    BB,BD  =IFERROR((BB42-'Simple CEA'!$Y$37)/'Simple CEA'!$Y$37,"-")   <- as written in BB58  (pattern 17 of 33 in this row)  fmt 0%
        values: BB=-0.25, BD=0.25
    BE,BG  =IFERROR((BE42-'Simple CEA'!$Z$37)/'Simple CEA'!$Z$37,"-")   <- as written in BE58  (pattern 18 of 33 in this row)  fmt 0%
        values: BE=-0.25, BG=0.25
    BH,BJ  =IFERROR((BH42-'Simple CEA'!$AA$37)/'Simple CEA'!$AA$37,"-")   <- as written in BH58  (pattern 19 of 33 in this row)  fmt 0%
        values: BH=-0.25, BJ=0.25
    BK,BM  =IFERROR((BK42-'Simple CEA'!$AB$37)/'Simple CEA'!$AB$37,"-")   <- as written in BK58  (pattern 20 of 33 in this row)  fmt 0%
        values: BK=-0.25, BM=0.25
    BN,BP  =IFERROR((BN42-'Simple CEA'!$AC$37)/'Simple CEA'!$AC$37,"-")   <- as written in BN58  (pattern 21 of 33 in this row)  fmt 0%
        values: BN=-0.25, BP=0.25
    BQ,BS  =IFERROR((BQ42-'Simple CEA'!$AD$37)/'Simple CEA'!$AD$37,"-")   <- as written in BQ58  (pattern 22 of 33 in this row)  fmt 0%
        values: BQ=-0.25, BS=0.25
    BT,BV  =IFERROR((BT42-'Simple CEA'!$AE$37)/'Simple CEA'!$AE$37,"-")   <- as written in BT58  (pattern 23 of 33 in this row)  fmt 0%
        values: BT=-0.25, BV=0.25
    BW,BY  =IFERROR((BW42-'Simple CEA'!$AF$37)/'Simple CEA'!$AF$37,"-")   <- as written in BW58  (pattern 24 of 33 in this row)  fmt 0%
        values: BW=-0.25, BY=0.25
    BZ,CB  =IFERROR((BZ42-'Simple CEA'!$AG$37)/'Simple CEA'!$AG$37,"-")   <- as written in BZ58  (pattern 25 of 33 in this row)  fmt 0%
        values: BZ=-0.25, CB=0.25
    CC,CE  =IFERROR((CC42-'Simple CEA'!$AH$37)/'Simple CEA'!$AH$37,"-")   <- as written in CC58  (pattern 26 of 33 in this row)  fmt 0%
        values: CC=-0.25, CE=0.25
    CF,CH  =IFERROR((CF42-'Simple CEA'!$AI$37)/'Simple CEA'!$AI$37,"-")   <- as written in CF58  (pattern 27 of 33 in this row)  fmt 0%
        values: CF=-0.25, CH=0.25
    CI,CK  =IFERROR((CI42-'Simple CEA'!$AJ$37)/'Simple CEA'!$AJ$37,"-")   <- as written in CI58  (pattern 28 of 33 in this row)  fmt 0%
        values: CI=-0.25, CK=0.25
    CL,CN  =IFERROR((CL42-'Simple CEA'!$AK$37)/'Simple CEA'!$AK$37,"-")   <- as written in CL58  (pattern 29 of 33 in this row)  fmt 0%
        values: CL=-0.25, CN=0.25
    CO,CQ  =IFERROR((CO42-'Simple CEA'!$AL$37)/'Simple CEA'!$AL$37,"-")   <- as written in CO58  (pattern 30 of 33 in this row)  fmt 0%
        values: CO=-0.25, CQ=0.25
    CR,CT  =IFERROR((CR42-'Simple CEA'!$AM$37)/'Simple CEA'!$AM$37,"-")   <- as written in CR58  (pattern 31 of 33 in this row)  fmt 0%
        values: CR=-0.25, CT=0.25
    CU,CW  =IFERROR((CU42-'Simple CEA'!$AN$37)/'Simple CEA'!$AN$37,"-")   <- as written in CU58  (pattern 32 of 33 in this row)  fmt 0%
        values: CU=-, CW=-
    CX,CZ  =IFERROR((CX42-'Simple CEA'!$AO$37)/'Simple CEA'!$AO$37,"-")   <- as written in CX58  (pattern 33 of 33 in this row)  fmt 0%
        values: CX=-, CZ=-
[59] E="Effect of VAS on under-five mortality" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H  =IFERROR((F43-'Simple CEA'!$I$37)/'Simple CEA'!$I$37,"-")   <- as written in F59  (pattern 1 of 33 in this row)  fmt 0%
        values: F=-0.8, H=0.75
    I,K  =IFERROR((I43-'Simple CEA'!$J$37)/'Simple CEA'!$J$37,"-")   <- as written in I59  (pattern 2 of 33 in this row)  fmt 0%
        values: I=-0.8, K=0.75
    L,N  =IFERROR((L43-'Simple CEA'!$K$37)/'Simple CEA'!$K$37,"-")   <- as written in L59  (pattern 3 of 33 in this row)  fmt 0%
        values: L=-0.8, N=0.75
    O,Q  =IFERROR((O43-'Simple CEA'!$L$37)/'Simple CEA'!$L$37,"-")   <- as written in O59  (pattern 4 of 33 in this row)  fmt 0%
        values: O=-0.8, Q=0.75
    R,T  =IFERROR((R43-'Simple CEA'!$M$37)/'Simple CEA'!$M$37,"-")   <- as written in R59  (pattern 5 of 33 in this row)  fmt 0%
        values: R=-0.8, T=0.75
    U,W  =IFERROR((U43-'Simple CEA'!$N$37)/'Simple CEA'!$N$37,"-")   <- as written in U59  (pattern 6 of 33 in this row)  fmt 0%
        values: U=-0.8, W=0.75
    X,Z  =IFERROR((X43-'Simple CEA'!$O$37)/'Simple CEA'!$O$37,"-")   <- as written in X59  (pattern 7 of 33 in this row)  fmt 0%
        values: X=-0.8, Z=0.75
    AA,AC  =IFERROR((AA43-'Simple CEA'!$P$37)/'Simple CEA'!$P$37,"-")   <- as written in AA59  (pattern 8 of 33 in this row)  fmt 0%
        values: AA=-0.8, AC=0.75
    AD,AF  =IFERROR((AD43-'Simple CEA'!$Q$37)/'Simple CEA'!$Q$37,"-")   <- as written in AD59  (pattern 9 of 33 in this row)  fmt 0%
        values: AD=-0.8, AF=0.75
    AG,AI  =IFERROR((AG43-'Simple CEA'!$R$37)/'Simple CEA'!$R$37,"-")   <- as written in AG59  (pattern 10 of 33 in this row)  fmt 0%
        values: AG=-0.8, AI=0.75
    AJ,AL  =IFERROR((AJ43-'Simple CEA'!$S$37)/'Simple CEA'!$S$37,"-")   <- as written in AJ59  (pattern 11 of 33 in this row)  fmt 0%
        values: AJ=-0.8, AL=0.75
    AM,AO  =IFERROR((AM43-'Simple CEA'!$T$37)/'Simple CEA'!$T$37,"-")   <- as written in AM59  (pattern 12 of 33 in this row)  fmt 0%
        values: AM=-0.8, AO=0.75
    AP,AR  =IFERROR((AP43-'Simple CEA'!$U$37)/'Simple CEA'!$U$37,"-")   <- as written in AP59  (pattern 13 of 33 in this row)  fmt 0%
        values: AP=-0.8, AR=0.75
    AS,AU  =IFERROR((AS43-'Simple CEA'!$V$37)/'Simple CEA'!$V$37,"-")   <- as written in AS59  (pattern 14 of 33 in this row)  fmt 0%
        values: AS=-0.8, AU=0.75
    AV,AX  =IFERROR((AV43-'Simple CEA'!$W$37)/'Simple CEA'!$W$37,"-")   <- as written in AV59  (pattern 15 of 33 in this row)  fmt 0%
        values: AV=-0.8, AX=0.75
    AY,BA  =IFERROR((AY43-'Simple CEA'!$X$37)/'Simple CEA'!$X$37,"-")   <- as written in AY59  (pattern 16 of 33 in this row)  fmt 0%
        values: AY=-0.8, BA=0.75
    BB,BD  =IFERROR((BB43-'Simple CEA'!$Y$37)/'Simple CEA'!$Y$37,"-")   <- as written in BB59  (pattern 17 of 33 in this row)  fmt 0%
        values: BB=-0.8, BD=0.75
    BE,BG  =IFERROR((BE43-'Simple CEA'!$Z$37)/'Simple CEA'!$Z$37,"-")   <- as written in BE59  (pattern 18 of 33 in this row)  fmt 0%
        values: BE=-0.8, BG=0.75
    BH,BJ  =IFERROR((BH43-'Simple CEA'!$AA$37)/'Simple CEA'!$AA$37,"-")   <- as written in BH59  (pattern 19 of 33 in this row)  fmt 0%
        values: BH=-0.8, BJ=0.75
    BK,BM  =IFERROR((BK43-'Simple CEA'!$AB$37)/'Simple CEA'!$AB$37,"-")   <- as written in BK59  (pattern 20 of 33 in this row)  fmt 0%
        values: BK=-0.8, BM=0.75
    BN,BP  =IFERROR((BN43-'Simple CEA'!$AC$37)/'Simple CEA'!$AC$37,"-")   <- as written in BN59  (pattern 21 of 33 in this row)  fmt 0%
        values: BN=-0.8, BP=0.75
    BQ,BS  =IFERROR((BQ43-'Simple CEA'!$AD$37)/'Simple CEA'!$AD$37,"-")   <- as written in BQ59  (pattern 22 of 33 in this row)  fmt 0%
        values: BQ=-0.8, BS=0.75
    BT,BV  =IFERROR((BT43-'Simple CEA'!$AE$37)/'Simple CEA'!$AE$37,"-")   <- as written in BT59  (pattern 23 of 33 in this row)  fmt 0%
        values: BT=-0.8, BV=0.75
    BW,BY  =IFERROR((BW43-'Simple CEA'!$AF$37)/'Simple CEA'!$AF$37,"-")   <- as written in BW59  (pattern 24 of 33 in this row)  fmt 0%
        values: BW=-0.8, BY=0.75
    BZ,CB  =IFERROR((BZ43-'Simple CEA'!$AG$37)/'Simple CEA'!$AG$37,"-")   <- as written in BZ59  (pattern 25 of 33 in this row)  fmt 0%
        values: BZ=-0.8, CB=0.75
    CC,CE  =IFERROR((CC43-'Simple CEA'!$AH$37)/'Simple CEA'!$AH$37,"-")   <- as written in CC59  (pattern 26 of 33 in this row)  fmt 0%
        values: CC=-0.8, CE=0.75
    CF,CH  =IFERROR((CF43-'Simple CEA'!$AI$37)/'Simple CEA'!$AI$37,"-")   <- as written in CF59  (pattern 27 of 33 in this row)  fmt 0%
        values: CF=-0.8, CH=0.75
    CI,CK  =IFERROR((CI43-'Simple CEA'!$AJ$37)/'Simple CEA'!$AJ$37,"-")   <- as written in CI59  (pattern 28 of 33 in this row)  fmt 0%
        values: CI=-0.8, CK=0.75
    CL,CN  =IFERROR((CL43-'Simple CEA'!$AK$37)/'Simple CEA'!$AK$37,"-")   <- as written in CL59  (pattern 29 of 33 in this row)  fmt 0%
        values: CL=-0.8, CN=0.75
    CO,CQ  =IFERROR((CO43-'Simple CEA'!$AL$37)/'Simple CEA'!$AL$37,"-")   <- as written in CO59  (pattern 30 of 33 in this row)  fmt 0%
        values: CO=-0.8, CQ=0.8
    CR,CT  =IFERROR((CR43-'Simple CEA'!$AM$37)/'Simple CEA'!$AM$37,"-")   <- as written in CR59  (pattern 31 of 33 in this row)  fmt 0%
        values: CR=-0.8, CT=0.75
    CU,CW  =IFERROR((CU43-'Simple CEA'!$AN$37)/'Simple CEA'!$AN$37,"-")   <- as written in CU59  (pattern 32 of 33 in this row)  fmt 0%
        values: CU=-, CW=-
    CX,CZ  =IFERROR((CX43-'Simple CEA'!$AO$37)/'Simple CEA'!$AO$37,"-")   <- as written in CX59  (pattern 33 of 33 in this row)  fmt 0%
        values: CX=-, CZ=-
[61] C="Adjustments for other benefits"
[62] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H  =IFERROR((F46-'Simple CEA'!$I$37)/'Simple CEA'!$I$37,"-")   <- as written in F62  (pattern 1 of 33 in this row)  fmt 0%
        values: F=-0.1575205433, H=0.2855059847
    I,K  =IFERROR((I46-'Simple CEA'!$J$37)/'Simple CEA'!$J$37,"-")   <- as written in I62  (pattern 2 of 33 in this row)  fmt 0%
        values: I=-0.1575205433, K=0.2855059847
    L,N  =IFERROR((L46-'Simple CEA'!$K$37)/'Simple CEA'!$K$37,"-")   <- as written in L62  (pattern 3 of 33 in this row)  fmt 0%
        values: L=-0.1575205433, N=0.2855059847
    O,Q  =IFERROR((O46-'Simple CEA'!$L$37)/'Simple CEA'!$L$37,"-")   <- as written in O62  (pattern 4 of 33 in this row)  fmt 0%
        values: O=-0.1575205433, Q=0.2855059847
    R,T  =IFERROR((R46-'Simple CEA'!$M$37)/'Simple CEA'!$M$37,"-")   <- as written in R62  (pattern 5 of 33 in this row)  fmt 0%
        values: R=-0.1575205433, T=0.2855059847
    U,W  =IFERROR((U46-'Simple CEA'!$N$37)/'Simple CEA'!$N$37,"-")   <- as written in U62  (pattern 6 of 33 in this row)  fmt 0%
        values: U=-0.1575205433, W=0.2855059847
    X,Z  =IFERROR((X46-'Simple CEA'!$O$37)/'Simple CEA'!$O$37,"-")   <- as written in X62  (pattern 7 of 33 in this row)  fmt 0%
        values: X=-0.1575205433, Z=0.2855059847
    AA,AC  =IFERROR((AA46-'Simple CEA'!$P$37)/'Simple CEA'!$P$37,"-")   <- as written in AA62  (pattern 8 of 33 in this row)  fmt 0%
        values: AA=-0.1575205433, AC=0.2855059847
    AD,AF  =IFERROR((AD46-'Simple CEA'!$Q$37)/'Simple CEA'!$Q$37,"-")   <- as written in AD62  (pattern 9 of 33 in this row)  fmt 0%
        values: AD=-0.1575205433, AF=0.2855059847
    AG,AI  =IFERROR((AG46-'Simple CEA'!$R$37)/'Simple CEA'!$R$37,"-")   <- as written in AG62  (pattern 10 of 33 in this row)  fmt 0%
        values: AG=-0.1575205433, AI=0.2855059847
    AJ,AL  =IFERROR((AJ46-'Simple CEA'!$S$37)/'Simple CEA'!$S$37,"-")   <- as written in AJ62  (pattern 11 of 33 in this row)  fmt 0%
        values: AJ=-0.1575205433, AL=0.2855059847
    AM,AO  =IFERROR((AM46-'Simple CEA'!$T$37)/'Simple CEA'!$T$37,"-")   <- as written in AM62  (pattern 12 of 33 in this row)  fmt 0%
        values: AM=-0.1575205433, AO=0.2855059847
    AP,AR  =IFERROR((AP46-'Simple CEA'!$U$37)/'Simple CEA'!$U$37,"-")   <- as written in AP62  (pattern 13 of 33 in this row)  fmt 0%
        values: AP=-0.1575205433, AR=0.2855059847
    AS,AU  =IFERROR((AS46-'Simple CEA'!$V$37)/'Simple CEA'!$V$37,"-")   <- as written in AS62  (pattern 14 of 33 in this row)  fmt 0%
        values: AS=-0.1575205433, AU=0.2855059847
    AV,AX  =IFERROR((AV46-'Simple CEA'!$W$37)/'Simple CEA'!$W$37,"-")   <- as written in AV62  (pattern 15 of 33 in this row)  fmt 0%
        values: AV=-0.1575205433, AX=0.2855059847
    AY,BA  =IFERROR((AY46-'Simple CEA'!$X$37)/'Simple CEA'!$X$37,"-")   <- as written in AY62  (pattern 16 of 33 in this row)  fmt 0%
        values: AY=-0.1575205433, BA=0.2855059847
    BB,BD  =IFERROR((BB46-'Simple CEA'!$Y$37)/'Simple CEA'!$Y$37,"-")   <- as written in BB62  (pattern 17 of 33 in this row)  fmt 0%
        values: BB=-0.1575205433, BD=0.2855059847
    BE,BG  =IFERROR((BE46-'Simple CEA'!$Z$37)/'Simple CEA'!$Z$37,"-")   <- as written in BE62  (pattern 18 of 33 in this row)  fmt 0%
        values: BE=-0.1575205433, BG=0.2855059847
    BH,BJ  =IFERROR((BH46-'Simple CEA'!$AA$37)/'Simple CEA'!$AA$37,"-")   <- as written in BH62  (pattern 19 of 33 in this row)  fmt 0%
        values: BH=-0.1575205433, BJ=0.2855059847
    BK,BM  =IFERROR((BK46-'Simple CEA'!$AB$37)/'Simple CEA'!$AB$37,"-")   <- as written in BK62  (pattern 20 of 33 in this row)  fmt 0%
        values: BK=-0.1575205433, BM=0.2855059847
    BN,BP  =IFERROR((BN46-'Simple CEA'!$AC$37)/'Simple CEA'!$AC$37,"-")   <- as written in BN62  (pattern 21 of 33 in this row)  fmt 0%
        values: BN=-0.1575205433, BP=0.2855059847
    BQ,BS  =IFERROR((BQ46-'Simple CEA'!$AD$37)/'Simple CEA'!$AD$37,"-")   <- as written in BQ62  (pattern 22 of 33 in this row)  fmt 0%
        values: BQ=-0.1575205433, BS=0.2855059847
    BT,BV  =IFERROR((BT46-'Simple CEA'!$AE$37)/'Simple CEA'!$AE$37,"-")   <- as written in BT62  (pattern 23 of 33 in this row)  fmt 0%
        values: BT=-0.1575205433, BV=0.2855059847
    BW,BY  =IFERROR((BW46-'Simple CEA'!$AF$37)/'Simple CEA'!$AF$37,"-")   <- as written in BW62  (pattern 24 of 33 in this row)  fmt 0%
        values: BW=-0.1575205433, BY=0.2855059847
    BZ,CB  =IFERROR((BZ46-'Simple CEA'!$AG$37)/'Simple CEA'!$AG$37,"-")   <- as written in BZ62  (pattern 25 of 33 in this row)  fmt 0%
        values: BZ=-0.1575205433, CB=0.2855059847
    CC,CE  =IFERROR((CC46-'Simple CEA'!$AH$37)/'Simple CEA'!$AH$37,"-")   <- as written in CC62  (pattern 26 of 33 in this row)  fmt 0%
        values: CC=-0.1575205433, CE=0.2855059847
    CF,CH  =IFERROR((CF46-'Simple CEA'!$AI$37)/'Simple CEA'!$AI$37,"-")   <- as written in CF62  (pattern 27 of 33 in this row)  fmt 0%
        values: CF=-0.1575205433, CH=0.2855059847
    CI,CK  =IFERROR((CI46-'Simple CEA'!$AJ$37)/'Simple CEA'!$AJ$37,"-")   <- as written in CI62  (pattern 28 of 33 in this row)  fmt 0%
        values: CI=-0.1575205433, CK=0.2855059847
    CL,CN  =IFERROR((CL46-'Simple CEA'!$AK$37)/'Simple CEA'!$AK$37,"-")   <- as written in CL62  (pattern 29 of 33 in this row)  fmt 0%
        values: CL=-0.1575205433, CN=0.2855059847
    CO,CQ  =IFERROR((CO46-'Simple CEA'!$AL$37)/'Simple CEA'!$AL$37,"-")   <- as written in CO62  (pattern 30 of 33 in this row)  fmt 0%
        values: CO=-0.1969006791, CQ=0.1969006791
    CR,CT  =IFERROR((CR46-'Simple CEA'!$AM$37)/'Simple CEA'!$AM$37,"-")   <- as written in CR62  (pattern 31 of 33 in this row)  fmt 0%
        values: CR=-0.1575205433, CT=0.2855059847
    CU,CW  =IFERROR((CU46-'Simple CEA'!$AN$37)/'Simple CEA'!$AN$37,"-")   <- as written in CU62  (pattern 32 of 33 in this row)  fmt 0%
        values: CU=-, CW=-
    CX,CZ  =IFERROR((CX46-'Simple CEA'!$AO$37)/'Simple CEA'!$AO$37,"-")   <- as written in CX62  (pattern 33 of 33 in this row)  fmt 0%
        values: CX=-, CZ=-
[64] C="Supplemental adjustments"
[65] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H  =IFERROR((F49-'Simple CEA'!$I$37)/'Simple CEA'!$I$37,"-")   <- as written in F65  (pattern 1 of 33 in this row)  fmt 0%
        values: F=-0.1083067093, H=0.09025559105
    I,K  =IFERROR((I49-'Simple CEA'!$J$37)/'Simple CEA'!$J$37,"-")   <- as written in I65  (pattern 2 of 33 in this row)  fmt 0%
        values: I=-0.1083067093, K=0.09025559105
    L,N  =IFERROR((L49-'Simple CEA'!$K$37)/'Simple CEA'!$K$37,"-")   <- as written in L65  (pattern 3 of 33 in this row)  fmt 0%
        values: L=-0.1083067093, N=0.09025559105
    O,Q  =IFERROR((O49-'Simple CEA'!$L$37)/'Simple CEA'!$L$37,"-")   <- as written in O65  (pattern 4 of 33 in this row)  fmt 0%
        values: O=-0.1083067093, Q=0.09025559105
    R,T  =IFERROR((R49-'Simple CEA'!$M$37)/'Simple CEA'!$M$37,"-")   <- as written in R65  (pattern 5 of 33 in this row)  fmt 0%
        values: R=-0.1083067093, T=0.09025559105
    U,W  =IFERROR((U49-'Simple CEA'!$N$37)/'Simple CEA'!$N$37,"-")   <- as written in U65  (pattern 6 of 33 in this row)  fmt 0%
        values: U=-0.1083067093, W=0.09025559105
    X,Z  =IFERROR((X49-'Simple CEA'!$O$37)/'Simple CEA'!$O$37,"-")   <- as written in X65  (pattern 7 of 33 in this row)  fmt 0%
        values: X=-0.1083067093, Z=0.09025559105
    AA,AC  =IFERROR((AA49-'Simple CEA'!$P$37)/'Simple CEA'!$P$37,"-")   <- as written in AA65  (pattern 8 of 33 in this row)  fmt 0%
        values: AA=-0.1083067093, AC=0.09025559105
    AD,AF  =IFERROR((AD49-'Simple CEA'!$Q$37)/'Simple CEA'!$Q$37,"-")   <- as written in AD65  (pattern 9 of 33 in this row)  fmt 0%
        values: AD=-0.1083067093, AF=0.09025559105
    AG,AI  =IFERROR((AG49-'Simple CEA'!$R$37)/'Simple CEA'!$R$37,"-")   <- as written in AG65  (pattern 10 of 33 in this row)  fmt 0%
        values: AG=-0.1083067093, AI=0.09025559105
    AJ,AL  =IFERROR((AJ49-'Simple CEA'!$S$37)/'Simple CEA'!$S$37,"-")   <- as written in AJ65  (pattern 11 of 33 in this row)  fmt 0%
        values: AJ=-0.1083067093, AL=0.09025559105
    AM,AO  =IFERROR((AM49-'Simple CEA'!$T$37)/'Simple CEA'!$T$37,"-")   <- as written in AM65  (pattern 12 of 33 in this row)  fmt 0%
        values: AM=-0.1083067093, AO=0.09025559105
    AP,AR  =IFERROR((AP49-'Simple CEA'!$U$37)/'Simple CEA'!$U$37,"-")   <- as written in AP65  (pattern 13 of 33 in this row)  fmt 0%
        values: AP=-0.1083067093, AR=0.09025559105
    AS,AU  =IFERROR((AS49-'Simple CEA'!$V$37)/'Simple CEA'!$V$37,"-")   <- as written in AS65  (pattern 14 of 33 in this row)  fmt 0%
        values: AS=-0.1083067093, AU=0.09025559105
    AV,AX  =IFERROR((AV49-'Simple CEA'!$W$37)/'Simple CEA'!$W$37,"-")   <- as written in AV65  (pattern 15 of 33 in this row)  fmt 0%
        values: AV=-0.1083067093, AX=0.09025559105
    AY,BA  =IFERROR((AY49-'Simple CEA'!$X$37)/'Simple CEA'!$X$37,"-")   <- as written in AY65  (pattern 16 of 33 in this row)  fmt 0%
        values: AY=-0.1083067093, BA=0.09025559105
    BB,BD  =IFERROR((BB49-'Simple CEA'!$Y$37)/'Simple CEA'!$Y$37,"-")   <- as written in BB65  (pattern 17 of 33 in this row)  fmt 0%
        values: BB=-0.1083067093, BD=0.09025559105
    BE,BG  =IFERROR((BE49-'Simple CEA'!$Z$37)/'Simple CEA'!$Z$37,"-")   <- as written in BE65  (pattern 18 of 33 in this row)  fmt 0%
        values: BE=-0.1083067093, BG=0.09025559105
    BH,BJ  =IFERROR((BH49-'Simple CEA'!$AA$37)/'Simple CEA'!$AA$37,"-")   <- as written in BH65  (pattern 19 of 33 in this row)  fmt 0%
        values: BH=-0.1083067093, BJ=0.09025559105
    BK,BM  =IFERROR((BK49-'Simple CEA'!$AB$37)/'Simple CEA'!$AB$37,"-")   <- as written in BK65  (pattern 20 of 33 in this row)  fmt 0%
        values: BK=-0.1083067093, BM=0.09025559105
    BN,BP  =IFERROR((BN49-'Simple CEA'!$AC$37)/'Simple CEA'!$AC$37,"-")   <- as written in BN65  (pattern 21 of 33 in this row)  fmt 0%
        values: BN=-0.1083067093, BP=0.09025559105
    BQ,BS  =IFERROR((BQ49-'Simple CEA'!$AD$37)/'Simple CEA'!$AD$37,"-")   <- as written in BQ65  (pattern 22 of 33 in this row)  fmt 0%
        values: BQ=-0.1083067093, BS=0.09025559105
    BT,BV  =IFERROR((BT49-'Simple CEA'!$AE$37)/'Simple CEA'!$AE$37,"-")   <- as written in BT65  (pattern 23 of 33 in this row)  fmt 0%
        values: BT=-0.1083067093, BV=0.09025559105
    BW,BY  =IFERROR((BW49-'Simple CEA'!$AF$37)/'Simple CEA'!$AF$37,"-")   <- as written in BW65  (pattern 24 of 33 in this row)  fmt 0%
        values: BW=-0.1083067093, BY=0.09025559105
    BZ,CB  =IFERROR((BZ49-'Simple CEA'!$AG$37)/'Simple CEA'!$AG$37,"-")   <- as written in BZ65  (pattern 25 of 33 in this row)  fmt 0%
        values: BZ=-0.1083067093, CB=0.09025559105
    CC,CE  =IFERROR((CC49-'Simple CEA'!$AH$37)/'Simple CEA'!$AH$37,"-")   <- as written in CC65  (pattern 26 of 33 in this row)  fmt 0%
        values: CC=-0.1083067093, CE=0.09025559105
    CF,CH  =IFERROR((CF49-'Simple CEA'!$AI$37)/'Simple CEA'!$AI$37,"-")   <- as written in CF65  (pattern 27 of 33 in this row)  fmt 0%
        values: CF=-0.1083067093, CH=0.09025559105
    CI,CK  =IFERROR((CI49-'Simple CEA'!$AJ$37)/'Simple CEA'!$AJ$37,"-")   <- as written in CI65  (pattern 28 of 33 in this row)  fmt 0%
        values: CI=-0.1083067093, CK=0.09025559105
    CL,CN  =IFERROR((CL49-'Simple CEA'!$AK$37)/'Simple CEA'!$AK$37,"-")   <- as written in CL65  (pattern 29 of 33 in this row)  fmt 0%
        values: CL=-0.1083067093, CN=0.09025559105
    CO,CQ  =IFERROR((CO49-'Simple CEA'!$AL$37)/'Simple CEA'!$AL$37,"-")   <- as written in CO65  (pattern 30 of 33 in this row)  fmt 0%
        values: CO=-0.08339350181, CQ=0.08339350181
    CR,CT  =IFERROR((CR49-'Simple CEA'!$AM$37)/'Simple CEA'!$AM$37,"-")   <- as written in CR65  (pattern 31 of 33 in this row)  fmt 0%
        values: CR=-0.08339350181, CT=0.06949458484
    CU,CW  =IFERROR((CU49-'Simple CEA'!$AN$37)/'Simple CEA'!$AN$37,"-")   <- as written in CU65  (pattern 32 of 33 in this row)  fmt 0%
        values: CU=-, CW=-
    CX,CZ  =IFERROR((CX49-'Simple CEA'!$AO$37)/'Simple CEA'!$AO$37,"-")   <- as written in CX65  (pattern 33 of 33 in this row)  fmt 0%
        values: CX=-, CZ=-
[66] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H  =IFERROR((F50-'Simple CEA'!$I$37)/'Simple CEA'!$I$37,"-")   <- as written in F66  (pattern 1 of 33 in this row)  fmt 0%
        values: F=-0.03333333333, H=0.02291666667
    I,K  =IFERROR((I50-'Simple CEA'!$J$37)/'Simple CEA'!$J$37,"-")   <- as written in I66  (pattern 2 of 33 in this row)  fmt 0%
        values: I=-0.1302325581, K=0.08953488372
    L,N  =IFERROR((L50-'Simple CEA'!$K$37)/'Simple CEA'!$K$37,"-")   <- as written in L66  (pattern 3 of 33 in this row)  fmt 0%
        values: L=-0.07912087912, N=0.0543956044
    O,Q  =IFERROR((O50-'Simple CEA'!$L$37)/'Simple CEA'!$L$37,"-")   <- as written in O66  (pattern 4 of 33 in this row)  fmt 0%
        values: O=-0.03333333333, Q=0.02291666667
    R,T  =IFERROR((R50-'Simple CEA'!$M$37)/'Simple CEA'!$M$37,"-")   <- as written in R66  (pattern 5 of 33 in this row)  fmt 0%
        values: R=-0.06021505376, T=0.04139784946
    U,W  =IFERROR((U50-'Simple CEA'!$N$37)/'Simple CEA'!$N$37,"-")   <- as written in U66  (pattern 6 of 33 in this row)  fmt 0%
        values: U=-0.03333333333, W=0.02291666667
    X,Z  =IFERROR((X50-'Simple CEA'!$O$37)/'Simple CEA'!$O$37,"-")   <- as written in X66  (pattern 7 of 33 in this row)  fmt 0%
        values: X=-0.1090909091, Z=0.075
    AA,AC  =IFERROR((AA50-'Simple CEA'!$P$37)/'Simple CEA'!$P$37,"-")   <- as written in AA66  (pattern 8 of 33 in this row)  fmt 0%
        values: AA=-0.1302325581, AC=0.08953488372
    AD,AF  =IFERROR((AD50-'Simple CEA'!$Q$37)/'Simple CEA'!$Q$37,"-")   <- as written in AD66  (pattern 9 of 33 in this row)  fmt 0%
        values: AD=-0.1302325581, AF=0.08953488372
    AG,AI  =IFERROR((AG50-'Simple CEA'!$R$37)/'Simple CEA'!$R$37,"-")   <- as written in AG66  (pattern 10 of 33 in this row)  fmt 0%
        values: AG=-0.1302325581, AI=0.08953488372
    AJ,AL  =IFERROR((AJ50-'Simple CEA'!$S$37)/'Simple CEA'!$S$37,"-")   <- as written in AJ66  (pattern 11 of 33 in this row)  fmt 0%
        values: AJ=-0.1302325581, AL=0.08953488372
    AM,AO  =IFERROR((AM50-'Simple CEA'!$T$37)/'Simple CEA'!$T$37,"-")   <- as written in AM66  (pattern 12 of 33 in this row)  fmt 0%
        values: AM=-0.1302325581, AO=0.08953488372
    AP,AR  =IFERROR((AP50-'Simple CEA'!$U$37)/'Simple CEA'!$U$37,"-")   <- as written in AP66  (pattern 13 of 33 in this row)  fmt 0%
        values: AP=-0.1302325581, AR=0.08953488372
    AS,AU  =IFERROR((AS50-'Simple CEA'!$V$37)/'Simple CEA'!$V$37,"-")   <- as written in AS66  (pattern 14 of 33 in this row)  fmt 0%
        values: AS=-0.1302325581, AU=0.08953488372
    AV,AX  =IFERROR((AV50-'Simple CEA'!$W$37)/'Simple CEA'!$W$37,"-")   <- as written in AV66  (pattern 15 of 33 in this row)  fmt 0%
        values: AV=-0.1302325581, AX=0.08953488372
    AY,BA  =IFERROR((AY50-'Simple CEA'!$X$37)/'Simple CEA'!$X$37,"-")   <- as written in AY66  (pattern 16 of 33 in this row)  fmt 0%
        values: AY=-0.1302325581, BA=0.08953488372
    BB,BD  =IFERROR((BB50-'Simple CEA'!$Y$37)/'Simple CEA'!$Y$37,"-")   <- as written in BB66  (pattern 17 of 33 in this row)  fmt 0%
        values: BB=-0.1302325581, BD=0.08953488372
    BE,BG  =IFERROR((BE50-'Simple CEA'!$Z$37)/'Simple CEA'!$Z$37,"-")   <- as written in BE66  (pattern 18 of 33 in this row)  fmt 0%
        values: BE=-0.1302325581, BG=0.08953488372
    BH,BJ  =IFERROR((BH50-'Simple CEA'!$AA$37)/'Simple CEA'!$AA$37,"-")   <- as written in BH66  (pattern 19 of 33 in this row)  fmt 0%
        values: BH=-0.1302325581, BJ=0.08953488372
    BK,BM  =IFERROR((BK50-'Simple CEA'!$AB$37)/'Simple CEA'!$AB$37,"-")   <- as written in BK66  (pattern 20 of 33 in this row)  fmt 0%
        values: BK=-0.1302325581, BM=0.08953488372
    BN,BP  =IFERROR((BN50-'Simple CEA'!$AC$37)/'Simple CEA'!$AC$37,"-")   <- as written in BN66  (pattern 21 of 33 in this row)  fmt 0%
        values: BN=-0.1302325581, BP=0.08953488372
    BQ,BS  =IFERROR((BQ50-'Simple CEA'!$AD$37)/'Simple CEA'!$AD$37,"-")   <- as written in BQ66  (pattern 22 of 33 in this row)  fmt 0%
        values: BQ=-0.1302325581, BS=0.08953488372
    BT,BV  =IFERROR((BT50-'Simple CEA'!$AE$37)/'Simple CEA'!$AE$37,"-")   <- as written in BT66  (pattern 23 of 33 in this row)  fmt 0%
        values: BT=-0.1302325581, BV=0.08953488372
    BW,BY  =IFERROR((BW50-'Simple CEA'!$AF$37)/'Simple CEA'!$AF$37,"-")   <- as written in BW66  (pattern 24 of 33 in this row)  fmt 0%
        values: BW=-0.1302325581, BY=0.08953488372
    BZ,CB  =IFERROR((BZ50-'Simple CEA'!$AG$37)/'Simple CEA'!$AG$37,"-")   <- as written in BZ66  (pattern 25 of 33 in this row)  fmt 0%
        values: BZ=-0.1302325581, CB=0.08953488372
    CC,CE  =IFERROR((CC50-'Simple CEA'!$AH$37)/'Simple CEA'!$AH$37,"-")   <- as written in CC66  (pattern 26 of 33 in this row)  fmt 0%
        values: CC=-0.1302325581, CE=0.08953488372
    CF,CH  =IFERROR((CF50-'Simple CEA'!$AI$37)/'Simple CEA'!$AI$37,"-")   <- as written in CF66  (pattern 27 of 33 in this row)  fmt 0%
        values: CF=-0.1302325581, CH=0.08953488372
    CI,CK  =IFERROR((CI50-'Simple CEA'!$AJ$37)/'Simple CEA'!$AJ$37,"-")   <- as written in CI66  (pattern 28 of 33 in this row)  fmt 0%
        values: CI=-0.1302325581, CK=0.08953488372
    CL,CN  =IFERROR((CL50-'Simple CEA'!$AK$37)/'Simple CEA'!$AK$37,"-")   <- as written in CL66  (pattern 29 of 33 in this row)  fmt 0%
        values: CL=-0.1302325581, CN=0.08953488372
    CO,CQ  =IFERROR((CO50-'Simple CEA'!$AL$37)/'Simple CEA'!$AL$37,"-")   <- as written in CO66  (pattern 30 of 33 in this row)  fmt 0%
        values: CO=-0.2210526316, CQ=0.2210526316
    CR,CT  =IFERROR((CR50-'Simple CEA'!$AM$37)/'Simple CEA'!$AM$37,"-")   <- as written in CR66  (pattern 31 of 33 in this row)  fmt 0%
        values: CR=-0.2526315789, CT=0.1736842105
    CU,CW  =IFERROR((CU50-'Simple CEA'!$AN$37)/'Simple CEA'!$AN$37,"-")   <- as written in CU66  (pattern 32 of 33 in this row)  fmt 0%
        values: CU=-, CW=-
    CX,CZ  =IFERROR((CX50-'Simple CEA'!$AO$37)/'Simple CEA'!$AO$37,"-")   <- as written in CX66  (pattern 33 of 33 in this row)  fmt 0%
        values: CX=-, CZ=-
[67] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H  =IFERROR((F51-'Simple CEA'!$I$37)/'Simple CEA'!$I$37,"-")   <- as written in F67  (pattern 1 of 33 in this row)  fmt 0%
        values: F=-0.391823664, H=0.6269178624
    I,K  =IFERROR((I51-'Simple CEA'!$J$37)/'Simple CEA'!$J$37,"-")   <- as written in I67  (pattern 2 of 33 in this row)  fmt 0%
        values: I=-0.1461449728, K=0.2338319565
    L,N  =IFERROR((L51-'Simple CEA'!$K$37)/'Simple CEA'!$K$37,"-")   <- as written in L67  (pattern 3 of 33 in this row)  fmt 0%
        values: L=-0.09864545899, N=0.1578327344
    O,Q  =IFERROR((O51-'Simple CEA'!$L$37)/'Simple CEA'!$L$37,"-")   <- as written in O67  (pattern 4 of 33 in this row)  fmt 0%
        values: O=-0.2460662108, Q=0.3937059372
    R,T  =IFERROR((R51-'Simple CEA'!$M$37)/'Simple CEA'!$M$37,"-")   <- as written in R67  (pattern 5 of 33 in this row)  fmt 0%
        values: R=-0.1656404471, T=0.2650247153
    U,W  =IFERROR((U51-'Simple CEA'!$N$37)/'Simple CEA'!$N$37,"-")   <- as written in U67  (pattern 6 of 33 in this row)  fmt 0%
        values: U=-0.2059913273, W=0.3295861236
    X,Z  =IFERROR((X51-'Simple CEA'!$O$37)/'Simple CEA'!$O$37,"-")   <- as written in X67  (pattern 7 of 33 in this row)  fmt 0%
        values: X=-0.3086200589, Z=0.4937920942
    AA,AC  =IFERROR((AA51-'Simple CEA'!$P$37)/'Simple CEA'!$P$37,"-")   <- as written in AA67  (pattern 8 of 33 in this row)  fmt 0%
        values: AA=-0.3287908301, AC=0.5260653282
    AD,AF  =IFERROR((AD51-'Simple CEA'!$Q$37)/'Simple CEA'!$Q$37,"-")   <- as written in AD67  (pattern 9 of 33 in this row)  fmt 0%
        values: AD=-0.1073861145, AF=0.1718177832
    AG,AI  =IFERROR((AG51-'Simple CEA'!$R$37)/'Simple CEA'!$R$37,"-")   <- as written in AG67  (pattern 10 of 33 in this row)  fmt 0%
        values: AG=-0.1075809003, AI=0.1721294404
    AJ,AL  =IFERROR((AJ51-'Simple CEA'!$S$37)/'Simple CEA'!$S$37,"-")   <- as written in AJ67  (pattern 11 of 33 in this row)  fmt 0%
        values: AJ=-0.02457781542, AL=0.03932450468
    AM,AO  =IFERROR((AM51-'Simple CEA'!$T$37)/'Simple CEA'!$T$37,"-")   <- as written in AM67  (pattern 12 of 33 in this row)  fmt 0%
        values: AM=-0.08201061819, AO=0.1312169891
    AP,AR  =IFERROR((AP51-'Simple CEA'!$U$37)/'Simple CEA'!$U$37,"-")   <- as written in AP67  (pattern 13 of 33 in this row)  fmt 0%
        values: AP=-0.05951863091, AR=0.09522980945
    AS,AU  =IFERROR((AS51-'Simple CEA'!$V$37)/'Simple CEA'!$V$37,"-")   <- as written in AS67  (pattern 14 of 33 in this row)  fmt 0%
        values: AS=-0.08393780186, AU=0.134300483
    AV,AX  =IFERROR((AV51-'Simple CEA'!$W$37)/'Simple CEA'!$W$37,"-")   <- as written in AV67  (pattern 15 of 33 in this row)  fmt 0%
        values: AV=-0.06991613287, AX=0.1118658126
    AY,BA  =IFERROR((AY51-'Simple CEA'!$X$37)/'Simple CEA'!$X$37,"-")   <- as written in AY67  (pattern 16 of 33 in this row)  fmt 0%
        values: AY=-0.06447178499, BA=0.103154856
    BB,BD  =IFERROR((BB51-'Simple CEA'!$Y$37)/'Simple CEA'!$Y$37,"-")   <- as written in BB67  (pattern 17 of 33 in this row)  fmt 0%
        values: BB=-0.0753295645, BD=0.1205273032
    BE,BG  =IFERROR((BE51-'Simple CEA'!$Z$37)/'Simple CEA'!$Z$37,"-")   <- as written in BE67  (pattern 18 of 33 in this row)  fmt 0%
        values: BE=-0.1119217687, BG=0.1790748299
    BH,BJ  =IFERROR((BH51-'Simple CEA'!$AA$37)/'Simple CEA'!$AA$37,"-")   <- as written in BH67  (pattern 19 of 33 in this row)  fmt 0%
        values: BH=-0.1403363248, BJ=0.2245381197
    BK,BM  =IFERROR((BK51-'Simple CEA'!$AB$37)/'Simple CEA'!$AB$37,"-")   <- as written in BK67  (pattern 20 of 33 in this row)  fmt 0%
        values: BK=-0.05508474757, BM=0.08813559611
    BN,BP  =IFERROR((BN51-'Simple CEA'!$AC$37)/'Simple CEA'!$AC$37,"-")   <- as written in BN67  (pattern 21 of 33 in this row)  fmt 0%
        values: BN=-0.0330313016, BP=0.05285008256
    BQ,BS  =IFERROR((BQ51-'Simple CEA'!$AD$37)/'Simple CEA'!$AD$37,"-")   <- as written in BQ67  (pattern 22 of 33 in this row)  fmt 0%
        values: BQ=-0.08882555069, BS=0.1421208811
    BT,BV  =IFERROR((BT51-'Simple CEA'!$AE$37)/'Simple CEA'!$AE$37,"-")   <- as written in BT67  (pattern 23 of 33 in this row)  fmt 0%
        values: BT=-0.1122292496, BV=0.1795667994
    BW,BY  =IFERROR((BW51-'Simple CEA'!$AF$37)/'Simple CEA'!$AF$37,"-")   <- as written in BW67  (pattern 24 of 33 in this row)  fmt 0%
        values: BW=-0.1476208845, BY=0.2361934151
    BZ,CB  =IFERROR((BZ51-'Simple CEA'!$AG$37)/'Simple CEA'!$AG$37,"-")   <- as written in BZ67  (pattern 25 of 33 in this row)  fmt 0%
        values: BZ=-0.1464181181, CB=0.234268989
    CC,CE  =IFERROR((CC51-'Simple CEA'!$AH$37)/'Simple CEA'!$AH$37,"-")   <- as written in CC67  (pattern 26 of 33 in this row)  fmt 0%
        values: CC=-0.1136543966, CE=0.1818470346
    CF,CH  =IFERROR((CF51-'Simple CEA'!$AI$37)/'Simple CEA'!$AI$37,"-")   <- as written in CF67  (pattern 27 of 33 in this row)  fmt 0%
        values: CF=-0.1214017016, CH=0.1942427226
    CI,CK  =IFERROR((CI51-'Simple CEA'!$AJ$37)/'Simple CEA'!$AJ$37,"-")   <- as written in CI67  (pattern 28 of 33 in this row)  fmt 0%
        values: CI=-0.1195838183, CK=0.1913341092
    CL,CN  =IFERROR((CL51-'Simple CEA'!$AK$37)/'Simple CEA'!$AK$37,"-")   <- as written in CL67  (pattern 29 of 33 in this row)  fmt 0%
        values: CL=-0.07876468119, CN=0.1260234899
    CO,CQ  =IFERROR((CO51-'Simple CEA'!$AL$37)/'Simple CEA'!$AL$37,"-")   <- as written in CO67  (pattern 30 of 33 in this row)  fmt 0%
        values: CO=-0.1381797505, CQ=0.1381797505
    CR,CT  =IFERROR((CR51-'Simple CEA'!$AM$37)/'Simple CEA'!$AM$37,"-")   <- as written in CR67  (pattern 31 of 33 in this row)  fmt 0%
        values: CR=-0.3386796176, CT=1.806291294
    CU,CW  =IFERROR((CU51-'Simple CEA'!$AN$37)/'Simple CEA'!$AN$37,"-")   <- as written in CU67  (pattern 32 of 33 in this row)  fmt 0%
        values: CU=-, CW=-
    CX,CZ  =IFERROR((CX51-'Simple CEA'!$AO$37)/'Simple CEA'!$AO$37,"-")   <- as written in CX67  (pattern 33 of 33 in this row)  fmt 0%
        values: CX=-, CZ=-
[69] A="Ratio of difference in cost-effectiveness value to difference in input value"
[71] C="Under-five mortality benefits"
[72] E="Cost per person under age five reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  =IFERROR(ABS(F56)/ABS(F8),"-")   <- as written in F72  fmt #,##0.0
        values: F=2.222222222, H=0.6666666667, I=2.222222222, K=0.5555555556, L=2.222222222, N=0.5555555556, O=1.538461538, Q=0.5555555556, R=2.222222222, T=0.5882352941, U=2.222222222, W=0.5555555556, X=2.222222222, Z=0.5555555556, AA=1.25, AC=0.5555555556, AD=1.818181818, AF=0.5555555556, AG=1.818181818, AI=0.5555555556, AJ=1.818181818, AL=0.5555555556, AM=1.818181818, AO=0.5555555556, AP=1.818181818, AR=0.5555555556, AS=1.818181818, AU=0.5555555556, AV=1.818181818, AX=0.5555555556, AY=1.818181818, BA=0.5714285714, BB=1.818181818, BD=0.5555555556, BE=1.818181818, BG=0.5555555556, BH=1.538461538, BJ=0.5714285714, BK=1.818181818, BM=0.5555555556, BN=1.818181818, BP=0.5555555556, BQ=1.818181818, BS=0.5555555556, BT=1.818181818, BV=0.5555555556, BW=1.666666667, BY=0.5555555556, BZ=1.818181818, CB=0.5555555556, CC=1.818181818, CE=0.5555555556, CF=1.818181818, CH=0.5555555556, CI=1.818181818, CK=0.5555555556, CL=1.666666667, CN=0.5555555556, CO=2.222222222, CQ=0.5555555556, CR=2.222222222, CT=0.5555555556, CU=-, CW=-, CX=-, CZ=-
[73] E="Proportion of reached children who would have received VAS in the absence of the program" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  =IFERROR(ABS(F57)/ABS(F9),"-")   <- as written in F73  fmt #,##0.0
        values: F=0.4084507042, H=0.4084507042, I=0.2903225806, K=0.2903225806, L=0.6666666667, N=0.6666666667, O=0.25, Q=0.25, R=0.2239902081, T=0.2239902081, U=0.4925373134, W=0.4925373134, X=0.272264631, Z=0.272264631, AA=-, AC=0.1764705882, AD=0.8404907975, AF=0.8404907975, AG=0.8404907975, AI=0.8404907975, AJ=0.8404907975, AL=0.8404907975, AM=0.8404907975, AO=0.8404907975, AP=0.8404907975, AR=0.8404907975, AS=0.8404907975, AU=0.8404907975, AV=0.8404907975, AX=0.8404907975, AY=0.8404907975, BA=0.8404907975, BB=0.8404907975, BD=0.8404907975, BE=0.8404907975, BG=0.8404907975, BH=0.8404907975, BJ=0.8404907975, BK=0.8404907975, BM=0.8404907975, BN=0.8404907975, BP=0.8404907975, BQ=0.8404907975, BS=0.8404907975, BT=0.8404907975, BV=0.8404907975, BW=0.7543859649, BY=0.7543859649, BZ=0.6666666667, CB=0.6666666667, CC=1.127659574, CE=1.127659574, CF=0.6129032258, CH=0.6129032258, CI=0.7543859649, CK=0.7543859649, CL=1.325581395, CN=1.325581395, CO=0.4285714286, CQ=0.4285714286, CR=0.1111111111, CT=0.1111111111, CU=-, CW=-, CX=-, CZ=-
[74] E="Mortality rate among people under age five" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  =IFERROR(ABS(F58)/ABS(F10),"-")   <- as written in F74  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=1, Q=1, R=1, T=1, U=1, W=1, X=1, Z=1, AA=1, AC=1, AD=1, AF=1, AG=1, AI=1, AJ=1, AL=1, AM=1, AO=1, AP=1, AR=1, AS=1, AU=1, AV=1, AX=1, AY=1, BA=1, BB=1, BD=1, BE=1, BG=1, BH=1, BJ=1, BK=1, BM=1, BN=1, BP=1, BQ=1, BS=1, BT=1, BV=1, BW=1, BY=1, BZ=1, CB=1, CC=1, CE=1, CF=1, CH=1, CI=1, CK=1, CL=1, CN=1, CO=1, CQ=1, CR=1, CT=1, CU=-, CW=-, CX=-, CZ=-
[75] E="Effect of VAS on under-five mortality" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  =IFERROR(ABS(F59)/ABS(F11),"-")   <- as written in F75  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=1, Q=1, R=1, T=1, U=1, W=1, X=1, Z=1, AA=1, AC=1, AD=1, AF=1, AG=1, AI=1, AJ=1, AL=1, AM=1, AO=1, AP=1, AR=1, AS=1, AU=1, AV=1, AX=1, AY=1, BA=1, BB=1, BD=1, BE=1, BG=1, BH=1, BJ=1, BK=1, BM=1, BN=1, BP=1, BQ=1, BS=1, BT=1, BV=1, BW=1, BY=1, BZ=1, CB=1, CC=1, CE=1, CF=1, CH=1, CI=1, CK=1, CL=1, CN=1, CO=1, CQ=1, CR=1, CT=1, CU=-, CW=-, CX=-, CZ=-
[77] C="Adjustments for other benefits"
[78] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  =IFERROR(ABS(F62)/ABS(F14),"-")   <- as written in F78  fmt #,##0.0
        values: F=0.1969006791, H=0.1969006791, I=0.1969006791, K=0.1969006791, L=0.1969006791, N=0.1969006791, O=0.1969006791, Q=0.1969006791, R=0.1969006791, T=0.1969006791, U=0.1969006791, W=0.1969006791, X=0.1969006791, Z=0.1969006791, AA=0.1969006791, AC=0.1969006791, AD=0.1969006791, AF=0.1969006791, AG=0.1969006791, AI=0.1969006791, AJ=0.1969006791, AL=0.1969006791, AM=0.1969006791, AO=0.1969006791, AP=0.1969006791, AR=0.1969006791, AS=0.1969006791, AU=0.1969006791, AV=0.1969006791, AX=0.1969006791, AY=0.1969006791, BA=0.1969006791, BB=0.1969006791, BD=0.1969006791, BE=0.1969006791, BG=0.1969006791, BH=0.1969006791, BJ=0.1969006791, BK=0.1969006791, BM=0.1969006791, BN=0.1969006791, BP=0.1969006791, BQ=0.1969006791, BS=0.1969006791, BT=0.1969006791, BV=0.1969006791, BW=0.1969006791, BY=0.1969006791, BZ=0.1969006791, CB=0.1969006791, CC=0.1969006791, CE=0.1969006791, CF=0.1969006791, CH=0.1969006791, CI=0.1969006791, CK=0.1969006791, CL=0.1969006791, CN=0.1969006791, CO=0.1969006791, CQ=0.1969006791, CR=0.1969006791, CT=0.1969006791, CU=-, CW=-, CX=-, CZ=-
[80] C="Supplemental adjustments"
[81] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  =IFERROR(ABS(F65)/ABS(F17),"-")   <- as written in F81  fmt #,##0.0
        values: F=0.3610223642, H=0.3610223642, I=0.3610223642, K=0.3610223642, L=0.3610223642, N=0.3610223642, O=0.3610223642, Q=0.3610223642, R=0.3610223642, T=0.3610223642, U=0.3610223642, W=0.3610223642, X=0.3610223642, Z=0.3610223642, AA=0.3610223642, AC=0.3610223642, AD=0.3610223642, AF=0.3610223642, AG=0.3610223642, AI=0.3610223642, AJ=0.3610223642, AL=0.3610223642, AM=0.3610223642, AO=0.3610223642, AP=0.3610223642, AR=0.3610223642, AS=0.3610223642, AU=0.3610223642, AV=0.3610223642, AX=0.3610223642, AY=0.3610223642, BA=0.3610223642, BB=0.3610223642, BD=0.3610223642, BE=0.3610223642, BG=0.3610223642, BH=0.3610223642, BJ=0.3610223642, BK=0.3610223642, BM=0.3610223642, BN=0.3610223642, BP=0.3610223642, BQ=0.3610223642, BS=0.3610223642, BT=0.3610223642, BV=0.3610223642, BW=0.3610223642, BY=0.3610223642, BZ=0.3610223642, CB=0.3610223642, CC=0.3610223642, CE=0.3610223642, CF=0.3610223642, CH=0.3610223642, CI=0.3610223642, CK=0.3610223642, CL=0.3610223642, CN=0.3610223642, CO=0.2779783394, CQ=0.2779783394, CR=0.2779783394, CT=0.2779783394, CU=-, CW=-, CX=-, CZ=-
[82] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  =IFERROR(ABS(F66)/ABS(F18),"-")   <- as written in F82  fmt #,##0.0
        values: F=0.04166666667, H=0.04166666667, I=0.1627906977, K=0.1627906977, L=0.0989010989, N=0.0989010989, O=0.04166666667, Q=0.04166666667, R=0.0752688172, T=0.0752688172, U=0.04166666667, W=0.04166666667, X=0.1363636364, Z=0.1363636364, AA=0.1627906977, AC=0.1627906977, AD=0.1627906977, AF=0.1627906977, AG=0.1627906977, AI=0.1627906977, AJ=0.1627906977, AL=0.1627906977, AM=0.1627906977, AO=0.1627906977, AP=0.1627906977, AR=0.1627906977, AS=0.1627906977, AU=0.1627906977, AV=0.1627906977, AX=0.1627906977, AY=0.1627906977, BA=0.1627906977, BB=0.1627906977, BD=0.1627906977, BE=0.1627906977, BG=0.1627906977, BH=0.1627906977, BJ=0.1627906977, BK=0.1627906977, BM=0.1627906977, BN=0.1627906977, BP=0.1627906977, BQ=0.1627906977, BS=0.1627906977, BT=0.1627906977, BV=0.1627906977, BW=0.1627906977, BY=0.1627906977, BZ=0.1627906977, CB=0.1627906977, CC=0.1627906977, CE=0.1627906977, CF=0.1627906977, CH=0.1627906977, CI=0.1627906977, CK=0.1627906977, CL=0.1627906977, CN=0.1627906977, CO=0.3157894737, CQ=0.3157894737, CR=0.3157894737, CT=0.3157894737, CU=-, CW=-, CX=-, CZ=-
[83] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-" | BO="-" | BR="-" | BU="-" | BX="-" | CA="-" | CD="-" | CG="-" | CJ="-" | CM="-" | CP="-" | CS="-" | CV="-" | CY="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM:BN,BP:BQ,BS:BT,BV:BW,BY:BZ,CB:CC,CE:CF,CH:CI,CK:CL,CN:CO,CQ:CR,CT:CU,CW:CX,CZ  =IFERROR(ABS(F67)/ABS(F19),"-")   <- as written in F83  fmt #,##0.0
        values: F=0.783647328, H=0.783647328, I=0.2922899457, K=0.2922899457, L=0.197290918, N=0.197290918, O=0.4921324215, Q=0.4921324215, R=0.3312808942, T=0.3312808942, U=0.4119826545, W=0.4119826545, X=0.6172401178, Z=0.6172401178, AA=0.6575816602, AC=0.6575816602, AD=0.214772229, AF=0.214772229, AG=0.2151618005, AI=0.2151618005, AJ=0.04915563085, AL=0.04915563085, AM=0.1640212364, AO=0.1640212364, AP=0.1190372618, AR=0.1190372618, AS=0.1678756037, AU=0.1678756037, AV=0.1398322657, AX=0.1398322657, AY=0.12894357, BA=0.12894357, BB=0.150659129, BD=0.150659129, BE=0.2238435374, BG=0.2238435374, BH=0.2806726496, BJ=0.2806726496, BK=0.1101694951, BM=0.1101694951, BN=0.0660626032, BP=0.0660626032, BQ=0.1776511014, BS=0.1776511014, BT=0.2244584992, BV=0.2244584992, BW=0.2952417689, BY=0.2952417689, BZ=0.2928362363, CB=0.2928362363, CC=0.2273087932, CE=0.2273087932, CF=0.2428034032, CH=0.2428034032, CI=0.2391676365, CK=0.2391676365, CL=0.1575293624, CN=0.1575293624, CO=0.2125842315, CQ=0.2125842315, CR=2.257864118, CT=2.257864118, CU=-, CW=-, CX=-, CZ=-
```
