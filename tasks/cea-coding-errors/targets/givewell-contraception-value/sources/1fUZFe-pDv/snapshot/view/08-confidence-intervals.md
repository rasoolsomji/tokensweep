# Confidence intervals

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="Malaria Consortium"
[2] F="Burkina Faso" | I="Chad" | L="DRC" [note] | O="DRC" [note] | R="DRC" [note] | U="DRC" [note] | X="Mozambique" [note] | AA="Nigeria" | AD="Nigeria" | AG="Nigeria" | AJ="Nigeria" | AM="Nigeria" | AP="Nigeria" | AS="Nigeria" | AV="Nigeria" | AY="Nigeria" | BB="Togo" | BE="Uganda" [note]
[3] A="Simple CEA" | L="Haut-Katanga" | O="Haut-Lomami" | R="Lualaba" | U="Tanganyika" | X="Nampula" | AA="Bauchi" | AD="Borno" | AG="FCT (Abuja)" | AJ="Kebbi" | AM="Kogi" | AP="Nasarawa" | AS="Oyo" | AV="Plateau" | AY="Sokoto" | BE="Karamoja"
[4] F="25th" | G="Best guess" | H="75th" | I="25th" | J="Best guess" | K="75th" | L="25th" | M="Best guess" | N="75th" | O="25th" | P="Best guess" | Q="75th" | R="25th" | S="Best guess" | T="75th" | U="25th" | V="Best guess" | W="75th" | X="25th" | Y="Best guess" | Z="75th" | AA="25th" | AB="Best guess" | AC="75th" | AD="25th" | AE="Best guess" | AF="75th" | AG="25th" | AH="Best guess" | AI="75th" | AJ="25th" | AK="Best guess" | AL="75th" | AM="25th" | AN="Best guess" | AO="75th" | AP="25th" | AQ="Best guess" | AR="75th" | AS="25th" | AT="Best guess" | AU="75th" | AV="25th" | AW="Best guess" | AX="75th" | AY="25th" | AZ="Best guess" | BA="75th" | BB="25th" | BC="Best guess" | BD="75th" | BE="25th" | BF="Best guess" | BG="75th"
[5] A="Final cost-effectiveness estimate (pulled from "Main calcs" sheet)"
    F  ='Main CEA'!I191   <- as written in F5  (pattern 1 of 18 in this row)  fmt #,##0.0
        values: F=18.0174674
    I  ='Main CEA'!J191   <- as written in I5  (pattern 2 of 18 in this row)  fmt #,##0.0
        values: I=8.019128417
    L  ='Main CEA'!K191   <- as written in L5  (pattern 3 of 18 in this row)  fmt #,##0.0
        values: L=7.852125556
    O  ='Main CEA'!L191   <- as written in O5  (pattern 4 of 18 in this row)  fmt #,##0.0
        values: O=9.246029712
    R  ='Main CEA'!M191   <- as written in R5  (pattern 5 of 18 in this row)  fmt #,##0.0
        values: R=9.101271824
    U  ='Main CEA'!N191   <- as written in U5  (pattern 6 of 18 in this row)  fmt #,##0.0
        values: U=12.5733096
    X  ='Main CEA'!O191   <- as written in X5  (pattern 7 of 18 in this row)  fmt #,##0.0
        values: X=11.49583583
    AA  ='Main CEA'!P191   <- as written in AA5  (pattern 8 of 18 in this row)  fmt #,##0.0
        values: AA=21.23317512
    AD  ='Main CEA'!Q191   <- as written in AD5  (pattern 9 of 18 in this row)  fmt #,##0.0
        values: AD=18.02657078
    AG  ='Main CEA'!R191   <- as written in AG5  (pattern 10 of 18 in this row)  fmt #,##0.0
        values: AG=16.09673298
    AJ  ='Main CEA'!S191   <- as written in AJ5  (pattern 11 of 18 in this row)  fmt #,##0.0
        values: AJ=29.42816881
    AM  ='Main CEA'!T191   <- as written in AM5  (pattern 12 of 18 in this row)  fmt #,##0.0
        values: AM=21.04785894
    AP  ='Main CEA'!U191   <- as written in AP5  (pattern 13 of 18 in this row)  fmt #,##0.0
        values: AP=22.32938367
    AS  ='Main CEA'!V191   <- as written in AS5  (pattern 14 of 18 in this row)  fmt #,##0.0
        values: AS=24.33012971
    AV  ='Main CEA'!W191   <- as written in AV5  (pattern 15 of 18 in this row)  fmt #,##0.0
        values: AV=16.04591397
    AY  ='Main CEA'!X191   <- as written in AY5  (pattern 16 of 18 in this row)  fmt #,##0.0
        values: AY=29.83296948
    BB  ='Main CEA'!Y191   <- as written in BB5  (pattern 17 of 18 in this row)  fmt #,##0.0
        values: BB=10.567669
    BE  ='Main CEA'!Z191   <- as written in BE5  (pattern 18 of 18 in this row)  fmt #,##0.0
        values: BE=10.36078258
    G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z,AB:AC,AE:AF,AH:AI,AK:AL,AN:AO,AQ:AR,AT:AU,AW:AX,AZ:BA,BC:BD  EMPTY (no value, no formula)
