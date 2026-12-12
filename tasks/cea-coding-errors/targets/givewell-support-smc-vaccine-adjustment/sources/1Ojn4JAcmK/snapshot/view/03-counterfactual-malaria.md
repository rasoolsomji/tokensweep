# Counterfactual malaria

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Malaria Consortium" | S="Malaria Consortium"
[2] I="Burkina Faso" | J="Chad" | K="Côte d'Ivoire" | L:O="DRC" | P="Mozambique" | Q:Y="Nigeria" | Z="South Sudan" | AA="Togo" | AB="Uganda"
[3] A="Supplemental calculations for counterfactual malaria mortality and incidence rates" | H="Overall" | L="Haut-Katanga" | M="Haut-Lomami" | N="Lualaba" | O="Tanganyika" | P="Nampula" | Q="Bauchi" | R="Borno" | S="FCT (Abuja)" | T="Kebbi" | U="Kogi" | V="Nasarawa" | W="Oyo" | X="Plateau" | Y="Sokoto" | Z="Northern Bahr El Ghazal" | AB="Karamoja"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AB  ='Main CEA'!F193   <- as written in F4
        values: F=xcash, H=-, I=18.58283217, J=13.0441385, K=7.920555242, L=8.210814627, M=9.613321522, N=11.31594619, O=12.65687767, P=8.224345383, Q=42.13082475, R=40.41083897, S=12.65488137, T=38.14047605, U=22.38498696, V=19.20755083, W=15.86267302, X=19.0144513, Y=40.93606162, Z=6.648375632, AA=8.013238575, AB=7.568481094
[5] A="Malaria mortality among the SMC-eligible population"
[7] C="Malaria mortalities per year among people under age 5"
[8] E="Malaria mortalities per year among people under age 5"
    F:AB  =Inputs!F22   <- as written in F8
        values: F=#, G=input, H=-, I=20807.14656, J=353, K=2780, L=2766, M=2408, N=1753, O=2509, P=3726, Q=6310.369098, R=1946.768516, S=2525.95462, T=3863.160124, U=1159.106488, V=2235.297195, W=2153.286251, X=4770.056621, Y=5952.332882, Z=5489.937084, AA=2278.182123, AB=4894
[9] E="Early neonatal malaria mortalities per year (babies under 7 days old)"
    F:AB  =Inputs!F23   <- as written in F9
        values: F=#, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0
[10] E="Late neonatal malaria mortalities per year (babies between 7 and 27 days old)"
    F:AB  =Inputs!F24   <- as written in F10
        values: F=#, G=input, H=-, I=948.4930113, J=15, K=135, L=165, M=143, N=104, O=150, P=164, Q=159.3470041, R=95.61855998, S=143.5773073, T=129.0610436, U=69.97392707, V=102.3979599, W=117.5898727, X=256.0142374, Y=152.644696, Z=404.4213834, AA=96.25746212, AB=294
[11] E="Post-neonatal malaria mortalities per year (babies between 28 and 364 days old)"
    F:AB  =Inputs!F25   <- as written in F11
        values: F=#, G=input, H=-, I=6831.516516, J=104, K=1048, L=1131, M=985, N=717, O=1026, P=1741, Q=1316.323721, R=579.8918146, S=967.3492147, T=912.8296952, U=391.0566835, V=739.9298848, W=751.4804856, X=1789.39109, Y=1280.356355, Z=2652.199751, AA=691.2779171, AB=2146
[13] C="Estimated malaria mortalities per year among the SMC-eligible population"
[14] E="Number of post-neonatal months of life in which children are under 1 year old"
    F:AB  =Inputs!F26   <- as written in F14
        values: F=#, G=input, H=11, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[15] E="Number of post-neonatal months of life in which children are under 3 months old"
    F:AB  =Inputs!F27   <- as written in F15
        values: F=#, G=input, H=2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[16] E="Proportion of post-neonatal malaria mortalities that are among 1-2-month-olds" [note] | F="%" | G="calc" | I:AB="-"
    H  =H15/H14   <- as written in H16  fmt 0%
        values: H=0.1818181818
[17] E="Estimated malaria mortalities per year among 1-2-month-olds" [note] | F="#" | G="calc" | H="-"
    I:AB  =I11*$H16   <- as written in I17  fmt #,##0
        values: I=1242.093912, J=18.90909091, K=190.5454545, L=205.6363636, M=179.0909091, N=130.3636364, O=186.5454545, P=316.5454545, Q=239.3315856, R=105.4348754, S=175.8816754, T=165.9690355, U=71.10121518, V=134.5327063, W=136.6328156, X=325.3438345, Y=232.7920645, Z=482.2181365, AA=125.686894, AB=390.1818182
