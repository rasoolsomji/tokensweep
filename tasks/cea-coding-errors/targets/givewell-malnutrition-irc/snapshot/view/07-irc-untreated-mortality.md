# IRC Untreated mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="IRC"
[2] B="DRC (Tanganyika)" | C="Burkina Faso (Kadiogo)" | D="Somalia (Banadir, Galgadud, Mudug, Nugal)" | E="Niger (Tillabéri)" | F="Chad (Guera)"
[3] A="Mortality rate in children 6-59 months with age structure of CMAM admissions"
[4] A="Under-5 mortality rate, 2021, IHME" [note]
    B  =1213.56219160573/100000*B130   <- as written in B4  (pattern 1 of 5 in this row)  fmt 0.00%
        values: B=0.01370628849
    C  =2137.97470309037/100000*C130   <- as written in C4  (pattern 2 of 5 in this row)  fmt 0.00%
        values: C=0.01391700514
    D  =2082.43587406898/100000*D130   <- as written in D4  (pattern 3 of 5 in this row)  fmt 0.00%
        values: D=0.02063452231
    E  =1963.0476853401/100000*E130   <- as written in E4  (pattern 4 of 5 in this row)  fmt 0.00%
        values: E=0.02165075006
    F  =2554.38529413682/100000*F130   <- as written in F4  (pattern 5 of 5 in this row)  fmt 0.00%
        values: F=0.02562933843
[5] A="External validity adjustment for current food insecurity situation" [note]
    B:F  entered values: B=1, C=1, D=1, E=1, F=1  fmt #,##0.0
[6] A="Under-5 mortality rate, 2021, IHME, adjusted for current food insecurity situation"
    B:F  =B4*B5   <- as written in B6  fmt 0.00%
        values: B=0.01370628849, C=0.01391700514, D=0.02063452231, E=0.02165075006, F=0.02562933843
[7] A="Under-5 mortality rate, SMART surveys, 2020-2022"
    B  =0.78*365/10000   <- as written in B7  (pattern 1 of 5 in this row)  fmt 0.00%
        values: B=0.02847
    C  =0.25*365/10000   <- as written in C7  (pattern 2 of 5 in this row)  fmt 0.00%
        values: C=0.009125
    D  =0.32*365/10000   <- as written in D7  (pattern 3 of 5 in this row)  fmt 0.00%
        values: D=0.01168
    E  =1.15*365/10000   <- as written in E7  (pattern 4 of 5 in this row)  fmt 0.00%
        values: E=0.041975
    F  =0.65*365/10000   <- as written in F7  (pattern 5 of 5 in this row)  fmt 0.00%
        values: F=0.023725
[8] A="Weight to the IHME adjusted estimate" [note]
    B:F  entered values: B=3, C=3, D=3, E=3, F=3
[9] A="Weight to the SMART survey estimate" [note]
    B:F  entered values: B=1, C=1, D=1, E=1, F=1
[10] A="Under-5 mortality rate, best guess"
    B:F  =AVERAGE.WEIGHTED(B6:B7,B8:B9)   <- Google-only formula recovered from the export wrapper, as in B10; the stored result is all the export keeps  fmt 0.00%
        values: B=0.01739721637, C=0.01271900386, D=0.01839589173, E=0.02673181255, F=0.02515325383
[11] A="Proportion of under-5 deaths that occur in children 6-59 months" [note]
    B:C  =B77   <- as written in B11  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.6339285714, C=0.6740740741
    D  =average(B11:C11,E11:F11)   <- as written in D11  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.6787370272
    E  =D77   <- as written in E11  (pattern 3 of 4 in this row)  fmt 0%
        values: E=0.7517730496
    F  =A77   <- as written in F11  (pattern 4 of 4 in this row)  fmt 0%
        values: F=0.6551724138
[12] A="Annualized mortality rate of children 6-59 months, 2021"
    B:F  =(60/54)*B11*B10   <- as written in B12  fmt 0.00%
        values: B=0.01225399169, C=0.009526167498, D=0.01387330319, E=0.0223291736, F=0.0183107978
[13] A="Mortality age weighting factor for deaths occurring 6-11 months" [note]
    B:F  =$C69   <- as written in B13  fmt #,##0.00
        values: B=1.735159817, C=1.735159817, D=1.735159817, E=1.735159817, F=1.735159817
[14] A="Mortality age weighting factor for deaths occurring 12-23 months" [note]
    B:F  =$C70   <- as written in B14  fmt #,##0.00
        values: B=1.02739726, C=1.02739726, D=1.02739726, E=1.02739726, F=1.02739726
