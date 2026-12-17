# Forward-looking adjustment (202

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Helen Keller estimates" [note]
[2] C="Burkina Faso" | D="Cameroon" | E="Cote d'Ivoire" | F="DRC" | G="Guinea" | H="Madagascar" | I="Mali" | J="Niger" | K="Adamawa" | L="Benue" | M="Ebonyi" | N="Nasarawa" | O="Taraba" | P="Kaduna" | Q="Niger" | R="Plateau" | S="Sokoto" | T="Kebbi"
[3] B="FY25"
[4] B="Target population per round (FY25)" [note] | H="N/A"
    C:G,I:J  ='Helen Keller spending'!C157   <- as written in C4  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1309605, D=5964258, E=4575033, F=10955462, G=1826863, I=2109865, J=6867526
    K:T  ='Helen Keller spending'!L157   <- as written in K4  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=981666, L=1331725, M=647698, N=1279227, O=706629, P=2082108, Q=1453733, R=1035165, S=1268849, T=1131117
[5] B="Adjusted annual target population (FY25)" [note]
    C:G,I:T  =C4*2*0.9   <- as written in C5  fmt #,##0
        values: C=2357289, D=10735664.4, E=8235059.4, F=19719831.6, G=3288353.4, I=3797757, J=12361546.8, K=1766998.8, L=2397105, M=1165856.4, N=2302608.6, O=1271932.2, P=3747794.4, Q=2616719.4, R=1863297, S=2283928.2, T=2036010.6
    H  EMPTY (no value, no formula)
[6] B="Estimated coverage" [note]
    C:G,I:T  entered values: C=0.87, D=0.75, E=0.78, F=0.91, G=0.72, I=0.82, J=0.91, K=0.94, L=0.94, M=0.94, N=0.94, O=0.94, P=0.94, Q=0.94, R=0.94, S=0.94, T=0.94  fmt 0%
    H  EMPTY (no value, no formula)
[7] B="Population reached with supplements"
    C:G,I:T  =C5*C6   <- as written in C7  fmt #,##0
        values: C=2050841.43, D=8051748.3, E=6423346.332, F=17945046.76, G=2367614.448, I=3114160.74, J=11249007.59, K=1660978.872, L=2253278.7, M=1095905.016, N=2164452.084, O=1195616.268, P=3522926.736, Q=2459716.236, R=1751499.18, S=2146892.508, T=1913849.964
    H  EMPTY (no value, no formula)
[8] B="Projected budget, FY25" [note]
    C:G,I:J  ='Helen Keller spending'!C151+'Helen Keller spending'!D169   <- as written in C8  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=1990720.315, D=6990413.686, E=4458646.919, F=6816035.58, G=2704124.548, I=2520810.098, J=4750319.065
    K:T  ='Helen Keller spending'!D184   <- as written in K8  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: K=1083700.534, L=1448157.507, M=1050301.376, N=1024615.994, O=789614.8149, P=601798.7261, Q=823630.1553, R=891473.4522, S=1184449.813, T=1161887.878
    H  EMPTY (no value, no formula)
[9] B="Estimated FY25 cost per supp."
    C:G,I:T  =C8/C7   <- as written in C9  fmt "$"#,##0.00
        values: C=0.9706846594, D=0.8681858182, E=0.6941314835, F=0.379828243, G=1.142130447, I=0.8094669185, J=0.4222878354, K=0.6524469106, L=0.6426890321, M=0.9583872328, N=0.4733835421, O=0.6604249507, P=0.1708235144, Q=0.3348476313, R=0.5089773734, S=0.5517042927, T=0.6070945478
    H  EMPTY (no value, no formula)
[11] B="FY26"
[12] B="Target population per round (FY26)" [note]
    C:G,I:J  ='Helen Keller spending'!C158   <- as written in C12  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1329474, D=6107400, E=3529236, F=11284126, G=1938119, I=2167386, J=7135360
    K:T  ='Helen Keller spending'!L158   <- as written in K12  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=1010134, L=1371676, M=679665, N=1317604, O=727828, P=2144571, Q=1503160, R=1063115, S=1306914, T=1166182
    H  EMPTY (no value, no formula)
[13] B="Adjusted annual target population (FY26)" [note]
    C:G,I:T  =C12*2*0.9   <- as written in C13  fmt #,##0
        values: C=2393053.2, D=10993320, E=6352624.8, F=20311426.8, G=3488614.2, I=3901294.8, J=12843648, K=1818241.2, L=2469016.8, M=1223397, N=2371687.2, O=1310090.4, P=3860227.8, Q=2705688, R=1913607, S=2352445.2, T=2099127.6
    H  EMPTY (no value, no formula)
