# Bayesian update

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Metric" | B="Study result" | C="likelihood SD" | D="prior mean" | E="prior SD" | F="posterior mean" | G="posterior SD" | H="posterior predictive mean" | I="posterior predictive SD"
[2] A="Depression"
    B:C  entered values: B=-0.497, C=0.135  fmt #,##0.000
    D  ='Hyperparameters of prior'!F2   <- as written in D2  (pattern 1 of 6 in this row)  fmt #,##0.000
        values: D=-0.09170352564
    E  ='Hyperparameters of prior'!F6   <- as written in E2  (pattern 2 of 6 in this row)  fmt #,##0.000
        values: E=0.08988982108
    F  =1/(1/E2^2+1/C2^2)*(D2/E2^2+B2/C2^2)   <- as written in F2  (pattern 3 of 6 in this row)  fmt #,##0.000
        values: F=-0.2161987181
    G  =sqrt((1/E2^2+1/C2^2)^-1)   <- as written in G2  (pattern 4 of 6 in this row)  fmt #,##0.000
        values: G=0.07482102373
    H  =F2   <- as written in H2  (pattern 5 of 6 in this row)  fmt #,##0.000
        values: H=-0.2161987181
    I  =sqrt(G2^2+C2^2)   <- as written in I2  (pattern 6 of 6 in this row)  fmt #,##0.000
        values: I=0.1543476128
[3] A="Happiness"
    B:C  entered values: B=0.596, C=0.173  fmt #,##0.000
    D  ='Hyperparameters of prior'!F10   <- as written in D3  (pattern 1 of 6 in this row)  fmt #,##0.000
        values: D=0.09960737179
    E  ='Hyperparameters of prior'!F14   <- as written in E3  (pattern 2 of 6 in this row)  fmt #,##0.000
        values: E=0.09224566488
    F  =1/(1/E3^2+1/C3^2)*(D3/E3^2+B3/C3^2)   <- as written in F3  (pattern 3 of 6 in this row)  fmt #,##0.000
        values: F=0.2094961903
    G  =sqrt((1/E3^2+1/C3^2)^-1)   <- as written in G3  (pattern 4 of 6 in this row)  fmt #,##0.000
        values: G=0.08139733638
    H  =F3   <- as written in H3  (pattern 5 of 6 in this row)  fmt #,##0.000
        values: H=0.2094961903
    I  =sqrt(G3^2+C3^2)   <- as written in I3  (pattern 6 of 6 in this row)  fmt #,##0.000
        values: I=0.1911923805
[4] A="LS"
    B:C  entered values: B=0.633, C=0.152  fmt #,##0.000
    D  ='Hyperparameters of prior'!F18   <- as written in D4  (pattern 1 of 6 in this row)  fmt #,##0.000
        values: D=0.09170352564
    E  ='Hyperparameters of prior'!F22   <- as written in E4  (pattern 2 of 6 in this row)  fmt #,##0.000
        values: E=0.08988982108
    F  =1/(1/E4^2+1/C4^2)*(D4/E4^2+B4/C4^2)   <- as written in F4  (pattern 3 of 6 in this row)  fmt #,##0.000
        values: F=0.2319596722
    G  =sqrt((1/E4^2+1/C4^2)^-1)   <- as written in G4  (pattern 4 of 6 in this row)  fmt #,##0.000
        values: G=0.07737255531
    H  =F4   <- as written in H4  (pattern 5 of 6 in this row)  fmt #,##0.000
        values: H=0.2319596722
    I  =sqrt(G4^2+C4^2)   <- as written in I4  (pattern 6 of 6 in this row)  fmt #,##0.000
        values: I=0.1705594099
```
