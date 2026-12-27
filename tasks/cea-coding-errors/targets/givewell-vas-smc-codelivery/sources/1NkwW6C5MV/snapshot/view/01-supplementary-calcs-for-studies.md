# Supplementary calcs for studies

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Study name:" | C="Overall" | D="Agarwal 1995" | E="Barreto 1994" | F="Benn 1997" | G="Chowdhury 2002" | H="Daulaire 1992" | I="DEVTA trial 2013" | J="Dibley 1996" | K="Donnen 1998" | L="Fisker 2014" | M="Herrera 1992" | N="Pant 1996" | O="Rahmathullah 1990" | P="Ross 1993 HEALTH" | Q="Ross 1993 SURVIVAL" | R="Sommer 1986" | S="Venkatarao 1996" | T="Vijayaraghavan 1990" | U="West 1991"
[2] B="Location:" [note] | D="India" | E="Bahia" | F="Guinea-Bissau" | G="India" | H="Nepal" | I="India" | J="Central Java" | K="Democratic Republic of the Congo" | L="Guinea-Bissau" | M="Sudan" | N="Nepal" | O="India" | P:Q="Ghana" | R="Aceh" | S:T="India" | U="Nepal"
[3] B="Date conducted:" [note] | C="-"
    D:U  entered values: D=1990.5, E=1990.5, F=1994, G=1998, H=1989, I=2001.5, J=1990.5, K=1992, L=2009, M=1989, N=1991, O=1986, P=1990.5, Q=1990, R=1983, S=1992, T=1988, U=1989.5
[4] B="Weight in Imdad et a. 2017 analysis 1.1, random-effects model" [note] | C="-"
    D:U  entered values: D=0.04, E=0.005, F=0.014, G=0.009, H=0.089, I=0.136, J=0.002, K=0.02, L=0.079, M=0.098, N=0.062, O=0.063, P=0.021, Q=0.115, R=0.087, S=0.011, T=0.043, U=0.105  fmt 0.00%
[5] B="Year (for this analysis):" [note] | C="-"
    D:U  entered values: D=1990, E=1990, F=1994, G=1998, H=1990, I=2001, J=1990, K=1992, L=2009, M=1990, N=1991, O=1990, P=1990, Q=1990, R=1990, S=1992, T=1990, U=1990
[6] A="Global Burden of Disease (GBD) 2019 data, All causes"
[7] A="All causes" | B="Number of under-5 deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Under 5",$A7,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D7  fmt #,##0
        values: D=2841976.183, E=31593.61208, F=9553.523151, G=2841976.183, H=109450.2491, I=2841976.183, J=40953.90674, K=300498.3304, L=9553.523151, M=144095.6303, N=109450.2491, O=2841976.183, P=73039.52836, Q=73039.52836, R=7925.153964, S=2841976.183, T=2841976.183, U=109450.2491
[8] A="All causes" | B="Number of "Early neonatal" (0-6 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Early Neonatal",$A7,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D8  fmt #,##0
        values: D=887054.1924, E=7422.607118, F=1923.443806, G=887054.1924, H=31547.69604, I=887054.1924, J=12292.06983, K=51703.83958, L=1923.443806, M=34571.57818, N=31547.69604, O=887054.1924, P=18198.0092, Q=18198.0092, R=2083.158164, S=887054.1924, T=887054.1924, U=31547.69604
[9] A="All causes" | B="Number of "Late neonatal" (7-27 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Late Neonatal",$A7,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D9  fmt #,##0
        values: D=361559.2457, E=2126.237735, F=733.5245806, G=361559.2457, H=14896.89222, I=361559.2457, J=4920.374263, K=17904.84697, L=733.5245806, M=14754.17877, N=14896.89222, O=361559.2457, P=5434.497683, Q=5434.497683, R=924.4469626, S=361559.2457, T=361559.2457, U=14896.89222
[10] A="All causes" | B="Number of "Post neonatal" (28-364 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Post Neonatal",$A7,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D10  fmt #,##0
        values: D=712842.4032, E=18080.82849, F=2378.025016, G=712842.4032, H=30549.18577, I=712842.4032, J=13649.99503, K=107516.2274, L=2378.025016, M=42341.90911, N=30549.18577, O=712842.4032, P=17847.48734, Q=17847.48734, R=2802.562365, S=712842.4032, T=712842.4032, U=30549.18577
