# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Malaria Consortium's cost per seasonal malaria chemoprevention (SMC) cycle administered"
[2] A="One of the inputs that GiveWell uses to estimate the overall cost-effectiveness of Malaria Consortium's seasonal malaria chemoprevention (SMC) program in the future is the average cost per SMC cycle administered in previous campaigns. To generate this estimate, we take into account (1) previous years’ spending on the program and (2) estimates of the number of children reached from program monitori…"
[3] A="Organization:" | B="Malaria Consortium"
[5] A="Summary"
[6] A="Source data from years:" | B="2018-2023"
[7] B="Overall" | C="Burkina Faso" | D="Chad" | E="Nigeria" | F="Togo"
[8] A="Cost per SMC cycle administered"
    B  ='Overall Per-year analysis'!L$25   <- as written in B8  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.53945912
    C:F  ='Per-country analysis (2018-2023'!B$23   <- as written in C8  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.682020643, D=1.873536194, E=1.403862826, F=2.092390981
[9] A="Fraction of costs covered by governments"
    B  ='Overall Per-year analysis'!L$4/'Overall Per-year analysis'!L$7   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.1021668368
    C:F  ='Per-country analysis (2018-2023'!B$7/'Per-country analysis (2018-2023'!B$8   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.1057799835, D=0.1062731753, E=0.1035448298, F=0.05852491679
[10] A="Fraction of costs covered by Malaria Consortium"
    B  ='Overall Per-year analysis'!L$5/'Overall Per-year analysis'!L$7   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.86576534
    C:F  ='Per-country analysis (2018-2023'!B$5/'Per-country analysis (2018-2023'!B$8   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.8893871404, D=0.8937268247, E=0.8715018789, F=0.4914126332
[11] A="Fraction of costs covered by other philanthropic actors"
    B  ='Overall Per-year analysis'!L$6/'Overall Per-year analysis'!L$7   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.03206782324
    C:F  ='Per-country analysis (2018-2023'!B$6/'Per-country analysis (2018-2023'!B$8   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.004832876112, D=0, E=0.02495329131, F=0.45006245
```
