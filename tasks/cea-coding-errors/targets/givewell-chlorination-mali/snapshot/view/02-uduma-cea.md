# Uduma CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Uduma water chlorination cost-effectiveness estimate" | C="Overall" | D="Mali and Burkina Faso (large piped systems only)" [note] | E="Mali and Burkina Faso" | F="Mali (large piped systems only)" [note] | G="Mali" | H="Burkina Faso" | I="Côte d'Ivoire" | J="[DSW for reference -->]" | K="Kenya" | L="Uganda" | M="Malawi"
[2] A="Cost-effectiveness estimate"
    C  =AVERAGE.WEIGHTED(G2:I2, 'Uduma costs'!D9:F9)   <- Google-only formula recovered from the export wrapper, as in C2; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: C=8.056379486
    D  =AVERAGE.WEIGHTED(F2,'Uduma costs'!C9, H2, 'Uduma costs'!E9)   <- Google-only formula recovered from the export wrapper, as in D2; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0.0
        values: D=11.32763834
    E  =AVERAGE.WEIGHTED(G2:H2, 'Uduma costs'!D9:E9)   <- Google-only formula recovered from the export wrapper, as in E2; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: E=11.55660193
    F:I,K:M  =F113   <- as written in F2  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: F=13.68099204, G=13.35604617, H=9.545112868, I=4.808782696, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[3] A="Effects of chlorinating drinking water"
[4] B="Under 5 mortality effect"
[5] B="Percent of population that is under 5" [note]
    F  ='Baseline mortality'!D5   <- as written in F5  (pattern 1 of 4 in this row)  fmt 0.0%
        values: F=0.1900245594
    G  ='Baseline mortality'!D5   <- as written in G5  (pattern 2 of 4 in this row)  fmt 0.0%
        values: G=0.1900245594
    H  ='Baseline mortality'!D6   <- as written in H5  (pattern 3 of 4 in this row)  fmt 0.0%
        values: H=0.1804156906
    I  ='Baseline mortality'!D7   <- as written in I5  (pattern 4 of 4 in this row)  fmt 0.0%
        values: I=0.1562849304
    K:M  entered values: K=0.1255, L=0.1362, M=0.137  fmt 0.0%
    J  EMPTY (no value, no formula)
[6] B="Annual all-cause mortality in children under 5" [note]
    F  ='Baseline mortality'!D11   <- as written in F6  (pattern 1 of 5 in this row)  fmt 0.0%
        values: F=0.02125047343
    G  ='Baseline mortality'!F11   <- as written in G6  (pattern 2 of 5 in this row)  fmt 0.0%
        values: G=0.02125047343
    H  ='Baseline mortality'!F12   <- as written in H6  (pattern 3 of 5 in this row)  fmt 0.0%
        values: H=0.01279125667
    I  ='Baseline mortality'!F13   <- as written in I6  (pattern 4 of 5 in this row)  fmt 0.0%
        values: I=0.01407889136
    K:M  =#REF!   <- as written in K6  (pattern 5 of 5 in this row)  fmt 0.0%
        values: K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[7] B="Relative risk of all-cause mortality"
    F  ='Mortality effect'!B12   <- as written in F7  (pattern 1 of 7 in this row)  fmt #,##0.00
        values: F=0.8847052989
    G  ='Mortality effect'!B12   <- as written in G7  (pattern 2 of 7 in this row)  fmt #,##0.00
        values: G=0.8847052989
    H  ='Mortality effect'!B12   <- as written in H7  (pattern 3 of 7 in this row)  fmt #,##0.00
        values: H=0.8847052989
    I  ='Mortality effect'!B12   <- as written in I7  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: I=0.8847052989
    K  ='Mortality effect'!B12   <- as written in K7  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: K=0.8847052989
    L  ='Mortality effect'!B12   <- as written in L7  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: L=0.8847052989
    M  ='Mortality effect'!B12   <- as written in M7  (pattern 7 of 7 in this row)  fmt #,##0.00
        values: M=0.8847052989
    J  EMPTY (no value, no formula)
[8] B="Internal validity adjustment, under 5 mortality"
    F  ='Internal validity adjustments'!C24   <- as written in F8  (pattern 1 of 5 in this row)  fmt 0.00
        values: F=0.7509372997
    G  ='Internal validity adjustments'!C24   <- as written in G8  (pattern 2 of 5 in this row)  fmt 0.00
        values: G=0.7509372997
    H  ='Internal validity adjustments'!C24   <- as written in H8  (pattern 3 of 5 in this row)  fmt 0.00
        values: H=0.7509372997
    I  ='Internal validity adjustments'!C24   <- as written in I8  (pattern 4 of 5 in this row)  fmt 0.00
        values: I=0.7509372997
    K:M  ='Internal validity adjustments'!C6   <- as written in K8  (pattern 5 of 5 in this row)  fmt 0.00
        values: K=0.7509372997, L=0.7509372997, M=0.7509372997
    J  EMPTY (no value, no formula)
