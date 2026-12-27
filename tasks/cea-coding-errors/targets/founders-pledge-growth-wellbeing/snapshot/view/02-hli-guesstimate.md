# HLI Guesstimate

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value"
[2] A="Number of heads of household"
    B  entered values: B=1.78
[3] A="Number of other household members"
    B  entered values: B=2.52
[4] A="Proportion of direct impact to recipient for non-head household member member"
    B  entered values: B=0.5
[6] A="LS impact for household head"
    B  entered values: B=0.2
[7] A="Weighted average impact for household member"
    B  =(B6*B2+B6*B4*B3)/(B3+B2)   <- as written in B7  fmt 0.00
        values: B=0.1413953488
```
