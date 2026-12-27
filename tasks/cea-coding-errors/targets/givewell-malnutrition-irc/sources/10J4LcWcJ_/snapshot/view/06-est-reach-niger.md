# Est. Reach Niger

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="CASELAOD CALCULATION BASED ON CLUSTER RECOMMANDATIONS FOR A 12 MONTHS PROJECT"
[2] I="Correction factor SAM"
    K  entered values: K=2.6
[3] I="Correction factor factor MAM"
    K  entered values: K=2.6
[4] I="Coverage chosen for SAM"
    K  entered values: K=1
[5] I="Coverage chosen for MAM"
    K  entered values: K=1
[7] A="YEAR 1 2021" | B="REGION" | C="District" | D="Population 2021 covered by IRC programs" | E="% children 6 - 59 months" | F="Number of children 6-59 months" | G="% children 0 - 59 months" | H="Number of children 0-59 months" | I="Acute Malnutrition Prevalence (SMART)" | L="Number of children suffering of acute malnutrition" | O="Caseload based on coverage chosen" | S="BENEFICIAIRES"
[9] L="6-59 MONTHS" | O="6-59 MONTHS"
[10] I="Global" | J="Severe" | K="Moderate" | L="Global" | M="Severe" | N="Moderate" | O="Global" | P="Severe" | Q="Moderate" | S="OTP" | T="SC (15%)"
[11] B="Tillaberi" | C="Balleyara"
    D,F,H  entered values: D=150629, F=26661, H=31632  fmt #,##0
    E,G,I:K  entered values: E=0.177, G=0.21, I=0.08, J=0.021, K=0.059  fmt 0.00%
    L:N  =$F11*I11*$K$2   <- as written in L11  (pattern 1 of 5 in this row)  fmt #,##0
        values: L=5545.488, M=1455.6906, N=4089.7974
    O:P  =L11*$K$4   <- as written in O11  (pattern 2 of 5 in this row)  fmt #,##0
        values: O=5545.488, P=1455.6906
    Q  =N11*$K$5   <- as written in Q11  (pattern 3 of 5 in this row)  fmt #,##0
        values: Q=4089.7974
    S  =P11   <- as written in S11  (pattern 4 of 5 in this row)  fmt #,##0
        values: S=1455.6906
    T  =0.15*S11   <- as written in T11  (pattern 5 of 5 in this row)  fmt #,##0
        values: T=218.35359
    R  EMPTY (no value, no formula)
[12] B="Tillaberi" | C="Filingué"
    D,F,H  entered values: D=360219, F=63759, H=75646  fmt #,##0
    E,G,I:K  entered values: E=0.177, G=0.21, I=0.08, J=0.021, K=0.059  fmt 0.00%
    L:N  =$F12*I12*$K$2   <- as written in L12  (pattern 1 of 5 in this row)  fmt #,##0
        values: L=13261.872, M=3481.2414, N=9780.6306
    O:P  =L12*$K$4   <- as written in O12  (pattern 2 of 5 in this row)  fmt #,##0
        values: O=13261.872, P=3481.2414
    Q  =N12*$K$5   <- as written in Q12  (pattern 3 of 5 in this row)  fmt #,##0
        values: Q=9780.6306
    S  =P12   <- as written in S12  (pattern 4 of 5 in this row)  fmt #,##0
        values: S=3481.2414
    T  =0.15*S12   <- as written in T12  (pattern 5 of 5 in this row)  fmt #,##0
        values: T=522.18621
    R  EMPTY (no value, no formula)