[11] A="All causes" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note] | C="-"
    D  entered values: D=1  fmt #,##0.0
    E:U  =$D$11   <- as written in E11  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1
[12] A="All causes" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note] | C="-"
    D:U  =D10/11   <- as written in D12  fmt #,##0
        values: D=64803.85484, E=1643.711681, F=216.1840923, G=64803.85484, H=2777.198706, I=64803.85484, J=1240.908639, K=9774.202494, L=216.1840923, M=3849.264464, N=2777.198706, O=64803.85484, P=1622.498849, Q=1622.498849, R=254.7783968, S=64803.85484, T=64803.85484, U=2777.198706
[13] A="All causes" | B="Number of deaths in 1-5 month olds (per year)" [note] | C="-"
    D:U  =5*D12*D11   <- as written in D13  fmt #,##0
        values: D=324019.2742, E=8218.558404, F=1080.920462, G=324019.2742, H=13885.99353, I=324019.2742, J=6204.543194, K=48871.01247, L=1080.920462, M=19246.32232, N=13885.99353, O=324019.2742, P=8112.494243, Q=8112.494243, R=1273.891984, S=324019.2742, T=324019.2742, U=13885.99353
[14] A="All causes" | B="Number of remaining deaths in 6-59 months olds (per year)" [note] | C="-"
    D:U  =D7-sum(D8:D9,D13)   <- as written in D14  fmt #,##0
        values: D=1269343.471, E=13826.20882, F=5815.634303, G=1269343.471, H=49119.66726, I=1269343.471, J=17536.91946, K=182018.6314, L=5815.634303, M=75523.55108, N=49119.66726, O=1269343.471, P=41294.52723, Q=41294.52723, R=3643.656853, S=1269343.471, T=1269343.471, U=49119.66726
[15] A="Global Burden of Disease (GBD) 2019 data, Measles"
[16] A="Measles" | B="Number of under-5 deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Under 5",$A16,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D16  fmt #,##0
        values: D=135688.103, E=2.004088602, F=1569.767544, G=135688.103, H=8324.708539, I=135688.103, J=2816.748729, K=18218.37381, L=1569.767544, M=21698.50055, N=8324.708539, O=135688.103, P=4995.311798, Q=4995.311798, R=316.1213619, S=135688.103, T=135688.103, U=8324.708539
[17] A="Measles" | B="Number of "Early neonatal" (0-6 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Early Neonatal",$A16,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D17  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[18] A="Measles" | B="Number of "Late neonatal" (7-27 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Late Neonatal",$A16,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D18  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[19] A="Measles" | B="Number of "Post neonatal" (28-364 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Post Neonatal",$A16,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D19  fmt #,##0
        values: D=33005.85695, E=1.394245149, F=432.4147494, G=33005.85695, H=2544.2334, I=33005.85695, J=785.1127189, K=6045.206629, L=432.4147494, M=6962.645506, N=2544.2334, O=33005.85695, P=1337.896257, Q=1337.896257, R=83.19261695, S=33005.85695, T=33005.85695, U=2544.2334
[20] A="Measles" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note] | C="-"
    D  entered values: D=1  fmt #,##0.0
    E:U  =$D$11   <- as written in E20  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1
[21] A="Measles" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note] | C="-"
    D:U  =D19/11   <- as written in D21  fmt #,##0
        values: D=3000.53245, E=0.126749559, F=39.31043177, G=3000.53245, H=231.2939454, I=3000.53245, J=71.37388354, K=549.564239, L=39.31043177, M=632.9677732, N=231.2939454, O=3000.53245, P=121.6269325, Q=121.6269325, R=7.562965178, S=3000.53245, T=3000.53245, U=231.2939454
[22] A="Measles" | B="Number of deaths in 1-5 month olds (per year)" [note] | C="-"
    D:U  =5*D21*D20   <- as written in D22  fmt #,##0
        values: D=15002.66225, E=0.633747795, F=196.5521588, G=15002.66225, H=1156.469727, I=15002.66225, J=356.8694177, K=2747.821195, L=196.5521588, M=3164.838866, N=1156.469727, O=15002.66225, P=608.1346624, Q=608.1346624, R=37.81482589, S=15002.66225, T=15002.66225, U=1156.469727
