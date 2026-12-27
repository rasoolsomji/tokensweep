# Adult mortality scaling factor

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Kenya" | C="Uganda" | D="Malawi"
[3] A="Percent of total age 5-14 mortality attributed to enteric infections in 2019"
    B:D  entered values: B=24.5, C=12.92, D=14.54
[4] A="Percent of total age 15-49 mortality attributed to enteric infections in 2019"
    B:C  entered values: B=4.67, C=4.21
    D  entered values: D=5.5  fmt 0.00
[5] A="Percent of total age 50-69 mortality attributed to enteric infections in 2019"
    B:D  entered values: B=4.32, C=3.56, D=5.11
[6] A="Percent of total age 70+ mortality attributed to enteric infections in 2019"
    B:D  entered values: B=5.67, C=4.41, D=6.41
[8] A="Total mortality 5-14 in 2019"
    B:D  entered values: B=8040.73853, C=9289.745458, D=4880.543594  fmt 0
[9] A="Total mortality 15-49 in 2019"
    B:D  entered values: B=87687.69832, C=51322.95167, D=29241.81924  fmt 0
[10] A="Total mortality 50-69 in 2019"
    B:D  entered values: B=76270.71155, C=43746.17398, D=25094.52944  fmt 0
[11] A="Total mortality 70+ in 2019"
    B:D  entered values: B=68543.78657, C=46737.21172, D=25634.09738  fmt 0
[12] A="Total mortality over 5"
    B:D  =sum(B8:B11)   <- as written in B12  fmt 0
        values: B=240542.935, C=151096.0828, D=84850.98965
[14] A="Percent of total under-5 mortality attributed to enteric infections in 2019"
    B:D  entered values: B=17.35, C=5.18, D=10.28
[15] A="Percent of total over-5 mortality attributed to enteric infections in 2019"
    B:D  =AVERAGE.WEIGHTED(B3:B6,B8:B11)   <- Google-only formula recovered from the export wrapper, as in B15; the stored result is all the export keeps  fmt 0.00
        values: B=5.506843878, C=4.619184084, D=6.17954748
[17] A="Scaling factor"
    B:D  =B15/B14   <- as written in B17  fmt 0.00
        values: B=0.3173973417, C=0.8917343791, D=0.6011232958
[19] A="Source for mortality attributed to enteric infections" | B="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2019-permalink/523dbc2310120ceac6bb14926f3e0802"
[20] A="Source for total under-5 mortality attributed to enteric infections" | B="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2019-permalink/523dbc2310120ceac6bb14926f3e0802"
```
