# Est. Reach DRC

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
[11] B="Tanganyika" | C="Kalemie"
    D,F,H  entered values: D=286137, F=48357, H=54080  fmt #,##0
    E,G,I:K  entered values: E=0.169, G=0.189, I=0.069, J=0.039, K=0.03  fmt 0.00%
    L  =F11*I11*K2   <- as written in L11  (pattern 1 of 8 in this row)  fmt #,##0
        values: L=8675.2458
    M  =F11*J11*K2   <- as written in M11  (pattern 2 of 8 in this row)  fmt #,##0
        values: M=4903.3998
    N  =F11*K11*K3   <- as written in N11  (pattern 3 of 8 in this row)  fmt #,##0
        values: N=3771.846
    O  =L11*K4   <- as written in O11  (pattern 4 of 8 in this row)  fmt #,##0
        values: O=8675.2458
    P  =M11*K4   <- as written in P11  (pattern 5 of 8 in this row)  fmt #,##0
        values: P=4903.3998
    Q  =N11*K5   <- as written in Q11  (pattern 6 of 8 in this row)  fmt #,##0
        values: Q=3771.846
    S  =P11   <- as written in S11  (pattern 7 of 8 in this row)  fmt #,##0
        values: S=4903.3998
    T  =0.15*S11   <- as written in T11  (pattern 8 of 8 in this row)  fmt #,##0
        values: T=735.50997
    R  EMPTY (no value, no formula)
[12] C="Nyemba"
    D,F,H  entered values: D=129930, F=21958, H=24557  fmt #,##0
    E,G,I:K  entered values: E=0.169, G=0.189, I=0.069, J=0.039, K=0.03  fmt 0.00%
    L  =F12*I12*K2   <- as written in L12  (pattern 1 of 8 in this row)  fmt #,##0
        values: L=3939.2652
    M  =F12*J12*K2   <- as written in M12  (pattern 2 of 8 in this row)  fmt #,##0
        values: M=2226.5412
    N  =F12*K12*K3   <- as written in N12  (pattern 3 of 8 in this row)  fmt #,##0
        values: N=1712.724
    O  =L12*K4   <- as written in O12  (pattern 4 of 8 in this row)  fmt #,##0
        values: O=3939.2652
    P  =M12*K4   <- as written in P12  (pattern 5 of 8 in this row)  fmt #,##0
        values: P=2226.5412
    Q  =N12*K5   <- as written in Q12  (pattern 6 of 8 in this row)  fmt #,##0
        values: Q=1712.724
    S  =P12   <- as written in S12  (pattern 7 of 8 in this row)  fmt #,##0
        values: S=2226.5412
    T  =0.15*S12   <- as written in T12  (pattern 8 of 8 in this row)  fmt #,##0
        values: T=333.98118
    R  EMPTY (no value, no formula)
[13] B="TOTAL"
    D,F,H,L:N  entered values: D=416067, F=70315, H=78637, L=12615, M=7130, N=5485  fmt #,##0
    O:Q  =sum(O11:O12)   <- as written in O13  (pattern 1 of 3 in this row)  fmt #,##0
        values: O=12614.511, P=7129.941, Q=5484.57
    S  =P13   <- as written in S13  (pattern 2 of 3 in this row)  fmt #,##0
        values: S=7129.941
    T  =S13*0.15   <- as written in T13  (pattern 3 of 3 in this row)  fmt #,##0
        values: T=1069.49115
    E,G,I:K,R  EMPTY (no value, no formula)
[14] A="GW calc"
[15] A="YEAR 2 2021" | B="REGION" | C="District" | D="Population 2022 covered by IRC programs" | E="% children 6 - 59 months" | F="Number of children 6-59 months" | G="% children 0 - 59 months" | H="Number of children 0-59 months" | I="Acute Malnutrition Prevalence (SMART)" | L="Number of children suffering of acute malnutrition" | O="Caseload based on coverage chosen" | S="BENEFICIAIRES"
[17] L="6-59 MONTHS" | O="6-59 MONTHS"
[18] I="Global" | J="Severe" | K="Moderate" | L="Global" | M="Severe" | N="Moderate" | O="Global" | P="Severe" | Q="Moderate" | S="OTP" | T="SC (15%)"
[19] B="Tanganyika" | C="Kalemie"
    D,F,H  entered values: D=295580, F=49953, H=55865  fmt #,##0
    E,G,I:K  entered values: E=0.169, G=0.189, I=0.069, J=0.039, K=0.03  fmt 0.00%
    L  =F19*I19*$K$2   <- as written in L19  (pattern 1 of 8 in this row)  fmt #,##0
        values: L=8961.5682
    M  =F19*J19*K2   <- as written in M19  (pattern 2 of 8 in this row)  fmt #,##0
        values: M=5065.2342
    N  =F19*K19*K3   <- as written in N19  (pattern 3 of 8 in this row)  fmt #,##0
        values: N=3896.334
    O  =L19*K4   <- as written in O19  (pattern 4 of 8 in this row)  fmt #,##0
        values: O=8961.5682
    P  =M19*K4   <- as written in P19  (pattern 5 of 8 in this row)  fmt #,##0
        values: P=5065.2342
    Q  =N19*K5   <- as written in Q19  (pattern 6 of 8 in this row)  fmt #,##0
        values: Q=3896.334
    S  =P19   <- as written in S19  (pattern 7 of 8 in this row)  fmt #,##0
        values: S=5065.2342
    T  =P19*0.15   <- as written in T19  (pattern 8 of 8 in this row)  fmt 0
        values: T=759.78513
    R  EMPTY (no value, no formula)