[9] B="External validity adjustment"
    F  ='External validity adjustments'!B6   <- as written in F9  (pattern 1 of 5 in this row)  fmt 0.00
        values: F=1.031724642
    G  ='External validity adjustments'!B6   <- as written in G9  (pattern 2 of 5 in this row)  fmt 0.00
        values: G=1.031724642
    H  ='External validity adjustments'!B11   <- as written in H9  (pattern 3 of 5 in this row)  fmt 0.00
        values: H=1.328047277
    I  ='External validity adjustments'!B16   <- as written in I9  (pattern 4 of 5 in this row)  fmt 0.00
        values: I=1.000011191
    K:M  =#REF!   <- as written in K9  (pattern 5 of 5 in this row)  fmt 0.00
        values: K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[10] B="Percent reduction in under-5 all-cause mortality, initial estimate"
    F:I,K:M  =(1-F7)*F8*F9   <- as written in F10  fmt 0.0%
        values: F=0.08932578218, G=0.08932578218, H=0.1149811267, I=0.08658006047, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[11] B="Maximum plausible percent reduction in under-5 all-cause mortality" [note]
    K  ='Internal validity adjustments'!C42   <- as written in K11  (pattern 1 of 3 in this row)  fmt 0.0%
        values: K=#REF!
    L  ='Internal validity adjustments'!C43   <- as written in L11  (pattern 2 of 3 in this row)  fmt 0.0%
        values: L=#REF!
    M  ='Internal validity adjustments'!C44   <- as written in M11  (pattern 3 of 3 in this row)  fmt 0.0%
        values: M=#REF!
[12] B="Percent reduction in under-5 all-cause mortality, final estimate"
    F:I,K:M  =MIN(F10,F11)   <- as written in F12  fmt 0.0%
        values: F=0.08932578218, G=0.08932578218, H=0.1149811267, I=0.08658006047, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[13] B="Annual under-5 deaths averted per 100,000 people covered, adjusted"
    F:I,K:M  =F5*F6*F12*100000   <- as written in F13  fmt 0
        values: F=36.07074997, G=36.07074997, H=26.5346937, I=19.05037136, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[14] B="Moral weight per under-5 death averted"
    F  ='Moral weights'!B6   <- as written in F14  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: F=113.5648682
    G  ='Moral weights'!B6   <- as written in G14  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: G=113.5648682
    H  ='Moral weights'!B7   <- as written in H14  (pattern 3 of 7 in this row)  fmt #,##0.0
        values: H=112.7637347
    I  ='Moral weights'!B8   <- as written in I14  (pattern 4 of 7 in this row)  fmt #,##0.0
        values: I=112.4491271
    K  ='Moral weights'!B167   <- as written in K14  (pattern 5 of 7 in this row)  fmt 0
        values: K=107.9874399
    L  ='Moral weights'!B168   <- as written in L14  (pattern 6 of 7 in this row)  fmt 0
        values: L=111.4184423
    M  ='Moral weights'!B169   <- as written in M14  (pattern 7 of 7 in this row)  fmt 0
        values: M=112.9244859
    J  EMPTY (no value, no formula)
[15] B="Units of value per 100,000 covered"
    F:I,K:M  =F13*F14   <- as written in F15  fmt 0
        values: F=4096.369965, G=4096.369965, H=2992.151162, I=2142.19763, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[17] B="Over 5 mortality effect"
[18] B="Percent of population that is over 5"
    F:I,K:M  =1-F5   <- as written in F18  fmt 0.0%
        values: F=0.8099754406, G=0.8099754406, H=0.8195843094, I=0.8437150696, K=0.8745, L=0.8638, M=0.863
    J  EMPTY (no value, no formula)
[19] B="Annual all-cause mortality in over 5s" [note]
    F  ='Baseline mortality'!G24   <- as written in F19  (pattern 1 of 5 in this row)  fmt 0.00%
        values: F=0.004711763906
    G  ='Baseline mortality'!G24   <- as written in G19  (pattern 2 of 5 in this row)  fmt 0.00%
        values: G=0.004711763906
    H  ='Baseline mortality'!G25   <- as written in H19  (pattern 3 of 5 in this row)  fmt 0.00%
        values: H=0.005450057332
    I  ='Baseline mortality'!G26   <- as written in I19  (pattern 4 of 5 in this row)  fmt 0.00%
        values: I=0.004964474538
    K:M  =#REF!   <- as written in K19  (pattern 5 of 5 in this row)  fmt 0.00%
        values: K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[20] B="Relative risk of all-cause mortality" [note]
    F:I,K:M  =F7   <- as written in F20  fmt #,##0.00
        values: F=0.8847052989, G=0.8847052989, H=0.8847052989, I=0.8847052989, K=0.8847052989, L=0.8847052989, M=0.8847052989
    J  EMPTY (no value, no formula)
