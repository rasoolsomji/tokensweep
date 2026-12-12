# 3. Net usage in Analysis 1.2 (m

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Net usage in nets RCTs"
[3] A="Trial (from Pryce et al. Analysis 1.2, P falciparum uncomplicated episodes)" | B="Usage rate" | C="Meta-analysis weight" | D="Source"
[4] A="Henry 2005" | B="n/a" [note] | D="Henry et. al. 2005, p. 861" [note]
    C  entered values: C=0.0765  fmt 0.00
[5] A="Marbiah 1998" | B="n/a" [note] | D="Marbiah et. al. 1996, pp. 91-93" [note]
    C  entered values: C=0.3454  fmt 0.00
[6] A="Nevill 1996" | D="Nevill 1996, p. 142" [note]
    B  =average(0.77,0.65)   <- as written in B6  fmt 0%
        values: B=0.71
    C  entered values: C=0.2511  fmt 0.00
[7] A="Sexton 1990" | D="Sexton 1990, p. 14" [note]
    B  =average(0.7,0.73)   <- as written in B7  fmt 0%
        values: B=0.715
    C  entered values: C=0.2033  fmt 0.00
[8] A="Sochantha 2006" | D="Sochantha 2006, p. 1170" [note]
    B  entered values: B=0.87  fmt 0%
    C  entered values: C=0.1237  fmt 0.00
[9] A="Sochantha 2006 (adjusted for self-report bias)" [note] | D="n/a"
    B  =sum((0.715/0.85)*0.87)   <- as written in B9  fmt 0%
        values: B=0.7318235294
    C  entered values: C=0.12
[11] A="Straight average usage rate"
    B  =average(B4:B7, B9)   <- as written in B11  fmt 0%
        values: B=0.7189411765
```
