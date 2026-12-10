# Nigeria

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Nigeria (PMI states)" [note] | P="Nigeria (Global Fund states)" [note]
[2] D="Overall" [note] | E="Benue" | F="Nasarawa" | G="Plateau" | H="Bauchi" | I="Kebbi" | J="Sokoto" | K="Zamfara" | L="Ebonyi" | M="Akwa Ibom" | N="Cross River" | O="Oyo" | P="Overall" [note] | Q="Kwara" | R="Niger" | S="Adamawa" | T="Gombe" | U="Taraba" | V="Yobe" | W="Jigawa" | X="Kaduna" | Y="Kano" | Z="Katsina" | AA="Delta" | AB="Ogun" | AC="Osun"
[3] A="GBD 2019 - Calculation for baseline all-cause mortality in 1-59 month olds"
[5] C="Annual post-neonatal (1-11 month) all-cause mortality rate in Nigeria states (per 100,000 child-years, GBD 2019)"
    D  =SUMPRODUCT(E5:O5,E9:O9)/SUM(E9:O9)   <- as written in D5  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=3401.153244
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="All causes", 'GBD estimates'!$BI$4:$BI$1503=2019, 'GBD estimates'!$BH$4:$BH$1503="Rate (per 100,000)",'GBD estimates'!$BE$4:$BE$1503="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in E5; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=2581.899327, F=2591.210886, G=1875.502175, H=4674.498708, I=4315.690531, J=5049.393638, K=5415.356815, L=2640.906109, M=1766.805205, N=1492.421948, O=1088.721031, Q=1063.657108, R=2940.713053, S=3589.140211, T=4195.511527, U=3907.409044, V=3679.11438, W=5178.54259, X=2992.978224, Y=4576.938952, Z=4375.101419, AA=2265.774042, AB=1843.928359, AC=1193.558666
    P  =SUMPRODUCT(Q5:AC5,Q9:AC9)/SUM(Q9:AC9)   <- as written in P5  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=3604.206965
[6] C="Annual 12-59 month all-cause mortality rate in Nigeria states (per 100,000 child-years, GBD 2019)"
    D  =SUMPRODUCT(E6:O6,E10:O10)/SUM(E10:O10)   <- as written in D6  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=1243.095928
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="All causes", 'GBD estimates'!$BI$4:$BI$1503=2019, 'GBD estimates'!$BH$4:$BH$1503="Rate (per 100,000)",'GBD estimates'!$BE$4:$BE$1503="1 to 4")   <- Google-only formula recovered from the export wrapper, as in E6; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=699.5663359, F=695.8741469, G=424.8111924, H=1950.9585, I=1782.420573, J=2231.952426, K=2578.941561, L=729.9141162, M=440.9751673, N=380.3002406, O=279.2374091, Q=270.6152931, R=936.6145927, S=1178.022739, T=1568.795067, U=1270.717928, V=1357.859269, W=2289.155415, X=918.4118581, Y=1794.366894, Z=1802.46089, AA=586.4343256, AB=446.5863524, AC=274.4339672
    P  =SUMPRODUCT(Q6:AC6,Q10:AC10)/SUM(Q10:AC10)   <- as written in P6  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=1295.924377
[7] C="Number of annual post-neonatal (1-11 month) all-cause mortalities in Nigeria states, GBD 2019"
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="All causes", 'GBD estimates'!$BI$4:$BI$1503=2019, 'GBD estimates'!$BH$4:$BH$1503="Number",'GBD estimates'!$BE$4:$BE$1503="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in E7; the stored result is all the export keeps  fmt #,##0
        values: E=7596.611931, F=3747.540591, G=5201.646916, H=13484.15271, I=8318.996559, J=14193.58061, K=9419.432858, L=2185.101705, M=899.2507422, N=883.7643872, O=1491.65786, Q=742.9089615, R=12501.05371, S=3814.759117, T=5520.284909, U=9773.849826, V=6393.269666, W=11272.14572, X=8850.340604, Y=32247.01143, Z=17537.78551, AA=2133.298156, AB=5457.207151, AC=1063.922078
    P  EMPTY (no value, no formula)
