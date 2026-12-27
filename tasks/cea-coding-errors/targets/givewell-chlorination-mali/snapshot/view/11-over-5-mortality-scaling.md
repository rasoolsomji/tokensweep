# Over-5 mortality scaling

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Over-five mortality effect: scaling factor"
[2] B="Mali" | C="Burkina Faso" | D="Cote d'Ivoire"
[4] A="Age 5-14 mortality attributed to enteric infections in 2022"
    B  =I34   <- as written in B4  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1422.360001
    C  =I26   <- as written in C4  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1339.325381
    D  =I30   <- as written in D4  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=844.0639897
[5] A="Age 15-49 mortality attributed to enteric infections in 2022"
    B  =I35   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1720.384093
    C  =I27   <- as written in C5  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1457.859162
    D  =I31   <- as written in D5  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1131.810315
[6] A="Age 50-69 mortality attributed to enteric infections in 2022"
    B  =I36   <- as written in B6  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1565.043911
    C  =I28   <- as written in C6  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1311.106554
    D  =I32   <- as written in D6  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=875.1280772
[7] A="Age 70+ mortality attributed to enteric infections in 2022"
    B  =I37   <- as written in B7  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1727.716637
    C  =I29   <- as written in C7  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1847.534841
    D  =I33   <- as written in D7  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=905.7891323
[8] A="Total enteric infection attributed mortality over 5"
    B:D  =sum(B4:B7)   <- as written in B8  fmt #,##0
        values: B=6435.504642, C=5955.825938, D=3756.791514
[10] A="Total mortality 5-14 in 2022"
    B  =I46   <- as written in B10  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=8593.242079
    C  =I38   <- as written in C10  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7418.924385
    D  =I42   <- as written in D10  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=6880.132398
[11] A="Total mortality 15-49 in 2022"
    B  =I47   <- as written in B11  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=28678.14145
    C  =I39   <- as written in C11  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=28943.42195
    D  =I43   <- as written in D11  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=40182.09984
[12] A="Total mortality 50-69 in 2022"
    B  =I48   <- as written in B12  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=29893.5491
    C  =I40   <- as written in C12  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=32497.33199
    D  =I44   <- as written in D12  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=39408.24015
[13] A="Total mortality 70+ in 2022"
    B  =I49   <- as written in B13  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=28457.12628
    C  =I41   <- as written in C13  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=36002.86251
    D  =I45   <- as written in D13  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=33300.04756
[14] A="Total mortality over 5"
    B:D  =sum(B10:B13)   <- as written in B14  fmt #,##0
        values: B=95622.05891, C=104862.5408, D=119770.5199
[16] A="Percent of total under-5 mortality attributed to enteric infections in 2022"
    B  ='Water-linked mortality'!H60/'Water-linked mortality'!H59   <- as written in B16  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06671600944
    C  ='Water-linked mortality'!H56/'Water-linked mortality'!H55   <- as written in C16  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1167914347
    D  ='Water-linked mortality'!H58/'Water-linked mortality'!H57   <- as written in D16  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.07429388203
[17] A="Percent of total over-5 mortality attributed to enteric infections in 2022"
    B:D  =B8/B14   <- as written in B17  fmt 0%
        values: B=0.0673014649, C=0.05679650608, D=0.03136657932
[18] A="Percent of total 5-14 mortality attributed to enteric infections in 2022"
    B:D  =B4/B10   <- as written in B18  fmt 0%
        values: B=0.1655207648, C=0.1805282426, D=0.1226813586
[20] A="Over-5 mortality scaling factor (all ages 5+)"
    B:D  =B17/B16   <- as written in B20  fmt 0.00
        values: B=1.008775337, C=0.4863071185, D=0.4221959933
[21] A="5-14 mortality scaling factor"
    B:D  =B18/B16   <- as written in B21  fmt #,##0.00
        values: B=2.480975199, C=1.545731869, D=1.651298266
