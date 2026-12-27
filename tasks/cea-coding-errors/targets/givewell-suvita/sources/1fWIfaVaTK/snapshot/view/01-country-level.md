# Country level

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Main model"
[3] A="Link" | B="https://docs.google.com/spreadsheets/d/1rszxDuWK3lu7cQBhXB3BOKnvYLrwd--iTVAqKznQ1mQ/edit#gid=1862644804"
[4] A="Source" | B="GiveWell cost-effectiveness analysis, 2018, Version 7"
[5] A="Notes" | C:K="Calc"
[6] D="At current net coverage" | F="If net coverage was 0" | I="If net coverage was 20%"
[7] A="Country" | B="Weight" | C="Population" | D="Number of cases" | E="Incidence" | F="Number of cases" | G="Incidence" | H="How much higher would incidence be if net coverage was 0?" | I="Number of cases" | J="Incidence" | K="How much higher would incidence be if net coverage was 20%?"
[8] A="Democratic Republic of the Congo"
    B  entered values: B=0.05  fmt 0%
    C  =sumifs(Subnational!$E$7:$E$200,Subnational!$B$7:$B$200,$A8)   <- as written in C8  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=71378557.7
    D  =sumifs(Subnational!$J$7:$J$200,Subnational!$B$7:$B$200,A8)   <- as written in D8  (pattern 2 of 9 in this row)  fmt #,##0
        values: D=18727239.41
    E  =D8/C8   <- as written in E8  (pattern 3 of 9 in this row)  fmt #,##0.00
        values: E=0.2623650577
    F  =sumifs(Subnational!$O$7:$O$200,Subnational!$B$7:$B$200,$A8)   <- as written in F8  (pattern 4 of 9 in this row)  fmt #,##0
        values: F=23964559.59
    G  =F8/C8   <- as written in G8  (pattern 5 of 9 in this row)  fmt #,##0.00
        values: G=0.3357389161
    H  =G8/E8-1   <- as written in H8  (pattern 6 of 9 in this row)  fmt 0%
        values: H=0.279663226
    I  =sumifs(Subnational!$T$7:$T$200,Subnational!$B$7:$B$200,$A8)   <- as written in I8  (pattern 7 of 9 in this row)  fmt #,##0
        values: I=22206388.27
    J  =I8/C8   <- as written in J8  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: J=0.3111072706
    K  =J8/E8-1   <- as written in K8  (pattern 9 of 9 in this row)  fmt 0%
        values: K=0.185780124
[9] A="Zambia"
    B  entered values: B=0.1  fmt 0%
    C  =sumifs(Subnational!$E$7:$E$200,Subnational!$B$7:$B$200,$A9)   <- as written in C9  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=15533722.1
    D  =sumifs(Subnational!$J$7:$J$200,Subnational!$B$7:$B$200,A9)   <- as written in D9  (pattern 2 of 9 in this row)  fmt #,##0
        values: D=2817689.187
    E  =D9/C9   <- as written in E9  (pattern 3 of 9 in this row)  fmt #,##0.00
        values: E=0.1813917597
    F  =sumifs(Subnational!$O$7:$O$200,Subnational!$B$7:$B$200,A9)   <- as written in F9  (pattern 4 of 9 in this row)  fmt #,##0
        values: F=3686164.897
    G  =F9/C9   <- as written in G9  (pattern 5 of 9 in this row)  fmt #,##0.00
        values: G=0.2373008139
    H  =G9/E9-1   <- as written in H9  (pattern 6 of 9 in this row)  fmt 0%
        values: H=0.3082226791
    I  =sumifs(Subnational!$T$7:$T$200,Subnational!$B$7:$B$200,$A9)   <- as written in I9  (pattern 7 of 9 in this row)  fmt #,##0
        values: I=3409636.031
    J  =I9/C9   <- as written in J9  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: J=0.2194989719
    K  =J9/E9-1   <- as written in K9  (pattern 9 of 9 in this row)  fmt 0%
        values: K=0.2100823777
