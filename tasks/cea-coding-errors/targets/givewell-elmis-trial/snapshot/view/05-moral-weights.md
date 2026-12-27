# Moral weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Early Neonatal" | C="Late Neonatal" | D="Post Neonatal" | E="1 to 4" | G="Data source"
[2] A="Moral weights" | G="measure" | H="location" | I="sex" | J="age" | K="cause" | L="metric" | M="year" | N="val" | O="upper" | P="lower"
    B:E  entered values: B=83.6, C=84.5, D=100.7, E=127.3
[3] B="0-6 days" | C="7-27 days" | D="28-364 days" | E="1-4 years" | G="Deaths" | H="Equatorial Guinea" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=2113.645466, O=2190.183037, P=2043.823748
[4] D="1-5 months" | E="2-4 years" | G="Deaths" | H="Equatorial Guinea" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=566.2610513, O=600.7754, P=530.8432112
[5] D="6-11 months" | E="12-23 months" | G="Deaths" | H="Equatorial Guinea" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=143.833726, O=155.1749897, P=131.6611477
[6] A="Lao People's Democratic Republic" | B="Value of preventing an under 5 death (Laos)" | G="Deaths" | H="Equatorial Guinea" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B8:E8,$B$2:$E$2)   <- as written in C6  fmt 0
        values: C=96.42953083
    M:P  entered values: M=2023, N=307.5285829, O=332.6800872, P=283.6371867
    D:F  EMPTY (no value, no formula)
[7] A="Number of deaths (2023, all causes, IHME, Laos)" | G="Deaths" | H="Equatorial Guinea" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A6&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A6&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A6&B$5,$H:$H&$J:$J,0)))   <- as written in B7
        values: B=2812.534048, C=622.7432, D=3421.267914, E=936.2380327
    M:P  entered values: M=2023, N=249.251131, O=270.9568168, P=226.9363529
    F  EMPTY (no value, no formula)
[8] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Equatorial Guinea" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    B:E  =B7/sum($B7:$E7)   <- as written in B8  fmt 0%
        values: B=0.3609152184, C=0.07991280964, D=0.4390302961, E=0.1201416759
    M:P  entered values: M=2023, N=518.5315809, O=563.7877577, P=476.8785941
    F  EMPTY (no value, no formula)
[9] G="Deaths" | H="Equatorial Guinea" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=328.2393935, O=353.0177926, P=304.1965382
[10] G="Deaths" | H="Guinea" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=40911.06775, O=42164.86619, P=39530.5179
[11] A="Maharashtra" | B="Value of preventing an under 5 death" | G="Deaths" | H="Guinea" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B13:E13,$B$2:$E$2)   <- as written in C11  fmt 0
        values: C=93.47975434
    M:P  entered values: M=2023, N=10847.948, O=11440.34753, P=10262.57521
    D:F  EMPTY (no value, no formula)
[12] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Guinea" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A11&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A11&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A11&B$5,$H:$H&$J:$J,0)))   <- as written in B12
        values: B=12904.05133, C=3071.522131, D=6841.40729, E=3124.570153
    M:P  entered values: M=2023, N=2626.735033, O=2819.457361, P=2419.019375
    F  EMPTY (no value, no formula)
[13] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Guinea" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    B:E  =B12/sum($B12:$E12)   <- as written in B13  fmt 0%
        values: B=0.4974279055, C=0.1184016384, D=0.2637239121, E=0.120446544
    M:P  entered values: M=2023, N=9449.607, O=10354.71862, P=8731.024
    F  EMPTY (no value, no formula)
[14] G="Deaths" | H="Guinea" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=5908.332493, O=6361.558966, P=5453.113519
[15] G="Deaths" | H="Guinea" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=6722.111583, O=7227.383, P=6164.607903
[16] A="Jharkhand" | B="Value of preventing an under 5 death" | G="Deaths" | H="Guinea" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B18:E18,$B$2:$E$2)   <- as written in C16  fmt 0
        values: C=92.67615734
    M:P  entered values: M=2023, N=5356.334051, O=5787.247376, P=4979.166597
    D:F  EMPTY (no value, no formula)
[17] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Lao People's Democratic Republic" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A16&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A16&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A16&B$5,$H:$H&$J:$J,0)))   <- as written in B17
        values: B=11125.07416, C=1877.253864, D=4544.841923, E=2306.345684
    M:P  entered values: M=2023, N=7792.782776, O=8639.115319, P=7006.941
    F  EMPTY (no value, no formula)
[18] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Lao People's Democratic Republic" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    B:E  =B17/sum($B17:$E17)   <- as written in B18  fmt 0%
        values: B=0.5603578917, C=0.09455523637, D=0.228918747, E=0.1161681249
    M:P  entered values: M=2023, N=2812.534048, O=3303.149767, P=2345.478169
    F  EMPTY (no value, no formula)
