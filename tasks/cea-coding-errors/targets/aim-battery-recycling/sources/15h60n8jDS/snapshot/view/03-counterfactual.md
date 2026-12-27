# Counterfactual

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Dietary iron deficiency prevalence"
[3] A="GBD dietary iron deficiency prevalence data (both sexes)"
    D  =HYPERLINK("http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2017-permalink/e1a5735ab700f13c9de84a0f98985c5c","Source")   <- as written in D3
        values: D=Source
[4] A="Year" | B="0-4 years" | C="5-14 years" | D="15-49 years"
[5]
    A  entered values: A=1990
    B:D  entered values: B=0.3460693863, C=0.2775991795, D=0.3342454087  fmt 0.0000
[6]
    A  entered values: A=1991
    B:D  entered values: B=0.3389869753, C=0.2796430578, D=0.3305468745  fmt 0.0000
[7]
    A  entered values: A=1992
    B:D  entered values: B=0.3326337154, C=0.2816351276, D=0.3270187615  fmt 0.0000
[8]
    A  entered values: A=1993
    B:D  entered values: B=0.3272923047, C=0.2834795062, D=0.3237821007  fmt 0.0000
[9]
    A  entered values: A=1994
    B:D  entered values: B=0.3225802598, C=0.28514579, D=0.3209611308  fmt 0.0000
[10]
    A  entered values: A=1995
    B:D  entered values: B=0.3185153897, C=0.2866112739, D=0.3186766809  fmt 0.0000
[11]
    A  entered values: A=1996
    B:D  entered values: B=0.3150035722, C=0.288007112, D=0.3165821347  fmt 0.0000
[12]
    A  entered values: A=1997
    B:D  entered values: B=0.3115221714, C=0.2895267228, D=0.3145041878  fmt 0.0000
[13]
    A  entered values: A=1998
    B:D  entered values: B=0.3082878265, C=0.2912246156, D=0.3125883453  fmt 0.0000
[14]
    A  entered values: A=1999
    B:D  entered values: B=0.306381099, C=0.2929668681, D=0.310983478  fmt 0.0000
[15]
    A  entered values: A=2000
    B:D  entered values: B=0.3064743318, C=0.2944968905, D=0.3098441461  fmt 0.0000
[16]
    A  entered values: A=2001
    B:D  entered values: B=0.3079281574, C=0.2960218957, D=0.3092362317  fmt 0.0000
[17]
    A  entered values: A=2002
    B:D  entered values: B=0.3098597167, C=0.297738836, D=0.3090397695  fmt 0.0000
[18]
    A  entered values: A=2003
    B:D  entered values: B=0.3121270485, C=0.2993722342, D=0.3090790937  fmt 0.0000
[19]
    A  entered values: A=2004
    B:D  entered values: B=0.3146975428, C=0.3005359697, D=0.3091666005  fmt 0.0000
[20]
    A  entered values: A=2005
    B:D  entered values: B=0.3172966123, C=0.3007851835, D=0.309105472  fmt 0.0000
[21]
    A  entered values: A=2006
    B:D  entered values: B=0.3224993196, C=0.3000794639, D=0.3088886456  fmt 0.0000
[22]
    A  entered values: A=2007
    B:D  entered values: B=0.3312220933, C=0.298653291, D=0.3085871035  fmt 0.0000
[23]
    A  entered values: A=2008
    B:D  entered values: B=0.3406687333, C=0.2964506157, D=0.3081232403  fmt 0.0000
[24]
    A  entered values: A=2009
    B:D  entered values: B=0.3481233325, C=0.2935917285, D=0.3074191039  fmt 0.0000
[25]
    A  entered values: A=2010
    B:D  entered values: B=0.350725707, C=0.2904192239, D=0.306409225  fmt 0.0000
[26]
    A  entered values: A=2011
    B:D  entered values: B=0.3489467948, C=0.2868983483, D=0.305041908  fmt 0.0000
