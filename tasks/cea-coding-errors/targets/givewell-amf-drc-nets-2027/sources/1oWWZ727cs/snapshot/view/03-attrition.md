# Attrition

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | B="Net brand" | C="Net type" | D="Timing of campaign" | E="Number of nets in arm" | F="Attrition after 6 months" [note] | G="Atrition after 12 months" | H="Atrition after 24 months" | I="Atrition after 36 months"
[2] A="Benin" | B="Interceptor G2" | C="Dual AI" | D="2020-23"
    E  entered values: E=820
    F  =122/E2   <- as written in F2  (pattern 1 of 4 in this row)  fmt 0%
        values: F=0.1487804878
    G  =247/E2   <- as written in G2  (pattern 2 of 4 in this row)  fmt 0%
        values: G=0.3012195122
    H  =461/E2   <- as written in H2  (pattern 3 of 4 in this row)  fmt 0%
        values: H=0.562195122
    I  =655/E2   <- as written in I2  (pattern 4 of 4 in this row)  fmt 0%
        values: I=0.7987804878
[3] A="Benin" | B="Royal Guard" | C="Dual AI" | D="2020-23"
    E  entered values: E=816
    F  =181/E3   <- as written in F3  (pattern 1 of 4 in this row)  fmt 0%
        values: F=0.2218137255
    G  =351/E3   <- as written in G3  (pattern 2 of 4 in this row)  fmt 0%
        values: G=0.4301470588
    H  =540/E3   <- as written in H3  (pattern 3 of 4 in this row)  fmt 0%
        values: H=0.6617647059
    I  =756/E3   <- as written in I3  (pattern 4 of 4 in this row)  fmt 0%
        values: I=0.9264705882
[4] A="Benin" | B="Interceptor" | C="Standard" | D="2022-23"
    E  entered values: E=792
    F  =96/E4   <- as written in F4  (pattern 1 of 4 in this row)  fmt 0%
        values: F=0.1212121212
    G  =205/E4   <- as written in G4  (pattern 2 of 4 in this row)  fmt 0%
        values: G=0.2588383838
    H  =372/E4   <- as written in H4  (pattern 3 of 4 in this row)  fmt 0%
        values: H=0.4696969697
    I  =638/E4   <- as written in I4  (pattern 4 of 4 in this row)  fmt 0%
        values: I=0.8055555556
[5] A="Tanzania" [note] | B="Interceptor" | C="Standard" | D="2019-22"
    E  entered values: E=767
    F:I  entered values: F=0.063, G=0.159, H=0.406, I=0.629  fmt 0%
[6] A="Tanzania" [note] | B="Interceptor G2" | C="Dual AI"
    E  entered values: E=772
    F:I  entered values: F=0.091, G=0.211, H=0.432, I=0.633  fmt 0%
[7] A="Tanzania" [note] | B="Olyset Plus" | C="PBO"
    E  entered values: E=767
    F:I  entered values: F=0.179, G=0.507, H=0.819, I=0.905  fmt 0%
[8] A="Tanzania" [note] | B="Royal Guard" | C="Dual AI"
    E  entered values: E=766
    F:I  entered values: F=0.101, G=0.299, H=0.601, I=0.819  fmt 0%
[9] A="Tanzania" [note] | B="Olyset Plus" | C="PBO" | D="2015-17"
    E  entered values: E=397
    G:I  entered values: G=0.101, H=0.469, I=0.712  fmt 0%
    F  EMPTY (no value, no formula)
[10] A="Tanzania" [note] | B="Olyset" | C="Standard"
    E  entered values: E=360
    G:I  entered values: G=0.104, H=0.455, I=0.744  fmt 0%
    F  EMPTY (no value, no formula)
[11] A="Burundi" [note] | B="PermaNet 3" | C="PBO" | D="2020-22"
    E  entered values: E=348
    F:H  entered values: F=0.138, G=0.267, H=0.415  fmt 0%
[12] A="Burundi" | B="Yorkool" | C="Standard"
    E  entered values: E=352
    F:H  entered values: F=0.332, G=0.376, H=0.572  fmt 0%
