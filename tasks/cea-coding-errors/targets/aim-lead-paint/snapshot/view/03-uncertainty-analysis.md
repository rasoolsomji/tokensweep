# Uncertainty analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Trial" | B="Discounted health benefit ($)" | C="Discounted income benefit ($)" | D="Total discounted benefit ($)" | E="Discounted costs ($)" | F="Benefit-cost ratio"
[2] A="Non-trial"
    B  =npv(CEA!$E$12, CEA!$49:$49)   <- as written in B2  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: B=6575618.546
    C  =npv(CEA!$E$12, CEA!$50:$50)   <- as written in C2  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: C=103967889.5
    D  =B2+C2   <- as written in D2  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: D=110543508.1
    E  =npv(CEA!$E$12, CEA!$38:$38)+npv(CEA!$E$12, CEA!$39:$39)   <- as written in E2  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: E=2571703.015
    F  =D2/E2   <- as written in F2  (pattern 5 of 5 in this row)  fmt 0.0
        values: F=42.98455436
[3]
    A  entered values: A=1
    B:E  entered values: B=1994123.255, C=27717671.05, D=29711794.3, E=1074863.443  fmt "$"#,##0
    F  entered values: F=27.64238982  fmt 0.0
[4]
    A  entered values: A=2
    B:E  entered values: B=12118521.94, C=106100754.2, D=118219276.1, E=2886191.688  fmt "$"#,##0
    F  entered values: F=40.96029956  fmt 0.0
[5]
    A  entered values: A=3
    B:E  entered values: B=3634909.242, C=21042652.91, D=24677562.15, E=2286146.185  fmt "$"#,##0
    F  entered values: F=10.79439377  fmt 0.0
[6] H="NOTE: To run model, click on cell B3, then click 'Run' or 'ctrl+alt+shift+9'"
    A  entered values: A=4
    B:E  entered values: B=19074592.47, C=172967258.3, D=192041850.8, E=2348050.831  fmt "$"#,##0
    F  entered values: F=81.78777403  fmt 0.0
[7]
    A  entered values: A=5
    B:E  entered values: B=31560766.46, C=239682416.5, D=271243183, E=5352372.596  fmt "$"#,##0
    F  entered values: F=50.67718626  fmt 0.0
[8]
    A  entered values: A=6
    B:E  entered values: B=28932053.07, C=311233255.9, D=340165309, E=2139742.292  fmt "$"#,##0
    F  entered values: F=158.9748963  fmt 0.0
[9]
    A  entered values: A=7
    B:E  entered values: B=23122952.8, C=232052182, D=255175134.8, E=4979170.003  fmt "$"#,##0
    F  entered values: F=51.24852831  fmt 0.0
[10]
    A  entered values: A=8
    B:E  entered values: B=31606149.41, C=123002786.5, D=154608936, E=2056813.042  fmt "$"#,##0
    F  entered values: F=75.16917327  fmt 0.0
[11] H="NOTE: To reset model, click 'Reset' or 'ctrl+alt+shift+0'"
    A  entered values: A=9
    B:E  entered values: B=12222985.98, C=87203427.57, D=99426413.56, E=2872335.195  fmt "$"#,##0
    F  entered values: F=34.61518479  fmt 0.0
[12]
    A  entered values: A=10
    B:E  entered values: B=28882429.47, C=318142090.1, D=347024519.6, E=3555190.294  fmt "$"#,##0
    F  entered values: F=97.61067365  fmt 0.0
[13]
    A  entered values: A=11
    B:E  entered values: B=28327481.59, C=149649469.3, D=177976950.9, E=2541467.451  fmt "$"#,##0
    F  entered values: F=70.02920727  fmt 0.0
[14]
    A  entered values: A=12
    B:E  entered values: B=15959266.83, C=96216570.54, D=112175837.4, E=3250700.676  fmt "$"#,##0
    F  entered values: F=34.50820255  fmt 0.0
[15]
    A  entered values: A=13
    B:E  entered values: B=4172260.793, C=53188785.86, D=57361046.65, E=3745730.587  fmt "$"#,##0
    F  entered values: F=15.31371392  fmt 0.0
[16]
    A  entered values: A=14
    B:E  entered values: B=23373624.46, C=142554122, D=165927746.5, E=1794344.682  fmt "$"#,##0
    F  entered values: F=92.47261589  fmt 0.0
[17]
    A  entered values: A=15
    B:E  entered values: B=15156975.29, C=167450838.4, D=182607813.7, E=4922959.359  fmt "$"#,##0
    F  entered values: F=37.09309795  fmt 0.0
[18]
    A  entered values: A=16
    B:E  entered values: B=45310157.71, C=534492483.1, D=579802640.8, E=2464950.131  fmt "$"#,##0
    F  entered values: F=235.2188117  fmt 0.0
[19]
    A  entered values: A=17
    B:E  entered values: B=17451777.95, C=147456569.5, D=164908347.5, E=1698621.336  fmt "$"#,##0
    F  entered values: F=97.08364302  fmt 0.0
[20]
    A  entered values: A=18
    B:E  entered values: B=12252502.87, C=89163965.75, D=101416468.6, E=4959669.683  fmt "$"#,##0
    F  entered values: F=20.44823045  fmt 0.0
[21]
    A  entered values: A=19
    B:E  entered values: B=638181.6355, C=6288046.811, D=6926228.446, E=2252223.02  fmt "$"#,##0
    F  entered values: F=3.075285345  fmt 0.0
[22]
    A  entered values: A=20
    B:E  entered values: B=72807901.02, C=562340907.1, D=635148808.1, E=1318650.333  fmt "$"#,##0
    F  entered values: F=481.6658309  fmt 0.0
[23]
    A  entered values: A=21
    B:E  entered values: B=4826639.423, C=64066158.91, D=68892798.33, E=3794448.993  fmt "$"#,##0
    F  entered values: F=18.1562062  fmt 0.0
[24]
    A  entered values: A=22
    B:E  entered values: B=24473695.78, C=269144084.6, D=293617780.4, E=1858510.99  fmt "$"#,##0
    F  entered values: F=157.9854959  fmt 0.0
[25]
    A  entered values: A=23
    B:E  entered values: B=29691906.74, C=619490592.1, D=649182498.9, E=3571883.998  fmt "$"#,##0
    F  entered values: F=181.7479233  fmt 0.0
[26]
    A  entered values: A=24
    B:E  entered values: B=31282020.12, C=284363028.7, D=315645048.8, E=1714082.764  fmt "$"#,##0
    F  entered values: F=184.1480793  fmt 0.0
[27]
    A  entered values: A=25
    B:E  entered values: B=13878168.04, C=133446065.1, D=147324233.2, E=4234554.261  fmt "$"#,##0
    F  entered values: F=34.79096596  fmt 0.0
[28]
    A  entered values: A=26
    B:E  entered values: B=8166783.375, C=59530391.52, D=67697174.89, E=2224579.222  fmt "$"#,##0
    F  entered values: F=30.43145158  fmt 0.0
[29]
    A  entered values: A=27
    B:E  entered values: B=10120655.75, C=63466565.03, D=73587220.78, E=1771763.033  fmt "$"#,##0
    F  entered values: F=41.53333116  fmt 0.0
[30]
    A  entered values: A=28
    B:E  entered values: B=41132837.59, C=411143917.2, D=452276754.8, E=1524519.387  fmt "$"#,##0
    F  entered values: F=296.6684181  fmt 0.0
[31]
    A  entered values: A=29
    B:E  entered values: B=29684854.23, C=241827947.3, D=271512801.6, E=2376331.941  fmt "$"#,##0
    F  entered values: F=114.2571022  fmt 0.0
[32]
    A  entered values: A=30
    B:E  entered values: B=6913649.752, C=54118620.35, D=61032270.1, E=2227843.541  fmt "$"#,##0
    F  entered values: F=27.39522277  fmt 0.0
[33]
    A  entered values: A=31
    B:E  entered values: B=21422833.29, C=144444778.6, D=165867611.9, E=1560706.316  fmt "$"#,##0
    F  entered values: F=106.2772735  fmt 0.0
[34]
    A  entered values: A=32
    B:E  entered values: B=6073814.206, C=72232616.68, D=78306430.88, E=2699123.142  fmt "$"#,##0
    F  entered values: F=29.01180374  fmt 0.0
[35]
    A  entered values: A=33
    B:E  entered values: B=9612587.437, C=69332634.6, D=78945222.04, E=1553888.754  fmt "$"#,##0
    F  entered values: F=50.80493816  fmt 0.0
[36]
    A  entered values: A=34
    B:E  entered values: B=23922643.49, C=175178039.4, D=199100682.9, E=1880964.221  fmt "$"#,##0
    F  entered values: F=105.8503297  fmt 0.0
[37]
    A  entered values: A=35
    B:E  entered values: B=10187944.29, C=66360063.29, D=76548007.58, E=3193642.384  fmt "$"#,##0
    F  entered values: F=23.96887265  fmt 0.0
[38]
    A  entered values: A=36
    B:E  entered values: B=40776217.52, C=286564308.5, D=327340526, E=2022733.8  fmt "$"#,##0
    F  entered values: F=161.8307491  fmt 0.0
[39]
    A  entered values: A=37
    B:E  entered values: B=20547347.2, C=124831028.7, D=145378375.9, E=1930467.902  fmt "$"#,##0
    F  entered values: F=75.30732613  fmt 0.0
[40]
    A  entered values: A=38
    B:E  entered values: B=58545880.9, C=299567345.7, D=358113226.6, E=2642870.473  fmt "$"#,##0
    F  entered values: F=135.5016185  fmt 0.0
[41]
    A  entered values: A=39
    B:E  entered values: B=11923079.52, C=143452573.9, D=155375653.4, E=2374142.013  fmt "$"#,##0
    F  entered values: F=65.44497025  fmt 0.0
[42]
    A  entered values: A=40
    B:E  entered values: B=1121441.143, C=7027838.529, D=8149279.672, E=1193911.214  fmt "$"#,##0
    F  entered values: F=6.825699913  fmt 0.0
[43]
    A  entered values: A=41
    B:E  entered values: B=14474734.65, C=148839948.6, D=163314683.2, E=2756964.593  fmt "$"#,##0
    F  entered values: F=59.23713479  fmt 0.0
[44]
    A  entered values: A=42
    B:E  entered values: B=3810551.871, C=42595589.87, D=46406141.74, E=2306985.372  fmt "$"#,##0
    F  entered values: F=20.11549024  fmt 0.0
[45]
    A  entered values: A=43
    B:E  entered values: B=9301072.005, C=95900088.92, D=105201160.9, E=2776977.392  fmt "$"#,##0
    F  entered values: F=37.88333359  fmt 0.0
[46]
    A  entered values: A=44
    B:E  entered values: B=47380702.7, C=262373750.6, D=309754453.3, E=2697678.544  fmt "$"#,##0
    F  entered values: F=114.8225959  fmt 0.0
[47]
    A  entered values: A=45
    B:E  entered values: B=15658963.92, C=190346241.9, D=206005205.9, E=4228670.625  fmt "$"#,##0
    F  entered values: F=48.71630451  fmt 0.0
[48]
    A  entered values: A=46
    B:E  entered values: B=15746557.83, C=109508405.8, D=125254963.6, E=1416096.483  fmt "$"#,##0
    F  entered values: F=88.45086834  fmt 0.0
[49]
    A  entered values: A=47
    B:E  entered values: B=12056391.32, C=72096760.91, D=84153152.23, E=1712214.809  fmt "$"#,##0
    F  entered values: F=49.14871183  fmt 0.0
[50]
    A  entered values: A=48
    B:E  entered values: B=8532218.126, C=72245103.79, D=80777321.91, E=1814877.808  fmt "$"#,##0
    F  entered values: F=44.50840798  fmt 0.0
[51]
    A  entered values: A=49
    B:E  entered values: B=10988481.83, C=85103846.19, D=96092328.02, E=1363538.833  fmt "$"#,##0
    F  entered values: F=70.4727476  fmt 0.0
[52]
    A  entered values: A=50
    B:E  entered values: B=36843398.75, C=250619375.3, D=287462774, E=3042466.421  fmt "$"#,##0
    F  entered values: F=94.48346646  fmt 0.0
[53]
    A  entered values: A=51
    B:E  entered values: B=15178105.51, C=145486405.9, D=160664511.4, E=2583174.538  fmt "$"#,##0
    F  entered values: F=62.19653725  fmt 0.0
[54]
    A  entered values: A=52
    B:E  entered values: B=18064397.83, C=134642552.4, D=152706950.3, E=4161387.415  fmt "$"#,##0
    F  entered values: F=36.69616285  fmt 0.0
[55]
    A  entered values: A=53
    B:E  entered values: B=20829108.5, C=117041313.9, D=137870422.3, E=4749669.366  fmt "$"#,##0
    F  entered values: F=29.02737259  fmt 0.0
[56]
    A  entered values: A=54
    B:E  entered values: B=15791364.59, C=141551646.4, D=157343011, E=1455528.233  fmt "$"#,##0
    F  entered values: F=108.100281  fmt 0.0
[57]
    A  entered values: A=55
    B:E  entered values: B=13903877.58, C=95009144.64, D=108913022.2, E=1891131.335  fmt "$"#,##0
    F  entered values: F=57.59146402  fmt 0.0
[58]
    A  entered values: A=56
    B:E  entered values: B=13624606.28, C=151312422, D=164937028.3, E=2502935.24  fmt "$"#,##0
    F  entered values: F=65.89744139  fmt 0.0
[59]
    A  entered values: A=57
    B:E  entered values: B=5606039.534, C=38219791.51, D=43825831.04, E=3384440.727  fmt "$"#,##0
    F  entered values: F=12.94920921  fmt 0.0
[60]
    A  entered values: A=58
    B:E  entered values: B=30608960.3, C=220203706.9, D=250812667.2, E=2419281.561  fmt "$"#,##0
    F  entered values: F=103.6723758  fmt 0.0
[61]
    A  entered values: A=59
    B:E  entered values: B=19423169.44, C=97144976.73, D=116568146.2, E=1949815.32  fmt "$"#,##0
    F  entered values: F=59.7841985  fmt 0.0
[62]
    A  entered values: A=60
    B:E  entered values: B=11337564.66, C=105872146.3, D=117209711, E=1768394.228  fmt "$"#,##0
    F  entered values: F=66.28030623  fmt 0.0
[63]
    A  entered values: A=61
    B:E  entered values: B=29168101.1, C=199501634.1, D=228669735.2, E=1097218.025  fmt "$"#,##0
    F  entered values: F=208.4086572  fmt 0.0
[64]
    A  entered values: A=62
    B:E  entered values: B=37644209.23, C=322992904.2, D=360637113.4, E=2543617.007  fmt "$"#,##0
    F  entered values: F=141.7812164  fmt 0.0
[65]
    A  entered values: A=63
    B:E  entered values: B=17695980.94, C=181959783.4, D=199655764.3, E=2114340.548  fmt "$"#,##0
    F  entered values: F=94.42933141  fmt 0.0
[66]
    A  entered values: A=64
    B:E  entered values: B=13733922.58, C=127346277.9, D=141080200.5, E=1287023.773  fmt "$"#,##0
    F  entered values: F=109.6174006  fmt 0.0
[67]
    A  entered values: A=65
    B:E  entered values: B=9859577.656, C=53624485.97, D=63484063.63, E=2415987.764  fmt "$"#,##0
    F  entered values: F=26.27664948  fmt 0.0
[68]
    A  entered values: A=66
    B:E  entered values: B=45264089.02, C=320536267.6, D=365800356.7, E=3216465.926  fmt "$"#,##0
    F  entered values: F=113.7274155  fmt 0.0
[69]
    A  entered values: A=67
    B:E  entered values: B=2261071.555, C=13427116.89, D=15688188.44, E=2578176.359  fmt "$"#,##0
    F  entered values: F=6.084994297  fmt 0.0
[70]
    A  entered values: A=68
    B:E  entered values: B=2642787.333, C=17878394.46, D=20521181.79, E=2855516.691  fmt "$"#,##0
    F  entered values: F=7.186503885  fmt 0.0
[71]
    A  entered values: A=69
    B:E  entered values: B=28534877.92, C=333629603.5, D=362164481.5, E=1804434.709  fmt "$"#,##0
    F  entered values: F=200.708  fmt 0.0
[72]
    A  entered values: A=70
    B:E  entered values: B=6855748.71, C=94219303.73, D=101075052.4, E=2567941.067  fmt "$"#,##0
    F  entered values: F=39.36034737  fmt 0.0
[73]
    A  entered values: A=71
    B:E  entered values: B=49813560.59, C=413730884.4, D=463544445, E=4376948.686  fmt "$"#,##0
    F  entered values: F=105.9058441  fmt 0.0
[74]
    A  entered values: A=72
    B:E  entered values: B=83926609.83, C=428734140.2, D=512660750.1, E=4190083.569  fmt "$"#,##0
    F  entered values: F=122.3509607  fmt 0.0
[75]
    A  entered values: A=73
    B:E  entered values: B=6330451.848, C=137853799.3, D=144184251.2, E=1760260.718  fmt "$"#,##0
    F  entered values: F=81.91073612  fmt 0.0
[76]
    A  entered values: A=74
    B:E  entered values: B=5781016.776, C=55668312.3, D=61449329.07, E=674840.0037  fmt "$"#,##0
    F  entered values: F=91.05762659  fmt 0.0
[77]
    A  entered values: A=75
    B:E  entered values: B=14164423.47, C=77606281.01, D=91770704.48, E=1102908.351  fmt "$"#,##0
    F  entered values: F=83.20791515  fmt 0.0
[78]
    A  entered values: A=76
    B:E  entered values: B=7045238.864, C=98708226.33, D=105753465.2, E=2373501.561  fmt "$"#,##0
    F  entered values: F=44.55588609  fmt 0.0
[79]
    A  entered values: A=77
    B:E  entered values: B=16931807.89, C=81031747.49, D=97963555.38, E=2101139.424  fmt "$"#,##0
    F  entered values: F=46.6240147  fmt 0.0
[80]
    A  entered values: A=78
    B:E  entered values: B=9522972.866, C=45172981.25, D=54695954.11, E=1097958.046  fmt "$"#,##0
    F  entered values: F=49.81606928  fmt 0.0
[81]
    A  entered values: A=79
    B:E  entered values: B=20235139.96, C=186731344.3, D=206966484.3, E=2419545.252  fmt "$"#,##0
    F  entered values: F=85.53941453  fmt 0.0
[82]
    A  entered values: A=80
    B:E  entered values: B=25373687.98, C=157479943.9, D=182853631.8, E=3205813.293  fmt "$"#,##0
    F  entered values: F=57.03814138  fmt 0.0
[83]
    A  entered values: A=81
    B:E  entered values: B=8127631.121, C=137114421.1, D=145242052.2, E=2324016.162  fmt "$"#,##0
    F  entered values: F=62.49614549  fmt 0.0
[84]
    A  entered values: A=82
    B:E  entered values: B=4389193.366, C=39711959.24, D=44101152.6, E=2184838.851  fmt "$"#,##0
    F  entered values: F=20.18508257  fmt 0.0
[85]
    A  entered values: A=83
    B:E  entered values: B=5313155.628, C=25998779.05, D=31311934.67, E=2622497.77  fmt "$"#,##0
    F  entered values: F=11.93973739  fmt 0.0
[86]
    A  entered values: A=84
    B:E  entered values: B=5778355.807, C=77827107.97, D=83605463.78, E=1498142.848  fmt "$"#,##0
    F  entered values: F=55.80606941  fmt 0.0
[87]
    A  entered values: A=85
    B:E  entered values: B=6686276.915, C=46515226.08, D=53201502.99, E=4119650.227  fmt "$"#,##0
    F  entered values: F=12.91408252  fmt 0.0
[88]
    A  entered values: A=86
    B:E  entered values: B=26342982.73, C=97448469.89, D=123791452.6, E=1646641.157  fmt "$"#,##0
    F  entered values: F=75.17816015  fmt 0.0
[89]
    A  entered values: A=87
    B:E  entered values: B=17429514.56, C=17619163.5, D=35048678.06, E=2567410.187  fmt "$"#,##0
    F  entered values: F=13.65137454  fmt 0.0
[90]
    A  entered values: A=88
    B:E  entered values: B=28689605.31, C=314972976.9, D=343662582.2, E=2570778.838  fmt "$"#,##0
    F  entered values: F=133.6803373  fmt 0.0
[91]
    A  entered values: A=89
    B:E  entered values: B=17497339.69, C=135491592.7, D=152988932.3, E=1420796.649  fmt "$"#,##0
    F  entered values: F=107.6782751  fmt 0.0
[92]
    A  entered values: A=90
    B:E  entered values: B=24217654.57, C=257651538.7, D=281869193.3, E=3533743.65  fmt "$"#,##0
    F  entered values: F=79.76503708  fmt 0.0
[93]
    A  entered values: A=91
    B:E  entered values: B=23732402.77, C=116658825, D=140391227.8, E=2734871.517  fmt "$"#,##0
    F  entered values: F=51.33375623  fmt 0.0
[94]
    A  entered values: A=92
    B:E  entered values: B=8008334.05, C=69352355.02, D=77360689.07, E=3303230.867  fmt "$"#,##0
    F  entered values: F=23.41970398  fmt 0.0
[95]
    A  entered values: A=93
    B:E  entered values: B=2539924.614, C=6385329.78, D=8925254.394, E=2012212.545  fmt "$"#,##0
    F  entered values: F=4.435542565  fmt 0.0
[96]
    A  entered values: A=94
    B:E  entered values: B=11495907.3, C=105960886.8, D=117456794.1, E=2079286.058  fmt "$"#,##0
    F  entered values: F=56.48900192  fmt 0.0
[97]
    A  entered values: A=95
    B:E  entered values: B=15825255.09, C=50491941.49, D=66317196.58, E=1082804.733  fmt "$"#,##0
    F  entered values: F=61.24575798  fmt 0.0
[98]
    A  entered values: A=96
    B:E  entered values: B=37428666.33, C=235043555.9, D=272472222.2, E=1874510.926  fmt "$"#,##0
    F  entered values: F=145.3564332  fmt 0.0
[99]
    A  entered values: A=97
    B:E  entered values: B=18779458.79, C=222247840.6, D=241027299.4, E=2284325.865  fmt "$"#,##0
    F  entered values: F=105.513536  fmt 0.0
[100]
    A  entered values: A=98
    B:E  entered values: B=15416945.76, C=289087233, D=304504178.7, E=2085206.795  fmt "$"#,##0
    F  entered values: F=146.030686  fmt 0.0
[101]
    A  entered values: A=99
    B:E  entered values: B=10170675.09, C=100815433.3, D=110986108.3, E=1501038.556  fmt "$"#,##0
    F  entered values: F=73.9395453  fmt 0.0
[102]
    A  entered values: A=100
    B:E  entered values: B=40955802.39, C=199467915.8, D=240423718.2, E=3131539.432  fmt "$"#,##0
    F  entered values: F=76.77492919  fmt 0.0
[103]
    A  entered values: A=101
    B:E  entered values: B=31912200.31, C=175079196.5, D=206991396.8, E=3051415.953  fmt "$"#,##0
    F  entered values: F=67.83453976  fmt 0.0
[104]
    A  entered values: A=102
    B:E  entered values: B=14164516.28, C=103056767.5, D=117221283.8, E=2164662.636  fmt "$"#,##0
    F  entered values: F=54.15221839  fmt 0.0
[105]
    A  entered values: A=103
    B:E  entered values: B=5655668.776, C=40687734.83, D=46343403.61, E=1248296.702  fmt "$"#,##0
    F  entered values: F=37.12531127  fmt 0.0
[106]
    A  entered values: A=104
    B:E  entered values: B=35365849.13, C=268757768.5, D=304123617.6, E=2499521.712  fmt "$"#,##0
    F  entered values: F=121.6727249  fmt 0.0
[107]
    A  entered values: A=105
    B:E  entered values: B=23991574.11, C=131864461.3, D=155856035.4, E=4151128.694  fmt "$"#,##0
    F  entered values: F=37.54545978  fmt 0.0
[108]
    A  entered values: A=106
    B:E  entered values: B=21855853.33, C=207807375.5, D=229663228.8, E=4264856.349  fmt "$"#,##0
    F  entered values: F=53.85016751  fmt 0.0
[109]
    A  entered values: A=107
    B:E  entered values: B=24459746.75, C=108056145.8, D=132515892.5, E=2822126.304  fmt "$"#,##0
    F  entered values: F=46.956046  fmt 0.0
[110]
    A  entered values: A=108
    B:E  entered values: B=606642.8615, C=3098769.352, D=3705412.213, E=2577606.358  fmt "$"#,##0
    F  entered values: F=1.437539988  fmt 0.0
[111]
    A  entered values: A=109
    B:E  entered values: B=10276131.81, C=127099131.5, D=137375263.3, E=2550032.331  fmt "$"#,##0
    F  entered values: F=53.87196922  fmt 0.0
[112]
    A  entered values: A=110
    B:E  entered values: B=30914903.48, C=314680743.6, D=345595647.1, E=1523461.064  fmt "$"#,##0
    F  entered values: F=226.8490185  fmt 0.0
[113]
    A  entered values: A=111
    B:E  entered values: B=3853969.463, C=70903654.14, D=74757623.6, E=1260602.191  fmt "$"#,##0
    F  entered values: F=59.3031046  fmt 0.0
[114]
    A  entered values: A=112
    B:E  entered values: B=9717449.759, C=65210443.71, D=74927893.46, E=3944874.827  fmt "$"#,##0
    F  entered values: F=18.99373155  fmt 0.0
[115]
    A  entered values: A=113
    B:E  entered values: B=18262529.99, C=169069754.7, D=187332284.7, E=2795955.368  fmt "$"#,##0
    F  entered values: F=67.00117135  fmt 0.0
[116]
    A  entered values: A=114
    B:E  entered values: B=21789423.41, C=132342730.5, D=154132153.9, E=1603353.696  fmt "$"#,##0
    F  entered values: F=96.13109961  fmt 0.0
[117]
    A  entered values: A=115
    B:E  entered values: B=13497419.89, C=128124058.8, D=141621478.7, E=2158995.728  fmt "$"#,##0
    F  entered values: F=65.59599762  fmt 0.0
[118]
    A  entered values: A=116
    B:E  entered values: B=28543848.42, C=242623812.3, D=271167660.7, E=3212330.889  fmt "$"#,##0
    F  entered values: F=84.41461048  fmt 0.0
[119]
    A  entered values: A=117
    B:E  entered values: B=24944314.96, C=297713920.1, D=322658235.1, E=4711132.49  fmt "$"#,##0
    F  entered values: F=68.48846551  fmt 0.0
[120]
    A  entered values: A=118
    B:E  entered values: B=30025080.63, C=294673959.3, D=324699039.9, E=1531524.806  fmt "$"#,##0
    F  entered values: F=212.0103041  fmt 0.0
[121]
    A  entered values: A=119
    B:E  entered values: B=55663838.65, C=352565714.2, D=408229552.9, E=3374313.954  fmt "$"#,##0
    F  entered values: F=120.9814968  fmt 0.0
[122]
    A  entered values: A=120
    B:E  entered values: B=37804799.77, C=313930438.7, D=351735238.5, E=3309373.787  fmt "$"#,##0
    F  entered values: F=106.2845303  fmt 0.0
[123]
    A  entered values: A=121
    B:E  entered values: B=6602326.873, C=67483201.39, D=74085528.26, E=2311105.7  fmt "$"#,##0
    F  entered values: F=32.05631325  fmt 0.0
