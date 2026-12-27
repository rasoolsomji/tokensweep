# Nigeria state-level mortality c

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="GBD 2019 - Calculation for baseline all-cause mortality in 1-59 month olds" | B="Nigeria (PMI states)" [note] | O="Nigeria (Global Fund states)" [note]
[2] B="Overall" [note] | C="Benue" | D="Nasarawa" | E="Plateau" | F="Bauchi" | G="Kebbi" | H="Sokoto" | I="Zamfara" | J="Ebonyi" | K="Akwa Ibom" | L="Cross River" | M="Oyo" | O="Overall" [note] | P="Kwara" | Q="Niger" | R="Adamawa" | S="Gombe" | T="Taraba" | U="Yobe" | V="Jigawa" | W="Kaduna" | X="Kano" | Y="Katsina" | Z="Delta" | AA="Ogun" | AB="Osun"
[3] A="Annual post-neonatal (1-11 month) all-cause mortality rate in Nigeria states (per 1,000 child-years, GBD 2019)"
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("All Causes"&"28 to 364 days (post neonatal)"&C$2&"Deaths"&"Rate (per 100,000)"&"2019",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))/100   <- as written in C3  fmt 0.0
        values: C=25.81899327, D=25.91210886, E=18.75502175, F=46.74498708, G=43.15690531, H=50.49393638, I=54.15356815, J=26.40906109, K=17.66805205, L=14.92421948, M=10.88721031, P=10.63657108, Q=29.40713053, R=35.89140211, S=41.95511527, T=39.07409044, U=36.7911438, V=51.7854259, W=29.92978224, X=45.76938952, Y=43.75101419, Z=22.65774042, AA=18.43928359, AB=11.93558666
    N:O  EMPTY (no value, no formula)
[4] A="Annual 12-59 month all-cause mortality rate in Nigeria states (per 1,000 child-years, GBD 2019)"
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("All Causes"&"1 to 4"&C$2&"Deaths"&"Rate (per 100,000)"&"2019",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))/100   <- as written in C4  fmt 0.0
        values: C=6.995663359, D=6.958741469, E=4.248111924, F=19.509585, G=17.82420573, H=22.31952426, I=25.78941561, J=7.299141162, K=4.409751673, L=3.803002406, M=2.792374091, P=2.706152931, Q=9.366145927, R=11.78022739, S=15.68795067, T=12.70717928, U=13.57859269, V=22.89155415, W=9.184118581, X=17.94366894, Y=18.0246089, Z=5.864343256, AA=4.465863524, AB=2.744339672
    N:O  EMPTY (no value, no formula)
[5] A="Number of annual post-neonatal (1-11 month) all-cause mortalities in Nigeria states, GBD 2019"
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("All Causes"&"28 to 364 days (post neonatal)"&C$2&"Deaths"&"Number"&"2019",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))   <- as written in C5  fmt #,##0
        values: C=7596.611931, D=3747.540591, E=5201.646916, F=13484.15271, G=8318.996559, H=14193.58061, I=9419.432858, J=2185.101705, K=899.2507422, L=883.7643872, M=1491.65786, P=742.9089615, Q=12501.05371, R=3814.759117, S=5520.284909, T=9773.849826, U=6393.269666, V=11272.14572, W=8850.340604, X=32247.01143, Y=17537.78551, Z=2133.298156, AA=5457.207151, AB=1063.922078
    N:O  EMPTY (no value, no formula)
[6] A="Number of annual 12-59 month all-cause mortalities in Nigeria states, GBD 2019"
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("All Causes"&"1 to 4"&C$2&"Deaths"&"Number"&"2019",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))   <- as written in C6  fmt #,##0
        values: C=8379.650452, D=4167.955322, E=5149.252485, F=21306.05885, G=13151.24104, H=23580.68844, I=16893.73646, J=2538.595743, K=1004.495607, L=962.0997683, M=1566.210515, P=801.1904567, Q=15103.80098, R=5307.623555, S=8011.005853, T=12562.90195, U=9194.76403, V=19439.7437, W=11175.83021, X=47671.36255, Y=27303.80182, Z=2383.171625, AA=5308.033949, AB=1069.376466
    N:O  EMPTY (no value, no formula)
