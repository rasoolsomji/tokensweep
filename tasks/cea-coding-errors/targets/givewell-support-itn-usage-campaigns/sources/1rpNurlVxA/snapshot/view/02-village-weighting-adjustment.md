# Village weighting adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="AMF source:" | B="AMF, responses to GiveWell's questions, December 2020 (unpublished)"
[2] B="% hung" | C="% present not hung" | D="% missing" | E="% worn out"
[3] A="Unweighted"
    B:E  entered values: B=0.87, C=0.08, D=0.02, E=0.03  fmt 0%
[4] A="Weighted by village size"
    B:E  entered values: B=0.87, C=0.07, D=0.03, E=0.03  fmt 0%
[6] A="GiveWell calculations:"
[7] A="% present, unweighted"
    B  =B3+C3+E3   <- as written in B7  fmt 0%
        values: B=0.98
[8] A="% present, weighted"
    B  =B4+C4+E4   <- as written in B8  fmt 0%
        values: B=0.97
[9] A="Adjustment factor"
    B  =B8/B7   <- as written in B9  fmt 0%
        values: B=0.9897959184
```
