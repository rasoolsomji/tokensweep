# Confidence intervals

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="Malaria Consortium"
[2] F="Burkina Faso" | I="Chad" | L="Côte d'Ivoire" | O="DRC" [note] | R="DRC" [note] | U="DRC" [note] | X="DRC" [note] | AA="Mozambique" | AD="Nigeria" | AG="Nigeria" | AJ="Nigeria" | AM="Nigeria" | AP="Nigeria" | AS="Nigeria" | AV="Nigeria" | AY="Nigeria" | BB="Nigeria" | BE="South Sudan" | BH="Togo" | BK="Uganda"
[3] A="Simple CEA" | O="Haut-Katanga" | R="Haut-Lomami" | U="Lualaba" | X="Tanganyika" | AA="Nampula" | AD="Bauchi" | AG="Borno" | AJ="FCT (Abuja)" | AM="Kebbi" | AP="Kogi" | AS="Nasarawa" | AV="Oyo" | AY="Plateau" | BB="Sokoto" | BE="Northern Bahr El Ghazal" | BK="Karamoja"
[4] F="25th" | G="Best guess" | H="75th" | I="25th" | J="Best guess" | K="75th" | L="25th" | M="Best guess" | N="75th" | O="25th" | P="Best guess" | Q="75th" | R="25th" | S="Best guess" | T="75th" | U="25th" | V="Best guess" | W="75th" | X="25th" | Y="Best guess" | Z="75th" | AA="25th" | AB="Best guess" | AC="75th" | AD="25th" | AE="Best guess" | AF="75th" | AG="25th" | AH="Best guess" | AI="75th" | AJ="25th" | AK="Best guess" | AL="75th" | AM="25th" | AN="Best guess" | AO="75th" | AP="25th" | AQ="Best guess" | AR="75th" | AS="25th" | AT="Best guess" | AU="75th" | AV="25th" | AW="Best guess" | AX="75th" | AY="25th" | AZ="Best guess" | BA="75th" | BB="25th" | BC="Best guess" | BD="75th" | BE="25th" | BF="Best guess" | BG="75th" | BH="25th" | BI="Best guess" | BJ="75th" | BK="25th" | BL="Best guess" | BM="75th"
[5] A="Final cost-effectiveness estimate (pulled from "Main calcs" sheet)"
    F  ='Main CEA'!I193   <- as written in F5  (pattern 1 of 20 in this row)  fmt #,##0.0
        values: F=18.58283217
    I  ='Main CEA'!J193   <- as written in I5  (pattern 2 of 20 in this row)  fmt #,##0.0
        values: I=13.0441385
    L  ='Main CEA'!K193   <- as written in L5  (pattern 3 of 20 in this row)  fmt #,##0.0
        values: L=7.920555242
    O  ='Main CEA'!L193   <- as written in O5  (pattern 4 of 20 in this row)  fmt #,##0.0
        values: O=8.210814627
    R  ='Main CEA'!M193   <- as written in R5  (pattern 5 of 20 in this row)  fmt #,##0.0
        values: R=9.613321522
    U  ='Main CEA'!N193   <- as written in U5  (pattern 6 of 20 in this row)  fmt #,##0.0
        values: U=11.31594619
    X  ='Main CEA'!O193   <- as written in X5  (pattern 7 of 20 in this row)  fmt #,##0.0
        values: X=12.65687767
    AA  ='Main CEA'!P193   <- as written in AA5  (pattern 8 of 20 in this row)  fmt #,##0.0
        values: AA=8.224345383
    AD  ='Main CEA'!Q193   <- as written in AD5  (pattern 9 of 20 in this row)  fmt #,##0.0
        values: AD=42.13082475
    AG  ='Main CEA'!R193   <- as written in AG5  (pattern 10 of 20 in this row)  fmt #,##0.0
        values: AG=40.41083897
    AJ  ='Main CEA'!S193   <- as written in AJ5  (pattern 11 of 20 in this row)  fmt #,##0.0
        values: AJ=12.65488137
    AM  ='Main CEA'!T193   <- as written in AM5  (pattern 12 of 20 in this row)  fmt #,##0.0
        values: AM=38.14047605
    AP  ='Main CEA'!U193   <- as written in AP5  (pattern 13 of 20 in this row)  fmt #,##0.0
        values: AP=22.38498696
    AS  ='Main CEA'!V193   <- as written in AS5  (pattern 14 of 20 in this row)  fmt #,##0.0
        values: AS=19.20755083
    AV  ='Main CEA'!W193   <- as written in AV5  (pattern 15 of 20 in this row)  fmt #,##0.0
        values: AV=15.86267302
    AY  ='Main CEA'!X193   <- as written in AY5  (pattern 16 of 20 in this row)  fmt #,##0.0
        values: AY=19.0144513
    BB  ='Main CEA'!Y193   <- as written in BB5  (pattern 17 of 20 in this row)  fmt #,##0.0
        values: BB=40.93606162
    BE  ='Main CEA'!Z193   <- as written in BE5  (pattern 18 of 20 in this row)  fmt #,##0.0
        values: BE=6.648375632
    BH  ='Main CEA'!AA193   <- as written in BH5  (pattern 19 of 20 in this row)  fmt #,##0.0
        values: BH=8.013238575
    BK  ='Main CEA'!AB193   <- as written in BK5  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: BK=7.568481094
    G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z,AB:AC,AE:AF,AH:AI,AK:AL,AN:AO,AQ:AR,AT:AU,AW:AX,AZ:BA,BC:BD,BF:BG,BI:BJ  EMPTY (no value, no formula)
[6] A="Uncertainty level about each input"
[8] C="Under-five mortality benefits"
[9] E="Cost per person under age five reached" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=-0.1, H=0.1, I=-0.2, K=0.2, L=-0.4, N=0.4, AA=-0.2, AC=0.2, AD=-0.3, AF=0.3, AG=-0.3, AI=0.3, AJ=-0.3, AL=0.3, AM=-0.3, AO=0.3, AP=-0.3, AR=0.3, AS=-0.3, AU=0.3, AV=-0.3, AX=0.3, AY=-0.3, BA=0.3, BB=-0.3, BD=0.3, BE=-0.25, BG=0.25, BH=-0.2, BJ=0.2, BK=-0.3, BM=0.3  fmt 0%
[10] E="Malaria-attributable mortality rate among people under five" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=-0.5, H=0.5, I=-0.7, K=0.7, L=-0.5, N=0.5, AA=-0.5, AC=0.5, AD=-0.65, AF=0.65, AG=-0.5, AI=0.5, AJ=-0.5, AL=0.5, AM=-0.5, AO=0.5, AP=-0.5, AR=0.5, AS=-0.5, AU=0.5, AV=-0.5, AX=0.5, AY=-0.5, BA=0.5, BB=-0.5, BD=0.5, BE=-0.65, BG=0.65, BH=-0.5, BJ=0.5, BK=-0.6, BM=0.6  fmt 0%
[11] E="Proportion of malaria mortality occurring during the SMC season" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=-0.1, H=0.1, I=-0.1, K=0.1, L=-0.1, N=0.1, AA=-0.2, AC=0.2, AD=-0.1, AF=0.1, AG=-0.1, AI=0.1, AJ=-0.1, AL=0.1, AM=-0.1, AO=0.1, AP=-0.1, AR=0.1, AS=-0.1, AU=0.1, AV=-0.1, AX=0.1, AY=-0.1, BA=0.1, BB=-0.1, BD=0.1, BE=-0.2, BG=0.2, BH=-0.1, BJ=0.1, BK=-0.2, BM=0.2  fmt 0%
[12] E="Effect of SMC on under-five deaths related to malaria" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=-0.1, H=0.1, I=-0.1, K=0.1, L=-0.1, N=0.1, AA=-0.2, AC=0.2, AD=-0.1, AF=0.1, AG=-0.1, AI=0.1, AJ=-0.1, AL=0.1, AM=-0.1, AO=0.1, AP=-0.1, AR=0.1, AS=-0.1, AU=0.1, AV=-0.1, AX=0.1, AY=-0.1, BA=0.1, BB=-0.1, BD=0.1, BE=-0.2, BG=0.2, BH=-0.1, BJ=0.1, BK=-0.2, BM=0.2  fmt 0%
[14] C="Percentage of program impact coming from different benefits"
[15] E="Adjustment to account for mortalities averted among people age 5 and older" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=-0.6, H=0.6, I=-0.6, K=0.6, L=-0.6, N=0.6, AA=-0.6, AC=0.6, AD=-0.6, AF=0.6, AG=-0.6, AI=0.6, AJ=-0.6, AL=0.6, AM=-0.6, AO=0.6, AP=-0.6, AR=0.6, AS=-0.6, AU=0.6, AV=-0.6, AX=0.6, AY=-0.6, BA=0.6, BB=-0.6, BD=0.6, BE=-0.6, BG=0.6, BH=-0.6, BJ=0.6, BK=-0.6, BM=0.6  fmt 0%
[16] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=-0.45, H=0.45, I=-0.45, K=0.45, L=-0.45, N=0.45, AA=-0.45, AC=0.45, AD=-0.45, AF=0.45, AG=-0.45, AI=0.45, AJ=-0.45, AL=0.45, AM=-0.45, AO=0.45, AP=-0.45, AR=0.45, AS=-0.45, AU=0.45, AV=-0.45, AX=0.45, AY=-0.45, BA=0.45, BB=-0.45, BD=0.45, BE=-0.45, BG=0.45, BH=-0.45, BJ=0.45, BK=-0.45, BM=0.45  fmt 0%
[18] C="Additional adjustments"
[19] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=-0.75, H=0.75, I=-0.55, K=0.55, L=-0.85, N=0.85, AA=-0.5, AC=0.5, AD=-0.35, AF=0.35, AG=-0.35, AI=0.35, AJ=-0.35, AL=0.35, AM=-0.35, AO=0.35, AP=-0.35, AR=0.35, AS=-0.35, AU=0.35, AV=-0.35, AX=0.35, AY=-0.35, BA=0.35, BB=-0.35, BD=0.35, BE=-0.4, BG=0.4, BH=-0.45, BJ=0.45, BK=-0.45, BM=0.45  fmt 0%
[20] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=0.8, H=-0.8, I=0.8, K=-0.8, L=0.8, N=-0.8, AA=0.8, AC=-0.8, AD=0.8, AF=-0.8, AG=0.8, AI=-0.8, AJ=0.8, AL=-0.8, AM=0.8, AO=-0.8, AP=0.8, AR=-0.8, AS=0.8, AU=-0.8, AV=0.8, AX=-0.8, AY=0.8, BA=-0.8, BB=0.8, BD=-0.8, BE=0.8, BG=-0.8, BH=0.8, BJ=-0.8, BK=0.8, BM=-0.8  fmt 0%
[21] E="Adjustment for funging" | G="-" | J="-" | M="-" | O:Z="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  entered values: F=0.5, H=-0.5, I=0.6, K=-0.6, L=0.7, N=-0.7, AA=0.85, AC=-0.85, AD=0.75, AF=-0.75, AG=1, AI=-1, AJ=0.75, AL=-0.75, AM=0.75, AO=-0.75, AP=1, AR=-1, AS=0.75, AU=-0.75, AV=0.6, AX=-0.6, AY=0.75, BA=-0.75, BB=0.7, BD=-0.7, BE=0.8, BG=-0.8, BH=0.5, BJ=-0.5, BK=0.8, BM=-0.8  fmt 0%
[23] A="GiveWell's 25th and 75th percentile values for key inputs" [note]
[25] C="Under-five mortality benefits"
[26] E="Cost per person under age five reached" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G26*(1+F9)   <- as written in F26  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: F=5.69956124, I=5.611905238, L=6.869837749, AA=8.5442581, AD=2.796587418, AG=1.849881589, AJ=4.751788206, AM=2.825555895, AP=4.263431358, AS=3.605112301, AV=5.662221993, AY=3.901632787, BB=2.484212647, BE=15.90327202, BH=5.81867092, BK=7.010300156
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E26,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E26,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G26  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: G=6.332845822, J=7.014881547, M=11.44972958, AB=10.68032262, AE=3.995124883, AH=2.642687984, AK=6.788268865, AN=4.036508421, AQ=6.090616225, AT=5.15016043, AW=8.088888562, AZ=5.573761124, BC=3.54887521, BF=21.20436269, BI=7.27333865, BL=10.01471451
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G26*(1+H9)   <- as written in H26  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: H=6.966130404, K=8.417857857, N=16.02962141, AC=12.81638715, AF=5.193662348, AI=3.43549438, AL=8.824749525, AO=5.247460947, AR=7.917801093, AU=6.69520856, AX=10.51555513, BA=7.245889461, BD=4.613537773, BG=26.50545337, BJ=8.72800638, BM=13.01912886
[27] E="Malaria-attributable mortality rate among people under age five" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G27*(1+F10)   <- as written in F27  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.003590990026, I=0.001227850758, L=0.001910682734, AA=0.002410481435, AD=0.002299189313, AG=0.001634648305, AJ=0.001267220824, AM=0.002788723096, AP=0.001895234647, AS=0.001595344981, AV=0.001868159305, AY=0.001683375817, BB=0.00292120628, BE=0.001633714319, BH=0.001405272802, BK=0.001672934824
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E27,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E27,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G27  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.007181980053, J=0.004092835859, M=0.003821365468, AB=0.004820962871, AE=0.006569112323, AH=0.00326929661, AK=0.002534441648, AN=0.005577446192, AQ=0.003790469295, AT=0.003190689963, AW=0.003736318611, AZ=0.003366751635, BC=0.005842412559, BF=0.004667755198, BI=0.002810545603, BL=0.00418233706
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G27*(1+H10)   <- as written in H27  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.01077297008, K=0.00695782096, N=0.005732048201, AC=0.007231444306, AF=0.01083903533, AI=0.004903944915, AL=0.003801662472, AO=0.008366169288, AR=0.005685703942, AU=0.004786034944, AX=0.005604477916, BA=0.005050127452, BD=0.008763618839, BG=0.007701796077, BJ=0.004215818405, BM=0.006691739295
[28] E="Proportion of malaria mortality occurring during the SMC season" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G28*(1+F11)   <- as written in F28  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.63, I=0.63, L=0.63, AA=0.412, AD=0.63, AG=0.63, AJ=0.63, AM=0.63, AP=0.63, AS=0.63, AV=0.63, AY=0.63, BB=0.63, BE=0.56, BH=0.63, BK=0.496
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E28,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E28,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G28  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.7, J=0.7, M=0.7, AB=0.515, AE=0.7, AH=0.7, AK=0.7, AN=0.7, AQ=0.7, AT=0.7, AW=0.7, AZ=0.7, BC=0.7, BF=0.7, BI=0.7, BL=0.62
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G28*(1+H11)   <- as written in H28  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.77, K=0.77, N=0.77, AC=0.618, AF=0.77, AI=0.77, AL=0.77, AO=0.77, AR=0.77, AU=0.77, AX=0.77, BA=0.77, BD=0.77, BG=0.84, BJ=0.77, BM=0.744
[29] E="Effect of SMC on under-five deaths related to malaria" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G29*(1+F12)   <- as written in F29  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.7143254985, I=0.7143254985, L=0.7143254985, AA=0.5107657168, AD=0.7143254985, AG=0.7143254985, AJ=0.7143254985, AM=0.7143254985, AP=0.7143254985, AS=0.7143254985, AV=0.7143254985, AY=0.7143254985, BB=0.7143254985, BE=0.6349559987, BH=0.7143254985, BK=0.5107657168
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E29,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E29,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G29  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.7936949983, J=0.7936949983, M=0.7936949983, AB=0.638457146, AE=0.7936949983, AH=0.7936949983, AK=0.7936949983, AN=0.7936949983, AQ=0.7936949983, AT=0.7936949983, AW=0.7936949983, AZ=0.7936949983, BC=0.7936949983, BF=0.7936949983, BI=0.7936949983, BL=0.638457146
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G29*(1+H12)   <- as written in H29  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.8730644982, K=0.8730644982, N=0.8730644982, AC=0.7661485752, AF=0.8730644982, AI=0.8730644982, AL=0.8730644982, AO=0.8730644982, AR=0.8730644982, AU=0.8730644982, AX=0.8730644982, BA=0.8730644982, BD=0.8730644982, BG=0.952433998, BJ=0.8730644982, BM=0.7661485752
[31] C="Adjustments for other benefits"
[32] E="Adjustment to account for mortalities averted among people age 5 and older" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G32*(1+F15)   <- as written in F32  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.02742859849, I=0.02206820972, L=0.04185406827, AA=0.05936136348, AD=0.0110052855, AG=0.03558698903, AJ=0.04433453254, AM=0.02075009665, AP=0.0644571435, AS=0.0365581803, AV=0.07703610272, AY=0.04118140202, BB=0.01287047174, BE=0.01440137644, BH=0.05731966998, BK=0.01330157072
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E32,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E32,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G32  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.06857149621, J=0.0551705243, M=0.1046351707, AB=0.1484034087, AE=0.02751321375, AH=0.08896747258, AK=0.1108363314, AN=0.05187524163, AQ=0.1611428588, AT=0.09139545074, AW=0.1925902568, AZ=0.1029535051, BC=0.03217617935, BF=0.03600344111, BI=0.143299175, BL=0.03325392679
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G32*(1+H15)   <- as written in H32  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1097143939, K=0.08827283888, N=0.1674162731, AC=0.2374454539, AF=0.044021142, AI=0.1423479561, AL=0.1773381302, AO=0.08300038661, AR=0.257828574, AU=0.1462327212, AX=0.3081444109, BA=0.1647256081, BD=0.05148188696, BG=0.05760550577, BJ=0.2292786799, BM=0.05320628287
[33] E="Adjustment to account for developmental benefits (long-term income increases)" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G33*(1+F16)   <- as written in F33  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.1543744047, I=0.1338061224, L=0.2094402915, AA=0.1854084717, AD=0.1583897253, AG=0.2159759536, AJ=0.2163753211, AM=0.1939998558, AP=0.2362421225, AS=0.2388624166, AV=0.2425428828, AY=0.2422330085, BB=0.1339876709, BE=0.1760686335, BH=0.2409120904, BK=0.2168688977
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E33,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E33,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G33  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.2806807359, J=0.2432838589, M=0.38080053, AB=0.3371063121, AE=0.2879813188, AH=0.392683552, AK=0.3934096747, AN=0.3527270106, AQ=0.4295311317, AT=0.4342953029, AW=0.4409870596, AZ=0.4404236518, BC=0.2436139472, BF=0.3201247882, BI=0.4380219825, BL=0.3943070868
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G33*(1+H16)   <- as written in H33  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.406987067, K=0.3527615954, N=0.5521607685, AC=0.4888041526, AF=0.4175729122, AI=0.5693911504, AL=0.5704440284, AO=0.5114541653, AR=0.622820141, AU=0.6297281892, AX=0.6394312364, BA=0.6386142951, BD=0.3532402234, BG=0.4641809429, BJ=0.6351318747, BM=0.5717452758
[35] C="Additional adjustments"
[36] E="Adjustment for additional program benefits and downsides" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G36*(1+F19)   <- as written in F36  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.04775, I=0.10845, L=0.02115, AA=0.1405, AD=0.22165, AG=0.22165, AJ=0.22165, AM=0.22165, AP=0.22165, AS=0.22165, AV=0.22165, AY=0.22165, BB=0.22165, BE=0.2046, BH=0.16005, BK=0.15455
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E36,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E36,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G36  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.191, J=0.241, M=0.141, AB=0.281, AE=0.341, AH=0.341, AK=0.341, AN=0.341, AQ=0.341, AT=0.341, AW=0.341, AZ=0.341, BC=0.341, BF=0.341, BI=0.291, BL=0.281
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G36*(1+H19)   <- as written in H36  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.33425, K=0.37355, N=0.26085, AC=0.4215, AF=0.46035, AI=0.46035, AL=0.46035, AO=0.46035, AR=0.46035, AU=0.46035, AX=0.46035, BA=0.46035, BD=0.46035, BG=0.4774, BJ=0.42195, BM=0.40745
[37] E="Adjustment for grantee-level factors" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G37*(1+F20)   <- as written in F37  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.144, I=-0.144, L=-0.144, AA=-0.144, AD=-0.144, AG=-0.144, AJ=-0.144, AM=-0.144, AP=-0.144, AS=-0.144, AV=-0.144, AY=-0.144, BB=-0.144, BE=-0.144, BH=-0.144, BK=-0.144
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E37,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E37,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G37  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.08, J=-0.08, M=-0.08, AB=-0.08, AE=-0.08, AH=-0.08, AK=-0.08, AN=-0.08, AQ=-0.08, AT=-0.08, AW=-0.08, AZ=-0.08, BC=-0.08, BF=-0.08, BI=-0.08, BL=-0.08
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G37*(1+H20)   <- as written in H37  (pattern 3 of 3 in this row)  fmt 0%
        values: H=-0.016, K=-0.016, N=-0.016, AC=-0.016, AF=-0.016, AI=-0.016, AL=-0.016, AO=-0.016, AR=-0.016, AU=-0.016, AX=-0.016, BA=-0.016, BD=-0.016, BG=-0.016, BJ=-0.016, BM=-0.016
