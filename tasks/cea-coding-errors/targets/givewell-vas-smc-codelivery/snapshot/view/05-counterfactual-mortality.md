# Counterfactual mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Helen Keller International" | Q="Malaria Consortium" | AG="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Kenya" | O="Madagascar" | P="Mali" | Q="Niger" | R:AF="Nigeria" | AG="Angola" | AH="Chad" | AI="Togo" | AJ="Uganda"
[3] A="Supplemental calculations for counterfactual mortality rates" | H="All locations" | R="Borno" | S="Bauchi" | T="Kaduna" | U="Kano" | V="Kebbi" | W="Jigawa" | X="Niger" | Y="FCT (Abuja)" | Z="Plateau" | AA="Kogi" | AB="Oyo" | AC="Sokoto" | AD="Osun" | AE="Rivers" | AF="Taraba"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AJ  ='Main CEA'!F147   <- as written in F4
        values: F=xcash, H=-, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=54.32367013, T=14.29778312, U=45.78740799, V=50.7373673, W=58.31615359, X=10.09075407, Y=4.750277822, Z=6.141128308, AA=3.410820803, AB=2.800386128, AC=87.72428732, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[7] C="Mortalities per year among people under age 5"
[8] E="Total mortalities per year among people under age 5" | F="#" | G="input"
    H:AJ  =Inputs!H38   <- as written in H8
        values: H=-, I=98779.14033, J=64035.00739, K=64816.60409, L=168468.4512, M=45406.17471, N=53344.7099, O=48156.10418, P=109642.6225, Q=120216.7235, R=16309.24135, S=50343.16943, T=32146.25426, U=117659.4451, V=31281.76706, W=43278.62978, X=45040.57729, Y=9123.288757, Z=19288.09672, AA=3662.544731, AB=6581.703937, AC=53849.62524, AD=4522.234854, AE=6707.239581, AF=34193.94716, AG=58764.73414, AH=85575.12265, AI=15010.42875, AJ=91702.41553
[9] E="Total early neonatal mortalities per year (babies under 7 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H39   <- as written in H9
        values: H=-, I=19940.74855, J=17016.72353, K=25085.60233, L=53762.70372, M=11002.66188, N=20427.11313, O=15934.39256, P=31228.72021, Q=22912.70936, R=5488.482556, S=12038.667, T=9841.647633, U=29275.20818, V=7654.052533, W=9591.616886, X=14136.3269, Y=3539.238243, Z=7512.391839, AA=1489.287, AB=3055.101568, AC=12292.76889, AD=2060.925307, AE=2301.501831, AF=9372.784678, AG=20694.58644, AH=19471.00076, AI=5107.64038, AJ=33674.56533
[10] E="Total late neonatal mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H40   <- as written in H10
        values: H=-, I=6949.467251, J=4718.894707, K=5328.858472, L=10893.45506, M=3633.856099, N=5221.114399, O=3885.4177, P=6808.063876, Q=7653.323267, R=1129.730918, S=3514.290869, T=2278.435811, U=8465.862936, V=2157.476934, W=2975.123481, X=3299.395693, Y=686.3639011, Z=1424.805477, AA=256.7525313, AB=468.733994, AC=3782.587311, AD=328.0110029, AE=460.3396178, AF=2484.410708, AG=3275.622234, AH=5935.057826, AI=819.2103542, AJ=7103.605519
[11] E="Total post-neonatal mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H41   <- as written in H11
        values: H=-, I=30592.14891, J=19245.01042, K=12225.34139, L=50492.30638, M=11984.04726, N=15329.81801, O=15450.8777, P=28412.93493, Q=30362.1489, R=4289.541087, S=13484.15271, T=8850.340604, U=32247.01143, V=8318.996559, W=11272.14572, X=12501.05371, Y=2514.043587, Z=5201.646916, AA=901.7446937, AB=1491.65786, AC=14193.58061, AD=1063.922078, AE=1846.545736, AF=9773.849826, AG=17133.41458, AH=27388.4432, AI=3686.52231, AJ=25133.87915