[21] B="Over 5 mortality scaling factor" [note]
    F  ='Over-5 mortality scaling'!B20   <- as written in F21  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: F=1.008775337
    G:I  ='Over-5 mortality scaling'!B20   <- as written in G21  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: G=1.008775337, H=0.4863071185, I=0.4221959933
    K:M  =#REF!   <- as written in K21  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[22] B="Internal validity adjustment, over-5 mortality"
    F  ='Internal validity adjustments'!C35   <- as written in F22  (pattern 1 of 3 in this row)  fmt 0.00
        values: F=0.5925730391
    G:I  ='Internal validity adjustments'!C35   <- as written in G22  (pattern 2 of 3 in this row)  fmt 0.00
        values: G=0.5925730391, H=0.6445179901, I=0.6147612258
    K:M  ='Internal validity adjustments'!F8   <- as written in K22  (pattern 3 of 3 in this row)  fmt 0.00
        values: K=0, L=0, M=0
    J  EMPTY (no value, no formula)
[23] B="External validity adjustment"
    F:I  =F9   <- as written in F23  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=1.031724642, G=1.031724642, H=1.328047277, I=1.000011191
    K:M  =#REF!   <- as written in K23  (pattern 2 of 2 in this row)  fmt 0.00
        values: K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[24] B="Plausibility cap adjustment" [note]
    F:I,K:M  =F12/F10   <- as written in F24  fmt #,##0.00
        values: F=1, G=1, H=1, I=1, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[25] B="Annual over-5 deaths averted per 100,000 people covered, adjusted"
    F:I,K:M  =F18*F19*(1-F20)*F21*F22*F23*F24*100000   <- as written in F25  fmt #,##0
        values: F=27.13718946, G=27.13718946, H=21.43696311, I=12.53440945, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[26] B="Implied reduction in over-5 all-cause mortality"
    F:I,K:M  =(1-F20)*F21*F22*F23*F24   <- as written in F26  fmt 0%
        values: F=0.07110653155, G=0.07110653155, H=0.04799196745, I=0.02992504303, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[27] B="Moral weight per over-5 death averted" [note]
    F  ='Moral weights'!B13   <- as written in F27  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: F=73.01882853
    G  ='Moral weights'!B13   <- as written in G27  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: G=73.01882853
    H  ='Moral weights'!B14   <- as written in H27  (pattern 3 of 7 in this row)  fmt #,##0.0
        values: H=70.46051988
    I  ='Moral weights'!B15   <- as written in I27  (pattern 4 of 7 in this row)  fmt #,##0.0
        values: I=75.71554231
    K  ='Moral weights'!B172   <- as written in K27  (pattern 5 of 7 in this row)  fmt #,##0.0
        values: K=68.40005376
    L  ='Moral weights'!B173   <- as written in L27  (pattern 6 of 7 in this row)  fmt #,##0.0
        values: L=70.6723783
    M  ='Moral weights'!B174   <- as written in M27  (pattern 7 of 7 in this row)  fmt #,##0.0
        values: M=66.07771501
    J  EMPTY (no value, no formula)
[28] B="Units of value per 100,000 covered"
    F:I,K:M  =F25*F27   <- as written in F28  fmt 0
        values: F=1981.525784, G=1981.525784, H=1510.459566, I=949.049609, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[30] B="Morbidity effect"
[31] B="Annual YLDs attributed to enteric infections per 100,000" [note]
    F  ='Morbidity effect'!J11   <- as written in F31  (pattern 1 of 4 in this row)  fmt 0
        values: F=215.31973
    G  ='Morbidity effect'!J11   <- as written in G31  (pattern 2 of 4 in this row)  fmt 0
        values: G=215.31973
    H  ='Morbidity effect'!J13   <- as written in H31  (pattern 3 of 4 in this row)  fmt 0
        values: H=162.82222
    I  ='Morbidity effect'!J15   <- as written in I31  (pattern 4 of 4 in this row)  fmt 0
        values: I=158.29772
    K:M  entered values: K=179.59, L=190.23, M=218.97  fmt 0
    J  EMPTY (no value, no formula)
