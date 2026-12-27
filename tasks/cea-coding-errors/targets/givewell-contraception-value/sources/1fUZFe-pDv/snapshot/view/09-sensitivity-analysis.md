# Sensitivity analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="Malaria Consortium"
[2] F="Burkina Faso" | I="Chad" | L="DRC" [note] | O="DRC" [note] | R="DRC" [note] | U="DRC" [note] | X="Mozambique" | AA="Nigeria" | AD="Nigeria" | AG="Nigeria" | AJ="Nigeria" | AM="Nigeria" | AP="Nigeria" | AS="Nigeria" | AV="Nigeria" | AY="Nigeria" | BB="Togo" | BE="Uganda"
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
[6] A="Sensitivity analysis results" [note]
[7] A="Cost-effectiveness estimate for the 25th and 75th percentile value"
[8] E="Monte Carlo sheet URL" | F="1KJc044yDKZ_DpBWvqMZVDvlo3r2TcD0bfpSktm05X9E"
[9] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-"
    E  =E28   <- as written in E9  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: E=Grant size
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F9; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=-, I=-, L=-, O=-, R=-, U=-, X=-, AA=-, AD=-, AG=-, AJ=-, AM=-, AP=-, AS=-, AV=-, AY=-, BB=-, BE=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H9; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=-, K=-, N=-, Q=-, T=-, W=-, Z=-, AC=-, AF=-, AI=-, AL=-, AO=-, AR=-, AU=-, AX=-, BA=-, BD=-, BG=-
[10] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-"
    E  =E29   <- as written in E10  (pattern 1 of 3 in this row)
        values: E=Cost per person under age five reached
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F10; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=19.13379278, I=8.494491403, L=-, O=-, R=-, U=-, X=-, AA=22.57027643, AD=19.22068233, AG=17.10207863, AJ=31.31886277, AM=22.32995959, AP=23.68448971, AS=25.85158326, AV=17.05089462, AY=31.8434418, BB=11.23131981, BE=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H10; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=15.60140027, K=6.973089958, N=-, Q=-, T=-, W=-, Z=-, AC=18.2748951, AF=15.56276701, AI=14.02513562, AL=25.35852556, AO=18.31243548, AR=19.42326353, AU=21.20046159, AX=13.98316044, BA=25.78327122, BD=8.13863754, BG=-
[11] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-"
    E  =E30   <- as written in E11  (pattern 1 of 3 in this row)
        values: E=Proportion of reached children who would…
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F11; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=-, I=-, L=-, O=-, R=-, U=-, X=-, AA=-, AD=-, AG=-, AJ=-, AM=-, AP=-, AS=-, AV=-, AY=-, BB=-, BE=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H11; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=-, K=-, N=-, Q=-, T=-, W=-, Z=-, AC=-, AF=-, AI=-, AL=-, AO=-, AR=-, AU=-, AX=-, BA=-, BD=-, BG=-
[12] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-"
    E  =E31   <- as written in E12  (pattern 1 of 3 in this row)
        values: E=Malaria-attributable mortality rate amon…
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F12; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=8.299166913, I=2.514699917, L=-, O=-, R=-, U=-, X=-, AA=8.915142679, AD=6.224436922, AG=5.86980762, AJ=12.40646387, AM=9.046324861, AP=8.897524821, AS=9.406911735, AV=5.84646312, AY=13.93221913, BB=3.723194869, BE=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H12; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=25.43293086, K=12.57349958, N=-, Q=-, T=-, W=-, Z=-, AC=30.70771367, AF=26.14263507, AI=23.47923048, AL=40.9952719, AO=31.66213701, AR=34.18522694, AU=37.00051949, AX=24.360263, BA=42.7918159, BD=16.38205742, BG=-
[13] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-"
    E  =E32   <- as written in E13  (pattern 1 of 3 in this row)
        values: E=Proportion of malaria mortality occurrin…
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F13; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=16.02443535, I=7.0667127, L=-, O=-, R=-, U=-, X=-, AA=18.80343118, AD=15.93286959, AG=14.29267332, AJ=26.14788723, AM=18.70345673, AP=19.83006269, AS=21.45797519, AV=14.21648577, AY=26.42164909, BB=9.323652003, BE=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H13; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=20.41823214, K=9.004359731, N=-, Q=-, T=-, W=-, Z=-, AC=23.9592107, AF=20.30155964, AI=18.21163213, AL=33.31746921, AO=23.8318239, AR=25.26733795, AU=27.34161355, AX=18.11455445, BA=33.66629481, BD=11.88013723, BG=-
[14] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-"
    E  =E33   <- as written in E14  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: E=Effect of SMC on under-five deaths relat…
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F14; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=15.18386574, I=6.75942528, L=-, O=-, R=-, U=-, X=-, AA=17.93284712, AD=15.15893096, AG=13.60227689, AJ=24.84701691, AM=17.7844636, AP=18.85436647, AS=20.56866481, AV=13.50532464, AY=25.2240315, BB=8.913325592, BE=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H14; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=19.26311326, K=8.575390281, N=-, Q=-, T=-, W=-, Z=-, AC=22.75062695, AF=19.23147957, AI=17.25661994, AL=31.52233488, AO=22.5623792, AR=23.91971866, AU=26.09457475, AX=17.13362081, BA=32.00063698, BD=11.30795038, BG=-
[15] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-"
    E  =E34   <- as written in E15  (pattern 1 of 3 in this row)
        values: E=Adjustment to account for mortalities av…
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F15; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=17.56965101, I=7.827267163, L=-, O=-, R=-, U=-, X=-, AA=20.95993391, AD=17.28441771, AG=15.27046305, AJ=28.8029316, AM=19.60835066, AP=21.5141083, AS=22.72309347, AV=15.32197332, AY=29.44267959, BB=9.966423511, BE=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H15; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=18.93428409, K=8.435210244, N=-, Q=-, T=-, W=-, Z=-, AC=21.58250621, AF=18.79470664, AI=17.26846756, AL=30.21484001, AO=22.93476729, AR=23.563071, AU=26.9240015, AX=17.05653633, BA=30.31721462, BD=11.4928127, BG=-
[16] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-"
    E  =E35   <- as written in E16  (pattern 1 of 3 in this row)
        values: E=Adjustment to account for developmental …
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F16; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=16.67891516, I=7.172878701, L=-, O=-, R=-, U=-, X=-, AA=19.44598691, AD=16.07040404, AG=14.46862514, AJ=26.50354713, AM=18.91157695, AP=20.01536793, AS=21.42370115, AV=14.39805162, AY=27.13761999, BB=9.242409393, BE=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H16; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=19.40819219, K=8.8327184, N=-, Q=-, T=-, W=-, Z=-, AC=23.23193127, AF=19.82016499, AI=17.81673675, AL=32.2942381, AO=23.21665138, AR=24.57171185, AU=27.36604161, AX=17.67565687, BA=32.42105042, BD=11.84397648, BG=-
[17] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-"
    E  =E36   <- as written in E17  (pattern 1 of 3 in this row)
        values: E=Adjustment for additional program benefi…
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=15.89422064, I=7.239676796, L=-, O=-, R=-, U=-, X=-, AA=19.33064096, AD=16.5553716, AG=14.64733625, AJ=26.98657062, AM=19.19494319, AP=20.54921232, AS=22.27518321, AV=14.59487028, AY=27.15373292, BB=9.558599005, BE=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H17; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=20.28405301, K=8.920316053, N=-, Q=-, T=-, W=-, Z=-, AC=23.13339001, AF=19.65109149, AI=17.52877944, AL=32.25224294, AO=22.81366199, AR=24.22468119, AU=26.44046138, AX=17.34636221, BA=32.49545088, BD=11.60103469, BG=-
[18] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-"
    E  =E37   <- as written in E18  (pattern 1 of 3 in this row)
        values: E=Adjustment for grantee-level factors
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F18; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=16.46866862, I=7.345368446, L=-, O=-, R=-, U=-, X=-, AA=19.38354184, AD=16.47012428, AG=14.68926664, AJ=26.8676499, AM=19.19854017, AP=20.38697018, AS=22.1871555, AV=14.63378665, AY=27.32691449, BB=9.674109486, BE=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H18; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=19.04809864, K=8.495847841, N=-, Q=-, T=-, W=-, Z=-, AC=22.41951827, AF=19.0497823, AI=16.98999515, AL=31.07583603, AO=22.20554044, AR=23.58011009, AU=25.66225215, AX=16.92582552, BA=31.60703363, BD=11.18933145, BG=-
[19] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-"
    E  =E38   <- as written in E19  (pattern 1 of 3 in this row)
        values: E=Adjustment for leverage
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F19; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=-, I=-, L=-, O=-, R=-, U=-, X=-, AA=-, AD=-, AG=-, AJ=-, AM=-, AP=-, AS=-, AV=-, AY=-, BB=-, BE=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H19; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=-, K=-, N=-, Q=-, T=-, W=-, Z=-, AC=-, AF=-, AI=-, AL=-, AO=-, AR=-, AU=-, AX=-, BA=-, BD=-, BG=-
[20] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-"
    E  =E39   <- as written in E20  (pattern 1 of 3 in this row)
        values: E=Adjustment for funging
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F20; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=11.17936835, I=6.165969927, L=-, O=-, R=-, U=-, X=-, AA=16.94848276, AD=15.39676562, AG=14.92099654, AJ=22.75338798, AM=18.07354951, AP=17.35108184, AS=21.33750419, AV=12.80917196, AY=23.47888483, BB=4.70231417, BE=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H20; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=24.0125357, K=9.463252153, N=-, Q=-, T=-, W=-, Z=-, AC=23.07063377, AF=18.54763775, AI=16.85003227, AL=32.05492182, AO=21.76659977, AR=24.07946678, AU=27.22251312, AX=17.18991361, BA=32.56419956, BD=15.31236258, BG=-
[21] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-"
    E  =E40   <- as written in E21  (pattern 1 of 3 in this row)
        values: E=Moral value of averting the death of a p…
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F21; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=-, I=-, L=-, O=-, R=-, U=-, X=-, AA=-, AD=-, AG=-, AJ=-, AM=-, AP=-, AS=-, AV=-, AY=-, BB=-, BE=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H21; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=-, K=-, N=-, Q=-, T=-, W=-, Z=-, AC=-, AF=-, AI=-, AL=-, AO=-, AR=-, AU=-, AX=-, BA=-, BD=-, BG=-
[22] E="Units of value per dollar spent, benchmark" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E22 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E22 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F22; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=-, I=-, L=-, O=-, R=-, U=-, X=-, AA=-, AD=-, AG=-, AJ=-, AM=-, AP=-, AS=-, AV=-, AY=-, BB=-, BE=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E22 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E22 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H22; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=-, K=-, N=-, Q=-, T=-, W=-, Z=-, AC=-, AF=-, AI=-, AL=-, AO=-, AR=-, AU=-, AX=-, BA=-, BD=-, BG=-
[24] A="Final cost-effectiveness estimate, 25th and 75th percentiles"
[25] E="Final cost-effectiveness estimate" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-" | AK="-" | AN="-" | AQ="-" | AT="-" | AW="-" | AZ="-" | BC="-" | BF="-"
    F,I,L,O,R,U,X,AA,AD,AG,AJ,AM,AP,AS,AV,AY,BB,BE  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!B1:B10"), IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A10")="25th Pctl"), "-")   <- Google-only formula recovered from the export wrapper, as in F25; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=7.937644812, I=3.836854178, L=-, O=-, R=-, U=-, X=-, AA=10.81420735, AD=9.200599142, AG=7.657714296, AJ=14.46583736, AM=11.02521947, AP=11.41451696, AS=11.96514299, AV=8.156339344, AY=16.04352188, BB=3.296611727, BE=-
    H,K,N,Q,T,W,Z,AC,AF,AI,AL,AO,AR,AU,AX,BA,BD,BG  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!B1:B10"), IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A10")="75th Pctl"), "-")   <- Google-only formula recovered from the export wrapper, as in H25; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=24.64607981, K=11.05602168, N=-, Q=-, T=-, W=-, Z=-, AC=29.16706084, AF=25.33412088, AI=21.80719302, AL=40.39761059, AO=28.85151304, AR=30.42690581, AU=33.41076899, AX=22.00736544, BA=40.22548772, BD=15.16648318, BG=-
