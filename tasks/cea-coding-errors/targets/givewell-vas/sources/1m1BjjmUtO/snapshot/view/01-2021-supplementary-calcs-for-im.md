# 2021 Supplementary calcs for Im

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
[6] A="Global Burden of Disease (GBD) 2021 data, All causes"
[7] A="All causes" | B="Number of under-5 deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Under 5",$A7,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D7  fmt #,##0
        values: D=2555449.907, E=21440.81112, F=8959.240865, G=2155889.524, H=104785.3299, I=1948037.112, J=42527.9591, K=295326.7542, L=6702.56565, M=124502.8025, N=101539.3054, O=2555449.907, P=72652.08915, Q=72652.08915, R=8002.178378, S=2472512.93, T=2555449.907, U=104785.3299
[8] A="All causes" | B="Number of "Early neonatal" (0-6 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Early neonatal",$A7,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D8  fmt #,##0
        values: D=798983.5927, E=4517.372845, F=1817.035545, G=753331.2093, H=29890.14031, I=703619.0246, J=11740.99878, K=50282.71639, L=2110.47983, M=28487.41667, N=29501.91317, O=798983.5927, P=18298.52666, Q=18298.52666, R=1989.641476, S=800226.8149, T=798983.5927, U=29890.14031
[9] A="All causes" | B="Number of "Late neonatal" (7-27 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Late neonatal",$A7,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D9  fmt #,##0
        values: D=321644.1616, E=1824.484561, F=675.5457188, G=242238.7278, H=14086.68003, I=213646.9509, J=4787.663033, K=17317.02565, L=521.2230276, M=11857.17254, N=13533.39733, O=321644.1616, P=5515.554901, Q=5515.554901, R=813.9519678, S=299601.5509, T=321644.1616, U=14086.68003
[10] A="All causes" | B="Number of "Post neonatal" (28-364 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Post neonatal",$A7,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D10  fmt #,##0
        values: D=746439.8615, E=11921.24344, F=2319.773505, G=636446.4292, H=28922.40374, I=585679.7242, J=14773.48652, K=104147.3128, L=1604.223106, M=39720.8427, N=28558.0689, O=746439.8615, P=17779.52363, Q=17779.52363, R=3030.165238, S=735015.3385, T=746439.8615, U=28922.40374
[11] A="All causes" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note] | C="-"
    D  entered values: D=1  fmt #,##0.0
    E:U  =$D$11   <- as written in E11  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1
[12] A="All causes" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note] | C="-"
    D:U  =D10/11   <- as written in D12  fmt #,##0
        values: D=67858.16923, E=1083.749403, F=210.8885005, G=57858.76629, H=2629.309431, I=53243.61129, J=1343.044229, K=9467.937523, L=145.8384642, M=3610.9857, N=2596.188082, O=67858.16923, P=1616.32033, Q=1616.32033, R=275.4695671, S=66819.57623, T=67858.16923, U=2629.309431
[13] A="All causes" | B="Number of deaths in 1-5 month olds (per year)" [note] | C="-"
    D:U  =5*D12*D11   <- as written in D13  fmt #,##0
        values: D=339290.8461, E=5418.747016, F=1054.442502, G=289293.8315, H=13146.54716, I=266218.0565, J=6715.221144, K=47339.68762, L=729.1923211, M=18054.9285, N=12980.94041, O=339290.8461, P=8081.601648, Q=8081.601648, R=1377.347835, S=334097.8811, T=339290.8461, U=13146.54716
[14] A="All causes" | B="Number of remaining deaths in 6-59 months olds (per year)" [note] | C="-"
    D:U  =D7-sum(D8:D9,D13)   <- as written in D14  fmt #,##0
        values: D=1095531.307, E=9680.2067, F=5412.217099, G=871025.7556, H=47661.96243, I=764553.0798, J=19284.07614, K=180387.3246, L=3341.670471, M=66103.28483, N=45523.05451, O=1095531.307, P=40756.40594, Q=40756.40594, R=3821.237098, S=1038586.683, T=1095531.307, U=47661.96243
