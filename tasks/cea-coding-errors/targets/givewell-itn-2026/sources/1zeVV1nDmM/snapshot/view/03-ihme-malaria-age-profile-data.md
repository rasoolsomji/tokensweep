# IHME malaria age profile data

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Data downloaded from https://vizhub.healthdata.org/gbd-results?params=gbd-api-2019-permalink/4dac15340eda84263f90356747a94412 on 4/25/2023"
[2] A="measure" | B="location" | C="sex" | D="age" | E="cause" | F="metric" | G="year" | H="val" | I="upper" | J="lower" | K="Added by GiveWell: age ratios"
[3] A="Incidence" | B="Central Sub-Saharan Africa" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=78455.6928, I=112297.7076, J=49274.65948
    K  =H3/H4   <- as written in K3
        values: K=2.713184416
[4] A="Incidence" | B="Central Sub-Saharan Africa" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=28916.46153, I=37618.67896, J=22532.42839
[5] A="Incidence" | B="Eastern Sub-Saharan Africa" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=31394.74405, I=45536.96654, J=18357.16092
    K  =H5/H6   <- as written in K5
        values: K=2.290842955
[6] A="Incidence" | B="Eastern Sub-Saharan Africa" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=13704.45057, I=17785.78761, J=10295.20109
[7] A="Incidence" | B="Global" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=12851.73333, I=18172.16978, J=8364.023968
    K  =H7/H8   <- as written in K7
        values: K=4.298105177
[8] A="Incidence" | B="Global" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=2990.092798, I=3750.804675, J=2404.333375
[9] A="Incidence" | B="Latin America and Caribbean" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=418.2111357, I=1872.404207, J=72.94403089
    K  =H9/H10   <- as written in K9
        values: K=1.047407811
[10] A="Incidence" | B="Latin America and Caribbean" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=399.2820477, I=1026.643982, J=157.4625178
[11] A="Incidence" | B="South Asia" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=432.4033837, I=948.3998953, J=184.8434957
    K  =H11/H12   <- as written in K11
        values: K=0.6380031471
[12] A="Incidence" | B="South Asia" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=677.7449072, I=1223.343035, J=364.4473813
[13] A="Incidence" | B="Southeast Asia" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=90.02005212, I=284.4026335, J=23.62892892
    K  =H13/H14   <- as written in K13
        values: K=0.6527262793
[14] A="Incidence" | B="Southeast Asia" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=137.9139388, I=321.5259621, J=53.73509222
[15] A="Incidence" | B="Southern Sub-Saharan Africa" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=1656.471142, I=8104.284071, J=155.2797051
    K  =H15/H16   <- as written in K15
        values: K=1.42197834
[16] A="Incidence" | B="Southern Sub-Saharan Africa" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=1164.906029, I=3730.001739, J=269.5111978
[17] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=50238.09166, I=71236.41909, J=32300.96146
    K  =H17/H18   <- as written in K17
        values: K=2.572566722
[18] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=19528.3921, I=24915.08505, J=15373.06823
[19] A="Incidence" | B="Western Sub-Saharan Africa" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=64231.98579, I=96013.73811, J=39441.57564
    K  =H19/H20   <- as written in K19
        values: K=2.544882972
[20] A="Incidence" | B="Western Sub-Saharan Africa" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=25239.66189, I=33467.72879, J=19504.32055
[21] A="Prevalence" | B="Central Sub-Saharan Africa" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=24334.60068, I=33101.39297, J=19721.06225
    K  =H21/H22   <- as written in K21
        values: K=1.130006499
[22] A="Prevalence" | B="Central Sub-Saharan Africa" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=21534.92099, I=29274.77889, J=17381.46021
[23] A="Prevalence" | B="Eastern Sub-Saharan Africa" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=13916.43129, I=15789.00017, J=12351.73384
    K  =H23/H24   <- as written in K23
        values: K=1.197054803
[24] A="Prevalence" | B="Eastern Sub-Saharan Africa" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=11625.55904, I=13184.75155, J=10324.87946
[25] A="Prevalence" | B="Global" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=4967.362098, I=5609.129225, J=4500.111726
    K  =H25/H26   <- as written in K25
        values: K=2.126808714
