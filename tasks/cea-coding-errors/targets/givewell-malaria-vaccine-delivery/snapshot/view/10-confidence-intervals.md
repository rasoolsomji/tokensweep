# Confidence intervals

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Confidence intervals" | F="Illustrative countries"
[2]
    F  =CEA!I2   <- as written in F2  (pattern 1 of 5 in this row)
        values: F=Burkina Faso
    I  =CEA!J2   <- as written in I2  (pattern 2 of 5 in this row)
        values: I=DRC
    L  =CEA!K2   <- as written in L2  (pattern 3 of 5 in this row)
        values: L=Mozambique
    O  =CEA!L2   <- as written in O2  (pattern 4 of 5 in this row)
        values: O=Nigeria
    R  =CEA!M2   <- as written in R2  (pattern 5 of 5 in this row)
        values: R=Uganda
    G:H,J:K,M:N,P:Q  EMPTY (no value, no formula)
[3] F="25th" | G="Best guess" | H="75th" | I="25th" | J="Best guess" | K="75th" | L="25th" | M="Best guess" | N="75th" | O="25th" | P="Best guess" | Q="75th" | R="25th" | S="Best guess" | T="75th"
[4] E="Final cost-effectiveness estimate (pulled from "CEA" sheet)"
    G,J,M,P,S  =INDEX(CEA!$I$39:$M$39,G$5)   <- as written in G4  fmt #,##0.0
        values: G=12.19481623, J=20.78426555, M=9.504065593, P=16.89951724, S=11.42019091
    H:I,K:L,N:O,Q:R  EMPTY (no value, no formula)
[5] E="Helper: country's column in the "CEA" sheet"
    G,J,M,P,S  =MATCH(F$2,CEA!$I$2:$M$2,0)   <- as written in G5  fmt 0
        values: G=1, J=2, M=3, P=4, S=5
    H:I,K:L,N:O,Q:R  EMPTY (no value, no formula)
[6] E="Helper: share of benefits from deaths averted ("CEA" rows 35 and 36)"
    G,J,M,P,S  =INDEX(CEA!$I$30:$M$30,G$5)   <- as written in G6  fmt 0%
        values: G=0.7645263724, J=0.8525990332, M=0.7026125238, P=0.8188919933, S=0.7860716679
    H:I,K:L,N:O,Q:R  EMPTY (no value, no formula)
[8] A="Uncertainty level about each input"
[10] C="Under-five mortality benefits"
[11] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =CEA!E11   <- as written in E11
        values: E=Cost per child vaccinated
    F,H:I,K:L,N:O,Q:R,T  entered values: F=-0.2, H=0.2, I=-0.2, K=0.2, L=-0.2, N=0.2, O=-0.2, Q=0.2, R=-0.2, T=0.2  fmt 0%
[12] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =CEA!E13   <- as written in E12  fmt 0.00%
        values: E=Estimated probability of a child dying f…
    F,H:I,K:L,N:O,Q:R,T  entered values: F=-0.35, H=0.35, I=-0.35, K=0.35, L=-0.35, N=0.35, O=-0.35, Q=0.35, R=-0.35, T=0.35  fmt 0%
[13] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =CEA!E14   <- as written in E13
        values: E=Average five-year effect of vaccination …
    F,H:I,K:L,N:O,Q:R,T  entered values: F=-0.5, H=0.5, I=-0.5, K=0.5, L=-0.5, N=0.5, O=-0.5, Q=0.5, R=-0.5, T=0.5  fmt 0%
[15] C="Adjustments for other benefits"
[16] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =CEA!E27   <- as written in E16
        values: E=Adjustment to account for developmental …
    F,H:I,K:L,N:O,Q:R,T  entered values: F=-1, H=1, I=-1, K=1, L=-1, N=1, O=-1, Q=1, R=-1, T=1  fmt 0%
[18] C="Supplemental adjustments"
[19] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =CEA!E34   <- as written in E19
        values: E=Adjustment for additional program benefi…
    F,H:I,K:L,N:O,Q:R,T  entered values: F=-0.5, H=0.5, I=-0.5, K=0.5, L=-0.5, N=0.5, O=-0.5, Q=0.5, R=-0.5, T=0.5  fmt 0%
