# Regional burden

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source" [note] | B="Somalia Banadir, Gedo, Lower Shabelle"
[2] A="Acute malnutrition phase"
[3] A="National average, acute malnutrition phase classification" | C="Rough guess based on eyeballing the chart"
    B  =3.5   <- as written in B3
        values: B=3.5
[4] A="Regional average, acute malnutrition phase classification" | C="Rough guess based on eyeballing the chart"
    B  =sum(3,4,4,4)/4   <- as written in B4
        values: B=3.75
[5] A="EV adjustment to all-cause mortality rate for regional burden" | C="Rough guess"
    B  entered values: B=0.1  fmt 0%
```
