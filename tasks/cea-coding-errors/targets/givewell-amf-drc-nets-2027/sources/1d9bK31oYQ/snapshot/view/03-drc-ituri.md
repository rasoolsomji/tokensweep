# DRC - Ituri

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="DRC" | B="Colour key:" | C="Original/raw data"
[2] C="GiveWell calculation"
    F  entered values: F=0.0034  fmt 0.00%
[3] C="GiveWell input"
    F  entered values: F=0.31  fmt 0%
[4] C="Imputed data"
    F  entered values: F=-0.16  fmt 0%
[5] A="National 'Annual malaria mortality rate among 1-59-month-olds' from CEA" [note]
    B  =F2*(1+F3)*(1+F4)   <- as written in B5  fmt 0.00%
        values: B=0.00374136
[7] B="DRC" | C="Ituri" | D="Net-recipient areas"
[8] A="Population" [note]
    C  entered values: C=4008000  fmt #,##0
    D  =sum(C8)   <- as written in D8  fmt #,##0
        values: D=4008000
[10] A="All-ages malaria mortality rate per 100,000 people per year - GBD"
    B  ='GBD data'!H5   <- as written in B10  fmt 0.00
        values: B=69.3703538
[11] A="All-ages malaria mortality rate per 100,000 people per year - MAP"
    B  ='MAP data - National'!G2   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=67.23537314
    C  ='MAP data - Subnational'!H174   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=138.1424
[12] A="Under-5 malaria mortality rate per 100,000 people per year - GBD"
    B  ='GBD data'!H4   <- as written in B12  fmt 0.00
        values: B=353.0784241
[15] A="Ratio of GBD U5 malaria mortality to GBD all ages malaria mortality rates"
    B  =B12/B10   <- as written in B15  fmt 0.00
        values: B=5.089759599
[16] A="Ratio of MAP all ages malaria mortality to GBD all ages malaria mortality rates"
    B  =B11/B10   <- as written in B16  fmt 0.00
        values: B=0.9692234428
[18] A="Under-5 malaria mortality rate per 100,000 people per year - MAP imputed"
    B  =B11*B15   <- as written in B18  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=342.2118858
    C  =$B$18/$B$11*C11   <- as written in C18  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=703.1116064
    D  =AVERAGE.WEIGHTED(C18,C8)   <- Google-only formula recovered from the export wrapper, as in D18; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=703.1116064
[19] A="Under-5 mortality rate, deaths per 1,000 live births - UN IGME"
    B  ='UN IGME data'!B32   <- as written in B19
        values: B=78.15
[21] A="Adjustment factor: Under-5 malaria mortality rate"
    B  =D18/B18   <- as written in B21  fmt 0.000
        values: B=2.054608959
[22] A="Adjustment factor: Under-5 all-cause death rate"
[24] A="Weight on U5 malaria mortality adjustment"
    B  entered values: B=1
[25] A="Weight on U5 ACM adjustment"
    B  entered values: B=0
[27] A="Overall adjustment to national malaria mortality rate among 1-59 month olds for subnational targetting"
    B  =B21*B24+B22*B25   <- as written in B27  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=2.054608959
    C  =B27-1   <- as written in C27  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=1.054608959
[28] A="Adjustment to national malaria mortality rate among 1-59 month olds for subnational targetting - With 50% haircut"
    B  =((B27-1)*0.5)+1   <- as written in B28  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=1.527304479
    C  =B28-1   <- as written in C28  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.5273044794
[29] A="Malaria mortality rate among 1-59 month olds - Adjusted for subnational targetting"
    B  =B28*B5   <- as written in B29  fmt 0.00%
        values: B=0.005714195887
[31] A="Overall adjustment to national malaria mortality rate among 1-59 month olds for subnational targetting"
    B  =B24*B21   <- as written in B31  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=2.054608959
    C  =B31-1   <- as written in C31  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=1.054608959
[32] A="Adjustment to national malaria mortality rate among 1-59 month olds for subnational targetting - With 75% haircut" | D="As of Nov 26 we are using this value in the CEA"
    B  =((B31-1)*0.25)+1   <- as written in B32  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=1.26365224
    C  =B32-1   <- as written in C32  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.2636522397
[33] A="Malaria mortality rate among 1-59 month olds - Adjusted for subnational targetting"
    B  =B32*B5   <- as written in B33  fmt 0.00%
        values: B=0.004727777944
```