[7] A="Estimated population of post-neonatal (1-11 month) children" [note]
    C:M,P:AB  =C5/C3*1000   <- as written in C7  fmt #,##0
        values: C=294225.7218, D=144625.0713, E=277346.888, F=288462.0052, G=192761.6566, H=281094.7537, I=173939.2838, J=82740.6055, K=50896.99417, L=59216.79111, M=137010.1079, P=69844.77947, Q=425102.8063, R=106286.1547, S=131575.9681, T=250136.3363, U=173771.9735, V=217670.2329, W=295703.4747, X=704554.1085, Y=400854.3764, Z=94153.17311, AA=295955.4868, AB=89138.64968
    N:O  EMPTY (no value, no formula)
[8] A="Estimated population of 12-59 month-old children" [note]
    C:M,P:AB  =C6/C4*1000   <- as written in C8  fmt #,##0
        values: C=1197835.004, D=598952.46, E=1212127.311, F=1092081.602, G=737830.411, H=1056504.976, I=655064.7256, J=347793.7591, K=227789.6085, L=252984.2649, M=560888.5, P=296062.5202, Q=1612595.095, R=450553.5742, S=510647.0578, T=988645.9988, U=677151.472, V=849210.3059, W=1216864.755, X=2656723.256, Y=1514806.894, Z=406383.3785, AA=1188579.526, AB=389666.2198
    N:O  EMPTY (no value, no formula)
[9] A="Estimated population of 1-59 month-old children"
    B  =SUM(C9:M9)   <- as written in B9  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=9922172.502
    C:M,P:AB  =sum(C7:C8)   <- as written in C9  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1492060.726, D=743577.5313, E=1489474.199, F=1380543.607, G=930592.0676, H=1337599.73, I=829004.0094, J=430534.3646, K=278686.6026, L=312201.056, M=697898.6079, P=365907.2997, Q=2037697.901, R=556839.7289, S=642223.0259, T=1238782.335, U=850923.4455, V=1066880.539, W=1512568.23, X=3361277.364, Y=1915661.27, Z=500536.5516, AA=1484535.012, AB=478804.8695
    O  =SUM(P9:AB9)   <- as written in O9  (pattern 3 of 3 in this row)  fmt #,##0
        values: O=16012637.57
    N  EMPTY (no value, no formula)
[10] A="Total number of deaths among children aged 1-59 months per year" [note]
    C:M,P:AB  =(C3*C7+C4*C8)/1000   <- as written in C10  fmt #,##0
        values: C=15976.26238, D=7915.495913, E=10350.8994, F=34790.21156, G=21470.2376, H=37774.26905, I=26313.16932, J=4723.697449, K=1903.746349, L=1845.864155, M=3057.868375, P=1544.099418, Q=27604.8547, R=9122.382671, S=13531.29076, T=22336.75177, U=15588.0337, V=30711.88942, W=20026.17082, X=79918.37398, Y=44841.58733, Z=4516.469781, AA=10765.2411, AB=2133.298544
    N:O  EMPTY (no value, no formula)
[11] A="Annual 1-59 month all-cause mortality rate in Nigeria states (per 1,000 child-years, GBD 2019)"
    B  =AVERAGE.WEIGHTED(C11:M11,C9:M9)   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=16.74247464
    C:M,P:AB  =C10/(sum(C7:C8)/1000)   <- as written in C11  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=10.70751485, D=10.64515209, E=6.949364685, F=25.20037134, G=23.07158888, H=28.24033843, I=31.74070212, J=10.97170827, K=6.831136952, L=5.912421242, M=4.381536716, P=4.219919689, Q=13.54707912, R=16.38242065, S=21.06945752, T=18.03121593, U=18.31896133, V=28.78662446, W=13.23984625, X=23.77619141, Y=23.4078895, Z=9.023256677, AA=7.251591246, AB=4.45546543
    O  =AVERAGE.WEIGHTED(P11:AB11,P9:AB9)   <- Google-only formula recovered from the export wrapper, as in O11; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: O=17.65108607
    N  EMPTY (no value, no formula)