[32] B="Relative risk reduction for diarrhea episodes" [note]
    F  ='Morbidity effect'!B6   <- as written in F32  (pattern 1 of 7 in this row)  fmt 0.00
        values: F=0.737173913
    G  ='Morbidity effect'!B6   <- as written in G32  (pattern 2 of 7 in this row)  fmt 0.00
        values: G=0.737173913
    H  ='Morbidity effect'!B6   <- as written in H32  (pattern 3 of 7 in this row)  fmt 0.00
        values: H=0.737173913
    I  ='Morbidity effect'!B6   <- as written in I32  (pattern 4 of 7 in this row)  fmt 0.00
        values: I=0.737173913
    K  ='Morbidity effect'!B6   <- as written in K32  (pattern 5 of 7 in this row)  fmt 0.00
        values: K=0.737173913
    L  ='Morbidity effect'!B6   <- as written in L32  (pattern 6 of 7 in this row)  fmt 0.00
        values: L=0.737173913
    M  ='Morbidity effect'!B6   <- as written in M32  (pattern 7 of 7 in this row)  fmt 0.00
        values: M=0.737173913
    J  EMPTY (no value, no formula)
[33] B="Internal validity adjustment"
    F  ='Internal validity adjustments'!C11   <- as written in F33  (pattern 1 of 7 in this row)  fmt 0.00
        values: F=0.9
    G  ='Internal validity adjustments'!C11   <- as written in G33  (pattern 2 of 7 in this row)  fmt 0.00
        values: G=0.9
    H  ='Internal validity adjustments'!C11   <- as written in H33  (pattern 3 of 7 in this row)  fmt 0.00
        values: H=0.9
    I  ='Internal validity adjustments'!C11   <- as written in I33  (pattern 4 of 7 in this row)  fmt 0.00
        values: I=0.9
    K  ='Internal validity adjustments'!C11   <- as written in K33  (pattern 5 of 7 in this row)  fmt 0.00
        values: K=0.9
    L  ='Internal validity adjustments'!C11   <- as written in L33  (pattern 6 of 7 in this row)  fmt 0.00
        values: L=0.9
    M  ='Internal validity adjustments'!C11   <- as written in M33  (pattern 7 of 7 in this row)  fmt 0.00
        values: M=0.9
    J  EMPTY (no value, no formula)
[34] B="External validity adjustment"
    F  ='External validity adjustments'!B21   <- as written in F34  (pattern 1 of 5 in this row)  fmt 0.00
        values: F=1.047973509
    G  ='External validity adjustments'!B21   <- as written in G34  (pattern 2 of 5 in this row)  fmt 0.00
        values: G=1.047973509
    H  ='External validity adjustments'!B25   <- as written in H34  (pattern 3 of 5 in this row)  fmt 0.00
        values: H=1.202974708
    I  ='External validity adjustments'!B29   <- as written in I34  (pattern 4 of 5 in this row)  fmt 0.00
        values: I=1.130782369
    K:M  =#REF!   <- as written in K34  (pattern 5 of 5 in this row)  fmt 0.00
        values: K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[35] B="Annual YLDs averted per 100,000 people covered, adjusted"
    F:I,K:M  =F31*(1-F32)*F33*F34   <- as written in F35  fmt 0
        values: F=53.37588758, G=53.37588758, H=46.33201062, I=42.34134668, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[36] B="Implied reduction in morbidity"
    F:I,K:M  =(1-F32)*F33*F34   <- as written in F36  fmt 0.0%
        values: F=0.247891299, G=0.247891299, H=0.2845558218, I=0.2674791947, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[37] B="Moral weight per YLD averted" [note]
    F:I  ='Moral weights'!$B16   <- as written in F37  (pattern 1 of 2 in this row)  fmt 0.0
        values: F=2.3, G=2.3, H=2.3, I=2.3
    K:M  ='Moral weights'!$B176   <- as written in K37  (pattern 2 of 2 in this row)  fmt 0.0
        values: K=2.3, L=2.3, M=2.3
    J  EMPTY (no value, no formula)
[38] B="Units of value per 100,000 covered"
    F:I,K:M  =F35*F37   <- as written in F38  fmt 0
        values: F=122.7645414, G=122.7645414, H=106.5636244, I=97.38509735, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[40] B="Development effects"
[41] B="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by seasonal malaria chemoprevention (SMC)" [note]
    F:I  entered values: F=0.31, G=0.31, H=0.31, I=0.31
[42] B="Adjustment for income increases generated by chlorination compared to SMC" [note]
    F:I  entered values: F=-0.2, G=-0.2, H=-0.2, I=-0.2  fmt 0%