[13] B="Tillaberi" | C="Ouallam"
    D,F,H  entered values: D=305681, F=54106, H=64193  fmt #,##0
    E,G,I:K  entered values: E=0.177, G=0.21, I=0.08, J=0.021, K=0.059  fmt 0.00%
    L:N  =$F13*I13*$K$2   <- as written in L13  (pattern 1 of 5 in this row)  fmt #,##0
        values: L=11254.048, M=2954.1876, N=8299.8604
    O:P  =L13*$K$4   <- as written in O13  (pattern 2 of 5 in this row)  fmt #,##0
        values: O=11254.048, P=2954.1876
    Q  =N13*$K$5   <- as written in Q13  (pattern 3 of 5 in this row)  fmt #,##0
        values: Q=8299.8604
    S  =P13   <- as written in S13  (pattern 4 of 5 in this row)  fmt #,##0
        values: S=2954.1876
    T  =0.15*S13   <- as written in T13  (pattern 5 of 5 in this row)  fmt #,##0
        values: T=443.12814
    R  EMPTY (no value, no formula)
[14] B="TOTAL"
    D,F,H  entered values: D=816529, F=144526, H=171471  fmt #,##0
    L:Q,S:T  =sum(L11:L13)   <- as written in L14  fmt #,##0
        values: L=30061.408, M=7891.1196, N=22170.2884, O=30061.408, P=7891.1196, Q=22170.2884, S=7891.1196, T=1183.66794
    E,G,I:K,R  EMPTY (no value, no formula)
[16] A="YEAR 2 2021" | B="REGION" | C="District" | D="Population 2021 covered by IRC programs" | E="% children 6 - 59 months" | F="Number of children 6-59 months" | G="% children 0 - 59 months" | H="Number of children 0-59 months" | I="Acute Malnutrition Prevalence (SMART)" | L="Number of children suffering of acute malnutrition" | O="Caseload based on coverage chosen" | S="BENEFICIAIRES"
[18] L="6-59 MONTHS" | O="6-59 MONTHS"
[19] I="Global" | J="Severe" | K="Moderate" | L="Global" | M="Severe" | N="Moderate" | O="Global" | P="Severe" | Q="Moderate" | S="OTP" | T="SC (15%)"
[20] B="Tillaberi" | C="Balleyara"
    D,F,H  entered values: D=155148, F=27461, H=32581  fmt #,##0
    E,G,I:K  entered values: E=0.177, G=0.21, I=0.08, J=0.021, K=0.059  fmt 0.00%
    L:N  =$F20*I20*$K$2   <- as written in L20  (pattern 1 of 5 in this row)  fmt #,##0
        values: L=5711.888, M=1499.3706, N=4212.5174
    O:P  =L20*$K$4   <- as written in O20  (pattern 2 of 5 in this row)  fmt #,##0
        values: O=5711.888, P=1499.3706
    Q  =N20*$K$5   <- as written in Q20  (pattern 3 of 5 in this row)  fmt #,##0
        values: Q=4212.5174
    S  =P20   <- as written in S20  (pattern 4 of 5 in this row)  fmt #,##0
        values: S=1499.3706
    T  =0.15*S20   <- as written in T20  (pattern 5 of 5 in this row)  fmt #,##0
        values: T=224.90559
    R  EMPTY (no value, no formula)
[21] B="Tillaberi" | C="Filingué"
    D,F,H  entered values: D=376176, F=66583, H=78997  fmt #,##0
    E,G,I:K  entered values: E=0.177, G=0.21, I=0.08, J=0.021, K=0.059  fmt 0.00%
    L:N  =$F21*I21*$K$2   <- as written in L21  (pattern 1 of 5 in this row)  fmt #,##0
        values: L=13849.264, M=3635.4318, N=10213.8322
    O:P  =L21*$K$4   <- as written in O21  (pattern 2 of 5 in this row)  fmt #,##0
        values: O=13849.264, P=3635.4318
    Q  =N21*$K$5   <- as written in Q21  (pattern 3 of 5 in this row)  fmt #,##0
        values: Q=10213.8322
    S  =P21   <- as written in S21  (pattern 4 of 5 in this row)  fmt #,##0
        values: S=3635.4318
    T  =0.15*S21   <- as written in T21  (pattern 5 of 5 in this row)  fmt #,##0
        values: T=545.31477
    R  EMPTY (no value, no formula)