[27] A="GiveWell's 25th and 75th percentile values for key inputs" [note]
[28] E="Grant size" | F="-" | H:I="-" | K:AA="-" | AC:AD="-" | AF:AG="-" | AI:AJ="-" | AL:AM="-" | AO:AP="-" | AR:AS="-" | AU:AV="-" | AX:AY="-" | BA:BB="-" | BD:BG="-"
    G,J,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC  entered values: G=1000000, J=1000000, AB=1000000, AE=1000000, AH=1000000, AK=1000000, AN=1000000, AQ=1000000, AT=1000000, AW=1000000, AZ=1000000, BC=1000000  fmt "$"#,##0
[29]
    E:BG  ='Confidence intervals'!E9   <- as written in E29
        values: E=Cost per person under age five reached, F=5.3, G=5.688830152, H=6.5, I=6.05, J=6.475448975, K=7.37, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=4.68, AB=5.042736685, AC=5.78, AD=4.68, AE=5.042736685, AF=5.78, AG=5.88, AH=6.303420857, AI=7.17, AJ=4.68, AK=5.042736685, AL=5.78, AM=5.88, AN=6.303420857, AO=7.17, AP=5.88, AQ=6.303420857, AR=7.17, AS=5.88, AT=6.303420857, AU=7.17, AV=5.88, AW=6.303420857, AX=7.17, AY=4.68, AZ=5.042736685, BA=5.78, BB=5, BC=5.373569829, BD=6.9, BE=-, BF=-, BG=-
