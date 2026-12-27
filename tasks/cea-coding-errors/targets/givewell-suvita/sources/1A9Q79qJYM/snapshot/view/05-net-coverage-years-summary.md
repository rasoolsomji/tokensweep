# Net coverage years summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Net coverage years over time"
[3] A="Time period (years)" | B="1 (0-12 mos)" | C="2 (13-24 mos)" | D="3 (25-36 mos)" | E="4 (37-48 mos)" | F="5 (49-60 mos)" | G="6 (61-72 mos)"
[4] A="Expected equivalent coverage years per person provided during period (PermaNet 2.0)" [note]
    B:G  entered values: B=0.9840108716, C=0.7693903758, D=0.5171358582, E=0.2185493693, F=0.0659347447, G=0.0109891241  fmt 0.00
[5] A="Correction factor for composition of net brands purchased"
    B:G  =$B$17   <- as written in B5  fmt 0%
        values: B=0.9295154185, C=0.9295154185, D=0.9295154185, E=0.9295154185, F=0.9295154185, G=0.9295154185
[6] A="Adjusted equivalent coverage years per person provided during period, average context"
    B:G  =B4*B5   <- as written in B6  fmt 0.00
        values: B=0.9146532771, C=0.7151602172, D=0.4806857537, E=0.2031450085, F=0.06128736181, G=0.01021456029
[8] A="DRC-specific durability penalty relative to our standard net survival model" [note]
    B:G  entered values: B=0.12, C=0.16, D=0.32, E=0.64, F=1, G=1  fmt 0%
[9] A="Expected equivalent coverage years per person provided during period in DRC"
    B:G  =B6*(1-B8)   <- as written in B9  fmt 0.00
        values: B=0.8048948839, C=0.6007345824, D=0.3268663125, E=0.07313220305, F=0, G=0
[11] A="Expected equivalent coverage years per person remaining after 3 years, 'standard' purchase composition"
    B  =sum(E6:G6)   <- as written in B11  fmt 0.00
        values: B=0.2746469306
[12] A="Expected equivalent coverage years per person remaining after 4 years, 'standard' purchase composition"
    B  =sum(F6:G6)   <- as written in B12  fmt 0.00
        values: B=0.0715019221
[14] A="Supplementary calculations"
[15] A="Equivalent coverage years for reference net (PermaNet 2.0) over a 3-year distribution" [note]
    B  entered values: B=2.27
[16] A="Weighted average of LLIN equivalent coverage years after brand adjustments" [note]
    B  entered values: B=2.11
[17] A="Correction factor for composition of net brands purchased"
    B  =B16/B15   <- as written in B17  fmt 0%
        values: B=0.9295154185
```