[8] C="Number of annual 12-59 month all-cause mortalities in Nigeria states, GBD 2019"
    E:O,Q  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="All causes", 'GBD estimates'!$BI$4:$BI$1503=2019, 'GBD estimates'!$BH$4:$BH$1503="Number",'GBD estimates'!$BE$4:$BE$1503="1 to 4")   <- Google-only formula recovered from the export wrapper, as in E8; the stored result is all the export keeps  fmt #,##0
        values: E=8379.650452, F=4167.955322, G=5149.252485, H=21306.05885, I=13151.24104, J=23580.68844, K=16893.73646, L=2538.595743, M=1004.495607, N=962.0997683, O=1566.210515, Q=801.1904567
    R:AC  entered values: R=15103.80098, S=5307.623555, T=8011.005853, U=12562.90195, V=9194.76403, W=19439.7437, X=11175.83021, Y=47671.36255, Z=27303.80182, AA=2383.171625, AB=5308.033949, AC=1069.376466  fmt #,##0
    P  EMPTY (no value, no formula)
[9] C="Estimated population of post-neonatal (1-11 month) children" [note]
    D  =SUM(E9:O9)   <- as written in D9  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=1982319.879
    E:O,Q:AC  =E7/E5*100000   <- as written in E9  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=294225.7218, F=144625.0713, G=277346.888, H=288462.0053, I=192761.6565, J=281094.7537, K=173939.2838, L=82740.60549, M=50896.99417, N=59216.79109, O=137010.108, Q=69844.77948, R=425102.8062, S=106286.1547, T=131575.9681, U=250136.3363, V=173771.9735, W=217670.233, X=295703.4747, Y=704554.1085, Z=400854.3764, AA=94153.17311, AB=295955.4868, AC=89138.64968
    P  =SUM(Q9:AC9)   <- as written in P9  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=3254747.52
[10] C="Estimated population of 12-59 month-old children" [note]
    D  =SUM(E10:O10)   <- as written in D10  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=7939852.623
    E:O,Q:AC  =E8/E6*100000   <- as written in E10  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=1197835.005, F=598952.4601, G=1212127.311, H=1092081.602, I=737830.411, J=1056504.976, K=655064.7256, L=347793.7591, M=227789.6085, N=252984.265, O=560888.4999, Q=296062.5202, R=1612595.095, S=450553.5741, T=510647.0579, U=988645.9985, V=677151.4722, W=849210.3059, X=1216864.755, Y=2656723.255, Z=1514806.894, AA=406383.3784, AB=1188579.526, AC=389666.2198
    P  =SUM(Q10:AC10)   <- as written in P10  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=12757890.05
[11] C="Estimated population of 1-59 month-old children"
    E:O,Q:AC  =sum(E9:E10)   <- as written in E11  fmt #,##0
        values: E=1492060.726, F=743577.5314, G=1489474.199, H=1380543.608, I=930592.0676, J=1337599.73, K=829004.0094, L=430534.3646, M=278686.6026, N=312201.056, O=697898.6078, Q=365907.2996, R=2037697.901, S=556839.7288, T=642223.026, U=1238782.335, V=850923.4457, W=1066880.539, X=1512568.23, Y=3361277.363, Z=1915661.27, AA=500536.5515, AB=1484535.012, AC=478804.8695
    P  EMPTY (no value, no formula)
[12] C="Total number of deaths among children aged 1-59 months per year" [note]
    E:O,Q:AC  =(E5*E9+E6*E10)/100000   <- as written in E12  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=15976.26238, F=7915.495913, G=10350.8994, H=34790.21156, I=21470.2376, J=37774.26905, K=26313.16932, L=4723.697448, M=1903.746349, N=1845.864156, O=3057.868375, Q=1544.099418, R=27604.85469, S=9122.382672, T=13531.29076, U=22336.75177, V=15588.0337, W=30711.88942, X=20026.17082, Y=79918.37398, Z=44841.58733, AA=4516.469781, AB=10765.2411, AC=2133.298544
    P  =SUM(Q12:AC12)   <- as written in P12  (pattern 2 of 2 in this row)  fmt #,##0
        values: P=282640.444
[13] C="Annual 1-59 month all-cause mortality rate in Nigeria states (per 1,000 child-years, GBD 2019)"
    D  =SUMPRODUCT(E13:O13,E11:O11)/SUM(E11:O11)   <- as written in D13  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: D=16.74247465
    E:O,Q:AC  =E12/(sum(E9:E10)/1000)   <- as written in E13  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: E=10.70751485, F=10.64515209, G=6.949364685, H=25.20037134, I=23.07158888, J=28.24033843, K=31.74070212, L=10.97170827, M=6.831136952, N=5.912421242, O=4.381536717, Q=4.219919689, R=13.54707912, S=16.38242065, T=21.06945752, U=18.03121593, V=18.31896133, W=28.78662447, X=13.23984625, Y=23.77619141, Z=23.4078895, AA=9.023256677, AB=7.251591246, AC=4.45546543
    P  =SUMPRODUCT(Q13:AC13,Q11:AC11)/SUM(Q11:AC11)   <- as written in P13  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: P=17.65108607
