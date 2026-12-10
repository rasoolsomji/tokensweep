# Sensitivity analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="Against Malaria Foundation"
[2] F="Chad" | I="DRC" | L="Guinea" | O="Nigeria" | R="Nigeria" | U="South Sudan" | X="Togo" | AA="Uganda"
[3] A="Simple CEA" | O="GF states" | R="PMI states"
[4] F="25th" | G="Best guess" | H="75th" | I="25th" | J="Best guess" | K="75th" | L="25th" | M="Best guess" | N="75th" | O="25th" | P="Best guess" | Q="75th" | R="25th" | S="Best guess" | T="75th" | U="25th" | V="Best guess" | W="75th" | X="25th" | Y="Best guess" | Z="75th" | AA="25th" | AB="Best guess" | AC="75th"
[5] A="Final cost-effectiveness estimate (pulled from "Main calcs" sheet)"
    F  ='Main CEA'!I203   <- as written in F5  (pattern 1 of 8 in this row)  fmt #,##0.0
        values: F=4.820299402
    I  ='Main CEA'!J203   <- as written in I5  (pattern 2 of 8 in this row)  fmt #,##0.0
        values: I=14.62902526
    L  ='Main CEA'!K203   <- as written in L5  (pattern 3 of 8 in this row)  fmt #,##0.0
        values: L=22.79223041
    O  ='Main CEA'!L203   <- as written in O5  (pattern 4 of 8 in this row)  fmt #,##0.0
        values: O=16.77873555
    R  ='Main CEA'!M203   <- as written in R5  (pattern 5 of 8 in this row)  fmt #,##0.0
        values: R=13.25042655
    U  ='Main CEA'!N203   <- as written in U5  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: U=7.163000428
    X  ='Main CEA'!O203   <- as written in X5  (pattern 7 of 8 in this row)  fmt #,##0.0
        values: X=8.806165397
    AA  ='Main CEA'!P203   <- as written in AA5  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: AA=15.60303965
    G:H,J:K,M:N,P:Q,S:T,V:W,Y:Z  EMPTY (no value, no formula)
[6] A="Sensitivity analysis results" [note]
[7] A="Cost-effectiveness estimate for the 25th and 75th percentile value"
[8] E="Monte Carlo sheet URL" | F="1IeuibUqfnFalIySVjb1H-B9hmyPDvW2qTZiC9jzHSSc"
[9] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-"
    E  =E27   <- as written in E9  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: E=Grant size
    F  =IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) ) )   <- Google-only formula recovered from the export wrapper, as in F9; the stored result is all the export keeps  (pattern 2 of 6 in this row)  fmt #,##0.0
        values: F=-
    H,K,N,AC  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H9; the stored result is all the export keeps  (pattern 3 of 6 in this row)  fmt #,##0.0
        values: H=-, K=-, N=-, AC=-
    I,L,AA  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(I$3="",I$2,I$2&", "&I$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(I$3="",I$2,I$2&", "&I$3)&"]'!A1:A20")=$E9 ), "" ) = "", "-", I$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(I$3="",I$2,I$2&", "&I$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(I$3="",I$2,I$2&", "&I$3)&"]'!A1:A20")=$E9 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in I9; the stored result is all the export keeps  (pattern 4 of 6 in this row)  fmt #,##0.0
        values: I=-, L=-, AA=-
    O,R,U,X  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E9), "-")   <- Google-only formula recovered from the export wrapper, as in O9; the stored result is all the export keeps  (pattern 5 of 6 in this row)  fmt #,##0.0
        values: O=-, R=-, U=-, X=-
    Q,T,W,Z  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E9), "-")   <- Google-only formula recovered from the export wrapper, as in Q9; the stored result is all the export keeps  (pattern 6 of 6 in this row)  fmt #,##0.0
        values: Q=-, T=-, W=-, Z=-