[6] A="GiveWell's 25th and 75th percentile values for key inputs" [note]
[8] C="Under-five mortality benefits"
[9] E="Cost per person under age five reached" | L:Z="-" | BE:BG="-"
    F,H:I,K,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD  entered values: F=5.3, H=6.5, I=6.05, K=7.37, AA=4.68, AC=5.78, AD=4.68, AF=5.78, AG=5.88, AI=7.17, AJ=4.68, AL=5.78, AM=5.88, AO=7.17, AP=5.88, AR=7.17, AS=5.88, AU=7.17, AV=5.88, AX=7.17, AY=4.68, BA=5.78, BB=5, BD=6.9  fmt "$"#,##0.00
    G,J,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E9,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Z$2,0)),INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E9,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Z$3,0)))   <- as written in G9  fmt "$"#,##0.00
        values: G=5.688830152, J=6.475448975, AB=5.042736685, AE=5.042736685, AH=6.303420857, AK=5.042736685, AN=6.303420857, AQ=6.303420857, AT=6.303420857, AW=6.303420857, AZ=5.042736685, BC=5.373569829
[10] E="Malaria-attributable mortality rate among people under age five" | L:Z="-" | BE:BG="-"
    F,H:I,K,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD  entered values: F=0.0031, H=0.0095, I=0.0007, K=0.0035, AA=0.0018, AC=0.0062, AD=0.001, AF=0.0042, AG=0.0011, AI=0.0044, AJ=0.0023, AL=0.0076, AM=0.0016, AO=0.0056, AP=0.0019, AR=0.0073, AS=0.0015, AU=0.0059, AV=0.0012, AX=0.005, AY=0.0028, BA=0.0086, BB=0.001, BD=0.0044  fmt 0.00%
    G,J,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E10,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Z$2,0)),INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E10,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Z$3,0)))   <- as written in G10  fmt 0.00%
        values: G=0.006730294518, J=0.002245654081, AB=0.004261027438, AE=0.002874568801, AH=0.003042403195, AK=0.005477765772, AN=0.003703092873, AQ=0.004754051306, AT=0.00390283285, AW=0.003299604583, AZ=0.006010187767, BC=0.002798551529
[11] E="Proportion of malaria mortality occurring during the SMC season" | L:Z="-" | BE:BG="-"
    F,H:I,K,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD  entered values: F=0.62, H=0.79, I=0.62, K=0.79, AA=0.62, AC=0.79, AD=0.62, AF=0.79, AG=0.62, AI=0.79, AJ=0.62, AL=0.79, AM=0.62, AO=0.79, AP=0.62, AR=0.79, AS=0.62, AU=0.79, AV=0.62, AX=0.79, AY=0.62, BA=0.79, BB=0.62, BD=0.79  fmt 0%
    G,J,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E11,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Z$2,0)),INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E11,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Z$3,0)))   <- as written in G11  fmt 0%
        values: G=0.7, J=0.7, AB=0.7, AE=0.7, AH=0.7, AK=0.7, AN=0.7, AQ=0.7, AT=0.7, AW=0.7, AZ=0.7, BC=0.7
[12] E="Effect of SMC on under-five deaths related to malaria" | L:Z="-" | BE:BG="-"
    F,H:I,K,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD  entered values: F=0.67, H=0.85, I=0.67, K=0.85, AA=0.67, AC=0.85, AD=0.67, AF=0.85, AG=0.67, AI=0.85, AJ=0.67, AL=0.85, AM=0.67, AO=0.85, AP=0.67, AR=0.85, AS=0.67, AU=0.85, AV=0.67, AX=0.85, AY=0.67, BA=0.85, BB=0.67, BD=0.85  fmt 0%
    G,J,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E12,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Z$2,0)),INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E12,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Z$3,0)))   <- as written in G12  fmt 0%
        values: G=0.7936949983, J=0.7936949983, AB=0.7936949983, AE=0.7936949983, AH=0.7936949983, AK=0.7936949983, AN=0.7936949983, AQ=0.7936949983, AT=0.7936949983, AW=0.7936949983, AZ=0.7936949983, BC=0.7936949983
