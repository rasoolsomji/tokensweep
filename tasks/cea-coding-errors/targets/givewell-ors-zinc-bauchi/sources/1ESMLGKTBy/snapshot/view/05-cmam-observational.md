# CMAM (observational)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Community-based management of acute malnutrition (observational data)" | B="Andrew" | C="Caitlin" | D="Chelsea" | E="Chris" | F="Elie" | G="Holden" | H="Isabel" | I="James" | J="Josh" | K="Natalie" | L="Sophie" | M="Anyone"
[2] A="Mortality reduction from CMAM"
[3] A="Annual percent mortality of children with SAM; no intervention" [note]
    B:L  entered values: B=0.207, C=0.207, D=0.207, E=0.207, F=0.207, G=0.207, H=0.207, I=0.207, J=0.207, K=0.207, L=0.207  fmt 0.0%
[4] A="Percent mortality in observational studies of CMAM for SAM" [note]
    B:L  entered values: B=0.041, C=0.041, D=0.041, E=0.041, F=0.041, G=0.041, H=0.041, I=0.041, J=0.041, K=0.041, L=0.041  fmt 0.0%
[5] A="Percent of children treated with CMAM whose death is averted"
    B:L  =B3-B4   <- as written in B5  fmt 0.0%
        values: B=0.166, C=0.166, D=0.166, E=0.166, F=0.166, G=0.166, H=0.166, I=0.166, J=0.166, K=0.166, L=0.166
[6] A="Replicability adjustment for observational evidence" [note]
    B:L  =index(Parameters!$A$1:$AAR$81,match($A6,Parameters!$A$1:$A$81,0),match(B$1,Parameters!$A$1:$AAR$1,0))   <- as written in B6
        values: B=0.7, C=0.7, D=0.7, E=0.7, F=0.7, G=0.7, H=0.7, I=0.7, J=0.7, K=0.7, L=0.7
[7] A="External validity adjustment for observational evidence" [note]
    B:L  =index(Parameters!$A$1:$AAR$81,match($A7,Parameters!$A$1:$A$81,0),match(B$1,Parameters!$A$1:$AAR$1,0))   <- as written in B7
        values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8
[8] A="Adjusted percent of children treated with CMAM whose death is averted"
    B:L  =B5*B6*B7   <- as written in B8  fmt 0.00%
        values: B=0.09296, C=0.09296, D=0.09296, E=0.09296, F=0.09296, G=0.09296, H=0.09296, I=0.09296, J=0.09296, K=0.09296, L=0.09296
[9] A="Units of value for treating one child with CMAM (mortality)"
    B:L  ='Moral weights'!B9*B8   <- as written in B9
        values: B=0.74368, C=3.7184, D=7.4368, E=4.648, F=1.3944, G=0.9296, H=3.34656, I=2.8371392, J=0.9296, K=4.648, L=0.01328
[11] A="Adult consumption benefits of CMAM"
[12] A="Weight-for-height z-score gain with treatment" [note]
    B:L  entered values: B=1.06, C=1.06, D=1.06, E=1.06, F=1.06, G=1.06, H=1.06, I=1.06, J=1.06, K=1.06, L=1.06
[13] A="Replicability adjustment for RCT evidence" [note]
    B:L  =index(Parameters!$A$1:$AAR$81,match($A13,Parameters!$A$1:$A$81,0),match(B$1,Parameters!$A$1:$AAR$1,0))   <- as written in B13
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1
[14] A="External validity adjustment for RCT evidence" [note]
    B:L  =index(Parameters!$A$1:$AAR$81,match($A14,Parameters!$A$1:$A$81,0),match(B$1,Parameters!$A$1:$AAR$1,0))   <- as written in B14
        values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8
[15] A="Likelihood of timely weight-for-height regain in the absence of treatment" [note]
    B:L  =index(Parameters!$A$1:$AAR$81,match($A15,Parameters!$A$1:$A$81,0),match(B$1,Parameters!$A$1:$AAR$1,0))   <- as written in B15
        values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5
[16] A="Adjusted weight-for-height z-score gain with treatment vs. no treatment" [note]
    B:L  =B12*B13*B14*B15   <- as written in B16
        values: B=0.424, C=0.424, D=0.424, E=0.424, F=0.424, G=0.424, H=0.424, I=0.424, J=0.424, K=0.424, L=0.424
[17] A="Gain in adult earnings per 1 z-score gain in 0-2 year growth (%)" [note]
    B:L  entered values: B=0.0364, C=0.0364, D=0.0364, E=0.0364, F=0.0364, G=0.0364, H=0.0364, I=0.0364, J=0.0364, K=0.0364, L=0.0364  fmt 0.00%
[18] A="Percent gain in adult earnings due to CMAM intervention"
    B  =B16*B17   <- as written in B18  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0154336
    C:L  =C12*C17   <- as written in C18  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.038584, D=0.038584, E=0.038584, F=0.038584, G=0.038584, H=0.038584, I=0.038584, J=0.038584, K=0.038584, L=0.038584