[13] C="Estimated mortalities per year among the VAS-eligible population"
[14] E="Number of post-neonatal months of life in which children are under 1 year old" | F="#" | G="input"
    H:AJ  =Inputs!H44   <- as written in H14  fmt #,##0
        values: H=11, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[15] E="Number of post-neonatal months of life in which children are under 6 months old" | F="#" | G="input"
    H:AJ  =Inputs!H45   <- as written in H15  fmt #,##0
        values: H=5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[16] E="Proportion of post-neonatal mortalities that are among 1-5-month-olds" [note] | F="%" | G="calc" | I:AJ="-"
    H  =H15/H14   <- as written in H16  fmt 0%
        values: H=0.4545454545
[17] E="Estimated mortalities per year among 1-5-month-olds" [note] | F="#" | G="calc" | H="-"
    I:AJ  =I11*$H16   <- as written in I17  fmt #,##0
        values: I=13905.52223, J=8747.732009, K=5556.973359, L=22951.04835, M=5447.294209, N=6968.099095, O=7023.126227, P=12914.97042, Q=13800.97677, R=1949.791403, S=6129.160323, T=4022.882093, U=14657.73247, V=3781.362072, W=5123.7026, X=5682.297141, Y=1142.747085, Z=2364.384962, AA=409.8839517, AB=678.0263, AC=6451.62755, AD=483.6009445, AE=839.3389709, AF=4442.659012, AG=7787.915718, AH=12449.29236, AI=1675.691959, AJ=11424.49052
[18] E="Total mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I8-SUM(I9:I10,I17)   <- as written in I18  fmt #,##0
        values: I=57983.4023, J=33551.65714, K=28845.16993, L=80861.24407, M=25322.36252, N=20728.38328, O=21313.16769, P=58690.86799, Q=75849.7141, R=7741.236473, S=28661.05124, T=16003.28872, U=65260.64152, V=17688.87552, W=25588.18681, X=21922.55756, Y=3754.939528, Z=7986.514442, AA=1506.621248, AB=2379.842075, AC=31322.64149, AD=1649.6976, AE=3106.059161, AF=17894.09276, AG=27006.60975, AH=47719.7717, AI=7407.886057, AJ=39499.75416
[19] E="Proportion of mortalities among people under age 5 that occur among 6-59-month-olds" | F="%" | G="calc" | H="-"
    I:AJ  =I18/I8   <- as written in I19  fmt 0%
        values: I=0.587000475, J=0.5239580428, K=0.4450274792, L=0.4799785568, M=0.55768544, N=0.3885742994, O=0.4425849652, P=0.5352924497, Q=0.6309414522, R=0.4746533764, S=0.5693136043, T=0.4978274792, U=0.5546570567, V=0.5654691913, W=0.5912429978, X=0.4867290536, Y=0.4115774068, Z=0.4140644128, AA=0.4113591393, AB=0.3615844921, AC=0.5816686996, AD=0.364796976, AE=0.4630905343, AF=0.5233117042, AG=0.4595717167, AH=0.5576360305, AI=0.4935159535, AJ=0.4307384264
[21] C="All-cause mortality rate among the VAS-eligible population"
[22] E="All-cause mortality rate among people under age 5" | F="per 100k" | G="input"
    H:AJ  =Inputs!H48   <- as written in H22  fmt "$"#,##0
        values: H=-, I=2442.031714, J=1522.066664, K=1615.568992, L=1236.060618, M=2118.423217, N=831.4269669, O=1222.490103, P=2697.678735, Q=2477.232682, R=1701.532823, S=3581.529029, T=2090.257456, U=3437.177164, V=3302.283284, W=3985.71256, X=2170.846264, Y=1397.643861, Z=1274.367772, AA=1097.602879, AB=927.9676449, AC=3952.769459, AD=929.9922997, AE=1560.88469, AF=2711.975471, AG=1141.694553, AH=2567.767314, AI=1346.401636, AJ=1293.450656
