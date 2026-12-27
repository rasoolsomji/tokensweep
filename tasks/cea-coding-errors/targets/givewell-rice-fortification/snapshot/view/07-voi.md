# VOI

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Value of Information Calculations"
[2] A="Cost of impact evaluation"
    B  ='NI Cost'!B45*1.15   <- as written in B2  fmt "$"#,##0
        values: B=1402400.85
[3] A="Increase in CE as a result of opening up NI RFMF, in x cash"
    B  entered values: B=3
[4] A="X cash equal how many units of value per dollar"
    B  entered values: B=0.00335
[5] A="Units of value needed to clear 10x bar for the impact evaluation"
    B  =B2*B4*10   <- as written in B5  fmt #,##0
        values: B=46980.42848
[6] A="Additional funding to WB and MP in the next 5 years" [note]
    B  =sum('Iron fortification CEA'!E5:F5)/3*2   <- as written in B6  fmt "$"#,##0
        values: B=2712088.733
[7] A="Additional funding to other Indian states to support rice fortification in the next 5 years, $m"
    B  =sum('Iron fortification CEA'!E5:F5)/3*5   <- as written in B7  fmt "$"#,##0
        values: B=6780221.833
[8] A="Additional funding to other countries to support iron fortification in the next 5 years"
    B  =sum('Iron fortification CEA'!E5:F5)/3*5   <- as written in B8  fmt "$"#,##0
        values: B=6780221.833
[9] A="Best guess RFMF to NI for fortification in the next 5 years"
    B  =sum(B6:B8)   <- as written in B9  fmt "$"#,##0
        values: B=16272532.4
[10] A="Units of value from NI RFMF in the next 5 years"
    B  =B9*B3*B4   <- as written in B10  fmt #,##0
        values: B=163538.9506
[11] A="Increase in chance of moving funding from 8x to 11x, to meet 10x bar"
    B  =B5/B10   <- as written in B11  fmt 0.00%
        values: B=0.287273633
```
