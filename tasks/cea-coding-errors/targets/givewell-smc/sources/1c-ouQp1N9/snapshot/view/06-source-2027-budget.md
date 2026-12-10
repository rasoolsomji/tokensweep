# Source 2027 budget

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, Côte d'Ivoire SMC budget proposal for 2025-2027"
[2] A="Budget item" | B="Jan-Dec 27" | C="Notes"
[3] A="Staff"
[4] A="Staff & consultancies" | C="Management, technical/M&E, finance, operations and admin staff"
    B  entered values: B=237621.2407  fmt #,##0
[5] A="Sub-total"
    B  =SUM(B4)   <- as written in B5  fmt #,##0
        values: B=237621.2407
[7] A="Medicines & freight"
[8] A="Medicines" | C="SPAQ cost including 10% buffer"
    B  entered values: B=298095.7149  fmt #,##0
[9] A="International freight & supply management" | C="International freight and importation costs"
    B  entered values: B=24169.92283  fmt #,##0
[10] A="Sub-total"
    B  =SUM(B8:B9)   <- as written in B10  fmt #,##0
        values: B=322265.6377
[12] A="Country-level SMC commodities"
[13] A="Other SMC commodities" | C="Visibility materials and commodities for use by community distributors (bags, pens, chalk etc.)"
    B  entered values: B=21422.23519  fmt #,##0
[14] A="Supply management" | C="Last-mile distribution and reverse logistics"
    B  entered values: B=5000  fmt #,##0
[15] A="Sub-total"
    B  =SUM(B13:B14)   <- as written in B15  fmt #,##0
        values: B=26422.23519
[17] A="SMC delivery"
[18] A="Planning" | C="Macro- and micro-level planning meetings"
    B  entered values: B=13177.16049  fmt #,##0
[19] A="Community engagement" | C="Sensitisation meetings, radio/TV spots"
    B  entered values: B=51527.70833  fmt #,##0
[20] A="Training & implementation tools" | C="Training-of-trainers at national and district level; training of health facility workers; training of supervisors; training of community distributors; training of town announcers Printing of training materials"
    B  entered values: B=40660.91935  fmt #,##0
[21] A="Administration of SMC medicines" | C="Allowances for community distributors, health workers and town criers Data synchronisation and device management"
    B  entered values: B=284022.7778  fmt #,##0
[22] A="Supervision" | C="Allowances for field supervisors Allowances and transport for district and central-level supervisors"
    B  entered values: B=33578.93519  fmt #,##0
[23] A="M&E" | C="End-of-cycle review meetings; end-of-cycle & end-of-round household surveys"
    B  entered values: B=60085.59414  fmt #,##0
[24] A="Sub-total"
    B  =SUM(B18:B23)   <- as written in B24  fmt #,##0
        values: B=483053.0953
[26] A="Malaria Consortium operational costs"
[27] A="Travel & meetings" | C="Flights and per diems for domestic travel between Abidjan and SMC areas"
    B  entered values: B=42944  fmt #,##0
[28] A="Equipment" | C="Office equipment, IT equipment"
    B  entered values: B=6420  fmt #,##0
[29] A="Overheads" | C="Office running costs and other operational costs"
    B  entered values: B=210183.1451  fmt #,##0
[30] A="Sub-total"
    B  =SUM(B27:B29)   <- as written in B30  fmt #,##0
        values: B=259547.1451
[32] A="TOTAL"
    B  =B30+B24+B15+B10+B5   <- as written in B32  fmt #,##0
        values: B=1328909.354
```
