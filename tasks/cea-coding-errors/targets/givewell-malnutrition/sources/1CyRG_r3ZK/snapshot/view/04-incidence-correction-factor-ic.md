# Incidence correction factor (IC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Incidence correction factor (ICF), Nigeria, GiveWell estimate" [note]
[4] A="Nigeria SAM ICF, best guess"
    D  entered values: D=7.2  fmt 0.0
[5] A="Nigeria MAM ICF, best guess"
    D  entered values: D=3.6  fmt 0.0
[7] A="GAM ICF, weighted by SAM and MAM mortality ratios and prevalence rates"
[8] B="Mortality ratio" | C="Prevalence" | D="Overall weight" | E="Nigeria GAM ICF, best guess"
[9] A="SAM"
    B  ='MR ceiling analysis (combined p'!C18   <- as written in B9  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=6.39
    C  ='MR ceiling analysis (combined p'!$C$12   <- as written in C9  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0196
    D  =B9*C9   <- as written in D9  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.125244
    E  =AVERAGE.WEIGHTED(D4,$D$9,D5,$D$10)   <- Google-only formula recovered from the export wrapper, as in E9; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=4.563544846
[10] A="MAM"
    B  ='MR ceiling analysis (combined p'!C17   <- as written in B10  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=2.44
    C  ='MR ceiling analysis (combined p'!$C$11   <- as written in C10  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.140448
    D  =B10*C10   <- as written in D10  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.34269312
[13] A="Incidence correction factor (ICF), Niger, GiveWell estimate" [note]
[14] A="Niger SAM ICF, best guess" [note]
    D  entered values: D=8  fmt 0.0
[15] A="Niger MAM ICF, best guess" [note]
    D  entered values: D=4.4  fmt 0.0
[17] A="GAM ICF (combined protocol), weighted by SAM and MAM mortality ratios and prevalence rates"
[18] B="Mortality ratio" | C="Prevalence" | D="Overall weight" | E="Niger GAM ICF (combined protocol), best guess"
[19] A="SAM"
    B  ='MR ceiling analysis (combined p'!B18   <- as written in B19  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=6.9
    C  ='MR ceiling analysis (combined p'!B12   <- as written in C19  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.022176
    D  =B19*C19   <- as written in D19  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.1530144
    E  =AVERAGE.WEIGHTED($D$14,D19,$D$15,D20)   <- Google-only formula recovered from the export wrapper, as in E19; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=6.091898938
[20] A="MAM"
    B  ='MR ceiling analysis (combined p'!B17   <- as written in B20  (pattern 1 of 3 in this row)
        values: B=2.54
    C  ='MR ceiling analysis (combined p'!B11   <- as written in C20  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.06794
    D  =B20*C20   <- as written in D20  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.1725676
[21] A="GAM ICF (standard protocol), weighted by SAM and MAM mortality ratios and prevalence rates"
[22] B="Mortality ratio" | C="Prevalence" | D="Overall weight" | E="Niger GAM ICF (standard protocol), best guess"
[23] A="SAM"
    B  ='MR ceiling analysis (standard p'!B18   <- as written in B23  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=6.9
    C  ='MR ceiling analysis (standard p'!B12   <- as written in C23  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.03799489434
    D  =B23*C23   <- as written in D23  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.2621647709
    E  =AVERAGE.WEIGHTED($D$14,D23,$D$15,D24)   <- Google-only formula recovered from the export wrapper, as in E23; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=5.293831049
[24] A="MAM"
    B  ='MR ceiling analysis (standard p'!B17   <- as written in B24  (pattern 1 of 3 in this row)
        values: B=6.6
    C  ='MR ceiling analysis (standard p'!B11   <- as written in C24  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.1202624
    D  =B24*C24   <- as written in D24  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.79373184
```