[43] B="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by chlorination"
    F:I  =F41*(1+F42)   <- as written in F43  fmt #,##0.00
        values: F=0.248, G=0.248, H=0.248, I=0.248
[44] B="Annual under-5 deaths averted per 100,000 people covered"
    F:I  =F13   <- as written in F44  fmt #,##0
        values: F=36.07074997, G=36.07074997, H=26.5346937, I=19.05037136
[45] B="Value assigned to averting a death of a person under age 5"
    F:I  =F14   <- as written in F45  fmt #,##0
        values: F=113.5648682, G=113.5648682, H=112.7637347, I=112.4491271
[46] B="Units of value generated by averting deaths of people under age 5"
    F:I  =F44*F45   <- as written in F46  fmt #,##0
        values: F=4096.369965, G=4096.369965, H=2992.151162, I=2142.19763
[47] B="Units of value generated from long-term income increases for people under age 5"
    F:I  =F46*F$43   <- as written in F47  fmt #,##0
        values: F=1015.899751, G=1015.899751, H=742.0534882, I=531.2650122
[48] B="Annual 5-14 deaths averted per 100,000 people covered"
    F  ='Baseline mortality'!B42   <- as written in F48  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=6.016725557
    G:I  ='Baseline mortality'!B42   <- as written in G48  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=6.016725557, H=4.8492524, I=2.824223459
[49] B="Value assigned to averting a death of a person aged 5 - 14"
    F  ='Moral weights'!B9   <- as written in F49  (pattern 1 of 4 in this row)  fmt 0
        values: F=133.9519972
    G  ='Moral weights'!B9   <- as written in G49  (pattern 2 of 4 in this row)  fmt 0
        values: G=133.9519972
    H  ='Moral weights'!B10   <- as written in H49  (pattern 3 of 4 in this row)  fmt 0
        values: H=133.9434927
    I  ='Moral weights'!B11   <- as written in I49  (pattern 4 of 4 in this row)  fmt 0
        values: I=133.9546726
[50] B="Units of value generated by averting deaths of people aged 5 - 14"
    F:I  =F48*F49   <- as written in F50  fmt #,##0
        values: F=805.9524053, G=805.9524053, H=649.5258033, I=378.3179288
[51] B="Supplementary internal validity adjustment applied to people 5-14" [note]
    G:I  entered values: G=0.5, H=0.5, I=0.5  fmt 0%
[52] B="Units of value generated from long-term income increases for people aged 5 - 14"
    F  =F50*F$43   <- as written in F52  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=199.8761965
    G:I  =G50*G$43*G51   <- as written in G52  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=99.93809826, H=80.54119961, I=46.91142317
[53] B="Adjusted annual units of value per 100,000 covered"
    F:I  =F47+F52   <- as written in F53  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=1215.775948, G=1115.83785, H=822.5946878, I=578.1764354
    K:M  =#REF!*#REF!*#REF!   <- as written in K53  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[55] B="Development effects"
[56] B="Units of value for development effects per treatment-year from seasonal malaria chemoprevention" [note]
    G:I,K:M  entered values: G=0.126, H=0.126, I=0.126, K=0.126, L=0.126, M=0.126
    J  EMPTY (no value, no formula)
[57] B="Development effects of chlorination as a percentage of seasonal malaria chemoprevention" [note]
    G:I,K:M  entered values: G=0.44, H=0.44, I=0.44, K=0.44, L=0.44, M=0.44  fmt 0%
    J  EMPTY (no value, no formula)
[58] B="Percent of population that is under 5" [note]
    G:I,K:M  =G5   <- as written in G58  fmt 0%
        values: G=0.1900245594, H=0.1804156906, I=0.1562849304, K=0.1255, L=0.1362, M=0.137
    J  EMPTY (no value, no formula)
[59] B="Percent of population that is 5-14" [note]
    G  ='Baseline mortality'!D30   <- as written in G59  (pattern 1 of 3 in this row)  fmt 0.0%
        values: G=0.2902158864
    H  ='Baseline mortality'!D31   <- as written in H59  (pattern 2 of 3 in this row)  fmt 0.0%
        values: H=0.2752808024
    I  ='Baseline mortality'!D32   <- as written in I59  (pattern 3 of 3 in this row)  fmt 0.0%
        values: I=0.2590418875
    K:M  entered values: K=0.254, L=0.292, M=0.287  fmt 0.0%
    J  EMPTY (no value, no formula)
[60] B="YLD rate attributed to enteric infections in under-5s" [note]
    G:I,K:M  entered values: G=77.354914, H=101.60911, I=78.549905, K=317.43, L=398.01, M=460.79  fmt 0
    J  EMPTY (no value, no formula)