[15] A="Global Burden of Disease (GBD) 2021 data, Measles"
[16] A="Measles" | B="Number of under-5 deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Under 5",$A16,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D16  fmt #,##0
        values: D=134176.9982, E=5.611519886, F=1190.717694, G=100552.1065, H=6673.62361, I=90510.7055, J=2116.886156, K=13817.71517, L=260.3566418, M=8641.681828, N=6314.958667, O=134176.9982, P=6860.027448, Q=6860.027448, R=236.168508, S=121970.876, T=134176.9982, U=6673.62361
[17] A="Measles" | B="Number of "Early neonatal" (0-6 days) deaths (per year)" | C="-"
    D:U  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt #,##0
[18] A="Measles" | B="Number of "Late neonatal" (7-27 days) deaths (per year)" | C="-"
    D:U  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt #,##0
[19] A="Measles" | B="Number of "Post neonatal" (28-364 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Post Neonatal",$A16,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D19  fmt #,##0
        values: D=35669.48756, E=3.287295851, F=287.3056928, G=27944.37117, H=1796.121861, I=26036.57487, J=609.7413583, K=4545.093722, L=70.67999746, M=2342.603319, N=1714.71392, O=35669.48756, P=1806.456928, Q=1806.456928, R=68.49418349, S=32894.59265, T=35669.48756, U=1796.121861
[20] A="Measles" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note] | C="-"
    D  entered values: D=1  fmt #,##0.0
    E:U  =$D$11   <- as written in E20  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1
[21] A="Measles" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note] | C="-"
    D:U  =D19/11   <- as written in D21  fmt #,##0
        values: D=3242.680688, E=0.2988450774, F=26.11869935, G=2540.397379, H=163.2838055, I=2366.961352, J=55.43103258, K=413.1903384, L=6.425454314, M=212.9639381, N=155.8830836, O=3242.680688, P=164.2233571, Q=164.2233571, R=6.226743954, S=2990.417514, T=3242.680688, U=163.2838055
[22] A="Measles" | B="Number of deaths in 1-5 month olds (per year)" [note] | C="-"
    D:U  =5*D21*D20   <- as written in D22  fmt #,##0
        values: D=16213.40344, E=1.494225387, F=130.5934967, G=12701.98689, H=816.4190277, I=11834.80676, J=277.1551629, K=2065.951692, L=32.12727157, M=1064.819691, N=779.415418, O=16213.40344, P=821.1167855, Q=821.1167855, R=31.13371977, S=14952.08757, T=16213.40344, U=816.4190277
[23] A="Measles" | B="Number of remaining deaths in 6-59 months olds (per year)" [note] | C="-"
    D:U  =D16-sum(D17:D18,D22)   <- as written in D23  fmt #,##0
        values: D=117963.5947, E=4.117294499, F=1060.124197, G=87850.1196, H=5857.204582, I=78675.89874, J=1839.730993, K=11751.76347, L=228.2293702, M=7576.862137, N=5535.543249, O=117963.5947, P=6038.910662, Q=6038.910662, R=205.0347883, S=107018.7884, T=117963.5947, U=5857.204582
[24] A="Global Burden of Disease (GBD) 2021 data, Diarrheal diseases"
[25] A="Diarrheal diseases" | B="Number of under-5 deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Under 5",$A25,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D25  fmt #,##0
        values: D=471817.5683, E=5733.998575, F=1235.207597, G=350657.2894, H=14009.32887, I=276472.2595, J=12012.32204, K=33232.93012, L=757.2978928, M=15203.71588, N=13967.68904, O=471817.5683, P=7725.235219, Q=7725.235219, R=2211.832619, S=453234.3003, T=471817.5683, U=14009.32887
[26] A="Diarrheal diseases" | B="Number of "Early neonatal" (0-6 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Early neonatal",$A25,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D26  fmt #,##0
        values: D=30774.0744, E=34.98095828, F=26.84398085, G=20341.86256, H=592.0618319, I=15225.68063, J=714.569173, K=786.0497357, L=17.7187533, M=802.9939743, N=593.8372643, O=30774.0744, P=304.8180525, Q=304.8180525, R=107.6699171, S=29178.74042, T=30774.0744, U=592.0618319
