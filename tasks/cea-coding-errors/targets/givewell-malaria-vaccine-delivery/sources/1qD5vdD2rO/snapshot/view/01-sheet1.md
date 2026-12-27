# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Burkina Faso" | C="DRC" | D="Mozambique" | E="Nigeria" | F="Uganda" | H="Low-income threshold" [note] | I="eligibility for Gavi support" [note]
[2] A="Gross National Income per capita, 2023"
    B:F,H:I  entered values: B=850, C=660, D=530, E=1930, F=980, H=1085, I=1730  fmt "$"#,##0.00
    G  EMPTY (no value, no formula)
[3] A="Expected cost per dose to country government" [note] | E="35% per dose" [note]
    B:D,F  entered values: B=0.2, C=0.2, D=0.2, F=0.2  fmt "$"#,##0.00
[5] A="Overview of Gavi's co-financing policy"
```