[21] A="25th and 75th percentile values for key inputs"
[23] C="Under-five mortality benefits"
[24]
    E  =E11   <- as written in E24  (pattern 1 of 4 in this row)
        values: E=Cost per child vaccinated
    F,I,L,O,R  =G24*(1+F11)   <- as written in F24  (pattern 2 of 4 in this row)  fmt $#,##0.00
        values: F=11.39078907, I=10.42865001, L=10.06379981, O=10.96494076, R=11.0695788
    G,J,M,P,S  =INDEX(CEA!$I$11:$M$11,G$5)   <- as written in G24  (pattern 3 of 4 in this row)  fmt $#,##0.00
        values: G=14.23848633, J=13.03581251, M=12.57974976, P=13.70617595, S=13.8369735
    H,K,N,Q,T  =G24*(1+H11)   <- as written in H24  (pattern 4 of 4 in this row)  fmt $#,##0.00
        values: H=17.0861836, K=15.64297501, N=15.09569971, Q=16.44741114, T=16.6043682
[25]
    E  =E12   <- as written in E25  (pattern 1 of 4 in this row)  fmt 0.00%
        values: E=Estimated probability of a child dying f…
    F,I,L,O,R  =G25*(1+F12)   <- as written in F25  (pattern 2 of 4 in this row)  fmt 0.00%
        values: F=0.0111434709, I=0.02144621283, L=0.008188744107, O=0.017008579, R=0.01021574609
    G,J,M,P,S  =INDEX(CEA!$I$13:$M$13,G$5)   <- as written in G25  (pattern 3 of 4 in this row)  fmt 0.00%
        values: G=0.01714380139, J=0.03299417358, M=0.01259806786, P=0.02616704461, S=0.01571653244
    H,K,N,Q,T  =G25*(1+H12)   <- as written in H25  (pattern 4 of 4 in this row)  fmt 0.00%
        values: H=0.02314413187, K=0.04454213434, N=0.01700739161, Q=0.03532551023, T=0.0212173188
[26]
    E  =E13   <- as written in E26  (pattern 1 of 4 in this row)
        values: E=Average five-year effect of vaccination …
    F,I,L,O,R  =G26*(1+F13)   <- as written in F26  (pattern 2 of 4 in this row)  fmt 0.0%
        values: F=0.07921508273, I=0.07162486587, L=0.06821451932, O=0.07415595016, R=0.08085433991
    G,J,M,P,S  =INDEX(CEA!$I$14:$M$14,G$5)   <- as written in G26  (pattern 3 of 4 in this row)  fmt 0.0%
        values: G=0.1584301655, J=0.1432497317, M=0.1364290386, P=0.1483119003, S=0.1617086798
    H,K,N,Q,T  =G26*(1+H13)   <- as written in H26  (pattern 4 of 4 in this row)  fmt 0.0%
        values: H=0.2376452482, K=0.2148745976, N=0.204643558, Q=0.2224678505, T=0.2425630197
[28] C="Adjustments for other benefits"
[29]
    E  =E16   <- as written in E29  (pattern 1 of 4 in this row)
        values: E=Adjustment to account for developmental …
    F,I,L,O,R  =G29*(1+F16)   <- as written in F29  (pattern 2 of 4 in this row)  fmt 0%
        values: F=0, I=0, L=0, O=0, R=0
    G,J,M,P,S  =INDEX(CEA!$I$27:$M$27,G$5)   <- as written in G29  (pattern 3 of 4 in this row)  fmt 0%
        values: G=0.3079993524, J=0.1728842763, M=0.4232595721, P=0.2211622634, S=0.2721486359
    H,K,N,Q,T  =G29*(1+H16)   <- as written in H29  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.6159987048, K=0.3457685526, N=0.8465191441, Q=0.4423245268, T=0.5442972718
[31] C="Supplemental adjustments"
[32]
    E  =E19   <- as written in E32  (pattern 1 of 4 in this row)
        values: E=Adjustment for additional program benefi…
    F,I,L,O,R  =G32*(1+F19)   <- as written in F32  (pattern 2 of 4 in this row)  fmt 0%
        values: F=0.2, I=0.2, L=0.2, O=0.2, R=0.2
    G,J,M,P,S  =CEA!$H$34   <- as written in G32  (pattern 3 of 4 in this row)  fmt 0%
        values: G=0.4, J=0.4, M=0.4, P=0.4, S=0.4
    H,K,N,Q,T  =G32*(1+H19)   <- as written in H32  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.6, K=0.6, N=0.6, Q=0.6, T=0.6
