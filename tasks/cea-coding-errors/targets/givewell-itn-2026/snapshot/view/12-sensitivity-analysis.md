# Sensitivity analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] F="Chad" | I="Cote d'Ivoire" | L="DRC" | O="Nigeria" | R="Nigeria" | U="Zambia"
[3] A="Simple CEA" | O="GF states" | R="PMI states"
[4] F="25th" | G="Best guess" | H="75th" | I="25th" | J="Best guess" | K="75th" | L="25th" | M="Best guess" | N="75th" | O="25th" | P="Best guess" | Q="75th" | R="25th" | S="Best guess" | T="75th" | U="25th" | V="Best guess" | W="75th"
[5] A="Final cost-effectiveness estimate (pulled from "Main calcs" sheet)"
    F  ='Main CEA'!I239   <- as written in F5  (pattern 1 of 5 in this row)  fmt #,##0.0
        values: F=14.52683054
    I  ='Main CEA'!J239   <- as written in I5  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: I=15.40929352
    L,O  ='Main CEA'!K239   <- as written in L5  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: L=16.31792191, O=23.88780109
    R  ='Main CEA'!O239   <- as written in R5  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: R=15.23918852
    U  ='Main CEA'!P239   <- as written in U5  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: U=8.24394875
    G:H,J:K,M:N,P:Q,S:T  EMPTY (no value, no formula)
[6] A="Sensitivity analysis results" [note]
[7] A="Cost-effectiveness estimate for the 25th and 75th percentile value"
[8] E="Monte Carlo sheet URL" | F="1NvQPaO5MyLZfSpwT-WqEIa2gRa_AaCidEV4SW6Xe_k8"
[9] G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    E  =E27   <- as written in E9  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: E=Grant size
    F,I,L  =IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) ) )   <- Google-only formula recovered from the export wrapper, as in F9; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0.0
        values: F=-, I=-, L=-
    H,K,N,Q,T,W  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E9 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H9; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: H=-, K=-, N=-, Q=-, T=-, W=-
    O,R,U  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(O$3="",O$2,O$2&", "&O$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E9 ), "" ) = "", "-", O$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(O$3="",O$2,O$2&", "&O$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E9 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in O9; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: O=-, R=-, U=-
[10] G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    E  =E28   <- as written in E10  (pattern 1 of 5 in this row)
        values: E=Cost per person under age five reached
    F,I,L  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F10; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=17.93027083, I=19.09849417, L=20.15659077
    H,K,N  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E10 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H10; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=10.7581625, K=11.4590965, N=12.09395446
    O,R,U  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E10), "-")   <- Google-only formula recovered from the export wrapper, as in O10; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=34.84094919, R=20.68805437, U=12.1670782
    Q,T,W  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E10), "-")   <- Google-only formula recovered from the export wrapper, as in Q10; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=20.90456952, T=12.41283262, W=7.300246918
[11] G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    E  =E29   <- as written in E11  (pattern 1 of 5 in this row)
        values: E=Proportion of reached children who would…
    F,I,L  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F11; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=16.32071697, I=17.15411883, L=17.68603168
    H,K,N  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E11 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H11; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=12.76549729, K=13.52792066, N=14.92926708
    O,R,U  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E11), "-")   <- Google-only formula recovered from the export wrapper, as in O11; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=30.98221877, R=18.3470451, U=11.04167271
    Q,T,W  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E11), "-")   <- Google-only formula recovered from the export wrapper, as in Q11; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=24.89140387, T=15.23665811, W=8.562606145
[12] G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    E  =E30   <- as written in E12  (pattern 1 of 5 in this row)
        values: E=Years of coverage provided by ITNs
    F,I,L  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F12; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=10.2972714, I=10.70188204, L=11.33565757
    H,K,N  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E12 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H12; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=19.12350402, K=19.87492379, N=21.0519355
    O,R,U  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E12), "-")   <- Google-only formula recovered from the export wrapper, as in O12; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=19.65619499, R=11.71483492, U=6.877191363
    Q,T,W  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E12), "-")   <- Google-only formula recovered from the export wrapper, as in Q12; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=36.50436213, T=21.75612199, W=12.77192682