[23] E="Implied population under age 5" | F="#" | G="calc" | H="-"
    I:AJ  =I8/I22*100000   <- as written in I23  fmt #,##0
        values: I=4044957.31, J=4207109.249, K=4011998.523, L=13629465.15, M=2143394.877, N=6416042.782, O=3939181.517, P=4064332.09, Q=4852863.616, R=958502.894, S=1405633.433, T=1537908.843, U=3423141.709, V=947276.9102, W=1085844.228, X=2074793.505, Y=652762.0527, Z=1513542.412, AA=333685.7803, AB=709260.0667, AC=1362326.485, AD=486265.8385, AE=429707.5642, AF=1260850.163, AG=5147150.259, AH=3332666.561, AI=1114855.207, AJ=7089749.818
[24] E="Estimated proportion of people under age 5 who are 6-59-month-olds" | F="%" | G="input"
    H:AJ  =Inputs!H49   <- as written in H24  fmt #,##0
        values: H=-, I=0.9152542373, J=0.9152542373, K=0.9152542373, L=0.9152542373, M=0.9152542373, N=0.9152542373, O=0.9152542373, P=0.9152542373, Q=0.9152542373, R=0.9152542373, S=0.9152542373, T=0.9152542373, U=0.9152542373, V=0.9152542373, W=0.9152542373, X=0.9152542373, Y=0.9152542373, Z=0.9152542373, AA=0.9152542373, AB=0.9152542373, AC=0.9152542373, AD=0.9152542373, AE=0.9152542373, AF=0.9152542373, AG=0.9152542373, AH=0.9152542373, AI=0.9152542373, AJ=0.9152542373
[25] E="Estimated population of 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I23*I24   <- as written in I25  fmt #,##0
        values: I=3702164.318, J=3850574.566, K=3671998.648, L=12474425.73, M=1961751.244, N=5872310.343, O=3605352.575, P=3719897.167, Q=4441603.987, R=877273.8351, S=1286511.955, T=1407577.585, U=3133044.954, V=866999.206, W=993823.5308, X=1898963.547, Y=597443.2347, Z=1385276.106, AA=305407.3243, AB=649153.2814, AC=1246875.088, AD=445056.8691, AE=393291.6689, AF=1153998.455, AG=4710951.084, AH=3050237.192, AI=1020375.952, AJ=6488923.562
[26] E="Annual all-cause mortality rate among 6-59-month-olds" | F="%" | G="calc" | H="-"
    I:AJ  =I18/I25   <- as written in I26  fmt 0.00%
        values: I=0.0156620283, J=0.008713415768, K=0.007855441327, L=0.006482161648, M=0.01290803949, N=0.003529851466, O=0.005911534934, P=0.0157775512, Q=0.0170770997, R=0.008824196235, S=0.02227810719, T=0.01136938304, U=0.0208297814, V=0.0204024126, W=0.02574721369, X=0.01154448572, Y=0.006285014726, Z=0.005765287083, AA=0.004933153622, AB=0.003666071086, AC=0.0251209137, AD=0.003706711915, AE=0.007897597144, AF=0.015506167, AG=0.005732729817, AH=0.01564461014, AI=0.007259957508, AJ=0.006087258353
[27] E="Adjustment for differences between the national mortality rate and mortality rates in the subnational areas targeted for VAS" | F="%" | G="input"
    H:N,P:AJ  =Inputs!H59   <- as written in H27  fmt #,##0
        values: H=-, I=-, J=-0.1408628, K=-, L=-, M=-, N=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
    O  entered values: O=0.1696491  fmt 0%
[28] E="Annual all-cause mortality rate among 6-59-month-olds in areas targeted for VAS" | F="%" | G="calc"
    I:AJ  =IF(I27<>"-",I26*(1+I27),I26)   <- as written in I28  fmt 0.00%
        values: I=0.0156620283, J=0.007486019626, K=0.007855441327, L=0.006482161648, M=0.01290803949, N=0.003529851466, O=0.006914421515, P=0.0157775512, Q=0.0170770997, R=0.008824196235, S=0.02227810719, T=0.01136938304, U=0.0208297814, V=0.0204024126, W=0.02574721369, X=0.01154448572, Y=0.006285014726, Z=0.005765287083, AA=0.004933153622, AB=0.003666071086, AC=0.0251209137, AD=0.003706711915, AE=0.007897597144, AF=0.015506167, AG=0.005732729817, AH=0.01564461014, AI=0.007259957508, AJ=0.006087258353
