# Coverage projection

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    B:D  entered values: B=2025, C=2026, D=2027
[2] A="Target population for SMC (mean per cycle)" | E="Malaria Consortium, Côte d'Ivoire SMC Funding Request for 2025-2027 (unpublished)" [note]
    B  entered values: B=199000  fmt #,##0
    C:D  =B2*1.029   <- as written in C2  fmt #,##0
        values: C=204771, D=210709.359
[4] A="Average coverage across cycles" | E="Rough guess"
    B:D  entered values: B=0.7, C=0.75, D=0.8  fmt 0.0%
[5] A="Number of cycles" | E="Malaria Consortium, Côte d'Ivoire SMC Funding Request for 2025-2027 (unpublished)" [note]
    B:D  entered values: B=4, C=5, D=5  fmt 0
[6] A="Person-months of coverage" | E="Calculation"
    B:D  =B4*B5*B2   <- as written in B6  fmt #,##0
        values: B=557200, C=767891.25, D=842837.436
```