[13] A="GBD 2019 - Calculation for baseline malaria mortality in 1-59 month olds"
[14] A="Annual post-neonatal (1-11 month) malaria mortality rate in Nigeria states (per 1,000 child-years, GBD 2019)"
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("Malaria"&"28 to 364 days (post neonatal)"&C$2&"Deaths"&"Rate (per 100,000)"&"2019",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))/100   <- as written in C14  fmt 0.0
        values: C=4.315370264, D=4.0395225, E=3.322657908, F=1.782254974, G=2.600849368, H=2.585908273, I=1.968720787, J=6.379977671, K=7.567382713, L=4.962211386, M=4.802702465, P=4.409287487, Q=2.598403514, R=5.309366899, S=3.162211761, T=3.578774138, U=1.554772349, V=1.348475204, W=3.688701782, X=1.60769799, Y=1.442517776, Z=4.868313629, AA=5.105515646, AB=5.276381703
    N:O  EMPTY (no value, no formula)
[15] A="Annual 12-59 month malaria mortality rate in Nigeria states (per 1,000 child-years, GBD 2019)"
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("Malaria"&"1 to 4"&C$2&"Deaths"&"Rate (per 100,000)"&"2019",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))/100   <- as written in C15  fmt 0.0
        values: C=2.64144822, D=2.631426353, E=1.732316735, F=2.748788053, G=3.462760523, H=3.865613847, I=3.439422322, J=3.643838293, K=2.531452929, L=1.947850572, M=1.860273202, P=1.751229211, Q=2.674180913, R=4.337558736, S=3.76040388, T=3.62169901, U=2.11611952, V=2.487229424, W=3.103352409, X=2.43811623, Y=2.316260253, Z=2.588528534, AA=2.402728447, AB=1.839880219
    N:O  EMPTY (no value, no formula)
[16] A="Number of annual post-neonatal (1-11 month) malaria mortalities in Nigeria states, GBD 2019"
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("Malaria"&"28 to 364 days (post neonatal)"&C$2&"Deaths"&"Number"&"2019",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))   <- as written in C16  fmt #,##0
        values: C=1269.692931, D=584.2162297, E=921.5288306, F=514.1128436, G=501.3440327, H=726.8852489, I=342.4378837, J=527.8832156, K=385.1570338, L=293.8462351, M=658.0187831, P=307.9657121, Q=1104.588626, R=564.3121916, S=416.0710738, T=895.1814513, U=270.1758594, V=293.5229117, W=1090.761934, X=1132.710224, Y=578.2395635, Z=458.3671758, AA=1511.005368, AB=470.3295402
    N:O  EMPTY (no value, no formula)
[17] A="Number of annual 12-59 month malaria mortalities in Nigeria states, GBD 2019"
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("Malaria"&"1 to 4"&C$2&"Deaths"&"Number"&"2019",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))   <- as written in C17  fmt #,##0
        values: C=3164.019141, D=1576.099287, E=2099.788427, F=3001.900861, G=2554.93002, H=4084.040264, I=2253.04424, J=1267.304218, K=576.6386716, L=492.7755452, M=1043.405846, P=518.4733336, Q=4312.371024, R=1954.302592, S=1920.239177, T=3580.578235, U=1432.933448, V=2112.18086, W=3776.36017, X=6477.400087, Y=3508.686999, Z=1051.934971, AA=2855.833838, AB=716.9391697
    N:O  EMPTY (no value, no formula)