[30] C="Adjusting for deaths averted by seasonal malaria chemoprevention (SMC)"
[31] C="Malaria mortalities per year among people under age 5"
[32] E="Malaria mortalities per year among people under age 5" | F="#" | G="input"
    R:AC  =Inputs!R24   <- as written in R32  fmt #,##0
        values: R=1707.805365, S=3593.574945, T=5051.798193, U=7803.79544, V=3140.509316, W=2451.814706, X=5603.354499, Y=1882.032542, Z=3181.704964, AA=800.9679515, AB=1857.078678, AC=4918.708785
[33] E="Early neonatal malaria mortalities per year (babies under 7 days old)" | F="#" | G="input"
    R:AC  =Inputs!R25   <- as written in R33  fmt #,##0
        values: R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[34] E="Late neonatal malaria mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input"
    R:AC  =Inputs!R26   <- as written in R34  fmt #,##0
        values: R=67.45050889, S=77.56124047, T=184.6760881, U=193.6851291, V=84.23526307, W=46.11093473, X=186.3948495, Y=112.9551112, Z=160.3877065, AA=49.43917069, AB=155.6540484, AC=107.7832724
[35] E="Post-neonatal malaria mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input"
    R:AC  =Inputs!R27   <- as written in R35  fmt #,##0
        values: R=362.4923754, S=514.1128436, T=1090.761934, U=1132.710224, V=501.3440327, W=293.5229117, X=1104.588626, Y=590.6183608, Z=921.5288306, AA=249.8757855, AB=658.0187831, AC=726.8852489
[37] C="Estimated malaria mortalities per year among the VAS-eligible population"
[38] E="Number of post-neonatal months of life in which children are under 1 year old" | F="#" | G="input"
    H  =Inputs!H28   <- as written in H38  fmt #,##0
        values: H=11
[39] E="Number of post-neonatal months of life in which children are under 6 months old" | F="#" | G="input"
    H  =Inputs!H29   <- as written in H39  fmt #,##0
        values: H=5
[40] E="Proportion of post-neonatal malaria mortalities that are among 1-5-month-olds" [note] | F="%" | G="calc"
    H  =H39/H38   <- as written in H40  fmt 0%
        values: H=0.4545454545
[41] E="Estimated malaria mortalities per year among 1-5-month-olds" [note] | F="#" | G="calc"
    R:AC  =R35*$H$40   <- as written in R41  fmt #,##0
        values: R=164.7692615, S=233.6876562, T=495.8008791, U=514.8682836, V=227.8836512, W=133.4195053, X=502.0857391, Y=268.4628913, Z=418.8767412, AA=113.5799025, AB=299.0994469, AC=330.4023859
[42] E="Total malaria mortalities per year among 6-59-month-olds" | F="#" | G="calc"
    R:AC  =R32-SUM(R33:R34,R41)   <- as written in R42  fmt #,##0
        values: R=1475.585595, S=3282.326048, T=4371.321226, U=7095.242027, V=2828.390402, W=2272.284266, X=4914.87391, Y=1500.61454, Z=2602.440516, AA=637.9488783, AB=1402.325183, AC=4480.523127
[43] E="Proportion of malaria mortalities among people under age 5 that occur among 6-59-month-olds" | F="%" | G="calc"
    R:AC  =R42/R32   <- as written in R43  fmt 0%
        values: R=0.864024452, S=0.9133873924, T=0.8653000494, U=0.9092039997, V=0.9006151923, W=0.9267765057, X=0.8771306387, Y=0.7973371905, Z=0.8179389811, AA=0.7964724146, AB=0.7551242709, AC=0.9109144946
