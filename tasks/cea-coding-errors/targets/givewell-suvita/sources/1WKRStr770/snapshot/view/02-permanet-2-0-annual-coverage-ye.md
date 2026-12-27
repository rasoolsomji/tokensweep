# PermaNet 2.0 annual coverage ye

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="PermaNet 2.0 annual coverage years estimates"
[2] A="Source: https://docs.google.com/spreadsheets/d/1OzTick_Ua6KS8WM0ftLTRzGZd6tGePvUndCVX2tOx7M/edit#gid=175902001&range=A1"
[4] A="Average use years during year 1 after attrition"
    B  entered values: B=0.95
[5] A="Average use years during year 2 after attrition"
    B  entered values: B=0.83
[6] A="Average use years during year 3 after attrition"
    B  entered values: B=0.69
[7] A="Percent of remaining LLINs that are too torn during year 1 (after attrition)"
    B  entered values: B=0.033  fmt 0.00%
[8] A="Percent of remaining LLINs that are too torn during year 2 (after attrition)"
    B  entered values: B=0.1283  fmt 0.00%
[9] A="Percent of remaining LLINs that are too torn during year 3 (after attrition)"
    B  entered values: B=0.2395  fmt 0.00%
[10] A="Total average use years during year 1"
    B  =B4-B7   <- as written in B10  fmt #,##0.00
        values: B=0.917
[11] A="Total average use years during year 2"
    B  =B5-B8   <- as written in B11  fmt #,##0.00
        values: B=0.7017
[12] A="Total average use years during year 3"
    B  =B6-B9   <- as written in B12  fmt #,##0.00
        values: B=0.4505
[14] A="Percent of total use years, year 1"
    B  =B10/sum($B$10:$B$12)   <- as written in B14  fmt 0.0%
        values: B=0.4431664411
[15] A="Percent of total use years, year 2"
    B  =B11/sum($B$10:$B$12)   <- as written in B15  fmt 0.0%
        values: B=0.3391165668
[16] A="Percent of total use years, year 3"
    B  =B12/sum($B$10:$B$12)   <- as written in B16  fmt 0.0%
        values: B=0.2177169921
```
