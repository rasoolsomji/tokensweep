# Supplementary calculations for 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Burkina Faso" | D="Cameroon" | E="Côte d'Ivoire" | F="Democratic Republic of the Congo" | G="Guinea" | H="Kenya" | I="Mali" | J="Niger" | K="Nigeria"
[2] B="Below, we estimate mortality by cause in the population participating in VAS programs (6- to 59-month olds in the specified countries) based on estimates from the Global Burden of Disease Project (GBD)."
[3] A="Global Burden of Disease (GBD) 2019 data, measles"
[4] A="Measles" | B="Number of under-5 deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Under 5",$A4,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C4  fmt #,##0
        values: C=2083.452176, D=1942.618027, E=188.8174766, F=3123.420902, G=995.7713051, H=369.2190891, I=2443.818724, J=9653.753707, K=6076.41899
[5] A="Measles" | B="Number of "Early neonatal" (0-6 days) deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Early Neonatal",$A5,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C5  fmt #,##0
        values: C=0, D=0, E=0, F=213.1905408, G=0, H=0, I=0, J=0, K=0
[6] A="Measles" | B="Number of "Late neonatal" (7-27 days) deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Late Neonatal",$A6,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C6  fmt #,##0
        values: C=0, D=0, E=0, F=43.47452123, G=0, H=0, I=0, J=0, K=0
[7] A="Measles" | B="Number of "Post neonatal" (28-364 days) deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Post Neonatal",$A7,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C7  fmt #,##0
        values: C=615.9703476, D=528.3430129, E=51.67506087, F=940.0679784, G=252.3160467, H=111.3914527, I=674.5752946, J=2535.959019, K=1095.1748
[8] A="Measles" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    C  entered values: C=1  fmt #,##0.0
    D:K  =$C$8   <- as written in D8  fmt #,##0.0
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1
[9] A="Measles" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    C:K  =C7/11   <- as written in C9  fmt #,##0
        values: C=55.99730432, D=48.03118299, E=4.697732806, F=85.46072531, G=22.93782243, H=10.1264957, I=61.32502679, J=230.541729, K=99.56134541
[10] A="Measles" | B="Number of deaths in 1-5 month olds (per year)" [note]
    C:K  =5*C9*C8   <- as written in C10  fmt #,##0
        values: C=279.9865216, D=240.1559149, E=23.48866403, F=427.3036266, G=114.6891122, H=50.6324785, I=306.6251339, J=1152.708645, K=497.8067271
[11] A="Measles" | B="Number of remaining deaths in 6-59 months olds (per year)" [note]
    C:K  =C4-sum(C5:C6,C10)   <- as written in C11  fmt #,##0
        values: C=1803.465655, D=1702.462112, E=165.3288126, F=2439.452214, G=881.0821929, H=318.5866106, I=2137.19359, J=8501.045062, K=5578.612263
[12] A="Global Burden of Disease (GBD) 2019 data, Diarrheal diseases"
[13] A="Diarrheal diseases" | B="Number of under-5 deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Under 5",$A13,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C13  fmt #,##0
        values: C=9151.731106, D=13471.72799, E=3977.855075, F=18979.54673, G=2792.805045, H=7847.490696, I=6474.097551, J=22975.32483, K=132554.9458
[14] A="Diarrheal diseases" | B="Number of "Early neonatal" (0-6 days) deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Early Neonatal",$A14,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C14  fmt #,##0
        values: C=138.9292767, D=290.1973452, E=108.5208194, F=725.0958856, G=61.52402053, H=637.9846233, I=196.5409199, J=284.0441729, K=1991.044492
[15] A="Diarrheal diseases" | B="Number of "Late neonatal" (7-27 days) deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Late Neonatal",$A15,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C15  fmt #,##0
        values: C=420.1399361, D=626.5421438, E=245.0759705, F=1156.690402, G=145.2444333, H=865.1332422, I=337.493752, J=846.965731, K=4695.038408