[27]
    A  entered values: A=2012
    B:D  entered values: B=0.3451821724, C=0.2828160215, D=0.3033470801  fmt 0.0000
[28]
    A  entered values: A=2013
    B:D  entered values: B=0.3396564758, C=0.2782616362, D=0.3013763378  fmt 0.0000
[29]
    A  entered values: A=2014
    B:D  entered values: B=0.3325803324, C=0.2732792828, D=0.2991318268  fmt 0.0000
[30]
    A  entered values: A=2015
    B:D  entered values: B=0.3234603582, C=0.2678547964, D=0.2965940638  fmt 0.0000
[31]
    A  entered values: A=2016
    B:D  entered values: B=0.3118655271, C=0.2620166611, D=0.2937788023  fmt 0.0000
[32]
    A  entered values: A=2017
    B:D  entered values: B=0.2977932746, C=0.2558228905, D=0.2907138389  fmt 0.0000
[34] A="Trends (ppt change per year)"
[35] A="1991-2017 (NCAP)"
    B:D  =(B32-B6)/26   <- as written in B35  fmt 0.000000
        values: B=-0.001584373103, C=-0.0009161602803, D=-0.001532039829
[36] A="2013-2017 (NIPI)"
    B:D  =(B32-B28)/4   <- as written in B36  fmt 0.000000
        values: B=-0.01046580029, C=-0.005609686426, D=-0.002665624724
[38] A="Extrapolating trends"
[40] A="1991-2017 (NCAP)"
[41]
    A  entered values: A=2018
    B:D  =B32+B$35   <- as written in B41  fmt 0.0000
        values: B=0.2962089015, C=0.2549067302, D=0.2891817991
[42]
    A  entered values: A=2019
    B:D  =B41+B$35   <- as written in B42  fmt 0.0000
        values: B=0.2946245284, C=0.2539905699, D=0.2876497593
[43]
    A  entered values: A=2020
    B:D  =B42+B$35   <- as written in B43  fmt 0.0000
        values: B=0.2930401553, C=0.2530744096, D=0.2861177194
[44]
    A  entered values: A=2021
    B:D  =B43+B$35   <- as written in B44  fmt 0.0000
        values: B=0.2914557822, C=0.2521582493, D=0.2845856796
[45]
    A  entered values: A=2022
    B:D  =B44+B$35   <- as written in B45  fmt 0.0000
        values: B=0.2898714091, C=0.2512420891, D=0.2830536398
[46]
    A  entered values: A=2023
    B:D  =B45+B$35   <- as written in B46  fmt 0.0000
        values: B=0.288287036, C=0.2503259288, D=0.2815216
[47]
    A  entered values: A=2024
    B:D  =B46+B$35   <- as written in B47  fmt 0.0000
        values: B=0.2867026629, C=0.2494097685, D=0.2799895601
[48]
    A  entered values: A=2025
    B:D  =B47+B$35   <- as written in B48  fmt 0.0000
        values: B=0.2851182898, C=0.2484936082, D=0.2784575203
[49]
    A  entered values: A=2026
    B:D  =B48+B$35   <- as written in B49  fmt 0.0000
        values: B=0.2835339167, C=0.2475774479, D=0.2769254805
[50] A="Average July 2021 - July 2026"
    B:D  =((0.5*B44)+B45+B46+B47+B48+(0.5*B49))/5   <- as written in B50  fmt 0.0000
        values: B=0.2874948495, C=0.2498678486, D=0.28075558
[52] A="2013-2017 (NIPI)"
[53]
    A  entered values: A=2018
    B:D  =B32+B$36   <- as written in B53  fmt 0.0000
        values: B=0.2873274744, C=0.250213204, D=0.2880482142
[54]
    A  entered values: A=2019
    B:D  =B53+B$36   <- as written in B54  fmt 0.0000
        values: B=0.2768616741, C=0.2446035176, D=0.2853825895
[55]
    A  entered values: A=2020
    B:D  =B54+B$36   <- as written in B55  fmt 0.0000
        values: B=0.2663958738, C=0.2389938312, D=0.2827169648
