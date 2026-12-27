# Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="High volume hospital" [note] | C="Low volume hospital" [note] | D="Projected cost of expanding to 12 additional hospitals" [note]
[2] A="Fixed costs for hospital training and equipment" [note]
[3] A="Fixed cost for each hospital, in USD" [note]
    B:C  entered values: B=23113, C=23113  fmt "$"#,##0
    D  =106200/12   <- as written in D3  fmt "$"#,##0
        values: D=8850
[4] A="Deliveries per hospital per year" | C:D="-"
    B  entered values: B=11000  fmt #,###
[5] A="Percentage of deliveries that are low birth weight" | C:D="-"
    B  entered values: B=0.14  fmt 0%
[6] A="Number of low birth weight babies per hospital per year"
    B  =B4*B5   <- as written in B6  fmt #,###
        values: B=1540
    C:D  entered values: C=60, D=60
[7] A="Years that treatment and equipment will last at hospital" [note]
    B  entered values: B=3  fmt #,###
    C:D  =$B$7   <- as written in C7  fmt #,###
        values: C=3, D=3
[8] A="Cost per child treated with KMC, from fixed costs"
    B:D  =B3/(B6*B7)   <- as written in B8  fmt "$"#,##0.00
        values: B=5.002813853, C=128.4055556, D=49.16666667
[10] A="Variable costs"
[11] A="Additional per-patient cost (garments, consumables, parent education lit)"
    B  entered values: B=3.63  fmt "$"#,##0.00
    C:D  =$B$11   <- as written in C11  fmt "$"#,##0.00
        values: C=3.63, D=3.63
[13] A="Total per-patient cost of KMC"
    B:D  =B8+B11   <- as written in B13  fmt "$"#,##0.00
        values: B=8.632813853, C=132.0355556, D=52.79666667
```