[38] E="Adjustment for funging" | O:Z="-"
    F,I,L,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE,BH,BK  =G38*(1+F21)   <- as written in F38  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.6446176556, I=-0.348755649, L=-0.3759407588, AA=-0.1871211148, AD=-0.3188488521, AG=-0.179354114, AJ=-0.1163503792, AM=-0.3155218908, AP=-0.1625028472, AS=-0.280102314, AV=-0.2419230378, AY=-0.2793621966, BB=-0.3088385738, BE=-0.09630630617, BH=-0.6662519475, BK=-0.3794555959
    G,J,M,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC,BF,BI,BL  =IF(F$3="",INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E38,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$AB$2,0)),INDEX('Simple CEA'!$H$7:$AB$39,MATCH($E38,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$AB$3,0)))   <- as written in G38  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.4297451037, J=-0.2179722806, M=-0.2211416228, AB=-0.1011465485, AE=-0.1821993441, AH=-0.08967705699, AK=-0.06648593099, AN=-0.1802982233, AQ=-0.08125142359, AT=-0.1600584651, AW=-0.1512018986, AZ=-0.1596355409, BC=-0.1816697493, BF=-0.05350350343, BI=-0.444167965, BL=-0.2108086644
    H,K,N,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG,BJ,BM  =G38*(1+H21)   <- as written in H38  (pattern 3 of 3 in this row)  fmt 0%
        values: H=-0.2148725519, K=-0.08718891225, N=-0.06634248684, AC=-0.01517198228, AF=-0.04554983602, AI=0, AL=-0.01662148275, AO=-0.04507455583, AR=0, AU=-0.04001461628, AX=-0.06048075944, BA=-0.03990888523, BD=-0.05450092479, BG=-0.01070070069, BJ=-0.2220839825, BM=-0.04216173288
[40] A="Cost-effectiveness ranges from sensitivity analysis" [note]
[42] C="Under-five mortality benefits"
[43] E="Cost per person under age five reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  ='Simple CEA'!I118   <- as written in F43  (pattern 1 of 40 in this row)  fmt #,##0.0
        values: F=20.6475913
    H  ='Simple CEA'!I135   <- as written in H43  (pattern 2 of 40 in this row)  fmt #,##0.0
        values: H=16.89348379
    I  ='Simple CEA'!J118   <- as written in I43  (pattern 3 of 40 in this row)  fmt #,##0.0
        values: I=16.30517313
    K  ='Simple CEA'!J135   <- as written in K43  (pattern 4 of 40 in this row)  fmt #,##0.0
        values: K=10.87011542
    L  ='Simple CEA'!K118   <- as written in L43  (pattern 5 of 40 in this row)  fmt #,##0.0
        values: L=13.2009254
    N  ='Simple CEA'!K135   <- as written in N43  (pattern 6 of 40 in this row)  fmt #,##0.0
        values: N=5.657539459
    O  ='Simple CEA'!L118   <- as written in O43  (pattern 7 of 40 in this row)  fmt #,##0.0
        values: O=-
    Q  ='Simple CEA'!L135   <- as written in Q43  (pattern 8 of 40 in this row)  fmt #,##0.0
        values: Q=-
    R  ='Simple CEA'!M118   <- as written in R43  (pattern 9 of 40 in this row)  fmt #,##0.0
        values: R=-
    T  ='Simple CEA'!M135   <- as written in T43  (pattern 10 of 40 in this row)  fmt #,##0.0
        values: T=-
    U  ='Simple CEA'!N118   <- as written in U43  (pattern 11 of 40 in this row)  fmt #,##0.0
        values: U=-
    W  ='Simple CEA'!N135   <- as written in W43  (pattern 12 of 40 in this row)  fmt #,##0.0
        values: W=-
    X  ='Simple CEA'!O118   <- as written in X43  (pattern 13 of 40 in this row)  fmt #,##0.0
        values: X=-
    Z  ='Simple CEA'!O135   <- as written in Z43  (pattern 14 of 40 in this row)  fmt #,##0.0
        values: Z=-
    AA  ='Simple CEA'!P118   <- as written in AA43  (pattern 15 of 40 in this row)  fmt #,##0.0
        values: AA=10.28043173
    AC  ='Simple CEA'!P135   <- as written in AC43  (pattern 16 of 40 in this row)  fmt #,##0.0
        values: AC=6.853621153
    AD  ='Simple CEA'!Q118   <- as written in AD43  (pattern 17 of 40 in this row)  fmt #,##0.0
        values: AD=60.1868925
    AF  ='Simple CEA'!Q135   <- as written in AF43  (pattern 18 of 40 in this row)  fmt #,##0.0
        values: AF=32.40832673
    AG  ='Simple CEA'!R118   <- as written in AG43  (pattern 19 of 40 in this row)  fmt #,##0.0
        values: AG=57.72976996
    AI  ='Simple CEA'!R135   <- as written in AI43  (pattern 20 of 40 in this row)  fmt #,##0.0
        values: AI=31.08526075
    AJ  ='Simple CEA'!S118   <- as written in AJ43  (pattern 21 of 40 in this row)  fmt #,##0.0
        values: AJ=18.07840196
    AL  ='Simple CEA'!S135   <- as written in AL43  (pattern 22 of 40 in this row)  fmt #,##0.0
        values: AL=9.734524134
    AM  ='Simple CEA'!T118   <- as written in AM43  (pattern 23 of 40 in this row)  fmt #,##0.0
        values: AM=54.48639435
    AO  ='Simple CEA'!T135   <- as written in AO43  (pattern 24 of 40 in this row)  fmt #,##0.0
        values: AO=29.33882773
    AP  ='Simple CEA'!U118   <- as written in AP43  (pattern 25 of 40 in this row)  fmt #,##0.0
        values: AP=31.9785528
    AR  ='Simple CEA'!U135   <- as written in AR43  (pattern 26 of 40 in this row)  fmt #,##0.0
        values: AR=17.21922074
    AS  ='Simple CEA'!V118   <- as written in AS43  (pattern 27 of 40 in this row)  fmt #,##0.0
        values: AS=27.43935832
    AU  ='Simple CEA'!V135   <- as written in AU43  (pattern 28 of 40 in this row)  fmt #,##0.0
        values: AU=14.7750391
    AV  ='Simple CEA'!W118   <- as written in AV43  (pattern 29 of 40 in this row)  fmt #,##0.0
        values: AV=22.66096146
    AX  ='Simple CEA'!W135   <- as written in AX43  (pattern 30 of 40 in this row)  fmt #,##0.0
        values: AX=12.20205617
    AY  ='Simple CEA'!X118   <- as written in AY43  (pattern 31 of 40 in this row)  fmt #,##0.0
        values: AY=27.16350185
    BA  ='Simple CEA'!X135   <- as written in BA43  (pattern 32 of 40 in this row)  fmt #,##0.0
        values: BA=14.626501
    BB  ='Simple CEA'!Y118   <- as written in BB43  (pattern 33 of 40 in this row)  fmt #,##0.0
        values: BB=58.48008802
    BD  ='Simple CEA'!Y135   <- as written in BD43  (pattern 34 of 40 in this row)  fmt #,##0.0
        values: BD=31.48927817
    BE  ='Simple CEA'!Z118   <- as written in BE43  (pattern 35 of 40 in this row)  fmt #,##0.0
        values: BE=8.864500842
    BG  ='Simple CEA'!Z135   <- as written in BG43  (pattern 36 of 40 in this row)  fmt #,##0.0
        values: BG=5.318700505
    BH  ='Simple CEA'!AA118   <- as written in BH43  (pattern 37 of 40 in this row)  fmt #,##0.0
        values: BH=10.01654822
    BJ  ='Simple CEA'!AA135   <- as written in BJ43  (pattern 38 of 40 in this row)  fmt #,##0.0
        values: BJ=6.677698812
    BK  ='Simple CEA'!AB118   <- as written in BK43  (pattern 39 of 40 in this row)  fmt #,##0.0
        values: BK=10.81211585
    BM  ='Simple CEA'!AB135   <- as written in BM43  (pattern 40 of 40 in this row)  fmt #,##0.0
        values: BM=5.821908534
[44] E="Malaria-attributable mortality rate among people under five" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  ='Simple CEA'!I119   <- as written in F44  (pattern 1 of 40 in this row)  fmt #,##0.0
        values: F=9.291416083
    H  ='Simple CEA'!I136   <- as written in H44  (pattern 2 of 40 in this row)  fmt #,##0.0
        values: H=27.87424825
    I  ='Simple CEA'!J119   <- as written in I44  (pattern 3 of 40 in this row)  fmt #,##0.0
        values: I=3.913241551
    K  ='Simple CEA'!J136   <- as written in K44  (pattern 4 of 40 in this row)  fmt #,##0.0
        values: K=22.17503546
    L  ='Simple CEA'!K119   <- as written in L44  (pattern 5 of 40 in this row)  fmt #,##0.0
        values: L=3.960277621
    N  ='Simple CEA'!K136   <- as written in N44  (pattern 6 of 40 in this row)  fmt #,##0.0
        values: N=11.88083286
    O  ='Simple CEA'!L119   <- as written in O44  (pattern 7 of 40 in this row)  fmt #,##0.0
        values: O=-
    Q  ='Simple CEA'!L136   <- as written in Q44  (pattern 8 of 40 in this row)  fmt #,##0.0
        values: Q=-
    R  ='Simple CEA'!M119   <- as written in R44  (pattern 9 of 40 in this row)  fmt #,##0.0
        values: R=-
    T  ='Simple CEA'!M136   <- as written in T44  (pattern 10 of 40 in this row)  fmt #,##0.0
        values: T=-
    U  ='Simple CEA'!N119   <- as written in U44  (pattern 11 of 40 in this row)  fmt #,##0.0
        values: U=-
    W  ='Simple CEA'!N136   <- as written in W44  (pattern 12 of 40 in this row)  fmt #,##0.0
        values: W=-
    X  ='Simple CEA'!O119   <- as written in X44  (pattern 13 of 40 in this row)  fmt #,##0.0
        values: X=-
    Z  ='Simple CEA'!O136   <- as written in Z44  (pattern 14 of 40 in this row)  fmt #,##0.0
        values: Z=-
    AA  ='Simple CEA'!P119   <- as written in AA44  (pattern 15 of 40 in this row)  fmt #,##0.0
        values: AA=4.112172692
    AC  ='Simple CEA'!P136   <- as written in AC44  (pattern 16 of 40 in this row)  fmt #,##0.0
        values: AC=12.33651807
    AD  ='Simple CEA'!Q119   <- as written in AD44  (pattern 17 of 40 in this row)  fmt #,##0.0
        values: AD=14.74578866
    AF  ='Simple CEA'!Q136   <- as written in AF44  (pattern 18 of 40 in this row)  fmt #,##0.0
        values: AF=69.51586084
    AG  ='Simple CEA'!R119   <- as written in AG44  (pattern 19 of 40 in this row)  fmt #,##0.0
        values: AG=20.20541949
    AI  ='Simple CEA'!R136   <- as written in AI44  (pattern 20 of 40 in this row)  fmt #,##0.0
        values: AI=60.61625846
    AJ  ='Simple CEA'!S119   <- as written in AJ44  (pattern 21 of 40 in this row)  fmt #,##0.0
        values: AJ=6.327440687
    AL  ='Simple CEA'!S136   <- as written in AL44  (pattern 22 of 40 in this row)  fmt #,##0.0
        values: AL=18.98232206
    AM  ='Simple CEA'!T119   <- as written in AM44  (pattern 23 of 40 in this row)  fmt #,##0.0
        values: AM=19.07023802
    AO  ='Simple CEA'!T136   <- as written in AO44  (pattern 24 of 40 in this row)  fmt #,##0.0
        values: AO=57.21071407
    AP  ='Simple CEA'!U119   <- as written in AP44  (pattern 25 of 40 in this row)  fmt #,##0.0
        values: AP=11.19249348
    AR  ='Simple CEA'!U136   <- as written in AR44  (pattern 26 of 40 in this row)  fmt #,##0.0
        values: AR=33.57748044
    AS  ='Simple CEA'!V119   <- as written in AS44  (pattern 27 of 40 in this row)  fmt #,##0.0
        values: AS=9.603775413
    AU  ='Simple CEA'!V136   <- as written in AU44  (pattern 28 of 40 in this row)  fmt #,##0.0
        values: AU=28.81132624
    AV  ='Simple CEA'!W119   <- as written in AV44  (pattern 29 of 40 in this row)  fmt #,##0.0
        values: AV=7.931336511
    AX  ='Simple CEA'!W136   <- as written in AX44  (pattern 30 of 40 in this row)  fmt #,##0.0
        values: AX=23.79400953
    AY  ='Simple CEA'!X119   <- as written in AY44  (pattern 31 of 40 in this row)  fmt #,##0.0
        values: AY=9.507225649
    BA  ='Simple CEA'!X136   <- as written in BA44  (pattern 32 of 40 in this row)  fmt #,##0.0
        values: BA=28.52167695
    BB  ='Simple CEA'!Y119   <- as written in BB44  (pattern 33 of 40 in this row)  fmt #,##0.0
        values: BB=20.46803081
    BD  ='Simple CEA'!Y136   <- as written in BD44  (pattern 34 of 40 in this row)  fmt #,##0.0
        values: BD=61.40409243
    BE  ='Simple CEA'!Z119   <- as written in BE44  (pattern 35 of 40 in this row)  fmt #,##0.0
        values: BE=2.326931471
    BG  ='Simple CEA'!Z136   <- as written in BG44  (pattern 36 of 40 in this row)  fmt #,##0.0
        values: BG=10.96981979
    BH  ='Simple CEA'!AA119   <- as written in BH44  (pattern 37 of 40 in this row)  fmt #,##0.0
        values: BH=4.006619287
    BJ  ='Simple CEA'!AA136   <- as written in BJ44  (pattern 38 of 40 in this row)  fmt #,##0.0
        values: BJ=12.01985786
    BK  ='Simple CEA'!AB119   <- as written in BK44  (pattern 39 of 40 in this row)  fmt #,##0.0
        values: BK=3.027392437
    BM  ='Simple CEA'!AB136   <- as written in BM44  (pattern 40 of 40 in this row)  fmt #,##0.0
        values: BM=12.10956975
