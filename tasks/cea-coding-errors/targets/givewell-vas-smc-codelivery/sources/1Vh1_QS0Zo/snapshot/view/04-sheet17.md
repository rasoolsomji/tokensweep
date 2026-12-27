# Sheet17

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Anambra" | E="Ebonyi" | F="Imo" | G="Kogi" | H="Ogun" | I="Osun" | J="Edo" | K="Delta" | L="Rivers" | M="Adamawa" | N="Akwa Ibom" | O="Benue" | P="Ekiti" | Q="Nasarawa" | R="Taraba"
[2] C="Below, we estimate mortality by cause in the population participating in VAS programs (6- to 59-month olds in the specified countries) based on estimates from the Global Burden of Disease Project (GBD)."
[3] A="Global Burden of Disease (GBD) 2019 data, measles"
[4] A="Measles" | B="Under 5" | C="Number of under-5 deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A4&$B4&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D4  fmt #,##0
        values: D=17.85969748, E=25.16038522, F=15.49645298, G=12.10947664, H=55.7358234, I=6.787061154, J=11.55855753, K=18.72352073, L=9.668580475, M=73.24455414, N=5.309874607, O=125.4070902, P=4.157590193, Q=50.87708862, R=168.8162065
[5] A="Measles" | B="0 to 6 days (early neonatal)" | C="Number of "Early neonatal" (0-6 days) deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A5&$B5&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D5  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[6] A="Measles" | B="7 to 27 days (late neonatal)" | C="Number of "Late neonatal" (7-27 days) deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A6&$B6&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D6  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[7] A="Measles" | B="28 to 364 days (post neonatal)" | C="Number of "Post neonatal" (28-364 days) deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A7&$B7&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D7  fmt #,##0
        values: D=4.423358327, E=5.388017886, F=4.272886535, G=2.477968916, H=13.68694176, I=1.659767365, J=2.585096967, K=3.76375812, L=2.107528809, M=13.73704183, N=1.406138079, O=27.96352296, P=0.8928297742, Q=10.62345897, R=32.08340466
[8] A="Measles" | C="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    D  entered values: D=1  fmt #,##0.0
    E:R  =$D$8   <- as written in E8  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1
[9] A="Measles" | C="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    D:R  =D7/11   <- as written in D9  fmt #,##0
        values: D=0.4021234843, E=0.4898198078, F=0.3884442305, G=0.2252699015, H=1.244267433, I=0.1508879423, J=0.2350088152, K=0.3421598291, L=0.1915935281, M=1.248821985, N=0.1278307344, O=2.542138451, P=0.08116634311, Q=0.9657689975, R=2.916673151
[10] A="Measles" | C="Number of deaths in 1-5 month olds (per year)" [note]
    D:R  =5*D9*D8   <- as written in D10  fmt #,##0
        values: D=2.010617422, E=2.449099039, F=1.942221152, G=1.126349507, H=6.221337163, I=0.7544397115, J=1.175044076, K=1.710799145, L=0.9579676406, M=6.244109924, N=0.6391536721, O=12.71069226, P=0.4058317156, Q=4.828844988, R=14.58336576
[11] A="Measles" | C="Number of remaining deaths in 6-59 months olds (per year)" [note]
    D:R  =D4-sum(D5:D6,D10)   <- as written in D11  fmt #,##0
        values: D=15.84908005, E=22.71128618, F=13.55423183, G=10.98312713, H=49.51448624, I=6.032621443, J=10.38351345, K=17.01272158, L=8.710612835, M=67.00044422, N=4.670720935, O=112.6963979, P=3.751758477, Q=46.04824363, R=154.2328407
[12] A="Global Burden of Disease (GBD) 2019 data, Diarrheal diseases"
[13] A="Diarrheal diseases" | B="Under 5" | C="Number of under-5 deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A13&$B13&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D13  fmt #,##0
        values: D=527.3843021, E=863.7292974, F=684.6036095, G=358.9317813, H=1961.576696, I=331.6713724, J=531.9093041, K=932.7184668, L=698.5771604, M=1792.518985, N=235.8614688, O=2598.681099, P=261.3046733, Q=1488.494934, R=4971.836451