[61] B="YLD rate attributed to enteric infections in 5-14s" [note]
    G:I,K:M  entered values: G=288.06173, H=220.13218, I=219.80589, K=124.83, L=116.35, M=140.43  fmt 0
    J  EMPTY (no value, no formula)
[62] B="Per capita burden of enteric infection morbidity in 5-14s as a percentage of under-5 morbidity"
    G:I,K:M  =G61/G60   <- as written in G62  fmt 0%
        values: G=3.723896972, H=2.166461058, I=2.798296064, K=0.3932520556, L=0.2923293385, M=0.3047592179
    J  EMPTY (no value, no formula)
[63] B="Supplementary internal validity adjustment applied to people 5-14" [note]
    G:I,K:M  entered values: G=0.5, H=0.5, I=0.5, K=1, L=1, M=1  fmt 0%
    J  EMPTY (no value, no formula)
[64] B="Annual units of value per 100,000 covered, before adjustments"
    G:I  =((G56*G57*G58)+(G56*G57*G59*G62*G63))*100000   <- as written in G64  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=4049.290973, H=2653.404193, I=2875.799633
    K:M  =((K56*K57*K58)+(K56*K57*K59*K62))*100000   <- as written in K64  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=1249.540107, L=1228.329565, M=1244.438925
    J  EMPTY (no value, no formula)
[65] B="Internal validity adjustment" [note]
    G:I  =G8   <- as written in G65  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: G=0.7509372997, H=0.7509372997, I=0.7509372997
    K:M  ='Internal validity adjustments'!C6   <- as written in K65  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: K=0.7509372997, L=0.7509372997, M=0.7509372997
    J  EMPTY (no value, no formula)
[66] B="External validity adjustment" [note]
    G  ='External validity adjustments'!B6   <- as written in G66  (pattern 1 of 4 in this row)  fmt 0.00
        values: G=1.031724642
    H  ='External validity adjustments'!B11   <- as written in H66  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=1.328047277
    I  ='External validity adjustments'!B16   <- as written in I66  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=1.000011191
    K:M  =#REF!   <- as written in K66  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[67] B="Adjusted annual units of value per 100,000 covered"
    G:I,K:M  =G64*G65*G66   <- as written in G67  fmt #,##0
        values: G=3137.230765, H=2646.187559, I=2159.569379, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[69] B="Other effects"
[70] B="Treatment costs averted" [note]
    F:I,K:M  entered values: F=0.2, G=0.2, H=0.2, I=0.2, K=0.2, L=0.2, M=0.2  fmt 0%
    J  EMPTY (no value, no formula)
[71] B="Spillover effects on neighbouring communities" [note]
    F:I,K:M  entered values: F=0.05, G=0.05, H=0.05, I=0.05, K=0.05, L=0.05, M=0.05  fmt 0%
    J  EMPTY (no value, no formula)
[72] B="Total adjustment factor for other effects"
    F:I,K:M  =sum(1,F70:F71)   <- as written in F72  fmt 0%
        values: F=1.25, G=1.25, H=1.25, I=1.25, K=1.25, L=1.25, M=1.25
    J  EMPTY (no value, no formula)
[73] B="Units of value from other effects"
    F:I  =((F15+F28+F38+F53)*F72)-(F15+F28+F38+F53)   <- as written in F73  (pattern 1 of 2 in this row)  fmt 0
        values: F=1854.10906, G=1829.124535, H=1357.94226, I=941.7021929
    K:M  =((K15+K28+K38+K67)*K72)-(K15+K28+K38+K67)   <- as written in K73  (pattern 2 of 2 in this row)
        values: K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[75] B="Total annual units of value per 100,000 covered, before downward adjustments"
    F:I  =(F15+F28+F38+F53)*F72   <- as written in F75  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=9270.545299, G=9145.622676, H=6789.7113, I=4708.510965
    K  =(K15+K28+K38+K67+K73)   <- as written in K75  (pattern 2 of 3 in this row)  fmt 0
        values: K=#REF!
    L:M  =L15+L28+L38+L67+L73   <- as written in L75  (pattern 3 of 3 in this row)
        values: L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[77] A="Program-specific downside adjustments"
[78] B="Risk of wastage"
[79] B="Double treatment" [note]
    F:I,K:M  entered values: F=0, G=0, H=0, I=0, K=0, L=0, M=0  fmt 0%
    J  EMPTY (no value, no formula)
[80] B="Ineffective goods" [note]
    F:I,K:M  entered values: F=0, G=0, H=0, I=0, K=0, L=0, M=0  fmt 0%
    J  EMPTY (no value, no formula)
[81] B="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    F:I,K:M  entered values: F=0, G=0, H=0, I=0, K=0, L=0, M=0  fmt 0%
    J  EMPTY (no value, no formula)