[27] A="Diarrheal diseases" | B="Number of "Late neonatal" (7-27 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Late neonatal",$A26,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D27  fmt #,##0
        values: D=45816.7651, E=215.1501387, F=49.96225996, G=29580.03033, H=1025.738172, I=21860.25284, J=1290.352241, K=1136.047116, L=25.11060032, M=1055.804169, N=1020.047334, O=45816.7651, P=313.3385053, Q=313.3385053, R=202.8575044, S=42430.1796, T=45816.7651, U=1025.738172
[28] A="Diarrheal diseases" | B="Number of "Post neonatal" (28-364 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Post neonatal",$A25,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D28  fmt #,##0
        values: D=230995.8767, E=4813.315407, F=619.6885427, G=181001.4873, H=7027.311177, I=148674.7096, J=6668.997745, K=20959.20425, L=353.9433347, M=7856.383789, N=7200.189705, O=230995.8767, P=3716.003216, Q=3716.003216, R=1277.470341, S=227328.2757, T=230995.8767, U=7027.311177
[29] A="Diarrheal diseases" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note] | C="-"
    D  entered values: D=1  fmt #,##0.0
    E:U  =$D$11   <- as written in E29  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1
[30] A="Diarrheal diseases" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note] | C="-"
    D:U  =D28/11   <- as written in D30  fmt #,##0
        values: D=20999.62515, E=437.5741279, F=56.33532206, G=16454.68066, H=638.8464706, I=13515.88269, J=606.2725223, K=1905.382205, L=32.17666679, M=714.2167081, N=654.5627004, O=20999.62515, P=337.8184742, Q=337.8184742, R=116.1336673, S=20666.20688, T=20999.62515, U=638.8464706
[31] A="Diarrheal diseases" | B="Number of deaths in 1-5 month olds (per year)" [note] | C="-"
    D:U  =5*D30*D29   <- as written in D31  fmt #,##0
        values: D=104998.1258, E=2187.87064, F=281.6766103, G=82273.40331, H=3194.232353, I=67579.41344, J=3031.362611, K=9526.911023, L=160.883334, M=3571.083541, N=3272.813502, O=104998.1258, P=1689.092371, Q=1689.092371, R=580.6683367, S=103331.0344, T=104998.1258, U=3194.232353
[32] A="Diarrheal diseases" | B="Number of remaining deaths in 6-59 months olds (per year)" [note] | C="-"
    D:U  =D25-sum(D26:D27,D31)   <- as written in D32  fmt #,##0
        values: D=290228.603, E=3295.996838, F=876.7247454, G=218461.9932, H=9197.296512, I=171806.9125, J=6976.038012, K=21783.92224, L=553.5852052, M=9773.834195, N=9080.990936, O=290228.603, P=5417.986291, Q=5417.986291, R=1320.636861, S=278294.3459, T=290228.603, U=9197.296512
[33] A="Global Burden of Disease (GBD) 2021 data, Communicable, maternal, neonatal, and nutritional diseases"
[34] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of under-5 deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Under 5",$A34,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D34  fmt #,##0
        values: D=2290560.855, E=18346.51822, F=7872.894897, G=1915042.554, H=95485.68258, I=1721348.297, J=35939.99576, K=257164.5502, L=5609.344285, M=89696.42022, N=92620.28477, O=2290560.855, P=64536.1257, Q=64536.1257, R=6664.498162, S=2212689.349, T=2290560.855, U=95485.68258