[19] G="Deaths" | H="Lao People's Democratic Republic" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=622.7432, O=767.8789, P=497.1629387
[20] A="Burkina Faso" | B="Value of preventing an under 5 death" | G="Deaths" | H="Lao People's Democratic Republic" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B22:E22,$B$2:$E$2)   <- as written in C20  fmt 0
        values: C=103.6213207
    M:P  entered values: M=2023, N=621.487242, O=775.3357894, P=511.0920655
    D:F  EMPTY (no value, no formula)
[21] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Lao People's Democratic Republic" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A20&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A20&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A20&B$5,$H:$H&$J:$J,0)))   <- as written in B21
        values: B=15991.80177, C=4319.142756, D=15242.4135, E=18890.10269
    M:P  entered values: M=2023, N=314.7507906, O=388.938956, P=254.2337
    F  EMPTY (no value, no formula)
[22] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Lao People's Democratic Republic" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    B:E  =B21/sum($B21:$E21)   <- as written in B22  fmt 0%
        values: B=0.2937322785, C=0.07933262689, D=0.2799677556, E=0.346967339
    M:P  entered values: M=2023, N=2905.937, O=3579.567819, P=2361.813996
    F  EMPTY (no value, no formula)
[23] G="Deaths" | H="Lao People's Democratic Republic" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=515.3309137, O=628.6896917, P=416.2883155
[24] A="Democratic Republic of the Congo" | B="Value of preventing an under 5 death" | G="Deaths" | H="Afghanistan" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B26:E26,$B$2:$E$2)   <- as written in C24  fmt 0
        values: C=105.6404318
    M  entered values: M=2023
    N:P  entered values: N=4029.873574, O=4927.767337, P=3179.297516  fmt #,##0.00
    D:F  EMPTY (no value, no formula)
[25] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Afghanistan" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A24&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A24&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A24&B$5,$H:$H&$J:$J,0)))   <- as written in B25
        values: B=49033.59541, C=9741.865221, D=75121.54895, E=76539.00217
    M  entered values: M=2023
    N:P  entered values: N=16691.05256, O=20162.43999, P=13117.53  fmt #,##0.00
    F  EMPTY (no value, no formula)
[26] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Afghanistan" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    B:E  =B25/sum($B25:$E25)   <- as written in B26  fmt 0%
        values: B=0.2330095263, C=0.04629371722, D=0.3569804822, E=0.3637162743
    M  entered values: M=2023
    N:P  entered values: N=10465.13305, O=13108.93116, P=8218.494559  fmt #,##0.00
    F  EMPTY (no value, no formula)
[27] G="Deaths" | H="South Sudan" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    M  entered values: M=2023
    N:P  entered values: N=32423.93683, O=33476.45217, P=31323.01931  fmt #,##0.00
[28] A="Liberia" | B="Value of preventing an under 5 death" | G="Deaths" | H="South Sudan" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B30:E30,$B$2:$E$2)   <- as written in C28  fmt 0
        values: C=101.7370457
    M  entered values: M=2023
    N:P  entered values: N=6147.581502, O=6490.616768, P=5827.17777  fmt #,##0.00
    D:F  EMPTY (no value, no formula)
[29] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="South Sudan" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A28&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A28&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A28&B$5,$H:$H&$J:$J,0)))   <- as written in B29
        values: B=4545.63221, C=838.0948073, D=4977.428581, E=3992.200495
    M  entered values: M=2023
    N:P  entered values: N=1708.067075, O=1841.038, P=1589.165467  fmt #,##0.00
    F  EMPTY (no value, no formula)
[30] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="South Sudan" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    B:E  =B29/sum($B29:$E29)   <- as written in B30  fmt 0%
        values: B=0.3166947284, C=0.05839016338, D=0.3467780322, E=0.278137076
    M  entered values: M=2023
    N:P  entered values: N=6384.522604, O=6868.165, P=5871.307985  fmt #,##0.00
    F  EMPTY (no value, no formula)
[31] G="Deaths" | H="South Sudan" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    M  entered values: M=2023
    N:P  entered values: N=4370.987031, O=4742.443, P=4028.227192  fmt #,##0.00
[32] A="Equatorial Guinea" | B="Value of preventing an under 5 death" | G="Deaths" | H="South Sudan" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B34:E34,$B$2:$E$2)   <- as written in C32  fmt 0
        values: C=102.0233866
    M  entered values: M=2023
    N:P  entered values: N=9117.68682, O=9867.792, P=8372.362844  fmt #,##0.00
    D:F  EMPTY (no value, no formula)
[33] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="South Sudan" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A32&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A32&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A32&B$5,$H:$H&$J:$J,0)))   <- as written in B33
        values: B=566.2610513, C=143.833726, D=846.7709744, E=556.7797139
    M  entered values: M=2023
    N:P  entered values: N=4695.091798, O=5084.111324, P=4372.222774  fmt #,##0.00
    F  EMPTY (no value, no formula)
