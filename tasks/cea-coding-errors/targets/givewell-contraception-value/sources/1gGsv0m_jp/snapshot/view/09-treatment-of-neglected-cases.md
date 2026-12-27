# Treatment of neglected cases

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Ratio of cases treated - whole grant period"
[2] C="Source" | D="Notes"
[3] A="Total infant cases treated"
    B  ='Children treated by country'!Q39   <- as written in B3  fmt #,##0
        values: B=13046.75
[4] A="Total neglected cases treated" [note]
    B  ='Children treated by country'!Q45   <- as written in B4  fmt #,##0
        values: B=1524.25
[5] A="Neglected cases treated as a percentage of infant cases treated"
    B  =B4/B3   <- as written in B5  fmt 0.00%
        values: B=0.1168298618
[7] A="Effectiveness of treatment of neglected vs. infant cases" | C="Subjective guess" | D="We have not evaluated the literature on treatment of older children using the Ponseti method, but guess it is less effective than treating infants. For more information, see our Intervention report on Ponseti treatment."
    B  entered values: B=0.8  fmt 0%
[8] A="Value of treatment of neglected cases as portion of value of infant cases"
    B  =B5*B7   <- as written in B8  fmt 0%
        values: B=0.09346388947
[10] A="Ratio of cases treated - at scale"
[11] C="Source" | D="Notes"
[12] A="Infant cases treated - last year of grant period"
    B  ='Children treated by country'!P39   <- as written in B12  fmt #,##0
        values: B=3432.6
[13] A="Neglected cases treated - last year of grant period"
    B  ='Children treated by country'!P45   <- as written in B13  fmt 0
        values: B=147.4
[14] A="Neglected cases treated as a percentage of infant cases treated"
    B  =B13/B12   <- as written in B14  fmt 0.00%
        values: B=0.04294121074
[16] A="Effectiveness of treatment of neglected vs. infant cases" | C="Subjective guess" | D="We have not evaluated the literature on treatment of older children using the Ponseti method, but guess it is less effective than treating infants. For more information, see our Intervention report on Ponseti treatment."
    B  entered values: B=0.8  fmt 0%
[17] A="Value of treatment of neglected cases as portion of value of infant cases"
    B  =B14*B16   <- as written in B17  fmt 0%
        values: B=0.0343529686
```