[13] A="Rwanda" | B="PermaNet 3" | C="PBO" | D="2020-23"
    E  entered values: E=530
    F:I  entered values: F=0.079, G=0.126, H=0.192, I=0.429  fmt 0%
[14] A="Rwanda" | B="Yahe LN" | C="Standard"
    E  entered values: E=536
    F:I  entered values: F=0.06, G=0.119, H=0.179, I=0.37  fmt 0%
[15] A="Rwanda" | B="Interceptor G2" | C="Dual AI"
    E  entered values: E=556
    F:I  entered values: F=0.04, G=0.125, H=0.276, I=0.502  fmt 0%
[16] A="Rwanda" | B="Olyset" | C="Standard"
    E  entered values: E=508
    F:I  entered values: F=0.039, G=0.108, H=0.232, I=0.432  fmt 0%
[17] A="Sierra Leone" | B="PermaNet 3" | C="PBO" | D="2020-23"
    E  entered values: E=358
    F:I  entered values: F=0.02, G=0.05, H=0.15, I=0.43  fmt 0%
[18] A="Sierra Leone" | B="Olyset Plus" | C="PBO"
    E  entered values: E=294
    F:I  entered values: F=0.1, G=0.17, H=0.4, I=0.3  fmt 0%
[19] A="Ghana" | B="Olyset" | C="Standard" | D="2018-21"
    E  entered values: E=360
    F:I  entered values: F=0.075, G=0.239, H=0.506, I=0.698  fmt 0%
[20] A="Ghana" | B="DawaPlus 2" | C="Standard"
    E  entered values: E=295
    F:I  entered values: F=0.037, G=0.09, H=0.283, I=0.42  fmt 0%
[21] A="Liberia" | B="DuraNet" | C="Standard" | D="2018-21"
    E  =466+406   <- as written in E21  (pattern 1 of 5 in this row)
        values: E=872
    F  =average(0.165,0.052)   <- as written in F21  (pattern 2 of 5 in this row)  fmt 0%
        values: F=0.1085
    G  =average(0.3,0.198)   <- as written in G21  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.249
    H  =average(0.519, 0.315)   <- as written in H21  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.417
    I  =average(0.588,0.442)   <- as written in I21  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.515
[22] A="Kenya" | B="DawaPlus 2" | C="Standard" | D="2018-21"
    E  entered values: E=433
    F:I  entered values: F=0.171, G=0.264, H=0.466, I=0.676  fmt 0%
[23] A="Kenya" | B="DuraNet" | C="Standard"
    E  entered values: E=431
    F:I  entered values: F=0.142, G=0.302, H=0.648, I=0.776  fmt 0%
[24] A="Burkina Faso" | B="Interceptor G2" | C="Dual AI" | D="2019-22"
    E  entered values: E=307
    F:I  entered values: F=0.042, G=0.195, H=0.523, I=0.703  fmt 0%
[25] A="Burkina Faso" | B="Interceptor" | C="Standard"
    E  entered values: E=293
    F:I  entered values: F=0.038, G=0.256, H=0.473, I=0.64  fmt 0%
[26] A="Burkina Faso" | B="PermaNet 3" | C="PBO"
    E  entered values: E=369
    F:I  entered values: F=0.033, G=0.146, H=0.337, I=0.539  fmt 0%
[27] A="Madagascar" | B="PermaNet 2" | C="Standard" | D="2018-21"
    E  entered values: E=369
    G:I  entered values: G=0.154, H=0.521, I=0.767  fmt 0%
    F  EMPTY (no value, no formula)
[28] A="Madagascar" | B="DawaPlus" | C="Standard"
    E  =510+418+353   <- as written in E28  (pattern 1 of 5 in this row)
        values: E=1281
    F  =average(0.043,0.024,0.051)   <- as written in F28  (pattern 2 of 5 in this row)  fmt 0%
        values: F=0.03933333333
    G  =average(0.129,0.159,0.176)   <- as written in G28  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.1546666667
    H  =average(0.443,0.587,0.582)   <- as written in H28  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.5373333333
    I  =average(0.7,0.817,0.753)   <- as written in I28  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.7566666667