[45] E="Proportion of malaria mortality occurring during the SMC season" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  ='Simple CEA'!I120   <- as written in F45  (pattern 1 of 40 in this row)  fmt #,##0.0
        values: F=16.72454895
    H  ='Simple CEA'!I137   <- as written in H45  (pattern 2 of 40 in this row)  fmt #,##0.0
        values: H=20.44111538
    I  ='Simple CEA'!J120   <- as written in I45  (pattern 3 of 40 in this row)  fmt #,##0.0
        values: I=11.73972465
    K  ='Simple CEA'!J137   <- as written in K45  (pattern 4 of 40 in this row)  fmt #,##0.0
        values: K=14.34855236
    L  ='Simple CEA'!K120   <- as written in L45  (pattern 5 of 40 in this row)  fmt #,##0.0
        values: L=7.128499718
    N  ='Simple CEA'!K137   <- as written in N45  (pattern 6 of 40 in this row)  fmt #,##0.0
        values: N=8.712610766
    O  ='Simple CEA'!L120   <- as written in O45  (pattern 7 of 40 in this row)  fmt #,##0.0
        values: O=-
    Q  ='Simple CEA'!L137   <- as written in Q45  (pattern 8 of 40 in this row)  fmt #,##0.0
        values: Q=-
    R  ='Simple CEA'!M120   <- as written in R45  (pattern 9 of 40 in this row)  fmt #,##0.0
        values: R=-
    T  ='Simple CEA'!M137   <- as written in T45  (pattern 10 of 40 in this row)  fmt #,##0.0
        values: T=-
    U  ='Simple CEA'!N120   <- as written in U45  (pattern 11 of 40 in this row)  fmt #,##0.0
        values: U=-
    W  ='Simple CEA'!N137   <- as written in W45  (pattern 12 of 40 in this row)  fmt #,##0.0
        values: W=-
    X  ='Simple CEA'!O120   <- as written in X45  (pattern 13 of 40 in this row)  fmt #,##0.0
        values: X=-
    Z  ='Simple CEA'!O137   <- as written in Z45  (pattern 14 of 40 in this row)  fmt #,##0.0
        values: Z=-
    AA  ='Simple CEA'!P120   <- as written in AA45  (pattern 15 of 40 in this row)  fmt #,##0.0
        values: AA=6.579476307
    AC  ='Simple CEA'!P137   <- as written in AC45  (pattern 16 of 40 in this row)  fmt #,##0.0
        values: AC=9.86921446
    AD  ='Simple CEA'!Q120   <- as written in AD45  (pattern 17 of 40 in this row)  fmt #,##0.0
        values: AD=37.91774228
    AF  ='Simple CEA'!Q137   <- as written in AF45  (pattern 18 of 40 in this row)  fmt #,##0.0
        values: AF=46.34390723
    AG  ='Simple CEA'!R120   <- as written in AG45  (pattern 19 of 40 in this row)  fmt #,##0.0
        values: AG=36.36975507
    AI  ='Simple CEA'!R137   <- as written in AI45  (pattern 20 of 40 in this row)  fmt #,##0.0
        values: AI=44.45192287
    AJ  ='Simple CEA'!S120   <- as written in AJ45  (pattern 21 of 40 in this row)  fmt #,##0.0
        values: AJ=11.38939324
    AL  ='Simple CEA'!S137   <- as written in AL45  (pattern 22 of 40 in this row)  fmt #,##0.0
        values: AL=13.92036951
    AM  ='Simple CEA'!T120   <- as written in AM45  (pattern 23 of 40 in this row)  fmt #,##0.0
        values: AM=34.32642844
    AO  ='Simple CEA'!T137   <- as written in AO45  (pattern 24 of 40 in this row)  fmt #,##0.0
        values: AO=41.95452365
    AP  ='Simple CEA'!U120   <- as written in AP45  (pattern 25 of 40 in this row)  fmt #,##0.0
        values: AP=20.14648827
    AR  ='Simple CEA'!U137   <- as written in AR45  (pattern 26 of 40 in this row)  fmt #,##0.0
        values: AR=24.62348566
    AS  ='Simple CEA'!V120   <- as written in AS45  (pattern 27 of 40 in this row)  fmt #,##0.0
        values: AS=17.28679574
    AU  ='Simple CEA'!V137   <- as written in AU45  (pattern 28 of 40 in this row)  fmt #,##0.0
        values: AU=21.12830591
    AV  ='Simple CEA'!W120   <- as written in AV45  (pattern 29 of 40 in this row)  fmt #,##0.0
        values: AV=14.27640572
    AX  ='Simple CEA'!W137   <- as written in AX45  (pattern 30 of 40 in this row)  fmt #,##0.0
        values: AX=17.44894032
    AY  ='Simple CEA'!X120   <- as written in AY45  (pattern 31 of 40 in this row)  fmt #,##0.0
        values: AY=17.11300617
    BA  ='Simple CEA'!X137   <- as written in BA45  (pattern 32 of 40 in this row)  fmt #,##0.0
        values: BA=20.91589643
    BB  ='Simple CEA'!Y120   <- as written in BB45  (pattern 33 of 40 in this row)  fmt #,##0.0
        values: BB=36.84245546
    BD  ='Simple CEA'!Y137   <- as written in BD45  (pattern 34 of 40 in this row)  fmt #,##0.0
        values: BD=45.02966778
    BE  ='Simple CEA'!Z120   <- as written in BE45  (pattern 35 of 40 in this row)  fmt #,##0.0
        values: BE=5.318700505
    BG  ='Simple CEA'!Z137   <- as written in BG45  (pattern 36 of 40 in this row)  fmt #,##0.0
        values: BG=7.978050758
    BH  ='Simple CEA'!AA120   <- as written in BH45  (pattern 37 of 40 in this row)  fmt #,##0.0
        values: BH=7.211914717
    BJ  ='Simple CEA'!AA137   <- as written in BJ45  (pattern 38 of 40 in this row)  fmt #,##0.0
        values: BJ=8.814562432
    BK  ='Simple CEA'!AB120   <- as written in BK45  (pattern 39 of 40 in this row)  fmt #,##0.0
        values: BK=6.054784875
    BM  ='Simple CEA'!AB137   <- as written in BM45  (pattern 40 of 40 in this row)  fmt #,##0.0
        values: BM=9.082177312
[46] E="Effect of SMC on deaths related to malaria" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  ='Simple CEA'!I121   <- as written in F46  (pattern 1 of 40 in this row)  fmt #,##0.0
        values: F=16.72454895
    H  ='Simple CEA'!I138   <- as written in H46  (pattern 2 of 40 in this row)  fmt #,##0.0
        values: H=20.44111538
    I  ='Simple CEA'!J121   <- as written in I46  (pattern 3 of 40 in this row)  fmt #,##0.0
        values: I=11.73972465
    K  ='Simple CEA'!J138   <- as written in K46  (pattern 4 of 40 in this row)  fmt #,##0.0
        values: K=14.34855236
    L  ='Simple CEA'!K121   <- as written in L46  (pattern 5 of 40 in this row)  fmt #,##0.0
        values: L=7.128499718
    N  ='Simple CEA'!K138   <- as written in N46  (pattern 6 of 40 in this row)  fmt #,##0.0
        values: N=8.712610766
    O  ='Simple CEA'!L121   <- as written in O46  (pattern 7 of 40 in this row)  fmt #,##0.0
        values: O=-
    Q  ='Simple CEA'!L138   <- as written in Q46  (pattern 8 of 40 in this row)  fmt #,##0.0
        values: Q=-
    R  ='Simple CEA'!M121   <- as written in R46  (pattern 9 of 40 in this row)  fmt #,##0.0
        values: R=-
    T  ='Simple CEA'!M138   <- as written in T46  (pattern 10 of 40 in this row)  fmt #,##0.0
        values: T=-
    U  ='Simple CEA'!N121   <- as written in U46  (pattern 11 of 40 in this row)  fmt #,##0.0
        values: U=-
    W  ='Simple CEA'!N138   <- as written in W46  (pattern 12 of 40 in this row)  fmt #,##0.0
        values: W=-
    X  ='Simple CEA'!O121   <- as written in X46  (pattern 13 of 40 in this row)  fmt #,##0.0
        values: X=-
    Z  ='Simple CEA'!O138   <- as written in Z46  (pattern 14 of 40 in this row)  fmt #,##0.0
        values: Z=-
    AA  ='Simple CEA'!P121   <- as written in AA46  (pattern 15 of 40 in this row)  fmt #,##0.0
        values: AA=6.579476307
    AC  ='Simple CEA'!P138   <- as written in AC46  (pattern 16 of 40 in this row)  fmt #,##0.0
        values: AC=9.86921446
    AD  ='Simple CEA'!Q121   <- as written in AD46  (pattern 17 of 40 in this row)  fmt #,##0.0
        values: AD=37.91774228
    AF  ='Simple CEA'!Q138   <- as written in AF46  (pattern 18 of 40 in this row)  fmt #,##0.0
        values: AF=46.34390723
    AG  ='Simple CEA'!R121   <- as written in AG46  (pattern 19 of 40 in this row)  fmt #,##0.0
        values: AG=36.36975507
    AI  ='Simple CEA'!R138   <- as written in AI46  (pattern 20 of 40 in this row)  fmt #,##0.0
        values: AI=44.45192287
    AJ  ='Simple CEA'!S121   <- as written in AJ46  (pattern 21 of 40 in this row)  fmt #,##0.0
        values: AJ=11.38939324
    AL  ='Simple CEA'!S138   <- as written in AL46  (pattern 22 of 40 in this row)  fmt #,##0.0
        values: AL=13.92036951
    AM  ='Simple CEA'!T121   <- as written in AM46  (pattern 23 of 40 in this row)  fmt #,##0.0
        values: AM=34.32642844
    AO  ='Simple CEA'!T138   <- as written in AO46  (pattern 24 of 40 in this row)  fmt #,##0.0
        values: AO=41.95452365
    AP  ='Simple CEA'!U121   <- as written in AP46  (pattern 25 of 40 in this row)  fmt #,##0.0
        values: AP=20.14648827
    AR  ='Simple CEA'!U138   <- as written in AR46  (pattern 26 of 40 in this row)  fmt #,##0.0
        values: AR=24.62348566
    AS  ='Simple CEA'!V121   <- as written in AS46  (pattern 27 of 40 in this row)  fmt #,##0.0
        values: AS=17.28679574
    AU  ='Simple CEA'!V138   <- as written in AU46  (pattern 28 of 40 in this row)  fmt #,##0.0
        values: AU=21.12830591
    AV  ='Simple CEA'!W121   <- as written in AV46  (pattern 29 of 40 in this row)  fmt #,##0.0
        values: AV=14.27640572
    AX  ='Simple CEA'!W138   <- as written in AX46  (pattern 30 of 40 in this row)  fmt #,##0.0
        values: AX=17.44894032
    AY  ='Simple CEA'!X121   <- as written in AY46  (pattern 31 of 40 in this row)  fmt #,##0.0
        values: AY=17.11300617
    BA  ='Simple CEA'!X138   <- as written in BA46  (pattern 32 of 40 in this row)  fmt #,##0.0
        values: BA=20.91589643
    BB  ='Simple CEA'!Y121   <- as written in BB46  (pattern 33 of 40 in this row)  fmt #,##0.0
        values: BB=36.84245546
    BD  ='Simple CEA'!Y138   <- as written in BD46  (pattern 34 of 40 in this row)  fmt #,##0.0
        values: BD=45.02966778
    BE  ='Simple CEA'!Z121   <- as written in BE46  (pattern 35 of 40 in this row)  fmt #,##0.0
        values: BE=5.318700505
    BG  ='Simple CEA'!Z138   <- as written in BG46  (pattern 36 of 40 in this row)  fmt #,##0.0
        values: BG=7.978050758
    BH  ='Simple CEA'!AA121   <- as written in BH46  (pattern 37 of 40 in this row)  fmt #,##0.0
        values: BH=7.211914717
    BJ  ='Simple CEA'!AA138   <- as written in BJ46  (pattern 38 of 40 in this row)  fmt #,##0.0
        values: BJ=8.814562432
    BK  ='Simple CEA'!AB121   <- as written in BK46  (pattern 39 of 40 in this row)  fmt #,##0.0
        values: BK=6.054784875
    BM  ='Simple CEA'!AB138   <- as written in BM46  (pattern 40 of 40 in this row)  fmt #,##0.0
        values: BM=9.082177312