[14] A="Diarrheal diseases" | B="0 to 6 days (early neonatal)" | C="Number of "Early neonatal" (0-6 days) deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A14&$B14&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D14  fmt #,##0
        values: D=24.09495771, E=19.58391461, F=38.53956214, G=11.53787961, H=58.34086374, I=17.17300355, J=17.45744143, K=22.96305318, L=20.83510073, M=27.40055133, N=11.54580852, O=56.43793913, P=8.35399898, Q=32.05425906, R=70.61424279
[15] A="Diarrheal diseases" | B="7 to 27 days (late neonatal)" | C="Number of "Late neonatal" (7-27 days) deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A15&$B15&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D15  fmt #,##0
        values: D=32.27285513, E=38.95461712, F=45.10719646, G=17.78068877, H=98.09492995, I=20.56695412, J=26.97215714, K=43.09390723, L=33.96682009, M=66.87657355, N=14.23559134, O=116.4531636, P=12.47435059, Q=67.02773261, R=182.2070996
[16] A="Diarrheal diseases" | B="28 to 364 days (post neonatal)" | C="Number of "Post neonatal" (28-364 days) deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A16&$B16&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D16  fmt #,##0
        values: D=315.2501924, E=459.6910012, F=426.6946491, G=190.850842, H=1165.234307, I=189.1959992, J=295.2342368, K=491.3626913, L=381.2421014, M=864.7450087, N=139.4161985, O=1457.282354, P=136.2337778, Q=796.09716, R=2509.647553
[17] A="Diarrheal diseases" | C="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    D  entered values: D=1  fmt #,##0.0
    E:R  =$D$8   <- as written in E17  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1
[18] A="Diarrheal diseases" | C="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    D:R  =D16/11   <- as written in D18  fmt #,##0
        values: D=28.6591084, E=41.79009101, F=38.79042265, G=17.35007655, H=105.9303915, I=17.19963629, J=26.83947608, K=44.66933557, L=34.65837286, M=78.6131826, N=12.67419987, O=132.480214, P=12.38488889, Q=72.37246909, R=228.1497776
[19] A="Diarrheal diseases" | C="Number of deaths in 1-5 month olds (per year)" [note]
    D:R  =5*D18*D17   <- as written in D19  fmt #,##0
        values: D=143.295542, E=208.9504551, F=193.9521132, G=86.75038275, H=529.6519577, I=85.99818144, J=134.1973804, K=223.3466779, L=173.2918643, M=393.065913, N=63.37099933, O=662.4010699, P=61.92444445, Q=361.8623454, R=1140.748888
[20] A="Diarrheal diseases" | C="Number of remaining deaths in 6-59 months olds (per year)" [note]
    D:R  =D13-sum(D14:D15,D19)   <- as written in D20  fmt #,##0
        values: D=327.7209473, E=596.2403106, F=407.0047376, G=242.8628302, H=1275.488945, I=207.9332333, J=353.2823251, K=643.3148286, L=470.4833753, M=1305.175947, N=146.7090696, O=1763.388926, P=178.5518792, Q=1027.550597, R=3578.266221
[21] A="Global Burden of Disease (GBD) 2019 data, Communicable, maternal, neonatal, and nutritional diseases"
[22] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Under 5" | C="Number of under-5 deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A22&$B22&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D22  fmt #,##0
        values: D=7142.110275, E=6993.988801, F=10489.90213, G=3246.562606, H=18287.14449, I=4113.554881, J=4812.805935, K=6913.635617, L=6066.608993, M=12131.5791, N=3191.557343, O=23702.07949, P=2368.286167, Q=11638.50733, R=29686.59996
[23] A="Communicable, maternal, neonatal, and nutritional diseases" | B="0 to 6 days (early neonatal)" | C="Number of "Early neonatal" (0-6 days) deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A23&$B23&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D23  fmt #,##0
        values: D=3189.001908, E=2433.354076, F=4660.979503, G=1368.3101, H=7540.901279, I=1899.627952, J=1971.471576, K=2568.288103, L=2126.167861, M=3535.385867, N=1223.261877, O=8320.314551, P=897.8366006, Q=4091.97616, R=8648.943249
[24] A="Communicable, maternal, neonatal, and nutritional diseases" | B="7 to 27 days (late neonatal)" | C="Number of "Late neonatal" (7-27 days) deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A24&$B24&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D24  fmt #,##0
        values: D=509.2620502, E=508.7455817, F=773.7757722, G=226.9085233, H=1358.278824, I=297.0060283, J=340.4576432, K=492.2771106, L=414.2474273, M=848.9223243, N=207.8687477, O=1672.997698, P=166.8130442, Q=840.6320517, R=2181.283881
