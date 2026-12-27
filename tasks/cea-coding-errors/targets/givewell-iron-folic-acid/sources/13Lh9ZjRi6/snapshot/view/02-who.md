# WHO

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Iron compound" | B="Amount of iron compound to be added (mg/kg) at 150–300 g/day wheat flour consumption" | C="Absorption adjustment, relative to NaFeEDTA in wheat flour"
[2] A="NaFeEDTA"
    B  entered values: B=20
    C  =$B$2/B2   <- as written in C2
        values: C=1
[3] A="Ferrous sulfate"
    B  entered values: B=30
    C  =$B$2/B3   <- as written in C3  fmt 0.00
        values: C=0.6666666667
[4] A="Ferrous fumarate"
    B  entered values: B=30
    C  =$B$2/B4   <- as written in C4  fmt 0.00
        values: C=0.6666666667
[5] A="Electrolytic iron"
    B  entered values: B=60
    C  =$B$2/B5   <- as written in C5  fmt 0.00
        values: C=0.3333333333
[9] A="Source:" | B="WHO guideline: Fortification of wheat flour with vitamins and minerals as a public health strategy" [note]
[11] A="These guidelines are included as a sense-check, but are not directly used in other calculations."
```