[15] A="Mortality age weighting factor for deaths occurring 24-35 months" [note]
    B:F  =$C71   <- as written in B15  fmt #,##0.00
        values: B=0.9132420091, C=0.9132420091, D=0.9132420091, E=0.9132420091, F=0.9132420091
[16] A="Mortality age weighting factor for deaths occurring 36-47 months" [note]
    B:F  =$C72   <- as written in B16  fmt #,##0.00
        values: B=0.6849315068, C=0.6849315068, D=0.6849315068, E=0.6849315068, F=0.6849315068
[17] A="Mortality age weighting factor for deaths occurring 48-59 months" [note]
    B:F  =$C73   <- as written in B17  fmt #,##0.00
        values: B=0.6392694064, C=0.6392694064, D=0.6392694064, E=0.6392694064, F=0.6392694064
[18] A="Estimated annual mortality rate for children 6-11 months"
    B:F  =B$12*B13   <- as written in B18  fmt 0.0%
        values: B=0.02126263398, C=0.01652942306, D=0.02407239822, E=0.03874468479, F=0.03177216057
[19] A="Estimated annual mortality rate for children 12-23 months"
    B:F  =B$12*B14   <- as written in B19  fmt 0.0%
        values: B=0.01258971749, C=0.009787158388, D=0.01425339368, E=0.02294093178, F=0.0188124635
[20] A="Estimated annual mortality rate for children 24-35 months"
    B:F  =B$12*B15   <- as written in B20  fmt 0.0%
        values: B=0.01119085999, C=0.008699696345, D=0.01266968328, E=0.02039193936, F=0.01672218978
[21] A="Estimated annual mortality rate for children 36-47 months"
    B:F  =B$12*B16   <- as written in B21  fmt 0.0%
        values: B=0.008393144991, C=0.006524772259, D=0.009502262456, E=0.01529395452, F=0.01254164233
[22] A="Estimated annual mortality rate for children 48-59 months"
    B:F  =B$12*B17   <- as written in B22  fmt 0.0%
        values: B=0.007833601992, C=0.006089787442, D=0.008868778293, E=0.01427435755, F=0.01170553284
[23] A="Proportion of 6-59 month admissions occurring 6-11 months" [note]
    B:F  =B114   <- as written in B23  fmt 0%
        values: B=0.2822864322, C=0.3656186613, D=0.2261235955, E=0.3255, F=0.3623870482
[24] A="Proportion of 6-59 month admissions occurring 12-23 months"
    B:F  =B115   <- as written in B24  fmt 0%
        values: B=0.3629396985, C=0.4700811359, D=0.2907303371, E=0.4185, F=0.4659262048
[25] A="Proportion of 6-59 month admissions occurring 24-35 months"
    B:F  =B116   <- as written in B25  fmt 0%
        values: B=0.2871978942, C=0.1330049261, D=0.3911182451, E=0.2072380952, F=0.1389845095
[26] A="Proportion of 6-59 month admissions occurring 36-47 months"
    B:F  =B117   <- as written in B26  fmt 0%
        values: B=0.05068198134, C=0.02347145755, D=0.06902086677, E=0.03657142857, F=0.02452667814
[27] A="Proportion of 6-59 month admissions occurring 48-59 months"
    B:F  =B118   <- as written in B27  fmt 0%
        values: B=0.01689399378, C=0.007823819183, D=0.02300695559, E=0.01219047619, F=0.00817555938
[28] A="Mortality rate in children 6-59 months with age distribution of CMAM admissions"
    B:F  =SUMPRODUCT(B18:B22,B23:B27)   <- as written in B28  fmt 0.0%
        values: B=0.01434317482, C=0.01200211784, D=0.01540247346, E=0.0271714945, F=0.02300646865
[30] A="Prevalence of MAM and SAM"
[31] A="Prevalence of untreated acute malnutrition (MAM and SAM) in children 6-59 months" [note]
    B  =J90   <- as written in B31  (pattern 1 of 5 in this row)  fmt 0.0%
        values: B=0.0632215513
    C  =J84   <- as written in C31  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.02596769959
    D  =J96   <- as written in D31  (pattern 3 of 5 in this row)  fmt 0.0%
        values: D=0.09274823166
    E  =J92   <- as written in E31  (pattern 4 of 5 in this row)  fmt 0.0%
        values: E=0.02986920498
    F  =J87   <- as written in F31  (pattern 5 of 5 in this row)  fmt 0.00%
        values: F=0.0629419105
