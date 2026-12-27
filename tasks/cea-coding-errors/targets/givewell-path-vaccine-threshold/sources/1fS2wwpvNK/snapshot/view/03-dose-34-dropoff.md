# Dose 34 dropoff

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Dose 1 coverage" | C="Dose 2 coverage" | D="Dose 3 coverage" | E="Dose 4 coverage (projected)" | F="Proportion of children who take dose 3 that take dose 4"
[2] A="Malawi"
    B:E  entered values: B=0.93, C=0.84, D=0.8, E=0.47  fmt 0%
    F  =E2/D2   <- as written in F2  fmt 0%
        values: F=0.5875
[3] A="Ghana"
    B:E  entered values: B=0.75, C=0.73, D=0.75, E=0.46  fmt 0%
    F  =E3/D3   <- as written in F3  fmt 0%
        values: F=0.6133333333
[4] A="Kenya"
    B:E  entered values: B=0.72, C=0.66, D=0.58, E=0.54  fmt 0%
    F  =E4/D4   <- as written in F4  fmt 0%
        values: F=0.9310344828
[5] A="Average"
    B:F  =AVERAGE(B2:B4)   <- as written in B5  fmt 0%
        values: B=0.8, C=0.7433333333, D=0.71, E=0.49, F=0.7106226054
[7] A="Source: Baral et al 2023, table 4"
[9] B="Dose 1 coverage" | C="Dose 2 coverage" | D="Dose 3 coverage" | E="Dose 4 coverage" | F="Proportion of children who take dose 3 that take dose 4"
[10] A="Malawi"
    B:E  entered values: B=0.72, C=0.68, D=0.63, E=0.35  fmt 0%
    F  =E10/D10   <- as written in F10  fmt 0%
        values: F=0.5555555556
[11] A="Ghana"
    B:E  entered values: B=0.88, C=0.82, D=0.75, E=0.55  fmt 0%
    F  =E11/D11   <- as written in F11  fmt 0%
        values: F=0.7333333333
[12] A="Kenya"
    B:E  entered values: B=0.82, C=0.78, D=0.7, E=0.35  fmt 0%
    F  =E12/D12   <- as written in F12  fmt 0%
        values: F=0.5
[13] A="Average"
    B:F  =AVERAGE(B10:B12)   <- as written in B13  fmt 0%
        values: B=0.8066666667, C=0.76, D=0.6933333333, E=0.4166666667, F=0.5962962963
[15] A="Source: Milligan et al 2024, table 23"
```
