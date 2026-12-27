# GBD 2023 India population estim

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Measure" | B="Metric" | C="Location" | D="Age" | E="Sex" | F="Year" | G="Value" | H="Upper" | I="Lower"
[2] A="Population" | B="Number" | C="India" | D="All ages" | E="Both sexes"
    F  entered values: F=2023
    G:I  entered values: G=1443385122, H=1646257771, I=1228006826  fmt #,##0.00
[3] A="Population" | B="Number" | C="India" | D="<20 years" | E="Both sexes"
    F  entered values: F=2023
    G:I  entered values: G=496553195.5, H=566345422.4, I=422458777.1  fmt #,##0.00
[6] F="% of population under 20"
    G  =G3/G2   <- as written in G6  fmt 0%
        values: G=0.3440198931
[7] F="% of population 20 and above"
    G  =1-G6   <- as written in G7  fmt 0%
        values: G=0.6559801069
```
