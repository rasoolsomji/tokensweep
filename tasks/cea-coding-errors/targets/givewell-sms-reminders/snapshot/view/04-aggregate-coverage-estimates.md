# Aggregate coverage estimates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="What is this? This tab estimates the aggregate vaccine coverage estimates for Nigeria"
[3] C="2021 Multiple Indicator Cluster Survey (MICS) estimates of immunisation coverage"
[4] C="Source:" | D="Nigeria 2021 MICS Survey Findings Report, pp. 172-175"
[6] C="Reporting bias adjustment" [note]
    D  entered values: D=0.99274  fmt 0%
[8] D="Unadjusted coverage estimates" | M="Coverage estimates adjusted for reporting bias" | V="Imputed Coverage"
[9] D="BCG" | E="Measles1" | F="Measles2" | G="Penta1" [note] | H="Penta2" [note] | I="Penta3" [note] | J="PCV1" | K="PCV2" | L="PCV3" | M="BCG" | N="Measles1" | O="Measles2" | P="Penta1" | Q="Penta2" | R="Penta3" | S="PCV1" | T="PCV2" | U="PCV3" | V="Rota 1 (estimated based on Penta1 and PCV1)" | W="Rota 2 (estimated based on Penta2 and PCV2)"
[10] C="Nigeria"
    D:L  entered values: D=0.741, E=0.603, F=0.375, G=0.703, H=0.646, I=0.566, J=0.691, K=0.626, L=0.547  fmt 0.0%
    M:U  =D10*$D$6   <- as written in M10  (pattern 1 of 3 in this row)  fmt 0.0%
        values: M=0.73562034, N=0.59862222, O=0.3722775, P=0.69789622, Q=0.64131004, R=0.56189084, S=0.68598334, T=0.62145524, U=0.54302878
    V  =AVERAGE(P10,S10)   <- as written in V10  (pattern 2 of 3 in this row)  fmt 0.0%
        values: V=0.69193978
    W  =AVERAGE(T10,Q10)   <- as written in W10  (pattern 3 of 3 in this row)  fmt 0.0%
        values: W=0.63138264
[12] B="Contribution of different vaccines to overall effect size"
[13] B="Source:" | C=""Vaccination coverage at time of IHME data" tab"
[14] B="Notes:" | C="We want to aggregate coverage estimates for individual vaccine doses to a single estimate of baseline coverage, such that greater weight is given to vaccine doses which contribute more to the primary benefit of an SMS reminders program (averting under 5 deaths from vaccine-preventable diseases). To do this, we use the below table which reports the contribution of each vaccine dose to the primary p…"
[16] C="Percent contribution to under 5 mortality reduction, with Penta aggregated"
[17] E="Nigeria"
[18] C="BCG"
    E  ='Vaccination coverage at time of'!C126   <- as written in E18  fmt 0.000
        values: E=0
[19] C="Measles1"
    E  ='Vaccination coverage at time of'!C127   <- as written in E19  fmt 0.000
        values: E=0.08445126907
[20] C="Measles2"
    E  ='Vaccination coverage at time of'!C128   <- as written in E20  fmt 0.000
        values: E=0.00496772171
[21] C="Penta1"
    E  ='Vaccination coverage at time of'!C129   <- as written in E21  fmt 0.000
        values: E=0.08375406734
[22] C="Penta2"
    E  ='Vaccination coverage at time of'!C130   <- as written in E22  fmt 0.000
        values: E=0.1316135344
[23] C="Penta3"
    E  ='Vaccination coverage at time of'!C131   <- as written in E23  fmt 0.000
        values: E=0.02392973352
[24] C="PCV1"
    E  ='Vaccination coverage at time of'!C132   <- as written in E24  fmt 0.000
        values: E=0.153810619
[25] C="PCV2"
    E  ='Vaccination coverage at time of'!C133   <- as written in E25  fmt 0.000
        values: E=0.2417024013
[26] C="PCV3"
    E  ='Vaccination coverage at time of'!C134   <- as written in E26  fmt 0.000
        values: E=0.04394589115
[27] C="Rota1"
    E  ='Vaccination coverage at time of'!C135   <- as written in E27  fmt 0.000
        values: E=0.1970510481
[28] C="Rota2"
    E  ='Vaccination coverage at time of'!C136   <- as written in E28  fmt 0.000
        values: E=0.03477371437
[30] B="Aggregate baseline coverage estimates"
[32] C="Country" | D="Aggregate vaccine coverage"
[33] C="Nigeria"
    D  =SUMPRODUCT((M10:W10),TRANSPOSE(E18:E28))   <- as written in D33  fmt 0%
        values: D=0.6465920114
```
