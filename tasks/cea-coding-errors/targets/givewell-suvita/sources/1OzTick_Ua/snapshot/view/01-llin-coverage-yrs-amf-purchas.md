# LLIN coverage yrs - AMF purchas

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Expected LLIN effective coverage years for Against Malaria Foundation (AMF) purchases including brand adjustments, 2018-2020"
[3] B="Net type"
[4] B="Reference LLINs" [note] | C="Generic LLINs" [note] | D="PBO Nets" [note] | E="Other Next Generation Nets" [note]
[5] A="Effective coverage years for reference net (PermaNet 2.0)" [note]
    B  ='LLIN - CTN comparison'!B39   <- as written in B5  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=2.270537106
    C  ='LLIN - CTN comparison'!B39   <- as written in C5  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=2.270537106
    D:E  =$B$5   <- as written in D5  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=2.270537106, E=2.270537106
[6] A="Adjustment to reference net coverage years" [note]
    B:E  entered values: B=0, C=-0.15, D=0, E=0  fmt 0.00%
[7] A="Estimated effective coverage years by brand"
    B:E  =B5*(1+B6)   <- as written in B7  fmt #,##0.00
        values: B=2.270537106, C=1.92995654, D=2.270537106, E=2.270537106
[8] A="AMF purchase volume, 2018-2020" [note]
    B:E  entered values: B=20484465, C=28928625, D=12040815, E=685100  fmt #,##0
[9] A="Percent of AMF purchase volume, 2018-2020"
    B:E  =B8/sum($B$8:$E$8)   <- as written in B9  fmt 0.00%
        values: B=0.3296555038, C=0.465546962, D=0.193772253, E=0.01102528114
[11] A="Weighted average of LLIN effective coverage years for an AMF distribution"
    B  =sumproduct(B7:E7,B9:E9)   <- as written in B11  fmt 0.00
        values: B=2.111980858
```
