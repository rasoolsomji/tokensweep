# Confidence intervals

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="Malaria Consortium"
[2] F="Burkina Faso" | I="Chad" | L="Côte d'Ivoire" | O="DRC" [note] | R="DRC" [note] | U="DRC" [note] | X="DRC" [note] | AA="Mozambique" | AD="Nigeria" | AG="Nigeria" | AJ="Nigeria" | AM="Nigeria" | AP="Nigeria" | AS="Nigeria" | AV="Nigeria" | AY="Nigeria" | BB="Nigeria" | BE="South Sudan" | BH="Togo" | BK="Uganda"
[3] A="Simple CEA" | O="Haut-Katanga" | R="Haut-Lomami" | U="Lualaba" | X="Tanganyika" | AA="Nampula" | AD="Bauchi" | AG="Borno" | AJ="FCT (Abuja)" | AM="Kebbi" | AP="Kogi" | AS="Nasarawa" | AV="Oyo" | AY="Plateau" | BB="Sokoto" | BE="Northern Bahr El Ghazal" | BK="Karamoja"
[4] F="25th" | G="Best guess" | H="75th" | I="25th" | J="Best guess" | K="75th" | L="25th" | M="Best guess" | N="75th" | O="25th" | P="Best guess" | Q="75th" | R="25th" | S="Best guess" | T="75th" | U="25th" | V="Best guess" | W="75th" | X="25th" | Y="Best guess" | Z="75th" | AA="25th" | AB="Best guess" | AC="75th" | AD="25th" | AE="Best guess" | AF="75th" | AG="25th" | AH="Best guess" | AI="75th" | AJ="25th" | AK="Best guess" | AL="75th" | AM="25th" | AN="Best guess" | AO="75th" | AP="25th" | AQ="Best guess" | AR="75th" | AS="25th" | AT="Best guess" | AU="75th" | AV="25th" | AW="Best guess" | AX="75th" | AY="25th" | AZ="Best guess" | BA="75th" | BB="25th" | BC="Best guess" | BD="75th" | BE="25th" | BF="Best guess" | BG="75th" | BH="25th" | BI="Best guess" | BJ="75th" | BK="25th" | BL="Best guess" | BM="75th"
[5] A="Final cost-effectiveness estimate (pulled from "Main calcs" sheet)"
    F  ='Main CEA'!I193   <- as written in F5  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=13.31086766
    I  ='Main CEA'!J193   <- as written in I5  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: I=14.65302985
    L  ='Main CEA'!K193   <- as written in L5  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: L=8.518485599
    O  ='Main CEA'!L193   <- as written in O5  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: O=10.22702529
    R  ='Main CEA'!M193   <- as written in R5  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: R=11.22452985
    U  ='Main CEA'!N193   <- as written in U5  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: U=12.20027136
    X  ='Main CEA'!O193   <- as written in X5  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: X=12.82122216
    AA  ='Main CEA'!P193   <- as written in AA5  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: AA=8.764840478
    AD  ='Main CEA'!Q193   <- as written in AD5  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: AD=49.5320273
    AG  ='Main CEA'!R193   <- as written in AG5  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: AG=55.53456784
    AJ  ='Main CEA'!S193   <- as written in AJ5  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: AJ=14.61278558
    AM  ='Main CEA'!T193   <- as written in AM5  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: AM=61.52736635
    AP  ='Main CEA'!U193   <- as written in AP5  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AP=27.73213049
    AS  ='Main CEA'!V193   <- as written in AS5  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AS=26.60101901
    AV  ='Main CEA'!W193   <- as written in AV5  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AV=16.51671098
    AY  ='Main CEA'!X193   <- as written in AY5  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AY=25.17766224
    BB  ='Main CEA'!Y193   <- as written in BB5  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: BB=55.98446773
    BE  ='Main CEA'!Z193   <- as written in BE5  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: BE=5.230381871
    BH  ='Main CEA'!AA193   <- as written in BH5  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: BH=8.013238575
    BK  ='Main CEA'!AB193   <- as written in BK5  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: BK=6.778067282
    G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z,AB:AC,AE:AF,AH:AI,AK:AL,AN:AO,AQ:AR,AT:AU,AW:AX,AZ:BA,BC:BD,BF:BG,BI:BJ  EMPTY (no value, no formula)