[23] A="Measles" | B="Number of remaining deaths in 6-59 months olds (per year)" [note] | C="-"
    D:U  =D16-sum(D17:D18,D22)   <- as written in D23  fmt #,##0
        values: D=120685.4407, E=1.370340807, F=1373.215385, G=120685.4407, H=7168.238812, I=120685.4407, J=2459.879311, K=15470.55261, L=1373.215385, M=18533.66168, N=7168.238812, O=120685.4407, P=4387.177136, Q=4387.177136, R=278.306536, S=120685.4407, T=120685.4407, U=7168.238812
[24] A="Global Burden of Disease (GBD) 2019 data, Diarrheal diseases"
[25] A="Diarrheal diseases" | B="Number of under-5 deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Under 5",$A25,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D25  fmt #,##0
        values: D=370585.3997, E=6888.933908, F=1362.576104, G=370585.3997, H=14333.58391, I=370585.3997, J=6195.57556, K=26472.97518, L=1362.576104, M=22290.08038, N=14333.58391, O=370585.3997, P=21934.34541, Q=21934.34541, R=1057.685174, S=370585.3997, T=370585.3997, U=14333.58391
[26] A="Diarrheal diseases" | B="Number of "Early neonatal" (0-6 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Early Neonatal",$A25,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D26  fmt #,##0
        values: D=26863.79868, E=44.81308861, F=34.50018304, G=26863.79868, H=779.9147078, I=26863.79868, J=192.2033773, K=700.0311178, L=34.50018304, M=2188.09596, N=779.9147078, O=26863.79868, P=3390.868956, Q=3390.868956, R=24.6889599, S=26863.79868, T=26863.79868, U=779.9147078
[27] A="Diarrheal diseases" | B="Number of "Late neonatal" (7-27 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Late Neonatal",$A25,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D27  fmt #,##0
        values: D=37786.62282, E=230.1536976, F=82.46125669, G=37786.62282, H=1187.250379, I=37786.62282, J=667.2757903, K=1498.015741, L=82.46125669, M=2712.017874, N=1187.250379, O=37786.62282, P=1573.556387, Q=1573.556387, R=99.9519887, S=37786.62282, T=37786.62282, U=1187.250379
[28] A="Diarrheal diseases" | B="Number of "Post neonatal" (28-364 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Post Neonatal",$A25,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D28  fmt #,##0
        values: D=156371.4981, E=5915.686834, F=544.9563382, G=156371.4981, H=6763.505785, I=156371.4981, J=3662.684381, K=15081.0954, L=544.9563382, M=10456.30921, N=6763.505785, O=156371.4981, P=6802.742262, Q=6802.742262, R=627.6761997, S=156371.4981, T=156371.4981, U=6763.505785
[29] A="Diarrheal diseases" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note] | C="-"
    D  entered values: D=1  fmt #,##0.0
    E:U  =$D$11   <- as written in E29  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1
[30] A="Diarrheal diseases" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note] | C="-"
    D:U  =D28/11   <- as written in D30  fmt #,##0
        values: D=14215.59073, E=537.7897122, F=49.54148529, G=14215.59073, H=614.8641623, I=14215.59073, J=332.9713073, K=1371.008672, L=49.54148529, M=950.5735646, N=614.8641623, O=14215.59073, P=618.4311147, Q=618.4311147, R=57.0614727, S=14215.59073, T=14215.59073, U=614.8641623
[31] A="Diarrheal diseases" | B="Number of deaths in 1-5 month olds (per year)" [note] | C="-"
    D:U  =5*D30*D29   <- as written in D31  fmt #,##0
        values: D=71077.95366, E=2688.948561, F=247.7074264, G=71077.95366, H=3074.320811, I=71077.95366, J=1664.856537, K=6855.043362, L=247.7074264, M=4752.867823, N=3074.320811, O=71077.95366, P=3092.155574, Q=3092.155574, R=285.3073635, S=71077.95366, T=71077.95366, U=3074.320811
