# Results

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[7] A="Haji 2016" | B="N/A" | C="Visit 2" | D="Visit 3" | E="Citation"
[8] A="Control"
    C:D  entered values: C=0.91, D=0.83  fmt 0%
[9] A="Treatment (ITT)"
    C:D  entered values: C=0.98, D=0.96  fmt 0%
[10] A="Difference"
    C:D  =C9-C8   <- as written in C10  fmt 0%
        values: C=0.07, D=0.13
[11] A="95% CI" | C="0.3%–14%" | D="5.6%–21.26%"
[13] A="Bangure 2015" | B="Visit 1" | C="Visit 2" | D="Visit 3"
[14] A="Control"
    B:D  entered values: B=0.82, C=0.8, D=0.75  fmt 0%
[15] A="Treatment (ITT)"
    B:D  entered values: B=0.97, C=0.96, D=0.95  fmt 0%
[16] A="Difference"
    B:D  =B15-B14   <- as written in B16  fmt 0%
        values: B=0.15, C=0.16, D=0.2
[17] A="p-value" | B:D="<0.001"
[18] A="95% CI" | B="8.5-21.6" | C="9.2-23.4" | D="12.5-28.0" | E="p. 4"
[20] A="Eze 2015" | B:C="N/A" | D="Visit 3"
[21] A="Baseline"
    D  entered values: D=0.579  fmt 0.00%
[22] A="Control"
    D  entered values: D=0.603  fmt 0.00%
[23] A="Treatment (ITT)"
    D  entered values: D=0.69  fmt 0.00%
[24] A="Difference"
    D  =D23-D22   <- as written in D24  fmt 0.00%
        values: D=0.087
[25] A="p-value" | D="Not reported." | E="Figure 3, p. 7."
[27] A="Schlumberger 2015" | B="Visit 1" | C="Visit 2" | D="Visit 3"
[28] A="Control"
    B:D  entered values: B=0.557, C=0.536, D=0.423  fmt 0.0%
[29] A="Treatment (ITT)"
    B:D  entered values: B=0.733, C=0.713, D=0.603  fmt 0.0%
[30] A="Difference"
    B:D  =B29-B28   <- as written in B30  fmt 0.0%
        values: B=0.176, C=0.177, D=0.18
[31] A="p-value" | B:D="<0.001"
[33] A="Domek 2016" | B="PENTA3" | C="Rotavirus (2 doses)" | D="Full" | E="Visit 2" | F="Visit 3"
[34] A="Control"
    B:F  entered values: B=0.807, C=0.888, D=0.758, E=0.901, F=0.807  fmt 0.00%
[35] A="Treatment (ITT)"
    B:D,F  entered values: B=0.844, C=0.919, D=0.813, F=0.844  fmt 0.00%
    E  entered values: E=0.95  fmt 0%
[36] A="Difference"
    B:F  =B35-B34   <- as written in B36  fmt 0.00%
        values: B=0.037, C=0.031, D=0.055, E=0.049, F=0.037
[37] A="p-value" | G="Table 3, p. 2441."
    B:F  entered values: B=0.69, C=0.44, D=0.94, E=0.12, F=0.69
[39] A="Ceballos et al. 2020" | B=""Reception rate of interventions" (among those providing valid resonse to SMS message)"
[40] A="Control" | F="Figure 6, p. 13"
    B  entered values: B=0.834  fmt 0%
[41] A="Treatment" | F="Note: Figure shows confidence intervals (about 8% for each value) but doesn't provide numerical values"
    B  entered values: B=0.781  fmt 0%
[42] A="Difference"
    B  =B41-B40   <- as written in B42  fmt 0%
        values: B=-0.053
[43] A="95% CI or p-value"
[45] A="Dissienka et al. 2019" | B="PENTA1" | C="PENTA2" | D="PENTA3" | E="MMR"
[46] A="Control" | F="Table 2, p. 58"
    B:E  entered values: B=0.761, C=0.673, D=0.583, E=0.378  fmt 0%
[47] A="Treatment"
    B:E  entered values: B=0.866, C=0.81, D=0.742, E=0.607  fmt 0%
[48] A="Difference"
    B:E  =B47-B46   <- as written in B48  fmt 0%
        values: B=0.105, C=0.137, D=0.159, E=0.229