[6] A="Uncertainty level about each input"
[8] C="Under-five mortality benefits"
[9] E="Cost per person under age five reached" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=-0.1, H=0.1, I=-0.2, K=0.2, L=-0.4, N=0.4, AA=-0.3, AC=0.3, AD=-0.3, AF=0.3, AG=-0.3, AI=0.3, AJ=-0.3, AL=0.3, AM=-0.3, AO=0.3, AP=-0.3, AR=0.3, AS=-0.3, AU=0.3, AV=-0.3, AX=0.3, AY=-0.3, BA=0.3, BB=-0.3, BD=0.3, BE=-0.25, BG=0.25, BH=-0.2, BJ=0.2, BK=-0.35, BM=0.35  fmt 0%
[10] E="Malaria-attributable mortality rate among people under five" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=-0.5, H=0.5, I=-0.7, K=0.7, L=-0.6, N=0.6, AA=-0.5, AC=0.5, AD=-0.65, AF=0.65, AG=-0.5, AI=0.5, AJ=-0.5, AL=0.5, AM=-0.5, AO=0.5, AP=-0.5, AR=0.5, AS=-0.5, AU=0.5, AV=-0.5, AX=0.5, AY=-0.5, BA=0.5, BB=-0.5, BD=0.5, BE=-0.75, BG=0.75, BH=-0.5, BJ=0.5, BK=-0.6, BM=0.6  fmt 0%
[11] E="Proportion of malaria mortality occurring during the SMC season" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=-0.1, H=0.1, I=-0.1, K=0.1, L=-0.1, N=0.1, AA=-0.2, AC=0.2, AD=-0.1, AF=0.1, AG=-0.1, AI=0.1, AJ=-0.1, AL=0.1, AM=-0.1, AO=0.1, AP=-0.1, AR=0.1, AS=-0.1, AU=0.1, AV=-0.1, AX=0.1, AY=-0.1, BA=0.1, BB=-0.1, BD=0.1, BE=-0.2, BG=0.2, BH=-0.1, BJ=0.1, BK=-0.2, BM=0.2  fmt 0%
[12] E="Effect of SMC on under-five deaths related to malaria" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=-0.1, H=0.1, I=-0.1, K=0.1, L=-0.1, N=0.1, AA=-0.3, AC=0.3, AD=-0.1, AF=0.1, AG=-0.1, AI=0.1, AJ=-0.1, AL=0.1, AM=-0.1, AO=0.1, AP=-0.1, AR=0.1, AS=-0.1, AU=0.1, AV=-0.1, AX=0.1, AY=-0.1, BA=0.1, BB=-0.1, BD=0.1, BE=-0.2, BG=0.2, BH=-0.1, BJ=0.1, BK=-0.3, BM=0.3  fmt 0%
[14] C="Percentage of program impact coming from different benefits"
[15] E="Adjustment to account for mortalities averted among people age 5 and older" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=-0.6, H=0.6, I=-0.6, K=0.6, L=-0.6, N=0.6, AA=-0.6, AC=0.6, AD=-0.6, AF=0.6, AG=-0.6, AI=0.6, AJ=-0.6, AL=0.6, AM=-0.6, AO=0.6, AP=-0.6, AR=0.6, AS=-0.6, AU=0.6, AV=-0.6, AX=0.6, AY=-0.6, BA=0.6, BB=-0.6, BD=0.6, BE=-0.6, BG=0.6, BH=-0.6, BJ=0.6, BK=-0.6, BM=0.6  fmt 0%
[16] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=-0.45, H=0.45, I=-0.45, K=0.45, L=-0.45, N=0.45, AA=-0.45, AC=0.45, AD=-0.45, AF=0.45, AG=-0.45, AI=0.45, AJ=-0.45, AL=0.45, AM=-0.45, AO=0.45, AP=-0.45, AR=0.45, AS=-0.45, AU=0.45, AV=-0.45, AX=0.45, AY=-0.45, BA=0.45, BB=-0.45, BD=0.45, BE=-0.45, BG=0.45, BH=-0.45, BJ=0.45, BK=-0.45, BM=0.45  fmt 0%
[18] C="Additional adjustments"
[19] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=-0.75, H=0.75, I=-0.55, K=0.55, L=-0.85, N=0.85, AA=-0.6, AC=0.6, AD=-0.35, AF=0.35, AG=-0.35, AI=0.35, AJ=-0.35, AL=0.35, AM=-0.35, AO=0.35, AP=-0.35, AR=0.35, AS=-0.35, AU=0.35, AV=-0.35, AX=0.35, AY=-0.35, BA=0.35, BB=-0.35, BD=0.35, BE=-0.4, BG=0.4, BH=-0.45, BJ=0.45, BK=-0.6, BM=0.6  fmt 0%
[20] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=0.8, H=-0.8, I=0.8, K=-0.8, L=0.8, N=-0.8, AA=0.8, AC=-0.8, AD=0.8, AF=-0.8, AG=0.8, AI=-0.8, AJ=0.8, AL=-0.8, AM=0.8, AO=-0.8, AP=0.8, AR=-0.8, AS=0.8, AU=-0.8, AV=0.8, AX=-0.8, AY=0.8, BA=-0.8, BB=0.8, BD=-0.8, BE=0.8, BG=-0.8, BH=0.8, BJ=-0.8, BK=0.8, BM=-0.8  fmt 0%
[21] E="Adjustment for funging" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=0.5, H=-0.5, I=0.6, K=-0.6, L=0.7, N=-0.7, AA=1, AC=-1, AD=0.75, AF=-0.75, AG=1, AI=-1, AJ=0.75, AL=-0.75, AM=0.75, AO=-0.75, AP=1, AR=-1, AS=0.75, AU=-0.75, AV=0.6, AX=-0.6, AY=0.75, BA=-0.75, BB=0.7, BD=-0.7, BE=0.8, BG=-0.8, BH=0.5, BJ=-0.5, BK=0.8, BM=-0.8  fmt 0%
[23] A="GiveWell's 25th and 75th percentile values for key inputs" [note]
[25] C="Under-five mortality benefits"
[26] E="Cost per person under age five reached" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G26*(1+F9)   <- as written in F26  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: F=5.69956124, I=5.611905238, L=6.869837749, AA=5.192738067, AD=2.796587418, AG=1.849881589, AJ=4.751788206, AM=2.825555895, AP=4.263431358, AS=3.605112301, AV=5.662221993, AY=3.901632787, BB=2.484212647, BE=15.90327202, BH=5.81867092, BK=5.763696611
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E26,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E26,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G26  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: G=6.332845822, J=7.014881547, M=11.44972958, AB=7.418197238, AE=3.995124883, AH=2.642687984, AK=6.788268865, AN=4.036508421, AQ=6.090616225, AT=5.15016043, AW=8.088888562, AZ=5.573761124, BC=3.54887521, BF=21.20436269, BI=7.27333865, BL=8.867225555
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G26*(1+H9)   <- as written in H26  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: H=6.966130404, K=8.417857857, N=16.02962141, AC=9.64365641, AF=5.193662348, AI=3.43549438, AL=8.824749525, AO=5.247460947, AR=7.917801093, AU=6.69520856, AX=10.51555513, BA=7.245889461, BD=4.613537773, BG=26.50545337, BJ=8.72800638, BM=11.9707545
[27] E="Malaria-attributable mortality rate among people under age five" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G27*(1+F10)   <- as written in F27  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.002374163318, I=0.001436620638, L=0.001688843165, AA=0.002337234762, AD=0.002829194413, AG=0.00249301749, AJ=0.001547044624, AM=0.005150021555, AP=0.002551201168, AS=0.002513304654, AV=0.001984877168, AY=0.002502849394, BB=0.00428253866, BE=0.0009327785027, BH=0.001405272802, BK=0.001304906646
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E27,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E27,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G27  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.004748326636, J=0.004788735461, M=0.004222107914, AB=0.004674469524, AE=0.008083412609, AH=0.004986034981, AK=0.003094089249, AN=0.01030004311, AQ=0.005102402336, AT=0.005026609308, AW=0.003969754336, AZ=0.005005698787, BC=0.00856507732, BF=0.003731114011, BI=0.002810545603, BL=0.003262266614
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G27*(1+H10)   <- as written in H27  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.007122489955, K=0.008140850284, N=0.006755372662, AC=0.007011704285, AF=0.01333763081, AI=0.007479052471, AL=0.004641133873, AO=0.01545006467, AR=0.007653603504, AU=0.007539913961, AX=0.005954631504, BA=0.007508548181, BD=0.01284761598, BG=0.006529449519, BJ=0.004215818405, BM=0.005219626582
[28] E="Proportion of malaria mortality occurring during the SMC season" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G28*(1+F11)   <- as written in F28  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.63, I=0.63, L=0.63, AA=0.412, AD=0.63, AG=0.63, AJ=0.63, AM=0.63, AP=0.63, AS=0.63, AV=0.63, AY=0.63, BB=0.63, BE=0.56, BH=0.63, BK=0.496
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E28,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E28,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G28  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.7, J=0.7, M=0.7, AB=0.515, AE=0.7, AH=0.7, AK=0.7, AN=0.7, AQ=0.7, AT=0.7, AW=0.7, AZ=0.7, BC=0.7, BF=0.7, BI=0.7, BL=0.62
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G28*(1+H11)   <- as written in H28  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.77, K=0.77, N=0.77, AC=0.618, AF=0.77, AI=0.77, AL=0.77, AO=0.77, AR=0.77, AU=0.77, AX=0.77, BA=0.77, BD=0.77, BG=0.84, BJ=0.77, BM=0.744
[29] E="Effect of SMC on under-five deaths related to malaria" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G29*(1+F12)   <- as written in F29  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.7143254985, I=0.7143254985, L=0.7143254985, AA=0.4166898741, AD=0.7143254985, AG=0.7143254985, AJ=0.7143254985, AM=0.7143254985, AP=0.7143254985, AS=0.7143254985, AV=0.7143254985, AY=0.7143254985, BB=0.7143254985, BE=0.6349559987, BH=0.7143254985, BK=0.4166898741
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E29,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E29,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G29  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.7936949983, J=0.7936949983, M=0.7936949983, AB=0.5952712487, AE=0.7936949983, AH=0.7936949983, AK=0.7936949983, AN=0.7936949983, AQ=0.7936949983, AT=0.7936949983, AW=0.7936949983, AZ=0.7936949983, BC=0.7936949983, BF=0.7936949983, BI=0.7936949983, BL=0.5952712487
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G29*(1+H12)   <- as written in H29  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.8730644982, K=0.8730644982, N=0.8730644982, AC=0.7738526234, AF=0.8730644982, AI=0.8730644982, AL=0.8730644982, AO=0.8730644982, AR=0.8730644982, AU=0.8730644982, AX=0.8730644982, BA=0.8730644982, BD=0.8730644982, BG=0.952433998, BJ=0.8730644982, BM=0.7738526234
[31] C="Adjustments for other benefits"
[32] E="Adjustment to account for mortalities averted among people age 5 and older" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G32*(1+F15)   <- as written in F32  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.02742844874, I=0.02199672365, L=0.04185406827, AA=0.05936136348, AD=0.0110052855, AG=0.03558698903, AJ=0.04433453254, AM=0.02075009665, AP=0.0644571435, AS=0.0365581803, AV=0.07703610272, AY=0.04118140202, BB=0.01287047174, BE=0.01456582071, BH=0.05731966998, BK=0.01328770444
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E32,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E32,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G32  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.06857112185, J=0.05499180912, M=0.1046351707, AB=0.1484034087, AE=0.02751321375, AH=0.08896747258, AK=0.1108363314, AN=0.05187524163, AQ=0.1611428588, AT=0.09139545074, AW=0.1925902568, AZ=0.1029535051, BC=0.03217617935, BF=0.03641455178, BI=0.143299175, BL=0.03321926111
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G32*(1+H15)   <- as written in H32  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.109713795, K=0.08798689459, N=0.1674162731, AC=0.2374454539, AF=0.044021142, AI=0.1423479561, AL=0.1773381302, AO=0.08300038661, AR=0.257828574, AU=0.1462327212, AX=0.3081444109, BA=0.1647256081, BD=0.05148188696, BG=0.05826328284, BJ=0.2292786799, BM=0.05315081778
[33] E="Adjustment to account for developmental benefits (long-term income increases)" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G33*(1+F16)   <- as written in F33  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.1723080764, I=0.1143807737, L=0.2039324848, AA=0.186430825, AD=0.1287179001, AG=0.1416134174, AJ=0.1772381406, AM=0.1050504105, AP=0.1754993927, AS=0.1516202809, AV=0.2282804955, AY=0.1629219839, BB=0.09139570167, BE=0.1461761387, BH=0.2409120904, BK=0.3255875662
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E33,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E33,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G33  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.3132874116, J=0.2079650431, M=0.3707863359, AB=0.3389651363, AE=0.2340325456, AH=0.2574789408, AK=0.3222511648, AN=0.1910007464, AQ=0.3190898049, AT=0.275673238, AW=0.4150554464, AZ=0.2962217889, BC=0.166174003, BF=0.2657747977, BI=0.4380219825, BL=0.5919773931
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G33*(1+H16)   <- as written in H33  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.4542667468, K=0.3015493125, N=0.5376401871, AC=0.4914994477, AF=0.3393471911, AI=0.3733444641, AL=0.4672641889, AO=0.2769510823, AR=0.4626802171, AU=0.399726195, AX=0.6018303972, BA=0.4295215939, BD=0.2409523044, BG=0.3853734567, BJ=0.6351318747, BM=0.8583672201
[35] C="Additional adjustments"
[36] E="Adjustment for additional program benefits and downsides" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G36*(1+F19)   <- as written in F36  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.04775, I=0.10845, L=0.02115, AA=0.0724, AD=0.22165, AG=0.22165, AJ=0.22165, AM=0.22165, AP=0.22165, AS=0.22165, AV=0.22165, AY=0.22165, BB=0.22165, BE=0.2046, BH=0.16005, BK=0.0724
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E36,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E36,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G36  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.191, J=0.241, M=0.141, AB=0.181, AE=0.341, AH=0.341, AK=0.341, AN=0.341, AQ=0.341, AT=0.341, AW=0.341, AZ=0.341, BC=0.341, BF=0.341, BI=0.291, BL=0.181
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G36*(1+H19)   <- as written in H36  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.33425, K=0.37355, N=0.26085, AC=0.2896, AF=0.46035, AI=0.46035, AL=0.46035, AO=0.46035, AR=0.46035, AU=0.46035, AX=0.46035, BA=0.46035, BD=0.46035, BG=0.4774, BJ=0.42195, BM=0.2896
[37] E="Adjustment for grantee-level factors" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G37*(1+F20)   <- as written in F37  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.144, I=-0.144, L=-0.144, AA=-0.144, AD=-0.144, AG=-0.144, AJ=-0.144, AM=-0.144, AP=-0.144, AS=-0.144, AV=-0.144, AY=-0.144, BB=-0.144, BE=-0.144, BH=-0.144, BK=-0.144
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E37,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E37,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G37  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.08, J=-0.08, M=-0.08, AB=-0.08, AE=-0.08, AH=-0.08, AK=-0.08, AN=-0.08, AQ=-0.08, AT=-0.08, AW=-0.08, AZ=-0.08, BC=-0.08, BF=-0.08, BI=-0.08, BL=-0.08
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G37*(1+H20)   <- as written in H37  (pattern 3 of 3 in this row)  fmt 0%
        values: H=-0.016, K=-0.016, N=-0.016, AC=-0.016, AF=-0.016, AI=-0.016, AL=-0.016, AO=-0.016, AR=-0.016, AU=-0.016, AX=-0.016, BA=-0.016, BD=-0.016, BG=-0.016, BJ=-0.016, BM=-0.016
