# DRC PMI survey comparison

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Comparison to PMI's DRC Field Survey of Net Survival"
[2] B="12 mos" | C="24 mos" | D="36 mos"
[3] A="Physical Damage"
[4] A="Percent too torn, Sud Ubangi district, DRC" [note]
    B:D  entered values: B=0.097, C=0.332, D=0.41  fmt 0%
[5] A="Percent too torn, PermaNet 2.0 cross-country average" [note]
    B:D  entered values: B=0.0759, C=0.2232, D=0.2428  fmt 0%
[6] A="Percentage point difference, DRC vs. cross-country average"
    B:D  =B4-B5   <- as written in B6  fmt 0%
        values: B=0.0211, C=0.1088, D=0.1672
[7] A="Percentage difference, DRC vs. cross-country average"
    B:D  =(B4-B5)/B5   <- as written in B7  fmt 0%
        values: B=0.277997365, C=0.4874551971, D=0.6886326194
[9] A="Attrition"
[10] A="Percent surviving, Sud Ubangi district, DRC" [note]
    B  =1-20.9%   <- as written in B10  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.791
    C  =1-38.5%   <- as written in C10  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.615
    D  =1-57.3%   <- as written in D10  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.427
[11] A="Percent surviving, PermaNet 2.0 cross-country average" [note]
    B:D  entered values: B=0.8362, C=0.6868, D=0.6205  fmt 0%
[12] A="Percentage point difference, DRC vs. cross-country average"
    B:D  =B10-B11   <- as written in B12  fmt 0%
        values: B=-0.0452, C=-0.0718, D=-0.1935
[13] A="Percentage difference, DRC vs. cross-country average"
    B:D  =(B10-B11)/B11   <- as written in B13  fmt 0%
        values: B=-0.05405405405, C=-0.1045428072, D=-0.3118452861
[15] A="Aggregate Survival Calculations"
[16] A="Aggregate physical survival, Sud Ubangi district, DRC"
    B:D  =B10-B10*B4   <- as written in B16  fmt 0%
        values: B=0.714273, C=0.41082, D=0.25193
[17] A="Aggregate physical survival, PermaNet 2.0 cross-country average"
    B:D  =B11-B11*B5   <- as written in B17  fmt 0%
        values: B=0.77273242, C=0.53350624, D=0.4698426
[18] A="Percentage point difference, DRC vs. cross-country average"
    B:D  =B16-B17   <- as written in B18  fmt 0%
        values: B=-0.05845942, C=-0.12268624, D=-0.2179126
[19] A="Percentage difference, DRC vs. cross-country average"
    B:D  =(B16-B17)/B17   <- as written in B19  fmt 0%
        values: B=-0.07565286312, C=-0.2299621463, D=-0.4637991532
[21] A="Ratio of 24-month aggregate difference to 12-month difference"
    B  =C19/B19   <- as written in B21  fmt 0%
        values: B=3.039701827
[22] A="Ratio of 24-month difference (PMI study comparison) to 9-month difference (AMF PDM comparison)"
    B  =C19/'DRC adjustment'!B10   <- as written in B22  fmt 0%
        values: B=1.461213266
```
