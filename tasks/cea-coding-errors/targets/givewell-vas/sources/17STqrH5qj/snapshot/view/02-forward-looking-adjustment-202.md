# Forward-looking adjustment (202

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="HKI estimates" [note]
[2] C="Burkina Faso" | D="Cameroon" | E="Cote d'Ivoire" | F="DRC" | G="Guinea" | H="Kenya" | J="Mali" | K="Niger" | L="Adamawa" | M="Benue" | N="Ebonyi" | O="Nasarawa" | P="Taraba" | Q="Kaduna" | R="Niger" | S="Plateau" | T="Sokoto" | U="Kebbi"
[3] B="FY25"
[4] B="Target population per round (FY25)" [note]
    C:H,L:U  ='HKI spending'!C112   <- as written in C4  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1309605, D=5964258, E=4575033, F=10955462, G=1826863, H=701325, L=981666, M=1331725, N=647698, O=1279227, P=706629, Q=2082108, R=1453733, S=1035165, T=1268849, U=1131117
    J:K  ='HKI spending'!I112   <- as written in J4  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=2109865, K=6867526
    I  EMPTY (no value, no formula)
[5] B="Adjusted annual target population (FY25)" [note]
    C:H,J:U  =C4*2*0.9   <- as written in C5  fmt #,##0
        values: C=2357289, D=10735664.4, E=8235059.4, F=19719831.6, G=3288353.4, H=1262385, J=3797757, K=12361546.8, L=1766998.8, M=2397105, N=1165856.4, O=2302608.6, P=1271932.2, Q=3747794.4, R=2616719.4, S=1863297, T=2283928.2, U=2036010.6
    I  EMPTY (no value, no formula)
[6] B="Estimated coverage" [note]
    C:H,J:U  entered values: C=0.87, D=0.75, E=0.78, F=0.91, G=0.72, H=0.81, J=0.82, K=0.91, L=0.94, M=0.94, N=0.94, O=0.94, P=0.94, Q=0.94, R=0.94, S=0.94, T=0.94, U=0.94  fmt 0%
    I  EMPTY (no value, no formula)
[7] B="Population reached with supplements"
    C:H,J:U  =C5*C6   <- as written in C7  fmt #,##0
        values: C=2050841.43, D=8051748.3, E=6423346.332, F=17945046.76, G=2367614.448, H=1022531.85, J=3114160.74, K=11249007.59, L=1660978.872, M=2253278.7, N=1095905.016, O=2164452.084, P=1195616.268, Q=3522926.736, R=2459716.236, S=1751499.18, T=2146892.508, U=1913849.964
    I  EMPTY (no value, no formula)
[8] B="Projected budget, FY25" [note]
    C:I  ='HKI spending'!C106+'HKI spending'!D124   <- as written in C8  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=1990720.315, D=6990413.686, E=4458646.919, F=6816035.58, G=2704124.548, H=858464.6925, I=2520810.098
    J:K  ='HKI spending'!I106+'HKI spending'!J124   <- as written in J8  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: J=2520810.098, K=4750319.065
    L:U  ='HKI spending'!D139   <- as written in L8  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: L=1083700.534, M=1448157.507, N=1050301.376, O=1024615.994, P=789614.8149, Q=601798.7261, R=823630.1553, S=891473.4522, T=1184449.813, U=1161887.878
[9] B="Estimated FY25 cost per supp."
    C:H,J:U  =C8/C7   <- as written in C9  fmt "$"#,##0.00
        values: C=0.9706846594, D=0.8681858182, E=0.6941314835, F=0.379828243, G=1.142130447, H=0.8395481202, J=0.8094669185, K=0.4222878354, L=0.6524469106, M=0.6426890321, N=0.9583872328, O=0.4733835421, P=0.6604249507, Q=0.1708235144, R=0.3348476313, S=0.5089773734, T=0.5517042927, U=0.6070945478
    I  EMPTY (no value, no formula)
[11] B="FY26"
[12] B="Target population per round (FY26)" [note]
    C:H,L:U  ='HKI spending'!C113   <- as written in C12  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1329474, D=6107400, E=3529236, F=11284126, G=1938119, H=710745, L=1010134, M=1371676, N=679665, O=1317604, P=727828, Q=2144571, R=1503160, S=1063115, T=1306914, U=1166182
    I:K  ='HKI spending'!H113   <- as written in I12  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=710745, J=2167386, K=7135360
[13] B="Adjusted annual target population (FY26)" [note]
    C:H,J:U  =C12*2*0.9   <- as written in C13  fmt #,##0
        values: C=2393053.2, D=10993320, E=6352624.8, F=20311426.8, G=3488614.2, H=1279341, J=3901294.8, K=12843648, L=1818241.2, M=2469016.8, N=1223397, O=2371687.2, P=1310090.4, Q=3860227.8, R=2705688, S=1913607, T=2352445.2, U=2099127.6
    I  EMPTY (no value, no formula)