[38] E="Adjustment for leverage"
    G  ='Simple CEA'!I36   <- as written in G38  (pattern 1 of 16 in this row)  fmt 0%
        values: G=-0.004005444451
    J  ='Simple CEA'!J36   <- as written in J38  (pattern 2 of 16 in this row)  fmt 0%
        values: J=-0.005978161521
    M  ='Simple CEA'!K36   <- as written in M38  (pattern 3 of 16 in this row)  fmt 0%
        values: M=-0.008251293564
    AB  ='Simple CEA'!P36   <- as written in AB38  (pattern 4 of 16 in this row)  fmt 0%
        values: AB=-0.01033457603
    AE  ='Simple CEA'!Q36   <- as written in AE38  (pattern 5 of 16 in this row)  fmt 0%
        values: AE=-0.002334426295
    AH  ='Simple CEA'!R36   <- as written in AH38  (pattern 6 of 16 in this row)  fmt 0%
        values: AH=-0.002607870542
    AK  ='Simple CEA'!S36   <- as written in AK38  (pattern 7 of 16 in this row)  fmt 0%
        values: AK=-0.01006406082
    AN  ='Simple CEA'!T36   <- as written in AN38  (pattern 8 of 16 in this row)  fmt 0%
        values: AN=-0.001873480249
    AQ  ='Simple CEA'!U36   <- as written in AQ38  (pattern 9 of 16 in this row)  fmt 0%
        values: AQ=-0.005250946615
    AT  ='Simple CEA'!V36   <- as written in AT38  (pattern 10 of 16 in this row)  fmt 0%
        values: AT=-0.00440740143
    AW  ='Simple CEA'!W36   <- as written in AW38  (pattern 11 of 16 in this row)  fmt 0%
        values: AW=-0.007231344834
    AZ  ='Simple CEA'!X36   <- as written in AZ38  (pattern 12 of 16 in this row)  fmt 0%
        values: AZ=-0.004664506279
    BC  ='Simple CEA'!Y36   <- as written in BC38  (pattern 13 of 16 in this row)  fmt 0%
        values: BC=-0.002061582971
    BF  ='Simple CEA'!Z36   <- as written in BF38  (pattern 14 of 16 in this row)  fmt 0%
        values: BF=-0.02198909007
    BI  ='Simple CEA'!AA36   <- as written in BI38  (pattern 15 of 16 in this row)  fmt 0%
        values: BI=-0.00428173624
    BL  ='Simple CEA'!AB36   <- as written in BL38  (pattern 16 of 16 in this row)  fmt 0%
        values: BL=-0.01284532724
    H:I,K:L,N:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK  EMPTY (no value, no formula)