[23] A="Source: https://clients.ihme.services/permalink/8c617ae4e51ad394d53ad8bd9fb75821"
[25] A="Condition" | B="Sex" | C="Age" | D="Location" | E="Measure" | F="Unit" | G="Forecast Scenario" | H="Year" | I="Value" | J="Lower" | K="Upper" | L="Data Suite"
[26] A="Enteric infections" | B="Both" | C="5 to 14" | D="Burkina Faso" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=1339.325381, J=905.568913, K=1871.665347
[27] A="Enteric infections" | B="Both" | C="15 to 49" | D="Burkina Faso" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=1457.859162, J=918.8683687, K=2250.751488
[28] A="Enteric infections" | B="Both" | C="50 to 69" | D="Burkina Faso" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=1311.106554, J=739.307166, K=2112.519407
[29] A="Enteric infections" | B="Both" | C="70 and above" | D="Burkina Faso" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=1847.534841, J=1014.19709, K=2935.726983
[30] A="Enteric infections" | B="Both" | C="5 to 14" | D="Cote d'Ivoire" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=844.0639897, J=531.5637667, K=1240.21565
[31] A="Enteric infections" | B="Both" | C="15 to 49" | D="Cote d'Ivoire" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=1131.810315, J=632.8166497, K=1779.839789
[32] A="Enteric infections" | B="Both" | C="50 to 69" | D="Cote d'Ivoire" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=875.1280772, J=449.7862194, K=1464.278191
[33] A="Enteric infections" | B="Both" | C="70 and above" | D="Cote d'Ivoire" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=905.7891323, J=453.375673, K=1512.79062
[34] A="Enteric infections" | B="Both" | C="5 to 14" | D="Mali" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=1422.360001, J=882.9039241, K=2130.058947
[35] A="Enteric infections" | B="Both" | C="15 to 49" | D="Mali" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=1720.384093, J=915.3817127, K=3039.000952
[36] A="Enteric infections" | B="Both" | C="50 to 69" | D="Mali" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=1565.043911, J=729.4488551, K=3056.162388
[37] A="Enteric infections" | B="Both" | C="70 and above" | D="Mali" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=1727.716637, J=742.4386176, K=3288.975624
[38] A="All causes" | B="Both" | C="5 to 14" | D="Burkina Faso" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=7418.924385, J=6450.046724, K=8528.540885
[39] A="All causes" | B="Both" | C="15 to 49" | D="Burkina Faso" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=28943.42195, J=23123.12406, K=35525.42584
[40] A="All causes" | B="Both" | C="50 to 69" | D="Burkina Faso" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=32497.33199, J=26218.59155, K=39925.88841
[41] A="All causes" | B="Both" | C="70 and above" | D="Burkina Faso" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=36002.86251, J=31729.68102, K=41519.22288
[42] A="All causes" | B="Both" | C="5 to 14" | D="Cote d'Ivoire" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=6880.132398, J=5937.768287, K=7926.674009
[43] A="All causes" | B="Both" | C="15 to 49" | D="Cote d'Ivoire" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=40182.09984, J=31872.67945, K=50789.50163
[44] A="All causes" | B="Both" | C="50 to 69" | D="Cote d'Ivoire" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=39408.24015, J=30884.75771, K=51039.93349
[45] A="All causes" | B="Both" | C="70 and above" | D="Cote d'Ivoire" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=33300.04756, J=29516.31282, K=40190.13044
[46] A="All causes" | B="Both" | C="5 to 14" | D="Mali" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=8593.242079, J=7601.384145, K=9736.871773
[47] A="All causes" | B="Both" | C="15 to 49" | D="Mali" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=28678.14145, J=23031.74502, K=35158.0132
[48] A="All causes" | B="Both" | C="50 to 69" | D="Mali" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=29893.5491, J=23870.31443, K=36928.97555
[49] A="All causes" | B="Both" | C="70 and above" | D="Mali" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2022, I=28457.12628, J=24516.36887, K=33418.91848
```