[48] C="Percentage of program impact coming from different benefits"
[49] E="Adjustment to account for mortalities averted among people age 5 and older" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  ='Simple CEA'!I124   <- as written in F49  (pattern 1 of 40 in this row)  fmt #,##0.0
        values: F=17.86734278
    H  ='Simple CEA'!I141   <- as written in H49  (pattern 2 of 40 in this row)  fmt #,##0.0
        values: H=19.29832155
    I  ='Simple CEA'!J124   <- as written in I49  (pattern 3 of 40 in this row)  fmt #,##0.0
        values: I=12.63492391
    K  ='Simple CEA'!J141   <- as written in K49  (pattern 4 of 40 in this row)  fmt #,##0.0
        values: K=13.4533531
    L  ='Simple CEA'!K124   <- as written in L49  (pattern 5 of 40 in this row)  fmt #,##0.0
        values: L=7.47039649
    N  ='Simple CEA'!K141   <- as written in N49  (pattern 6 of 40 in this row)  fmt #,##0.0
        values: N=8.370713994
    O  ='Simple CEA'!L124   <- as written in O49  (pattern 7 of 40 in this row)  fmt #,##0.0
        values: O=-
    Q  ='Simple CEA'!L141   <- as written in Q49  (pattern 8 of 40 in this row)  fmt #,##0.0
        values: Q=-
    R  ='Simple CEA'!M124   <- as written in R49  (pattern 9 of 40 in this row)  fmt #,##0.0
        values: R=-
    T  ='Simple CEA'!M141   <- as written in T49  (pattern 10 of 40 in this row)  fmt #,##0.0
        values: T=-
    U  ='Simple CEA'!N124   <- as written in U49  (pattern 11 of 40 in this row)  fmt #,##0.0
        values: U=-
    W  ='Simple CEA'!N141   <- as written in W49  (pattern 12 of 40 in this row)  fmt #,##0.0
        values: W=-
    X  ='Simple CEA'!O124   <- as written in X49  (pattern 13 of 40 in this row)  fmt #,##0.0
        values: X=-
    Z  ='Simple CEA'!O141   <- as written in Z49  (pattern 14 of 40 in this row)  fmt #,##0.0
        values: Z=-
    AA  ='Simple CEA'!P124   <- as written in AA49  (pattern 15 of 40 in this row)  fmt #,##0.0
        values: AA=7.586666561
    AC  ='Simple CEA'!P141   <- as written in AC49  (pattern 16 of 40 in this row)  fmt #,##0.0
        values: AC=8.862024206
    AD  ='Simple CEA'!Q124   <- as written in AD49  (pattern 17 of 40 in this row)  fmt #,##0.0
        values: AD=41.45395498
    AF  ='Simple CEA'!Q141   <- as written in AF49  (pattern 18 of 40 in this row)  fmt #,##0.0
        values: AF=42.80769452
    AG  ='Simple CEA'!R124   <- as written in AG49  (pattern 19 of 40 in this row)  fmt #,##0.0
        values: AG=38.42992569
    AI  ='Simple CEA'!R141   <- as written in AI49  (pattern 20 of 40 in this row)  fmt #,##0.0
        values: AI=42.39175225
    AJ  ='Simple CEA'!S124   <- as written in AJ49  (pattern 21 of 40 in this row)  fmt #,##0.0
        values: AJ=11.89727888
    AL  ='Simple CEA'!S141   <- as written in AL49  (pattern 22 of 40 in this row)  fmt #,##0.0
        values: AL=13.41248387
    AM  ='Simple CEA'!T124   <- as written in AM49  (pattern 23 of 40 in this row)  fmt #,##0.0
        values: AM=37.01189368
    AO  ='Simple CEA'!T141   <- as written in AO49  (pattern 24 of 40 in this row)  fmt #,##0.0
        values: AO=39.26905841
    AP  ='Simple CEA'!U124   <- as written in AP49  (pattern 25 of 40 in this row)  fmt #,##0.0
        values: AP=20.5210402
    AR  ='Simple CEA'!U141   <- as written in AR49  (pattern 26 of 40 in this row)  fmt #,##0.0
        values: AR=24.24893373
    AS  ='Simple CEA'!V124   <- as written in AS49  (pattern 27 of 40 in this row)  fmt #,##0.0
        values: AS=18.24246557
    AU  ='Simple CEA'!V141   <- as written in AU49  (pattern 28 of 40 in this row)  fmt #,##0.0
        values: AU=20.17263608
    AV  ='Simple CEA'!W124   <- as written in AV49  (pattern 29 of 40 in this row)  fmt #,##0.0
        values: AV=14.32568431
    AX  ='Simple CEA'!W141   <- as written in AX49  (pattern 30 of 40 in this row)  fmt #,##0.0
        values: AX=17.39966173
    AY  ='Simple CEA'!X124   <- as written in AY49  (pattern 31 of 40 in this row)  fmt #,##0.0
        values: AY=17.9495264
    BA  ='Simple CEA'!X141   <- as written in BA49  (pattern 32 of 40 in this row)  fmt #,##0.0
        values: BA=20.07937619
    BB  ='Simple CEA'!Y124   <- as written in BB49  (pattern 33 of 40 in this row)  fmt #,##0.0
        values: BB=40.17039811
    BD  ='Simple CEA'!Y141   <- as written in BD49  (pattern 34 of 40 in this row)  fmt #,##0.0
        values: BD=41.70172513
    BE  ='Simple CEA'!Z124   <- as written in BE49  (pattern 35 of 40 in this row)  fmt #,##0.0
        values: BE=6.509748061
    BG  ='Simple CEA'!Z141   <- as written in BG49  (pattern 36 of 40 in this row)  fmt #,##0.0
        values: BG=6.787003202
    BH  ='Simple CEA'!AA124   <- as written in BH49  (pattern 37 of 40 in this row)  fmt #,##0.0
        values: BH=7.410619155
    BJ  ='Simple CEA'!AA141   <- as written in BJ49  (pattern 38 of 40 in this row)  fmt #,##0.0
        values: BJ=8.615857995
    BK  ='Simple CEA'!AB124   <- as written in BK49  (pattern 39 of 40 in this row)  fmt #,##0.0
        values: BK=7.422332092
    BM  ='Simple CEA'!AB141   <- as written in BM49  (pattern 40 of 40 in this row)  fmt #,##0.0
        values: BM=7.714630095
[50] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  ='Simple CEA'!I125   <- as written in F50  (pattern 1 of 40 in this row)  fmt #,##0.0
        values: F=16.75011204
    H  ='Simple CEA'!I142   <- as written in H50  (pattern 2 of 40 in this row)  fmt #,##0.0
        values: H=20.41555229
    I  ='Simple CEA'!J125   <- as written in I50  (pattern 3 of 40 in this row)  fmt #,##0.0
        values: I=11.89553294
    K  ='Simple CEA'!J142   <- as written in K50  (pattern 4 of 40 in this row)  fmt #,##0.0
        values: K=14.19274407
    L  ='Simple CEA'!K125   <- as written in L50  (pattern 5 of 40 in this row)  fmt #,##0.0
        values: L=6.937597743
    N  ='Simple CEA'!K142   <- as written in N50  (pattern 6 of 40 in this row)  fmt #,##0.0
        values: N=8.903512741
    O  ='Simple CEA'!L125   <- as written in O50  (pattern 7 of 40 in this row)  fmt #,##0.0
        values: O=-
    Q  ='Simple CEA'!L142   <- as written in Q50  (pattern 8 of 40 in this row)  fmt #,##0.0
        values: Q=-
    R  ='Simple CEA'!M125   <- as written in R50  (pattern 9 of 40 in this row)  fmt #,##0.0
        values: R=-
    T  ='Simple CEA'!M142   <- as written in T50  (pattern 10 of 40 in this row)  fmt #,##0.0
        values: T=-
    U  ='Simple CEA'!N125   <- as written in U50  (pattern 11 of 40 in this row)  fmt #,##0.0
        values: U=-
    W  ='Simple CEA'!N142   <- as written in W50  (pattern 12 of 40 in this row)  fmt #,##0.0
        values: W=-
    X  ='Simple CEA'!O125   <- as written in X50  (pattern 13 of 40 in this row)  fmt #,##0.0
        values: X=-
    Z  ='Simple CEA'!O142   <- as written in Z50  (pattern 14 of 40 in this row)  fmt #,##0.0
        values: Z=-
    AA  ='Simple CEA'!P125   <- as written in AA50  (pattern 15 of 40 in this row)  fmt #,##0.0
        values: AA=7.291274151
    AC  ='Simple CEA'!P142   <- as written in AC50  (pattern 16 of 40 in this row)  fmt #,##0.0
        values: AC=9.157416615
    AD  ='Simple CEA'!Q125   <- as written in AD50  (pattern 17 of 40 in this row)  fmt #,##0.0
        values: AD=37.89178756
    AF  ='Simple CEA'!Q142   <- as written in AF50  (pattern 18 of 40 in this row)  fmt #,##0.0
        values: AF=46.36986194
    AG  ='Simple CEA'!R125   <- as written in AG50  (pattern 19 of 40 in this row)  fmt #,##0.0
        values: AG=35.28339829
    AI  ='Simple CEA'!R142   <- as written in AI50  (pattern 20 of 40 in this row)  fmt #,##0.0
        values: AI=45.53827965
    AJ  ='Simple CEA'!S125   <- as written in AJ50  (pattern 21 of 40 in this row)  fmt #,##0.0
        values: AJ=11.04706367
    AL  ='Simple CEA'!S142   <- as written in AL50  (pattern 22 of 40 in this row)  fmt #,##0.0
        values: AL=14.26269908
    AM  ='Simple CEA'!T125   <- as written in AM50  (pattern 23 of 40 in this row)  fmt #,##0.0
        values: AM=33.66512426
    AO  ='Simple CEA'!T142   <- as written in AO50  (pattern 24 of 40 in this row)  fmt #,##0.0
        values: AO=42.61582783
    AP  ='Simple CEA'!U125   <- as written in AP50  (pattern 25 of 40 in this row)  fmt #,##0.0
        values: AP=19.35827991
    AR  ='Simple CEA'!U142   <- as written in AR50  (pattern 26 of 40 in this row)  fmt #,##0.0
        values: AR=25.41169401
    AS  ='Simple CEA'!V125   <- as written in AS50  (pattern 27 of 40 in this row)  fmt #,##0.0
        values: AS=16.59038608
    AU  ='Simple CEA'!V142   <- as written in AU50  (pattern 28 of 40 in this row)  fmt #,##0.0
        values: AU=21.82471557
    AV  ='Simple CEA'!W125   <- as written in AV50  (pattern 29 of 40 in this row)  fmt #,##0.0
        values: AV=13.67815993
    AX  ='Simple CEA'!W142   <- as written in AX50  (pattern 30 of 40 in this row)  fmt #,##0.0
        values: AX=18.04718611
    AY  ='Simple CEA'!X125   <- as written in AY50  (pattern 31 of 40 in this row)  fmt #,##0.0
        values: AY=16.3982166
    BA  ='Simple CEA'!X142   <- as written in BA50  (pattern 32 of 40 in this row)  fmt #,##0.0
        values: BA=21.63068599
    BB  ='Simple CEA'!Y125   <- as written in BB50  (pattern 33 of 40 in this row)  fmt #,##0.0
        values: BB=37.3274916
    BD  ='Simple CEA'!Y142   <- as written in BD50  (pattern 34 of 40 in this row)  fmt #,##0.0
        values: BD=44.54463163
    BE  ='Simple CEA'!Z125   <- as written in BE50  (pattern 35 of 40 in this row)  fmt #,##0.0
        values: BE=5.922884044
    BG  ='Simple CEA'!Z142   <- as written in BG50  (pattern 36 of 40 in this row)  fmt #,##0.0
        values: BG=7.373867219
    BH  ='Simple CEA'!AA125   <- as written in BH50  (pattern 37 of 40 in this row)  fmt #,##0.0
        values: BH=6.914862743
    BJ  ='Simple CEA'!AA142   <- as written in BJ50  (pattern 38 of 40 in this row)  fmt #,##0.0
        values: BJ=9.111614407
    BK  ='Simple CEA'!AB125   <- as written in BK50  (pattern 39 of 40 in this row)  fmt #,##0.0
        values: BK=6.605323414
    BM  ='Simple CEA'!AB142   <- as written in BM50  (pattern 40 of 40 in this row)  fmt #,##0.0
        values: BM=8.531638774
[52] C="Additional adjustments"
[53] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  ='Simple CEA'!I128   <- as written in F53  (pattern 1 of 40 in this row)  fmt #,##0.0
        values: F=16.34774341
    H  ='Simple CEA'!I145   <- as written in H53  (pattern 2 of 40 in this row)  fmt #,##0.0
        values: H=20.81792092
    I  ='Simple CEA'!J128   <- as written in I53  (pattern 3 of 40 in this row)  fmt #,##0.0
        values: I=11.65090679
    K  ='Simple CEA'!J145   <- as written in K53  (pattern 4 of 40 in this row)  fmt #,##0.0
        values: K=14.43737022
    L  ='Simple CEA'!K128   <- as written in L53  (pattern 5 of 40 in this row)  fmt #,##0.0
        values: L=7.088584562
    N  ='Simple CEA'!K145   <- as written in N53  (pattern 6 of 40 in this row)  fmt #,##0.0
        values: N=8.752525922
    O  ='Simple CEA'!L128   <- as written in O53  (pattern 7 of 40 in this row)  fmt #,##0.0
        values: O=-
    Q  ='Simple CEA'!L145   <- as written in Q53  (pattern 8 of 40 in this row)  fmt #,##0.0
        values: Q=-
    R  ='Simple CEA'!M128   <- as written in R53  (pattern 9 of 40 in this row)  fmt #,##0.0
        values: R=-
    T  ='Simple CEA'!M145   <- as written in T53  (pattern 10 of 40 in this row)  fmt #,##0.0
        values: T=-
    U  ='Simple CEA'!N128   <- as written in U53  (pattern 11 of 40 in this row)  fmt #,##0.0
        values: U=-
    W  ='Simple CEA'!N145   <- as written in W53  (pattern 12 of 40 in this row)  fmt #,##0.0
        values: W=-
    X  ='Simple CEA'!O128   <- as written in X53  (pattern 13 of 40 in this row)  fmt #,##0.0
        values: X=-
    Z  ='Simple CEA'!O145   <- as written in Z53  (pattern 14 of 40 in this row)  fmt #,##0.0
        values: Z=-
    AA  ='Simple CEA'!P128   <- as written in AA53  (pattern 15 of 40 in this row)  fmt #,##0.0
        values: AA=7.322299695
    AC  ='Simple CEA'!P145   <- as written in AC53  (pattern 16 of 40 in this row)  fmt #,##0.0
        values: AC=9.126391071
    AD  ='Simple CEA'!Q128   <- as written in AD53  (pattern 17 of 40 in this row)  fmt #,##0.0
        values: AD=38.38114993
    AF  ='Simple CEA'!Q145   <- as written in AF53  (pattern 18 of 40 in this row)  fmt #,##0.0
        values: AF=45.88049957
    AG  ='Simple CEA'!R128   <- as written in AG53  (pattern 19 of 40 in this row)  fmt #,##0.0
        values: AG=36.81424417
    AI  ='Simple CEA'!R145   <- as written in AI53  (pattern 20 of 40 in this row)  fmt #,##0.0
        values: AI=44.00743377
    AJ  ='Simple CEA'!S128   <- as written in AJ53  (pattern 21 of 40 in this row)  fmt #,##0.0
        values: AJ=11.5285875
    AL  ='Simple CEA'!S145   <- as written in AL53  (pattern 22 of 40 in this row)  fmt #,##0.0
        values: AL=13.78117525
    AM  ='Simple CEA'!T128   <- as written in AM53  (pattern 23 of 40 in this row)  fmt #,##0.0
        values: AM=34.74594524
    AO  ='Simple CEA'!T145   <- as written in AO53  (pattern 24 of 40 in this row)  fmt #,##0.0
        values: AO=41.53500686
    AP  ='Simple CEA'!U128   <- as written in AP53  (pattern 25 of 40 in this row)  fmt #,##0.0
        values: AP=20.39270643
    AR  ='Simple CEA'!U145   <- as written in AR53  (pattern 26 of 40 in this row)  fmt #,##0.0
        values: AR=24.3772675
    AS  ='Simple CEA'!V128   <- as written in AS53  (pattern 27 of 40 in this row)  fmt #,##0.0
        values: AS=17.49806448
    AU  ='Simple CEA'!V145   <- as written in AU53  (pattern 28 of 40 in this row)  fmt #,##0.0
        values: AU=20.91703717
    AV  ='Simple CEA'!W128   <- as written in AV53  (pattern 29 of 40 in this row)  fmt #,##0.0
        values: AV=14.45088329
    AX  ='Simple CEA'!W145   <- as written in AX53  (pattern 30 of 40 in this row)  fmt #,##0.0
        values: AX=17.27446275
    AY  ='Simple CEA'!X128   <- as written in AY53  (pattern 31 of 40 in this row)  fmt #,##0.0
        values: AY=17.32215095
    BA  ='Simple CEA'!X145   <- as written in BA53  (pattern 32 of 40 in this row)  fmt #,##0.0
        values: BA=20.70675164
    BB  ='Simple CEA'!Y128   <- as written in BB53  (pattern 33 of 40 in this row)  fmt #,##0.0
        values: BB=37.29272161
    BD  ='Simple CEA'!Y145   <- as written in BD53  (pattern 34 of 40 in this row)  fmt #,##0.0
        values: BD=44.57940163
    BE  ='Simple CEA'!Z128   <- as written in BE53  (pattern 35 of 40 in this row)  fmt #,##0.0
        values: BE=5.972135187
    BG  ='Simple CEA'!Z145   <- as written in BG53  (pattern 36 of 40 in this row)  fmt #,##0.0
        values: BG=7.324616076
    BH  ='Simple CEA'!AA128   <- as written in BH53  (pattern 37 of 40 in this row)  fmt #,##0.0
        values: BH=7.200431765
    BJ  ='Simple CEA'!AA145   <- as written in BJ53  (pattern 38 of 40 in this row)  fmt #,##0.0
        values: BJ=8.826045385
    BK  ='Simple CEA'!AB128   <- as written in BK53  (pattern 39 of 40 in this row)  fmt #,##0.0
        values: BK=6.821381613
    BM  ='Simple CEA'!AB145   <- as written in BM53  (pattern 40 of 40 in this row)  fmt #,##0.0
        values: BM=8.315580574