[124]
    A  entered values: A=122
    B:E  entered values: B=10316744.39, C=85679219.14, D=95995963.53, E=3329860.837  fmt "$"#,##0
    F  entered values: F=28.82882145  fmt 0.0
[125]
    A  entered values: A=123
    B:E  entered values: B=4371109.885, C=49627366.22, D=53998476.1, E=2363964.423  fmt "$"#,##0
    F  entered values: F=22.84233873  fmt 0.0
[126]
    A  entered values: A=124
    B:E  entered values: B=10709855.43, C=47183273.42, D=57893128.85, E=3656339.791  fmt "$"#,##0
    F  entered values: F=15.8336293  fmt 0.0
[127]
    A  entered values: A=125
    B:E  entered values: B=8924135.256, C=78055202.47, D=86979337.72, E=2427568.382  fmt "$"#,##0
    F  entered values: F=35.82981982  fmt 0.0
[128]
    A  entered values: A=126
    B:E  entered values: B=629677.4949, C=4349062.652, D=4978740.147, E=2343056.875  fmt "$"#,##0
    F  entered values: F=2.124890863  fmt 0.0
[129]
    A  entered values: A=127
    B:E  entered values: B=5188114.867, C=58805653.89, D=63993768.76, E=1927745.406  fmt "$"#,##0
    F  entered values: F=33.19617236  fmt 0.0
[130]
    A  entered values: A=128
    B:E  entered values: B=13274680.71, C=121657215.4, D=134931896.1, E=1910373.584  fmt "$"#,##0
    F  entered values: F=70.63115678  fmt 0.0
[131]
    A  entered values: A=129
    B:E  entered values: B=28580273.66, C=236998126.5, D=265578400.1, E=2150868.48  fmt "$"#,##0
    F  entered values: F=123.4749603  fmt 0.0
[132]
    A  entered values: A=130
    B:E  entered values: B=46974708.56, C=675085679, D=722060387.6, E=4466221.016  fmt "$"#,##0
    F  entered values: F=161.671441  fmt 0.0
[133]
    A  entered values: A=131
    B:E  entered values: B=5294912.471, C=64200031.56, D=69494944.03, E=3740059.977  fmt "$"#,##0
    F  entered values: F=18.58123786  fmt 0.0
[134]
    A  entered values: A=132
    B:E  entered values: B=19923001.3, C=118149294.3, D=138072295.6, E=1642457.682  fmt "$"#,##0
    F  entered values: F=84.06444632  fmt 0.0
[135]
    A  entered values: A=133
    B:E  entered values: B=19897378.82, C=101083006.5, D=120980385.3, E=1294486.052  fmt "$"#,##0
    F  entered values: F=93.45823779  fmt 0.0
[136]
    A  entered values: A=134
    B:E  entered values: B=9672157.599, C=87297993.66, D=96970151.25, E=2333285.087  fmt "$"#,##0
    F  entered values: F=41.55949558  fmt 0.0
[137]
    A  entered values: A=135
    B:E  entered values: B=8362690.789, C=99733299.79, D=108095990.6, E=2175061.539  fmt "$"#,##0
    F  entered values: F=49.69789987  fmt 0.0
[138]
    A  entered values: A=136
    B:E  entered values: B=8102571.879, C=50940826.18, D=59043398.06, E=3896857.534  fmt "$"#,##0
    F  entered values: F=15.15154135  fmt 0.0
[139]
    A  entered values: A=137
    B:E  entered values: B=3655721.099, C=67510911.19, D=71166632.29, E=1807217.979  fmt "$"#,##0
    F  entered values: F=39.37910818  fmt 0.0
[140]
    A  entered values: A=138
    B:E  entered values: B=41198908.96, C=473217920.4, D=514416829.4, E=4419972.53  fmt "$"#,##0
    F  entered values: F=116.3846214  fmt 0.0
[141]
    A  entered values: A=139
    B:E  entered values: B=8144044.572, C=50413462.73, D=58557507.3, E=1775247.274  fmt "$"#,##0
    F  entered values: F=32.98554975  fmt 0.0
[142]
    A  entered values: A=140
    B:E  entered values: B=44516358.28, C=248952360.2, D=293468718.4, E=1455598.088  fmt "$"#,##0
    F  entered values: F=201.613839  fmt 0.0
[143]
    A  entered values: A=141
    B:E  entered values: B=17358627.14, C=103052763.8, D=120411390.9, E=3626597.859  fmt "$"#,##0
    F  entered values: F=33.20230023  fmt 0.0
[144]
    A  entered values: A=142
    B:E  entered values: B=16866098.46, C=76755563.3, D=93621661.75, E=3808538.287  fmt "$"#,##0
    F  entered values: F=24.58204557  fmt 0.0
[145]
    A  entered values: A=143
    B:E  entered values: B=13609002.5, C=111318050.8, D=124927053.3, E=2264111.115  fmt "$"#,##0
    F  entered values: F=55.17708582  fmt 0.0
[146]
    A  entered values: A=144
    B:E  entered values: B=18267721.17, C=160829592, D=179097313.2, E=2904811.025  fmt "$"#,##0
    F  entered values: F=61.65540947  fmt 0.0
[147]
    A  entered values: A=145
    B:E  entered values: B=9270046.248, C=89162949.75, D=98432996, E=2224259.995  fmt "$"#,##0
    F  entered values: F=44.25426715  fmt 0.0
[148]
    A  entered values: A=146
    B:E  entered values: B=21498483.94, C=116969722, D=138468205.9, E=2681369.702  fmt "$"#,##0
    F  entered values: F=51.64084827  fmt 0.0
[149]
    A  entered values: A=147
    B:E  entered values: B=7954017.228, C=59930790.1, D=67884807.33, E=3850808.827  fmt "$"#,##0
    F  entered values: F=17.62871396  fmt 0.0
[150]
    A  entered values: A=148
    B:E  entered values: B=6115787.739, C=44111658.46, D=50227446.2, E=3770540.99  fmt "$"#,##0
    F  entered values: F=13.32101848  fmt 0.0
[151]
    A  entered values: A=149
    B:E  entered values: B=2678839.372, C=34411261.32, D=37090100.69, E=1517797.257  fmt "$"#,##0
    F  entered values: F=24.43679518  fmt 0.0
[152]
    A  entered values: A=150
    B:E  entered values: B=10755984.98, C=121691808.3, D=132447793.3, E=3646397.601  fmt "$"#,##0
    F  entered values: F=36.32291587  fmt 0.0
[153]
    A  entered values: A=151
    B:E  entered values: B=18887171.43, C=137884410, D=156771581.5, E=2336176.366  fmt "$"#,##0
    F  entered values: F=67.10605574  fmt 0.0
[154]
    A  entered values: A=152
    B:E  entered values: B=3223681.573, C=28061852.12, D=31285533.7, E=2053792.869  fmt "$"#,##0
    F  entered values: F=15.23305206  fmt 0.0
[155]
    A  entered values: A=153
    B:E  entered values: B=1700988.252, C=7723117.749, D=9424106.001, E=1360155.432  fmt "$"#,##0
    F  entered values: F=6.928697837  fmt 0.0
[156]
    A  entered values: A=154
    B:E  entered values: B=1239919.959, C=9716932.568, D=10956852.53, E=3657523.277  fmt "$"#,##0
    F  entered values: F=2.995702746  fmt 0.0
[157]
    A  entered values: A=155
    B:E  entered values: B=17444224.25, C=164661917.1, D=182106141.3, E=1902962.07  fmt "$"#,##0
    F  entered values: F=95.69614876  fmt 0.0
[158]
    A  entered values: A=156
    B:E  entered values: B=37379046.49, C=221831247.6, D=259210294, E=2733566.734  fmt "$"#,##0
    F  entered values: F=94.82493727  fmt 0.0
[159]
    A  entered values: A=157
    B:E  entered values: B=12311787.78, C=148824428.8, D=161136216.6, E=2666070.157  fmt "$"#,##0
    F  entered values: F=60.43960102  fmt 0.0
[160]
    A  entered values: A=158
    B:E  entered values: B=15882693.78, C=126182446.2, D=142065140, E=2342168.326  fmt "$"#,##0
    F  entered values: F=60.65539286  fmt 0.0
[161]
    A  entered values: A=159
    B:E  entered values: B=27120560.96, C=222573248.9, D=249693809.9, E=1597641.483  fmt "$"#,##0
    F  entered values: F=156.2890126  fmt 0.0
[162]
    A  entered values: A=160
    B:E  entered values: B=-5590204.967, C=-21624590.46, D=-27214795.43, E=5694559.003  fmt "$"#,##0
    F  entered values: F=-4.779087444  fmt 0.0
[163]
    A  entered values: A=161
    B:E  entered values: B=18247004.46, C=101843484.2, D=120090488.7, E=1637283.515  fmt "$"#,##0
    F  entered values: F=73.34739989  fmt 0.0
[164]
    A  entered values: A=162
    B:E  entered values: B=19783921.15, C=72163478.44, D=91947399.6, E=1321106.823  fmt "$"#,##0
    F  entered values: F=69.59876221  fmt 0.0
[165]
    A  entered values: A=163
    B:E  entered values: B=32582202.9, C=417396193.8, D=449978396.7, E=3747337.859  fmt "$"#,##0
    F  entered values: F=120.079484  fmt 0.0
[166]
    A  entered values: A=164
    B:E  entered values: B=10248848.84, C=89373260.04, D=99622108.89, E=3335646.492  fmt "$"#,##0
    F  entered values: F=29.86590729  fmt 0.0
[167]
    A  entered values: A=165
    B:E  entered values: B=7219887.473, C=73029059.88, D=80248947.35, E=1576827.072  fmt "$"#,##0
    F  entered values: F=50.89267477  fmt 0.0
[168]
    A  entered values: A=166
    B:E  entered values: B=19852581.97, C=212120474.3, D=231973056.3, E=1571895.43  fmt "$"#,##0
    F  entered values: F=147.5753742  fmt 0.0
[169]
    A  entered values: A=167
    B:E  entered values: B=9882507.893, C=51125377.59, D=61007885.48, E=1976192.181  fmt "$"#,##0
    F  entered values: F=30.87143349  fmt 0.0
[170]
    A  entered values: A=168
    B:E  entered values: B=11327824.12, C=82455704.59, D=93783528.71, E=3735905.782  fmt "$"#,##0
    F  entered values: F=25.10329065  fmt 0.0
[171]
    A  entered values: A=169
    B:E  entered values: B=17264768.17, C=127611241.3, D=144876009.4, E=4148952.779  fmt "$"#,##0
    F  entered values: F=34.91869326  fmt 0.0
[172]
    A  entered values: A=170
    B:E  entered values: B=6561289.583, C=91998765.86, D=98560055.44, E=2648007.445  fmt "$"#,##0
    F  entered values: F=37.2204601  fmt 0.0
[173]
    A  entered values: A=171
    B:E  entered values: B=12915246.93, C=245237712, D=258152959, E=1989946.293  fmt "$"#,##0
    F  entered values: F=129.7286062  fmt 0.0
[174]
    A  entered values: A=172
    B:E  entered values: B=9358129.163, C=70304069.66, D=79662198.82, E=1455834.001  fmt "$"#,##0
    F  entered values: F=54.71928721  fmt 0.0
[175]
    A  entered values: A=173
    B:E  entered values: B=5479609.83, C=23868753.29, D=29348363.12, E=1615789.923  fmt "$"#,##0
    F  entered values: F=18.16347701  fmt 0.0
[176]
    A  entered values: A=174
    B:E  entered values: B=12057079.05, C=93312460.71, D=105369539.8, E=2490750.702  fmt "$"#,##0
    F  entered values: F=42.30433005  fmt 0.0
[177]
    A  entered values: A=175
    B:E  entered values: B=91930222.81, C=254316666.7, D=346246889.5, E=3823708.205  fmt "$"#,##0
    F  entered values: F=90.55264445  fmt 0.0
[178]
    A  entered values: A=176
    B:E  entered values: B=74950398.85, C=620988247.2, D=695938646.1, E=5830323.186  fmt "$"#,##0
    F  entered values: F=119.3653635  fmt 0.0
[179]
    A  entered values: A=177
    B:E  entered values: B=9528163.801, C=104314080.5, D=113842244.3, E=1875434.382  fmt "$"#,##0
    F  entered values: F=60.70180081  fmt 0.0
[180]
    A  entered values: A=178
    B:E  entered values: B=3745674.617, C=95677937.69, D=99423612.31, E=3265108.575  fmt "$"#,##0
    F  entered values: F=30.45032348  fmt 0.0
[181]
    A  entered values: A=179
    B:E  entered values: B=11315176.46, C=110171439, D=121486615.5, E=1209162.429  fmt "$"#,##0
    F  entered values: F=100.4717088  fmt 0.0
[182]
    A  entered values: A=180
    B:E  entered values: B=44735330.3, C=298809595.6, D=343544925.9, E=3502811.338  fmt "$"#,##0
    F  entered values: F=98.07691386  fmt 0.0
[183]
    A  entered values: A=181
    B:E  entered values: B=21189846.31, C=249491749.8, D=270681596.1, E=2511523.447  fmt "$"#,##0
    F  entered values: F=107.7758587  fmt 0.0
[184]
    A  entered values: A=182
    B:E  entered values: B=4184142.105, C=50708867.47, D=54893009.58, E=2415993.934  fmt "$"#,##0
    F  entered values: F=22.72067359  fmt 0.0
[185]
    A  entered values: A=183
    B:E  entered values: B=17344701.9, C=125169266.3, D=142513968.2, E=2902005.223  fmt "$"#,##0
    F  entered values: F=49.10879106  fmt 0.0
[186]
    A  entered values: A=184
    B:E  entered values: B=19852748.59, C=313133206.7, D=332985955.3, E=2692433.078  fmt "$"#,##0
    F  entered values: F=123.6747379  fmt 0.0
[187]
    A  entered values: A=185
    B:E  entered values: B=20054844.5, C=138617436.5, D=158672281, E=1570002.623  fmt "$"#,##0
    F  entered values: F=101.0649783  fmt 0.0
[188]
    A  entered values: A=186
    B:E  entered values: B=7837225.958, C=93761222.33, D=101598448.3, E=2074391.864  fmt "$"#,##0
    F  entered values: F=48.97746181  fmt 0.0
[189]
    A  entered values: A=187
    B:E  entered values: B=34599724.07, C=232145931.2, D=266745655.2, E=4373069.402  fmt "$"#,##0
    F  entered values: F=60.99735236  fmt 0.0
[190]
    A  entered values: A=188
    B:E  entered values: B=67596192.12, C=566263923, D=633860115.1, E=1241465.753  fmt "$"#,##0
    F  entered values: F=510.5739835  fmt 0.0
[191]
    A  entered values: A=189
    B:E  entered values: B=56067173.9, C=436167429.6, D=492234603.5, E=4005276.302  fmt "$"#,##0
    F  entered values: F=122.896541  fmt 0.0
[192]
    A  entered values: A=190
    B:E  entered values: B=7964844.83, C=92559221.68, D=100524066.5, E=2492407.601  fmt "$"#,##0
    F  entered values: F=40.33211361  fmt 0.0
[193]
    A  entered values: A=191
    B:E  entered values: B=16340600.69, C=165491126.8, D=181831727.5, E=1922311.313  fmt "$"#,##0
    F  entered values: F=94.5901563  fmt 0.0
[194]
    A  entered values: A=192
    B:E  entered values: B=17921861.01, C=101571895, D=119493756.1, E=3144616.972  fmt "$"#,##0
    F  entered values: F=37.99946292  fmt 0.0
[195]
    A  entered values: A=193
    B:E  entered values: B=36728323.73, C=288740827.1, D=325469150.9, E=2971921.096  fmt "$"#,##0
    F  entered values: F=109.5147349  fmt 0.0
[196]
    A  entered values: A=194
    B:E  entered values: B=8001202.891, C=40202692.04, D=48203894.94, E=2186576.682  fmt "$"#,##0
    F  entered values: F=22.04537134  fmt 0.0
[197]
    A  entered values: A=195
    B:E  entered values: B=4618775.381, C=46303193.29, D=50921968.67, E=1917493.378  fmt "$"#,##0
    F  entered values: F=26.55652909  fmt 0.0
[198]
    A  entered values: A=196
    B:E  entered values: B=33297233.06, C=261639331.7, D=294936564.8, E=2070167.191  fmt "$"#,##0
    F  entered values: F=142.4699251  fmt 0.0
[199]
    A  entered values: A=197
    B:E  entered values: B=27122463.97, C=196202938.6, D=223325402.6, E=1875927.562  fmt "$"#,##0
    F  entered values: F=119.0479884  fmt 0.0
[200]
    A  entered values: A=198
    B:E  entered values: B=14928337.97, C=156665174.1, D=171593512.1, E=1649842.969  fmt "$"#,##0
    F  entered values: F=104.0059662  fmt 0.0
[201]
    A  entered values: A=199
    B:E  entered values: B=4848322.798, C=49100404.2, D=53948727, E=1493252.429  fmt "$"#,##0
    F  entered values: F=36.12833702  fmt 0.0
[202]
    A  entered values: A=200
    B:E  entered values: B=20655151.61, C=246258474.7, D=266913626.3, E=3194522.443  fmt "$"#,##0
    F  entered values: F=83.55352984  fmt 0.0
[203]
    A  entered values: A=201
    B:E  entered values: B=40128784.53, C=269692536.2, D=309821320.8, E=2666699.605  fmt "$"#,##0
    F  entered values: F=116.1815602  fmt 0.0
[204]
    A  entered values: A=202
    B:E  entered values: B=43975118.15, C=371944958.4, D=415920076.6, E=1474848.277  fmt "$"#,##0
    F  entered values: F=282.0087212  fmt 0.0
[205]
    A  entered values: A=203
    B:E  entered values: B=12862642.06, C=120013217.5, D=132875859.5, E=1883518.895  fmt "$"#,##0
    F  entered values: F=70.54660291  fmt 0.0
[206]
    A  entered values: A=204
    B:E  entered values: B=13200467.97, C=78556906.05, D=91757374.01, E=1266055.024  fmt "$"#,##0
    F  entered values: F=72.47502853  fmt 0.0
[207]
    A  entered values: A=205
    B:E  entered values: B=21183257.33, C=127091851.9, D=148275109.2, E=2984277.116  fmt "$"#,##0
    F  entered values: F=49.68543585  fmt 0.0
[208]
    A  entered values: A=206
    B:E  entered values: B=26543066.22, C=232243490, D=258786556.2, E=1328511.508  fmt "$"#,##0
    F  entered values: F=194.7943654  fmt 0.0
[209]
    A  entered values: A=207
    B:E  entered values: B=8690592.254, C=105141084.3, D=113831676.6, E=2308460.427  fmt "$"#,##0
    F  entered values: F=49.31064673  fmt 0.0
[210]
    A  entered values: A=208
    B:E  entered values: B=19638874.8, C=248063667.1, D=267702541.9, E=3675690.536  fmt "$"#,##0
    F  entered values: F=72.83054416  fmt 0.0
[211]
    A  entered values: A=209
    B:E  entered values: B=25056153.66, C=181799957.4, D=206856111.1, E=3862025.538  fmt "$"#,##0
    F  entered values: F=53.56155962  fmt 0.0
[212]
    A  entered values: A=210
    B:E  entered values: B=23561098.73, C=137182472, D=160743570.7, E=2578119.751  fmt "$"#,##0
    F  entered values: F=62.34914831  fmt 0.0
[213]
    A  entered values: A=211
    B:E  entered values: B=47797855.47, C=329840474.2, D=377638329.7, E=1851052.09  fmt "$"#,##0
    F  entered values: F=204.0128054  fmt 0.0
[214]
    A  entered values: A=212
    B:E  entered values: B=39746547.95, C=120292290.2, D=160038838.1, E=2824887.741  fmt "$"#,##0
    F  entered values: F=56.6531674  fmt 0.0
[215]
    A  entered values: A=213
    B:E  entered values: B=13088839.1, C=54276120.27, D=67364959.37, E=2933473.826  fmt "$"#,##0
    F  entered values: F=22.96422718  fmt 0.0
[216]
    A  entered values: A=214
    B:E  entered values: B=5780707.663, C=73907498.27, D=79688205.94, E=1867391.001  fmt "$"#,##0
    F  entered values: F=42.67355144  fmt 0.0
[217]
    A  entered values: A=215
    B:E  entered values: B=7263725.951, C=49260207.42, D=56523933.37, E=1231231.795  fmt "$"#,##0
    F  entered values: F=45.90844193  fmt 0.0
[218]
    A  entered values: A=216
    B:E  entered values: B=7907569.55, C=64580786.21, D=72488355.76, E=3280708.144  fmt "$"#,##0
    F  entered values: F=22.09533813  fmt 0.0
[219]
    A  entered values: A=217
    B:E  entered values: B=22322042.98, C=172893459.8, D=195215502.7, E=7469668.517  fmt "$"#,##0
    F  entered values: F=26.13442649  fmt 0.0
[220]
    A  entered values: A=218
    B:E  entered values: B=17686631.09, C=169185028.7, D=186871659.8, E=4513196.105  fmt "$"#,##0
    F  entered values: F=41.40561489  fmt 0.0
[221]
    A  entered values: A=219
    B:E  entered values: B=7052638.701, C=44952894.22, D=52005532.92, E=2048952.585  fmt "$"#,##0
    F  entered values: F=25.38152093  fmt 0.0
[222]
    A  entered values: A=220
    B:E  entered values: B=9250475.781, C=164745785.4, D=173996261.2, E=2641891.889  fmt "$"#,##0
    F  entered values: F=65.86047745  fmt 0.0
[223]
    A  entered values: A=221
    B:E  entered values: B=15092418.41, C=164870420.4, D=179962838.8, E=2391269.511  fmt "$"#,##0
    F  entered values: F=75.25828351  fmt 0.0
[224]
    A  entered values: A=222
    B:E  entered values: B=24803260.11, C=253164193.6, D=277967453.7, E=2975977.104  fmt "$"#,##0
    F  entered values: F=93.40376085  fmt 0.0
[225]
    A  entered values: A=223
    B:E  entered values: B=18501080.77, C=126527396.2, D=145028476.9, E=1905155.259  fmt "$"#,##0
    F  entered values: F=76.12422989  fmt 0.0
[226]
    A  entered values: A=224
    B:E  entered values: B=24773305.2, C=175976344.4, D=200749649.6, E=1873966.762  fmt "$"#,##0
    F  entered values: F=107.1255124  fmt 0.0
[227]
    A  entered values: A=225
    B:E  entered values: B=10587194.06, C=61763510.39, D=72350704.45, E=4210288.235  fmt "$"#,##0
    F  entered values: F=17.18426398  fmt 0.0
[228]
    A  entered values: A=226
    B:E  entered values: B=12326120.26, C=68632328.07, D=80958448.34, E=1881838.651  fmt "$"#,##0
    F  entered values: F=43.02092971  fmt 0.0
[229]
    A  entered values: A=227
    B:E  entered values: B=11430563.27, C=104068658.3, D=115499221.6, E=1487262.33  fmt "$"#,##0
    F  entered values: F=77.65894374  fmt 0.0
[230]
    A  entered values: A=228
    B:E  entered values: B=14109331.71, C=100006189.3, D=114115521, E=951339.0716  fmt "$"#,##0
    F  entered values: F=119.9525221  fmt 0.0
[231]
    A  entered values: A=229
    B:E  entered values: B=28213260.34, C=192630018.4, D=220843278.7, E=4581252.466  fmt "$"#,##0
    F  entered values: F=48.2058739  fmt 0.0
[232]
    A  entered values: A=230
    B:E  entered values: B=35154923.75, C=343503233.5, D=378658157.2, E=3249939.894  fmt "$"#,##0
    F  entered values: F=116.512357  fmt 0.0
[233]
    A  entered values: A=231
    B:E  entered values: B=21413114.75, C=153344301.4, D=174757416.1, E=3506450.451  fmt "$"#,##0
    F  entered values: F=49.83883804  fmt 0.0
[234]
    A  entered values: A=232
    B:E  entered values: B=49038557.83, C=328329901.3, D=377368459.1, E=4138206.8  fmt "$"#,##0
    F  entered values: F=91.19130033  fmt 0.0
[235]
    A  entered values: A=233
    B:E  entered values: B=8966284.268, C=78653118.7, D=87619402.96, E=2789989.182  fmt "$"#,##0
    F  entered values: F=31.4049257  fmt 0.0
[236]
    A  entered values: A=234
    B:E  entered values: B=13588820.21, C=118825720.7, D=132414540.9, E=4247529.271  fmt "$"#,##0
    F  entered values: F=31.17448578  fmt 0.0
[237]
    A  entered values: A=235
    B:E  entered values: B=19290081.29, C=183544098, D=202834179.3, E=2016551.661  fmt "$"#,##0
    F  entered values: F=100.584668  fmt 0.0
[238]
    A  entered values: A=236
    B:E  entered values: B=6248868.062, C=41119052.56, D=47367920.62, E=1117775.977  fmt "$"#,##0
    F  entered values: F=42.37693562  fmt 0.0
[239]
    A  entered values: A=237
    B:E  entered values: B=39451950.5, C=202402588.9, D=241854539.4, E=1854360.913  fmt "$"#,##0
    F  entered values: F=130.4247397  fmt 0.0
[240]
    A  entered values: A=238
    B:E  entered values: B=21089023.38, C=276861284.6, D=297950308, E=3947327.727  fmt "$"#,##0
    F  entered values: F=75.48152284  fmt 0.0
[241]
    A  entered values: A=239
    B:E  entered values: B=38650231.27, C=211565935.4, D=250216166.6, E=2670559.515  fmt "$"#,##0
    F  entered values: F=93.69428587  fmt 0.0
[242]
    A  entered values: A=240
    B:E  entered values: B=4586241.233, C=42196245.5, D=46782486.73, E=1143459.558  fmt "$"#,##0
    F  entered values: F=40.91311005  fmt 0.0
[243]
    A  entered values: A=241
    B:E  entered values: B=20087782.41, C=169790433.6, D=189878216, E=3307677.663  fmt "$"#,##0
    F  entered values: F=57.40529621  fmt 0.0
[244]
    A  entered values: A=242
    B:E  entered values: B=6881278.815, C=73581962.34, D=80463241.15, E=5454454.147  fmt "$"#,##0
    F  entered values: F=14.75184115  fmt 0.0
[245]
    A  entered values: A=243
    B:E  entered values: B=1341032.626, C=7603107.517, D=8944140.143, E=1655030.213  fmt "$"#,##0
    F  entered values: F=5.40421563  fmt 0.0
[246]
    A  entered values: A=244
    B:E  entered values: B=23815590.13, C=196980643.2, D=220796233.3, E=2385391.658  fmt "$"#,##0
    F  entered values: F=92.56183678  fmt 0.0
[247]
    A  entered values: A=245
    B:E  entered values: B=38568218.17, C=307092215.8, D=345660434, E=2736342.375  fmt "$"#,##0
    F  entered values: F=126.3220703  fmt 0.0
[248]
    A  entered values: A=246
    B:E  entered values: B=22573568.12, C=207207384.2, D=229780952.3, E=5909146.556  fmt "$"#,##0
    F  entered values: F=38.88564112  fmt 0.0
[249]
    A  entered values: A=247
    B:E  entered values: B=26853204.07, C=102883409.9, D=129736613.9, E=1814411.726  fmt "$"#,##0
    F  entered values: F=71.50340358  fmt 0.0