[10] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-"
    E  =E28   <- as written in E10  (pattern 1 of 5 in this row)
        values: E=Cost per person under age five reached
    F,I,L,AA  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F10; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=5.427305069, I=17.51339273, L=26.14032278, AA=17.89250506
    H,K,N,AC  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H10; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=3.412424629, K=9.909147045, N=16.07966655, AC=10.93071538
    O,R,U,X  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E10), "-")   <- Google-only formula recovered from the export wrapper, as in O10; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=19.95668348, R=15.9858507, U=8.243676843, X=9.864395562
    Q,T,W,Z  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E10), "-")   <- Google-only formula recovered from the export wrapper, as in Q10; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=11.94994979, T=9.981327017, W=4.92021253, Z=6.066820275
[11] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-"
    E  =E29   <- as written in E11  (pattern 1 of 5 in this row)  fmt #,##0.0
        values: E=Years of effective coverage provided by …
    F,I,L,AA  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F11; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=3.699058241, I=10.97783479, L=17.50943483, AA=11.92641715
    H,K,N,AC  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H11; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=5.671889302, K=19.51615074, N=26.84780008, AC=18.28717296
    O,R,U,X  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E11), "-")   <- Google-only formula recovered from the export wrapper, as in O11; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=13.1212805, R=10.60043169, U=5.150210679, X=6.668213517
    Q,T,W,Z  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E11), "-")   <- Google-only formula recovered from the export wrapper, as in Q11; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=20.11929677, T=19.08077704, W=10.30042136, Z=10.22459406
[12] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-"
    E  =E30   <- as written in E12  (pattern 1 of 5 in this row)  fmt 0.00%
        values: E=Malaria-attributable mortality rate amon…
    F,I,L,AA  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F12; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=1.279304517, I=8.452456931, L=13.32383249, AA=7.646809163
    H,K,N,AC  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H12; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=8.635305489, K=20.7636442, N=31.00353329, AC=21.26768798
    O,R,U,X  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E12), "-")   <- Google-only formula recovered from the export wrapper, as in O12; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=8.835972303, R=6.029357735, U=3.490537347, X=3.091381812
    Q,T,W,Z  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E12), "-")   <- Google-only formula recovered from the export wrapper, as in Q12; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=25.56120559, T=21.82053276, W=10.76249015, Z=13.7707008
[13] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-"
    E  =E31   <- as written in E13  (pattern 1 of 5 in this row)  fmt 0%
        values: E=Effect of ITN distributions on deaths re…
    F,I,L,AA  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F13; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=3.591164244, I=13.09596891, L=18.82080511, AA=13.64398482
    H,K,N,AC  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H13; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=5.98527374, K=16.23900145, N=26.25007029, AC=17.58558043
    O,R,U,X  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E13), "-")   <- Google-only formula recovered from the export wrapper, as in O13; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=14.77303097, R=12.11449463, U=4.916325154, X=6.422854829
    Q,T,W,Z  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E13), "-")   <- Google-only formula recovered from the export wrapper, as in Q13; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=19.23929615, T=15.69377714, W=9.305901184, Z=10.63093213
[14] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-"
    E  =E32   <- as written in E14  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: E=Adjustment to account for mortalities av…
    F,I,L,AA  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F14; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=4.147064407, I=13.96263765, L=21.48420064, AA=14.90363324
    H,K,N,AC  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H14; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=5.264968726, K=15.86663369, N=24.90646269, AC=16.93594686
    O,R,U,X  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E14), "-")   <- Google-only formula recovered from the export wrapper, as in O14; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=14.27811824, R=10.99227141, U=6.890815788, X=5.312059244
    Q,T,W,Z  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E14), "-")   <- Google-only formula recovered from the export wrapper, as in Q14; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=18.3052798, T=14.56241085, W=7.839093191, Z=8.676363432
[15] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-"
    E  =E33   <- as written in E15  (pattern 1 of 5 in this row)
        values: E=Adjustment to account for developmental …
    F,I,L,AA  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F15; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=3.998379175, I=12.27756903, L=19.91713195, AA=13.0854973
    H,K,N,AC  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H15; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=5.772096253, K=17.2868172, N=26.15206022, AC=18.25637929
    O,R,U,X  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E15), "-")   <- Google-only formula recovered from the export wrapper, as in O15; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=14.7472293, R=11.67660723, U=6.0799438, X=7.236880739
    Q,T,W,Z  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E15), "-")   <- Google-only formula recovered from the export wrapper, as in Q15; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=20.02247448, T=16.45758027, W=8.403174357, Z=10.4772751