[54] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  ='Simple CEA'!I129   <- as written in F54  (pattern 1 of 40 in this row)  fmt #,##0.0
        values: F=17.29011341
    H  ='Simple CEA'!I146   <- as written in H54  (pattern 2 of 40 in this row)  fmt #,##0.0
        values: H=19.87555093
    I  ='Simple CEA'!J129   <- as written in I54  (pattern 3 of 40 in this row)  fmt #,##0.0
        values: I=12.13672017
    K  ='Simple CEA'!J146   <- as written in K54  (pattern 4 of 40 in this row)  fmt #,##0.0
        values: K=13.95155684
    L  ='Simple CEA'!K129   <- as written in L54  (pattern 5 of 40 in this row)  fmt #,##0.0
        values: L=7.369560095
    N  ='Simple CEA'!K146   <- as written in N54  (pattern 6 of 40 in this row)  fmt #,##0.0
        values: N=8.471550389
    O  ='Simple CEA'!L129   <- as written in O54  (pattern 7 of 40 in this row)  fmt #,##0.0
        values: O=-
    Q  ='Simple CEA'!L146   <- as written in Q54  (pattern 8 of 40 in this row)  fmt #,##0.0
        values: Q=-
    R  ='Simple CEA'!M129   <- as written in R54  (pattern 9 of 40 in this row)  fmt #,##0.0
        values: R=-
    T  ='Simple CEA'!M146   <- as written in T54  (pattern 10 of 40 in this row)  fmt #,##0.0
        values: T=-
    U  ='Simple CEA'!N129   <- as written in U54  (pattern 11 of 40 in this row)  fmt #,##0.0
        values: U=-
    W  ='Simple CEA'!N146   <- as written in W54  (pattern 12 of 40 in this row)  fmt #,##0.0
        values: W=-
    X  ='Simple CEA'!O129   <- as written in X54  (pattern 13 of 40 in this row)  fmt #,##0.0
        values: X=-
    Z  ='Simple CEA'!O146   <- as written in Z54  (pattern 14 of 40 in this row)  fmt #,##0.0
        values: Z=-
    AA  ='Simple CEA'!P129   <- as written in AA54  (pattern 15 of 40 in this row)  fmt #,##0.0
        values: AA=7.652217009
    AC  ='Simple CEA'!P146   <- as written in AC54  (pattern 16 of 40 in this row)  fmt #,##0.0
        values: AC=8.796473758
    AD  ='Simple CEA'!Q129   <- as written in AD54  (pattern 17 of 40 in this row)  fmt #,##0.0
        values: AD=39.19998477
    AF  ='Simple CEA'!Q146   <- as written in AF54  (pattern 18 of 40 in this row)  fmt #,##0.0
        values: AF=45.06166473
    AG  ='Simple CEA'!R129   <- as written in AG54  (pattern 19 of 40 in this row)  fmt #,##0.0
        values: AG=37.59965017
    AI  ='Simple CEA'!R146   <- as written in AI54  (pattern 20 of 40 in this row)  fmt #,##0.0
        values: AI=43.22202777
    AJ  ='Simple CEA'!S129   <- as written in AJ54  (pattern 21 of 40 in this row)  fmt #,##0.0
        values: AJ=11.7745418
    AL  ='Simple CEA'!S146   <- as written in AL54  (pattern 22 of 40 in this row)  fmt #,##0.0
        values: AL=13.53522095
    AM  ='Simple CEA'!T129   <- as written in AM54  (pattern 23 of 40 in this row)  fmt #,##0.0
        values: AM=35.48722554
    AO  ='Simple CEA'!T146   <- as written in AO54  (pattern 24 of 40 in this row)  fmt #,##0.0
        values: AO=40.79372655
    AP  ='Simple CEA'!U129   <- as written in AP54  (pattern 25 of 40 in this row)  fmt #,##0.0
        values: AP=20.82777048
    AR  ='Simple CEA'!U146   <- as written in AR54  (pattern 26 of 40 in this row)  fmt #,##0.0
        values: AR=23.94220345
    AS  ='Simple CEA'!V129   <- as written in AS54  (pattern 27 of 40 in this row)  fmt #,##0.0
        values: AS=17.87137338
    AU  ='Simple CEA'!V146   <- as written in AU54  (pattern 28 of 40 in this row)  fmt #,##0.0
        values: AU=20.54372827
    AV  ='Simple CEA'!W129   <- as written in AV54  (pattern 29 of 40 in this row)  fmt #,##0.0
        values: AV=14.75918272
    AX  ='Simple CEA'!W146   <- as written in AX54  (pattern 30 of 40 in this row)  fmt #,##0.0
        values: AX=16.96616332
    AY  ='Simple CEA'!X129   <- as written in AY54  (pattern 31 of 40 in this row)  fmt #,##0.0
        values: AY=17.69170686
    BA  ='Simple CEA'!X146   <- as written in BA54  (pattern 32 of 40 in this row)  fmt #,##0.0
        values: BA=20.33719574
    BB  ='Simple CEA'!Y129   <- as written in BB54  (pattern 33 of 40 in this row)  fmt #,##0.0
        values: BB=38.08833559
    BD  ='Simple CEA'!Y146   <- as written in BD54  (pattern 34 of 40 in this row)  fmt #,##0.0
        values: BD=43.78378764
    BE  ='Simple CEA'!Z129   <- as written in BE54  (pattern 35 of 40 in this row)  fmt #,##0.0
        values: BE=6.185879936
    BG  ='Simple CEA'!Z146   <- as written in BG54  (pattern 36 of 40 in this row)  fmt #,##0.0
        values: BG=7.110871328
    BH  ='Simple CEA'!AA129   <- as written in BH54  (pattern 37 of 40 in this row)  fmt #,##0.0
        values: BH=7.455795891
    BJ  ='Simple CEA'!AA146   <- as written in BJ54  (pattern 38 of 40 in this row)  fmt #,##0.0
        values: BJ=8.570681258
    BK  ='Simple CEA'!AB129   <- as written in BK54  (pattern 39 of 40 in this row)  fmt #,##0.0
        values: BK=7.041978061
    BM  ='Simple CEA'!AB146   <- as written in BM54  (pattern 40 of 40 in this row)  fmt #,##0.0
        values: BM=8.094984126
[55] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  ='Simple CEA'!I130   <- as written in F55  (pattern 1 of 40 in this row)  fmt #,##0.0
        values: F=11.54730071
    H  ='Simple CEA'!I147   <- as written in H55  (pattern 2 of 40 in this row)  fmt #,##0.0
        values: H=25.61836362
    I  ='Simple CEA'!J130   <- as written in I55  (pattern 3 of 40 in this row)  fmt #,##0.0
        values: I=10.84356593
    K  ='Simple CEA'!J147   <- as written in K55  (pattern 4 of 40 in this row)  fmt #,##0.0
        values: K=15.24471108
    L  ='Simple CEA'!K130   <- as written in L55  (pattern 5 of 40 in this row)  fmt #,##0.0
        values: L=6.327826573
    N  ='Simple CEA'!K147   <- as written in N55  (pattern 6 of 40 in this row)  fmt #,##0.0
        values: N=9.513283912
    O  ='Simple CEA'!L130   <- as written in O55  (pattern 7 of 40 in this row)  fmt #,##0.0
        values: O=-
    Q  ='Simple CEA'!L147   <- as written in Q55  (pattern 8 of 40 in this row)  fmt #,##0.0
        values: Q=-
    R  ='Simple CEA'!M130   <- as written in R55  (pattern 9 of 40 in this row)  fmt #,##0.0
        values: R=-
    T  ='Simple CEA'!M147   <- as written in T55  (pattern 10 of 40 in this row)  fmt #,##0.0
        values: T=-
    U  ='Simple CEA'!N130   <- as written in U55  (pattern 11 of 40 in this row)  fmt #,##0.0
        values: U=-
    W  ='Simple CEA'!N147   <- as written in W55  (pattern 12 of 40 in this row)  fmt #,##0.0
        values: W=-
    X  ='Simple CEA'!O130   <- as written in X55  (pattern 13 of 40 in this row)  fmt #,##0.0
        values: X=-
    Z  ='Simple CEA'!O147   <- as written in Z55  (pattern 14 of 40 in this row)  fmt #,##0.0
        values: Z=-
    AA  ='Simple CEA'!P130   <- as written in AA55  (pattern 15 of 40 in this row)  fmt #,##0.0
        values: AA=7.424086116
    AC  ='Simple CEA'!P147   <- as written in AC55  (pattern 16 of 40 in this row)  fmt #,##0.0
        values: AC=9.02460465
    AD  ='Simple CEA'!Q130   <- as written in AD55  (pattern 17 of 40 in this row)  fmt #,##0.0
        values: AD=35.06724875
    AF  ='Simple CEA'!Q147   <- as written in AF55  (pattern 18 of 40 in this row)  fmt #,##0.0
        values: AF=49.19440075
    AG  ='Simple CEA'!R130   <- as written in AG55  (pattern 19 of 40 in this row)  fmt #,##0.0
        values: AG=36.41414977
    AI  ='Simple CEA'!R147   <- as written in AI55  (pattern 20 of 40 in this row)  fmt #,##0.0
        values: AI=44.40752817
    AJ  ='Simple CEA'!S130   <- as written in AJ55  (pattern 21 of 40 in this row)  fmt #,##0.0
        values: AJ=11.97036094
    AL  ='Simple CEA'!S147   <- as written in AL55  (pattern 22 of 40 in this row)  fmt #,##0.0
        values: AL=13.33940181
    AM  ='Simple CEA'!T130   <- as written in AM55  (pattern 23 of 40 in this row)  fmt #,##0.0
        values: AM=31.82509043
    AO  ='Simple CEA'!T147   <- as written in AO55  (pattern 24 of 40 in this row)  fmt #,##0.0
        values: AO=44.45586166
    AP  ='Simple CEA'!U130   <- as written in AP55  (pattern 25 of 40 in this row)  fmt #,##0.0
        values: AP=20.3911702
    AR  ='Simple CEA'!U147   <- as written in AR55  (pattern 26 of 40 in this row)  fmt #,##0.0
        values: AR=24.37880372
    AS  ='Simple CEA'!V130   <- as written in AS55  (pattern 27 of 40 in this row)  fmt #,##0.0
        values: AS=16.44208869
    AU  ='Simple CEA'!V147   <- as written in AU55  (pattern 28 of 40 in this row)  fmt #,##0.0
        values: AU=21.97301296
    AV  ='Simple CEA'!W130   <- as written in AV55  (pattern 29 of 40 in this row)  fmt #,##0.0
        values: AV=14.15203498
    AX  ='Simple CEA'!W147   <- as written in AX55  (pattern 30 of 40 in this row)  fmt #,##0.0
        values: AX=17.57331106
    AY  ='Simple CEA'!X130   <- as written in AY55  (pattern 31 of 40 in this row)  fmt #,##0.0
        values: AY=16.28519532
    BA  ='Simple CEA'!X147   <- as written in BA55  (pattern 32 of 40 in this row)  fmt #,##0.0
        values: BA=21.74370727
    BB  ='Simple CEA'!Y130   <- as written in BB55  (pattern 33 of 40 in this row)  fmt #,##0.0
        values: BB=34.55247423
    BD  ='Simple CEA'!Y147   <- as written in BD55  (pattern 34 of 40 in this row)  fmt #,##0.0
        values: BD=47.319649
    BE  ='Simple CEA'!Z130   <- as written in BE55  (pattern 35 of 40 in this row)  fmt #,##0.0
        values: BE=6.342267772
    BG  ='Simple CEA'!Z147   <- as written in BG55  (pattern 36 of 40 in this row)  fmt #,##0.0
        values: BG=6.954483491
    BH  ='Simple CEA'!AA130   <- as written in BH55  (pattern 37 of 40 in this row)  fmt #,##0.0
        values: BH=4.786675305
    BJ  ='Simple CEA'!AA147   <- as written in BJ55  (pattern 38 of 40 in this row)  fmt #,##0.0
        values: BJ=11.23980184
    BK  ='Simple CEA'!AB130   <- as written in BK55  (pattern 39 of 40 in this row)  fmt #,##0.0
        values: BK=5.928043355
    BM  ='Simple CEA'!AB147   <- as written in BM55  (pattern 40 of 40 in this row)  fmt #,##0.0
        values: BM=9.208918833