[25] A="Communicable, maternal, neonatal, and nutritional diseases" | B="28 to 364 days (post neonatal)" | C="Number of "Post neonatal" (28-364 days) deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A25&$B25&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D25  fmt #,##0
        values: D=1731.97017, E=1849.39778, F=2617.713561, G=767.0200692, H=4685.581409, I=939.8690807, J=1202.263105, K=1799.650355, L=1620.889213, M=3201.40251, N=811.9118308, O=6376.165976, P=599.6632835, Q=3116.060354, R=8194.253746
[26] A="Communicable, maternal, neonatal, and nutritional diseases" | C="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    D  entered values: D=1  fmt #,##0.0
    E:R  =$D$8   <- as written in E26  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1
[27] A="Communicable, maternal, neonatal, and nutritional diseases" | C="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    D:R  =D25/11   <- as written in D27  fmt #,##0
        values: D=157.4518336, E=168.1270709, F=237.9739601, G=69.7290972, H=425.9619463, I=85.4426437, J=109.2966459, K=163.6045777, L=147.3535648, M=291.0365918, N=73.81016644, O=579.6514523, P=54.51484396, Q=283.278214, R=744.9321588
[28] A="Communicable, maternal, neonatal, and nutritional diseases" | C="Number of deaths in 1-5 month olds (per year)" [note]
    D:R  =5*D27*D26   <- as written in D28  fmt #,##0
        values: D=787.2591681, E=840.6353547, F=1189.869801, G=348.645486, H=2129.809731, I=427.2132185, J=546.4832294, K=818.0228886, L=736.7678242, M=1455.182959, N=369.0508322, O=2898.257262, P=272.5742198, Q=1416.39107, R=3724.660794
[29] A="Communicable, maternal, neonatal, and nutritional diseases" | C="Number of remaining deaths in 6-59 months olds (per year)" [note]
    D:R  =D22-sum(D23:D24,D28)   <- as written in D29  fmt #,##0
        values: D=2656.587149, E=3211.253789, F=3865.277051, G=1302.698497, H=7258.154659, I=1489.707682, J=1954.393487, K=3035.047516, L=2789.425881, M=6292.087952, N=1391.375886, O=10810.50998, P=1031.062302, Q=5289.508049, R=15131.71203
[30] A="Global Burden of Disease (GBD) 2019 data, Maternal and neonatal disorders"
[31] A="Maternal and neonatal disorders" | B="Under 5" | C="Number of under-5 deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A31&$B31&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D31  fmt #,##0
        values: D=2861.377272, E=2261.482853, F=4131.503659, G=1209.444206, H=6997.868826, I=1641.275026, J=1748.086437, K=2316.256909, L=1884.805775, M=3362.015582, N=1038.480657, O=7866.124946, P=800.3554528, Q=3849.674858, R=8412.074946
[32] A="Maternal and neonatal disorders" | B="0 to 6 days (early neonatal)" | C="Number of "Early neonatal" (0-6 days) deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A32&$B32&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D32  fmt #,##0
        values: D=2662.141716, E=2033.510476, F=3883.983124, G=1116.024653, H=6392.322875, I=1541.522823, J=1609.344906, K=2098.355926, L=1729.804881, M=2948.295794, N=975.2040703, O=7017.417331, P=738.4436004, Q=3435.724413, R=7301.674866
[33] A="Maternal and neonatal disorders" | B="7 to 27 days (late neonatal)" | C="Number of "Late neonatal" (7-27 days) deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A33&$B33&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D33  fmt #,##0
        values: D=185.4924038, E=211.9590836, F=231.9343086, G=86.7536971, H=566.2539728, I=92.99284229, J=128.6627436, K=201.4449966, L=144.3570176, M=382.1643007, N=59.37587154, O=782.5246299, P=57.53671422, Q=383.3115867, R=1030.86687
[34] A="Maternal and neonatal disorders" | B="28 to 364 days (post neonatal)" | C="Number of "Post neonatal" (28-364 days) deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A34&$B34&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D34  fmt #,##0
        values: D=12.40965662, E=13.08172858, F=14.27049462, G=5.609303214, H=34.276653, I=6.023461456, J=8.62938334, K=13.55421143, L=8.99197252, M=23.93739897, N=3.470194986, O=56.5762361, P=3.668498765, Q=25.34467223, R=60.96617863
