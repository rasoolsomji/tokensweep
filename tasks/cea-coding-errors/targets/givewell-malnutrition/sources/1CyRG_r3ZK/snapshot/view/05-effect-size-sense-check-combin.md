# Effect size sense check (combin

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Combined Protocol"
[2] D="Sources"
    B:C  ='MR ceiling analysis (combined p'!B3   <- as written in B2
        values: B=ALIMA Niger, Dakoro and Mirriah, C=ALIMA Nigeria, Kaita
[3] A="Annual all-cause mortality rate in children 6-59 months" | D="From main malnutrition CEA model"
    B:C  ='MR ceiling analysis (combined p'!B5   <- as written in B3  fmt 0.0%
        values: B=0.0363, C=0.0371
[4] A="SAM coverage with ALIMA, average over 5-year period" | D="From main malnutrition CEA model"
    B  =24%   <- as written in B4  fmt 0%
        values: B=0.24
    C  entered values: C=0.7  fmt 0%
[5] A="MAM coverage with ALIMA, average over 5-year period" | D="From main malnutrition CEA model"
    B:C  entered values: B=0.32, C=0.35  fmt 0%
[6] A="Mortality ratio for children 6-59 months with untreated SAM compared to non-malnourished/treated malnourished children" | D="From main malnutrition CEA model"
    B:C  ='MR ceiling analysis (combined p'!B18   <- as written in B6  fmt #,##0.00
        values: B=6.9, C=6.39
[7] A="Mortality ratio for children 6-59 months with untreated MAM compared to non-malnourished/treated malnourished children" | D="From main malnutrition CEA model"
    B:C  ='MR ceiling analysis (combined p'!B17   <- as written in B7  fmt #,##0.00
        values: B=2.54, C=2.44
[8] A="Annual number of MAM deaths averted" | D="From main malnutrition CEA model" [note]
    B:C  entered values: B=293.36446, C=238.7291316  fmt #,##0
[9] A="Annual number of SAM deaths averted" | D="From main malnutrition CEA model" [note]
    B:C  entered values: B=464.4941994, C=1281.585441  fmt #,##0
[10] A="Out of catchment (OOC) caseload adjustment" [note] | D="From ALIMA"
    B:C  entered values: B=0.8, C=0.8  fmt 0%
[11] A="Program averts what % of total mortality in the covered area in the 6-59 month age bracket?" | D="Calc"
    B:C  =(B8+B9)*B10/(('MR ceiling analysis (combined p'!B38*AVERAGE.WEIGHTED(B4:B5,B6:B7)))/B3   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps  fmt 0.00%
        values: B=0.2244681018, C=0.6992969614
```
