# Baseline vaccination coverage i

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A:C  ='CEA Main'!A1   <- as written in A1
        values: A=Group:, B=High coverage districts, C=Low coverage districts
[3] A="Best guess of counterfactual coverage in the near future among all infants in Sindh"
[4] A="BCG"
    B:C  =$B$41*B47+(1-$B$41)*B67   <- as written in B4  fmt 0%
        values: B=0.9110068, C=0.6804942
[5] A="PCV1"
    B:C  =$B$41*B48+(1-$B$41)*B68   <- as written in B5  fmt 0%
        values: B=0.9428058, C=0.6772018
[6] A="PCV2"
    B:C  =$B$41*B49+(1-$B$41)*B69   <- as written in B6  fmt 0%
        values: B=0.827849, C=0.56417
[7] A="PCV3"
    B:C  =$B$41*B50+(1-$B$41)*B70   <- as written in B7  fmt 0%
        values: B=0.6934714, C=0.4571226
[8] A="DTP1"
    B:C  =B5   <- as written in B8  fmt 0%
        values: B=0.9428058, C=0.6772018
[9] A="DTP2"
    B:C  =B6   <- as written in B9  fmt 0%
        values: B=0.827849, C=0.56417
[10] A="DTP3"
    B:C  =B7   <- as written in B10  fmt 0%
        values: B=0.6934714, C=0.4571226
[11] A="HiB1"
    B:C  =B5   <- as written in B11  fmt 0%
        values: B=0.9428058, C=0.6772018
[12] A="HiB2"
    B:C  =B6   <- as written in B12  fmt 0%
        values: B=0.827849, C=0.56417
[13] A="HiB3"
    B:C  =B7   <- as written in B13  fmt 0%
        values: B=0.6934714, C=0.4571226
[14] A="Rota1"
    B:C  =B5   <- as written in B14  fmt 0%
        values: B=0.9428058, C=0.6772018
[15] A="Rota2"
    B:C  =B6   <- as written in B15  fmt 0%
        values: B=0.827849, C=0.56417
[16] A="MCV1"
    B:C  =$B$41*B51+(1-$B$41)*B71   <- as written in B16  fmt 0%
        values: B=0.488274, C=0.3064332
[17] A="MCV2"
    B:C  =$B$41*B52+(1-$B$41)*B72   <- as written in B17  fmt 0%
        values: B=0.1258352, C=0.0647364
[19] A="Best guess of counterfactual coverage in the near future among infants enrolled in ZM"
[20] A="BCG"
    B:C  =$B$41*B56+(1-$B$41)*B76   <- as written in B20  fmt 0%
        values: B=0.9686764, C=0.9802766
[21] A="PCV1"
    B:C  =$B$41*B57+(1-$B$41)*B77   <- as written in B21  fmt 0%
        values: B=0.9282726, C=0.9033244
[22] A="PCV2"
    B:C  =$B$41*B58+(1-$B$41)*B78   <- as written in B22  fmt 0%
        values: B=0.8149962, C=0.7525132
[23] A="PCV3"
    B:C  =$B$41*B59+(1-$B$41)*B79   <- as written in B23  fmt 0%
        values: B=0.6825826, C=0.609682
[24] A="DTP1"
    B:C  =B21   <- as written in B24  fmt 0%
        values: B=0.9282726, C=0.9033244
[25] A="DTP2"
    B:C  =B22   <- as written in B25  fmt 0%
        values: B=0.8149962, C=0.7525132
[26] A="DTP3"
    B:C  =B23   <- as written in B26  fmt 0%
        values: B=0.6825826, C=0.609682
[27] A="HiB1"
    B:C  =B21   <- as written in B27  fmt 0%
        values: B=0.9282726, C=0.9033244
[28] A="HiB2"
    B:C  =B22   <- as written in B28  fmt 0%
        values: B=0.8149962, C=0.7525132
[29] A="HiB3"
    B:C  =B23   <- as written in B29  fmt 0%
        values: B=0.6825826, C=0.609682