[18] E="Total malaria mortalities per year among 3-59-month-olds" | F="#" | G="calc" | H="-"
    I:AB  =I8-SUM(I9:I10,I17)   <- as written in I18  fmt #,##0
        values: I=18616.55964, J=319.0909091, K=2454.454545, L=2395.363636, M=2085.909091, N=1518.636364, O=2172.454545, P=3245.454545, Q=5911.690508, R=1745.715081, S=2206.495637, T=3568.130045, U=1018.031346, V=1998.366529, W=1899.063563, X=4188.698549, Y=5566.896121, Z=4603.297564, AA=2056.237767, AB=4209.818182
[19] E="Proportion of malaria mortalities among people under age 5 that occur among 3-59-month-olds" | F="%" | G="calc" | H="-"
    I:AB  =I18/I8   <- as written in I19  fmt 0%
        values: I=0.8947194938, J=0.9039402524, K=0.8828973185, L=0.8660027608, M=0.8662413168, N=0.8663071099, O=0.8658647052, P=0.8710291319, Q=0.9368216687, R=0.896724529, S=0.8735294054, T=0.9236298601, U=0.8782897484, V=0.8940048479, W=0.8819373466, X=0.8781234442, Y=0.9352461013, Z=0.8384973259, AA=0.9025783084, AB=0.8601998737
[21] C="Annual malaria mortality rate among the SMC-eligible population"
[22] E="Annual malaria mortality rate among people under age 5"
    F:AB  =Inputs!F30   <- as written in F22
        values: F=per 100k, G=input, H=-, I=506.6924117, J=250.809558, K=267, L=223, M=262, N=329, O=392, P=362, Q=450.2168085, R=234.0815687, S=272.7681721, T=387.7121125, U=277.0939949, V=229.1483197, W=272.0057684, X=246.1656505, Y=401.0866985, Z=351.3933147, AA=194.2996635, AB=318
[23] E="Implied population of people under age 5" | F="#" | G="calc" | H="-"
    I:AB  =I8/I22*100000   <- as written in I23  fmt #,##0
        values: I=4106465.003, J=140744.2375, K=1041198.502, L=1240358.744, M=919083.9695, N=532826.7477, O=640051.0204, P=1029281.768, Q=1401628.944, R=831662.4529, S=926044.487, T=996399.1321, U=418308.0505, V=975480.5088, W=791632.5686, X=1937742.578, Y=1484051.429, Z=1562333.959, AA=1172509.557, AB=1538993.711
[24] E="Total number of months of life in which children are under 5 years old"
    F:AB  =Inputs!F31   <- as written in F24
        values: F=#, G=input, H=60, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[25] E="Number of months of life in which children are under 3 months old"
    F:AB  =Inputs!F32   <- as written in F25
        values: F=#, G=input, H=3, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[26] E="Proportion of people under age 5 who are 3-59-month-olds" [note] | F="%" | G="calc" | I:AB="-"
    H  =(H24-H25)/H24   <- as written in H26  fmt 0%
        values: H=0.95
[27] E="Estimated population of 3-59-month olds" [note] | F="#" | G="calc" | H="-"
    I:AB  =I23*$H26   <- as written in I27  fmt #,##0
        values: I=3901141.753, J=133707.0256, K=989138.5768, L=1178340.807, M=873129.771, N=506185.4103, O=608048.4694, P=977817.6796, Q=1331547.497, R=790079.3302, S=879742.2626, T=946579.1755, U=397392.6479, V=926706.4834, W=752050.9401, X=1840855.449, Y=1409848.858, Z=1484217.261, AA=1113884.079, AB=1462044.025
[28] E="Unadjusted annual malaria mortality rate among 3-59-month-olds" | F="%" | G="calc" | H="-"
    I:AB  =I18/I27   <- as written in I28  fmt 0.00%
        values: I=0.004772079769, J=0.002386493212, K=0.002481406148, L=0.002032827533, M=0.002389002369, N=0.003000158307, O=0.003572831205, P=0.003319079429, Q=0.004439714335, R=0.002209544047, S=0.002508115991, T=0.003769499834, U=0.002561777001, V=0.002156417986, W=0.002525179428, X=0.002275408725, Y=0.003948576537, Z=0.003101498471, AA=0.001846006964, AB=0.002879405893
[29] E="Adjustment for malaria averted by ITN distributions not accounted for in GBD 2019"
    F:AB  =Inputs!F33   <- as written in F29
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=-0.05, R=-0.05, S=-0.3512063, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=0, AA=0, AB=0
[30] E="Annual malaria mortality rate among 3-59-month-olds" | F="%" | G="calc" | H="-"
    I:AB  =I28*(1+I29)   <- as written in I30  fmt 0.00%
        values: I=0.004772079769, J=0.002386493212, K=0.002481406148, L=0.002032827533, M=0.002389002369, N=0.003000158307, O=0.003572831205, P=0.003319079429, Q=0.004217728618, R=0.002099066844, S=0.001627249854, T=0.003581024842, U=0.002433688151, V=0.002048597087, W=0.002398920457, X=0.002161638289, Y=0.003751147711, Z=0.003101498471, AA=0.001846006964, AB=0.002879405893
