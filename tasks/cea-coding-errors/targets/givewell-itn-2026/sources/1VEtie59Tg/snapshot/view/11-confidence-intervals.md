# Confidence intervals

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
[6] A="GiveWell's 25th and 75th percentile values for key inputs" [note]
[8] C="Under-five mortality benefits"
[9] E="Cost per person under age five reached"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC  entered values: F=12.99, H=20.66, I=20.55, K=36.32, L=14.8, N=24.06, O=17.88, Q=29.86, R=17.77, T=28.46, U=21.2, W=35.52, X=19.57, Z=31.82, AA=18.59, AC=30.43  fmt "$"#,##0.00
    G,J,M,P,S,V,Y,AB  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E9,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Q$2,0)),INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E9,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Q$3,0)))   <- as written in G9  fmt "$"#,##0.00
        values: G=15.18872526, J=26.23829482, M=17.70918353, P=21.92266447, S=21.92266447, V=25.0474119, Y=23.04674709, AB=22.14787358
[10] E="Years of effective coverage provided by nets"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC  entered values: F=1.5, H=2.3, I=0.9, K=1.6, L=1.5, N=2.3, O=1.5, Q=2.3, R=1, T=1.8, U=0.9, W=1.8, X=1.5, Z=2.3, AA=1.5, AC=2.3  fmt 0.0
    G,J,M,P,S,V,Y,AB  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E10,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Q$2,0)),INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E10,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Q$3,0)))   <- as written in G10  fmt #,##0.0
        values: G=1.965608617, J=1.192516657, M=1.965608617, P=1.965608617, S=1.31712103, V=1.26901599, Y=1.965608617, AB=1.965608617
[11] E="Malaria-attributable mortality rate among people under age five"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC  entered values: F=0.0004, H=0.0027, I=0.0046, K=0.0113, L=0.0052, N=0.0121, O=0.0028, Q=0.0081, R=0.0021, T=0.0076, U=0.0024, W=0.0074, X=0.0011, Z=0.0049, AA=0.0032, AC=0.0089  fmt 0.00%
    G,J,M,P,S,V,Y,AB  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E11,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Q$2,0)),INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E11,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Q$3,0)))   <- as written in G11  fmt 0.00%
        values: G=0.001508254121, J=0.007982855406, M=0.008802499665, P=0.005508102085, S=0.004797231947, V=0.004952000966, Y=0.003125463445, AB=0.006442007678
[12] E="Effect of ITN distributions on deaths related to malaria"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC  entered values: F=0.18, H=0.3, I=0.5, K=0.62, L=0.38, N=0.53, O=0.43, Q=0.56, R=0.44, T=0.57, U=0.28, W=0.53, X=0.29, Z=0.48, AA=0.45, AC=0.58  fmt 0%
    G,J,M,P,S,V,Y,AB  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E12,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Q$2,0)),INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E12,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Q$3,0)))   <- as written in G12  fmt 0%
        values: G=0.2402078397, J=0.558318464, M=0.4600684292, P=0.5016739686, S=0.5016739686, V=0.4018858601, Y=0.3892651892, AB=0.513467417
[14] C="Adjustments for other benefits"
[15] E="Adjustment to account for mortalities averted among people age 5 and older"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC  entered values: F=0.15, H=0.46, I=0.1, K=0.25, L=0.13, N=0.31, O=0.17, Q=0.5, R=0.17, T=0.55, U=0.09, W=0.24, X=0.2, Z=0.96, AA=0.1, AC=0.25  fmt 0%
    G,J,M,P,S,V,Y,AB  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E15,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Q$2,0)),INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E15,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Q$3,0)))   <- as written in G15  fmt 0%
        values: G=0.2969752467, J=0.1494882031, M=0.1942628175, P=0.3669750311, S=0.4319031483, V=0.1380293717, Y=0.9524234675, AB=0.1506696907
[16] E="Adjustment to account for developmental benefits (long-term income increases)"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC  entered values: F=0.33, H=0.92, I=0.25, K=0.76, L=0.15, N=0.51, O=0.19, Q=0.6156760124, R=0.27, T=0.79, U=0.23, W=0.7, X=0.34, Z=0.94, AA=0.24, AC=0.73  fmt 0%
    G,J,M,P,S,V,Y,AB  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E16,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Q$2,0)),INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E16,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Q$3,0)))   <- as written in G16  fmt 0%
        values: G=0.6089414816, J=0.4916448888, M=0.3155709332, P=0.3926438401, S=0.5069783506, V=0.4541608686, Y=0.6156760124, AB=0.4724033031