[56] F="Avg. 2022-2025"
    A  entered values: A=2021
    B:D  =B55+B$36   <- as written in B56  (pattern 1 of 2 in this row)  fmt 0.0000
        values: B=0.2559300735, C=0.2333841448, D=0.28005134
    G  =average(B57:D60)   <- as written in G56  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.2408375932
    E  EMPTY (no value, no formula)
[57]
    A,F  entered values: A=2022, F=2026
    B:D  =B56+B$36   <- as written in B57  (pattern 1 of 2 in this row)  fmt 0.0000
        values: B=0.2454642732, C=0.2277744583, D=0.2773857153
    G  =average(B61:D61)   <- as written in G57  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.2252200004
    E  EMPTY (no value, no formula)
[58] F="Ratio"
    A  entered values: A=2023
    B:D  =B57+B$36   <- as written in B58  (pattern 1 of 2 in this row)  fmt 0.0000
        values: B=0.2349984729, C=0.2221647719, D=0.2747200906
    G  =G57/G56   <- as written in G58  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.9351530105
    E  EMPTY (no value, no formula)
[59]
    A  entered values: A=2024
    B:D  =B58+B$36   <- as written in B59  fmt 0.0000
        values: B=0.2245326726, C=0.2165550855, D=0.2720544659
[60]
    A  entered values: A=2025
    B:D  =B59+B$36   <- as written in B60  fmt 0.0000
        values: B=0.2140668723, C=0.2109453991, D=0.2693888411
[61]
    A  entered values: A=2026
    B:D  =B60+B$36   <- as written in B61  fmt 0.0000
        values: B=0.203601072, C=0.2053357126, D=0.2667232164
[62] A="Average July 2021 - July 2026"
    B:D  =((0.5*B56)+B57+B58+B59+B60+(0.5*B61))/5   <- as written in B62  fmt 0.0000
        values: B=0.2297655727, C=0.2193599287, D=0.2733872782
[64] A="Anemia Mukt Bharat target"
[65]
    A  entered values: A=2018
    B:D  =B32+B36   <- as written in B65  fmt 0.0000
        values: B=0.2873274744, C=0.250213204, D=0.2880482142
[66]
    A  entered values: A=2019
    B  =B65-0.03   <- as written in B66  (pattern 1 of 3 in this row)  fmt 0.0000
        values: B=0.2573274744
    C  =C65+C$36   <- as written in C66  (pattern 2 of 3 in this row)  fmt 0.0000
        values: C=0.2446035176
    D  =D65+((0.585*-0.03)+(0.415*D$36))   <- as written in D66  (pattern 3 of 3 in this row)  fmt 0.0000
        values: D=0.26939198
[67]
    A  entered values: A=2020
    B  =B66-0.03   <- as written in B67  (pattern 1 of 3 in this row)  fmt 0.0000
        values: B=0.2273274744
    C  =C66+C$36   <- as written in C67  (pattern 2 of 3 in this row)  fmt 0.0000
        values: C=0.2389938312
    D  =D66+((0.585*-0.03)+(0.415*D$36))   <- as written in D67  (pattern 3 of 3 in this row)  fmt 0.0000
        values: D=0.2507357457
[68]
    A  entered values: A=2021
    B  =B67-0.03   <- as written in B68  (pattern 1 of 3 in this row)  fmt 0.0000
        values: B=0.1973274744
    C  =C67+C$36   <- as written in C68  (pattern 2 of 3 in this row)  fmt 0.0000
        values: C=0.2333841448
    D  =D67+((0.585*-0.03)+(0.415*D$36))   <- as written in D68  (pattern 3 of 3 in this row)  fmt 0.0000
        values: D=0.2320795114
[69]
    A  entered values: A=2022
    B  =B68-0.03   <- as written in B69  (pattern 1 of 3 in this row)  fmt 0.0000
        values: B=0.1673274744
    C  =C68+C$36   <- as written in C69  (pattern 2 of 3 in this row)  fmt 0.0000
        values: C=0.2277744583
    D  =D68+((0.585*-0.03)+(0.415*D$36))   <- as written in D69  (pattern 3 of 3 in this row)  fmt 0.0000
        values: D=0.2134232772
