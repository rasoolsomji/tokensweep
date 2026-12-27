# Helen Keller International

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Vitamin A supplementation (VAS) - Helen Keller International" | B="Burkina Faso" | C="Cameroon" | D="Côte d'Ivoire" | E="DRC" | F="Guinea" | G="Kenya" | H="Madagascar" | I="Mali" | J="Niger" | K="Adamawa" [note] | L="Akwa Ibom" [note] | M="Benue" [note] | N="Ekiti" [note] | O="Nasarawa" [note] | P="Taraba" [note] | Q="Anambra" [note] | R="Delta" [note] | S="Ebonyi" [note] | T="Edo" [note] | U="Imo" [note] | V="Kogi" [note] | W="Ogun" [note] | X="Osun" [note] | Y="Rivers" [note]
[5] A="Funding allocation"
[7] A="Percentage of total program costs covered by Helen Keller International" [note]
    B:G,I:Y  entered values: B=0.4310638, C=0.6403403, D=0.4659904, E=0.4659904, F=0.5527665, G=0.4659904, I=0.4324667, J=0.3616872, K=0.4659904, L=0.4659904, M=0.4659904, N=0.4659904, O=0.4659904, P=0.4659904, Q=0.4659904, R=0.4659904, S=0.4659904, T=0.4659904, U=0.4659904, V=0.4659904, W=0.4659904, X=0.4659904, Y=0.4659904  fmt 0%
    H  =SUM(0.4659904,0.1323195)   <- as written in H7  fmt 0%
        values: H=0.5983099
[8] A="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" [note]
    B:Y  entered values: B=0.0642112, C=0.0596597, D=0.0697078, E=0.0697078, F=0.0486625, G=0.0697078, H=0.0697078, I=0.0845829, J=0.078881, K=0.0697078, L=0.0697078, M=0.0697078, N=0.0697078, O=0.0697078, P=0.0697078, Q=0.0697078, R=0.0697078, S=0.0697078, T=0.0697078, U=0.0697078, V=0.0697078, W=0.0697078, X=0.0697078, Y=0.0697078  fmt 0%
[9] A="Percentage of total program costs covered by other philanthropic actors" [note]
    B:Y  entered values: B=0.0565391, C=0, D=0.1323195, E=0.1323195, F=0.098571, G=0.1323195, H=0, I=0.1829504, J=0.2594317, K=0.1323195, L=0.1323195, M=0.1323195, N=0.1323195, O=0.1323195, P=0.1323195, Q=0.1323195, R=0.1323195, S=0.1323195, T=0.1323195, U=0.1323195, V=0.1323195, W=0.1323195, X=0.1323195, Y=0.1323195  fmt 0%
[10] A="Government financial costs as a percentage of total costs" [note]
    B:Y  entered values: B=0.1481859, C=0, D=0.0319823, E=0.0319823, F=0, G=0.0319823, H=0.0319823, I=0, J=0, K=0.0319823, L=0.0319823, M=0.0319823, N=0.0319823, O=0.0319823, P=0.0319823, Q=0.0319823, R=0.0319823, S=0.0319823, T=0.0319823, U=0.0319823, V=0.0319823, W=0.0319823, X=0.0319823, Y=0.0319823  fmt 0%
[11] A="In-kind government costs as a percentage of total costs" [note]
    B:Y  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3, V=0.3, W=0.3, X=0.3, Y=0.3  fmt 0%
[13] A="Number of children covered with VAS with a hypothetical donation"
[15] A="Donation to Helen Keller International (arbitrary size)" [note]
    B:Y  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000, V=100000, W=100000, X=100000, Y=100000  fmt "$"#,##0
[16] A="Total amount spent on hypothetical program by all contributors" [note]
    B:Y  =B15/B7   <- as written in B16  fmt "$"#,##0
        values: B=231984.2214, C=156166.9631, D=214596.6956, E=214596.6956, F=180908.2135, G=214596.6956, H=167137.465, I=231231.6763, J=276481.9988, K=214596.6956, L=214596.6956, M=214596.6956, N=214596.6956, O=214596.6956, P=214596.6956, Q=214596.6956, R=214596.6956, S=214596.6956, T=214596.6956, U=214596.6956, V=214596.6956, W=214596.6956, X=214596.6956, Y=214596.6956
[17] A="Cost per child covered per supplementation round" [note]
    B:Y  entered values: B=1.05602, C=1.13658, D=1.01732, E=1.01732, F=1.39344, G=1.01732, H=1.01732, I=0.80168, J=0.85963, K=1.01732, L=1.01732, M=1.01732, N=1.01732, O=1.01732, P=1.01732, Q=1.01732, R=1.01732, S=1.01732, T=1.01732, U=1.01732, V=1.01732, W=1.01732, X=1.01732, Y=1.01732  fmt "$"#,##0.00
[18] A="Supplementation rounds per year" [note]
    B:Y  entered values: B=2, C=2, D=2, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2, M=2, N=2, O=2, P=2, Q=2, R=2, S=2, T=2, U=2, V=2, W=2, X=2, Y=2
[19] A="Cost per child covered per year"
    B:Y  =B17*B18   <- as written in B19  fmt "$"#,##0.00
        values: B=2.11204, C=2.27316, D=2.03464, E=2.03464, F=2.78688, G=2.03464, H=2.03464, I=1.60336, J=1.71926, K=2.03464, L=2.03464, M=2.03464, N=2.03464, O=2.03464, P=2.03464, Q=2.03464, R=2.03464, S=2.03464, T=2.03464, U=2.03464, V=2.03464, W=2.03464, X=2.03464, Y=2.03464
[20] A="Total number of children covered in one year"
    B:Y  =B16/B19   <- as written in B20  fmt #,##0
        values: B=109838.9336, C=68700.38321, D=105471.58, E=105471.58, F=64914.24586, G=105471.58, H=82145.96442, I=144216.9421, J=160814.5358, K=105471.58, L=105471.58, M=105471.58, N=105471.58, O=105471.58, P=105471.58, Q=105471.58, R=105471.58, S=105471.58, T=105471.58, U=105471.58, V=105471.58, W=105471.58, X=105471.58, Y=105471.58
[22] A="Meta-analysis finding on relative rate of mortality reduction"
[24] A="Relative risk of all-cause mortality for children aged 6- to 59-months participating in VAS programs" [note]
    B:Y  entered values: B=0.76, C=0.76, D=0.76, E=0.76, F=0.76, G=0.76, H=0.76, I=0.76, J=0.76, K=0.76, L=0.76, M=0.76, N=0.76, O=0.76, P=0.76, Q=0.76, R=0.76, S=0.76, T=0.76, U=0.76, V=0.76, W=0.76, X=0.76, Y=0.76  fmt #,##0.00
[25] A="Corresponding reduction in all-cause mortality rates"
    B:Y  =1-B24   <- as written in B25  fmt 0%
        values: B=0.24, C=0.24, D=0.24, E=0.24, F=0.24, G=0.24, H=0.24, I=0.24, J=0.24, K=0.24, L=0.24, M=0.24, N=0.24, O=0.24, P=0.24, Q=0.24, R=0.24, S=0.24, T=0.24, U=0.24, V=0.24, W=0.24, X=0.24, Y=0.24
[26] A="Estimated coverage in RCTs included in meta-analysis" [note]
    B:Y  entered values: B=0.873, C=0.873, D=0.873, E=0.873, F=0.873, G=0.873, H=0.873, I=0.873, J=0.873, K=0.873, L=0.873, M=0.873, N=0.873, O=0.873, P=0.873, Q=0.873, R=0.873, S=0.873, T=0.873, U=0.873, V=0.873, W=0.873, X=0.873, Y=0.873  fmt 0%
[27] A="Reduction in all-cause mortality rates for all children treated"
    B:Y  =B25/B26   <- as written in B27  fmt 0%
        values: B=0.2749140893, C=0.2749140893, D=0.2749140893, E=0.2749140893, F=0.2749140893, G=0.2749140893, H=0.2749140893, I=0.2749140893, J=0.2749140893, K=0.2749140893, L=0.2749140893, M=0.2749140893, N=0.2749140893, O=0.2749140893, P=0.2749140893, Q=0.2749140893, R=0.2749140893, S=0.2749140893, T=0.2749140893, U=0.2749140893, V=0.2749140893, W=0.2749140893, X=0.2749140893, Y=0.2749140893
[29] A="Mortality reduction with hypothetical donation"
[31] A="Baseline deaths per 1,000 child-years for children aged 6- to 59-months" [note]
    B:Y  entered values: B=17.79775942, C=8.506840401, D=8.926637872, E=7.366092784, F=14.6682267, G=4.011194849, H=6.71765, I=17.92903545, J=19.4057951, K=16.21054, L=6.562068, M=10.246978, N=7.688376, O=10.200401, P=17.620644, Q=4.689651, R=8.66141, S=10.585206, T=6.609755, U=4.592602, V=5.605856, W=6.811285, X=4.212173, Y=8.974542  fmt 0.0