[32] A="Diarrheal diseases" | B="Number of remaining deaths in 6-59 months olds (per year)" [note] | C="-"
    D:U  =D25-sum(D26:D27,D31)   <- as written in D32  fmt #,##0
        values: D=234857.0245, E=3925.018561, F=997.9072378, G=234857.0245, H=9292.098009, I=234857.0245, J=3671.239856, K=17419.88496, L=997.9072378, M=12637.09872, N=9292.098009, O=234857.0245, P=13877.76449, Q=13877.76449, R=647.7368623, S=234857.0245, T=234857.0245, U=9292.098009
[33] A="Global Burden of Disease (GBD) 2019 data, Communicable, maternal, neonatal, and nutritional diseases"
[34] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of under-5 deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Under 5",$A34,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D34  fmt #,##0
        values: D=2558388.03, E=24458.21963, F=8533.569897, G=2558388.03, H=99626.50268, I=2558388.03, J=33618.25331, K=264937.7425, L=8533.569897, M=110403.834, N=99626.50268, O=2558388.03, P=67453.59396, Q=67453.59396, R=6108.640774, S=2558388.03, T=2558388.03, U=99626.50268
[35] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of "Early neonatal" (0-6 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Early Neonatal",$A34,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D35  fmt #,##0
        values: D=829475.5646, E=6421.918106, F=1807.481032, G=829475.5646, H=29621.27329, I=829475.5646, J=10684.07571, K=47380.98816, L=1807.481032, M=28741.32114, N=29621.27329, O=829475.5646, P=17300.66715, Q=17300.66715, R=1804.366314, S=829475.5646, T=829475.5646, U=29621.27329
[36] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of "Late neonatal" (7-27 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Late Neonatal",$A34,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D36  fmt #,##0
        values: D=334466.9934, E=1765.590204, F=671.2787036, G=334466.9934, H=13984.30213, I=334466.9934, J=4033.989954, K=16154.69988, L=671.2787036, M=11870.96895, N=13984.30213, O=334466.9934, P=5102.425209, Q=5102.425209, R=716.0889756, S=334466.9934, T=334466.9934, U=13984.30213
[37] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of "Post neonatal" (28-364 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Post Neonatal",$A34,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D37  fmt #,##0
        values: D=642444.7218, E=13978.07487, F=2134.663276, G=642444.7218, H=27881.84294, I=642444.7218, J=11234.95027, K=96374.95068, L=2134.663276, M=32868.30566, N=27881.84294, O=642444.7218, P=16453.31414, Q=16453.31414, R=2149.879592, S=642444.7218, T=642444.7218, U=27881.84294
[38] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note] | C="-"
    D  entered values: D=1  fmt #,##0.0
    E:U  =$D$11   <- as written in E38  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1
[39] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note] | C="-"
    D:U  =D37/11   <- as written in D39  fmt #,##0
        values: D=58404.06561, E=1270.734079, F=194.0602978, G=58404.06561, H=2534.712995, I=58404.06561, J=1021.359115, K=8761.359153, L=194.0602978, M=2988.027787, N=2534.712995, O=58404.06561, P=1495.755831, Q=1495.755831, R=195.4435992, S=58404.06561, T=58404.06561, U=2534.712995
[40] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of deaths in 1-5 month olds (per year)" [note] | C="-"
    D:U  =5*D39*D38   <- as written in D40  fmt #,##0
        values: D=292020.3281, E=6353.670396, F=970.3014889, G=292020.3281, H=12673.56497, I=292020.3281, J=5106.795577, K=43806.79576, L=970.3014889, M=14940.13894, N=12673.56497, O=292020.3281, P=7478.779153, Q=7478.779153, R=977.2179962, S=292020.3281, T=292020.3281, U=12673.56497
[41] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of remaining deaths in 6-59 months olds (per year)" [note] | C="-"
    D:U  =D34-sum(D35:D36,D40)   <- as written in D41  fmt #,##0
        values: D=1102425.144, E=9917.040925, F=5084.508673, G=1102425.144, H=43347.36229, I=1102425.144, J=13793.39207, K=157595.2587, L=5084.508673, M=54851.40492, N=43347.36229, O=1102425.144, P=37571.72244, Q=37571.72244, R=2610.967488, S=1102425.144, T=1102425.144, U=43347.36229
[42] A="Global Burden of Disease (GBD) 2019 data, Maternal and neonatal disorders"
[43] A="Maternal and neonatal disorders" | B="Number of under-5 deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Under 5",$A43,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D43  fmt #,##0
        values: D=852761.1771, E=9413.276956, F=1888.186968, G=852761.1771, H=25211.64677, I=852761.1771, J=12011.03401, K=43364.24079, L=1888.186968, M=37727.20284, N=25211.64677, O=852761.1771, P=14950.66028, Q=14950.66028, R=2093.505087, S=852761.1771, T=852761.1771, U=25211.64677
[44] A="Maternal and neonatal disorders" | B="Number of "Early neonatal" (0-6 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Early Neonatal",$A43,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D44  fmt #,##0
        values: D=677242.4782, E=6236.687272, F=1486.349853, G=677242.4782, H=20412.7041, I=677242.4782, J=9473.014673, K=36673.55226, L=1486.349853, M=24922.25375, N=20412.7041, O=677242.4782, P=12603.07524, Q=12603.07524, R=1629.099307, S=677242.4782, T=677242.4782, U=20412.7041
[45] A="Maternal and neonatal disorders" | B="Number of "Late neonatal" (7-27 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Late Neonatal",$A43,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D45  fmt #,##0
        values: D=152075.2388, E=1298.289604, F=334.5850435, G=152075.2388, H=4221.917303, I=152075.2388, J=1979.586019, K=4663.246754, L=334.5850435, M=7574.315717, N=4221.917303, O=152075.2388, P=1920.128269, Q=1920.128269, R=368.2280806, S=152075.2388, T=152075.2388, U=4221.917303
[46] A="Maternal and neonatal disorders" | B="Number of "Post neonatal" (28-364 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Post Neonatal",$A43,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D46  fmt #,##0
        values: D=21037.34774, E=1854.744338, F=55.09634296, G=21037.34774, H=518.2158897, I=21037.34774, J=521.3797902, K=1825.875304, L=55.09634296, M=4438.233597, N=518.2158897, O=21037.34774, P=371.0669783, Q=371.0669783, R=90.89559347, S=21037.34774, T=21037.34774, U=518.2158897
[47] A="Maternal and neonatal disorders" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note] | C="-"
    D  entered values: D=1  fmt #,##0.0
    E:U  =$D$11   <- as written in E47  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1
