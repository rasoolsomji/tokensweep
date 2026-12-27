# Counterfactual malaria

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Malaria Consortium" | R="Malaria Consortium"
[2] I="Burkina Faso" | J="Chad" | K:N="DRC" | O="Mozambique" | P:X="Nigeria" | Y="Togo" | Z="Uganda"
[3] A="Supplemental calculations for counterfactual malaria mortality and prevalence rates" | H="Overall" | K="Haut-Katanga" | L="Haut-Lomami" | M="Lualaba" | N="Tanganyika" | O="Nampula" | P="Bauchi" | Q="Borno" | R="FCT (Abuja)" | S="Kebbi" | T="Kogi" | U="Nasarawa" | V="Oyo" | W="Plateau" | X="Sokoto" | Z="Karamoja"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:Z  ='Main CEA'!F191   <- as written in F4
        values: F=xbenchmark, H=-, I=18.0174674, J=8.019128417, K=7.852125556, L=9.246029712, M=9.101271824, N=12.5733096, O=11.49583583, P=21.23317512, Q=18.02657078, R=16.09673298, S=29.42816881, T=21.04785894, U=22.32938367, V=24.33012971, W=16.04591397, X=29.83296948, Y=10.567669, Z=10.36078258
[5] A="Malaria mortality among the SMC-eligible population"
[7] C="Malaria mortalities per year among people under age 5"
[8] E="Malaria mortalities per year among people under age 5"
    F:Z  =Inputs!F22   <- as written in F8
        values: F=#, G=input, H=-, I=16395.36949, J=4525.732446, K=4108.13667, L=3604.38625, M=1046.91257, N=3752.05856, O=3006.92809, P=3593.574945, Q=1707.805365, R=1882.032542, S=3140.509316, T=800.9679515, U=2258.288279, V=1857.078678, W=3181.704964, X=4918.708785, Y=1880.407943, Z=3723.99317
[9] E="Early neonatal malaria mortalities per year (babies under 7 days old)"
    F:Z  =Inputs!F23   <- as written in F9
        values: F=#, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0
[10] E="Late neonatal malaria mortalities per year (babies between 7 and 27 days old)"
    F:Z  =Inputs!F24   <- as written in F10
        values: F=#, G=input, H=-, I=683.0121005, J=207.9859133, K=288.24933, L=252.90345, M=73.45711, N=263.26495, O=119.56005, P=77.56124047, Q=67.45050889, R=112.9551112, S=84.23526307, T=49.43917069, U=97.97276234, V=155.6540484, W=160.3877065, X=107.7832724, Y=82.14384564, Z=214.2493
[11] E="Post-neonatal malaria mortalities per year (babies between 28 and 364 days old)"
    F:Z  =Inputs!F25   <- as written in F11
        values: F=#, G=input, H=-, I=5135.61437, J=1402.471659, K=1632.34355, L=1432.18133, M=415.98445, N=1490.85804, O=1570.00564, P=514.1128436, Q=362.4923754, R=590.6183608, S=501.3440327, T=249.8757855, U=584.2162297, V=658.0187831, W=921.5288306, X=726.8852489, Y=575.0844424, Z=1595.46372
[13] C="Estimated malaria mortalities per year among the SMC-eligible population"
[14] E="Number of post-neonatal months of life in which children are under 1 year old"
    F:Z  =Inputs!F26   <- as written in F14
        values: F=#, G=input, H=11, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[15] E="Number of post-neonatal months of life in which children are under 3 months old"
    F:Z  =Inputs!F27   <- as written in F15
        values: F=#, G=input, H=2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[16] E="Proportion of post-neonatal malaria mortalities that are among 1-2-month-olds" [note] | F="%" | G="calc" | I:Z="-"
    H  =H15/H14   <- as written in H16  fmt 0%
        values: H=0.1818181818
[17] E="Estimated malaria mortalities per year among 1-2-month-olds" [note] | F="#" | G="calc" | H="-"
    I:Z  =I11*$H16   <- as written in I17  fmt #,##0
        values: I=933.7480673, J=254.9948471, K=296.7897364, L=260.3966055, M=75.63353636, N=271.0650982, O=285.4555709, P=93.47506247, Q=65.90770462, R=107.3851565, S=91.15346049, T=45.431961, U=106.2211327, V=119.6397787, W=167.5506965, X=132.1609543, Y=104.5608077, Z=290.0843127
