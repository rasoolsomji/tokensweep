# Results

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="What proportion of nets AMF purchased for Equateur reached households?"
[3] A="Distribution details"
[4] A="# of nets purchased" | C="AMF distribution page"
    B  entered values: B=1476900  fmt #,##0
[5] A="# of nets registered" [note] | C="AMF distribution page"
    B  entered values: B=1395985  fmt #,##0
[7] A="Buffer stock adjustment" [note] | C="AMF, responses to GiveWell's questions, December 2020 (unpublished)"
    B  entered values: B=0.08  fmt 0%
[8] A="# of nets purchased, plus buffer stock" | C="Calculation"
    B  =B4*(1+B7)   <- as written in B8  fmt #,##0
        values: B=1595052
[10] A="PDM results"
[11] A="Net presence" [note] | C="See sheet "Results: Net presence""
    B  ='Results Net presence'!E26+'Results Net presence'!F26+'Results Net presence'!H26   <- as written in B11  fmt 0%
        values: B=0.9772153674
[13] A="Bias adjustments" [note]
[14] A="Village weighting adjustment" [note] | C="See sheet "Village weighting adjustment""
    B  ='Village weighting adjustment'!B9   <- as written in B14  fmt 0%
        values: B=0.9897959184
[15] A="Non-response adjustment" [note] | C="See sheet "Non-response adjustment""
    B  ='Non-response adjustment'!B20   <- as written in B15  fmt 0%
        values: B=0.9743969188
[16] A="Self-report adjustment" [note] | C="See sheet "Self-report adjustment""
    B  ='Self-report adjustment'!D6   <- as written in B16  fmt 0%
        values: B=0.9402526344
[17] A="Auditing adjustment" [note] | C="See sheet "Auditing adjustment""
    B  ='Auditing adjustment'!G12   <- as written in B17  fmt 0%
        values: B=0.8722633136
[19] A="Results"
[20] A="# nets present at 9 months post-distribution" | C="Calculation"
    B  =B5*B11*B14*B15*B16*B17   <- as written in B20  fmt #,##0
        values: B=1079057.943
[21] A="% of purchased nets present" | C="Calculation"
    B  =B20/B4   <- as written in B21  fmt 0%
        values: B=0.7306235651
[22] A="% of purchased nets, plus buffer stock, present" | C="Calculation"
    B  =B20/B8   <- as written in B22  fmt 0%
        values: B=0.676503301
```
