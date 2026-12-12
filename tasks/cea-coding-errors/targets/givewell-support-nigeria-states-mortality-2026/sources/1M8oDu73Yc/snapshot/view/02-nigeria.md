# Nigeria

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Nigeria (PMI states)" [note] | P="Nigeria (Global Fund states)" [note] | AD="Nigeria (other states)"
[2] E="Benue" | F="Nasarawa" | G="Plateau" | H="Bauchi" | I="Kebbi" | J="Sokoto" | K="Zamfara" | L="Ebonyi" | M="Akwa Ibom" | N="Cross River" | O="Oyo" | P="Overall" | Q="Kwara" | R="Niger" | S="Adamawa" | T="Gombe" | U="Taraba" | V="Yobe" | W="Jigawa" | X="Kaduna" | Y="Kano" | Z="Katsina" | AA="Delta" | AB="Ogun" | AC="Osun" | AD="Overall" | AE="Abia" | AF="Anambra" | AG="Bayelsa" | AH="Borno" | AI="Edo" | AJ="Ekiti" | AK="Enugu" | AL="FCT (Abuja)" | AM="Imo" | AN="Kogi" | AO="Lagos" | AP="Ondo" | AQ="Rivers"
[3] A="GBD 2021 - Calculation for baseline malaria mortality in 1-59 month olds"
[5] C="Annual post-neonatal (1-11 month) malaria mortality rate in Nigeria states (per 100,000 child-years, GBD 2021)"
    D  =SUMPRODUCT(E5:O5,E9:O9)/SUM(E9:O9)   <- as written in D5  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=472.4883113
    E:O,Q:AC,AE:AQ  =FILTER('GBD estimates'!$BJ$4:$BJ$1113,'GBD estimates'!$BF$4:$BF$1113=E$2,'GBD estimates'!$BC$4:$BC$1113="Malaria", 'GBD estimates'!$BH$4:$BH$1113="Rate (per 100,000)",'GBD estimates'!$BE$4:$BE$1113="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in E5; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=493.155733, F=389.6468049, G=497.9008946, H=461.2097046, I=451.2645723, J=415.9300755, K=349.8749093, L=691.9921362, M=708.6863443, N=586.3899302, O=499.3830881, Q=498.2136853, R=402.5190426, S=603.0081556, T=464.8704835, U=362.5843212, V=313.0218273, W=465.2457897, X=579.2800646, Y=624.0026114, Z=424.9640034, AA=616.2358567, AB=513.4505475, AC=544.7089961, AE=794.1741339, AF=546.7079743, AG=440.055552, AH=372.5996804, AI=522.469923, AJ=745.2145317, AK=483.4650161, AL=533.1341225, AM=591.7421296, AN=509.178842, AO=606.0763891, AP=547.5205081, AQ=714.3335003
    P,AD  =SUMPRODUCT(Q5:AC5,Q9:AC9)/SUM(Q9:AC9)   <- as written in P5  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=497.7310153, AD=566.655964
[6] C="Annual 12-59 month malaria mortality rate in Nigeria states (per 100,000 child-years, GBD 2021)"
    D  =SUMPRODUCT(E6:O6,E10:O10)/SUM(E10:O10)   <- as written in D6  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=277.3937878
    E:O,Q:AC,AE:AQ  =FILTER('GBD estimates'!$BJ$4:$BJ$1113,'GBD estimates'!$BF$4:$BF$1113=E$2,'GBD estimates'!$BC$4:$BC$1113="Malaria", 'GBD estimates'!$BH$4:$BH$1113="Rate (per 100,000)",'GBD estimates'!$BE$4:$BE$1113="1 to 4")   <- Google-only formula recovered from the export wrapper, as in E6; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=186.2198023, F=181.0870127, G=176.087023, H=442.8499834, I=363.2197104, J=393.2199323, K=363.2696241, L=232.1280206, M=246.9755666, N=192.4366284, O=204.2454973, Q=181.6569888, R=243.1281733, S=329.1851667, T=364.8511047, U=231.5743463, V=250.7835761, W=485.3866288, X=304.5196228, Y=536.9464129, Z=368.8861392, AA=225.1125163, AB=195.0374346, AC=168.283357, AE=258.5311802, AF=173.376071, AG=186.5986726, AH=191.7505623, AI=246.6898306, AJ=265.2579777, AK=144.5938069, AL=194.155741, AM=187.4997929, AN=208.2968366, AO=169.5125368, AP=276.4752574, AQ=247.4771983
    P,AD  =SUMPRODUCT(Q6:AC6,Q10:AC10)/SUM(Q10:AC10)   <- as written in P6  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=334.428845, AD=203.4391721
[7] C="Number of annual post-neonatal (1-11 month) malaria mortalities in Nigeria states, GBD 2021"
    E:O,Q:AC,AE:AQ  =FILTER('GBD estimates'!$BJ$4:$BJ$1113,'GBD estimates'!$BF$4:$BF$1113=E$2,'GBD estimates'!$BC$4:$BC$1113="Malaria", 'GBD estimates'!$BH$4:$BH$1113="Number",'GBD estimates'!$BE$4:$BE$1113="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in E7; the stored result is all the export keeps  fmt #,##0
        values: E=1412.6365, F=739.9298848, G=1789.39109, H=1316.323721, I=912.8296952, J=1280.356355, K=570.4463855, L=689.4913707, M=389.3330443, N=344.8136034, O=751.4804856, Q=434.1806065, R=1671.008088, S=637.4524275, T=602.9545809, U=1060.169114, V=525.3718152, W=1078.909057, X=2247.072333, Y=4286.431374, Z=1815.546123, AA=688.3322392, AB=1689.303147, AC=576.7310788, AE=1034.765956, AF=972.0763854, AG=88.32319868, AH=579.8918146, AI=518.5583476, AJ=317.8980518, AK=556.8733604, AL=967.3492147, AM=1728.499142, AN=391.0566835, AO=752.801614, AP=501.5638838, AQ=629.8630288
    P,AD  EMPTY (no value, no formula)
[8] C="Number of annual 12-59 month malaria mortalities in Nigeria states, GBD 2021"
    E:O,Q:AC,AE:AQ  =FILTER('GBD estimates'!$BJ$4:$BJ$1113,'GBD estimates'!$BF$4:$BF$1113=E$2,'GBD estimates'!$BC$4:$BC$1113="Malaria", 'GBD estimates'!$BH$4:$BH$1113="Number",'GBD estimates'!$BE$4:$BE$1113="1 to 4")   <- Google-only formula recovered from the export wrapper, as in E8; the stored result is all the export keeps  fmt #,##0
        values: E=2240.78434, F=1392.96935, G=2724.651294, H=4834.698373, I=2821.269385, J=4519.331832, K=2266.456359, L=955.1495589, M=593.567174, N=487.4498989, O=1284.215892, Q=659.8281649, R=4028.553498, S=1471.283886, T=1868.775192, U=2684.188043, V=1675.71816, W=4357.875512, X=4660.976768, Y=14315.69562, Z=6047.512591, AA=1076.034312, AB=2664.951716, AC=757.8423012, AE=1425.363378, AF=1301.783949, AG=161.7822154, AH=1271.258141, AI=983.833496, AJ=477.8707236, AK=731.2710677, AL=1415.028097, AM=2295.686754, AN=698.0758771, AO=906.2943282, AP=1080.919907, AQ=956.4963618
    P,AD  EMPTY (no value, no formula)
[9] C="Estimated population of post-neonatal (1-11 month) children" [note]
    E:O,Q:AC,AE:AQ  =E7/E5*100000   <- as written in E9  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=286448.3581, F=189897.5881, G=359387.0004, H=285406.77, I=202282.5968, J=307829.7124, K=163042.9534, L=99638.6136, M=54937.28607, N=58802.78389, O=150481.7651, Q=87147.4669, R=415137.6484, S=105712.074, T=129703.7782, U=292392.4318, V=167838.7158, W=231900.875, X=387907.7618, Y=686925.2301, Z=427223.508, AA=111699.4787, AB=329009.9028, AC=105878.7505, AE=130294.5931, AF=177805.4155, AG=20070.9202, AH=155634.0075, AI=99251.33003, AJ=42658.59538, AK=115183.7965, AL=181445.7514, AM=292103.4443, AN=76801.44013, AO=124209.0317, AP=91606.41042, AQ=88174.92509
    P,AD  =sum(Q9:AC9)   <- as written in P9  (pattern 2 of 2 in this row)  fmt #,##0
        values: P=3478477.622, AD=1595239.661
[10] C="Estimated population of 12-59 month-old children" [note]
    E:O,Q:AC,AE:AQ  =E8/E6*100000   <- as written in E10  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=1203300.783, F=769226.5333, G=1547332.249, H=1091723.734, I=776739.0657, J=1149314.025, K=623904.7277, L=411475.3387, M=240334.3708, N=253304.1152, O=628760.9318, Q=363227.5143, R=1656966.958, S=446947.2002, T=512202.1471, U=1159104.23, V=668192.9439, W=897815.3195, X=1530599.81, Y=2666131.159, Z=1639398.163, AA=477998.4382, AB=1366379.599, AC=450337.0474, AE=551331.3237, AF=750844.0706, AG=86700.62501, AH=662974.9221, AI=398813.9655, AJ=180153.1957, AK=505741.6243, AL=728810.8452, AM=1224367.621, AN=335135.1314, AO=534647.3749, AP=390964.4274, AQ=386498.7839
    P,AD  =sum(Q10:AC10)   <- as written in P10  (pattern 2 of 2 in this row)  fmt #,##0
        values: P=13835300.53, AD=6736983.911
[11] C="Estimated population of 1-59 month-old children"
    D  =sum(E11:O11)   <- as written in D11  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=10853571.3
    E:O,Q:AC,AE:AQ  =sum(E9:E10)   <- as written in E11  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=1489749.142, F=959124.1214, G=1906719.25, H=1377130.504, I=979021.6625, J=1457143.738, K=786947.6811, L=511113.9523, M=295271.6569, N=312106.8991, O=779242.6969, Q=450374.9812, R=2072104.607, S=552659.2742, T=641905.9253, U=1451496.662, V=836031.6597, W=1129716.194, X=1918507.572, Y=3353056.389, Z=2066621.671, AA=589697.9168, AB=1695389.501, AC=556215.7979, AE=681625.9168, AF=928649.4862, AG=106771.5452, AH=818608.9296, AI=498065.2956, AJ=222811.7911, AK=620925.4209, AL=910256.5966, AM=1516471.065, AN=411936.5716, AO=658856.4066, AP=482570.8378, AQ=474673.709
    P,AD  =sum(Q11:AC11)   <- as written in P11  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=17313778.15, AD=8332223.572
[12] C="Total number of deaths among children aged 1-59 months per year" [note]
    E:O,Q:AC,AE:AQ  =(E5*E9+E6*E10)/100000   <- as written in E12  fmt #,##0
        values: E=3653.42084, F=2132.899235, G=4514.042384, H=6151.022094, I=3734.09908, J=5799.688187, K=2836.902745, L=1644.64093, M=982.9002183, N=832.2635023, O=2035.696378, Q=1094.008771, R=5699.561586, S=2108.736314, T=2471.729773, U=3744.357157, V=2201.089975, W=5436.784569, X=6908.049101, Y=18602.12699, Z=7863.058714, AA=1764.366551, AB=4354.254863, AC=1334.57338, AE=2460.129334, AF=2273.860334, AG=250.1054141, AH=1851.149956, AI=1502.391844, AJ=795.7687754, AK=1288.144428, AL=2382.377312, AM=4024.185896, AN=1089.132561, AO=1659.095942, AP=1582.483791, AQ=1586.359391
    P,AD  EMPTY (no value, no formula)
[13] C="Annual 1-59 month malaria mortality rate in Nigeria states (GBD 2021)"
    D  =SUMPRODUCT(E13:O13,E11:O11)/SUM(E11:O11)   <- as written in D13  (pattern 1 of 3 in this row)  fmt 0.00%
        values: D=0.003161869456
    E:O,Q:AC,AE:AQ  =E12/(sum(E9:E10)/1000)/1000   <- as written in E13  (pattern 2 of 3 in this row)  fmt 0.00%
        values: E=0.00245237318, F=0.002223798972, G=0.002367439456, H=0.004466549886, I=0.003814112826, J=0.003980175763, K=0.003604944538, L=0.003217757845, M=0.003328799753, N=0.002666597582, O=0.002612403537, Q=0.002429106449, R=0.002750614794, S=0.003815617347, T=0.00385061062, U=0.002579652614, V=0.002632783041, W=0.004812522469, X=0.003600741119, Y=0.005547812156, Z=0.003804788667, AA=0.002991983694, AB=0.002568291746, AC=0.002399380573, AE=0.003609207446, AF=0.002448566836, AG=0.00234243509, AH=0.002261336138, AI=0.003016455587, AJ=0.003571484129, AK=0.002074555792, AL=0.002617259046, AM=0.002653651618, AN=0.002643932673, AO=0.002518144964, AP=0.003279277708, AQ=0.003341999695
    P,AD  =SUMPRODUCT(Q13:AC13,Q11:AC11)/SUM(Q11:AC11)   <- as written in P13  (pattern 3 of 3 in this row)  fmt 0.00%
        values: P=0.003672375676, AD=0.002729785726
[15] A="Additional calculations"
[17] C="Number of malaria deaths per year (GBD 2021)"
    D  =SUM(E17:O17)   <- as written in D17  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=63075.53074
    E:O,Q:AC,AE:AQ  =FILTER('GBD estimates'!$BJ$4:$BJ$1113,'GBD estimates'!$BF$4:$BF$1113=E$2,'GBD estimates'!$BC$4:$BC$1113="Malaria", 'GBD estimates'!$BH$4:$BH$1113="Number",'GBD estimates'!$BE$4:$BE$1113="All ages")   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=7697.572972, F=4403.622657, G=9889.762202, H=8241.349008, I=6060.643259, J=8078.866903, K=3907.981166, L=3496.137775, M=2671.728519, N=2132.492669, O=6495.373611, Q=3180.531529, R=10250.80395, S=3533.53738, T=3671.276569, U=6183.053054, V=3454.342019, W=7479.084952, X=11930.93573, Y=25832.69125, Z=11187.13111, AA=3714.148391, AB=11859.61383, AC=5147.318112, AE=5451.20059, AF=5697.760386, AG=571.7047195, AH=3790.634534, AI=3539.254855, AJ=2040.255162, AK=3812.956356, AL=5429.375255, AM=10910.61422, AN=3106.693896, AO=5058.218425, AP=3737.227801, AQ=3714.719919
    P,AD  =SUM(Q17:AC17)   <- as written in P17  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=107424.4679, AD=56860.61612
[18] C="Number of under-5 malaria deaths per year (GBD 2021)"
    D  =SUM(E18:O18)   <- as written in D18  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=35706.19642
    E:O,Q:AC,AE:AQ  =FILTER('GBD estimates'!$BJ$4:$BJ$1113,'GBD estimates'!$BF$4:$BF$1113=E$2,'GBD estimates'!$BC$4:$BC$1113="Malaria", 'GBD estimates'!$BH$4:$BH$1113="Number",'GBD estimates'!$BE$4:$BE$1113="Under 5")   <- Google-only formula recovered from the export wrapper, as in E18; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=3842.440097, F=2235.297195, G=4770.056621, H=6310.369098, I=3863.160124, J=5952.332882, K=2904.764329, L=1739.340733, M=1052.527923, N=882.6211636, O=2153.286251, Q=1176.893012, R=5937.394359, S=2186.206183, T=2553.685498, U=3875.4396, V=2273.335599, W=5568.85435, X=7208.870689, Y=19224.00525, Z=8099.527936, AA=1869.014515, AB=4663.359934, AC=1465.715, AE=2593.744741, AF=2422.921117, AG=263.5013517, AH=1946.768516, AI=1590.361559, AJ=848.8242534, AK=1391.57947, AL=2525.95462, AM=4274.906573, AN=1159.106488, AO=1797.846542, AP=1681.549146, AQ=1682.390707
    P,AD  =SUM(Q18:AC18)   <- as written in P18  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=66102.30193, AD=24179.45508
[19] C="Annual under 5 malaria mortality rate in Nigeria states (per 100,000 child-years, GBD 2021)"
    E:O,Q:AC,AE:AQ  =FILTER('GBD estimates'!$BJ$4:$BJ$1113,'GBD estimates'!$BF$4:$BF$1113=E$2,'GBD estimates'!$BC$4:$BC$1113="Malaria", 'GBD estimates'!$BH$4:$BH$1113="Rate (per 100,000)",'GBD estimates'!$BE$4:$BE$1113="Under 5")   <- Google-only formula recovered from the export wrapper, as in E19; the stored result is all the export keeps  fmt #,##0
        values: E=253.7526724, F=229.1483197, G=246.1656505, H=450.2168085, I=387.7121125, J=401.0866985, K=362.6090361, L=334.7661198, M=351.1111447, N=278.4642292, O=272.0057684, Q=257.1720502, R=281.6655849, S=389.2736394, T=391.0731362, U=262.353772, V=267.3063883, W=484.3759133, X=369.3442574, Y=563.3513959, Z=385.0839134, AA=312.0041153, AB=270.5663709, AC=259.3885194, AE=374.4658519, AF=256.7675162, AG=243.1106107, AH=234.0815687, AI=314.0954429, AJ=375.0455941, AK=220.6870725, AL=272.7681721, AM=277.3349803, AN=277.0939949, AO=268.7202753, AP=343.0091689, AQ=349.0819727
    P,AD  EMPTY (no value, no formula)
[20] C="Estimated population of children under 5"
    D  =SUM(E20:O20)   <- as written in D20  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=11038554.51
    E:O,Q:AC,AE:AQ  =E18/E19*100000   <- as written in E20  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=1514246.16, F=975480.5088, G=1937742.578, H=1401628.944, I=996399.1321, J=1484051.429, K=801073.3434, L=519568.9259, M=299770.5823, N=316960.3385, O=791632.5686, Q=457628.6619, R=2107958.756, S=561611.6689, T=652994.3536, U=1477180.82, V=850460.6319, W=1149696.795, X=1951802.565, Y=3412435.895, Z=2103315.058, AA=599035.2125, AB=1723554.897, AC=565065.4869, AE=692651.8741, AF=943624.4712, AG=108387.4336, AH=831662.4529, AI=506330.6695, AJ=226325.6166, AK=630566.8267, AL=926044.487, AM=1541423.505, AN=418308.0505, AO=669040.1534, AP=490234.4597, AQ=481947.1753
    P,AD  =SUM(Q20:AC20)   <- as written in P20  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=17612740.8, AD=8466547.175
[21] C="Number of malaria deaths per year for children aged 5-14 (GBD 2021)"
    E:O,Q:AC,AE:AQ  =FILTER('GBD estimates'!$BJ$4:$BJ$1113,'GBD estimates'!$BF$4:$BF$1113=E$2,'GBD estimates'!$BC$4:$BC$1113="Malaria", 'GBD estimates'!$BH$4:$BH$1113="Number",'GBD estimates'!$BE$4:$BE$1113="5 to 14")   <- Google-only formula recovered from the export wrapper, as in E21; the stored result is all the export keeps  fmt #,##0
        values: E=476.5410275, F=296.1557187, G=666.6321683, H=373.3981801, I=306.759771, J=378.1494046, K=178.5050146, L=244.7099229, M=168.2163051, N=103.2329228, O=321.1677859, Q=177.3977319, R=565.2626778, S=222.7004604, T=196.5669957, U=393.4817703, V=173.324241, W=342.1155647, X=761.5384059, Y=1456.226325, Z=512.8905417, AA=246.4984563, AB=753.5596893, AC=311.0383047, AE=349.3887269, AF=380.4394729, AG=34.84104077, AH=207.7898653, AI=210.1439764, AJ=134.1470166, AK=240.0874682, AL=384.2644887, AM=706.9338782, AN=191.6373376, AO=374.444336, AP=236.7388065, AQ=252.3756401
    P,AD  EMPTY (no value, no formula)
[22] C="Annual 5-14 year-old malaria mortality rate in Nigeria states (per 100,000 child-years, GBD 2021)"
    E:O,Q:AC,AE:AQ  =FILTER('GBD estimates'!$BJ$4:$BJ$1113,'GBD estimates'!$BF$4:$BF$1113=E$2,'GBD estimates'!$BC$4:$BC$1113="Malaria", 'GBD estimates'!$BH$4:$BH$1113="Rate (per 100,000)",'GBD estimates'!$BE$4:$BE$1113="5 to 14")   <- Google-only formula recovered from the export wrapper, as in E22; the stored result is all the export keeps  fmt #,##0
        values: E=17.65860292, F=18.39485461, G=17.43685125, H=16.92547063, I=20.34991457, J=16.81439884, K=13.74932562, L=26.42124899, M=27.54228982, N=16.87244562, O=23.19429192, Q=24.37250671, R=17.05444969, S=19.90072569, T=18.31387957, U=16.29494589, V=11.62486026, W=17.73560971, X=24.94052299, Y=26.65283195, Z=16.34690516, AA=21.70817027, AB=24.02763004, AC=28.13809581, AE=26.2943913, AF=20.125034, AG=17.46977837, AH=12.99821669, AI=24.0500899, AJ=33.0834498, AK=17.43156866, AL=22.20076546, AM=23.68359826, AN=24.08280237, AO=27.28223435, AP=26.00602843, AQ=25.85919695
    P,AD  EMPTY (no value, no formula)
[23] C="Estimated population of children aged 5-14"
    D  =SUM(E23:O23)   <- as written in D23  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=18926019.56
    E:O,Q:AC,AE:AQ  =E21/E22*100000   <- as written in E23  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=2698633.803, F=1609992.169, G=3823122.413, H=2206131.742, I=1507425.35, J=2248961.787, K=1298281.963, L=926186.052, M=610756.4266, N=611843.2688, O=1384684.59, Q=727860.0187, R=3314458.62, S=1119056.982, T=1073322.531, U=2414747.327, V=1490979.135, W=1928975.492, X=3053417.95, Y=5463683.288, Z=3137539.104, AA=1135510.056, AB=3136221.459, AC=1105399.267, AE=1328757.616, AF=1890379.28, AG=199436.0777, AH=1598602.872, AI=873776.2614, AJ=405480.7386, AK=1377314.187, AL=1730861.44, AM=2984909.094, AN=795743.513, AO=1372484.127, AP=910322.8013, AQ=975960.8567
    P,AD  =SUM(Q23:AC23)   <- as written in P23  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=29101171.23, AD=16444028.86
[24] C="Total population (GBD 2021)" [note]
    D  =SUM(E24:O24)   <- as written in D24  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=67057582
    E:O,Q:AC,AE:AQ  entered values: E=10269100, F=6082488, G=13536430, H=6782049, I=4915996, J=7097741, K=3956280, L=3421663, M=2524549, N=2512717, O=5958569, Q=3129073, R=11764436, S=3505242, T=3324419, U=8510437, V=4289174, W=5589194, X=10317624, Y=16881862, Z=9828294, AA=4367408, AB=13335223, AC=4594428, AE=5139676, AF=7367364, AG=803946, AH=4560696, AI=3819171, AJ=1735485, AK=5119760, AL=6895767, AM=11432290, AN=3032893, AO=5920185, AP=3758515, AQ=4134510  fmt #,##0
    P,AD  =SUM(Q24:AC24)   <- as written in P24  (pattern 2 of 2 in this row)  fmt #,##0
        values: P=99436814, AD=63720258
[25] C="Proportion of population under age 5"
    D:AQ  =D20/D24   <- as written in D25  fmt 0%
        values: D=0.164613071, E=0.1474565599, F=0.1603752459, G=0.1431501938, H=0.2066674752, I=0.2026850982, J=0.2090878534, K=0.2024814582, L=0.1518469019, M=0.1187422317, N=0.1261424739, O=0.1328561553, P=0.1771249509, Q=0.1462505547, R=0.1791806046, S=0.1602205123, T=0.1964236017, U=0.1735728518, V=0.1982807487, W=0.2056999265, X=0.189171709, Y=0.2021362273, Z=0.2140061193, AA=0.1371603506, AB=0.1292482995, AC=0.1229893007, AD=0.1328705727, AE=0.1347656689, AF=0.1280816953, AG=0.1348192958, AH=0.1823542838, AI=0.1325760668, AJ=0.1304105864, AK=0.1231633566, AL=0.134291731, AM=0.1348306861, AN=0.1379237746, AO=0.1130100079, AP=0.1304330194, AQ=0.1165669391
[26] C="Proportion of population age 5-14"
    D:AQ  =D23/D24   <- as written in D26  fmt 0%
        values: D=0.2822353416, E=0.2627916568, F=0.2646930284, G=0.2824321046, H=0.325289856, I=0.3066368138, J=0.316855995, K=0.3281572496, L=0.2706830135, M=0.2419269448, N=0.2434986784, O=0.232385425, P=0.2926599321, Q=0.2326120288, R=0.2817354457, S=0.3192524175, T=0.3228601842, U=0.2837395221, V=0.347614514, W=0.345125879, X=0.2959419679, Y=0.3236422196, Z=0.3192353733, AA=0.2599963309, AB=0.235183278, AC=0.2405956229, AD=0.2580659492, AE=0.2585294512, AF=0.2565882832, AG=0.2480714846, AH=0.3505173052, AI=0.2287868916, AJ=0.2336411658, AK=0.2690192875, AL=0.2510034692, AM=0.2610945921, AN=0.2623711133, AO=0.2318312903, AP=0.2422027852, AQ=0.2360523633
[27] C="Malaria incidence among people under age 5 (rate per 100,000, GBD 2021)"
    D  =SUMPRODUCT(E27:O27,E20:O20)/SUM(E20:O20)   <- as written in D27  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=80815.34238
    E:O,Q:AC,AE:AQ  =FILTER('GBD estimates'!$BU$4:$BU$77,'GBD estimates'!$BQ$4:$BQ$77=E$2, 'GBD estimates'!$BN$4:$BN$77="Malaria",'GBD estimates'!$BP$4:$BP$77="Under 5")   <- Google-only formula recovered from the export wrapper, as in E27; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=69305.51, F=72018.194, G=77809.67, H=92549.9, I=98746.64, J=69826.126, K=72281.03, L=89416.7, M=94265.46, N=86661.977, O=93840.62, Q=91406.107, R=90486.72, S=67908.436, T=85850.257, U=76697.18, V=64158.684, W=87668.234, X=98888.13, Y=94880.84, Z=78589.98, AA=66895.634, AB=83240.736, AC=101932.72, AE=88566.28, AF=52168.65, AG=71829.134, AH=66346.67, AI=71998.08, AJ=101968.18, AK=63853.294, AL=77203.83, AM=79632.4, AN=90253.5, AO=45418.07, AP=92528.385, AQ=66079.25
    P,AD  =SUMPRODUCT(Q27:AC27,Q20:AC20)/SUM(Q20:AC20)   <- as written in P27  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=86224.40045, AD=72393.41506
[28] C="Malaria incidence among people age 5 to 14 (rate per 100,000, GBD 2021)"
    D  =SUMPRODUCT(E28:O28,E23:O23)/SUM(E23:O23)   <- as written in D28  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=34001.6283
    E:O,Q:AC,AE:AQ  =FILTER('GBD estimates'!$BU$4:$BU$77,'GBD estimates'!$BQ$4:$BQ$77=E$2, 'GBD estimates'!$BN$4:$BN$77="Malaria",'GBD estimates'!$BP$4:$BP$77="5 to 14")   <- Google-only formula recovered from the export wrapper, as in E28; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=29561.225, F=30377.278, G=33155.254, H=39110.878, I=40692.243, J=30076.665, K=30568.558, L=37385.055, M=38425.42, N=35910.887, O=38318.27, Q=37886.384, R=37631.333, S=29532.757, T=36306.152, U=32632.12, V=28004.04, W=37760.34, X=40574.977, Y=40314.21, Z=34047.428, AA=28376.922, AB=34523.973, AC=41577.712, AE=36712.77, AF=22726.376, AG=30618.73, AH=29057.47, AI=30104.026, AJ=41727.167, AK=27623.388, AL=32687.145, AM=33367.813, AN=36989.745, AO=20617.607, AP=37997.198, AQ=27694.473
    P,AD  =SUMPRODUCT(Q28:AC28,Q23:AC23)/SUM(Q23:AC23)   <- as written in P28  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=36257.9811, AD=30472.97254
```