[250]
    A  entered values: A=248
    B:E  entered values: B=12466708.98, C=99885596.75, D=112352305.7, E=2654047.516  fmt "$"#,##0
    F  entered values: F=42.33243944  fmt 0.0
[251]
    A  entered values: A=249
    B:E  entered values: B=16818000.09, C=113056979.8, D=129874979.9, E=1301495.832  fmt "$"#,##0
    F  entered values: F=99.78900942  fmt 0.0
[252]
    A  entered values: A=250
    B:E  entered values: B=5134461.085, C=23915340.06, D=29049801.14, E=1233299.965  fmt "$"#,##0
    F  entered values: F=23.5545301  fmt 0.0
[253]
    A  entered values: A=251
    B:E  entered values: B=10375020.47, C=93605229.97, D=103980250.4, E=1853322.605  fmt "$"#,##0
    F  entered values: F=56.10477644  fmt 0.0
[254]
    A  entered values: A=252
    B:E  entered values: B=4388873.443, C=67239801.32, D=71628674.76, E=2724862.771  fmt "$"#,##0
    F  entered values: F=26.28707601  fmt 0.0
[255]
    A  entered values: A=253
    B:E  entered values: B=4957844.535, C=49803720.06, D=54761564.59, E=2310178.939  fmt "$"#,##0
    F  entered values: F=23.7044688  fmt 0.0
[256]
    A  entered values: A=254
    B:E  entered values: B=4718037.635, C=37621898.53, D=42339936.17, E=1686354.466  fmt "$"#,##0
    F  entered values: F=25.10737631  fmt 0.0
[257]
    A  entered values: A=255
    B:E  entered values: B=2541137.872, C=25246829.56, D=27787967.44, E=3555242.206  fmt "$"#,##0
    F  entered values: F=7.816054667  fmt 0.0
[258]
    A  entered values: A=256
    B:E  entered values: B=5613813.302, C=21056486.46, D=26670299.76, E=1325793.289  fmt "$"#,##0
    F  entered values: F=20.11648421  fmt 0.0
[259]
    A  entered values: A=257
    B:E  entered values: B=2546481.882, C=49781655.19, D=52328137.07, E=1768791.527  fmt "$"#,##0
    F  entered values: F=29.58411791  fmt 0.0
[260]
    A  entered values: A=258
    B:E  entered values: B=10810171.6, C=71268323.26, D=82078494.86, E=1387939.706  fmt "$"#,##0
    F  entered values: F=59.13693115  fmt 0.0
[261]
    A  entered values: A=259
    B:E  entered values: B=23261750.66, C=330321531.4, D=353583282, E=3214076.817  fmt "$"#,##0
    F  entered values: F=110.0108374  fmt 0.0
[262]
    A  entered values: A=260
    B:E  entered values: B=2110776.864, C=29929990.26, D=32040767.13, E=1201102.019  fmt "$"#,##0
    F  entered values: F=26.67614126  fmt 0.0
[263]
    A  entered values: A=261
    B:E  entered values: B=6261660.79, C=58567324.84, D=64828985.63, E=1635685.924  fmt "$"#,##0
    F  entered values: F=39.63412823  fmt 0.0
[264]
    A  entered values: A=262
    B:E  entered values: B=15610739.86, C=100128342.2, D=115739082.1, E=1779610.989  fmt "$"#,##0
    F  entered values: F=65.0361696  fmt 0.0
[265]
    A  entered values: A=263
    B:E  entered values: B=21477026.5, C=101836607.2, D=123313633.7, E=2592186.965  fmt "$"#,##0
    F  entered values: F=47.57127297  fmt 0.0
[266]
    A  entered values: A=264
    B:E  entered values: B=8861392.086, C=118275846, D=127137238.1, E=2606091.945  fmt "$"#,##0
    F  entered values: F=48.7846326  fmt 0.0
[267]
    A  entered values: A=265
    B:E  entered values: B=1935793.074, C=21550118.08, D=23485911.16, E=2035918.448  fmt "$"#,##0
    F  entered values: F=11.53578189  fmt 0.0
[268]
    A  entered values: A=266
    B:E  entered values: B=10309482.36, C=126687919.1, D=136997401.4, E=1432140.788  fmt "$"#,##0
    F  entered values: F=95.65917164  fmt 0.0
[269]
    A  entered values: A=267
    B:E  entered values: B=54903831.33, C=482436051.4, D=537339882.7, E=2892274.922  fmt "$"#,##0
    F  entered values: F=185.7845112  fmt 0.0
[270]
    A  entered values: A=268
    B:E  entered values: B=24788204.75, C=229882906.3, D=254671111, E=2309125.491  fmt "$"#,##0
    F  entered values: F=110.2889869  fmt 0.0
[271]
    A  entered values: A=269
    B:E  entered values: B=14799833.59, C=146289765.6, D=161089599.2, E=2287162.991  fmt "$"#,##0
    F  entered values: F=70.43205922  fmt 0.0
[272]
    A  entered values: A=270
    B:E  entered values: B=65378823.44, C=746696187.1, D=812075010.6, E=3543745.607  fmt "$"#,##0
    F  entered values: F=229.1572536  fmt 0.0
[273]
    A  entered values: A=271
    B:E  entered values: B=41612292.92, C=248311056.1, D=289923349.1, E=1156843.357  fmt "$"#,##0
    F  entered values: F=250.6159086  fmt 0.0
[274]
    A  entered values: A=272
    B:E  entered values: B=19298846.36, C=134477821.6, D=153776668, E=3616301.314  fmt "$"#,##0
    F  entered values: F=42.52319003  fmt 0.0
[275]
    A  entered values: A=273
    B:E  entered values: B=7852729.466, C=65630147.68, D=73482877.15, E=1918484.818  fmt "$"#,##0
    F  entered values: F=38.30255859  fmt 0.0
[276]
    A  entered values: A=274
    B:E  entered values: B=25611037.56, C=144220408.9, D=169831446.4, E=2168258.975  fmt "$"#,##0
    F  entered values: F=78.3261817  fmt 0.0
[277]
    A  entered values: A=275
    B:E  entered values: B=8841851.514, C=33492181.3, D=42334032.81, E=1522478.284  fmt "$"#,##0
    F  entered values: F=27.80600107  fmt 0.0
[278]
    A  entered values: A=276
    B:E  entered values: B=32084153.84, C=243376516.4, D=275460670.3, E=3225583.62  fmt "$"#,##0
    F  entered values: F=85.39870695  fmt 0.0
[279]
    A  entered values: A=277
    B:E  entered values: B=49271779.69, C=197484972.5, D=246756752.2, E=2913907.805  fmt "$"#,##0
    F  entered values: F=84.68241572  fmt 0.0
[280]
    A  entered values: A=278
    B:E  entered values: B=17364645.62, C=239305842.3, D=256670487.9, E=1902393.353  fmt "$"#,##0
    F  entered values: F=134.9197775  fmt 0.0
[281]
    A  entered values: A=279
    B:E  entered values: B=5123200.301, C=70468654.64, D=75591854.95, E=2243647.549  fmt "$"#,##0
    F  entered values: F=33.69150157  fmt 0.0
[282]
    A  entered values: A=280
    B:E  entered values: B=1749723.093, C=10395240.42, D=12144963.51, E=3179185.091  fmt "$"#,##0
    F  entered values: F=3.820149869  fmt 0.0
[283]
    A  entered values: A=281
    B:E  entered values: B=9851135.058, C=77606806.33, D=87457941.39, E=1730246.596  fmt "$"#,##0
    F  entered values: F=50.54651838  fmt 0.0
[284]
    A  entered values: A=282
    B:E  entered values: B=10052813.54, C=99337992.94, D=109390806.5, E=3597860.792  fmt "$"#,##0
    F  entered values: F=30.40440217  fmt 0.0
[285]
    A  entered values: A=283
    B:E  entered values: B=16207299.32, C=79071022.58, D=95278321.89, E=1105884.248  fmt "$"#,##0
    F  entered values: F=86.15578173  fmt 0.0
[286]
    A  entered values: A=284
    B:E  entered values: B=86344865.21, C=467144524.9, D=553489390.1, E=4333823.961  fmt "$"#,##0
    F  entered values: F=127.7138608  fmt 0.0
[287]
    A  entered values: A=285
    B:E  entered values: B=7831255.348, C=59248076.78, D=67079332.13, E=3174879.519  fmt "$"#,##0
    F  entered values: F=21.12815045  fmt 0.0
[288]
    A  entered values: A=286
    B:E  entered values: B=4038183.72, C=23304143.13, D=27342326.85, E=1697640.399  fmt "$"#,##0
    F  entered values: F=16.10607692  fmt 0.0
[289]
    A  entered values: A=287
    B:E  entered values: B=10079446.74, C=96630138.53, D=106709585.3, E=2596893.698  fmt "$"#,##0
    F  entered values: F=41.09124118  fmt 0.0
[290]
    A  entered values: A=288
    B:E  entered values: B=9152822.769, C=47967451.58, D=57120274.35, E=1727547.43  fmt "$"#,##0
    F  entered values: F=33.06437402  fmt 0.0
[291]
    A  entered values: A=289
    B:E  entered values: B=9643281.141, C=128286118.1, D=137929399.3, E=5787380.404  fmt "$"#,##0
    F  entered values: F=23.8327861  fmt 0.0
[292]
    A  entered values: A=290
    B:E  entered values: B=2313198.253, C=12755857.95, D=15069056.2, E=1261221.8  fmt "$"#,##0
    F  entered values: F=11.94798267  fmt 0.0
[293]
    A  entered values: A=291
    B:E  entered values: B=37333430.39, C=400152427.5, D=437485857.9, E=3822416.645  fmt "$"#,##0
    F  entered values: F=114.4526875  fmt 0.0
[294]
    A  entered values: A=292
    B:E  entered values: B=32928824.71, C=266317510.1, D=299246334.8, E=2725714.182  fmt "$"#,##0
    F  entered values: F=109.7863954  fmt 0.0
[295]
    A  entered values: A=293
    B:E  entered values: B=3645310.476, C=65607436.62, D=69252747.09, E=1185618.14  fmt "$"#,##0
    F  entered values: F=58.41066763  fmt 0.0
[296]
    A  entered values: A=294
    B:E  entered values: B=5056131.074, C=53784549.96, D=58840681.03, E=3662725.954  fmt "$"#,##0
    F  entered values: F=16.06472386  fmt 0.0
[297]
    A  entered values: A=295
    B:E  entered values: B=2589176.207, C=18910265.78, D=21499441.98, E=2363998.199  fmt "$"#,##0
    F  entered values: F=9.094525532  fmt 0.0
[298]
    A  entered values: A=296
    B:E  entered values: B=12669501.53, C=56860012.74, D=69529514.28, E=5740697.852  fmt "$"#,##0
    F  entered values: F=12.1116833  fmt 0.0
[299]
    A  entered values: A=297
    B:E  entered values: B=12684424.28, C=116034906, D=128719330.3, E=1438359.868  fmt "$"#,##0
    F  entered values: F=89.49035158  fmt 0.0
[300]
    A  entered values: A=298
    B:E  entered values: B=19368412.76, C=214801283.9, D=234169696.7, E=1442057.484  fmt "$"#,##0
    F  entered values: F=162.3858267  fmt 0.0
[301]
    A  entered values: A=299
    B:E  entered values: B=19264046.91, C=202142778, D=221406824.9, E=3153151.83  fmt "$"#,##0
    F  entered values: F=70.21762251  fmt 0.0
[302]
    A  entered values: A=300
    B:E  entered values: B=4295150.978, C=34915815.93, D=39210966.91, E=2310538.064  fmt "$"#,##0
    F  entered values: F=16.97049164  fmt 0.0
[303]
    A  entered values: A=301
    B:E  entered values: B=9498121.947, C=179215613.5, D=188713735.5, E=2564780.941  fmt "$"#,##0
    F  entered values: F=73.5788903  fmt 0.0
[304]
    A  entered values: A=302
    B:E  entered values: B=86680503.91, C=415432297.7, D=502112801.6, E=1844849.403  fmt "$"#,##0
    F  entered values: F=272.1700757  fmt 0.0
[305]
    A  entered values: A=303
    B:E  entered values: B=3795589.432, C=14691419.94, D=18487009.37, E=1189135.93  fmt "$"#,##0
    F  entered values: F=15.54659052  fmt 0.0
[306]
    A  entered values: A=304
    B:E  entered values: B=3730418.737, C=16751025.06, D=20481443.79, E=3061209.49  fmt "$"#,##0
    F  entered values: F=6.690637756  fmt 0.0
[307]
    A  entered values: A=305
    B:E  entered values: B=16083215.74, C=100098155.9, D=116181371.6, E=2849653.534  fmt "$"#,##0
    F  entered values: F=40.77034988  fmt 0.0
[308]
    A  entered values: A=306
    B:E  entered values: B=5980492.849, C=70006345.6, D=75986838.45, E=2684448.413  fmt "$"#,##0
    F  entered values: F=28.30631354  fmt 0.0
[309]
    A  entered values: A=307
    B:E  entered values: B=46226788.27, C=208294007.2, D=254520795.4, E=2254206.591  fmt "$"#,##0
    F  entered values: F=112.9092588  fmt 0.0
[310]
    A  entered values: A=308
    B:E  entered values: B=12005226, C=109999648.4, D=122004874.4, E=1821959.145  fmt "$"#,##0
    F  entered values: F=66.96356212  fmt 0.0
[311]
    A  entered values: A=309
    B:E  entered values: B=21212363.41, C=146443071, D=167655434.4, E=1523256.255  fmt "$"#,##0
    F  entered values: F=110.0638411  fmt 0.0
[312]
    A  entered values: A=310
    B:E  entered values: B=8468379.246, C=105838163.7, D=114306542.9, E=1785768.029  fmt "$"#,##0
    F  entered values: F=64.00973758  fmt 0.0
[313]
    A  entered values: A=311
    B:E  entered values: B=14805984.53, C=92929897.14, D=107735881.7, E=2371905.841  fmt "$"#,##0
    F  entered values: F=45.42165198  fmt 0.0
[314]
    A  entered values: A=312
    B:E  entered values: B=23050628.69, C=128192956.8, D=151243585.4, E=3815258.204  fmt "$"#,##0
    F  entered values: F=39.64176927  fmt 0.0
[315]
    A  entered values: A=313
    B:E  entered values: B=21997546.4, C=243371180.7, D=265368727.1, E=2303427.667  fmt "$"#,##0
    F  entered values: F=115.2060171  fmt 0.0
[316]
    A  entered values: A=314
    B:E  entered values: B=4438990.552, C=62390123.07, D=66829113.63, E=3165969.27  fmt "$"#,##0
    F  entered values: F=21.10857938  fmt 0.0
[317]
    A  entered values: A=315
    B:E  entered values: B=17483109.9, C=274028984.7, D=291512094.6, E=2814064.358  fmt "$"#,##0
    F  entered values: F=103.5911257  fmt 0.0
[318]
    A  entered values: A=316
    B:E  entered values: B=7148757.24, C=61138361.96, D=68287119.2, E=1509559.006  fmt "$"#,##0
    F  entered values: F=45.236469  fmt 0.0
[319]
    A  entered values: A=317
    B:E  entered values: B=33676546.72, C=235388912.3, D=269065459, E=3837963.902  fmt "$"#,##0
    F  entered values: F=70.10630267  fmt 0.0
[320]
    A  entered values: A=318
    B:E  entered values: B=15547222.73, C=136904914.3, D=152452137, E=2781177.186  fmt "$"#,##0
    F  entered values: F=54.8156866  fmt 0.0
[321]
    A  entered values: A=319
    B:E  entered values: B=29363295.49, C=219577279.5, D=248940575, E=1919750.134  fmt "$"#,##0
    F  entered values: F=129.673425  fmt 0.0
[322]
    A  entered values: A=320
    B:E  entered values: B=2299222.492, C=28421667.01, D=30720889.5, E=1929625.32  fmt "$"#,##0
    F  entered values: F=15.92065008  fmt 0.0
[323]
    A  entered values: A=321
    B:E  entered values: B=41436305.69, C=398235224.8, D=439671530.5, E=4820467.177  fmt "$"#,##0
    F  entered values: F=91.20931942  fmt 0.0
[324]
    A  entered values: A=322
    B:E  entered values: B=17374238.63, C=123866352.1, D=141240590.7, E=2531485.087  fmt "$"#,##0
    F  entered values: F=55.79357012  fmt 0.0
[325]
    A  entered values: A=323
    B:E  entered values: B=17096992.18, C=181104962.3, D=198201954.5, E=3590232.346  fmt "$"#,##0
    F  entered values: F=55.20588515  fmt 0.0
[326]
    A  entered values: A=324
    B:E  entered values: B=25805536.92, C=171730232.9, D=197535769.8, E=3442686.387  fmt "$"#,##0
    F  entered values: F=57.37838059  fmt 0.0
[327]
    A  entered values: A=325
    B:E  entered values: B=73054460.53, C=402757515.9, D=475811976.4, E=2634063.05  fmt "$"#,##0
    F  entered values: F=180.6380361  fmt 0.0
[328]
    A  entered values: A=326
    B:E  entered values: B=30753404.66, C=156067756.5, D=186821161.2, E=6073100.091  fmt "$"#,##0
    F  entered values: F=30.76207512  fmt 0.0
[329]
    A  entered values: A=327
    B:E  entered values: B=1792518.822, C=20146542.8, D=21939061.62, E=1718140.012  fmt "$"#,##0
    F  entered values: F=12.76907671  fmt 0.0
[330]
    A  entered values: A=328
    B:E  entered values: B=28466014.35, C=428019384.7, D=456485399, E=3864307.206  fmt "$"#,##0
    F  entered values: F=118.1286514  fmt 0.0
[331]
    A  entered values: A=329
    B:E  entered values: B=14534436.14, C=89731596.6, D=104266032.7, E=2847778.098  fmt "$"#,##0
    F  entered values: F=36.61311702  fmt 0.0
[332]
    A  entered values: A=330
    B:E  entered values: B=23595103.67, C=388637132.1, D=412232235.8, E=1882906.145  fmt "$"#,##0
    F  entered values: F=218.9340329  fmt 0.0
[333]
    A  entered values: A=331
    B:E  entered values: B=35710841.21, C=829270433.4, D=864981274.6, E=5582841.643  fmt "$"#,##0
    F  entered values: F=154.9356636  fmt 0.0
[334]
    A  entered values: A=332
    B:E  entered values: B=14735313.13, C=96597193.05, D=111332506.2, E=2009121.638  fmt "$"#,##0
    F  entered values: F=55.41352203  fmt 0.0
[335]
    A  entered values: A=333
    B:E  entered values: B=29349769.08, C=216497362.5, D=245847131.6, E=2256316.298  fmt "$"#,##0
    F  entered values: F=108.9595159  fmt 0.0
[336]
    A  entered values: A=334
    B:E  entered values: B=22380121.2, C=69166975.79, D=91547096.99, E=2039170.96  fmt "$"#,##0
    F  entered values: F=44.89427261  fmt 0.0
[337]
    A  entered values: A=335
    B:E  entered values: B=77905266.67, C=507968934, D=585874200.7, E=3263759.858  fmt "$"#,##0
    F  entered values: F=179.5089793  fmt 0.0
[338]
    A  entered values: A=336
    B:E  entered values: B=26601676.6, C=200630262.2, D=227231938.8, E=1519451.618  fmt "$"#,##0
    F  entered values: F=149.5486504  fmt 0.0
[339]
    A  entered values: A=337
    B:E  entered values: B=1214517.398, C=8782112.063, D=9996629.461, E=591531.3428  fmt "$"#,##0
    F  entered values: F=16.89957697  fmt 0.0
[340]
    A  entered values: A=338
    B:E  entered values: B=24497269.94, C=227166557.4, D=251663827.3, E=2627438.251  fmt "$"#,##0
    F  entered values: F=95.78296549  fmt 0.0
[341]
    A  entered values: A=339
    B:E  entered values: B=18768646.01, C=179079092, D=197847738, E=2411378.937  fmt "$"#,##0
    F  entered values: F=82.04755172  fmt 0.0
[342]
    A  entered values: A=340
    B:E  entered values: B=60491598.06, C=383867770.4, D=444359368.5, E=4013054.041  fmt "$"#,##0
    F  entered values: F=110.7284786  fmt 0.0
[343]
    A  entered values: A=341
    B:E  entered values: B=15340782.2, C=122155803, D=137496585.2, E=2849961.378  fmt "$"#,##0
    F  entered values: F=48.24506966  fmt 0.0
[344]
    A  entered values: A=342
    B:E  entered values: B=8948947.731, C=70363927.66, D=79312875.39, E=4470052.355  fmt "$"#,##0
    F  entered values: F=17.74316475  fmt 0.0
[345]
    A  entered values: A=343
    B:E  entered values: B=24273373.88, C=252654443.8, D=276927817.7, E=3194065.738  fmt "$"#,##0
    F  entered values: F=86.70072578  fmt 0.0
[346]
    A  entered values: A=344
    B:E  entered values: B=17887392.26, C=210128201.8, D=228015594, E=2185621.526  fmt "$"#,##0
    F  entered values: F=104.3252875  fmt 0.0
[347]
    A  entered values: A=345
    B:E  entered values: B=8780294.412, C=117482050.6, D=126262345, E=2562221.334  fmt "$"#,##0
    F  entered values: F=49.27846916  fmt 0.0
[348]
    A  entered values: A=346
    B:E  entered values: B=30958183.97, C=206640824.2, D=237599008.1, E=4115520.741  fmt "$"#,##0
    F  entered values: F=57.7324288  fmt 0.0
[349]
    A  entered values: A=347
    B:E  entered values: B=12952079.15, C=93352834.84, D=106304914, E=2191683.558  fmt "$"#,##0
    F  entered values: F=48.50376944  fmt 0.0
[350]
    A  entered values: A=348
    B:E  entered values: B=8467473.413, C=52966812.82, D=61434286.23, E=1762768.242  fmt "$"#,##0
    F  entered values: F=34.8510285  fmt 0.0
[351]
    A  entered values: A=349
    B:E  entered values: B=5106843.585, C=29903940.93, D=35010784.52, E=1453568.162  fmt "$"#,##0
    F  entered values: F=24.08609753  fmt 0.0
[352]
    A  entered values: A=350
    B:E  entered values: B=9491740.666, C=109737852.6, D=119229593.3, E=3380125.597  fmt "$"#,##0
    F  entered values: F=35.27371686  fmt 0.0
[353]
    A  entered values: A=351
    B:E  entered values: B=15711609.68, C=142530958.1, D=158242567.8, E=3814218.455  fmt "$"#,##0
    F  entered values: F=41.48754711  fmt 0.0
[354]
    A  entered values: A=352
    B:E  entered values: B=32217307.7, C=352007541.4, D=384224849.1, E=3061165.486  fmt "$"#,##0
    F  entered values: F=125.51587  fmt 0.0
[355]
    A  entered values: A=353
    B:E  entered values: B=24052413.02, C=484749568.6, D=508801981.6, E=2021480.999  fmt "$"#,##0
    F  entered values: F=251.6976325  fmt 0.0
[356]
    A  entered values: A=354
    B:E  entered values: B=8166483.231, C=113086365.3, D=121252848.5, E=2272248.071  fmt "$"#,##0
    F  entered values: F=53.36250478  fmt 0.0
[357]
    A  entered values: A=355
    B:E  entered values: B=50995900.41, C=501577049, D=552572949.4, E=1785501.172  fmt "$"#,##0
    F  entered values: F=309.4777859  fmt 0.0
[358]
    A  entered values: A=356
    B:E  entered values: B=23458478.18, C=170671256.6, D=194129734.8, E=3614343.419  fmt "$"#,##0
    F  entered values: F=53.7109268  fmt 0.0
[359]
    A  entered values: A=357
    B:E  entered values: B=9292588.569, C=88674235.72, D=97966824.29, E=3054776.633  fmt "$"#,##0
    F  entered values: F=32.07004506  fmt 0.0
[360]
    A  entered values: A=358
    B:E  entered values: B=77319631.63, C=637881697.2, D=715201328.8, E=5240488.718  fmt "$"#,##0
    F  entered values: F=136.4760745  fmt 0.0
[361]
    A  entered values: A=359
    B:E  entered values: B=2893933.684, C=22607368.05, D=25501301.73, E=2091276.892  fmt "$"#,##0
    F  entered values: F=12.19412973  fmt 0.0
[362]
    A  entered values: A=360
    B:E  entered values: B=18006971.29, C=628039750.9, D=646046722.2, E=4249922.345  fmt "$"#,##0
    F  entered values: F=152.013771  fmt 0.0
[363]
    A  entered values: A=361
    B:E  entered values: B=23421258.91, C=166115957.8, D=189537216.7, E=5373767.517  fmt "$"#,##0
    F  entered values: F=35.27082556  fmt 0.0
[364]
    A  entered values: A=362
    B:E  entered values: B=30065855.65, C=192465477.4, D=222531333, E=2138501.078  fmt "$"#,##0
    F  entered values: F=104.0594907  fmt 0.0
[365]
    A  entered values: A=363
    B:E  entered values: B=19825467.17, C=260368516.1, D=280193983.3, E=2707206.117  fmt "$"#,##0
    F  entered values: F=103.4993167  fmt 0.0
[366]
    A  entered values: A=364
    B:E  entered values: B=27201151.83, C=99924372.69, D=127125524.5, E=2881295.289  fmt "$"#,##0
    F  entered values: F=44.12096358  fmt 0.0
[367]
    A  entered values: A=365
    B:E  entered values: B=18731121.97, C=100404449.8, D=119135571.7, E=2063715.436  fmt "$"#,##0
    F  entered values: F=57.72868181  fmt 0.0
[368]
    A  entered values: A=366
    B:E  entered values: B=3476262.316, C=35806444.48, D=39282706.8, E=1454365.846  fmt "$"#,##0
    F  entered values: F=27.01019617  fmt 0.0
[369]
    A  entered values: A=367
    B:E  entered values: B=21543325.2, C=158000706.3, D=179544031.5, E=1643295.999  fmt "$"#,##0
    F  entered values: F=109.2584851  fmt 0.0
[370]
    A  entered values: A=368
    B:E  entered values: B=89856540.73, C=1272835986, D=1362692527, E=3267043.853  fmt "$"#,##0
    F  entered values: F=417.1026126  fmt 0.0
[371]
    A  entered values: A=369
    B:E  entered values: B=56624260.3, C=513628628.7, D=570252889, E=2885084.11  fmt "$"#,##0
    F  entered values: F=197.6555508  fmt 0.0
[372]
    A  entered values: A=370
    B:E  entered values: B=7100630.596, C=95745574.09, D=102846204.7, E=2024770.225  fmt "$"#,##0
    F  entered values: F=50.79401278  fmt 0.0
[373]
    A  entered values: A=371
    B:E  entered values: B=24441467.81, C=201121848, D=225563315.8, E=1758283.193  fmt "$"#,##0
    F  entered values: F=128.2861127  fmt 0.0
[374]
    A  entered values: A=372
    B:E  entered values: B=21321323.69, C=207706841.5, D=229028165.2, E=1804217.411  fmt "$"#,##0
    F  entered values: F=126.9404474  fmt 0.0
[375]
    A  entered values: A=373
    B:E  entered values: B=17866853.55, C=148654555.8, D=166521409.4, E=4458937.364  fmt "$"#,##0
    F  entered values: F=37.3455368  fmt 0.0
[376]
    A  entered values: A=374
    B:E  entered values: B=12806295.83, C=123956016.8, D=136762312.6, E=1311507.965  fmt "$"#,##0
    F  entered values: F=104.2786748  fmt 0.0