[35] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of "Early neonatal" (0-6 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Early Neonatal",$A34,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D35  fmt #,##0
        values: D=748233.6174, E=4227.596516, F=1684.429965, G=703582.7146, H=28650.96846, I=656133.3355, J=10230.26445, K=45322.98997, L=1954.174871, M=23121.14386, N=28270.58839, O=748233.6174, P=16982.95674, Q=16982.95674, R=1747.295454, S=749469.7788, T=748233.6174, U=28650.96846
[36] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of "Late neonatal" (7-27 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Late Neonatal",$A35,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D36  fmt #,##0
        values: D=295703.588, E=1614.322818, F=613.8213819, G=220213.706, H=13356.44878, I=192990.0279, J=3997.565046, K=15510.79719, L=463.4272317, M=9075.831724, N=12824.15717, O=295703.588, P=5040.222382, Q=5040.222382, R=678.623807, S=274649.2591, T=295703.588, U=13356.44878
[37] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of "Post neonatal" (28-364 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Post Neonatal",$A36,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D37  fmt #,##0
        values: D=654771.2446, E=10435.62318, F=2013.487559, G=547735.3381, H=25942.11805, I=498445.8726, J=12495.70035, K=92250.29586, L=1278.963306, M=27703.1872, N=25644.87041, O=654771.2446, P=15439.77873, Q=15439.77873, R=2527.669676, S=641473.0973, T=654771.2446, U=25942.11805
[38] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note] | C="-"
    D  entered values: D=1  fmt #,##0.0
    E:U  =$D$11   <- as written in E38  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1
[39] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note] | C="-"
    D:U  =D37/11   <- as written in D39  fmt #,##0
        values: D=59524.6586, E=948.6930167, F=183.0443236, G=49794.12165, H=2358.374368, I=45313.26115, J=1135.972759, K=8386.390532, L=116.2693914, M=2518.471564, N=2331.351855, O=59524.6586, P=1403.616249, Q=1403.616249, R=229.7881524, S=58315.73612, T=59524.6586, U=2358.374368
[40] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of deaths in 1-5 month olds (per year)" [note] | C="-"
    D:U  =5*D39*D38   <- as written in D40  fmt #,##0
        values: D=297623.293, E=4743.465083, F=915.2216179, G=248970.6082, H=11791.87184, I=226566.3057, J=5679.863797, K=41931.95266, L=581.3469572, M=12592.35782, N=11656.75928, O=297623.293, P=7018.081243, Q=7018.081243, R=1148.940762, S=291578.6806, T=297623.293, U=11791.87184
[41] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of remaining deaths in 6-59 months olds (per year)" [note] | C="-"
    D:U  =D34-sum(D35:D36,D40)   <- as written in D41  fmt #,##0
        values: D=949000.3569, E=7761.133803, F=4659.421932, G=742275.5255, H=41686.3935, I=645658.628, J=16032.30246, K=154398.8104, L=2610.395225, M=44907.08682, N=39868.77994, O=949000.3569, P=35494.86534, Q=35494.86534, R=3089.638139, S=896991.6309, T=949000.3569, U=41686.3935
[42] A="Global Burden of Disease (GBD) 2021 data, Maternal and neonatal disorders"
[43] A="Maternal and neonatal disorders" | B="Number of under-5 deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Under 5",$A43,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D43  fmt #,##0
        values: D=795678.2737, E=6877.495379, F=2100.805696, G=745203.9938, H=27323.0042, I=695547.8405, J=10303.24253, K=39091.00222, L=2327.488242, M=32564.95488, N=26848.40173, O=795678.2737, P=20056.84243, Q=20056.84243, R=1745.341937, S=796580.2053, T=795678.2737, U=27323.0042
[44] A="Maternal and neonatal disorders" | B="Number of "Early neonatal" (0-6 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Early Neonatal",$A44,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D44  fmt #,##0
        values: D=625719.9911, E=4089.469626, F=1470.171608, G=602590.2827, H=21069.58105, I=564678.8946, J=8401.627102, K=32365.57953, L=1760.634226, M=20354.89101, N=20830.98531, O=625719.9911, P=14719.55538, Q=14719.55538, R=1443.08274, S=632707.2155, T=625719.9911, U=21069.58105
[45] A="Maternal and neonatal disorders" | B="Number of "Late neonatal" (7-27 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Late Neonatal",$A45,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D45  fmt #,##0
        values: D=145527.2906, E=1212.459277, F=344.2196743, G=119053.7198, H=5223.909733, I=107885.818, J=1462.799731, K=3523.217012, L=301.218871, M=6117.842256, N=5025.224194, O=145527.2906, P=2801.098118, Q=2801.098118, R=226.980188, S=138853.4266, T=145527.2906, U=5223.909733
[46] A="Maternal and neonatal disorders" | B="Number of "Post neonatal" (28-364 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Post Neonatal",$A46,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D46  fmt #,##0
        values: D=22880.37331, E=1553.289639, F=223.3161251, G=22219.32791, H=920.9596887, I=21830.29608, J=416.2546025, K=3011.332953, L=214.9371544, M=5280.001663, N=891.9706956, O=22880.37331, P=1976.465564, Q=1976.465564, R=71.82732835, S=23539.31053, T=22880.37331, U=920.9596887
[47] A="Maternal and neonatal disorders" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note] | C="-"
    D  entered values: D=1  fmt #,##0.0
    E:U  =$D$11   <- as written in E47  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1
