# Uganda

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Uganda" | C="Northern Region" [note]
[2] A="Malaria deaths per year, all-ages" [note]
    B:C  entered values: B=22579.69234, C=6555.505754  fmt #,##0
[3] A="Malaria deaths per year, early neonatal" [note]
    B  entered values: B=0  fmt #,##0
    C  =$B3/$B$2*C$2   <- as written in C3  fmt #,##0
        values: C=0
[4] A="Malaria deaths per year, late neonatal" [note]
    B  entered values: B=1011.268041  fmt #,##0
    C  =$B4/$B$2*C$2   <- as written in C4  fmt #,##0
        values: C=293.5989278
[5] A="Malaria deaths per year, post neonatal" [note]
    B  entered values: B=7391.615439  fmt #,##0
    C  =$B5/$B$2*C$2   <- as written in C5  fmt #,##0
        values: C=2145.989272
[6] A="Malaria deaths per year, 1 to 4 years of age" [note]
    B  entered values: B=8454.472652  fmt #,##0
    C  =$B6/$B$2*C$2   <- as written in C6  fmt #,##0
        values: C=2454.565956
[8] A="Malaria deaths per year, under 5 years of age"
    B:C  =sum(B3:B6)   <- as written in B8  fmt #,##0
        values: B=16857.35613, C=4894.154156
[9] A="Malaria deaths per year, 5 years of age and older"
    B  =B2-sum(B3:B6)   <- as written in B9  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5722.336211
    C  =$B9/$B$2*C$2   <- as written in C9  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1661.351598
[11] A="Malaria mortality rate per 100,000 people per year" [note]
    B:C  entered values: B=51.29206065, C=71.2968  fmt #,##0
[12] A="Estimated under-5 malaria mortality rate per 100,000 people per year" [note]
    B  entered values: B=228.6034267  fmt #,##0
    C  =B12*(C11/$B$11)   <- as written in C12  fmt #,##0
        values: C=317.7624877
[14] A="Malaria incidence rate, all ages, per 100,000 people per year" [note]
    B  =257.6597594*100   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=25765.97594
    C  =332.1299114*100   <- as written in C14  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=33212.99114
[15] A="Malaria incidence rate, under 5, per 100,000 people per year" [note]
    B  entered values: B=59835.017  fmt #,##0
    C  =($B15/$B14)*C14   <- as written in C15  fmt #,##0
        values: C=77128.84209
[16] A="Malaria incidence rate, 5-14, per 100,000 people per year" [note]
    B  entered values: B=25465.65  fmt #,##0
    C  =($B16/$B14)*C14   <- as written in C16  fmt #,##0
        values: C=32825.86345
```
