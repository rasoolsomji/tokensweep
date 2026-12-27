# Biomarkers

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Adjustment factors for additional sources of evidence:"
[2] A="Meta-analysis we use for main effect of measles vaccine" [note]
    B  entered values: B=1
[3] A="Meta-analysis with South East Asia-specific effect (Uzicanin and Zimmerman 2011)" [note]
    B  =0.77/0.85   <- as written in B3  fmt 0.00
        values: B=0.9058823529
[4] A="Weight applied to each source of evidence:" [note]
[5] A="Meta-analysis we use for main effect of measles vaccine in CEA"
    B  entered values: B=0.2  fmt 0%
[6] A="Meta-analysis with South East Asia-specific effect (Uzicanin and Zimmerman 2011)"
    B  =1-B5   <- as written in B6  fmt 0%
        values: B=0.8
[7] A="Weighted average adjustment factor"
    B  =sumproduct(B2:B3,B5:B6)   <- as written in B7  fmt #,##0.00
        values: B=0.9247058824
[8] A="Application to other vaccines besides measles:"
[9] A="Contribution of measles to CEA"
    B  ='Vaccine efficacy and deaths amo'!G51   <- as written in B9  fmt 0%
        values: B=0.06767505916
[10] A="Contribution of other vaccines to CEA"
    B  =1-B9   <- as written in B10  fmt 0%
        values: B=0.9323249408
[11] A="Percent of adjustment that applies to non-measles vaccines" [note]
    B  entered values: B=0.75  fmt 0%
[12] A="Measles adjustment"
    B  =B7   <- as written in B12  fmt #,##0.00
        values: B=0.9247058824
[13] A="Non-measles adjustment"
    B  =1-((1-B12)*B11)   <- as written in B13  fmt 0.00
        values: B=0.9435294118
[14] A="Overall adjustment for lower vaccine efficacy in Pakistan"
    B  =B9*B12+B10*B13   <- as written in B14  fmt #,##0.00
        values: B=0.9422555283
```