[30] F="-" | H:I="-" | K:L="-" | N:O="-" | Q:R="-" | T:U="-" | W:X="-" | Z:AA="-" | AC:AD="-" | AF:AG="-" | AI:AJ="-" | AL:AM="-" | AO:AP="-" | AR:AS="-" | AU:AV="-" | AX:AY="-" | BA:BB="-" | BD:BE="-" | BG="-"
    E  ='Simple CEA'!E12   <- as written in E30  (pattern 1 of 3 in this row)
        values: E=Proportion of reached children who would…
    G  ='Simple CEA'!I12   <- as written in G30  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0
    J,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC  entered values: J=0, AB=0, AE=0, AH=0, AK=0, AN=0, AQ=0, AT=0, AW=0, AZ=0, BC=0  fmt 0%
    M,P,S,V,Y,BF  ='Confidence intervals'!M10   <- as written in M30  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: M=-, P=-, S=-, V=-, Y=-, BF=-
[31]
    E:BG  ='Confidence intervals'!E10   <- as written in E31
        values: E=Malaria-attributable mortality rate amon…, F=0.0031, G=0.006730294518, H=0.0095, I=0.0007, J=0.002245654081, K=0.0035, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=0.0018, AB=0.004261027438, AC=0.0062, AD=0.001, AE=0.002874568801, AF=0.0042, AG=0.0011, AH=0.003042403195, AI=0.0044, AJ=0.0023, AK=0.005477765772, AL=0.0076, AM=0.0016, AN=0.003703092873, AO=0.0056, AP=0.0019, AQ=0.004754051306, AR=0.0073, AS=0.0015, AT=0.00390283285, AU=0.0059, AV=0.0012, AW=0.003299604583, AX=0.005, AY=0.0028, AZ=0.006010187767, BA=0.0086, BB=0.001, BC=0.002798551529, BD=0.0044, BE=-, BF=-, BG=-