[48] A="Maternal and neonatal disorders" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note] | C="-"
    D:U  =D46/11   <- as written in D48  fmt #,##0
        values: D=1912.486158, E=168.6131216, F=5.008758451, G=1912.486158, H=47.11053543, I=1912.486158, J=47.39816275, K=165.988664, L=5.008758451, M=403.4757816, N=47.11053543, O=1912.486158, P=33.73336167, Q=33.73336167, R=8.26323577, S=1912.486158, T=1912.486158, U=47.11053543
[49] A="Maternal and neonatal disorders" | B="Number of deaths in 1-5 month olds (per year)" [note] | C="-"
    D:U  =5*D48*D47   <- as written in D49  fmt #,##0
        values: D=9562.430791, E=843.065608, F=25.04379226, G=9562.430791, H=235.5526772, I=9562.430791, J=236.9908137, K=829.9433199, L=25.04379226, M=2017.378908, N=235.5526772, O=9562.430791, P=168.6668083, Q=168.6668083, R=41.31617885, S=9562.430791, T=9562.430791, U=235.5526772
[50] A="Maternal and neonatal disorders" | B="Number of remaining deaths in 6-59 months olds (per year)" [note] | C="-"
    D:U  =D43-sum(D44:D45,D49)   <- as written in D50  fmt #,##0
        values: D=13881.02929, E=1035.234472, F=42.20827907, G=13881.02929, H=341.4726897, I=13881.02929, J=321.4425034, K=1197.498454, L=42.20827907, M=3213.254466, N=341.4726897, O=13881.02929, P=258.7899619, Q=258.7899619, R=54.86152007, S=13881.02929, T=13881.02929, U=341.4726897
[51] A="Global Burden of Disease (GBD) 2019 data, Nutritional deficiencies"
[52] A="Nutritional deficiencies" | B="Number of under-5 deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Under 5",$A52,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D52  fmt #,##0
        values: D=190524.2466, E=2123.568452, F=428.9962379, G=190524.2466, H=6529.437858, I=190524.2466, J=674.1632093, K=12167.94333, L=428.9962379, M=3319.350677, N=6529.437858, O=190524.2466, P=3162.269447, Q=3162.269447, R=263.7340635, S=190524.2466, T=190524.2466, U=6529.437858
