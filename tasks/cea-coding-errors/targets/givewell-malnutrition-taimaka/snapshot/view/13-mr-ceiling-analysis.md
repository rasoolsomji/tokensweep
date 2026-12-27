# MR ceiling analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Sources"
[2] A="Annual all-cause mortality rate in children 6-59 months" | C="From "Untreated mortality" tab"
    B  ='Untreated mortality'!B13   <- as written in B2  fmt 0.00%
        values: B=0.02114594906
[3] A="Maximum plausible percentage of all annual deaths among children 6-59 months that occur among untreated malnourished children" | C="Subjective guess. Set to be a plausibility cap rather than a best guess."
    B  entered values: B=0.9  fmt 0%
[4] A="GAM ICF" [note] | C="From "Incidence correction factor" tab"
    B  ='Incidence correction factor (IC'!F4   <- as written in B4  fmt 0.00
        values: B=5.221826643
[5] A="Maximum plausible percentage of all annual deaths among children 6-59 months that occur among untreated malnourished at the time of the survey" | C="Calc"
    B  =B3/(1+B4)   <- as written in B5  fmt 0%
        values: B=0.1446520534
[6] A="Prevalence of untreated MAM in children 6-59 months" | C="From "Untreated mortality" tab"
    B  ='Untreated mortality'!H61   <- as written in B6  fmt 0%
        values: B=0.09309118608
[7] A="Prevalence of untreated SAM in children 6-59 months" | C="From "Untreated mortality" tab"
    B  ='Untreated mortality'!I61   <- as written in B7  fmt 0%
        values: B=0.03487171526
[8] A="Maximum annual all-cause mortality rate in children 6-59 months with untreated GAM" | C="Calc"
    B  =B2*B5/sum(B6:B7)   <- as written in B8  fmt 0.0%
        values: B=0.02390384183
[9] A="MAM mortality from main model" | C="From "Main CEA" tab"
    B  ='Main CEA'!B4   <- as written in B9  fmt 0.0%
        values: B=0.0504713809
[10] A="SAM mortality from main model" | C="From "Main CEA" tab"
    B  ='Main CEA'!B5   <- as written in B10  fmt 0.0%
        values: B=0.1321771
[11] A="GAM mortality" | C="Calc"
    B  =average.weighted(B9:B10,B6:B7)   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps  fmt 0.00%
        values: B=0.0727373544
[12] A="% change in untreated GAM mortality rate in children 6-59 months compared to main model" | C="Calc"
    B  =(B8-B11)/B11   <- as written in B12  fmt 0%
        values: B=-0.6713677309
[13] A="Plausibility adjustment" | C="Calc"
    B  =1+B12   <- as written in B13  fmt 0%
        values: B=0.3286322691
[15] A="Mortality rates, non GAM"
    B  =(B2-B8*(B6+B7))/(1-(B6+B7))   <- as written in B15  fmt 0.00%
        values: B=0.02074125532
[16] A="Sense chec - okay"
    B  =B15*(1-(B6+B7))+B8*(B6+B7)   <- as written in B16  fmt 0.00%
        values: B=0.02114594906
[17] A="Implied % of children who become malnourished"
    B  =B4*(B6+B7)   <- as written in B17  fmt 0.00%
        values: B=0.6682000876
```