[16] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-"
    E  =E34   <- as written in E16  (pattern 1 of 5 in this row)
        values: E=Adjustment for additional program benefi…
    F,I,L,AA  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F16; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=4.505639167, I=13.54920205, L=20.93303567, AA=14.20974638
    H,K,N,AC  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H16; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=5.198814423, K=15.92278489, N=25.21853904, AC=17.0291405
    O,R,U,X  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E16), "-")   <- Google-only formula recovered from the export wrapper, as in O16; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=15.95514033, R=12.74190406, U=6.651535285, X=8.031004794
    Q,T,W,Z  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E16), "-")   <- Google-only formula recovered from the export wrapper, as in Q16; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=18.75020141, T=15.08416584, W=7.908518331, Z=9.61191125
[17] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-"
    E  =E35   <- as written in E17  (pattern 1 of 5 in this row)
        values: E=Adjustment for grantee-level factors
    F,I,L,AA  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=4.46147164, I=12.93012596, L=19.81569224, AA=13.61020665
    H,K,N,AC  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H17; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=5.465302759, K=15.8394043, N=24.274223, AC=16.67250314
    O,R,U,X  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E17), "-")   <- Google-only formula recovered from the export wrapper, as in O17; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=15.0184173, R=12.0770139, U=6.307941307, X=7.611904573
    Q,T,W,Z  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E17), "-")   <- Google-only formula recovered from the export wrapper, as in Q17; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=18.39756119, T=14.79434203, W=7.727228101, Z=9.324583102
[18] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-"
    E  =E36   <- as written in E18  (pattern 1 of 5 in this row)
        values: E=Adjustment for leverage
    F,I,L,AA  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F18; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=-, I=-, L=-, AA=-
    H,K,N,AC  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H18; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=-, K=-, N=-, AC=-
    O,R,U,X  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E18), "-")   <- Google-only formula recovered from the export wrapper, as in O18; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=-, R=-, U=-, X=-
    Q,T,W,Z  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E18), "-")   <- Google-only formula recovered from the export wrapper, as in Q18; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=-, T=-, W=-, Z=-
[19] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-"
    E  =E37   <- as written in E19  (pattern 1 of 5 in this row)
        values: E=Adjustment for funging
    F,I,L,AA  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F19; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=4.572835253, I=12.19645575, L=14.87646851, AA=9.594811454
    H,K,N,AC  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H19; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=5.024254372, K=16.34323075, N=28.5002773, AC=19.69107219
    O,R,U,X  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E19), "-")   <- Google-only formula recovered from the export wrapper, as in O19; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=12.03167131, R=11.75765116, U=6.67509509, X=4.172754814
    Q,T,W,Z  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E19), "-")   <- Google-only formula recovered from the export wrapper, as in Q19; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=21.44835423, T=15.4782181, W=7.607906071, Z=12.1191934
[20] G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-"
    E  =E38   <- as written in E20  (pattern 1 of 5 in this row)
        values: E=Moral value of averting the death of a p…
    F,I,L,AA  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F20; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=-, I=-, L=-, AA=-
    H,K,N,AC  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H20; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=-, K=-, N=-, AC=-
    O,R,U,X  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E20), "-")   <- Google-only formula recovered from the export wrapper, as in O20; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=-, R=-, U=-, X=-
    Q,T,W,Z  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E20), "-")   <- Google-only formula recovered from the export wrapper, as in Q20; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=-, T=-, W=-, Z=-
[21] E="Units of value per dollar spent, benchmark" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-"
    F,I,L,AA  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F21; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: F=-, I=-, L=-, AA=-
    H,K,N,AC  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H21; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0.0
        values: H=-, K=-, N=-, AC=-
    O,R,U,X  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E21), "-")   <- Google-only formula recovered from the export wrapper, as in O21; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: O=-, R=-, U=-, X=-
    Q,T,W,Z  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E21), "-")   <- Google-only formula recovered from the export wrapper, as in Q21; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: Q=-, T=-, W=-, Z=-
