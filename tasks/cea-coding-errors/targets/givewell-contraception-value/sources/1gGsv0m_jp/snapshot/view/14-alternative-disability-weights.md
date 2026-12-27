# Alternative Disability Weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Our best guess" | C="Grimes et al. 2016" [note] | D="Percent difference"
[2] A="Disability weight for unilateral clubfoot"
    B  ='Cost-effectiveness analysis (CE'!E24   <- as written in B2  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.17775
    C  entered values: C=0.231
    D  =(C2-B2)/B2   <- as written in D2  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.2995780591
[3] A="Disability weight for bilateral clubfoot"
    B  ='Cost-effectiveness analysis (CE'!E22   <- as written in B3  (pattern 1 of 2 in this row)
        values: B=0.237
    C  entered values: C=0.369
    D  =(C3-B3)/B3   <- as written in D3  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.5569620253
```
