# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="GiveWell, Malnutrition treatment CEA (IRC standard protocol), 2025 renewal (unpublished)" | B="DRC" | C="BF" | D="Niger" | E="Chad"
[2] A="Counterfactual MAM"
    B:E  entered values: B=0.029, C=0.022, D=0.044, E=0.027  fmt 0.00%
[3] A="Counterfactual SAM"
    B:E  entered values: B=0.084, C=0.063, D=0.12, E=0.074  fmt 0.00%
[4] A="All-cause mortality"
    B:E  entered values: B=0.0229, C=0.011, D=0.0323, E=0.0295  fmt 0.00%
[5] A="MAM:ACM"
    B:E  =B2/B4   <- as written in B5  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.266375546, C=2, D=1.362229102, E=0.9152542373
    F  =AVERAGE(B5,C5,D5,E5)   <- as written in F5  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=1.385964721
[6] A="SAM:ACM"
    B:E  =B3/B4   <- as written in B6  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=3.668122271, C=5.727272727, D=3.715170279, E=2.508474576
    F  =AVERAGE(B6,C6,D6,E6)   <- as written in F6  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=3.904759963
[10] A="Model w/o 80% adjustment and Chad ICF = Niger ICF"
[11] A="Counterfactual MAM"
    B:E  entered values: B=0.035, C=0.028, D=0.053, E=0.041  fmt 0.00%
[12] A="Counterfactual SAM"
    B:E  entered values: B=0.101, C=0.078, D=0.146, E=0.113  fmt 0.00%
[13] A="All-cause mortality"
    B:E  entered values: B=0.0229, C=0.011, D=0.0323, E=0.0295  fmt 0.00%
[14] A="MAM:ACM"
    B:E  =B11/B13   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.528384279, C=2.545454545, D=1.640866873, E=1.389830508
    F  =AVERAGE(B14,C14,D14,E14)   <- as written in F14  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=1.776134052
[15] A="SAM:ACM"
    B:E  =B12/B13   <- as written in B15  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=4.410480349, C=7.090909091, D=4.520123839, E=3.830508475
    F  =AVERAGE(B15,C15,D15,E15)   <- as written in F15  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=4.963005438
[18] A="Model w/ universal 67% ceiling analysis"
[19] A="Counterfactual MAM"
    B:E  entered values: B=0.024, C=0.013, D=0.039, E=0.032  fmt 0.00%
[20] A="Counterfactual SAM"
    B:E  entered values: B=0.069, C=0.036, D=0.107, E=0.087  fmt 0.00%
[21] A="All-cause mortality"
    B:E  entered values: B=0.0229, C=0.011, D=0.0323, E=0.0295  fmt 0.00%
[22] A="MAM:ACM"
    B:E  =B19/B21   <- as written in B22  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.048034934, C=1.181818182, D=1.207430341, E=1.084745763
    F  =AVERAGE(B22,C22,D22,E22)   <- as written in F22  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=1.130507305
[23] A="SAM:ACM"
    B:E  =B20/B21   <- as written in B23  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=3.013100437, C=3.272727273, D=3.312693498, E=2.949152542
    F  =AVERAGE(B23,C23,D23,E23)   <- as written in F23  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=3.136918438
[25] A="Incidence analysis"
[26] A="Counterfactual MAM"
    B:E  entered values: B=0.021, C=0.017, D=0.048, E=0.027  fmt 0.00%
[27] A="Counterfactual SAM"
    B:E  entered values: B=0.061, C=0.047, D=0.13, E=0.073  fmt 0.00%
[28] A="All-cause mortality"
    B:E  entered values: B=0.0229, C=0.011, D=0.0323, E=0.0295  fmt 0.00%
[29] A="MAM:ACM"
    B:E  =B26/B28   <- as written in B29  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.9170305677, C=1.545454545, D=1.486068111, E=0.9152542373
    F  =AVERAGE(B29,C29,D29,E29)   <- as written in F29  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=1.215951865
[30] A="SAM:ACM"
    B:E  =B27/B28   <- as written in B30  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=2.663755459, C=4.272727273, D=4.024767802, E=2.474576271
    F  =AVERAGE(B30,C30,D30,E30)   <- as written in F30  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=3.358956701
```