[13] G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    E  =E31   <- as written in E13  (pattern 1 of 5 in this row)
        values: E=Malaria-attributable mortality rate amon…
    F,I,L  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F13; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=2.907324376, I=3.10802313, L=8.129309517
    H,K,N  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E13 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H13; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=26.16591938, K=27.97220817, N=24.38792855
    O,R,U  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E13), "-")   <- Google-only formula recovered from the export wrapper, as in O13; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=13.8971354, R=8.259482685, U=4.843294881
    Q,T,W  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E13), "-")   <- Google-only formula recovered from the export wrapper, as in Q13; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=41.6914062, T=24.77844805, W=14.52988464
[14] G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    E  =E32   <- as written in E14  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: E=Effect of ITN distributions on deaths re…
    F,I,L  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F14; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=8.710049383, I=9.255333639, L=11.47167126
    H,K,N  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E14 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H14; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=20.32344856, K=21.59577849, N=21.30453234
    O,R,U  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E14), "-")   <- Google-only formula recovered from the export wrapper, as in O14; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=22.35385398, R=13.36143062, U=7.916896192
    Q,T,W  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E14), "-")   <- Google-only formula recovered from the export wrapper, as in Q14; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=33.53078097, T=20.04214594, W=11.87534429
[15] G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    E  =E33   <- as written in E15  (pattern 1 of 5 in this row)
        values: E=Adjustment to account for mortalities av…
    F,I,L  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F15; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=12.62120243, I=12.93044136, L=14.81534334
    H,K,N  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E15 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H15; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=16.42901838, K=17.77054449, N=17.80725169
    O,R,U  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E15), "-")   <- Google-only formula recovered from the export wrapper, as in O15; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=24.40281397, R=14.3954177, U=8.432778718
    Q,T,W  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E15), "-")   <- Google-only formula recovered from the export wrapper, as in Q15; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=31.62145125, T=19.11029976, W=11.24123361
[16] G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    E  =E34   <- as written in E16  (pattern 1 of 5 in this row)
        values: E=Adjustment to account for developmental …
    F,I,L  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F16; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=13.27852224, I=12.25201932, L=14.18765867
    H,K,N  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E16 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H16; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=15.7236261, K=18.60719483, N=18.58065297
    O,R,U  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E16), "-")   <- Google-only formula recovered from the export wrapper, as in O16; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=23.77380775, R=14.152938, U=7.774979269
    Q,T,W  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E16), "-")   <- Google-only formula recovered from the export wrapper, as in Q16; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=32.08388359, T=19.4026612, W=11.90024887
[17] G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    E  =E35   <- as written in E17  (pattern 1 of 5 in this row)
        values: E=Adjustment for additional program benefi…
    F,I,L  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=13.58864322, I=14.43505074, L=14.65881978
    H,K,N  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E17 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H17; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=15.54370442, K=16.51188853, N=17.94040264
    O,R,U  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E17), "-")   <- Google-only formula recovered from the export wrapper, as in O17; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=25.71587409, R=15.3885511, U=8.675962668
    Q,T,W  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E17), "-")   <- Google-only formula recovered from the export wrapper, as in Q17; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=30.07774649, T=18.20676263, W=10.9849804
[18] G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    E  =E36   <- as written in E18  (pattern 1 of 5 in this row)
        values: E=Adjustment for grantee-level factors
    F,I,L  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F18; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=13.93188942, I=14.76373063, L=14.10957798
    H,K,N  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E18 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H18; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=15.14335807, K=16.04753329, N=18.56523418
    O,R,U  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E18), "-")   <- Google-only formula recovered from the export wrapper, as in O18; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=26.79157674, R=16.04510701, U=9.428559678
    Q,T,W  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E18), "-")   <- Google-only formula recovered from the export wrapper, as in Q18; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=29.12127906, T=17.44033371, W=10.24843443