[32]
    E:BG  ='Confidence intervals'!E11   <- as written in E32
        values: E=Proportion of malaria mortality occurrin…, F=0.62, G=0.7, H=0.79, I=0.62, J=0.7, K=0.79, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=0.62, AB=0.7, AC=0.79, AD=0.62, AE=0.7, AF=0.79, AG=0.62, AH=0.7, AI=0.79, AJ=0.62, AK=0.7, AL=0.79, AM=0.62, AN=0.7, AO=0.79, AP=0.62, AQ=0.7, AR=0.79, AS=0.62, AT=0.7, AU=0.79, AV=0.62, AW=0.7, AX=0.79, AY=0.62, AZ=0.7, BA=0.79, BB=0.62, BC=0.7, BD=0.79, BE=-, BF=-, BG=-
[33]
    E:BG  ='Confidence intervals'!E12   <- as written in E33
        values: E=Effect of SMC on under-five deaths relat…, F=0.67, G=0.7936949983, H=0.85, I=0.67, J=0.7936949983, K=0.85, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=0.67, AB=0.7936949983, AC=0.85, AD=0.67, AE=0.7936949983, AF=0.85, AG=0.67, AH=0.7936949983, AI=0.85, AJ=0.67, AK=0.7936949983, AL=0.85, AM=0.67, AN=0.7936949983, AO=0.85, AP=0.67, AQ=0.7936949983, AR=0.85, AS=0.67, AT=0.7936949983, AU=0.85, AV=0.67, AW=0.7936949983, AX=0.85, AY=0.67, AZ=0.7936949983, BA=0.85, BB=0.67, BC=0.7936949983, BD=0.85, BE=-, BF=-, BG=-