[16] A="Diarrheal diseases" | B="Number of "Post neonatal" (28-364 days) deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Post Neonatal",$A16,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C16  fmt #,##0
        values: C=4166.392215, D=6046.204418, E=1429.618315, F=10035.0135, G=1141.932824, H=3915.73998, I=2834.217454, J=8339.273184, K=62131.26441
[17] A="Diarrheal diseases" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    C  entered values: C=1  fmt #,##0.0
    D:K  =$C$8   <- as written in D17  fmt #,##0.0
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1
[18] A="Diarrheal diseases" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    C:K  =C16/11   <- as written in C18  fmt #,##0
        values: C=378.7629286, D=549.6549471, E=129.9653013, F=912.2739548, G=103.8120749, H=355.9763618, I=257.6561322, J=758.115744, K=5648.296764
[19] A="Diarrheal diseases" | B="Number of deaths in 1-5 month olds (per year)" [note]
    C:K  =5*C18*C17   <- as written in C19  fmt #,##0
        values: C=1893.814643, D=2748.274736, E=649.8265067, F=4561.369774, G=519.0603745, H=1779.881809, I=1288.280661, J=3790.57872, K=28241.48382
[20] A="Diarrheal diseases" | B="Number of remaining deaths in 6-59 months olds (per year)" [note]
    C:K  =C13-sum(C14:C15,C19)   <- as written in C20  fmt #,##0
        values: C=6698.84725, D=9806.713765, E=2974.431779, F=12536.39066, G=2066.976217, H=4564.491021, I=4651.782218, J=18053.73621, K=97627.37913
[21] A="Global Burden of Disease (GBD) 2019 data, Communicable, maternal, neonatal, and nutritional diseases"
[22] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of under-5 deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Under 5",$A22,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C22  fmt #,##0
        values: C=78851.1003, D=55800.17046, E=57297.85472, F=146985.756, G=38803.1646, H=47856.04109, I=94761.37082, J=106319.1525, K=676402.9018
[23] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of "Early neonatal" (0-6 days) deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Early Neonatal",$A23,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C23  fmt #,##0
        values: C=17929.3449, D=15658.22488, E=23250.27761, F=47864.25272, G=10088.26102, H=18877.20305, I=29206.62819, J=21199.59032, K=205607.957
[24] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of "Late neonatal" (7-27 days) deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Late Neonatal",$A24,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C24  fmt #,##0
        values: C=5905.479894, D=4182.320652, E=4753.388392, F=9506.047935, G=3198.653959, H=4696.948493, I=6125.073722, J=6872.931093, K=48563.91883
[25] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of "Post neonatal" (28-364 days) deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Post Neonatal",$A25,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C25  fmt #,##0
        values: C=24032.13734, D=16398.31882, E=10424.87457, F=44514.11916, G=10131.7027, H=13397.36514, I=23752.01117, J=26673.13569, K=176850.9145
[26] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    C  entered values: C=1  fmt #,##0.0
    D:K  =$C$8   <- as written in D26  fmt #,##0.0
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1
[27] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    C:K  =C25/11   <- as written in C27  fmt #,##0
        values: C=2184.739758, D=1490.756256, E=947.7158698, F=4046.738106, G=921.0638823, H=1217.942286, I=2159.273742, J=2424.830517, K=16077.35586
[28] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of deaths in 1-5 month olds (per year)" [note]
    C:K  =5*C27*C26   <- as written in C28  fmt #,##0
        values: C=10923.69879, D=7453.781281, E=4738.579349, F=20233.69053, G=4605.319411, H=6089.711428, I=10796.36871, J=12124.15259, K=80386.7793
[29] A="Communicable, maternal, neonatal, and nutritional diseases" | B="Number of remaining deaths in 6-59 months olds (per year)" [note]
    C:K  =C22-sum(C23:C24,C28)   <- as written in C29  fmt #,##0
        values: C=44092.57671, D=28505.84365, E=24555.60937, F=69381.76484, G=20910.93021, H=18192.17812, I=48633.3002, J=66122.47847, K=341844.2467