[32] A="External validity adjustment for current food insecurity situation" [note]
    B:F  entered values: B=1, C=1, D=1, E=1, F=1  fmt #,##0.0
[33] A="Adjusted prevalence of untreated acute malnutrition (MAM and SAM) in children 6-59 months"
    B:F  =B31*B32   <- as written in B33  fmt 0.0%
        values: B=0.0632215513, C=0.02596769959, D=0.09274823166, E=0.02986920498, F=0.0629419105
[34] A="Adjusted prevalence of non-malnourished and treated malnourished children 6-59 months"
    B:F  =1-B33   <- as written in B34  fmt 0.0%
        values: B=0.9367784487, C=0.9740323004, D=0.9072517683, E=0.970130795, F=0.9370580895
[35] A="Prevalence of untreated SAM in children 6-59 months" [note]
    B  =K90   <- as written in B35  (pattern 1 of 5 in this row)  fmt 0.0%
        values: B=0.01428590406
    C  =K84   <- as written in C35  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.001338159767
    D  =K96   <- as written in D35  (pattern 3 of 5 in this row)  fmt 0.0%
        values: D=0.00852614596
    E  =K92   <- as written in E35  (pattern 4 of 5 in this row)  fmt 0.0%
        values: E=0.006368780619
    F  =K87   <- as written in F35  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.01017179359
[36] A="Adjusted prevalence of untreated MAM in children 6-59 months"
    B:F  =B33-B37   <- as written in B36  fmt 0.0%
        values: B=0.04893564724, C=0.02462953982, D=0.0842220857, E=0.02350042436, F=0.05277011691
[37] A="Adjusted prevalence of untreated SAM in children 6-59 months"
    B:F  =B35*B32   <- as written in B37  fmt 0.0%
        values: B=0.01428590406, C=0.001338159767, D=0.00852614596, E=0.006368780619, F=0.01017179359
[39] A="Mortality rate of untreated children by nutritional status"
[40] A="Mortality ratio for children 6-59 months with untreated MAM compared to non-malnourished and treated malnourished children" [note]
    B  entered values: B=2.61  fmt 0.00
    C:F  entered values: C=2.51, D=2.44, E=2.54, F=2.58
[41] A="Mortality ratio for children 6-59 months with untreated SAM compared to non-malnourished and treated malnourished children" [note]
    B,D  entered values: B=7.6, D=7.07  fmt 0.00
    C,E:F  entered values: C=7.12, E=6.9, F=7.01
[42] A="Mortality ratio for children 6-59 months with untreated acute malnutrition (MAM and SAM) compared to non-malnourished and treated malnourished children"
    B:F  =AVERAGE.WEIGHTED(B40:B41,B36:B37)   <- Google-only formula recovered from the export wrapper, as in B42; the stored result is all the export keeps  fmt 0.0
        values: B=3.737568998, C=2.747561148, D=2.865625967, E=3.469649233, F=3.295914805
[43] A="Annual all-cause mortality rate of non-malnourished and treated malnourished children 6-59 months"
    B:F  =B28/(B33*B42+B34)   <- as written in B43  fmt 0.00%
        values: B=0.01222700585, C=0.01148110371, D=0.01313046331, E=0.02530484564, F=0.02010160107
[44] A="Annual all-cause mortality rate of children 6-59 months with untreated MAM"
    B:F  =B43*B40   <- as written in B44  fmt 0.0%
        values: B=0.03191248526, C=0.02881757032, D=0.03203833048, E=0.06427430792, F=0.05186213077
[45] A="Annual all-cause mortality rate of children 6-59 months with untreated SAM"
    B:F  =B43*B41   <- as written in B45  fmt 0.0%
        values: B=0.09292524443, C=0.08174545845, D=0.0928323756, E=0.1746034349, F=0.1409122235
[46] A="Percent of total mortality occurring in non-malnourished children 6-59 months" [note]
    B:F  =(B43*B34)/((B43*B34)+(B44*B36)+(B45*B37))   <- as written in B46  fmt 0%
        values: B=0.7985676613, C=0.9317493804, D=0.7734235732, E=0.9034839808, F=0.8187422495
[47] A="Percent of total mortality occurring in MAM children 6-59 months" [note]
    B:F  =(B44*B36)/((B43*B34)+(B44*B36)+(B45*B37))   <- as written in B47  fmt 0%
        values: B=0.1088781348, C=0.05913652118, D=0.1751884217, E=0.0555903729, F=0.1189565746
