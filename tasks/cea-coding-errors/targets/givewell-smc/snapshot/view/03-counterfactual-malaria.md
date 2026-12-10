# Counterfactual malaria

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Malaria Consortium" | S="Malaria Consortium"
[2] I="Burkina Faso" | J="Chad" | K="Côte d'Ivoire" | L:O="DRC" | P="Mozambique" | Q:Y="Nigeria" | Z="South Sudan" | AA="Togo" | AB="Uganda"
[3] A="Supplemental calculations for counterfactual malaria mortality and incidence rates" | H="All locations" | L="Haut-Katanga" | M="Haut-Lomami" | N="Lualaba" | O="Tanganyika" | P="Nampula" | Q="Bauchi" | R="Borno" | S="FCT (Abuja)" | T="Kebbi" | U="Kogi" | V="Nasarawa" | W="Oyo" | X="Plateau" | Y="Sokoto" | Z="Northern Bahr El Ghazal" | AB="Karamoja"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AB  ='Main CEA'!F193   <- as written in F4
        values: F=xcash, H=-, I=13.31086766, J=16.35764776, K=8.518485599, L=10.28276323, M=11.28600674, N=12.26736198, O=12.89188529, P=8.470949855, Q=49.5320273, R=55.53456784, S=14.61278558, T=61.52736635, U=27.73213049, V=26.60101901, W=16.51671098, X=25.17766224, Y=55.98446773, Z=5.230381871, AA=8.013238575, AB=6.664536426
[5] A="Malaria mortality among the SMC-eligible population"
[7] C="Malaria mortalities per year among people under age 5"
[8] E="Malaria mortalities per year among people under age 5"
    F:AB  =Inputs!F22   <- as written in F8
        values: F=#, G=input, H=-, I=6910, J=1502, K=2780, L=2766, M=2408, N=1753, O=2509, P=3726, Q=6310.369098, R=1946.768516, S=2525.95462, T=3863.160124, U=1159.106488, V=2235.297195, W=2153.286251, X=4770.056621, Y=5952.332882, Z=99, AA=2278.182123, AB=4689
[9] E="Early neonatal malaria mortalities per year (babies under 7 days old)"
    F:AB  =Inputs!F23   <- as written in F9
        values: F=#, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0
[10] E="Late neonatal malaria mortalities per year (babies between 7 and 27 days old)"
    F:AB  =Inputs!F24   <- as written in F10
        values: F=#, G=input, H=-, I=315, J=63, K=135, L=165, M=143, N=104, O=150, P=164, Q=159.3470041, R=95.61855998, S=143.5773073, T=129.0610436, U=69.97392707, V=102.3979599, W=117.5898727, X=256.0142374, Y=152.644696, Z=7, AA=96.25746212, AB=281
[11] E="Post-neonatal malaria mortalities per year (babies between 28 and 364 days old)"
    F:AB  =Inputs!F25   <- as written in F11
        values: F=#, G=input, H=-, I=2269, J=442, K=1048, L=1131, M=985, N=717, O=1026, P=1741, Q=1316.323721, R=579.8918146, S=967.3492147, T=912.8296952, U=391.0566835, V=739.9298848, W=751.4804856, X=1789.39109, Y=1280.356355, Z=48, AA=691.2779171, AB=2056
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
        values: I=412.5454545, J=80.36363636, K=190.5454545, L=205.6363636, M=179.0909091, N=130.3636364, O=186.5454545, P=316.5454545, Q=239.3315856, R=105.4348754, S=175.8816754, T=165.9690355, U=71.10121518, V=134.5327063, W=136.6328156, X=325.3438345, Y=232.7920645, Z=8.727272727, AA=125.686894, AB=373.8181818
[18] E="Total malaria mortalities per year among 3-59-month-olds" | F="#" | G="calc" | H="-"
    I:AB  =I8-SUM(I9:I10,I17)   <- as written in I18  fmt #,##0
        values: I=6182.454545, J=1358.636364, K=2454.454545, L=2395.363636, M=2085.909091, N=1518.636364, O=2172.454545, P=3245.454545, Q=5911.690508, R=1745.715081, S=2206.495637, T=3568.130045, U=1018.031346, V=1998.366529, W=1899.063563, X=4188.698549, Y=5566.896121, Z=83.27272727, AA=2056.237767, AB=4034.181818