[10] A="Uganda"
    B  entered values: B=0.44  fmt 0%
    C  =sumifs(Subnational!$E$7:$E$200,Subnational!$B$7:$B$200,$A10)   <- as written in C10  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=39746159.55
    D  =sumifs(Subnational!$J$7:$J$200,Subnational!$B$7:$B$200,A10)   <- as written in D10  (pattern 2 of 9 in this row)  fmt #,##0
        values: D=8472772.272
    E  =D10/C10   <- as written in E10  (pattern 3 of 9 in this row)  fmt #,##0.00
        values: E=0.2131720993
    F  =sumifs(Subnational!$O$7:$O$200,Subnational!$B$7:$B$200,A10)   <- as written in F10  (pattern 4 of 9 in this row)  fmt #,##0
        values: F=10803169.25
    G  =F10/C10   <- as written in G10  (pattern 5 of 9 in this row)  fmt #,##0.00
        values: G=0.2718041032
    H  =G10/E10-1   <- as written in H10  (pattern 6 of 9 in this row)  fmt 0%
        values: H=0.2750453931
    I  =sumifs(Subnational!$T$7:$T$200,Subnational!$B$7:$B$200,$A10)   <- as written in I10  (pattern 7 of 9 in this row)  fmt #,##0
        values: I=10013794.45
    J  =I10/C10   <- as written in J10  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: J=0.2519436988
    K  =J10/E10-1   <- as written in K10  (pattern 9 of 9 in this row)  fmt 0%
        values: K=0.1818793338
[11] A="Malawi"
    B  entered values: B=0.17  fmt 0%
    C  =sumifs(Subnational!$E$7:$E$200,Subnational!$B$7:$B$200,$A11)   <- as written in C11  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=17118412.8
    D  =sumifs(Subnational!$J$7:$J$200,Subnational!$B$7:$B$200,A11)   <- as written in D11  (pattern 2 of 9 in this row)  fmt #,##0
        values: D=3219548.373
    E  =D11/C11   <- as written in E11  (pattern 3 of 9 in this row)  fmt #,##0.00
        values: E=0.1880751685
    F  =sumifs(Subnational!$O$7:$O$200,Subnational!$B$7:$B$200,A11)   <- as written in F11  (pattern 4 of 9 in this row)  fmt #,##0
        values: F=4480329.041
    G  =F11/C11   <- as written in G11  (pattern 5 of 9 in this row)  fmt #,##0.00
        values: G=0.2617257273
    H  =G11/E11-1   <- as written in H11  (pattern 6 of 9 in this row)  fmt 0%
        values: H=0.391601716
    I  =sumifs(Subnational!$T$7:$T$200,Subnational!$B$7:$B$200,$A11)   <- as written in I11  (pattern 7 of 9 in this row)  fmt #,##0
        values: I=4125623.391
    J  =I11/C11   <- as written in J11  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: J=0.2410050183
    K  =J11/E11-1   <- as written in K11  (pattern 9 of 9 in this row)  fmt 0%
        values: K=0.2814292295
[12] A="Ghana"
    B  entered values: B=0.1  fmt 0%
    C  =sumifs(Subnational!$E$7:$E$200,Subnational!$B$7:$B$200,$A12)   <- as written in C12  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=26754643.6
    D  =sumifs(Subnational!$J$7:$J$200,Subnational!$B$7:$B$200,A12)   <- as written in D12  (pattern 2 of 9 in this row)  fmt #,##0
        values: D=7261663.665
    E  =D12/C12   <- as written in E12  (pattern 3 of 9 in this row)  fmt #,##0.00
        values: E=0.2714169463
    F  =sumifs(Subnational!$O$7:$O$200,Subnational!$B$7:$B$200,A12)   <- as written in F12  (pattern 4 of 9 in this row)  fmt #,##0
        values: F=8854517.869
    G  =F12/C12   <- as written in G12  (pattern 5 of 9 in this row)  fmt #,##0.00
        values: G=0.3309525629
    H  =G12/E12-1   <- as written in H12  (pattern 6 of 9 in this row)  fmt 0%
        values: H=0.21935114
    I  =sumifs(Subnational!$T$7:$T$200,Subnational!$B$7:$B$200,$A12)   <- as written in I12  (pattern 7 of 9 in this row)  fmt #,##0
        values: I=8233645.85
    J  =I12/C12   <- as written in J12  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: J=0.3077464224
    K  =J12/E12-1   <- as written in K12  (pattern 9 of 9 in this row)  fmt 0%
        values: K=0.1338511709