[82] B="Total adjustment for risk of wastage"
    F:I,K:M  =sum(F79:F81)   <- as written in F82  fmt 0%
        values: F=0, G=0, H=0, I=0, K=0, L=0, M=0
    J  EMPTY (no value, no formula)
[84] B="Quality of monitoring and evaluation"
[85] B="Unrepresentative monitoring results" [note]
    F:I,K:M  entered values: F=0, G=0, H=0, I=0, K=0.1, L=0.1, M=0.1  fmt 0%
    J  EMPTY (no value, no formula)
[86] B="False monitoring results" [note]
    F:I,K:M  entered values: F=0, G=0, H=0, I=0, K=0, L=0, M=0  fmt 0%
    J  EMPTY (no value, no formula)
[87] B="Total adjustment for quality of monitoring and evaluation"
    F:I,K:M  =sum(F85:F86)   <- as written in F87  fmt 0%
        values: F=0, G=0, H=0, I=0, K=0.1, L=0.1, M=0.1
    J  EMPTY (no value, no formula)
[89] B="Confidence in funds being used for intended purpose"
[90] B="Change of priorities" [note]
    F:I,K:M  entered values: F=0, G=0, H=0, I=0, K=0, L=0, M=0  fmt 0%
    J  EMPTY (no value, no formula)
[91] B="Non-funding bottlenecks" [note]
    F:I,K:M  entered values: F=0, G=0, H=0, I=0, K=0, L=0, M=0  fmt 0%
    J  EMPTY (no value, no formula)
[92] B="Within-org fungibility" [note]
    F:I,K:M  entered values: F=0, G=0, H=0, I=0, K=0, L=0, M=0  fmt 0%
    J  EMPTY (no value, no formula)
[93] B="Total adjustment for confidence in funds being used for intended purpose"
    F:I,K:M  =sum(F90:F92)   <- as written in F93  fmt 0%
        values: F=0, G=0, H=0, I=0, K=0, L=0, M=0
    J  EMPTY (no value, no formula)
[95] B="Adjustment for program-specific downsides"
    F:I,K:M  =1-sum(F82,F87,F93)   <- as written in F95  fmt 0%
        values: F=1, G=1, H=1, I=1, K=0.9, L=0.9, M=0.9
    J  EMPTY (no value, no formula)
[96] B="Downside adjustment in annual units of value"
    F:I,K:M  =(F75*F95)-(F75)   <- as written in F96  fmt #,##0
        values: F=0, G=0, H=0, I=0, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[98] A="Cost-effectiveness of the program"
[99] B="Cost of the program"
[100] B="Annual cost per person served (GiveWell incurred costs only)"
    F:I  ='Uduma costs'!C18   <- as written in F100  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: F=1.603736521, G=1.481856534, H=1.387951942, I=1.358215733
    K  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1489192849","Costs!d61")   <- Google-only formula recovered from the export wrapper, as in K100; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: K=1.676032735
    L  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1489192849","Costs!c61")   <- Google-only formula recovered from the export wrapper, as in L100; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: L=1.216049303
    M  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1489192849","Costs!b61")   <- Google-only formula recovered from the export wrapper, as in M100; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: M=1.857356006
    J  EMPTY (no value, no formula)
[101] B="Annual cost per under-5 child served"
    F:I,K:M  =F100/F5   <- as written in F101  fmt "$"#,##0.00
        values: F=8.439627626, G=7.798236916, H=7.69307779, I=8.690637861, K=13.35484251, L=8.928408981, M=13.55734311
    J  EMPTY (no value, no formula)
[103] B="Leverage and funging adjustment"
[104] B="Adjustment for the possibility of crowding funding into the program (leverage)"
    F:I  =LeverageFunging!F68   <- as written in F104  fmt 0%
        values: F=-0.03036052528, G=-0.09679927614, H=-0.04567280352, I=-0.3751685089
[105] B="Adjustment for the possibility of crowding funding out of the program (funging)"
    F:I  =LeverageFunging!F69   <- as written in F105  fmt 0%
        values: F=-0.1757180548, G=-0.1772569547, H=-0.2997869149, I=-0.1595106405
