# Sensitivity analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="Against Malaria Foundation"
[2] F="Chad" | I="Cote d'Ivoire" | L="DRC" | P="Ghana" | R="Guinea" | U="Nigeria" | X="Nigeria" | AA="South Sudan" | AD="Togo" | AG="Uganda"
[3] A="Simple CEA" | U="GF states" | X="PMI states"
[4] F="25th" | G="Best guess" | H="75th" | I="25th" | J="Best guess" | K="75th" | L="25th" | M="Best guess" | N="75th" | R="25th" | S="Best guess" | T="75th" | U="25th" | V="Best guess" | W="75th" | X="25th" | Y="Best guess" | Z="75th" | AA="25th" | AB="Best guess" | AC="75th" | AD="25th" | AE="Best guess" | AF="75th" | AG="25th" | AH="Best guess" | AI="75th"
[5] A="Final cost-effectiveness estimate (pulled from "Main calcs" sheet)"
    F  ='Main CEA'!I203   <- as written in F5  (pattern 1 of 8 in this row)  fmt 0%
        values: F=
    L  ='Main CEA'!K4   <- as written in L5  (pattern 2 of 8 in this row)  fmt #,##0.0
        values: L=15.47104338
    R  ='Main CEA'!L203   <- as written in R5  (pattern 3 of 8 in this row)  fmt 0%
        values: R=
    U  ='Main CEA'!M203   <- as written in U5  (pattern 4 of 8 in this row)  fmt 0%
        values: U=
    X  ='Main CEA'!O203   <- as written in X5  (pattern 5 of 8 in this row)  fmt 0%
        values: X=
    AA  ='Main CEA'!P203   <- as written in AA5  (pattern 6 of 8 in this row)  fmt 0%
        values: AA=
    AD  ='Main CEA'!Q203   <- as written in AD5  (pattern 7 of 8 in this row)  fmt 0%
        values: AD=
    AG  ='Main CEA'!R203   <- as written in AG5  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: AG=
    G:K,M:Q,S:T,V:W,Y:Z,AB:AC,AE:AF  EMPTY (no value, no formula)
[6] A="Sensitivity analysis results" [note]
[7] A="Cost-effectiveness estimate for the 25th and 75th percentile value"
[8] E="Monte Carlo sheet URL"
[9] G="-" | J="-" | L:N="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-"
    E  =E27   <- as written in E9  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: E=Grant size
    F,I  =IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) ) )   <- Google-only formula recovered from the export wrapper, as in F9; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0.0
        values: F=-, I=-
    H,K,Q,T,W,Z,AC,AF,AI  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H9; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: H=-, K=-, Q=-, T=-, W=-, Z=-, AC=-, AF=-, AI=-
    O,R,U,X,AA,AD,AG  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(O$3="",O$2,O$2&", "&O$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E9 ), "" ) = "", "-", O$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(O$3="",O$2,O$2&", "&O$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E9 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in O9; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: O=-, R=-, U=-, X=-, AA=-, AD=-, AG=-
[10] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-"
    E  =E28   <- as written in E10  (pattern 1 of 5 in this row)
        values: E=Cost per person under age five reached
    F,I,O,R,AG  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F10; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=-, I=-, O=-, R=-, AG=-
    H,K,Q,T,AI  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H10; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=-, K=-, Q=-, T=-, AI=-
    L,N  entered values: L=19.5, N=11.7  fmt #,##0.0
    U,X,AA,AD  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E10), "-")   <- Google-only formula recovered from the export wrapper, as in U10; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: U=-, X=-, AA=-, AD=-
    W,Z,AC,AF  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E10), "-")   <- Google-only formula recovered from the export wrapper, as in W10; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: W=-, Z=-, AC=-, AF=-
[11] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-"
    E  =E29   <- as written in E11  (pattern 1 of 5 in this row)
        values: E=Proportion of reached children who would…
    F,I,O,R,AG  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F11; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=-, I=-, O=-, R=-, AG=-
    H,K,Q,T,AI  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H11; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=-, K=-, Q=-, T=-, AI=-
    L,N  entered values: L=16.8, N=14.2  fmt #,##0.0
    U,X,AA,AD  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E11), "-")   <- Google-only formula recovered from the export wrapper, as in U11; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: U=-, X=-, AA=-, AD=-
    W,Z,AC,AF  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E11), "-")   <- Google-only formula recovered from the export wrapper, as in W11; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: W=-, Z=-, AC=-, AF=-
