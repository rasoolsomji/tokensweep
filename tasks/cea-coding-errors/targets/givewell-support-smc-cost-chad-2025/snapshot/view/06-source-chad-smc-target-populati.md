# Source Chad SMC target populati

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, Chad SMC target population 2025-2026"
[2] A="Region" | B="Health district" | C="Number of cycles" | D="2025 population 3-<12 months" [note] | E="2025 population 12-59 months" | F="Total 2025 target population" | G="% of target population"
[3] A="Bahr el Ghazal" | B="Chaddra"
    C  entered values: C=4
    D:E  entered values: D=4422.684, E=17700.06  fmt #,##0
    F  =SUM(D3:E3)   <- as written in F3  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=22122.744
    G  =F3/$F$13   <- as written in G3  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.07999640365
[4] B="Michemiré"
    C  entered values: C=4
    D:E  entered values: D=2428.902, E=9783.984  fmt #,##0
    F  =SUM(D4:E4)   <- as written in F4  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=12212.886
    G  =F4/$F$13   <- as written in G4  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.04416210567
[5] B="Moussoro"
    C  entered values: C=4
    D:E  entered values: D=9284.632, E=37300.662  fmt #,##0
    F  =SUM(D5:E5)   <- as written in F5  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=46585.294
    G  =F5/$F$13   <- as written in G5  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1684536052
[6] B="Salal"
    C  entered values: C=4
    D:E  entered values: D=2368.296, E=9396.52  fmt #,##0
    F  =SUM(D6:E6)   <- as written in F6  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=11764.816
    G  =F6/$F$13   <- as written in G6  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.04254187318
[7] A="Mayo Kebbi Est" | B="Biliam-Oursi"
    C  entered values: C=4
    D:E  entered values: D=3713.542, E=16142.434  fmt #,##0
    F  =SUM(D7:E7)   <- as written in F7  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=19855.976
    G  =F7/$F$13   <- as written in G7  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.07179971304
[8] B="Bongor"
    C  entered values: C=4
    D:E  entered values: D=13011.124, E=54446.462  fmt #,##0
    F  =SUM(D8:E8)   <- as written in F8  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=67457.586
    G  =F8/$F$13   <- as written in G8  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.2439283426
[9] B="Gam"
    C  entered values: C=4
    D:E  entered values: D=3823.358, E=16223.76  fmt #,##0
    F  =SUM(D9:E9)   <- as written in F9  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=20047.118
    G  =F9/$F$13   <- as written in G9  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.07249088736
[10] B="Guelendeng"
    C  entered values: C=4
    D:E  entered values: D=8557.36, E=36218.56  fmt #,##0
    F  =SUM(D10:E10)   <- as written in F10  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=44775.92
    G  =F10/$F$13   <- as written in G10  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1619108629
[11] B="Katoa"
    C  entered values: C=4
    D:E  entered values: D=2457.91, E=10481.73  fmt #,##0
    F  =SUM(D11:E11)   <- as written in F11  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=12939.64
    G  =F11/$F$13   <- as written in G11  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.04679006657
[12] B="Moulkou"
    C  entered values: C=4
    D:E  entered values: D=3703.7, E=15081.052  fmt #,##0
    F  =SUM(D12:E12)   <- as written in F12  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=18784.752
    G  =F12/$F$13   <- as written in G12  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.06792613988
[13] A="TOTAL"
    D:F  =SUM(D3:D12)   <- as written in D13  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=53771.508, E=222775.224, F=276546.732
    G  =F13/$F$13   <- as written in G13  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
```
