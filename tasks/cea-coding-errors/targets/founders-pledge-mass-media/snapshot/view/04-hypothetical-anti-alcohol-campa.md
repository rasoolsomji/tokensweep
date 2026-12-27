# Hypothetical anti-alcohol campa

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Parameter name" | C="Unit" | D="Source" | E="Notes"
[2] A="No. of people reached per year" | C="No" | D="FEM botec" | E="Freedom Radio (who work with FEM) can reach ~5.6 million people per year, I am assuming an analagous program could reach similar no of people"
    B  entered values: B=5600000
[3] A="Effect (% less alcohol drunk)" | C="%" | D="Snyder et al. 2004" | E="I am unsure of this value; atm I am using the 5% baseline behavior change value estimated across public health campaigns. Could be higher/ lower in this context"
    B  entered values: B=0.05  fmt 0%
[4] A="Current no. of DALYs resulting from alcohol use (across all of Gabon)" | C="No" | D="https://vizhub.healthdata.org/gbd-results/" | E="GBD for Gabon, with alcohol as risk factor"
    B  entered values: B=33631
[5] A="Deaths from alcohol (across all of Gabon)" | C="No" | D="https://vizhub.healthdata.org/gbd-results/"
    B  entered values: B=897
[6] A="Current population Gabon" | C="No" | D="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=GA"
    B  entered values: B=2279000
[7] A="Deaths averted by radio show (assumed 5% fewer DALYs from alcohol-related deaths)"
    B  =(B5/B6)*B2*B3   <- as written in B7
        values: B=110.2062308
[9] A="Worst-case scenario: effects for one year only"
[10] A="Cost"
    B  entered values: B=383732  fmt 0.00
[11] A="Cost per death averted"
    B  =B10/B7   <- as written in B11
        values: B=3481.944689
[12] A="WELLBY equivalents averted"
    B  =B7*159   <- as written in B12
        values: B=17522.7907
[13] A="Cost per WELLBY-equivalent"
    B  =B10/B12   <- as written in B13
        values: B=21.8990232
[14] A="GD ranking from WELLBYs"
    B  =157/B13   <- as written in B14
        values: B=7.169269541
[15] A="Probability that this occurs"
    B  entered values: B=0.7
[17] A="Medium scenario: strongly diminuishing effects over 4 years"
[18] A="Discount rate"
    B  entered values: B=0.6
[19] A="Years of effectiveness"
    B  entered values: B=4
[20] A="Deaths averted"
    B  =PV(B18,B19,-B7,0,1)   <- as written in B20  fmt #,##0.00
        values: B=249.040252
[21] A="WELLBY equivalents averted"
    B  =B20*159   <- as written in B21
        values: B=39597.40007
[22] A="Cost per WELLBY-equivalent"
    B  =B10/B21   <- as written in B22
        values: B=9.69083827
[23] A="GD ranking"
    B  =157/B22   <- as written in B23
        values: B=16.20086887
[24] A="Probability that this occurs"
    B  entered values: B=0.25
[26] A="Best case scenario: effects over 8 years (e.g. shifts social norms around drinking)"
[27] A="Discount rate"
    B  entered values: B=0.08
[28] A="Years of effectiveness"
    B  entered values: B=8
[29] A="Deaths averted"
    B  =PV(B27,B28,-B7,0,1)   <- as written in B29  fmt #,##0.00
        values: B=683.9806512
[30] A="WELLBY equivalents averted"
    B  =B29*159   <- as written in B30
        values: B=108752.9235
[31] A="Cost per WELLBY-equivalent"
    B  =B10/B30   <- as written in B31
        values: B=3.528475258
[32] A="GD ranking"
    B  =157/B31   <- as written in B32
        values: B=44.49513983
[33] A="Probability that this occurs"
    B  entered values: B=0.05
[35] A="Overal cost-effectiveness"
    B  =(B15*B14)+(B24*B23)+(B33*B32)   <- as written in B35
        values: B=11.29346289
```
