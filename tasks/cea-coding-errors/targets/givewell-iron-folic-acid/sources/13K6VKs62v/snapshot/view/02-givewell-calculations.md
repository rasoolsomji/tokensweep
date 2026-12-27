# GiveWell calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Total number of people treated across all states, Y1-Y3"
    B  =Outputs!F10   <- as written in B2  fmt #,##0
        values: B=60897441.98
[3] A="Total cost per person treated across all states, Y1-Y3"
    B  =Outputs!F8   <- as written in B3  fmt "$"#,##0.00
        values: B=0.4179197903
[4] A="Total drug costs across all states, Y1-Y3"
    B  =sum(Costs!B23:D23,Costs!B46:D46,Costs!B69:D69,Costs!B92:D92)   <- as written in B4  fmt "$"#,##0
        values: B=10771363.18
[5] A="Total costs across all states, Y1-Y3"
    B  =Outputs!F9   <- as written in B5  fmt "$"#,##0
        values: B=25450246.18
[6] A="Drug cost as proportion of total costs"
    B  =B4/B5   <- as written in B6  fmt 0%
        values: B=0.4232321803
[7] A="Drug cost per person per year"
    B  =B6*B3   <- as written in B7  fmt "$"#,##0.00
        values: B=0.176877104
```
