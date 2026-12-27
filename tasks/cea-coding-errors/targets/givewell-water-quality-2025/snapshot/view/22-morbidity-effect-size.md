# Morbidity effect size

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Relative risk of diarrhea with chlorination in randomized controlled trials"
[3] A="Diarrhea relative risk with chlorination" [note]
    B  entered values: B=0.69
[4] A="Effect size in blinded vs. unblinded trials with objective outcome (mortality)" [note]
    B  entered values: B=0.92
[5] A="Effect size in blinded vs. unblinded trials with subjective outcome" [note]
    B  entered values: B=0.78
[6] A="Adjustment for self-report bias" [note]
    B  =B5/B4   <- as written in B6  fmt 0.00
        values: B=0.847826087
[7] A="Diarrhea RR adjusted for self-report bias"
    B  =1-((1-B3)*B6)   <- as written in B7  fmt 0.00
        values: B=0.737173913
```
