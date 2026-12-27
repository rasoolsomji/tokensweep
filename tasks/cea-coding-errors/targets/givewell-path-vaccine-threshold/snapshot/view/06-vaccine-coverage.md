# Vaccine coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="MVIP coverage"
[2] B="Malawi" | G="Jan-Sept 2023"
    D:F  entered values: D=2020, E=2021, F=2022
[3] C="Penta-3"
    D:G  entered values: D=0.95, E=0.97, F=0.95, G=0.92  fmt 0%
[4] C="RTS,S-1"
    D:G  entered values: D=0.88, E=0.93, F=0.9, G=0.86  fmt 0%
[5] C="RTS,S-3"
    D:G  entered values: D=0.73, E=0.81, F=0.76, G=0.74  fmt 0%
[6] C="RTS,S-4" | D="--"
    E:G  entered values: E=0.49, F=0.5, G=0.47  fmt 0%
[7] B="RTS,S-3 coverage as a percentage of Penta-3 coverage"
    D:G  =D5/D3   <- as written in D7  fmt 0%
        values: D=0.7684210526, E=0.8350515464, F=0.8, G=0.8043478261
[9] B="Ghana" | G="Jan-Sept 2023"
    D:F  entered values: D=2020, E=2021, F=2022
[10] C="Penta-3"
    D:G  entered values: D=0.92, E=0.92, F=0.91, G=0.94  fmt 0%
[11] C="RTS,S-1"
    D:G  entered values: D=0.71, E=0.76, F=0.77, G=0.82  fmt 0%
[12] C="RTS,S-3"
    D:G  entered values: D=0.66, E=0.74, F=0.74, G=0.81  fmt 0%
[13] C="RTS,S-4" | D="--"
    E:G  entered values: E=0.47, F=0.53, G=0.83  fmt 0%
[14] B="RTS,S-3 coverage as a percentage of Penta-3 coverage"
    D:G  =D12/D10   <- as written in D14  fmt 0%
        values: D=0.7173913043, E=0.8043478261, F=0.8131868132, G=0.8617021277
[16] B="Kenya" | G="Jan-Sept 2023"
    D:F  entered values: D=2020, E=2021, F=2022
[17] C="Penta-3"
    D:G  entered values: D=0.72, E=0.87, F=0.87, G=0.87  fmt 0%
[18] C="RTS,S-1"
    D:G  entered values: D=0.69, E=0.82, F=0.83, G=0.85  fmt 0%
[19] C="RTS,S-3"
    D:G  entered values: D=0.6, E=0.67, F=0.72, G=0.79  fmt 0%
[20] C="RTS,S-4" | D="--"
    E:G  entered values: E=0.29, F=0.36, G=0.52  fmt 0%
[21] B="RTS,S-3 coverage as a percentage of Penta-3 coverage"
    D:G  =D19/D17   <- as written in D21  fmt 0%
        values: D=0.8333333333, E=0.7701149425, F=0.8275862069, G=0.908045977
[23] B="Source: PATH, Approach to staged malaria vaccine introduction acceleration support, 2023 (unpublished)"
[24] B="Implementation started in April 2019 in Malawi, May 2019 in Ghana, and Sept 2019 in Kenya."
```