[70]
    A  entered values: A=2023
    B  =B69-0.03   <- as written in B70  (pattern 1 of 3 in this row)  fmt 0.0000
        values: B=0.1373274744
    C  =C69+C$36   <- as written in C70  (pattern 2 of 3 in this row)  fmt 0.0000
        values: C=0.2221647719
    D  =D69+((0.585*-0.03)+(0.415*D$36))   <- as written in D70  (pattern 3 of 3 in this row)  fmt 0.0000
        values: D=0.1947670429
[71]
    A  entered values: A=2024
    B  =B70-0.03   <- as written in B71  (pattern 1 of 3 in this row)  fmt 0.0000
        values: B=0.1073274744
    C  =C70+C$36   <- as written in C71  (pattern 2 of 3 in this row)  fmt 0.0000
        values: C=0.2165550855
    D  =D70+((0.585*-0.03)+(0.415*D$36))   <- as written in D71  (pattern 3 of 3 in this row)  fmt 0.0000
        values: D=0.1761108087
[72]
    A  entered values: A=2025
    B  =B71-0.03   <- as written in B72  (pattern 1 of 3 in this row)  fmt 0.0000
        values: B=0.07732747435
    C  =C71+C$36   <- as written in C72  (pattern 2 of 3 in this row)  fmt 0.0000
        values: C=0.2109453991
    D  =D71+((0.585*-0.03)+(0.415*D$36))   <- as written in D72  (pattern 3 of 3 in this row)  fmt 0.0000
        values: D=0.1574545744
[73]
    A  entered values: A=2026
    B  =B72-0.03   <- as written in B73  (pattern 1 of 3 in this row)  fmt 0.0000
        values: B=0.04732747435
    C  =C72+C$36   <- as written in C73  (pattern 2 of 3 in this row)  fmt 0.0000
        values: C=0.2053357126
    D  =D72+((0.585*-0.03)+(0.415*D$36))   <- as written in D73  (pattern 3 of 3 in this row)  fmt 0.0000
        values: D=0.1387983401
[74] A="Average July 2021 - July 2026"
    B:D  =((0.5*B68)+B69+B70+B71+B72+(0.5*B73))/5   <- as written in B74  fmt 0.0000
        values: B=0.1223274744, C=0.2193599287, D=0.1854389258
[76] A="YLDs attributed to dietary iron deficiency"
[78] A="GBD dietary iron deficiency YLDs per 100,000 (all ages, both sexes)"
[79] A="Year" | B="YLDs per 100,000"
[80]
    A  entered values: A=1990
    B  entered values: B=1368.352336  fmt 0.000
[81]
    A  entered values: A=1991
    B  entered values: B=1358.668198  fmt 0.000
[82]
    A  entered values: A=1992
    B  entered values: B=1349.385033  fmt 0.000
[83]
    A  entered values: A=1993
    B  entered values: B=1341.001741  fmt 0.000
[84]
    A  entered values: A=1994
    B  entered values: B=1333.337051  fmt 0.000
[85]
    A  entered values: A=1995
    B  entered values: B=1326.692001  fmt 0.000
[86]
    A  entered values: A=1996
    B  entered values: B=1321.17596  fmt 0.000
[87]
    A  entered values: A=1997
    B  entered values: B=1315.83918  fmt 0.000
[88]
    A  entered values: A=1998
    B  entered values: B=1310.284026  fmt 0.000
[89]
    A  entered values: A=1999
    B  entered values: B=1304.253716  fmt 0.000
[90]
    A  entered values: A=2000
    B  entered values: B=1297.249842  fmt 0.000
[91]
    A  entered values: A=2001
    B  entered values: B=1286.248063  fmt 0.000
[92]
    A  entered values: A=2002
    B  entered values: B=1270.046286  fmt 0.000
