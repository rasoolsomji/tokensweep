# Coverage projection

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    B:C  entered values: B=2025, C=2026
[2] A="Target population for SMC (mean per cycle)" | D="See "Source: Chad SMC target population 2025" and "Source: Chad SMC target population 2026" tabs"
    B  ='Source Chad SMC target populati'!F13   <- as written in B2  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=276546.732
    C  =Sheet33!F13   <- as written in C2  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=286502.4144
[4] A="Average coverage across cycles" | D="Assuming the same coverage achieved in 2023 across 30 districts will be achieved in the 10 districts Malaria Consortium is targeting in 2025 and 2026. See 2024 coverage analysis in this spreadsheet."
    B:C  entered values: B=0.942, C=0.942  fmt 0.0%
[5] A="Number of cycles" | D="Malaria Consortium proposal (unpublished)"
    B:C  entered values: B=4, C=4  fmt 0
[6] A="Person-months of coverage" | D="Calculation"
    B:C  =B4*B5*B2   <- as written in B6  fmt #,##0
        values: B=1042028.086, C=1079541.097
```
