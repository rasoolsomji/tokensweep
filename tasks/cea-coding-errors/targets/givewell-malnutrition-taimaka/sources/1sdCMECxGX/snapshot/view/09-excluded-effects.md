# Excluded effects

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Adjustments for excluded effects" | B="Niger, Dakoro and Mirriah departments" | D="Nigeria, Kaita LGA, Katsina state"
[2] A="Treatment costs averted from lower risk among complicated SAM cases" [note]
    B,D  entered values: B=0.03, D=0.03  fmt 0%
[3] A="Malnutrition morbidity" [note]
    B,D  entered values: B=0.09, D=0.09  fmt 0%
[4] A="Investment of income increases" [note]
    B,D  entered values: B=0.05, D=0.05  fmt 0%
[5] A="Drug resistance" [note]
    B,D  entered values: B=-0.04, D=-0.04  fmt 0%
[6] A="Marginal funding goes to lower priority areas" [note]
    B,D  entered values: B=0, D=0  fmt 0%
[7] A="Morbidity due to increased risk of overweight and obesity from antibiotic and RUTF exposure" [note]
    B,D  entered values: B=-0.02, D=-0.02  fmt 0%
[8] A="Averted long-term SAM morbidity due to MAM treatment preventing SAM" [note]
    B,D  entered values: B=0.02, D=0.02  fmt 0%
[9] A="Benefits of malnutrition treatment not captured in historical analysis" [note]
    B  =(B26+0.03)*'Main CEA'!B102   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.09631438408
    D  =(B25+0.03)*'Main CEA'!C102   <- as written in D9  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.06505780086
[10] A="Adjustment for infant deaths" [note]
    B,D  entered values: B=0.001404266272, D=0.001404266272  fmt 0.0%
[11] A="Benefits for other pediatric care support" [note] | D="-"
    B  entered values: B=0.19  fmt 0%
[12] A="Total adjustment factor for excluded effects"
    B,D  =sum(1,B2:B11)   <- as written in B12  fmt 0%
        values: B=1.41771865, D=1.196462067
[15] A="Supplemental figures from GiveWell CEA of vitamin A supplementation" [note]
[17] B="Burkina Faso" | C="Cameroon" | D="Côte d'Ivoire" | E="DRC" | F="Guinea" | G="Kenya" | H="Mali" | I="Niger" | J="Adamawa" | K="Akwa Ibom" | L="Benue" | M="Ekiti" | N="Nasarawa" | O="Taraba" | P="Anambra" | Q="Delta" | R="Ebonyi" | S="Edo" | T="Imo" | U="Kogi" | V="Ogun" | W="Osun" | X="Rivers"
[18] A="Reduction in all-cause mortality rates for all children treated"
    B:X  entered values: B=0.27, C=0.27, D=0.27, E=0.27, F=0.27, G=0.27, H=0.27, I=0.27, J=0.27, K=0.27, L=0.27, M=0.27, N=0.27, O=0.27, P=0.27, Q=0.27, R=0.27, S=0.27, T=0.27, U=0.27, V=0.27, W=0.27, X=0.27  fmt 0%
[19] A="Internal validity adjustment — VAS"
    B:X  entered values: B=0.74, C=0.74, D=0.74, E=0.74, F=0.74, G=0.74, H=0.74, I=0.74, J=0.74, K=0.74, L=0.74, M=0.74, N=0.74, O=0.74, P=0.74, Q=0.74, R=0.74, S=0.74, T=0.74, U=0.74, V=0.74, W=0.74, X=0.74  fmt 0%
[20] A="External validity adjustment (after additional adjustment)"
    B:X  entered values: B=0.34, C=0.54, D=0.31, E=0.41, F=0.29, G=0.3, H=0.3, I=0.58, J=0.3, K=0.16, L=0.22, M=0.18, N=0.27, O=0.37, P=0.13, Q=0.14, R=0.29, S=0.14, T=0.17, U=0.18, V=0.17, W=0.14, X=0.2  fmt 0%
[21] A="Reduction in all-cause mortality rates after adjustments"
    B:X  =B18*B19*B20   <- as written in B21  fmt 0%
        values: B=0.067932, C=0.107892, D=0.061938, E=0.081918, F=0.057942, G=0.05994, H=0.05994, I=0.115884, J=0.05994, K=0.031968, L=0.043956, M=0.035964, N=0.053946, O=0.073926, P=0.025974, Q=0.027972, R=0.057942, S=0.027972, T=0.033966, U=0.035964, V=0.033966, W=0.027972, X=0.03996
[23] A="Reduction in all-cause mortality rates from vitamin A supplementation-- country averages"
[24] A="Mali"
    B  =H21   <- as written in B24  fmt 0%
        values: B=0.05994
[25] A="Nigeria"
    B  =AVERAGE(J21:X21)   <- as written in B25  fmt 0%
        values: B=0.0407592
[26] A="Niger"
    B  =I21   <- as written in B26  fmt 0%
        values: B=0.115884
[27] A="Simple mean of all locations" [note]
    B  =(B21+C21+D21+E21+F21+G21+H21+I21+(AVERAGE(J21:X21)))/9   <- as written in B27  fmt 0%
        values: B=0.0726828
```