[377]
    A  entered values: A=375
    B:E  entered values: B=3026472.636, C=30971855.1, D=33998327.74, E=1353013.174  fmt "$"#,##0
    F  entered values: F=25.12786157  fmt 0.0
[378]
    A  entered values: A=376
    B:E  entered values: B=59512568.25, C=467277801.2, D=526790369.4, E=2794389.09  fmt "$"#,##0
    F  entered values: F=188.5171865  fmt 0.0
[379]
    A  entered values: A=377
    B:E  entered values: B=19010556.49, C=362555665.2, D=381566221.7, E=2257091.59  fmt "$"#,##0
    F  entered values: F=169.0521658  fmt 0.0
[380]
    A  entered values: A=378
    B:E  entered values: B=65284756.37, C=709311642.8, D=774596399.2, E=3428272.321  fmt "$"#,##0
    F  entered values: F=225.943661  fmt 0.0
[381]
    A  entered values: A=379
    B:E  entered values: B=20374219.32, C=232562286.4, D=252936505.8, E=3124796.178  fmt "$"#,##0
    F  entered values: F=80.94496133  fmt 0.0
[382]
    A  entered values: A=380
    B:E  entered values: B=2919499.291, C=40170013.87, D=43089513.16, E=3935133.139  fmt "$"#,##0
    F  entered values: F=10.94995052  fmt 0.0
[383]
    A  entered values: A=381
    B:E  entered values: B=4561594.521, C=26238016.86, D=30799611.38, E=1515169.426  fmt "$"#,##0
    F  entered values: F=20.32750321  fmt 0.0
[384]
    A  entered values: A=382
    B:E  entered values: B=20415266.97, C=35349802.74, D=55765069.71, E=2838993.035  fmt "$"#,##0
    F  entered values: F=19.64255249  fmt 0.0
[385]
    A  entered values: A=383
    B:E  entered values: B=17951858.81, C=192447076.8, D=210398935.6, E=2555923.041  fmt "$"#,##0
    F  entered values: F=82.31818104  fmt 0.0
[386]
    A  entered values: A=384
    B:E  entered values: B=4778230.356, C=51770938.25, D=56549168.6, E=3052431.055  fmt "$"#,##0
    F  entered values: F=18.5259446  fmt 0.0
[387]
    A  entered values: A=385
    B:E  entered values: B=6360675.951, C=51313167.77, D=57673843.72, E=1546403.293  fmt "$"#,##0
    F  entered values: F=37.29547394  fmt 0.0
[388]
    A  entered values: A=386
    B:E  entered values: B=929381.4036, C=7270379.221, D=8199760.625, E=3379396.303  fmt "$"#,##0
    F  entered values: F=2.426398058  fmt 0.0
[389]
    A  entered values: A=387
    B:E  entered values: B=14754006.06, C=107224519.7, D=121978525.7, E=1567837.645  fmt "$"#,##0
    F  entered values: F=77.80048281  fmt 0.0
[390]
    A  entered values: A=388
    B:E  entered values: B=16489052.75, C=100297437.4, D=116786490.2, E=1864341.14  fmt "$"#,##0
    F  entered values: F=62.64223196  fmt 0.0
[391]
    A  entered values: A=389
    B:E  entered values: B=35269212.28, C=279329160.3, D=314598372.6, E=5277992.381  fmt "$"#,##0
    F  entered values: F=59.60568903  fmt 0.0
[392]
    A  entered values: A=390
    B:E  entered values: B=64202084.44, C=406232067.6, D=470434152, E=2572188.986  fmt "$"#,##0
    F  entered values: F=182.8925303  fmt 0.0
[393]
    A  entered values: A=391
    B:E  entered values: B=2825976.357, C=29065421.47, D=31891397.83, E=1516775.755  fmt "$"#,##0
    F  entered values: F=21.02578296  fmt 0.0
[394]
    A  entered values: A=392
    B:E  entered values: B=22921156, C=278008293.9, D=300929449.9, E=3543099.597  fmt "$"#,##0
    F  entered values: F=84.93395166  fmt 0.0
[395]
    A  entered values: A=393
    B:E  entered values: B=2358056.795, C=24195047.66, D=26553104.45, E=2037746.974  fmt "$"#,##0
    F  entered values: F=13.030619  fmt 0.0
[396]
    A  entered values: A=394
    B:E  entered values: B=13468815.49, C=83087559.92, D=96556375.42, E=1582300.819  fmt "$"#,##0
    F  entered values: F=61.02276778  fmt 0.0
[397]
    A  entered values: A=395
    B:E  entered values: B=14088114.65, C=203655989.1, D=217744103.8, E=2623567.778  fmt "$"#,##0
    F  entered values: F=82.99541776  fmt 0.0
[398]
    A  entered values: A=396
    B:E  entered values: B=12118528.7, C=164070466.5, D=176188995.2, E=1929081.675  fmt "$"#,##0
    F  entered values: F=91.3330926  fmt 0.0
[399]
    A  entered values: A=397
    B:E  entered values: B=14429637.36, C=85404769.51, D=99834406.86, E=2950326.174  fmt "$"#,##0
    F  entered values: F=33.83843039  fmt 0.0
[400]
    A  entered values: A=398
    B:E  entered values: B=10860446.64, C=57027739.36, D=67888186, E=1157985.195  fmt "$"#,##0
    F  entered values: F=58.62612602  fmt 0.0
[401]
    A  entered values: A=399
    B:E  entered values: B=4579189.234, C=47756532.35, D=52335721.58, E=2952220.401  fmt "$"#,##0
    F  entered values: F=17.72757941  fmt 0.0
[402]
    A  entered values: A=400
    B:E  entered values: B=7866055.853, C=112252624.1, D=120118679.9, E=2285572.212  fmt "$"#,##0
    F  entered values: F=52.55518916  fmt 0.0
[403]
    A  entered values: A=401
    B:E  entered values: B=5689733.512, C=22039994.99, D=27729728.5, E=4039645.009  fmt "$"#,##0
    F  entered values: F=6.864397352  fmt 0.0
[404]
    A  entered values: A=402
    B:E  entered values: B=21911229.5, C=126088156, D=147999385.5, E=2518526.676  fmt "$"#,##0
    F  entered values: F=58.76427155  fmt 0.0
[405]
    A  entered values: A=403
    B:E  entered values: B=26736035.19, C=259064812.3, D=285800847.5, E=1629158.648  fmt "$"#,##0
    F  entered values: F=175.4284936  fmt 0.0
[406]
    A  entered values: A=404
    B:E  entered values: B=7613003.477, C=43030946.6, D=50643950.08, E=1629097.664  fmt "$"#,##0
    F  entered values: F=31.08711723  fmt 0.0
[407]
    A  entered values: A=405
    B:E  entered values: B=14175168.98, C=262852929.1, D=277028098.1, E=1703489.167  fmt "$"#,##0
    F  entered values: F=162.6239271  fmt 0.0
[408]
    A  entered values: A=406
    B:E  entered values: B=36389340.87, C=331887619.6, D=368276960.5, E=4421609.907  fmt "$"#,##0
    F  entered values: F=83.2902423  fmt 0.0
[409]
    A  entered values: A=407
    B:E  entered values: B=19038964.63, C=147408259.2, D=166447223.9, E=2035038.241  fmt "$"#,##0
    F  entered values: F=81.79071061  fmt 0.0
[410]
    A  entered values: A=408
    B:E  entered values: B=6971452.107, C=177380264, D=184351716.1, E=2737322.557  fmt "$"#,##0
    F  entered values: F=67.34745805  fmt 0.0
[411]
    A  entered values: A=409
    B:E  entered values: B=14659311.47, C=39144336.86, D=53803648.33, E=1731417.815  fmt "$"#,##0
    F  entered values: F=31.07490744  fmt 0.0
[412]
    A  entered values: A=410
    B:E  entered values: B=5483058.212, C=59033681.28, D=64516739.49, E=1759433.831  fmt "$"#,##0
    F  entered values: F=36.6690343  fmt 0.0
[413]
    A  entered values: A=411
    B:E  entered values: B=26760479.21, C=195385307.4, D=222145786.6, E=5244352.918  fmt "$"#,##0
    F  entered values: F=42.35904602  fmt 0.0
[414]
    A  entered values: A=412
    B:E  entered values: B=5843341.119, C=61878222.78, D=67721563.9, E=1699664.086  fmt "$"#,##0
    F  entered values: F=39.8440871  fmt 0.0
[415]
    A  entered values: A=413
    B:E  entered values: B=21231053.81, C=252390267.1, D=273621321, E=3119050.454  fmt "$"#,##0
    F  entered values: F=87.72583996  fmt 0.0
[416]
    A  entered values: A=414
    B:E  entered values: B=2244676.708, C=21106866.93, D=23351543.64, E=1700721.648  fmt "$"#,##0
    F  entered values: F=13.73037362  fmt 0.0
[417]
    A  entered values: A=415
    B:E  entered values: B=7805209.323, C=170840375.9, D=178645585.3, E=2160442.571  fmt "$"#,##0
    F  entered values: F=82.68934693  fmt 0.0
[418]
    A  entered values: A=416
    B:E  entered values: B=28385765.23, C=302117949.2, D=330503714.4, E=4096424.506  fmt "$"#,##0
    F  entered values: F=80.68102169  fmt 0.0
[419]
    A  entered values: A=417
    B:E  entered values: B=9203052.169, C=157997736.6, D=167200788.8, E=1778712.999  fmt "$"#,##0
    F  entered values: F=94.00099333  fmt 0.0
[420]
    A  entered values: A=418
    B:E  entered values: B=18963735.76, C=103466105.2, D=122429841, E=3138531.646  fmt "$"#,##0
    F  entered values: F=39.00863678  fmt 0.0
[421]
    A  entered values: A=419
    B:E  entered values: B=2481270.096, C=34561840.54, D=37043110.64, E=1519517.236  fmt "$"#,##0
    F  entered values: F=24.37821023  fmt 0.0
[422]
    A  entered values: A=420
    B:E  entered values: B=6793377.704, C=48483821.81, D=55277199.51, E=2319939.262  fmt "$"#,##0
    F  entered values: F=23.8270029  fmt 0.0
[423]
    A  entered values: A=421
    B:E  entered values: B=31915036.31, C=294086850.9, D=326001887.2, E=1818666.677  fmt "$"#,##0
    F  entered values: F=179.2532361  fmt 0.0
[424]
    A  entered values: A=422
    B:E  entered values: B=20735116.83, C=189002069, D=209737185.8, E=1631480.236  fmt "$"#,##0
    F  entered values: F=128.5563755  fmt 0.0
[425]
    A  entered values: A=423
    B:E  entered values: B=21586191.07, C=145679141.8, D=167265332.8, E=3467785.916  fmt "$"#,##0
    F  entered values: F=48.23404238  fmt 0.0
[426]
    A  entered values: A=424
    B:E  entered values: B=8387230.335, C=58432924.08, D=66820154.41, E=2247158.355  fmt "$"#,##0
    F  entered values: F=29.73540082  fmt 0.0
[427]
    A  entered values: A=425
    B:E  entered values: B=13582467.55, C=83364569.1, D=96947036.65, E=2405631.236  fmt "$"#,##0
    F  entered values: F=40.30004068  fmt 0.0
[428]
    A  entered values: A=426
    B:E  entered values: B=57463122.63, C=565233655.3, D=622696777.9, E=6054483.312  fmt "$"#,##0
    F  entered values: F=102.8488718  fmt 0.0
[429]
    A  entered values: A=427
    B:E  entered values: B=4762913.855, C=30420706.34, D=35183620.19, E=2953818.796  fmt "$"#,##0
    F  entered values: F=11.91123174  fmt 0.0
[430]
    A  entered values: A=428
    B:E  entered values: B=4731973.359, C=35228594.54, D=39960567.89, E=2114683.499  fmt "$"#,##0
    F  entered values: F=18.89671335  fmt 0.0
[431]
    A  entered values: A=429
    B:E  entered values: B=28191555.53, C=263666283.6, D=291857839.2, E=2145374.558  fmt "$"#,##0
    F  entered values: F=136.0405054  fmt 0.0
[432]
    A  entered values: A=430
    B:E  entered values: B=22114923.61, C=114058235.8, D=136173159.4, E=2647376.19  fmt "$"#,##0
    F  entered values: F=51.43702658  fmt 0.0
[433]
    A  entered values: A=431
    B:E  entered values: B=19660314.48, C=178647800.5, D=198308115, E=1756641.149  fmt "$"#,##0
    F  entered values: F=112.8905099  fmt 0.0
[434]
    A  entered values: A=432
    B:E  entered values: B=5038926.748, C=41938302.74, D=46977229.49, E=1995829.736  fmt "$"#,##0
    F  entered values: F=23.53769394  fmt 0.0
[435]
    A  entered values: A=433
    B:E  entered values: B=45240224.93, C=438056135.5, D=483296360.5, E=1631668.801  fmt "$"#,##0
    F  entered values: F=296.1975863  fmt 0.0
[436]
    A  entered values: A=434
    B:E  entered values: B=23734267.45, C=550239609.7, D=573973877.1, E=2124990.023  fmt "$"#,##0
    F  entered values: F=270.1066221  fmt 0.0
[437]
    A  entered values: A=435
    B:E  entered values: B=6252575.631, C=125244744.9, D=131497320.5, E=2329275.785  fmt "$"#,##0
    F  entered values: F=56.45416542  fmt 0.0
[438]
    A  entered values: A=436
    B:E  entered values: B=36444729.45, C=167209389.9, D=203654119.4, E=3177729.155  fmt "$"#,##0
    F  entered values: F=64.08794125  fmt 0.0
[439]
    A  entered values: A=437
    B:E  entered values: B=10524532.77, C=176787233.5, D=187311766.3, E=1942976.542  fmt "$"#,##0
    F  entered values: F=96.40454336  fmt 0.0
[440]
    A  entered values: A=438
    B:E  entered values: B=2234242.396, C=14187408.68, D=16421651.08, E=4560182.288  fmt "$"#,##0
    F  entered values: F=3.601095316  fmt 0.0
[441]
    A  entered values: A=439
    B:E  entered values: B=14899680.65, C=107948318.2, D=122847998.8, E=2239535.096  fmt "$"#,##0
    F  entered values: F=54.85424143  fmt 0.0
[442]
    A  entered values: A=440
    B:E  entered values: B=3411245.589, C=48403650.9, D=51814896.49, E=3037508.294  fmt "$"#,##0
    F  entered values: F=17.05835556  fmt 0.0
[443]
    A  entered values: A=441
    B:E  entered values: B=34087949.56, C=264051558.3, D=298139507.8, E=6012527.684  fmt "$"#,##0
    F  entered values: F=49.58638422  fmt 0.0
[444]
    A  entered values: A=442
    B:E  entered values: B=106426254.6, C=721060500.8, D=827486755.4, E=2091005.135  fmt "$"#,##0
    F  entered values: F=395.7363573  fmt 0.0
[445]
    A  entered values: A=443
    B:E  entered values: B=18358274.02, C=157007266.7, D=175365540.7, E=3343908.597  fmt "$"#,##0
    F  entered values: F=52.44328174  fmt 0.0
[446]
    A  entered values: A=444
    B:E  entered values: B=43439260.28, C=769395753.2, D=812835013.5, E=2108598.359  fmt "$"#,##0
    F  entered values: F=385.4859366  fmt 0.0
[447]
    A  entered values: A=445
    B:E  entered values: B=63680979.6, C=837717951, D=901398930.6, E=4895168.39  fmt "$"#,##0
    F  entered values: F=184.1405359  fmt 0.0
[448]
    A  entered values: A=446
    B:E  entered values: B=14294927.28, C=120671500.9, D=134966428.2, E=1457536.425  fmt "$"#,##0
    F  entered values: F=92.59900876  fmt 0.0
[449]
    A  entered values: A=447
    B:E  entered values: B=18078823.74, C=99735410.36, D=117814234.1, E=1874864.867  fmt "$"#,##0
    F  entered values: F=62.83878704  fmt 0.0
[450]
    A  entered values: A=448
    B:E  entered values: B=58667409.14, C=320770273.3, D=379437682.5, E=2241745.016  fmt "$"#,##0
    F  entered values: F=169.2599648  fmt 0.0
[451]
    A  entered values: A=449
    B:E  entered values: B=12477176.98, C=106008008.5, D=118485185.5, E=1136282.581  fmt "$"#,##0
    F  entered values: F=104.274401  fmt 0.0
[452]
    A  entered values: A=450
    B:E  entered values: B=19201608.53, C=105375353.8, D=124576962.3, E=1790978.305  fmt "$"#,##0
    F  entered values: F=69.55805214  fmt 0.0
[453]
    A  entered values: A=451
    B:E  entered values: B=10825407.21, C=173175442, D=184000849.2, E=3543325.832  fmt "$"#,##0
    F  entered values: F=51.92885383  fmt 0.0
[454]
    A  entered values: A=452
    B:E  entered values: B=19063867.84, C=159833702.2, D=178897570, E=4314490.353  fmt "$"#,##0
    F  entered values: F=41.4643574  fmt 0.0
[455]
    A  entered values: A=453
    B:E  entered values: B=9249450.937, C=67301929.11, D=76551380.04, E=2354442.082  fmt "$"#,##0
    F  entered values: F=32.51359659  fmt 0.0
[456]
    A  entered values: A=454
    B:E  entered values: B=10817703.84, C=134533336, D=145351039.8, E=2714939.262  fmt "$"#,##0
    F  entered values: F=53.5374923  fmt 0.0
[457]
    A  entered values: A=455
    B:E  entered values: B=4602631.613, C=34878141.91, D=39480773.53, E=4662566.38  fmt "$"#,##0
    F  entered values: F=8.467605672  fmt 0.0
[458]
    A  entered values: A=456
    B:E  entered values: B=24954746.95, C=379912105.1, D=404866852, E=4632483.513  fmt "$"#,##0
    F  entered values: F=87.39736491  fmt 0.0
[459]
    A  entered values: A=457
    B:E  entered values: B=14622694.92, C=202600845.6, D=217223540.5, E=2772400.634  fmt "$"#,##0
    F  entered values: F=78.35214646  fmt 0.0
[460]
    A  entered values: A=458
    B:E  entered values: B=23650364.96, C=206204895.4, D=229855260.4, E=2584618.716  fmt "$"#,##0
    F  entered values: F=88.93198016  fmt 0.0
[461]
    A  entered values: A=459
    B:E  entered values: B=8558794.186, C=60577206.94, D=69136001.12, E=1376572.996  fmt "$"#,##0
    F  entered values: F=50.22327282  fmt 0.0
[462]
    A  entered values: A=460
    B:E  entered values: B=15670393.51, C=93910610.74, D=109581004.2, E=2112189.794  fmt "$"#,##0
    F  entered values: F=51.880283  fmt 0.0
[463]
    A  entered values: A=461
    B:E  entered values: B=30238875.5, C=297322544.9, D=327561420.4, E=3291223.797  fmt "$"#,##0
    F  entered values: F=99.52572071  fmt 0.0
[464]
    A  entered values: A=462
    B:E  entered values: B=52027857.55, C=429054605.1, D=481082462.7, E=3211275.808  fmt "$"#,##0
    F  entered values: F=149.8103843  fmt 0.0
[465]
    A  entered values: A=463
    B:E  entered values: B=11572610.8, C=144612361.3, D=156184972.1, E=2160017.833  fmt "$"#,##0
    F  entered values: F=72.30726047  fmt 0.0
[466]
    A  entered values: A=464
    B:E  entered values: B=40791631.33, C=71873399.45, D=112665030.8, E=2295877.538  fmt "$"#,##0
    F  entered values: F=49.07275276  fmt 0.0
[467]
    A  entered values: A=465
    B:E  entered values: B=24391794.38, C=213132101.6, D=237523896, E=1797550.092  fmt "$"#,##0
    F  entered values: F=132.1375671  fmt 0.0
[468]
    A  entered values: A=466
    B:E  entered values: B=88094229.01, C=577822182.9, D=665916411.9, E=2657663.364  fmt "$"#,##0
    F  entered values: F=250.5646204  fmt 0.0
[469]
    A  entered values: A=467
    B:E  entered values: B=6641514.427, C=179381775.7, D=186023290.2, E=2752137.338  fmt "$"#,##0
    F  entered values: F=67.59229913  fmt 0.0
[470]
    A  entered values: A=468
    B:E  entered values: B=13726597.94, C=132572757.4, D=146299355.3, E=3885395.909  fmt "$"#,##0
    F  entered values: F=37.65365455  fmt 0.0
[471]
    A  entered values: A=469
    B:E  entered values: B=25040108.89, C=291785042.7, D=316825151.6, E=5237927.646  fmt "$"#,##0
    F  entered values: F=60.48673692  fmt 0.0
[472]
    A  entered values: A=470
    B:E  entered values: B=21665476.9, C=249188414.2, D=270853891.1, E=3183844.913  fmt "$"#,##0
    F  entered values: F=85.07132051  fmt 0.0
[473]
    A  entered values: A=471
    B:E  entered values: B=36614209.77, C=272666141.1, D=309280350.9, E=2458415.727  fmt "$"#,##0
    F  entered values: F=125.8047398  fmt 0.0
[474]
    A  entered values: A=472
    B:E  entered values: B=12193270.1, C=95016599.46, D=107209869.6, E=1385833.116  fmt "$"#,##0
    F  entered values: F=77.36131307  fmt 0.0
[475]
    A  entered values: A=473
    B:E  entered values: B=24106858.59, C=269322967, D=293429825.6, E=2393268.338  fmt "$"#,##0
    F  entered values: F=122.6063208  fmt 0.0
[476]
    A  entered values: A=474
    B:E  entered values: B=29067133.18, C=150261493.2, D=179328626.4, E=2679232.823  fmt "$"#,##0
    F  entered values: F=66.93282676  fmt 0.0
[477]
    A  entered values: A=475
    B:E  entered values: B=3304485.599, C=32854780.7, D=36159266.3, E=1106595.923  fmt "$"#,##0
    F  entered values: F=32.67612465  fmt 0.0
[478]
    A  entered values: A=476
    B:E  entered values: B=9700722.24, C=30076754.81, D=39777477.05, E=2498548.224  fmt "$"#,##0
    F  entered values: F=15.92023586  fmt 0.0
[479]
    A  entered values: A=477
    B:E  entered values: B=13235152.87, C=83066422.49, D=96301575.36, E=2025825.406  fmt "$"#,##0
    F  entered values: F=47.53695707  fmt 0.0
[480]
    A  entered values: A=478
    B:E  entered values: B=6399400.512, C=101678826.4, D=108078226.9, E=1950144.496  fmt "$"#,##0
    F  entered values: F=55.42062505  fmt 0.0
[481]
    A  entered values: A=479
    B:E  entered values: B=36285545.85, C=415009825.5, D=451295371.3, E=1287135.415  fmt "$"#,##0
    F  entered values: F=350.6199628  fmt 0.0
[482]
    A  entered values: A=480
    B:E  entered values: B=31483887.44, C=153962268.4, D=185446155.9, E=2542070.326  fmt "$"#,##0
    F  entered values: F=72.95083616  fmt 0.0
[483]
    A  entered values: A=481
    B:E  entered values: B=5086790.42, C=62739320.09, D=67826110.51, E=2590065.701  fmt "$"#,##0
    F  entered values: F=26.18702317  fmt 0.0
[484]
    A  entered values: A=482
    B:E  entered values: B=5221192.438, C=34848493.77, D=40069686.21, E=2210555.428  fmt "$"#,##0
    F  entered values: F=18.12652409  fmt 0.0
[485]
    A  entered values: A=483
    B:E  entered values: B=17331484.52, C=167395613.2, D=184727097.7, E=2809118.551  fmt "$"#,##0
    F  entered values: F=65.75980841  fmt 0.0
[486]
    A  entered values: A=484
    B:E  entered values: B=15829549.36, C=116768376.9, D=132597926.3, E=1876156.976  fmt "$"#,##0
    F  entered values: F=70.67528356  fmt 0.0
[487]
    A  entered values: A=485
    B:E  entered values: B=23270336.03, C=115727106.7, D=138997442.7, E=1990243.307  fmt "$"#,##0
    F  entered values: F=69.83942225  fmt 0.0
[488]
    A  entered values: A=486
    B:E  entered values: B=18277564.56, C=175997466.1, D=194275030.7, E=3071570.743  fmt "$"#,##0
    F  entered values: F=63.24940786  fmt 0.0
[489]
    A  entered values: A=487
    B:E  entered values: B=47354510.91, C=540392304.2, D=587746815.1, E=4431136.48  fmt "$"#,##0
    F  entered values: F=132.6401969  fmt 0.0
[490]
    A  entered values: A=488
    B:E  entered values: B=13967107.97, C=196240033.4, D=210207141.4, E=1913591.778  fmt "$"#,##0
    F  entered values: F=109.8495216  fmt 0.0
[491]
    A  entered values: A=489
    B:E  entered values: B=36082565.94, C=171470810.9, D=207553376.9, E=3967285.48  fmt "$"#,##0
    F  entered values: F=52.31621922  fmt 0.0
[492]
    A  entered values: A=490
    B:E  entered values: B=22538449.98, C=137788433.5, D=160326883.5, E=2118174.182  fmt "$"#,##0
    F  entered values: F=75.69107624  fmt 0.0
[493]
    A  entered values: A=491
    B:E  entered values: B=17481765.7, C=98294881.49, D=115776647.2, E=2037120.209  fmt "$"#,##0
    F  entered values: F=56.8334881  fmt 0.0
[494]
    A  entered values: A=492
    B:E  entered values: B=5443603.539, C=42453459.14, D=47897062.68, E=1863361.844  fmt "$"#,##0
    F  entered values: F=25.70464928  fmt 0.0
[495]
    A  entered values: A=493
    B:E  entered values: B=34546708.41, C=225758812.5, D=260305520.9, E=2956985.677  fmt "$"#,##0
    F  entered values: F=88.03070064  fmt 0.0
[496]
    A  entered values: A=494
    B:E  entered values: B=24570878.2, C=244442571.3, D=269013449.5, E=4350638.794  fmt "$"#,##0
    F  entered values: F=61.83309214  fmt 0.0
[497]
    A  entered values: A=495
    B:E  entered values: B=4979419.449, C=27399641.66, D=32379061.11, E=2492224.46  fmt "$"#,##0
    F  entered values: F=12.99203247  fmt 0.0
[498]
    A  entered values: A=496
    B:E  entered values: B=5673599.175, C=55245434.8, D=60919033.98, E=2675435.044  fmt "$"#,##0
    F  entered values: F=22.76976752  fmt 0.0
[499]
    A  entered values: A=497
    B:E  entered values: B=10430482.1, C=70923409.52, D=81353891.62, E=2722822.884  fmt "$"#,##0
    F  entered values: F=29.87851032  fmt 0.0
[500]
    A  entered values: A=498
    B:E  entered values: B=12353755.16, C=77297308.05, D=89651063.21, E=1853457.599  fmt "$"#,##0
    F  entered values: F=48.36963265  fmt 0.0
[501]
    A  entered values: A=499
    B:E  entered values: B=37352300.66, C=484595768, D=521948068.7, E=2147557.595  fmt "$"#,##0
    F  entered values: F=243.0426406  fmt 0.0
[502]
    A  entered values: A=500
    B:E  entered values: B=10958105.61, C=150738834.6, D=161696940.2, E=2330368.096  fmt "$"#,##0
    F  entered values: F=69.38686661  fmt 0.0
