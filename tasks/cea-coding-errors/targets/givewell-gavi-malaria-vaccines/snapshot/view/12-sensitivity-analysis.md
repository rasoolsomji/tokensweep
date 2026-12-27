# Sensitivity analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] G="Overall"
[4] F="25th" | G="Best guess" | H="75th"
[5] A="Final cost-effectiveness estimate (pulled from "CEA" sheet)"
    G  =CEA!H5   <- as written in G5  fmt #,##0.0
        values: G=10.38130652
[6] A="Sensitivity analysis results"
[7] A="Cost-effectiveness estimate for the 25th and 75th percentile values"
[9] E="Grant size" | F:H="-"
[10] E="Cost per child vaccinated" | G="-"
    F,H  entered values: F=12.9, H=8.6
[11] E="Estimated probability of a child dying from malaria before age 5, after adjusting for subnational burden and other GiveWell grants" | G="-"
    F,H  entered values: F=7.1, H=14.8
[12] E="Average 5-year effect of vaccines on malaria mortality" | G="-"
    F,H  entered values: F=5.4, H=16.2
[13] E="Adjustment to account for developmental benefits (long-term income increases)" | G="-"
    F  entered values: F=8.6
    H  entered values: H=13.1  fmt 0.0
[14] E="Adjustment for additional program benefits and downsides" | G="-"
    F,H  entered values: F=9.3, H=12.4
[15] E="Adjustments for diverting other actors' spending into vaccines ("leverage")" | G="-"
    F,H  entered values: F=10.7, H=11
[16] E="Adjustments for diverting other actors' spending away from vaccines ("funging")" | G="-"
    F,H  entered values: F=9, H=12.8
[17] E="Likelihood that the grant funding is taken up (weighted by deaths averted)" | G="-"
    F,H  entered values: F=9.7, H=11.9
[18] E="Likelihood that the grant funding is taken up (weighted by grant $)" | F:H="-"
[19] E="Moral weight for averting the death of a person under five" | F:H="-"
[20] E="Value generated per dollar spent, benchmark" | F:H="-"
[22] A="Final cost-effectiveness estimate, 25th and 75th percentiles"
[23] E="Final cost-effectiveness estimate" | G="-"
    F,H  entered values: F=4.1, H=14.1
[25] A="GiveWell's 25th and 75th percentile values for key inputs" [note]
[27] E="Grant size"
    F:H  ='Confidence intervals'!F33   <- as written in F27  fmt "$"#,##0
        values: F=229493627.1, G=229493627.1, H=229493627.1
[28] E="Cost per child vaccinated"
    F:H  ='Confidence intervals'!F34   <- as written in F28  fmt "$"#,##0.00
        values: F=7.091366806, G=8.864208507, H=10.63705021
[29] E="Estimated probability of a child dying from malaria before age 5, after adjusting for subnational burden and other GiveWell grants"
    F:H  ='Confidence intervals'!F35   <- as written in F29  fmt 0.00%
        values: F=0.01070708078, G=0.01647243196, H=0.02223778315
[30] E="Average 5-year effect of vaccines on malaria mortality"
    F:H  ='Confidence intervals'!F36   <- as written in F30  fmt 0.0%
        values: F=0.0686466848, G=0.1372933696, H=0.2059400544
[31] E="Adjustment to account for developmental benefits (long-term income increases)"
    F:H  ='Confidence intervals'!F37   <- as written in F31  fmt 0%
        values: F=0.01393056184, G=0.2786112367, H=0.5432919116
[32] E="Adjustment for additional program benefits and downsides"
    F:H  ='Confidence intervals'!F38   <- as written in F32  fmt 0%
        values: F=0.2, G=0.4, H=0.6
[33] E="Adjustments for diverting other actors' spending into vaccines ("leverage")"
    F:H  ='Confidence intervals'!F39   <- as written in F33  fmt 0%
        values: F=-0.05345768727, G=-0.0411212979, H=-0.02878490853
[34] E="Adjustments for diverting other actors' spending away from vaccines ("funging")"
    F:H  ='Confidence intervals'!F40   <- as written in F34  fmt 0%
        values: F=-0.3449553792, G=-0.215597112, H=-0.08623884479
[35] E="Likelihood that the grant funding is taken up (weighted by deaths averted)"
    F:H  ='Confidence intervals'!F41   <- as written in F35  fmt 0%
        values: F=0.6603453715, G=0.7337170794, H=0.8070887874
[36] E="Likelihood that the grant funding is taken up (weighted by grant $)"
    F:H  ='Confidence intervals'!F42   <- as written in F36  fmt 0%
        values: F=0.8375724468, G=0.8375724468, H=0.8375724468
[37] E="Moral weight for averting the death of a person under five"
    F:H  ='Confidence intervals'!F43   <- as written in F37  fmt 0
        values: F=116.25262, G=116.25262, H=116.25262
[38] E="Value generated per dollar spent, benchmark"
    F:H  ='Confidence intervals'!F44   <- as written in F38
        values: F=0.00333, G=0.00333, H=0.00333
```
