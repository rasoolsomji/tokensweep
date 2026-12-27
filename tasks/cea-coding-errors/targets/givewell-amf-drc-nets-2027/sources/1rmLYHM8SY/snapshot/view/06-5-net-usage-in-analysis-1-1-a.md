# 5. Net usage in Analysis 1.1 (a

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Net usage in nets RCTs"
[3] A="Trial (from Pryce et al. Analysis 1.1, child ACM)" | B="Usage rate" | C="Meta-analysis weight" | D="Source"
[4] A="Nevill 1996" | D="Nevill 1996, p. 142" [note]
    B  =average(0.77,0.65)   <- as written in B4  fmt 0%
        values: B=0.71
    C  entered values: C=0.064
[5] A="Binka 1996" | D="Binka 1996 p. 151" [note]
    B  =average(0.97,0.65,0.72,0.5)   <- as written in B5  fmt 0%
        values: B=0.71
    C  entered values: C=0.146
[6] A="Phillips-Howard 2003" | D="Phillips-Howard et al. 2003, p. 24" [note]
    B  entered values: B=0.66  fmt 0%
    C  entered values: C=0.657
[7] A="Habluetzel 1996" | D="Habluetzel 1996, p. 859-60. Average usage rate over two years (see cell note)" [note]
    B  =average(0.78,0.59)   <- as written in B7  fmt 0%
        values: B=0.685
    C  entered values: C=0.132
[8] A="Smithuis 2013" | B="n/a" | D="The study does not appear to report on usage results." [note]
    C  entered values: C=0.001
[10] A="Straight average usage rate"
    B  =average(B4:B8)   <- as written in B10  fmt 0%
        values: B=0.69125
```