[34]
    E:BG  ='Confidence intervals'!E15   <- as written in E34
        values: E=Adjustment to account for mortalities av…, F=0.03, G=0.05647913709, H=0.11, I=0.03, J=0.05532441274, K=0.11, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=0.01, AB=0.02341801524, AC=0.04, AD=0.03, AE=0.07413378817, AF=0.12, AG=0.07, AH=0.1285258975, AI=0.21, AJ=0.02, AK=0.04165347302, AL=0.07, AM=0.12, AN=0.1992293824, AO=0.31, AP=0.05, AQ=0.08985842305, AR=0.15, AS=0.19, AT=0.2752772144, AU=0.41, AV=0.06, AW=0.1095401963, AX=0.18, AY=0.01, AZ=0.02391752554, BA=0.04, BB=0.11, BC=0.1768368614, BD=0.28, BE=-, BF=-, BG=-
[35]
    E:BG  ='Confidence intervals'!E16   <- as written in E35
        values: E=Adjustment to account for developmental …, F=0.1, G=0.1888416074, H=0.28, I=0.21, J=0.3532796077, K=0.49, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=0.13, AB=0.235253093, AC=0.35, AD=0.2, AE=0.3440714016, AF=0.48, AG=0.21, AH=0.3463852551, AI=0.49, AJ=0.19, AK=0.3223840552, AL=0.45, AM=0.23, AN=0.3672724892, AO=0.51, AP=0.23, AQ=0.3692348349, AR=0.51, AS=0.37, AT=0.5577321908, AU=0.75, AV=0.23, AW=0.3726536057, AX=0.51, AY=0.13, AZ=0.2434428711, BA=0.35, BB=0.35, BC=0.541345499, BD=0.73, BE=-, BF=-, BG=-
[36]
    E:BG  ='Confidence intervals'!E19   <- as written in E36
        values: E=Adjustment for additional program benefi…, F=0.05, G=0.191, H=0.34, I=0.12, J=0.241, K=0.38, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=0.22, AB=0.341, AC=0.46, AD=0.23, AE=0.341, AF=0.46, AG=0.22, AH=0.341, AI=0.46, AJ=0.23, AK=0.341, AL=0.47, AM=0.22, AN=0.341, AO=0.45, AP=0.23, AQ=0.341, AR=0.45, AS=0.23, AT=0.341, AU=0.46, AV=0.22, AW=0.341, AX=0.45, AY=0.22, AZ=0.341, BA=0.46, BB=0.17, BC=0.291, BD=0.42, BE=-, BF=-, BG=-
[37]
    E:F,H:I,K:AA,AC:AD,AF:AG,AI:AJ,AL:AM,AO:AP,AR:AS,AU:AV,AX:AY,BA:BB,BD:BG  ='Confidence intervals'!E20   <- as written in E37
        values: E=Adjustment for grantee-level factors, F=-0.17, H=-0.04, I=-0.17, K=-0.04, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-0.17, AC=-0.04, AD=-0.17, AF=-0.04, AG=-0.17, AI=-0.04, AJ=-0.17, AL=-0.04, AM=-0.17, AO=-0.04, AP=-0.17, AR=-0.04, AS=-0.17, AU=-0.04, AV=-0.17, AX=-0.04, AY=-0.17, BA=-0.04, BB=-0.17, BD=-0.04, BE=-, BF=-, BG=-
    G,J,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC  entered values: G=-0.08, J=-0.08, AB=-0.08, AE=-0.08, AH=-0.08, AK=-0.08, AN=-0.08, AQ=-0.08, AT=-0.08, AW=-0.08, AZ=-0.08, BC=-0.08  fmt 0%