[19] E="Proportion of malaria mortalities among people under age 5 that occur among 3-59-month-olds" | F="%" | G="calc" | H="-"
    I:AB  =I18/I8   <- as written in I19  fmt 0%
        values: I=0.8947112222, J=0.9045515071, K=0.8828973185, L=0.8660027608, M=0.8662413168, N=0.8663071099, O=0.8658647052, P=0.8710291319, Q=0.9368216687, R=0.896724529, S=0.8735294054, T=0.9236298601, U=0.8782897484, V=0.8940048479, W=0.8819373466, X=0.8781234442, Y=0.9352461013, Z=0.8411386593, AA=0.9025783084, AB=0.8603501425
[21] C="Annual malaria mortality rate among the SMC-eligible population"
[22] E="Annual malaria mortality rate among people under age 5"
    F:AB  =Inputs!F30   <- as written in F22
        values: F=per 100k, G=input, H=-, I=335, J=308, K=295, L=379, M=407, N=449, O=485, P=351, Q=554, R=357, S=333, T=716, U=373, V=361, W=289, X=366, Y=588, Z=280, AA=194.2996635, AB=248
[23] E="Implied population of people under age 5" | F="#" | G="calc" | H="-"
    I:AB  =I8/I22*100000   <- as written in I23  fmt #,##0
        values: I=2062686.567, J=487662.3377, K=942372.8814, L=729815.3034, M=591646.1916, N=390423.1626, O=517319.5876, P=1061538.462, Q=1139055.794, R=545313.3098, S=758544.9309, T=539547.5034, U=310752.4097, V=619195.8989, W=745081.7478, X=1303294.159, Y=1012301.511, Z=35357.14286, AA=1172509.557, AB=1890725.806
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
        values: I=1959552.239, J=463279.2208, K=895254.2373, L=693324.5383, M=562063.8821, N=370902.0045, O=491453.6082, P=1008461.538, Q=1082103.004, R=518047.6443, S=720617.6844, T=512570.1282, U=295214.7892, V=588236.1039, W=707827.6604, X=1238129.451, Y=961686.435, Z=33589.28571, AA=1113884.079, AB=1796189.516
[28] E="Unadjusted annual malaria mortality rate among 3-59-month-olds" | F="%" | G="calc" | H="-"
    I:AB  =I18/I27   <- as written in I28  fmt 0.00%
        values: I=0.00315503431, J=0.002932651202, K=0.002741628515, L=0.003454895225, M=0.003711160168, N=0.004094440972, O=0.004420467179, P=0.003218223424, Q=0.00546314952, R=0.003369796388, S=0.003061950442, T=0.006961252419, U=0.003448442907, V=0.003397218422, W=0.002682946244, X=0.003383086111, Y=0.005788681132, Z=0.002479145522, AA=0.001846006964, AB=0.002245966688
[29] E="Adjustment for malaria averted by ITN distributions not accounted for in GBD 2019"
    F:AB  =Inputs!F33   <- as written in F29
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=-0.05, R=-0.05, S=-0.3512063, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=0, AA=0, AB=0
[30] E="Annual malaria mortality rate among 3-59-month-olds" | F="%" | G="calc" | H="-"
    I:AB  =I28*(1+I29)   <- as written in I30  fmt 0.00%
        values: I=0.00315503431, J=0.002932651202, K=0.002741628515, L=0.003454895225, M=0.003711160168, N=0.004094440972, O=0.004420467179, P=0.003218223424, Q=0.005189992044, R=0.003201306569, S=0.001986574157, T=0.006613189798, U=0.003276020762, V=0.003227357501, W=0.002548798932, X=0.003213931806, Y=0.005499247076, Z=0.002479145522, AA=0.001846006964, AB=0.002245966688