[23] A="Final cost-effectiveness estimate, 25th and 75th percentiles"
[24] E="Final cost-effectiveness estimate" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-" | Y="-" | AB="-"
    F,I,L,O,R,U,X,AA  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!B1:B10"), IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A10")="25th Pctl"), "-")   <- Google-only formula recovered from the export wrapper, as in F24; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: F=1.519644324, I=7.053757091, L=10.39911866, O=7.234530162, R=5.964654602, U=2.779115704, X=2.607505873, AA=6.531495866
    H,K,N,Q,T,W,Z,AC  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!B1:B10"), IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A10")="75th Pctl"), "-")   <- Google-only formula recovered from the export wrapper, as in H24; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: H=6.308436394, K=19.8242684, N=30.25775552, Q=23.06638491, T=18.43238021, W=9.908873412, Z=11.57948967, AC=20.76009125
[26] A="GiveWell's 25th and 75th percentile values for key inputs" [note]
[27] E="Grant size" | F="-" | H:I="-" | K:L="-" | N:O="-" | Q:R="-" | T:U="-" | W:X="-" | Z:AA="-" | AC="-"
    G,J,M,P,S,V,Y,AB  entered values: G=1000000, J=1000000, M=1000000, P=1000000, S=1000000, V=1000000, Y=1000000, AB=1000000  fmt "$"#,##0
[28]
    E:AC  ='Confidence intervals'!E9   <- as written in E28
        values: E=Cost per person under age five reached, F=12.99, G=15.18872526, H=20.66, I=20.55, J=26.23829482, K=36.32, L=14.8, M=17.70918353, N=24.06, O=17.88, P=21.92266447, Q=29.86, R=17.77, S=21.92266447, T=28.46, U=21.2, V=25.0474119, W=35.52, X=19.57, Y=23.04674709, Z=31.82, AA=18.59, AB=22.14787358, AC=30.43
[29]
    E:AC  ='Confidence intervals'!E10   <- as written in E29  fmt #,##0.0
        values: E=Years of effective coverage provided by …, F=1.5, G=1.965608617, H=2.3, I=0.9, J=1.192516657, K=1.6, L=1.5, M=1.965608617, N=2.3, O=1.5, P=1.965608617, Q=2.3, R=1, S=1.31712103, T=1.8, U=0.9, V=1.26901599, W=1.8, X=1.5, Y=1.965608617, Z=2.3, AA=1.5, AB=1.965608617, AC=2.3
[30]
    E:AC  ='Confidence intervals'!E11   <- as written in E30  fmt 0.00%
        values: E=Malaria-attributable mortality rate amon…, F=0.0004, G=0.001508254121, H=0.0027, I=0.0046, J=0.007982855406, K=0.0113, L=0.0052, M=0.008802499665, N=0.0121, O=0.0028, P=0.005508102085, Q=0.0081, R=0.0021, S=0.004797231947, T=0.0076, U=0.0024, V=0.004952000966, W=0.0074, X=0.0011, Y=0.003125463445, Z=0.0049, AA=0.0032, AB=0.006442007678, AC=0.0089
[31]
    E:AC  ='Confidence intervals'!E12   <- as written in E31  fmt 0%
        values: E=Effect of ITN distributions on deaths re…, F=0.18, G=0.2402078397, H=0.3, I=0.5, J=0.558318464, K=0.62, L=0.38, M=0.4600684292, N=0.53, O=0.43, P=0.5016739686, Q=0.56, R=0.44, S=0.5016739686, T=0.57, U=0.28, V=0.4018858601, W=0.53, X=0.29, Y=0.3892651892, Z=0.48, AA=0.45, AB=0.513467417, AC=0.58