[48] A="Maternal and neonatal disorders" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note] | C="-"
    D:U  =D46/11   <- as written in D48  fmt #,##0
        values: D=2080.033937, E=141.208149, F=20.30146592, G=2019.938901, H=83.72360806, I=1984.572371, J=37.8413275, K=273.7575412, L=19.53974131, M=480.0001511, N=81.08824505, O=2080.033937, P=179.6786876, Q=179.6786876, R=6.529757123, S=2139.937321, T=2080.033937, U=83.72360806
[49] A="Maternal and neonatal disorders" | B="Number of deaths in 1-5 month olds (per year)" [note] | C="-"
    D:U  =5*D48*D47   <- as written in D49  fmt #,##0
        values: D=10400.16969, E=706.0407451, F=101.5073296, G=10099.69451, H=418.6180403, I=9922.861853, J=189.2066375, K=1368.787706, L=97.69870653, M=2400.000756, N=405.4412253, O=10400.16969, P=898.3934382, Q=898.3934382, R=32.64878561, S=10699.68661, T=10400.16969, U=418.6180403
[50] A="Maternal and neonatal disorders" | B="Number of remaining deaths in 6-59 months olds (per year)" [note] | C="-"
    D:U  =D43-sum(D44:D45,D49)   <- as written in D50  fmt #,##0
        values: D=14030.82236, E=869.5257309, F=184.9070842, G=13460.29674, H=610.8953778, I=13060.26601, J=249.6090562, K=1833.41797, L=167.9364382, M=3692.22086, N=586.7510014, O=14030.82236, P=1637.795499, Q=1637.795499, R=42.63022338, S=14319.87659, T=14030.82236, U=610.8953778
[51] A="Global Burden of Disease (GBD) 2021 data, Nutritional deficiencies"
[52] A="Nutritional deficiencies" | B="Number of under-5 deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Under 5",$A52,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D52  fmt #,##0
        values: D=99240.40701, E=1561.703101, F=258.9275842, G=72010.87851, H=6082.167589, I=61127.92642, J=837.1334167, K=11672.04597, L=90.78435816, M=3571.214854, N=5672.786013, O=99240.40701, P=3377.893455, Q=3377.893455, R=202.1495981, S=92934.24067, T=99240.40701, U=6082.167589
[53] A="Nutritional deficiencies" | B="Number of "Early neonatal" (0-6 days) deaths (per year)" [note] | C="-"
    D:U  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt #,##0
[54] A="Nutritional deficiencies" | B="Number of "Late neonatal" (7-27 days) deaths (per year)" [note] | C="-"
    D:U  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt #,##0
