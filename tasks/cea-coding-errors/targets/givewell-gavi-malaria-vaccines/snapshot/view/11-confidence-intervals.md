# Confidence intervals

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] G="Overall"
[4] F="25th" | G="Best guess" | H="75th"
[5] A="Final cost-effectiveness estimate (pulled from "CEA" sheet)"
    G  =CEA!H5   <- as written in G5  fmt #,##0.0
        values: G=10.38130652
[6] A="Uncertainty level about each input"
[8] C="Under-five mortality benefits"
[9] E="Grant size" | G="-"
    F,H  entered values: F=0, H=0  fmt 0%
[10] E="Cost per child vaccinated" | G="-"
    F,H  entered values: F=-0.2, H=0.2  fmt 0%
[11] E="Estimated probability of a child dying from malaria before age 5, after adjusting for subnational burden and other GiveWell grants" | G="-"
    F,H  entered values: F=-0.35, H=0.35  fmt 0%
[12] E="Average 5-year effect of vaccines on malaria mortality" | G="-"
    F,H  entered values: F=-0.5, H=0.5  fmt 0%
[14] C="Adjustment for other benefits"
[15] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-"
    F,H  entered values: F=-0.95, H=0.95  fmt 0%
[17] C="Additional adjustments"
[18] E="Adjustment for additional program benefits and downsides" | G="-"
    F,H  entered values: F=-0.5, H=0.5  fmt 0%
[19] E="Adjustments for diverting other actors' spending into vaccines ("leverage")" | G="-"
    F,H  entered values: F=0.3, H=-0.3  fmt 0%
[20] E="Adjustments for diverting other actors' spending away from vaccines ("funging")" | G="-"
    F,H  entered values: F=0.6, H=-0.6  fmt 0%
[22] C="Likelihood of taking up the grant"
[23] E="Likelihood that the grant funding is taken up (weighted by deaths averted)" | G="-"
    F,H  entered values: F=-0.1, H=0.1  fmt 0%
[24] E="Likelihood that the grant funding is taken up (weighted by grant $)" | G="-"
    F,H  entered values: F=0, H=0  fmt 0%
[26] D="GiveWell parameters"
[27] E="Moral weight for averting the death of a person under five" | G="-"
    F,H  entered values: F=0, H=0  fmt 0%
[28] E="Value generated per dollar spent, benchmark" | G="-"
    F,H  entered values: F=0, H=0  fmt 0%
[31] A="GiveWell's 25th and 75th percentile values for key inputs" [note]
[33] E="Grant size"
    F  =G33*(1+F9)   <- as written in F33  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: F=229493627.1
    G  =INDEX('Simple CEA'!$H$7:$AN$42, MATCH($E33,'Simple CEA'!$E$7:$E$42,0), MATCH(G$2,'Simple CEA'!$H$2:$AN$2,0))   <- as written in G33  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=229493627.1
    H  =G33*(1+H9)   <- as written in H33  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=229493627.1
[34] E="Cost per child vaccinated"
    F  =G34*(1+F10)   <- as written in F34  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: F=7.091366806
    G  =INDEX('Simple CEA'!$H$7:$AN$42, MATCH($E34,'Simple CEA'!$E$7:$E$42,0), MATCH(G$2,'Simple CEA'!$H$2:$AN$2,0))   <- as written in G34  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: G=8.864208507
    H  =G34*(1+H10)   <- as written in H34  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: H=10.63705021
[35] E="Estimated probability of a child dying from malaria before age 5, after adjusting for subnational burden and other GiveWell grants"
    F  =G35*(1+F11)   <- as written in F35  (pattern 1 of 3 in this row)  fmt 0.0%
        values: F=0.01070708078
    G  =INDEX('Simple CEA'!$H$7:$AN$42, MATCH($E35,'Simple CEA'!$E$7:$E$42,0), MATCH(G$2,'Simple CEA'!$H$2:$AN$2,0))   <- as written in G35  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.01647243196
    H  =G35*(1+H11)   <- as written in H35  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.02223778315
[36] E="Average 5-year effect of vaccines on malaria mortality"
    F  =G36*(1+F12)   <- as written in F36  (pattern 1 of 3 in this row)  fmt 0.0%
        values: F=0.0686466848
    G  =INDEX('Simple CEA'!$H$7:$AN$42, MATCH($E36,'Simple CEA'!$E$7:$E$42,0), MATCH(G$2,'Simple CEA'!$H$2:$AN$2,0))   <- as written in G36  (pattern 2 of 3 in this row)  fmt 0.0%
        values: G=0.1372933696
    H  =G36*(1+H12)   <- as written in H36  (pattern 3 of 3 in this row)  fmt 0.0%
        values: H=0.2059400544
