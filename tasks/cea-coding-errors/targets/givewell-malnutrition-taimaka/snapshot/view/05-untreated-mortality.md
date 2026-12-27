# Untreated mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Nigeria, Gombe state" | C="Notes"
[2] A="Mortality rate in children 6-59 months with age structure of CMAM admissions"
[3] A="Under-5 mortality rate, 2021, IHME GBD" | D="6x"
    B  =2741.40313420382/100000   <- as written in B3  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.02741403134
    C  =0.5*365/10000   <- as written in C3  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.01825
[4] A="Adjustment factor for all-cause mortality rate, based on non-GBD sources" | D="3.5x"
    B  =E53   <- as written in B4  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.177788618
    C  =0.3*365/10000   <- as written in C4  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.01095
[5] A="2021 Under-5 mortality rate with weight on other estimates"
    B  =B3*B4   <- as written in B5  fmt 0.00%
        values: B=0.03228793409
[6] A="External validity adjustment for current food insecurity situation" [note]
    B  entered values: B=1  fmt #,##0.0
[7] A="Under-5 mortality rate, 2021, adjusted for external validity"
    B  =B5*B6   <- as written in B7  fmt 0.00%
        values: B=0.03228793409
[8] A="Under-5 mortality rate, SMART surveys, 2020-2022" [note]
    B  entered values: B=0  fmt 0%
[9] A="Weight to the IHME GBD adjusted estimate" [note]
    B  entered values: B=1  fmt 0%
[10] A="Weight to the SMART survey estimate" [note]
    B  entered values: B=0  fmt 0%
[11] A="Under-5 mortality rate, weighted best guess"
    B  =AVERAGE.WEIGHTED(B7:B8,B9:B10)   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps  fmt 0.00%
        values: B=0.03228793409
[12] A="Proportion of under-5 deaths that occur in children 6-59 months" [note]
    B  =average(1-(sum('Population calc'!I6:I8)/'Population calc'!I5),D85)   <- as written in B12  fmt 0%
        values: B=0.5894261957
[13] A="Annualized mortality rate of children 6-59 months, 2021"
    B  =(60/54)*B12*B11   <- as written in B13  fmt 0.00%
        values: B=0.02114594906
[14] A="Mortality age weighting factor for deaths occurring 6-11 months" [note]
    B  =$C77   <- as written in B14  fmt #,##0.00
        values: B=1.744548287
[15] A="Mortality age weighting factor for deaths occurring 12-23 months" [note]
    B  =$C78   <- as written in B15  fmt #,##0.00
        values: B=1.059190031
[16] A="Mortality age weighting factor for deaths occurring 24-35 months" [note]
    B  =$C79   <- as written in B16  fmt #,##0.00
        values: B=1.043613707
[17] A="Mortality age weighting factor for deaths occurring 36-47 months" [note]
    B  =$C80   <- as written in B17  fmt #,##0.00
        values: B=0.6230529595
[18] A="Mortality age weighting factor for deaths occurring 48-59 months" [note]
    B  =$C81   <- as written in B18  fmt #,##0.00
        values: B=0.5295950156
[19] A="Estimated annual mortality rate for children 6-11 months"
    B  =B$13*B14   <- as written in B19  fmt 0.0%
        values: B=0.0368901292
[20] A="Estimated annual mortality rate for children 12-23 months"
    B  =B$13*B15   <- as written in B20  fmt 0.0%
        values: B=0.02239757845
[21] A="Estimated annual mortality rate for children 24-35 months"
    B  =B$13*B16   <- as written in B21  fmt 0.0%
        values: B=0.02206820229
[22] A="Estimated annual mortality rate for children 36-47 months"
    B  =B$13*B17   <- as written in B22  fmt 0.0%
        values: B=0.01317504614
[23] A="Estimated annual mortality rate for children 48-59 months"
    B  =B$13*B18   <- as written in B23  fmt 0.0%
        values: B=0.01119878922