[15] A="GBD 2019 - Calculation for baseline malaria mortality in 1-59 month olds"
[17] C="Annual post-neonatal (1-11 month) malaria mortality rate in Nigeria states (per 100,000 child-years, GBD 2019)"
    D  =SUMPRODUCT(E17:O17,E21:O21)/SUM(E21:O21)   <- as written in D17  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=339.2551999
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="Malaria", 'GBD estimates'!$BI$4:$BI$1503=2019, 'GBD estimates'!$BH$4:$BH$1503="Rate (per 100,000)",'GBD estimates'!$BE$4:$BE$1503="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=431.5370264, F=403.95225, G=332.2657908, H=178.2254974, I=260.0849368, J=258.5908273, K=196.8720787, L=637.9977671, M=756.7382713, N=496.2211386, O=480.2702465, Q=440.9287487, R=259.8403514, S=530.9366899, T=316.2211761, U=357.8774138, V=155.4772349, W=134.8475204, X=368.8701782, Y=160.769799, Z=144.2517776, AA=486.8313629, AB=510.5515646, AC=527.6381703
    P  =SUMPRODUCT(Q17:AC17,Q21:AC21)/SUM(Q21:AC21)   <- as written in P17  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=279.3836258
[18] C="Annual 12-59 month malaria mortality rate in Nigeria states (per 100,000 child-years, GBD 2019)"
    D  =SUMPRODUCT(E18:O18,E22:O22)/SUM(E22:O22)   <- as written in D18  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=278.51835
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="Malaria", 'GBD estimates'!$BI$4:$BI$1503=2019, 'GBD estimates'!$BH$4:$BH$1503="Rate (per 100,000)",'GBD estimates'!$BE$4:$BE$1503="1 to 4")   <- Google-only formula recovered from the export wrapper, as in E18; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=264.144822, F=263.1426353, G=173.2316735, H=274.8788053, I=346.2760523, J=386.5613847, K=343.9422322, L=364.3838293, M=253.1452929, N=194.7850572, O=186.0273202, Q=175.1229211, R=267.4180913, S=433.7558736, T=376.040388, U=362.169901, V=211.611952, W=248.7229424, X=310.3352409, Y=243.811623, Z=231.6260253, AA=258.8528534, AB=240.2728447, AC=183.9880219
    P  =SUMPRODUCT(Q18:AC18,Q22:AC22)/SUM(Q22:AC22)   <- as written in P18  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=268.2123279
[19] C="Number of annual post-neonatal (1-11 month) malaria mortalities in Nigeria states, GBD 2019"
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="Malaria", 'GBD estimates'!$BI$4:$BI$1503=2019, 'GBD estimates'!$BH$4:$BH$1503="Number",'GBD estimates'!$BE$4:$BE$1503="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in E19; the stored result is all the export keeps  fmt #,##0
        values: E=1269.692931, F=584.2162297, G=921.5288306, H=514.1128436, I=501.3440327, J=726.8852489, K=342.4378837, L=527.8832156, M=385.1570338, N=293.8462351, O=658.0187831, Q=307.9657121, R=1104.588626, S=564.3121916, T=416.0710738, U=895.1814513, V=270.1758594, W=293.5229117, X=1090.761934, Y=1132.710224, Z=578.2395635, AA=458.3671758, AB=1511.005368, AC=470.3295402
    P  EMPTY (no value, no formula)
[20] C="Number of annual 12-59 month malaria mortalities in Nigeria states, GBD 2019"
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="Malaria", 'GBD estimates'!$BI$4:$BI$1503=2019, 'GBD estimates'!$BH$4:$BH$1503="Number",'GBD estimates'!$BE$4:$BE$1503="1 to 4")   <- Google-only formula recovered from the export wrapper, as in E20; the stored result is all the export keeps  fmt #,##0
        values: E=3164.019141, F=1576.099287, G=2099.788427, H=3001.900861, I=2554.93002, J=4084.040264, K=2253.04424, L=1267.304218, M=576.6386716, N=492.7755452, O=1043.405846, Q=518.4733336, R=4312.371024, S=1954.302592, T=1920.239177, U=3580.578235, V=1432.933448, W=2112.18086, X=3776.36017, Y=6477.400087, Z=3508.686999, AA=1051.934971, AB=2855.833838, AC=716.9391697
    P  EMPTY (no value, no formula)
