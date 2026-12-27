# Zambia

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Zambia" | B="Colour key:" | C="Original/raw data"
[2] C="GiveWell calculation"
[3] C="GiveWell input"
[4] C="Imputed data"
[5] A="National 'Annual malaria mortality rate among 1-59-month-olds' from CEA" [note]
    B  entered values: B=0.001  fmt 0.00%
[7] B="Zambia" | C="Eastern" | D="Central" | E="Net-recipient areas"
[8] A="Population" [note]
    B:D  entered values: B=23423903, C=3081901, D=3215691  fmt #,##0
    E  =sum(C8:D8)   <- as written in E8  fmt #,##0
        values: E=6297592
[10] A="All-ages malaria mortality rate per 100,000 people per year - GBD"
    B  ='GBD data'!H9   <- as written in B10  fmt 0.00
        values: B=33.54222506
[11] A="All-ages malaria mortality rate per 100,000 people per year - MAP"
    B  ='MAP data - National'!G4   <- as written in B11  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=34.20216248
    C  ='MAP data - Subnational'!H306   <- as written in C11  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=27.4338
    D  ='MAP data - Subnational'!H304   <- as written in D11  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=29.0854
[12] A="Under-5 malaria mortality rate per 100,000 people per year - GBD"
    B  ='GBD data'!H8   <- as written in B12  fmt 0.00
        values: B=110.5861313
[15] A="Ratio of GBD U5 malaria mortality to GBD all ages malaria mortality rates"
    B  =B12/B10   <- as written in B15  fmt 0.00
        values: B=3.296922941
[16] A="Ratio of MAP all ages malaria mortality to GBD all ages malaria mortality rates"
    B  =B11/B10   <- as written in B16  fmt 0.00
        values: B=1.019674825
[18] A="Under-5 malaria mortality rate per 100,000 people per year - MAP imputed"
    B  =B11*B15   <- as written in B18  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=112.7618941
    C:D  =$B$18/$B$11*C11   <- as written in C18  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=90.44712457, D=95.8923225
    E  =AVERAGE.WEIGHTED(C18:D18,C8:D8)   <- Google-only formula recovered from the export wrapper, as in E18; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=93.22756414
[19] A="Under-5 mortality rate, deaths per 1,000 live births - UN IGME"
    B  ='UN IGME data'!B23   <- as written in B19  (pattern 1 of 4 in this row)
        values: B=57.16
    C  ='UN IGME data'!B24   <- as written in C19  (pattern 2 of 4 in this row)
        values: C=59.59
    D  ='UN IGME data'!B25   <- as written in D19  (pattern 3 of 4 in this row)
        values: D=45.31
    E  =AVERAGE.WEIGHTED(C19:D19,C8:D8)   <- Google-only formula recovered from the export wrapper, as in E19; the stored result is all the export keeps  (pattern 4 of 4 in this row)
        values: E=52.29831336
[21] A="Adjustment factor: Under-5 malaria mortality rate"
    B  =E18/B18   <- as written in B21  fmt 0.000
        values: B=0.8267647939
[22] A="Adjustment factor: Under-5 all-cause death rate"
    B  =E19/B19   <- as written in B22  fmt 0.000
        values: B=0.9149459999
[24] A="Weight on U5 malaria mortality adjustment"
    B  entered values: B=0.75
[25] A="Weight on U5 ACM adjustment"
    B  entered values: B=0.25
[27] A="Overall adjustment to national malaria mortality rate among 1-59 month olds for subnational targetting"
    B  =B21*B24+B22*B25   <- as written in B27  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.8488100954
    C  =B27-1   <- as written in C27  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.1511899046
[28] A="Adjustment to national malaria mortality rate among 1-59 month olds for subnational targetting - With 50% haircut"
    B  =((B27-1)*0.5)+1   <- as written in B28  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.9244050477
    C  =B28-1   <- as written in C28  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.07559495231
[29] A="Malaria mortality rate among 1-59 month olds - Adjusted for subnational targetting"
    B  =B28*B5   <- as written in B29  fmt 0.000%
        values: B=0.0009244050477
```