[22] B="Tillaberi" | C="Ouallam"
    D,F,H  entered values: D=314852, F=55729, H=66119  fmt #,##0
    E,G,I:K  entered values: E=0.177, G=0.21, I=0.08, J=0.021, K=0.059  fmt 0.00%
    L:N  =$F22*I22*$K$2   <- as written in L22  (pattern 1 of 5 in this row)  fmt #,##0
        values: L=11591.632, M=3042.8034, N=8548.8286
    O:P  =L22*$K$4   <- as written in O22  (pattern 2 of 5 in this row)  fmt #,##0
        values: O=11591.632, P=3042.8034
    Q  =N22*$K$5   <- as written in Q22  (pattern 3 of 5 in this row)  fmt #,##0
        values: Q=8548.8286
    S  =P22   <- as written in S22  (pattern 4 of 5 in this row)  fmt #,##0
        values: S=3042.8034
    T  =0.15*S22   <- as written in T22  (pattern 5 of 5 in this row)  fmt #,##0
        values: T=456.42051
    R  EMPTY (no value, no formula)
[23] B="TOTAL"
    D,F,H  entered values: D=846176, F=149773, H=177697  fmt #,##0
    L:Q,S:T  =sum(L20:L22)   <- as written in L23  fmt #,##0
        values: L=31152.784, M=8177.6058, N=22975.1782, O=31152.784, P=8177.6058, Q=22975.1782, S=8177.6058, T=1226.64087
    E,G,I:K,R  EMPTY (no value, no formula)
[25] A="YEAR 3 2021" | B="REGION" | C="District" | D="Population 2021 covered by IRC programs" | E="% children 6 - 59 months" | F="Number of children 6-59 months" | G="% children 0 - 59 months" | H="Number of children 0-59 months" | I="Acute Malnutrition Prevalence (SMART)" | L="Number of children suffering of acute malnutrition" | O="Caseload based on coverage chosen" | S="BENEFICIAIRES"
[27] L="6-59 MONTHS" | O="6-59 MONTHS"
[28] I="Global" | J="Severe" | K="Moderate" | L="Global" | M="Severe" | N="Moderate" | O="Global" | P="Severe" | Q="Moderate" | S="OTP" | T="SC (15%)"
[29] B="Tillaberi" | C="Balleyara"
    D,F,H  entered values: D=159802, F=28285, H=33558  fmt #,##0
    E,G,I:K  entered values: E=0.177, G=0.21, I=0.08, J=0.021, K=0.059  fmt 0.00%
    L:N  =$F29*I29*$K$2   <- as written in L29  (pattern 1 of 5 in this row)  fmt #,##0
        values: L=5883.28, M=1544.361, N=4338.919
    O:P  =L29*$K$4   <- as written in O29  (pattern 2 of 5 in this row)  fmt #,##0
        values: O=5883.28, P=1544.361
    Q  =N29*$K$5   <- as written in Q29  (pattern 3 of 5 in this row)  fmt #,##0
        values: Q=4338.919
    S  =P29   <- as written in S29  (pattern 4 of 5 in this row)  fmt #,##0
        values: S=1544.361
    T  =0.15*S29   <- as written in T29  (pattern 5 of 5 in this row)  fmt #,##0
        values: T=231.65415
    R  EMPTY (no value, no formula)