[18] A="Estimated population of post-neonatal (1-11 month) children" [note]
    C:M,P:AB  =C16/C14*1000   <- as written in C18  fmt #,##0
        values: C=294225.7218, D=144625.0713, E=277346.888, F=288462.0052, G=192761.6566, H=281094.7537, I=173939.2838, J=82740.6055, K=50896.99417, L=59216.79111, M=137010.1079, P=69844.77947, Q=425102.8063, R=106286.1547, S=131575.9681, T=250136.3363, U=173771.9735, V=217670.2329, W=295703.4747, X=704554.1085, Y=400854.3764, Z=94153.17311, AA=295955.4868, AB=89138.64968
    N:O  EMPTY (no value, no formula)
[19] A="Estimated population of 12-59 month-old children" [note]
    C:M,P:AB  =C17/C15*1000   <- as written in C19  fmt #,##0
        values: C=1197835.004, D=598952.46, E=1212127.311, F=1092081.602, G=737830.411, H=1056504.976, I=655064.7256, J=347793.7591, K=227789.6085, L=252984.2649, M=560888.5, P=296062.5202, Q=1612595.095, R=450553.5742, S=510647.0578, T=988645.9988, U=677151.472, V=849210.3059, W=1216864.755, X=2656723.256, Y=1514806.894, Z=406383.3785, AA=1188579.526, AB=389666.2198
    N:O  EMPTY (no value, no formula)
[20] A="Estimated population of 1-59 month-old children"
    C:M,P:AB  =sum(C18:C19)   <- as written in C20  fmt #,##0
        values: C=1492060.726, D=743577.5313, E=1489474.199, F=1380543.607, G=930592.0676, H=1337599.73, I=829004.0094, J=430534.3646, K=278686.6026, L=312201.056, M=697898.6079, P=365907.2997, Q=2037697.901, R=556839.7289, S=642223.0259, T=1238782.335, U=850923.4455, V=1066880.539, W=1512568.23, X=3361277.364, Y=1915661.27, Z=500536.5516, AA=1484535.012, AB=478804.8695
    N:O  EMPTY (no value, no formula)
[21] A="Total number of deaths among children aged 1-59 months per year" [note]
    C:M,P:AB  =(C14*C18+C15*C19)/1000   <- as written in C21  fmt #,##0
        values: C=4433.712071, D=2160.315517, E=3021.317257, F=3516.013705, G=3056.274053, H=4810.925513, I=2595.482123, J=1795.187433, K=961.7957054, L=786.6217802, M=1701.424629, P=826.4390458, Q=5416.95965, R=2518.614783, S=2336.310251, T=4475.759687, U=1703.109308, V=2405.703772, W=4867.122105, X=7610.11031, Y=4086.926563, Z=1510.302147, AA=4366.839206, AB=1187.26871
    N:O  EMPTY (no value, no formula)
[22] A="Annual 1-59 month malaria mortality rate in Nigeria states (per 1,000 child-years, GBD 2019)"
    B  =AVERAGE.WEIGHTED(C22:M22,C20:M20)   <- Google-only formula recovered from the export wrapper, as in B22; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=2.906527757
    C:M,P:AB  =C21/(sum(C18:C19)/1000)   <- as written in C22  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=2.971535939, D=2.905299617, E=2.028445513, F=2.546832773, G=3.284225344, H=3.596685471, I=3.130843873, J=4.169672808, K=3.451173096, L=2.519599998, M=2.437925237, P=2.258602238, Q=2.658372296, R=4.523051522, S=3.63784878, T=3.613031571, U=2.001483584, V=2.254895168, W=3.217786813, X=2.264053063, Y=2.133428611, Z=3.017366348, AA=2.94155353, AB=2.47965045
    O  =AVERAGE.WEIGHTED(P22:AB22,P20:AB20)   <- Google-only formula recovered from the export wrapper, as in O22; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: O=2.70483019
    N  EMPTY (no value, no formula)
