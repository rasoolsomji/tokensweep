# Source 2026 Budget

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, SMC Chad budget 2025-26"
[2] A="Budget item" | B="Jan-Dec 26" | C="Main cost drivers & budgeting assumptions"
[3] A="Malaria Consortium staff"
[4] A="Staff & consultancies" | C="No changes expected compared with 2025"
    B  entered values: B=340999.9136  fmt #,##0
[5] A="Sub-total"
    B  =SUM(B4)   <- as written in B5  fmt #,##0
        values: B=340999.9136
[7] A="Medicines & freight"
[8] A="Medicines" | C="3.6% population growth"
    B  ='Source 2025 Budget'!B8*1.036   <- as written in B8  fmt #,##0
        values: B=327479.6
[9] A="International freight & supply management" | C="7.5% of cost of medicines"
    B  =B8*0.075   <- as written in B9  fmt #,##0
        values: B=24560.97
[10] A="Sub-total"
    B  =SUM(B8:B9)   <- as written in B10  fmt #,##0
        values: B=352040.57
[12] A="Country-level SMC commodities"
[13] A="Other SMC commodities" | C="Slight increase in the number of SMC implementers in line with increased target population due to population growth; further moderate increase in storage costs"
    B  entered values: B=4695.322225  fmt #,##0
[14] A="Supply management"
    B  entered values: B=30572.16098  fmt #,##0
[15] A="Sub-total"
    B  =SUM(B13:B14)   <- as written in B15  fmt #,##0
        values: B=35267.48321
[17] A="SMC delivery"
[18] A="Planning" | C="Slight increase in the number of SMC implementers in line with increased target population due to population growth, assuming unit costs will remain largely unchanged"
    B  entered values: B=8727.531402  fmt #,##0
[19] A="Community engagement"
    B  entered values: B=27491.25865  fmt #,##0
[20] A="Training & implementation tools"
    B  entered values: B=80409.73956  fmt #,##0
[21] A="Administration of SMC medicines"
    B  entered values: B=237329.5709  fmt #,##0
[22] A="Supervision"
    B  entered values: B=123262.9941  fmt #,##0
[23] A="M&E"
    B  entered values: B=93054.92438  fmt #,##0
[24] A="Sub-total"
    B  =SUM(B18:B23)   <- as written in B24  fmt #,##0
        values: B=570276.019
[26] A="Malaria Consortium operational costs"
[27] A="Travel & meetings"
    B  entered values: B=2030.248654  fmt #,##0
[28] A="Equipment & other operational costs"
    B  entered values: B=0  fmt #,##0
[29] A="Overheads" | C="Assumes smaller office for the entire year"
    B  entered values: B=93461.02825  fmt #,##0
[30] A="Sub-total"
    B  =SUM(B27:B29)   <- as written in B30  fmt #,##0
        values: B=95491.2769
[32] A="Digitalisation"
[33] A="Staff & consultancies" | C="Somewhat lower cost than in 2025 due to reduced need for training"
    B  entered values: B=0  fmt #,##0
[34] A="Other digitalisation costs"
    B  entered values: B=50000  fmt #,##0
[35] A="Sub-total"
    B  =SUM(B33:B34)   <- as written in B35  fmt #,##0
        values: B=50000
[37] A="Research"
[38] A="Staff & consultancies" | C="Approximate cost of one small operational study; grant requests for larger studies will be submitted separately if required"
    B  entered values: B=15000  fmt #,##0
[39] A="Other research costs"
    B  entered values: B=30000  fmt #,##0
[40] A="Sub-total"
    B  =SUM(B38:B39)   <- as written in B40  fmt #,##0
        values: B=45000
[42] A="External relations"
[43] A="Staff & consultancies" | C="Minimal costs expected"
    B  entered values: B=0  fmt #,##0
[44] A="Other external relations costs"
    B  entered values: B=10000  fmt #,##0
[45] A="Sub-total"
    B  =SUM(B43:B44)   <- as written in B45  fmt #,##0
        values: B=10000
[47] A="TOTAL (excl. management fee)"
    B  =B30+B24+B15+B10+B5+B35+B40+B45   <- as written in B47  fmt #,##0
        values: B=1499075.263
[49] A="Management fee" | C="Management fee at 12%"
    B  =B47*0.12   <- as written in B49  fmt #,##0
        values: B=179889.0315
[51] A="TOTAL (incl. management fee)"
    B  =B47+B49   <- as written in B51  fmt #,##0
        values: B=1678964.294
```