[18] C="Additional adjustments"
[19] E="Adjustment for additional program benefits and downsides"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC  entered values: F=0.43, H=0.65, I=0.37, K=0.61, L=0.27, N=0.53, O=0.37, Q=0.61, R=0.36, T=0.61, U=0.27, W=0.51, X=0.27, Z=0.52, AA=0.26, AC=0.51  fmt 0%
    G,J,M,P,S,V,Y,AB  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E19,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Q$2,0)),INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E19,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Q$3,0)))   <- as written in G19  fmt 0%
        values: G=0.529, J=0.479, M=0.379, P=0.479, S=0.479, V=0.379, Y=0.379, AB=0.379
[20] E="Adjustment for grantee-level factors"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC  entered values: F=-0.2, H=-0.02, I=-0.2, K=-0.02, L=-0.2, N=-0.02, O=-0.2, Q=-0.02, R=-0.2, T=-0.02, U=-0.2, W=-0.02, X=-0.2, Z=-0.02, AA=-0.2, AC=-0.02  fmt 0%
    G,J,M,P,S,V,Y,AB  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E20,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Q$2,0)),INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E20,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Q$3,0)))   <- as written in G20  fmt 0%
        values: G=-0.04, J=-0.04, M=-0.04, P=-0.04, S=-0.04, V=-0.04, Y=-0.04, AB=-0.04
[21] E="Adjustment for leverage" | F="-" | H:I="-" | K:L="-" | N:O="-" | Q:R="-" | T:U="-" | W:X="-" | Z:AA="-" | AC="-"
    G  ='Simple CEA'!I34   <- as written in G21  (pattern 1 of 8 in this row)  fmt 0%
        values: G=-0.008308060237
    J  ='Simple CEA'!J34   <- as written in J21  (pattern 2 of 8 in this row)  fmt 0%
        values: J=-0.004114250426
    M  ='Simple CEA'!K34   <- as written in M21  (pattern 3 of 8 in this row)  fmt 0%
        values: M=-0.001382525591
    P  ='Simple CEA'!L34   <- as written in P21  (pattern 4 of 8 in this row)  fmt 0%
        values: P=-0.001698012775
    S  ='Simple CEA'!M34   <- as written in S21  (pattern 5 of 8 in this row)  fmt 0%
        values: S=-0.003159222382
    V  ='Simple CEA'!N34   <- as written in V21  (pattern 6 of 8 in this row)  fmt 0%
        values: V=-0.01129290244
    Y  ='Simple CEA'!O34   <- as written in Y21  (pattern 7 of 8 in this row)  fmt 0%
        values: Y=-0.001691670199
    AB  ='Simple CEA'!P34   <- as written in AB21  (pattern 8 of 8 in this row)  fmt 0%
        values: AB=-0.001853405826
[22] E="Adjustment for funging"
    F,H:I,K:L,N:O,Q:R,T:U,W:X,Z:AA,AC  entered values: F=-0.08, H=0.01, I=-0.29, K=-0.05, L=-0.54, N=-0.12, O=-0.5, Q=-0.11, R=-0.27, T=-0.04, U=-0.13, W=-0.01, X=-0.72, Z=-0.19, AA=-0.58, AC=-0.14  fmt 0%
    G,J,M,P,S,V,Y,AB  =IF(F$3="",INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E22,'Simple CEA'!$E$7:$E$39,0),MATCH(F$2,'Simple CEA'!$H$2:$Q$2,0)),INDEX('Simple CEA'!$H$7:$Q$39,MATCH($E22,'Simple CEA'!$E$7:$E$39,0),MATCH(F$3,'Simple CEA'!$H$3:$Q$3,0)))   <- as written in G22  fmt 0%
        values: G=-0.0302403437, J=-0.1461607338, M=-0.3003019883, P=-0.280617756, S=-0.1400660492, V=-0.05985331551, Y=-0.4161821599, AB=-0.319351647
```