[24] A="GBD 2004 - Calculation for baseline all-cause mortality in 1-59 month olds"
[25] A="Annual post-neonatal (1-11 month) all-cause mortality rate in Nigeria states (per 1,000 child-years, GBD 2019 data for 2004)"
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("All Causes"&"28 to 364 days (post neonatal)"&C$2&"Deaths"&"Rate (per 100,000)"&"2004",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))/100   <- as written in C25  fmt 0.0
        values: C=43.66369298, D=44.11206916, E=41.69041654, F=74.79496663, G=58.88262848, H=72.85123697, I=76.74653647, J=58.02687764, K=34.77613285, L=35.41262491, M=23.80864859, P=21.74543652, Q=41.622712, R=64.54568149, S=65.09973388, T=59.94293081, U=57.40032707, V=78.30977494, W=46.06518398, X=71.4965181, Y=66.8020574, Z=41.64177839, AA=38.61522893, AB=22.92174352
    N:O  EMPTY (no value, no formula)
[26] A="Annual 12-59 month all-cause mortality rate in Nigeria states (per 1,000 child-years, GBD 2019 data for 2004)"
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("All Causes"&"1 to 4"&C$2&"Deaths"&"Rate (per 100,000)"&"2004",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))/100   <- as written in C26  fmt 0.0
        values: C=17.1485474, D=17.10726479, E=15.35896544, F=46.52270184, G=31.15565617, H=44.50293642, I=49.96764734, J=27.13761943, K=11.85577976, L=12.53040506, M=7.408091826, P=6.449182173, Q=17.18956806, R=34.1458606, S=35.19120319, T=28.79595901, U=30.48561707, V=51.17669569, W=19.83275799, X=41.5330901, Y=38.82364999, Z=15.65681473, AA=14.32634523, AB=6.656174743
    N:O  EMPTY (no value, no formula)
[27] A="Number of annual post-neonatal (1-11 month) all-cause mortalities in Nigeria states, GBD 2019 data for 2004"
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("All Causes"&"28 to 364 days (post neonatal)"&C$2&"Deaths"&"Number"&"2004",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))   <- as written in C27  fmt #,##0
        values: C=7546.908049, D=2984.101311, E=4572.683233, F=17403.56338, G=9135.53734, H=12617.84842, I=13094.05394, J=4670.531973, K=4068.470698, L=3465.996744, M=4431.385688, P=1750.464017, Q=7253.380574, R=8804.474276, S=7063.336398, T=5587.171705, U=6516.98137, V=16940.88135, W=11873.76049, X=30639.62347, Y=19034.33714, Z=5434.503781, AA=4985.531005, AB=2177.785292
    N:O  EMPTY (no value, no formula)
[28] A="Number of annual 12-59 month all-cause mortalities in Nigeria states, GBD 2019 data for 2004"
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("All Causes"&"1 to 4"&C$2&"Deaths"&"Number"&"2004",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))   <- as written in C28  fmt #,##0
        values: C=10955.31365, D=4340.005128, E=6312.015573, F=36587.52873, G=17170.17171, H=26618.02984, I=28879.48184, J=7829.409813, K=5350.836963, L=4490.452332, M=5103.50428, P=2066.538311, Q=10821.05689, R=16344.22353, S=13351.20187, T=9534.834575, U=11812.75512, V=37455.85283, W=18669.01251, X=62008.62308, Y=38311.25718, Z=7557.967131, AA=6602.512518, AB=2543.932346
    N:O  EMPTY (no value, no formula)
[29] A="Estimated population of post-neonatal (1-11 month) children" [note]
    C:M,P:AB  =C27/C25*1000   <- as written in C29  fmt #,##0
        values: C=172841.7258, D=67648.18264, E=109681.8793, F=232683.6172, G=155148.2598, H=173200.1945, I=170614.2653, J=80489.11405, K=116990.3139, L=97874.60695, M=186125.0407, P=80497.99395, Q=174264.968, R=136406.8683, S=108500.2346, T=93208.18368, U=113535.6139, V=216331.6312, W=257759.9711, X=428547.0717, Y=284936.3909, Z=130506.0444, AA=129107.8971, AB=95009.58293
    N:O  EMPTY (no value, no formula)