[21] C="Estimated population of post-neonatal (1-11 month) children" [note]
    E:O,Q:AC  =E19/E17*100000   <- as written in E21  fmt #,##0
        values: E=294225.7219, F=144625.0713, G=277346.888, H=288462.0052, I=192761.6566, J=281094.7536, K=173939.2838, L=82740.6055, M=50896.99417, N=59216.79111, O=137010.1079, Q=69844.77946, R=425102.8064, S=106286.1547, T=131575.9681, U=250136.3363, V=173771.9735, W=217670.2329, X=295703.4747, Y=704554.1084, Z=400854.3764, AA=94153.1731, AB=295955.4867, AC=89138.64968
    P  EMPTY (no value, no formula)
[22] C="Estimated population of 12-59 month-old children" [note]
    E:O,Q:AC  =E20/E18*100000   <- as written in E22  fmt #,##0
        values: E=1197835.005, F=598952.4598, G=1212127.312, H=1092081.602, I=737830.411, J=1056504.976, K=655064.7257, L=347793.7592, M=227789.6085, N=252984.265, O=560888.5001, Q=296062.5202, R=1612595.095, S=450553.5742, T=510647.0577, U=988645.9988, V=677151.472, W=849210.3059, X=1216864.755, Y=2656723.255, Z=1514806.894, AA=406383.3785, AB=1188579.526, AC=389666.2197
    P  EMPTY (no value, no formula)
[23] C="Estimated population of 1-59 month-old children"
    E:O,Q:AC  =sum(E21:E22)   <- as written in E23  fmt #,##0
        values: E=1492060.727, F=743577.5312, G=1489474.2, H=1380543.607, I=930592.0676, J=1337599.729, K=829004.0095, L=430534.3647, M=278686.6027, N=312201.0561, O=697898.608, Q=365907.2996, R=2037697.902, S=556839.7289, T=642223.0258, U=1238782.335, V=850923.4455, W=1066880.539, X=1512568.23, Y=3361277.364, Z=1915661.27, AA=500536.5516, AB=1484535.012, AC=478804.8694
    P  EMPTY (no value, no formula)
[24] C="Total number of deaths among children aged 1-59 months per year" [note]
    E:O,Q:AC  =(E17*E21+E18*E22)/100000   <- as written in E24  fmt #,##0
        values: E=4433.712072, F=2160.315517, G=3021.317258, H=3516.013705, I=3056.274053, J=4810.925513, K=2595.482124, L=1795.187434, M=961.7957054, N=786.6217803, O=1701.424629, Q=826.4390457, R=5416.95965, S=2518.614784, T=2336.310251, U=4475.759686, V=1703.109307, W=2405.703772, X=4867.122104, Y=7610.110311, Z=4086.926563, AA=1510.302147, AB=4366.839206, AC=1187.26871
    P  EMPTY (no value, no formula)
[25] C="Annual 1-59 month malaria mortality rate in Nigeria states (per 1,000 child-years, GBD 2019)"
    D  =SUMPRODUCT(E25:O25,E23:O23)/SUM(E23:O23)   <- as written in D25  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: D=2.906527757
    E:O,Q:AC  =E24/(sum(E21:E22)/1000)   <- as written in E25  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: E=2.971535939, F=2.905299617, G=2.028445513, H=2.546832774, I=3.284225343, J=3.596685471, K=3.130843873, L=4.169672808, M=3.451173096, N=2.519599998, O=2.437925237, Q=2.258602238, R=2.658372296, S=4.523051522, T=3.63784878, U=3.613031571, V=2.001483584, W=2.254895168, X=3.217786813, Y=2.264053063, Z=2.133428611, AA=3.017366348, AB=2.94155353, AC=2.47965045
    P  =SUMPRODUCT(Q25:AC25,Q23:AC23)/SUM(Q23:AC23)   <- as written in P25  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: P=2.70483019
