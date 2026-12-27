# Total discount calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Limitation" | B="Discount AG" | C="Discount SH" | D="Median discount" | E="Total discount AG" | F="Total discount SH" | G="Median"
[2] A="Not peer reviewed, not yet published in a journal"
    B:C  ='Discounting Bayesian update'!B2   <- as written in B2  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.1, C=0.1
    D  =median(B2:C2)   <- as written in D2  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=0.1
[3] A="Risk of bias due to co-author being co-founder of AfH"
    B:C  ='Discounting Bayesian update'!B3   <- as written in B3  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.04, C=0.05
    D  =median(B3:C3)   <- as written in D3  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: D=0.045
    E:G  =B2+B3-B2*B3   <- as written in E3  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: E=0.136, F=0.145, G=0.1405
[4] A="Course likely run to a higher standard in the study"
    B:C  ='Discounting Bayesian update'!B4   <- as written in B4  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.04, C=0.05
    D  =median(B4:C4)   <- as written in D4  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: D=0.045
    E:G  =E3+B4-E3*B4   <- as written in E4  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: E=0.17056, F=0.18775, G=0.1791775
[5] A="Course is different to the average course because of lower attrition"
    B:C  ='Discounting Bayesian update'!B5   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.01, C=0.01
    D  =median(B5:C5)   <- as written in D5  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: D=0.01
    E:G  =E4+B5-E4*B5   <- as written in E5  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: E=0.1788544, F=0.1958725, G=0.187385725
[6] A="Close to zero effect on all biological markers"
    B:C  ='Discounting Bayesian update'!B6   <- as written in B6  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.03, C=0.05
    D  =median(B6:C6)   <- as written in D6  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: D=0.04
    E:G  =E5+B6-E5*B6   <- as written in E6  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: E=0.203488768, F=0.236078875, G=0.219890296
[7] A="Participants knew whether they were in the treatment or control group"
    B:C  ='Discounting Bayesian update'!B7   <- as written in B7  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.04, C=0.05
    D  =median(B7:C7)   <- as written in D7  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: D=0.045
    E:G  =E6+B7-E6*B7   <- as written in E7  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: E=0.2353492173, F=0.2742749313, G=0.2549952327
[8] A="Risk of replication failure"
    B:C  ='Discounting Bayesian update'!B8   <- as written in B8  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.12, C=0.07
    D  =median(B8:C8)   <- as written in D8  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: D=0.095
    E:G  =E7+B8-E7*B8   <- as written in E8  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: E=0.3271073112, F=0.3250756861, G=0.3257706856
```
