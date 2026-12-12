# Sheet33

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, Chad SMC target population 2025-2026"
[2] A="Region" | B="Health district" | C="Number of cycles" | D="2026 population 3-<12 months" [note] | E="2026 population 12-59 months" | F="Total 2026 target population" | G="% of target population"
[3] A="Bahr el Ghazal" | B="Chaddra"
    C  entered values: C=4
    D:E  ='Source Chad SMC target populati'!D3*1.036   <- as written in D3  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=4581.900624, E=18337.26216
    F  =SUM(D3:E3)   <- as written in F3  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=22919.16278
    G  =F3/$F$13   <- as written in G3  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.07999640365
[4] B="Michemiré"
    C  entered values: C=4
    D:E  ='Source Chad SMC target populati'!D4*1.036   <- as written in D4  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=2516.342472, E=10136.20742
    F  =SUM(D4:E4)   <- as written in F4  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=12652.5499
    G  =F4/$F$13   <- as written in G4  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.04416210567
[5] B="Moussoro"
    C  entered values: C=4
    D:E  ='Source Chad SMC target populati'!D5*1.036   <- as written in D5  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=9618.878752, E=38643.48583
    F  =SUM(D5:E5)   <- as written in F5  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=48262.36458
    G  =F5/$F$13   <- as written in G5  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1684536052
[6] B="Salal"
    C  entered values: C=4
    D:E  ='Source Chad SMC target populati'!D6*1.036   <- as written in D6  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=2453.554656, E=9734.79472
    F  =SUM(D6:E6)   <- as written in F6  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=12188.34938
    G  =F6/$F$13   <- as written in G6  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.04254187318
[7] A="Mayo Kebbi Est" | B="Biliam-Oursi"
    C  entered values: C=4
    D:E  ='Source Chad SMC target populati'!D7*1.036   <- as written in D7  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=3847.229512, E=16723.56162
    F  =SUM(D7:E7)   <- as written in F7  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=20570.79114
    G  =F7/$F$13   <- as written in G7  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.07179971304
[8] B="Bongor"
    C  entered values: C=4
    D:E  ='Source Chad SMC target populati'!D8*1.036   <- as written in D8  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=13479.52446, E=56406.53463
    F  =SUM(D8:E8)   <- as written in F8  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=69886.0591
    G  =F8/$F$13   <- as written in G8  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2439283426
[9] B="Gam"
    C  entered values: C=4
    D:E  ='Source Chad SMC target populati'!D9*1.036   <- as written in D9  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=3960.998888, E=16807.81536
    F  =SUM(D9:E9)   <- as written in F9  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=20768.81425
    G  =F9/$F$13   <- as written in G9  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.07249088736
[10] B="Guelendeng"
    C  entered values: C=4
    D:E  ='Source Chad SMC target populati'!D10*1.036   <- as written in D10  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=8865.42496, E=37522.42816
    F  =SUM(D10:E10)   <- as written in F10  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=46387.85312
    G  =F10/$F$13   <- as written in G10  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1619108629
[11] B="Katoa"
    C  entered values: C=4
    D:E  ='Source Chad SMC target populati'!D11*1.036   <- as written in D11  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=2546.39476, E=10859.07228
    F  =SUM(D11:E11)   <- as written in F11  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=13405.46704
    G  =F11/$F$13   <- as written in G11  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.04679006657
[12] B="Moulkou"
    C  entered values: C=4
    D:E  ='Source Chad SMC target populati'!D12*1.036   <- as written in D12  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=3837.0332, E=15623.96987
    F  =SUM(D12:E12)   <- as written in F12  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=19461.00307
    G  =F12/$F$13   <- as written in G12  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.06792613988
[13] A="TOTAL"
    D:F  =SUM(D3:D12)   <- as written in D13  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=55707.28229, E=230795.1321, F=286502.4144
    G  =F13/$F$13   <- as written in G13  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
```
