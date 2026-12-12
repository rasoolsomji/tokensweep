# Source 2023 spending

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="From this sheet: https://docs.google.com/spreadsheets/d/1ifLoBUZNRJRH0CoZMrl3pvHwHd5LvPI2GIzi8TJADSQ/edit#gid=130140740"
[3] A="Location" | B="Year" [note] | C="Priority level" [note] | D="Line item cost" | E="Allocation of above-country costs" [note] | F="Allocation of research costs" [note] | G="Allocation of external relations costs" [note] | H="Overheads" | I="Total cost"
[4] A="Nigeria"
    B:C  entered values: B=2023, C=1
    D:I  entered values: D=40914011, E=602700, F=1808100, G=120540, H=5213442, I=48658794  fmt "$"#,##0
[5] A="Burkina Faso"
    B:C  entered values: B=2023, C=1
    D:I  entered values: D=9330192, E=137442, F=412326, G=27488, H=1188894, I=11096343  fmt "$"#,##0
[6] A="Chad"
    B:C  entered values: B=2023, C=1
    D:I  entered values: D=5385151, E=79328, F=237984, G=15866, H=686199, I=6404528  fmt "$"#,##0
[7] A="Mozambique"
    B:C  entered values: B=2023, C=1
    D:I  entered values: D=7205495, E=106143, F=318430, G=21229, H=918156, I=8569453  fmt "$"#,##0
[8] A="Togo"
    B:C  entered values: B=2023, C=1
    D:I  entered values: D=1478861, E=21785, F=65355, G=4357, H=188443, I=1758800  fmt "$"#,##0
[9] A="Uganda"
    B:C  entered values: B=2023, C=1
    D:I  entered values: D=1229450, E=18111, F=54333, G=3622, H=156662, I=1462177  fmt "$"#,##0
[11] A="Total"
    I  =SUM(I4:I9)   <- as written in I11  fmt "$"#,##0
        values: I=77950095
```