[20] C="Nyemba"
    D,F,H  entered values: D=215443, F=36410, H=40719  fmt #,##0
    E,G,I:K  entered values: E=0.169, G=0.189, I=0.069, J=0.039, K=0.03  fmt 0.00%
    L  =F20*I20*$K$2   <- as written in L20  (pattern 1 of 8 in this row)  fmt #,##0
        values: L=6531.954
    M  =F20*J20*K3   <- as written in M20  (pattern 2 of 8 in this row)  fmt #,##0
        values: M=3691.974
    N  =F20*K20*K4   <- as written in N20  (pattern 3 of 8 in this row)  fmt #,##0
        values: N=1092.3
    O  =L20*K4   <- as written in O20  (pattern 4 of 8 in this row)  fmt #,##0
        values: O=6531.954
    P  =M20*K4   <- as written in P20  (pattern 5 of 8 in this row)  fmt #,##0
        values: P=3691.974
    Q  =N20*K5   <- as written in Q20  (pattern 6 of 8 in this row)  fmt #,##0
        values: Q=1092.3
    S  =P20   <- as written in S20  (pattern 7 of 8 in this row)  fmt #,##0
        values: S=3691.974
    T  =P20*0.15   <- as written in T20  (pattern 8 of 8 in this row)  fmt 0
        values: T=553.7961
    R  EMPTY (no value, no formula)
[21] B="TOTAL"
    D,F,H,O:Q  entered values: D=511023, F=86363, H=96584, O=15494, P=8757, Q=6736  fmt #,##0
    L:N,S:T  =sum(L19:L20)   <- as written in L21  fmt #,##0
        values: L=15493.5222, M=8757.2082, N=4988.634, S=8757.2082, T=1313.58123
    E,G,I:K,R  EMPTY (no value, no formula)
[23] A="YEAR 3 2021" | B="REGION" | C="District" | D="Population 2023 covered by IRC programs" | E="% children 6 - 59 months" | F="Number of children 6-59 months" | G="% children 0 - 59 months" | H="Number of children 0-59 months" | I="Acute Malnutrition Prevalence (SMART)" | L="Number of children suffering of acute malnutrition" | O="Caseload based on coverage chosen" | S="BENEFICIAIRES"
[25] L="6-59 MONTHS" | O="6-59 MONTHS"
[26] I="Global" | J="Severe" | K="Moderate" | L="Global" | M="Severe" | N="Moderate" | O="Global" | P="Severe" | Q="Moderate" | S="OTP" | T="SC (15%)"
[27] B="Tanganyika" | C="Kalemie"
    D,F,H  entered values: D=305334, F=51601, H=57708  fmt #,##0
    E,G,I:K  entered values: E=0.169, G=0.189, I=0.069, J=0.039, K=0.03  fmt 0.00%
    L  =F27*I27*K2   <- as written in L27  (pattern 1 of 8 in this row)  fmt #,##0
        values: L=9257.2194
    M  =F27*J27*K2   <- as written in M27  (pattern 2 of 8 in this row)  fmt #,##0
        values: M=5232.3414
    N  =F27*K27*K3   <- as written in N27  (pattern 3 of 8 in this row)  fmt #,##0
        values: N=4024.878
    O  =L27*K4   <- as written in O27  (pattern 4 of 8 in this row)  fmt #,##0
        values: O=9257.2194
    P  =M27*K4   <- as written in P27  (pattern 5 of 8 in this row)  fmt #,##0
        values: P=5232.3414
    Q  =N27*K5   <- as written in Q27  (pattern 6 of 8 in this row)  fmt #,##0
        values: Q=4024.878
    S  =P27   <- as written in S27  (pattern 7 of 8 in this row)  fmt #,##0
        values: S=5232.3414
    T  =0.15*S27   <- as written in T27  (pattern 8 of 8 in this row)  fmt #,##0
        values: T=784.85121
    R  EMPTY (no value, no formula)
[28] C="Nyemba"
    D,F,H  entered values: D=222553, F=37611, H=42063  fmt #,##0
    E,G,I:K  entered values: E=0.169, G=0.189, I=0.069, J=0.039, K=0.03  fmt 0.00%
    L  =F28*I28*K2   <- as written in L28  (pattern 1 of 8 in this row)  fmt #,##0
        values: L=6747.4134
    M  =F28*J28*K2   <- as written in M28  (pattern 2 of 8 in this row)  fmt #,##0
        values: M=3813.7554
    N  =F28*K28*K3   <- as written in N28  (pattern 3 of 8 in this row)  fmt #,##0
        values: N=2933.658
    O  =L28*K4   <- as written in O28  (pattern 4 of 8 in this row)  fmt #,##0
        values: O=6747.4134
    P  =M28*K4   <- as written in P28  (pattern 5 of 8 in this row)  fmt #,##0
        values: P=3813.7554
    Q  =N28*K5   <- as written in Q28  (pattern 6 of 8 in this row)  fmt #,##0
        values: Q=2933.658
    S  =P28   <- as written in S28  (pattern 7 of 8 in this row)  fmt #,##0
        values: S=3813.7554
    T  =0.15*S28   <- as written in T28  (pattern 8 of 8 in this row)  fmt #,##0
        values: T=572.06331
    R  EMPTY (no value, no formula)
[29] B="TOTAL"
    D,F,H  entered values: D=527887, F=89212, H=99771  fmt #,##0
    L:Q,S:T  =sum(L27:L28)   <- as written in L29  fmt #,##0
        values: L=16004.6328, M=9046.0968, N=6958.536, O=16004.6328, P=9046.0968, Q=6958.536, S=9046.0968, T=1356.91452
    E,G,I:K,R  EMPTY (no value, no formula)
```