[48] A="Percent of total mortality occurring in SAM children 6-59 months" [note]
    B:F  =(B45*B37)/((B43*B34)+(B44*B36)+(B45*B37))   <- as written in B48  fmt 0%
        values: B=0.09255420391, C=0.009114098454, D=0.05138800508, E=0.04092564626, F=0.06230117595
[50] A="Under-5 mortality rate supplementary calculations"
[53] A="Age structure supplementary calculations" [note]
[55] A="Chad" | D="DRC (Tanganyika)" | G="Burkina Faso (Kadiogo)" | J="Niger"
[57] A="Age (months)" | B="Mortality rate" | D="Age (months)" | E="Mortality rate" | G="Age (months)" | H="Mortality rate" | J="Age (months)" | K="Mortality rate"
[58] A="0-5" | D="0-5" | G="0-5" | J="0-5"
    B,E,H,K  entered values: B=0.05, E=0.041, H=0.044, K=0.035  fmt 0.0%
    C,F,I  EMPTY (no value, no formula)
[59]
    A,D,G,J  entered values: A=44723, D=44723, G=44723, J=44723  fmt m-d
    B,E,H,K  entered values: B=0.022, E=0.017, H=0.022, K=0.016  fmt 0.0%
    C,F,I  EMPTY (no value, no formula)
[60] A="6-11 (annualized)" | D="6-11 (annualized)" | G="6-11 (annualized)" | J="6-11 (annualized)"
    B,H,K  =B59*2   <- as written in B60  fmt 0.0%
        values: B=0.044, H=0.044, K=0.032
    E  entered values: E=0.032  fmt 0.0%
    C,F,I  EMPTY (no value, no formula)
[61]
    A,D,G,J  entered values: A=44918, D=44918, G=44918, J=44918  fmt m-d
    B,E,H,K  entered values: B=0.024, E=0.016, H=0.024, K=0.026  fmt 0.0%
    C,F,I  EMPTY (no value, no formula)
[62] A="24-35" | D="24-35" | G="24-35" | J="24-35"
    B,E,H,K  entered values: B=0.02, E=0.015, H=0.021, K=0.024  fmt 0.0%
    C,F,I  EMPTY (no value, no formula)
[63] A="36-47" | D="36-47" | G="36-47" | J="36-47"
    B,E,H,K  entered values: B=0.015, E=0.011, H=0.015, K=0.019  fmt 0.0%
    C,F,I  EMPTY (no value, no formula)
[64] A="48-59" | D="48-59" | G="48-59" | J="48-59"
    B,E,H,K  entered values: B=0.014, E=0.012, H=0.009, K=0.021  fmt 0.0%
    C,F,I  EMPTY (no value, no formula)
[66] A="Mean of four locations"
[68] A="Age (months)" | B="Annual mortality rate" | C="Mortality age weighting factor"
[69]
    A  entered values: A=44723  fmt m-d
    B  =(B60+E60+H60+K60)/4   <- as written in B69  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.038
    C  =B69/AVERAGE(B$69:B$73)   <- as written in C69  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.735159817
[70]
    A  entered values: A=44918  fmt m-d
    B  =(B61+E61+H61+K61)/4   <- as written in B70  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.0225
    C  =B70/AVERAGE(B$69:B$73)   <- as written in C70  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.02739726
[71] A="24-35"
    B  =(B62+E62+H62+K62)/4   <- as written in B71  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.02
    C  =B71/AVERAGE(B$69:B$73)   <- as written in C71  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.9132420091
[72] A="36-47"
    B  =(B63+E63+H63+K63)/4   <- as written in B72  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.015
    C  =B72/AVERAGE(B$69:B$73)   <- as written in C72  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.6849315068
[73] A="48-59"
    B  =(B64+E64+H64+K64)/4   <- as written in B73  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.014
    C  =B73/AVERAGE(B$69:B$73)   <- as written in C73  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.6392694064
[75] A="Proportion of under-5 deaths that occur in children 6-59 months"
[76] A="Chad" | B="DRC" | C="Burkina Faso" | D="Niger"
[77]
    A  =(B59+B61+B62+B63+B64)/(B59+B61+B62+B63+B64+B58)   <- as written in A77  (pattern 1 of 4 in this row)  fmt 0%
        values: A=0.6551724138
    B  =(E59+E61+E62+E63+E64)/(E59+E61+E62+E63+E64+E58)   <- as written in B77  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.6339285714
    C  =(H59+H61+H62+H63+H64)/(H59+H61+H62+H63+H64+H58)   <- as written in C77  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.6740740741
    D  =(K59+K61+K62+K63+K64)/(K59+K61+K62+K63+K64+K58)   <- as written in D77  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.7517730496