[34] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Afghanistan" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    B:E  =B33/sum($B33:$E33)   <- as written in B34  fmt 0%
        values: B=0.2679073007, C=0.06805007195, D=0.4006211014, E=0.263421526
    M  entered values: M=2023
    N:P  entered values: N=70589.74659, O=77629.2174, P=63389.90326  fmt #,##0.00
    F  EMPTY (no value, no formula)
[35] G="Deaths" | H="Afghanistan" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=21572.25475, O=25334.58635, P=18035.1704
[36] A="Guinea-Bissau" | B="Value of preventing an under 5 death" | G="Deaths" | H="Afghanistan" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B38:E38,$B$2:$E$2)   <- as written in C36  fmt 0
        values: C=101.243299
    M:P  entered values: M=2023, N=9620.497269, O=12035.06239, P=7668.511993
    D:F  EMPTY (no value, no formula)
[37] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Afghanistan" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A36&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A36&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A36&B$5,$H:$H&$J:$J,0)))   <- as written in B37
        values: B=1952.837692, C=347.7356947, D=1351.646219, E=1573.917198
    M:P  entered values: M=2023, N=8210.935, O=10431.11087, P=6663.242366
    F  EMPTY (no value, no formula)
[38] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Papua New Guinea" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    B:E  =B37/sum($B37:$E37)   <- as written in B38  fmt 0%
        values: B=0.3736675416, C=0.06653780943, D=0.2586320011, E=0.3011626479
    M:P  entered values: M=2023, N=12809.6541, O=13917.2826, P=11379.17104
    F  EMPTY (no value, no formula)
[39] G="Deaths" | H="Papua New Guinea" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=5228.104209, O=6134.184283, P=4329.348015
[40] A="Cameroon" | B="Value of preventing an under 5 death" | G="Deaths" | H="Papua New Guinea" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B42:E42,$B$2:$E$2)   <- as written in C40  fmt 0
        values: C=104.776433
    M:P  entered values: M=2023, N=684.6568356, O=832.168395, P=542.6058046
    D:F  EMPTY (no value, no formula)
[41] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Papua New Guinea" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A40&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A40&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A40&B$5,$H:$H&$J:$J,0)))   <- as written in B41
        values: B=20809.45037, C=4573.525293, D=21434.71349, E=27561.43763
    M:P  entered values: M=2023, N=2057.73531, O=2503.640026, P=1620.913439
    F  EMPTY (no value, no formula)
[42] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Papua New Guinea" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    B:E  =B41/sum($B41:$E41)   <- as written in B42  fmt 0%
        values: B=0.2797754057, C=0.06148936525, D=0.2881818383, E=0.3705533907
    M:P  entered values: M=2023, N=1037.195069, O=1280.690722, P=824.0027444
    F  EMPTY (no value, no formula)
[43] G="Deaths" | H="Papua New Guinea" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=2545.648684, O=3136.194252, P=2004.253665
[44] A="CÃ´te d'Ivoire" | B="Value of preventing an under 5 death" | G="Deaths" | H="Papua New Guinea" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B46:E46,$B$2:$E$2)   <- as written in C44  fmt 0
        values: C=102.0159695
    M:P  entered values: M=2023, N=1256.313989, O=1528.842807, P=1018.565709
    D:F  EMPTY (no value, no formula)
[45] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Guinea-Bissau" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A44&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A44&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A44&B$5,$H:$H&$J:$J,0)))   <- as written in B45
        values: B=24952.05125, C=4672.266235, D=24502.67984, E=22686.26693
    M:P  entered values: M=2023, N=5226.136804, O=5402.916937, P=5050.286254
    F  EMPTY (no value, no formula)
[46] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Guinea-Bissau" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    B:E  =B45/sum($B45:$E45)   <- as written in B46  fmt 0%
        values: B=0.3248403969, C=0.06082629452, D=0.3189902171, E=0.2953430915
    M:P  entered values: M=2023, N=1952.837692, O=2063.297496, P=1849.892641
    F  EMPTY (no value, no formula)
[47] G="Deaths" | H="Guinea-Bissau" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=347.7356947, O=376.1012986, P=320.2493175
[48] A="Madagascar" | B="Value of preventing an under 5 death" | G="Deaths" | H="Guinea-Bissau" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B50:E50,$B$2:$E$2)   <- as written in C48  fmt 0
        values: C=103.1089573
    M:P  entered values: M=2023, N=1075.496971, O=1155.400806, P=998.8744849
    D:F  EMPTY (no value, no formula)