[55] A="Nutritional deficiencies" | B="Number of "Post neonatal" (28-364 days) deaths (per year)" | C="-"
    D:U  =index('GBD 2021 mortality data - Imdad'!$A$1:$L$1639,match(concatenate(D$2,"Post Neonatal",$A55,"Number",D$5),'GBD 2021 mortality data - Imdad'!$B$1:$B$1639&'GBD 2021 mortality data - Imdad'!$D$1:$D$1639&'GBD 2021 mortality data - Imdad'!$E$1:$E$1639&'GBD 2021 mortality data - Imdad'!$F$1:$F$1639&'GBD 2021 mortality data - Imdad'!$G$1:$G$1639,0),match("val",'GBD 2021 mortality data - Imdad'!$A$1:$J$1,0))   <- as written in D55  fmt #,##0
        values: D=60011.69397, E=1259.902857, F=73.73060737, G=46536.80496, H=3033.70094, I=41399.3526, J=487.5403493, K=5768.150971, L=34.69070885, M=1654.015752, N=2910.303266, O=60011.69397, P=998.1829643, Q=998.1829643, R=114.9631948, S=57870.62532, T=60011.69397, U=3033.70094
[56] A="Nutritional deficiencies" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note] | C="-"
    D  entered values: D=1  fmt #,##0.0
    E:U  =$D$11   <- as written in E56  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1
[57] A="Nutritional deficiencies" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note] | C="-"
    D:U  =D55/11   <- as written in D57  fmt #,##0
        values: D=5455.608543, E=114.5366233, F=6.702782488, G=4230.618633, H=275.7909946, I=3763.577509, J=44.32184994, K=524.377361, L=3.153700804, M=150.3650684, N=264.5730242, O=5455.608543, P=90.74390585, Q=90.74390585, R=10.45119952, S=5260.965938, T=5455.608543, U=275.7909946
[58] A="Nutritional deficiencies" | B="Number of deaths in 1-5 month olds (per year)" [note] | C="-"
    D:U  =5*D57*D56   <- as written in D58  fmt #,##0
        values: D=27278.04271, E=572.6831167, F=33.51391244, G=21153.09316, H=1378.954973, I=18817.88754, J=221.6092497, K=2621.886805, L=15.76850402, M=751.8253418, N=1322.865121, O=27278.04271, P=453.7195292, Q=453.7195292, R=52.25599761, S=26304.82969, T=27278.04271, U=1378.954973
[59] A="Nutritional deficiencies" | B="Number of remaining deaths in 6-59 months olds (per year)" [note] | C="-"
    D:U  =D52-sum(D53:D54,D58)   <- as written in D59  fmt #,##0
        values: D=71962.36429, E=989.0199844, F=225.4136717, G=50857.78535, H=4703.212616, I=42310.03888, J=615.524167, K=9050.159164, L=75.01585414, M=2819.389512, N=4349.920893, O=71962.36429, P=2924.173926, Q=2924.173926, R=149.8936005, S=66629.41097, T=71962.36429, U=4703.212616
[60] A="Global Burden of Disease (GBD) 2021 data, Other infectious diseases"
[61] B="Number of under-5 deaths (per year)" | C="-"
    D:U  =D34-(D16+D25+D43+D52)   <- as written in D61  fmt #,##0
        values: D=789647.6081, E=4167.709645, F=3087.236326, G=646618.2861, H=41397.55832, I=597689.5652, J=10670.41162, K=159350.8568, L=2173.41715, M=29714.85278, N=39816.44932, O=789647.6081, P=26516.12714, Q=26516.12714, R=2269.0055, S=747969.7271, T=789647.6081, U=41397.55832
[62] B="Number of "Early neonatal" (0-6 days) deaths (per year)" | C="-"
    D:U  =D35-(D17+D26+D44+D53)   <- as written in D62  fmt #,##0
        values: D=91739.55192, E=103.1459312, F=187.4143758, G=80650.56931, H=6989.325582, I=76228.76025, J=1114.068174, K=12171.3607, L=175.8218913, M=1963.25888, N=6845.765813, O=91739.55192, P=1958.583307, Q=1958.583307, R=196.5427963, S=87583.82287, T=91739.55192, U=6989.325582
[63] B="Number of "Late neonatal" (7-27 days) deaths (per year)" | C="-"
    D:U  =D36-(D18+D27+D45+D54)   <- as written in D63  fmt #,##0
        values: D=104359.5323, E=186.7134024, F=219.6394476, G=71579.95584, H=7106.800876, I=63243.95702, J=1244.413074, K=10851.53306, L=137.0977604, M=1902.1853, N=6778.885638, O=104359.5323, P=1925.785758, Q=1925.785758, R=248.7861147, S=93365.65289, T=104359.5323, U=7106.800876
