# Incidence correction factor (IC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="ICF estimate based on ALIMA's best guess and estimates from the literature"
[3] B="Incidence Conversion Factor (ICF)" | C="Prevalence" | F="Nigeria, Global Acute Malnutrition (GAM) ICF, best guess"
[4] A="Severe Acute Malnutrition (SAM)"
    B  =C10   <- as written in B4  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=8
    C  ='MR ceiling analysis'!B7   <- as written in C4  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.03487171526
    F  =AVERAGE.WEIGHTED(B4,C4,B5,C5)   <- Google-only formula recovered from the export wrapper, as in F4; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.00
        values: F=5.221826643
    D:E  EMPTY (no value, no formula)
[5] A="Moderate Acute Malnutrition (MAM)"
    B  =F11   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=4.181130157
    C  ='MR ceiling analysis'!B6   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.09309118608
[7] B="SAM ICF" | C="Weights" | F="MAM ICF" | G="Weights"
[8] A="ALIMA, best guess" | E="ALIMA, best guess"
    B  =9-1   <- as written in B8  fmt 0.00
        values: B=8
    C,G  entered values: C=1, G=0.33  fmt 0%
    F  entered values: F=2.6
    D  EMPTY (no value, no formula)
[9] A="ALIMA, calculation on program data" | E="Best guess based on averaged studies"
    B  =B21   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=23.53407057
    C,G  entered values: C=0, G=0.33  fmt 0%
    F  =average(4.7,5.1,2.59)   <- as written in F9  (pattern 2 of 2 in this row)
        values: F=4.13
    D  EMPTY (no value, no formula)
[10] E="Best guess based on SAM ICF"
    C  =SUMPRODUCT(B8:B9,C8:C9)   <- as written in C10  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=8
    F  =average(4.7/9.4, 5.1/5.7, 2.59/3.11)*C10   <- as written in F10  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=5.940091386
    G  entered values: G=0.33  fmt 0%
    D  EMPTY (no value, no formula)
[11] E="Weighted average, calculated"
    F  =SUMPRODUCT(F8:F10,G8:G10)   <- as written in F11  fmt 0.0
        values: F=4.181130157
[12] A="ICF in Katsina LGA based on ALIMA program data"
[13] B="Population" | C="Prevalence" | D="Coverage" | E="SAM caseload if ICF were 1"
[14]
    B  entered values: B=77953  fmt #,##0
    C  =5.1%   <- as written in C14  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.051
    D  =average(16.7)%   <- as written in D14  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.167
    E  =B14*C14*D14   <- as written in E14  (pattern 3 of 3 in this row)  fmt 0
        values: E=663.925701
[17] B="Caseload"
[18] A="ALIMA SAM caseload in Kaita, 2023"
    B  entered values: B=20361  fmt #,##0
[19] A="Out of catchment (OOC) SAM caseload adjustment, best guess"
    B  entered values: B=0.2  fmt 0%
[20] A="Caseload, best guess"
    B  =B18*(1-B19)   <- as written in B20  fmt #,##0
        values: B=16288.8
[21] A="SAM ICF, estimate based on ALIMA program data"
    B  =B20/E14-1   <- as written in B21  fmt 0.00
        values: B=23.53407057
```