[34] A="Cost-effectiveness at the 25th and 75th percentile of each input"
[36] C="Under-five mortality benefits"
[37] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =E11   <- as written in E37  (pattern 1 of 3 in this row)
        values: E=Cost per child vaccinated
    F,I,L,O,R  =IF(F24=0,"-",G$4*G24/F24)   <- as written in F37  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: F=15.24352029, I=25.98033194, L=11.88008199, O=21.12439655, R=14.27523864
    H,K,N,Q,T  =IF(H24=0,"-",G$4*G24/H24)   <- as written in H37  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: H=10.16234686, K=17.32022129, N=7.920054661, Q=14.08293103, T=9.51682576
[38] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =E12   <- as written in E38  (pattern 1 of 3 in this row)  fmt 0.00%
        values: E=Estimated probability of a child dying f…
    F,I,L,O,R  =IF(G25=0,"-",G$4*(G$6*F25/G25+1-G$6))   <- as written in F38  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: F=8.931675717, I=14.5820399, L=7.166879164, O=12.05590946, R=8.278209931
    H,K,N,Q,T  =IF(G25=0,"-",G$4*(G$6*H25/G25+1-G$6))   <- as written in H38  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: H=15.45795675, K=26.9864912, N=11.84125202, Q=21.74312501, T=14.56217189
[39] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =E13   <- as written in E39  (pattern 1 of 3 in this row)
        values: E=Average five-year effect of vaccination …
    F,I,L,O,R  =IF(G26=0,"-",G$4*F26/G26)   <- as written in F39  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: F=6.097408117, I=10.39213277, L=4.752032797, O=8.449758619, R=5.710095456
    H,K,N,Q,T  =IF(G26=0,"-",G$4*H26/G26)   <- as written in H39  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: H=18.29222435, K=31.17639832, N=14.25609839, Q=25.34927586, T=17.13028637
[41] C="Adjustments for other benefits"
[42] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =E16   <- as written in E42  (pattern 1 of 3 in this row)
        values: E=Adjustment to account for developmental …
    F,I,L,O,R  =G$4*(1+F29)/(1+G29)   <- as written in F42  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: F=9.323258617, I=17.72064471, L=6.677675513, O=13.83887936, R=8.977088518
    H,K,N,Q,T  =G$4*(1+H29)/(1+G29)   <- as written in H42  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: H=15.06637385, K=23.84788639, N=12.33045567, Q=19.96015512, T=13.86329331
[44] C="Supplemental adjustments"
[45] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =E19   <- as written in E45  (pattern 1 of 3 in this row)
        values: E=Adjustment for additional program benefi…
    F,I,L,O,R  =G$4*(1+F32)/(1+G32)   <- as written in F45  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: F=10.45269963, I=17.81508476, L=8.146341937, O=14.48530049, R=9.788735068
    H,K,N,Q,T  =G$4*(1+H32)/(1+G32)   <- as written in H45  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: H=13.93693284, K=23.75344634, N=10.86178925, Q=19.31373399, T=13.05164676
[47] A="Percentage change in cost-effectiveness"
[49] C="Under-five mortality benefits"
[50] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =E11   <- as written in E50  (pattern 1 of 3 in this row)
        values: E=Cost per child vaccinated
    F,I,L,O,R  =IF(F37="-","-",F37/G$4-1)   <- as written in F50  (pattern 2 of 3 in this row)  fmt 0%;-0%;"-"
        values: F=0.25, I=0.25, L=0.25, O=0.25, R=0.25
    H,K,N,Q,T  =IF(H37="-","-",H37/G$4-1)   <- as written in H50  (pattern 3 of 3 in this row)  fmt 0%;-0%;"-"
        values: H=-0.1666666667, K=-0.1666666667, N=-0.1666666667, Q=-0.1666666667, T=-0.1666666667
[51] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =E12   <- as written in E51  (pattern 1 of 3 in this row)  fmt 0.00%
        values: E=Estimated probability of a child dying f…
    F,I,L,O,R  =IF(F38="-","-",F38/G$4-1)   <- as written in F51  (pattern 2 of 3 in this row)  fmt 0%;-0%;"-"
        values: F=-0.2675842303, I=-0.2984096616, L=-0.2459143833, O=-0.2866121976, R=-0.2751250838
    H,K,N,Q,T  =IF(H38="-","-",H38/G$4-1)   <- as written in H51  (pattern 3 of 3 in this row)  fmt 0%;-0%;"-"
        values: H=0.2675842303, K=0.2984096616, N=0.2459143833, Q=0.2866121976, T=0.2751250838
