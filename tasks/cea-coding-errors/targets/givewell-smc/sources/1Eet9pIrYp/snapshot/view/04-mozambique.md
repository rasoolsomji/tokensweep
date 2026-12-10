# Mozambique

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Mozambique" | C="Nampula"
[2] A="Malaria deaths per year, all-ages" [note]
    B:C  entered values: B=27422.79, C=9444.324858  fmt #,##0
[3] A="Malaria deaths per year, early neonatal" [note]
    B  entered values: B=0  fmt #,##0
    C  =$B3/$B$2*C$2   <- as written in C3  fmt #,##0
        values: C=0
[4] A="Malaria deaths per year, late neonatal" [note]
    B  entered values: B=474.77  fmt #,##0
    C  =$B4/$B$2*C$2   <- as written in C4  fmt #,##0
        values: C=163.5093334
[5] A="Malaria deaths per year, post neonatal" [note]
    B  =5530.4-sum(B3:B4)   <- as written in B5  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5055.63
    C  =$B5/$B$2*C$2   <- as written in C5  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1741.143483
[6] A="Malaria deaths per year, 1 to 4 years of age" [note]
    B  =10818.09-5530.4   <- as written in B6  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5287.69
    C  =$B6/$B$2*C$2   <- as written in C6  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1821.064236
[8] A="Malaria deaths per year, under 5 years of age"
    B:C  =sum(B3:B6)   <- as written in B8  fmt #,##0
        values: B=10818.09, C=3725.717052
[9] A="Malaria deaths per year, 5 years of age and older"
    B  =B2-sum(B3:B6)   <- as written in B9  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=16604.7
    C  =$B9/$B$2*C$2   <- as written in C9  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5718.607806
[11] A="Malaria mortality rate per 100,000 people per year" [note]
    B:C  entered values: B=89.18712944, C=154.4187  fmt #,##0
[12] A="Estimated under-5 malaria mortality rate per 100,000 people per year" [note]
    B  entered values: B=208.87  fmt 0
    C  =B12*(C11/$B$11)   <- as written in C12  fmt #,##0
        values: C=361.6377618
[14] A="Malaria incidence rate, all ages, per 100,000 people per year" [note]
    B  =312.4786678*100   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=31247.86678
    C  =316.8909019*100   <- as written in C14  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=31689.09019
[15] A="Malaria incidence rate, under 5, per 100,000 people per year" [note]
    B  entered values: B=83207.62  fmt #,##0
    C  =($B15/$B14)*C14   <- as written in C15  fmt #,##0
        values: C=84382.521
[16] A="Malaria incidence rate, 5-14, per 100,000 people per year" [note]
    B  entered values: B=34974.137  fmt #,##0
    C  =($B16/$B14)*C14   <- as written in C16  fmt #,##0
        values: C=35467.97577
```