[35] A="Maternal and neonatal disorders" | C="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    D  entered values: D=1  fmt #,##0.0
    E:R  =$D$8   <- as written in E35  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1
[36] A="Maternal and neonatal disorders" | C="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    D:R  =D34/11   <- as written in D36  fmt #,##0
        values: D=1.128150602, E=1.189248052, F=1.297317693, G=0.5099366558, H=3.116059363, I=0.547587405, J=0.7844893945, K=1.232201039, L=0.8174520472, M=2.176127179, N=0.3154722714, O=5.143294191, P=0.3334998877, Q=2.304061112, R=5.542379875
[37] A="Maternal and neonatal disorders" | C="Number of deaths in 1-5 month olds (per year)" [note]
    D:R  =5*D36*D35   <- as written in D37  fmt #,##0
        values: D=5.640753011, E=5.946240262, F=6.486588465, G=2.549683279, H=15.58029682, I=2.737937025, J=3.922446973, K=6.161005194, L=4.087260236, M=10.88063589, N=1.577361357, O=25.71647096, P=1.667499439, Q=11.52030556, R=27.71189938
[38] A="Maternal and neonatal disorders" | C="Number of remaining deaths in 6-59 months olds (per year)" [note]
    D:R  =D31-sum(D32:D33,D37)   <- as written in D38  fmt #,##0
        values: D=8.102399797, E=10.0670534, F=9.099637541, G=4.116171681, H=23.71168181, I=4.021423873, J=6.156340176, K=10.29498163, L=6.556616407, M=20.67485047, N=2.323354035, O=40.46651419, P=2.707638775, Q=19.11855238, R=51.82131054
[39] A="Global Burden of Disease (GBD) 2019 data, Nutritional deficiencies"
[40] A="Nutritional deficiencies" | B="Under 5" | C="Number of under-5 deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A40&$B40&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D40  fmt #,##0
        values: D=22.19935276, E=41.36376613, F=26.03646214, G=14.90612651, H=81.16861838, I=12.07559408, J=22.16163252, K=42.083102, L=27.24434138, M=93.41445483, N=7.981324951, O=137.2677538, P=10.94014326, Q=76.47365451, R=217.9004706