[24] A="Proportion of 6-59 month admissions occurring 6-11 months" [note]
    B  entered values: B=0.3649  fmt 0.0%
[25] A="Proportion of 6-59 month admissions occurring 12-23 months" [note]
    B  entered values: B=0.4766  fmt 0.0%
[26] A="Proportion of 6-59 month admissions occurring 24-35 months" [note]
    B  entered values: B=0.1283  fmt 0.0%
[27] A="Proportion of 6-59 month admissions occurring 36-47 months" [note]
    B  entered values: B=0.0204  fmt 0.0%
[28] A="Proportion of 6-59 month admissions occurring 48-59 months" [note]
    B  entered values: B=0.0098  fmt 0.0%
[29] A="Mortality rate in children 6-59 months with age distribution of CMAM admissions"
    B  =SUMPRODUCT(B19:B23,B24:B28)   <- as written in B29  fmt 0.00%
        values: B=0.02734576346
[31] A="Prevalence of MAM and SAM"
[32] A="Prevalence of untreated acute malnutrition (MAM and SAM) in children 6-59 months" [note]
    B  =sum(H61:I61)   <- as written in B32  fmt 0.00%
        values: B=0.1279629013
[33] A="External validity adjustment for current food insecurity situation" [note] | C="We don't add an adjustment here, because we are using recent prevalence/coverage data from Taimaka (see below)."
    B  entered values: B=1  fmt 0.0
[34] A="Adjusted prevalence of untreated acute malnutrition (MAM and SAM) in children 6-59 months"
    B  =B32*B33   <- as written in B34  fmt 0.0%
        values: B=0.1279629013
[35] A="Adjusted prevalence of non-malnourished and treated malnourished children 6-59 months"
    B  =1-B34   <- as written in B35  fmt 0.0%
        values: B=0.8720370987
[36] A="Prevalence of untreated SAM in children 6-59 months"
    B  =G61*(1-E61)   <- as written in B36  fmt 0.0%
        values: B=0.03487171526
[37] A="Adjusted prevalence of untreated MAM in children 6-59 months"
    B  =B34-B38   <- as written in B37  fmt 0.0%
        values: B=0.09309118608
[38] A="Adjusted prevalence of untreated SAM in children 6-59 months"
    B  =B36*B33   <- as written in B38  fmt 0.0%
        values: B=0.03487171526
[40] A="Mortality rate of untreated children by nutritional status"
[41] A="Mortality ratio for children 6-59 months with untreated MAM compared to non-malnourished and treated malnourished children" [note]
    B  entered values: B=2.44  fmt 0.00
[42] A="Mortality ratio for children 6-59 months with untreated SAM compared to non-malnourished and treated malnourished children" [note]
    B  entered values: B=6.39  fmt 0.00
[43] A="Mortality ratio for children 6-59 months with untreated acute malnutrition (MAM and SAM) compared to non-malnourished and treated malnourished children"
    B  =AVERAGE.WEIGHTED(B41:B42,B37:B38)   <- Google-only formula recovered from the export wrapper, as in B43; the stored result is all the export keeps  fmt 0.00
        values: B=3.516431324
[44] A="Annual all-cause mortality rate of non-malnourished and treated malnourished children 6-59 months"
    B  =B29/(B34*B43+B35)   <- as written in B44  fmt 0.00%
        values: B=0.02068499217
[45] A="Annual all-cause mortality rate of children 6-59 months with untreated MAM"
    B  =B44*B41   <- as written in B45  fmt 0.0%
        values: B=0.0504713809
[46] A="Annual all-cause mortality rate of children 6-59 months with untreated SAM"
    B  =B44*B42   <- as written in B46  fmt 0.0%
        values: B=0.1321771
[47] A="Percent of total mortality occurring in non-malnourished children 6-59 months" [note]
    B  =(B44*B35)/((B44*B35)+(B45*B37)+(B46*B38))   <- as written in B47  fmt 0%
        values: B=0.6596298027
