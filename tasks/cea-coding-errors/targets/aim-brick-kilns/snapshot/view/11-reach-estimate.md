# Reach estimate

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="REACH"
[2] A="Training season" | C="days" | D="Oct-Dec"
    B  entered values: B=90
[3] A="Working days" | C="days"
    B  =B2*5/7   <- as written in B3  fmt 0
        values: B=64.28571429
[4] A="Days of training per kiln" | C="days" | D="Two people, two half-days"
    B  entered values: B=2
[5] A="N engineers"
    B  entered values: B=30
[6] A="N kilns per season"
    B  =B3/B4*B5   <- as written in B6  fmt #,##0
        values: B=964.2857143
```