[52] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =E13   <- as written in E52  (pattern 1 of 3 in this row)
        values: E=Average five-year effect of vaccination …
    F,I,L,O,R  =IF(F39="-","-",F39/G$4-1)   <- as written in F52  (pattern 2 of 3 in this row)  fmt 0%;-0%;"-"
        values: F=-0.5, I=-0.5, L=-0.5, O=-0.5, R=-0.5
    H,K,N,Q,T  =IF(H39="-","-",H39/G$4-1)   <- as written in H52  (pattern 3 of 3 in this row)  fmt 0%;-0%;"-"
        values: H=0.5, K=0.5, N=0.5, Q=0.5, T=0.5
[54] C="Adjustments for other benefits"
[55] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =E16   <- as written in E55  (pattern 1 of 3 in this row)
        values: E=Adjustment to account for developmental …
    F,I,L,O,R  =F42/G$4-1   <- as written in F55  (pattern 2 of 3 in this row)  fmt 0%;-0%;"-"
        values: F=-0.2354736276, I=-0.1474009668, L=-0.2973874762, O=-0.1811080067, R=-0.2139283321
    H,K,N,Q,T  =H42/G$4-1   <- as written in H55  (pattern 3 of 3 in this row)  fmt 0%;-0%;"-"
        values: H=0.2354736276, K=0.1474009668, N=0.2973874762, Q=0.1811080067, T=0.2139283321
[57] C="Supplemental adjustments"
[58] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =E19   <- as written in E58  (pattern 1 of 3 in this row)
        values: E=Adjustment for additional program benefi…
    F,I,L,O,R  =F45/G$4-1   <- as written in F58  (pattern 2 of 3 in this row)  fmt 0%;-0%;"-"
        values: F=-0.1428571429, I=-0.1428571429, L=-0.1428571429, O=-0.1428571429, R=-0.1428571429
    H,K,N,Q,T  =H45/G$4-1   <- as written in H58  (pattern 3 of 3 in this row)  fmt 0%;-0%;"-"
        values: H=0.1428571429, K=0.1428571429, N=0.1428571429, Q=0.1428571429, T=0.1428571429
[60] A="Ratio of the change in cost-effectiveness to the change in the input"
[62] C="Under-five mortality benefits"
[63] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =E11   <- as written in E63  (pattern 1 of 2 in this row)
        values: E=Cost per child vaccinated
    F,H:I,K:L,N:O,Q:R,T  =IF(OR(F11=0,F50="-"),"-",ABS(F50)/ABS(F11))   <- as written in F63  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=1.25, H=0.8333333333, I=1.25, K=0.8333333333, L=1.25, N=0.8333333333, O=1.25, Q=0.8333333333, R=1.25, T=0.8333333333
[64] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =E12   <- as written in E64  (pattern 1 of 2 in this row)  fmt 0.00%
        values: E=Estimated probability of a child dying f…
    F,H:I,K:L,N:O,Q:R,T  =IF(OR(F12=0,F51="-"),"-",ABS(F51)/ABS(F12))   <- as written in F64  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=0.7645263724, H=0.7645263724, I=0.8525990332, K=0.8525990332, L=0.7026125238, N=0.7026125238, O=0.8188919933, Q=0.8188919933, R=0.7860716679, T=0.7860716679
[65] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =E13   <- as written in E65  (pattern 1 of 2 in this row)
        values: E=Average five-year effect of vaccination …
    F,H:I,K:L,N:O,Q:R,T  =IF(OR(F13=0,F52="-"),"-",ABS(F52)/ABS(F13))   <- as written in F65  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=1, H=1, I=1, K=1, L=1, N=1, O=1, Q=1, R=1, T=1
[67] C="Adjustments for other benefits"
[68] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =E16   <- as written in E68  (pattern 1 of 2 in this row)
        values: E=Adjustment to account for developmental …
    F,H:I,K:L,N:O,Q:R,T  =IF(F16=0,"-",ABS(F55)/ABS(F16))   <- as written in F68  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=0.2354736276, H=0.2354736276, I=0.1474009668, K=0.1474009668, L=0.2973874762, N=0.2973874762, O=0.1811080067, Q=0.1811080067, R=0.2139283321, T=0.2139283321
[70] C="Supplemental adjustments"
[71] G="-" | J="-" | M="-" | P="-" | S="-"
    E  =E19   <- as written in E71  (pattern 1 of 2 in this row)
        values: E=Adjustment for additional program benefi…
    F,H:I,K:L,N:O,Q:R,T  =IF(F19=0,"-",ABS(F58)/ABS(F19))   <- as written in F71  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=0.2857142857, H=0.2857142857, I=0.2857142857, K=0.2857142857, L=0.2857142857, N=0.2857142857, O=0.2857142857, Q=0.2857142857, R=0.2857142857, T=0.2857142857
```