[37] E="Adjustment to account for developmental benefits (long-term income increases)"
    F  =G37*(1+F15)   <- as written in F37  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.01393056184
    G  =INDEX('Simple CEA'!$H$7:$AN$42, MATCH($E37,'Simple CEA'!$E$7:$E$42,0), MATCH(G$2,'Simple CEA'!$H$2:$AN$2,0))   <- as written in G37  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.2786112367
    H  =G37*(1+H15)   <- as written in H37  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.5432919116
[38] E="Adjustment for additional program benefits and downsides"
    F  =G38*(1+F18)   <- as written in F38  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.2
    G  =INDEX('Simple CEA'!$H$7:$AN$42, MATCH($E38,'Simple CEA'!$E$7:$E$42,0), MATCH(G$2,'Simple CEA'!$H$2:$AN$2,0))   <- as written in G38  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.4
    H  =G38*(1+H18)   <- as written in H38  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.6
[39] E="Adjustments for diverting other actors' spending into vaccines ("leverage")"
    F  =G39*(1+F19)   <- as written in F39  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.05345768727
    G  =INDEX('Simple CEA'!$H$7:$AN$42, MATCH($E39,'Simple CEA'!$E$7:$E$42,0), MATCH(G$2,'Simple CEA'!$H$2:$AN$2,0))   <- as written in G39  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.0411212979
    H  =G39*(1+H19)   <- as written in H39  (pattern 3 of 3 in this row)  fmt 0%
        values: H=-0.02878490853
[40] E="Adjustments for diverting other actors' spending away from vaccines ("funging")"
    F  =G40*(1+F20)   <- as written in F40  (pattern 1 of 3 in this row)  fmt 0%
        values: F=-0.3449553792
    G  =INDEX('Simple CEA'!$H$7:$AN$42, MATCH($E40,'Simple CEA'!$E$7:$E$42,0), MATCH(G$2,'Simple CEA'!$H$2:$AN$2,0))   <- as written in G40  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.215597112
    H  =G40*(1+H20)   <- as written in H40  (pattern 3 of 3 in this row)  fmt 0%
        values: H=-0.08623884479
[41] E="Likelihood that the grant funding is taken up (weighted by deaths averted)"
    F  =G41*(1+F23)   <- as written in F41  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.6603453715
    G  =INDEX('Simple CEA'!$H$7:$AN$42, MATCH($E41,'Simple CEA'!$E$7:$E$42,0), MATCH(G$2,'Simple CEA'!$H$2:$AN$2,0))   <- as written in G41  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.7337170794
    H  =G41*(1+H23)   <- as written in H41  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.8070887874
[42] E="Likelihood that the grant funding is taken up (weighted by grant $)"
    F  =G42*(1+F24)   <- as written in F42  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.8375724468
    G  =INDEX('Simple CEA'!$H$7:$AN$42, MATCH($E42,'Simple CEA'!$E$7:$E$42,0), MATCH(G$2,'Simple CEA'!$H$2:$AN$2,0))   <- as written in G42  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.8375724468
    H  =G42*(1+H24)   <- as written in H42  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.8375724468
[43] E="Moral weight for averting the death of a person under five"
    F  =G43*(1+F27)   <- as written in F43  (pattern 1 of 3 in this row)  fmt 0
        values: F=116.25262
    G  =INDEX('Simple CEA'!$H$7:$AN$42, MATCH($E43,'Simple CEA'!$E$7:$E$42,0), MATCH(G$2,'Simple CEA'!$H$2:$AN$2,0))   <- as written in G43  (pattern 2 of 3 in this row)  fmt 0
        values: G=116.25262
    H  =G43*(1+H27)   <- as written in H43  (pattern 3 of 3 in this row)  fmt 0
        values: H=116.25262
[44] E="Value generated per dollar spent, benchmark"
    F  =G44*(1+F28)   <- as written in F44  (pattern 1 of 3 in this row)
        values: F=0.00333
    G  =INDEX('Simple CEA'!$H$7:$AN$42, MATCH($E44,'Simple CEA'!$E$7:$E$42,0), MATCH(G$2,'Simple CEA'!$H$2:$AN$2,0))   <- as written in G44  (pattern 2 of 3 in this row)  fmt 0.00000
        values: G=0.00333
    H  =G44*(1+H28)   <- as written in H44  (pattern 3 of 3 in this row)
        values: H=0.00333
```
