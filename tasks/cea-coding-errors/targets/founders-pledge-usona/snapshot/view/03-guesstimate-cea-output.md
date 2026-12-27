# Guesstimate CEA Output

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Trial" [note] | B="90% CI LB" [note] | C="Mean cost-effectiveness (DALYs-equivalent per million dollars)" [note] | D="90% CI UB" [note]
[2]
    A:C  entered values: A=1, B=-12, C=680
    D  entered values: D=4400  fmt #,##0
[3]
    A:C  entered values: A=2, B=-11, C=680
    D  entered values: D=4800  fmt #,##0
[4]
    A:C  entered values: A=3, B=-7.5, C=660
    D  entered values: D=4700  fmt #,##0
[5]
    A:C  entered values: A=4, B=-5.7, C=700
    D  entered values: D=4500  fmt #,##0
[6]
    A:C  entered values: A=5, B=-13, C=630
    D  entered values: D=4100  fmt #,##0
[7]
    A:C  entered values: A=6, B=-8.7, C=670
    D  entered values: D=4800  fmt #,##0
[8]
    A:C  entered values: A=7, B=-7, C=640
    D  entered values: D=4600  fmt #,##0
[9]
    A:C  entered values: A=8, B=-13, C=680
    D  entered values: D=5100  fmt #,##0
[10]
    A:C  entered values: A=9, B=-8.3, C=690
    D  entered values: D=4200  fmt #,##0
[11]
    A:C  entered values: A=10, B=-5.7, C=650
    D  entered values: D=4200  fmt #,##0
[12] A="Mean"
    B:D  =average(B2:B11)   <- as written in B12  fmt 0
        values: B=-9.19, C=668, D=4540
[13] A="$/DALY-equiv" [note]
    B:D  =1/B12*1000000   <- as written in B13  fmt "$"#,##0
        values: B=-108813.9282, C=1497.005988, D=220.2643172
[14] A="SD"
    B:D  =stdev(B2:B11)   <- as written in B14  fmt 0
        values: B=2.852854321, C=22.50925735, D=320.4163958
```
