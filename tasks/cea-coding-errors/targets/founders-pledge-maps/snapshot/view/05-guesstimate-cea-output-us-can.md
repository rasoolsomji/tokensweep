# Guesstimate CEA Output (US, Can

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Trial" [note] | B="90% CI LB" [note] | C="Mean cost-effectiveness (DALYs-equivalent per million dollars)" [note] | D="90% CI UB" [note]
[2]
    A:C  entered values: A=1, B=-0.049, C=670
    D  entered values: D=5400  fmt #,##0
[3]
    A:C  entered values: A=2, B=-2.3, C=750
    D  entered values: D=7100  fmt #,##0
[4]
    A:C  entered values: A=3, B=-2, C=680
    D  entered values: D=6000  fmt #,##0
[5]
    A:C  entered values: A=4, B=3.3, C=690
    D  entered values: D=5600  fmt #,##0
[6]
    A:C  entered values: A=5, B=-7, C=690
    D  entered values: D=5200  fmt #,##0
[7]
    A:C  entered values: A=6, B=-3.3, C=630
    D  entered values: D=4900  fmt #,##0
[8]
    A:C  entered values: A=7, B=-0.61, C=650
    D  entered values: D=5700  fmt #,##0
[9]
    A:C  entered values: A=8, B=-9.1, C=690
    D  entered values: D=4800  fmt #,##0
[10]
    A:C  entered values: A=9, B=-12, C=650
    D  entered values: D=4400  fmt #,##0
[11]
    A:C  entered values: A=10, B=-3.6, C=690
    D  entered values: D=5400  fmt #,##0
[12] A="Mean"
    B:D  =average(B2:B11)   <- as written in B12  fmt 0
        values: B=-3.6659, C=679, D=5450
[13] A="$/DALY-equiv" [note]
    B:D  =1/B12*1000000   <- as written in B13  fmt "$"#,##0
        values: B=-272784.3094, C=1472.75405, D=183.4862385
[14] A="SD"
    B:D  =stdev(B2:B11)   <- as written in B14  fmt 0
        values: B=4.543937022, C=32.81259921, D=745.7285774
```
