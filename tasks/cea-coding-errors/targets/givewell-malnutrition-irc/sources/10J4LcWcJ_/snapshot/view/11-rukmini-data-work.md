# Rukmini data work

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="UNICEF/WHO" | C="Year of Data" | D="World Bank Data" | E="Year of Data" | F="Average"
[2] A="Burkina Faso"
    B,D  entered values: B=3344616, D=3408261  fmt #,##0
    C,E  entered values: C=2018, E=2019
    F  =average(B2,D2)   <- as written in F2  fmt #,##0
        values: F=3376438.5
[3] A="Chad" | C="2014-2015"
    B,D  entered values: B=2633013, D=2871725  fmt #,##0
    E  entered values: E=2019
    F  =average(B3,D3)   <- as written in F3  fmt #,##0
        values: F=2752369
[4] A="Ethiopia"
    B,D  entered values: B=16560830, D=16560834  fmt #,##0
    C,E  entered values: C=2019, E=2019
    F  =average(B4,D4)   <- as written in F4  fmt #,##0
        values: F=16560832
[5] A="Kenya"
    B,D  entered values: B=7034659, D=7009450  fmt #,##0
    C,E  entered values: C=2014, E=2019
    F  =average(B5,D5)   <- as written in F5  fmt #,##0
        values: F=7022054.5
[6] A="Mali"
    B,D  entered values: B=3460191, D=3532112  fmt #,##0
    C,E  entered values: C=2018, E=2019
    F  =average(B6,D6)   <- as written in F6  fmt #,##0
        values: F=3496151.5
[7] A="Nigeria"
    B,D  entered values: B=32917190, D=33409364  fmt #,##0
    C,E  entered values: C=2018, E=2019
    F  =average(B7,D7)   <- as written in F7  fmt #,##0
        values: F=33163277
[8] A="Somalia"
    B,D  entered values: B=2217124, D=2749175  fmt #,##0
    C,E  entered values: C=2009, E=2019
    F  =average(B8,D8)   <- as written in F8  fmt #,##0
        values: F=2483149.5
[9] A="South Sudan"
    B,D  entered values: B=1583166, D=1697855  fmt #,##0
    C,E  entered values: C=2010, E=2019
    F  =average(B9,D9)   <- as written in F9  fmt #,##0
        values: F=1640510.5
```