[18] E="Total malaria mortalities per year among 3-59-month-olds" | F="#" | G="calc" | H="-"
    I:Z  =I8-SUM(I9:I10,I17)   <- as written in I18  fmt #,##0
        values: I=14778.60932, J=4062.751686, K=3523.097604, L=3091.086195, M=897.8219236, N=3217.728512, O=2601.912469, P=3422.538642, Q=1574.447151, R=1661.692274, S=2965.120592, T=706.0968198, U=2054.094384, V=1581.784851, W=2853.766561, X=4678.764558, Y=1693.70329, Z=3219.659557
[19] E="Proportion of malaria mortalities among people under age 5 that occur among 3-59-month-olds" | F="%" | G="calc" | H="-"
    I:Z  =I18/I8   <- as written in I19  fmt 0%
        values: I=0.9013892204, J=0.8977003688, K=0.8575901647, L=0.8575901638, M=0.857590165, N=0.8575901629, O=0.8653058508, P=0.9524049712, Q=0.9219125222, R=0.8829243051, S=0.9441527772, T=0.8815543974, U=0.9095802352, V=0.8517597394, W=0.8969299773, X=0.9512180458, Y=0.9007105591, Z=0.8645718212
[21] C="Annual malaria mortality rate among the SMC-eligible population"
[22] E="Annual malaria mortality rate among people under age 5"
    F:Z  =Inputs!F30   <- as written in F22
        values: F=per 100k, G=input, H=-, I=405.3286161, J=135.7991375, K=203.80315, L=241.29295, M=239.62599, N=360.30833, O=304.75977, P=255.6551987, Q=178.1742523, R=288.3183134, S=331.5302296, T=240.036585, U=298.6653229, V=261.8332491, W=210.2157784, X=361.0521294, Y=168.6683554, Z=339.43659
[23] E="Implied population of people under age 5" | F="#" | G="calc" | H="-"
    I:Z  =I8/I22*100000   <- as written in I23  fmt #,##0
        values: I=4044957.311, J=3332666.561, K=2015737.573, L=1493780.175, M=436894.4162, N=1041346.604, O=986655.1907, P=1405633.433, Q=958502.8942, R=652762.0531, S=947276.9104, T=333685.7802, U=756126.7097, V=709260.067, W=1513542.413, X=1362326.485, Y=1114855.207, Z=1097110.117
[24] E="Total number of months of life in which children are under 5 years old"
    F:Z  =Inputs!F31   <- as written in F24
        values: F=#, G=input, H=60, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[25] E="Number of months of life in which children are under 3 months old"
    F:Z  =Inputs!F32   <- as written in F25
        values: F=#, G=input, H=3, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[26] E="Proportion of people under age 5 who are 3-59-month-olds" [note] | F="%" | G="calc" | I:Z="-"
    H  =(H24-H25)/H24   <- as written in H26  fmt 0%
        values: H=0.95
[27] E="Estimated population of 3-59-month olds" [note] | F="#" | G="calc" | H="-"
    I:Z  =I23*$H26   <- as written in I27  fmt #,##0
        values: I=3842709.445, J=3166033.233, K=1914950.695, L=1419091.166, M=415049.6954, N=989279.2742, O=937322.4312, P=1335351.761, Q=910577.7495, R=620123.9504, S=899913.0649, T=317001.4912, U=718320.3742, V=673797.0637, W=1437865.292, X=1294210.161, Y=1059112.447, Z=1042254.611
[28] E="Unadjusted annual malaria mortality rate among 3-59-month-olds" | F="%" | G="calc" | H="-"
    I:Z  =I18/I27   <- as written in I28  fmt 0.00%
        values: I=0.003845882582, J=0.001283230903, K=0.001839785021, L=0.002178215374, M=0.002163167287, N=0.003252598731, O=0.002775899074, P=0.002563024023, Q=0.00172906394, R=0.002679613121, S=0.003294896705, T=0.002227424285, U=0.002859579733, V=0.002347568632, W=0.001984724561, X=0.003615150536, Y=0.001599172302, Z=0.003089129587
[29] E="Adjustment for malaria averted by ITN distributions not accounted for in GBD 2019"
    F:Z  =Inputs!F33   <- as written in F29
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=-0.05, Q=-0.05, R=-0.3512063, S=-0.05, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=0, Z=0
[30] E="Annual malaria mortality rate among 3-59-month-olds" | F="%" | G="calc" | H="-"
    I:Z  =I28*(1+I29)   <- as written in I30  fmt 0.00%
        values: I=0.003845882582, J=0.001283230903, K=0.001839785021, L=0.002178215374, M=0.002163167287, N=0.003252598731, O=0.002775899074, P=0.002434872822, Q=0.001642610743, R=0.001738516111, S=0.00313015187, T=0.00211605307, U=0.002716600747, V=0.0022301902, W=0.001885488333, X=0.00343439301, Y=0.001599172302, Z=0.003089129587