[30] A="Rota1"
    B:C  =B21   <- as written in B30  fmt 0%
        values: B=0.9282726, C=0.9033244
[31] A="Rota2"
    B:C  =B22   <- as written in B31  fmt 0%
        values: B=0.8149962, C=0.7525132
[32] A="MCV1"
    B:C  =$B$41*B60+(1-$B$41)*B80   <- as written in B32  fmt 0%
        values: B=0.4802698, C=0.4085344
[33] A="MCV2"
    B:C  =$B$41*B61+(1-$B$41)*B81   <- as written in B33  fmt 0%
        values: B=0.1236416, C=0.0862484
[35] A="Coverage adjustment for those without a cell phone" [note]
    B:C  entered values: B=1, C=1.025  fmt 0.00
[37] A="Share of population in each group" [note]
    B  =1-C37   <- as written in B37  fmt 0.00%
        values: B=0.6648462
    C  entered values: C=0.3351538  fmt 0.00%
[39] A="Coverage estimates by time period"
[41] A="Weight to place on up to July vs. up to August estimates" [note]
    B  entered values: B=0.6
[43] A="Coverage from January 2020 to July 2021" [note]
[45] A="All infants"
[46] B="High coverage" | C="Low coverage"
[47] A="BCG"
    B:C  entered values: B=0.905314, C=0.678223  fmt 0%
[48] A="PCV1"
    B:C  entered values: B=0.933023, C=0.672477  fmt 0%
[49] A="PCV2"
    B:C  entered values: B=0.808185, C=0.55536  fmt 0%
[50] A="PCV3"
    B:C  entered values: B=0.662045, C=0.443895  fmt 0%
[51] A="MCV1"
    B:C  entered values: B=0.425056, C=0.275944  fmt 0%
[52] A="MCV2"
    B:C  entered values: B=0.093634, C=0.050798  fmt 0%
[54] A="ZM-enrolled"
[55] B="High coverage" | C="Low coverage"
[56] A="BCG"
    B:C  entered values: B=0.968018, C=0.980807  fmt 0%
[57] A="PCV1"
    B:C  entered values: B=0.923821, C=0.900532  fmt 0%
[58] A="PCV2"
    B:C  entered values: B=0.800213, C=0.743698  fmt 0%
[59] A="PCV3"
    B:C  entered values: B=0.655515, C=0.594432  fmt 0%
[60] A="MCV1"
    B:C  entered values: B=0.420863, C=0.369524  fmt 0%
[61] A="MCV2"
    B:C  entered values: B=0.09271, C=0.068026  fmt 0%
[63] A="Coverage from January 2020 to August 2021" [note]
[65] A="All infants"
[66] B="High coverage" | C="Low coverage"
[67] A="BCG"
    B:C  entered values: B=0.919546, C=0.683901  fmt 0%
[68] A="PCV1"
    B:C  entered values: B=0.95748, C=0.684289  fmt 0%
[69] A="PCV2"
    B:C  entered values: B=0.857345, C=0.577385  fmt 0%
[70] A="PCV3"
    B:C  entered values: B=0.740611, C=0.476964  fmt 0%
[71] A="MCV1"
    B:C  entered values: B=0.583101, C=0.352167  fmt 0%
[72] A="MCV2"
    B:C  entered values: B=0.174137, C=0.085644  fmt 0%
[74] A="ZM-enrolled"
[75] B="High coverage" | C="Low coverage"
[76] A="BCG"
    B:C  entered values: B=0.969664, C=0.979481  fmt 0%
[77] A="PCV1"
    B:C  entered values: B=0.93495, C=0.907513  fmt 0%
[78] A="PCV2"
    B:C  entered values: B=0.837171, C=0.765736  fmt 0%
[79] A="PCV3"
    B:C  entered values: B=0.723184, C=0.632557  fmt 0%
[80] A="MCV1"
    B:C  entered values: B=0.56938, C=0.46705  fmt 0%
[81] A="MCV2"
    B:C  entered values: B=0.170039, C=0.113582  fmt 0%
```