[32] C="Proportion of malaria mortalities that are among the SMC-eligible population"
[33] E="Total malaria mortalities per year"
    F:AB  =Inputs!F36   <- as written in F33
        values: F=#, G=input, H=-, I=35962.56024, J=562, K=5829, L=3607, M=3140, N=2286, O=3272, P=9444, Q=8241.349008, R=3790.634534, S=5429.375255, T=6060.643259, U=3106.693896, V=4403.622657, W=6495.373611, X=9889.762202, Y=8078.866903, Z=7457.541571, AA=5776.359003, AB=6556
[34] E="Malaria mortalities per year among people age 5 and older" | F="#" | G="calc" | H="-"
    I:AB  =I33-I8   <- as written in I34  fmt #,##0
        values: I=15155.41368, J=209, K=3049, L=841, M=732, N=533, O=763, P=5718, Q=1930.97991, R=1843.866018, S=2903.420635, T=2197.483135, U=1947.587408, V=2168.325462, W=4342.08736, X=5119.705581, Y=2126.534021, Z=1967.604487, AA=3498.17688, AB=1662
[35] E="Malaria mortalities among people age 5 and older per malaria mortality among 3-59-month-olds" | F="#" | G="calc" | H="-"
    I:AB  =I34/I18   <- as written in I35  fmt #,##0.0
        values: I=0.814082407, J=0.654985755, K=1.242231194, L=0.3510949182, M=0.3509261277, N=0.3509727626, O=0.3512156338, P=1.761848739, Q=0.3266375172, R=1.056223916, S=1.315851519, T=0.6158640821, U=1.913091789, V=1.085048929, W=2.286436034, X=1.22226642, Y=0.3819963539, Z=0.427433695, AA=1.701251157, AB=0.3947913967
[37] A="Malaria incidence among the SMC-eligible population"
[39] C="Malaria incidence among people under age 15"
[40] E="Malaria incidence among people under 5"
    F:AB  =Inputs!F39   <- as written in F40
        values: F=per 100k, G=input, H=-, I=98651.77857, J=47873, K=73060, L=74888, M=89701, N=94723, O=92052, P=84383, Q=92549.9, R=66346.67, S=77203.83, T=98746.64, U=90253.5, V=72018.194, W=93840.62, X=77809.67, Y=69826.126, Z=70024.86165, AA=63337.56905, AB=77129
[41] E="Malaria incidence among people age 5 to 14"
    F:AB  =Inputs!F40   <- as written in F41
        values: F=per 100k, G=input, H=-, I=40895.62741, J=21805, K=30606, L=30715, M=36791, N=38850, O=37755, P=35468, Q=39110.878, R=29057.47, S=32687.145, T=40692.243, U=36989.745, V=30377.278, W=38318.27, X=33155.254, Y=30076.665, Z=29369.73005, AA=26979.99336, AB=32826
[42] E="Adjustment for malaria averted by ITN distributions not accounted for in GBD 2019"
    F:AB  =Inputs!F33   <- as written in F42
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=-0.05, R=-0.05, S=-0.3512063, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=0, AA=0, AB=0
[43] E="Adjusted malaria incidence among people under 5" | F="%" | G="calc" | H="-"
    I:AB  =(I40/100000)*(1+I42)   <- as written in I43  fmt 0%
        values: I=0.9865177857, J=0.47873, K=0.7306, L=0.74888, M=0.89701, N=0.94723, O=0.92052, P=0.84383, Q=0.87922405, R=0.630293365, S=0.5008935852, T=0.93809308, U=0.85740825, V=0.684172843, W=0.89148589, X=0.739191865, Y=0.663348197, Z=0.7002486165, AA=0.6333756905, AB=0.77129
[44] E="Adjusted malaria incidence among people age 5 to 14" | F="%" | G="calc" | H="-"
    I:AB  =(I41/100000)*(1+I42)   <- as written in I44  fmt 0%
        values: I=0.4089562741, J=0.21805, K=0.30606, L=0.30715, M=0.36791, N=0.3885, O=0.37755, P=0.35468, Q=0.371553341, R=0.276045965, S=0.2120721375, T=0.3865763085, U=0.3514025775, V=0.288584141, W=0.364023565, X=0.314974913, Y=0.2857283175, Z=0.2936973005, AA=0.2697999336, AB=0.32826
```
