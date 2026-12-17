# Comparison of 2022 and 2024 tar

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="2024 update" [note] | C="2021 estimate" [note] | D="Comparison"
[2] A="2022 R1"
    B:C  entered values: B=4608994, C=2584557  fmt #,##0
    D  =B2/C2   <- as written in D2  fmt 0%
        values: D=1.783282009
[3] A="2022 R2"
    B:C  entered values: B=4614215, C=2584557  fmt #,##0
    D  =B3/C3   <- as written in D3  fmt 0%
        values: D=1.785302085
[4] A="2023 R1"
    B:C  entered values: B=4616611, C=2584557  fmt #,##0
    D  =B4/C4   <- as written in D4  fmt 0%
        values: D=1.786229129
[5] A="2023 R2"
    B:C  entered values: B=4850354, C=2584557  fmt #,##0
    D  =B5/C5   <- as written in D5  fmt 0%
        values: D=1.876667452
[7]
    B  =(B3-B2)/B2   <- as written in B7  fmt 0.00%
        values: B=0.001132785159
[8]
    B  =(B4-B3)/B3   <- as written in B8  fmt 0.00%
        values: B=0.0005192649237
[9]
    B  =(B5-B4)/B4   <- as written in B9  fmt 0.00%
        values: B=0.0506308632
```
