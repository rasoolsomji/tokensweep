# All-cause mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="What this is: This sheet calculates the adjustment factor on vaccine efficacy to account for non-specific effects of vaccines (i.e., increase in all-cause mortality that's higher than implied by effect on diseases and diseases' contributions to deaths)"
[3] A="RR without adjustment for non-specific effects"
    B  =(1-('CEA Main'!B10*'CEA Main'!B11/'CEA Main'!B13))   <- as written in B3  fmt 0.00
        values: B=0.29514026
[4] A="Percent vaccinated"
    B  ='CEA Main'!B18   <- as written in B4  fmt 0.00
        values: B=0.7672404074
[5] A="Vaccine efficacy without adjustment for non-specific effects"
    B  =('CEA Main'!B10*'CEA Main'!B11/'CEA Main'!B13)   <- as written in B5  fmt 0.00
        values: B=0.70485974
[6] A="Ratio of total averted deaths (due to both direct and non-specific effects) to directly averted deaths"
    B  entered values: B=1.5  fmt #,##0.00
[7] A="X (Helper for calculations of vaccine efficacy with non-specific effects)" [note]
    B  =B6*(1-B3)/(B4*B3+(1-B4))   <- as written in B7  fmt 0.00
        values: B=2.302444278
[8] A="Vaccine efficacy with adjustment for non-specific effects"
    B  =B7/(1+(B7*B4))   <- as written in B8  fmt 0.00
        values: B=0.832250402
[9] A="Adjustment factor"
    B  =B8/(1-B3)   <- as written in B9  fmt #,##0.00
        values: B=1.180731931
```
