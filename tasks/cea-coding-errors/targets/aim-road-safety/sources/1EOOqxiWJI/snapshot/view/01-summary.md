# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Charity – Discounted costs"
    B  ='Speed limit-Improved law (witho'!B42+'Child restraints - Improved law'!B44   <- as written in B1  fmt [$$]#,##0.00
        values: B=1775370.564
[2] A="Government – discounted costs"
    B  ='Speed limit-Improved law (witho'!B43+'Child restraints - Improved law'!B45   <- as written in B2  fmt [$$]#,##0.00
        values: B=23951236.05
[3] A="Total (charity and gov) – Discounted costs"
    B  ='Speed limit-Improved law (witho'!B44+'Child restraints - Improved law'!B46   <- as written in B3  fmt [$$]#,##0.00
        values: B=25726606.61
[5] A="Discounted health benefit (DALYS)"
    B  ='Speed limit-Improved law (witho'!B46+'Child restraints - Improved law'!B48   <- as written in B5  fmt #,##0.00
        values: B=324119.8203
[6] A="Discounted health benefit"
    B  ='Speed limit-Improved law (witho'!B47+'Child restraints - Improved law'!B49   <- as written in B6  fmt [$$]#,##0.00
        values: B=7298805457
[7] A="Discounted income benefit"
    B  ='Speed limit-Improved law (witho'!B48+'Child restraints - Improved law'!B50   <- as written in B7  fmt [$$]#,##0.00
        values: B=3368984352
[8] A="Total discounted benefit"
    B  ='Speed limit-Improved law (witho'!B49+'Child restraints - Improved law'!B51   <- as written in B8  fmt [$$]#,##0.00
        values: B=1.066778981e+10
[10] A="Total discounted benefits minus government costs"
    B  ='Speed limit-Improved law (witho'!B51+'Child restraints - Improved law'!B53   <- as written in B10  fmt [$$]#,##0.00
        values: B=1.064383857e+10
[11] A="Total discounted benefits minus government and charity costs"
    B  ='Speed limit-Improved law (witho'!B52+'Child restraints - Improved law'!B54   <- as written in B11  fmt [$$]#,##0.00
        values: B=1.06420632e+10
[13] A="Total DALYs averted (if campaign is successful)"
    B  ='Speed limit-Improved law (witho'!B54+'Child restraints - Improved law'!B56   <- as written in B13  fmt #,##0
        values: B=681853.1222
[14] A="Total DALYs averted (expected)"
    B  ='Speed limit-Improved law (witho'!B55+'Child restraints - Improved law'!B57   <- as written in B14  fmt #,##0
        values: B=324119.8203
[16] A="+ economic benefits of" | C="or equivalent to" | E="DALYs"
    B  =B7   <- as written in B16  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=3368984352
    D  =B7/B6*B14   <- as written in D16  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=149607.3035
[18] A="Charity cost per life DALY averted (expected)"
    B  =B1/B5   <- as written in B18  fmt [$$]#,##0
        values: B=5.477513106
[19] A="Charity + gov cost per life DALY averted (expected)"
    B  =B3/B5   <- as written in B19  fmt [$$]#,##0
        values: B=79.37375316
[21] A="Charity – benefit-cost ratio"
    B  =B10/B1   <- as written in B21  fmt #,##0.00
        values: B=5995.27715
[22] A="Total (charity and gov) – benefit-cost ratio"
    B  =B8/B3   <- as written in B22  fmt #,##0.00
        values: B=414.65981
```