[49] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Guinea-Bissau" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A48&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A48&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A48&B$5,$H:$H&$J:$J,0)))   <- as written in B49
        values: B=18150.60334, C=2962.134, D=18642.86469, E=18772.7103
    M:P  entered values: M=2023, N=498.4202273, O=538.1816314, P=463.5967804
    F  EMPTY (no value, no formula)
[50] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Guinea-Bissau" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    B:E  =B49/sum($B49:$E49)   <- as written in B50  fmt 0%
        values: B=0.3101166361, C=0.0506102753, D=0.3185272896, E=0.320745799
    M:P  entered values: M=2023, N=840.8149081, O=900.3805727, P=780.9651066
    F  EMPTY (no value, no formula)
[51] G="Deaths" | H="Guinea-Bissau" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=510.8313114, O=549.4566479, P=467.1333546
[52] A="Angola" | B="Value of preventing an under 5 death" | G="Deaths" | H="Madagascar" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B54:E54,$B$2:$E$2)   <- as written in C52  fmt 0
        values: C=104.1843185
    M:P  entered values: M=2023, N=58528.31187, O=60197.95488, P=56607.97504
    D:F  EMPTY (no value, no formula)
[53] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Madagascar" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A52&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A52&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A52&B$5,$H:$H&$J:$J,0)))   <- as written in B53
        values: B=18908.97149, C=4083.566772, D=24091.8956, E=23947.13542
    M:P  entered values: M=2023, N=18150.60334, O=19194.68825, P=17111.00622
    F  EMPTY (no value, no formula)
[54] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Madagascar" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    B:E  =B53/sum($B53:$E53)   <- as written in B54  fmt 0%
        values: B=0.2662051772, C=0.05748946297, D=0.3391716647, E=0.3371336951
    M:P  entered values: M=2023, N=2962.134, O=3215.928316, P=2712.303341
    F  EMPTY (no value, no formula)
[55] G="Deaths" | H="Madagascar" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=11645.77266, O=12558.35246, P=10789.56752
[56] A="Mozambique" | B="Value of preventing an under 5 death" | G="Deaths" | H="Madagascar" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B58:E58,$B$2:$E$2)   <- as written in C56  fmt 0
        values: C=101.9267112
    M:P  entered values: M=2023, N=7126.937642, O=7647.157092, P=6608.44205
    D:F  EMPTY (no value, no formula)
[57] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Madagascar" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A56&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A56&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A56&B$5,$H:$H&$J:$J,0)))   <- as written in B57
        values: B=23120.29055, C=3354.898, D=26961.1763, E=20307.07588
    M:P  entered values: M=2023, N=10212.89269, O=11047.24906, P=9461.653983
    F  EMPTY (no value, no formula)
[58] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Madagascar" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    B:E  =B57/sum($B57:$E57)   <- as written in B58  fmt 0%
        values: B=0.3135233496, C=0.04549418859, D=0.3656077887, E=0.2753746731
    M:P  entered values: M=2023, N=8429.972, O=9107.845419, P=7766.906992
    F  EMPTY (no value, no formula)
[59] G="Deaths" | H="Niger" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=143179.5491, O=147819.7692, P=138579.9614
[60] A="Congo" | B="Value of preventing an under 5 death" | G="Deaths" | H="Niger" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B62:E62,$B$2:$E$2)   <- as written in C60  fmt 0
        values: C=103.0241165
    M:P  entered values: M=2023, N=26262.78744, O=27633.28855, P=24701.88299
    D:F  EMPTY (no value, no formula)
[61] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Niger" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A60&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A60&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A60&B$5,$H:$H&$J:$J,0)))   <- as written in B61
        values: B=2242.505262, C=469.0466463, D=2554.984034, E=2396.841252
    M:P  entered values: M=2023, N=11080.00007, O=11970.71225, P=10158.85858
    F  EMPTY (no value, no formula)
[62] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Niger" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    B:E  =B61/sum($B61:$E61)   <- as written in B62  fmt 0%
        values: B=0.292626241, C=0.0612062586, D=0.333401837, E=0.3127656634
    M:P  entered values: M=2023, N=43038.34191, O=47119.94985, P=39767.00294
    F  EMPTY (no value, no formula)
[63] G="Deaths" | H="Niger" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=26744.59559, O=28698.27235, P=24764.58646
[64] A="Sierra Leone" | B="Value of preventing an under 5 death" | G="Deaths" | H="Niger" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B66:E66,$B$2:$E$2)   <- as written in C64  fmt 0
        values: C=104.3319571
    M:P  entered values: M=2023, N=17701.12271, O=19197.67397, P=16410.50669
    D:F  EMPTY (no value, no formula)
[65] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Niger" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A64&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A64&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A64&B$5,$H:$H&$J:$J,0)))   <- as written in B65
        values: B=6070.801687, C=1056.618017, D=10260.73617, E=8014.655795
    M:P  entered values: M=2023, N=18352.70143, O=19825.20106, P=17040.07996
    F  EMPTY (no value, no formula)