[57] A="Percentage change in cost-effectiveness from sensitivity analysis"
[59] C="Under-five mortality benefits"
[60] E="Cost per person under age five reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  =IFERROR((F43-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in F60  (pattern 1 of 21 in this row)  fmt 0%
        values: F=0.1111111111
    H:I  =IFERROR((H43-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in H60  (pattern 2 of 21 in this row)  fmt 0%
        values: H=-0.09090909091, I=0.25
    K:L  =IFERROR((K43-'Simple CEA'!J$40)/'Simple CEA'!J$40,"-")   <- as written in K60  (pattern 3 of 21 in this row)  fmt 0%
        values: K=-0.1666666667, L=0.6666666667
    N:O  =IFERROR((N43-'Simple CEA'!K$40)/'Simple CEA'!K$40,"-")   <- as written in N60  (pattern 4 of 21 in this row)  fmt 0%
        values: N=-0.2857142857, O=-
    Q:R  =IFERROR((Q43-'Simple CEA'!L$40)/'Simple CEA'!L$40,"-")   <- as written in Q60  (pattern 5 of 21 in this row)
        values: Q=-, R=-
    T:U  =IFERROR((T43-'Simple CEA'!M$40)/'Simple CEA'!M$40,"-")   <- as written in T60  (pattern 6 of 21 in this row)
        values: T=-, U=-
    W:X  =IFERROR((W43-'Simple CEA'!N$40)/'Simple CEA'!N$40,"-")   <- as written in W60  (pattern 7 of 21 in this row)
        values: W=-, X=-
    Z:AA  =IFERROR((Z43-'Simple CEA'!O$40)/'Simple CEA'!O$40,"-")   <- as written in Z60  (pattern 8 of 21 in this row)
        values: Z=-, AA=0.25
    AC:AD  =IFERROR((AC43-'Simple CEA'!P$40)/'Simple CEA'!P$40,"-")   <- as written in AC60  (pattern 9 of 21 in this row)  fmt 0%
        values: AC=-0.1666666667, AD=0.4285714286
    AF:AG  =IFERROR((AF43-'Simple CEA'!Q$40)/'Simple CEA'!Q$40,"-")   <- as written in AF60  (pattern 10 of 21 in this row)  fmt 0%
        values: AF=-0.2307692308, AG=0.4285714286
    AI:AJ  =IFERROR((AI43-'Simple CEA'!R$40)/'Simple CEA'!R$40,"-")   <- as written in AI60  (pattern 11 of 21 in this row)  fmt 0%
        values: AI=-0.2307692308, AJ=0.4285714286
    AL:AM  =IFERROR((AL43-'Simple CEA'!S$40)/'Simple CEA'!S$40,"-")   <- as written in AL60  (pattern 12 of 21 in this row)  fmt 0%
        values: AL=-0.2307692308, AM=0.4285714286
    AO:AP  =IFERROR((AO43-'Simple CEA'!T$40)/'Simple CEA'!T$40,"-")   <- as written in AO60  (pattern 13 of 21 in this row)  fmt 0%
        values: AO=-0.2307692308, AP=0.4285714286
    AR:AS  =IFERROR((AR43-'Simple CEA'!U$40)/'Simple CEA'!U$40,"-")   <- as written in AR60  (pattern 14 of 21 in this row)  fmt 0%
        values: AR=-0.2307692308, AS=0.4285714286
    AU:AV  =IFERROR((AU43-'Simple CEA'!V$40)/'Simple CEA'!V$40,"-")   <- as written in AU60  (pattern 15 of 21 in this row)  fmt 0%
        values: AU=-0.2307692308, AV=0.4285714286
    AX:AY  =IFERROR((AX43-'Simple CEA'!W$40)/'Simple CEA'!W$40,"-")   <- as written in AX60  (pattern 16 of 21 in this row)  fmt 0%
        values: AX=-0.2307692308, AY=0.4285714286
    BA:BB  =IFERROR((BA43-'Simple CEA'!X$40)/'Simple CEA'!X$40,"-")   <- as written in BA60  (pattern 17 of 21 in this row)  fmt 0%
        values: BA=-0.2307692308, BB=0.4285714286
    BD:BE  =IFERROR((BD43-'Simple CEA'!Y$40)/'Simple CEA'!Y$40,"-")   <- as written in BD60  (pattern 18 of 21 in this row)  fmt 0%
        values: BD=-0.2307692308, BE=0.3333333333
    BG:BH  =IFERROR((BG43-'Simple CEA'!Z$40)/'Simple CEA'!Z$40,"-")   <- as written in BG60  (pattern 19 of 21 in this row)  fmt 0%
        values: BG=-0.2, BH=0.25
    BJ:BK  =IFERROR((BJ43-'Simple CEA'!AA$40)/'Simple CEA'!AA$40,"-")   <- as written in BJ60  (pattern 20 of 21 in this row)  fmt 0%
        values: BJ=-0.1666666667, BK=0.4285714286
    BM  =IFERROR((BM43-'Simple CEA'!AB$40)/'Simple CEA'!AB$40,"-")   <- as written in BM60  (pattern 21 of 21 in this row)  fmt 0%
        values: BM=-0.2307692308
[61] E="Malaria-attributable mortality rate among people under five" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  =IFERROR((F44-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in F61  (pattern 1 of 21 in this row)  fmt 0%
        values: F=-0.5
    H:I  =IFERROR((H44-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in H61  (pattern 2 of 21 in this row)  fmt 0%
        values: H=0.5, I=-0.7
    K:L  =IFERROR((K44-'Simple CEA'!J$40)/'Simple CEA'!J$40,"-")   <- as written in K61  (pattern 3 of 21 in this row)  fmt 0%
        values: K=0.7, L=-0.5
    N:O  =IFERROR((N44-'Simple CEA'!K$40)/'Simple CEA'!K$40,"-")   <- as written in N61  (pattern 4 of 21 in this row)  fmt 0%
        values: N=0.5, O=-
    Q:R  =IFERROR((Q44-'Simple CEA'!L$40)/'Simple CEA'!L$40,"-")   <- as written in Q61  (pattern 5 of 21 in this row)
        values: Q=-, R=-
    T:U  =IFERROR((T44-'Simple CEA'!M$40)/'Simple CEA'!M$40,"-")   <- as written in T61  (pattern 6 of 21 in this row)
        values: T=-, U=-
    W:X  =IFERROR((W44-'Simple CEA'!N$40)/'Simple CEA'!N$40,"-")   <- as written in W61  (pattern 7 of 21 in this row)
        values: W=-, X=-
    Z:AA  =IFERROR((Z44-'Simple CEA'!O$40)/'Simple CEA'!O$40,"-")   <- as written in Z61  (pattern 8 of 21 in this row)
        values: Z=-, AA=-0.5
    AC:AD  =IFERROR((AC44-'Simple CEA'!P$40)/'Simple CEA'!P$40,"-")   <- as written in AC61  (pattern 9 of 21 in this row)  fmt 0%
        values: AC=0.5, AD=-0.65
    AF:AG  =IFERROR((AF44-'Simple CEA'!Q$40)/'Simple CEA'!Q$40,"-")   <- as written in AF61  (pattern 10 of 21 in this row)  fmt 0%
        values: AF=0.65, AG=-0.5
    AI:AJ  =IFERROR((AI44-'Simple CEA'!R$40)/'Simple CEA'!R$40,"-")   <- as written in AI61  (pattern 11 of 21 in this row)  fmt 0%
        values: AI=0.5, AJ=-0.5
    AL:AM  =IFERROR((AL44-'Simple CEA'!S$40)/'Simple CEA'!S$40,"-")   <- as written in AL61  (pattern 12 of 21 in this row)  fmt 0%
        values: AL=0.5, AM=-0.5
    AO:AP  =IFERROR((AO44-'Simple CEA'!T$40)/'Simple CEA'!T$40,"-")   <- as written in AO61  (pattern 13 of 21 in this row)  fmt 0%
        values: AO=0.5, AP=-0.5
    AR:AS  =IFERROR((AR44-'Simple CEA'!U$40)/'Simple CEA'!U$40,"-")   <- as written in AR61  (pattern 14 of 21 in this row)  fmt 0%
        values: AR=0.5, AS=-0.5
    AU:AV  =IFERROR((AU44-'Simple CEA'!V$40)/'Simple CEA'!V$40,"-")   <- as written in AU61  (pattern 15 of 21 in this row)  fmt 0%
        values: AU=0.5, AV=-0.5
    AX:AY  =IFERROR((AX44-'Simple CEA'!W$40)/'Simple CEA'!W$40,"-")   <- as written in AX61  (pattern 16 of 21 in this row)  fmt 0%
        values: AX=0.5, AY=-0.5
    BA:BB  =IFERROR((BA44-'Simple CEA'!X$40)/'Simple CEA'!X$40,"-")   <- as written in BA61  (pattern 17 of 21 in this row)  fmt 0%
        values: BA=0.5, BB=-0.5
    BD:BE  =IFERROR((BD44-'Simple CEA'!Y$40)/'Simple CEA'!Y$40,"-")   <- as written in BD61  (pattern 18 of 21 in this row)  fmt 0%
        values: BD=0.5, BE=-0.65
    BG:BH  =IFERROR((BG44-'Simple CEA'!Z$40)/'Simple CEA'!Z$40,"-")   <- as written in BG61  (pattern 19 of 21 in this row)  fmt 0%
        values: BG=0.65, BH=-0.5
    BJ:BK  =IFERROR((BJ44-'Simple CEA'!AA$40)/'Simple CEA'!AA$40,"-")   <- as written in BJ61  (pattern 20 of 21 in this row)  fmt 0%
        values: BJ=0.5, BK=-0.6
    BM  =IFERROR((BM44-'Simple CEA'!AB$40)/'Simple CEA'!AB$40,"-")   <- as written in BM61  (pattern 21 of 21 in this row)  fmt 0%
        values: BM=0.6
[62] E="Proportion of malaria mortality occurring during the SMC season" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  =IFERROR((F45-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in F62  (pattern 1 of 21 in this row)  fmt 0%
        values: F=-0.1
    H:I  =IFERROR((H45-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in H62  (pattern 2 of 21 in this row)  fmt 0%
        values: H=0.1, I=-0.1
    K:L  =IFERROR((K45-'Simple CEA'!J$40)/'Simple CEA'!J$40,"-")   <- as written in K62  (pattern 3 of 21 in this row)  fmt 0%
        values: K=0.1, L=-0.1
    N:O  =IFERROR((N45-'Simple CEA'!K$40)/'Simple CEA'!K$40,"-")   <- as written in N62  (pattern 4 of 21 in this row)  fmt 0%
        values: N=0.1, O=-
    Q:R  =IFERROR((Q45-'Simple CEA'!L$40)/'Simple CEA'!L$40,"-")   <- as written in Q62  (pattern 5 of 21 in this row)
        values: Q=-, R=-
    T:U  =IFERROR((T45-'Simple CEA'!M$40)/'Simple CEA'!M$40,"-")   <- as written in T62  (pattern 6 of 21 in this row)
        values: T=-, U=-
    W:X  =IFERROR((W45-'Simple CEA'!N$40)/'Simple CEA'!N$40,"-")   <- as written in W62  (pattern 7 of 21 in this row)
        values: W=-, X=-
    Z:AA  =IFERROR((Z45-'Simple CEA'!O$40)/'Simple CEA'!O$40,"-")   <- as written in Z62  (pattern 8 of 21 in this row)
        values: Z=-, AA=-0.2
    AC:AD  =IFERROR((AC45-'Simple CEA'!P$40)/'Simple CEA'!P$40,"-")   <- as written in AC62  (pattern 9 of 21 in this row)  fmt 0%
        values: AC=0.2, AD=-0.1
    AF:AG  =IFERROR((AF45-'Simple CEA'!Q$40)/'Simple CEA'!Q$40,"-")   <- as written in AF62  (pattern 10 of 21 in this row)  fmt 0%
        values: AF=0.1, AG=-0.1
    AI:AJ  =IFERROR((AI45-'Simple CEA'!R$40)/'Simple CEA'!R$40,"-")   <- as written in AI62  (pattern 11 of 21 in this row)  fmt 0%
        values: AI=0.1, AJ=-0.1
    AL:AM  =IFERROR((AL45-'Simple CEA'!S$40)/'Simple CEA'!S$40,"-")   <- as written in AL62  (pattern 12 of 21 in this row)  fmt 0%
        values: AL=0.1, AM=-0.1
    AO:AP  =IFERROR((AO45-'Simple CEA'!T$40)/'Simple CEA'!T$40,"-")   <- as written in AO62  (pattern 13 of 21 in this row)  fmt 0%
        values: AO=0.1, AP=-0.1
    AR:AS  =IFERROR((AR45-'Simple CEA'!U$40)/'Simple CEA'!U$40,"-")   <- as written in AR62  (pattern 14 of 21 in this row)  fmt 0%
        values: AR=0.1, AS=-0.1
    AU:AV  =IFERROR((AU45-'Simple CEA'!V$40)/'Simple CEA'!V$40,"-")   <- as written in AU62  (pattern 15 of 21 in this row)  fmt 0%
        values: AU=0.1, AV=-0.1
    AX:AY  =IFERROR((AX45-'Simple CEA'!W$40)/'Simple CEA'!W$40,"-")   <- as written in AX62  (pattern 16 of 21 in this row)  fmt 0%
        values: AX=0.1, AY=-0.1
    BA:BB  =IFERROR((BA45-'Simple CEA'!X$40)/'Simple CEA'!X$40,"-")   <- as written in BA62  (pattern 17 of 21 in this row)  fmt 0%
        values: BA=0.1, BB=-0.1
    BD:BE  =IFERROR((BD45-'Simple CEA'!Y$40)/'Simple CEA'!Y$40,"-")   <- as written in BD62  (pattern 18 of 21 in this row)  fmt 0%
        values: BD=0.1, BE=-0.2
    BG:BH  =IFERROR((BG45-'Simple CEA'!Z$40)/'Simple CEA'!Z$40,"-")   <- as written in BG62  (pattern 19 of 21 in this row)  fmt 0%
        values: BG=0.2, BH=-0.1
    BJ:BK  =IFERROR((BJ45-'Simple CEA'!AA$40)/'Simple CEA'!AA$40,"-")   <- as written in BJ62  (pattern 20 of 21 in this row)  fmt 0%
        values: BJ=0.1, BK=-0.2
    BM  =IFERROR((BM45-'Simple CEA'!AB$40)/'Simple CEA'!AB$40,"-")   <- as written in BM62  (pattern 21 of 21 in this row)  fmt 0%
        values: BM=0.2
[63] E="Effect of LLIN distributions on deaths related to malaria" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  =IFERROR((F46-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in F63  (pattern 1 of 21 in this row)  fmt 0%
        values: F=-0.1
    H:I  =IFERROR((H46-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in H63  (pattern 2 of 21 in this row)  fmt 0%
        values: H=0.1, I=-0.1
    K:L  =IFERROR((K46-'Simple CEA'!J$40)/'Simple CEA'!J$40,"-")   <- as written in K63  (pattern 3 of 21 in this row)  fmt 0%
        values: K=0.1, L=-0.1
    N:O  =IFERROR((N46-'Simple CEA'!K$40)/'Simple CEA'!K$40,"-")   <- as written in N63  (pattern 4 of 21 in this row)  fmt 0%
        values: N=0.1, O=-
    Q:R  =IFERROR((Q46-'Simple CEA'!L$40)/'Simple CEA'!L$40,"-")   <- as written in Q63  (pattern 5 of 21 in this row)
        values: Q=-, R=-
    T:U  =IFERROR((T46-'Simple CEA'!M$40)/'Simple CEA'!M$40,"-")   <- as written in T63  (pattern 6 of 21 in this row)
        values: T=-, U=-
    W:X  =IFERROR((W46-'Simple CEA'!N$40)/'Simple CEA'!N$40,"-")   <- as written in W63  (pattern 7 of 21 in this row)
        values: W=-, X=-
    Z:AA  =IFERROR((Z46-'Simple CEA'!O$40)/'Simple CEA'!O$40,"-")   <- as written in Z63  (pattern 8 of 21 in this row)
        values: Z=-, AA=-0.2
    AC:AD  =IFERROR((AC46-'Simple CEA'!P$40)/'Simple CEA'!P$40,"-")   <- as written in AC63  (pattern 9 of 21 in this row)  fmt 0%
        values: AC=0.2, AD=-0.1
    AF:AG  =IFERROR((AF46-'Simple CEA'!Q$40)/'Simple CEA'!Q$40,"-")   <- as written in AF63  (pattern 10 of 21 in this row)  fmt 0%
        values: AF=0.1, AG=-0.1
    AI:AJ  =IFERROR((AI46-'Simple CEA'!R$40)/'Simple CEA'!R$40,"-")   <- as written in AI63  (pattern 11 of 21 in this row)  fmt 0%
        values: AI=0.1, AJ=-0.1
    AL:AM  =IFERROR((AL46-'Simple CEA'!S$40)/'Simple CEA'!S$40,"-")   <- as written in AL63  (pattern 12 of 21 in this row)  fmt 0%
        values: AL=0.1, AM=-0.1
    AO:AP  =IFERROR((AO46-'Simple CEA'!T$40)/'Simple CEA'!T$40,"-")   <- as written in AO63  (pattern 13 of 21 in this row)  fmt 0%
        values: AO=0.1, AP=-0.1
    AR:AS  =IFERROR((AR46-'Simple CEA'!U$40)/'Simple CEA'!U$40,"-")   <- as written in AR63  (pattern 14 of 21 in this row)  fmt 0%
        values: AR=0.1, AS=-0.1
    AU:AV  =IFERROR((AU46-'Simple CEA'!V$40)/'Simple CEA'!V$40,"-")   <- as written in AU63  (pattern 15 of 21 in this row)  fmt 0%
        values: AU=0.1, AV=-0.1
    AX:AY  =IFERROR((AX46-'Simple CEA'!W$40)/'Simple CEA'!W$40,"-")   <- as written in AX63  (pattern 16 of 21 in this row)  fmt 0%
        values: AX=0.1, AY=-0.1
    BA:BB  =IFERROR((BA46-'Simple CEA'!X$40)/'Simple CEA'!X$40,"-")   <- as written in BA63  (pattern 17 of 21 in this row)  fmt 0%
        values: BA=0.1, BB=-0.1
    BD:BE  =IFERROR((BD46-'Simple CEA'!Y$40)/'Simple CEA'!Y$40,"-")   <- as written in BD63  (pattern 18 of 21 in this row)  fmt 0%
        values: BD=0.1, BE=-0.2
    BG:BH  =IFERROR((BG46-'Simple CEA'!Z$40)/'Simple CEA'!Z$40,"-")   <- as written in BG63  (pattern 19 of 21 in this row)  fmt 0%
        values: BG=0.2, BH=-0.1
    BJ:BK  =IFERROR((BJ46-'Simple CEA'!AA$40)/'Simple CEA'!AA$40,"-")   <- as written in BJ63  (pattern 20 of 21 in this row)  fmt 0%
        values: BJ=0.1, BK=-0.2
    BM  =IFERROR((BM46-'Simple CEA'!AB$40)/'Simple CEA'!AB$40,"-")   <- as written in BM63  (pattern 21 of 21 in this row)  fmt 0%
        values: BM=0.2
[65] C="Percentage of program impact coming from different benefits"
[66] E="Adjustment to account for mortalities averted among people age 5 and older" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  =IFERROR((F49-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in F66  (pattern 1 of 21 in this row)  fmt 0%
        values: F=-0.03850270934
    H:I  =IFERROR((H49-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in H66  (pattern 2 of 21 in this row)  fmt 0%
        values: H=0.03850270934, I=-0.03137153078
    K:L  =IFERROR((K49-'Simple CEA'!J$40)/'Simple CEA'!J$40,"-")   <- as written in K66  (pattern 3 of 21 in this row)  fmt 0%
        values: K=0.03137153078, L=-0.05683424181
    N:O  =IFERROR((N49-'Simple CEA'!K$40)/'Simple CEA'!K$40,"-")   <- as written in N66  (pattern 4 of 21 in this row)  fmt 0%
        values: N=0.05683424181, O=-
    Q:R  =IFERROR((Q49-'Simple CEA'!L$40)/'Simple CEA'!L$40,"-")   <- as written in Q66  (pattern 5 of 21 in this row)
        values: Q=-, R=-
    T:U  =IFERROR((T49-'Simple CEA'!M$40)/'Simple CEA'!M$40,"-")   <- as written in T66  (pattern 6 of 21 in this row)
        values: T=-, U=-
    W:X  =IFERROR((W49-'Simple CEA'!N$40)/'Simple CEA'!N$40,"-")   <- as written in W66  (pattern 7 of 21 in this row)
        values: W=-, X=-
    Z:AA  =IFERROR((Z49-'Simple CEA'!O$40)/'Simple CEA'!O$40,"-")   <- as written in Z66  (pattern 8 of 21 in this row)
        values: Z=-, AA=-0.07753551108
    AC:AD  =IFERROR((AC49-'Simple CEA'!P$40)/'Simple CEA'!P$40,"-")   <- as written in AC66  (pattern 9 of 21 in this row)  fmt 0%
        values: AC=0.07753551108, AD=-0.01606590361
    AF:AG  =IFERROR((AF49-'Simple CEA'!Q$40)/'Simple CEA'!Q$40,"-")   <- as written in AF66  (pattern 10 of 21 in this row)  fmt 0%
        values: AF=0.01606590361, AG=-0.04901935539
    AI:AJ  =IFERROR((AI49-'Simple CEA'!R$40)/'Simple CEA'!R$40,"-")   <- as written in AI66  (pattern 11 of 21 in this row)  fmt 0%
        values: AI=0.04901935539, AJ=-0.05986642401
    AL:AM  =IFERROR((AL49-'Simple CEA'!S$40)/'Simple CEA'!S$40,"-")   <- as written in AL66  (pattern 12 of 21 in this row)  fmt 0%
        values: AL=0.05986642401, AM=-0.02959014886
    AO:AP  =IFERROR((AO49-'Simple CEA'!T$40)/'Simple CEA'!T$40,"-")   <- as written in AO66  (pattern 13 of 21 in this row)  fmt 0%
        values: AO=0.02959014886, AP=-0.08326771725
    AR:AS  =IFERROR((AR49-'Simple CEA'!U$40)/'Simple CEA'!U$40,"-")   <- as written in AR66  (pattern 14 of 21 in this row)  fmt 0%
        values: AR=0.08326771725, AS=-0.05024509714
    AU:AV  =IFERROR((AU49-'Simple CEA'!V$40)/'Simple CEA'!V$40,"-")   <- as written in AU66  (pattern 15 of 21 in this row)  fmt 0%
        values: AU=0.05024509714, AV=-0.09689342456
    AX:AY  =IFERROR((AX49-'Simple CEA'!W$40)/'Simple CEA'!W$40,"-")   <- as written in AX66  (pattern 16 of 21 in this row)  fmt 0%
        values: AX=0.09689342456, AY=-0.05600608072
    BA:BB  =IFERROR((BA49-'Simple CEA'!X$40)/'Simple CEA'!X$40,"-")   <- as written in BA66  (pattern 17 of 21 in this row)  fmt 0%
        values: BA=0.05600608072, BB=-0.01870388796
    BD:BE  =IFERROR((BD49-'Simple CEA'!Y$40)/'Simple CEA'!Y$40,"-")   <- as written in BD66  (pattern 18 of 21 in this row)  fmt 0%
        values: BD=0.01870388796, BE=-0.02085134451
    BG:BH  =IFERROR((BG49-'Simple CEA'!Z$40)/'Simple CEA'!Z$40,"-")   <- as written in BG66  (pattern 19 of 21 in this row)  fmt 0%
        values: BG=0.02085134451, BH=-0.07520297999
    BJ:BK  =IFERROR((BJ49-'Simple CEA'!AA$40)/'Simple CEA'!AA$40,"-")   <- as written in BJ66  (pattern 20 of 21 in this row)  fmt 0%
        values: BJ=0.07520297999, BK=-0.01931021558
    BM  =IFERROR((BM49-'Simple CEA'!AB$40)/'Simple CEA'!AB$40,"-")   <- as written in BM66  (pattern 21 of 21 in this row)  fmt 0%
        values: BM=0.01931021558
[67] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  =IFERROR((F50-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in F67  (pattern 1 of 21 in this row)  fmt 0%
        values: F=-0.09862437031
    H:I  =IFERROR((H50-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in H67  (pattern 2 of 21 in this row)  fmt 0%
        values: H=0.09862437031, I=-0.08805530268
    K:L  =IFERROR((K50-'Simple CEA'!J$40)/'Simple CEA'!J$40,"-")   <- as written in K67  (pattern 3 of 21 in this row)  fmt 0%
        values: K=0.08805530268, L=-0.124102095
    N:O  =IFERROR((N50-'Simple CEA'!K$40)/'Simple CEA'!K$40,"-")   <- as written in N67  (pattern 4 of 21 in this row)  fmt 0%
        values: N=0.124102095, O=-
    Q:R  =IFERROR((Q50-'Simple CEA'!L$40)/'Simple CEA'!L$40,"-")   <- as written in Q67  (pattern 5 of 21 in this row)
        values: Q=-, R=-
    T:U  =IFERROR((T50-'Simple CEA'!M$40)/'Simple CEA'!M$40,"-")   <- as written in T67  (pattern 6 of 21 in this row)
        values: T=-, U=-
    W:X  =IFERROR((W50-'Simple CEA'!N$40)/'Simple CEA'!N$40,"-")   <- as written in W67  (pattern 7 of 21 in this row)
        values: W=-, X=-
    Z:AA  =IFERROR((Z50-'Simple CEA'!O$40)/'Simple CEA'!O$40,"-")   <- as written in Z67  (pattern 8 of 21 in this row)
        values: Z=-, AA=-0.1134523404
    AC:AD  =IFERROR((AC50-'Simple CEA'!P$40)/'Simple CEA'!P$40,"-")   <- as written in AC67  (pattern 9 of 21 in this row)  fmt 0%
        values: AC=0.1134523404, AD=-0.1006160505
    AF:AG  =IFERROR((AF50-'Simple CEA'!Q$40)/'Simple CEA'!Q$40,"-")   <- as written in AF67  (pattern 10 of 21 in this row)  fmt 0%
        values: AF=0.1006160505, AG=-0.126882807
    AI:AJ  =IFERROR((AI50-'Simple CEA'!R$40)/'Simple CEA'!R$40,"-")   <- as written in AI67  (pattern 11 of 21 in this row)  fmt 0%
        values: AI=0.126882807, AJ=-0.1270511873
    AL:AM  =IFERROR((AL50-'Simple CEA'!S$40)/'Simple CEA'!S$40,"-")   <- as written in AL67  (pattern 12 of 21 in this row)  fmt 0%
        values: AL=0.1270511873, AM=-0.1173386452
    AO:AP  =IFERROR((AO50-'Simple CEA'!T$40)/'Simple CEA'!T$40,"-")   <- as written in AO67  (pattern 13 of 21 in this row)  fmt 0%
        values: AO=0.1173386452, AP=-0.1352114725
    AR:AS  =IFERROR((AR50-'Simple CEA'!U$40)/'Simple CEA'!U$40,"-")   <- as written in AR67  (pattern 14 of 21 in this row)  fmt 0%
        values: AR=0.1352114725, AS=-0.1362570775
    AU:AV  =IFERROR((AU50-'Simple CEA'!V$40)/'Simple CEA'!V$40,"-")   <- as written in AU67  (pattern 15 of 21 in this row)  fmt 0%
        values: AU=0.1362570775, AV=-0.1377140589
    AX:AY  =IFERROR((AX50-'Simple CEA'!W$40)/'Simple CEA'!W$40,"-")   <- as written in AX67  (pattern 16 of 21 in this row)  fmt 0%
        values: AX=0.1377140589, AY=-0.1375919113
    BA:BB  =IFERROR((BA50-'Simple CEA'!X$40)/'Simple CEA'!X$40,"-")   <- as written in BA67  (pattern 17 of 21 in this row)  fmt 0%
        values: BA=0.1375919113, BB=-0.08815137244
    BD:BE  =IFERROR((BD50-'Simple CEA'!Y$40)/'Simple CEA'!Y$40,"-")   <- as written in BD67  (pattern 18 of 21 in this row)  fmt 0%
        values: BD=0.08815137244, BE=-0.1091231344
    BG:BH  =IFERROR((BG50-'Simple CEA'!Z$40)/'Simple CEA'!Z$40,"-")   <- as written in BG67  (pattern 19 of 21 in this row)  fmt 0%
        values: BG=0.1091231344, BH=-0.1370701523
    BJ:BK  =IFERROR((BJ50-'Simple CEA'!AA$40)/'Simple CEA'!AA$40,"-")   <- as written in BJ67  (pattern 20 of 21 in this row)  fmt 0%
        values: BJ=0.1370701523, BK=-0.1272590455
    BM  =IFERROR((BM50-'Simple CEA'!AB$40)/'Simple CEA'!AB$40,"-")   <- as written in BM67  (pattern 21 of 21 in this row)  fmt 0%
        values: BM=0.1272590455
[69] C="Additional adjustments"
[70] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  =IFERROR((F53-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in F70  (pattern 1 of 21 in this row)  fmt 0%
        values: F=-0.1202770781
    H:I  =IFERROR((H53-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in H70  (pattern 2 of 21 in this row)  fmt 0%
        values: H=0.1202770781, I=-0.106809025
    K:L  =IFERROR((K53-'Simple CEA'!J$40)/'Simple CEA'!J$40,"-")   <- as written in K70  (pattern 3 of 21 in this row)  fmt 0%
        values: K=0.106809025, L=-0.1050394391
    N:O  =IFERROR((N53-'Simple CEA'!K$40)/'Simple CEA'!K$40,"-")   <- as written in N70  (pattern 4 of 21 in this row)  fmt 0%
        values: N=0.1050394391, O=-
    Q:R  =IFERROR((Q53-'Simple CEA'!L$40)/'Simple CEA'!L$40,"-")   <- as written in Q70  (pattern 5 of 21 in this row)
        values: Q=-, R=-
    T:U  =IFERROR((T53-'Simple CEA'!M$40)/'Simple CEA'!M$40,"-")   <- as written in T70  (pattern 6 of 21 in this row)
        values: T=-, U=-
    W:X  =IFERROR((W53-'Simple CEA'!N$40)/'Simple CEA'!N$40,"-")   <- as written in W70  (pattern 7 of 21 in this row)
        values: W=-, X=-
    Z:AA  =IFERROR((Z53-'Simple CEA'!O$40)/'Simple CEA'!O$40,"-")   <- as written in Z70  (pattern 8 of 21 in this row)
        values: Z=-, AA=-0.1096799375
    AC:AD  =IFERROR((AC53-'Simple CEA'!P$40)/'Simple CEA'!P$40,"-")   <- as written in AC70  (pattern 9 of 21 in this row)  fmt 0%
        values: AC=0.1096799375, AD=-0.08900074571
    AF:AG  =IFERROR((AF53-'Simple CEA'!Q$40)/'Simple CEA'!Q$40,"-")   <- as written in AF70  (pattern 10 of 21 in this row)  fmt 0%
        values: AF=0.08900074571, AG=-0.08900074571
    AI:AJ  =IFERROR((AI53-'Simple CEA'!R$40)/'Simple CEA'!R$40,"-")   <- as written in AI70  (pattern 11 of 21 in this row)  fmt 0%
        values: AI=0.08900074571, AJ=-0.08900074571
    AL:AM  =IFERROR((AL53-'Simple CEA'!S$40)/'Simple CEA'!S$40,"-")   <- as written in AL70  (pattern 12 of 21 in this row)  fmt 0%
        values: AL=0.08900074571, AM=-0.08900074571
    AO:AP  =IFERROR((AO53-'Simple CEA'!T$40)/'Simple CEA'!T$40,"-")   <- as written in AO70  (pattern 13 of 21 in this row)  fmt 0%
        values: AO=0.08900074571, AP=-0.08900074571
    AR:AS  =IFERROR((AR53-'Simple CEA'!U$40)/'Simple CEA'!U$40,"-")   <- as written in AR70  (pattern 14 of 21 in this row)  fmt 0%
        values: AR=0.08900074571, AS=-0.08900074571
    AU:AV  =IFERROR((AU53-'Simple CEA'!V$40)/'Simple CEA'!V$40,"-")   <- as written in AU70  (pattern 15 of 21 in this row)  fmt 0%
        values: AU=0.08900074571, AV=-0.08900074571
    AX:AY  =IFERROR((AX53-'Simple CEA'!W$40)/'Simple CEA'!W$40,"-")   <- as written in AX70  (pattern 16 of 21 in this row)  fmt 0%
        values: AX=0.08900074571, AY=-0.08900074571
    BA:BB  =IFERROR((BA53-'Simple CEA'!X$40)/'Simple CEA'!X$40,"-")   <- as written in BA70  (pattern 17 of 21 in this row)  fmt 0%
        values: BA=0.08900074571, BB=-0.08900074571
    BD:BE  =IFERROR((BD53-'Simple CEA'!Y$40)/'Simple CEA'!Y$40,"-")   <- as written in BD70  (pattern 18 of 21 in this row)  fmt 0%
        values: BD=0.08900074571, BE=-0.101715138
    BG:BH  =IFERROR((BG53-'Simple CEA'!Z$40)/'Simple CEA'!Z$40,"-")   <- as written in BG70  (pattern 19 of 21 in this row)  fmt 0%
        values: BG=0.101715138, BH=-0.1014329977
    BJ:BK  =IFERROR((BJ53-'Simple CEA'!AA$40)/'Simple CEA'!AA$40,"-")   <- as written in BJ70  (pattern 20 of 21 in this row)  fmt 0%
        values: BJ=0.1014329977, BK=-0.09871194379
    BM  =IFERROR((BM53-'Simple CEA'!AB$40)/'Simple CEA'!AB$40,"-")   <- as written in BM70  (pattern 21 of 21 in this row)  fmt 0%
        values: BM=0.09871194379
[71] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  =IFERROR((F54-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in F71  (pattern 1 of 21 in this row)  fmt 0%
        values: F=-0.06956521739
    H:I  =IFERROR((H54-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in H71  (pattern 2 of 21 in this row)  fmt 0%
        values: H=0.06956521739, I=-0.06956521739
    K:L  =IFERROR((K54-'Simple CEA'!J$40)/'Simple CEA'!J$40,"-")   <- as written in K71  (pattern 3 of 21 in this row)  fmt 0%
        values: K=0.06956521739, L=-0.06956521739
    N:O  =IFERROR((N54-'Simple CEA'!K$40)/'Simple CEA'!K$40,"-")   <- as written in N71  (pattern 4 of 21 in this row)  fmt 0%
        values: N=0.06956521739, O=-
    Q:R  =IFERROR((Q54-'Simple CEA'!L$40)/'Simple CEA'!L$40,"-")   <- as written in Q71  (pattern 5 of 21 in this row)
        values: Q=-, R=-
    T:U  =IFERROR((T54-'Simple CEA'!M$40)/'Simple CEA'!M$40,"-")   <- as written in T71  (pattern 6 of 21 in this row)
        values: T=-, U=-
    W:X  =IFERROR((W54-'Simple CEA'!N$40)/'Simple CEA'!N$40,"-")   <- as written in W71  (pattern 7 of 21 in this row)
        values: W=-, X=-
    Z:AA  =IFERROR((Z54-'Simple CEA'!O$40)/'Simple CEA'!O$40,"-")   <- as written in Z71  (pattern 8 of 21 in this row)
        values: Z=-, AA=-0.06956521739
    AC:AD  =IFERROR((AC54-'Simple CEA'!P$40)/'Simple CEA'!P$40,"-")   <- as written in AC71  (pattern 9 of 21 in this row)  fmt 0%
        values: AC=0.06956521739, AD=-0.06956521739
    AF:AG  =IFERROR((AF54-'Simple CEA'!Q$40)/'Simple CEA'!Q$40,"-")   <- as written in AF71  (pattern 10 of 21 in this row)  fmt 0%
        values: AF=0.06956521739, AG=-0.06956521739
    AI:AJ  =IFERROR((AI54-'Simple CEA'!R$40)/'Simple CEA'!R$40,"-")   <- as written in AI71  (pattern 11 of 21 in this row)  fmt 0%
        values: AI=0.06956521739, AJ=-0.06956521739
    AL:AM  =IFERROR((AL54-'Simple CEA'!S$40)/'Simple CEA'!S$40,"-")   <- as written in AL71  (pattern 12 of 21 in this row)  fmt 0%
        values: AL=0.06956521739, AM=-0.06956521739
    AO:AP  =IFERROR((AO54-'Simple CEA'!T$40)/'Simple CEA'!T$40,"-")   <- as written in AO71  (pattern 13 of 21 in this row)  fmt 0%
        values: AO=0.06956521739, AP=-0.06956521739
    AR:AS  =IFERROR((AR54-'Simple CEA'!U$40)/'Simple CEA'!U$40,"-")   <- as written in AR71  (pattern 14 of 21 in this row)  fmt 0%
        values: AR=0.06956521739, AS=-0.06956521739
    AU:AV  =IFERROR((AU54-'Simple CEA'!V$40)/'Simple CEA'!V$40,"-")   <- as written in AU71  (pattern 15 of 21 in this row)  fmt 0%
        values: AU=0.06956521739, AV=-0.06956521739
    AX:AY  =IFERROR((AX54-'Simple CEA'!W$40)/'Simple CEA'!W$40,"-")   <- as written in AX71  (pattern 16 of 21 in this row)  fmt 0%
        values: AX=0.06956521739, AY=-0.06956521739
    BA:BB  =IFERROR((BA54-'Simple CEA'!X$40)/'Simple CEA'!X$40,"-")   <- as written in BA71  (pattern 17 of 21 in this row)  fmt 0%
        values: BA=0.06956521739, BB=-0.06956521739
    BD:BE  =IFERROR((BD54-'Simple CEA'!Y$40)/'Simple CEA'!Y$40,"-")   <- as written in BD71  (pattern 18 of 21 in this row)  fmt 0%
        values: BD=0.06956521739, BE=-0.06956521739
    BG:BH  =IFERROR((BG54-'Simple CEA'!Z$40)/'Simple CEA'!Z$40,"-")   <- as written in BG71  (pattern 19 of 21 in this row)  fmt 0%
        values: BG=0.06956521739, BH=-0.06956521739
    BJ:BK  =IFERROR((BJ54-'Simple CEA'!AA$40)/'Simple CEA'!AA$40,"-")   <- as written in BJ71  (pattern 20 of 21 in this row)  fmt 0%
        values: BJ=0.06956521739, BK=-0.06956521739
    BM  =IFERROR((BM54-'Simple CEA'!AB$40)/'Simple CEA'!AB$40,"-")   <- as written in BM71  (pattern 21 of 21 in this row)  fmt 0%
        values: BM=0.06956521739
[72] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F  =IFERROR((F55-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in F72  (pattern 1 of 21 in this row)  fmt 0%
        values: F=-0.3786038313
    H:I  =IFERROR((H55-'Simple CEA'!I$40)/'Simple CEA'!I$40,"-")   <- as written in H72  (pattern 2 of 21 in this row)  fmt 0%
        values: H=0.3786038313, I=-0.1687020247
    K:L  =IFERROR((K55-'Simple CEA'!J$40)/'Simple CEA'!J$40,"-")   <- as written in K72  (pattern 3 of 21 in this row)  fmt 0%
        values: K=0.1687020247, L=-0.2010880072
    N:O  =IFERROR((N55-'Simple CEA'!K$40)/'Simple CEA'!K$40,"-")   <- as written in N72  (pattern 4 of 21 in this row)  fmt 0%
        values: N=0.2010880072, O=-
    Q:R  =IFERROR((Q55-'Simple CEA'!L$40)/'Simple CEA'!L$40,"-")   <- as written in Q72  (pattern 5 of 21 in this row)  fmt 0%
        values: Q=-, R=-
    T:U  =IFERROR((T55-'Simple CEA'!M$40)/'Simple CEA'!M$40,"-")   <- as written in T72  (pattern 6 of 21 in this row)  fmt 0%
        values: T=-, U=-
    W:X  =IFERROR((W55-'Simple CEA'!N$40)/'Simple CEA'!N$40,"-")   <- as written in W72  (pattern 7 of 21 in this row)  fmt 0%
        values: W=-, X=-
    Z:AA  =IFERROR((Z55-'Simple CEA'!O$40)/'Simple CEA'!O$40,"-")   <- as written in Z72  (pattern 8 of 21 in this row)  fmt 0%
        values: Z=-, AA=-0.09730370377
    AC:AD  =IFERROR((AC55-'Simple CEA'!P$40)/'Simple CEA'!P$40,"-")   <- as written in AC72  (pattern 9 of 21 in this row)  fmt 0%
        values: AC=0.09730370377, AD=-0.1676581468
    AF:AG  =IFERROR((AF55-'Simple CEA'!Q$40)/'Simple CEA'!Q$40,"-")   <- as written in AF72  (pattern 10 of 21 in this row)  fmt 0%
        values: AF=0.1676581468, AG=-0.09890141618
    AI:AJ  =IFERROR((AI55-'Simple CEA'!R$40)/'Simple CEA'!R$40,"-")   <- as written in AI72  (pattern 11 of 21 in this row)  fmt 0%
        values: AI=0.09890141618, AJ=-0.05409141466
    AL:AM  =IFERROR((AL55-'Simple CEA'!S$40)/'Simple CEA'!S$40,"-")   <- as written in AL72  (pattern 12 of 21 in this row)  fmt 0%
        values: AL=0.05409141466, AM=-0.1655822442
    AO:AP  =IFERROR((AO55-'Simple CEA'!T$40)/'Simple CEA'!T$40,"-")   <- as written in AO72  (pattern 13 of 21 in this row)  fmt 0%
        values: AO=0.1655822442, AP=-0.08906937319
    AR:AS  =IFERROR((AR55-'Simple CEA'!U$40)/'Simple CEA'!U$40,"-")   <- as written in AR72  (pattern 14 of 21 in this row)  fmt 0%
        values: AR=0.08906937319, AS=-0.1439778639
    AU:AV  =IFERROR((AU55-'Simple CEA'!V$40)/'Simple CEA'!V$40,"-")   <- as written in AU72  (pattern 15 of 21 in this row)  fmt 0%
        values: AU=0.1439778639, AV=-0.1078404653
    AX:AY  =IFERROR((AX55-'Simple CEA'!W$40)/'Simple CEA'!W$40,"-")   <- as written in AX72  (pattern 16 of 21 in this row)  fmt 0%
        values: AX=0.1078404653, AY=-0.1435358788
    BA:BB  =IFERROR((BA55-'Simple CEA'!X$40)/'Simple CEA'!X$40,"-")   <- as written in BA72  (pattern 17 of 21 in this row)  fmt 0%
        values: BA=0.1435358788, BB=-0.1559404381
    BD:BE  =IFERROR((BD55-'Simple CEA'!Y$40)/'Simple CEA'!Y$40,"-")   <- as written in BD72  (pattern 18 of 21 in this row)  fmt 0%
        values: BD=0.1559404381, BE=-0.04604250371
    BG:BH  =IFERROR((BG55-'Simple CEA'!Z$40)/'Simple CEA'!Z$40,"-")   <- as written in BG72  (pattern 19 of 21 in this row)  fmt 0%
        values: BG=0.04604250371, BH=-0.402654088
    BJ:BK  =IFERROR((BJ55-'Simple CEA'!AA$40)/'Simple CEA'!AA$40,"-")   <- as written in BJ72  (pattern 20 of 21 in this row)  fmt 0%
        values: BJ=0.402654088, BK=-0.2167459651
    BM  =IFERROR((BM55-'Simple CEA'!AB$40)/'Simple CEA'!AB$40,"-")   <- as written in BM72  (pattern 21 of 21 in this row)  fmt 0%
        values: BM=0.2167459651
[74] A="Ratio of difference in cost-effectiveness value to difference in input value"
[76] C="Under-five mortality benefits"
[77] E="Cost per person under age five reached" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  =IFERROR(ABS(F60)/ABS(F9),"-")   <- as written in F77  fmt #,##0.0
        values: F=1.111111111, H=0.9090909091, I=1.25, K=0.8333333333, L=1.666666667, N=0.7142857143, O=-, Q=-, R=-, T=-, U=-, W=-, X=-, Z=-, AA=1.25, AC=0.8333333333, AD=1.428571429, AF=0.7692307692, AG=1.428571429, AI=0.7692307692, AJ=1.428571429, AL=0.7692307692, AM=1.428571429, AO=0.7692307692, AP=1.428571429, AR=0.7692307692, AS=1.428571429, AU=0.7692307692, AV=1.428571429, AX=0.7692307692, AY=1.428571429, BA=0.7692307692, BB=1.428571429, BD=0.7692307692, BE=1.333333333, BG=0.8, BH=1.25, BJ=0.8333333333, BK=1.428571429, BM=0.7692307692
[78] E="Malaria-attributable mortality rate among people under five" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  =IFERROR(ABS(F61)/ABS(F10),"-")   <- as written in F78  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=-, Q=-, R=-, T=-, U=-, W=-, X=-, Z=-, AA=1, AC=1, AD=1, AF=1, AG=1, AI=1, AJ=1, AL=1, AM=1, AO=1, AP=1, AR=1, AS=1, AU=1, AV=1, AX=1, AY=1, BA=1, BB=1, BD=1, BE=1, BG=1, BH=1, BJ=1, BK=1, BM=1
[79] E="Proportion of malaria mortality occurring during the SMC season" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  =IFERROR(ABS(F62)/ABS(F11),"-")   <- as written in F79  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=-, Q=-, R=-, T=-, U=-, W=-, X=-, Z=-, AA=1, AC=1, AD=1, AF=1, AG=1, AI=1, AJ=1, AL=1, AM=1, AO=1, AP=1, AR=1, AS=1, AU=1, AV=1, AX=1, AY=1, BA=1, BB=1, BD=1, BE=1, BG=1, BH=1, BJ=1, BK=1, BM=1
[80] E="Effect of LLIN distributions on deaths related to malaria" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  =IFERROR(ABS(F63)/ABS(F12),"-")   <- as written in F80  fmt #,##0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=-, Q=-, R=-, T=-, U=-, W=-, X=-, Z=-, AA=1, AC=1, AD=1, AF=1, AG=1, AI=1, AJ=1, AL=1, AM=1, AO=1, AP=1, AR=1, AS=1, AU=1, AV=1, AX=1, AY=1, BA=1, BB=1, BD=1, BE=1, BG=1, BH=1, BJ=1, BK=1, BM=1
[82] C="Percentage of program impact coming from different benefits"
[83] E="Adjustment to account for mortalities averted among people age 5 and older" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  =IFERROR(ABS(F66)/ABS(F15),"-")   <- as written in F83  fmt #,##0.0
        values: F=0.06417118223, H=0.06417118223, I=0.05228588463, K=0.05228588463, L=0.09472373635, N=0.09472373635, O=-, Q=-, R=-, T=-, U=-, W=-, X=-, Z=-, AA=0.1292258518, AC=0.1292258518, AD=0.02677650601, AF=0.02677650601, AG=0.08169892566, AI=0.08169892566, AJ=0.09977737335, AL=0.09977737335, AM=0.04931691476, AO=0.04931691476, AP=0.1387795288, AR=0.1387795288, AS=0.08374182857, AU=0.08374182857, AV=0.1614890409, AX=0.1614890409, AY=0.09334346786, BA=0.09334346786, BB=0.0311731466, BD=0.0311731466, BE=0.03475224085, BG=0.03475224085, BH=0.1253383, BJ=0.1253383, BK=0.03218369263, BM=0.03218369263
[84] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  =IFERROR(ABS(F67)/ABS(F16),"-")   <- as written in F84  fmt #,##0.0
        values: F=0.2191652674, H=0.2191652674, I=0.1956784504, K=0.1956784504, L=0.2757824332, N=0.2757824332, O=-, Q=-, R=-, T=-, U=-, W=-, X=-, Z=-, AA=0.252116312, AC=0.252116312, AD=0.2235912234, AF=0.2235912234, AG=0.2819617934, AI=0.2819617934, AJ=0.2823359719, AL=0.2823359719, AM=0.2607525449, AO=0.2607525449, AP=0.3004699389, AR=0.3004699389, AS=0.3027935056, AU=0.3027935056, AV=0.306031242, AX=0.306031242, AY=0.3057598028, BA=0.3057598028, BB=0.1958919388, BD=0.1958919388, BE=0.2424958542, BG=0.2424958542, BH=0.3046003384, BJ=0.3046003384, BK=0.282797879, BM=0.282797879
[86] C="Additional adjustments"
[87] E="Adjustment for additional program benefits and downsides" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  =IFERROR(ABS(F70)/ABS(F19),"-")   <- as written in F87  fmt #,##0.0
        values: F=0.1603694374, H=0.1603694374, I=0.1941982272, K=0.1941982272, L=0.1235758107, N=0.1235758107, O=-, Q=-, R=-, T=-, U=-, W=-, X=-, Z=-, AA=0.2193598751, AC=0.2193598751, AD=0.2542878449, AF=0.2542878449, AG=0.2542878449, AI=0.2542878449, AJ=0.2542878449, AL=0.2542878449, AM=0.2542878449, AO=0.2542878449, AP=0.2542878449, AR=0.2542878449, AS=0.2542878449, AU=0.2542878449, AV=0.2542878449, AX=0.2542878449, AY=0.2542878449, BA=0.2542878449, BB=0.2542878449, BD=0.2542878449, BE=0.2542878449, BG=0.2542878449, BH=0.2254066615, BJ=0.2254066615, BK=0.2193598751, BM=0.2193598751
[88] E="Adjustment for grantee-level factors" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  =IFERROR(ABS(F71)/ABS(F20),"-")   <- as written in F88  fmt #,##0.0
        values: F=0.08695652174, H=0.08695652174, I=0.08695652174, K=0.08695652174, L=0.08695652174, N=0.08695652174, O=-, Q=-, R=-, T=-, U=-, W=-, X=-, Z=-, AA=0.08695652174, AC=0.08695652174, AD=0.08695652174, AF=0.08695652174, AG=0.08695652174, AI=0.08695652174, AJ=0.08695652174, AL=0.08695652174, AM=0.08695652174, AO=0.08695652174, AP=0.08695652174, AR=0.08695652174, AS=0.08695652174, AU=0.08695652174, AV=0.08695652174, AX=0.08695652174, AY=0.08695652174, BA=0.08695652174, BB=0.08695652174, BD=0.08695652174, BE=0.08695652174, BG=0.08695652174, BH=0.08695652174, BJ=0.08695652174, BK=0.08695652174, BM=0.08695652174
[89] E="Adjustment for funging" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-" | BI="-" | BL="-"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BE,BG:BH,BJ:BK,BM  =IFERROR(ABS(F72)/ABS(F21),"-")   <- as written in F89  fmt #,##0.0
        values: F=0.7572076627, H=0.7572076627, I=0.2811700411, K=0.2811700411, L=0.2872685817, N=0.2872685817, O=-, Q=-, R=-, T=-, U=-, W=-, X=-, Z=-, AA=0.1144749456, AC=0.1144749456, AD=0.2235441957, AF=0.2235441957, AG=0.09890141618, AI=0.09890141618, AJ=0.07212188622, AL=0.07212188622, AM=0.2207763256, AO=0.2207763256, AP=0.08906937319, AR=0.08906937319, AS=0.1919704852, AU=0.1919704852, AV=0.1797341089, AX=0.1797341089, AY=0.1913811717, BA=0.1913811717, BB=0.2227720545, BD=0.2227720545, BE=0.05755312963, BG=0.05755312963, BH=0.8053081759, BJ=0.8053081759, BK=0.2709324564, BM=0.2709324564
```