[48] A="Percent of total mortality occurring in MAM children 6-59 months" [note]
    B  =(B45*B37)/((B44*B35)+(B45*B37)+(B46*B38))   <- as written in B48  fmt 0%
        values: B=0.1718160371
[49] A="Percent of total mortality occurring in SAM children 6-59 months" [note]
    B  =(B46*B38)/((B44*B35)+(B45*B37)+(B46*B38))   <- as written in B49  fmt 0%
        values: B=0.1685541601
[51] A="Mortality estimates"
[52] B="Probability of death under 5, Gombe state, Nigeria" | C="Weights" [note] | D="Probability of death under age 5, weighted estimate" | E="Adjustment factor, GBD 2021 to weighted estimate"
[53] A="IHME GBD 2021" [note]
    B  entered values: B=12.3
    C  entered values: C=0.4  fmt 0%
    D  =AVERAGE.WEIGHTED(B53:B55,C53:C55)   <- Google-only formula recovered from the export wrapper, as in D53; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.0
        values: D=14.4868
    E  =D53/B53   <- as written in E53  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=1.177788618
[54] A="UN IGME" [note]
    B  entered values: B=18.034  fmt #,##0.0
    C  entered values: C=0.2  fmt 0%
[55] A="MICS 2021, with regression to zonal mean" [note]
    B  entered values: B=14.9
    C  entered values: C=0.4  fmt 0%
[57] A="Prevalence/coverage of MAM and SAM"
[60] A="MAM prevalence, children 6-59 months, Taimaka best guess, mid 2023 to early 2024" | B="SAM prevalence, children 6-59 months, Taimaka best guess, mid 2023 to early 2024" | C="Proportion of admissions that are malnourished based on WHZ only, total guess" | D="MAM coverage without Taimaka, best guess" | E="SAM coverage without Taimaka, best guess" | F="MAM prevalence, children 6-59 months, best guess, mid 2023 to early 2024" | G="SAM prevalence, children 6-59 months, best guess, mid 2023 to early 2024" | H="Untreated MAM prevalence, children 6-59 months, best guess, mid 2023 to early 2024" | I="Untreated SAM prevalence, children 6-59 months, best guess, mid 2023 to early 2024"
[61]
    A:B  entered values: A=0.0821, B=0.031  fmt 0.00%
    C  =average(0.15,0.1)   <- as written in C61  (pattern 1 of 6 in this row)  fmt 0%
        values: C=0.125
    D  ='Treatment change'!B36/2   <- as written in D61  (pattern 2 of 6 in this row)  fmt 0.0%
        values: D=0.007858857219
    E  ='Treatment change'!B36   <- as written in E61  (pattern 3 of 6 in this row)  fmt 0.0%
        values: E=0.01571771444
    F  =A61/(1-C61)   <- as written in F61  (pattern 4 of 6 in this row)  fmt 0.0%
        values: F=0.09382857143
    G  =B61/(1-C61)   <- as written in G61  (pattern 5 of 6 in this row)  fmt 0.0%
        values: G=0.03542857143
    H:I  =F61*(1-D61)   <- as written in H61  (pattern 6 of 6 in this row)  fmt 0.0%
        values: H=0.09309118608, I=0.03487171526
[63] A="Age structure supplementary calculations" [note]
[65] A="Chad" | D="Ethiopia" | G="Mali" | J="Nigeria"
[66] A="Age (months)" | B="Mortality rate" | D="Age (months)" | E="Mortality rate" | G="Age (months)" | H="Mortality rate" | J="Age (months)" | K="Mortality rate"
[67] A="0-5" | D="0-5" | G="0-5" | J="0-5"
    B,E,H,K  entered values: B=0.05, E=0.04, H=0.044, K=0.052  fmt 0.0%
    C,F,I  EMPTY (no value, no formula)
[68]
    A,D,G,J  entered values: A=44723, D=44723, G=44723, J=44723  fmt m-d
    B,E,H,K  entered values: B=0.022, E=0.007, H=0.011, K=0.016  fmt 0.0%
    C,F,I  EMPTY (no value, no formula)