[27] A="GBD 2004 - Calculation for baseline all-cause mortality in 1-59 month olds"
[29] C="Annual post-neonatal (1-11 month) all-cause mortality rate in Nigeria states (per 100,000 child-years, GBD 2019 data for 2004)"
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="All causes", 'GBD estimates'!$BI$4:$BI$1503=2004, 'GBD estimates'!$BH$4:$BH$1503="Rate (per 100,000)",'GBD estimates'!$BE$4:$BE$1503="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in E29; the stored result is all the export keeps  fmt #,##0
        values: E=4366.369298, F=4411.206916, G=4169.041654, H=7479.496663, I=5888.262848, J=7285.123697, K=7674.653647, L=5802.687764, M=3477.613285, N=3541.262491, O=2380.864859, Q=2174.543652, R=4162.2712, S=6454.568149, T=6509.973388, U=5994.293081, V=5740.032707, W=7830.977494, X=4606.518398, Y=7149.65181, Z=6680.20574, AA=4164.177839, AB=3861.522893, AC=2292.174352
    P  EMPTY (no value, no formula)
[30] C="Annual 12-59 month all-cause mortality rate in Nigeria states (per 100,000 child-years, GBD 2019 data for 2004)"
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="All causes", 'GBD estimates'!$BI$4:$BI$1503=2004, 'GBD estimates'!$BH$4:$BH$1503="Rate (per 100,000)",'GBD estimates'!$BE$4:$BE$1503="1 to 4")   <- Google-only formula recovered from the export wrapper, as in E30; the stored result is all the export keeps  fmt #,##0
        values: E=1714.85474, F=1710.726479, G=1535.896544, H=4652.270184, I=3115.565617, J=4450.293642, K=4996.764734, L=2713.761943, M=1185.577976, N=1253.040506, O=740.8091826, Q=644.9182173, R=1718.956806, S=3414.58606, T=3519.120319, U=2879.595901, V=3048.561707, W=5117.669569, X=1983.275799, Y=4153.30901, Z=3882.364999, AA=1565.681473, AB=1432.634523, AC=665.6174743
    P  EMPTY (no value, no formula)
[31] C="Number of annual post-neonatal (1-11 month) all-cause mortalities in Nigeria states, GBD 2019 data for 2004"
    D  =SUM(E31:O31)   <- as written in D31  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=83991.08078
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="All causes", 'GBD estimates'!$BI$4:$BI$1503=2004, 'GBD estimates'!$BH$4:$BH$1503="Number",'GBD estimates'!$BE$4:$BE$1503="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in E31; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=7546.908049, F=2984.101311, G=4572.683233, H=17403.56338, I=9135.53734, J=12617.84842, K=13094.05394, L=4670.531973, M=4068.470698, N=3465.996744, O=4431.385688, Q=1750.464017, R=7253.380574, S=8804.474276, T=7063.336398, U=5587.171705, V=6516.98137, W=16940.88135, X=11873.76049, Y=30639.62347, Z=19034.33714, AA=5434.503781, AB=4985.531005, AC=2177.785292
    P  =SUM(Q31:AC31)   <- as written in P31  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=128062.2309
[32] C="Number of annual 12-59 month all-cause mortalities in Nigeria states, GBD 2019 data for 2004"
    D  =SUM(E32:O32)   <- as written in D32  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=153636.7499
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="All causes", 'GBD estimates'!$BI$4:$BI$1503=2004, 'GBD estimates'!$BH$4:$BH$1503="Number",'GBD estimates'!$BE$4:$BE$1503="1 to 4")   <- Google-only formula recovered from the export wrapper, as in E32; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=10955.31365, F=4340.005128, G=6312.015573, H=36587.52873, I=17170.17171, J=26618.02984, K=28879.48184, L=7829.409813, M=5350.836963, N=4490.452332, O=5103.50428, Q=2066.538311, R=10821.05689, S=16344.22353, T=13351.20187, U=9534.834575, V=11812.75512, W=37455.85283, X=18669.01251, Y=62008.62308, Z=38311.25718, AA=7557.967131, AB=6602.512518, AC=2543.932346
    P  =SUM(Q32:AC32)   <- as written in P32  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=237079.7679
[33] C="Estimated population of post-neonatal (1-11 month) children" [note]
    D  =SUM(E33:O33)   <- as written in D33  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=1563297.2
    E:O,Q:AC  =E31/E29*100000   <- as written in E33  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=172841.7258, F=67648.18264, G=109681.8793, H=232683.6171, I=155148.2598, J=173200.1946, K=170614.2654, L=80489.11406, M=116990.3139, N=97874.60695, O=186125.0407, Q=80497.99393, R=174264.968, S=136406.8683, T=108500.2346, U=93208.18368, V=113535.6139, W=216331.6312, X=257759.9711, Y=428547.0717, Z=284936.3909, AA=130506.0444, AB=129107.8971, AC=95009.58294
    P  =SUM(Q33:AC33)   <- as written in P33  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=2248612.452