[93]
    A  entered values: A=2003
    B  entered values: B=1251.228519  fmt 0.000
[94]
    A  entered values: A=2004
    B  entered values: B=1231.795699  fmt 0.000
[95]
    A  entered values: A=2005
    B  entered values: B=1213.358095  fmt 0.000
[96]
    A  entered values: A=2006
    B  entered values: B=1193.60916  fmt 0.000
[97]
    A  entered values: A=2007
    B  entered values: B=1170.064578  fmt 0.000
[98]
    A  entered values: A=2008
    B  entered values: B=1144.02648  fmt 0.000
[99]
    A  entered values: A=2009
    B  entered values: B=1116.968828  fmt 0.000
[100]
    A  entered values: A=2010
    B  entered values: B=1090.598136  fmt 0.000
[101]
    A  entered values: A=2011
    B  entered values: B=1063.883977  fmt 0.000
[102]
    A  entered values: A=2012
    B  entered values: B=1034.550144  fmt 0.000
[103]
    A  entered values: A=2013
    B  entered values: B=1002.81377  fmt 0.000
[104]
    A  entered values: A=2014
    B  entered values: B=968.9602602  fmt 0.000
[105]
    A  entered values: A=2015
    B  entered values: B=933.284652  fmt 0.000
[106]
    A  entered values: A=2016
    B  entered values: B=896.4325625  fmt 0.000
[107]
    A  entered values: A=2017
    B  entered values: B=858.9589094  fmt 0.000
[109] A="Trends (YLDs per 100,000 per year)"
[110] A="1991-2017 (NCAP)"
    B  =(B107-B81)/26   <- as written in B110  fmt 0.0000
        values: B=-19.21958804
[111] A="2013-2017 (NIPI)"
    B  =(B107-B103)/4   <- as written in B111  fmt 0.0000
        values: B=-35.96371509
[113] A="Extrapolating trends"
[115] A="1991-2017 (NCAP)"
[116]
    A  entered values: A=2018
    B  =B107+B110   <- as written in B116  fmt 0.000
        values: B=839.7393214
[117]
    A  entered values: A=2019
    B  =B116+B$110   <- as written in B117  fmt 0.000
        values: B=820.5197333
[118]
    A  entered values: A=2020
    B  =B117+B$110   <- as written in B118  fmt 0.000
        values: B=801.3001453
[119]
    A  entered values: A=2021
    B  =B118+B$110   <- as written in B119  fmt 0.000
        values: B=782.0805573
[120]
    A  entered values: A=2022
    B  =B119+B$110   <- as written in B120  fmt 0.000
        values: B=762.8609692
[121]
    A  entered values: A=2023
    B  =B120+B$110   <- as written in B121  fmt 0.000
        values: B=743.6413812
[122]
    A  entered values: A=2024
    B  =B121+B$110   <- as written in B122  fmt 0.000
        values: B=724.4217931
[123]
    A  entered values: A=2025
    B  =B122+B$110   <- as written in B123  fmt 0.000
        values: B=705.2022051
[124]
    A  entered values: A=2026
    B  =B123+B$110   <- as written in B124  fmt 0.000
        values: B=685.982617
[125] A="Average 2021-2026"
    B  =((0.5*B119)+B120+B121+B122+B123+(0.5*B124))/5   <- as written in B125  fmt 0.000
        values: B=734.0315871
[127] A="2013-2017 (NIPI)"
[128]
    A  entered values: A=2018
    B  =B107+B111   <- as written in B128  fmt 0.000
        values: B=822.9951943
[129]
    A  entered values: A=2019
    B  =B128+B$111   <- as written in B129  fmt 0.000
        values: B=787.0314792
[130]
    A  entered values: A=2020
    B  =B129+B$111   <- as written in B130  fmt 0.000
        values: B=751.0677642
[131] C="Avg. 2022-2025"
    A  entered values: A=2021
    B  =B130+B$111   <- as written in B131  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=715.1040491
    D  =average(B132:B135)   <- as written in D131  (pattern 2 of 2 in this row)  fmt 0.00
        values: D=625.1947613
