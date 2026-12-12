# GuineaBissau

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="GUINEA BISSAU COVERAGE SUMMARY"
[2] A="Region (GABU)" | B="Targets" | C="Received SP +AQ"
[3] B="TARGET" | C:D="Treated" | E="Total treated" | F="Coverage"
[4] B="3- 59 M" | C="3-11 M" | D="12-59 M"
[6] A="Total Cycle 1"
    B:D  entered values: B=43784, C=6952, D=31935  fmt #,##0
    E  =C6+D6   <- as written in E6  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=38887
    F  =E6/B6   <- as written in F6  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8881554906
[8] A="Total Cycle 2"
    B:D  entered values: B=43784, C=7360, D=31967  fmt #,##0
    E  =C8+D8   <- as written in E8  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=39327
    F  =E8/B8   <- as written in F8  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8982048237
[10] A="Total Cycle 3"
    B:D  entered values: B=43784, C=7197, D=31336  fmt #,##0
    E  =C10+D10   <- as written in E10  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=38533
    F  =E10/B10   <- as written in F10  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8800703453
[12] A="Total Cycle 4"
    B:D  entered values: B=43784, C=6957, D=31709  fmt #,##0
    E  =C12+D12   <- as written in E12  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=38666
    F  =E12/B12   <- as written in F12  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8831079847
```
