# Coverage projection

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="2025-26" | C="2026-27"
[2] A="Target population for SMC (mean per cycle)" | D="Malaria Consortium, SMC Mozambique 2025/26-2026/27 Funding Request" [note]
    B  =1560000*1.034   <- as written in B2  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1613040
    C  =B2*1.034   <- as written in C2  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1667883.36
[4] A="Average coverage across cycles" | D="Assuming the same average coverage achieved during the 2023-24 campaign will be achieved during the 2025-26 campaign and that Malaria Consortium will be able to increase this modestly (by 5pp) by the 2026-27 campaign. See Table 4 of Malaria Consortium, 2024 SMC End-of-Round Mozambique Survey"
    B  =average(74.51,76.07,77.1,70.65)/100   <- as written in B4  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.745825
    C  =B4+5%   <- as written in C4  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.795825
[5] A="Number of cycles" | D="Malaria Consortium, SMC Mozambique 2025/26-2026/27 Funding Request" [note]
    B:C  entered values: B=4, C=4  fmt 0
[6] A="Person-months of coverage" | D="Calculation"
    B:C  =B4*B5*B2   <- as written in B6  fmt #,##0
        values: B=4812182.232, C=5309373.1
```
