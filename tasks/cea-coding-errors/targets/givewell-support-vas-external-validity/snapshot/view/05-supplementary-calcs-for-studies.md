# Supplementary calcs for studies

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Study name:" | C="Agarwal 1995" | D="Barreto 1994" | E="Benn 1997" | F="Chowdhury 2002" | G="Daulaire 1992" | H="DEVTA trial 2013" | I="Dibley 1996" | J="Donnen 1998" | K="Fisker 2014" | L="Herrera 1992" | M="Pant 1996" | N="Rahmathullah 1990" | O="Ross 1993 HEALTH" | P="Ross 1993 SURVIVAL" | Q="Sommer 1986" | R="Venkatarao 1996" | S="Vijayaraghavan 1990" | T="West 1991"
[2] B="Location:" [note] | C="India" | D="Bahia" | E="Guinea-Bissau" | F="India" | G="Nepal" | H="India" | I="Central Java" | J="Democratic Republic of the Congo" | K="Guinea-Bissau" | L="Sudan" | M="Nepal" | N="India" | O:P="Ghana" | Q="Aceh" | R:S="India" | T="Nepal"
[3] B="Date conducted:" [note]
    C:T  entered values: C=1990.5, D=1990.5, E=1994, F=1998, G=1989, H=2001.5, I=1990.5, J=1992, K=2009, L=1989, M=1991, N=1986, O=1990.5, P=1990, Q=1983, R=1992, S=1988, T=1989.5
[4] B="Weight in Imdad et a. 2017 analysis 1.1, random-effects model" [note]
    C:T  entered values: C=0.04, D=0.005, E=0.014, F=0.009, G=0.089, H=0.136, I=0.002, J=0.02, K=0.079, L=0.098, M=0.062, N=0.063, O=0.021, P=0.115, Q=0.087, R=0.011, S=0.043, T=0.105  fmt 0.00%
[5] B="Year (for this analysis):" [note]
    C:T  entered values: C=1990, D=1990, E=1994, F=1998, G=1990, H=2001, I=1990, J=1992, K=2009, L=1990, M=1991, N=1990, O=1990, P=1990, Q=1990, R=1992, S=1990, T=1990
[6] A="Global Burden of Disease (GBD) 2019 data, All causes"
[7] A="All causes" | B="Number of under-5 deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Under 5",$A7,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C7  fmt #,##0
        values: C=2841976.183, D=31593.61208, E=9553.523151, F=2841976.183, G=109450.2491, H=2841976.183, I=40953.90674, J=300498.3304, K=9553.523151, L=144095.6303, M=109450.2491, N=2841976.183, O=73039.52836, P=73039.52836, Q=7925.153964, R=2841976.183, S=2841976.183, T=109450.2491
[8] A="All causes" | B="Number of "Early neonatal" (0-6 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Early Neonatal",$A7,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C8  fmt #,##0
        values: C=887054.1924, D=7422.607118, E=1923.443806, F=887054.1924, G=31547.69604, H=887054.1924, I=12292.06983, J=51703.83958, K=1923.443806, L=34571.57818, M=31547.69604, N=887054.1924, O=18198.0092, P=18198.0092, Q=2083.158164, R=887054.1924, S=887054.1924, T=31547.69604
[9] A="All causes" | B="Number of "Late neonatal" (7-27 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Late Neonatal",$A7,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C9  fmt #,##0
        values: C=361559.2457, D=2126.237735, E=733.5245806, F=361559.2457, G=14896.89222, H=361559.2457, I=4920.374263, J=17904.84697, K=733.5245806, L=14754.17877, M=14896.89222, N=361559.2457, O=5434.497683, P=5434.497683, Q=924.4469626, R=361559.2457, S=361559.2457, T=14896.89222
[10] A="All causes" | B="Number of "Post neonatal" (28-364 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Post Neonatal",$A7,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C10  fmt #,##0
        values: C=712842.4032, D=18080.82849, E=2378.025016, F=712842.4032, G=30549.18577, H=712842.4032, I=13649.99503, J=107516.2274, K=2378.025016, L=42341.90911, M=30549.18577, N=712842.4032, O=17847.48734, P=17847.48734, Q=2802.562365, R=712842.4032, S=712842.4032, T=30549.18577
