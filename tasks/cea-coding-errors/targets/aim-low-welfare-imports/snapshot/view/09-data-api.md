# Data - API

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | B="API - Full" | C="API - Farmed Animals" | D="API - Full (no)" | E="API - Farmed Animals (no)" | F="GDP Per Capita"
[2] A="Algeria" | B="F" | C="G"
    D:E  =COLUMN(INDIRECT(B2&"1"))   <- as written in D2
        values: D=6, E=7
    F  entered values: F=3310
[3] A="Argentina" | B="E" | C="F"
    D:E  =COLUMN(INDIRECT(B3&"1"))   <- as written in D3
        values: D=5, E=6
    F  entered values: F=8442
[4] A="Australia" | B="D" | C="E"
    D:E  =COLUMN(INDIRECT(B4&"1"))   <- as written in D4
        values: D=4, E=5
    F  entered values: F=51812
[5] A="Austria" | B:C="B"
    D:E  =COLUMN(INDIRECT(B5&"1"))   <- as written in D5
        values: D=2, E=2
    F  entered values: F=48105
[6] A="Azerbaijan" | B:C="G"
    D:E  =COLUMN(INDIRECT(B6&"1"))   <- as written in D6
        values: D=7, E=7
    F  entered values: F=4214
[7] A="Belarus" | B="F" | C="G"
    D:E  =COLUMN(INDIRECT(B7&"1"))   <- as written in D7
        values: D=6, E=7
    F  entered values: F=6411
[8] A="Brazil" | B:C="D"
    D:E  =COLUMN(INDIRECT(B8&"1"))   <- as written in D8
        values: D=4, E=4
    F  entered values: F=6797
[9] A="Canada" | B:C="D"
    D:E  =COLUMN(INDIRECT(B9&"1"))   <- as written in D9
        values: D=4, E=4
    F  entered values: F=43242
[10] A="Chile" | B="D" | C="F"
    D:E  =COLUMN(INDIRECT(B10&"1"))   <- as written in D10
        values: D=4, E=6
    F  entered values: F=13232
[11] A="China" | B="E" | C="G"
    D:E  =COLUMN(INDIRECT(B11&"1"))   <- as written in D11
        values: D=5, E=7
    F  entered values: F=10500
[12] A="Colombia" | B="D" | C="E"
    D:E  =COLUMN(INDIRECT(B12&"1"))   <- as written in D12
        values: D=4, E=5
    F  entered values: F=5333
[13] A="Denmark" | B="B" | C="C"
    D:E  =COLUMN(INDIRECT(B13&"1"))   <- as written in D13
        values: D=2, E=3
    F  entered values: F=60909
[14] A="Egypt" | B="F" | C="G"
    D:E  =COLUMN(INDIRECT(B14&"1"))   <- as written in D14
        values: D=6, E=7
    F  entered values: F=3548
[15] A="Ethiopia" | B="F" | C="G"
    D:E  =COLUMN(INDIRECT(B15&"1"))   <- as written in D15
        values: D=6, E=7
    F  entered values: F=936
[16] A="France" | B="C" | C="D"
    D:E  =COLUMN(INDIRECT(B16&"1"))   <- as written in D16
        values: D=3, E=4
    F  entered values: F=38625
[17] A="Germany" | B="C" | C="D"
    D:E  =COLUMN(INDIRECT(B17&"1"))   <- as written in D17
        values: D=3, E=4
    F  entered values: F=45724
[18] A="India" | B="C" | C="E"
    D:E  =COLUMN(INDIRECT(B18&"1"))   <- as written in D18
        values: D=3, E=5
    F  entered values: F=1901
[19] A="Indonesia" | B="E" | C="F"
    D:E  =COLUMN(INDIRECT(B19&"1"))   <- as written in D19
        values: D=5, E=6
    F  entered values: F=3870
[20] A="Iran" | B:C="G"
    D:E  =COLUMN(INDIRECT(B20&"1"))   <- as written in D20
        values: D=7, E=7
    F  entered values: F=2283
[21] A="Italy" | B="C" | C="D"
    D:E  =COLUMN(INDIRECT(B21&"1"))   <- as written in D21
        values: D=3, E=4
    F  entered values: F=31676
[22] A="Japan" | B="E" | C="G"
    D:E  =COLUMN(INDIRECT(B22&"1"))   <- as written in D22
        values: D=5, E=7
    F  entered values: F=40113
[23] A="Kenya" | B="D" | C="F"
    D:E  =COLUMN(INDIRECT(B23&"1"))   <- as written in D23
        values: D=4, E=6
    F  entered values: F=1838
[24] A="Korea" | B:C="D"
    D:E  =COLUMN(INDIRECT(B24&"1"))   <- as written in D24
        values: D=4, E=4
    F  entered values: F=31489
[25] A="Malaysia" | B="C" | C="F"
    D:E  =COLUMN(INDIRECT(B25&"1"))   <- as written in D25
        values: D=3, E=6
    F  entered values: F=10402