[13] A="Togo"
    B  entered values: B=0.07  fmt 0%
    C  =sumifs(Subnational!$E$7:$E$200,Subnational!$B$7:$B$200,$A13)   <- as written in C13  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=7033793.1
    D  =sumifs(Subnational!$J$7:$J$200,Subnational!$B$7:$B$200,A13)   <- as written in D13  (pattern 2 of 9 in this row)  fmt #,##0
        values: D=2506267.191
    E  =D13/C13   <- as written in E13  (pattern 3 of 9 in this row)  fmt #,##0.00
        values: E=0.3563180144
    F  =sumifs(Subnational!$O$7:$O$200,Subnational!$B$7:$B$200,A13)   <- as written in F13  (pattern 4 of 9 in this row)  fmt #,##0
        values: F=3203760.209
    G  =F13/C13   <- as written in G13  (pattern 5 of 9 in this row)  fmt #,##0.00
        values: G=0.4554811556
    H  =G13/E13-1   <- as written in H13  (pattern 6 of 9 in this row)  fmt 0%
        values: H=0.2782995445
    I  =sumifs(Subnational!$T$7:$T$200,Subnational!$B$7:$B$200,$A13)   <- as written in I13  (pattern 7 of 9 in this row)  fmt #,##0
        values: I=2969334.032
    J  =I13/C13   <- as written in J13  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: J=0.4221525981
    K  =J13/E13-1   <- as written in K13  (pattern 9 of 9 in this row)  fmt 0%
        values: K=0.1847635567
[14] A="PNG" | B:K="excluded"
[16] A="Weighted average"
    C:K  =SUMPRODUCT(C8:C13,$B$8:$B$13)/sum($B$8:$B$13)   <- as written in C16  fmt #,##0
        values: C=30847925.11, D=6876429.013, E=0.2248493407, F=8808182.665, G=0.2898743477, H=0.2944234151, I=8161211.309, J=0.2684480273, K=0.1983717053
[18] A="Sense check"
[20] A="This sense check uses data from the Global Burden of Disease to estimate what year malaria levels would return to in the absence of a net distribution"
[22] A="Malaria incidence"
    C:AB  entered values: C=1990, D=1991, E=1992, F=1993, G=1994, H=1995, I=1996, J=1997, K=1998, L=1999, M=2000, N=2001, O=2002, P=2003, Q=2004, R=2005, S=2006, T=2007, U=2008, V=2009, W=2010, X=2011, Y=2012, Z=2013, AA=2014, AB=2015
[23] A="Sub-Saharan Africa"
    C:AB  =sumifs('GBD malaria incidence'!$G$2:$G$190,'GBD malaria incidence'!$A$2:$A$190,$A23,'GBD malaria incidence'!$B$2:$B$190,C$22)/100000   <- as written in C23  fmt 0.00
        values: C=0.2884354, D=0.2888006, E=0.2891392, F=0.2894878, G=0.2898784, H=0.2903358, I=0.2914275, J=0.2924622, K=0.2935356, L=0.29463, M=0.2957465, N=0.293895, O=0.2927022, P=0.2920304, Q=0.2919128, R=0.2923562, S=0.2782406, T=0.2664435, U=0.2563389, V=0.2475038, W=0.2395972, X=0.2307463, Y=0.2224747, Z=0.2147546, AA=0.2075594, AB=0.2008828
[24] A="Democratic Republic of the Congo"
    C:AB  =sumifs('GBD malaria incidence'!$G$2:$G$190,'GBD malaria incidence'!$A$2:$A$190,$A24,'GBD malaria incidence'!$B$2:$B$190,C$22)/100000   <- as written in C24  fmt 0.00
        values: C=0.4609167, D=0.4602986, E=0.4595482, F=0.4590135, G=0.4588655, H=0.4591025, I=0.4599511, J=0.460791, K=0.46149, L=0.4618966, M=0.4620178, N=0.4672472, O=0.4723703, P=0.4775015, Q=0.4827436, R=0.488046, S=0.4746937, T=0.4614783, U=0.4484229, V=0.4356119, W=0.4229993, X=0.3957479, Y=0.3703191, Z=0.3467321, AA=0.3249287, AB=0.3046845
[25] A="Zambia"
    C:AB  =sumifs('GBD malaria incidence'!$G$2:$G$190,'GBD malaria incidence'!$A$2:$A$190,$A25,'GBD malaria incidence'!$B$2:$B$190,C$22)/100000   <- as written in C25  fmt 0.00
        values: C=0.3242057, D=0.3255976, E=0.3265785, F=0.3273701, G=0.3281074, H=0.328784, I=0.3300619, J=0.3314082, K=0.3328674, L=0.3344609, M=0.336198, N=0.3138491, O=0.2931248, P=0.2739705, Q=0.2561855, R=0.2396314, S=0.2201606, T=0.2023111, U=0.185916, V=0.1708711, W=0.1570471, X=0.1619211, Y=0.1668976, Z=0.1719999, AA=0.1772432, AB=0.1826236