[41] A="Nutritional deficiencies" | B="0 to 6 days (early neonatal)" | C="Number of "Early neonatal" (0-6 days) deaths (per year)"
    D:R  =iferror(index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A41&$B41&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0)),0)   <- as written in D41  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[42] A="Nutritional deficiencies" | B="7 to 27 days (late neonatal)" | C="Number of "Late neonatal" (7-27 days) deaths (per year)"
    D:R  =iferror(index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A42&$B42&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0)),0)   <- as written in D42  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[43] A="Nutritional deficiencies" | B="28 to 364 days (post neonatal)" | C="Number of "Post neonatal" (28-364 days) deaths (per year)"
    D:R  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match($A43&$B43&D$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in D43  fmt #,##0
        values: D=15.29420849, E=23.76993056, F=18.98935739, G=8.749991978, H=52.91201047, I=8.016956106, J=13.79276453, K=23.99536706, L=16.93959217, M=45.85553736, N=5.57284467, O=83.94278256, P=6.504526225, Q=44.7369121, R=108.4879973
[44] A="Nutritional deficiencies" | C="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    D  entered values: D=1  fmt #,##0.0
    E:R  =$D$8   <- as written in E44  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1
[45] A="Nutritional deficiencies" | C="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    D:R  =D43/11   <- as written in D45  fmt #,##0
        values: D=1.39038259, E=2.160902778, F=1.726305218, G=0.7954538162, H=4.81018277, I=0.7288141915, J=1.253887684, K=2.181397006, L=1.539962924, M=4.168685215, N=0.5066222427, O=7.631162051, P=0.5913205659, Q=4.066992009, R=9.862545211
[46] A="Nutritional deficiencies" | C="Number of deaths in 1-5 month olds (per year)" [note]
    D:R  =5*D45*D44   <- as written in D46  fmt #,##0
        values: D=6.951912948, E=10.80451389, F=8.631526088, G=3.977269081, H=24.05091385, I=3.644070957, J=6.269438422, K=10.90698503, L=7.699814622, M=20.84342607, N=2.533111213, O=38.15581025, P=2.956602829, Q=20.33496005, R=49.31272606
[47] A="Nutritional deficiencies" | C="Number of remaining deaths in 6-59 months olds (per year)" [note]
    D:R  =D40-sum(D41:D42,D46)   <- as written in D47  fmt #,##0
        values: D=15.24743981, E=30.55925224, F=17.40493605, G=10.92885743, H=57.11770453, I=8.43152312, J=15.8921941, K=31.17611698, L=19.54452676, M=72.57102876, N=5.448213738, O=99.11194353, P=7.983540428, Q=56.13869447, R=168.5877446
[48] A="Global Burden of Disease (GBD) 2019 data, All infectious diseases"
[49] A="All infectious diseases" | B="Under 5" | C="Number of under-5 deaths (per year)"
    D:R  =D22-(D31+D40)   <- as written in D49  fmt #,##0
        values: D=4258.53365, E=4691.142181, F=6332.362006, G=2022.212274, H=11208.10705, I=2460.204261, J=3042.557866, K=4555.295606, L=4154.558877, M=8676.149066, N=2145.095361, O=15698.68679, P=1556.990571, Q=7712.358818, R=21056.62454
[50] A="All infectious diseases" | B="0 to 6 days (early neonatal)" | C="Number of "Early neonatal" (0-6 days) deaths (per year)"
    D:R  =D23-(D32+D41)   <- as written in D50  fmt #,##0
        values: D=526.860192, E=399.8435995, F=776.9963787, G=252.2854462, H=1148.578404, I=358.1051293, J=362.1266696, K=469.9321769, L=396.3629801, M=587.0900728, N=248.0578064, O=1302.897219, P=159.3930002, Q=656.2517468, R=1347.268383
[51] A="All infectious diseases" | B="7 to 27 days (late neonatal)" | C="Number of "Late neonatal" (7-27 days) deaths (per year)"
    D:R  =D24-(D33+D42)   <- as written in D51  fmt #,##0
        values: D=323.7696464, E=296.7864982, F=541.8414636, G=140.1548262, H=792.0248513, I=204.0131861, J=211.7948996, K=290.8321139, L=269.8904097, M=466.7580235, N=148.4928761, O=890.4730682, P=109.27633, Q=457.320465, R=1150.417011
[52] A="All infectious diseases" | B="28 to 364 days (post neonatal)" | C="Number of "Post neonatal" (28-364 days) deaths (per year)"
    D:R  =D25-(D34+D43)   <- as written in D52  fmt #,##0
        values: D=1704.266305, E=1812.546121, F=2584.453709, G=752.660774, H=4598.392746, I=925.8286632, J=1179.840957, K=1762.100776, L=1594.957649, M=3131.609574, N=802.8687912, O=6235.646957, P=589.4902586, Q=3045.978769, R=8024.79957
[53] A="All infectious diseases" | C="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    D  entered values: D=1  fmt #,##0.0
    E:R  =$D$8   <- as written in E53  fmt #,##0.0
        values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1
[54] A="All infectious diseases" | C="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    D:R  =D52/11   <- as written in D54  fmt #,##0
        values: D=154.9333004, E=164.7769201, F=234.9503372, G=68.42370673, H=418.0357041, I=84.16624211, J=107.2582688, K=160.1909797, L=144.9961499, M=284.6917794, N=72.98807192, O=566.8769961, P=53.59002351, Q=276.9071608, R=729.5272337
[55] A="All infectious diseases" | C="Number of deaths in 1-5 month olds (per year)" [note]
    D:R  =5*D54*D53   <- as written in D55  fmt #,##0
        values: D=774.6665021, E=823.8846005, F=1174.751686, G=342.1185337, H=2090.178521, I=420.8312105, J=536.291344, K=800.9548984, L=724.9807494, M=1423.458897, N=364.9403596, O=2834.384981, P=267.9501175, Q=1384.535804, R=3647.636168
[56] A="All infectious diseases" | C="Number of remaining deaths in 6-59 months olds (per year)" [note]
    D:R  =D49-sum(D50:D51,D55)   <- as written in D56  fmt #,##0
        values: D=2633.237309, E=3170.627483, F=3838.772477, G=1287.653468, H=7177.325273, I=1477.254735, J=1932.344952, K=2993.576417, L=2763.324738, M=6198.842072, N=1383.604319, O=10670.93152, P=1020.371123, Q=5214.250802, R=14911.30298
```