[503]
    A  entered values: A=501
    B:E  entered values: B=15908545.8, C=57465883.31, D=73374429.1, E=2704767.145  fmt "$"#,##0
    F  entered values: F=27.12781736  fmt 0.0
[504]
    A  entered values: A=502
    B:E  entered values: B=19214268.16, C=206362663.4, D=225576931.5, E=3186756.218  fmt "$"#,##0
    F  entered values: F=70.7857508  fmt 0.0
[505]
    A  entered values: A=503
    B:E  entered values: B=40368537.54, C=144196890, D=184565427.6, E=1983858.498  fmt "$"#,##0
    F  entered values: F=93.03356451  fmt 0.0
[506]
    A  entered values: A=504
    B:E  entered values: B=16146059.88, C=228288009.9, D=244434069.8, E=2896890.808  fmt "$"#,##0
    F  entered values: F=84.37807498  fmt 0.0
[507]
    A  entered values: A=505
    B:E  entered values: B=14131417.23, C=60490258.13, D=74621675.36, E=4093641.692  fmt "$"#,##0
    F  entered values: F=18.22867778  fmt 0.0
[508]
    A  entered values: A=506
    B:E  entered values: B=19897470.79, C=257168034, D=277065504.8, E=3762948.844  fmt "$"#,##0
    F  entered values: F=73.62988876  fmt 0.0
[509]
    A  entered values: A=507
    B:E  entered values: B=11841078.02, C=105867897.1, D=117708975.1, E=1675207.354  fmt "$"#,##0
    F  entered values: F=70.26531661  fmt 0.0
[510]
    A  entered values: A=508
    B:E  entered values: B=21133331.36, C=150592348.3, D=171725679.7, E=2233766.113  fmt "$"#,##0
    F  entered values: F=76.87719796  fmt 0.0
[511]
    A  entered values: A=509
    B:E  entered values: B=36594455.76, C=339693136.5, D=376287592.3, E=2599340.176  fmt "$"#,##0
    F  entered values: F=144.7627347  fmt 0.0
[512]
    A  entered values: A=510
    B:E  entered values: B=9577969.014, C=110595659.1, D=120173628.2, E=1615904.718  fmt "$"#,##0
    F  entered values: F=74.36925385  fmt 0.0
[513]
    A  entered values: A=511
    B:E  entered values: B=8625067.285, C=59977930.99, D=68602998.28, E=3055567.482  fmt "$"#,##0
    F  entered values: F=22.45180272  fmt 0.0
[514]
    A  entered values: A=512
    B:E  entered values: B=22114942.71, C=150050856.9, D=172165799.6, E=1451822.421  fmt "$"#,##0
    F  entered values: F=118.5859903  fmt 0.0
[515]
    A  entered values: A=513
    B:E  entered values: B=20550415.7, C=280557101.7, D=301107517.4, E=2875393.265  fmt "$"#,##0
    F  entered values: F=104.7187253  fmt 0.0
[516]
    A  entered values: A=514
    B:E  entered values: B=12383308.05, C=151321376.5, D=163704684.6, E=5454139.385  fmt "$"#,##0
    F  entered values: F=30.01475999  fmt 0.0
[517]
    A  entered values: A=515
    B:E  entered values: B=4877606.619, C=47434287.21, D=52311893.83, E=1973557.121  fmt "$"#,##0
    F  entered values: F=26.50639968  fmt 0.0
[518]
    A  entered values: A=516
    B:E  entered values: B=34424199.19, C=346887768.7, D=381311967.9, E=3034385.104  fmt "$"#,##0
    F  entered values: F=125.6636699  fmt 0.0
[519]
    A  entered values: A=517
    B:E  entered values: B=23340789.13, C=220388127.2, D=243728916.4, E=5155639.337  fmt "$"#,##0
    F  entered values: F=47.27423709  fmt 0.0
[520]
    A  entered values: A=518
    B:E  entered values: B=11164051.85, C=69919864.46, D=81083916.31, E=2140155.626  fmt "$"#,##0
    F  entered values: F=37.88692529  fmt 0.0
[521]
    A  entered values: A=519
    B:E  entered values: B=45933790.47, C=320944591.8, D=366878382.3, E=1918669.892  fmt "$"#,##0
    F  entered values: F=191.2149577  fmt 0.0
[522]
    A  entered values: A=520
    B:E  entered values: B=40109110.79, C=359960423.8, D=400069534.6, E=2907330.956  fmt "$"#,##0
    F  entered values: F=137.6071526  fmt 0.0
[523]
    A  entered values: A=521
    B:E  entered values: B=27799194.72, C=245210623.2, D=273009817.9, E=2336017.951  fmt "$"#,##0
    F  entered values: F=116.8697431  fmt 0.0
[524]
    A  entered values: A=522
    B:E  entered values: B=16016547.43, C=118330461.5, D=134347008.9, E=3124576.709  fmt "$"#,##0
    F  entered values: F=42.99686693  fmt 0.0
[525]
    A  entered values: A=523
    B:E  entered values: B=57232067.95, C=472065166.6, D=529297234.5, E=2961295.566  fmt "$"#,##0
    F  entered values: F=178.7384011  fmt 0.0
[526]
    A  entered values: A=524
    B:E  entered values: B=20183088.11, C=141448429.3, D=161631517.4, E=3869350.948  fmt "$"#,##0
    F  entered values: F=41.77225574  fmt 0.0
[527]
    A  entered values: A=525
    B:E  entered values: B=38617940.83, C=319185930.6, D=357803871.5, E=2060572.135  fmt "$"#,##0
    F  entered values: F=173.6429729  fmt 0.0
[528]
    A  entered values: A=526
    B:E  entered values: B=32552012.84, C=268773645.8, D=301325658.6, E=4844239.035  fmt "$"#,##0
    F  entered values: F=62.2028881  fmt 0.0
[529]
    A  entered values: A=527
    B:E  entered values: B=21932862.29, C=267982657.5, D=289915519.8, E=2228323.34  fmt "$"#,##0
    F  entered values: F=130.1047808  fmt 0.0
[530]
    A  entered values: A=528
    B:E  entered values: B=6688107.375, C=113332712.5, D=120020819.9, E=2069949.938  fmt "$"#,##0
    F  entered values: F=57.98247469  fmt 0.0
[531]
    A  entered values: A=529
    B:E  entered values: B=18200830.62, C=121226979.4, D=139427810, E=1499780.814  fmt "$"#,##0
    F  entered values: F=92.96545786  fmt 0.0
[532]
    A  entered values: A=530
    B:E  entered values: B=11620530.61, C=111811359.6, D=123431890.2, E=1868960.738  fmt "$"#,##0
    F  entered values: F=66.04306217  fmt 0.0
[533]
    A  entered values: A=531
    B:E  entered values: B=55698359, C=353682270.3, D=409380629.3, E=2383170.934  fmt "$"#,##0
    F  entered values: F=171.7798012  fmt 0.0
[534]
    A  entered values: A=532
    B:E  entered values: B=13522121.35, C=117860036.7, D=131382158.1, E=1478617.97  fmt "$"#,##0
    F  entered values: F=88.85470132  fmt 0.0
[535]
    A  entered values: A=533
    B:E  entered values: B=13850910.32, C=146224707.8, D=160075618.1, E=2439841.346  fmt "$"#,##0
    F  entered values: F=65.60902757  fmt 0.0
[536]
    A  entered values: A=534
    B:E  entered values: B=658707.9609, C=5957867.392, D=6616575.352, E=2782091.415  fmt "$"#,##0
    F  entered values: F=2.378273883  fmt 0.0
[537]
    A  entered values: A=535
    B:E  entered values: B=5464789.57, C=38559554.18, D=44024343.75, E=1670633.499  fmt "$"#,##0
    F  entered values: F=26.35188614  fmt 0.0
[538]
    A  entered values: A=536
    B:E  entered values: B=9291240.026, C=67777854.08, D=77069094.11, E=2444801.542  fmt "$"#,##0
    F  entered values: F=31.52366063  fmt 0.0
[539]
    A  entered values: A=537
    B:E  entered values: B=14802539.69, C=137295637.9, D=152098177.6, E=947521.8532  fmt "$"#,##0
    F  entered values: F=160.5220788  fmt 0.0
[540]
    A  entered values: A=538
    B:E  entered values: B=20824641.79, C=130224298.5, D=151048940.3, E=2057021.045  fmt "$"#,##0
    F  entered values: F=73.43091634  fmt 0.0
[541]
    A  entered values: A=539
    B:E  entered values: B=25282300.46, C=116738313, D=142020613.4, E=2528488.835  fmt "$"#,##0
    F  entered values: F=56.16817899  fmt 0.0
[542]
    A  entered values: A=540
    B:E  entered values: B=29657632.91, C=225933933.7, D=255591566.6, E=2596748.931  fmt "$"#,##0
    F  entered values: F=98.42752355  fmt 0.0
[543]
    A  entered values: A=541
    B:E  entered values: B=42659801.4, C=222145877.3, D=264805678.7, E=4306731.072  fmt "$"#,##0
    F  entered values: F=61.48646719  fmt 0.0
[544]
    A  entered values: A=542
    B:E  entered values: B=10130350.48, C=79799511.26, D=89929861.74, E=3035165.658  fmt "$"#,##0
    F  entered values: F=29.62930919  fmt 0.0
[545]
    A  entered values: A=543
    B:E  entered values: B=12072964.35, C=41827380.3, D=53900344.65, E=2383901.879  fmt "$"#,##0
    F  entered values: F=22.61013556  fmt 0.0
[546]
    A  entered values: A=544
    B:E  entered values: B=20195386.54, C=196841410.6, D=217036797.1, E=1565826.212  fmt "$"#,##0
    F  entered values: F=138.6084838  fmt 0.0
[547]
    A  entered values: A=545
    B:E  entered values: B=34235932.05, C=316077729.5, D=350313661.5, E=1408059.551  fmt "$"#,##0
    F  entered values: F=248.7917939  fmt 0.0
[548]
    A  entered values: A=546
    B:E  entered values: B=52131826.3, C=395093324.8, D=447225151.1, E=1724690.667  fmt "$"#,##0
    F  entered values: F=259.3074572  fmt 0.0
[549]
    A  entered values: A=547
    B:E  entered values: B=10637378.18, C=126200527.9, D=136837906, E=2504414.224  fmt "$"#,##0
    F  entered values: F=54.63868744  fmt 0.0
[550]
    A  entered values: A=548
    B:E  entered values: B=15537105.23, C=377707825.5, D=393244930.7, E=3455780.168  fmt "$"#,##0
    F  entered values: F=113.7933872  fmt 0.0
[551]
    A  entered values: A=549
    B:E  entered values: B=16137678.76, C=125088857.7, D=141226536.5, E=1807679.052  fmt "$"#,##0
    F  entered values: F=78.12589098  fmt 0.0
[552]
    A  entered values: A=550
    B:E  entered values: B=9973966.548, C=38036507.63, D=48010474.18, E=656326.1249  fmt "$"#,##0
    F  entered values: F=73.15033236  fmt 0.0
[553]
    A  entered values: A=551
    B:E  entered values: B=24866162.16, C=162532034.9, D=187398197.1, E=2504677.513  fmt "$"#,##0
    F  entered values: F=74.81929154  fmt 0.0
[554]
    A  entered values: A=552
    B:E  entered values: B=8270251.713, C=89237138.23, D=97507389.95, E=3269336.38  fmt "$"#,##0
    F  entered values: F=29.82482639  fmt 0.0
[555]
    A  entered values: A=553
    B:E  entered values: B=9708488.602, C=90334497.45, D=100042986.1, E=1854007.868  fmt "$"#,##0
    F  entered values: F=53.96038916  fmt 0.0
[556]
    A  entered values: A=554
    B:E  entered values: B=18112044.57, C=193814596.3, D=211926640.9, E=3135022.474  fmt "$"#,##0
    F  entered values: F=67.59971984  fmt 0.0
[557]
    A  entered values: A=555
    B:E  entered values: B=7273151.753, C=113988387.9, D=121261539.6, E=4535201.565  fmt "$"#,##0
    F  entered values: F=26.73785011  fmt 0.0
[558]
    A  entered values: A=556
    B:E  entered values: B=19498573.65, C=162150169.1, D=181648742.7, E=3079359.671  fmt "$"#,##0
    F  entered values: F=58.98912829  fmt 0.0
[559]
    A  entered values: A=557
    B:E  entered values: B=22724961.74, C=234022292.4, D=256747254.2, E=1728008.025  fmt "$"#,##0
    F  entered values: F=148.5798969  fmt 0.0
[560]
    A  entered values: A=558
    B:E  entered values: B=14518520.04, C=99942640.73, D=114461160.8, E=1693124.493  fmt "$"#,##0
    F  entered values: F=67.60351129  fmt 0.0
[561]
    A  entered values: A=559
    B:E  entered values: B=19283580.91, C=109993293, D=129276873.9, E=2245820.987  fmt "$"#,##0
    F  entered values: F=57.56330296  fmt 0.0
[562]
    A  entered values: A=560
    B:E  entered values: B=26927176.68, C=198889641.8, D=225816818.5, E=3188265.529  fmt "$"#,##0
    F  entered values: F=70.82748172  fmt 0.0
[563]
    A  entered values: A=561
    B:E  entered values: B=13836369.05, C=135680645.9, D=149517015, E=2487357.62  fmt "$"#,##0
    F  entered values: F=60.11078333  fmt 0.0
[564]
    A  entered values: A=562
    B:E  entered values: B=4624015.121, C=29238238.99, D=33862254.11, E=2513109.668  fmt "$"#,##0
    F  entered values: F=13.47424449  fmt 0.0
[565]
    A  entered values: A=563
    B:E  entered values: B=6707695.055, C=29719618.14, D=36427313.19, E=2253517.737  fmt "$"#,##0
    F  entered values: F=16.16464454  fmt 0.0
[566]
    A  entered values: A=564
    B:E  entered values: B=11166589.61, C=56238974.44, D=67405564.05, E=2938868.779  fmt "$"#,##0
    F  entered values: F=22.93588762  fmt 0.0
[567]
    A  entered values: A=565
    B:E  entered values: B=67765665.51, C=374005477.2, D=441771142.7, E=3862022.064  fmt "$"#,##0
    F  entered values: F=114.38856  fmt 0.0
[568]
    A  entered values: A=566
    B:E  entered values: B=4699336.365, C=33507039.23, D=38206375.59, E=1715183.872  fmt "$"#,##0
    F  entered values: F=22.27538179  fmt 0.0
[569]
    A  entered values: A=567
    B:E  entered values: B=8810243.637, C=92094650.79, D=100904894.4, E=3740817.774  fmt "$"#,##0
    F  entered values: F=26.97402026  fmt 0.0
[570]
    A  entered values: A=568
    B:E  entered values: B=14772465.77, C=179299255.8, D=194071721.6, E=3299609.156  fmt "$"#,##0
    F  entered values: F=58.81657869  fmt 0.0
[571]
    A  entered values: A=569
    B:E  entered values: B=33632647.74, C=312575135.5, D=346207783.2, E=3111780.883  fmt "$"#,##0
    F  entered values: F=111.2571213  fmt 0.0
[572]
    A  entered values: A=570
    B:E  entered values: B=2635352.256, C=23701414.85, D=26336767.11, E=2160183.941  fmt "$"#,##0
    F  entered values: F=12.1919095  fmt 0.0
[573]
    A  entered values: A=571
    B:E  entered values: B=9207074.541, C=42459585.69, D=51666660.23, E=2754750.719  fmt "$"#,##0
    F  entered values: F=18.75547572  fmt 0.0
[574]
    A  entered values: A=572
    B:E  entered values: B=14424688.71, C=216013765.8, D=230438454.5, E=3125525.02  fmt "$"#,##0
    F  entered values: F=73.72791866  fmt 0.0
[575]
    A  entered values: A=573
    B:E  entered values: B=8900023.333, C=48882866.3, D=57782889.63, E=1364280.212  fmt "$"#,##0
    F  entered values: F=42.35412133  fmt 0.0
[576]
    A  entered values: A=574
    B:E  entered values: B=6181116.509, C=43355629.79, D=49536746.3, E=1397704.874  fmt "$"#,##0
    F  entered values: F=35.44149213  fmt 0.0
[577]
    A  entered values: A=575
    B:E  entered values: B=29740490.89, C=332153444.3, D=361893935.2, E=4320514.684  fmt "$"#,##0
    F  entered values: F=83.7617649  fmt 0.0
[578]
    A  entered values: A=576
    B:E  entered values: B=13933459.02, C=237170051.2, D=251103510.2, E=1760308.682  fmt "$"#,##0
    F  entered values: F=142.6474304  fmt 0.0
[579]
    A  entered values: A=577
    B:E  entered values: B=39810231.8, C=337907400.9, D=377717632.7, E=2954123.739  fmt "$"#,##0
    F  entered values: F=127.8611412  fmt 0.0
[580]
    A  entered values: A=578
    B:E  entered values: B=12094401.78, C=98571078.13, D=110665479.9, E=2973227.605  fmt "$"#,##0
    F  entered values: F=37.22065533  fmt 0.0
[581]
    A  entered values: A=579
    B:E  entered values: B=13203569.93, C=110124018.8, D=123327588.7, E=2089877.305  fmt "$"#,##0
    F  entered values: F=59.01187998  fmt 0.0
[582]
    A  entered values: A=580
    B:E  entered values: B=60432849.52, C=332109863.3, D=392542712.8, E=6281805.01  fmt "$"#,##0
    F  entered values: F=62.48884074  fmt 0.0
[583]
    A  entered values: A=581
    B:E  entered values: B=8200803.362, C=90273879.47, D=98474682.83, E=2659682.585  fmt "$"#,##0
    F  entered values: F=37.02497561  fmt 0.0
[584]
    A  entered values: A=582
    B:E  entered values: B=283338.6992, C=3988791.331, D=4272130.03, E=1095806.012  fmt "$"#,##0
    F  entered values: F=3.898618902  fmt 0.0
[585]
    A  entered values: A=583
    B:E  entered values: B=12138517.94, C=50859641.78, D=62998159.71, E=1983200.694  fmt "$"#,##0
    F  entered values: F=31.76590241  fmt 0.0
[586]
    A  entered values: A=584
    B:E  entered values: B=54141702.52, C=208230082.5, D=262371785.1, E=3551478.939  fmt "$"#,##0
    F  entered values: F=73.87676784  fmt 0.0
[587]
    A  entered values: A=585
    B:E  entered values: B=2249552.497, C=8240512.335, D=10490064.83, E=2280937.907  fmt "$"#,##0
    F  entered values: F=4.599013766  fmt 0.0
[588]
    A  entered values: A=586
    B:E  entered values: B=4629826.258, C=57901028.69, D=62530854.95, E=1206996.197  fmt "$"#,##0
    F  entered values: F=51.80700248  fmt 0.0
[589]
    A  entered values: A=587
    B:E  entered values: B=21806500.97, C=312432436.1, D=334238937.1, E=3720687.558  fmt "$"#,##0
    F  entered values: F=89.83257311  fmt 0.0
[590]
    A  entered values: A=588
    B:E  entered values: B=54297598.72, C=285258791.5, D=339556390.2, E=4407833.343  fmt "$"#,##0
    F  entered values: F=77.03476148  fmt 0.0
[591]
    A  entered values: A=589
    B:E  entered values: B=21712539.67, C=116581129.5, D=138293669.2, E=4501500.592  fmt "$"#,##0
    F  entered values: F=30.72168189  fmt 0.0
[592]
    A  entered values: A=590
    B:E  entered values: B=8857316.069, C=71078948.12, D=79936264.19, E=2253475.067  fmt "$"#,##0
    F  entered values: F=35.47244226  fmt 0.0
[593]
    A  entered values: A=591
    B:E  entered values: B=50401212.36, C=306457750.6, D=356858962.9, E=3575935.96  fmt "$"#,##0
    F  entered values: F=99.79456201  fmt 0.0
[594]
    A  entered values: A=592
    B:E  entered values: B=3912786.269, C=46899872.28, D=50812658.55, E=2671321.896  fmt "$"#,##0
    F  entered values: F=19.02154084  fmt 0.0
[595]
    A  entered values: A=593
    B:E  entered values: B=11444144.46, C=58934791.96, D=70378936.42, E=2550830.501  fmt "$"#,##0
    F  entered values: F=27.59059703  fmt 0.0
[596]
    A  entered values: A=594
    B:E  entered values: B=30447657.21, C=390266502.6, D=420714159.8, E=3193961.618  fmt "$"#,##0
    F  entered values: F=131.7217331  fmt 0.0
[597]
    A  entered values: A=595
    B:E  entered values: B=3844536.735, C=24421483.09, D=28266019.82, E=2022461.62  fmt "$"#,##0
    F  entered values: F=13.97604758  fmt 0.0
[598]
    A  entered values: A=596
    B:E  entered values: B=3259721.509, C=31824515.78, D=35084237.29, E=1283250.631  fmt "$"#,##0
    F  entered values: F=27.34012862  fmt 0.0
[599]
    A  entered values: A=597
    B:E  entered values: B=12832973.75, C=115894935.2, D=128727908.9, E=1427771.049  fmt "$"#,##0
    F  entered values: F=90.16004982  fmt 0.0
[600]
    A  entered values: A=598
    B:E  entered values: B=13062678.02, C=155412112.6, D=168474790.6, E=1943757.275  fmt "$"#,##0
    F  entered values: F=86.67480899  fmt 0.0
[601]
    A  entered values: A=599
    B:E  entered values: B=12726129.51, C=132630636.2, D=145356765.7, E=1403928.102  fmt "$"#,##0
    F  entered values: F=103.5357619  fmt 0.0
[602]
    A  entered values: A=600
    B:E  entered values: B=3122898.906, C=14075145.18, D=17198044.09, E=996504.3914  fmt "$"#,##0
    F  entered values: F=17.2583726  fmt 0.0
[603]
    A  entered values: A=601
    B:E  entered values: B=3849867.334, C=25357737.18, D=29207604.51, E=2345333.961  fmt "$"#,##0
    F  entered values: F=12.4534949  fmt 0.0
[604]
    A  entered values: A=602
    B:E  entered values: B=11110154.14, C=119833577, D=130943731.1, E=1548478.126  fmt "$"#,##0
    F  entered values: F=84.56285489  fmt 0.0
[605]
    A  entered values: A=603
    B:E  entered values: B=30126449.06, C=265837014.6, D=295963463.6, E=2388999.328  fmt "$"#,##0
    F  entered values: F=123.8859552  fmt 0.0
[606]
    A  entered values: A=604
    B:E  entered values: B=75059014.21, C=535161242.8, D=610220257, E=3164724.289  fmt "$"#,##0
    F  entered values: F=192.8194058  fmt 0.0
[607]
    A  entered values: A=605
    B:E  entered values: B=1190870.949, C=8786089.428, D=9976960.377, E=3452104.785  fmt "$"#,##0
    F  entered values: F=2.890109368  fmt 0.0
[608]
    A  entered values: A=606
    B:E  entered values: B=15833920.64, C=146121589.5, D=161955510.1, E=2502265.112  fmt "$"#,##0
    F  entered values: F=64.7235616  fmt 0.0
[609]
    A  entered values: A=607
    B:E  entered values: B=14019493.99, C=149233784.2, D=163253278.2, E=2294130.661  fmt "$"#,##0
    F  entered values: F=71.1612817  fmt 0.0
[610]
    A  entered values: A=608
    B:E  entered values: B=25406982.54, C=294837100.3, D=320244082.9, E=2195303.793  fmt "$"#,##0
    F  entered values: F=145.8768868  fmt 0.0
[611]
    A  entered values: A=609
    B:E  entered values: B=68001447.76, C=198046779.3, D=266048227.1, E=4677286.21  fmt "$"#,##0
    F  entered values: F=56.88089528  fmt 0.0
[612]
    A  entered values: A=610
    B:E  entered values: B=21521710.48, C=180667966.3, D=202189676.8, E=3241545.585  fmt "$"#,##0
    F  entered values: F=62.37446659  fmt 0.0
[613]
    A  entered values: A=611
    B:E  entered values: B=6384224.677, C=199763547.1, D=206147771.7, E=2518030.364  fmt "$"#,##0
    F  entered values: F=81.86865999  fmt 0.0
[614]
    A  entered values: A=612
    B:E  entered values: B=14622437.57, C=126384435.9, D=141006873.5, E=2217336.928  fmt "$"#,##0
    F  entered values: F=63.59289457  fmt 0.0
[615]
    A  entered values: A=613
    B:E  entered values: B=15310083.93, C=148319386.6, D=163629470.5, E=2240337.143  fmt "$"#,##0
    F  entered values: F=73.03787782  fmt 0.0
[616]
    A  entered values: A=614
    B:E  entered values: B=20392909.51, C=184045793.5, D=204438703, E=2328555.364  fmt "$"#,##0
    F  entered values: F=87.7963677  fmt 0.0
[617]
    A  entered values: A=615
    B:E  entered values: B=22163524.76, C=192057931.8, D=214221456.6, E=2698924.693  fmt "$"#,##0
    F  entered values: F=79.37289142  fmt 0.0
[618]
    A  entered values: A=616
    B:E  entered values: B=12837711.6, C=171566795.3, D=184404506.9, E=1657993.582  fmt "$"#,##0
    F  entered values: F=111.2214841  fmt 0.0
[619]
    A  entered values: A=617
    B:E  entered values: B=18342355.56, C=84434660.68, D=102777016.2, E=2161000.964  fmt "$"#,##0
    F  entered values: F=47.55991225  fmt 0.0
[620]
    A  entered values: A=618
    B:E  entered values: B=10713688.88, C=36911219.86, D=47624908.74, E=3525757.896  fmt "$"#,##0
    F  entered values: F=13.50770817  fmt 0.0
[621]
    A  entered values: A=619
    B:E  entered values: B=9987251.33, C=60248490.63, D=70235741.96, E=2611544.95  fmt "$"#,##0
    F  entered values: F=26.89432628  fmt 0.0
[622]
    A  entered values: A=620
    B:E  entered values: B=18420287.98, C=151218215.3, D=169638503.3, E=3699949.743  fmt "$"#,##0
    F  entered values: F=45.84886691  fmt 0.0
[623]
    A  entered values: A=621
    B:E  entered values: B=12031810.35, C=79331373.53, D=91363183.89, E=3666772.631  fmt "$"#,##0
    F  entered values: F=24.9165119  fmt 0.0
[624]
    A  entered values: A=622
    B:E  entered values: B=22175503.01, C=95568515.38, D=117744018.4, E=2193052.285  fmt "$"#,##0
    F  entered values: F=53.6895628  fmt 0.0
[625]
    A  entered values: A=623
    B:E  entered values: B=34834215.01, C=188451401.9, D=223285616.9, E=3262154.237  fmt "$"#,##0
    F  entered values: F=68.44728994  fmt 0.0
[626]
    A  entered values: A=624
    B:E  entered values: B=3881842.589, C=25807785.19, D=29689627.77, E=765778.6193  fmt "$"#,##0
    F  entered values: F=38.7705102  fmt 0.0
[627]
    A  entered values: A=625
    B:E  entered values: B=66248515.61, C=453492314.6, D=519740830.2, E=3249796.817  fmt "$"#,##0
    F  entered values: F=159.9302539  fmt 0.0
[628]
    A  entered values: A=626
    B:E  entered values: B=21969229.95, C=163666702.5, D=185635932.4, E=1466649.605  fmt "$"#,##0
    F  entered values: F=126.5714263  fmt 0.0