[53] A="Nutritional deficiencies" | B="Number of "Early neonatal" (0-6 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Early Neonatal",$A52,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D53  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[54] A="Nutritional deficiencies" | B="Number of "Late neonatal" (7-27 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Late Neonatal",$A52,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D54  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[55] A="Nutritional deficiencies" | B="Number of "Post neonatal" (28-364 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(D$2,"Post Neonatal",$A52,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D55  fmt #,##0
        values: D=98636.65994, E=1789.675372, F=118.5647447, G=98636.65994, H=3407.467844, I=98636.65994, J=399.9103435, K=6415.542972, L=118.5647447, M=1584.973046, N=3407.467844, O=98636.65994, P=992.8054982, Q=992.8054982, R=133.0631697, S=98636.65994, T=98636.65994, U=3407.467844
[56] A="Nutritional deficiencies" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note] | C="-"
    D  entered values: D=1  fmt #,##0.0
    E:U  =$D$11   <- as written in E56  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1
[57] A="Nutritional deficiencies" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note] | C="-"
    D:U  =D55/11   <- as written in D57  fmt #,##0
        values: D=8966.969085, E=162.6977611, F=10.77861315, G=8966.969085, H=309.769804, I=8966.969085, J=36.35548577, K=583.2311792, L=10.77861315, M=144.0884587, N=309.769804, O=8966.969085, P=90.25504529, Q=90.25504529, R=12.09665179, S=8966.969085, T=8966.969085, U=309.769804
[58] A="Nutritional deficiencies" | B="Number of deaths in 1-5 month olds (per year)" [note] | C="-"
    D:U  =5*D57*D56   <- as written in D58  fmt #,##0
        values: D=44834.84543, E=813.4888055, F=53.89306576, G=44834.84543, H=1548.84902, I=44834.84543, J=181.7774289, K=2916.155896, L=53.89306576, M=720.4422936, N=1548.84902, O=44834.84543, P=451.2752265, Q=451.2752265, R=60.48325893, S=44834.84543, T=44834.84543, U=1548.84902
[59] A="Nutritional deficiencies" | B="Number of remaining deaths in 6-59 months olds (per year)" [note] | C="-"
    D:U  =D52-sum(D53:D54,D58)   <- as written in D59  fmt #,##0
        values: D=145689.4011, E=1310.079647, F=375.1031722, G=145689.4011, H=4980.588837, I=145689.4011, J=492.3857804, K=9251.787435, L=375.1031722, M=2598.908383, N=4980.588837, O=145689.4011, P=2710.99422, Q=2710.99422, R=203.2508046, S=145689.4011, T=145689.4011, U=4980.588837
[60] A="Global Burden of Disease (GBD) 2019 data, Other infectious diseases"
[61] B="Number of under-5 deaths (per year)" | C="-"
    D:U  =D34-(D16+D25+D43+D52)   <- as written in D61  fmt #,##0
        values: D=1008829.104, E=6030.436226, F=3284.043044, G=1008829.104, H=45227.12561, I=1008829.104, J=11920.73181, K=164714.2094, L=3284.043044, M=25368.69951, N=45227.12561, O=1008829.104, P=22411.00703, Q=22411.00703, R=2377.595088, S=1008829.104, T=1008829.104, U=45227.12561
[62] B="Number of "Early neonatal" (0-6 days) deaths (per year)" | C="-"
    D:U  =D35-(D17+D26+D44+D53)   <- as written in D62  fmt #,##0
        values: D=125369.2878, E=140.4177457, F=286.6309962, G=125369.2878, H=8428.654487, I=125369.2878, J=1018.857663, K=10007.40479, L=286.6309962, M=1630.971438, N=8428.654487, O=125369.2878, P=1306.722956, Q=1306.722956, R=150.5780468, S=125369.2878, T=125369.2878, U=8428.654487
