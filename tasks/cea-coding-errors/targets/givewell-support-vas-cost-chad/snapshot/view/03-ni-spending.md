# NI spending

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Nutrition International, GiveWell Annual Financial Report v2, March 2024"
[20] A="Y1 - actual"
    B  entered values: B=2735427  fmt #,##0
[21] A="Y2 - actual"
    B  =1847800+959323   <- as written in B21  fmt #,##0
        values: B=2807123
[22] A="Total spending, Y1-Y2"
    B  =B20+B21   <- as written in B22  fmt #,##0
        values: B=5542550
```
