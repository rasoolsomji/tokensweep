# Non-response adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="AMF source:" | B="AMF, responses to GiveWell's questions, December 2020 (unpublished)"
[2] A="Category" | B="# HHs" | C="% total" | D="% accessible"
[3] A="Selected"
    B  entered values: B=7980  fmt #,##0
[4] A="Inaccessible due to Ebola"
    B  entered values: B=840
    C  =B4/B3   <- as written in C4  fmt 0%
        values: C=0.1052631579
[5] A="Accessible (excluding Ebola areas)"
    B  entered values: B=7140  fmt #,##0
    C  =B5/B3   <- as written in C5  fmt 0%
        values: C=0.8947368421
[6] A="Surveyed"
    B  entered values: B=5651  fmt #,##0
    C  =B6/B3   <- as written in C6  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.7081453634
    D  =B6/B5   <- as written in D6  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.7914565826
[8] A="GiveWell calculations:"
[9] A="% of selected households that were visited (excluding households inaccessible due to Ebola)" [note]
    B  =D6   <- as written in B9  fmt 0%
        values: B=0.7914565826
[10] A="% of visited households that were "spares"" | C="See "Methods: DRC Equateur (2019)""
    B  entered values: B=0.06  fmt 0%
[12] A="Response rate" | C="Calculation"
    B  =B9*(1-B10)   <- as written in B12  fmt 0%
        values: B=0.7439691877
[13] A="Net presence, respondents" | C="See "Results: Net presence""
    B  ='Results Net presence'!E26+'Results Net presence'!F26+'Results Net presence'!H26   <- as written in B13  fmt 0%
        values: B=0.9772153674
[15] A="Non-response rate" | C="Calculation"
    B  =1-B12   <- as written in B15  fmt 0%
        values: B=0.2560308123
[16] A="Adjustment for non-response bias" | C="User input" [note]
    B  entered values: B=0.1  fmt 0%
[17] A="Assumed net presence, non-respondents" | C="Calculation"
    B  =B13*(1-B16)   <- as written in B17  fmt 0%
        values: B=0.8794938306
[19] A="Assumed net presence, selected households" | C="Calculation"
    B  =(B12*B13)+(B15*B17)   <- as written in B19  fmt 0%
        values: B=0.9521956429
[20] A="Adjustment factor" | C="Calculation"
    B  =B19/B13   <- as written in B20  fmt 0%
        values: B=0.9743969188
```