[14] C="Adjustments for other benefits"
[15] E="Adjustment to account for mortalities averted among people age 5 and older" | L:Z="-" | BE:BG="-"
    F,H:I,K,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD  entered values: F=0.03, H=0.11, I=0.03, K=0.11, AA=0.01, AC=0.04, AD=0.03, AF=0.12, AG=0.07, AI=0.21, AJ=0.02, AL=0.07, AM=0.12, AO=0.31, AP=0.05, AR=0.15, AS=0.19, AU=0.41, AV=0.06, AX=0.18, AY=0.01, BA=0.04, BB=0.11, BD=0.28  fmt 0%
    G,J,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E15,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Z$2,0)),INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E15,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Z$3,0)))   <- as written in G15  fmt 0%
        values: G=0.05647913709, J=0.05532441274, AB=0.02341801524, AE=0.07413378817, AH=0.1285258975, AK=0.04165347302, AN=0.1992293824, AQ=0.08985842305, AT=0.2752772144, AW=0.1095401963, AZ=0.02391752554, BC=0.1768368614
[16] E="Adjustment to account for developmental benefits (long-term income increases)" | L:Z="-" | BE:BG="-"
    F,H:I,K,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD  entered values: F=0.1, H=0.28, I=0.21, K=0.49, AA=0.13, AC=0.35, AD=0.2, AF=0.48, AG=0.21, AI=0.49, AJ=0.19, AL=0.45, AM=0.23, AO=0.51, AP=0.23, AR=0.51, AS=0.37, AU=0.75, AV=0.23, AX=0.51, AY=0.13, BA=0.35, BB=0.35, BD=0.73  fmt 0%
    G,J,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E16,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Z$2,0)),INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E16,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Z$3,0)))   <- as written in G16  fmt 0%
        values: G=0.1888416074, J=0.3532796077, AB=0.235253093, AE=0.3440714016, AH=0.3463852551, AK=0.3223840552, AN=0.3672724892, AQ=0.3692348349, AT=0.5577321908, AW=0.3726536057, AZ=0.2434428711, BC=0.541345499
[18] C="Additional adjustments"
[19] E="Adjustment for additional program benefits and downsides" | L:Z="-" | BE:BG="-"
    F,H:I,K,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD  entered values: F=0.05, H=0.34, I=0.12, K=0.38, AA=0.22, AC=0.46, AD=0.23, AF=0.46, AG=0.22, AI=0.46, AJ=0.23, AL=0.47, AM=0.22, AO=0.45, AP=0.23, AR=0.45, AS=0.23, AU=0.46, AV=0.22, AX=0.45, AY=0.22, BA=0.46, BB=0.17, BD=0.42  fmt 0%
    G,J,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E19,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Z$2,0)),INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E19,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Z$3,0)))   <- as written in G19  fmt 0%
        values: G=0.191, J=0.241, AB=0.341, AE=0.341, AH=0.341, AK=0.341, AN=0.341, AQ=0.341, AT=0.341, AW=0.341, AZ=0.341, BC=0.291
[20] E="Adjustment for grantee-level factors" | L:Z="-" | BE:BG="-"
    F,H:I,K,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD  entered values: F=-0.17, H=-0.04, I=-0.17, K=-0.04, AA=-0.17, AC=-0.04, AD=-0.17, AF=-0.04, AG=-0.17, AI=-0.04, AJ=-0.17, AL=-0.04, AM=-0.17, AO=-0.04, AP=-0.17, AR=-0.04, AS=-0.17, AU=-0.04, AV=-0.17, AX=-0.04, AY=-0.17, BA=-0.04, BB=-0.17, BD=-0.04  fmt 0%
    G,J,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E20,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Z$2,0)),INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E20,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Z$3,0)))   <- as written in G20  fmt 0%
        values: G=-, J=-, AB=-, AE=-, AH=-, AK=-, AN=-, AQ=-, AT=-, AW=-, AZ=-, BC=-
[21] E="Adjustment for funging" | L:Z="-" | BE:BG="-"
    F,H:I,K,AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD  entered values: F=-0.64, H=-0.23, I=-0.43, K=-0.13, AA=-0.33, AC=-0.09, AD=-0.21, AF=-0.05, AG=-0.14, AI=-0.03, AJ=-0.36, AL=-0.1, AM=-0.21, AO=-0.05, AP=-0.35, AR=-0.1, AS=-0.27, AU=-0.07, AV=-0.32, AX=-0.09, AY=-0.35, BA=-0.1, BB=-0.78, BD=-0.29  fmt 0%
    G,J,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E21,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Z$2,0)),INDEX('Simple CEA'!$H$7:$Z$39,MATCH($E21,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Z$3,0)))   <- as written in G21  fmt 0%
        values: G=-0.426621249, J=-0.2598473716, AB=-0.1637379572, AE=-0.07646619323, AH=-0.07359063388, AK=-0.1741124306, AN=-0.07989362945, AQ=-0.1655829432, AT=-0.1685074178, AW=-0.1514130403, AZ=-0.1744731779, BC=-0.5115769106
```