[11] A="All causes" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    C  entered values: C=1  fmt #,##0.0
    D:T  =$C$11   <- as written in D11  fmt #,##0.0
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1
[12] A="All causes" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    C:T  =C10/11   <- as written in C12  fmt #,##0
        values: C=64803.85484, D=1643.711681, E=216.1840923, F=64803.85484, G=2777.198706, H=64803.85484, I=1240.908639, J=9774.202494, K=216.1840923, L=3849.264464, M=2777.198706, N=64803.85484, O=1622.498849, P=1622.498849, Q=254.7783968, R=64803.85484, S=64803.85484, T=2777.198706
[13] A="All causes" | B="Number of deaths in 1-5 month olds (per year)" [note]
    C:T  =5*C12*C11   <- as written in C13  fmt #,##0
        values: C=324019.2742, D=8218.558404, E=1080.920462, F=324019.2742, G=13885.99353, H=324019.2742, I=6204.543194, J=48871.01247, K=1080.920462, L=19246.32232, M=13885.99353, N=324019.2742, O=8112.494243, P=8112.494243, Q=1273.891984, R=324019.2742, S=324019.2742, T=13885.99353
[14] A="All causes" | B="Number of remaining deaths in 6-59 months olds (per year)" [note]
    C:T  =C7-sum(C8:C9,C13)   <- as written in C14  fmt #,##0
        values: C=1269343.471, D=13826.20882, E=5815.634303, F=1269343.471, G=49119.66726, H=1269343.471, I=17536.91946, J=182018.6314, K=5815.634303, L=75523.55108, M=49119.66726, N=1269343.471, O=41294.52723, P=41294.52723, Q=3643.656853, R=1269343.471, S=1269343.471, T=49119.66726
[15] A="Global Burden of Disease (GBD) 2019 data, Measles"
[16] A="Measles" | B="Number of under-5 deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Under 5",$A16,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C16  fmt #,##0
        values: C=135688.103, D=2.004088602, E=1569.767544, F=135688.103, G=8324.708539, H=135688.103, I=2816.748729, J=18218.37381, K=1569.767544, L=21698.50055, M=8324.708539, N=135688.103, O=4995.311798, P=4995.311798, Q=316.1213619, R=135688.103, S=135688.103, T=8324.708539
[17] A="Measles" | B="Number of "Early neonatal" (0-6 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Early Neonatal",$A16,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C17  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0
[18] A="Measles" | B="Number of "Late neonatal" (7-27 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Late Neonatal",$A16,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C18  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0
[19] A="Measles" | B="Number of "Post neonatal" (28-364 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Post Neonatal",$A16,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C19  fmt #,##0
        values: C=33005.85695, D=1.394245149, E=432.4147494, F=33005.85695, G=2544.2334, H=33005.85695, I=785.1127189, J=6045.206629, K=432.4147494, L=6962.645506, M=2544.2334, N=33005.85695, O=1337.896257, P=1337.896257, Q=83.19261695, R=33005.85695, S=33005.85695, T=2544.2334
[20] A="Measles" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    C  entered values: C=1  fmt #,##0.0
    D:T  =$C$11   <- as written in D20  fmt #,##0.0
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1
[21] A="Measles" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    C:T  =C19/11   <- as written in C21  fmt #,##0
        values: C=3000.53245, D=0.126749559, E=39.31043177, F=3000.53245, G=231.2939454, H=3000.53245, I=71.37388354, J=549.564239, K=39.31043177, L=632.9677732, M=231.2939454, N=3000.53245, O=121.6269325, P=121.6269325, Q=7.562965178, R=3000.53245, S=3000.53245, T=231.2939454
