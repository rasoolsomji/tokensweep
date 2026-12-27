# Congenital syphilis results

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Congenital syphilis estimates from Gomez et al. 2013's underlying studies"
[3] A="Study" | B="Proportion" | C="Sample size"
[4] A="Harman"
    B:C  entered values: B=20.9, C=1001
[5] A="Wammock"
    B:C  entered values: B=34.4, C=61
[6] A="Ingraham"
    B:C  entered values: B=40.9, C=220
[7] A="Hira (no follow-up)"
    B:C  entered values: B=2.2, C=230
[8] A="Watson-Jones (no follow-up)"
    B:C  entered values: B=4.1, C=73
[10] A="Average across all studies"
    B  =sumproduct(B4:B8,C4:C8)/sum(C4:C8)   <- as written in B10  fmt #,##0.00
        values: B=20.70826498
[11] A="Average across studies with follow-up after delivery"
    B  =sumproduct(B4:B6,C4:C6)/sum(C4:C6)   <- as written in B11  fmt #,##0.00
        values: B=24.97449298
[12] A="Adjustment for including studies with no follow-up after delivery"
    B  =B11/B10   <- as written in B12  fmt #,##0.0
        values: B=1.206015714
```