[66] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Nigeria" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    B:E  =B65/sum($B65:$E65)   <- as written in B66  fmt 0%
        values: B=0.2389814862, C=0.04159453021, D=0.4039212787, E=0.3155027049
    M:P  entered values: M=2023, N=717728.9236, O=740508.7589, P=696749.9984
    F  EMPTY (no value, no formula)
[67] G="Deaths" | H="Nigeria" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=200154.85, O=211721.9351, P=190157.0429
[68] A="South Sudan" | B="Value of preventing an under 5 death" | G="Deaths" | H="Nigeria" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B70:E70,$B$2:$E$2)   <- as written in C68  fmt 0
        values: C=105.4280571
    M:P  entered values: M=2023, N=42027.55802, O=45011.4757, P=38923.58826
    D:F  EMPTY (no value, no formula)
[69] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Nigeria" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A68&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A68&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A68&B$5,$H:$H&$J:$J,0)))   <- as written in B69
        values: B=6147.581502, C=1708.067075, D=13812.77862, E=10755.50963
    M:P  entered values: M=2023, N=199250.9297, O=213443.3869, P=184492.5442
    F  EMPTY (no value, no formula)
[70] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Nigeria" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    B:E  =B69/sum($B69:$E69)   <- as written in B70  fmt 0%
        values: B=0.189600095, C=0.05267920067, D=0.4260055986, E=0.3317151058
    M:P  entered values: M=2023, N=91111.17, O=98395.5486, P=84495.9
    F  EMPTY (no value, no formula)
[71] G="Deaths" | H="Nigeria" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=97566.83692, O=104279.9586, P=90192.29748
[72] A="Guinea" | B="Value of preventing an under 5 death" | G="Deaths" | H="Nigeria" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B74:E74,$B$2:$E$2)   <- as written in C72  fmt 0
        values: C=105.111231
    M:P  entered values: M=2023, N=87617.58396, O=93927.00432, P=81368.46187
    D:F  EMPTY (no value, no formula)
[73] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Angola" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A72&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A72&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A72&B$5,$H:$H&$J:$J,0)))   <- as written in B73
        values: B=10847.948, C=2626.735033, D=12078.44563, E=15357.93949
    M:P  entered values: M=2023, N=71031.57, O=73266.99967, P=68642.92
    F  EMPTY (no value, no formula)
[74] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Angola" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    B:E  =B73/sum($B73:$E73)   <- as written in B74  fmt 0%
        values: B=0.2651592464, C=0.06420597534, D=0.2952366236, E=0.3753981546
    M:P  entered values: M=2023, N=18908.97149, O=20164.36554, P=17708.77942
    F  EMPTY (no value, no formula)
[75] G="Deaths" | H="Angola" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=4083.566772, O=4417.469882, P=3773.692273
[76] A="Niger" | B="Value of preventing an under 5 death" | G="Deaths" | H="Angola" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B78:E78,$B$2:$E$2)   <- as written in C76  fmt 0
        values: C=109.2741049
    M:P  entered values: M=2023, N=15725.91943, O=17037.96571, P=14651.2102
    D:F  EMPTY (no value, no formula)
[77] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Angola" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A76&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A76&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A76&B$5,$H:$H&$J:$J,0)))   <- as written in B77
        values: B=26262.78744, C=11080.00007, D=36053.82415, E=69782.9375
    M:P  entered values: M=2023, N=8221.215986, O=8901.918325, P=7539.555422
    F  EMPTY (no value, no formula)
[78] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Angola" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    B:E  =B77/sum($B77:$E77)   <- as written in B78  fmt 0%
        values: B=0.1834255492, C=0.07738535379, D=0.2518084766, E=0.4873806204
    M:P  entered values: M=2023, N=13270.75664, O=14450.37725, P=12358.49982
    F  EMPTY (no value, no formula)
[79] G="Deaths" | H="Angola" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=10821.13896, O=11573.91909, P=10073.75553
[80] A="Somalia" | B="Value of preventing an under 5 death" | G="Deaths" | H="Sierra Leone" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B82:E82,$B$2:$E$2)   <- as written in C80  fmt 0
        values: C=104.8628511
    M:P  entered values: M=2023, N=25402.81154, O=26238.03532, P=24662.96889
    D:F  EMPTY (no value, no formula)
[81] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Sierra Leone" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A80&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A80&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A80&B$5,$H:$H&$J:$J,0)))   <- as written in B81
        values: B=16786.19942, C=6533.720049, D=25655.62424, E=26597.32621
    M:P  entered values: M=2023, N=6070.801687, O=6455.777742, P=5743.825993
    F  EMPTY (no value, no formula)