[32] A="Expected number of deaths in hypothetical cohort of children over one year in absence of VAS program"
    B:Y  =(B31/1000)*B20   <- as written in B32  fmt #,##0
        values: B=1954.886916, C=584.4231954, D=941.5066005, E=776.9134445, F=952.1768742, G=423.0670585, H=551.8278379, I=2585.670669, J=3120.733931, K=1709.751267, L=692.1116801, M=1080.76496, N=810.9051644, O=1075.85241, P=1858.477163, Q=494.6249007, R=913.5325978, S=1116.438402, T=697.1413033, U=484.3889893, V=591.2584896, W=718.3969909, X=444.2645416, Y=946.5591246
[33] A="Expected deaths averted in cohort due to program (before internal and external validity adjustments)"
    B:Y  =B32*B27   <- as written in B33  fmt #,##0
        values: B=537.4259562, C=160.6661706, D=258.8334297, E=213.5844521, F=261.7668383, G=116.3070951, H=151.7052475, I=710.8372972, J=857.9337268, K=470.0347125, L=190.2712523, M=297.1175148, N=222.9292548, O=295.7669856, P=510.921557, Q=135.9793541, R=251.1429822, S=306.9246465, T=191.6539666, U=133.1653579, V=162.5452892, W=197.4974545, X=122.1345819, Y=260.2224398
[34] A="Internal validity adjustment — VAS" [note]
    B:Y  entered values: B=0.74, C=0.74, D=0.74, E=0.74, F=0.74, G=0.74, H=0.74, I=0.74, J=0.74, K=0.74, L=0.74, M=0.74, N=0.74, O=0.74, P=0.74, Q=0.74, R=0.74, S=0.74, T=0.74, U=0.74, V=0.74, W=0.74, X=0.74, Y=0.74  fmt 0%
[35] A="External validity adjustment — VAS" [note]
    B:Y  entered values: B=0.3098991, C=0.5276471, D=0.2588961, E=0.4797533, F=0.2903675, G=0.5091372, H=0.5859586, I=0.3553914, J=0.5735185, K=0.2968177, L=0.1618005, M=0.2151149, N=0.1808346, O=0.2683791, P=0.3656329, Q=0.1256344, R=0.143036, S=0.2902473, T=0.1404058, U=0.1702309, V=0.1795485, W=0.1702742, X=0.1406908, Y=0.1997459  fmt 0%
[36] A="Additional adjustment for baseline mortality rate and VAD prevalence estimates in Kenya" [note]
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0.4147102897, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt 0%
[37] A="External validity adjustment (after additional adjustment)"
    B:Y  =B35*(1-B36)   <- as written in B37  fmt 0%
        values: B=0.3098991, C=0.5276471, D=0.2588961, E=0.4797533, F=0.2903675, G=0.2979927643, H=0.5859586, I=0.3553914, J=0.5735185, K=0.2968177, L=0.1618005, M=0.2151149, N=0.1808346, O=0.2683791, P=0.3656329, Q=0.1256344, R=0.143036, S=0.2902473, T=0.1404058, U=0.1702309, V=0.1795485, W=0.1702742, X=0.1406908, Y=0.1997459
[38] A="Expected deaths averted in cohort due to program (after internal and external validity adjustments)"
    B:F,I:Y  =B33*B34*B35   <- as written in B38  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=123.2453869, C=62.73352884, D=49.58811447, E=75.82620583, F=56.24635098, I=186.9428421, J=364.1102394, K=103.2408205, L=22.78162798, M=47.29665931, N=29.83185874, O=58.73948129, P=138.2392006, Q=12.64192658, R=26.58264083, S=65.92219696, T=19.91290309, U=16.77495545, V=21.59672452, W=24.88525359, X=12.7155769, Y=38.46399042
    G:H  =G33*G34*G37   <- as written in G38  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=25.64741786, H=65.7808159
