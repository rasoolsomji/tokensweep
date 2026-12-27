# MVIP Coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Vaccination coverage"
[2] B="Dose 1 coverage" | C="Dose 2 coverage" | D="Dose 3 coverage" | E="Dose 4 coverage"
[3] A="Malawi"
    B:E  entered values: B=0.72, C=0.68, D=0.63, E=0.35  fmt 0%
[4] A="Ghana"
    B:E  entered values: B=0.88, C=0.82, D=0.75, E=0.55  fmt 0%
[5] A="Kenya"
    B:E  entered values: B=0.82, C=0.78, D=0.7, E=0.35  fmt 0%
[6] A="Average"
    B:E  =AVERAGE(B3:B5)   <- as written in B6  fmt 0%
        values: B=0.8066666667, C=0.76, D=0.6933333333, E=0.4166666667
[8] A="Source: Milligan et al 2024, table 23"
[10] B="Dropout rates"
[11] B="Dose 1 to Dose 2" | C="Dose 2 to Dose 3" | D="Dose 3 to Dose 4"
[12] A="Malawi"
    B:D  =1-C3/B3   <- as written in B12  fmt 0%
        values: B=0.05555555556, C=0.07352941176, D=0.4444444444
[13] A="Ghana"
    B:D  =1-C4/B4   <- as written in B13  fmt 0%
        values: B=0.06818181818, C=0.08536585366, D=0.2666666667
[14] A="Kenya"
    B:D  =1-C5/B5   <- as written in B14  fmt 0%
        values: B=0.0487804878, C=0.1025641026, D=0.5
[15] A="Average"
    B:D  =AVERAGE(B12:B14)   <- as written in B15  fmt 0%
        values: B=0.05750595385, C=0.08715312266, D=0.4037037037
```
