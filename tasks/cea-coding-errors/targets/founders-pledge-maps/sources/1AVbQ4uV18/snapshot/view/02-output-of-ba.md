# Output of BA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Metric" | B="Standard deviation" [note] | C="Prior effect size" | D="Point difference" | E="Discounted effect size" [note] | F="Point difference" | G="Study effect size" [note] | H="Point difference"
[2] A="Depression (PHQ-9)"
    B  entered values: B=4.409477584  fmt #,##0.00
    C  ='Hyperparameters of prior'!F2   <- as written in C2  (pattern 1 of 5 in this row)  fmt #,##0.000
        values: C=-0.09170352564
    D  =B2*C2   <- as written in D2  (pattern 2 of 5 in this row)  fmt #,##0.000
        values: D=-0.4043646407
    E  ='Discounting Bayesian update'!D12   <- as written in E2  (pattern 3 of 5 in this row)  fmt #,##0.000
        values: E=-0.1756018942
    F  =E2*B2   <- as written in F2  (pattern 4 of 5 in this row)  fmt #,##0.000
        values: F=-0.7743126164
    G  entered values: G=-0.497  fmt #,##0.000
    H  =B2*G2   <- as written in H2  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: H=-2.191510359
[3] A="Happiness"
    B  entered values: B=1.863951212  fmt #,##0.00
    C  ='Hyperparameters of prior'!F10   <- as written in C3  (pattern 1 of 5 in this row)  fmt #,##0.000
        values: C=0.09960737179
    D  =B3*C3   <- as written in D3  (pattern 2 of 5 in this row)  fmt #,##0.000
        values: D=0.1856632814
    E  ='Discounting Bayesian update'!D13   <- as written in E3  (pattern 3 of 5 in this row)  fmt #,##0.000
        values: E=0.1736623808
    F  =E3*B3   <- as written in F3  (pattern 4 of 5 in this row)  fmt #,##0.000
        values: F=0.3236982051
    G  entered values: G=0.596  fmt #,##0.000
    H  =B3*G3   <- as written in H3  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: H=1.110914922
[4] A="LS"
    B  entered values: B=1.652047443  fmt #,##0.00
    C  ='Hyperparameters of prior'!F18   <- as written in C4  (pattern 1 of 5 in this row)  fmt #,##0.000
        values: C=0.09170352564
    D  =B4*C4   <- as written in D4  (pattern 2 of 5 in this row)  fmt #,##0.000
        values: D=0.151498575
    E  ='Discounting Bayesian update'!D14   <- as written in E4  (pattern 3 of 5 in this row)  fmt #,##0.000
        values: E=0.1862233352
    F  =E4*B4   <- as written in F4  (pattern 4 of 5 in this row)  fmt #,##0.000
        values: F=0.3076497847
    G  entered values: G=0.633  fmt #,##0.000
    H  =B4*G4   <- as written in H4  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: H=1.045746031
```