[34] C="Estimated population of 12-59 month-old children" [note]
    D  =SUM(E34:O34)   <- as written in D34  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=5604252.656
    E:O,Q:AC  =E32/E30*100000   <- as written in E34  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=638847.9091, F=253693.6899, G=410966.1942, H=786444.6234, I=551109.2951, J=598118.5059, K=577963.61, L=288507.6133, M=451327.2911, N=358364.499, O=688909.425, Q=320434.166, R=629513.0193, S=478659.0012, T=379390.3209, U=331117.1047, V=387486.174, W=731892.7556, X=941322.0551, Y=1492993.248, Z=986802.0444, AA=482726.9953, AB=460865.0994, AC=382191.3403
    P  =SUM(Q34:AC34)   <- as written in P34  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=8005393.324
[35] C="Estimated population of 1-59 month-old children"
    E:O,Q:AC  =sum(E33:E34)   <- as written in E35  fmt #,##0
        values: E=811689.6349, F=321341.8725, G=520648.0734, H=1019128.241, I=706257.5549, J=771318.7005, K=748577.8754, L=368996.7274, M=568317.605, N=456239.106, O=875034.4657, Q=400932.1599, R=803777.9873, S=615065.8695, T=487890.5555, U=424325.2884, V=501021.7879, W=948224.3868, X=1199082.026, Y=1921540.32, Z=1271738.435, AA=613233.0398, AB=589972.9965, AC=477200.9232
    P  EMPTY (no value, no formula)
[36] C="Total number of deaths among children aged 1-59 months per year" [note]
    E:O,Q:AC  =(E29*E33+E30*E34)/100000   <- as written in E36  fmt #,##0
        values: E=18502.2217, F=7324.106439, G=10884.69881, H=53991.09211, I=26305.70905, J=39235.87826, K=41973.53578, L=12499.94179, M=9419.307661, N=7956.449076, O=9534.889968, Q=3817.002328, R=18074.43746, S=25148.69781, T=20414.53827, U=15122.00628, V=18329.73649, W=54396.73418, X=30542.773, Y=92648.24655, Z=57345.59432, AA=12992.47091, AB=11588.04352, AC=4721.717638
    P  EMPTY (no value, no formula)
[37] C="Annual 1-59 month all-cause mortality rate in Nigeria states (per 1,000 child-years, GBD 2019 data for 2004)"
    D  =SUMPRODUCT(E37:O37,E35:O35)/SUM(E35:O35)   <- as written in D37  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: D=33.15328605
    E:O,Q:AC  =E36/(sum(E33:E34)/1000)   <- as written in E37  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: E=22.79469997, F=22.79225668, G=20.90605797, H=52.97772151, I=37.24662323, J=50.86856864, K=56.07103437, L=33.87548143, M=16.57402054, N=17.4392089, O=10.8965879, Q=9.520319669, R=22.48685302, S=40.88781227, T=41.8424543, U=35.63776823, V=36.58470936, W=57.36694282, X=25.4717962, Y=48.21561411, Z=45.09228685, AA=21.186841, AB=19.64165071, AC=9.894611281
    P  =SUMPRODUCT(Q37:AC37,Q35:AC35)/SUM(Q35:AC35)   <- as written in P37  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: P=35.6096931
[39] A="Additional calculations"
[40] C="Number of malaria deaths per year (GBD 2019)"
    D  =SUM(E40:O40)   <- as written in D40  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=55752.71304
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="Malaria", 'GBD estimates'!$BI$4:$BI$1503=2019, 'GBD estimates'!$BH$4:$BH$1503="Number",'GBD estimates'!$BE$4:$BE$1503="All ages")   <- Google-only formula recovered from the export wrapper, as in E40; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=9189.182257, F=4449.598839, G=6892.924992, H=4545.106485, I=4606.794083, J=6247.24128, K=3363.471258, L=3798.394522, M=3262.495845, N=2370.99764, O=7026.505839, Q=3139.863047, R=9093.939168, S=4208.302666, T=3450.201066, U=7176.505989, V=2404.603151, W=3109.209833, X=8362.186213, Y=10157.75875, Z=5451.246257, AA=3269.061845, AB=12558.68718, AC=5266.0429
    P  entered values: P=77647.60806  fmt #,##0