[30] A="Estimated population of 12-59 month-old children" [note]
    C:M,P:AB  =C28/C26*1000   <- as written in C30  fmt #,##0
        values: C=638847.9091, D=253693.6899, E=410966.1942, F=786444.6233, G=551109.2951, H=598118.506, I=577963.61, J=288507.6133, K=451327.2912, L=358364.4991, M=688909.425, P=320434.166, Q=629513.0191, R=478659.0012, S=379390.3208, T=331117.1047, U=387486.1742, V=731892.7557, W=941322.055, X=1492993.248, Y=986802.0442, Z=482726.9954, AA=460865.0992, AB=382191.3402
    N:O  EMPTY (no value, no formula)
[31] A="Estimated population of 1-59 month-old children"
    C:M,P:AB  =sum(C29:C30)   <- as written in C31  fmt #,##0
        values: C=811689.6349, D=321341.8726, E=520648.0735, F=1019128.241, G=706257.5549, H=771318.7005, I=748577.8753, J=368996.7273, K=568317.605, L=456239.1061, M=875034.4657, P=400932.16, Q=803777.9871, R=615065.8695, S=487890.5554, T=424325.2884, U=501021.788, V=948224.3869, W=1199082.026, X=1921540.319, Y=1271738.435, Z=613233.0398, AA=589972.9964, AB=477200.9232
    N:O  EMPTY (no value, no formula)
[32] A="Total number of deaths among children aged 1-59 months per year" [note]
    C:M,P:AB  =(C25*C29+C26*C30)/1000   <- as written in C32  fmt #,##0
        values: C=18502.2217, D=7324.106439, E=10884.69881, F=53991.09211, G=26305.70905, H=39235.87826, I=41973.53578, J=12499.94179, K=9419.307661, L=7956.449077, M=9534.889969, P=3817.002329, Q=18074.43746, R=25148.69781, S=20414.53827, T=15122.00628, U=18329.73649, V=54396.73418, W=30542.773, X=92648.24655, Y=57345.59431, Z=12992.47091, AA=11588.04352, AB=4721.717638
    N:O  EMPTY (no value, no formula)
[33] A="Annual 1-59 month all-cause mortality rate in Nigeria states (per 1,000 child-years, GBD 2019 data for 2004)"
    B  =AVERAGE.WEIGHTED(C33:M33,C31:M31)   <- Google-only formula recovered from the export wrapper, as in B33; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=33.15328605
    C:M,P:AB  =C32/(sum(C29:C30)/1000)   <- as written in C33  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=22.79469997, D=22.79225667, E=20.90605797, F=52.97772151, G=37.24662323, H=50.86856864, I=56.07103437, J=33.87548143, K=16.57402054, L=17.43920889, M=10.8965879, P=9.52031967, Q=22.48685303, R=40.88781227, S=41.8424543, T=35.63776823, U=36.58470935, V=57.36694282, W=25.4717962, X=48.21561411, Y=45.09228685, Z=21.186841, AA=19.64165071, AB=9.894611282
    O  =AVERAGE.WEIGHTED(P33:AB33,P31:AB31)   <- Google-only formula recovered from the export wrapper, as in O33; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: O=35.6096931
    N  EMPTY (no value, no formula)
[35] A="Additional calculations"
[36] A="Number of malaria deaths per year (GBD 2019)"
    B  =SUM(C36:M36)   <- as written in B36  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=55752.71304
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("Malaria"&"All ages"&C$2&"Deaths"&"Number"&"2019",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))   <- as written in C36  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=9189.182257, D=4449.598839, E=6892.924992, F=4545.106485, G=4606.794083, H=6247.24128, I=3363.471258, J=3798.394522, K=3262.495845, L=2370.99764, M=7026.505839, P=3139.863047, Q=9093.939168, R=4208.302666, S=3450.201066, T=7176.505989, U=2404.603151, V=3109.209833, W=8362.186213, X=10157.75875, Y=5451.246257, Z=3269.061845, AA=12558.68718, AB=5266.0429
    O  =SUM(P36:AB36)   <- as written in O36  (pattern 3 of 3 in this row)  fmt #,##0
        values: O=77647.60806
    N  EMPTY (no value, no formula)