[12] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-"
    E  =E30   <- as written in E12  (pattern 1 of 5 in this row)
        values: E=Years of coverage provided by ITNs
    F,I,O,R,AG  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F12; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=-, I=-, O=-, R=-, AG=-
    H,K,Q,T,AI  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H12; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=-, K=-, Q=-, T=-, AI=-
    L,N  entered values: L=10.8, N=20.1  fmt #,##0.0
    U,X,AA,AD  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E12), "-")   <- Google-only formula recovered from the export wrapper, as in U12; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: U=-, X=-, AA=-, AD=-
    W,Z,AC,AF  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E12), "-")   <- Google-only formula recovered from the export wrapper, as in W12; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: W=-, Z=-, AC=-, AF=-
[13] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-"
    E  =E31   <- as written in E13  (pattern 1 of 5 in this row)
        values: E=Malaria-attributable mortality rate amon…
    F,I,O,R,AG  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F13; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=-, I=-, O=-, R=-, AG=-
    H,K,Q,T,AI  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H13; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=-, K=-, Q=-, T=-, AI=-
    L,N  entered values: L=7.8, N=23.5  fmt #,##0.0
    U,X,AA,AD  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E13), "-")   <- Google-only formula recovered from the export wrapper, as in U13; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: U=-, X=-, AA=-, AD=-
    W,Z,AC,AF  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E13), "-")   <- Google-only formula recovered from the export wrapper, as in W13; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: W=-, Z=-, AC=-, AF=-
[14] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-"
    E  =E32   <- as written in E14  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: E=Effect of ITN distributions on deaths re…
    F,I,O,R,AG  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F14; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=-, I=-, O=-, R=-, AG=-
    H,K,Q,T,AI  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H14; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=-, K=-, Q=-, T=-, AI=-
    L,N  entered values: L=10.9, N=20.2  fmt #,##0.0
    U,X,AA,AD  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E14), "-")   <- Google-only formula recovered from the export wrapper, as in U14; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: U=-, X=-, AA=-, AD=-
    W,Z,AC,AF  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E14), "-")   <- Google-only formula recovered from the export wrapper, as in W14; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: W=-, Z=-, AC=-, AF=-
[15] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-"
    E  =E33   <- as written in E15  (pattern 1 of 5 in this row)
        values: E=Adjustment to account for mortalities av…
    F,I,O,R,AG  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F15; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=-, I=-, O=-, R=-, AG=-
    H,K,Q,T,AI  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H15; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=-, K=-, Q=-, T=-, AI=-
    L,N  entered values: L=14.1, N=16.9  fmt #,##0.0
    U,X,AA,AD  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E15), "-")   <- Google-only formula recovered from the export wrapper, as in U15; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: U=-, X=-, AA=-, AD=-
    W,Z,AC,AF  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E15), "-")   <- Google-only formula recovered from the export wrapper, as in W15; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: W=-, Z=-, AC=-, AF=-
[16] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-"
    E  =E34   <- as written in E16  (pattern 1 of 5 in this row)
        values: E=Adjustment to account for developmental …
    F,I,O,R,AG  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F16; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=-, I=-, O=-, R=-, AG=-
    H,K,Q,T,AI  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H16; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=-, K=-, Q=-, T=-, AI=-
    L,N  entered values: L=13.4, N=17.5  fmt #,##0.0
    U,X,AA,AD  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E16), "-")   <- Google-only formula recovered from the export wrapper, as in U16; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: U=-, X=-, AA=-, AD=-
    W,Z,AC,AF  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E16), "-")   <- Google-only formula recovered from the export wrapper, as in W16; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: W=-, Z=-, AC=-, AF=-
[17] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-"
    E  =E35   <- as written in E17  (pattern 1 of 5 in this row)
        values: E=Adjustment for additional program benefi…
    F,I,O,R,AG  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=-, I=-, O=-, R=-, AG=-
    H,K,Q,T,AI  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H17; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=-, K=-, Q=-, T=-, AI=-
    L,N  entered values: L=13.9, N=17  fmt #,##0.0
    U,X,AA,AD  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E17), "-")   <- Google-only formula recovered from the export wrapper, as in U17; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: U=-, X=-, AA=-, AD=-
    W,Z,AC,AF  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E17), "-")   <- Google-only formula recovered from the export wrapper, as in W17; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: W=-, Z=-, AC=-, AF=-
