# Counterfactual mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Helen Keller International" | P="Helen Keller International" | X="Helen Keller International" | AL="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Madagascar" | O="Mali" | P="Niger" | Q:AK="Nigeria" | AL="Angola" | AM="Chad" | AN="Togo" | AO="Uganda"
[3] A="Supplemental calculations for counterfactual mortality rates" | H="All locations" | Q="Adamawa" | R="Akwa Ibom" | S="Anambra" | T="Benue" | U="Delta" | V="Ebonyi" | W="Edo" | X="Ekiti" | Y="Imo" | Z="Kogi" | AA="Nasarawa" | AB="Ogun" | AC="Osun" | AD="Rivers" | AE="Taraba" | AF="Kaduna" | AG="Niger" | AH="Plateau" | AI="Sokoto" | AJ="Kebbi" | AK="FCT (Abuja)"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AJ,AL:AO  ='Main CEA'!F153   <- as written in F4
        values: F=xcash, H=-, I=6.851640881, J=8.076838564, K=5.700474683, L=29.88040629, M=11.40524853, N=11.7462976, O=16.9278126, P=79.13069972, Q=7.813260623, R=3.22467699, S=1.370433022, T=3.201299299, U=2.101695181, V=3.432218904, W=2.498406249, X=2.381616763, Y=2.770700045, Z=3.480370199, AA=6.736286817, AB=1.96840994, AC=1.496399104, AD=3.804394552, AE=11.03572213, AF=10.00392157, AG=9.409687367, AH=3.594120969, AI=38.24637745, AJ=25.40939075, AL=3.690803672, AM=13.01602859, AN=4.658564093, AO=3.920175347
    AK  EMPTY (no value, no formula)
[7] C="Mortalities per year among people under age 5"
[8] E="Total mortalities per year among people under age 5"
    F:AO  =Inputs!F24   <- as written in F8
        values: F=#, G=input, H=-, I=87795, J=67488, K=64361, L=164568, M=42561, N=49092, O=101133, P=100044, Q=14522, R=3678, S=10700, T=28039, U=9066, V=10091, W=6908, X=3363, Y=16895, Z=4699, AA=16008, AB=23060, AC=5446, AD=7153, AE=38506, AF=41900, AG=41173, AH=27287, AI=54956, AJ=29152, AK=13230, AL=65020, AM=92865, AN=13823, AO=100928
[9] E="Total early neonatal mortalities per year (babies under 7 days old)"
    F:AO  =Inputs!F25   <- as written in F9
        values: F=#, G=input, H=-, I=20421, J=19242, K=22919, L=51446, M=11636, N=15961, O=34341, P=22567, Q=4147, R=1261, S=3939, T=10702, U=3496, V=4216, W=2472, X=1427, Y=7222, Z=1708, AA=6417, AB=9263, AC=2295, AD=2773, AE=10738, AF=12303, AG=11944, AH=10404, AI=12171, AJ=8197, AK=5807, AL=20489, AM=22051, AN=4922, AO=28343
[10] E="Total late neonatal mortalities per year (babies between 7 and 27 days old)"
    F:AO  =Inputs!F26   <- as written in F10
        values: F=#, G=input, H=-, I=6155, J=4353, K=4740, L=10523, M=3276, N=3878, O=5798, P=6374, Q=867, R=288, S=774, T=2031, U=787, V=757, W=515, X=229, Y=888, Z=351, AA=1306, AB=2473, AC=587, AD=477, AE=1992, AF=3009, AG=3548, AH=2422, AI=3742, AJ=1695, AK=919, AL=3863, AM=6596, AN=741, AO=7357
[11] E="Total post-neonatal mortalities per year (babies between 28 and 364 days old)"
    F:AO  =Inputs!F27   <- as written in F11
        values: F=#, G=input, H=-, I=27660, J=19552, K=18034, L=50533, M=12283, N=16032, O=28531, P=26104, Q=4464, R=977, S=2872, T=8724, U=2410, V=2875, W=1365, X=764, Y=4108, Z=1069, AA=4035, AB=5317, AC=1216, AD=1723, AE=13309, AF=13793, AG=12405, AH=7929, AI=14142, AJ=7940, AK=3353, AL=20278, AM=29998, AN=3377, AO=33019