[26] A="Prevalence" | B="Global" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=2335.5942, I=2624.629604, J=2108.09127
[27] A="Prevalence" | B="Latin America and Caribbean" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=338.8484118, I=481.3320561, J=245.6932971
    K  =H27/H28   <- as written in K27
        values: K=2.119635406
[28] A="Prevalence" | B="Latin America and Caribbean" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=159.8616492, I=226.4855661, J=116.0806497
[29] A="Prevalence" | B="South Asia" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=785.171674, I=1070.821688, J=592.4605825
    K  =H29/H30   <- as written in K29
        values: K=1.929699854
[30] A="Prevalence" | B="South Asia" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=406.8879793, I=592.0936227, J=294.6097172
[31] A="Prevalence" | B="Southeast Asia" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=336.65347, I=543.2739859, J=202.6337176
    K  =H31/H32   <- as written in K31
        values: K=2.110284547
[32] A="Prevalence" | B="Southeast Asia" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=159.529894, I=256.6738764, J=95.70586213
[33] A="Prevalence" | B="Southern Sub-Saharan Africa" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=560.2910624, I=2129.719954, J=119.8895402
    K  =H33/H34   <- as written in K33
        values: K=1.460177038
[34] A="Prevalence" | B="Southern Sub-Saharan Africa" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=383.7144728, I=1520.776042, J=89.36341946
[35] A="Prevalence" | B="Sub-Saharan Africa" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=18567.31714, I=20981.14343, J=16765.57193
    K  =H35/H36   <- as written in K35
        values: K=1.187158334
[36] A="Prevalence" | B="Sub-Saharan Africa" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=15640.13545, I=17560.46883, J=14038.3517
[37] A="Prevalence" | B="Western Sub-Saharan Africa" | C="Both" | D="<5 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=23031.75483, I=28053.52897, J=19177.65397
    K  =H37/H38   <- as written in K37
        values: K=1.140714217
[38] A="Prevalence" | B="Western Sub-Saharan Africa" | C="Both" | D="All ages" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=20190.64415, I=24290.05838, J=17073.99494
[40] A="Cross-region average ratio of under-5 malaria incidence to incidence at all ages"
    F  =average(K9,K11,K13,K17)   <- as written in F40
        values: F=1.22767599
[41] A="Cross-region average ratio of under-5 malaria prevalence to prevalence at all ages"
    F  =average(K27,K29,K31,K35)   <- as written in F41
        values: F=1.836694535