[82] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Sierra Leone" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    B:E  =B81/sum($B81:$E81)   <- as written in B82  fmt 0%
        values: B=0.2221193855, C=0.08645589424, D=0.3394819366, E=0.3519427837
    M:P  entered values: M=2023, N=1056.618017, O=1135.389624, P=976.167881
    F  EMPTY (no value, no formula)
[83] G="Deaths" | H="Sierra Leone" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=4483.405311, O=4858.123196, P=4134.72174
[84] A="Chad" | B="Value of preventing an under 5 death" | G="Deaths" | H="Sierra Leone" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B86:E86,$B$2:$E$2)   <- as written in C84  fmt 0
        values: C=104.5734232
    M:P  entered values: M=2023, N=3531.250484, O=3805.269616, P=3278.314925
    D:F  EMPTY (no value, no formula)
[85] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Sierra Leone" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A84&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A84&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A84&B$5,$H:$H&$J:$J,0)))   <- as written in B85
        values: B=23130.70022, C=6086.260607, D=32695.73379, E=32294.63311
    M:P  entered values: M=2023, N=5394.137173, O=5835.143869, P=4989.289543
    F  EMPTY (no value, no formula)
[86] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Sierra Leone" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    B:E  =B85/sum($B85:$E85)   <- as written in B86  fmt 0%
        values: B=0.2455297351, C=0.06460495966, D=0.3470614715, E=0.3428038337
    M:P  entered values: M=2023, N=4866.599, O=5246.346327, P=4479.466592
    F  EMPTY (no value, no formula)
[87] G="Deaths" | H="Chad" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=94207.32772, O=97142.51156, P=91364.89492
[88] A="Afghanistan" | B="Value of preventing an under 5 death" | G="Deaths" | H="Chad" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B90:E90,$B$2:$E$2)   <- as written in C88  fmt 0
        values: C=97.87902224
    M:P  entered values: M=2023, N=23130.70022, O=24294.81805, P=22006.34186
    D:F  EMPTY (no value, no formula)
[89] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Chad" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A88&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A88&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A88&B$5,$H:$H&$J:$J,0)))   <- as written in B89
        values: B=21572.25475, C=9620.497269, D=27156.18561, E=12240.80857
    M:P  entered values: M=2023, N=6086.260607, O=6554.093437, P=5600.54396
    F  EMPTY (no value, no formula)
[90] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Chad" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    B:E  =B89/sum($B89:$E89)   <- as written in B90  fmt 0%
        values: B=0.3056004011, C=0.1362874608, D=0.3847043951, E=0.1734077431
    M:P  entered values: M=2023, N=20519.78263, O=22017.88461, P=18968.55808
    F  EMPTY (no value, no formula)
[91] G="Deaths" | H="Chad" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=11774.85047, O=12654.63128, P=10840.58397
[92] A="Myanmar" | B="Value of preventing an under 5 death" | G="Deaths" | H="Chad" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B94:E94,$B$2:$E$2)   <- as written in C92  fmt 0
        values: C=95.84951576
    M:P  entered values: M=2023, N=16547.54616, O=17986.70556, P=15389.00637
    D:F  EMPTY (no value, no formula)
[93] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Chad" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A92&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A92&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A92&B$5,$H:$H&$J:$J,0)))   <- as written in B93
        values: B=19672.81562, C=4078.610214, D=16341.75987, E=6613.80173
    M:P  entered values: M=2023, N=16148.18762, O=17582.06403, P=14829.68723
    F  EMPTY (no value, no formula)
[94] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="CÃ´te d'Ivoire" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    B:E  =B93/sum($B93:$E93)   <- as written in B94  fmt 0%
        values: B=0.4211964141, C=0.08732334149, D=0.3498782681, E=0.1416019763
    M:P  entered values: M=2023, N=76813.26464, O=79272.17773, P=74358.92353
    F  EMPTY (no value, no formula)
[95] G="Deaths" | H="CÃ´te d'Ivoire" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=24952.05125, O=26434.51278, P=23665.13117
[96] A="Nigeria" | B="Value of preventing an under 5 death" | G="Deaths" | H="CÃ´te d'Ivoire" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B98:E98,$B$2:$E$2)   <- as written in C96  fmt 0
        values: C=105.7438785
    M:P  entered values: M=2023, N=4672.266235, O=5067.044, P=4277.457523
    D:F  EMPTY (no value, no formula)
[97] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="CÃ´te d'Ivoire" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A96&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A96&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A96&B$5,$H:$H&$J:$J,0)))   <- as written in B97
        values: B=200154.85, C=42027.55802, D=185184.4209, E=290362.0997
    M:P  entered values: M=2023, N=13314.69293, O=14372.73775, P=12220.57643
    F  EMPTY (no value, no formula)