[41] C="Number of under-5 malaria deaths per year (GBD 2019)"
    D  =SUM(E41:O41)   <- as written in D41  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=30014.75795
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="Malaria", 'GBD estimates'!$BI$4:$BI$1503=2019, 'GBD estimates'!$BH$4:$BH$1503="Number",'GBD estimates'!$BE$4:$BE$1503="Under 5")   <- Google-only formula recovered from the export wrapper, as in E41; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=4651.095892, F=2258.288279, G=3181.704964, H=3593.574945, I=3140.509316, J=4918.708785, K=2641.848117, L=1889.269696, M=1042.767799, N=839.9114745, O=1857.078678, Q=892.9062081, R=5603.354499, S=2613.71804, T=2410.020534, U=4628.524144, V=1746.789189, W=2451.814706, X=5051.798193, Y=7803.79544, Z=4177.60125, AA=1589.706519, AB=4655.832095, AC=1293.500733
    P  entered values: P=44919.36155  fmt #,##0
[42] C="Annual under 5 malaria mortality rate in Nigeria states (per 100,000 child-years, GBD 2019)"
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="Malaria", 'GBD estimates'!$BI$4:$BI$1503=2019, 'GBD estimates'!$BH$4:$BH$1503="Rate (per 100,000)",'GBD estimates'!$BE$4:$BE$1503="Under 5")   <- Google-only formula recovered from the export wrapper, as in E42; the stored result is all the export keeps  fmt #,##0
        values: E=306.5195946, F=298.6653229, G=210.2157784, H=255.6551987, I=331.5302296, J=361.0521294, K=312.9621352, L=431.7717421, M=368.6487063, N=264.8903243, O=261.8332491, Q=240.2071922, R=270.0680567, S=461.8810671, T=368.7207888, U=367.0954947, V=201.7036478, W=225.7980144, X=328.4848914, Y=227.9717319, Z=214.1703285, AA=312.6760685, AB=308.3006094, AC=266.0069103
    P  EMPTY (no value, no formula)
[43] C="Estimated population of children under 5"
    E:O,Q:AC  =E41/E42*1000   <- as written in E43  fmt #,##0
        values: E=15173.89418, F=7561.267097, G=15135.42413, H=14056.33433, I=9472.769104, J=13623.26485, K=8441.430511, L=4375.621449, M=2828.621886, N=3170.789559, O=7092.60067, Q=3717.233443, R=20747.93505, S=5658.855117, T=6536.16668, U=12608.50163, V=8660.176492, W=10858.44228, X=15379.08843, Y=34231.41709, Z=19505.97582, AA=5084.196327, AB=15101.59874, AC=4862.658386
    P  EMPTY (no value, no formula)
[44] C="Number of malaria deaths per year for children aged 5-14 (GBD 2019)"
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="Malaria", 'GBD estimates'!$BI$4:$BI$1503=2019, 'GBD estimates'!$BH$4:$BH$1503="Number",'GBD estimates'!$BE$4:$BE$1503="5 to 14")   <- Google-only formula recovered from the export wrapper, as in E44; the stored result is all the export keeps  fmt #,##0
        values: E=469.5856083, F=264.5965205, G=409.1218045, H=142.6105227, I=166.297116, J=202.4196241, K=106.7577576, L=206.8687524, M=185.730813, N=106.7739726, O=301.5612882, Q=148.0547372, R=388.3672478, S=216.03164, T=139.8044894, U=377.742836, V=82.7839998, W=98.30039532, X=443.8287923, Y=399.2803265, Z=176.3458247, AA=187.6798172, AB=697.6582595, AC=265.8608985
    P  EMPTY (no value, no formula)
[45] C="Annual 5-14 year-old malaria mortality rate in Nigeria states (per 100,000 child-years, GBD 2019)"
    E:O,Q:AC  =FILTER('GBD estimates'!$BJ$4:$BJ$1503,'GBD estimates'!$BF$4:$BF$1503=E$2,'GBD estimates'!$BC$4:$BC$1503="Malaria", 'GBD estimates'!$BI$4:$BI$1503=2019, 'GBD estimates'!$BH$4:$BH$1503="Rate (per 100,000)",'GBD estimates'!$BE$4:$BE$1503="5 to 14")   <- Google-only formula recovered from the export wrapper, as in E45; the stored result is all the export keeps  fmt #,##0
        values: E=18.42199613, F=18.9030941, G=12.46676686, H=6.624257414, I=11.47171161, J=9.629272035, K=8.172907258, L=23.90626362, M=29.59180368, N=17.36705399, O=22.82195912, Q=22.26665928, R=12.84029938, S=19.10047346, T=13.30998419, U=17.85042643, V=5.73822775, W=5.185786421, X=15.94690612, Y=7.63669121, Z=5.987289039, AA=17.45225974, AB=25.15740377, AC=25.17480684
    P  EMPTY (no value, no formula)
