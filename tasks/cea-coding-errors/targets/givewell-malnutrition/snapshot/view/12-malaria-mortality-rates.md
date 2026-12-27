# Malaria mortality rates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Niger, Dakoro and Mirriah departments" | C="Nigeria, Katsina state"
[3] A="Annual malaria mortality rate in children under 5, 2019"
    B  =B8   <- as written in B3  fmt 0.00%
        values: B=0.003956746132
    C  entered values: C=0.00159  fmt 0.00%
[6] A="Annual malaria mortality rate in children under 5, Niger, Dakoro, 2019"
    B  entered values: B=0.00485  fmt 0.00%
[7] A="Annual malaria mortality rate in children under 5, Niger, Mirriah, 2019"
    B  entered values: B=0.00298  fmt 0.00%
[8] A="Annual malaria mortality rate in children under 5, weighted average of Dakoro and Mirriah, 2019"
    B  =AVERAGE.WEIGHTED(B6,Caseload!B4,B7,Caseload!B18)   <- Google-only formula recovered from the export wrapper, as in B8; the stored result is all the export keeps  fmt 0.00%
        values: B=0.003956746132
```
