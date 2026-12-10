# South Sudan

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="South Sudan" | C="Northern Bahr El Ghazal"
[2] A="Malaria deaths per year, all-ages" [note]
    B:C  entered values: B=7478.699472, C=135.106  fmt #,##0
[3] A="Malaria deaths per year, early neonatal" [note]
    B  entered values: B=0  fmt #,##0
    C  =$B3/$B$2*C$2   <- as written in C3  fmt #,##0
        values: C=0
[4] A="Malaria deaths per year, late neonatal" [note]
    B  entered values: B=405.5155607  fmt #,##0
    C  =$B4/$B$2*C$2   <- as written in C4  fmt #,##0
        values: C=7.325817216
[5] A="Malaria deaths per year, post neonatal" [note]
    B  entered values: B=2660.013524  fmt #,##0
    C  =$B5/$B$2*C$2   <- as written in C5  fmt #,##0
        values: C=48.05431594
[6] A="Malaria deaths per year, 1 to 4 years of age" [note]
    B  entered values: B=2438.02632  fmt #,##0
    C  =$B6/$B$2*C$2   <- as written in C6  fmt #,##0
        values: C=44.04401932
[8] A="Malaria deaths per year, under 5 years of age"
    B:C  =sum(B3:B6)   <- as written in B8  fmt #,##0
        values: B=5503.555405, C=99.42415247
[9] A="Malaria deaths per year, 5 years of age and older"
    B:C  =B2-sum(B3:B6)   <- as written in B9  fmt #,##0
        values: B=1975.144067, C=35.68184753
[11] A="Malaria mortality rate per 100,000 people per year" [note]
    B:C  entered values: B=77.31901955, C=35.1173  fmt #,##0
[12] A="Estimated under-5 malaria mortality rate per 100,000 people per year" [note]
    B  entered values: B=352.2649799  fmt #,##0
    C  =$B12*(C11/$B$11)   <- as written in C12  fmt #,##0
        values: C=159.9942039
[14] A="Malaria incidence rate, all ages, per 100,000 people per year" [note]
    B  =26572.1   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=26572.1
    C  =176.4105*100   <- as written in C14  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=17641.05
[15] A="Malaria incidence rate, under 5, per 100,000 people per year" [note]
    B  entered values: B=70024.86  fmt #,##0
    C  =($B15/$B14)*C14   <- as written in C15  fmt #,##0
        values: C=46489.06396
[16] A="Malaria incidence rate, 5-14, per 100,000 people per year" [note]
    B  entered values: B=29369.73  fmt #,##0
    C  =($B16/$B14)*C14   <- as written in C16  fmt #,##0
        values: C=19498.37895
[19] A="Sense-checks"
[20] A="Population"
[21] A="Implied total population"
    B:C  =B2/(B11/100000)   <- as written in B21  fmt #,##0
        values: B=9672522.382, C=384727.7553
[22] A="Implied under-5 population"
    B:C  =B8/(B12/100000)   <- as written in B22  fmt #,##0
        values: B=1562333.959, C=62142.34645
[23] A="2017 population projection, South Sudan National Bureau of Statistics" [note]
    B:C  entered values: B=11868209, C=1023383  fmt #,##0
[24] A="Difference"
    B:C  =B21/B23-1   <- as written in B24  fmt 0.00%
        values: B=-0.1850057256, C=-0.6240627846
[26] A="Malaria prevalence" | D="Difference"
[27] A="Malaria prevalence under 5, IHME and MAP (2021)" [note]
    B  =23467.134/100000   <- as written in B27  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.23467134
    C  entered values: C=0.13116891  fmt 0%
    D  =C27/B27-1   <- as written in D27  (pattern 2 of 2 in this row)  fmt 0%
        values: D=-0.441052708
[28] A="Malaria prevalence under 5 according to RDTs, MIS 2017" [note]
    B:C  entered values: B=0.32, C=0.531  fmt 0%
    D  =C28/B28-1   <- as written in D28  fmt "+"0%;"-"0%;
        values: D=0.659375
[29] A="Difference"
    B:C  =B27/B28-1   <- as written in B29  fmt 0%
        values: B=-0.2666520625, C=-0.7529775706
[30] A="Malaria prevalence under 5 according to microscopy, MIS 2017" [note]
    B:C  entered values: B=0.207, C=0.325  fmt 0%
    D  =C30/B30-1   <- as written in D30  fmt "+"0%;"-"0%;
        values: D=0.5700483092
[31] A="Difference"
    B:C  =B27/B30-1   <- as written in B31  fmt "+"0%;"-"0%;
        values: B=0.133677971, C=-0.5964033538
[33] A="Care-seeking" | D="Difference"
[34] A="Of children under age 5 with fever, percentage for whom advice or treatment was sought, MIS 2017" [note]
    B:C  entered values: B=0.784, C=0.688  fmt 0.00%
    D  =C34/B34-1   <- as written in D34  fmt 0%
        values: D=-0.1224489796
[35] A="Of children under age 5 with fever, percentage for whom advice or treatment was sought the same or next day, MIS 2017" [note]
    B:C  entered values: B=0.239, C=0.219  fmt 0.00%
    D  =C35/B35-1   <- as written in D35  fmt 0%
        values: D=-0.08368200837
```