[629]
    A  entered values: A=627
    B:E  entered values: B=33231629.69, C=176577356.1, D=209808985.8, E=2055275.888  fmt "$"#,##0
    F  entered values: F=102.0831252  fmt 0.0
[630]
    A  entered values: A=628
    B:E  entered values: B=3852645.252, C=43711509.09, D=47564154.34, E=1970736.721  fmt "$"#,##0
    F  entered values: F=24.13521494  fmt 0.0
[631]
    A  entered values: A=629
    B:E  entered values: B=6872836.118, C=60553782.63, D=67426618.75, E=1184063.325  fmt "$"#,##0
    F  entered values: F=56.94511209  fmt 0.0
[632]
    A  entered values: A=630
    B:E  entered values: B=8538122.394, C=66283087.84, D=74821210.24, E=2250144.096  fmt "$"#,##0
    F  entered values: F=33.25174169  fmt 0.0
[633]
    A  entered values: A=631
    B:E  entered values: B=2252489.584, C=15609350.87, D=17861840.46, E=1893935.072  fmt "$"#,##0
    F  entered values: F=9.431073281  fmt 0.0
[634]
    A  entered values: A=632
    B:E  entered values: B=14499209.97, C=145161100.1, D=159660310, E=2734705.055  fmt "$"#,##0
    F  entered values: F=58.38300908  fmt 0.0
[635]
    A  entered values: A=633
    B:E  entered values: B=4403317.299, C=43657647.71, D=48060965.01, E=2070505.064  fmt "$"#,##0
    F  entered values: F=23.2121939  fmt 0.0
[636]
    A  entered values: A=634
    B:E  entered values: B=11347601.46, C=114820077.4, D=126167678.9, E=1753194.67  fmt "$"#,##0
    F  entered values: F=71.96444356  fmt 0.0
[637]
    A  entered values: A=635
    B:E  entered values: B=6849693.636, C=59409259.97, D=66258953.61, E=1190661.931  fmt "$"#,##0
    F  entered values: F=55.6488386  fmt 0.0
[638]
    A  entered values: A=636
    B:E  entered values: B=8105541.082, C=92873613.12, D=100979154.2, E=1943884.966  fmt "$"#,##0
    F  entered values: F=51.94708326  fmt 0.0
[639]
    A  entered values: A=637
    B:E  entered values: B=12969021.26, C=120837301.1, D=133806322.4, E=2914376.47  fmt "$"#,##0
    F  entered values: F=45.91250436  fmt 0.0
[640]
    A  entered values: A=638
    B:E  entered values: B=20546638.64, C=144045709, D=164592347.6, E=2575926.986  fmt "$"#,##0
    F  entered values: F=63.89635596  fmt 0.0
[641]
    A  entered values: A=639
    B:E  entered values: B=22006669.57, C=327713642.7, D=349720312.3, E=2700573.859  fmt "$"#,##0
    F  entered values: F=129.4985179  fmt 0.0
[642]
    A  entered values: A=640
    B:E  entered values: B=11786223.32, C=85921005.12, D=97707228.44, E=3934563.154  fmt "$"#,##0
    F  entered values: F=24.83305633  fmt 0.0
[643]
    A  entered values: A=641
    B:E  entered values: B=10030221.03, C=120024643.5, D=130054864.5, E=2183556.493  fmt "$"#,##0
    F  entered values: F=59.56102576  fmt 0.0
[644]
    A  entered values: A=642
    B:E  entered values: B=2664482.793, C=16720411.81, D=19384894.6, E=2619712.254  fmt "$"#,##0
    F  entered values: F=7.39962741  fmt 0.0
[645]
    A  entered values: A=643
    B:E  entered values: B=23553984.79, C=288176333.1, D=311730317.8, E=977659.7859  fmt "$"#,##0
    F  entered values: F=318.853575  fmt 0.0
[646]
    A  entered values: A=644
    B:E  entered values: B=7154607.342, C=61699429.27, D=68854036.62, E=1979243.889  fmt "$"#,##0
    F  entered values: F=34.78805063  fmt 0.0
[647]
    A  entered values: A=645
    B:E  entered values: B=7400832.248, C=62195817.53, D=69596649.78, E=1548835.1  fmt "$"#,##0
    F  entered values: F=44.93483507  fmt 0.0
[648]
    A  entered values: A=646
    B:E  entered values: B=21787822.43, C=263726210.2, D=285514032.6, E=2648663.401  fmt "$"#,##0
    F  entered values: F=107.7955139  fmt 0.0
[649]
    A  entered values: A=647
    B:E  entered values: B=17198851.9, C=134593680, D=151792531.9, E=2821268.128  fmt "$"#,##0
    F  entered values: F=53.80294427  fmt 0.0
[650]
    A  entered values: A=648
    B:E  entered values: B=8618163.79, C=63928852.88, D=72547016.67, E=5013433.481  fmt "$"#,##0
    F  entered values: F=14.47052543  fmt 0.0
[651]
    A  entered values: A=649
    B:E  entered values: B=3679654.103, C=38469527.42, D=42149181.53, E=2953695.589  fmt "$"#,##0
    F  entered values: F=14.26998154  fmt 0.0
[652]
    A  entered values: A=650
    B:E  entered values: B=36186713.55, C=351361732.7, D=387548446.3, E=4218824.477  fmt "$"#,##0
    F  entered values: F=91.8617137  fmt 0.0
[653]
    A  entered values: A=651
    B:E  entered values: B=26626548.75, C=128140337.3, D=154766886.1, E=3625561.525  fmt "$"#,##0
    F  entered values: F=42.68770092  fmt 0.0
[654]
    A  entered values: A=652
    B:E  entered values: B=12518954.6, C=66988375.96, D=79507330.56, E=1155146.247  fmt "$"#,##0
    F  entered values: F=68.82880047  fmt 0.0
[655]
    A  entered values: A=653
    B:E  entered values: B=4099322.833, C=44144655.23, D=48243978.06, E=3069991.48  fmt "$"#,##0
    F  entered values: F=15.71469445  fmt 0.0
[656]
    A  entered values: A=654
    B:E  entered values: B=24002172.25, C=208189446.3, D=232191618.5, E=2703797.228  fmt "$"#,##0
    F  entered values: F=85.87612121  fmt 0.0
[657]
    A  entered values: A=655
    B:E  entered values: B=10287168.66, C=232228303.7, D=242515472.4, E=2174278.561  fmt "$"#,##0
    F  entered values: F=111.5383634  fmt 0.0
[658]
    A  entered values: A=656
    B:E  entered values: B=5935872.505, C=97110169.57, D=103046042.1, E=3324105.396  fmt "$"#,##0
    F  entered values: F=30.99963142  fmt 0.0
[659]
    A  entered values: A=657
    B:E  entered values: B=16170676.74, C=176394547.5, D=192565224.2, E=3193234.563  fmt "$"#,##0
    F  entered values: F=60.30412749  fmt 0.0
[660]
    A  entered values: A=658
    B:E  entered values: B=4637950.284, C=37116769.69, D=41754719.97, E=2756546.349  fmt "$"#,##0
    F  entered values: F=15.14747611  fmt 0.0
[661]
    A  entered values: A=659
    B:E  entered values: B=64048532.09, C=287487644.1, D=351536176.2, E=2703085.262  fmt "$"#,##0
    F  entered values: F=130.049977  fmt 0.0
[662]
    A  entered values: A=660
    B:E  entered values: B=6063657.333, C=66317220.08, D=72380877.41, E=2190181.442  fmt "$"#,##0
    F  entered values: F=33.04789093  fmt 0.0
[663]
    A  entered values: A=661
    B:E  entered values: B=20958692.59, C=110499564.7, D=131458257.3, E=5599387.011  fmt "$"#,##0
    F  entered values: F=23.47725868  fmt 0.0
[664]
    A  entered values: A=662
    B:E  entered values: B=54198234.33, C=298289745.7, D=352487980, E=2089583.839  fmt "$"#,##0
    F  entered values: F=168.6881251  fmt 0.0
[665]
    A  entered values: A=663
    B:E  entered values: B=36628314.57, C=251342677, D=287970991.5, E=1668863.992  fmt "$"#,##0
    F  entered values: F=172.5550991  fmt 0.0
[666]
    A  entered values: A=664
    B:E  entered values: B=25794516.1, C=159486412.6, D=185280928.7, E=2729000.188  fmt "$"#,##0
    F  entered values: F=67.89333673  fmt 0.0
[667]
    A  entered values: A=665
    B:E  entered values: B=11653499.45, C=152202174.2, D=163855673.6, E=2312313.037  fmt "$"#,##0
    F  entered values: F=70.86223664  fmt 0.0
[668]
    A  entered values: A=666
    B:E  entered values: B=8488363.259, C=84587298.81, D=93075662.07, E=1672727.964  fmt "$"#,##0
    F  entered values: F=55.64303586  fmt 0.0
[669]
    A  entered values: A=667
    B:E  entered values: B=39050146.96, C=296294945, D=335345092, E=4045781.507  fmt "$"#,##0
    F  entered values: F=82.88759328  fmt 0.0
[670]
    A  entered values: A=668
    B:E  entered values: B=17248663.97, C=223970833.5, D=241219497.5, E=1742357.627  fmt "$"#,##0
    F  entered values: F=138.4443089  fmt 0.0
[671]
    A  entered values: A=669
    B:E  entered values: B=13342729.63, C=108133133.8, D=121475863.5, E=3202213.506  fmt "$"#,##0
    F  entered values: F=37.93496694  fmt 0.0
[672]
    A  entered values: A=670
    B:E  entered values: B=5856753.953, C=48530427.1, D=54387181.06, E=2499788.144  fmt "$"#,##0
    F  entered values: F=21.75671614  fmt 0.0
[673]
    A  entered values: A=671
    B:E  entered values: B=14149320.2, C=47713491.7, D=61862811.9, E=1632122.559  fmt "$"#,##0
    F  entered values: F=37.9032883  fmt 0.0
[674]
    A  entered values: A=672
    B:E  entered values: B=20422137.56, C=104180712.4, D=124602849.9, E=2388749.199  fmt "$"#,##0
    F  entered values: F=52.16238271  fmt 0.0
[675]
    A  entered values: A=673
    B:E  entered values: B=24909418.23, C=398377055.7, D=423286473.9, E=3175857.727  fmt "$"#,##0
    F  entered values: F=133.2825682  fmt 0.0
[676]
    A  entered values: A=674
    B:E  entered values: B=23105075.31, C=334865456.5, D=357970531.8, E=2889138.452  fmt "$"#,##0
    F  entered values: F=123.9021728  fmt 0.0
[677]
    A  entered values: A=675
    B:E  entered values: B=12124494.78, C=85809031.07, D=97933525.85, E=3203024.286  fmt "$"#,##0
    F  entered values: F=30.57533041  fmt 0.0
[678]
    A  entered values: A=676
    B:E  entered values: B=10645476.18, C=47447175.64, D=58092651.82, E=2029984.44  fmt "$"#,##0
    F  entered values: F=28.61728921  fmt 0.0
[679]
    A  entered values: A=677
    B:E  entered values: B=64372546.4, C=353703689.5, D=418076235.9, E=6291423.68  fmt "$"#,##0
    F  entered values: F=66.45176945  fmt 0.0
[680]
    A  entered values: A=678
    B:E  entered values: B=57234344.34, C=559167446.5, D=616401790.8, E=2457874.584  fmt "$"#,##0
    F  entered values: F=250.7865107  fmt 0.0
[681]
    A  entered values: A=679
    B:E  entered values: B=4225685.23, C=35070331.62, D=39296016.85, E=2397372.815  fmt "$"#,##0
    F  entered values: F=16.39128324  fmt 0.0
[682]
    A  entered values: A=680
    B:E  entered values: B=8323507.294, C=40415300.03, D=48738807.32, E=2820586.744  fmt "$"#,##0
    F  entered values: F=17.27966971  fmt 0.0
[683]
    A  entered values: A=681
    B:E  entered values: B=12016174.35, C=88189057.88, D=100205232.2, E=1101495.748  fmt "$"#,##0
    F  entered values: F=90.97196463  fmt 0.0
[684]
    A  entered values: A=682
    B:E  entered values: B=21516798.2, C=182479273.5, D=203996071.7, E=1865344.029  fmt "$"#,##0
    F  entered values: F=109.3610983  fmt 0.0
[685]
    A  entered values: A=683
    B:E  entered values: B=69749042.78, C=177815840, D=247564882.8, E=2385392.869  fmt "$"#,##0
    F  entered values: F=103.7836937  fmt 0.0
[686]
    A  entered values: A=684
    B:E  entered values: B=3785338.519, C=36494034.08, D=40279372.6, E=1846958.878  fmt "$"#,##0
    F  entered values: F=21.80848371  fmt 0.0
[687]
    A  entered values: A=685
    B:E  entered values: B=17946929.23, C=114657822, D=132604751.3, E=3175646.482  fmt "$"#,##0
    F  entered values: F=41.75677362  fmt 0.0
[688]
    A  entered values: A=686
    B:E  entered values: B=5770489.557, C=32701265.61, D=38471755.17, E=2852719.8  fmt "$"#,##0
    F  entered values: F=13.48599157  fmt 0.0
[689]
    A  entered values: A=687
    B:E  entered values: B=3900159.891, C=56065667.79, D=59965827.68, E=1826966.735  fmt "$"#,##0
    F  entered values: F=32.82261606  fmt 0.0
[690]
    A  entered values: A=688
    B:E  entered values: B=11571803.3, C=37346071.96, D=48917875.26, E=2274042.911  fmt "$"#,##0
    F  entered values: F=21.51141257  fmt 0.0
[691]
    A  entered values: A=689
    B:E  entered values: B=12865948.41, C=76735845.86, D=89601794.27, E=1670849.691  fmt "$"#,##0
    F  entered values: F=53.62648403  fmt 0.0
[692]
    A  entered values: A=690
    B:E  entered values: B=49219961.78, C=409297560.6, D=458517522.4, E=2530564.729  fmt "$"#,##0
    F  entered values: F=181.1917779  fmt 0.0
[693]
    A  entered values: A=691
    B:E  entered values: B=5002746.329, C=46618159.85, D=51620906.18, E=1996151.441  fmt "$"#,##0
    F  entered values: F=25.86021538  fmt 0.0
[694]
    A  entered values: A=692
    B:E  entered values: B=1360499.586, C=8883211.858, D=10243711.44, E=2100956.947  fmt "$"#,##0
    F  entered values: F=4.875736011  fmt 0.0
[695]
    A  entered values: A=693
    B:E  entered values: B=4756261.011, C=41925262.06, D=46681523.07, E=1262498.904  fmt "$"#,##0
    F  entered values: F=36.9754959  fmt 0.0
[696]
    A  entered values: A=694
    B:E  entered values: B=14400393.21, C=161153844, D=175554237.2, E=2146155.103  fmt "$"#,##0
    F  entered values: F=81.79941748  fmt 0.0
[697]
    A  entered values: A=695
    B:E  entered values: B=-2565612.668, C=-11113831.75, D=-13679444.42, E=3433857.312  fmt "$"#,##0
    F  entered values: F=-3.983696227  fmt 0.0
[698]
    A  entered values: A=696
    B:E  entered values: B=36088365.97, C=447185442.8, D=483273808.8, E=3744361.732  fmt "$"#,##0
    F  entered values: F=129.067073  fmt 0.0
[699]
    A  entered values: A=697
    B:E  entered values: B=2693578.428, C=22654031.42, D=25347609.85, E=2141146.943  fmt "$"#,##0
    F  entered values: F=11.83833269  fmt 0.0
[700]
    A  entered values: A=698
    B:E  entered values: B=39584759.34, C=505722378.9, D=545307138.2, E=1661219.35  fmt "$"#,##0
    F  entered values: F=328.2571554  fmt 0.0
[701]
    A  entered values: A=699
    B:E  entered values: B=5047968.703, C=44129407.38, D=49177376.08, E=2779582.09  fmt "$"#,##0
    F  entered values: F=17.69236327  fmt 0.0
[702]
    A  entered values: A=700
    B:E  entered values: B=9309618.633, C=97426832.7, D=106736451.3, E=2985636.927  fmt "$"#,##0
    F  entered values: F=35.74997695  fmt 0.0
[703]
    A  entered values: A=701
    B:E  entered values: B=41604826.03, C=608831245, D=650436071, E=4522784.001  fmt "$"#,##0
    F  entered values: F=143.8132068  fmt 0.0
[704]
    A  entered values: A=702
    B:E  entered values: B=6253286.938, C=32919208.21, D=39172495.15, E=2062270.993  fmt "$"#,##0
    F  entered values: F=18.99483399  fmt 0.0
[705]
    A  entered values: A=703
    B:E  entered values: B=33081957.67, C=212297388.7, D=245379346.3, E=4131919.109  fmt "$"#,##0
    F  entered values: F=59.38628997  fmt 0.0
[706]
    A  entered values: A=704
    B:E  entered values: B=6082894.572, C=66554422.86, D=72637317.43, E=2950767.945  fmt "$"#,##0
    F  entered values: F=24.61641131  fmt 0.0
[707]
    A  entered values: A=705
    B:E  entered values: B=9124288.767, C=85551100.01, D=94675388.78, E=2538148.83  fmt "$"#,##0
    F  entered values: F=37.30096032  fmt 0.0
[708]
    A  entered values: A=706
    B:E  entered values: B=8030370.641, C=89194775.34, D=97225145.98, E=2490009.942  fmt "$"#,##0
    F  entered values: F=39.04608746  fmt 0.0
[709]
    A  entered values: A=707
    B:E  entered values: B=6053508.661, C=48866994.35, D=54920503.01, E=812406.3625  fmt "$"#,##0
    F  entered values: F=67.60225615  fmt 0.0
[710]
    A  entered values: A=708
    B:E  entered values: B=6255179.031, C=44792169.18, D=51047348.21, E=2546657.131  fmt "$"#,##0
    F  entered values: F=20.04484529  fmt 0.0
[711]
    A  entered values: A=709
    B:E  entered values: B=1578373.29, C=14393700.27, D=15972073.56, E=1812454.2  fmt "$"#,##0
    F  entered values: F=8.812401193  fmt 0.0
[712]
    A  entered values: A=710
    B:E  entered values: B=13351965.72, C=66960767.95, D=80312733.67, E=1321438.335  fmt "$"#,##0
    F  entered values: F=60.77675482  fmt 0.0
[713]
    A  entered values: A=711
    B:E  entered values: B=3914544.486, C=46799863.46, D=50714407.95, E=2210200.768  fmt "$"#,##0
    F  entered values: F=22.94561141  fmt 0.0
[714]
    A  entered values: A=712
    B:E  entered values: B=17175479.33, C=183281643.3, D=200457122.6, E=3221177.819  fmt "$"#,##0
    F  entered values: F=62.23100179  fmt 0.0
[715]
    A  entered values: A=713
    B:E  entered values: B=7886287.128, C=145800922.5, D=153687209.7, E=1489325.867  fmt "$"#,##0
    F  entered values: F=103.1924665  fmt 0.0
[716]
    A  entered values: A=714
    B:E  entered values: B=36829352.6, C=303598741.8, D=340428094.4, E=4491584.014  fmt "$"#,##0
    F  entered values: F=75.7924361  fmt 0.0
[717]
    A  entered values: A=715
    B:E  entered values: B=10076177.85, C=84833074.49, D=94909252.34, E=1868317.97  fmt "$"#,##0
    F  entered values: F=50.79930391  fmt 0.0
[718]
    A  entered values: A=716
    B:E  entered values: B=9357215.68, C=124754863.8, D=134112079.5, E=2184195.373  fmt "$"#,##0
    F  entered values: F=61.40113706  fmt 0.0
[719]
    A  entered values: A=717
    B:E  entered values: B=2388848.808, C=11123242.66, D=13512091.47, E=1677827.391  fmt "$"#,##0
    F  entered values: F=8.053326312  fmt 0.0
[720]
    A  entered values: A=718
    B:E  entered values: B=17020258.6, C=184016585.1, D=201036843.7, E=2442984.907  fmt "$"#,##0
    F  entered values: F=82.29148004  fmt 0.0
[721]
    A  entered values: A=719
    B:E  entered values: B=9572256.007, C=76768471.72, D=86340727.73, E=2398707.266  fmt "$"#,##0
    F  entered values: F=35.99469137  fmt 0.0
[722]
    A  entered values: A=720
    B:E  entered values: B=12618189.39, C=58656772.35, D=71274961.74, E=2630034.903  fmt "$"#,##0
    F  entered values: F=27.10038625  fmt 0.0
[723]
    A  entered values: A=721
    B:E  entered values: B=6463657.553, C=74162620.08, D=80626277.63, E=2053277.389  fmt "$"#,##0
    F  entered values: F=39.26711416  fmt 0.0
[724]
    A  entered values: A=722
    B:E  entered values: B=11069968.26, C=59341462.42, D=70411430.69, E=3414450.185  fmt "$"#,##0
    F  entered values: F=20.62160139  fmt 0.0
[725]
    A  entered values: A=723
    B:E  entered values: B=33628759.66, C=152226928.8, D=185855688.4, E=3030448.839  fmt "$"#,##0
    F  entered values: F=61.3294262  fmt 0.0
[726]
    A  entered values: A=724
    B:E  entered values: B=5811922.088, C=44159816.88, D=49971738.97, E=2173008.8  fmt "$"#,##0
    F  entered values: F=22.9965654  fmt 0.0
[727]
    A  entered values: A=725
    B:E  entered values: B=59756022.05, C=272164276.6, D=331920298.6, E=3839338.929  fmt "$"#,##0
    F  entered values: F=86.45246091  fmt 0.0
[728]
    A  entered values: A=726
    B:E  entered values: B=28757607.37, C=358122180.7, D=386879788.1, E=1961668.279  fmt "$"#,##0
    F  entered values: F=197.2197809  fmt 0.0
[729]
    A  entered values: A=727
    B:E  entered values: B=12619349.96, C=202281802.9, D=214901152.9, E=1774658.226  fmt "$"#,##0
    F  entered values: F=121.0943886  fmt 0.0
[730]
    A  entered values: A=728
    B:E  entered values: B=6661491.351, C=71568666.26, D=78230157.61, E=2847962.131  fmt "$"#,##0
    F  entered values: F=27.46881946  fmt 0.0
[731]
    A  entered values: A=729
    B:E  entered values: B=16927233.02, C=201650508.8, D=218577741.9, E=2829313.642  fmt "$"#,##0
    F  entered values: F=77.25468771  fmt 0.0
[732]
    A  entered values: A=730
    B:E  entered values: B=16151350.32, C=108579542.7, D=124730893, E=3195027.026  fmt "$"#,##0
    F  entered values: F=39.0390729  fmt 0.0
[733]
    A  entered values: A=731
    B:E  entered values: B=17733902.13, C=115074986.9, D=132808889, E=801773.5563  fmt "$"#,##0
    F  entered values: F=165.6438878  fmt 0.0
[734]
    A  entered values: A=732
    B:E  entered values: B=10636381.9, C=143464448.2, D=154100830, E=3328660.268  fmt "$"#,##0
    F  entered values: F=46.29515109  fmt 0.0
[735]
    A  entered values: A=733
    B:E  entered values: B=9514625.119, C=76074998.09, D=85589623.21, E=1409612.859  fmt "$"#,##0
    F  entered values: F=60.71853182  fmt 0.0
[736]
    A  entered values: A=734
    B:E  entered values: B=6556516.09, C=37273179.77, D=43829695.86, E=3206155.171  fmt "$"#,##0
    F  entered values: F=13.6704849  fmt 0.0
[737]
    A  entered values: A=735
    B:E  entered values: B=13044619.76, C=57720608.45, D=70765228.21, E=2011620.563  fmt "$"#,##0
    F  entered values: F=35.17821876  fmt 0.0
[738]
    A  entered values: A=736
    B:E  entered values: B=6409776.536, C=28567179.19, D=34976955.72, E=1694062.371  fmt "$"#,##0
    F  entered values: F=20.64679337  fmt 0.0
[739]
    A  entered values: A=737
    B:E  entered values: B=10849773.49, C=228366979.4, D=239216752.9, E=2568672.676  fmt "$"#,##0
    F  entered values: F=93.12854654  fmt 0.0
[740]
    A  entered values: A=738
    B:E  entered values: B=8105733.319, C=49916325.71, D=58022059.03, E=2055686.713  fmt "$"#,##0
    F  entered values: F=28.2251467  fmt 0.0
[741]
    A  entered values: A=739
    B:E  entered values: B=19290790.49, C=126448591.6, D=145739382.1, E=4080564.849  fmt "$"#,##0
    F  entered values: F=35.71549222  fmt 0.0
[742]
    A  entered values: A=740
    B:E  entered values: B=14777461.77, C=149759110.2, D=164536571.9, E=2418708.932  fmt "$"#,##0
    F  entered values: F=68.02661114  fmt 0.0
[743]
    A  entered values: A=741
    B:E  entered values: B=41837193.21, C=237635298.3, D=279472491.5, E=2157778.652  fmt "$"#,##0
    F  entered values: F=129.5186099  fmt 0.0
[744]
    A  entered values: A=742
    B:E  entered values: B=10924236.74, C=42373389.62, D=53297626.35, E=1683417.504  fmt "$"#,##0
    F  entered values: F=31.66037315  fmt 0.0
[745]
    A  entered values: A=743
    B:E  entered values: B=9193183.768, C=50035836.28, D=59229020.04, E=1835409.182  fmt "$"#,##0
    F  entered values: F=32.27019927  fmt 0.0
[746]
    A  entered values: A=744
    B:E  entered values: B=14838174.75, C=119420885.8, D=134259060.6, E=1913786.689  fmt "$"#,##0
    F  entered values: F=70.15361814  fmt 0.0
[747]
    A  entered values: A=745
    B:E  entered values: B=8914421.132, C=85741275.55, D=94655696.69, E=1265132.283  fmt "$"#,##0
    F  entered values: F=74.81881376  fmt 0.0
[748]
    A  entered values: A=746
    B:E  entered values: B=11824837.45, C=221577528.1, D=233402365.5, E=3718725.576  fmt "$"#,##0
    F  entered values: F=62.76407355  fmt 0.0
[749]
    A  entered values: A=747
    B:E  entered values: B=8616456.181, C=62671012.28, D=71287468.47, E=2197422.582  fmt "$"#,##0
    F  entered values: F=32.4414016  fmt 0.0
[750]
    A  entered values: A=748
    B:E  entered values: B=7833130.581, C=37336142.97, D=45169273.55, E=2201557.154  fmt "$"#,##0
    F  entered values: F=20.51696612  fmt 0.0
[751]
    A  entered values: A=749
    B:E  entered values: B=18866396.07, C=179861237.5, D=198727633.5, E=2502798.38  fmt "$"#,##0
    F  entered values: F=79.40217445  fmt 0.0
[752]
    A  entered values: A=750
    B:E  entered values: B=12823721.75, C=153905475.2, D=166729196.9, E=3230578.943  fmt "$"#,##0
    F  entered values: F=51.60969593  fmt 0.0
[753]
    A  entered values: A=751
    B:E  entered values: B=17143526.09, C=159421912.4, D=176565438.5, E=1538151.814  fmt "$"#,##0
    F  entered values: F=114.7906448  fmt 0.0
[754]
    A  entered values: A=752
    B:E  entered values: B=10107133.95, C=66972933.94, D=77080067.89, E=2058160.509  fmt "$"#,##0
    F  entered values: F=37.45095077  fmt 0.0
