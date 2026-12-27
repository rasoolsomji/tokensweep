# Over-5 mortality scaling factor

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Low SDI countries" | C="Kenya" | D="Uganda" | E="Malawi"
[3] A="Percent of total age 5-14 mortality attributed to enteric infections in 2019"
    B:E  entered values: B=21.48, C=24.5, D=12.92, E=14.54
[4] A="Percent of total age 15-49 mortality attributed to enteric infections in 2019"
    B:D  entered values: B=5.84, C=4.67, D=4.21
    E  entered values: E=5.5  fmt 0.00
[5] A="Percent of total age 50-69 mortality attributed to enteric infections in 2019"
    B:E  entered values: B=5.44, C=4.32, D=3.56, E=5.11
[6] A="Percent of total age 70+ mortality attributed to enteric infections in 2019"
    B:E  entered values: B=8.85, C=5.67, D=4.41, E=6.41
[8] A="Total mortality 5-14 in 2019"
    B:E  entered values: B=265494.61, C=8040.73853, D=9289.745458, E=4880.543594  fmt 0
[9] A="Total mortality 15-49 in 2019"
    B:E  entered values: B=1445670.6, C=87687.69832, D=51322.95167, E=29241.81924  fmt 0
[10] A="Total mortality 50-69 in 2019"
    B:E  entered values: B=1609614.43, C=76270.71155, D=43746.17398, E=25094.52944  fmt 0
[11] A="Total mortality 70+ in 2019"
    B:E  entered values: B=1755443.02, C=68543.78657, D=46737.21172, E=25634.09738  fmt 0
[12] A="Total mortality over 5"
    B:E  =sum(B8:B11)   <- as written in B12  fmt 0
        values: B=5076222.66, C=240542.935, D=151096.0828, E=84850.98965
[14] A="Percent of total under-5 mortality attributed to enteric infections in 2019"
    B:E  entered values: B=14.49, C=17.35, D=5.18, E=10.28
[15] A="Percent of total over-5 mortality attributed to enteric infections in 2019"
    B:E  =AVERAGE.WEIGHTED(B3:B6,B8:B11)   <- Google-only formula recovered from the export wrapper, as in B15; the stored result is all the export keeps  fmt 0.00
        values: B=7.572070086, C=5.506843878, D=4.619184084, E=6.17954748
[17] A="Over-5 mortality scaling factor"
    B:E  =B15/B14   <- as written in B17  fmt 0.00
        values: B=0.5225721246, C=0.3173973417, D=0.8917343791, E=0.6011232958
[19] A="Source for percent of mortality attributed to enteric infections" | B="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2019-permalink/60082050eb09388c9c378d403482e413"
[20] A="Source for total under-5 mortality attributed to enteric infections" | B="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2019-permalink/60082050eb09388c9c378d403482e4133"
[21] A="Source for total mortality" | B="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2019-permalink/cb59827022b9c41e56cfe249298696e4"
```
