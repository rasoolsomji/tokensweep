# Effect size summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Effect size estimates"
[2] B="High incentive" | C="Low incentive"
[3] A="pp effect from trial" | D="See referenced cells"
    B  ='Effect size - High incentive'!C11   <- as written in B3  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.05854688
    C  ='Effect size - Low incentive'!C11   <- as written in C3  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.04182246
[4] A="Adjustment for effect of better advertising for incentive at scale" | D="Guess" [note]
    B  entered values: B=1.3  fmt #,##0.00
    C  entered values: C=1.3  fmt 0.00
[5] A="Additional adjustments" | D="Guess" [note]
    B:C  entered values: B=1, C=1
[6] A="pp effect from trial (after adjustments)" | D="Calculation"
    B:C  =B3*B4*B5   <- as written in B6  fmt 0.00
        values: B=0.076110944, C=0.054369198
[7] A="pp effect implied by benchmarking to New Incentives" | D="See referenced cells"
    B  ='Effect size - High incentive'!C35   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.0684834372
    C  ='Effect size - Low incentive'!C35   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.0228278124
[8] A="Weight in effect from trial (after adjustments)" | D="Assumption"
    B:C  entered values: B=0.3, C=0.3  fmt 0%
[9] A="Weight on effect implied by benchmarking to New Incentives" | D="Assumption"
    B:C  =1-B8   <- as written in B9  fmt 0%
        values: B=0.7, C=0.7
[10] A="Best guess" | D="Calculation"
    B:C  =B8*B6+B9*B7   <- as written in B10  fmt 0.00
        values: B=0.07077168924, C=0.03229022808
```