[49] A="95% CI or p-value" | B:E="<0.001"
[50]
    D:E  =D47/D46   <- as written in D50  fmt 0%
        values: D=1.272727273, E=1.605820106
[51] A="Domek et al. 2019" | B="Visit 1" | C="Visit 2" | D="Visit 3"
[52] A="Control" | F="Table 3, p. 21"
    C:D  entered values: C=0.92, D=0.892  fmt 0%
[53] A="Treatment (ITT)"
    C:D  entered values: C=0.922, D=0.878  fmt 0%
[54] A="Difference"
    C:D  =C53-C52   <- as written in C54  fmt 0%
        values: C=0.002, D=-0.014
[55] A="95% CI or p-value"
    C:D  entered values: C=0.92, D=0.59
[57] A="Ekhaguere et al. 2019" | B="Visit 1" | C="Visit 2" | D="Visit 3" | E="MMR"
[58] A="Control" | F="Table 2, p. 6"
    B  =289/300   <- as written in B58  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.9633333333
    C  =278/300   <- as written in C58  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.9266666667
    D  =244/300   <- as written in D58  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.8133333333
    E  =196/300   <- as written in E58  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.6533333333
[59] A="Treatment (modified ITT)"
    B  =285/300   <- as written in B59  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.95
    C  =276/300   <- as written in C59  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.92
    D  =257/300   <- as written in D59  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.8566666667
    E  =220/300   <- as written in E59  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.7333333333
[60] A="Difference"
    B:E  =B59-B58   <- as written in B60  fmt 0%
        values: B=-0.01333333333, C=-0.006666666667, D=0.04333333333, E=0.08
[61] A="95% CI or p-value"
    B:E  entered values: B=0.31, C=0.76, D=0.15, E=0.03
[63] A="Gibson et al. 2017" | B="Full" | C="PENTA1" | D="PENTA2" | E="PENTA3" | F="Measles"
[64] A="Control" | G="Table 2, p. e433"
    B  =296/360   <- as written in B64  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.8222222222
    C  =359/360   <- as written in C64  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.9972222222
    D  =356/360   <- as written in D64  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.9888888889
    E  =353/360   <- as written in E64  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.9805555556
    F  =302/360   <- as written in F64  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.8388888889
[65] A="Treatment (ITT, SMS only)"
    B  =332/388   <- as written in B65  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.8556701031
    C  =387/388   <- as written in C65  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.9974226804
    D  =383/388   <- as written in D65  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.9871134021
    E  =375/388   <- as written in E65  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.9664948454
    F  =338/388   <- as written in F65  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.8711340206
[66] A="Difference"
    B:F  =B65-B64   <- as written in B66  fmt 0%
        values: B=0.03344788087, C=0.0002004581901, D=-0.001775486827, E=-0.01406071019, F=0.03224513173
[67] A="95% CI or p-value"
    B:F  entered values: B=0.29, C=0.99, D=0.77, E=0.2, F=0.28
[69] A="Kawakatsu et al. 2020" | B="Return for vaccination appointment"
[70] A="Control" | F="Figure 2, p. 6606"
    B  =0.62   <- as written in B70  fmt 0%
        values: B=0.62
[71] A="Treatment"
    B  =0.67   <- as written in B71  fmt 0%
        values: B=0.67
[72] A="Difference"
    B  =B71-B70   <- as written in B72  fmt 0%
        values: B=0.05
[73] A="95% CI or p-value" | B="<0.001"
[75] A="Kazi et al. 2018" | B="6 weeks ITT" | C="6 weeks PP" | D="10 weeks ITT" | E="10 weeks PP" | F="14 weeks ITT" | G="14 weeks PP"
[76] A="Control" | H="Table 3, p. 7"
    B:G  entered values: B=0.713, C=0.864, D=0.527, E=0.755, F=0.26, G=0.51  fmt 0%
[77] A="Treatment"
    B:G  entered values: B=0.76, C=0.96, D=0.587, E=0.78, F=0.313, G=0.58  fmt 0%
[78] A="Difference"
    B:G  =B77-B76   <- as written in B78  fmt 0%
        values: B=0.047, C=0.096, D=0.06, E=0.025, F=0.053, G=0.07