[37] A="Number of under-5 malaria deaths per year (GBD 2019)"
    B  =SUM(C37:M37)   <- as written in B37  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=30014.75795
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("Malaria"&"Under 5"&C$2&"Deaths"&"Number"&"2019",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))   <- as written in C37  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4651.095892, D=2258.288279, E=3181.704964, F=3593.574945, G=3140.509316, H=4918.708785, I=2641.848117, J=1889.269696, K=1042.767799, L=839.9114745, M=1857.078678, P=892.9062081, Q=5603.354499, R=2613.71804, S=2410.020534, T=4628.524144, U=1746.789189, V=2451.814706, W=5051.798193, X=7803.79544, Y=4177.60125, Z=1589.706519, AA=4655.832095, AB=1293.500733
    O  =SUM(P37:AB37)   <- as written in O37  (pattern 3 of 3 in this row)  fmt #,##0
        values: O=44919.36155
    N  EMPTY (no value, no formula)
[38] A="Annual under 5 malaria mortality rate in Nigeria states (per 1,000 child-years, GBD 2019)"
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("Malaria"&"Under 5"&C$2&"Deaths"&"Rate (per 100,000)"&"2019",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))/100   <- as written in C38  fmt #,##0.0
        values: C=3.065195946, D=2.986653229, E=2.102157784, F=2.556551987, G=3.315302296, H=3.610521294, I=3.129621352, J=4.317717421, K=3.686487063, L=2.648903243, M=2.618332491, P=2.402071922, Q=2.700680567, R=4.618810671, S=3.687207888, T=3.670954947, U=2.017036478, V=2.257980144, W=3.284848914, X=2.279717319, Y=2.141703285, Z=3.126760685, AA=3.083006094, AB=2.660069103
    N:O  EMPTY (no value, no formula)
[39] A="Estimated population of children under 5"
    C:M,P:AB  =C37/C38*1000   <- as written in C39  fmt #,##0
        values: C=1517389.418, D=756126.7098, E=1513542.413, F=1405633.432, G=947276.9104, H=1362326.485, I=844143.0512, J=437562.145, K=282862.1887, L=317078.9559, M=709260.0667, P=371723.3443, Q=2074793.505, R=565885.5116, S=653616.6679, T=1260850.163, U=866017.6492, V=1085844.228, W=1537908.843, X=3423141.709, Y=1950597.582, Z=508419.6327, AA=1510159.874, AB=486265.8385
    N:O  EMPTY (no value, no formula)
[40] A="Number of malaria deaths per year for children aged 5-14 (GBD 2019)"
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("Malaria"&"5 to 14"&C$2&"Deaths"&"Number"&"2019",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))   <- as written in C40  fmt #,##0
        values: C=469.5856083, D=264.5965205, E=409.1218045, F=142.6105227, G=166.297116, H=202.4196241, I=106.7577576, J=206.8687524, K=185.730813, L=106.7739726, M=301.5612882, P=148.0547372, Q=388.3672478, R=216.03164, S=139.8044894, T=377.742836, U=82.7839998, V=98.30039532, W=443.8287923, X=399.2803265, Y=176.3458247, Z=187.6798172, AA=697.6582595, AB=265.8608985
    N:O  EMPTY (no value, no formula)
[41] A="Annual 5-14 year-old malaria mortality rate in Nigeria states (per 1,000 child-years, GBD 2019)"
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("Malaria"&"5 to 14"&C$2&"Deaths"&"Rate (per 100,000)"&"2019",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))/100   <- as written in C41  fmt #,##0.0
        values: C=0.1842199613, D=0.189030941, E=0.1246676686, F=0.06624257414, G=0.1147171161, H=0.09629272035, I=0.08172907258, J=0.2390626362, K=0.2959180368, L=0.1736705399, M=0.2282195912, P=0.2226665928, Q=0.1284029938, R=0.1910047346, S=0.1330998419, T=0.1785042643, U=0.0573822775, V=0.05185786421, W=0.1594690612, X=0.0763669121, Y=0.05987289039, Z=0.1745225974, AA=0.2515740377, AB=0.2517480684
    N:O  EMPTY (no value, no formula)