[32] C="Proportion of malaria mortalities that are among the SMC-eligible population"
[33] E="Total malaria mortalities per year"
    F:AB  =Inputs!F36   <- as written in F33
        values: F=#, G=input, H=-, I=11943, J=2389, K=5829, L=3607, M=3140, N=2286, O=3272, P=9444, Q=8241.349008, R=3790.634534, S=5429.375255, T=6060.643259, U=3106.693896, V=4403.622657, W=6495.373611, X=9889.762202, Y=8078.866903, Z=135, AA=5776.359003, AB=6280
[34] E="Malaria mortalities per year among people age 5 and older" | F="#" | G="calc" | H="-"
    I:AB  =I33-I8   <- as written in I34  fmt #,##0
        values: I=5033, J=887, K=3049, L=841, M=732, N=533, O=763, P=5718, Q=1930.97991, R=1843.866018, S=2903.420635, T=2197.483135, U=1947.587408, V=2168.325462, W=4342.08736, X=5119.705581, Y=2126.534021, Z=36, AA=3498.17688, AB=1591
[35] E="Malaria mortalities among people age 5 and older per malaria mortality among 3-59-month-olds" | F="#" | G="calc" | H="-"
    I:AB  =I34/I18   <- as written in I35  fmt #,##0.0
        values: I=0.8140779626, J=0.6528604885, K=1.242231194, L=0.3510949182, M=0.3509261277, N=0.3509727626, O=0.3512156338, P=1.761848739, Q=0.3266375172, R=1.056223916, S=1.315851519, T=0.6158640821, U=1.913091789, V=1.085048929, W=2.286436034, X=1.22226642, Y=0.3819963539, Z=0.4323144105, AA=1.701251157, AB=0.394379845
[37] A="Malaria incidence among the SMC-eligible population"
[39] C="Malaria incidence among people under age 15"
[40] E="Malaria incidence among people under 5"
    F:AB  =Inputs!F39   <- as written in F40
        values: F=per 100k, G=input, H=-, I=72800, J=45928, K=78599, L=76062, M=91107, N=96207, O=93495, P=82270, Q=92549.9, R=66346.67, S=77203.83, T=98746.64, U=90253.5, V=72018.194, W=93840.62, X=77809.67, Y=69826.126, Z=46489, AA=63337.56905, AB=90318
[41] E="Malaria incidence among people age 5 to 14"
    F:AB  =Inputs!F40   <- as written in F41
        values: F=per 100k, G=input, H=-, I=30179, J=20919, K=32926, L=31197, M=37367, N=39459, O=38347, P=34580, Q=39110.878, R=29057.47, S=32687.145, T=40692.243, U=36989.745, V=30377.278, W=38318.27, X=33155.254, Y=30076.665, Z=19498, AA=26979.99336, AB=38439
[42] E="Adjustment for malaria averted by ITN distributions not accounted for in GBD 2019"
    F:AB  =Inputs!F33   <- as written in F42
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=-0.05, R=-0.05, S=-0.3512063, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=0, AA=0, AB=0
[43] E="Adjusted malaria incidence among people under 5" | F="%" | G="calc" | H="-"
    I:AB  =(I40/100000)*(1+I42)   <- as written in I43  fmt 0%
        values: I=0.728, J=0.45928, K=0.78599, L=0.76062, M=0.91107, N=0.96207, O=0.93495, P=0.8227, Q=0.87922405, R=0.630293365, S=0.5008935852, T=0.93809308, U=0.85740825, V=0.684172843, W=0.89148589, X=0.739191865, Y=0.663348197, Z=0.46489, AA=0.6333756905, AB=0.90318
[44] E="Adjusted malaria incidence among people age 5 to 14" | F="%" | G="calc" | H="-"
    I:AB  =(I41/100000)*(1+I42)   <- as written in I44  fmt 0%
        values: I=0.30179, J=0.20919, K=0.32926, L=0.31197, M=0.37367, N=0.39459, O=0.38347, P=0.3458, Q=0.371553341, R=0.276045965, S=0.2120721375, T=0.3865763085, U=0.3514025775, V=0.288584141, W=0.364023565, X=0.314974913, Y=0.2857283175, Z=0.19498, AA=0.2697999336, AB=0.38439
```
