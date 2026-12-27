# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Charities" | C="Pessimistic" | D="Balanced" | E="Optimistic"
[3] B="Winning Start"
    C:E  ='Conventional Education Charitie'!B25   <- as written in C3
        values: C=4.347134395e-05, D=0.003432702941, E=0.05214116012
[4] B="Educational Initiatives"
    C:E  ='Conventional Education Charitie'!F25   <- as written in C4
        values: C=1.391083006e-05, D=0.001332804129, E=0.02502775686
[5] B="Salt iodization charities"
    C:E  ='Salt Iodization'!B27   <- as written in C5
        values: C=2.704883624e-05, D=0.00777469075, E=0.1104892039
```