[30] A="Global Burden of Disease (GBD) 2019 data, Maternal and neonatal disorders"
[31] A="Maternal and neonatal disorders" | B="Number of under-5 deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Under 5",$A31,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C31  fmt #,##0
        values: C=19280.88532, D=15687.77267, E=23029.54205, F=42976.46898, G=10932.30342, H=18316.72304, I=32005.72789, J=22545.62864, K=195397.364
[32] A="Maternal and neonatal disorders" | B="Number of "Early neonatal" (0-6 days) deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Early Neonatal",$A32,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C32  fmt #,##0
        values: C=15502.6788, D=13371.45288, E=20270.83575, F=39188.56776, G=8793.836189, H=15618.10382, I=26429.7996, J=18489.44217, K=171507.18
[33] A="Maternal and neonatal disorders" | B="Number of "Late neonatal" (7-27 days) deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Late Neonatal",$A33,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C33  fmt #,##0
        values: C=2871.548327, D=1993.632276, E=2448.882897, F=2774.750799, G=1682.633262, H=2147.990078, I=3900.950649, J=3507.607149, K=22246.22473
[34] A="Maternal and neonatal disorders" | B="Number of "Post neonatal" (28-364 days) deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Post Neonatal",$A34,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C34  fmt #,##0
        values: C=795.514825, D=274.2068971, E=241.1186002, F=914.4215202, G=382.6165192, H=503.5382165, I=1466.084547, J=421.2773139, K=1228.069909
[35] A="Maternal and neonatal disorders" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    C  entered values: C=1  fmt #,##0.0
    D:K  =$C$8   <- as written in D35  fmt #,##0.0
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1
[36] A="Maternal and neonatal disorders" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    C:K  =C34/11   <- as written in C36  fmt #,##0
        values: C=72.31952955, D=24.92789974, E=21.91987275, F=83.12922911, G=34.78331993, H=45.7762015, I=133.2804134, J=38.29793763, K=111.642719
[37] A="Maternal and neonatal disorders" | B="Number of deaths in 1-5 month olds (per year)" [note]
    C:K  =5*C36*C35   <- as written in C37  fmt #,##0
        values: C=361.5976477, D=124.6394987, E=109.5993637, F=415.6461456, G=173.9165996, H=228.8810075, I=666.4020668, J=191.4896882, K=558.2135949
[38] A="Maternal and neonatal disorders" | B="Number of remaining deaths in 6-59 months olds (per year)" [note]
    C:K  =C31-sum(C32:C33,C37)   <- as written in C38  fmt #,##0
        values: C=545.0605474, D=198.0480187, E=200.2240395, F=597.5042696, G=281.9173671, H=321.7481335, I=1008.575576, J=357.0896303, K=1085.745723
[39] A="Global Burden of Disease (GBD) 2019 data, Nutritional deficiencies"
[40] A="Nutritional deficiencies" | B="Number of under-5 deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Under 5",$A40,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C40  fmt #,##0
        values: C=3240.766172, D=511.8589187, E=405.2707627, F=3209.696883, G=1366.196343, H=2228.863407, I=12360.99778, J=2170.903038, K=4533.715369
[41] A="Nutritional deficiencies" | B="Number of "Early neonatal" (0-6 days) deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Early Neonatal",$A41,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C41  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0
[42] A="Nutritional deficiencies" | B="Number of "Late neonatal" (7-27 days) deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Late Neonatal",$A42,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C42  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0
[43] A="Nutritional deficiencies" | B="Number of "Post neonatal" (28-364 days) deaths (per year)"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C$1,"Post Neonatal",$A43,"Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C43  fmt #,##0
        values: C=1314.619861, D=227.6493195, E=142.2047, F=1750.771129, G=474.3186015, H=1018.345263, I=3615.922396, J=666.9676364, K=2051.585261