[14] B="Estimated coverage" [note]
    C:G,I:T  entered values: C=0.87, D=0.75, E=0.78, F=0.91, G=0.72, I=0.82, J=0.91, K=0.94, L=0.94, M=0.94, N=0.94, O=0.94, P=0.94, Q=0.94, R=0.94, S=0.94, T=0.94  fmt 0%
    H  EMPTY (no value, no formula)
[15] B="Population reached with supplements"
    C:G,I:T  =C13*C14   <- as written in C15  fmt #,##0
        values: C=2081956.284, D=8244990, E=4955047.344, F=18483398.39, G=2511802.224, I=3199061.736, J=11687719.68, K=1709146.728, L=2320875.792, M=1149993.18, N=2229385.968, O=1231484.976, P=3628614.132, Q=2543346.72, R=1798790.58, S=2211298.488, T=1973179.944
    H  EMPTY (no value, no formula)
[16] B="Projected budget, FY26" [note]
    C:G,I:J  ='Helen Keller spending'!C152+'Helen Keller spending'!D171   <- as written in C16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=1914694.792, D=7178328.642, E=4915101.151, F=7672567.605, G=2692106.76, I=2553529.168, J=5159997.862
    K:T  ='Helen Keller spending'!D190   <- as written in K16  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: K=1131221.916, L=1342396.378, M=1180922.234, N=1181739.81, O=876170.49, P=577356.2617, Q=891985.8002, R=798239.0068, S=1317760.703, T=1129283.488
    H  EMPTY (no value, no formula)
[17] B="Estimated FY26 cost per supp."
    C:G,I:T  =C16/C15   <- as written in C17  fmt "$"#,##0.00
        values: C=0.9196613812, D=0.8706291508, E=0.9919382822, F=0.4151058936, G=1.071782935, I=0.7982119068, J=0.441488845, K=0.661863547, L=0.5784007842, M=1.026894989, N=0.5300741223, O=0.7114747699, P=0.1591120579, Q=0.3507134097, R=0.4437642801, S=0.5959216768, T=0.5723165246
    H  EMPTY (no value, no formula)
[19] B="Discrepancy between FY25 and FY26 cost per supplement"
    C:G,I:T  =C17-C9   <- as written in C19  fmt "$"#,##0.00
        values: C=-0.05102327815, D=0.002443332547, E=0.2978067987, F=0.03527765062, G=-0.07034751192, I=-0.01125501174, J=0.01920100961, K=0.009416636421, L=-0.06428824784, M=0.06850775654, N=0.0566905802, O=0.05104981921, P=-0.01171145658, Q=0.01586577839, R=-0.06521309333, S=0.04421738414, T=-0.03477802314
    H  EMPTY (no value, no formula)
[21] B="FY27" [note]
[22] B="Target population per round (FY27)" [note]
    C:G,I:J  ='Helen Keller spending'!C159   <- as written in C22  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1348890, D=6253977, E=3683558, F=11622650, G=1938119, I=2226506, J=7413640
    K:T  ='Helen Keller spending'!L159   <- as written in K22  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=1039428, L=1412827, M=698695, N=1357133, O=748935, P=2208908, Q=1554268, R=1091819, S=1346122, T=1202333
    H  EMPTY (no value, no formula)
[23] B="Adjusted annual target population (FY27)" [note]
    C:G,I:T  =C22*2*0.9   <- as written in C23  fmt #,##0
        values: C=2428002, D=11257158.6, E=6630404.4, F=20920770, G=3488614.2, I=4007710.8, J=13344552, K=1870970.4, L=2543088.6, M=1257651, N=2442839.4, O=1348083, P=3976034.4, Q=2797682.4, R=1965274.2, S=2423019.6, T=2164199.4
    H  EMPTY (no value, no formula)
[24] B="Estimated coverage" [note]
    C:G,I:T  entered values: C=0.87, D=0.75, E=0.78, F=0.91, G=0.72, I=0.82, J=0.91, K=0.94, L=0.94, M=0.94, N=0.94, O=0.94, P=0.94, Q=0.94, R=0.94, S=0.94, T=0.94  fmt 0%
    H  EMPTY (no value, no formula)
[25] B="Population reached with supplements"
    C:G,I:T  =C23*C24   <- as written in C25  fmt #,##0
        values: C=2112361.74, D=8442868.95, E=5171715.432, F=19037900.7, G=2511802.224, I=3286322.856, J=12143542.32, K=1758712.176, L=2390503.284, M=1182191.94, N=2296269.036, O=1267198.02, P=3737472.336, Q=2629821.456, R=1847357.748, S=2277638.424, T=2034347.436
    H  EMPTY (no value, no formula)