[42] A="Estimated population of children aged 5-14"
    C:M,P:AB  =C40/C41*1000   <- as written in C42  fmt #,##0
        values: C=2549048.459, D=1399752.438, E=3281699.329, F=2152852.974, G=1449627.759, H=2102128.005, I=1306239.68, J=865332.8501, K=627642.7587, L=614807.6273, M=1321364.597, P=664916.705, Q=3024596.516, R=1131027.67, S=1050373.069, T=2116155.81, U=1442675.394, V=1895573.541, W=2783165.518, X=5228446.66, Y=2945336.754, Z=1075389.778, AA=2773172.725, AB=1056059.338
    N:O  EMPTY (no value, no formula)
[43] A="Malaria prevalence in AMF context in Nigeria states (Age <5) (GBD 2019)"
    B  =AVERAGE.WEIGHTED(C43:M43,C39:M39)   <- Google-only formula recovered from the export wrapper, as in B43; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2816456063
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("Malaria"&"Under 5"&C$2&"Prevalence"&"Rate (per 100,000)"&"2019",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))/100000   <- as written in C43  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2778841021, D=0.2438637298, E=0.1798766908, F=0.111855983, G=0.4937743547, H=0.3936550636, I=0.3570503477, J=0.2665172167, K=0.2334039123, L=0.2653380276, M=0.3312955764, P=0.2952851068, Q=0.3006478518, R=0.308411171, S=0.2180681108, T=0.3329137764, U=0.1397186183, V=0.1214730204, W=0.1965019336, X=0.1016614382, Y=0.1381601031, Z=0.1558152256, AA=0.204973869, AB=0.3030274328
    O  =AVERAGE.WEIGHTED(P43:AB43,P39:AB39)   <- Google-only formula recovered from the export wrapper, as in O43; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.1950922459
    N  EMPTY (no value, no formula)
[44] A="Malaria prevalence in AMF context in Nigeria states (Age 5-14) (GBD 2019)"
    B  =AVERAGE.WEIGHTED(C44:M44,C42:M42)   <- Google-only formula recovered from the export wrapper, as in B44; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2954578023
    C:M,P:AB  =index('GBD 2019 Nigeria state-level da'!$A$1:$K$3101,match("Malaria"&"5 to 14"&C$2&"Prevalence"&"Rate (per 100,000)"&"2019",'GBD 2019 Nigeria state-level da'!$A$1:$A$3101&'GBD 2019 Nigeria state-level da'!$C$1:$C$3101&'GBD 2019 Nigeria state-level da'!$D$1:$D$3101&'GBD 2019 Nigeria state-level da'!$E$1:$E$3101&'GBD 2019 Nigeria state-level da'!$F$1:$F$3101&'GBD 2019 Nigeria state-level da'!$G$1:$G$3101,0),match("Value",'GBD 2019 Nigeria state-level da'!$A$1:$K$1,0))/100000   <- as written in C44  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2977123972, D=0.2608299184, E=0.1915821729, F=0.1208520744, G=0.531429416, H=0.4242199628, I=0.3848724007, J=0.2844285412, K=0.2475096207, L=0.2830365162, M=0.3539163138, P=0.3153536797, Q=0.3237615044, R=0.3293130672, S=0.2347183906, T=0.3572336336, U=0.1501835459, V=0.1308984239, W=0.2104846117, X=0.1099421011, Y=0.1492661349, Z=0.165956765, AA=0.219319414, AB=0.3221962788
    O  =AVERAGE.WEIGHTED(P44:AB44,P42:AB42)   <- Google-only formula recovered from the export wrapper, as in O44; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.211716306
    N  EMPTY (no value, no formula)
```
