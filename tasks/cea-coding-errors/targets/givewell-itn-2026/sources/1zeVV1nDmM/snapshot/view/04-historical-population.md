# Historical population

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Bleakley 2010: 1920 U.S. Census Population Age Distribution" [note]
[3] A="Percent of U.S. population under age 5, 1920" [note]
    B  entered values: B=0.109  fmt 0.0%
[4] A="Percent of U.S. population ages 5-9, 1920" [note]
    B  entered values: B=0.108  fmt 0.0%
[5] A="Percent of U.S. population ages 10-14, 1920" [note]
    B  entered values: B=0.101  fmt 0.0%
[6] A="Percent of U.S. population ages 0-14, 1920"
    B  =sum(B3:B5)   <- as written in B6  fmt 0.0%
        values: B=0.318
[7] A="Proportion of children 0-14 who are under 5, 1920s U.S."
    B  =B3/B6   <- as written in B7  fmt 0%
        values: B=0.3427672956
[9] A="Cutler 2010: 1950 Population Age Distribution of India" [note]
[10] A="Under-5 population in India, 1950 (millions)" [note]
    B  entered values: B=53.57
[11] A="Under-15 population in India, 1950 (millions)" [note]
    B  entered values: B=135.36
[12] A="Proportion of children 0-14 who are under 5, 1950s India"
    B  =B10/B11   <- as written in B12  fmt 0%
        values: B=0.3957594563
```