[44] A="Nutritional deficiencies" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    C  entered values: C=1  fmt #,##0.0
    D:K  =$C$8   <- as written in D44  fmt #,##0.0
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1
[45] A="Nutritional deficiencies" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    C:K  =C43/11   <- as written in C45  fmt #,##0
        values: C=119.5108964, D=20.69539268, E=12.9277, F=159.1610118, G=43.11987287, H=92.57684213, I=328.7202178, J=60.63342149, K=186.507751
[46] A="Nutritional deficiencies" | B="Number of deaths in 1-5 month olds (per year)" [note]
    C:K  =5*C45*C44   <- as written in C46  fmt #,##0
        values: C=597.5544822, D=103.4769634, E=64.6385, F=795.8050588, G=215.5993643, H=462.8842106, I=1643.601089, J=303.1671074, K=932.5387552
[47] A="Nutritional deficiencies" | B="Number of remaining deaths in 6-59 months olds (per year)" [note]
    C:K  =C40-sum(C41:C42,C46)   <- as written in C47  fmt #,##0
        values: C=2643.21169, D=408.3819553, E=340.6322627, F=2413.891824, G=1150.596979, H=1765.979196, I=10717.39669, J=1867.73593, K=3601.176614
[48] A="Global Burden of Disease (GBD) 2019 data, All infectious diseases"
[49] A="All infectious diseases" | B="Number of under-5 deaths (per year)"
    C:K  =C22-(C31+C40)   <- as written in C49  fmt #,##0
        values: C=56329.4488, D=39600.53887, E=33863.04191, F=100799.5902, G=26504.66484, H=27310.45465, I=50394.64515, J=81602.6208, K=476471.8224
[50] A="All infectious diseases" | B="Number of "Early neonatal" (0-6 days) deaths (per year)"
    C:K  =C23-(C32+C41)   <- as written in C50  fmt #,##0
        values: C=2426.666099, D=2286.772001, E=2979.441856, F=8675.684958, G=1294.424834, H=3259.09923, I=2776.828593, J=2710.148147, K=34100.77701
[51] A="All infectious diseases" | B="Number of "Late neonatal" (7-27 days) deaths (per year)"
    C:K  =C24-(C33+C42)   <- as written in C51  fmt #,##0
        values: C=3033.931568, D=2188.688376, E=2304.505495, F=6731.297137, G=1516.020696, H=2548.958416, I=2224.123073, J=3365.323944, K=26317.6941
[52] A="All infectious diseases" | B="Number of "Post neonatal" (28-364 days) deaths (per year)"
    C:K  =C25-(C34+C43)   <- as written in C52  fmt #,##0
        values: C=21922.00265, D=15896.4626, E=10041.55127, F=41848.92651, G=9274.767584, H=11875.48166, I=18670.00422, J=25584.89074, K=173571.2593
[53] A="All infectious diseases" | B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    C  entered values: C=1  fmt #,##0.0
    D:K  =$C$8   <- as written in D53  fmt #,##0.0
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1
[54] A="All infectious diseases" | B="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    C:K  =C52/11   <- as written in C54  fmt #,##0
        values: C=1992.909332, D=1445.132964, E=912.8682971, F=3804.447865, G=843.1606895, H=1079.589242, I=1697.273111, J=2325.899158, K=15779.20539
[55] A="All infectious diseases" | B="Number of deaths in 1-5 month olds (per year)" [note]
    C:K  =5*C54*C53   <- as written in C55  fmt #,##0
        values: C=9964.546659, D=7225.664819, E=4564.341485, F=19022.23932, G=4215.803447, H=5397.94621, I=8486.365556, J=11629.49579, K=78896.02695
[56] A="All infectious diseases" | B="Number of remaining deaths in 6-59 months olds (per year)" [note]
    C:K  =C49-sum(C50:C51,C55)   <- as written in C56  fmt #,##0
        values: C=40904.30447, D=27899.41367, E=24014.75307, F=66370.36875, G=19478.41586, H=16104.45079, I=36907.32792, J=63897.65291, K=337157.3244
```
