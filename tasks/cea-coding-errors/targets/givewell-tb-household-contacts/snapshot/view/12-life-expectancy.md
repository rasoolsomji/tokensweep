# Life expectancy

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: https://ghdx.healthdata.org/record/ihme-data/gbd-2019-life-tables-1950-2019"
[3] A="location_id" | B="location_name" | C="sex_id" | D="sex_name" | E="age_group_id" | F="age_group_name" | G="year_id" | H="measure_id" | I="measure_name" | J="metric_id" | K="metric_name" | L="val" | M="upper" | N="lower"
[4] B="India" | D="both" | F="<1 year" | I="Life expectancy" | K="Years"
    A,C,E,G:H,J  entered values: A=163, C=3, E=28, G=2019, H=26, J=5
    L:N  entered values: L=70.766889, M=72.2089217, N=69.2892387  fmt 0.0
[5] B="India" | D="both" | F="1 to 4" | I="Life expectancy" | K="Years"
    A,C,E,G:H,J  entered values: A=163, C=3, E=5, G=2019, H=26, J=5
    L:N  entered values: L=72.0302727, M=73.4851263, N=70.5606401  fmt 0.0
```