[14] B="Estimated coverage" [note]
    C:H,J:U  entered values: C=0.87, D=0.75, E=0.78, F=0.91, G=0.72, H=0.81, J=0.82, K=0.91, L=0.94, M=0.94, N=0.94, O=0.94, P=0.94, Q=0.94, R=0.94, S=0.94, T=0.94, U=0.94  fmt 0%
    I  EMPTY (no value, no formula)
[15] B="Population reached with supplements"
    C:H,J:U  =C13*C14   <- as written in C15  fmt #,##0
        values: C=2081956.284, D=8244990, E=4955047.344, F=18483398.39, G=2511802.224, H=1036266.21, J=3199061.736, K=11687719.68, L=1709146.728, M=2320875.792, N=1149993.18, O=2229385.968, P=1231484.976, Q=3628614.132, R=2543346.72, S=1798790.58, T=2211298.488, U=1973179.944
    I  EMPTY (no value, no formula)
[16] B="Projected budget, FY26" [note]
    C:H  ='HKI spending'!C107+'HKI spending'!D126   <- as written in C16  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=1914694.792, D=7178328.642, E=4915101.151, F=7672567.605, G=2692106.76, H=514831.3633
    J:K  ='HKI spending'!I107+'HKI spending'!J126   <- as written in J16  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: J=2553529.168, K=5159997.862
    L:U  ='HKI spending'!D145   <- as written in L16  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: L=1131221.916, M=1342396.378, N=1180922.234, O=1181739.81, P=876170.49, Q=577356.2617, R=891985.8002, S=798239.0068, T=1317760.703, U=1129283.488
    I  EMPTY (no value, no formula)
[17] B="Estimated FY26 cost per supp."
    C:H,J:U  =C16/C15   <- as written in C17  fmt "$"#,##0.00
        values: C=0.9196613812, D=0.8706291508, E=0.9919382822, F=0.4151058936, G=1.071782935, H=0.4968138093, J=0.7982119068, K=0.441488845, L=0.661863547, M=0.5784007842, N=1.026894989, O=0.5300741223, P=0.7114747699, Q=0.1591120579, R=0.3507134097, S=0.4437642801, T=0.5959216768, U=0.5723165246
    I  EMPTY (no value, no formula)
[19] B="Discrepancy between FY25 and FY26 cost per supplement"
    C:H,J:U  =C17-C9   <- as written in C19  fmt "$"#,##0.00
        values: C=-0.05102327815, D=0.002443332547, E=0.2978067987, F=0.03527765062, G=-0.07034751192, H=-0.3427343108, J=-0.01125501174, K=0.01920100961, L=0.009416636421, M=-0.06428824784, N=0.06850775654, O=0.0566905802, P=0.05104981921, Q=-0.01171145658, R=0.01586577839, S=-0.06521309333, T=0.04421738414, U=-0.03477802314
    I  EMPTY (no value, no formula)
[21] B="FY27" [note]
[22] B="Target population per round (FY27)" [note]
    C:I,L:U  ='HKI spending'!C114   <- as written in C22  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1348890, D=6253977, E=3683558, F=11622650, G=1938119, H=720301, I=2226506, L=1039428, M=1412827, N=698695, O=1357133, P=748935, Q=2208908, R=1554268, S=1091819, T=1346122, U=1202333
    J:K  ='HKI spending'!I114   <- as written in J22  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=2226506, K=7413640
[23] B="Adjusted annual target population (FY27)" [note]
    C:H,J:U  =C22*2*0.9   <- as written in C23  fmt #,##0
        values: C=2428002, D=11257158.6, E=6630404.4, F=20920770, G=3488614.2, H=1296541.8, J=4007710.8, K=13344552, L=1870970.4, M=2543088.6, N=1257651, O=2442839.4, P=1348083, Q=3976034.4, R=2797682.4, S=1965274.2, T=2423019.6, U=2164199.4
    I  EMPTY (no value, no formula)
[24] B="Estimated coverage" [note]
    C:H,J:U  entered values: C=0.87, D=0.75, E=0.78, F=0.91, G=0.72, H=0.81, J=0.82, K=0.91, L=0.94, M=0.94, N=0.94, O=0.94, P=0.94, Q=0.94, R=0.94, S=0.94, T=0.94, U=0.94  fmt 0%
    I  EMPTY (no value, no formula)
[25] B="Population reached with supplements"
    C:H,J:U  =C23*C24   <- as written in C25  fmt #,##0
        values: C=2112361.74, D=8442868.95, E=5171715.432, F=19037900.7, G=2511802.224, H=1050198.858, J=3286322.856, K=12143542.32, L=1758712.176, M=2390503.284, N=1182191.94, O=2296269.036, P=1267198.02, Q=3737472.336, R=2629821.456, S=1847357.748, T=2277638.424, U=2034347.436
    I  EMPTY (no value, no formula)
[26] B="Projected budget, FY27" [note]
    C:I  ='HKI spending'!C108   <- as written in C26  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=1843038, D=6874430, E=4790069, F=7243497, G=2615088, H=558820, I=2455885
    J:K  ='HKI spending'!I108   <- as written in J26  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: J=2455885, K=3907550
    L:U  ='HKI spending'!D150   <- as written in L26  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: L=1248316.231, M=1018055.276, N=991600.5664, O=779287.6495, P=670056.8039, Q=612256.8068, R=730101.7984, S=801728.9383, T=1318481.083, U=1149007.666