[32] C="Proportion of malaria mortalities that are among the SMC-eligible population"
[33] E="Total malaria mortalities per year"
    F:Z  =Inputs!F36   <- as written in F33
        values: F=#, G=input, H=-, I=26304.7468, J=7194.19944, K=5327.419, L=4674.157, M=1357.633, N=4865.658, O=6890, P=4545.106485, Q=3093.504749, R=4417.546406, S=4606.794083, T=2471.067612, U=4449.598839, V=7026.505839, W=6892.924992, X=6247.24128, Y=5436.187861, Z=4838
[34] E="Malaria mortalities per year among people over age 5" | F="#" | G="calc" | H="-"
    I:Z  =I33-I8   <- as written in I34  fmt #,##0
        values: I=9909.37731, J=2668.466994, K=1219.28233, L=1069.77075, M=310.72043, N=1113.59944, O=3883.07191, P=951.53154, Q=1385.699384, R=2535.513864, S=1466.284767, T=1670.099661, U=2191.31056, V=5169.427161, W=3711.220028, X=1328.532495, Y=3555.779918, Z=1114.00683
[35] E="Malaria mortalities among people over age 5 per malaria mortality among 3-59-month-olds" | F="#" | G="calc" | H="-"
    I:Z  =I34/I18   <- as written in I35  fmt #,##0.0
        values: I=0.6705216366, J=0.6568127222, K=0.3460824726, L=0.3460824716, M=0.3460824712, N=0.3460824727, O=1.492391445, P=0.2780192248, Q=0.8801180673, R=1.525862462, S=0.494511006, T=2.365255888, U=1.0668013, V=3.268097528, W=1.300463773, X=0.2839494226, Y=2.099411354, Z=0.3460014359
[37] A="Malaria incidence among the SMC-eligible population"
[39] C="Malaria incidence among people under age 15"
[40] E="Malaria incidence among people age 1 to 4"
    F:Z  =Inputs!F39   <- as written in F40
        values: F=per 100k, G=input, H=-, I=60060.98378, J=37423.26557, K=30731.36, L=37447.9, M=35364.66, N=35102.89, O=36327.33, P=47661.90624, Q=49206.23234, R=81529.9384, S=85869.02616, T=76182.96693, U=89798.63281, V=130288.462, W=63655.29509, X=69580.73086, Y=79106.01535, Z=34522.23
[41] E="Malaria incidence among people age 5 to 14"
    F:Z  =Inputs!F40   <- as written in F41
        values: F=per 100k, G=input, H=-, I=24693.60871, J=16222.6214, K=30731.36, L=37447.9, M=35364.66, N=35102.89, O=36327.33, P=19593.14817, Q=20783.80124, R=31209.9027, S=33795.62909, T=29812.0385, U=33528.33274, V=48687.08739, W=25166.99536, X=28680.35419, Y=30845.0741, Z=34522.23
[42] E="Adjustment for malaria averted by ITN distributions not accounted for in GBD 2019"
    F:Z  =Inputs!F33   <- as written in F42
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=-0.05, Q=-0.05, R=-0.3512063, S=-0.05, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=0, Z=0
[43] E="Adjusted malaria incidence among people age 1 to 4" | F="%" | G="calc" | H="-"
    I:Z  =(I40/100000)*(1+I42)   <- as written in I43  fmt 0%
        values: I=0.6006098378, J=0.3742326557, K=0.3073136, L=0.374479, M=0.3536466, N=0.3510289, O=0.3632733, P=0.4527881093, Q=0.4674592072, R=0.528961104, S=0.8157557485, T=0.7237381858, U=0.8530870117, V=1.237740389, W=0.6047253034, X=0.6610169432, Y=0.7910601535, Z=0.3452223
[44] E="Adjusted malaria incidence among people age 5 to 14" | F="%" | G="calc" | H="-"
    I:Z  =(I41/100000)*(1+I42)   <- as written in I44  fmt 0%
        values: I=0.2469360871, J=0.162226214, K=0.3073136, L=0.374479, M=0.3536466, N=0.3510289, O=0.3632733, P=0.1861349076, Q=0.1974461118, R=0.2024878825, S=0.3210584764, T=0.2832143658, U=0.318519161, V=0.4625273302, W=0.2390864559, X=0.2724633648, Y=0.308450741, Z=0.3452223
```