[45] C="Annual malaria mortality rate among the VAS-eligible population"
[46] E="Annual malaria mortality rate among people under age 5" | F="per 100k" | G="input"
    R:AC  =Inputs!R32   <- as written in R46  fmt #,##0
        values: R=178.1742523, S=255.6551987, T=328.4848914, U=227.9717319, V=331.5302296, W=225.7980144, X=270.0680567, Y=288.3183134, Z=210.2157784, AA=240.036585, AB=261.8332491, AC=361.0521294
[47] E="Implied population of people under age 5" | F="#" | G="calc"
    R:AC  =R32/R46*100000   <- as written in R47  fmt #,##0
        values: R=958502.8942, S=1405633.433, T=1537908.843, U=3423141.709, V=947276.9104, W=1085844.228, X=2074793.505, Y=652762.0531, Z=1513542.413, AA=333685.7802, AB=709260.067, AC=1362326.485
[48] E="Total number of months of life in which children are under 5 years old" | F="#" | G="input"
    H  =Inputs!H33   <- as written in H48  fmt #,##0
        values: H=59
[49] E="Number of months of life in which children are under 6 months old" | F="#" | G="input"
    H  =Inputs!H34   <- as written in H49  fmt #,##0
        values: H=5
[50] E="Proportion of people under age 5 who are 6-59-month-olds" [note] | F="%" | G="calc"
    H  =(H48-H49)/H48   <- as written in H50  fmt 0%
        values: H=0.9152542373
[51] E="Estimated population of 6-59-month olds" [note] | F="#" | G="calc"
    R:AC  =R47*$H$50   <- as written in R51  fmt #,##0
        values: R=877273.8354, S=1286511.955, T=1407577.585, U=3133044.954, V=866999.2061, W=993823.5306, X=1898963.547, Y=597443.235, Z=1385276.106, AA=305407.3243, AB=649153.2817, AC=1246875.088
[52] E="Unadjusted annual malaria mortality rate among 6-59-month-olds" | F="%" | G="calc"
    R:AC  =R42/R51   <- as written in R52  fmt 0.00%
        values: R=0.001682012543, S=0.002551337386, T=0.003105563254, U=0.002264647374, V=0.003262275653, W=0.002286406184, X=0.002588187603, Y=0.002511727394, Z=0.001878643907, AA=0.002088846035, AB=0.002160237377, AC=0.003593401752
[53] E="Adjustment for malaria averted by ITN distributions not accounted for in GBD 2019" | F="%" | G="input"
    R:AC  =Inputs!R35   <- as written in R53  fmt 0%
        values: R=-0.05, S=-0.05, T=0, U=0, V=-0.05, W=0, X=0, Y=-0.3512063, Z=-0.05, AA=-0.05, AB=0, AC=-0.05
[54] E="Annual malaria mortality rate among 6-59-month-olds" | F="%" | G="calc"
    R:AC  =R52*(1+R53)   <- as written in R54  fmt 0.00%
        values: R=0.001597911916, S=0.002423770516, T=0.003105563254, U=0.002264647374, V=0.003099161871, W=0.002286406184, X=0.002588187603, Y=0.001629592909, Z=0.001784711711, AA=0.001984403733, AB=0.002160237377, AC=0.003413731664
[56] C="Expected reduction in mortality among VAS-eligible population receiving SMC"
[57] E="Expected reduction in malaria mortality among children under age 5 receiving SMC" | F="%" | G="input"
    R  =importrange("https://docs.google.com/spreadsheets/d/1fUZFe-pDvRqXdZVnyvCUdKYs7BgX9S7a5qBEVwwqrzQ/edit#gid=1266854728","Main CEA!P49")   <- Google-only formula recovered from the export wrapper, as in R57; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.00%
        values: R=0.7936949983
    S:AC  =Inputs!S52   <- as written in S57  (pattern 2 of 2 in this row)  fmt 0%
        values: S=0.7936949983, T=0.7936949983, U=0.7936949983, V=0.7936949983, W=0.7936949983, X=0.7936949983, Y=0.7936949983, Z=0.7936949983, AA=0.7936949983, AB=0.7936949983, AC=0.7936949983
