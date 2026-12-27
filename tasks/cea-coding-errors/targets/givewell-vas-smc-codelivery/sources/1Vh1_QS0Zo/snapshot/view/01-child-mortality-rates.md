# Child mortality rates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Burkina Faso" | D="Cameroon" | E="Côte d'Ivoire" | F="Democratic Republic of the Congo" | G="Guinea" | H="Kenya" | I="Mali" | J="Niger" | K="Nigeria" | L="Anambra" | M="Ebonyi" | N="Imo" | O="Kogi" | P="Ogun" | Q="Osun" | R="Edo" | S="Delta" | T="Rivers" | U="Adamawa" | V="Akwa Ibom" | W="Benue" | X="Ekiti" | Y="Nasarawa" | Z="Taraba" | AA="Source" | AB="Archive" | AC="Notes"
[2] B="Below, we estimate all-cause mortality in the population participating in VAS programs (6- to 59-month olds in the specified countries) based on estimates from the Global Burden of Disease Project (GBD)."
[3] A="Global Burden of Disease (GBD) 2019 data"
[4] B="Number of under-5 deaths (per year), 2019" | AA="GBD 2019"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C1,"Under 5","All causes","Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C4  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=98779.14033, D=64035.00739, E=64816.60409, F=168468.4512, G=45406.17471, H=53344.7099, I=109642.6225, J=120216.7235, K=773095.3338
    L:Z  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match("All causes"&"Under 5"&L$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in L4  (pattern 2 of 2 in this row)  fmt #,##0
        values: L=7871.751135, M=7938.591477, N=11380.79524, O=3662.544731, P=20448.01213, Q=4522.234854, R=5408.39386, S=7861.21423, T=6707.239581, U=13907.73873, V=3462.225164, W=26884.78566, X=2631.649859, Y=13333.45365, Z=34193.94716
[5] B="Number of "Early neonatal" (0-6 days) deaths (per year), 2019" | AA="GBD 2019"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C1,"Early Neonatal","All causes","Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C5  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=19940.74855, D=17016.72353, E=25085.60233, F=53762.70372, G=11002.66188, H=20427.11313, I=31228.72021, J=22912.70936, K=222358.2323
    L:Z  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match("All causes"&"0 to 6 days (early neonatal)"&L$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in L5  (pattern 2 of 2 in this row)  fmt #,##0
        values: L=3453.101975, M=2640.671913, N=5034.873061, O=1489.287, P=8159.989527, Q=2060.925307, R=2146.970943, S=2787.57299, T=2301.501831, U=3823.608947, V=1329.358602, W=9008.117154, X=973.8088071, Y=4455.531084, Z=9372.784678
[6] B="Number of "Late neonatal" (7-27 days) deaths (per year), 2019" | AA="GBD 2019"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C1,"Late Neonatal","All causes","Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C6  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=6949.467251, D=4718.894707, E=5328.858472, F=10893.45506, G=3633.856099, H=5221.114399, I=6808.063876, J=7653.323267, K=54828.78412
    L:Z  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match("All causes"&"7 to 27 days (late neonatal)"&L$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in L6  (pattern 2 of 2 in this row)  fmt #,##0
        values: L=566.9277211, M=574.2221148, N=845.1846992, O=256.7525313, P=1522.781504, Q=328.0110029, R=383.4652698, S=557.1714584, T=460.3396178, U=961.7471079, V=229.1202135, W=1900.406123, X=185.3151303, Y=962.4266505, Z=2484.410708
[7] B="Number of "Post neonatal" (28-364 days) deaths (per year), 2019" | AA="GBD 2019"
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C1,"Post Neonatal","All causes","Number"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C7  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=30592.14891, D=19245.01042, E=12225.34139, F=50492.30638, G=11984.04726, H=15329.81801, I=28412.93493, J=30362.1489, K=207644.6399
    L:Z  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match("All causes"&"28 to 364 days (post neonatal)"&L$1&"Deaths"&"Number",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in L7  (pattern 2 of 2 in this row)  fmt #,##0
        values: L=1977.83322, M=2185.101705, N=2904.058815, O=901.7446937, P=5457.207151, Q=1063.922078, R=1406.128139, S=2133.298156, T=1846.545736, U=3814.759117, V=899.2507422, W=7596.611931, X=688.1729607, Y=3747.540591, Z=9773.849826
[8] B="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note] | AC="Assumption"
    C  entered values: C=1  fmt #,##0.0
    D:Z  =$C$8   <- as written in D8  fmt #,##0.0
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1
[9] B="Number of annual deaths in post-neonatal period in each monthly age bracket, 2019" [note] | AC="Calculation"
    C:Z  =C7/11   <- as written in C9  fmt #,##0
        values: C=2781.104447, D=1749.546402, E=1111.394672, F=4590.209671, G=1089.458841, H=1393.619819, I=2582.994085, J=2760.195355, K=18876.78545, L=179.80302, M=198.6456096, N=264.0053468, O=81.97679034, P=496.109741, Q=96.72018892, R=127.8298308, S=193.936196, T=167.8677942, U=346.7962833, V=81.75006747, W=690.6010847, X=62.56117825, Y=340.6855083, Z=888.5318024
[10] B="Number of deaths in 1-5 month olds (per year), 2019" [note] | AC="Calculation"
    C:Z  =5*C9*C8   <- as written in C10  fmt #,##0
        values: C=13905.52223, D=8747.732009, E=5556.973359, F=22951.04836, G=5447.294207, H=6968.099094, I=12914.97042, J=13800.97677, K=94383.92723, L=899.0151, M=993.2280479, N=1320.026734, O=409.8839517, P=2480.548705, Q=483.6009446, R=639.1491542, S=969.6809802, T=839.3389711, U=1733.981417, V=408.7503374, W=3453.005423, X=312.8058912, Y=1703.427542, Z=4442.659012
[11] B="Number of remaining deaths in 6-59 months olds (per year), 2019" [note] | AC="Calculation"
    C:Z  =C4-sum(C5:C6,C10)   <- as written in C11  fmt #,##0
        values: C=57983.40229, D=33551.65714, E=28845.16993, F=80861.24409, G=25322.36253, H=20728.38328, I=58690.86803, J=75849.71405, K=401524.3902, L=2952.706339, M=3730.469401, N=4180.710743, O=1506.621247, P=8284.692395, Q=1649.697599, R=2238.808493, S=3546.788801, T=3106.059161, U=7388.401255, V=1494.996012, W=12523.25696, X=1159.72003, Y=6212.068372, Z=17894.09276
[12] B="Percentage of annual under-5 deaths that occur in 6-59 month olds, 2019" | AC="Calculation"
    C:Z  =C11/C4   <- as written in C12  fmt 0%
        values: C=0.587000475, D=0.5239580428, E=0.4450274792, F=0.4799785569, G=0.5576854401, H=0.3885742995, I=0.5352924499, J=0.630941452, K=0.5193724145, L=0.3751015864, M=0.4699157794, N=0.3673478572, O=0.4113591391, P=0.4051588165, Q=0.364796976, R=0.4139507127, S=0.4511756959, T=0.4630905343, U=0.5312438923, V=0.4318020755, W=0.465812044, X=0.4406817368, Y=0.4659009238, Z=0.5233117042
[13] B="Under-5 mortality rate (per 100,000 child years), 2019" [note]
    C:K  =index('GBD 2019 mortality data—HKI cou'!$A$1:$J$433,match(concatenate(C1,"Under 5","All causes","Rate"),'GBD 2019 mortality data—HKI cou'!$B$1:$B$433&'GBD 2019 mortality data—HKI cou'!$D$1:$D$433&'GBD 2019 mortality data—HKI cou'!$E$1:$E$433&'GBD 2019 mortality data—HKI cou'!$F$1:$F$433,0),match("val",'GBD 2019 mortality data—HKI cou'!$A$1:$J$1,0))   <- as written in C13  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=2442.031714, D=1522.066664, E=1615.568992, F=1236.060618, G=2118.423217, H=831.4269669, I=2697.678735, J=2477.232682, K=2306.257641
    L:Z  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match("All causes"&"Under 5"&L$1&"Deaths"&"Rate (per 100,000)",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))   <- as written in L13  (pattern 2 of 2 in this row)  fmt #,##0
        values: L=1006.968781, M=1814.277484, N=1006.944899, O=1097.602879, P=1354.029628, Q=929.9922997, R=1286.059774, S=1546.205875, T=1560.88469, U=2457.694788, V=1223.997163, W=1771.778908, X=1405.186606, Y=1763.388791, Z=2711.975471
[14] B="Estimated population of 6-59 month olds" [note]
    C:Z  =(54/59)*(C4/C13)*100000   <- as written in C14  fmt #,##0
        values: C=3702164.318, D=3850574.567, E=3671998.647, F=12474425.73, G=1961751.243, H=5872310.343, I=3719897.168, J=4441603.986, K=30680821.07, L=715479.3391, M=400480.6073, N=1034447.97, O=305407.3243, P=1382180.224, Q=445056.8691, R=384900.8807, S=465333.2232, T=393291.669, U=517929.1123, V=258890.8168, W=1388797.094, X=171409.8806, Y=692048.1751, Z=1153998.455
[15] B="Deaths per 1,000 child years for children 6 months to 59 months of age" [note] | AC="Calculation"
    C:Z  =(C11/C14)*1000   <- as written in C15  fmt #,##0.0
        values: C=15.66202829, D=8.713415765, E=7.855441327, F=6.48216165, G=12.90803949, H=3.529851467, I=15.7775512, J=17.07709969, K=13.08714618, L=4.126892528, M=9.314981382, N=4.04148963, O=4.933153621, P=5.993930641, Q=3.706711914, R=5.81658449, S=7.622040775, T=7.897597143, U=14.26527507, V=5.774619705, W=9.017340986, X=6.76577118, Y=8.976352508, Z=15.506167
[16] B="Relative risk of all-cause mortality for children aged 6- to 59-months participating in VAS programs" [note]
    C:Z  entered values: C=0.76, D=0.76, E=0.76, F=0.76, G=0.76, H=0.76, I=0.76, J=0.76, K=0.76, L=0.76, M=0.76, N=0.76, O=0.76, P=0.76, Q=0.76, R=0.76, S=0.76, T=0.76, U=0.76, V=0.76, W=0.76, X=0.76, Y=0.76, Z=0.76  fmt #,##0.00
    AA  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1002/14651858.CD008524.pub3/full","Imdad et al. 2017")   <- as written in AA16
        values: AA=Imdad et al. 2017
[17] B="Effectiveness of past VAS programs at reducing child mortality, relative to mortality effects found in VAS randomized controlled trials in Imdad et al. 2017" | AA="GiveWell's guess" | AC="It is our understanding that VAS programs have been implemented in these countries fairly regularly over the past decade (or longer). We would guess that these programs have had some impact on rates of child mortality as of 2019. It seems unlikely, however, that these programs reduced child mortality rates as much as child mortality rates were reduced in randomized controlled trials of VAS include…"
    C:Z  entered values: C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5, M=0.5, N=0.5, O=0.5, P=0.5, Q=0.5, R=0.5, S=0.5, T=0.5, U=0.5, V=0.5, W=0.5, X=0.5, Y=0.5, Z=0.5  fmt 0%
[18] B="Estimated deaths per 1,000 child-years for 6 months to 59 months of age, in absence of past vitamin A supplementation programs"
    C:Z  =C15/(1-(1-C16)*C17)   <- as written in C18  fmt #,##0.0
        values: C=17.79775942, D=9.901608824, E=8.926637872, F=7.366092784, G=14.6682267, H=4.011194849, I=17.92903545, J=19.4057951, K=14.87175702, L=4.6896506, M=10.58520612, N=4.592601852, O=5.605856387, P=6.81128482, Q=4.21217263, R=6.609755102, S=8.661409971, T=8.974542208, U=16.21053985, V=6.562067847, W=10.24697839, X=7.688376341, Y=10.20040058, Z=17.62064432
[19] A="Calculations"
[20] B="Deaths per 1,000 child-years for children 6 months to 59 months of age, in absence of past vitamin A supplementation programs, 2019"
    C:Z  =C18   <- as written in C20  fmt #,##0.0
        values: C=17.79775942, D=9.901608824, E=8.926637872, F=7.366092784, G=14.6682267, H=4.011194849, I=17.92903545, J=19.4057951, K=14.87175702, L=4.6896506, M=10.58520612, N=4.592601852, O=5.605856387, P=6.81128482, Q=4.21217263, R=6.609755102, S=8.661409971, T=8.974542208, U=16.21053985, V=6.562067847, W=10.24697839, X=7.688376341, Y=10.20040058, Z=17.62064432
[21] B="Relative to 10.6 deaths per 1,000 child-years" [note]
    C:Z  =C20/10.6   <- as written in C21  fmt 0%
        values: C=1.679033908, D=0.93411404, E=0.8421356483, F=0.6949144136, G=1.383794972, H=0.3784146084, I=1.691418439, J=1.830735387, K=1.402995945, L=0.442419868, M=0.9986043505, N=0.4332643257, O=0.5288543761, P=0.6425740396, Q=0.3973747764, R=0.6235618021, S=0.8171141482, T=0.8466549253, U=1.529296213, V=0.6190630044, W=0.9666960748, X=0.7253185227, Y=0.9623019412, Z=1.662324936
```
