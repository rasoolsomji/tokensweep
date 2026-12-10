# Source 2027 Budget

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, SMC Chad budget 2026-27"
[2] A="Budget item" | B="Jan-Dec 27" | C="Main cost drivers & budgeting assumptions"
[3] A="Malaria Consortium staff"
[4] A="Staff & consultancies" | C="Organogram as in 2026, slight increase to account for increased cost of living"
    B  entered values: B=635117.493  fmt #,##0
[5] A="Sub-total"
    B  =SUM(B4)   <- as written in B5  fmt #,##0
        values: B=635117.493
[7] A="Medicines & freight"
[8] A="Medicines" | C="See Annex 4 for details; target population increases compared with 2026 due to population growth, but 0% buffer budgeted"
    B  entered values: B=1290003.672  fmt #,##0
[9] A="International freight & supply management" | C="7.5% of cost of medicines"
    B  =B8*0.075   <- as written in B9  fmt #,##0
        values: B=96750.27538
[10] A="Sub-total"
    B  =SUM(B8:B9)   <- as written in B10  fmt #,##0
        values: B=1386753.947
[12] A="Country-level SMC commodities"
[13] A="Other SMC commodities" | C="Increase compared with 2026 due to population growth"
    B  entered values: B=20502.73039  fmt #,##0
[14] A="Supply management"
    B  entered values: B=61018.52438  fmt #,##0
[15] A="Sub-total"
    B  =SUM(B13:B14)   <- as written in B15  fmt #,##0
        values: B=81521.25477
[17] A="SMC delivery"
[18] A="Planning" | C="Slight increase in the number of SMC implementers in line with increased target population due to population growth, assuming unit costs will remain largely unchanged"
    B  entered values: B=42943.22738  fmt #,##0
[19] A="Community engagement"
    B  entered values: B=106116.6983  fmt #,##0
[20] A="Training & implementation tools"
    B  entered values: B=320951.0332  fmt #,##0
[21] A="Administration of SMC medicines"
    B  entered values: B=1564179.698  fmt #,##0
[22] A="Supervision"
    B  entered values: B=493815.6883  fmt #,##0
[23] A="M&E"
    B  entered values: B=375722.0456  fmt #,##0
[24] A="Sub-total"
    B  =SUM(B18:B23)   <- as written in B24  fmt #,##0
        values: B=2903728.39
[26] A="Malaria Consortium operational costs"
[27] A="Travel & meetings" | C="Reduced need for N'Djamena staff to travel to new districts"
    B  entered values: B=13499.63629  fmt #,##0
[28] A="Equipment & other operational costs" | C="No additional equipment needed; only some replacement of older equipment budgeted"
    B  entered values: B=11758.52346  fmt #,##0
[29] A="Overheads" | C="Total overheads for 43 districts unchanged compared with 2026"
    B  entered values: B=146172.7473  fmt #,##0
[30] A="Sub-total"
    B  =SUM(B27:B29)   <- as written in B30  fmt #,##0
        values: B=171430.907
[32] A="Digitalisation"
[33] A="Staff & consultancies" | C="Lump sum (5,000 per health district) for supporting operationalisation of a digital tool developed with Global Fund funding"
    B  entered values: B=0  fmt #,##0
[34] A="Other digitalisation costs"
    B  entered values: B=215000  fmt #,##0
[35] A="Sub-total"
    B  =SUM(B33:B34)   <- as written in B35  fmt #,##0
        values: B=215000
[37] A="External relations"
[38] A="Staff & consultancies" | C="Minimal costs expected"
    B  entered values: B=0  fmt #,##0
[39] A="Other external relations costs"
    B  entered values: B=10000  fmt #,##0
[40] A="Sub-total"
    B  =SUM(B38:B39)   <- as written in B40  fmt #,##0
        values: B=10000
[42] A="TOTAL (excl. management fee)"
    B  =B30+B24+B15+B10+B5+B35+B40   <- as written in B42  fmt #,##0
        values: B=5403551.992
[44] A="Management fee" | C="Management fee at 12%"
    B  =B42*0.12   <- as written in B44  fmt #,##0
        values: B=648426.2391
[46] A="TOTAL (incl. management fee)"
    B  =B42+B44   <- as written in B46  fmt #,##0
        values: B=6051978.231
```