[32]
    E:AC  ='Confidence intervals'!E15   <- as written in E32
        values: E=Adjustment to account for mortalities av…, F=0.15, G=0.2969752467, H=0.46, I=0.1, J=0.1494882031, K=0.25, L=0.13, M=0.1942628175, N=0.31, O=0.17, P=0.3669750311, Q=0.5, R=0.17, S=0.4319031483, T=0.55, U=0.09, V=0.1380293717, W=0.24, X=0.2, Y=0.9524234675, Z=0.96, AA=0.1, AB=0.1506696907, AC=0.25
[33]
    E:AC  ='Confidence intervals'!E16   <- as written in E33
        values: E=Adjustment to account for developmental …, F=0.33, G=0.6089414816, H=0.92, I=0.25, J=0.4916448888, K=0.76, L=0.15, M=0.3155709332, N=0.51, O=0.19, P=0.3926438401, Q=0.6156760124, R=0.27, S=0.5069783506, T=0.79, U=0.23, V=0.4541608686, W=0.7, X=0.34, Y=0.6156760124, Z=0.94, AA=0.24, AB=0.4724033031, AC=0.73
[34]
    E:AC  ='Confidence intervals'!E19   <- as written in E34
        values: E=Adjustment for additional program benefi…, F=0.43, G=0.529, H=0.65, I=0.37, J=0.479, K=0.61, L=0.27, M=0.379, N=0.53, O=0.37, P=0.479, Q=0.61, R=0.36, S=0.479, T=0.61, U=0.27, V=0.379, W=0.51, X=0.27, Y=0.379, Z=0.52, AA=0.26, AB=0.379, AC=0.51
[35]
    E:AC  ='Confidence intervals'!E20   <- as written in E35
        values: E=Adjustment for grantee-level factors, F=-0.2, G=-0.04, H=-0.02, I=-0.2, J=-0.04, K=-0.02, L=-0.2, M=-0.04, N=-0.02, O=-0.2, P=-0.04, Q=-0.02, R=-0.2, S=-0.04, T=-0.02, U=-0.2, V=-0.04, W=-0.02, X=-0.2, Y=-0.04, Z=-0.02, AA=-0.2, AB=-0.04, AC=-0.02
[36]
    E:AC  ='Confidence intervals'!E21   <- as written in E36
        values: E=Adjustment for leverage, F=-, G=-0.008308060237, H=-, I=-, J=-0.004114250426, K=-, L=-, M=-0.001382525591, N=-, O=-, P=-0.001698012775, Q=-, R=-, S=-0.003159222382, T=-, U=-, V=-0.01129290244, W=-, X=-, Y=-0.001691670199, Z=-, AA=-, AB=-0.001853405826, AC=-
[37]
    E:AC  ='Confidence intervals'!E22   <- as written in E37
        values: E=Adjustment for funging, F=-0.08, G=-0.0302403437, H=0.01, I=-0.29, J=-0.1461607338, K=-0.05, L=-0.54, M=-0.3003019883, N=-0.12, O=-0.5, P=-0.280617756, Q=-0.11, R=-0.27, S=-0.1400660492, T=-0.04, U=-0.13, V=-0.05985331551, W=-0.01, X=-0.72, Y=-0.4161821599, Z=-0.19, AA=-0.58, AB=-0.319351647, AC=-0.14
[38] E="Moral value of averting the death of a person under age five" | F="-" | H:I="-" | K:L="-" | N:O="-" | Q:R="-" | T:U="-" | W:X="-" | Z:AA="-" | AC="-"
    G,J,M,P,S,V,Y,AB  ='Main CEA'!$H$112   <- as written in G38  fmt #,##0
        values: G=116.25262, J=116.25262, M=116.25262, P=116.25262, S=116.25262, V=116.25262, Y=116.25262, AB=116.25262
[39] E="Units of value per dollar spent, benchmark" | F="-" | H:I="-" | K:L="-" | N:O="-" | Q:R="-" | T:U="-" | W:X="-" | Z:AA="-" | AC="-"
    G,J,M,P,S,V,Y,AB  ='Main CEA'!$H$144   <- as written in G39  fmt 0.000
        values: G=0.00333, J=0.00333, M=0.00333, P=0.00333, S=0.00333, V=0.00333, Y=0.00333, AB=0.00333
```