[18] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-"
    E  =E36   <- as written in E18  (pattern 1 of 5 in this row)
        values: E=Adjustment for grantee-level factors
    F,I,O,R,AG  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F18; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=-, I=-, O=-, R=-, AG=-
    H,K,Q,T,AI  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H18; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=-, K=-, Q=-, T=-, AI=-
    L,N  entered values: L=13.4, N=17.6  fmt #,##0.0
    U,X,AA,AD  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E18), "-")   <- Google-only formula recovered from the export wrapper, as in U18; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: U=-, X=-, AA=-, AD=-
    W,Z,AC,AF  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E18), "-")   <- Google-only formula recovered from the export wrapper, as in W18; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: W=-, Z=-, AC=-, AF=-
[19] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-"
    E  =E38   <- as written in E19  (pattern 1 of 5 in this row)
        values: E=Adjustment for funging
    F,I,O,R,AG  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F19; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=-, I=-, O=-, R=-, AG=-
    H,K,Q,T,AI  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H19; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=-, K=-, Q=-, T=-, AI=-
    L,N  entered values: L=14.5, N=17.5  fmt #,##0.0
    U,X,AA,AD  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E19), "-")   <- Google-only formula recovered from the export wrapper, as in U19; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: U=-, X=-, AA=-, AD=-
    W,Z,AC,AF  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E19), "-")   <- Google-only formula recovered from the export wrapper, as in W19; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: W=-, Z=-, AC=-, AF=-
[20] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-"
    E  =E39   <- as written in E20  (pattern 1 of 5 in this row)
        values: E=Moral value of averting the death of a p…
    F,I,L,O,R,AG  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F20; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=-, I=-, L=-, O=-, R=-, AG=-
    H,K,N,Q,T,AI  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H20; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=-, K=-, N=-, Q=-, T=-, AI=-
    U,X,AA,AD  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E20), "-")   <- Google-only formula recovered from the export wrapper, as in U20; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: U=-, X=-, AA=-, AD=-
    W,Z,AC,AF  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E20), "-")   <- Google-only formula recovered from the export wrapper, as in W20; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: W=-, Z=-, AC=-, AF=-
[21] E="Units of value per dollar spent, benchmark" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-"
    F,I,L,O,R,AG  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F21; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: F=-, I=-, L=-, O=-, R=-, AG=-
    H,K,N,Q,T,AI  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H21; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0.0
        values: H=-, K=-, N=-, Q=-, T=-, AI=-
    U,X,AA,AD  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E21), "-")   <- Google-only formula recovered from the export wrapper, as in U21; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: U=-, X=-, AA=-, AD=-
    W,Z,AC,AF  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(U$3="",U$2,U$2&", "&U$3)&"]'!A1:A20")=$E21), "-")   <- Google-only formula recovered from the export wrapper, as in W21; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: W=-, Z=-, AC=-, AF=-
[23] A="Final cost-effectiveness estimate, 25th and 75th percentiles"
[24] E="Final cost-effectiveness estimate" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-" | AE="-" | AH="-"
    F,I,O,R,U,X,AA,AD,AG  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!B1:B10"), IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A10")="25th Pctl"), "-")   <- Google-only formula recovered from the export wrapper, as in F24; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: F=-, I=-, O=-, R=-, U=-, X=-, AA=-, AD=-, AG=-
    H,K,Q,T,W,Z,AC,AF,AI  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!B1:B10"), IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A10")="75th Pctl"), "-")   <- Google-only formula recovered from the export wrapper, as in H24; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: H=-, K=-, Q=-, T=-, W=-, Z=-, AC=-, AF=-, AI=-
    L,N  entered values: L=5.4, N=20.8  fmt #,##0.0
[26] A="GiveWell's 25th and 75th percentile values for key inputs" [note]
[27] E="Grant size" | F="-" | H="-" | L="-" | N:O="-" | Q:R="-" | T:U="-" | W:X="-" | Z:AA="-" | AC:AD="-" | AF:AG="-" | AI="-"
    G,M,P,S,V,Y,AB,AE,AH  entered values: G=1000000, M=1000000, P=1000000, S=1000000, V=1000000, Y=1000000, AB=1000000, AE=1000000, AH=1000000  fmt "$"#,##0
    I:K  EMPTY (no value, no formula)
