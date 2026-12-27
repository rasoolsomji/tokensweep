# Morbidity effect size

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Relative risk of diarrhea with chlorination in randomized controlled trials"
    C  =C6   <- as written in C1  fmt 0.00000000000000
        values: C=0.737173913
[2] B="Diarrhea relative risk with chlorination" [note]
    C  entered values: C=0.69
[3] B="Effect size in blinded vs. unblinded trials with objective outcome (mortality)" [note]
    C  entered values: C=0.92
[4] B="Effect size in blinded vs. unblinded trials with subjective outcome" [note]
    C  entered values: C=0.78
[5] B="Adjustment for self-report bias" [note]
    C  =C4/C3   <- as written in C5  fmt 0.00
        values: C=0.847826087
[6] B="Diarrhea RR adjusted for self-report bias"
    C  =1-((1-C2)*C5)   <- as written in C6  fmt 0.00
        values: C=0.737173913
```
