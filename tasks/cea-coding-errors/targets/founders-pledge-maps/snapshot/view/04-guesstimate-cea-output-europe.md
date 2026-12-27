# Guesstimate CEA Output (Europe)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Trial" [note] | B="90% CI LB" [note] | C="Mean cost-effectiveness (DALYs-equivalent per million dollars)" [note] | D="90% CI UB" [note]
[2]
    A:C  entered values: A=1, B=-30, C=190
    D  entered values: D=1600  fmt #,##0
[3]
    A:C  entered values: A=2, B=-30, C=160
    D  entered values: D=1200  fmt #,##0
[4]
    A:C  entered values: A=3, B=-23, C=180
    D  entered values: D=1400  fmt #,##0
[5]
    A:C  entered values: A=4, B=-29, C=180
    D  entered values: D=1400  fmt #,##0
[6]
    A:C  entered values: A=5, B=-26, C=190
    D  entered values: D=1500  fmt #,##0
[7]
    A:C  entered values: A=6, B=-26, C=170
    D  entered values: D=1500  fmt #,##0
[8]
    A:C  entered values: A=7, B=-22, C=180
    D  entered values: D=1700  fmt #,##0
[9]
    A:C  entered values: A=8, B=-27, C=190
    D  entered values: D=1700  fmt #,##0
[10]
    A:C  entered values: A=9, B=-27, C=180
    D  entered values: D=1400  fmt #,##0
[11]
    A:C  entered values: A=10, B=-26, C=150
    D  entered values: D=1400  fmt #,##0
[12] A="Mean"
    B:D  =average(B2:B11)   <- as written in B12  fmt 0
        values: B=-26.6, C=177, D=1480
[13] A="$/DALY-equiv" [note]
    B:D  =1/B12*1000000   <- as written in B13  fmt "$"#,##0
        values: B=-37593.98496, C=5649.717514, D=675.6756757
[14] A="SD"
    B:D  =stdev(B2:B11)   <- as written in B14  fmt 0
        values: B=2.67498702, C=13.3749351, D=154.9193338
```