[19] A="Median annual consumption in target population" [note]
    B  =Consumption!C41   <- as written in B19  (pattern 1 of 11 in this row)  fmt "$"#,##0.00
        values: B=489.72
    C  =Consumption!C41   <- as written in C19  (pattern 2 of 11 in this row)  fmt "$"#,##0.00
        values: C=489.72
    D  =Consumption!C41   <- as written in D19  (pattern 3 of 11 in this row)  fmt "$"#,##0.00
        values: D=489.72
    E  =Consumption!C41   <- as written in E19  (pattern 4 of 11 in this row)  fmt "$"#,##0.00
        values: E=489.72
    F  =Consumption!C41   <- as written in F19  (pattern 5 of 11 in this row)  fmt "$"#,##0.00
        values: F=489.72
    G  =Consumption!C41   <- as written in G19  (pattern 6 of 11 in this row)  fmt "$"#,##0.00
        values: G=489.72
    H  =Consumption!C41   <- as written in H19  (pattern 7 of 11 in this row)  fmt "$"#,##0.00
        values: H=489.72
    I  =Consumption!C41   <- as written in I19  (pattern 8 of 11 in this row)  fmt "$"#,##0.00
        values: I=489.72
    J  =Consumption!C41   <- as written in J19  (pattern 9 of 11 in this row)  fmt "$"#,##0.00
        values: J=489.72
    K  =Consumption!C41   <- as written in K19  (pattern 10 of 11 in this row)  fmt "$"#,##0.00
        values: K=489.72
    L  =Consumption!C41   <- as written in L19  (pattern 11 of 11 in this row)  fmt "$"#,##0.00
        values: L=489.72
[20] A="Absolute annual gain in adult earnings due to CMAM intervention"
    B:L  =B19*B18   <- as written in B20  fmt "$"#,##0.00
        values: B=7.558142592, C=18.89535648, D=18.89535648, E=18.89535648, F=18.89535648, G=18.89535648, H=18.89535648, I=18.89535648, J=18.89535648, K=18.89535648, L=18.89535648
[21] A="Annual increase in ln(consumption) for CMAM intervention"
    B:L  =ln(B19+B20)-ln(B19)   <- as written in B21  fmt 0.000
        values: B=0.01531571339, C=0.03785824696, D=0.03785824696, E=0.03785824696, F=0.03785824696, G=0.03785824696, H=0.03785824696, I=0.03785824696, J=0.03785824696, K=0.03785824696, L=0.03785824696
[22] A="Present value of all gains in ln(consumption) for CMAM intervention"
    B:L  =pv(Parameters!B3,Parameters!B7+Parameters!B8,-B21)-pv(Parameters!B3,Parameters!B8,-B21)   <- as written in B22  fmt #,##0.00
        values: B=0.1019259442, C=0.2519463161, D=0.3761730272, E=0.4327134683, F=0.578534107, G=0.578534107, H=0.3761730272, I=0.2519463161, J=0.4327134683, K=0.4327134683, L=0.2519463161
[23] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:L  ='Moral weights'!B2/ln(2)   <- as written in B23  fmt 0.00
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[24] A="Units of value for treating one child with CMAM (consumption)"
    B:L  =B22*B23   <- as written in B24  fmt 0.000
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[26] A="Intervention cost"
[27] A="Cost of CMAM in USD" [note]
    B:L  entered values: B=185, C=185, D=185, E=185, F=185, G=185, H=185, I=185, J=185, K=185, L=185  fmt "$"#,##0
[29] A="Results"
[30] A="Units of value per dollar donated"
    B:L  =(B9+B24)/B27   <- as written in B30  fmt #,##0.00
        values: B=0.004019891892, C=0.02009945946, D=0.04019891892, E=0.02512432432, F=0.007537297297, G=0.005024864865, H=0.01808951351, I=0.01533588757, J=0.005024864865, K=0.02512432432, L=7.178378378e-05
[31] A="Total units of value per $10,000 donated"
    B:L  =B30*10000   <- as written in B31  fmt #,##0.00
        values: B=40.19891892, C=200.9945946, D=401.9891892, E=251.2432432, F=75.37297297, G=50.24864865, H=180.8951351, I=153.3588757, J=50.24864865, K=251.2432432, L=0.7178378378
[33] A="Outcome metric (select below)"
[34] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF"
    B:M  =iferror((index('Moral weights'!$A$1:$ZX$70,match(CONCATENATE("Value assigned to ",mid($A34, 30,1000)),'Moral weights'!$A$1:$A$70,0),match(B$1,'Moral weights'!$A$1:$ZX$1,0))/B31)*10000," ")   <- as written in B34  fmt "$"#,##0
        values: B=1990.10327, C=1990.10327, D=1990.10327, E=1990.10327, F=1990.10327, G=1990.10327, H=1990.10327, I=1990.10327, J=1990.10327, K=1990.10327, L=1990.10327, M=
[36] A="Contribution of each outcome to overall cost-effectiveness"
[37] A="Percent of [intervention]'s cost-effectiveness coming from averting mortality"
    B:L  =B9/(B9+B24)   <- as written in B37  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1
[38] A="Percent of [intervention]'s cost-effectiveness coming from increasing adult consumption"
    B:L  =1-B37   <- as written in B38  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
```