[63] B="Number of "Late neonatal" (7-27 days) deaths (per year)" | C="-"
    D:U  =D36-(D18+D27+D45+D54)   <- as written in D63  fmt #,##0
        values: D=144605.1318, E=237.1469019, F=254.2324034, G=144605.1318, H=8575.134446, I=144605.1318, J=1387.128144, K=9993.437384, L=254.2324034, M=1584.635358, N=8575.134446, O=144605.1318, P=1608.740554, Q=1608.740554, R=247.9089063, S=144605.1318, T=144605.1318, U=8575.134446
[64] B="Number of "Post neonatal" (28-364 days) deaths (per year)" | C="-"
    D:U  =D37-(D19+D28+D46+D55)   <- as written in D64  fmt #,##0
        values: D=333393.3591, E=4416.574082, F=983.6311003, G=333393.3591, H=14648.42002, I=333393.3591, J=5865.863037, K=67007.23038, L=983.6311003, M=9426.144301, N=14648.42002, O=333393.3591, P=6948.80314, Q=6948.80314, R=1215.052012, S=333393.3591, T=333393.3591, U=14648.42002
[65] B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note] | C="-"
    D:U  entered values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1  fmt #,##0.0
[66] B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note] | C="-"
    D:U  =D64/11   <- as written in D66  fmt #,##0
        values: D=30308.48719, E=401.5067348, F=89.42100911, G=30308.48719, H=1331.674548, I=30308.48719, J=533.2602761, K=6091.566398, L=89.42100911, M=856.9222092, N=1331.674548, O=30308.48719, P=631.7093764, Q=631.7093764, R=110.4592738, S=30308.48719, T=30308.48719, U=1331.674548
[67] B="Number of deaths in 1-5 month olds (per year)" [note] | C="-"
    D:U  =5*D66*D65   <- as written in D67  fmt #,##0
        values: D=151542.4359, E=2007.533674, F=447.1050456, G=151542.4359, H=6658.372738, I=151542.4359, J=2666.30138, K=30457.83199, L=447.1050456, M=4284.611046, N=6658.372738, O=151542.4359, P=3158.546882, Q=3158.546882, R=552.2963691, S=151542.4359, T=151542.4359, U=6658.372738
[68] B="Number of remaining deaths in 6-59 months olds (per year)" [note] | C="-"
    D:U  =D61-sum(D62:D63,D67)   <- as written in D68  fmt #,##0
        values: D=587312.2485, E=3645.337905, F=2296.074599, G=587312.2485, H=21564.96394, I=587312.2485, J=6848.444619, K=114255.5353, L=2296.074599, M=17868.48167, N=21564.96394, O=587312.2485, P=16336.99664, Q=16336.99664, R=1426.811765, S=587312.2485, T=587312.2485, U=21564.96394
[69] A="Final parameters for the CEA"
[70] B="Proportion of mortalities among 6-59-month-olds attributed to measles or diarrheal disease"
    C  =SUMPRODUCT(D70:U70,D4:U4)   <- as written in C70  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.3367407219
    D:U  =SUM(D23,D32)/D14   <- as written in D70  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.2800994951, E=0.2839815999, F=0.4077152206, G=0.2800994951, H=0.335106847, I=0.2800994951, J=0.3496120958, K=0.1806981918, L=0.4077152206, M=0.4127290092, N=0.335106847, O=0.2800994951, P=0.4423090141, Q=0.4423090141, R=0.2541521981, S=0.2800994951, T=0.2800994951, U=0.335106847
[71] B="Proportion of mortalities among 6-59-month-olds attributed to other infectious diseases"
    C  =SUMPRODUCT(D71:U71,D4:U4)   <- as written in C71  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.414553671
    D:U  =D68/D14   <- as written in D71  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.4626897779, E=0.2636541912, F=0.3948106912, G=0.4626897779, H=0.4390291128, I=0.4626897779, J=0.3905158278, K=0.627713407, L=0.3948106912, M=0.2365948292, N=0.4390291128, O=0.4626897779, P=0.3956213506, Q=0.3956213506, R=0.3915878533, S=0.4626897779, T=0.4626897779, U=0.4390291128
[72] B="Proportion of mortalities among 6-59-month-olds attributed to any infectious disease (including measles or diarrheal disease)"
    C  =sum(C70,C71)   <- as written in C72  fmt 0%
        values: C=0.7512943929
```