[98] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="CÃ´te d'Ivoire" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    B:E  =B97/sum($B97:$E97)   <- as written in B98  fmt 0%
        values: B=0.2788724851, C=0.05855631053, D=0.2580144307, E=0.4045567737
    M:P  entered values: M=2023, N=9371.574, O=10102.8903, P=8703.530609
    F  EMPTY (no value, no formula)
[99] G="Deaths" | H="CÃ´te d'Ivoire" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=14385.24485, O=15495.61583, P=13354.45512
[100] A="Papua New Guinea" | B="Value of preventing an under 5 death" | G="Deaths" | H="CÃ´te d'Ivoire" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    C  =SUMPRODUCT(B102:E102,$B$2:$E$2)   <- as written in C100  fmt 0
        values: C=99.28178258
    M:P  entered values: M=2023, N=10117.43499, O=10923.30294, P=9318.064
    D:F  EMPTY (no value, no formula)
[101] A="Number of deaths (2023, all causes, IHME)" | G="Deaths" | H="Somalia" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    B:E  =IFERROR(INDEX($N:$N, MATCH($A100&B$3,$H:$H&$J:$J,0)), INDEX($N:$N, MATCH($A100&B$4,$H:$H&$J:$J,0))+INDEX($N:$N, MATCH($A100&B$5,$H:$H&$J:$J,0)))   <- as written in B101
        values: B=5228.104209, C=684.6568356, D=3801.962673, E=3094.93038
    M:P  entered values: M=2023, N=75572.86992, O=77768.65, P=73441.98912
    F  EMPTY (no value, no formula)
[102] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Somalia" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    B:E  =B101/sum($B101:$E101)   <- as written in B102  fmt 0%
        values: B=0.408137813, C=0.05344850301, D=0.2968044761, E=0.2416092079
    M:P  entered values: M=2023, N=16786.19942, O=17886.26361, P=15831.63809
    F  EMPTY (no value, no formula)