[81] A="Prevalence of SAM and MAM supplementary calculations" [note]
[83] B="District/Health Zone" | C="Measured GAM prevalence by district" | D="Measured SAM prevalence by district" | E="Measured SAM coverage by district" | F="Untreated SAM prevalence by district" | G="Estimated MAM coverage by district" [note] | H="Untreated MAM prevalence by district" | I="Number of children 6-59 months 2021" [note] | J="Untreated GAM prevalence by country" | K="Untreated SAM prevalence by country"
[84] A="Burkina Faso" | B="Bogodogo"
    C  =2.9/2.6*2.2%   <- as written in C84  (pattern 1 of 7 in this row)  fmt 0.00%
        values: C=0.02453846154
    D  =0.3%/1.2%*0.6%   <- as written in D84  (pattern 2 of 7 in this row)  fmt 0.00%
        values: D=0.0015
    E  =13% + (41.6%-5.3%)   <- as written in E84  (pattern 3 of 7 in this row)  fmt 0.00%
        values: E=0.493
    F  =D84*(1-E84)   <- as written in F84  (pattern 4 of 7 in this row)  fmt 0.00%
        values: F=0.0007605
    G  entered values: G=0.01  fmt 0%
    H  =(C84-D84)*(1-G84)   <- as written in H84  (pattern 5 of 7 in this row)  fmt 0.00%
        values: H=0.02280807692
    I  entered values: I=111258  fmt #,##0
    J  =AVERAGE.WEIGHTED(F84:F86,I84:I86)+AVERAGE.WEIGHTED(H84:H86,I84:I86)   <- Google-only formula recovered from the export wrapper, as in J84; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt 0.00%
        values: J=0.02596769959
    K  =AVERAGE.WEIGHTED(F84:F86,I84:I86)   <- Google-only formula recovered from the export wrapper, as in K84; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt 0.00%
        values: K=0.001338159767
[85] B="Boulmiougou"
    C:E  entered values: C=0.029, D=0.003, E=0.416  fmt 0.00%
    F  =D85*(1-E85)   <- as written in F85  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.001752
    G  entered values: G=0.01  fmt 0%
    H  =(C85-D85)*(1-G85)   <- as written in H85  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.02574
    I  entered values: I=133775  fmt #,##0
[86] B="Sig-Noghin"
    C  =2.9/2.6*2.6%   <- as written in C86  (pattern 1 of 5 in this row)  fmt 0.00%
        values: C=0.029
    D  =0.3%/1.2%*1.2%   <- as written in D86  (pattern 2 of 5 in this row)  fmt 0.00%
        values: D=0.003
    E  =13% + (41.6%-5.3%)   <- as written in E86  (pattern 3 of 5 in this row)  fmt 0.00%
        values: E=0.493
    F  =D86*(1-E86)   <- as written in F86  (pattern 4 of 5 in this row)  fmt 0.00%
        values: F=0.001521
    G  entered values: G=0.01  fmt 0%
    H  =(C86-D86)*(1-G86)   <- as written in H86  (pattern 5 of 5 in this row)  fmt 0.00%
        values: H=0.02574
    I  entered values: I=48719  fmt #,##0
[87] A="Chad" | B="Baro"
    C:D  entered values: C=0.075, D=0.025  fmt 0.00%
    E  =45.1% + 15%   <- as written in E87  (pattern 1 of 5 in this row)  fmt 0.00%
        values: E=0.601
    F  =D87*(1-E87)   <- as written in F87  (pattern 2 of 5 in this row)  fmt 0.00%
        values: F=0.009975
    G  entered values: G=0.01  fmt 0%
    H  =(C87-D87)*(1-G87)   <- as written in H87  (pattern 3 of 5 in this row)  fmt 0.00%
        values: H=0.0495
    I  entered values: I=11576  fmt #,##0
    J  =AVERAGE.WEIGHTED(F87:F89,I87:I89)+AVERAGE.WEIGHTED(H87:H89,I87:I89)   <- Google-only formula recovered from the export wrapper, as in J87; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0.00%
        values: J=0.0629419105
    K  =AVERAGE.WEIGHTED(F87:F89,I87:I89)   <- Google-only formula recovered from the export wrapper, as in K87; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0.00%
        values: K=0.01017179359