[43] A="Data downloaded from https://vizhub.healthdata.org/gbd-results?params=gbd-api-2019-permalink/5d0fd5a06710fe3d984e2ba4cfa248ba on 4/26/2023"
[44] A="measure" | B="location" | C="sex" | D="age" | E="cause" | F="metric" | G="year" | H="val" | I="upper" | J="lower"
[45] A="Incidence" | B="Global" | C="Both" | D="0-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=7756.747119, I=10607.5746, J=5705.48792
[46] A="Incidence" | B="Global" | C="Both" | D="10-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=4652.643202, I=7410.639279, J=3028.162134
[47] A="Incidence" | B="Global" | C="Both" | D="5-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=5152.69183, I=8209.734432, J=3337.442636
[48] A="Incidence" | B="Global" | C="Both" | D="5-9 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=5643.180243, I=8993.455775, J=3640.862121
[49] A="Incidence" | B="Latin America and Caribbean" | C="Both" | D="0-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=383.4470195, I=1448.027761, J=98.36314973
[50] A="Incidence" | B="Latin America and Caribbean" | C="Both" | D="10-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=385.8017562, I=1196.239402, J=129.8469796
[51] A="Incidence" | B="Latin America and Caribbean" | C="Both" | D="5-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=366.1822662, I=1237.271516, J=111.1310459
[52] A="Incidence" | B="Latin America and Caribbean" | C="Both" | D="5-9 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=346.4644219, I=1278.509328, J=92.25047576
[53] A="Incidence" | B="South Asia" | C="Both" | D="0-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=479.5695189, I=951.6530458, J=233.2689219
[54] A="Incidence" | B="South Asia" | C="Both" | D="10-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=556.4768841, I=1028.251762, J=293.0025299
[55] A="Incidence" | B="South Asia" | C="Both" | D="5-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=501.5766062, I=953.1924733, J=256.0326053
[56] A="Incidence" | B="South Asia" | C="Both" | D="5-9 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=444.4423638, I=875.1125165, J=217.6408745
[57] A="Incidence" | B="Southeast Asia" | C="Both" | D="0-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=105.2490756, I=289.9821966, J=34.58141645
[58] A="Incidence" | B="Southeast Asia" | C="Both" | D="10-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=126.7292946, I=314.0022083, J=46.71850593
[59] A="Incidence" | B="Southeast Asia" | C="Both" | D="5-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=112.5091903, I=291.7427241, J=39.68727334
[60] A="Incidence" | B="Southeast Asia" | C="Both" | D="5-9 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=98.09734326, I=268.6063767, J=32.54222176
[61] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="0-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=32178.83578, I=44182.69852, J=23413.72396
[62] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="10-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=20398.80435, I=33168.11221, J=13221.29752
[63] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="5-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=21857.16887, I=35432.75005, J=14159.85089
[64] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="5-9 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=23171.8724, I=37474.30228, J=15004.93786
[65] A="Prevalence" | B="Global" | C="Both" | D="0-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=4786.542031, I=5392.501915, J=4329.594608
[66] A="Prevalence" | B="Global" | C="Both" | D="10-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=4251.837895, I=4785.163149, J=3838.027028
[67] A="Prevalence" | B="Global" | C="Both" | D="5-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=4694.124616, I=5280.396065, J=4244.587756
[68] A="Prevalence" | B="Global" | C="Both" | D="5-9 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=5127.955447, I=5767.785228, J=4640.085841
[69] A="Prevalence" | B="Latin America and Caribbean" | C="Both" | D="0-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=318.5913812, I=453.7837983, J=230.9949673
[70] A="Prevalence" | B="Latin America and Caribbean" | C="Both" | D="10-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=226.0536236, I=319.1116552, J=164.51442
[71] A="Prevalence" | B="Latin America and Caribbean" | C="Both" | D="5-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=308.5312194, I=439.4662977, J=223.7150727
[72] A="Prevalence" | B="Latin America and Caribbean" | C="Both" | D="5-9 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=391.4222829, I=559.2481157, J=282.9576704
[73] A="Prevalence" | B="South Asia" | C="Both" | D="0-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=727.8192395, I=1008.540291, J=545.111784
[74] A="Prevalence" | B="South Asia" | C="Both" | D="10-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=523.7810321, I=755.9590806, J=380.6392871
[75] A="Prevalence" | B="South Asia" | C="Both" | D="5-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=701.0593613, I=980.2751982, J=522.5589492
[76] A="Prevalence" | B="South Asia" | C="Both" | D="5-9 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=885.5513789, I=1210.191639, J=670.1209948
[77] A="Prevalence" | B="Southeast Asia" | C="Both" | D="0-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=321.1573103, I=517.1915313, J=193.642921
[78] A="Prevalence" | B="Southeast Asia" | C="Both" | D="10-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=230.5314544, I=372.1542114, J=138.0544762
[79] A="Prevalence" | B="Southeast Asia" | C="Both" | D="5-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=313.7698442, I=501.6782255, J=189.3688956
[80] A="Prevalence" | B="Southeast Asia" | C="Both" | D="5-9 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=398.1306131, I=638.2978453, J=241.3911959
[81] A="Prevalence" | B="Sub-Saharan Africa" | C="Both" | D="0-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=19225.60977, I=21669.04204, J=17335.10645
[82] A="Prevalence" | B="Sub-Saharan Africa" | C="Both" | D="10-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=18728.2935, I=21042.29623, J=16824.55787
[83] A="Prevalence" | B="Sub-Saharan Africa" | C="Both" | D="5-14 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=19601.85325, I=22055.57121, J=17657.0459
[84] A="Prevalence" | B="Sub-Saharan Africa" | C="Both" | D="5-9 years" | E="Malaria" | F="Rate"
    G:J  entered values: G=2019, H=20389.36012, I=22983.61652, J=18388.74562
```
