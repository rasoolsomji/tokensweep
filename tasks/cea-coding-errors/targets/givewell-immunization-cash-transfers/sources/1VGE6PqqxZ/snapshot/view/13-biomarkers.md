# Biomarkers

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="These estimates are based roughly on calculations for New Incentives here"
[3] A="Adjustment factors for additional sources of evidence:"
[4] A="Meta-analysis we use for main effect of measles vaccine" [note]
    B  entered values: B=1
[5] A="Meta-analysis with South East Asia-specific effect (Uzicanin and Zimmerman 2011)" [note]
    B  =0.77/0.85   <- as written in B5  fmt 0.00
        values: B=0.9058823529
[6] A="Weight applied to each source of evidence:" [note]
[7] A="Meta-analysis we use for main effect of measles vaccine in CEA"
    B  entered values: B=0.2  fmt 0%
[8] A="Meta-analysis with South East Asia-specific effect (Uzicanin and Zimmerman 2011)"
    B  =1-B7   <- as written in B8  fmt 0%
        values: B=0.8
[9] A="Weighted average adjustment factor"
    B  =sumproduct(B4:B5,B7:B8)   <- as written in B9  fmt #,##0.00
        values: B=0.9247058824
[10] A="Application to other vaccines besides measles:"
[11] A="Contribution of measles to CEA"
    B  ='Vaccine efficacy and deaths amo'!G51   <- as written in B11  fmt 0%
        values: B=0.06767505916
[12] A="Contribution of other vaccines to CEA"
    B  =1-B11   <- as written in B12  fmt 0%
        values: B=0.9323249408
[13] A="Percent of adjustment that applies to non-measles vaccines" [note]
    B  entered values: B=0.75  fmt 0%
[14] A="Measles adjustment"
    B  =B9   <- as written in B14  fmt #,##0.00
        values: B=0.9247058824
[15] A="Non-measles adjustment"
    B  =1-((1-B14)*B13)   <- as written in B15  fmt 0.00
        values: B=0.9435294118
[16] A="Overall adjustment for lower vaccine efficacy in Pakistan"
    B  =B11*B14+B12*B15   <- as written in B16  fmt #,##0.00
        values: B=0.9422555283
```