[30] B="Tillaberi" | C="Filingué"
    D,F,H  entered values: D=387132, F=68522, H=81298  fmt #,##0
    E,G,I:K  entered values: E=0.177, G=0.21, I=0.08, J=0.021, K=0.059  fmt 0.00%
    L:N  =$F30*I30*$K$2   <- as written in L30  (pattern 1 of 5 in this row)  fmt #,##0
        values: L=14252.576, M=3741.3012, N=10511.2748
    O:P  =L30*$K$4   <- as written in O30  (pattern 2 of 5 in this row)  fmt #,##0
        values: O=14252.576, P=3741.3012
    Q  =N30*$K$5   <- as written in Q30  (pattern 3 of 5 in this row)  fmt #,##0
        values: Q=10511.2748
    S  =P30   <- as written in S30  (pattern 4 of 5 in this row)  fmt #,##0
        values: S=3741.3012
    T  =0.15*S30   <- as written in T30  (pattern 5 of 5 in this row)  fmt #,##0
        values: T=561.19518
    R  EMPTY (no value, no formula)
[31] B="Tillaberi" | C="Ouallam"
    D,F,H  entered values: D=324297, F=57401, H=68102  fmt #,##0
    E,G,I:K  entered values: E=0.177, G=0.21, I=0.08, J=0.021, K=0.059  fmt 0.00%
    L:N  =$F31*I31*$K$2   <- as written in L31  (pattern 1 of 5 in this row)  fmt #,##0
        values: L=11939.408, M=3134.0946, N=8805.3134
    O:P  =L31*$K$4   <- as written in O31  (pattern 2 of 5 in this row)  fmt #,##0
        values: O=11939.408, P=3134.0946
    Q  =N31*$K$5   <- as written in Q31  (pattern 3 of 5 in this row)  fmt #,##0
        values: Q=8805.3134
    S  =P31   <- as written in S31  (pattern 4 of 5 in this row)  fmt #,##0
        values: S=3134.0946
    T  =0.15*S31   <- as written in T31  (pattern 5 of 5 in this row)  fmt #,##0
        values: T=470.11419
    R  EMPTY (no value, no formula)
[32] B="TOTAL"
    D,F,H  entered values: D=871232, F=154208, H=182958  fmt #,##0
    L:Q,S:T  =sum(L29:L31)   <- as written in L32  fmt #,##0
        values: L=32075.264, M=8419.7568, N=23655.5072, O=32075.264, P=8419.7568, Q=23655.5072, S=8419.7568, T=1262.96352
    E,G,I:K,R  EMPTY (no value, no formula)
[35] B="BENEFICIAIRES SUMMARY"
[36] D="TARGETS - BENEFICIAIRIES"
[37] B="Region" | C="District" | D="Estimated treatment coverage" | G="Estimated SAM OTP caseload" | J="Estimated SAM SC caseload" | M="Estimated MAM caseload" | P="TOTAL BENEFICIAIRES"
[38] P="OTP" | Q="SC (15%)" | R="SFP"
    D:O  entered values: D=2021, E=2022, F=2023, G=2021, H=2022, I=2023, J=2021, K=2022, L=2023, M=2021, N=2022, O=2023
[39] B="Tillaberi" | C="Balleyara" | R="-"
    G:I,P  entered values: G=1456, H=1499, I=1544, P=4499  fmt #,##0
    J:L,Q  entered values: J=218, K=225, L=232, Q=675
    M:O  EMPTY (no value, no formula)
[40] B="Tillaberi" | C="Filingué" | R="-"
    G:I,P:Q  entered values: G=3481, H=3635, I=3741, P=10858, Q=1629  fmt #,##0
    J:L  entered values: J=522, K=545, L=561
    M:O  EMPTY (no value, no formula)
[41] B="Tillaberi" | C="Ouallam" | R="-"
    G:I,P:Q  entered values: G=2954, H=3043, I=3134, P=9131, Q=1812  fmt #,##0
    J:L  entered values: J=661, K=681, L=470
    M:O  EMPTY (no value, no formula)
[42] B="TOTAL" | M:N="-"
    G:L,P:Q  entered values: G=7891, H=8178, I=8420, J=1402, K=1451, L=1263, P=24488, Q=4116  fmt #,##0
    O,R  entered values: O=0, R=0
```
