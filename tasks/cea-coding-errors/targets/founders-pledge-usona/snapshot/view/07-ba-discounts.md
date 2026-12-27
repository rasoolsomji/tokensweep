# BA discounts

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="AG" | C="JH" | D="SC" | E="SH" | F="Median" [note]
[2] A="Griffiths et al. 2016 discount" [note]
    B,D:E  entered values: B=0.6, D=0.72, E=0.7  fmt 0.00
    C  entered values: C=0.8  fmt #,##0.00
    F  =median(B2:E2)   <- as written in F2  fmt 0.00
        values: F=0.71
[3] A="Carhart-Harris et al. 2018 discount" [note]
    B,D:E  entered values: B=0.8, D=0.82, E=0.8  fmt 0.00
    C  entered values: C=0.9  fmt #,##0.00
    F  =median(B3:E3)   <- as written in F3  fmt 0.00
        values: F=0.81
```
