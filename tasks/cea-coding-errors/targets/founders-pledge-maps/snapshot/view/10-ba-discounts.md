# BA discounts

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="AG" | C="JH" | D="SC" | E="SH" | F="Median" [note]
[2]
    A  =hyperlink("https://www.thelancet.com/journals/lanpsy/article/PIIS2215-0366(18)30135-4/fulltext","Mithoefer et al. 2018 discount")   <- as written in A2  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=Mithoefer et al. 2018 discount
    B:E  entered values: B=0.7, C=0.9, D=0.77, E=0.6  fmt 0.00
    F  =median(B2:E2)   <- as written in F2  (pattern 2 of 2 in this row)  fmt 0.00
        values: F=0.735
[3]
    A  =hyperlink("https://journals.sagepub.com/doi/pdf/10.1177/0269881118806297?utm_source=share&utm_medium=ios_app","Ot'alora et al. 2018 discount")   <- as written in A3  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=Ot'alora et al. 2018 discount
    B:E  entered values: B=0.65, C=0.85, D=0.7, E=0.6  fmt 0.00
    F  =median(B3:E3)   <- as written in F3  (pattern 2 of 2 in this row)  fmt 0.00
        values: F=0.675
```