[28]
    E:H,L:N,X:AI  ='Confidence intervals'!E27   <- as written in E28  (pattern 1 of 3 in this row)
        values: E=Cost per person under age five reached, F=12.90505283, G=17.2067371, H=21.50842138, L=14.47047981, M=19.29397307, N=24.11746634, X=13.35600852, Y=17.80801136, Z=22.2600142, AA=12.66058362, AB=16.88077816, AC=21.1009727, AD=15.15057821, AE=20.20077095, AF=25.25096369, AG=16.74451515, AH=22.32602019, AI=27.90752524
    O:Q  ='Confidence intervals'!U27   <- as written in O28  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: O=#N/A, P=#N/A, Q=#N/A
    R:W  ='Confidence intervals'!O27   <- as written in R28  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=17.57204707, S=23.4293961, T=29.28674512, U=12.94676735, V=17.26235647, W=21.57794558
    I:K  EMPTY (no value, no formula)
[29]
    E:H,L:N,X:AI  ='Confidence intervals'!E28   <- as written in E29  (pattern 1 of 3 in this row)
        values: E=Proportion of reached children who would…, F=0.1682436399, G=0.258836369, H=0.3494290982, L=0.1895015381, M=0.2526687174, N=0.3158358968, X=0.1400617483, Y=0.2154796128, Z=0.2908974773, AA=0.1543687013, AB=0.2374903097, AC=0.3206119181, AD=0.136010403, AE=0.2092467739, AF=0.2824831448, AG=0.17124245, AH=0.2634499231, AI=0.3556573962
    O:Q  ='Confidence intervals'!U28   <- as written in O29  (pattern 2 of 3 in this row)  fmt 0%
        values: O=#N/A, P=#N/A, Q=#N/A
    R:W  ='Confidence intervals'!O28   <- as written in R29  (pattern 3 of 3 in this row)  fmt 0%
        values: R=0.1505200785, S=0.2315693515, T=0.3126186245, U=0.1697620691, V=0.2611724141, W=0.352582759
    I:K  EMPTY (no value, no formula)
[30]
    E:H,L:N,X:AI  ='Confidence intervals'!E29   <- as written in E30  (pattern 1 of 3 in this row)
        values: E=Years of coverage provided by ITNs, F=1.028212659, G=1.468875228, H=1.909537796, L=0.9507863059, M=1.358266151, N=1.765745997, X=1.083426263, Y=1.547751804, Z=2.012077345, AA=1.235377925, AB=1.764825608, AC=2.29427329, AD=0.8194673161, AE=1.170667594, AF=1.521867873, AG=1.085672169, AH=1.550960241, AI=2.016248313
    O:Q  ='Confidence intervals'!U29   <- as written in O30  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: O=#N/A, P=#N/A, Q=#N/A
    R:W  ='Confidence intervals'!O29   <- as written in R30  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: R=1.018426216, S=1.454894594, T=1.891362973, U=1.018426216, V=1.454894594, W=1.891362973
    I:K  EMPTY (no value, no formula)
[31]
    E:H,L:N,X:AI  ='Confidence intervals'!E30   <- as written in E31  (pattern 1 of 3 in this row)
        values: E=Malaria-attributable mortality rate amon…, F=0.0009487045254, G=0.004743522627, H=0.008538340728, L=0.004381499486, M=0.008762998972, N=0.01314449846, X=0.003951028502, Y=0.007902057005, Z=0.01185308551, AA=0.004130503289, AB=0.008261006579, AC=0.01239150987, AD=0.003679656517, AE=0.007359313035, AF=0.01103896955, AG=0.003827214058, AH=0.007654428116, AI=0.01148164217
    O:Q  ='Confidence intervals'!U30   <- as written in O31  (pattern 2 of 3 in this row)  fmt 0.0%
        values: O=#N/A, P=#N/A, Q=#N/A
    R:W  ='Confidence intervals'!O30   <- as written in R31  (pattern 3 of 3 in this row)  fmt 0.0%
        values: R=0.005277321647, S=0.01319330412, T=0.02110928659, U=0.002762899424, V=0.006907248559, W=0.01105159769
    I:K  EMPTY (no value, no formula)
[32]
    E:H,L:N,X:AI  ='Confidence intervals'!E31   <- as written in E32  (pattern 1 of 3 in this row)
        values: E=Effect of ITN distributions on deaths re…, F=0.3388151366, G=0.5646918944, H=0.7905686522, L=0.354263045, M=0.5060900643, N=0.6579170836, X=0.3555685244, Y=0.4444606555, Z=0.5333527866, AA=0.5080142054, AB=0.6350177567, AC=0.762021308, AD=0.4383739536, AE=0.5479674419, AF=0.6575609303, AG=0.3620386718, AH=0.5171981026, AI=0.6723575333
    O:Q  ='Confidence intervals'!U31   <- as written in O32  (pattern 2 of 3 in this row)  fmt 0%
        values: O=#N/A, P=#N/A, Q=#N/A
    R:W  ='Confidence intervals'!O31   <- as written in R32  (pattern 3 of 3 in this row)  fmt 0%
        values: R=0.3835701382, S=0.4794626727, T=0.5753552073, U=0.3837693012, V=0.4797116265, W=0.5756539518
    I:K  EMPTY (no value, no formula)