[13] C="Estimated mortalities per year among the VAS-eligible population"
[14]
    E:AO  =Inputs!E30   <- as written in E14
        values: E=Proportion of post-neonatal mortalities …, F=%, G=input, H=0.53, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[15] E="Estimated mortalities per year among 1-5-month-olds" [note] | F="#" | G="calc" | H="-"
    I:AO  =I11*$H14   <- as written in I15  fmt #,##0
        values: I=14659.8, J=10362.56, K=9558.02, L=26782.49, M=6509.99, N=8496.96, O=15121.43, P=13835.12, Q=2365.92, R=517.81, S=1522.16, T=4623.72, U=1277.3, V=1523.75, W=723.45, X=404.92, Y=2177.24, Z=566.57, AA=2138.55, AB=2818.01, AC=644.48, AD=913.19, AE=7053.77, AF=7310.29, AG=6574.65, AH=4202.37, AI=7495.26, AJ=4208.2, AK=1777.09, AL=10747.34, AM=15898.94, AN=1789.81, AO=17500.07
[16] E="Total mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AO  =I8-SUM(I9:I10,I15)   <- as written in I16  fmt #,##0
        values: I=46559.2, J=33530.44, K=27143.98, L=75816.51, M=21139.01, N=20756.04, O=45872.57, P=57267.88, Q=7142.08, R=1611.19, S=4464.84, T=10682.28, U=3505.7, V=3594.25, W=3197.55, X=1302.08, Y=6607.76, Z=2073.43, AA=6146.45, AB=8505.99, AC=1919.52, AD=2989.81, AE=18722.23, AF=19277.71, AG=19106.35, AH=10258.63, AI=31547.74, AJ=15051.8, AK=4726.91, AL=29920.66, AM=48319.06, AN=6370.19, AO=47727.93
[17] E="Proportion of mortalities among people under age 5 that occur among 6-59-month-olds" | F="%" | G="calc" | H="-"
    I:AO  =I16/I8   <- as written in I17  fmt 0%
        values: I=0.5303172162, J=0.4968355856, K=0.4217457777, L=0.4607001969, M=0.496675595, N=0.4227988267, O=0.4535865642, P=0.5724269321, Q=0.4918110453, R=0.4380614464, S=0.4172747664, T=0.3809793502, U=0.3866865211, V=0.3561837281, W=0.4628763752, X=0.3871781148, Y=0.3911074282, Z=0.441249202, AA=0.3839611444, AB=0.3688633998, AC=0.3524641939, AD=0.4179798686, AE=0.4862159144, AF=0.4600885442, AG=0.46405047, AH=0.3759530179, AI=0.5740545163, AJ=0.5163213502, AK=0.357287226, AL=0.4601762535, AM=0.520315081, AN=0.4608399045, AO=0.4728908727
[19] C="All-cause mortality rate among the VAS-eligible population"
[20] E="All-cause mortality rate among people under age 5"
    F:AO  =Inputs!F33   <- as written in F20
        values: F=per 100k, G=input, H=-, I=2138, J=1388, K=1478, L=1214, M=1891, N=1201, O=2208, P=1963, Q=2586, R=1227, S=1134, T=1852, U=1513, V=1942, W=1364, X=1486, Y=1096, Z=1123, AA=1641, AB=1338, AC=964, AD=1484, AE=2607, AF=2147, AG=1953, AH=1408, AI=3703, AJ=2926, AK=1429, AL=1154, AM=2554, AN=1179, AO=1379
[21] E="Implied population under age 5" | F="#" | G="calc" | H="-"
    I:AO  =I8/I20*100000   <- as written in I21  fmt #,##0
        values: I=4106407.858, J=4862247.839, K=4354600.812, L=13555848.43, M=2250713.908, N=4087593.672, O=4580298.913, P=5096484.972, Q=561562.2583, R=299755.5012, S=943562.6102, T=1513984.881, U=599206.8738, V=519618.9495, W=506451.6129, X=226312.2476, Y=1541514.599, Z=418432.7694, AA=975502.7422, AB=1723467.862, AC=564937.7593, AD=482008.0863, AE=1477023.399, AF=1951560.317, AG=2108192.524, AH=1937997.159, AI=1484093.978, AJ=996308.9542, AK=925822.2533, AL=5634315.425, AM=3636061.081, AN=1172434.266, AO=7318926.759