[38] F="-" | H:I="-" | K="-" | M:N="-" | P:Q="-" | S:T="-" | V:W="-" | Y:AA="-" | AC:AD="-" | AF:AG="-" | AI:AJ="-" | AL:AM="-" | AO:AP="-" | AR:AS="-" | AU:AV="-" | AX:AY="-" | BA:BB="-" | BD="-" | BF:BG="-"
    E  ='Simple CEA'!E36   <- as written in E38  (pattern 1 of 3 in this row)
        values: E=Adjustment for leverage
    G,J,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC  =INDEX('Simple CEA'!$A:$Z, MATCH("Adjustment for leverage", 'Simple CEA'!$E:$E, 0), MATCH(1, ('Simple CEA'!$A$2:$Z$2 = F2) * ('Simple CEA'!$A$3:$Z$3 = F3), 0))   <- as written in G38  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.002836339751, J=-0.008995253969, AB=-0.005587138932, AE=-0.008158529823, AH=-0.009155407931, AK=-0.003988673437, AN=-0.006970331038, AQ=-0.005302869423, AT=-0.004852275773, AW=-0.007486122481, AZ=-0.003933090646, BC=-0.002834737873
    L,O,R,U,X,BE  ='Confidence intervals'!L21   <- as written in L38  (pattern 3 of 3 in this row)  fmt 0%
        values: L=-, O=-, R=-, U=-, X=-, BE=-
[39]
    E:BG  ='Confidence intervals'!E21   <- as written in E39
        values: E=Adjustment for funging, F=-0.64, G=-0.426621249, H=-0.23, I=-0.43, J=-0.2598473716, K=-0.13, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-0.33, AB=-0.1637379572, AC=-0.09, AD=-0.21, AE=-0.07646619323, AF=-0.05, AG=-0.14, AH=-0.07359063388, AI=-0.03, AJ=-0.36, AK=-0.1741124306, AL=-0.1, AM=-0.21, AN=-0.07989362945, AO=-0.05, AP=-0.35, AQ=-0.1655829432, AR=-0.1, AS=-0.27, AT=-0.1685074178, AU=-0.07, AV=-0.32, AW=-0.1514130403, AX=-0.09, AY=-0.35, AZ=-0.1744731779, BA=-0.1, BB=-0.78, BC=-0.5115769106, BD=-0.29, BE=-, BF=-, BG=-
[40] F="-" | H:I="-" | K:AA="-" | AC:AD="-" | AF:AG="-" | AI:AJ="-" | AL:AM="-" | AO:AP="-" | AR:AS="-" | AU:AV="-" | AX:AY="-" | BA:BB="-" | BD:BG="-"
    E  ='Simple CEA'!E21   <- as written in E40  (pattern 1 of 2 in this row)
        values: E=Moral value of averting the death of a p…
    G,J,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC  =FILTER('Simple CEA'!$H:$H,'Simple CEA'!$E:$E=$E$40)   <- Google-only formula recovered from the export wrapper, as in G40; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=116.25262, J=116.25262, AB=116.25262, AE=116.25262, AH=116.25262, AK=116.25262, AN=116.25262, AQ=116.25262, AT=116.25262, AW=116.25262, AZ=116.25262, BC=116.25262
[41] E="Units of value per dollar spent, benchmark" | F="-" | H:I="-" | K:AA="-" | AC:AD="-" | AF:AG="-" | AI:AJ="-" | AL:AM="-" | AO:AP="-" | AR:AS="-" | AU:AV="-" | AX:AY="-" | BA:BB="-" | BD:BG="-"
    G,J,AB,AE,AH,AK,AN,AQ,AT,AW,AZ,BC  ='Main CEA'!$H$133   <- as written in G41  fmt #,##0.000
        values: G=0.00333, J=0.00333, AB=0.00333, AE=0.00333, AH=0.00333, AK=0.00333, AN=0.00333, AQ=0.00333, AT=0.00333, AW=0.00333, AZ=0.00333, BC=0.00333
```
