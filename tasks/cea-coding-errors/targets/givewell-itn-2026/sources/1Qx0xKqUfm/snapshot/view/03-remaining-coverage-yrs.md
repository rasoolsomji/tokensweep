# Remaining coverage yrs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="1 (0-12 mos)" | C="2 (13-24 mos)" | D="3 (25-36 mos)" | E="4 (37-48 mos)" | F="5 (49-60 mos)" | G="6 (61-72 mos)"
[3] A="Expected equivalent coverage years per person provided during period (PermaNet 2.0)" [note]
    B:G  entered values: B=0.98, C=0.77, D=0.52, E=0.22, F=0.07, G=0.01  fmt 0.00
[5] A="Expected coverage years over a 3-year distribution"
    B  =sum(B3:D3)   <- as written in B5  fmt 0.00
        values: B=2.27
[6] A="Expected coverage years remaining at end of a 3-year distribution"
    B  =sum(E3:G3)   <- as written in B6  fmt 0.00
        values: B=0.3
[7] A="Percentage of coverage years remaining at end of a 3-year distribution"
    B  =B6/B5   <- as written in B7  fmt 0.0%
        values: B=0.1321585903
[8] A="Expected coverage years over a 4-year distribution"
    B  =sum(B3:E3)   <- as written in B8  fmt 0.00
        values: B=2.49
[9] A="Expected coverage years remaining at end of a 4-year distribution"
    B  =sum(F3:G3)   <- as written in B9  fmt 0.00
        values: B=0.08
[10] A="Percentage of coverage years remaining at end of a 4-year distribution"
    B  =B9/B8   <- as written in B10  fmt 0.0%
        values: B=0.03212851406
```