[26] A="Mexico" | B="C" | C="D"
    D:E  =COLUMN(INDIRECT(B26&"1"))   <- as written in D26
        values: D=3, E=4
    F  entered values: F=8347
[27] A="Morocco" | B="F" | C="G"
    D:E  =COLUMN(INDIRECT(B27&"1"))   <- as written in D27
        values: D=6, E=7
    F  entered values: F=3009
[28] A="Myanmar" | B="F" | C="G"
    D:E  =COLUMN(INDIRECT(B28&"1"))   <- as written in D28
        values: D=6, E=7
    F  entered values: F=1400
[29] A="Netherlands" | B="B" | C="C"
    D:E  =COLUMN(INDIRECT(B29&"1"))   <- as written in D29
        values: D=2, E=3
    F  entered values: F=52304
[30] A="New Zealand" | B:C="C"
    D:E  =COLUMN(INDIRECT(B30&"1"))   <- as written in D30
        values: D=3, E=3
    F  entered values: F=41972
[31] A="Niger" | B="E" | C="G"
    D:E  =COLUMN(INDIRECT(B31&"1"))   <- as written in D31
        values: D=5, E=7
    F  entered values: F=555
[32] A="Nigeria" | B="E" | C="G"
    D:E  =COLUMN(INDIRECT(B32&"1"))   <- as written in D32
        values: D=5, E=7
    F  entered values: F=2097
[33] A="Pakistan" | B="E" | C="G"
    D:E  =COLUMN(INDIRECT(B33&"1"))   <- as written in D33
        values: D=5, E=7
    F  entered values: F=1194
[34] A="Peru" | B="D" | C="G"
    D:E  =COLUMN(INDIRECT(B34&"1"))   <- as written in D34
        values: D=4, E=7
    F  entered values: F=6127
[35] A="Philippines" | B="D" | C="E"
    D:E  =COLUMN(INDIRECT(B35&"1"))   <- as written in D35
        values: D=4, E=5
    F  entered values: F=3299
[36] A="Poland" | B:C="C"
    D:E  =COLUMN(INDIRECT(B36&"1"))   <- as written in D36
        values: D=3, E=3
    F  entered values: F=15656
[37] A="Romania" | B="D" | C="F"
    D:E  =COLUMN(INDIRECT(B37&"1"))   <- as written in D37
        values: D=4, E=6
    F  entered values: F=12896
[38] A="Russia" | B="D" | C="G"
    D:E  =COLUMN(INDIRECT(B38&"1"))   <- as written in D38
        values: D=4, E=7
    F  entered values: F=10127
[39] A="South Africa" | B:C="E"
    D:E  =COLUMN(INDIRECT(B39&"1"))   <- as written in D39
        values: D=5, E=5
    F  entered values: F=5091
[40] A="Spain" | B="C" | C="D"
    D:E  =COLUMN(INDIRECT(B40&"1"))   <- as written in D40
        values: D=3, E=4
    F  entered values: F=27057
[41] A="Sweden" | B:C="B"
    D:E  =COLUMN(INDIRECT(B41&"1"))   <- as written in D41
        values: D=2, E=2
    F  entered values: F=51926
[42] A="Switzerland" | B="B" | C="C"
    D:E  =COLUMN(INDIRECT(B42&"1"))   <- as written in D42
        values: D=2, E=3
    F  entered values: F=86602
[43] A="Tanzania" | B:C="D"
    D:E  =COLUMN(INDIRECT(B43&"1"))   <- as written in D43
        values: D=4, E=4
    F  entered values: F=1077
[44] A="Thailand" | B="D" | C="F"
    D:E  =COLUMN(INDIRECT(B44&"1"))   <- as written in D44
        values: D=4, E=6
    F  entered values: F=7189
[45] A="Turkey" | B="D" | C="E"
    D:E  =COLUMN(INDIRECT(B45&"1"))   <- as written in D45
        values: D=4, E=5
    F  entered values: F=8538
[46] A="Ukraine" | B:C="E"
    D:E  =COLUMN(INDIRECT(B46&"1"))   <- as written in D46
        values: D=5, E=5
    F  entered values: F=3727
[47] A="United Kingdom" | B="B" | C="D"
    D:E  =COLUMN(INDIRECT(B47&"1"))   <- as written in D47
        values: D=2, E=4
    F  entered values: F=40285
[48] A="Uruguay" | B="D" | C="F"
    D:E  =COLUMN(INDIRECT(B48&"1"))   <- as written in D48
        values: D=4, E=6
    F  entered values: F=15438
[49] A="USA" | B="D" | C="E"
    D:E  =COLUMN(INDIRECT(B49&"1"))   <- as written in D49
        values: D=4, E=5
    F  entered values: F=63544
[50] A="Venezuela" | B="E" | C="G"
    D:E  =COLUMN(INDIRECT(B50&"1"))   <- as written in D50
        values: D=5, E=7
    F  entered values: F=16056
[51] A="Vietnam" | B="F" | C="G"
    D:E  =COLUMN(INDIRECT(B51&"1"))   <- as written in D51
        values: D=6, E=7
    F  entered values: F=2786
```
