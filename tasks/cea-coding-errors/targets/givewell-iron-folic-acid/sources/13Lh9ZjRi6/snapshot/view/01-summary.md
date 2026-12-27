# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value"
[2] A="Additional mg of bioavailability-adjusted elemental iron intake per week, iron fortification trials in GiveWell's meta-analysis"
    B  ='Iron fortification trials'!N19   <- as written in B2  fmt 0
        values: B=14.78223766
[3] A="Additional mg of bioavailability-adjusted iron intake per week, NaFeEDTA, India"
    B  ='Iron fortification trials'!I27   <- as written in B3  fmt 0
        values: B=20.71188
[4] A="% difference"
    B  =(B3-B2)/B2   <- as written in B4  fmt 0%
        values: B=0.4011329328
[7] A="Additional mg of bioavailability-adjusted iron intake per week, Low et al. supplementation trials"
    B  ='Iron supplementation trials'!N10   <- as written in B7  fmt 0
        values: B=332.45
[8] A="Additional mg of bioavailability-adjusted iron intake per week, iron supplementation program, India"
    B  ='Iron supplementation trials'!N11   <- as written in B8  fmt 0
        values: B=60
[9] A="% difference"
    B  =(B8-B7)/B7   <- as written in B9  fmt 0%
        values: B=-0.8195217326
```
