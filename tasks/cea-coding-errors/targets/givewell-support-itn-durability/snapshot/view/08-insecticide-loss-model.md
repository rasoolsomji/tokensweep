# Insecticide loss model

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Proportion of original pyrethroid insecticide content remaining" | C="Proportion of chemical protection remaining" | D="Source"
[3] D="Given"
    B:C  entered values: B=1, C=1  fmt 0%
[4] D="Rough guess" [note]
    B:C  entered values: B=0.5, C=0.75  fmt 0%
[5] D="Given"
    B:C  entered values: B=0, C=0  fmt 0%
[7] B="Resulting formula"
[8] B="Coefficient for x squared"
    C  entered values: C=-1
[9] B="Coefficient for x"
    C  entered values: C=2
[10] B="y-intercept"
    C  entered values: C=0
```