[58] E="Indirect malaria deaths per direct malaria death" | F="#" | G="input"
    H  =Inputs!H53   <- as written in H58  fmt #,##0.00
        values: H=0.75
[59] E="Total malaria-attributable mortality rate among 6-59 month olds (including direct and indirect malaria deaths)" | F="%" | G="calc"
    R:AC  =R54*(1+$H$58)   <- as written in R59  fmt 0.00%
        values: R=0.002796345852, S=0.004241598404, T=0.005434735695, U=0.003963132904, V=0.005423533274, W=0.004001210822, X=0.004529328305, Y=0.002851787591, Z=0.003123245495, AA=0.003472706533, AB=0.003780415411, AC=0.005974030412
[60] E="Proportion of annual malaria mortality that occurs during the SMC season" | F="%" | G="input"
    R  =importrange("https://docs.google.com/spreadsheets/d/1fUZFe-pDvRqXdZVnyvCUdKYs7BgX9S7a5qBEVwwqrzQ/edit#gid=1266854728","Main CEA!P54")   <- Google-only formula recovered from the export wrapper, as in R60; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: R=0.7
    S:AC  =Inputs!S54   <- as written in S60  (pattern 2 of 2 in this row)  fmt 0%
        values: S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7, Z=0.7, AA=0.7, AB=0.7, AC=0.7
[61] E="Total malaria-attributable mortality rate during the SMC season in the absence of SMC" | F="%" | G="calc"
    R:AC  =R59*R60   <- as written in R61  fmt 0.00%
        values: R=0.001957442097, S=0.002969118882, T=0.003804314986, U=0.002774193033, V=0.003796473292, W=0.002800847575, X=0.003170529814, Y=0.001996251314, Z=0.002186271846, AA=0.002430894573, AB=0.002646290787, AC=0.004181821289
[62] E="Proportion of counterfactually distributed VAS distributed in areas where SMC is implemented" [note] | F="%" | G="input"
    R  =(1-0.03)*importrange("https://docs.google.com/spreadsheets/d/1kSHc9_cwCgGHZVhKkcKsHtMCMX5kDJYp_y11p_AzZzk/edit#gid=1542211915","Per-country analysis (2018-2021)!D17")   <- Google-only formula recovered from the export wrapper, as in R62; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.00%
        values: R=0.9089886004
    S:AC  =(1-0.03)*Inputs!S55   <- as written in S62  (pattern 2 of 2 in this row)  fmt 0%
        values: S=0.9089886004, T=0.9089886004, U=0.9089886004, V=0.9089886004, W=0.9089886004, X=0.9089886004, Y=0.9089886004, Z=0.9089886004, AA=0.9089886004, AB=0.9089886004, AC=0.9089886004
[63] E="Mortality reduction among target population" | F="ppt" | G="calc"
    R:AC  =R57*R61*R62   <- as written in R63  fmt 0.00%
        values: R=0.001412215599, S=0.002142099635, T=0.00274465997, U=0.002001468489, V=0.002739002504, W=0.002020698667, X=0.002287409506, Y=0.001440214885, Z=0.001577307043, AA=0.001753792483, AB=0.001909192173, AC=0.003017015556
[65] C="All-cause mortality rate among the VAS-eligible population in the absence of VAS"
[66] E="Annual all-cause mortality rate among 6-59-month-olds in areas targeted for VAS, adjusted for reduced mortality from SMC" | F="%" | G="calc"
    R:AC  =sum(R28-R63)   <- as written in R66  fmt 0.00%
        values: R=0.007411980636, S=0.02013600755, T=0.008624723068, U=0.01882831292, V=0.01766341009, W=0.02372651502, X=0.009257076216, Y=0.00484479984, Z=0.00418798004, AA=0.003179361139, AB=0.001756878913, AC=0.02210389815