[106] B="Overall adjustment for leverage and funging"
    F:I  =SUM(F104:F105)   <- as written in F106  (pattern 1 of 4 in this row)  fmt 0%
        values: F=-0.2060785801, G=-0.2740562309, H=-0.3454597184, I=-0.5346791494
    K  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1URVGerj7CauPmCr81sqED0mqPyt2qcMl39Gcx7b7_gU/edit?gid=1988241019","DSW_long term!b125")   <- Google-only formula recovered from the export wrapper, as in K106; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0
        values: K=#REF!
    L  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1URVGerj7CauPmCr81sqED0mqPyt2qcMl39Gcx7b7_gU/edit?gid=1988241019","DSW_long term!c125")   <- Google-only formula recovered from the export wrapper, as in L106; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: L=#REF!
    M  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1URVGerj7CauPmCr81sqED0mqPyt2qcMl39Gcx7b7_gU/edit?gid=1988241019","DSW_long term!d125")   <- Google-only formula recovered from the export wrapper, as in M106; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=#REF!
    J  EMPTY (no value, no formula)
[108] B="Units of value generated by the program"
[109] B="Units of value per $10,000 donated, prior to leverage and funging adjustment"
    F:I,K:M  =(((F75+F96)/100000)/F100)*10000   <- as written in F109  fmt #,##0.0
        values: F=578.0591248, G=617.1732867, H=489.1892215, I=346.6688574, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[110] B="Total units of value per $10,000 donated, including leverage and funging adjustment"
    F:I  =F109*(1+F106)   <- as written in F110  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: F=458.9335211, G=448.033102, H=320.1940508, I=161.3122476
    K:M  =K109-K106   <- as written in K110  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[111] B="Units of value per dollar donated"
    F:I,K:M  =F110/10000   <- as written in F111  fmt #,##0.00000
        values: F=0.04589335211, G=0.0448033102, H=0.03201940508, I=0.01613122476, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[112] B="Units of value per dollar spent, unconditional cash transfers"
    F  ='Moral weights'!B3   <- as written in F112  (pattern 1 of 7 in this row)  fmt #,##0.00000
        values: F=0.00335453394
    G  ='Moral weights'!B3   <- as written in G112  (pattern 2 of 7 in this row)  fmt #,##0.00000
        values: G=0.00335453394
    H  ='Moral weights'!B3   <- as written in H112  (pattern 3 of 7 in this row)  fmt #,##0.00000
        values: H=0.00335453394
    I  ='Moral weights'!B3   <- as written in I112  (pattern 4 of 7 in this row)  fmt #,##0.00000
        values: I=0.00335453394
    K  ='Moral weights'!B3   <- as written in K112  (pattern 5 of 7 in this row)  fmt #,##0.00000
        values: K=0.00335453394
    L  ='Moral weights'!B3   <- as written in L112  (pattern 6 of 7 in this row)  fmt #,##0.00000
        values: L=0.00335453394
    M  ='Moral weights'!B3   <- as written in M112  (pattern 7 of 7 in this row)  fmt #,##0.00000
        values: M=0.00335453394
    J  EMPTY (no value, no formula)
[113] B="Cost-effectiveness of Uduma's program vs. unconditional cash transfers"
    F:I,K:M  =F111/(F112)   <- as written in F113  fmt #,##0.0
        values: F=13.68099204, G=13.35604617, H=9.545112868, I=4.808782696, K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[115] B="Contribution of each effect to overall cost-effectiveness" [note]
[116] B="Percent of cost-effectiveness coming from under-5 mortality reduction"
    F:I  =F15/(F15+F28+F38+F53)   <- as written in F116  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.5523367064, G=0.5598812282, H=0.5508612646, I=0.568703579
    K:M  =K15/(K15+K28+K38+K67)   <- as written in K116  (pattern 2 of 2 in this row)  fmt 0%
        values: K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[117] B="Percent of cost-effectiveness coming from over-5 mortality reduction"
    F:I  =F28/(F15+F28+F38+F53)   <- as written in F117  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.2671803169, G=0.2708298077, H=0.2780787538, I=0.2519505678
    K:M  =K28/(K15+K28+K38+K67)   <- as written in K117  (pattern 2 of 2 in this row)  fmt 0%
        values: K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[118] B="Percent of cost-effectiveness coming from morbidity reduction"
    F:I  =F38/(F15+F28+F38+F53)   <- as written in F118  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.01655303672, G=0.01677913929, H=0.01961858533, I=0.02585347525
    K:M  =K38/(K15+K28+K38+K67)   <- as written in K118  (pattern 2 of 2 in this row)  fmt 0%
        values: K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
[119] B="Percent of cost-effectiveness coming from development effects"
    F:I  =F$53/(F15+F28+F38+F53)   <- as written in F119  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.16392994, G=0.1525098248, H=0.1514413963, I=0.1534923779
    K:M  =K$67/(K15+K28+K38+K67)   <- as written in K119  (pattern 2 of 2 in this row)  fmt 0%
        values: K=#REF!, L=#REF!, M=#REF!
    J  EMPTY (no value, no formula)
```
