# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    H:K  =CEA!B1   <- as written in H1
        values: H=Best guess, I=Threshold analysis - 8x, J=Sensitivity analysis 1 (counterfactual v…, K=Sensitivity analysis 2 (counterfactual v…
[2] A="Supplemental calculations for the leverage/funging adjustment" | F="unit" | G="type"
[3] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="x benchmark" | G="main"
    H:K  =CEA!B33   <- as written in H3  fmt #,##0.0
        values: H=19.39206469, I=8.010440272, J=13.05316139, K=17.07204686
[4] A="Costs"
[6] C="Input costs"
[7] E="Grant to UNFPA Supplies" | F="$"
    H:K  =CEA!B3   <- as written in H7  fmt "$"#,##0
        values: H=10000000, I=10000000, J=10000000, K=10000000
[8] E="Matched funding by domestic governments" | F="$"
    H:K  =CEA!B9   <- as written in H8  fmt "$"#,##0
        values: H=1633894.89, I=1633894.89, J=1633894.89, K=1633894.89
[9] E="Government downstream costs per couple-years of protection covered by grant" [note] | F="$"
    H:K  entered values: H=8.5, I=8.5, J=8.5, K=8.5  fmt "$"#,##0.00
[11] C="Cost breakdown"
[12] E="Percentage of total costs covered by the grantee" | F="%"
    H:K  =H20/SUM(H$20:H$22)   <- as written in H12  fmt 0%
        values: H=0.2650710729, I=0.2650710729, J=0.2650710729, K=0.2650710729
[13] E="Percentage of total costs covered by other philanthropic actors" | F="%"
    H:K  =H21/SUM(H$20:H$22)   <- as written in H13  fmt 0%
        values: H=0, I=0, J=0, K=0
[14] E="Percentage of total costs covered by domestic governments (downstream)" | F="%"
    H:K  =H22/SUM(H$20:H$22)   <- as written in H14  fmt 0%
        values: H=0.7349289271, I=0.7349289271, J=0.7349289271, K=0.7349289271
[16] C="Total costs"
[17] E="Total spending by all contributors" | F="$" | G="calc"
    H:K  =H7/H12   <- as written in H17  fmt "$"#,##0
        values: H=37725731.03, I=37725731.03, J=37725731.03, K=37725731.03
[19] C="Total spending attributable to different actors"
[20] E="Total spending contributed by grantee" | F="$" | G="calc"
    H:K  =H7   <- as written in H20  fmt "$"#,##0
        values: H=10000000, I=10000000, J=10000000, K=10000000
[21] E="Total spending contributed by other philanthropic actors" | F="$" | G="calc"
    H:K  entered values: H=0, I=0, J=0, K=0  fmt "$"#,##0
[22] E="Total spending contributed by domestic governments (downstream)" | F="$" | G="calc"
    H:K  =(H9*CEA!B13)+H8   <- as written in H22  fmt "$"#,##0
        values: H=27725731.03, I=27725731.03, J=27725731.03, K=27725731.03
[24] C="Upstream / downstream spending"
[25] E="Total spending causally upstream of donations to grantee" [note] | F="$" | G="calc"
    H:K  =SUM(H20:H21)   <- as written in H25  fmt "$"#,##0
        values: H=10000000, I=10000000, J=10000000, K=10000000
[26] E="Total spending causally downstream of donations to grantee" [note] | F="$" | G="calc"
    H:K  =H22   <- as written in H26  fmt "$"#,##0
        values: H=27725731.03, I=27725731.03, J=27725731.03, K=27725731.03
[28] A="Counterfactual funding scenarios" [note]
[30] C="Probability of scenarios in the absence of philanthropic funding"
[31] E="Scenario 1: Domestic governments would replace philanthropic costs" | F="%"
    H:K  entered values: H=0.15, I=0.15, J=0.15, K=0.15  fmt 0%
[32] E="Scenario 2: Other philanthropic actors would replace GW costs" | F="%"
    H:K  entered values: H=0.15, I=0.15, J=0.15, K=0.15  fmt 0%
[33] E="Scenario 3: Other upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" | F="%"
    H:K  entered values: H=0.5, I=0.5, J=0.5, K=0.5  fmt 0%
[34] E="Scenario 4: Distributions would go unfunded" | F="%"
    H:K  =1-SUM(H31:H33)   <- as written in H34  fmt 0%
        values: H=0.2, I=0.2, J=0.2, K=0.2
[36] C="Proportion of the program that would still occur in each scenario"
[37] F="%" | G="input"
    E  =E31   <- as written in E37
        values: E=Scenario 1: Domestic governments would r…
    H:K  entered values: H=0.8, I=0.8, J=0.8, K=0.8  fmt 0%
[38] F="%" | G="input"
    E  =E32   <- as written in E38
        values: E=Scenario 2: Other philanthropic actors w…
    H:K  entered values: H=1, I=1, J=1, K=1  fmt 0%
[39] F="%" | G="calc"
    E  =E33   <- as written in E39  (pattern 1 of 2 in this row)
        values: E=Scenario 3: Other upstream costs would s…
    H:K  =H21/H25   <- as written in H39  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0, I=0, J=0, K=0
[40] F="%" | G="input"
    E  =E34   <- as written in E40
        values: E=Scenario 4: Distributions would go unfun…
    H:K  entered values: H=0, I=0, J=0, K=0  fmt 0%
[42] A="Value of spending"
[44] C="Cost-effectiveness of the program (before leverage and funging)"
[45] E="Units of value generated per dollar donated to grantee" | F="UoV" | G="calc"
    H:K  =CEA!B27   <- as written in H45  fmt #,##0.000
        values: H=0.09790194103, I=0.04598302415, J=0.09790194103, K=0.09790194103
[47] C="Counterfactual value of spending from non-philanthropic actors"
[48] E="Counterfactual value per dollar spent by domestic governments" [note] | F="UoV" | G="input"
    H:I,K  entered values: H=0.005057, I=0.005057, K=0.0093  fmt 0.000
    J  =0.00333*5   <- as written in J48  fmt 0.000
        values: J=0.01665
[49] E="Counterfactual value per dollar spent by the Global Fund or PMI (proxy for other philanthropic donors)" [note] | F="UoV" | G="input"
    H:K  entered values: H=0.015433, I=0.015433, J=0.015433, K=0.015433  fmt 0.000
[51] A="Value generated across different counterfactual scenarios" [note]
[53] C="Scenario 1: Domestic governments would replace philanthropic spending"
[54] D="Hypothetical impact of shifting government spending"
[55] E="Amount of spending domestic governments would shift to the grantee program" | F="$" | G="calc"
    H:K  =H20*H37   <- as written in H55  fmt "$"#,##0
        values: H=8000000, I=8000000, J=8000000, K=8000000
[56] E="Value generated by shifting government spending to the grantee program" | F="UoV" | G="calc"
    H:K  =H55*H45   <- as written in H56  fmt #,##0
        values: H=783215.5282, I=367864.1932, J=783215.5282, K=783215.5282
[57] E="Value lost by shifting spending away from programs domestic governments would otherwise have funded" | F="UoV" | G="calc"
    H:K  =H55*H48   <- as written in H57  fmt #,##0
        values: H=40456, I=40456, J=133200, K=74400
[58] E="Net value generated by shifting government spending to the grantee program" | F="UoV" | G="calc"
    H:K  =H56-H57   <- as written in H58  fmt #,##0
        values: H=742759.5282, I=327408.1932, J=650015.5282, K=708815.5282
[59] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc"
    H:K  =-H58   <- as written in H59  fmt #,##0
        values: H=-742759.5282, I=-327408.1932, J=-650015.5282, K=-708815.5282
[60] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:K  =F31   <- as written in F60
        values: F=%, H=0.15, I=0.15, J=0.15, K=0.15
[61] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc"
    H:K  =H59*H60   <- as written in H61  fmt #,##0
        values: H=-111413.9292, I=-49111.22898, J=-97502.32923, K=-106322.3292
[63] C="Scenario 2: Other philanthropic actors would replace GW costs"
[64] D="Hypothetical impact of shifting other donor spending (proxied with GF / PMI)"
[65] E="Amount of spending the Global Fund and/or PMI would shift to the grantee program" | F="$" | G="calc"
    H:K  =H20*H38   <- as written in H65  fmt "$"#,##0
        values: H=10000000, I=10000000, J=10000000, K=10000000
[66] E="Value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc"
    H:K  =H65*H45   <- as written in H66  fmt #,##0
        values: H=979019.4103, I=459830.2415, J=979019.4103, K=979019.4103
[67] E="Value lost by shifting spending away from programs the Global Fund and/or PMI would otherwise have funded" | F="UoV" | G="calc"
    H:K  =H65*H49   <- as written in H67  fmt #,##0
        values: H=154330, I=154330, J=154330, K=154330
[68] E="Net value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc"
    H:K  =H66-H67   <- as written in H68  fmt #,##0
        values: H=824689.4103, I=305500.2415, J=824689.4103, K=824689.4103
[69] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc"
    H:K  =-H68   <- as written in H69  fmt #,##0
        values: H=-824689.4103, I=-305500.2415, J=-824689.4103, K=-824689.4103
[70] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:K  =F32   <- as written in F70
        values: F=%, H=0.15, I=0.15, J=0.15, K=0.15
[71] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc"
    H:K  =H69*H70   <- as written in H71  fmt #,##0
        values: H=-123703.4115, I=-45825.03623, J=-123703.4115, K=-123703.4115
[73] C="Scenario 3: Other upstream costs would stay the same and the program would be smaller"
[74] D="Hypothetical impact of shifting government spending"
[75] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc"
    H:K  =H22*(1-H39)   <- as written in H75  fmt "$"#,##0
        values: H=27725731.03, I=27725731.03, J=27725731.03, K=27725731.03
[76] E="Value generated by shifting spending toward programs domestic governments would otherwise have supported" | F="UoV" | G="calc"
    H:K  =H75*H48   <- as written in H76  fmt #,##0
        values: H=140209.0218, I=140209.0218, J=461633.4216, K=257849.2985
[77] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc"
    H:K  entered values: H=0, I=0, J=0, K=0  fmt #,##0
[78] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc"
    H:K  =H76-H77   <- as written in H78  fmt #,##0
        values: H=140209.0218, I=140209.0218, J=461633.4216, K=257849.2985
[79] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc"
    H:K  =-H78   <- as written in H79  fmt #,##0
        values: H=-140209.0218, I=-140209.0218, J=-461633.4216, K=-257849.2985
[80] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:K  =F33   <- as written in F80
        values: F=%, H=0.5, I=0.5, J=0.5, K=0.5
[81] E="Expected change in value generated by the program" | F="UoV" | G="calc"
    H:K  =H79*H80   <- as written in H81  fmt #,##0
        values: H=-70104.5109, I=-70104.5109, J=-230816.7108, K=-128924.6493
[83] C="Scenario 4: The grantee program would go unfunded"
[84] D="Hypothetical impact of shifting government spending"
[85] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc"
    H:K  =H22*(1-H40)   <- as written in H85  fmt "$"#,##0
        values: H=27725731.03, I=27725731.03, J=27725731.03, K=27725731.03
[86] E="Value generated by shifting spending to programs domestic governments would otherwise have funded" | F="UoV" | G="calc"
    H:K  =H85*H48   <- as written in H86  fmt #,##0
        values: H=140209.0218, I=140209.0218, J=461633.4216, K=257849.2985
[87] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc"
    H:K  entered values: H=0, I=0, J=0, K=0  fmt #,##0
[88] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc"
    H:K  =H86-H87   <- as written in H88  fmt #,##0
        values: H=140209.0218, I=140209.0218, J=461633.4216, K=257849.2985
[89] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc"
    H:K  =-H88   <- as written in H89  fmt #,##0
        values: H=-140209.0218, I=-140209.0218, J=-461633.4216, K=-257849.2985
[90] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:K  =F34   <- as written in F90
        values: F=%, H=0.2, I=0.2, J=0.2, K=0.2
[91] E="Expected change in value generated by the program" | F="UoV" | G="calc"
    H:K  =H89*H90   <- as written in H91  fmt #,##0
        values: H=-28041.80436, I=-28041.80436, J=-92326.68431, K=-51569.85971
[93] A="Final leverage and funging adjustment"
[95] C="Change in value generated as a result of leverage and funging"
[96] E="Total value generated by grantee spending before adjusting for leverage and funging" | F="UoV" | G="calc"
    H:K  =H20*H45   <- as written in H96  fmt #,##0
        values: H=979019.4103, I=459830.2415, J=979019.4103, K=979019.4103
[97] E="Change in value from the opportunity cost of crowded-in resources (leverage)" | F="UoV" | G="calc"
    H:K  =SUM(H81,H91)   <- as written in H97  fmt #,##0
        values: H=-98146.31526, I=-98146.31526, J=-323143.3951, K=-180494.509
[98] E="Change in value generated as a result of crowding funding out of the program (funging)" | F="UoV" | G="calc"
    H:K  =SUM(H61,H71)   <- as written in H98  fmt #,##0
        values: H=-235117.3408, I=-94936.26522, J=-221205.7408, K=-230025.7408
[99] E="Total expected change in value generated as a result of leverage and funging" | F="UoV" | G="calc"
    H:K  =SUM(H61,H71,H81,H91)   <- as written in H99  fmt #,##0
        values: H=-333263.656, I=-193082.5805, J=-544349.1359, K=-410520.2498
[100] E="Total value generated by grantee spending after adjusting for leverage and funging" | F="UoV" | G="calc"
    H:K  =SUM(H96,H99)   <- as written in H100  fmt #,##0
        values: H=645755.7543, I=266747.6611, J=434670.2744, K=568499.1605
[102] C="Final leverage and funging adjustment"
[103] E="Adjustment for the opportunity cost of crowding in other resources into the program (leverage)" | F="%" | G="calc"
    H:K  =H97/H96   <- as written in H103  fmt 0%
        values: H=-0.1002496112, I=-0.213440323, J=-0.3300684253, K=-0.1843625439
[104] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="calc"
    H:K  =H98/H96   <- as written in H104  fmt 0%
        values: H=-0.2401559543, I=-0.206459377, J=-0.2259462258, K=-0.2349552403
[105] E="Adjustment for leverage and funging" | F="%" | G="calc"
    H:K  =H99/H96   <- as written in H105  fmt 0%
        values: H=-0.3404055655, I=-0.4198997, J=-0.5560146511, K=-0.4193177841
```