[39] A="Value assigned to averting the death of a 6- to 59-month-old child (VAS)" [note]
    B:Y  =index('Moral weights and discount rate'!$A$1:$V$39, match($A39, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B39  fmt #,##0
        values: B=118.7325895, C=118.7325895, D=118.7325895, E=118.7325895, F=118.7325895, G=118.7325895, H=118.7325895, I=118.7325895, J=118.7325895, K=118.7325895, L=118.7325895, M=118.7325895, N=118.7325895, O=118.7325895, P=118.7325895, Q=118.7325895, R=118.7325895, S=118.7325895, T=118.7325895, U=118.7325895, V=118.7325895, W=118.7325895, X=118.7325895, Y=118.7325895
[40] A="Total units of value from mortality reduction" [note]
    B:Y  =B38*B39   <- as written in B40  fmt #,##0
        values: B=14633.24394, C=7448.51433, D=5887.725242, E=9003.041774, F=6678.274905, G=3045.184337, H=7810.326614, I=22196.20773, J=43231.75161, K=12258.04996, L=2704.921684, M=5615.654837, N=3542.01384, O=6974.290722, P=16413.49826, Q=1501.00868, R=3156.225782, S=7827.113153, T=2364.310549, U=1991.733901, V=2564.235028, W=2954.690601, X=1509.753373, Y=4566.929187
[42] A="Development benefits"
[43] A="Units of value from development effects per treatment-year of VAS, compared to SMC (before internal and external adjustments)" [note]
    B:Y  entered values: B=0.4651162791, C=0.4651162791, D=0.4651162791, E=0.4651162791, F=0.4651162791, G=0.4651162791, H=0.4651162791, I=0.4651162791, J=0.4651162791, K=0.4651162791, L=0.4651162791, M=0.4651162791, N=0.4651162791, O=0.4651162791, P=0.4651162791, Q=0.4651162791, R=0.4651162791, S=0.4651162791, T=0.4651162791, U=0.4651162791, V=0.4651162791, W=0.4651162791, X=0.4651162791, Y=0.4651162791  fmt 0%
[44] A="Units of value from development effects per treatment-year of SMC, average across contexts" [note]
    B:Y  =AVERAGE('Malaria Consortium'!117:117)   <- as written in B44  fmt #,##0.00
        values: B=0.09034497921, C=0.09034497921, D=0.09034497921, E=0.09034497921, F=0.09034497921, G=0.09034497921, H=0.09034497921, I=0.09034497921, J=0.09034497921, K=0.09034497921, L=0.09034497921, M=0.09034497921, N=0.09034497921, O=0.09034497921, P=0.09034497921, Q=0.09034497921, R=0.09034497921, S=0.09034497921, T=0.09034497921, U=0.09034497921, V=0.09034497921, W=0.09034497921, X=0.09034497921, Y=0.09034497921
[45] A="Units of value from development effects per treatment-year of VAS (before internal and external validity adjustments)" [note]
    B:Y  =B43*B44   <- as written in B45  fmt #,##0.00
        values: B=0.04202092056, C=0.04202092056, D=0.04202092056, E=0.04202092056, F=0.04202092056, G=0.04202092056, H=0.04202092056, I=0.04202092056, J=0.04202092056, K=0.04202092056, L=0.04202092056, M=0.04202092056, N=0.04202092056, O=0.04202092056, P=0.04202092056, Q=0.04202092056, R=0.04202092056, S=0.04202092056, T=0.04202092056, U=0.04202092056, V=0.04202092056, W=0.04202092056, X=0.04202092056, Y=0.04202092056
[47] A="Units of value from development benefits"
    B:Y  =B45*B20*B34*B37   <- as written in B47  fmt #,##0
        values: B=1058.458671, C=1127.197449, D=849.0988299, E=1573.441878, F=586.1183301, G=977.3237506, H=1496.754069, I=1593.751033, J=2867.939695, K=973.4699046, L=530.6554067, M=705.5100864, N=593.0813452, O=880.2001258, P=1199.162396, Q=412.041827, R=469.1136724, S=951.9210325, T=460.487433, U=558.3045013, V=588.8633365, W=558.4465119, X=461.4221445, Y=655.1045379
[49] A="Initial results"
[50] A="Initial cost per life saved estimate"
    B:Y  =B16/B38   <- as written in B50  fmt "$"#,##0
        values: B=1882.295372, C=2489.369975, D=4327.58329, E=2830.112534, F=3216.354667, G=8367.185218, H=2540.823837, I=1236.9111, J=759.3359617, K=2078.603159, L=9419.726096, M=4537.248479, N=7193.540885, O=3653.363817, P=1552.357758, Q=16974.99935, R=8072.813267, S=3255.302545, T=10776.76593, U=12792.68348, V=9936.539004, W=8623.44821, X=16876.67789, Y=5579.158408
[51] A="Total units of value generated"
    B:Y  =sum(B40,B47)   <- as written in B51  fmt #,##0
        values: B=15691.70261, C=8575.711779, D=6736.824072, E=10576.48365, F=7264.393235, G=4022.508088, H=9307.080683, I=23789.95877, J=46099.6913, K=13231.51987, L=3235.57709, M=6321.164924, N=4135.095185, O=7854.490847, P=17612.66066, Q=1913.050507, R=3625.339455, S=8779.034186, T=2824.797982, U=2550.038402, V=3153.098365, W=3513.137113, X=1971.175518, Y=5222.033725
[52] A="Units of value generated per dollar spent"
    B:Y  =B51/B16   <- as written in B52  fmt #,##0.000
        values: B=0.06764124954, C=0.05491373853, D=0.03139295344, E=0.04928539847, F=0.04015513223, G=0.01874450153, H=0.05568518513, I=0.1028836496, J=0.1667366827, K=0.06165761236, L=0.01507747863, M=0.02945602171, N=0.01926914659, O=0.03660117332, P=0.08207330786, Q=0.008914631709, R=0.01689373383, S=0.04090945652, T=0.01316328742, U=0.01188293415, V=0.01469313568, W=0.01637088168, X=0.00918548868, Y=0.02433417584
[54] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:Y  =B52/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B54  fmt #,##0.0
        values: B=20.16412734, C=16.37000535, D=9.358365127, E=14.69217464, F=11.97040571, G=5.587810964, H=16.59997667, I=30.67002793, J=49.70487277, K=18.38038114, L=4.494656753, M=8.780958023, N=5.744209758, O=10.91095633, P=24.46638172, Q=2.657487409, R=5.036089701, S=12.1952728, T=3.924028688, U=3.542350253, V=4.380082582, W=4.880225384, X=2.738230957, Y=7.254115259
[56] A="Percent of total units of value generated from mortality reduction"
    B:Y  =B40/B51   <- as written in B56  fmt 0%
        values: B=0.9325466014, C=0.8685593129, D=0.873961555, E=0.8512320418, F=0.9193162717, G=0.7570362248, H=0.8391811439, I=0.9330074067, J=0.9377883102, K=0.9264279603, L=0.8359935826, M=0.8883892297, N=0.8565737138, O=0.8879367049, P=0.9319147505, Q=0.7846152909, R=0.870601449, S=0.8915688204, T=0.8369839415, U=0.7810603554, V=0.8132429539, W=0.841040502, X=0.7659152418, Y=0.874549922
[57] A="Percent of total units of value generated from development benefits"
    B:Y  =B47/B51   <- as written in B57  fmt 0%
        values: B=0.06745339861, C=0.1314406871, D=0.126038445, E=0.1487679582, F=0.08068372831, G=0.2429637752, H=0.1608188561, I=0.06699259332, J=0.0622116898, K=0.07357203967, L=0.1640064174, M=0.1116107703, N=0.1434262862, O=0.1120632951, P=0.06808524952, Q=0.2153847091, R=0.129398551, S=0.1084311796, T=0.1630160585, U=0.2189396446, V=0.1867570461, W=0.158959498, X=0.2340847582, Y=0.125450078
[59] A="Supplemental charity-level adjustments — Helen Keller International" [note]
[61] A="Risk of wastage"
[62] A="Double treatment" [note]
    B:Y  entered values: B=0.25, C=0.25, D=0.25, E=0.25, F=0.25, G=0.25, H=0.44, I=0.25, J=0.25, K=0.25, L=0.25, M=0.25, N=0.25, O=0.25, P=0.25, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25  fmt 0%
[63] A="Ineffective goods" [note]
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt 0%
[64] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt 0%
[65] A="Total adjustment for risk of wastage"
    B:Y  =SUM(B62:B64)   <- as written in B65  fmt 0%
        values: B=0.25, C=0.25, D=0.25, E=0.25, F=0.25, G=0.25, H=0.44, I=0.25, J=0.25, K=0.25, L=0.25, M=0.25, N=0.25, O=0.25, P=0.25, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25
[67] A="Quality of monitoring and evaluation"
[68] A="Misappropriation without monitoring results" [note]
    B:Y  entered values: B=0.15, C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15, K=0.15, L=0.15, M=0.15, N=0.15, O=0.15, P=0.15, Q=0.15, R=0.15, S=0.15, T=0.15, U=0.15, V=0.15, W=0.15, X=0.15, Y=0.15  fmt 0%
[69] A="False monitoring results" [note]
    B:Y  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02, P=0.02, Q=0.02, R=0.02, S=0.02, T=0.02, U=0.02, V=0.02, W=0.02, X=0.02, Y=0.02  fmt 0%
[70] A="Total adjustment for quality of monitoring and evaluation"
    B:Y  =sum(B67:B69)   <- as written in B70  fmt 0%
        values: B=0.17, C=0.17, D=0.17, E=0.17, F=0.17, G=0.17, H=0.17, I=0.17, J=0.17, K=0.17, L=0.17, M=0.17, N=0.17, O=0.17, P=0.17, Q=0.17, R=0.17, S=0.17, T=0.17, U=0.17, V=0.17, W=0.17, X=0.17, Y=0.17
[72] A="Confidence in funds being used for intended purpose"
[73] A="Change of priorities" [note]
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt 0%
[74] A="Non-funding bottlenecks" [note]
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt 0%
[75] A="Within-org fungibility" [note]
    B:Y  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, R=0.05, S=0.05, T=0.05, U=0.05, V=0.05, W=0.05, X=0.05, Y=0.05  fmt 0%
[76] A="Total adjustment for confidence in funds being used for intended purpose"
    B:Y  =sum(B73:B75)   <- as written in B76  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, R=0.05, S=0.05, T=0.05, U=0.05, V=0.05, W=0.05, X=0.05, Y=0.05
[78] A="Total adjustment factor"
    B:Y  =1-sum(B65,B70,B76)   <- as written in B78  fmt 0%
        values: B=0.53, C=0.53, D=0.53, E=0.53, F=0.53, G=0.53, H=0.34, I=0.53, J=0.53, K=0.53, L=0.53, M=0.53, N=0.53, O=0.53, P=0.53, Q=0.53, R=0.53, S=0.53, T=0.53, U=0.53, V=0.53, W=0.53, X=0.53, Y=0.53
[80] A="Results after supplemental charity-level adjustments"
[81] A="Expected deaths averted in cohort due to program"
    B:Y  =B38*B78   <- as written in B81  fmt #,##0
        values: B=65.32005506, C=33.24877028, D=26.28170067, E=40.18788909, F=29.81056602, G=13.59313146, H=22.36547741, I=99.07970629, J=192.9784269, K=54.71763486, L=12.07426283, M=25.06722944, N=15.81088513, O=31.13192508, P=73.26677632, Q=6.700221088, R=14.08879964, S=34.93876439, T=10.55383864, U=8.890726391, V=11.446264, W=13.1891844, X=6.739255759, Y=20.38591492
[82] A="Cost per death averted, after supplemental charity-level adjustments"
    B:Y  =B16/B81   <- as written in B82  fmt "$"#,##0
        values: B=3551.500702, C=4696.924481, D=8165.25149, E=5339.834971, F=6068.593712, G=15787.14192, H=7473.011285, I=2333.794528, J=1432.709362, K=3921.892752, L=17773.06811, M=8560.846187, N=13572.71865, O=6893.139277, P=2928.976902, Q=32028.30067, R=15231.72315, S=6142.080274, T=20333.52062, U=24137.13865, V=18748.1868, W=16270.657, X=31842.78847, Y=10526.71398
[84] A="Total units of value generated"
    B:Y  =sum(B40,B47)*B78   <- as written in B84  fmt #,##0
        values: B=8316.602382, C=4545.127243, D=3570.516758, E=5605.536335, F=3850.128415, G=2131.929287, H=3164.407432, I=12608.67815, J=24432.83639, K=7012.70553, L=1714.855858, M=3350.21741, N=2191.600448, O=4162.880149, P=9334.71015, Q=1013.916769, R=1921.429911, S=4652.888119, T=1497.14293, U=1351.520353, V=1671.142133, W=1861.96267, X=1044.723024, Y=2767.677874
[85] A="Units of value generated per dollar spent"
    B:Y  =B84/B16   <- as written in B85  fmt #,##0.000
        values: B=0.03584986226, C=0.02910428142, D=0.01663826532, E=0.02612126119, F=0.02128222008, G=0.00993458581, H=0.01893296294, I=0.05452833429, J=0.08837044182, K=0.03267853455, L=0.007991063672, M=0.01561169151, N=0.01021264769, O=0.01939862186, P=0.04349885317, Q=0.004724754806, R=0.008953678928, S=0.02168201196, T=0.00697654233, U=0.006297955099, V=0.007787361911, W=0.008676567292, X=0.004868309001, Y=0.0128971132
[86] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:Y  =B85/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B86  fmt #,##0.0
        values: B=10.68698749, C=8.676102834, D=4.959933517, E=7.786852558, F=6.344315027, G=2.961539811, H=5.643992067, I=16.2551148, J=26.34358257, K=9.741602004, L=2.382168079, M=4.653907752, N=3.044431172, O=5.782806854, P=12.96718231, Q=1.408468327, R=2.669127542, S=6.463494585, T=2.079735205, U=1.877445634, V=2.321443769, W=2.586519453, X=1.451262407, Y=3.844681087
[88] A="Supplemental intervention-level adjustments — VAS" [note]
[89] A="Outcomes included in our core model (above)"
[90]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="HKI",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A90; the stored result is all the export keeps
        values: A=Mortality effects
[91] A="Development effects"
[93] A="Supplemental intervention-level adjustments"
[94]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="HKI",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A94; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Short-term consequences of reduced infec…
    B:Y  =iferror(if(isblank($A94),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A94)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B94  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06, O=0.06, P=0.06, Q=0.06, R=0.06, S=0.06, T=0.06, U=0.06, V=0.06, W=0.06, X=0.06, Y=0.06
[95] A="Short-term anemia effects"
    B:Y  =iferror(if(isblank($A95),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A95)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B95  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09, O=0.09, P=0.09, Q=0.09, R=0.09, S=0.09, T=0.09, U=0.09, V=0.09, W=0.09, X=0.09, Y=0.09
[96] A="Investment of income increases"
    B:Y  =iferror(if(isblank($A96),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A96)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B96  fmt 0%
        values: B=0.03, C=0.03, D=0.03, E=0.03, F=0.03, G=0.03, H=0.03, I=0.03, J=0.03, K=0.03, L=0.03, M=0.03, N=0.03, O=0.03, P=0.03, Q=0.03, R=0.03, S=0.03, T=0.03, U=0.03, V=0.03, W=0.03, X=0.03, Y=0.03
[97] A="Vision benefits"
    B:Y  =iferror(if(isblank($A97),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A97)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B97  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09, O=0.09, P=0.09, Q=0.09, R=0.09, S=0.09, T=0.09, U=0.09, V=0.09, W=0.09, X=0.09, Y=0.09
[98] A="Benefits from other programs supported by our funding (e.g. deworming, immunizations)"
    B:Y  =iferror(if(isblank($A98),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A98)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B98  fmt 0%
        values: B=0.18, C=0.18, D=0.18, E=0.18, F=0.18, G=0.18, H=0.18, I=0.18, J=0.18, K=0.18, L=0.18, M=0.18, N=0.18, O=0.18, P=0.18, Q=0.18, R=0.18, S=0.18, T=0.18, U=0.18, V=0.18, W=0.18, X=0.18, Y=0.18
[99] A="Interaction between VAS and vaccines"
    B:Y  =iferror(if(isblank($A99),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A99)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B99  fmt 0%
        values: B=0.015, C=0.015, D=0.015, E=0.015, F=0.015, G=0.015, H=0.015, I=0.015, J=0.015, K=0.015, L=0.015, M=0.015, N=0.015, O=0.015, P=0.015, Q=0.015, R=0.015, S=0.015, T=0.015, U=0.015, V=0.015, W=0.015, X=0.015, Y=0.015
[100] A="Effect on fertility"
    B:Y  =iferror(if(isblank($A100),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A100)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B100  fmt 0%
        values: B=Not specified, C=Not specified, D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified, I=Not specified, J=Not specified, K=Not specified, L=Not specified, M=Not specified, N=Not specified, O=Not specified, P=Not specified, Q=Not specified, R=Not specified, S=Not specified, T=Not specified, U=Not specified, V=Not specified, W=Not specified, X=Not specified, Y=Not specified
[101] A="Treatment costs averted from prevention"
    B:Y  =iferror(if(isblank($A101),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A101)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B101  fmt 0%
        values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2, R=0.2, S=0.2, T=0.2, U=0.2, V=0.2, W=0.2, X=0.2, Y=0.2
[102] A="Marginal funding goes to lower priority areas"
    B:G,I:Y  =iferror(if(isblank($A102),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A102)*('Supplemental intervention-level'!$A:$A="HKI"),0))),"Not specified")   <- as written in B102  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
    H  entered values: H=0.17  fmt 0%
[104] A="Total adjustment factor"
    B:Y  =1+sum(B93:B102)   <- as written in B104  fmt 0%
        values: B=1.665, C=1.665, D=1.665, E=1.665, F=1.665, G=1.665, H=1.835, I=1.665, J=1.665, K=1.665, L=1.665, M=1.665, N=1.665, O=1.665, P=1.665, Q=1.665, R=1.665, S=1.665, T=1.665, U=1.665, V=1.665, W=1.665, X=1.665, Y=1.665
[106] A="Results after supplemental intervention-level adjustments"
[108] A="Total units of value generated, after supplemental intervention-level adjustments"
    B:Y  =B84*B104   <- as written in B108  fmt #,##0
        values: B=13847.14297, C=7567.63686, D=5944.910402, E=9333.217998, F=6410.46381, G=3549.662262, H=5806.687638, I=20993.44911, J=40680.67259, K=11676.15471, L=2855.235003, M=5578.111987, N=3649.014746, O=6931.195448, P=15542.2924, Q=1688.17142, R=3199.180802, S=7747.058717, T=2492.742979, U=2250.281388, V=2782.451652, W=3100.167845, X=1739.463836, Y=4608.18366
[109] A="Units of value generated per dollar spent, after supplemental intervention-level adjustments"
    B:Y  =B108/B16   <- as written in B109  fmt #,##0.000
        values: B=0.05969002066, C=0.04845862857, D=0.02770271176, E=0.04349189988, F=0.03543489644, G=0.01654108537, H=0.034741987, I=0.0907896766, J=0.1471367856, K=0.05440976003, L=0.01330512101, M=0.02599346636, N=0.01700405841, O=0.03229870539, P=0.07242559052, Q=0.007866716752, R=0.01490787542, S=0.03610054991, T=0.01161594298, U=0.01048609524, V=0.01296595758, W=0.01444648454, X=0.008105734486, Y=0.02147369347
[111] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:Y  =B109/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B111  fmt #,##0.0
        values: B=17.79383417, C=14.44571122, D=8.258289306, E=12.96510951, F=10.56328452, G=4.930963785, H=10.35672544, I=27.06476614, J=43.86206498, K=16.21976734, L=3.966309852, M=7.748756408, N=5.068977901, O=9.628373411, P=21.59035855, Q=2.345099764, R=4.444097357, S=10.76171848, T=3.462759116, U=3.12594698, V=3.865203875, W=4.30655489, X=2.416351908, Y=6.401394011
[113] A="Leverage/Funging adjustment" [note]
[115] A="Cost per treatment breakdown:"
[116] A="Helen Keller International"
    B:Y  =B7*B17   <- as written in B116  fmt "$"#,##0.00
        values: B=0.4552119941, C=0.7277979782, D=0.4740613537, E=0.4740613537, F=0.7702469518, G=0.4740613537, H=0.6086726275, I=0.3466999041, J=0.3109171677, K=0.4740613537, L=0.4740613537, M=0.4740613537, N=0.4740613537, O=0.4740613537, P=0.4740613537, Q=0.4740613537, R=0.4740613537, S=0.4740613537, T=0.4740613537, U=0.4740613537, V=0.4740613537, W=0.4740613537, X=0.4740613537, Y=0.4740613537
[117] A="Nutrition International (vitamin A capsule procurement)"
    B:Y  =B8*B$17   <- as written in B117  fmt "$"#,##0.00
        values: B=0.06780831142, C=0.06780802183, D=0.0709151391, E=0.0709151391, F=0.067808274, G=0.0709151391, H=0.0709151391, I=0.06780841927, J=0.06780847403, K=0.0709151391, L=0.0709151391, M=0.0709151391, N=0.0709151391, O=0.0709151391, P=0.0709151391, Q=0.0709151391, R=0.0709151391, S=0.0709151391, T=0.0709151391, U=0.0709151391, V=0.0709151391, W=0.0709151391, X=0.0709151391, Y=0.0709151391
[118] A="Other philanthropic actors"
    B:Y  =B9*B17   <- as written in B118  fmt "$"#,##0.00
        values: B=0.05970642038, C=0, D=0.1346112737, E=0.1346112737, F=0.1373527742, G=0.1346112737, H=0, I=0.1466676767, J=0.2230152723, K=0.1346112737, L=0.1346112737, M=0.1346112737, N=0.1346112737, O=0.1346112737, P=0.1346112737, Q=0.1346112737, R=0.1346112737, S=0.1346112737, T=0.1346112737, U=0.1346112737, V=0.1346112737, W=0.1346112737, X=0.1346112737, Y=0.1346112737
[119] A="Government financial"
    B:Y  =B10*B$17   <- as written in B119  fmt "$"#,##0.00
        values: B=0.1564872741, C=0, D=0.03253623344, E=0.03253623344, F=0, G=0.03253623344, H=0.03253623344, I=0, J=0, K=0.03253623344, L=0.03253623344, M=0.03253623344, N=0.03253623344, O=0.03253623344, P=0.03253623344, Q=0.03253623344, R=0.03253623344, S=0.03253623344, T=0.03253623344, U=0.03253623344, V=0.03253623344, W=0.03253623344, X=0.03253623344, Y=0.03253623344
[120] A="In-kind government"
    B:Y  =B11*B$17   <- as written in B120  fmt "$"#,##0.00
        values: B=0.316806, C=0.340974, D=0.305196, E=0.305196, F=0.418032, G=0.305196, H=0.305196, I=0.240504, J=0.257889, K=0.305196, L=0.305196, M=0.305196, N=0.305196, O=0.305196, P=0.305196, Q=0.305196, R=0.305196, S=0.305196, T=0.305196, U=0.305196, V=0.305196, W=0.305196, X=0.305196, Y=0.305196
[121] A="Total costs"
    B:Y  =sum(B116:B120)   <- as written in B121  fmt "$"#,##0.00
        values: B=1.05602, C=1.13658, D=1.01732, E=1.01732, F=1.39344, G=1.01732, H=1.01732, I=0.80168, J=0.859629914, K=1.01732, L=1.01732, M=1.01732, N=1.01732, O=1.01732, P=1.01732, Q=1.01732, R=1.01732, S=1.01732, T=1.01732, U=1.01732, V=1.01732, W=1.01732, X=1.01732, Y=1.01732
[122] A="CHECKSUM"
    B:Y  =B121-B17   <- as written in B122  fmt #,##0.00
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=-8.596299994e-08, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[124] A="Total expenditure attributable to different actors:"
[125] A="Helen Keller International"
    B:Y  =B7*B16   <- as written in B125  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000, V=100000, W=100000, X=100000, Y=100000
[126] A="Nutrition International (vitamin A capsule procurement)"
    B:Y  =B8*B$16   <- as written in B126  fmt "$"#,##0
        values: B=14895.98523, C=9316.874168, D=14959.06353, E=14959.06353, F=8803.44594, G=14959.06353, H=11650.78499, I=19558.24576, J=21809.17655, K=14959.06353, L=14959.06353, M=14959.06353, N=14959.06353, O=14959.06353, P=14959.06353, Q=14959.06353, R=14959.06353, S=14959.06353, T=14959.06353, U=14959.06353, V=14959.06353, W=14959.06353, X=14959.06353, Y=14959.06353
[127] A="Other philanthropic actors"
    B:Y  =B9*B$16   <- as written in B127  fmt "$"#,##0
        values: B=13116.17909, C=0, D=28395.32746, E=28395.32746, F=17832.30351, G=28395.32746, H=0, I=42303.92768, J=71728.19497, K=28395.32746, L=28395.32746, M=28395.32746, N=28395.32746, O=28395.32746, P=28395.32746, Q=28395.32746, R=28395.32746, S=28395.32746, T=28395.32746, U=28395.32746, V=28395.32746, W=28395.32746, X=28395.32746, Y=28395.32746
[128] A="Government financial"
    B:Y  =B10*B$16   <- as written in B128  fmt "$"#,##0
        values: B=34376.79063, C=0, D=6863.295896, E=6863.295896, F=0, G=6863.295896, H=5345.440548, I=0, J=0, K=6863.295896, L=6863.295896, M=6863.295896, N=6863.295896, O=6863.295896, P=6863.295896, Q=6863.295896, R=6863.295896, S=6863.295896, T=6863.295896, U=6863.295896, V=6863.295896, W=6863.295896, X=6863.295896, Y=6863.295896
[129] A="In-kind government"
    B:Y  =B11*B$16   <- as written in B129  fmt "$"#,##0
        values: B=69595.26641, C=46850.08893, D=64379.00867, E=64379.00867, F=54272.46405, G=64379.00867, H=50141.23951, I=69369.5029, J=82944.59964, K=64379.00867, L=64379.00867, M=64379.00867, N=64379.00867, O=64379.00867, P=64379.00867, Q=64379.00867, R=64379.00867, S=64379.00867, T=64379.00867, U=64379.00867, V=64379.00867, W=64379.00867, X=64379.00867, Y=64379.00867
[130] A="Total expenditure"
    B:Y  =sum(B125:B129)   <- as written in B130  fmt "$"#,##0
        values: B=231984.2214, C=156166.9631, D=214596.6956, E=214596.6956, F=180908.2135, G=214596.6956, H=167137.465, I=231231.6763, J=276481.9712, K=214596.6956, L=214596.6956, M=214596.6956, N=214596.6956, O=214596.6956, P=214596.6956, Q=214596.6956, R=214596.6956, S=214596.6956, T=214596.6956, U=214596.6956, V=214596.6956, W=214596.6956, X=214596.6956, Y=214596.6956
[132] A="Upstream / downstream expenditure"
[133] A="Expenditure causally upstream of our donation" [note]
    B:Y  =sum(B125,B127:B128)   <- as written in B133  fmt "$"#,##0
        values: B=147492.9697, C=100000, D=135258.6234, E=135258.6234, F=117832.3035, G=135258.6234, H=105345.4405, I=142303.9277, J=171728.195, K=135258.6234, L=135258.6234, M=135258.6234, N=135258.6234, O=135258.6234, P=135258.6234, Q=135258.6234, R=135258.6234, S=135258.6234, T=135258.6234, U=135258.6234, V=135258.6234, W=135258.6234, X=135258.6234, Y=135258.6234
[134] A="Expenditure causally downstream of our donation" [note]
    B:Y  =sum(B126,B129)   <- as written in B134  fmt "$"#,##0
        values: B=84491.25164, C=56166.9631, D=79338.0722, E=79338.0722, F=63075.90999, G=79338.0722, H=61792.0245, I=88927.74866, J=104753.7762, K=79338.0722, L=79338.0722, M=79338.0722, N=79338.0722, O=79338.0722, P=79338.0722, Q=79338.0722, R=79338.0722, S=79338.0722, T=79338.0722, U=79338.0722, V=79338.0722, W=79338.0722, X=79338.0722, Y=79338.0722
[136] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[137] A="Nutrition International (vitamin A capsule procurement)"
    B:Y  ='Value of counterfactual spendin'!$B$46   <- as written in B137  fmt 0.00000
        values: B=0.005639073842, C=0.005639073842, D=0.005639073842, E=0.005639073842, F=0.005639073842, G=0.005639073842, H=0.005639073842, I=0.005639073842, J=0.005639073842, K=0.005639073842, L=0.005639073842, M=0.005639073842, N=0.005639073842, O=0.005639073842, P=0.005639073842, Q=0.005639073842, R=0.005639073842, S=0.005639073842, T=0.005639073842, U=0.005639073842, V=0.005639073842, W=0.005639073842, X=0.005639073842, Y=0.005639073842
[138] A="Other philanthropic actors supporting VAS campaigns" [note]
    B:F  ='Value of counterfactual spendin'!$B45   <- as written in B138  (pattern 1 of 2 in this row)  fmt 0.00000
        values: B=0.01109007961, C=0.01109007961, D=0.01109007961, E=0.01109007961, F=0.01109007961
    G:Y  ='Value of counterfactual spendin'!$B$46   <- as written in G138  (pattern 2 of 2 in this row)  fmt 0.00000
        values: G=0.005639073842, H=0.005639073842, I=0.005639073842, J=0.005639073842, K=0.005639073842, L=0.005639073842, M=0.005639073842, N=0.005639073842, O=0.005639073842, P=0.005639073842, Q=0.005639073842, R=0.005639073842, S=0.005639073842, T=0.005639073842, U=0.005639073842, V=0.005639073842, W=0.005639073842, X=0.005639073842, Y=0.005639073842
[139] A="Government financial"
    B:Y  ='Value of counterfactual spendin'!$B$42   <- as written in B139  fmt 0.00000
        values: B=0.005071038557, C=0.005071038557, D=0.005071038557, E=0.005071038557, F=0.005071038557, G=0.005071038557, H=0.005071038557, I=0.005071038557, J=0.005071038557, K=0.005071038557, L=0.005071038557, M=0.005071038557, N=0.005071038557, O=0.005071038557, P=0.005071038557, Q=0.005071038557, R=0.005071038557, S=0.005071038557, T=0.005071038557, U=0.005071038557, V=0.005071038557, W=0.005071038557, X=0.005071038557, Y=0.005071038557
[140] A="In-kind government"
    B:Y  ='Value of counterfactual spendin'!$B$42   <- as written in B140  fmt 0.00000
        values: B=0.005071038557, C=0.005071038557, D=0.005071038557, E=0.005071038557, F=0.005071038557, G=0.005071038557, H=0.005071038557, I=0.005071038557, J=0.005071038557, K=0.005071038557, L=0.005071038557, M=0.005071038557, N=0.005071038557, O=0.005071038557, P=0.005071038557, Q=0.005071038557, R=0.005071038557, S=0.005071038557, T=0.005071038557, U=0.005071038557, V=0.005071038557, W=0.005071038557, X=0.005071038557, Y=0.005071038557
[142] A="Probability of scenarios in absence of HKI's spending"
[143] A="Scenario 1: Government costs would replace HKI's costs" [note]
    B:Y  entered values: B=0.1, C=0.05, D=0.1, E=0.1, F=0.1, G=0.1, H=0.05, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1  fmt 0%
[144] A="Scenario 2: Other philanthropic actors would replace HKI's costs" [note]
    B:Y  entered values: B=0.2, C=0.33, D=0.35, E=0.1, F=0.35, G=0.25, H=0.2, I=0.25, J=0.2, K=0.15, L=0.15, M=0.15, N=0.15, O=0.15, P=0.15, Q=0.15, R=0.15, S=0.15, T=0.15, U=0.15, V=0.15, W=0.15, X=0.15, Y=0.15  fmt 0%
[145] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B:Y  =1-sum(B143:B144)   <- as written in B145  fmt 0%
        values: B=0.7, C=0.62, D=0.55, E=0.8, F=0.55, G=0.65, H=0.75, I=0.65, J=0.7, K=0.75, L=0.75, M=0.75, N=0.75, O=0.75, P=0.75, Q=0.75, R=0.75, S=0.75, T=0.75, U=0.75, V=0.75, W=0.75, X=0.75, Y=0.75
[146] A="Scenario 4: Distributions would go unfunded" [note]
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt 0%
[148] A="What fraction of the program would still happen?"
[149] A="Scenario 1: Government costs would replace HKI's costs"
    B:Y  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1  fmt 0%
[150] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
    B:Y  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1  fmt 0%
[151] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:Y  =sum(B127:B128)/B133   <- as written in B151  fmt 0%
        values: B=0.3220015829, C=0, D=0.2606756041, E=0.2606756041, F=0.1513362888, G=0.2606756041, H=0.05074202092, I=0.2972787074, J=0.4176844401, K=0.2606756041, L=0.2606756041, M=0.2606756041, N=0.2606756041, O=0.2606756041, P=0.2606756041, Q=0.2606756041, R=0.2606756041, S=0.2606756041, T=0.2606756041, U=0.2606756041, V=0.2606756041, W=0.2606756041, X=0.2606756041, Y=0.2606756041
[152] A="Scenario 4: Distributions would go unfunded"
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt 0%
[154] A="Expected change in amount of funding spent on VAS by other actors in absence of HKI's spending"
[155] A="Scenario 1: Government costs would replace HKI's costs"
[156] A="Donated vitamin A capsules"
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt "$"#,##0
[157] A="Other philanthropic actors"
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt "$"#,##0
[158] A="Government financial"
    B:Y  =B125   <- as written in B158  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000, V=100000, W=100000, X=100000, Y=100000
[159] A="Government in-kind"
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt "$"#,##0
[161] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
[162] A="Donated vitamin A capsules"
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt "$"#,##0
[163] A="Other philanthropic actors"
    B:Y  =B125   <- as written in B163  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000, V=100000, W=100000, X=100000, Y=100000
[164] A="Government financial"
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt "$"#,##0
[165] A="Government in-kind"
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt "$"#,##0
[167] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[168] A="Donated vitamin A capsules"
    B:Y  =-B126*(1-B151)   <- as written in B168  fmt "$"#,##0
        values: B=-10099.45441, C=-9316.874168, D=-11059.60061, E=-11059.60061, F=-7471.165103, G=-11059.60061, H=-11059.60061, I=-13743.99574, J=-12699.82285, K=-11059.60061, L=-11059.60061, M=-11059.60061, N=-11059.60061, O=-11059.60061, P=-11059.60061, Q=-11059.60061, R=-11059.60061, S=-11059.60061, T=-11059.60061, U=-11059.60061, V=-11059.60061, W=-11059.60061, X=-11059.60061, Y=-11059.60061
[169] A="Other philanthropic actors"
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt "$"#,##0
[170] A="Government financial"
    B:Y  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0  fmt "$"#,##0
[171] A="Government in-kind"
    B:Y  =-B129*(1-B151)   <- as written in B171  fmt "$"#,##0
        values: B=-47185.48046, C=-46850.08893, D=-47596.97169, E=-47596.97169, F=-46059.07076, G=-47596.97169, H=-47596.97169, I=-48747.42675, J=-48299.93098, K=-47596.97169, L=-47596.97169, M=-47596.97169, N=-47596.97169, O=-47596.97169, P=-47596.97169, Q=-47596.97169, R=-47596.97169, S=-47596.97169, T=-47596.97169, U=-47596.97169, V=-47596.97169, W=-47596.97169, X=-47596.97169, Y=-47596.97169
[173] A="Scenario 4: Distributions would go unfunded"
[174] A="Donated vitamin A capsules"
    B:Y  =-B126   <- as written in B174  fmt "$"#,##0
        values: B=-14895.98523, C=-9316.874168, D=-14959.06353, E=-14959.06353, F=-8803.44594, G=-14959.06353, H=-11650.78499, I=-19558.24576, J=-21809.17655, K=-14959.06353, L=-14959.06353, M=-14959.06353, N=-14959.06353, O=-14959.06353, P=-14959.06353, Q=-14959.06353, R=-14959.06353, S=-14959.06353, T=-14959.06353, U=-14959.06353, V=-14959.06353, W=-14959.06353, X=-14959.06353, Y=-14959.06353
[175] A="Other philanthropic actors"
    B:Y  =-B127   <- as written in B175  fmt "$"#,##0
        values: B=-13116.17909, C=0, D=-28395.32746, E=-28395.32746, F=-17832.30351, G=-28395.32746, H=0, I=-42303.92768, J=-71728.19497, K=-28395.32746, L=-28395.32746, M=-28395.32746, N=-28395.32746, O=-28395.32746, P=-28395.32746, Q=-28395.32746, R=-28395.32746, S=-28395.32746, T=-28395.32746, U=-28395.32746, V=-28395.32746, W=-28395.32746, X=-28395.32746, Y=-28395.32746
[176] A="Government financial"
    B:Y  =-B128   <- as written in B176  fmt "$"#,##0
        values: B=-34376.79063, C=0, D=-6863.295896, E=-6863.295896, F=0, G=-6863.295896, H=-5345.440548, I=0, J=0, K=-6863.295896, L=-6863.295896, M=-6863.295896, N=-6863.295896, O=-6863.295896, P=-6863.295896, Q=-6863.295896, R=-6863.295896, S=-6863.295896, T=-6863.295896, U=-6863.295896, V=-6863.295896, W=-6863.295896, X=-6863.295896, Y=-6863.295896
[177] A="Government in-kind"
    B:Y  =-B129   <- as written in B177  fmt "$"#,##0
        values: B=-69595.26641, C=-46850.08893, D=-64379.00867, E=-64379.00867, F=-54272.46405, G=-64379.00867, H=-50141.23951, I=-69369.5029, J=-82944.59964, K=-64379.00867, L=-64379.00867, M=-64379.00867, N=-64379.00867, O=-64379.00867, P=-64379.00867, Q=-64379.00867, R=-64379.00867, S=-64379.00867, T=-64379.00867, U=-64379.00867, V=-64379.00867, W=-64379.00867, X=-64379.00867, Y=-64379.00867
[179] A="Units of value generated by changes in amount of funding spent on VAS by other actors in absence of HKI's spending"
[180] A="Scenario 1: Government costs would replace philanthropic costs"
[181] A="Donated vitamin A capsules"
    B:Y  =B156*B$109   <- as written in B181  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[182] A="Other philanthropic actors"
    B:Y  =B157*B$109   <- as written in B182  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[183] A="Government financial"
    B:Y  =B158*B$109   <- as written in B183  fmt #,##0
        values: B=5969.002066, C=4845.862857, D=2770.271176, E=4349.189988, F=3543.489644, G=1654.108537, H=3474.1987, I=9078.96766, J=14713.67856, K=5440.976003, L=1330.512101, M=2599.346636, N=1700.405841, O=3229.870539, P=7242.559052, Q=786.6716752, R=1490.787542, S=3610.054991, T=1161.594298, U=1048.609524, V=1296.595758, W=1444.648454, X=810.5734486, Y=2147.369347
[184] A="Government in-kind"
    B:Y  =B159*B$109   <- as written in B184  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[186] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
[187] A="Donated vitamin A capsules"
    B:Y  =B162*B$109   <- as written in B187  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[188] A="Other philanthropic actors"
    B:Y  =B163*B$109   <- as written in B188  fmt #,##0
        values: B=5969.002066, C=4845.862857, D=2770.271176, E=4349.189988, F=3543.489644, G=1654.108537, H=3474.1987, I=9078.96766, J=14713.67856, K=5440.976003, L=1330.512101, M=2599.346636, N=1700.405841, O=3229.870539, P=7242.559052, Q=786.6716752, R=1490.787542, S=3610.054991, T=1161.594298, U=1048.609524, V=1296.595758, W=1444.648454, X=810.5734486, Y=2147.369347
[189] A="Government financial"
    B:Y  =B164*B$109   <- as written in B189  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[190] A="Government in-kind"
    B:Y  =B165*B$109   <- as written in B190  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[192] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[193] A="Donated vitamin A capsules"
    B:Y  =B168*B$109   <- as written in B193  fmt #,##0
        values: B=-602.8366424, C=-451.4829447, D=-306.3809279, E=-481.0030425, F=-264.7399617, G=-182.9377979, H=-384.2325007, I=-1247.812928, J=-1868.611113, K=-601.7502152, L=-147.1493245, M=-287.4773564, N=-188.0580948, O=-357.2107819, P=-800.9981052, Q=-87.00274539, R=-164.875148, S=-399.2576638, T=-128.4676901, U=-115.9720253, V=-143.3983124, W=-159.7723493, X=-89.64618607, Y=-237.4904734
[194] A="Other philanthropic actors"
    B:Y  =B169*B$109   <- as written in B194  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[195] A="Government financial"
    B:Y  =B170*B$109   <- as written in B195  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[196] A="Government in-kind"
    B:Y  =B171*B$109   <- as written in B196  fmt #,##0
        values: B=-2816.502304, C=-2270.291058, D=-1318.565187, E=-2070.082727, F=-1632.098402, G=-787.3055723, H=-1653.613372, I=-4425.763109, J=-7106.696591, K=-2589.739808, L=-633.2834682, M=-1237.210282, N=-809.3416868, O=-1537.320566, P=-3447.238782, Q=-374.4318945, R=-709.5697241, S=-1718.276852, T=-552.8837092, U=-499.1063783, V=-617.140316, W=-687.6089157, X=-385.8084149, Y=-1022.08278
[198] A="Scenario 4: Distributions would go unfunded"
[199] A="Donated vitamin A capsules"
    B:Y  =B174*B$109   <- as written in B199  fmt #,##0
        values: B=-889.1416664, C=-451.4829447, D=-414.4066253, E=-650.5980936, F=-311.9491952, G=-247.439147, H=-404.7714206, I=-1775.686807, J=-3208.932135, K=-813.9190571, L=-199.0321506, M=-388.8379148, N=-254.3647901, O=-483.1583861, P=-1083.41901, Q=-117.6787157, R=-223.0078555, S=-540.0304197, T=-173.763629, U=-156.8621649, V=-193.9585833, W=-216.1058801, X=-121.2541972, Y=-321.226345
[200] A="Other philanthropic actors"
    B:Y  =B175*B$109   <- as written in B200  fmt #,##0
        values: B=-782.9050008, C=0, D=-786.6275719, E=-1234.966739, F=-631.8858282, G=-469.6895357, H=0, I=-3840.759913, J=-10553.85605, K=-1544.982953, L=-377.803268, M=-738.0929891, N=-482.8358067, O=-917.1323161, P=-2056.548359, Q=-223.3779982, R=-423.3140041, S=-1025.086936, T=-329.8385046, U=-297.7561081, V=-368.1726114, W=-410.2126592, X=-230.164985, Y=-609.7525578
[201] A="Government financial"
    B:Y  =B176*B$109   <- as written in B201  fmt #,##0
        values: B=-2051.951343, C=0, D=-190.131908, E=-298.497778, F=0, G=-113.5263634, H=-185.7112261, I=0, J=0, K=-373.4302827, L=-91.31698245, M=-178.400851, N=-116.7038843, O=-221.6755722, P=-497.0782582, Q=-53.9916048, R=-102.3171602, S=-247.768756, T=-79.72365378, U=-71.96917443, V=-88.98920347, W=-99.15049807, X=-55.63205423, Y=-147.3803123
[202] A="Government in-kind"
    B:Y  =B177*B$109   <- as written in B202  fmt #,##0
        values: B=-4154.14289, C=-2270.291058, D=-1783.473121, E=-2799.965399, F=-1923.139143, G=-1064.898679, H=-1742.006291, I=-6298.034734, J=-12204.20178, K=-3502.846412, L=-856.570501, M=-1673.433596, N=-1094.704424, O=-2079.358634, P=-4662.68772, Q=-506.4514259, R=-959.7542406, S=-2324.117615, T=-747.8228938, U=-675.0844163, V=-834.7354956, W=-930.0503535, X=-521.8391507, Y=-1382.455098
[204] A="Units of value generated by changes in amount of funding spent on counterfactual programs by other actors in absence of HKI's spending"
[205] A="Scenario 1: Government costs would replace philanthropic costs"
[206] A="Donated vitamin A capsules"
    B:Y  =-B156*B137   <- as written in B206  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[207] A="Other philanthropic actors"
    B:Y  =-B157*B138   <- as written in B207  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[208] A="Government financial"
    B:Y  =-B158*B139   <- as written in B208  fmt #,##0
        values: B=-507.1038557, C=-507.1038557, D=-507.1038557, E=-507.1038557, F=-507.1038557, G=-507.1038557, H=-507.1038557, I=-507.1038557, J=-507.1038557, K=-507.1038557, L=-507.1038557, M=-507.1038557, N=-507.1038557, O=-507.1038557, P=-507.1038557, Q=-507.1038557, R=-507.1038557, S=-507.1038557, T=-507.1038557, U=-507.1038557, V=-507.1038557, W=-507.1038557, X=-507.1038557, Y=-507.1038557
[209] A="Government in-kind"
    B:Y  =-B159*B140   <- as written in B209  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[211] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
[212] A="Donated vitamin A capsules"
    B:Y  =-B162*B137   <- as written in B212  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[213] A="Other philanthropic actors"
    B:Y  =-B163*B138   <- as written in B213  fmt #,##0
        values: B=-1109.007961, C=-1109.007961, D=-1109.007961, E=-1109.007961, F=-1109.007961, G=-563.9073842, H=-563.9073842, I=-563.9073842, J=-563.9073842, K=-563.9073842, L=-563.9073842, M=-563.9073842, N=-563.9073842, O=-563.9073842, P=-563.9073842, Q=-563.9073842, R=-563.9073842, S=-563.9073842, T=-563.9073842, U=-563.9073842, V=-563.9073842, W=-563.9073842, X=-563.9073842, Y=-563.9073842
[214] A="Government financial"
    B:Y  =-B164*B139   <- as written in B214  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[215] A="Government in-kind"
    B:Y  =-B165*B140   <- as written in B215  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[217] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
[218] A="Donated vitamin A capsules"
    B:Y  =-B168*B137   <- as written in B218  fmt #,##0
        values: B=56.95156918, C=52.53854141, D=62.3659045, E=62.3659045, F=42.1304517, G=62.3659045, H=62.3659045, I=77.50340685, J=71.61523884, K=62.3659045, L=62.3659045, M=62.3659045, N=62.3659045, O=62.3659045, P=62.3659045, Q=62.3659045, R=62.3659045, S=62.3659045, T=62.3659045, U=62.3659045, V=62.3659045, W=62.3659045, X=62.3659045, Y=62.3659045
[219] A="Other philanthropic actors"
    B:Y  =-B169*B138   <- as written in B219  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[220] A="Government financial"
    B:Y  =-B170*B139   <- as written in B220  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[221] A="Government in-kind"
    B:Y  =-B171*B140   <- as written in B221  fmt #,##0
        values: B=239.2793907, C=237.5786073, D=241.3660786, E=241.3660786, F=233.5673237, G=241.3660786, H=241.3660786, I=247.2000806, J=244.9308123, K=241.3660786, L=241.3660786, M=241.3660786, N=241.3660786, O=241.3660786, P=241.3660786, Q=241.3660786, R=241.3660786, S=241.3660786, T=241.3660786, U=241.3660786, V=241.3660786, W=241.3660786, X=241.3660786, Y=241.3660786
[223] A="Scenario 4: Distributions would go unfunded"
[224] A="Donated vitamin A capsules"
    B:Y  =-B174*B137   <- as written in B224  fmt #,##0
        values: B=83.99956068, C=52.53854141, D=84.35526387, E=84.35526387, F=49.64328172, G=84.35526387, H=65.69963685, I=110.290392, J=122.983557, K=84.35526387, L=84.35526387, M=84.35526387, N=84.35526387, O=84.35526387, P=84.35526387, Q=84.35526387, R=84.35526387, S=84.35526387, T=84.35526387, U=84.35526387, V=84.35526387, W=84.35526387, X=84.35526387, Y=84.35526387
[225] A="Other philanthropic actors"
    B:Y  =-B175*B138   <- as written in B225  fmt #,##0
        values: B=145.4594703, C=0, D=314.906442, E=314.906442, F=197.7616656, G=160.1233483, H=0, I=238.554972, J=404.480588, K=160.1233483, L=160.1233483, M=160.1233483, N=160.1233483, O=160.1233483, P=160.1233483, Q=160.1233483, R=160.1233483, S=160.1233483, T=160.1233483, U=160.1233483, V=160.1233483, W=160.1233483, X=160.1233483, Y=160.1233483
[226] A="Government financial"
    B:Y  =-B176*B139   <- as written in B226  fmt #,##0
        values: B=174.3260307, C=0, D=34.80403811, E=34.80403811, F=0, G=34.80403811, H=27.10693512, I=0, J=0, K=34.80403811, L=34.80403811, M=34.80403811, N=34.80403811, O=34.80403811, P=34.80403811, Q=34.80403811, R=34.80403811, S=34.80403811, T=34.80403811, U=34.80403811, V=34.80403811, W=34.80403811, X=34.80403811, Y=34.80403811
[227] A="Government in-kind"
    B:Y  =-B177*B140   <- as written in B227  fmt #,##0
        values: B=352.9202793, C=237.5786073, D=326.4684352, E=326.4684352, F=275.2177578, G=326.4684352, H=254.2681589, I=351.7754239, J=420.6152628, K=326.4684352, L=326.4684352, M=326.4684352, N=326.4684352, O=326.4684352, P=326.4684352, Q=326.4684352, R=326.4684352, S=326.4684352, T=326.4684352, U=326.4684352, V=326.4684352, W=326.4684352, X=326.4684352, Y=326.4684352
[229] A="Net units of value created by changes in spending by other actors in absence of HKI's spending"
[230] A="Scenario 1: Government costs would replace HKI's costs"
    B:Y  =sum(B181:B184,B206:B209)   <- as written in B230  fmt #,##0
        values: B=5461.89821, C=4338.759001, D=2263.167321, E=3842.086133, F=3036.385788, G=1147.004682, H=2967.094845, I=8571.863804, J=14206.57471, K=4933.872147, L=823.4082457, M=2092.24278, N=1193.301985, O=2722.766684, P=6735.455197, Q=279.5678195, R=983.6836859, S=3102.951135, T=654.4904423, U=541.5056683, V=789.4919026, W=937.5445985, X=303.469593, Y=1640.265491
[231] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
    B:Y  =sum(B187:B190,B212:B215)   <- as written in B231  fmt #,##0
        values: B=4859.994105, C=3736.854896, D=1661.263215, E=3240.182027, F=2434.481683, G=1090.201153, H=2910.291316, I=8515.060276, J=14149.77118, K=4877.068618, L=766.6047172, M=2035.439252, N=1136.498457, O=2665.963155, P=6678.651668, Q=222.764291, R=926.8801574, S=3046.147606, T=597.6869138, U=484.7021398, V=732.6883741, W=880.74107, X=246.6660644, Y=1583.461963
[232] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:Y  =sum(B193:B196,B218:B221)   <- as written in B232  fmt #,##0
        values: B=-3123.107986, C=-2431.656854, D=-1321.214132, E=-2247.353787, F=-1621.140589, G=-666.511387, H=-1734.113889, I=-5348.87255, J=-8658.761652, K=-2887.75804, L=-476.7008096, M=-1220.955656, N=-693.6677984, O=-1590.799365, P=-3944.504904, Q=-157.7026568, R=-570.712889, S=-1813.802533, T=-377.6194161, U=-311.3464205, V=-456.8066453, W=-543.6492819, X=-171.7226178, Y=-955.8412705
[233] A="Scenario 4: Distributions would go unfunded"
    B:Y  =sum(B199:B202,B224:B227)   <- as written in B233  fmt #,##0
        values: B=-7121.435559, C=-2431.656854, D=-2414.105047, E=-4223.493831, F=-2344.351461, G=-1289.802639, H=-1985.414207, I=-11213.86067, J=-25018.91055, K=-5629.427619, L=-918.9718166, M=-2373.014265, N=-1342.857819, O=-3095.573823, P=-7693.982262, Q=-295.7486591, R=-1102.642175, S=-3531.252641, T=-725.3975958, U=-595.9207783, V=-880.1048082, W=-1049.768305, X=-323.1393017, Y=-1855.063228
[235] A="Net units of value created by HKI's spending"
[236] A="Scenario 1: Government costs would replace HKI's costs"
    B:Y  =B$7*B$108-B230   <- as written in B236  fmt #,##0
        values: B=507.1038557, C=507.1038557, D=507.1038557, E=507.1038557, F=507.1038557, G=507.1038557, H=507.1038557, I=507.1038557, J=507.1038557, K=507.1038557, L=507.1038557, M=507.1038557, N=507.1038557, O=507.1038557, P=507.1038557, Q=507.1038557, R=507.1038557, S=507.1038557, T=507.1038557, U=507.1038557, V=507.1038557, W=507.1038557, X=507.1038557, Y=507.1038557
[237] A="Scenario 2: Other philanthropic actors would replace HKI's costs"
    B:Y  =B$7*B$108-B231   <- as written in B237  fmt #,##0
        values: B=1109.007961, C=1109.007961, D=1109.007961, E=1109.007961, F=1109.007961, G=563.9073842, H=563.9073842, I=563.9073842, J=563.9073842, K=563.9073842, L=563.9073842, M=563.9073842, N=563.9073842, O=563.9073842, P=563.9073842, Q=563.9073842, R=563.9073842, S=563.9073842, T=563.9073842, U=563.9073842, V=563.9073842, W=563.9073842, X=563.9073842, Y=563.9073842
[238] A="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:Y  =B$7*B$108-B232   <- as written in B238  fmt #,##0
        values: B=9092.110052, C=7277.519711, D=4091.485308, E=6596.543775, F=5164.630232, G=2320.619924, H=5208.31259, I=14427.84021, J=23372.44022, K=8328.734042, L=1807.212911, M=3820.302292, N=2394.073639, O=4820.669904, P=11187.06396, Q=944.3743319, R=2061.500431, S=5423.857523, T=1539.213714, U=1359.955944, V=1753.402404, W=1988.297736, X=982.2960664, Y=3103.210618
[239] A="Scenario 4: Distributions would go unfunded"
    B:Y  =B$7*B$108-B233   <- as written in B239  fmt #,##0
        values: B=13090.43762, C=7277.519711, D=5184.376223, E=8572.683819, F=5887.841105, G=2943.911177, H=5459.612907, I=20292.82833, J=39732.58911, K=11070.40362, L=2249.483918, M=4972.360902, N=3043.26366, O=6325.444363, P=14936.54131, Q=1082.420334, R=2593.429716, S=7141.307632, T=1886.991894, U=1644.530302, V=2176.700566, W=2494.41676, X=1133.71275, Y=4002.432575
[240] A="Overall"
    B:Y  =SUMPRODUCT(B236:B239,B143:B146)   <- as written in B240  fmt #,##0
        values: B=6636.989014, C=4903.390041, D=2689.180092, E=5438.846202, F=3279.4098, G=1700.090182, H=4044.371112, I=9569.783368, J=16524.20001, K=6381.847025, L=1490.706176, M=3000.523212, N=1930.851723, O=3750.798922, P=8525.59446, Q=843.5772421, R=1681.421816, S=4203.189635, T=1289.706779, U=1155.263452, V=1450.348296, W=1626.519795, X=872.018543, Y=2462.704456
[242] A="Results after leverage / funging adjustment"
[244] A="Total units of value generated, after accounting for leverage/funging"
    B:Y  =B240   <- as written in B244  fmt #,##0
        values: B=6636.989014, C=4903.390041, D=2689.180092, E=5438.846202, F=3279.4098, G=1700.090182, H=4044.371112, I=9569.783368, J=16524.20001, K=6381.847025, L=1490.706176, M=3000.523212, N=1930.851723, O=3750.798922, P=8525.59446, Q=843.5772421, R=1681.421816, S=4203.189635, T=1289.706779, U=1155.263452, V=1450.348296, W=1626.519795, X=872.018543, Y=2462.704456
[245] A="Units of value generated per dollar spent by HKI"
    B:Y  =B244/B15   <- as written in B245  fmt #,##0.000
        values: B=0.06636989014, C=0.04903390041, D=0.02689180092, E=0.05438846202, F=0.032794098, G=0.01700090182, H=0.04044371112, I=0.09569783368, J=0.1652420001, K=0.06381847025, L=0.01490706176, M=0.03000523212, N=0.01930851723, O=0.03750798922, P=0.0852559446, Q=0.008435772421, R=0.01681421816, S=0.04203189635, T=0.01289706779, U=0.01155263452, V=0.01450348296, W=0.01626519795, X=0.00872018543, Y=0.02462704456
[247] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:Y  =B245/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B247  fmt #,##0.0
        values: B=19.78513002, C=14.61720206, D=8.016553535, E=16.21341831, F=9.77605193, G=5.068036911, H=12.05643223, I=28.52790742, J=49.25930192, K=19.02454153, L=4.443854804, M=8.944679845, N=5.755946302, O=11.18128178, P=25.41513848, Q=2.514737538, R=5.012385763, S=12.52987661, T=3.844667551, U=3.443886609, V=4.323546346, W=4.84872064, X=2.599522195, Y=7.341420598
[248] A="% change in cost-effectiveness from leverage and funging"
    B:Y  =(B247-B111)/B111   <- as written in B248  fmt 0%
        values: B=0.1119093176, C=0.0118714015, D=-0.02927189417, E=0.2505423346, F=-0.07452536078, G=0.02779844494, H=0.1641162354, I=0.05406073979, J=0.1230502245, K=0.1729232075, L=0.1204003142, M=0.1543374671, N=0.1355240474, O=0.1612846013, P=0.1771522191, Q=0.07233712461, R=0.1278748777, S=0.164300723, T=0.1102902115, U=0.1017098597, V=0.1185817064, W=0.1258931476, X=0.07580447461, Y=0.146847169
[250] A="Cost per life saved estimates"
[251] A="Number of deaths averted, after supplemental charity-level adjustments"
    B:Y  =B81   <- as written in B251  fmt #,##0
        values: B=65.32005506, C=33.24877028, D=26.28170067, E=40.18788909, F=29.81056602, G=13.59313146, H=22.36547741, I=99.07970629, J=192.9784269, K=54.71763486, L=12.07426283, M=25.06722944, N=15.81088513, O=31.13192508, P=73.26677632, Q=6.700221088, R=14.08879964, S=34.93876439, T=10.55383864, U=8.890726391, V=11.446264, W=13.1891844, X=6.739255759, Y=20.38591492
[252] A="Supplemental intervention-level adjustments that impact cost per life saved"
    B:Y  =sumif('Supplemental intervention-level'!$N70:$N79,"Yes",B94:B103)   <- as written in B252  fmt 0%
        values: B=0.015, C=0.015, D=0.015, E=0.015, F=0.015, G=0.015, H=0.185, I=0.015, J=0.015, K=0.015, L=0.015, M=0.015, N=0.015, O=0.015, P=0.015, Q=0.015, R=0.015, S=0.015, T=0.015, U=0.015, V=0.015, W=0.015, X=0.015, Y=0.015
[253] A="Funging adjustment"
    B:Y  =if(B248<0,B248,0)   <- as written in B253  fmt 0%
        values: B=0, C=0, D=-0.02927189417, E=0, F=-0.07452536078, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0
[254] A="Cost per life saved, after all adjustments" [note]
    B:Y  =B16/(B251*(1+B252)*(1+B253))   <- as written in B254  fmt "$"#,##0
        values: B=3499.01547, C=4627.511804, D=8287.163729, E=5260.921153, F=6460.371584, G=15553.8344, H=6306.338637, I=2299.304953, J=1411.536317, K=3863.933746, L=17510.41193, M=8434.331219, N=13372.1366, O=6791.270224, P=2885.691529, Q=31554.97603, R=15006.62379, S=6051.310615, T=20033.02524, U=23780.43216, V=18471.12, W=16030.20394, X=31372.20538, Y=10371.14678
```