[26] A="Uganda"
    C:AB  =sumifs('GBD malaria incidence'!$G$2:$G$190,'GBD malaria incidence'!$A$2:$A$190,$A26,'GBD malaria incidence'!$B$2:$B$190,C$22)/100000   <- as written in C26  fmt 0.00
        values: C=0.466755, D=0.4677283, E=0.4684344, F=0.4689084, G=0.4691835, H=0.4693621, I=0.4703129, J=0.4711309, K=0.4718905, L=0.4726684, M=0.473402, N=0.468104, O=0.4628128, P=0.4575286, Q=0.4522012, R=0.4468077, S=0.4387495, T=0.430689, U=0.4226095, V=0.4146077, W=0.4066188, X=0.3581901, Y=0.3159222, Z=0.2790125, AA=0.2467179, AB=0.2184335
[27] A="Malawi"
    C:AB  =sumifs('GBD malaria incidence'!$G$2:$G$190,'GBD malaria incidence'!$A$2:$A$190,$A27,'GBD malaria incidence'!$B$2:$B$190,C$22)/100000   <- as written in C27  fmt 0.00
        values: C=0.4010019, D=0.4068902, E=0.4122877, F=0.4167906, G=0.4198643, H=0.4212392, I=0.4179988, J=0.4145178, K=0.4112218, L=0.4082666, M=0.4057171, N=0.3870435, O=0.3691563, P=0.3521494, Q=0.3360079, R=0.3206091, S=0.3344929, T=0.3492501, U=0.3648441, V=0.3813518, W=0.3987907, X=0.3708485, Y=0.3450279, Z=0.3211436, AA=0.2989675, AB=0.278296
[28] A="Ghana"
    C:AB  =sumifs('GBD malaria incidence'!$G$2:$G$190,'GBD malaria incidence'!$A$2:$A$190,$A28,'GBD malaria incidence'!$B$2:$B$190,C$22)/100000   <- as written in C28  fmt 0.00
        values: C=0.4082575, D=0.40815, E=0.4074191, F=0.4063128, G=0.4050728, H=0.4037691, I=0.4034347, J=0.4029041, K=0.4023039, L=0.401863, M=0.4017499, N=0.3913964, O=0.381921, P=0.3731851, Q=0.3650401, R=0.3573265, S=0.3580838, T=0.3589672, U=0.3600191, V=0.3613481, W=0.3628798, X=0.3510793, Y=0.3394269, Z=0.3276356, AA=0.3156098, AB=0.3035199
[29] A="Togo"
    C:AB  =sumifs('GBD malaria incidence'!$G$2:$G$190,'GBD malaria incidence'!$A$2:$A$190,$A29,'GBD malaria incidence'!$B$2:$B$190,C$22)/100000   <- as written in C29  fmt 0.00
        values: C=0.4238654, D=0.4242218, E=0.4240825, F=0.4234058, G=0.4222223, H=0.4205622, I=0.419786, J=0.4188682, K=0.4179973, L=0.4173625, M=0.4170268, N=0.423463, O=0.4302271, P=0.4372597, Q=0.4444398, R=0.4516812, S=0.4392608, T=0.4271414, U=0.4152731, V=0.4036893, W=0.3923196, X=0.3867085, Y=0.3810049, Z=0.3753138, AA=0.369732, AB=0.3641869
[31] A="How much higher was malaria incidence than 2015?" | B="Weight"
[32] A="Sub-Saharan Africa"
    C:AB  =C23/$AB23-1   <- as written in C32  fmt 0.00%
        values: C=0.4358392057, D=0.4376571812, E=0.4393427411, F=0.4410780813, G=0.4430224987, H=0.4452994482, I=0.4507339603, J=0.4558847248, K=0.461228139, L=0.4666760917, M=0.4722340589, N=0.4630172419, O=0.4570794513, P=0.4537352128, Q=0.4531497968, R=0.455357054, S=0.3850892162, T=0.326362934, U=0.2760619625, V=0.2320805962, W=0.1927213281, X=0.148661309, Y=0.1074850609, Z=0.06905419478, AA=0.03323629499, AB=0
[33] A="Democratic Republic of the Congo"
    B  entered values: B=0.05  fmt 0%
    C:AB  =C24/$AB24-1   <- as written in C33  fmt 0.00%
        values: C=0.5127671411, D=0.5107384852, E=0.5082756097, F=0.5065206796, G=0.5060349312, H=0.506812785, I=0.5095979612, J=0.5123545832, K=0.5146487596, L=0.5159832548, M=0.5163810433, N=0.5335443713, O=0.5503588138, P=0.5671998411, Q=0.5844048516, R=0.6018077716, S=0.5579844068, T=0.5146103592, U=0.471761445, V=0.4297146721, W=0.3883190645, X=0.2988776915, Y=0.2154182441, Z=0.1380037383, AA=0.06644315677, AB=0