[88] B="Mangalme"
    C,G  entered values: C=0.06, G=0.01  fmt 0%
    D  entered values: D=0.016  fmt 0.00%
    E  =34.5%+15%   <- as written in E88  (pattern 1 of 3 in this row)  fmt 0.00%
        values: E=0.495
    F  =D88*(1-E88)   <- as written in F88  (pattern 2 of 3 in this row)  fmt 0.00%
        values: F=0.00808
    H  =(C88-D88)*(1-G88)   <- as written in H88  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.04356
    I  entered values: I=24299  fmt #,##0
[89] B="Melfi"
    C:D  entered values: C=0.085, D=0.018  fmt 0.00%
    E  =13.2%+15%   <- as written in E89  (pattern 1 of 3 in this row)  fmt 0.00%
        values: E=0.282
    F  =D89*(1-E89)   <- as written in F89  (pattern 2 of 3 in this row)  fmt 0.00%
        values: F=0.012924
    G  entered values: G=0.01  fmt 0%
    H  =(C89-D89)*(1-G89)   <- as written in H89  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.06633
    I  entered values: I=19296  fmt #,##0
[90] A="DRC" | B="Kalemie"
    C:D  entered values: C=0.073, D=0.027  fmt 0.00%
    E  =6.4% + 30%   <- as written in E90  (pattern 1 of 5 in this row)  fmt 0.00%
        values: E=0.364
    F  =D90*(1-E90)   <- as written in F90  (pattern 2 of 5 in this row)  fmt 0.00%
        values: F=0.017172
    G  entered values: G=0.01  fmt 0%
    H  =(C90-D90)*(1-G90)   <- as written in H90  (pattern 3 of 5 in this row)  fmt 0.00%
        values: H=0.04554
    I  entered values: I=48357  fmt #,##0
    J  =AVERAGE.WEIGHTED(D90:D91,I90:I91)+AVERAGE.WEIGHTED(H90:H91,I90:I91)   <- Google-only formula recovered from the export wrapper, as in J90; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0.00%
        values: J=0.0632215513
    K  =AVERAGE.WEIGHTED(F90:F91,I90:I91)   <- Google-only formula recovered from the export wrapper, as in K90; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0.00%
        values: K=0.01428590406
[91] B="Nyemba"
    C:D  entered values: C=0.043, D=0.013  fmt 0.00%
    E  =9% + 30%   <- as written in E91  (pattern 1 of 3 in this row)  fmt 0.00%
        values: E=0.39
    F  =D91*(1-E91)   <- as written in F91  (pattern 2 of 3 in this row)  fmt 0.00%
        values: F=0.00793
    G  entered values: G=0.01  fmt 0%
    H  =(C91-D91)*(1-G91)   <- as written in H91  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.0297
    I  entered values: I=21958  fmt #,##0
[92] A="Niger" | B="Balleyara"
    C  =3.2%/6.3%*5.5%   <- as written in C92  (pattern 1 of 7 in this row)  fmt 0.00%
        values: C=0.02793650794
    D  =0.8%/1.6%* 1.5%   <- as written in D92  (pattern 2 of 7 in this row)  fmt 0.00%
        values: D=0.0075
    E  =13.5% + 18.15%   <- as written in E92  (pattern 3 of 7 in this row)  fmt 0.00%
        values: E=0.3165
    F  =D92*(1-E92)   <- as written in F92  (pattern 4 of 7 in this row)  fmt 0.00%
        values: F=0.00512625
    G  entered values: G=0.01  fmt 0%
    H  =(C92-D92)*(1-G92)   <- as written in H92  (pattern 5 of 7 in this row)  fmt 0.00%
        values: H=0.02023214286
    I  entered values: I=26661  fmt #,##0
    J  =AVERAGE.WEIGHTED(F92:F94,I92:I94)+AVERAGE.WEIGHTED(H92:H94,I92:I94)   <- Google-only formula recovered from the export wrapper, as in J92; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt 0.00%
        values: J=0.02986920498
    K  =AVERAGE.WEIGHTED(F92:F94,I92:I94)   <- Google-only formula recovered from the export wrapper, as in K92; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt 0.00%
        values: K=0.006368780619
[93] B="Filingué"
    C:D  entered values: C=0.032, D=0.008  fmt 0.00%
    E  =2.2% + 18.15%   <- as written in E93  (pattern 1 of 3 in this row)  fmt 0.00%
        values: E=0.2035
    F  =D93*(1-E93)   <- as written in F93  (pattern 2 of 3 in this row)  fmt 0.00%
        values: F=0.006372
    G  entered values: G=0.01  fmt 0%
    H  =(C93-D93)*(1-G93)   <- as written in H93  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.02376
    I  entered values: I=63759  fmt #,##0