[46] C="Estimated population of children aged 5-14"
    E:O,Q:AC  =E44/E45*100000   <- as written in E46  fmt #,##0
        values: E=2549048.458, F=1399752.438, G=3281699.33, H=2152852.973, I=1449627.76, J=2102128.005, K=1306239.68, L=865332.8504, M=627642.7588, N=614807.6275, O=1321364.597, Q=664916.705, R=3024596.517, S=1131027.67, T=1050373.069, U=2116155.81, V=1442675.394, W=1895573.542, X=2783165.518, Y=5228446.66, Z=2945336.755, AA=1075389.778, AB=2773172.724, AC=1056059.338
    P  EMPTY (no value, no formula)
[47] C="Malaria prevalence among people under age 5 (rate per 100,000, GBD 2019)"
    D  =SUMPRODUCT(E47:O47,E43:O43)/SUM(E43:O43)   <- as written in D47  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=28164.56063
    E:O,Q:AC  =FILTER('GBD estimates'!$BU$4:$BU$803,'GBD estimates'!$BQ$4:$BQ$803=E$2, 'GBD estimates'!$BN$4:$BN$803="Malaria",'GBD estimates'!$BT$4:$BT$803=2019,'GBD estimates'!$BP$4:$BP$803="Under 5")   <- Google-only formula recovered from the export wrapper, as in E47; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=27788.41021, F=24386.37298, G=17987.66908, H=11185.5983, I=49377.43547, J=39365.50636, K=35705.03477, L=26651.72167, M=23340.39123, N=26533.80276, O=33129.55764, Q=29528.51068, R=30064.78518, S=30841.1171, T=21806.81108, U=33291.37764, V=13971.86183, W=12147.30204, X=19650.19336, Y=10166.14382, Z=13816.01031, AA=15581.52256, AB=20497.3869, AC=30302.74328
    P  =SUMPRODUCT(Q47:AC47,Q43:AC43)/SUM(Q43:AC43)   <- as written in P47  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=19509.22459
[48] C="Malaria prevalence among people age 5 to 14 (rate per 100,000, GBD 2019)"
    D  =SUMPRODUCT(E48:O48,E46:O46)/SUM(E46:O46)   <- as written in D48  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=29545.78023
    E:O,Q:AC  =FILTER('GBD estimates'!$BU$4:$BU$803,'GBD estimates'!$BQ$4:$BQ$803=E$2, 'GBD estimates'!$BN$4:$BN$803="Malaria",'GBD estimates'!$BT$4:$BT$803=2019,'GBD estimates'!$BP$4:$BP$803="5 to 14")   <- Google-only formula recovered from the export wrapper, as in E48; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=29771.23972, F=26082.99184, G=19158.21729, H=12085.20744, I=53142.9416, J=42421.99628, K=38487.24007, L=28442.85412, M=24750.96207, N=28303.65162, O=35391.63138, Q=31535.36797, R=32376.15044, S=32931.30672, T=23471.83906, U=35723.36336, V=15018.35459, W=13089.84239, X=21048.46117, Y=10994.21011, Z=14926.61349, AA=16595.6765, AB=21931.9414, AC=32219.62788
    P  =SUMPRODUCT(Q48:AC48,Q46:AC46)/SUM(Q46:AC46)   <- as written in P48  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=21171.6306
[49] C="Annual all-cause mortality rate among people under age 5 (per 100,000)"
    D  =SUM(E49:O49)   <- as written in D49  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=25076.03114
    E:O,Q:AC  =FILTER('GBD estimates'!$CF$4:$CF$40,'GBD estimates'!$CB$4:$CB$40=E$2)   <- Google-only formula recovered from the export wrapper, as in E49; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=1771.778908, F=1763.388791, G=1274.367772, H=3581.529029, I=3302.283284, J=3952.769459, K=4339.468897, L=1814.277484, M=1223.997163, N=1124.20271, O=927.9676449, Q=890.4354289, R=2170.846264, S=2457.694788, T=3063.162263, U=2711.975471, V=2731.724901, W=3985.71256, X=2090.257456, Y=3437.177164, Z=3363.615297, AA=1546.205875, AB=1354.029628, AC=929.9922997
    P  =SUM(Q49:AC49)   <- as written in P49  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=30732.8294
```