[33]
    E:H,L:N,X:AI  ='Confidence intervals'!E34   <- as written in E33  (pattern 1 of 3 in this row)
        values: E=Adjustment to account for mortalities av…, F=0.1681646523, G=0.3363293046, H=0.5044939568, L=0.1123140223, M=0.2246280445, N=0.3369420668, X=0.1421470976, Y=0.2842941951, Z=0.4264412927, AA=0.173579217, AB=0.3471584341, AC=0.5207376511, AD=0.1958336604, AE=0.3916673209, AF=0.5875009813, AG=0.1315978073, AH=0.2631956146, AI=0.3947934219
    O:Q  ='Confidence intervals'!U32   <- as written in O33  (pattern 2 of 3 in this row)  fmt 0%
        values: O=, P=, Q=
    R:W  ='Confidence intervals'!O34   <- as written in R33  (pattern 3 of 3 in this row)  fmt 0%
        values: R=0.1123140223, S=0.2246280445, T=0.3369420668, U=0.1123140223, V=0.2246280445, W=0.3369420668
    I:K  EMPTY (no value, no formula)
[34]
    E:H,L:N,X:AI  ='Confidence intervals'!E35   <- as written in E34  (pattern 1 of 3 in this row)
        values: E=Adjustment to account for developmental …, F=0.1061525861, G=0.2358946358, H=0.3656366855, L=0.1450388988, M=0.322308664, N=0.4995784291, X=0.1914345873, Y=0.4254101939, Z=0.6593858006, AA=0.1668566749, AB=0.3707926108, AC=0.5747285467, AD=0.1788884704, AE=0.3975299342, AF=0.616171398, AG=0.1518336652, AH=0.3374081449, AI=0.5229826246
    O:Q  ='Confidence intervals'!U33   <- as written in O34  (pattern 2 of 3 in this row)  fmt 0%
        values: O=, P=, Q=
    R:W  ='Confidence intervals'!O35   <- as written in R34  (pattern 3 of 3 in this row)  fmt 0%
        values: R=0.09911954956, S=0.2202656657, T=0.3414117818, U=0.1893249316, V=0.4207220703, W=0.652119209
    I:K  EMPTY (no value, no formula)
[35]
    E:H,L:N,X:AI  ='Confidence intervals'!E38   <- as written in E35  (pattern 1 of 3 in this row)
        values: E=Adjustment for additional program benefi…, F=0.404, G=0.505, H=0.606, L=0.3535, M=0.505, N=0.6565, X=0.23075, Y=0.355, Z=0.47925, AA=0.34125, AB=0.455, AC=0.56875, AD=0.37875, AE=0.505, AF=0.63125, AG=0.23075, AH=0.355, AI=0.47925
    O:Q  ='Confidence intervals'!U34   <- as written in O35  (pattern 2 of 3 in this row)  fmt 0%
        values: O=#N/A, P=#N/A, Q=#N/A
    R:W  ='Confidence intervals'!O38   <- as written in R35  (pattern 3 of 3 in this row)  fmt 0%
        values: R=0.404, S=0.505, T=0.606, U=0.404, V=0.505, W=0.606
    I:K  EMPTY (no value, no formula)
[36]
    E:H,L:N,X:AI  ='Confidence intervals'!E39   <- as written in E36  (pattern 1 of 3 in this row)
        values: E=Adjustment for grantee-level factors, F=-0.08, G=-0.04, H=0, L=-0.24, M=-0.12, N=0, X=-0.08, Y=-0.04, Z=0, AA=-0.08, AB=-0.04, AC=0, AD=-0.08, AE=-0.04, AF=0, AG=-0.08, AH=-0.04, AI=0
    O:Q  ='Confidence intervals'!U35   <- as written in O36  (pattern 2 of 3 in this row)  fmt 0%
        values: O=#N/A, P=#N/A, Q=#N/A
    R:W  ='Confidence intervals'!O39   <- as written in R36  (pattern 3 of 3 in this row)  fmt 0%
        values: R=-0.5, S=-0.25, T=0, U=-0.4, V=-0.2, W=0
    I:K  EMPTY (no value, no formula)
