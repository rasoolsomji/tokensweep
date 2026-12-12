# Source 2025 Budget

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, SMC Chad budget 2025-26"
[2] A="Budget item" | B="Jan-Dec 25" | C="Main cost drivers & budgeting assumptions"
[3] A="Malaria Consortium staff"
[4] A="Staff & consultancies" | C="Reduction of the number of field and finance staff compared with 2024 to account for lower number of health districts supported"
    B  entered values: B=340999.9136  fmt #,##0
[5] A="Sub-total"
    B  =SUM(B4)   <- as written in B5  fmt #,##0
        values: B=340999.9136
[7] A="Medicines & freight"
[8] A="Medicines" | C="4 cycles, 5% wastage, 5% buffer stock; average unit cost per blister and age band"
    B  =(240000*0.25)+(985000*0.26)   <- as written in B8  fmt #,##0
        values: B=316100
[9] A="International freight & supply management" | C="7.5% of cost of SMC medicines"
    B  =B8*0.075   <- as written in B9  fmt #,##0
        values: B=23707.5
[10] A="Sub-total"
    B  =SUM(B8:B9)   <- as written in B10  fmt #,##0
        values: B=339807.5
[12] A="Country-level SMC commodities"
[13] A="Other SMC commodities" | C="Lower number of implementers compared with 2024, assuming unit costs will remain largely unchanged (except storage costs, which are expected to increase)"
    B  entered values: B=4609.622046  fmt #,##0
[14] A="Supply management"
    B  entered values: B=26342.47629  fmt #,##0
[15] A="Sub-total"
    B  =SUM(B13:B14)   <- as written in B15  fmt #,##0
        values: B=30952.09833
[17] A="SMC delivery"
[18] A="Planning" | C="Lower number of implementers compared with 2024, assuming unit costs will remain largely unchanged (except service fees for mobile payments, which are expected to increase)"
    B  entered values: B=7727.63394  fmt #,##0
[19] A="Community engagement"
    B  entered values: B=27284.85004  fmt #,##0
[20] A="Training & implementation tools"
    B  entered values: B=79121.88052  fmt #,##0
[21] A="Administration of SMC medicines"
    B  entered values: B=231102.9336  fmt #,##0
[22] A="Supervision"
    B  entered values: B=122321.4663  fmt #,##0
[23] A="M&E"
    B  entered values: B=88466.56242  fmt #,##0
[24] A="Sub-total"
    B  =SUM(B18:B23)   <- as written in B24  fmt #,##0
        values: B=556025.3268
[26] A="Malaria Consortium operational costs"
[27] A="Travel & meetings"
    B  entered values: B=2030.248654  fmt #,##0
[28] A="Equipment & other operational costs"
    B  entered values: B=0  fmt #,##0
[29] A="Overheads" | C="Reduced compared with 2024 as a function of staff numbers; also expecting move to a smaller office during 2025"
    B  entered values: B=105353.3705  fmt #,##0
[30] A="Sub-total"
    B  =SUM(B27:B29)   <- as written in B30  fmt #,##0
        values: B=107383.6191
[32] A="Digitalisation"
[33] A="Staff & consultancies" | C="Scale-up of a digital tool tested at small scale in 2024 to all 10 health districts"
    B  entered values: B=0  fmt #,##0
[34] A="Other digitalisation costs"
    B  entered values: B=70000  fmt #,##0
[35] A="Sub-total"
    B  =SUM(B33:B34)   <- as written in B35  fmt #,##0
        values: B=70000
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
        values: B=1500168.458
[49] A="Management fee" | C="Management fee at 12%"
    B  =B47*0.12   <- as written in B49  fmt #,##0
        values: B=180020.2149
[51] A="TOTAL (incl. management fee)"
    B  =B47+B49   <- as written in B51  fmt #,##0
        values: B=1680188.673
```