[27] B="Estimated FY27 cost per supp."
    C:H,J:U  =C26/C25   <- as written in C27  fmt "$"#,##0.00
        values: C=0.8725011276, D=0.814229149, E=0.9262050596, F=0.3804777173, G=1.041120187, H=0.5321087485, J=0.7473048473, K=0.3217800784, L=0.7097899518, M=0.4258748705, N=0.8387813627, O=0.339371231, P=0.5287704, Q=0.1638157428, R=0.2776240937, S=0.4339868329, T=0.5788807691, U=0.5648040473
    I  EMPTY (no value, no formula)
[29] B="Discrepancy between FY26 and FY27 cost per supplement"
    C:U  =C27-C17   <- as written in C29  fmt "$"#,##0.00
        values: C=-0.04716025365, D=-0.05640000179, E=-0.06573322261, F=-0.03462817634, G=-0.03066274842, H=0.03529493917, I=0, J=-0.05090705948, K=-0.1197087666, L=0.04792640482, M=-0.1525259137, N=-0.1881136266, O=-0.1907028913, P=-0.1827043699, Q=0.00470368493, R=-0.07308931594, S=-0.009777447187, T=-0.0170409077, U=-0.007512477303
[31] B="Comparison of HKI FY25 estimates with GW historical estimates"
[32] B="HKI only cost per supplement (2022-23)" | Q:U="-" [note]
    C  ='Burkina Faso'!$C$46   <- as written in C32  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=0.6803395316
    D  =Cameroon!$C$23   <- as written in D32  (pattern 2 of 13 in this row)  fmt "$"#,##0.00
        values: D=0.7804968179
    E  ='Cote dIvoire'!$C$23   <- as written in E32  (pattern 3 of 13 in this row)  fmt "$"#,##0.00
        values: E=0.448728359
    F  =DRC!$C$23   <- as written in F32  (pattern 4 of 13 in this row)  fmt "$"#,##0.00
        values: F=0.4310744898
    G  =Guinea!$C$23   <- as written in G32  (pattern 5 of 13 in this row)  fmt "$"#,##0.00
        values: G=0.9505202915
    H  =Kenya!$C$23   <- as written in H32  (pattern 6 of 13 in this row)  fmt "$"#,##0.00
        values: H=0.6257086739
    J  =Mali!$C$23   <- as written in J32  (pattern 7 of 13 in this row)  fmt "$"#,##0.00
        values: J=0.4561686179
    K  =Niger!$C$23   <- as written in K32  (pattern 8 of 13 in this row)  fmt "$"#,##0.00
        values: K=0.2556389043
    L  =Adamawa!C23   <- as written in L32  (pattern 9 of 13 in this row)  fmt "$"#,##0.00
        values: L=0.5704671749
    M  =Benue!C23   <- as written in M32  (pattern 10 of 13 in this row)  fmt "$"#,##0.00
        values: M=0.5885626008
    N  =Ebonyi!C23   <- as written in N32  (pattern 11 of 13 in this row)  fmt "$"#,##0.00
        values: N=0.5440790703
    O  =Nasarawa!C23   <- as written in O32  (pattern 12 of 13 in this row)  fmt "$"#,##0.00
        values: O=0.4089837753
    P  =Taraba!C23   <- as written in P32  (pattern 13 of 13 in this row)  fmt "$"#,##0.00
        values: P=0.6434851917
    I  EMPTY (no value, no formula)
[33] B="HKI FY 25 / GW historical estimate (HKI only)"
    C:H,J:P  =C9/C32   <- as written in C33  fmt 0%
        values: C=1.426765041, D=1.112350234, E=1.546885704, F=0.8811197415, G=1.201584498, H=1.341755605, J=1.774490587, K=1.6518919, L=1.143706315, M=1.091963763, N=1.761485205, O=1.157462889, P=1.026325018
    I  EMPTY (no value, no formula)
[34] B="HKI FY 25-26 average / GW historical estimate (Cote d'Ivoire)" [note]
    C:H,J:N  =(AVERAGE(C17,C9))/C32   <- as written in C34  (pattern 1 of 2 in this row)  fmt 0%
        values: C=1.389266648, D=1.113915476, E=1.878719867, F=0.9220380184, G=1.164579758, H=1.067878699, J=1.762154127, K=1.689446845, L=1.151959758, M=1.037349141, N=1.824442742
    O:P  =(AVERAGE(O27,O17,O9))/O32   <- as written in O34  (pattern 2 of 2 in this row)  fmt 0%
        values: O=1.094443494, P=0.9845707642
    I  EMPTY (no value, no formula)
[35] B="Average cost per supplement, FY25 to FY 26 (Cote d'Ivoire only)"
    E  =AVERAGE(E9,E17)   <- as written in E35  fmt "$"#,##0.00
        values: E=0.8430348829
```