[29] A="Niger" | B="Olyset" | C="Standard" | D="2018-21"
    E  =414+413   <- as written in E29  (pattern 1 of 5 in this row)
        values: E=827
    F  =average(0.079,0.107)   <- as written in F29  (pattern 2 of 5 in this row)  fmt 0%
        values: F=0.093
    G  =average(0.145,0.208)   <- as written in G29  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.1765
    H  =average(0.443,0.411)   <- as written in H29  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.427
    I  =average(0.753,0.774)   <- as written in I29  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.7635
[30] A="Burma" | B="DawaPlus 2" | C="Standard" | D="2016-19"
    E  entered values: E=267
    F:I  entered values: F=0.208, G=0.223, H=0.291, I=0.352  fmt 0%
[31] A="Burma" | B="PermaNet 2" | C="Standard"
    E  entered values: E=315
    F:I  entered values: F=0.191, G=0.217, H=0.267, I=0.334  fmt 0%
[32] A="DRC" | B="DuraNet" | C="Standard" | D="2016-19"
    E  entered values: E=409
    F:I  entered values: F=0.078, G=0.209, H=0.385, I=0.573  fmt 0%
[33] A="DRC" | B="DawaPlus 2" | C="Standard"
    E  entered values: E=394
    F:I  entered values: F=0.043, G=0.33, H=0.627, I=0.761  fmt 0%
[34] A="Tanzania" | B="PermaNet 2" | C="Standard" | D="2016-19"
    E  entered values: E=411
    F:I  entered values: F=0.071, G=0.191, H=0.37, I=0.454  fmt 0%
[35] A="Tanzania" | B="Olyset" | C="Standard"
    E  entered values: E=479
    F:I  entered values: F=0.056, G=0.183, H=0.333, I=0.42  fmt 0%
[36] A="Malawi" | B="Yorkool" | C="Standard" | D="2016-19"
    E  entered values: E=489
    G:I  entered values: G=0.564, H=0.811, I=0.799  fmt 0%
    F  EMPTY (no value, no formula)
[37] A="Malawi" | B="Royal Sentry" | C="Standard"
    E  entered values: E=412
    G:I  entered values: G=0.674, H=0.672, I=0.761  fmt 0%
    F  EMPTY (no value, no formula)
[38] A="Nigeria" | B="DawaPlus 2" | C="Standard" | D="2015-18"
    E  =415+373+410   <- as written in E38  (pattern 1 of 5 in this row)
        values: E=1198
    F  =average(0.116,0.041,0.092)   <- as written in F38  (pattern 2 of 5 in this row)  fmt 0%
        values: F=0.083
    G  =average(0.218,0.053,0.321)   <- as written in G38  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.1973333333
    H  =average(0.385,0.144,0.465)   <- as written in H38  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.3313333333
    I  =average(0.525,0.279)   <- as written in I38  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.402
[39] A="Mozambique" | B="MAGNet" | C="Standard" | D="2015-18"
    E  entered values: E=619
    F:I  entered values: F=0.029, G=0.096, H=0.217, I=0.502  fmt 0%
[40] A="Mozambique" | B="Royal Sentry" | C="Standard"
    E  =sum(737,675)   <- as written in E40  (pattern 1 of 5 in this row)
        values: E=1412
    F  =average(0.021,0.015)   <- as written in F40  (pattern 2 of 5 in this row)  fmt 0%
        values: F=0.018
    G  =average(0.136,0.263)   <- as written in G40  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.1995
    H  =average(0.515,0.347)   <- as written in H40  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.431
    I  =average(0.737,0.564)   <- as written in I40  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.6505
[41] A="Madagascar" | B="PermaNet 2" | C="Standard" | D="2015-17"
    E  entered values: E=1440
    F  =1-1300/1440   <- as written in F41  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.09722222222
    G  =1-(992/1440)/(567/600)   <- as written in G41  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.2710170488
    H  =1-(543/1440)/(484/600)   <- as written in H41  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.5325413223
[42] A="Ethiopia" | B="PermaNet 2, MAGNet" [note] | C="Standard" | D="2015-18"
    E  entered values: E=3403
    G:I  entered values: G=0.222, H=0.391, I=0.718  fmt 0%
    F  EMPTY (no value, no formula)
```
