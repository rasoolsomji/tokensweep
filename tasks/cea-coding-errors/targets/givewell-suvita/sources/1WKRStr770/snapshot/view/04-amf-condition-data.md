# AMF condition data

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cause of Loss 2: Damage (holes)"
[2] A="Percent of nets rated 'too torn' in 9-month AMF DRC PDM" [note]
    B  entered values: B=0.03  fmt 0.00%
[3] A="Percent of nets rated 'too torn' in 9-month AMF DRC PDM, bias-adjusted"
    B  =B2*B8*B19*B23*B26   <- as written in B3  fmt 0.00%
        values: B=0.03325655172
[5] A="Bias Adjustments" [note]
[7] A="Village weighting adjustment"
[8] A="Village weighting adjustment" [note]
    B  entered values: B=1  fmt 0%
[10] A="Non-response adjustment"
[11] A="Response rate"
    B  entered values: B=0.74  fmt 0%
[12] A="Percent of nets rated 'too torn' , respondents"
    B  entered values: B=0.03  fmt 0%
[14] A="Non-response rate"
    B  entered values: B=0.26  fmt 0%
[15] A="Adjustment for non-response bias"
    B  entered values: B=0.1  fmt 0%
[16] A="Assumed % of nets rated 'too torn', non-respondents"
    B  =B12*(1+B15)   <- as written in B16  fmt 0.0%
        values: B=0.033
[18] A="Assumed % of nets rated 'too torn', selected households"
    B  =B11*B12+B14*B16   <- as written in B18  fmt 0.0%
        values: B=0.03078
[19] A="Adjustment factor"
    B  =B18/B12   <- as written in B19  fmt 0%
        values: B=1.026
[21] A="Auditing adjustment"
[22] A="Auditing adjustment for nets lost over time"
    B  entered values: B=0.87  fmt 0%
[23] A="Corresponding auditing adjustment for the proportion of worn out nets"
    B  =1/B22   <- as written in B23  fmt 0%
        values: B=1.149425287
[25] A="Self-report adjustment"
[26] A="Self-report adjustment: ratio of self-reported nets received to registered nets received" [note] | C="The self-report adjustment should reduce the proportion of too-torn nets because the PDM reports too-torn nets as a proportion of all self-reported nets received, and we believe that self-reports tend to underestimate nets distributed"
    B  entered values: B=0.94  fmt 0%
```