[39] E="Adjustment for funging" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G39*(1+F21)   <- as written in F39  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.5945636062, I=-0.3645288229, L=-0.402790167, AA=-0.4120692241, AD=-0.3235778019, AG=-0.185007148, AJ=-0.1243733103, AM=-0.3287950176, AP=-0.1698118966, AS=-0.3001148359, AV=-0.2451675778, AY=-0.2972047952, BB=-0.3173326637, BE=-0.04346263746, BH=-0.6662519475, BK=-0.3261102349
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E39,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E39,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G39  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.3963757375, J=-0.2278305143, M=-0.2369353924, AB=-0.206034612, AE=-0.1849016011, AH=-0.09250357399, AK=-0.07107046302, AN=-0.1878828672, AQ=-0.0849059483, AT=-0.1714941919, AW=-0.1532297361, AZ=-0.1698313115, BC=-0.1866662728, BF=-0.0241459097, BI=-0.444167965, BL=-0.1811723527
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G39*(1+H21)   <- as written in H39  (pattern 3 of 3 in this row)  fmt 0%
        values: H=-0.1981878687, K=-0.09113220573, N=-0.07108061771, AC=0, AF=-0.04622540026, AI=0, AL=-0.01776761575, AO=-0.0469707168, AR=0, AU=-0.04287354798, AX=-0.06129189445, BA=-0.04245782788, BD=-0.05599988183, BG=-0.00482918194, BJ=-0.2220839825, BM=-0.03623447055
```