[22] E="Estimated proportion of people under age 5 who are 6-59-month-olds"
    F:AO  =Inputs!F34   <- as written in F22
        values: F=%, G=input, H=-, I=0.9152542373, J=0.9152542373, K=0.9152542373, L=0.9152542373, M=0.9152542373, N=0.9152542373, O=0.9152542373, P=0.9152542373, Q=0.9152542373, R=0.9152542373, S=0.9152542373, T=0.9152542373, U=0.9152542373, V=0.9152542373, W=0.9152542373, X=0.9152542373, Y=0.9152542373, Z=0.9152542373, AA=0.9152542373, AB=0.9152542373, AC=0.9152542373, AD=0.9152542373, AE=0.9152542373, AF=0.9152542373, AG=0.9152542373, AH=0.9152542373, AI=0.9152542373, AJ=0.9152542373, AK=0.9152542373, AL=0.9152542373, AM=0.9152542373, AN=0.9152542373, AO=0.9152542373
[23] E="Estimated population of 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AO  =I21*I22   <- as written in I23  fmt #,##0
        values: I=3758407.192, J=4450192.937, K=3985566.845, L=12407047.72, M=2059975.441, N=3741187.429, O=4192137.988, P=4664579.466, Q=513972.2364, R=274352.4926, S=863599.6772, T=1385681.078, U=548426.6302, V=475583.4453, W=463531.9847, X=207133.2436, Y=1410877.768, Z=382972.3652, AA=892833.0183, AB=1577411.264, AC=517061.678, AD=441159.9434, AE=1351851.924, AF=1786173.849, AG=1929532.141, AH=1773760.112, AI=1358323.302, AJ=911875.992, AK=847362.7403, AL=5156831.067, AM=3327920.311, AN=1073075.43, AO=6698678.728
[24] E="Annual all-cause mortality rate among 6-59-month-olds" | F="%" | G="calc" | H="-"
    I:AO  =I16/I23   <- as written in I24  fmt 0.00%
        values: I=0.01238801376, J=0.007534603662, K=0.006810569502, L=0.006110761537, M=0.01026177768, N=0.005547981863, O=0.01094252387, P=0.01227717963, Q=0.01389584786, R=0.005872700424, S=0.005170034355, T=0.007709046599, U=0.006392286236, V=0.00755755911, W=0.006898229476, X=0.006286195192, Y=0.004683439026, Z=0.005414045995, AA=0.006884210008, AB=0.005392373057, AC=0.003712361758, AD=0.006777156551, AE=0.01384932008, AF=0.01079274003, AG=0.009902063612, AH=0.005783549834, AI=0.02322550159, AJ=0.0165064111, AK=0.005578378391, AL=0.005802140814, AM=0.01451929598, AN=0.005936386037, AO=0.007124976721
[25] E="Adjustment for differences between mortality rates in GBD 2021 and other sources" | F="%" | G="input"
    I:AO  =Inputs!I37   <- as written in I25  fmt 0%
        values: I=-0.38, J=0.03, K=0.01, L=0.25, M=0.05, N=0.05, O=0, P=0.11, Q=-0.14, R=0.35, S=-0.11, T=-0.22, U=0.02, V=-0.17, W=0.08, X=0.14, Y=0.33, Z=0.5, AA=0.21, AB=-0.08, AC=0.21, AD=0.13, AE=0, AF=0.31, AG=0.08, AH=0.21, AI=0.02, AJ=0.39, AK=-0.04, AL=0.09, AM=-0.02, AN=0.03, AO=-0.12
[26] E="Adjustment for differences between the national mortality rate and mortality rates in the subnational areas targeted for VAS"
    F:AO  =Inputs!F38   <- as written in F26
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-0.07, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[27] E="Annual all-cause mortality rate among 6-59-month-olds in areas targeted for VAS" | F="%" | G="calc" | H="-"
    I:AO  =IF(I26<>"-",I24*(1+I26)*(1+I25),I24*(1+I25))   <- as written in I27  fmt 0.00%
        values: I=0.00768056853, J=0.007760641772, K=0.006878675197, L=0.007638451922, M=0.01077486656, N=0.005417604289, O=0.01094252387, P=0.01362766939, Q=0.01195042916, R=0.007928145573, S=0.004601330576, T=0.006013056348, U=0.006520131961, V=0.006272774062, W=0.007450087834, X=0.007166262519, Y=0.006228973904, Z=0.008121068993, AA=0.008329894109, AB=0.004960983213, AC=0.004491957727, AD=0.007658186902, AE=0.01384932008, AF=0.01413848944, AG=0.0106942287, AH=0.006998095299, AI=0.02369001162, AJ=0.02294391144, AK=0.005355243255, AL=0.006324333487, AM=0.01422891006, AN=0.006114477618, AO=0.006269979515
```