[79] A="95% CI or p-value"
    B:G  entered values: B=0.36, C=0.03, D=0.3, E=0.69, F=0.31, G=0.36
[81] A="Seth et al. 2018" | B="Coverage at end of study"
[82] A="Control" | F="Table 2, p. 4"
    B  entered values: B=0.417  fmt 0%
[83] A="Treatment (SMS only)" | F="Table 3 (p. 5) has risk ratios: adjusted risk ratio 1.02 (0.94-1.11), p=0.64"
    B  entered values: B=0.401  fmt 0%
[84] A="Difference"
    B  =B83-B82   <- as written in B84  fmt 0%
        values: B=-0.016
[85] A="95% CI or p-value"
[87] A="Chandir et al. 2022" | B="PENTA3" | C="Measles1" | D="Measles2" | E="Full"
[88] A="Control"
    B  =1146/1599   <- as written in B88  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.7166979362
    C  =971/1599   <- as written in C88  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.6072545341
    D  =630/1599   <- as written in D88  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3939962477
    E  =887/1599   <- as written in E88  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.5547217011
[89] A="Treatment (SMS only)"
    B  =1207/1600   <- as written in B89  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.754375
    C  =1014/1600   <- as written in C89  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.63375
    D  =686/1600   <- as written in D89  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.42875
    E  =934/1600   <- as written in E89  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.58375
[90] A="Difference"
    B:E  =B89-B88   <- as written in B90  fmt 0%
        values: B=0.03767706379, C=0.02649546592, D=0.03475375235, E=0.02902829894
[91] A="95% CI or p-value"
    B:E  entered values: B=0.006, C=0.08, D=0.02, E=0.046
[93] A="Mekonnen et al. 2021" | B="Full" [note] | C="PENTA1" [note] | D="PENTA2" | E="PENTA3" | F="Measles"
[94] A="Control"
    B  =151/213   <- as written in B94  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.7089201878
    C  =203/213   <- as written in C94  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.9530516432
    D  =193/213   <- as written in D94  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.9061032864
    E  =185/213   <- as written in E94  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.8685446009
    F  =169/213   <- as written in F94  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.79342723
[95] A="Treatment (SMS only)"
    B  =176/213   <- as written in B95  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.8262910798
    C  =210/213   <- as written in C95  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.985915493
    D  =209/213   <- as written in D95  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.9812206573
    E  =204/213   <- as written in E95  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.9577464789
    F  =195/213   <- as written in F95  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.9154929577
[96] A="Difference"
    B:F  =B95-B94   <- as written in B96  fmt 0%
        values: B=0.117370892, C=0.03286384977, D=0.07511737089, E=0.08920187793, F=0.1220657277
[97] A="95% CI or p-value" | D:F="<0.001"
    B:C  entered values: B=0.002, C=0.02
[99] A="Kagucia et al. 2021" | B="MCV1 at 10 months" [note] | C="MCV1 at 12 months"
[100] A="Control"
    B  =109/160   <- as written in B100  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.68125
    C  =125/160   <- as written in C100  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.78125
[101] A="Treatment (ITT, SMS only)"
    B  =114/146   <- as written in B101  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.7808219178
    C  =123/146   <- as written in C101  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8424657534
[102] A="Difference"
    B:C  =B101-B100   <- as written in B102  fmt 0%
        values: B=0.09957191781, C=0.06121575342
[103] A="95% CI or p-value"
    B:C  entered values: B=0.066, C=0.199
[105] A="Yunusa et al. 2024" | B="At 6 weeks" | C="At 10 Weeks" | D="At 14 Weeks (immunized)" | E="At 14 Weeks (completely immunized)" | F="At 14 Weeks (partially immunized)" | G="At 14 Weeks (not immunized at all)"
[106] A="Control"
    B:G  entered values: B=0.509, C=0.287, D=0.169, E=0.134, F=0.41, G=0.456  fmt 0%
[107] A="Treatment"
    B:G  entered values: B=0.713, C=0.636, D=0.615, E=0.615, F=0.116, G=0.269  fmt 0%
[108] A="Difference"
    B:G  =B107-B106   <- as written in B108  fmt 0%
        values: B=0.204, C=0.349, D=0.446, E=0.481, F=-0.294, G=-0.187
[109] A="95% CI or p-value" | B:G="<.001"
```