[69] A="6-11 (annualized)" | D="6-11 (annualized)" | G="6-11 (annualized)" | J="6-11 (annualized)"
    B,E,H,K  =B68*2   <- as written in B69  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.044, E=0.014, H=0.022, K=0.032
    L  =K69/average(K69:K73)   <- as written in L69  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: L=1.553398058
    C,F,I  EMPTY (no value, no formula)
[70]
    A,D,G,J  entered values: A=44918, D=44918, G=44918, J=44918  fmt m-d
    B,E,H,K  entered values: B=0.024, E=0.002, H=0.015, K=0.027  fmt 0.0%
    L  =K70/average(K70:K74)   <- as written in L70  fmt #,##0.00
        values: L=1.521126761
    C,F,I  EMPTY (no value, no formula)
[71] A="24-35" | D="24-35" | G="24-35" | J="24-35"
    B,E,H,K  entered values: B=0.02, E=0.005, H=0.017, K=0.025  fmt 0.0%
    L  =K71/average(K71:K75)   <- as written in L71  fmt #,##0.00
        values: L=1.704545455
    C,F,I  EMPTY (no value, no formula)
[72] A="36-47" | D="36-47" | G="36-47" | J="36-47"
    B,E,H,K  entered values: B=0.015, E=0.004, H=0.009, K=0.012  fmt 0.0%
    L  =K72/average(K72:K75)   <- as written in L72  fmt #,##0.00
        values: L=1.263157895
    C,F,I  EMPTY (no value, no formula)
[73] A="48-59" | D="48-59" | G="48-59" | J="48-59"
    B,E,H,K  entered values: B=0.014, E=0.006, H=0.007, K=0.007  fmt 0.0%
    L  =K73/average(K73:K76)   <- as written in L73  fmt #,##0.00
        values: L=1
    C,F,I  EMPTY (no value, no formula)
[75] A="Mean of four locations"
[76] A="Age (months)" | B="Annual mortality rate" | C="Mortality age weighting factor"
[77]
    A  entered values: A=44723  fmt m-d
    B  =(B69+E69+H69+K69)/4   <- as written in B77  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.028
    C  =B77/AVERAGE(B$77:B$81)   <- as written in C77  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.744548287
[78]
    A  entered values: A=44918  fmt m-d
    B  =(B70+E70+H70+K70)/4   <- as written in B78  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.017
    C  =B78/AVERAGE(B$77:B$81)   <- as written in C78  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.059190031
[79] A="24-35"
    B  =(B71+E71+H71+K71)/4   <- as written in B79  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.01675
    C  =B79/AVERAGE(B$77:B$81)   <- as written in C79  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.043613707
[80] A="36-47"
    B  =(B72+E72+H72+K72)/4   <- as written in B80  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.01
    C  =B80/AVERAGE(B$77:B$81)   <- as written in C80  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.6230529595
[81] A="48-59"
    B  =(B73+E73+H73+K73)/4   <- as written in B81  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.0085
    C  =B81/AVERAGE(B$77:B$81)   <- as written in C81  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.5295950156
[83] A="Proportion of under-5 deaths that occur in children 6-59 months"
[84] A="Chad" | B="Ethiopia" | C="Mali" | D="Nigeria"
[85]
    A  =(B68+B70+B71+B72+B73)/(B68+B70+B71+B72+B73+B67)   <- as written in A85  (pattern 1 of 4 in this row)  fmt 0%
        values: A=0.6551724138
    B  =(E68+E70+E71+E72+E73)/(E68+E70+E71+E72+E73+E67)   <- as written in B85  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.375
    C  =(H68+H70+H71+H72+H73)/(H68+H70+H71+H72+H73+H67)   <- as written in C85  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.572815534
    D  =(K68+K70+K71+K72+K73)/(K68+K70+K71+K72+K73+K67)   <- as written in D85  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.6258992806
```