[755]
    A  entered values: A=753
    B:E  entered values: B=1691794.199, C=15191529.53, D=16883323.73, E=1395999.023  fmt "$"#,##0
    F  entered values: F=12.0940799  fmt 0.0
[756]
    A  entered values: A=754
    B:E  entered values: B=10053299.35, C=70894897.71, D=80948197.06, E=2929975.676  fmt "$"#,##0
    F  entered values: F=27.62760037  fmt 0.0
[757]
    A  entered values: A=755
    B:E  entered values: B=37151312.55, C=232568511.7, D=269719824.2, E=5503994.714  fmt "$"#,##0
    F  entered values: F=49.00437559  fmt 0.0
[758]
    A  entered values: A=756
    B:E  entered values: B=15668880.07, C=76153929.21, D=91822809.29, E=2490361.895  fmt "$"#,##0
    F  entered values: F=36.87127138  fmt 0.0
[759]
    A  entered values: A=757
    B:E  entered values: B=21274538, C=174826450.9, D=196100988.9, E=2905690.145  fmt "$"#,##0
    F  entered values: F=67.48860997  fmt 0.0
[760]
    A  entered values: A=758
    B:E  entered values: B=7891954.517, C=57037745.45, D=64929699.97, E=3785552.218  fmt "$"#,##0
    F  entered values: F=17.15197578  fmt 0.0
[761]
    A  entered values: A=759
    B:E  entered values: B=6345117.562, C=54516901.96, D=60862019.52, E=2822065.86  fmt "$"#,##0
    F  entered values: F=21.56647737  fmt 0.0
[762]
    A  entered values: A=760
    B:E  entered values: B=3850149.839, C=56054667.45, D=59904817.29, E=2462100.884  fmt "$"#,##0
    F  entered values: F=24.33077283  fmt 0.0
[763]
    A  entered values: A=761
    B:E  entered values: B=10287532, C=133918262.5, D=144205794.5, E=3298035.731  fmt "$"#,##0
    F  entered values: F=43.72475203  fmt 0.0
[764]
    A  entered values: A=762
    B:E  entered values: B=13274730.59, C=125840031.7, D=139114762.3, E=2795555.496  fmt "$"#,##0
    F  entered values: F=49.76283337  fmt 0.0
[765]
    A  entered values: A=763
    B:E  entered values: B=5324284.177, C=37400455.37, D=42724739.55, E=2705571.694  fmt "$"#,##0
    F  entered values: F=15.79139065  fmt 0.0
[766]
    A  entered values: A=764
    B:E  entered values: B=50310583.92, C=384247430.8, D=434558014.8, E=2396424.98  fmt "$"#,##0
    F  entered values: F=181.335956  fmt 0.0
[767]
    A  entered values: A=765
    B:E  entered values: B=2692853.385, C=23473406.77, D=26166260.15, E=2355053.269  fmt "$"#,##0
    F  entered values: F=11.11068717  fmt 0.0
[768]
    A  entered values: A=766
    B:E  entered values: B=29998099.14, C=280949326.9, D=310947426, E=2016194.467  fmt "$"#,##0
    F  entered values: F=154.2249178  fmt 0.0
[769]
    A  entered values: A=767
    B:E  entered values: B=44017360.73, C=243756959.2, D=287774320, E=2965715.289  fmt "$"#,##0
    F  entered values: F=97.0336974  fmt 0.0
[770]
    A  entered values: A=768
    B:E  entered values: B=27088401.42, C=390714013.2, D=417802414.6, E=3496108.04  fmt "$"#,##0
    F  entered values: F=119.5050067  fmt 0.0
[771]
    A  entered values: A=769
    B:E  entered values: B=20449318.41, C=149442913.6, D=169892232, E=3559494.99  fmt "$"#,##0
    F  entered values: F=47.72930781  fmt 0.0
[772]
    A  entered values: A=770
    B:E  entered values: B=24429155.5, C=329541772.5, D=353970928, E=3828868.585  fmt "$"#,##0
    F  entered values: F=92.44791776  fmt 0.0
[773]
    A  entered values: A=771
    B:E  entered values: B=5462883.255, C=59414442.67, D=64877325.93, E=3078904.586  fmt "$"#,##0
    F  entered values: F=21.07156104  fmt 0.0
[774]
    A  entered values: A=772
    B:E  entered values: B=4455193.437, C=33629196.5, D=38084389.94, E=2053511.339  fmt "$"#,##0
    F  entered values: F=18.54598473  fmt 0.0
[775]
    A  entered values: A=773
    B:E  entered values: B=73282215.85, C=576328562.2, D=649610778.1, E=3083762.698  fmt "$"#,##0
    F  entered values: F=210.6552422  fmt 0.0
[776]
    A  entered values: A=774
    B:E  entered values: B=30013881.52, C=136885567.2, D=166899448.7, E=3937543.906  fmt "$"#,##0
    F  entered values: F=42.38668892  fmt 0.0
[777]
    A  entered values: A=775
    B:E  entered values: B=24042520.46, C=150708855.5, D=174751375.9, E=4052760.926  fmt "$"#,##0
    F  entered values: F=43.11909316  fmt 0.0
[778]
    A  entered values: A=776
    B:E  entered values: B=618760.3464, C=10057225.35, D=10675985.69, E=2523807.489  fmt "$"#,##0
    F  entered values: F=4.230110949  fmt 0.0
[779]
    A  entered values: A=777
    B:E  entered values: B=2790015.04, C=13428123.87, D=16218138.91, E=842864.9703  fmt "$"#,##0
    F  entered values: F=19.24168103  fmt 0.0
[780]
    A  entered values: A=778
    B:E  entered values: B=7935247.747, C=50368474.67, D=58303722.42, E=2519949.157  fmt "$"#,##0
    F  entered values: F=23.13686459  fmt 0.0
[781]
    A  entered values: A=779
    B:E  entered values: B=8342851.157, C=77419934.71, D=85762785.87, E=1540021.867  fmt "$"#,##0
    F  entered values: F=55.68932995  fmt 0.0
[782]
    A  entered values: A=780
    B:E  entered values: B=13701208.67, C=147018798.6, D=160720007.3, E=1960811.757  fmt "$"#,##0
    F  entered values: F=81.96605651  fmt 0.0
[783]
    A  entered values: A=781
    B:E  entered values: B=17842181.36, C=182223775.1, D=200065956.5, E=1004180.066  fmt "$"#,##0
    F  entered values: F=199.2331489  fmt 0.0
[784]
    A  entered values: A=782
    B:E  entered values: B=3988061.347, C=52862702.47, D=56850763.82, E=1896574.184  fmt "$"#,##0
    F  entered values: F=29.9755023  fmt 0.0
[785]
    A  entered values: A=783
    B:E  entered values: B=4992152.572, C=60335352.05, D=65327504.62, E=1199272.635  fmt "$"#,##0
    F  entered values: F=54.47260506  fmt 0.0
[786]
    A  entered values: A=784
    B:E  entered values: B=33000482.57, C=277172972.8, D=310173455.4, E=2146642.508  fmt "$"#,##0
    F  entered values: F=144.4923662  fmt 0.0
[787]
    A  entered values: A=785
    B:E  entered values: B=25438522.17, C=174312712.4, D=199751234.6, E=1444580.929  fmt "$"#,##0
    F  entered values: F=138.2762506  fmt 0.0
[788]
    A  entered values: A=786
    B:E  entered values: B=10387725.3, C=60507323.35, D=70895048.66, E=2343836.031  fmt "$"#,##0
    F  entered values: F=30.24744382  fmt 0.0
[789]
    A  entered values: A=787
    B:E  entered values: B=5405705.727, C=39679725.16, D=45085430.88, E=2106788.947  fmt "$"#,##0
    F  entered values: F=21.40006997  fmt 0.0
[790]
    A  entered values: A=788
    B:E  entered values: B=20894620.86, C=165522478.9, D=186417099.8, E=3101302.295  fmt "$"#,##0
    F  entered values: F=60.10929669  fmt 0.0
[791]
    A  entered values: A=789
    B:E  entered values: B=81648476.9, C=494697499.9, D=576345976.8, E=3432001.211  fmt "$"#,##0
    F  entered values: F=167.9329177  fmt 0.0
[792]
    A  entered values: A=790
    B:E  entered values: B=9799028.676, C=64398369.56, D=74197398.23, E=1873046.49  fmt "$"#,##0
    F  entered values: F=39.61321762  fmt 0.0
[793]
    A  entered values: A=791
    B:E  entered values: B=24486208.68, C=152354560.9, D=176840769.6, E=2370392.61  fmt "$"#,##0
    F  entered values: F=74.60399972  fmt 0.0
[794]
    A  entered values: A=792
    B:E  entered values: B=2697762.203, C=63397698.93, D=66095461.13, E=2275710.347  fmt "$"#,##0
    F  entered values: F=29.04388127  fmt 0.0
[795]
    A  entered values: A=793
    B:E  entered values: B=11372697.99, C=46956071.52, D=58328769.52, E=1424052.939  fmt "$"#,##0
    F  entered values: F=40.95969182  fmt 0.0
[796]
    A  entered values: A=794
    B:E  entered values: B=22395182.59, C=183373586.2, D=205768768.8, E=2110176.751  fmt "$"#,##0
    F  entered values: F=97.51257503  fmt 0.0
[797]
    A  entered values: A=795
    B:E  entered values: B=46612531.7, C=485064437.2, D=531676968.9, E=4078430.581  fmt "$"#,##0
    F  entered values: F=130.3631283  fmt 0.0
[798]
    A  entered values: A=796
    B:E  entered values: B=5660875.867, C=58227465.38, D=63888341.25, E=1980513.207  fmt "$"#,##0
    F  entered values: F=32.25847775  fmt 0.0
[799]
    A  entered values: A=797
    B:E  entered values: B=15606498.01, C=121712660.4, D=137319158.4, E=2382906.959  fmt "$"#,##0
    F  entered values: F=57.62673943  fmt 0.0
[800]
    A  entered values: A=798
    B:E  entered values: B=28018068.07, C=269027811.9, D=297045880, E=2272107.106  fmt "$"#,##0
    F  entered values: F=130.7358615  fmt 0.0
[801]
    A  entered values: A=799
    B:E  entered values: B=6995255.093, C=113004681.7, D=119999936.8, E=1872104.499  fmt "$"#,##0
    F  entered values: F=64.09895223  fmt 0.0
[802]
    A  entered values: A=800
    B:E  entered values: B=24054433.78, C=102484577.1, D=126539010.9, E=3294832.52  fmt "$"#,##0
    F  entered values: F=38.40529377  fmt 0.0
[803]
    A  entered values: A=801
    B:E  entered values: B=16153216.39, C=188099527.6, D=204252744, E=1802544.7  fmt "$"#,##0
    F  entered values: F=113.3135528  fmt 0.0
[804]
    A  entered values: A=802
    B:E  entered values: B=9368272.197, C=132916515.9, D=142284788.1, E=2610449.736  fmt "$"#,##0
    F  entered values: F=54.50585243  fmt 0.0
[805]
    A  entered values: A=803
    B:E  entered values: B=32514790.97, C=342882437.1, D=375397228.1, E=1796350.544  fmt "$"#,##0
    F  entered values: F=208.9777128  fmt 0.0
[806]
    A  entered values: A=804
    B:E  entered values: B=20532230.53, C=185175165.8, D=205707396.4, E=1758714.746  fmt "$"#,##0
    F  entered values: F=116.9646168  fmt 0.0
[807]
    A  entered values: A=805
    B:E  entered values: B=31200609.2, C=95927158, D=127127767.2, E=5929270.189  fmt "$"#,##0
    F  entered values: F=21.44071077  fmt 0.0
[808]
    A  entered values: A=806
    B:E  entered values: B=10563899.64, C=187413932.9, D=197977832.5, E=2356718.745  fmt "$"#,##0
    F  entered values: F=84.00571047  fmt 0.0
[809]
    A  entered values: A=807
    B:E  entered values: B=82681235.61, C=329707967.2, D=412389202.8, E=4256308.211  fmt "$"#,##0
    F  entered values: F=96.88894279  fmt 0.0
[810]
    A  entered values: A=808
    B:E  entered values: B=3971195.018, C=27568439.6, D=31539634.62, E=1053199.149  fmt "$"#,##0
    F  entered values: F=29.94650599  fmt 0.0
[811]
    A  entered values: A=809
    B:E  entered values: B=19599291.34, C=187845254.8, D=207444546.1, E=2343911.04  fmt "$"#,##0
    F  entered values: F=88.5035919  fmt 0.0
[812]
    A  entered values: A=810
    B:E  entered values: B=10475573.24, C=73565431.06, D=84041004.3, E=1232362.291  fmt "$"#,##0
    F  entered values: F=68.19504693  fmt 0.0
[813]
    A  entered values: A=811
    B:E  entered values: B=17586929.33, C=67942095.47, D=85529024.8, E=3017539.529  fmt "$"#,##0
    F  entered values: F=28.34396169  fmt 0.0
[814]
    A  entered values: A=812
    B:E  entered values: B=29431102.55, C=132444124.7, D=161875227.3, E=2012461.54  fmt "$"#,##0
    F  entered values: F=80.4364327  fmt 0.0
[815]
    A  entered values: A=813
    B:E  entered values: B=10754898.29, C=103169887, D=113924785.3, E=2950815.278  fmt "$"#,##0
    F  entered values: F=38.6079014  fmt 0.0
[816]
    A  entered values: A=814
    B:E  entered values: B=67017609.76, C=557915292.7, D=624932902.5, E=2821333.85  fmt "$"#,##0
    F  entered values: F=221.5026423  fmt 0.0
[817]
    A  entered values: A=815
    B:E  entered values: B=8789914.574, C=106680827, D=115470741.6, E=1760849.054  fmt "$"#,##0
    F  entered values: F=65.57674057  fmt 0.0
[818]
    A  entered values: A=816
    B:E  entered values: B=8132693.182, C=114885274.7, D=123017967.9, E=1874156.068  fmt "$"#,##0
    F  entered values: F=65.63912685  fmt 0.0
[819]
    A  entered values: A=817
    B:E  entered values: B=17689176.49, C=106552355.9, D=124241532.4, E=2971156.71  fmt "$"#,##0
    F  entered values: F=41.81587998  fmt 0.0
[820]
    A  entered values: A=818
    B:E  entered values: B=-1309556.544, C=-13200479.45, D=-14510036, E=2143557.967  fmt "$"#,##0
    F  entered values: F=-6.769136277  fmt 0.0
[821]
    A  entered values: A=819
    B:E  entered values: B=9688327.887, C=90759742.7, D=100448070.6, E=3383914.208  fmt "$"#,##0
    F  entered values: F=29.68398855  fmt 0.0
[822]
    A  entered values: A=820
    B:E  entered values: B=2876711.11, C=32191846.78, D=35068557.89, E=3327287.977  fmt "$"#,##0
    F  entered values: F=10.53968221  fmt 0.0
[823]
    A  entered values: A=821
    B:E  entered values: B=3709192.766, C=32979615.79, D=36688808.56, E=1186597.819  fmt "$"#,##0
    F  entered values: F=30.91932916  fmt 0.0
[824]
    A  entered values: A=822
    B:E  entered values: B=24951212.45, C=261562109.3, D=286513321.8, E=2293743.998  fmt "$"#,##0
    F  entered values: F=124.9107668  fmt 0.0
[825]
    A  entered values: A=823
    B:E  entered values: B=21229940.71, C=399365904.7, D=420595845.4, E=4609438.52  fmt "$"#,##0
    F  entered values: F=91.24665479  fmt 0.0
[826]
    A  entered values: A=824
    B:E  entered values: B=462541.8944, C=5528525.407, D=5991067.302, E=3532939.467  fmt "$"#,##0
    F  entered values: F=1.695774116  fmt 0.0
[827]
    A  entered values: A=825
    B:E  entered values: B=11785752.37, C=108026962.3, D=119812714.7, E=2377555.041  fmt "$"#,##0
    F  entered values: F=50.39324543  fmt 0.0
[828]
    A  entered values: A=826
    B:E  entered values: B=21978141.85, C=116690955.5, D=138669097.3, E=1347924.429  fmt "$"#,##0
    F  entered values: F=102.8760176  fmt 0.0
[829]
    A  entered values: A=827
    B:E  entered values: B=27343152.62, C=118316350.3, D=145659502.9, E=2599613.842  fmt "$"#,##0
    F  entered values: F=56.03120762  fmt 0.0
[830]
    A  entered values: A=828
    B:E  entered values: B=8808810.63, C=63839787.81, D=72648598.44, E=3371044.699  fmt "$"#,##0
    F  entered values: F=21.55076687  fmt 0.0
[831]
    A  entered values: A=829
    B:E  entered values: B=72110534.83, C=282052126.3, D=354162661.1, E=2807283.625  fmt "$"#,##0
    F  entered values: F=126.1584893  fmt 0.0
[832]
    A  entered values: A=830
    B:E  entered values: B=7057303.57, C=65497186.24, D=72554489.82, E=3876902.739  fmt "$"#,##0
    F  entered values: F=18.71454991  fmt 0.0
[833]
    A  entered values: A=831
    B:E  entered values: B=7161851.684, C=76260857.23, D=83422708.92, E=2748869.934  fmt "$"#,##0
    F  entered values: F=30.34800152  fmt 0.0
[834]
    A  entered values: A=832
    B:E  entered values: B=3371445.308, C=36883714.17, D=40255159.48, E=1952118.636  fmt "$"#,##0
    F  entered values: F=20.62126693  fmt 0.0
[835]
    A  entered values: A=833
    B:E  entered values: B=14640531.24, C=127867617, D=142508148.2, E=1329061.847  fmt "$"#,##0
    F  entered values: F=107.2246176  fmt 0.0
[836]
    A  entered values: A=834
    B:E  entered values: B=30745448.26, C=188000927, D=218746375.2, E=3028209.257  fmt "$"#,##0
    F  entered values: F=72.2362151  fmt 0.0
[837]
    A  entered values: A=835
    B:E  entered values: B=31597410.68, C=376113304, D=407710714.7, E=3936627.948  fmt "$"#,##0
    F  entered values: F=103.568516  fmt 0.0
[838]
    A  entered values: A=836
    B:E  entered values: B=12323984, C=76410790.39, D=88734774.39, E=2283386.027  fmt "$"#,##0
    F  entered values: F=38.86104817  fmt 0.0
[839]
    A  entered values: A=837
    B:E  entered values: B=-1498226.474, C=-16584279.76, D=-18082506.23, E=2314791.564  fmt "$"#,##0
    F  entered values: F=-7.811721158  fmt 0.0
[840]
    A  entered values: A=838
    B:E  entered values: B=7481759.965, C=69185307.62, D=76667067.59, E=2513824.247  fmt "$"#,##0
    F  entered values: F=30.49818128  fmt 0.0
[841]
    A  entered values: A=839
    B:E  entered values: B=24965077.51, C=232977628.2, D=257942705.7, E=2996834.301  fmt "$"#,##0
    F  entered values: F=86.07172762  fmt 0.0
[842]
    A  entered values: A=840
    B:E  entered values: B=16928656.61, C=149170238.6, D=166098895.2, E=2569354.473  fmt "$"#,##0
    F  entered values: F=64.64615798  fmt 0.0
[843]
    A  entered values: A=841
    B:E  entered values: B=3660038.307, C=32335946.83, D=35995985.14, E=3226057.138  fmt "$"#,##0
    F  entered values: F=11.15788828  fmt 0.0
[844]
    A  entered values: A=842
    B:E  entered values: B=12993089.87, C=74602218.38, D=87595308.26, E=1748843.827  fmt "$"#,##0
    F  entered values: F=50.08755323  fmt 0.0
[845]
    A  entered values: A=843
    B:E  entered values: B=25001730.74, C=112230528, D=137232258.8, E=3317640.311  fmt "$"#,##0
    F  entered values: F=41.36441745  fmt 0.0
[846]
    A  entered values: A=844
    B:E  entered values: B=44257963.2, C=412482270, D=456740233.2, E=3099807.361  fmt "$"#,##0
    F  entered values: F=147.3447153  fmt 0.0
[847]
    A  entered values: A=845
    B:E  entered values: B=3416013.403, C=40005912.08, D=43421925.48, E=1420144.154  fmt "$"#,##0
    F  entered values: F=30.57571681  fmt 0.0
[848]
    A  entered values: A=846
    B:E  entered values: B=13804852.16, C=51292533.85, D=65097386.01, E=1549437.378  fmt "$"#,##0
    F  entered values: F=42.01356373  fmt 0.0
[849]
    A  entered values: A=847
    B:E  entered values: B=2178590.472, C=17551672.54, D=19730263.01, E=1215198.046  fmt "$"#,##0
    F  entered values: F=16.23625308  fmt 0.0
[850]
    A  entered values: A=848
    B:E  entered values: B=7119555.289, C=92309717.28, D=99429272.57, E=2341103.144  fmt "$"#,##0
    F  entered values: F=42.47112001  fmt 0.0
[851]
    A  entered values: A=849
    B:E  entered values: B=12234255.17, C=117461431.2, D=129695686.3, E=1894450.973  fmt "$"#,##0
    F  entered values: F=68.46083018  fmt 0.0
[852]
    A  entered values: A=850
    B:E  entered values: B=5690952.469, C=77180593.1, D=82871545.57, E=2357357.448  fmt "$"#,##0
    F  entered values: F=35.15442498  fmt 0.0
[853]
    A  entered values: A=851
    B:E  entered values: B=16705503.75, C=230176561.5, D=246882065.3, E=2254832.53  fmt "$"#,##0
    F  entered values: F=109.4902003  fmt 0.0
[854]
    A  entered values: A=852
    B:E  entered values: B=5105891.889, C=98681070.6, D=103786962.5, E=2944730.057  fmt "$"#,##0
    F  entered values: F=35.24498357  fmt 0.0
[855]
    A  entered values: A=853
    B:E  entered values: B=6955853.774, C=24218189.55, D=31174043.32, E=2892760.324  fmt "$"#,##0
    F  entered values: F=10.77657318  fmt 0.0
[856]
    A  entered values: A=854
    B:E  entered values: B=31290983.15, C=154919525.4, D=186210508.5, E=3628630.624  fmt "$"#,##0
    F  entered values: F=51.3170195  fmt 0.0
[857]
    A  entered values: A=855
    B:E  entered values: B=3928654.279, C=37454045.69, D=41382699.97, E=3449867.431  fmt "$"#,##0
    F  entered values: F=11.99544643  fmt 0.0
[858]
    A  entered values: A=856
    B:E  entered values: B=62703744.32, C=569968674.3, D=632672418.6, E=3057467.417  fmt "$"#,##0
    F  entered values: F=206.9269537  fmt 0.0
[859]
    A  entered values: A=857
    B:E  entered values: B=1851805.534, C=30521612.12, D=32373417.65, E=1729388.73  fmt "$"#,##0
    F  entered values: F=18.71957246  fmt 0.0
[860]
    A  entered values: A=858
    B:E  entered values: B=14050952.54, C=207524606.6, D=221575559.1, E=4502636.74  fmt "$"#,##0
    F  entered values: F=49.21017883  fmt 0.0
[861]
    A  entered values: A=859
    B:E  entered values: B=18808458.64, C=206016757.3, D=224825215.9, E=2803842.501  fmt "$"#,##0
    F  entered values: F=80.18468078  fmt 0.0
[862]
    A  entered values: A=860
    B:E  entered values: B=24392551.17, C=162229358.1, D=186621909.3, E=3641348.876  fmt "$"#,##0
    F  entered values: F=51.25076328  fmt 0.0
[863]
    A  entered values: A=861
    B:E  entered values: B=51069814.77, C=248734318.3, D=299804133, E=3329082.25  fmt "$"#,##0
    F  entered values: F=90.05609069  fmt 0.0
[864]
    A  entered values: A=862
    B:E  entered values: B=3079238.608, C=34790104.6, D=37869343.2, E=1428692.968  fmt "$"#,##0
    F  entered values: F=26.50628515  fmt 0.0
[865]
    A  entered values: A=863
    B:E  entered values: B=9195869.977, C=75905376.37, D=85101246.35, E=2892113.363  fmt "$"#,##0
    F  entered values: F=29.42528029  fmt 0.0
[866]
    A  entered values: A=864
    B:E  entered values: B=24323091.38, C=219685979.5, D=244009070.9, E=2707234.56  fmt "$"#,##0
    F  entered values: F=90.13222369  fmt 0.0
[867]
    A  entered values: A=865
    B:E  entered values: B=19166281.6, C=139205000.3, D=158371281.9, E=2550183.929  fmt "$"#,##0
    F  entered values: F=62.10190569  fmt 0.0
[868]
    A  entered values: A=866
    B:E  entered values: B=4368300.58, C=30532543.62, D=34900844.2, E=1913828.46  fmt "$"#,##0
    F  entered values: F=18.23614025  fmt 0.0
[869]
    A  entered values: A=867
    B:E  entered values: B=21289796.97, C=185450048.1, D=206739845, E=1823599.843  fmt "$"#,##0
    F  entered values: F=113.3690847  fmt 0.0
[870]
    A  entered values: A=868
    B:E  entered values: B=10912954.03, C=122635010.1, D=133547964.1, E=1808734.841  fmt "$"#,##0
    F  entered values: F=73.83501499  fmt 0.0
[871]
    A  entered values: A=869
    B:E  entered values: B=4621.896904, C=62194.57437, D=66816.47128, E=5624698.207  fmt "$"#,##0
    F  entered values: F=0.01187912112  fmt 0.0
[872]
    A  entered values: A=870
    B:E  entered values: B=11757312.15, C=69367746.44, D=81125058.58, E=3579877.342  fmt "$"#,##0
    F  entered values: F=22.66140732  fmt 0.0
[873]
    A  entered values: A=871
    B:E  entered values: B=26088553.37, C=239162384.1, D=265250937.5, E=3133032.339  fmt "$"#,##0
    F  entered values: F=84.66268738  fmt 0.0
[874]
    A  entered values: A=872
    B:E  entered values: B=7013501.938, C=61955813.03, D=68969314.97, E=1499626.997  fmt "$"#,##0
    F  entered values: F=45.99097982  fmt 0.0
[875]
    A  entered values: A=873
    B:E  entered values: B=36676950.34, C=98412858.15, D=135089808.5, E=3419355.978  fmt "$"#,##0
    F  entered values: F=39.50738366  fmt 0.0
[876]
    A  entered values: A=874
    B:E  entered values: B=33922838.06, C=285862443.9, D=319785282, E=3644046.21  fmt "$"#,##0
    F  entered values: F=87.75555072  fmt 0.0
[877]
    A  entered values: A=875
    B:E  entered values: B=24154629.42, C=201556058.9, D=225710688.3, E=3027201.105  fmt "$"#,##0
    F  entered values: F=74.56085028  fmt 0.0
[878]
    A  entered values: A=876
    B:E  entered values: B=12759045.86, C=68061871.08, D=80820916.94, E=1277310.438  fmt "$"#,##0
    F  entered values: F=63.27429457  fmt 0.0
[879]
    A  entered values: A=877
    B:E  entered values: B=24139164.83, C=238339740.2, D=262478905, E=1732278.133  fmt "$"#,##0
    F  entered values: F=151.5223797  fmt 0.0
[880]
    A  entered values: A=878
    B:E  entered values: B=2907386.733, C=33387349.52, D=36294736.26, E=725747.376  fmt "$"#,##0
    F  entered values: F=50.01015154  fmt 0.0