[132]
    A,C  entered values: A=2022, C=2026
    B  =B131+B$111   <- as written in B132  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=679.140334
    D  =B136   <- as written in D132  (pattern 2 of 2 in this row)  fmt 0.00
        values: D=535.2854736
[133] C="Ratio"
    A  entered values: A=2023
    B  =B132+B$111   <- as written in B133  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=643.1766189
    D  =D132/D131   <- as written in D133  (pattern 2 of 2 in this row)  fmt 0.00
        values: D=0.8561899535
[134]
    A  entered values: A=2024
    B  =B133+B$111   <- as written in B134  fmt 0.000
        values: B=607.2129038
[135]
    A  entered values: A=2025
    B  =B134+B$111   <- as written in B135  fmt 0.000
        values: B=571.2491887
[136]
    A  entered values: A=2026
    B  =B135+B$111   <- as written in B136  fmt 0.000
        values: B=535.2854736
[137] A="Average 2021-2026"
    B  =((0.5*B131)+B132+B133+B134+B135+(0.5*B136))/5   <- as written in B137  fmt 0.000
        values: B=625.1947613
[139] A="More aggressive trend (for stress testing)"
[140] D="Assumed trend:"
    A  entered values: A=2018
    B  =B107+E140   <- as written in B140  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=806.2510673
    E  =B111-(B110-B111)   <- as written in E140  (pattern 2 of 2 in this row)  fmt 0.0000
        values: E=-52.70784213
    C  EMPTY (no value, no formula)
[141]
    A  entered values: A=2019
    B  =B140+E$140   <- as written in B141  fmt 0.000
        values: B=753.5432251
[142]
    A  entered values: A=2020
    B  =B141+E$140   <- as written in B142  fmt 0.000
        values: B=700.835383
[143]
    A  entered values: A=2021
    B  =B142+E$140   <- as written in B143  fmt 0.000
        values: B=648.1275409
[144]
    A  entered values: A=2022
    B  =B143+E$140   <- as written in B144  fmt 0.000
        values: B=595.4196987
[145]
    A  entered values: A=2023
    B  =B144+E$140   <- as written in B145  fmt 0.000
        values: B=542.7118566
[146]
    A  entered values: A=2024
    B  =B145+E$140   <- as written in B146  fmt 0.000
        values: B=490.0040145
[147]
    A  entered values: A=2025
    B  =B146+E$140   <- as written in B147  fmt 0.000
        values: B=437.2961723
[148]
    A  entered values: A=2026
    B  =B147+E$140   <- as written in B148  fmt 0.000
        values: B=384.5883302
[149] A="Average 2021-2026"
    B  =((0.5*B143)+B144+B145+B146+B147+(0.5*B148))/5   <- as written in B149  fmt 0.000
        values: B=516.3579355
[151] A="Adjusting for socio-economic status"
[152] A="Note: Data taken from this spreadsheet, shared with us by Fortify Health (DHS data for 2015/16): https://docs.google.com/spreadsheets/d/1-jPz86sXKj6a0vJSmXWZDL5Y1K31KkVZvs5YpPNP0M0/edit#gid=1306653785"
[154] A="By" | B="Characteristic" | C="Children with any anemia" [note] | D="Children with mild anemia" [note] | E="Children with moderate anemia" [note] | F="Children with severe anemia" [note] | G="Children 6-23 months that consumed foods rich in iron in the last 24 hours" [note] | H="Children given iron supplements in past 7 days" [note] | I="Women with any anemia" [note] | J="Women with mild anemia" [note] | K="Women with moderate anemia" [note] | L="Women with severe anemia" [note] | M="Men with any anemia" [note]
[155] B="Total"
    C:M  entered values: C=58.5, D=27.8, E=29.2, F=1.6, G=17.9, H=26.1, I=53.1, J=24.7, K=26, L=2.4, M=23.3