[34] A="Zambia"
    B  entered values: B=0.1  fmt 0%
    C:AB  =C25/$AB25-1   <- as written in C34  fmt 0.00%
        values: C=0.775267271, D=0.7828889585, E=0.7882601153, F=0.7925947139, G=0.7966319797, H=0.8003368677, I=0.8073343204, J=0.814706314, K=0.822696519, L=0.8314221163, M=0.8409340304, N=0.7185571854, O=0.6050762333, P=0.5001921986, Q=0.4028060995, R=0.3121600932, S=0.2055429857, T=0.1078037012, U=0.01802833807, V=-0.06435367609, W=-0.1400503549, X=-0.1133615809, Y=-0.08611154309, Z=-0.05817265677, AA=-0.0294616906, AB=0
[35] A="Uganda"
    B  entered values: B=0.44  fmt 0%
    C:AB  =C26/$AB26-1   <- as written in C35  fmt 0.00%
        values: C=1.136828829, D=1.141284647, E=1.14451721, F=1.146687207, G=1.147946629, H=1.148764269, I=1.153117081, J=1.156861928, K=1.160339417, L=1.163900684, M=1.167259143, N=1.143004622, O=1.118781231, P=1.094589887, Q=1.07020077, R=1.045509045, S=1.008618184, T=0.9717167925, U=0.9347284185, V=0.8980957591, W=0.8615221566, X=0.6398130323, Y=0.446308373, Z=0.2773338339, AA=0.1294874641, AB=0
[36] A="Malawi"
    B  entered values: B=0.17  fmt 0%
    C:AB  =C27/$AB27-1   <- as written in C36  fmt 0.00%
        values: C=0.4409186621, D=0.462077069, E=0.481471886, F=0.4976521402, G=0.5086968551, H=0.5136372783, I=0.5019935608, J=0.4894852962, K=0.4776417915, L=0.4670228821, M=0.4578617731, N=0.3907619944, O=0.326487984, P=0.2653771524, Q=0.2073759594, R=0.1520435076, S=0.2019321154, T=0.2549591083, U=0.3109929715, V=0.3703100296, W=0.4329731653, X=0.3325685601, Y=0.2397874925, Z=0.1539641245, AA=0.07427882542, AB=0
[37] A="Ghana"
    B  entered values: B=0.1  fmt 0%
    C:AB  =C28/$AB28-1   <- as written in C37  fmt 0.00%
        values: C=0.3450765502, D=0.3447223724, E=0.3423142931, F=0.338669392, G=0.3345839927, H=0.3302887224, I=0.3291869825, J=0.3274388269, K=0.3254613618, L=0.3240087388, M=0.3236361108, N=0.2895246737, O=0.2583062923, P=0.2295243244, Q=0.2026891812, R=0.1772753615, S=0.1797704203, T=0.1826809379, U=0.1861466085, V=0.1905252341, W=0.1955716907, X=0.1566928561, Y=0.1183019631, Z=0.07945343946, AA=0.03983231413, AB=0
[38] A="Togo"
    B  entered values: B=0.07  fmt 0%
    C:AB  =C29/$AB29-1   <- as written in C38  fmt 0.00%
        values: C=0.1638677833, D=0.1648464017, E=0.1644639058, F=0.1626057939, G=0.1593560889, H=0.1547977151, I=0.1526663919, J=0.1501462573, K=0.1477549028, L=0.1460118417, M=0.1450900623, N=0.1627628561, O=0.1813360118, P=0.2006464263, Q=0.2203618527, R=0.2402455992, S=0.2061411325, T=0.1728631645, U=0.1402746776, V=0.1084673831, W=0.0772479735, X=0.06184077461, Y=0.04617958526, Z=0.03055271895, AA=0.01522597326, AB=0
[40] A="Weighted average"
    C:AB  =SUMPRODUCT($B$33:$B$38,C33:C38)/sum($B$33:$B$38)   <- as written in C40  fmt 0.00%
        values: C=0.7788218724, D=0.7855437118, E=0.7907757933, F=0.7946000914, G=0.7969389808, H=0.7978641442, I=0.7984183838, J=0.798466914, K=0.7985371153, L=0.7990035139, M=0.7998525752, N=0.7615380397, O=0.7250714118, P=0.6904414626, Q=0.6573519919, R=0.6255080668, S=0.6010547318, T=0.5782557425, U=0.5569614018, V=0.5374305863, W=0.5194092817, X=0.3888819954, Y=0.2735076162, Z=0.1713631651, AA=0.08067411061, AB=0
[42] A="Conclusion:" | B="The main model concludes that, in the absence of a net distribution, malaria would return to 2013 levels"
```