[67] E="Estimated reduction in all-cause mortality among children receiving VAS" | F="%" | G="input" | AD:AJ="-"
    R:AC  =SUM('Main CEA'!R54/'Main CEA'!$H$50)   <- as written in R67  fmt 0.00%
        values: R=0.09166723879, S=0.09422515218, T=0.05573959597, U=0.08813360252, V=0.09888178867, W=0.1176079944, X=0.0603875369, Y=0.037764493, Z=0.0504761705, AA=0.03633080745, AB=0.03149956372, AC=0.1279836862
[68] E="Baseline proportion of children who receive VAS" | F="%" | G="input"
    R:AK  =Inputs!R58   <- as written in R68  fmt 0%
        values: R=0.39045, S=0.3911, T=0.3879, U=0.381, V=0.3898, W=0.5365, X=0.3659, Y=0.5148, Z=0.4822, AA=0.5195, AB=0.39045, AC=0.3482, AD=, AE=, AF=, AG=, AH=, AI=, AJ=, AK=
[69] E="All-cause mortality rate among 6-59-month-olds in the absence of VAS" | F="%" | G="calc"
    R:AC  =R66/((1-R67)*R68+(1-R68))   <- as written in R69  (pattern 1 of 2 in this row)  fmt 0.00%
        values: R=0.007687113763, S=0.02090644034, T=0.00881532259, U=0.01948251437, V=0.01837152435, W=0.02532440086, X=0.009466240368, Y=0.004940855814, Z=0.004292456761, AA=0.003240522285, AB=0.001778755839, AC=0.02313487904
    AD:AJ  =#REF!   <- as written in AD69  (pattern 2 of 2 in this row)  fmt 0.00%
        values: AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[71] C="All-cause mortality rate among the VAS-eligible population in the absence of VAS"
[72] E="Reduction in all-cause mortality for children under age 5 participating in VAS programs found in the Imdad et al. 2017 meta-analysis" | F="%" | G="input"
    H:AJ  =Inputs!H206   <- as written in H72  fmt 0%
        values: H=0.24, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[73] F="%" | G="input"
    E  =HYPERLINK(buildUrl(CELL("address", #REF!)), #REF!)   <- as written in E73  (pattern 1 of 2 in this row)
        values: E=#ERROR!
    H:AJ  =#REF!   <- as written in H73  (pattern 2 of 2 in this row)  fmt 0%
        values: H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=#REF!, T=#REF!, U=#REF!, V=#REF!, W=#REF!, X=#REF!, Y=#REF!, Z=#REF!, AA=#REF!, AB=#REF!, AC=#REF!, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[74] E="Estimated reduction in all-cause mortality achieved by past VAS programs" | F="%" | G="calc" | I:AJ="-"
    H  =H72*H73   <- as written in H74  fmt 0%
        values: H=#REF!
[75] E="All-cause mortality rate among 6-59-month-olds in the absence of VAS" | F="%" | G="calc" | H="-"
    I:AJ  =I28/(1-$H74)   <- as written in I75  fmt 0.00%
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=#REF!, T=#REF!, U=#REF!, V=#REF!, W=#REF!, X=#REF!, Y=#REF!, Z=#REF!, AA=#REF!, AB=#REF!, AC=#REF!, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[76] E="All-cause mortality rate among 6-59-month-olds in the absence of VAS, adjusted for reduced mortality from SMC" | F="%" | G="calc" | H="-"
    I:Q,AD:AJ  =I29/(1-$H75)   <- as written in I76  (pattern 1 of 2 in this row)  fmt 0.00%
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
    R:AC  =sum(R75-R63)   <- as written in R76  (pattern 2 of 2 in this row)  fmt 0.00%
        values: R=#REF!, S=#REF!, T=#REF!, U=#REF!, V=#REF!, W=#REF!, X=#REF!, Y=#REF!, Z=#REF!, AA=#REF!, AB=#REF!, AC=#REF!
[77] E="Change as a result of new method for calculating mortality in the absence of VAS"
    R:AC  =-sum((R76-R69)/R76)   <- as written in R77
        values: R=#REF!, S=#REF!, T=#REF!, U=#REF!, V=#REF!, W=#REF!, X=#REF!, Y=#REF!, Z=#REF!, AA=#REF!, AB=#REF!, AC=#REF!
```