[64] B="Number of "Post neonatal" (28-364 days) deaths (per year)" | C="-"
    D:U  =D37-(D19+D28+D46+D55)   <- as written in D64  fmt #,##0
        values: D=305213.8131, E=2805.827984, F=809.4465915, G=270033.3468, H=13164.02438, I=260504.9395, J=4313.166298, K=57966.51396, L=604.7121104, M=10570.18268, N=12927.69282, O=305213.8131, P=6942.670061, Q=6942.670061, R=994.9146285, S=299840.2931, T=305213.8131, U=13164.02438
[65] B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note] | C="-"
    D:U  entered values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1  fmt #,##0.0
[66] B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note] | C="-"
    D:U  =D64/11   <- as written in D66  fmt #,##0
        values: D=27746.71028, E=255.0752713, F=73.58605377, G=24548.48607, H=1196.729489, I=23682.26723, J=392.1060271, K=5269.683087, L=54.97382822, M=960.9256981, N=1175.244802, O=27746.71028, P=631.1518238, Q=631.1518238, R=90.44678441, S=27258.20846, T=27746.71028, U=1196.729489
[67] B="Number of deaths in 1-5 month olds (per year)" [note] | C="-"
    D:U  =5*D66*D65   <- as written in D67  fmt #,##0
        values: D=138733.5514, E=1275.376357, F=367.9302689, G=122742.4303, H=5983.647445, I=118411.3361, J=1960.530135, K=26348.41544, L=274.8691411, M=4804.628491, N=5876.22401, O=138733.5514, P=3155.759119, Q=3155.759119, R=452.2339221, S=136291.0423, T=138733.5514, U=5983.647445
[68] B="Number of remaining deaths in 6-59 months olds (per year)" [note] | C="-"
    D:U  =D61-sum(D62:D63,D67)   <- as written in D68  fmt #,##0
        values: D=454814.9724, E=2602.473955, F=2312.252234, G=371645.3306, H=21317.78441, I=339805.5119, J=6351.400237, K=109979.5476, L=1585.628357, M=21044.78011, N=20315.57386, O=454814.9724, P=19475.99896, Q=19475.99896, R=1371.442666, S=430729.209, T=454814.9724, U=21317.78441
[69] A="Final parameters for the CEA"
[70] B="Proportion of mortalities among 6-59-month-olds attributed to measles or diarrheal disease"
    C  =SUMPRODUCT(D70:U70,D4:U4)   <- as written in C70  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.3159043812
    D:U  =SUM(D23,D32)/D14   <- as written in D70  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.372597474, E=0.3409136018, F=0.3578660846, G=0.351668261, H=0.3158598666, I=0.3276199101, J=0.4571527793, K=0.1859093248, L=0.2339592076, M=0.26247858, N=0.3210798208, O=0.372597474, P=0.2811066552, Q=0.2811066552, R=0.3992611842, S=0.3709975687, T=0.372597474, U=0.3158598666
[71] B="Proportion of mortalities among 6-59-month-olds attributed to other infectious diseases"
    C  =SUMPRODUCT(D71:U71,D4:U4)   <- as written in C71  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.4289757555
    D:U  =D68/D14   <- as written in D71  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.4151547012, E=0.2688448745, F=0.4272282858, G=0.426675478, H=0.4472703877, I=0.4444498634, J=0.3293598402, K=0.6096855632, L=0.4745017114, M=0.318362093, N=0.4462700072, O=0.4151547012, P=0.4778635042, Q=0.4778635042, R=0.3589001759, S=0.4147262968, T=0.4151547012, U=0.4472703877
[72] B="Proportion of mortalities among 6-59-month-olds attributed to any infectious disease (including measles or diarrheal disease)"
    C  =sum(C70,C71)   <- as written in C72  fmt 0%
        values: C=0.7448801367
```