[22] A="Measles" | B="Number of deaths in 1-5 month olds (per year)" [note]
    C:T  =5*C21*C20   <- as written in C22  fmt #,##0
        values: C=15002.66225, D=0.633747795, E=196.5521588, F=15002.66225, G=1156.469727, H=15002.66225, I=356.8694177, J=2747.821195, K=196.5521588, L=3164.838866, M=1156.469727, N=15002.66225, O=608.1346624, P=608.1346624, Q=37.81482589, R=15002.66225, S=15002.66225, T=1156.469727
[23] A="Measles" | B="Number of remaining deaths in 6-59 months olds (per year)" [note]
    C:T  =C16-sum(C17:C18,C22)   <- as written in C23  fmt #,##0
        values: C=120685.4407, D=1.370340807, E=1373.215385, F=120685.4407, G=7168.238812, H=120685.4407, I=2459.879311, J=15470.55261, K=1373.215385, L=18533.66168, M=7168.238812, N=120685.4407, O=4387.177136, P=4387.177136, Q=278.306536, R=120685.4407, S=120685.4407, T=7168.238812
[24] A="Global Burden of Disease (GBD) 2019 data, Diarrheal diseases"
[25] A="Diarrheal diseases" | B="Number of under-5 deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Under 5",$A25,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C25  fmt #,##0
        values: C=370585.3997, D=6888.933908, E=1362.576104, F=370585.3997, G=14333.58391, H=370585.3997, I=6195.57556, J=26472.97518, K=1362.576104, L=22290.08038, M=14333.58391, N=370585.3997, O=21934.34541, P=21934.34541, Q=1057.685174, R=370585.3997, S=370585.3997, T=14333.58391
[26] A="Diarrheal diseases" | B="Number of "Early neonatal" (0-6 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Early Neonatal",$A25,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C26  fmt #,##0
        values: C=26863.79868, D=44.81308861, E=34.50018304, F=26863.79868, G=779.9147078, H=26863.79868, I=192.2033773, J=700.0311178, K=34.50018304, L=2188.09596, M=779.9147078, N=26863.79868, O=3390.868956, P=3390.868956, Q=24.6889599, R=26863.79868, S=26863.79868, T=779.9147078
[27] A="Diarrheal diseases" | B="Number of "Late neonatal" (7-27 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Late Neonatal",$A25,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C27  fmt #,##0
        values: C=37786.62282, D=230.1536976, E=82.46125669, F=37786.62282, G=1187.250379, H=37786.62282, I=667.2757903, J=1498.015741, K=82.46125669, L=2712.017874, M=1187.250379, N=37786.62282, O=1573.556387, P=1573.556387, Q=99.9519887, R=37786.62282, S=37786.62282, T=1187.250379
[28] A="Diarrheal diseases" | B="Number of "Post neonatal" (28-364 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Post Neonatal",$A25,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C28  fmt #,##0
        values: C=156371.4981, D=5915.686834, E=544.9563382, F=156371.4981, G=6763.505785, H=156371.4981, I=3662.684381, J=15081.0954, K=544.9563382, L=10456.30921, M=6763.505785, N=156371.4981, O=6802.742262, P=6802.742262, Q=627.6761997, R=156371.4981, S=156371.4981, T=6763.505785
[29] A="Diarrheal diseases" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    C  entered values: C=1  fmt #,##0.0
    D:T  =$C$11   <- as written in D29  fmt #,##0.0
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1
[30] A="Diarrheal diseases" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    C:T  =C28/11   <- as written in C30  fmt #,##0
        values: C=14215.59073, D=537.7897122, E=49.54148529, F=14215.59073, G=614.8641623, H=14215.59073, I=332.9713073, J=1371.008672, K=49.54148529, L=950.5735646, M=614.8641623, N=14215.59073, O=618.4311147, P=618.4311147, Q=57.0614727, R=14215.59073, S=14215.59073, T=614.8641623
[31] A="Diarrheal diseases" | B="Number of deaths in 1-5 month olds (per year)" [note]
    C:T  =5*C30*C29   <- as written in C31  fmt #,##0
        values: C=71077.95366, D=2688.948561, E=247.7074264, F=71077.95366, G=3074.320811, H=71077.95366, I=1664.856537, J=6855.043362, K=247.7074264, L=4752.867823, M=3074.320811, N=71077.95366, O=3092.155574, P=3092.155574, Q=285.3073635, R=71077.95366, S=71077.95366, T=3074.320811
