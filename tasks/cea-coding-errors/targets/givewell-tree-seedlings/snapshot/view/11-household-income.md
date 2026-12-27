# Household Income

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country Income Data"
[2] A="Source: PovCalNet" [note] | B="Mean ($/Month)" | C="Median HH income" | D="Year of survey" | E="Inflation adjustment" [note] | F="Inflation adjusted monthly income" | G="Input: estimated mean household income for population served"
[3] A="Burundi"
    B:D  entered values: B=53.37, C=39.63, D=2013
    E  entered values: E=1.256  fmt 0.00
    F  =E3*B3   <- as written in F3  (pattern 1 of 2 in this row)  fmt 0.0
        values: F=67.03272
    G  =F3*$B$12   <- as written in G3  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=66.62178544
[4] A="Ethiopia"
    B:D  entered values: B=94.58, C=77.45, D=2015
    E  entered values: E=1.235  fmt 0.00
    F  =E4*B4   <- as written in F4  (pattern 1 of 2 in this row)  fmt 0.0
        values: F=116.8063
    G  =F4*$B$12   <- as written in G4  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=116.0902356
[5] A="Kenya"
    B:D  entered values: B=99.82, C=72.85, D=2015
    E  entered values: E=1.235  fmt 0.00
    F  =E5*B5   <- as written in F5  (pattern 1 of 2 in this row)  fmt 0.0
        values: F=123.2777
    G  =F5*$B$12   <- as written in G5  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=122.5219636
[6] A="Malawi"
    B:D  entered values: B=62.79, C=41.43, D=2016
    E  entered values: E=1.219  fmt 0.00
    F  =E6*B6   <- as written in F6  (pattern 1 of 2 in this row)  fmt 0.0
        values: F=76.54101
    G  =F6*$B$12   <- as written in G6  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=76.07178622
[7] A="Rwanda"
    B:D  entered values: B=77.17, C=51.85, D=2016
    E  entered values: E=1.219  fmt 0.00
    F  =E7*B7   <- as written in F7  (pattern 1 of 2 in this row)  fmt 0.0
        values: F=94.07023
    G  =F7*$B$12   <- as written in G7  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=93.49354583
[9] A="1AF Seedlings Program Income Compared with National Data"
[10] A="Kenya median household income - 1AF"
    B  =79.09   <- as written in B10  fmt 0
        values: B=79.09
[11] A="Kenya National Median Household Income - 2019"
    B  =(C5*1.079)   <- as written in B11  fmt 0
        values: B=78.60515
[12] A="Adjustment for diffences in population served"
    B  =B11/B10   <- as written in B12  fmt 0%
        values: B=0.9938696422
```