[94] B="Ouallam"
    C  =3.2%/6.3%*7%   <- as written in C94  (pattern 1 of 5 in this row)  fmt 0%
        values: C=0.03555555556
    D  =0.8%/1.6%*2.1%   <- as written in D94  (pattern 2 of 5 in this row)  fmt 0.00%
        values: D=0.0105
    E  =15.4% + 18.15%   <- as written in E94  (pattern 3 of 5 in this row)  fmt 0.00%
        values: E=0.3355
    F  =D94*(1-E94)   <- as written in F94  (pattern 4 of 5 in this row)  fmt 0.00%
        values: F=0.00697725
    G  entered values: G=0.01  fmt 0%
    H  =(C94-D94)*(1-G94)   <- as written in H94  (pattern 5 of 5 in this row)  fmt 0.00%
        values: H=0.024805
    I  entered values: I=54106  fmt #,##0
[95] I="Households"
[96] A="Somalia" | B="Banadir"
    C:D,G  entered values: C=0.035, D=0.003, G=0.122  fmt 0.00%
    E  =AVERAGE(E97:E99) + 30%   <- as written in E96  (pattern 1 of 5 in this row)  fmt 0.00%
        values: E=0.6853333333
    F  =D96*(1-E96)   <- as written in F96  (pattern 2 of 5 in this row)  fmt 0.00%
        values: F=0.000944
    H  =(C96-D96)*(1-G96)   <- as written in H96  (pattern 3 of 5 in this row)  fmt 0.00%
        values: H=0.028096
    I  entered values: I=770  fmt #,##0
    J  =AVERAGE.WEIGHTED(F96:F99,I96:I99)+AVERAGE.WEIGHTED(H96:H99,I96:I99)   <- Google-only formula recovered from the export wrapper, as in J96; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0.00%
        values: J=0.09274823166
    K  =AVERAGE.WEIGHTED(F96:F99,I96:I99)   <- Google-only formula recovered from the export wrapper, as in K96; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0.00%
        values: K=0.00852614596
[97] B="Galgadud"
    C:D,G  entered values: C=0.114, D=0.007, G=0.313  fmt 0.00%
    E  =15.1% + 30%   <- as written in E97  (pattern 1 of 3 in this row)  fmt 0.00%
        values: E=0.451
    F  =D97*(1-E97)   <- as written in F97  (pattern 2 of 3 in this row)  fmt 0.00%
        values: F=0.003843
    H  =(C97-D97)*(1-G97)   <- as written in H97  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.073509
    I  entered values: I=6265  fmt #,##0
[98] B="Mudug"
    C:D,G  entered values: C=0.109, D=0.034, G=0.044  fmt 0.00%
    E  =0.4% + 30%   <- as written in E98  (pattern 1 of 3 in this row)  fmt 0.00%
        values: E=0.304
    F  =D98*(1-E98)   <- as written in F98  (pattern 2 of 3 in this row)  fmt 0.00%
        values: F=0.023664
    H  =(C98-D98)*(1-G98)   <- as written in H98  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.0717
    I  entered values: I=3531  fmt #,##0
[99] B="Nugal"
    C:D,G  entered values: C=0.142, D=0.006, G=0.074  fmt 0.00%
    E  =25.1% +15%   <- as written in E99  (pattern 1 of 3 in this row)  fmt 0.00%
        values: E=0.401
    F  =D99*(1-E99)   <- as written in F99  (pattern 2 of 3 in this row)  fmt 0.00%
        values: F=0.003594
    H  =(C99-D99)*(1-G99)   <- as written in H99  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.125936
    I  entered values: I=3705  fmt #,##0
[103] A="Age distribution of admissions supplementary calculations" [note]
[104] B="DRC" | C="Burkina Faso" | D="Somalia" | E="Niger (using Nigeria as a placeholder)" | F="Chad"
[105] A="Admissions 6-23 months" [note]
    B  =64.2%/(64.2%+35.3%)   <- as written in B105  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.6452261307
    C  =82.4/(82.4+16.2)   <- as written in C105  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.8356997972
    D  =50.6%/(50.6%+47.3%)   <- as written in D105  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.5168539326
    E  entered values: E=0.744  fmt 0.0%
    F  =82.5/(82.5+17.1)   <- as written in F105  (pattern 4 of 4 in this row)  fmt 0.0%
        values: F=0.828313253