[32] A="Diarrheal diseases" | B="Number of remaining deaths in 6-59 months olds (per year)" [note]
    C:T  =C25-sum(C26:C27,C31)   <- as written in C32  fmt #,##0
        values: C=234857.0245, D=3925.018561, E=997.9072378, F=234857.0245, G=9292.098009, H=234857.0245, I=3671.239856, J=17419.88496, K=997.9072378, L=12637.09872, M=9292.098009, N=234857.0245, O=13877.76449, P=13877.76449, Q=647.7368623, R=234857.0245, S=234857.0245, T=9292.098009
[33] A="Global Burden of Disease (GBD) 2019 data, Communicable, maternal, neonatal, and nutritional diseases"
[34] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of under-5 deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Under 5",$A34,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C34  fmt #,##0
        values: C=2558388.03, D=24458.21963, E=8533.569897, F=2558388.03, G=99626.50268, H=2558388.03, I=33618.25331, J=264937.7425, K=8533.569897, L=110403.834, M=99626.50268, N=2558388.03, O=67453.59396, P=67453.59396, Q=6108.640774, R=2558388.03, S=2558388.03, T=99626.50268
[35] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of "Early neonatal" (0-6 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Early Neonatal",$A34,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C35  fmt #,##0
        values: C=829475.5646, D=6421.918106, E=1807.481032, F=829475.5646, G=29621.27329, H=829475.5646, I=10684.07571, J=47380.98816, K=1807.481032, L=28741.32114, M=29621.27329, N=829475.5646, O=17300.66715, P=17300.66715, Q=1804.366314, R=829475.5646, S=829475.5646, T=29621.27329
[36] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of "Late neonatal" (7-27 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Late Neonatal",$A34,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C36  fmt #,##0
        values: C=334466.9934, D=1765.590204, E=671.2787036, F=334466.9934, G=13984.30213, H=334466.9934, I=4033.989954, J=16154.69988, K=671.2787036, L=11870.96895, M=13984.30213, N=334466.9934, O=5102.425209, P=5102.425209, Q=716.0889756, R=334466.9934, S=334466.9934, T=13984.30213
[37] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of "Post neonatal" (28-364 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Post Neonatal",$A34,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C37  fmt #,##0
        values: C=642444.7218, D=13978.07487, E=2134.663276, F=642444.7218, G=27881.84294, H=642444.7218, I=11234.95027, J=96374.95068, K=2134.663276, L=32868.30566, M=27881.84294, N=642444.7218, O=16453.31414, P=16453.31414, Q=2149.879592, R=642444.7218, S=642444.7218, T=27881.84294
[38] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    C  entered values: C=1  fmt #,##0.0
    D:T  =$C$11   <- as written in D38  fmt #,##0.0
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1
[39] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    C:T  =C37/11   <- as written in C39  fmt #,##0
        values: C=58404.06561, D=1270.734079, E=194.0602978, F=58404.06561, G=2534.712995, H=58404.06561, I=1021.359115, J=8761.359153, K=194.0602978, L=2988.027787, M=2534.712995, N=58404.06561, O=1495.755831, P=1495.755831, Q=195.4435992, R=58404.06561, S=58404.06561, T=2534.712995
[40] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of deaths in 1-5 month olds (per year)" [note]
    C:T  =5*C39*C38   <- as written in C40  fmt #,##0
        values: C=292020.3281, D=6353.670396, E=970.3014889, F=292020.3281, G=12673.56497, H=292020.3281, I=5106.795577, J=43806.79576, K=970.3014889, L=14940.13894, M=12673.56497, N=292020.3281, O=7478.779153, P=7478.779153, Q=977.2179962, R=292020.3281, S=292020.3281, T=12673.56497
[41] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of remaining deaths in 6-59 months olds (per year)" [note]
    C:T  =C34-sum(C35:C36,C40)   <- as written in C41  fmt #,##0
        values: C=1102425.144, D=9917.040925, E=5084.508673, F=1102425.144, G=43347.36229, H=1102425.144, I=13793.39207, J=157595.2587, K=5084.508673, L=54851.40492, M=43347.36229, N=1102425.144, O=37571.72244, P=37571.72244, Q=2610.967488, R=1102425.144, S=1102425.144, T=43347.36229
[42] A="Global Burden of Disease (GBD) 2019 data, Maternal and neonatal disorders"
[43] A="Maternal and neonatal disorders" | B="Number of under-5 deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Under 5",$A43,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C43  fmt #,##0
        values: C=852761.1771, D=9413.276956, E=1888.186968, F=852761.1771, G=25211.64677, H=852761.1771, I=12011.03401, J=43364.24079, K=1888.186968, L=37727.20284, M=25211.64677, N=852761.1771, O=14950.66028, P=14950.66028, Q=2093.505087, R=852761.1771, S=852761.1771, T=25211.64677
[44] A="Maternal and neonatal disorders" | B="Number of "Early neonatal" (0-6 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Early Neonatal",$A43,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C44  fmt #,##0
        values: C=677242.4782, D=6236.687272, E=1486.349853, F=677242.4782, G=20412.7041, H=677242.4782, I=9473.014673, J=36673.55226, K=1486.349853, L=24922.25375, M=20412.7041, N=677242.4782, O=12603.07524, P=12603.07524, Q=1629.099307, R=677242.4782, S=677242.4782, T=20412.7041
[45] A="Maternal and neonatal disorders" | B="Number of "Late neonatal" (7-27 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Late Neonatal",$A43,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C45  fmt #,##0
        values: C=152075.2388, D=1298.289604, E=334.5850435, F=152075.2388, G=4221.917303, H=152075.2388, I=1979.586019, J=4663.246754, K=334.5850435, L=7574.315717, M=4221.917303, N=152075.2388, O=1920.128269, P=1920.128269, Q=368.2280806, R=152075.2388, S=152075.2388, T=4221.917303
[46] A="Maternal and neonatal disorders" | B="Number of "Post neonatal" (28-364 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Post Neonatal",$A43,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C46  fmt #,##0
        values: C=21037.34774, D=1854.744338, E=55.09634296, F=21037.34774, G=518.2158897, H=21037.34774, I=521.3797902, J=1825.875304, K=55.09634296, L=4438.233597, M=518.2158897, N=21037.34774, O=371.0669783, P=371.0669783, Q=90.89559347, R=21037.34774, S=21037.34774, T=518.2158897
[47] A="Maternal and neonatal disorders" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    C  entered values: C=1  fmt #,##0.0
    D:T  =$C$11   <- as written in D47  fmt #,##0.0
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1
[48] A="Maternal and neonatal disorders" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    C:T  =C46/11   <- as written in C48  fmt #,##0
        values: C=1912.486158, D=168.6131216, E=5.008758451, F=1912.486158, G=47.11053543, H=1912.486158, I=47.39816275, J=165.988664, K=5.008758451, L=403.4757816, M=47.11053543, N=1912.486158, O=33.73336167, P=33.73336167, Q=8.26323577, R=1912.486158, S=1912.486158, T=47.11053543
[49] A="Maternal and neonatal disorders" | B="Number of deaths in 1-5 month olds (per year)" [note]
    C:T  =5*C48*C47   <- as written in C49  fmt #,##0
        values: C=9562.430791, D=843.065608, E=25.04379226, F=9562.430791, G=235.5526772, H=9562.430791, I=236.9908137, J=829.9433199, K=25.04379226, L=2017.378908, M=235.5526772, N=9562.430791, O=168.6668083, P=168.6668083, Q=41.31617885, R=9562.430791, S=9562.430791, T=235.5526772
[50] A="Maternal and neonatal disorders" | B="Number of remaining deaths in 6-59 months olds (per year)" [note]
    C:T  =C43-sum(C44:C45,C49)   <- as written in C50  fmt #,##0
        values: C=13881.02929, D=1035.234472, E=42.20827907, F=13881.02929, G=341.4726897, H=13881.02929, I=321.4425034, J=1197.498454, K=42.20827907, L=3213.254466, M=341.4726897, N=13881.02929, O=258.7899619, P=258.7899619, Q=54.86152007, R=13881.02929, S=13881.02929, T=341.4726897
[51] A="Global Burden of Disease (GBD) 2019 data, Nutritional deficiencies"
[52] A="Nutritional deficiencies" | B="Number of under-5 deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Under 5",$A52,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C52  fmt #,##0
        values: C=190524.2466, D=2123.568452, E=428.9962379, F=190524.2466, G=6529.437858, H=190524.2466, I=674.1632093, J=12167.94333, K=428.9962379, L=3319.350677, M=6529.437858, N=190524.2466, O=3162.269447, P=3162.269447, Q=263.7340635, R=190524.2466, S=190524.2466, T=6529.437858
[53] A="Nutritional deficiencies" | B="Number of "Early neonatal" (0-6 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Early Neonatal",$A52,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C53  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0
[54] A="Nutritional deficiencies" | B="Number of "Late neonatal" (7-27 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Late Neonatal",$A52,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C54  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0
[55] A="Nutritional deficiencies" | B="Number of "Post neonatal" (28-364 days) deaths (per year)"
    C:T  =index('GBD 2019 mortality data - Imdad'!$A$1:$J$1513,match(concatenate(C$2,"Post Neonatal",$A52,"Number"),'GBD 2019 mortality data - Imdad'!$B$1:$B$1513&'GBD 2019 mortality data - Imdad'!$D$1:$D$1513&'GBD 2019 mortality data - Imdad'!$E$1:$E$1513&'GBD 2019 mortality data - Imdad'!$F$1:$F$1513,0),match("val",'GBD 2019 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in C55  fmt #,##0
        values: C=98636.65994, D=1789.675372, E=118.5647447, F=98636.65994, G=3407.467844, H=98636.65994, I=399.9103435, J=6415.542972, K=118.5647447, L=1584.973046, M=3407.467844, N=98636.65994, O=992.8054982, P=992.8054982, Q=133.0631697, R=98636.65994, S=98636.65994, T=3407.467844
[56] A="Nutritional deficiencies" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    C  entered values: C=1  fmt #,##0.0
    D:T  =$C$11   <- as written in D56  fmt #,##0.0
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1
[57] A="Nutritional deficiencies" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    C:T  =C55/11   <- as written in C57  fmt #,##0
        values: C=8966.969085, D=162.6977611, E=10.77861315, F=8966.969085, G=309.769804, H=8966.969085, I=36.35548577, J=583.2311792, K=10.77861315, L=144.0884587, M=309.769804, N=8966.969085, O=90.25504529, P=90.25504529, Q=12.09665179, R=8966.969085, S=8966.969085, T=309.769804
[58] A="Nutritional deficiencies" | B="Number of deaths in 1-5 month olds (per year)" [note]
    C:T  =5*C57*C56   <- as written in C58  fmt #,##0
        values: C=44834.84543, D=813.4888055, E=53.89306576, F=44834.84543, G=1548.84902, H=44834.84543, I=181.7774289, J=2916.155896, K=53.89306576, L=720.4422936, M=1548.84902, N=44834.84543, O=451.2752265, P=451.2752265, Q=60.48325893, R=44834.84543, S=44834.84543, T=1548.84902
[59] A="Nutritional deficiencies" | B="Number of remaining deaths in 6-59 months olds (per year)" [note]
    C:T  =C52-sum(C53:C54,C58)   <- as written in C59  fmt #,##0
        values: C=145689.4011, D=1310.079647, E=375.1031722, F=145689.4011, G=4980.588837, H=145689.4011, I=492.3857804, J=9251.787435, K=375.1031722, L=2598.908383, M=4980.588837, N=145689.4011, O=2710.99422, P=2710.99422, Q=203.2508046, R=145689.4011, S=145689.4011, T=4980.588837
[60] A="Global Burden of Disease (GBD) 2019 data, All infectious diseases"
[61] A="All infectious diseases" | B="Number of under-5 deaths (per year)"
    C:T  =C34-(C43+C52)   <- as written in C61  fmt #,##0
        values: C=1515102.607, D=12921.37422, E=6216.386692, F=1515102.607, G=67885.41806, H=1515102.607, I=20933.0561, J=209405.5584, K=6216.386692, L=69357.28044, M=67885.41806, N=1515102.607, O=49340.66423, P=49340.66423, Q=3751.401624, R=1515102.607, S=1515102.607, T=67885.41806
[62] A="All infectious diseases" | B="Number of "Early neonatal" (0-6 days) deaths (per year)"
    C:T  =C35-(C44+C53)   <- as written in C62  fmt #,##0
        values: C=152233.0865, D=185.2308344, E=321.1311792, F=152233.0865, G=9208.569195, H=152233.0865, I=1211.06104, J=10707.4359, K=321.1311792, L=3819.067398, M=9208.569195, N=152233.0865, O=4697.591913, P=4697.591913, Q=175.2670067, R=152233.0865, S=152233.0865, T=9208.569195
[63] A="All infectious diseases" | B="Number of "Late neonatal" (7-27 days) deaths (per year)"
    C:T  =C36-(C45+C54)   <- as written in C63  fmt #,##0
        values: C=182391.7546, D=467.3005995, E=336.6936601, F=182391.7546, G=9762.384826, H=182391.7546, I=2054.403935, J=11491.45313, K=336.6936601, L=4296.653232, M=9762.384826, N=182391.7546, O=3182.29694, P=3182.29694, Q=347.860895, R=182391.7546, S=182391.7546, T=9762.384826
[64] A="All infectious diseases" | B="Number of "Post neonatal" (28-364 days) deaths (per year)"
    C:T  =C37-(C46+C55)   <- as written in C64  fmt #,##0
        values: C=522770.7141, D=10333.65516, E=1961.002188, F=522770.7141, G=23956.15921, H=522770.7141, I=10313.66014, J=88133.5324, K=1961.002188, L=26845.09902, M=23956.15921, N=522770.7141, O=15089.44166, P=15089.44166, Q=1925.920829, R=522770.7141, S=522770.7141, T=23956.15921
[65] A="All infectious diseases" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    C:T  entered values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1  fmt #,##0.0
[66] A="All infectious diseases" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    C:T  =C64/11   <- as written in C66  fmt #,##0
        values: C=47524.61037, D=939.4231965, E=178.2729262, F=47524.61037, G=2177.832655, H=47524.61037, I=937.6054669, J=8012.139309, K=178.2729262, L=2440.463547, M=2177.832655, N=47524.61037, O=1371.767424, P=1371.767424, Q=175.0837117, R=47524.61037, S=47524.61037, T=2177.832655
[67] A="All infectious diseases" | B="Number of deaths in 1-5 month olds (per year)" [note]
    C:T  =5*C66*C65   <- as written in C67  fmt #,##0
        values: C=237623.0519, D=4697.115982, E=891.3646308, F=237623.0519, G=10889.16328, H=237623.0519, I=4688.027335, J=40060.69655, K=891.3646308, L=12202.31774, M=10889.16328, N=237623.0519, O=6858.837118, P=6858.837118, Q=875.4185585, R=237623.0519, S=237623.0519, T=10889.16328
[68] A="All infectious diseases" | B="Number of remaining deaths in 6-59 months olds (per year)" [note]
    C:T  =C61-sum(C62:C63,C67)   <- as written in C68  fmt #,##0
        values: C=942854.7137, D=7571.726807, E=4667.197221, F=942854.7137, G=38025.30076, H=942854.7137, I=12979.56379, J=147145.9728, K=4667.197221, L=49039.24207, M=38025.30076, N=942854.7137, O=34601.93826, P=34601.93826, Q=2352.855164, R=942854.7137, S=942854.7137, T=38025.30076
```
