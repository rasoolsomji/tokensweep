# Source 2026 Budget

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, SMC Chad budget 2026-27"
[2] A="Budget item" | B="Jan-Dec 26" | C="Main cost drivers & budgeting assumptions"
[3] A="Malaria Consortium staff"
[4] A="Staff & consultancies" | C="Only 6 additional Project Officers (field-based) and 6 additional Finance Assistants needed - all core staff already covered by grant for 12 health districts"
    B  entered values: B=282887.6041  fmt #,##0
[5] A="Sub-total"
    B  =SUM(B4)   <- as written in B5  fmt #,##0
        values: B=282887.6041
[7] A="Medicines & freight"
[8] A="Medicines" | C="See Annex 4 for target population and number of cycles by district; 5% wastage, 5% buffer stock; average unit cost per blister and age band"
    B  entered values: B=982533.8343  fmt #,##0
[9] A="International freight & supply management" | C="7.5% of cost of SMC medicines"
    B  =B8*0.075   <- as written in B9  fmt #,##0
        values: B=73690.03757
[10] A="Sub-total"
    B  =SUM(B8:B9)   <- as written in B10  fmt #,##0
        values: B=1056223.872
[12] A="Country-level SMC commodities"
[13] A="Other SMC commodities" | C="Non-medical commodity costs in line with larger target population"
    B  entered values: B=14287.97219  fmt #,##0
[14] A="Supply management"
    B  entered values: B=30446.36339  fmt #,##0
[15] A="Sub-total"
    B  =SUM(B13:B14)   <- as written in B15  fmt #,##0
        values: B=44734.33558
[17] A="SMC delivery"
[18] A="Planning" | C="Implementation costs largely in line with increased target population; some economies of scale on community engagement, training and supervision line (i.e. some activities, especially at the higher levels of the health system are only needed once and are already covered by the grant for 12 districts) This budget assumes an increase in the allowances for communtiy distributors which were announced …"
    B  entered values: B=34215.69598  fmt #,##0
[19] A="Community engagement"
    B  entered values: B=78231.23302  fmt #,##0
[20] A="Training & implementation tools"
    B  entered values: B=235075.5958  fmt #,##0
[21] A="Administration of SMC medicines"
    B  entered values: B=1278245.974  fmt #,##0
[22] A="Supervision"
    B  entered values: B=370552.6942  fmt #,##0
[23] A="M&E"
    B  entered values: B=282667.1213  fmt #,##0
[24] A="Sub-total"
    B  =SUM(B18:B23)   <- as written in B24  fmt #,##0
        values: B=2278988.314
[26] A="Malaria Consortium operational costs"
[27] A="Travel & meetings" | C="Fairly frequent travel of N'Djamena based staff to support new health districts"
    B  entered values: B=18727.75135  fmt #,##0
[28] A="Equipment & other operational costs" | C="Primarily equipment for additional staff"
    B  entered values: B=17062.54806  fmt #,##0
[29] A="Overheads" | C="Only modest additional overheads expected over and above approved grant for 12 districts - increase primarily due to increased number of staff"
    B  entered values: B=52711.71904  fmt #,##0
[30] A="Sub-total"
    B  =SUM(B27:B29)   <- as written in B30  fmt #,##0
        values: B=88502.01845
[32] A="Digitalisation"
[33] A="Staff & consultancies" | C="Lump sum (5,000 per health district) for supporting operationalisation of a digital tool developed with Global Fund funding"
    B  entered values: B=0  fmt #,##0
[34] A="Other digitalisation costs"
    B  entered values: B=155000  fmt #,##0
[35] A="Sub-total"
    B  =SUM(B33:B34)   <- as written in B35  fmt #,##0
        values: B=155000
[37] A="External relations"
[38] A="Staff & consultancies" | C="No costs expected in addition to approved grant for 12 districts"
    B  entered values: B=0  fmt #,##0
[39] A="Other external relations costs"
    B  entered values: B=0  fmt #,##0
[40] A="Sub-total"
    B  =SUM(B38:B39)   <- as written in B40  fmt #,##0
        values: B=0
[42] A="TOTAL (excl. management fee)"
    B  =B30+B24+B15+B10+B5+B35+B40   <- as written in B42  fmt #,##0
        values: B=3906336.144
[44] A="Management fee" | C="Management fee at 12%"
    B  =B42*0.12   <- as written in B44  fmt #,##0
        values: B=468760.3373
[46] A="TOTAL (incl. management fee)"
    B  =B42+B44   <- as written in B46  fmt #,##0
        values: B=4375096.481
```
