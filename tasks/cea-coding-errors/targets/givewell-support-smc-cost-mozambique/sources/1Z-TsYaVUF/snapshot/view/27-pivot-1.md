# Pivot (1)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="USD @1.40" | D="The Nominal currency has transactions with UG currency so converted GBP to USD"
[2]
    C  =B2*1.4   <- as written in C2  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
        values: C=1709279.222
[3]
    C  =B3*1.4   <- as written in C3  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
        values: C=343304.066
[4]
    C  =B4*1.4   <- as written in C4  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
        values: C=299854.226
[5]
    C  =B5*1.4   <- as written in C5  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
        values: C=518882.364
[6]
    C  =B6*1.4   <- as written in C6  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
        values: C=321640.998
[7]
    C  =B7*1.4   <- as written in C7  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
        values: C=116517.198
[8]
    C  =B8*1.4   <- as written in C8  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
        values: C=166194.84
[9]
    C  =SUM(C2:C8)   <- as written in C9  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
        values: C=3475672.914
[11] B="Reseach"
    C  ='Research (1)'!L238   <- as written in C11  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
        values: C=220349.0849
[12] B="Communication"
    C  ='Comm & Advocacy (1)'!L77   <- as written in C12  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
        values: C=30833.18
[13] B="Total"
    C  =SUM(C9:C12)   <- as written in C13  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
        values: C=3726855.179
```
