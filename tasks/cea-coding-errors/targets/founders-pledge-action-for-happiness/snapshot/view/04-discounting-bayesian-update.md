# Discounting Bayesian update

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Limitation" | B="Discount AG" | C="Discount SH" | D="Median discount"
[2] A="Not peer reviewed, not yet published in a journal"
    B:C  entered values: B=0.1, C=0.1  fmt #,##0.00
    D  =median(B2:C2)   <- as written in D2  fmt #,##0.00
        values: D=0.1
[3] A="Risk of bias due to co-author being co-founder of AfH"
    B:C  entered values: B=0.04, C=0.05  fmt #,##0.00
    D  =median(B3:C3)   <- as written in D3  fmt #,##0.00
        values: D=0.045
[4] A="Course likely run to a higher standard in the study"
    B:C  entered values: B=0.04, C=0.05  fmt #,##0.00
    D  =median(B4:C4)   <- as written in D4  fmt #,##0.00
        values: D=0.045
[5] A="Course is different to the average course because of lower attrition"
    B:C  entered values: B=0.01, C=0.01  fmt #,##0.00
    D  =median(B5:C5)   <- as written in D5  fmt #,##0.00
        values: D=0.01
[6] A="Close to zero effect on all biological markers"
    B:C  entered values: B=0.03, C=0.05  fmt #,##0.00
    D  =median(B6:C6)   <- as written in D6  fmt #,##0.00
        values: D=0.04
[7] A="Participants knew they were part of a study"
    B:C  entered values: B=0.04, C=0.05  fmt #,##0.00
    D  =median(B7:C7)   <- as written in D7  fmt #,##0.00
        values: D=0.045
[8] A="Risk of replication failure"
    B:C  entered values: B=0.12, C=0.07  fmt #,##0.00
    D  =median(B8:C8)   <- as written in D8  fmt #,##0.00
        values: D=0.095
[9] A="Total discount"
    B:C  ='Total discount calculations'!E8   <- as written in B9  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.3271073112, C=0.3250756861
    D  =median(B9:C9)   <- as written in D9  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=0.3260914986
[11] A="Metric" | B="Mean of Bayesian prior of effect size" | C="Mean of Bayesian posterior of effect size" | D="Discounted effect size"
[12] A="Depression (PHQ-9)"
    B  ='Hyperparameters of prior'!F2   <- as written in B12  (pattern 1 of 3 in this row)  fmt #,##0.000
        values: B=-0.09170352564
    C  ='Bayesian update'!F2   <- as written in C12  (pattern 2 of 3 in this row)  fmt #,##0.000
        values: C=-0.2161987181
    D  =B12*$D$9+C12*(1-$D$9)   <- as written in D12  (pattern 3 of 3 in this row)  fmt #,##0.000
        values: D=-0.1756018942
[13] A="Happiness"
    B  ='Hyperparameters of prior'!F10   <- as written in B13  (pattern 1 of 3 in this row)  fmt #,##0.000
        values: B=0.09960737179
    C  ='Bayesian update'!F3   <- as written in C13  (pattern 2 of 3 in this row)  fmt #,##0.000
        values: C=0.2094961903
    D  =B13*$D$9+C13*(1-$D$9)   <- as written in D13  (pattern 3 of 3 in this row)  fmt #,##0.000
        values: D=0.1736623808
[14] A="Life satisfaction"
    B  ='Hyperparameters of prior'!F18   <- as written in B14  (pattern 1 of 3 in this row)  fmt #,##0.000
        values: B=0.09170352564
    C  ='Bayesian update'!F4   <- as written in C14  (pattern 2 of 3 in this row)  fmt #,##0.000
        values: C=0.2319596722
    D  =B14*$D$9+C14*(1-$D$9)   <- as written in D14  (pattern 3 of 3 in this row)  fmt #,##0.000
        values: D=0.1862233352
```