[37] E="Adjustment for leverage" | F="-" | H="-" | L="-" | N="-" | R="-" | T:U="-" | W:X="-" | Z:AA="-" | AC:AD="-" | AF:AG="-" | AI="-"
    G  ='Simple CEA'!I36   <- as written in G37  (pattern 1 of 9 in this row)  fmt 0%
        values: G=-0.003589384731
    M  ='Simple CEA'!K36   <- as written in M37  (pattern 2 of 9 in this row)  fmt 0%
        values: M=-0.0041736987
    O:Q  ='Confidence intervals'!U36   <- as written in O37  (pattern 3 of 9 in this row)  fmt 0%
        values: O=, P=, Q=
    S  ='Simple CEA'!O36   <- as written in S37  (pattern 4 of 9 in this row)  fmt 0%
        values: S=-0.003487048133
    V  ='Simple CEA'!P36   <- as written in V37  (pattern 5 of 9 in this row)  fmt 0%
        values: V=-0.001054168581
    Y  ='Simple CEA'!Q36   <- as written in Y37  (pattern 6 of 9 in this row)  fmt 0%
        values: Y=-0.002690680491
    AB  ='Simple CEA'!R36   <- as written in AB37  (pattern 7 of 9 in this row)  fmt 0%
        values: AB=-0.005603872943
    AE  ='Simple CEA'!S36   <- as written in AE37  (pattern 8 of 9 in this row)  fmt 0%
        values: AE=-0.001590350061
    AH  ='Simple CEA'!T36   <- as written in AH37  (pattern 9 of 9 in this row)  fmt 0%
        values: AH=-0.001310986296
    I:K  EMPTY (no value, no formula)
[38]
    E:H,L:N,X:AI  ='Confidence intervals'!E40   <- as written in E38  (pattern 1 of 3 in this row)
        values: E=Adjustment for funging, F=-0.4198309074, G=-0.167932363, H=0.08396618148, L=-0.2204105137, M=-0.1102052569, N=-0.05510262843, X=0, Y=0, Z=0, AA=-0.5217738201, AB=-0.3069257765, AC=-0.09207773296, AD=-0.267966239, AE=-0.1488701328, AF=-0.02977402656, AG=-0.2105330859, AH=-0.105266543, AI=0
    O:Q  ='Confidence intervals'!U37   <- as written in O38  (pattern 2 of 3 in this row)  fmt 0%
        values: O=, P=, Q=
    R:W  ='Confidence intervals'!O40   <- as written in R38  (pattern 3 of 3 in this row)  fmt 0%
        values: R=-0.06653339457, S=-0.03696299699, T=-0.007392599397, U=-0.1870699981, V=-0.1039277767, W=-0.02078555535
    I:K  EMPTY (no value, no formula)
[39] E="Moral value of averting the death of a person under age five" | F="-" | H="-" | L="-" | N="-" | R="-" | T:U="-" | W:X="-" | Z:AA="-" | AC:AD="-" | AF:AG="-" | AI="-"
    G,M,S,V,Y,AB,AE,AH  ='Simple CEA'!$H$21   <- as written in G39  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=116.25262, M=116.25262, S=116.25262, V=116.25262, Y=116.25262, AB=116.25262, AE=116.25262, AH=116.25262
    O:Q  ='Confidence intervals'!U38   <- as written in O39  (pattern 2 of 2 in this row)  fmt 0%
        values: O=#N/A, P=#N/A, Q=#N/A
    I:K  EMPTY (no value, no formula)
[40] E="Units of value per dollar spent, benchmark" | F="-" | H="-" | L="-" | N="-" | R="-" | T:U="-" | W:X="-" | Z:AA="-" | AC:AD="-" | AF:AG="-" | AI="-"
    G,M,S,V,Y,AB,AE,AH  ='Main CEA'!$H$180   <- as written in G40  (pattern 1 of 2 in this row)  fmt 0.000
        values: G=0.00333, M=0.00333, S=0.00333, V=0.00333, Y=0.00333, AB=0.00333, AE=0.00333, AH=0.00333
    O:Q  ='Confidence intervals'!U39   <- as written in O40  (pattern 2 of 2 in this row)  fmt 0%
        values: O=#N/A, P=#N/A, Q=#N/A
    I:K  EMPTY (no value, no formula)
```