[19] G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    E  =E38   <- as written in E19  (pattern 1 of 5 in this row)
        values: E=Adjustment for funging
    F,I,L  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F19; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=9.666197518, I=15.40929352, L=14.1937988
    H,K,N  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E19 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H19; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=19.65327947, K=15.40929352, N=17.22403579
    O,R,U  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E19), "-")   <- Google-only formula recovered from the export wrapper, as in O19; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=19.54120991, R=14.47757355, U=8.653860779
    Q,T,W  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E19), "-")   <- Google-only formula recovered from the export wrapper, as in Q19; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=37.13817964, T=19.205726, W=10.92940097
[20] G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    E  =E39   <- as written in E20  (pattern 1 of 5 in this row)
        values: E=Moral value of averting the death of a p…
    F,I,L  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F20; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0.0
        values: F=-, I=-, L=-
    H,K,N  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E20 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H20; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0.0
        values: H=-, K=-, N=-
    O,R,U  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E20), "-")   <- Google-only formula recovered from the export wrapper, as in O20; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0.0
        values: O=-, R=-, U=-
    Q,T,W  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E20), "-")   <- Google-only formula recovered from the export wrapper, as in Q20; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt #,##0.0
        values: Q=-, T=-, W=-
[21] E="Units of value per dollar spent, benchmark" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,I,L  =Iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!D1:D20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in F21; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: F=-, I=-, L=-
    H,K,N  =iferror(IF( IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) = "", "-", F$5 * ( 1 + IFNA( FILTER( IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!E1:E20"), IMPORTRANGE($F$8,"'Sensitivity ["&IF(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A20")=$E21 ), "" ) ) ), "-")   <- Google-only formula recovered from the export wrapper, as in H21; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0.0
        values: H=-, K=-, N=-
    O,R,U  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!B1:B20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E21), "-")   <- Google-only formula recovered from the export wrapper, as in O21; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: O=-, R=-, U=-
    Q,T,W  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!C1:C20"), IMPORTRANGE($F$8,"'Sensitivity ["&if(O$3="",O$2,O$2&", "&O$3)&"]'!A1:A20")=$E21), "-")   <- Google-only formula recovered from the export wrapper, as in Q21; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: Q=-, T=-, W=-
[23] A="Final cost-effectiveness estimate, 25th and 75th percentiles"
[24] E="Final cost-effectiveness estimate" | G="-" | J="-" | M="-" | P="-" | S="-" | V="-"
    F,I,L,O,R,U  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!B1:B10"), IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A10")="25th Pctl"), "-")   <- Google-only formula recovered from the export wrapper, as in F24; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: F=3.543036986, I=4.111575449, L=4.849993978, O=8.069729468, R=5.752325777, U=3.317926793
    H,K,N,Q,T,W  =IFERROR(FILTER(IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!B1:B10"), IMPORTRANGE($F$8,"'Results ["&if(F$3="",F$2,F$2&", "&F$3)&"]'!A1:A10")="75th Pctl"), "-")   <- Google-only formula recovered from the export wrapper, as in H24; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: H=20.01417569, K=19.34038864, N=22.49423268, Q=37.25727342, T=22.25280775, W=13.16458884
[26] A="GiveWell's 25th and 75th percentile values for key inputs" [note]
[27] E="Grant size" | F="-" | H:I="-" | K:L="-" | N:O="-" | Q:R="-" | T:U="-" | W="-"
    G,J,M,P,S,V  entered values: G=1000000, J=1000000, M=1000000, P=1000000, S=1000000, V=1000000  fmt "$"#,##0
[28]
    E:N  ='Confidence intervals'!E27   <- as written in E28  (pattern 1 of 2 in this row)
        values: E=Cost per person under age five reached, F=12.75574365, G=17.00765821, H=21.25957276, I=17.11028727, J=22.81371636, K=28.51714545, L=14.43389603, M=19.24519471, N=24.05649339
    O:W  ='Confidence intervals'!U27   <- as written in O28  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: O=12.70196709, P=16.93595612, Q=21.16994515, R=15.50218217, S=20.66957622, T=25.83697028, U=12.83476888, V=17.11302517, W=21.39128146
[29]
    E:N  ='Confidence intervals'!E28   <- as written in E29  (pattern 1 of 2 in this row)
        values: E=Proportion of reached children who would…, F=0.1682436399, G=0.258836369, H=0.3494290982, I=0.1640823706, J=0.2524344162, K=0.3407864619, L=0.1895015381, M=0.2526687174, N=0.3158358968
    O:W  ='Confidence intervals'!U28   <- as written in O29  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.1543687013, P=0.2374903097, Q=0.3206119181, R=0.136010403, S=0.2092467739, T=0.2824831448, U=0.1725156254, V=0.2654086544, W=0.3583016834
[30]
    E:N  ='Confidence intervals'!E29   <- as written in E30  (pattern 1 of 2 in this row)
        values: E=Years of coverage provided by ITNs, F=1.028212659, G=1.468875228, H=1.909537796, I=1.085672169, J=1.550960241, K=2.016248313, L=0.9507863059, M=1.358266151, N=1.765745997
    O:W  ='Confidence intervals'!U29   <- as written in O30  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: O=1.235377925, P=1.764825608, Q=2.29427329, R=0.8194673161, S=1.170667594, T=1.521867873, U=1.085672169, V=1.550960241, W=2.016248313
[31]
    E:N  ='Confidence intervals'!E30   <- as written in E31  (pattern 1 of 2 in this row)
        values: E=Malaria-attributable mortality rate amon…, F=0.001224783854, G=0.006123919272, H=0.01102305469, I=0.0009381867881, J=0.004690933941, K=0.008443681093, L=0.004620753289, M=0.009241506578, N=0.01386225987
    O:W  ='Confidence intervals'!U30   <- as written in O31  (pattern 2 of 2 in this row)  fmt 0.0%
        values: O=0.003528987591, P=0.007057975181, Q=0.01058696277, R=0.00373201586, S=0.007464031721, T=0.01119604758, U=0.001144789603, V=0.002289579206, W=0.003434368809
[32]
    E:N  ='Confidence intervals'!E31   <- as written in E32  (pattern 1 of 2 in this row)
        values: E=Effect of ITN distributions on deaths re…, F=0.3388151366, G=0.5646918944, H=0.7905686522, I=0.3276274261, J=0.5460457102, K=0.7644639943, L=0.354263045, M=0.5060900643, N=0.6579170836
    O:W  ='Confidence intervals'!U31   <- as written in O32  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.5080142054, P=0.6350177567, Q=0.762021308, R=0.4383739536, S=0.5479674419, T=0.6575609303, U=0.4053634732, V=0.5067043415, W=0.6080452098
[33]
    E:N  ='Confidence intervals'!E34   <- as written in E33  (pattern 1 of 2 in this row)
        values: E=Adjustment to account for mortalities av…, F=0.1776481912, G=0.3552963824, H=0.5329445736, I=0.2302532648, J=0.4605065296, K=0.6907597945, L=0.1123140223, M=0.2246280445, N=0.3369420668
    O:W  ='Confidence intervals'!U34   <- as written in O33  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.1967858462, P=0.3935716923, Q=0.5903575385, R=0.1958336604, S=0.3916673209, T=0.5875009813, U=0.1997890304, V=0.3995780608, W=0.5993670912
[34]
    E:N  ='Confidence intervals'!E35   <- as written in E34  (pattern 1 of 2 in this row)
        values: E=Adjustment to account for developmental …, F=0.08207301459, G=0.1823844769, H=0.2826959391, I=0.2763236674, J=0.6140525942, K=0.951781521, L=0.145040996, M=0.3223133244, N=0.4995856528
    O:W  ='Confidence intervals'!U35   <- as written in O34  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.1880928886, P=0.417984197, Q=0.6478755053, R=0.1782552177, S=0.396122706, T=0.6139901943, U=0.3357300573, V=0.746066794, W=1.156403531
[35]
    E:N  ='Confidence intervals'!E38   <- as written in E35  (pattern 1 of 2 in this row)
        values: E=Adjustment for additional program benefi…, F=0.404, G=0.505, H=0.606, I=0.404, J=0.505, K=0.606, L=0.3535, M=0.505, N=0.6565
    O:W  ='Confidence intervals'!U38   <- as written in O35  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.34125, P=0.455, Q=0.56875, R=0.37875, S=0.505, T=0.63125, U=0.32825, V=0.505, W=0.68175
[36]
    E:N  ='Confidence intervals'!E39   <- as written in E36  (pattern 1 of 2 in this row)
        values: E=Adjustment for grantee-level factors, F=-0.08, G=-0.04, H=0, I=-0.08, J=-0.04, K=0, L=-0.24, M=-0.12, N=0
    O:W  ='Confidence intervals'!U39   <- as written in O36  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.08, P=-0.04, Q=0, R=-0.08, S=-0.04, T=0, U=-0.08, V=-0.04, W=0
[37] E="Adjustment for leverage" | F="-" | H:I="-" | K:L="-" | N:O="-" | Q:R="-" | T:U="-" | W="-"
    G  ='Simple CEA'!I36   <- as written in G37  (pattern 1 of 5 in this row)  fmt 0%
        values: G=-0.002832301405
    J  ='Simple CEA'!J36   <- as written in J37  (pattern 2 of 5 in this row)  fmt 0%
        values: J=-0.004472982601
    M,P  ='Simple CEA'!K36   <- as written in M37  (pattern 3 of 5 in this row)  fmt 0%
        values: M=-0.004147433039, P=-0.001156830922
    S  ='Simple CEA'!O36   <- as written in S37  (pattern 4 of 5 in this row)  fmt 0%
        values: S=-0.002717234291
    V  ='Simple CEA'!P36   <- as written in V37  (pattern 5 of 5 in this row)  fmt 0%
        values: V=-0.005773789213
[38]
    E:N  ='Confidence intervals'!E40   <- as written in E38  (pattern 1 of 2 in this row)
        values: E=Adjustment for funging, F=-0.4631057611, G=-0.1852423045, H=0.09262115223, I=0, J=0, K=0, L=-0.2247225679, M=-0.1123612839, N=-0.05618064197
    O:W  ='Confidence intervals'!U40   <- as written in O38  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.5146425404, P=-0.3027309061, Q=-0.09081927183, R=-0.2670579758, S=-0.1483655421, T=-0.02967310842, U=-0.2181093596, V=-0.1282996233, W=-0.03848988698
[39] E="Moral value of averting the death of a person under age five" | F="-" | H:I="-" | K:L="-" | N:O="-" | Q:R="-" | T:U="-" | W="-"
    G,J,M,P,S,V  ='Simple CEA'!$H$21   <- as written in G39  fmt #,##0
        values: G=116.25262, J=116.25262, M=116.25262, P=116.25262, S=116.25262, V=116.25262
[40] E="Units of value per dollar spent, benchmark" | F="-" | H:I="-" | K:L="-" | N:O="-" | Q:R="-" | T:U="-" | W="-"
    G,J,M,P,S,V  ='Main CEA'!$H$180   <- as written in G40  fmt 0.000
        values: G=0.00333, J=0.00333, M=0.00333, P=0.00333, S=0.00333, V=0.00333
```
