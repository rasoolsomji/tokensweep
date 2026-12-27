# Another approach 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="MALI"
[2] A="TOTAL NEED"
[3] A="Total number of children with AM"
    B  entered values: B=100000  fmt #,##0
[5] A="Total number of SAM children"
    B  entered values: B=30000  fmt #,##0
[6] A="Treated %"
    B  entered values: B=0.35  fmt 0%
[7] A="Untreated %"
    B  =1-B6   <- as written in B7  fmt 0%
        values: B=0.65
[8] A="Treated #"
    B  =B6*$B$5   <- as written in B8  fmt #,##0
        values: B=10500
[9] A="Untreated #"
    B  =B7*$B$5   <- as written in B9  fmt #,##0
        values: B=19500
[11] A="Total number of MAM children"
    B  entered values: B=70000  fmt #,##0
[12] A="Treated %"
    B  entered values: B=0.15  fmt 0%
[13] A="Untreated %"
    B  =1-B12   <- as written in B13  fmt 0%
        values: B=0.85
[14] A="Treated #"
    B  =B12*$B$11   <- as written in B14  fmt #,##0
        values: B=10500
[15] A="Untreated #"
    B  =B13*$B$11   <- as written in B15  fmt #,##0
        values: B=59500
[17] A="Total Treated"
    B  =B8+B14   <- as written in B17  fmt #,##0
        values: B=21000
[18] A="Total Untreated"
    B  =B9+B15   <- as written in B18  fmt #,##0
        values: B=79000
[20] A="UNTREATED (DELIVERY GAP)"
[21] A="Current total delivery gap across Mali"
    B  =B18   <- as written in B21  fmt #,##0
        values: B=79000
[22] A="SAM delivery gap"
    B  =B9   <- as written in B22  fmt #,##0
        values: B=19500
[23] A="MAM delivery gap"
    B  =B15   <- as written in B23  fmt #,##0
        values: B=59500
[25] A="IRC ADDRESSIBLE DELIVERY GAP" [note]
[26] A="Simplified Protocol"
[27] A="% of total gap reached with new SP programming" | C="<--- Is this primarily a question of our team's capacity, if given funding?" [note]
    B  entered values: B=0.25  fmt 0%
[28] A="Total # reached with new SP"
    B  =B27*B21   <- as written in B28  fmt #,##0
        values: B=19750
[29] A="SAM (33%)"
    B  =0.33*B28   <- as written in B29  fmt #,##0
        values: B=6517.5
[30] A="MAM (67%)"
    B  =0.67*B28   <- as written in B30  fmt #,##0
        values: B=13232.5
[32] A="Standard CMAM Programming"
[33] A="% of total gap reached with new CMAM prog" | C="<--- Is this primarily a question of our team's capacity, if given funding?"
    B  entered values: B=0.3  fmt 0%
[34] A="Total # reached with new SP"
    B  =B33*B21   <- as written in B34  fmt #,##0
        values: B=23700
[35] A="SAM (100%)"
    B  =1*B34   <- as written in B35  fmt #,##0
        values: B=23700
[36] A="MAM (0%)"
[38] A="Total SP + CMAM treatment"
    B  =B28+B34   <- as written in B38  fmt #,##0
        values: B=43450
[39] A="% of Delivery Gap addressed through IRC"
    B  =B38/B21   <- as written in B39  fmt 0%
        values: B=0.55
[42] B="Total" | C="Areas w/ No Services" | D="Areas w/ CMAM"
[43] A="MAM"
    C:D  entered values: C=0.4, D=0.6  fmt 0%
[44] A="Total"
    B  =B11   <- as written in B44  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=70000
    C  =C43*B44   <- as written in C44  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=28000
    D  =D43*B44   <- as written in D44  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=42000
[45] A="Treated"
[46] A="Untreated"
[47] A="SAM"
    B  =B5   <- as written in B47  fmt #,##0
        values: B=30000
[48] A="Total"
[49] A="Treated"
[50] A="Untreated"
[52] B="MAM" | C="SAM"
[53] A="Total"
    B:C  entered values: B=70000, C=30000  fmt #,##0
[54] A="Areas with No Services"
```