[881]
    A  entered values: A=879
    B:E  entered values: B=55430158.9, C=483630064.6, D=539060223.5, E=5783246.649  fmt "$"#,##0
    F  entered values: F=93.21065765  fmt 0.0
[882]
    A  entered values: A=880
    B:E  entered values: B=37414777.96, C=340021282.5, D=377436060.5, E=2034371.497  fmt "$"#,##0
    F  entered values: F=185.5295658  fmt 0.0
[883]
    A  entered values: A=881
    B:E  entered values: B=7398941.765, C=59784336.53, D=67183278.29, E=2026315.522  fmt "$"#,##0
    F  entered values: F=33.15538847  fmt 0.0
[884]
    A  entered values: A=882
    B:E  entered values: B=5943626.883, C=75288196, D=81231822.88, E=2601019.082  fmt "$"#,##0
    F  entered values: F=31.23076776  fmt 0.0
[885]
    A  entered values: A=883
    B:E  entered values: B=12131452.62, C=58025954.64, D=70157407.25, E=2267668.076  fmt "$"#,##0
    F  entered values: F=30.93812891  fmt 0.0
[886]
    A  entered values: A=884
    B:E  entered values: B=50491702.49, C=490224918.2, D=540716620.7, E=2565064.773  fmt "$"#,##0
    F  entered values: F=210.8003768  fmt 0.0
[887]
    A  entered values: A=885
    B:E  entered values: B=30236940.2, C=150911771.3, D=181148711.5, E=2736407.313  fmt "$"#,##0
    F  entered values: F=66.19946917  fmt 0.0
[888]
    A  entered values: A=886
    B:E  entered values: B=31026816.4, C=125273056.6, D=156299873, E=2214116.306  fmt "$"#,##0
    F  entered values: F=70.59244025  fmt 0.0
[889]
    A  entered values: A=887
    B:E  entered values: B=25127027.93, C=152079822.1, D=177206850.1, E=2742406.466  fmt "$"#,##0
    F  entered values: F=64.61728131  fmt 0.0
[890]
    A  entered values: A=888
    B:E  entered values: B=13332519.88, C=79858376.79, D=93190896.68, E=2311861.006  fmt "$"#,##0
    F  entered values: F=40.30990463  fmt 0.0
[891]
    A  entered values: A=889
    B:E  entered values: B=5334697.999, C=50230004.11, D=55564702.11, E=3369552.614  fmt "$"#,##0
    F  entered values: F=16.49023134  fmt 0.0
[892]
    A  entered values: A=890
    B:E  entered values: B=6744795.155, C=44888696.54, D=51633491.69, E=2468592.927  fmt "$"#,##0
    F  entered values: F=20.91616286  fmt 0.0
[893]
    A  entered values: A=891
    B:E  entered values: B=35206293.23, C=256091718, D=291298011.3, E=2329447.891  fmt "$"#,##0
    F  entered values: F=125.0502372  fmt 0.0
[894]
    A  entered values: A=892
    B:E  entered values: B=17971964.28, C=126283621.8, D=144255586.1, E=1258877.94  fmt "$"#,##0
    F  entered values: F=114.5906061  fmt 0.0
[895]
    A  entered values: A=893
    B:E  entered values: B=32528388.47, C=337828556.5, D=370356945, E=2424498.42  fmt "$"#,##0
    F  entered values: F=152.756109  fmt 0.0
[896]
    A  entered values: A=894
    B:E  entered values: B=35568165.72, C=116102360.8, D=151670526.5, E=2468864.245  fmt "$"#,##0
    F  entered values: F=61.43331972  fmt 0.0
[897]
    A  entered values: A=895
    B:E  entered values: B=6605031.407, C=67160574.24, D=73765605.65, E=3273856.697  fmt "$"#,##0
    F  entered values: F=22.53171488  fmt 0.0
[898]
    A  entered values: A=896
    B:E  entered values: B=69006911.48, C=611482042.2, D=680488953.7, E=1706371.461  fmt "$"#,##0
    F  entered values: F=398.7929762  fmt 0.0
[899]
    A  entered values: A=897
    B:E  entered values: B=30352084.94, C=202809306.9, D=233161391.8, E=2972740.798  fmt "$"#,##0
    F  entered values: F=78.43313884  fmt 0.0
[900]
    A  entered values: A=898
    B:E  entered values: B=19658133.81, C=113906869.5, D=133565003.3, E=1300572.715  fmt "$"#,##0
    F  entered values: F=102.697067  fmt 0.0
[901]
    A  entered values: A=899
    B:E  entered values: B=13809822.78, C=141175528.1, D=154985350.9, E=1903789.115  fmt "$"#,##0
    F  entered values: F=81.40888594  fmt 0.0
[902]
    A  entered values: A=900
    B:E  entered values: B=16240661.55, C=87265410.57, D=103506072.1, E=2587595.634  fmt "$"#,##0
    F  entered values: F=40.00086829  fmt 0.0
[903]
    A  entered values: A=901
    B:E  entered values: B=6038006.737, C=84662721.02, D=90700727.76, E=1581975.714  fmt "$"#,##0
    F  entered values: F=57.33383071  fmt 0.0
[904]
    A  entered values: A=902
    B:E  entered values: B=24054788.24, C=55509303.86, D=79564092.1, E=3199801.081  fmt "$"#,##0
    F  entered values: F=24.86532446  fmt 0.0
[905]
    A  entered values: A=903
    B:E  entered values: B=5628033.811, C=86564627.38, D=92192661.2, E=1157744.872  fmt "$"#,##0
    F  entered values: F=79.63124122  fmt 0.0
[906]
    A  entered values: A=904
    B:E  entered values: B=19002181.14, C=175640151.4, D=194642332.5, E=2477671.344  fmt "$"#,##0
    F  entered values: F=78.55857599  fmt 0.0
[907]
    A  entered values: A=905
    B:E  entered values: B=5763142.248, C=54165496.12, D=59928638.37, E=2033265.037  fmt "$"#,##0
    F  entered values: F=29.47409082  fmt 0.0
[908]
    A  entered values: A=906
    B:E  entered values: B=3262039.037, C=21654040.79, D=24916079.83, E=3537911.742  fmt "$"#,##0
    F  entered values: F=7.04259508  fmt 0.0
[909]
    A  entered values: A=907
    B:E  entered values: B=14069613.32, C=153110793.8, D=167180407.1, E=1576537.798  fmt "$"#,##0
    F  entered values: F=106.0427522  fmt 0.0
[910]
    A  entered values: A=908
    B:E  entered values: B=18594355.69, C=189572384.7, D=208166740.4, E=3850381.682  fmt "$"#,##0
    F  entered values: F=54.06392343  fmt 0.0
[911]
    A  entered values: A=909
    B:E  entered values: B=18316625.65, C=180640463, D=198957088.6, E=4759315.126  fmt "$"#,##0
    F  entered values: F=41.80372246  fmt 0.0
[912]
    A  entered values: A=910
    B:E  entered values: B=42825292.08, C=457737900, D=500563192.1, E=4056038.523  fmt "$"#,##0
    F  entered values: F=123.4118436  fmt 0.0
[913]
    A  entered values: A=911
    B:E  entered values: B=13391097.68, C=86059032.23, D=99450129.91, E=2108334.069  fmt "$"#,##0
    F  entered values: F=47.17000563  fmt 0.0
[914]
    A  entered values: A=912
    B:E  entered values: B=12800896.16, C=129279687.2, D=142080583.4, E=1673304.875  fmt "$"#,##0
    F  entered values: F=84.91015921  fmt 0.0
[915]
    A  entered values: A=913
    B:E  entered values: B=13828211.3, C=108664735.8, D=122492947.1, E=3166767.302  fmt "$"#,##0
    F  entered values: F=38.68075404  fmt 0.0
[916]
    A  entered values: A=914
    B:E  entered values: B=4173453.148, C=53772882.35, D=57946335.5, E=3175903.731  fmt "$"#,##0
    F  entered values: F=18.2456209  fmt 0.0
[917]
    A  entered values: A=915
    B:E  entered values: B=8286876.542, C=52436901.6, D=60723778.14, E=1371703.823  fmt "$"#,##0
    F  entered values: F=44.26886994  fmt 0.0
[918]
    A  entered values: A=916
    B:E  entered values: B=25549433.61, C=105958918.1, D=131508351.7, E=2887258.137  fmt "$"#,##0
    F  entered values: F=45.54783309  fmt 0.0
[919]
    A  entered values: A=917
    B:E  entered values: B=31785479.52, C=222960202.3, D=254745681.9, E=3074632.647  fmt "$"#,##0
    F  entered values: F=82.85402229  fmt 0.0
[920]
    A  entered values: A=918
    B:E  entered values: B=80788603.11, C=428871169.5, D=509659772.6, E=3287922.921  fmt "$"#,##0
    F  entered values: F=155.0096474  fmt 0.0
[921]
    A  entered values: A=919
    B:E  entered values: B=10752051.95, C=85905993.58, D=96658045.53, E=3271319.504  fmt "$"#,##0
    F  entered values: F=29.54711254  fmt 0.0
[922]
    A  entered values: A=920
    B:E  entered values: B=33660796.77, C=239242156.9, D=272902953.6, E=1273689.061  fmt "$"#,##0
    F  entered values: F=214.2618336  fmt 0.0
[923]
    A  entered values: A=921
    B:E  entered values: B=9424029.696, C=104886751.6, D=114310781.3, E=3800016.585  fmt "$"#,##0
    F  entered values: F=30.08165327  fmt 0.0
[924]
    A  entered values: A=922
    B:E  entered values: B=22370526.86, C=200975637.2, D=223346164, E=1737277.09  fmt "$"#,##0
    F  entered values: F=128.5610484  fmt 0.0
[925]
    A  entered values: A=923
    B:E  entered values: B=6932316.118, C=62767512.21, D=69699828.32, E=1786240.632  fmt "$"#,##0
    F  entered values: F=39.02040244  fmt 0.0
[926]
    A  entered values: A=924
    B:E  entered values: B=11775300.31, C=139533854.4, D=151309154.7, E=2836206.287  fmt "$"#,##0
    F  entered values: F=53.34913591  fmt 0.0
[927]
    A  entered values: A=925
    B:E  entered values: B=6958958.193, C=66579636.33, D=73538594.52, E=3007919.295  fmt "$"#,##0
    F  entered values: F=24.448327  fmt 0.0
[928]
    A  entered values: A=926
    B:E  entered values: B=7196821.301, C=66414938.99, D=73611760.29, E=5380673.334  fmt "$"#,##0
    F  entered values: F=13.68077111  fmt 0.0
[929]
    A  entered values: A=927
    B:E  entered values: B=24837373.22, C=256454101.3, D=281291474.5, E=1158204.72  fmt "$"#,##0
    F  entered values: F=242.8685272  fmt 0.0
[930]
    A  entered values: A=928
    B:E  entered values: B=93719179.2, C=787822979.9, D=881542159.1, E=2404243.286  fmt "$"#,##0
    F  entered values: F=366.6609632  fmt 0.0
[931]
    A  entered values: A=929
    B:E  entered values: B=29678667.84, C=164258287.1, D=193936955, E=2056843.261  fmt "$"#,##0
    F  entered values: F=94.28864057  fmt 0.0
[932]
    A  entered values: A=930
    B:E  entered values: B=1783901.13, C=10432057.36, D=12215958.49, E=2228111.201  fmt "$"#,##0
    F  entered values: F=5.482652068  fmt 0.0
[933]
    A  entered values: A=931
    B:E  entered values: B=13377943.81, C=108017849.6, D=121395793.4, E=1638900.869  fmt "$"#,##0
    F  entered values: F=74.07146806  fmt 0.0
[934]
    A  entered values: A=932
    B:E  entered values: B=43166263.67, C=270817198, D=313983461.7, E=3100525.19  fmt "$"#,##0
    F  entered values: F=101.2678312  fmt 0.0
[935]
    A  entered values: A=933
    B:E  entered values: B=50590377.12, C=244716146.7, D=295306523.8, E=2943365.193  fmt "$"#,##0
    F  entered values: F=100.3295563  fmt 0.0
[936]
    A  entered values: A=934
    B:E  entered values: B=56342703.27, C=256556595.5, D=312899298.8, E=2853533.647  fmt "$"#,##0
    F  entered values: F=109.6532712  fmt 0.0
[937]
    A  entered values: A=935
    B:E  entered values: B=7650477.216, C=35800845.52, D=43451322.74, E=1513000.758  fmt "$"#,##0
    F  entered values: F=28.7186391  fmt 0.0
[938]
    A  entered values: A=936
    B:E  entered values: B=49152894.73, C=297311263.9, D=346464158.7, E=3760975.306  fmt "$"#,##0
    F  entered values: F=92.12082783  fmt 0.0
[939]
    A  entered values: A=937
    B:E  entered values: B=9794033.815, C=44741565.61, D=54535599.42, E=1377488.643  fmt "$"#,##0
    F  entered values: F=39.59059821  fmt 0.0
[940]
    A  entered values: A=938
    B:E  entered values: B=22100057.31, C=281930117.6, D=304030174.9, E=2455099.522  fmt "$"#,##0
    F  entered values: F=123.8361917  fmt 0.0
[941]
    A  entered values: A=939
    B:E  entered values: B=16786238.73, C=95580017.6, D=112366256.3, E=4055961.307  fmt "$"#,##0
    F  entered values: F=27.7039764  fmt 0.0
[942]
    A  entered values: A=940
    B:E  entered values: B=24409135.56, C=131225715.2, D=155634850.7, E=3117783.693  fmt "$"#,##0
    F  entered values: F=49.91842477  fmt 0.0
[943]
    A  entered values: A=941
    B:E  entered values: B=19519255.95, C=103102350.9, D=122621606.8, E=2378858.879  fmt "$"#,##0
    F  entered values: F=51.54639811  fmt 0.0
[944]
    A  entered values: A=942
    B:E  entered values: B=23317841.4, C=105190643.9, D=128508485.3, E=1896170.876  fmt "$"#,##0
    F  entered values: F=67.77262899  fmt 0.0
[945]
    A  entered values: A=943
    B:E  entered values: B=17959124.71, C=204305448.3, D=222264573, E=2104012.272  fmt "$"#,##0
    F  entered values: F=105.6384394  fmt 0.0
[946]
    A  entered values: A=944
    B:E  entered values: B=87373525.24, C=475652700.8, D=563026226, E=8022615.265  fmt "$"#,##0
    F  entered values: F=70.17988616  fmt 0.0
[947]
    A  entered values: A=945
    B:E  entered values: B=29771019.89, C=264678146.6, D=294449166.5, E=3057678.906  fmt "$"#,##0
    F  entered values: F=96.2982627  fmt 0.0
[948]
    A  entered values: A=946
    B:E  entered values: B=70454046.74, C=602926645.9, D=673380692.6, E=1724319.972  fmt "$"#,##0
    F  entered values: F=390.5195691  fmt 0.0
[949]
    A  entered values: A=947
    B:E  entered values: B=13590958.92, C=93126723.12, D=106717682, E=2536018.075  fmt "$"#,##0
    F  entered values: F=42.08080499  fmt 0.0
[950]
    A  entered values: A=948
    B:E  entered values: B=28895132.9, C=227262868.1, D=256158001, E=2163329.839  fmt "$"#,##0
    F  entered values: F=118.4091286  fmt 0.0
[951]
    A  entered values: A=949
    B:E  entered values: B=21975698.79, C=137521062, D=159496760.8, E=2723846.738  fmt "$"#,##0
    F  entered values: F=58.55570306  fmt 0.0
[952]
    A  entered values: A=950
    B:E  entered values: B=7968568.895, C=55689550.01, D=63658118.9, E=1751557.979  fmt "$"#,##0
    F  entered values: F=36.34371209  fmt 0.0
[953]
    A  entered values: A=951
    B:E  entered values: B=3996018.771, C=31862384.19, D=35858402.96, E=2812367.844  fmt "$"#,##0
    F  entered values: F=12.75025351  fmt 0.0
[954]
    A  entered values: A=952
    B:E  entered values: B=12716384.29, C=135542865.6, D=148259249.9, E=4019025.37  fmt "$"#,##0
    F  entered values: F=36.88935408  fmt 0.0
[955]
    A  entered values: A=953
    B:E  entered values: B=11026297.16, C=104071662.7, D=115097959.8, E=3197690.874  fmt "$"#,##0
    F  entered values: F=35.99408584  fmt 0.0
[956]
    A  entered values: A=954
    B:E  entered values: B=13629186.19, C=129738133.9, D=143367320.1, E=2960585.622  fmt "$"#,##0
    F  entered values: F=48.4253247  fmt 0.0
[957]
    A  entered values: A=955
    B:E  entered values: B=15472879.27, C=99546362.02, D=115019241.3, E=2615560.462  fmt "$"#,##0
    F  entered values: F=43.97498851  fmt 0.0
[958]
    A  entered values: A=956
    B:E  entered values: B=8962985.421, C=40782063.05, D=49745048.47, E=3524120.124  fmt "$"#,##0
    F  entered values: F=14.11559389  fmt 0.0
[959]
    A  entered values: A=957
    B:E  entered values: B=3325798.952, C=20936236.51, D=24262035.47, E=1285709.344  fmt "$"#,##0
    F  entered values: F=18.87054456  fmt 0.0
[960]
    A  entered values: A=958
    B:E  entered values: B=22156099.08, C=194580474.1, D=216736573.1, E=1812094.416  fmt "$"#,##0
    F  entered values: F=119.6055632  fmt 0.0
[961]
    A  entered values: A=959
    B:E  entered values: B=18974969.41, C=154013936.4, D=172988905.8, E=1466777.267  fmt "$"#,##0
    F  entered values: F=117.9380876  fmt 0.0
[962]
    A  entered values: A=960
    B:E  entered values: B=43715190.24, C=331047631.2, D=374762821.5, E=3925937.491  fmt "$"#,##0
    F  entered values: F=95.45817332  fmt 0.0
[963]
    A  entered values: A=961
    B:E  entered values: B=12502798.38, C=88994004.74, D=101496803.1, E=1585528.705  fmt "$"#,##0
    F  entered values: F=64.01448477  fmt 0.0
[964]
    A  entered values: A=962
    B:E  entered values: B=16411361.78, C=227062331.1, D=243473692.8, E=3256866.164  fmt "$"#,##0
    F  entered values: F=74.75704576  fmt 0.0
[965]
    A  entered values: A=963
    B:E  entered values: B=19763251.38, C=133506637.3, D=153269888.7, E=1456714.245  fmt "$"#,##0
    F  entered values: F=105.2161666  fmt 0.0
[966]
    A  entered values: A=964
    B:E  entered values: B=16725513.39, C=112377613.6, D=129103127, E=2333412.907  fmt "$"#,##0
    F  entered values: F=55.3280247  fmt 0.0
[967]
    A  entered values: A=965
    B:E  entered values: B=13719176.09, C=64351721.85, D=78070897.94, E=1045303.727  fmt "$"#,##0
    F  entered values: F=74.68728552  fmt 0.0
[968]
    A  entered values: A=966
    B:E  entered values: B=7743325.621, C=84436887.81, D=92180213.43, E=2109973.315  fmt "$"#,##0
    F  entered values: F=43.68785745  fmt 0.0
[969]
    A  entered values: A=967
    B:E  entered values: B=39071899.04, C=223491622.3, D=262563521.4, E=4177077.782  fmt "$"#,##0
    F  entered values: F=62.85818343  fmt 0.0
[970]
    A  entered values: A=968
    B:E  entered values: B=17466975.75, C=318371550.3, D=335838526.1, E=2068119.766  fmt "$"#,##0
    F  entered values: F=162.3883353  fmt 0.0
[971]
    A  entered values: A=969
    B:E  entered values: B=74771250.12, C=509749036.7, D=584520286.9, E=2297040.236  fmt "$"#,##0
    F  entered values: F=254.4667166  fmt 0.0
[972]
    A  entered values: A=970
    B:E  entered values: B=29597002.45, C=258033371.3, D=287630373.8, E=3543261.941  fmt "$"#,##0
    F  entered values: F=81.17671754  fmt 0.0
[973]
    A  entered values: A=971
    B:E  entered values: B=10093118.62, C=55999446.24, D=66092564.86, E=1393556.644  fmt "$"#,##0
    F  entered values: F=47.42725398  fmt 0.0
[974]
    A  entered values: A=972
    B:E  entered values: B=10760963.4, C=32346952.41, D=43107915.81, E=1543749.834  fmt "$"#,##0
    F  entered values: F=27.92415899  fmt 0.0
[975]
    A  entered values: A=973
    B:E  entered values: B=2997200.266, C=67275331.15, D=70272531.41, E=1589832.114  fmt "$"#,##0
    F  entered values: F=44.20122778  fmt 0.0
[976]
    A  entered values: A=974
    B:E  entered values: B=25448696.6, C=106515423.1, D=131964119.7, E=2108108.097  fmt "$"#,##0
    F  entered values: F=62.59836483  fmt 0.0
[977]
    A  entered values: A=975
    B:E  entered values: B=28332899.24, C=146002869.7, D=174335768.9, E=1414605.779  fmt "$"#,##0
    F  entered values: F=123.2398252  fmt 0.0
[978]
    A  entered values: A=976
    B:E  entered values: B=12942449.9, C=155924525.2, D=168866975.1, E=3736016.612  fmt "$"#,##0
    F  entered values: F=45.19973882  fmt 0.0
[979]
    A  entered values: A=977
    B:E  entered values: B=13720352.44, C=93127736.66, D=106848089.1, E=1053857.526  fmt "$"#,##0
    F  entered values: F=101.3876036  fmt 0.0
[980]
    A  entered values: A=978
    B:E  entered values: B=75211514.21, C=366428879.2, D=441640393.4, E=1649471.351  fmt "$"#,##0
    F  entered values: F=267.7466288  fmt 0.0
[981]
    A  entered values: A=979
    B:E  entered values: B=42423745.11, C=406095143.1, D=448518888.2, E=2092703.608  fmt "$"#,##0
    F  entered values: F=214.3250896  fmt 0.0
[982]
    A  entered values: A=980
    B:E  entered values: B=10207564.98, C=127225520.1, D=137433085.1, E=3134444.451  fmt "$"#,##0
    F  entered values: F=43.84607456  fmt 0.0
[983]
    A  entered values: A=981
    B:E  entered values: B=51228369.82, C=236834968, D=288063337.8, E=1523889.031  fmt "$"#,##0
    F  entered values: F=189.0317025  fmt 0.0
[984]
    A  entered values: A=982
    B:E  entered values: B=18830946, C=109174261.2, D=128005207.2, E=5356519.593  fmt "$"#,##0
    F  entered values: F=23.8970856  fmt 0.0
[985]
    A  entered values: A=983
    B:E  entered values: B=7668882.739, C=24780810.48, D=32449693.21, E=1905798.676  fmt "$"#,##0
    F  entered values: F=17.02682115  fmt 0.0
[986]
    A  entered values: A=984
    B:E  entered values: B=104240010.9, C=594000885.3, D=698240896.2, E=3013050.838  fmt "$"#,##0
    F  entered values: F=231.7388367  fmt 0.0
[987]
    A  entered values: A=985
    B:E  entered values: B=23956640.21, C=323543735.4, D=347500375.6, E=3974503.529  fmt "$"#,##0
    F  entered values: F=87.43239829  fmt 0.0
[988]
    A  entered values: A=986
    B:E  entered values: B=10235682.54, C=84869850.03, D=95105532.57, E=2068536.084  fmt "$"#,##0
    F  entered values: F=45.97721708  fmt 0.0
[989]
    A  entered values: A=987
    B:E  entered values: B=11940708.11, C=34653081.57, D=46593789.69, E=6044588.729  fmt "$"#,##0
    F  entered values: F=7.708347379  fmt 0.0
[990]
    A  entered values: A=988
    B:E  entered values: B=3197351.61, C=26436684.41, D=29634036.02, E=1502527.633  fmt "$"#,##0
    F  entered values: F=19.72278936  fmt 0.0
[991]
    A  entered values: A=989
    B:E  entered values: B=21809232.09, C=110830001.4, D=132639233.5, E=2914091.48  fmt "$"#,##0
    F  entered values: F=45.5164961  fmt 0.0
[992]
    A  entered values: A=990
    B:E  entered values: B=83612956.13, C=444523275.1, D=528136231.2, E=3989110.941  fmt "$"#,##0
    F  entered values: F=132.3944706  fmt 0.0
[993]
    A  entered values: A=991
    B:E  entered values: B=48190456.86, C=310885325.1, D=359075782, E=2925670.355  fmt "$"#,##0
    F  entered values: F=122.7328231  fmt 0.0
[994]
    A  entered values: A=992
    B:E  entered values: B=-1509314.257, C=-9977662.882, D=-11486977.14, E=1606173.796  fmt "$"#,##0
    F  entered values: F=-7.151764753  fmt 0.0
[995]
    A  entered values: A=993
    B:E  entered values: B=15541830.8, C=235934887.9, D=251476718.7, E=3293770.954  fmt "$"#,##0
    F  entered values: F=76.3491822  fmt 0.0
[996]
    A  entered values: A=994
    B:E  entered values: B=57763240.57, C=654681004.1, D=712444244.7, E=3864964.034  fmt "$"#,##0
    F  entered values: F=184.3339908  fmt 0.0
[997]
    A  entered values: A=995
    B:E  entered values: B=26557918.51, C=287689201, D=314247119.5, E=3685491.545  fmt "$"#,##0
    F  entered values: F=85.2659993  fmt 0.0
[998]
    A  entered values: A=996
    B:E  entered values: B=18722321.33, C=173459531.5, D=192181852.9, E=3188783.254  fmt "$"#,##0
    F  entered values: F=60.26808271  fmt 0.0
[999]
    A  entered values: A=997
    B:E  entered values: B=2611097.459, C=12038568.07, D=14649665.53, E=1959999.573  fmt "$"#,##0
    F  entered values: F=7.474320776  fmt 0.0
[1000]
    A  entered values: A=998
    B:E  entered values: B=80684558.54, C=481226116.5, D=561910675, E=2020258.651  fmt "$"#,##0
    F  entered values: F=278.1379873  fmt 0.0
[1001]
    A  entered values: A=999
    B:E  entered values: B=29827750.89, C=424086777.4, D=453914528.3, E=2325655.861  fmt "$"#,##0
    F  entered values: F=195.1769976  fmt 0.0
[1002]
    A  entered values: A=1000
    B:E  entered values: B=20765918, C=131747343.1, D=152513261.1, E=2921294.299  fmt "$"#,##0
    F  entered values: F=52.20742775  fmt 0.0
[1003] A="Mean"
    B:F  =AVERAGE(B3:B1002)   <- as written in B1003  fmt "$"#,##0
        values: B=19842704.25, C=162584016.9, D=182426721.2, E=2597723.864, F=74.17064682
[1004] A="Standard deviation"
    B:F  =stdev(B3:B1002)   <- as written in B1004  fmt "$"#,##0
        values: B=17213914.69, C=141233942, D=155814237.3, E=1036963.453, F=63.46498686
[1005] A="Credible interval upper"
    B:F  =percentile(B$3:B$1002, 0.95)   <- as written in B1005  fmt "$"#,##0
        values: B=56654650.68, C=447500786.4, D=509809821.5, E=4501557.399, F=194.813497
[1006] A="Credible interval lower"
    B:F  =percentile(B$3:B$1002, 0.05)   <- as written in B1006  fmt "$"#,##0
        values: B=2692152.684, C=22578999.39, D=26328241.76, E=1260515.979, F=11.99307324
```
