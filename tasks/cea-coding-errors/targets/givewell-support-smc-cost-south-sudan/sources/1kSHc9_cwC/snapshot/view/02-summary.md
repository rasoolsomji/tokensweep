# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Malaria Consortium's cost per seasonal malaria chemoprevention (SMC) cycle administered"
[2] A="One of the inputs that GiveWell uses to estimate the overall cost-effectiveness of Malaria Consortium's seasonal malaria chemoprevention (SMC) program in the future is the average cost per SMC cycle administered in previous campaigns. To generate this estimate, we take into account (1) previous years’ spending on the program and (2) estimates of the number of children reached from program monitori…"
[3] A="Organization:" | B="Malaria Consortium"
[5] A="Summary"
[6] A="Source data from years:" | B="2018-2021"
[7] B="Overall" | C="Burkina Faso" | D="Chad" | E="Nigeria"
[8] A="Cost per SMC cycle administered"
    B  ='Per-year analysis'!J$25   <- as written in B8  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.495070478
    C:E  ='Per-country analysis (2018-2021'!B$20   <- as written in C8  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.477633716, D=1.810077187, E=1.402554365
[9] A="Fraction of costs covered by governments"
    B  ='Per-year analysis'!J$4/'Per-year analysis'!J$7   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.1014518023
    C:E  ='Per-country analysis (2018-2021'!B$7/'Per-country analysis (2018-2021'!B$8   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.1046583202, D=0.1056405304, E=0.1011485225
[10] A="Fraction of costs covered by Malaria Consortium"
    B  ='Per-year analysis'!J$5/'Per-year analysis'!J$7   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.8740829618
    C:E  ='Per-country analysis (2018-2021'!B$5/'Per-country analysis (2018-2021'!B$8   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.8872138502, D=0.8943594696, E=0.8604483863
[11] A="Fraction of costs covered by other philanthropic actors"
    B  ='Per-year analysis'!J$6/'Per-year analysis'!J$7   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.02446523594
    C:E  ='Per-country analysis (2018-2021'!B$6/'Per-country analysis (2018-2021'!B$8   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.008127829555, D=0, E=0.03840309117
```