[106] A="Admissions 24-59 months" [note]
    B:D,F  =1-B105   <- as written in B106  fmt 0.0%
        values: B=0.3547738693, C=0.1643002028, D=0.4831460674, F=0.171686747
    E  entered values: E=0.256  fmt 0.0%
[108] A="Mali admissions 6-11 months" [note]
    B:F  entered values: B=0.35, C=0.35, D=0.35, E=0.35, F=0.35  fmt 0%
[109] A="Mali admissions 12-23 months" [note]
    B:F  entered values: B=0.45, C=0.45, D=0.45, E=0.45, F=0.45  fmt 0%
[110] A="Mali admissions 24-35 months" [note]
    B:F  entered values: B=0.17, C=0.17, D=0.17, E=0.17, F=0.17  fmt 0%
[111] A="Mali admissions 36-47 months" [note]
    B:F  entered values: B=0.03, C=0.03, D=0.03, E=0.03, F=0.03  fmt 0%
[112] A="Mali admissions 48-59 months" [note]
    B:F  entered values: B=0.01, C=0.01, D=0.01, E=0.01, F=0.01  fmt 0%
[114] A="Estimated admissions 6-11 months"
    B:F  =B105*(B108/(B108+B109))   <- as written in B114  fmt 0%
        values: B=0.2822864322, C=0.3656186613, D=0.2261235955, E=0.3255, F=0.3623870482
[115] A="Estimated admissions 12-23 months"
    B:F  =B105-B114   <- as written in B115  fmt 0.00%
        values: B=0.3629396985, C=0.4700811359, D=0.2907303371, E=0.4185, F=0.4659262048
[116] A="Estimated admissions 24-35 months"
    B:F  =B106*(B110/(B110+B111+B112))   <- as written in B116  fmt 0%
        values: B=0.2871978942, C=0.1330049261, D=0.3911182451, E=0.2072380952, F=0.1389845095
[117] A="Estimated admissions 36-47 months"
    B:F  =B106*(B111/(B110+B111+B112))   <- as written in B117  fmt 0%
        values: B=0.05068198134, C=0.02347145755, D=0.06902086677, E=0.03657142857, F=0.02452667814
[118] A="Estimated admissions 48-59 months"
    B:F  =B106*(B112/(B110+B111+B112))   <- as written in B118  fmt 0%
        values: B=0.01689399378, C=0.007823819183, D=0.02300695559, E=0.01219047619, F=0.00817555938
[119] A="Sum check"
    B  =SUM(F114:F118)=1   <- as written in B119
        values: B=TRUE
[122] A="District-wide estimate adjustments"
[123] B="DRC" | C="Burkina Faso (Kadiogo)" | D="Somalia (Banadir, Galgadud, Mudug, Nugal)" | E="Niger (Tillabéri)" | F="Chad (Guera)"
[124] A="Nation-wide estimate"
    B  entered values: B=81.9  fmt 0.00
    C:F  entered values: C=106, D=102.6, E=108.1, F=117.1
[125] A="District-wide estimate"
    B:C  entered values: B=92.5, C=69
    D  =AVERAGE.WEIGHTED(C134:C,B134:B)   <- Google-only formula recovered from the export wrapper, as in D125; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.0
        values: D=101.6646906
    E  =average.weighted(119.3,sum(I92:I93),119.1,I94)   <- Google-only formula recovered from the export wrapper, as in E125; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.0
        values: E=119.2251263
    F  =average.weighted(107.3,I87,98.2,I88,147.9,I89)   <- Google-only formula recovered from the export wrapper, as in F125; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.0
        values: F=117.4918889
[130] A="District-wide estimate adjustment"
    B:F  =B125/B124   <- as written in B130  fmt 0.00
        values: B=1.129426129, C=0.6509433962, D=0.9908839243, E=1.102915137, F=1.003346617
[132] A="Somalia - details"
[133] A="District" | B="Households" [note] | C="Mortality rates" [note]
[134] A="Banadir"
    B:C  entered values: B=770, C=126.7
[135] A="Galgadud"
    B  entered values: B=6265  fmt #,##0
    C  entered values: C=98
[136] A="Mudug"
    B  entered values: B=3531  fmt #,##0
    C  entered values: C=103.3
[137] A="Nugal"
    B  entered values: B=3705  fmt #,##0
    C  entered values: C=101.1
```
