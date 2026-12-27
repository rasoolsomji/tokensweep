# Egypt

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Charity – Discounted costs"
    B  ='Seat belts - Improved law'!B39+'Child restraints - New law'!B42+'Speed limit-Improved law (witho'!B42+'Drink driving - Improved law'!B41   <- as written in B1  fmt [$$]#,##0.00
        values: B=3724845.77
[2] A="Government – discounted costs"
    B  ='Seat belts - Improved law'!B40+'Child restraints - New law'!B43+'Speed limit-Improved law (witho'!B43+'Drink driving - Improved law'!B42   <- as written in B2  fmt [$$]#,##0.00
        values: B=34614733.29
[3] A="Total (charity and gov) – Discounted costs"
    B  ='Seat belts - Improved law'!B41+'Child restraints - New law'!B44+'Speed limit-Improved law (witho'!B44+'Drink driving - Improved law'!B43   <- as written in B3  fmt [$$]#,##0.00
        values: B=38339579.06
[5] A="Discounted health benefit (DALYS)"
    B  ='Seat belts - Improved law'!B43+'Child restraints - New law'!B46+'Speed limit-Improved law (witho'!B46+'Drink driving - Improved law'!B45   <- as written in B5  fmt #,##0
        values: B=649757.4695
[6] A="Discounted health benefit"
    B  ='Seat belts - Improved law'!B44+'Child restraints - New law'!B47+'Speed limit-Improved law (witho'!B47+'Drink driving - Improved law'!B46   <- as written in B6  fmt [$$]#,##0.00
        values: B=1.476659194e+10
[7] A="Discounted income benefit"
    B  ='Seat belts - Improved law'!B45+'Child restraints - New law'!B48+'Speed limit-Improved law (witho'!B48+'Drink driving - Improved law'!B47   <- as written in B7  fmt [$$]#,##0.00
        values: B=5050932649
[8] A="Total discounted benefit"
    B  ='Seat belts - Improved law'!B46+'Child restraints - New law'!B49+'Speed limit-Improved law (witho'!B49+'Drink driving - Improved law'!B48   <- as written in B8  fmt [$$]#,##0.00
        values: B=1.981752459e+10
[10] A="Total discounted benefits minus government costs"
    B  ='Seat belts - Improved law'!B48+'Child restraints - New law'!B51+'Speed limit-Improved law (witho'!B51+'Drink driving - Improved law'!B50   <- as written in B10  fmt [$$]#,##0.00
        values: B=1.978290986e+10
[11] A="Total discounted benefits minus government and charity costs"
    B  ='Seat belts - Improved law'!B49+'Child restraints - New law'!B52+'Speed limit-Improved law (witho'!B52+'Drink driving - Improved law'!B51   <- as written in B11  fmt [$$]#,##0.00
        values: B=1.977918501e+10
[13] A="Total DALYs averted (if campaign is successful)"
    B  ='Seat belts - Improved law'!B51+'Child restraints - New law'!B54+'Speed limit-Improved law (witho'!B54+'Drink driving - Improved law'!B53   <- as written in B13  fmt #,##0
        values: B=1431595.27
[14] A="Total DALYs averted (expected)"
    B  ='Seat belts - Improved law'!B52+'Child restraints - New law'!B55+'Speed limit-Improved law (witho'!B55+'Drink driving - Improved law'!B54   <- as written in B14  fmt #,##0
        values: B=649757.4695
[16] A="+ economic benefits of" | C="or equivalent to" | E="DALYs"
    B  ='Seat belts - Improved law'!B54+'Child restraints - New law'!B57+'Speed limit-Improved law (witho'!B57+'Drink driving - Improved law'!B56   <- as written in B16  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=5050932649
    D  =B7/B6*B14   <- as written in D16  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=222250.417
[18] A="Charity cost per life DALY averted (expected)"
    B  =B1/B5   <- as written in B18  fmt [$$]#,##0
        values: B=5.73267095
[19] A="Charity + gov cost per life DALY averted (expected)"
    B  =B3/B5   <- as written in B19  fmt [$$]#,##0
        values: B=59.00598432
[21] A="Charity – benefit-cost ratio"
    B  =B10/B1   <- as written in B21  fmt #,##0.00
        values: B=5311.068183
[22] A="Total (charity and gov) – benefit-cost ratio"
    B  =B8/B3   <- as written in B22  fmt #,##0.00
        values: B=516.8946837
```