[156] B="Wealth quintile : Highest"
    C:M  entered values: C=51.8, D=26.5, E=24, F=1.4, G=17.8, H=30.2, I=48.2, J=23.7, K=22.8, L=1.7, M=17
[157] B="Wealth quintile : Fourth"
    C:M  entered values: C=54.4, D=26.2, E=26.8, F=1.4, G=21.1, H=30.1, I=51, J=24, K=24.7, L=2.4, M=19.5
[158] B="Wealth quintile : Middle"
    C:M  entered values: C=58.9, D=27.8, E=29.3, F=1.8, G=19.4, H=27.4, I=53.3, J=24.4, K=26.2, L=2.7, M=22.4
[159] B="Wealth quintile : Second"
    C:M  entered values: C=59.7, D=28.5, E=29.7, F=1.6, G=17.4, H=24.5, I=55.1, J=25.5, K=27, L=2.6, M=26.3
[160] B="Wealth quintile : Lowest"
    C:M  entered values: C=64, D=29.2, E=33.3, F=1.5, G=14.7, H=20.9, I=58.7, J=26.4, K=29.6, L=2.7, M=32
[161] B="Residence : Rural"
    C:M  entered values: C=59.5, D=28.2, E=29.8, F=1.5, G=16.4, H=24.9, I=54.2, J=25.1, K=26.7, L=2.5, M=25.3
[162] B="Residence : Urban"
    C:M  entered values: C=56, D=26.8, E=27.5, F=1.6, G=21.7, H=29.1, I=50.8, J=24, K=24.6, L=2.2, M=18.5
[164] B="Children" | C="Adults"
[165] A="Average anemia rate in top three quintiles"
    B  =AVERAGE(C156:C158)   <- as written in B165  (pattern 1 of 2 in this row)  fmt 0.0000
        values: B=55.03333333
    C  =(0.485*(AVERAGE(I156:I158)))+(0.515*(AVERAGE(M156:M158)))   <- as written in C165  (pattern 2 of 2 in this row)
        values: C=34.76533333
[166] A="Ratio of anemia rate in top three quintiles to whole population"
    B  =B165/C155   <- as written in B166  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.9407407407
    C  =C165/((0.485*I155)+(0.515*M155))   <- as written in C166  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.9208628012
[168] A="SES-adjusted dietary iron deficiency prevalence rate"
[170] B="0-4 years" | C="5-14 years" | D="15-49 years"
[171] A="1991-2017 (NCAP)"
[172] A="Average 2021-2026"
    B  =B50*B166   <- as written in B172  (pattern 1 of 2 in this row)  fmt 0.0000
        values: B=0.2704581177
    C:D  =C50*B166   <- as written in C172  (pattern 2 of 2 in this row)  fmt 0.0000
        values: C=0.235060865, D=0.2585373699
[173] A="2013-2017 (NIPI)"
[174] A="Average 2021-2026"
    B  =B62*B166   <- as written in B174  (pattern 1 of 2 in this row)  fmt 0.0000
        values: B=0.2161498351
    C:D  =C62*B166   <- as written in C174  (pattern 2 of 2 in this row)  fmt 0.0000
        values: C=0.2063608218, D=0.2517521748
[175] A="Anemia Mukt Bharat target"
[176] A="Average 2021-2026"
    B  =B74*B166   <- as written in B176  (pattern 1 of 2 in this row)  fmt 0.0000
        values: B=0.1150784388
    C:D  =C74*B166   <- as written in C176  (pattern 2 of 2 in this row)  fmt 0.0000
        values: C=0.2063608218, D=0.1707638086
[178] A="SES-adjusted dietary iron deficiency YLDs per 100,000"
[180] A="1991-2017 (NCAP)"
[181] A="Average 2021-2026"
    B  =B125*C166   <- as written in B181
        values: B=675.9423835
[182] A="2013-2017 (NIPI)"
[183] A="Average 2021-2026"
    B  =B137*C166   <- as written in B183
        values: B=575.7185992