[103] G="Deaths" | H="Somalia" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=6533.720049, O=7013.35067, P=6042.582468
[104] G="Deaths" | H="Somalia" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=15284.11801, O=16505.82544, P=14043.74319
[105] G="Deaths" | H="Somalia" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=11313.20819, O=12250.87284, P=10452.98818
[106] G="Deaths" | H="Somalia" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=14073.57855, O=15123.86088, P=13009.0942
[107] G="Deaths" | H="Somalia" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=11582.04569, O=12515.55536, P=10717.65202
[108] G="Deaths" | H="Myanmar" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=46706.98744, O=50815.11992, P=42303.38599
[109] G="Deaths" | H="Myanmar" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=19672.81562, O=23018.5794, P=16762.17013
[110] G="Deaths" | H="Myanmar" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=4078.610214, O=5028.693676, P=3226.93
[111] G="Deaths" | H="Myanmar" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=4662.687966, O=5649.95717, P=3798.475195
[112] G="Deaths" | H="Myanmar" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=1951.113764, O=2380.997774, P=1613.599418
[113] G="Deaths" | H="Myanmar" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=13400.39433, O=16631.35437, P=10884.18076
[114] G="Deaths" | H="Myanmar" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=2941.365543, O=3589.533, P=2350.639317
[115] G="Deaths" | H="Liberia" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=14353.35609, O=14816.19817, P=13890.08289
[116] G="Deaths" | H="Liberia" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=4545.63221, O=4784.63257, P=4337.568507
[117] G="Deaths" | H="Liberia" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=838.0948073, O=911.2676053, P=770.910896
[118] G="Deaths" | H="Liberia" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=2050.875527, O=2217.311373, P=1895.735462
[119] G="Deaths" | H="Liberia" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=1941.324968, O=2106.930897, P=1793.357759
[120] G="Deaths" | H="Liberia" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=2829.925691, O=3035.316397, P=2645.323388
[121] G="Deaths" | H="Liberia" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=2147.50289, O=2319.934879, P=1976.995527
[122] G="Deaths" | H="Congo" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=7663.377195, O=7886.27254, P=7404.758
[123] G="Deaths" | H="Congo" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=2242.505262, O=2380.71876, P=2095.9664
[124] G="Deaths" | H="Congo" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=469.0466463, O=507.179602, P=435.2109907
[125] G="Deaths" | H="Congo" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=1545.464572, O=1673.695071, P=1437.723667
[126] G="Deaths" | H="Congo" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=851.3766799, O=918.7746595, P=780.8437597
[127] G="Deaths" | H="Congo" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=1428.922286, O=1553.310083, P=1326.867759
[128] G="Deaths" | H="Congo" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=1126.061748, O=1218.496954, P=1037.923658
[129] G="Deaths" | H="Jharkhand" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=19853.51582, O=23035.37924, P=16796.19328
[130] G="Deaths" | H="Jharkhand" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=11125.07416, O=13961.10672, P=8665.028
[131] G="Deaths" | H="Jharkhand" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=1877.253864, O=2517.712661, P=1398.199168
[132] G="Deaths" | H="Jharkhand" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=1405.868035, O=1824.122603, P=997.711951
[133] G="Deaths" | H="Burkina Faso" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=54443.46, O=56079.97255, P=52741.0338
[134] G="Deaths" | H="Burkina Faso" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=15991.80177, O=16956.83108, P=14942.39173
[135] G="Deaths" | H="Burkina Faso" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=4319.142756, O=4656.894687, P=3981.951359
[136] G="Deaths" | H="Burkina Faso" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=11183.51103, O=12094.29524, P=10442.39068
[137] G="Deaths" | H="Burkina Faso" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=7706.591663, O=8374.464192, P=7158.915209
[138] G="Deaths" | H="Burkina Faso" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=8666.359743, O=9377.557, P=7973.30371
[139] G="Deaths" | H="Burkina Faso" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=6576.053761, O=7137.087209, P=6098.888
[140] G="Deaths" | H="Cameroon" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=74379.12678, O=76914.43036, P=71541.42413
[141] G="Deaths" | H="Cameroon" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=20809.45037, O=22138.98403, P=19560.42228
[142] G="Deaths" | H="Cameroon" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=4573.525293, O=5003.106, P=4231.30835
[143] G="Deaths" | H="Cameroon" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=17275.91382, O=18827.91741, P=15742.13761
[144] G="Deaths" | H="Cameroon" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=10285.52381, O=11052.7424, P=9543.621726
[145] G="Deaths" | H="Cameroon" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=11086.41935, O=12116.0831, P=10130.16019
[146] G="Deaths" | H="Cameroon" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=10348.29413, O=11121.35874, P=9513.373227
[147] G="Deaths" | H="Jharkhand" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=900.477649, O=1169.304028, P=655.5971658
[148] G="Deaths" | H="Jharkhand" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=3094.026923, O=4196.467597, P=2349.903772
[149] G="Deaths" | H="Jharkhand" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=1450.815, O=1937.68216, P=1078.53204
[150] G="Deaths" | H="Democratic Republic of the Congo" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=210436.0118, O=217278.5389, P=203945.1528
[151] G="Deaths" | H="Democratic Republic of the Congo" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=49033.59541, O=52063.23053, P=46323.1484
[152] G="Deaths" | H="Democratic Republic of the Congo" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=9741.865221, O=10501.57428, P=9048.69634
[153] G="Deaths" | H="Democratic Republic of the Congo" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=51742.07685, O=55978.17972, P=48036.50907
[154] G="Deaths" | H="Democratic Republic of the Congo" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=24796.92533, O=26633.39222, P=22947.72691
[155] G="Deaths" | H="Democratic Republic of the Congo" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=38571.15901, O=41923.89848, P=35835.68142
[156] G="Deaths" | H="Democratic Republic of the Congo" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=36550.38994, O=39356.42022, P=33812.11923
[157] G="Deaths" | H="Mozambique" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=73743.44072, O=76215.8583, P=71418.37979
[158] G="Deaths" | H="Mozambique" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=23120.29055, O=24466.92, P=21725.13733
[159] G="Deaths" | H="Mozambique" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=3354.898, O=3639.599473, P=3111.556274
[160] G="Deaths" | H="Mozambique" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=11735.69262, O=12681.16778, P=10763.05891
[161] G="Deaths" | H="Mozambique" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=8571.383257, O=9274.110565, P=7923.304674
[162] G="Deaths" | H="Mozambique" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=15261.28021, O=16463.89337, P=14214.31273
[163] G="Deaths" | H="Mozambique" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=11699.89609, O=12605.89, P=10818.32639
[164] G="Deaths" | H="Maharashtra" | I="Both" | J="<5 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=25941.55091, O=30195.20121, P=22360.90998
[165] G="Deaths" | H="Maharashtra" | I="Both" | J="0-6 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=12904.05133, O=16677.58544, P=9852.906
[166] G="Deaths" | H="Maharashtra" | I="Both" | J="7-27 days" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=3071.522131, O=4094.267775, P=2144.159251
[167] G="Deaths" | H="Maharashtra" | I="Both" | J="2-4 years" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=1911.274227, O=2605.980513, P=1311.492469
[168] G="Deaths" | H="Maharashtra" | I="Both" | J="12-23 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=1213.295926, O=1599.906255, P=906.7036764
[169] G="Deaths" | H="Maharashtra" | I="Both" | J="1-5 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=4649.69273, O=6263.682438, P=3472.318323
[170] G="Deaths" | H="Maharashtra" | I="Both" | J="6-11 months" | K="All causes" | L="Number"
    M:P  entered values: M=2023, N=2191.714561, O=2956.840682, P=1511.359812
```