[26] B="Projected budget, FY27" [note]
    C:G,I:J  ='Helen Keller spending'!C153   <- as written in C26  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=1843038, D=6874430, E=4790069, F=7243497, G=2615088, I=2456545, J=3907550
    K:T  ='Helen Keller spending'!D195   <- as written in K26  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: K=1248316.231, L=1018055.276, M=991600.5664, N=779287.6495, O=670056.8039, P=612256.8068, Q=730101.7984, R=801728.9383, S=1318481.083, T=1149007.666
    H  EMPTY (no value, no formula)
[27] B="Estimated FY27 cost per supp."
    C:G,I:T  =C26/C25   <- as written in C27  fmt "$"#,##0.00
        values: C=0.8725011276, D=0.814229149, E=0.9262050596, F=0.3804777173, G=1.041120187, I=0.7475056796, J=0.3217800784, K=0.7097899518, L=0.4258748705, M=0.8387813627, N=0.339371231, O=0.5287704, P=0.1638157428, Q=0.2776240937, R=0.4339868329, S=0.5788807691, T=0.5648040473
    H  EMPTY (no value, no formula)
[29] B="Discrepancy between FY26 and FY27 cost per supplement"
    C:G,I:T  =C27-C17   <- as written in C29  fmt "$"#,##0.00
        values: C=-0.04716025365, D=-0.05640000179, E=-0.06573322261, F=-0.03462817634, G=-0.03066274842, I=-0.05070622711, J=-0.1197087666, K=0.04792640482, L=-0.1525259137, M=-0.1881136266, N=-0.1907028913, O=-0.1827043699, P=0.00470368493, Q=-0.07308931594, R=-0.009777447187, S=-0.0170409077, T=-0.007512477303
    H  EMPTY (no value, no formula)
[31] B="Comparison of Helen Keller FY25 estimates with GW historical estimates"
[32] B="Helen Keller-only cost per supplement (2022-mid 2024)" | P:T="-" [note]
    C  ='Burkina Faso'!$C$63   <- as written in C32  (pattern 1 of 12 in this row)  fmt "$"#,##0.00
        values: C=0.7592274756
    D  =Cameroon!$C$30   <- as written in D32  (pattern 2 of 12 in this row)  fmt "$"#,##0.00
        values: D=0.8598819633
    E  ='Cote dIvoire'!$C$30   <- as written in E32  (pattern 3 of 12 in this row)  fmt "$"#,##0.00
        values: E=0.5282684048
    F  =DRC!$C$30   <- as written in F32  (pattern 4 of 12 in this row)  fmt "$"#,##0.00
        values: F=0.3852309679
    G  =Guinea!$C$30   <- as written in G32  (pattern 5 of 12 in this row)  fmt "$"#,##0.00
        values: G=0.9725533162
    I  =Mali!$C$30   <- as written in I32  (pattern 6 of 12 in this row)  fmt "$"#,##0.00
        values: I=0.5552722754
    J  =Niger!$C$30   <- as written in J32  (pattern 7 of 12 in this row)  fmt "$"#,##0.00
        values: J=0.270502062
    K  =Adamawa!C30   <- as written in K32  (pattern 8 of 12 in this row)  fmt "$"#,##0.00
        values: K=0.4882014017
    L  =Benue!C30   <- as written in L32  (pattern 9 of 12 in this row)  fmt "$"#,##0.00
        values: L=0.5259459969
    M  =Ebonyi!C30   <- as written in M32  (pattern 10 of 12 in this row)  fmt "$"#,##0.00
        values: M=0.5715213396
    N  =Nasarawa!C30   <- as written in N32  (pattern 11 of 12 in this row)  fmt "$"#,##0.00
        values: N=0.3650897002
    O  =Taraba!C30   <- as written in O32  (pattern 12 of 12 in this row)  fmt "$"#,##0.00
        values: O=0.5785385894
    H  EMPTY (no value, no formula)
[33] B="Helen Keller FY 25 / GW historical estimate (Helen Keller only)"
    C:G,I:O  =C9/C32   <- as written in C33  fmt 0%
        values: C=1.278516243, D=1.009656971, E=1.313975012, F=0.9859753618, G=1.174362812, I=1.457783783, J=1.561126123, K=1.336429818, L=1.221967723, M=1.676905421, N=1.296622561, O=1.141540016
    H  EMPTY (no value, no formula)
[34] B="Average cost per supplement, FY25 to FY 26 (Cote d'Ivoire only)"
    E  =AVERAGE(E9,E17)   <- as written in E34  fmt "$"#,##0.00
        values: E=0.8430348829
```