[184] A="More aggressive trend (for stress testing)"
[185] A="Average 2021-2026"
    B  =B149*C166   <- as written in B185
        values: B=475.4948149
[187] A="Adjusting for state differences"
[189] B="Children with any anemia" [note] | C="Women with any anemia" [note] | D="Men with any anemia" [note] | E="Average adult" | F="Total population" | G="Projected number of mills" [note]
[190] A="Maharashtra"
    B:D,G  entered values: B=53.8, C=48, D=17.6, G=15
    E  =(0.485*C190)+(0.515*D190)   <- as written in E190  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=32.344
    F  =81554290+30820043   <- as written in F190  (pattern 2 of 2 in this row)
        values: F=112374333
[191] A="West Bengal"
    B:D,G  entered values: B=54.2, C=62.5, D=30.3, G=5
    E  =(0.485*C191)+(0.515*D191)   <- as written in E191  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=45.917
    F  =61538281+29737834   <- as written in F191  (pattern 2 of 2 in this row)
        values: F=91276115
[192] A="India"
    B:D  entered values: B=58.5, C=53.1, D=23.3
    E  =(0.485*C192)+(0.515*D192)   <- as written in E192  fmt 0.0
        values: E=37.753
[194] A="Weighted average anemia rate for Maharashtra and West Bengal" [note]
    B  =((G190*B190)+(G191*B191))/(G190+G191)   <- as written in B194  (pattern 1 of 2 in this row)
        values: B=53.9
    E  =((G190*E190)+(G191*E191))/(G190+G191)   <- as written in E194  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=35.73725
[195] A="Ratio of anemia in Fortify Health states compared to whole country"
    B,E  =B194/B192   <- as written in B195  fmt 0.00%
        values: B=0.9213675214, E=0.9466068922
[197] A="State and SES-adjusted dietary iron deficiency prevalence rate"
[199] B="0-4 years" | C="5-14 years" | D="15-49 years"
[200] A="1991-2017 (NCAP)"
[201] A="Average 2021-2026"
    B  =B172*B195   <- as written in B201  (pattern 1 of 3 in this row)  fmt 0.0000
        values: B=0.2491913255
    C  =C172*B195   <- as written in C201  (pattern 2 of 3 in this row)  fmt 0.0000
        values: C=0.2165774466
    D  =D172*E195   <- as written in D201  (pattern 3 of 3 in this row)  fmt 0.0000
        values: D=0.2447332562
[202] A="2013-2017 (NIPI)"
[203] A="Average 2021-2026"
    B  =B174*B195   <- as written in B203  (pattern 1 of 3 in this row)  fmt 0.0000
        values: B=0.1991534378
    C  =C174*B195   <- as written in C203  (pattern 2 of 3 in this row)  fmt 0.0000
        values: C=0.1901341589
    D  =D174*E195   <- as written in D203  (pattern 3 of 3 in this row)  fmt 0.0000
        values: D=0.2383103438
[204] A="Anemia Mukt Bharat target"
[205] A="Average 2021-2026"
    B  =B176*B195   <- as written in B205  (pattern 1 of 3 in this row)  fmt 0.0000
        values: B=0.106029536
    C  =C176*B195   <- as written in C205  (pattern 2 of 3 in this row)  fmt 0.0000
        values: C=0.1901341589
    D  =D176*E195   <- as written in D205  (pattern 3 of 3 in this row)  fmt 0.0000
        values: D=0.1616461982
[207] A="SES-adjusted dietary iron deficiency YLDs per 100,000"
[209] A="1991-2017 (NCAP)"
[210] A="Average 2021-2026"
    B  =B181*E195   <- as written in B210
        values: B=639.8517189
[211] A="2013-2017 (NIPI)"
[212] A="Average 2021-2026"
    B  =B183*E195   <- as written in B212
        values: B=544.979194
[213] A="More aggressive trend (for stress testing)"
[214] A="Average 2021-2026"
    B  =B185*E195   <- as written in B214
        values: B=450.106669
```
