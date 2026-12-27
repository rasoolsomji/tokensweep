# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Malaria Consortium" | S="Malaria Consortium"
[2] I="Burkina Faso" | J="Chad" | K="Côte d'Ivoire" | L:O="DRC" | P="Mozambique" | Q:Y="Nigeria" | Z="South Sudan" | AA="Togo" | AB="Uganda"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | L="Haut-Katanga" | M="Haut-Lomami" | N="Lualaba" | O="Tanganyika" | P="Nampula" | Q="Bauchi" | R="Borno" | S="FCT (Abuja)" | T="Kebbi" | U="Kogi" | V="Nasarawa" | W="Oyo" | X="Plateau" | Y="Sokoto" | Z="Northern Bahr El Ghazal" | AB="Karamoja"
[4] E="Final cost-effectiveness estimate (pulled from below for visibility)" | G="feed"
    F,H:AB  =F193   <- as written in F4
        values: F=xcash, H=-, I=13.31086766, J=14.65302985, K=8.518485599, L=10.22702529, M=11.22452985, N=12.20027136, O=12.82122216, P=8.764840478, Q=49.5320273, R=55.53456784, S=14.61278558, T=61.52736635, U=27.73213049, V=26.60101901, W=16.51671098, X=25.17766224, Y=55.98446773, Z=5.230381871, AA=8.013238575, AB=6.778067282
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:AB  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=17456907.13, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee"
    F:AB  =Inputs!F11   <- as written in F11
        values: F=%, G=input, H=-, I=0.8944838, J=0.90224903, K=0.906659, L=0.5014996177, M=0.5014996177, N=0.5014996177, O=0.5014996177, P=0.8944838, Q=0.81586554, R=0.8944838, S=0.8944838, T=0.8944838, U=0.8944838, V=0.8944838, W=0.8944838, X=0.8944838, Y=0.8944838, Z=0.91399685, AA=0.5014996177, AB=0.89331272
[12] E="Percentage of total costs covered by other philanthropic actors"
    F:AB  =Inputs!F12   <- as written in F12
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0.439374142, M=0.439374142, N=0.439374142, O=0.439374142, P=0, Q=0.08789232, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0.439374142, AB=0
[13] E="Percentage of total costs covered by domestic governments"
    F:AB  =Inputs!F13   <- as written in F13
        values: F=%, G=input, H=-, I=0.1055162, J=0.09775097, K=0.093341, L=0.0591262403, M=0.0591262403, N=0.0591262403, O=0.0591262403, P=0.1055162, Q=0.09624214, R=0.1055162, S=0.1055162, T=0.1055162, U=0.1055162, V=0.1055162, W=0.1055162, X=0.1055162, Y=0.1055162, Z=0.08600315, AA=0.0591262403, AB=0.10668728
[15] C="Total costs"
[16] E="Total spending by all contributors" | F="$" | G="calc" | H="-"
    I:AB  =IF(I8="-",$H8/I11,I8/I11)   <- as written in I16  fmt "$"#,##0
        values: I=1117963.232, J=1108341.452, K=1102950.503, L=1994019.466, M=1994019.466, N=1994019.466, O=1994019.466, P=19516180.32, Q=1225692.165, R=1117963.232, S=1117963.232, T=1117963.232, U=1117963.232, V=1117963.232, W=1117963.232, X=1117963.232, Y=1117963.232, Z=1094095.674, AA=1994019.466, AB=1119428.815
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | F="$" | G="calc" | H="-"
    I:AB  =I$16*I11   <- as written in I19  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=17456907.13, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000
[20] E="Total spending contributed by other philanthropic actors" | F="$" | G="calc" | H="-"
    I:AB  =I$16*I12   <- as written in I20  fmt "$"#,##0
        values: I=0, J=0, K=0, L=876120.5921, M=876120.5921, N=876120.5921, O=876120.5921, P=0, Q=107728.928, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=876120.5921, AB=0
[21] E="Total spending contributed by domestic governments" | F="$" | G="calc" | H="-"
    I:AB  =I$16*I13   <- as written in I21  fmt "$"#,##0
        values: I=117963.232, J=108341.452, K=102950.5029, L=117898.8741, M=117898.8741, N=117898.8741, O=117898.8741, P=2059273.185, Q=117963.2369, R=117963.232, S=117963.232, T=117963.232, U=117963.232, V=117963.232, W=117963.232, X=117963.232, Y=117963.232, Z=94095.6744, AA=117898.8741, AB=119428.8155
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AB  =SUM(I19:I20)   <- as written in I24  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1876120.592, M=1876120.592, N=1876120.592, O=1876120.592, P=17456907.13, Q=1107728.928, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1876120.592, AB=1000000
[25] E="Total spending causally downstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AB  =I21   <- as written in I25  fmt "$"#,##0
        values: I=117963.232, J=108341.452, K=102950.5029, L=117898.8741, M=117898.8741, N=117898.8741, O=117898.8741, P=2059273.185, Q=117963.2369, R=117963.232, S=117963.232, T=117963.232, U=117963.232, V=117963.232, W=117963.232, X=117963.232, Y=117963.232, Z=94095.6744, AA=117898.8741, AB=119428.8155
[27] C="Cost per child covered"
[28] E="Cost per seasonal malaria chemoprevention (SMC) cycle administered"
    F:AB  =Inputs!F16   <- as written in F28
        values: F=$, G=input, H=-, I=1.641799, J=1.943721, K=2.525697, L=1.943721, M=1.943721, N=1.943721, O=1.943721, P=2.07331794, Q=0.884114, R=0.738607, S=1.517807, T=1.128167, U=1.361817, V=1.151538, W=1.808616, X=1.246252, Y=0.991878, Z=4.6399203, AA=1.932602162, AB=1.98524556
[29] E="Number of SMC cycles per year"
    F:AB  =Inputs!F17   <- as written in F29
        values: F=#, G=input, H=-, I=4.312275, J=4, K=5, L=4, M=4, N=4, O=4, P=4, Q=5, R=4, S=5, T=4, U=5, V=5, W=5, X=5, Y=4, Z=5, AA=4, AB=5
[30] E="Total cost per child treated with all cycles of SMC in a year" | F="$" | G="calc" | H="-"
    I:AB  =I28*I29   <- as written in I30  fmt "$"#,##0.00
        values: I=7.079888783, J=7.774884, K=12.628485, L=7.774884, M=7.774884, N=7.774884, O=7.774884, P=8.29327176, Q=4.42057, R=2.954428, S=7.589035, T=4.512668, U=6.809085, V=5.75769, W=9.04308, X=6.23126, Y=3.967512, Z=23.1996015, AA=7.73040865, AB=9.9262278
[31] E="Upstream costs per child treated with all cycles of SMC in a year" | F="$" | G="calc" | H="-"
    I:AB  =(I24/I16)*I30   <- as written in I31  fmt "$"#,##0.00
        values: I=6.332845822, J=7.014881547, K=11.44972958, L=7.31518434, M=7.31518434, N=7.31518434, O=7.31518434, P=7.418197238, Q=3.995124883, R=2.642687984, S=6.788268865, T=4.036508421, U=6.090616225, V=5.15016043, W=8.088888562, X=5.573761124, Y=3.54887521, Z=21.20436269, AA=7.27333865, AB=8.867225555
[33] A="Outputs"
[35] C="Total children covered"
[36] E="Total people under age 5 receiving a year of SMC" | F="#" | G="calc" | H="-"
    I:AB  =I19/I31   <- as written in I36  fmt #,##0
        values: I=157906.8918, J=142554.0821, K=87338.30724, L=136701.9549, M=136701.9549, N=136701.9549, O=136701.9549, P=2353254.648, Q=250305.0666, R=378402.5984, S=147312.963, T=247738.8614, U=164186.999, V=194168.7086, W=123626.3786, X=179412.0663, Y=281779.4204, Z=47160.10637, AA=137488.4421, AB=112774.8464
[38] A="Outcomes"
[40] C="Mortality reduction among people under age 5 (treated population)"
[41] E="Reduction in malaria incidence for children under age 5 targeted for SMC found in GiveWell's adjusted version of the Meremikwu et al. 2012 meta-analysis"
    F:AB  =Inputs!F45   <- as written in F41
        values: F=%, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[42] E="Estimated proportion of children targeted for SMC in trials that received SMC" | I:AB="-"
    F:H  =Inputs!F46   <- as written in F42
        values: F=%, G=input, H=0.8977
[43] E="Implied reduction in malaria incidence among children under age 5 receiving SMC" | F="%" | G="calc" | I:AB="-"
    H  =H41/H42   <- as written in H43  fmt 0%
        values: H=0.8354684193
[44] E="Internal validity adjustment"
    F:AB  =Inputs!F47   <- as written in F44
        values: F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[45] E="External validity adjustment"
    F:AB  =Inputs!F48   <- as written in F45
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[46] E="Adjustment for lower effectiveness outside the Sahel region of Africa"
    F:AB  =Inputs!F49   <- as written in F46
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=-0.25, M=-0.25, N=-0.25, O=-0.25, P=-0.25, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=-0.25
[47] E="Expected reduction in malaria incidence among children under age 5 receiving SMC" | F="%" | G="calc" | H="-"
    I:AB  =$H43*(1+$H44)*(1+$H45)*(1+I46)   <- as written in I47  fmt 0%
        values: I=0.7936949983, J=0.7936949983, K=0.7936949983, L=0.5952712487, M=0.5952712487, N=0.5952712487, O=0.5952712487, P=0.5952712487, Q=0.7936949983, R=0.7936949983, S=0.7936949983, T=0.7936949983, U=0.7936949983, V=0.7936949983, W=0.7936949983, X=0.7936949983, Y=0.7936949983, Z=0.7936949983, AA=0.7936949983, AB=0.5952712487
[48] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence"
    F:AB  =Inputs!F50   <- as written in F48
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[49] E="Expected reduction in malaria mortality among children under age 5 receiving SMC" | F="%" | G="calc" | H="-"
    I:AB  =I47*$H48   <- as written in I49  fmt 0%
        values: I=0.7936949983, J=0.7936949983, K=0.7936949983, L=0.5952712487, M=0.5952712487, N=0.5952712487, O=0.5952712487, P=0.5952712487, Q=0.7936949983, R=0.7936949983, S=0.7936949983, T=0.7936949983, U=0.7936949983, V=0.7936949983, W=0.7936949983, X=0.7936949983, Y=0.7936949983, Z=0.7936949983, AA=0.7936949983, AB=0.5952712487
[50] E="Annual malaria mortality rate among 3-59-month-olds" | G="supp"
    F,H:AB  ='Counterfactual malaria'!F30   <- as written in F50
        values: F=%, H=-, I=0.00315503431, J=0.002792265575, K=0.002741628515, L=0.003454895225, M=0.003711160168, N=0.004094440972, O=0.004420467179, P=0.003218223424, Q=0.005189992044, R=0.003201306569, S=0.001986574157, T=0.006613189798, U=0.003276020762, V=0.003227357501, W=0.002548798932, X=0.003213931806, Y=0.005499247076, Z=0.002479145522, AA=0.001846006964, AB=0.002245966688
[51] E="Indirect malaria deaths per direct malaria death"
    F:AB  =Inputs!F52   <- as written in F51
        values: F=#, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[52] E="Total malaria-attributable mortality rate (including direct and indirect malaria deaths)" | F="%" | G="calc" | H="-"
    I:AB  =I50*(1+$H51)   <- as written in I52  fmt 0.00%
        values: I=0.005521310042, J=0.004886464756, K=0.004797849902, L=0.006046066643, M=0.006494530294, N=0.007165271701, O=0.007735817564, P=0.005631890992, Q=0.009082486078, R=0.005602286495, S=0.003476504774, T=0.01157308215, U=0.005733036333, V=0.005647875626, W=0.004460398131, X=0.00562438066, Y=0.009623682382, Z=0.004338504664, AA=0.003230512188, AB=0.003930441704
[53] E="Relative reduction in mortality rate due to vaccine rollout"
    F:AB  =Inputs!F51   <- as written in F53
        values: F=%, G=input, H=-, I=-0.14, J=-0.02, K=-0.12, L=-0.11, M=-0.11, N=-0.11, O=-0.11, P=-0.17, Q=-0.11, R=-0.11, S=-0.11, T=-0.11, U=-0.11, V=-0.11, W=-0.11, X=-0.11, Y=-0.11, Z=-0.14, AA=-0.13, AB=-0.17
[54] E="Total malaria-attributable mortality rate (including direct and indirect malaria deaths and adjustment for malaria vaccine rollout)" | F="%" | G="calc" | H="-"
    I:AB  =I50*(1+$H51)*(1+I53)   <- as written in I54  fmt 0.00%
        values: I=0.004748326636, J=0.004788735461, K=0.004222107914, L=0.005380999312, M=0.005780131961, N=0.006377091814, O=0.006884877632, P=0.004674469524, Q=0.008083412609, R=0.004986034981, S=0.003094089249, T=0.01030004311, U=0.005102402336, V=0.005026609308, W=0.003969754336, X=0.005005698787, Y=0.00856507732, Z=0.003731114011, AA=0.002810545603, AB=0.003262266614
[55] E="Expected number of annual malaria-attributable mortalities among the target population in the absence of SMC" | F="#" | G="calc" | H="-"
    I:AB  =I36*I54   <- as written in I55  fmt #,##0
        values: I=749.7935004, J=682.653788, K=368.7517582, L=735.5931255, M=790.1553389, N=871.7609177, O=941.1762317, P=11000.21713, Q=2023.319132, R=1886.728592, S=455.799455, T=2551.720952, U=837.7481272, V=976.010238, W=490.7663526, X=898.0827625, Y=2413.462523, Z=175.9597336, AA=386.4175365, AB=367.9016163
[56] E="Proportion of annual malaria mortality that occurs during the SMC season"
    F:AB  =Inputs!F53   <- as written in F56
        values: F=%, G=input, H=-, I=0.7, J=0.7, K=0.7, L=0.515, M=0.515, N=0.515, O=0.515, P=0.515, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7, Z=0.7, AA=0.7, AB=0.62
[57] E="Expected number of malaria-attributable mortalities among the target population during the SMC season in the absence of SMC" | F="#" | G="calc" | H="-"
    I:AB  =I55*I56   <- as written in I57  fmt #,##0
        values: I=524.8554503, J=477.8576516, K=258.1262307, L=378.8304596, M=406.9299995, N=448.9568726, O=484.7057593, P=5665.111823, Q=1416.323392, R=1320.710015, S=319.0596185, T=1786.204667, U=586.423689, V=683.2071666, W=343.5364468, X=628.6579338, Y=1689.423766, Z=123.1718135, AA=270.4922755, AB=228.0990021
[58] E="Total deaths averted among people under age 5" | F="#" | G="calc" | H="-"
    I:AB  =I49*I57   <- as written in I58  fmt #,##0
        values: I=416.5751457, J=379.273228, K=204.8734983, L=225.5068808, M=242.233729, N=267.2511182, O=288.5314026, P=3372.278189, Q=1124.128792, R=1048.240933, S=253.2360233, T=1417.70171, U=465.4415489, V=542.258111, W=272.6631596, X=498.9626577, Y=1340.887193, Z=97.76085234, AA=214.6883662, AB=135.7807778
[60] C="Mortality reduction among people age 5 and older (untreated population)"
[61] E="Reduction in malaria incidence among the SMC-eligible population found in Cisse et al. 2016"
    F:AB  =Inputs!F56   <- as written in F61
        values: F=%, G=input, H=0.6, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[62] E="Reduction in malaria incidence among the population too old to be eligible for SMC found in Cisse et al. 2016"
    F:AB  =Inputs!F57   <- as written in F62
        values: F=%, G=input, H=0.26, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[63] E="Implied proportion of the protective effect of SMC received by the population too old to be eligible for SMC" | F="%" | G="calc" | I:AB="-"
    H  =H62/H61   <- as written in H63  fmt 0%
        values: H=0.4333333333
[64] E="Adjustment for differences in program coverage and transmission intensity in the populations studied by the Cisse et al. 2016 trial and the populations targeted by grantee programs"
    F:AB  =Inputs!F58   <- as written in F64
        values: F=%, G=input, H=-0.6912579, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[65] E="Expected proportion of the protective effect of SMC received by the population too old to be eligible for SMC" | F="%" | G="calc" | I:AB="-"
    H  =H63*(1+H64)   <- as written in H65  fmt 0%
        values: H=0.1337882433
[66] E="Expected reduction in malaria incidence among people age 5 and older" | F="%" | G="calc" | H="-"
    I:AB  =I49*$H65   <- as written in I66  fmt 0%
        values: I=0.1061870596, J=0.1061870596, K=0.1061870596, L=0.07964029468, M=0.07964029468, N=0.07964029468, O=0.07964029468, P=0.07964029468, Q=0.1061870596, R=0.1061870596, S=0.1061870596, T=0.1061870596, U=0.1061870596, V=0.1061870596, W=0.1061870596, X=0.1061870596, Y=0.1061870596, Z=0.1061870596, AA=0.1061870596, AB=0.07964029468
[67] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" | G="feed"
    F,H:AB  =F48   <- as written in F67
        values: F=%, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[68] E="Expected reduction in malaria mortality among people age 5 and older" | F="%" | G="calc" | H="-"
    I:AB  =I66*$H67   <- as written in I68  fmt 0%
        values: I=0.1061870596, J=0.1061870596, K=0.1061870596, L=0.07964029468, M=0.07964029468, N=0.07964029468, O=0.07964029468, P=0.07964029468, Q=0.1061870596, R=0.1061870596, S=0.1061870596, T=0.1061870596, U=0.1061870596, V=0.1061870596, W=0.1061870596, X=0.1061870596, Y=0.1061870596, Z=0.1061870596, AA=0.1061870596, AB=0.07964029468
[69] E="Malaria mortalities among people age 5 and older per malaria mortality among 3-59-month-olds" | G="supp"
    F,H:AB  ='Counterfactual malaria'!F35   <- as written in F69
        values: F=#, H=-, I=0.8140779626, J=0.6528640442, K=1.242231194, L=0.3510949182, M=0.3509261277, N=0.3509727626, O=0.3512156338, P=1.761848739, Q=0.3266375172, R=1.056223916, S=1.315851519, T=0.6158640821, U=1.913091789, V=1.085048929, W=2.286436034, X=1.22226642, Y=0.3819963539, Z=0.4323144105, AA=1.701251157, AB=0.394379845
[70] E="Expected number of malaria-attributable mortalities among the target population during the SMC season in the absence of SMC" | F="#" | G="calc" | H="-"
    I:AB  =I57*I69   <- as written in I70  fmt #,##0
        values: I=427.2732556, J=311.976079, K=320.6524557, L=133.0054492, M=142.802369, N=157.5716339, O=170.2362405, P=9981.070125, Q=462.6243563, R=1394.965503, S=419.8350835, T=1100.059297, U=1121.882344, V=741.3132045, W=785.4741109, X=768.3874823, Y=645.353719, Z=53.24894996, AA=460.1752967, AB=89.95764909
[71] E="Total deaths averted among people age 5 and older" | F="#" | G="calc" | H="-"
    I:AB  =I68*I70   <- as written in I71  fmt #,##0
        values: I=45.37089065, J=33.12782248, K=34.04914142, L=10.59259317, M=11.37282275, N=12.54905136, O=13.55766435, P=794.895366, Q=49.12472008, R=148.127285, S=44.58105302, T=116.8120621, U=119.1293873, V=78.7178694, W=83.4071862, X=81.59280735, Y=68.5282138, Z=5.654349421, AA=48.86466164, AB=7.164253682
[73] C="Malaria incidence reduction among people under age 15"
[74] E="Adjusted malaria incidence among people under 5" | G="supp"
    F,H:AB  ='Counterfactual malaria'!F43   <- as written in F74
        values: F=%, H=-, I=0.728, J=0.47873, K=0.78599, L=0.76062, M=0.91107, N=0.96207, O=0.93495, P=0.8227, Q=0.87922405, R=0.630293365, S=0.5008935852, T=0.93809308, U=0.85740825, V=0.684172843, W=0.89148589, X=0.739191865, Y=0.663348197, Z=0.46489, AA=0.6333756905, AB=0.90318
[75] E="Adjusted malaria incidence among people age 5 to 14" | G="supp"
    F,H:AB  ='Counterfactual malaria'!F44   <- as written in F75
        values: F=%, H=-, I=0.30179, J=0.21805, K=0.32926, L=0.31197, M=0.37367, N=0.39459, O=0.38347, P=0.3458, Q=0.371553341, R=0.276045965, S=0.2120721375, T=0.3865763085, U=0.3514025775, V=0.288584141, W=0.364023565, X=0.314974913, Y=0.2857283175, Z=0.19498, AA=0.2697999336, AB=0.38439
[76] E="Expected reduction in malaria incidence among people under 5" | F="ppt" | G="calc" | H="-"
    I:AB  =I47*I56*I74   <- as written in I76  fmt 0%
        values: I=0.4044669711, J=0.2659759246, K=0.4366854322, L=0.2331792369, M=0.2793018949, N=0.2949366943, O=0.2866226598, P=0.252210773, Q=0.4884850116, R=0.3501824839, S=0.2782897133, T=0.5211918499, U=0.4763644477, V=0.3801171944, W=0.4952975244, X=0.4106850202, Y=0.3685473023, Z=0.2582866074, AA=0.3518949823, AB=0.3333349936
[77] E="Expected reduction in malaria incidence among people age 5 to 14" | F="ppt" | G="calc" | H="-"
    I:AB  =I66*I56*I75   <- as written in I77  fmt 0%
        values: I=0.0224323349, J=0.01620786184, K=0.02447420586, L=0.01279537211, M=0.01532598229, N=0.0161840109, O=0.01572792686, P=0.01418290116, Q=0.02761790973, R=0.02051875653, S=0.01576352169, T=0.02873458105, U=0.0261200845, V=0.02145073096, W=0.02705821439, X=0.02341238189, Y=0.02123845491, Z=0.01449304701, AA=0.02005448313, AB=0.01898001838
[78] E="National population under 5"
    F:AB  =Inputs!F61   <- as written in F78
        values: F=#, G=input, H=-, I=4106465, J=3635515, K=4354391, L=13560740, M=13560740, N=13560740, O=13560740, P=5179217, Q=37117842, R=37117842, S=37117842, T=37117842, U=37117842, V=37117842, W=37117842, X=37117842, Y=37117842, Z=1562334, AA=1172510, AB=7317718
[79] E="National population age 5 to 14"
    F:AB  =Inputs!F62   <- as written in F79
        values: F=#, G=input, H=-, I=6265702, J=5379382, K=7217393, L=24438179, M=24438179, N=24438179, O=24438179, P=9086792, Q=64471220, R=64471220, S=64471220, T=64471220, U=64471220, V=64471220, W=64471220, X=64471220, Y=64471220, Z=2732617, AA=2136532, AB=12517987
[80] E="Number of 5-14-year-olds exposed to spillover effects per person targeted to receive SMC" | F="#" | G="calc" | H="-"
    I:AB  =I79/I78   <- as written in I80  fmt #,##0.0
        values: I=1.525814052, J=1.479675369, K=1.657497685, L=1.802127244, M=1.802127244, N=1.802127244, O=1.802127244, P=1.754472153, Q=1.736933413, R=1.736933413, S=1.736933413, T=1.736933413, U=1.736933413, V=1.736933413, W=1.736933413, X=1.736933413, Y=1.736933413, Z=1.7490607, AA=1.822186591, AB=1.710640804
[81] E="Total 5-14-year-olds exposed to spillover effects from SMC" | F="#" | G="calc" | H="-"
    I:AB  =I36*I80   <- as written in I81  fmt #,##0
        values: I=240936.5544, J=210933.7641, K=144763.042, L=246354.3173, M=246354.3173, N=246354.3173, O=246354.3173, P=4128719.748, Q=434763.2337, R=657260.1168, S=255872.8076, T=430305.9061, U=285181.8846, V=337258.1178, W=214730.7878, X=311626.8126, Y=489432.0906, Z=82485.88866, AA=250529.5957, AB=192917.2539
[82] E="Malaria cases averted among people under age 5" | F="#" | G="calc" | H="-"
    I:AB  =I36*I76   <- as written in I82  fmt #,##0
        values: I=63868.12225, J=37915.95379, K=38139.36645, L=31876.05753, M=38181.11506, N=40318.42269, O=39181.87792, P=593516.1738, Q=122270.2734, R=132509.9618, S=40995.68223, T=129119.4754, U=78212.84909, V=73806.86477, W=61231.83928, X=73681.84806, Y=103849.0452, Z=12180.82388, AA=48381.49291, AB=37591.8027
[83] E="Malaria cases averted among people age 5 to 14" | F="#" | G="calc" | H="-"
    I:AB  =I77*I81   <- as written in I83  fmt #,##0
        values: I=5404.769476, J=3418.785305, K=3542.960492, L=3152.195159, M=3775.621903, N=3987.000955, O=3874.642683, P=58557.2241, Q=12007.25174, R=13486.16031, S=4033.456552, T=12364.65993, U=7448.974923, V=7234.43315, W=5810.231692, X=7295.925946, Y=10394.78139, Z=1195.471862, AA=5024.241551, AB=3661.573024
[85] C="Long-term income increases for people under age 15"
[86] E="Increase in annual income per malaria case averted among people under age 15"
    F:AB  =Inputs!F65   <- as written in F86
        values: F=%, G=input, H=0.0064543, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[87] E="Adjusted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AB="-"
    H  =(ln(1+H86)-ln(1))   <- as written in H87  fmt 0.000
        values: H=0.006433560199
[88] E="Average number of years between receiving SMC and the beginning of long-term benefits"
    F:AB  =Inputs!F66   <- as written in F88
        values: F=#, G=input, H=12.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[89] E="Discount rate for future benefits"
    F:AB  =Inputs!F67   <- as written in F89
        values: F=%, G=input, H=0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[90] E="Discounted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AB="-"
    H  =H87/(1+H89)^H88   <- as written in H90  fmt 0.000
        values: H=0.003940348441
[91] E="Expected number of years the long-term benefits of receiving SMC will last"
    F:AB  =Inputs!F68   <- as written in F91
        values: F=#, G=input, H=40, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[92] E="Present value of individual lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AB="-"
    H  =pv(H89,H91,-H90,,1)   <- as written in H92  fmt #,##0.00
        values: H=0.08111004275
[93] E="Multiplier for resource sharing within households"
    F:AB  =Inputs!F69   <- as written in F93
        values: F=#, G=input, H=2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[94] E="Present value of total lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AB="-"
    H  =H92*H93   <- as written in H94  fmt 0.00
        values: H=0.1622200855
[95] E="Present value of increase in units of annual ln(income) among people under age 5" | F="ln($)" | G="calc" | H="-"
    I:AB  =I82*$H94   <- as written in I95  fmt #,##0
        values: I=10360.69225, J=6150.729265, K=6186.971285, L=5170.936777, M=6193.743748, N=6540.457976, O=6356.087587, P=96280.24446, Q=19834.6942, R=21495.77733, S=6650.323076, T=20945.77234, U=12687.69507, V=11972.95591, W=9933.034203, X=11952.67569, Y=16846.401, Z=1975.974291, AA=7848.449916, AB=6098.145448
[96] E="Present value of increase in units of annual ln(income) among people age 5 to 14" | F="ln($)" | G="calc" | H="-"
    I:AB  =I83*$H94   <- as written in I96  fmt #,##0
        values: I=876.7621665, J=554.5956444, K=574.7393539, L=511.3493682, M=612.4817079, N=646.7716358, O=628.5448672, P=9499.157899, Q=1947.817404, R=2187.726079, S=654.3076666, T=2005.796191, U=1208.373349, V=1173.570364, W=942.5362817, X=1183.545731, Y=1686.242325, Z=193.9295477, AA=815.0328939, AB=593.980689
[97] E="Total present value of units of increase in units of annual ln(income) among people under age 15" | F="ln($)" | G="calc" | H="-"
    I:AB  =SUM(I95:I96)   <- as written in I97  fmt #,##0
        values: I=11237.45442, J=6705.324909, K=6761.710639, L=5682.286146, M=6806.225456, N=7187.229612, O=6984.632454, P=105779.4024, Q=21782.5116, R=23683.50341, S=7304.630743, T=22951.56854, U=13896.06841, V=13146.52628, W=10875.57048, X=13136.22142, Y=18532.64332, Z=2169.903839, AA=8663.48281, AB=6692.126137
[99] A="Value of outcomes"
[101] C="Units of value from mortality reduction among people under age 5"
[102] E="Value assigned to averting a malaria-attributable death of a person under age 5"
    F:AB  =Inputs!F74   <- as written in F102
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[103] E="Units of value from under-5 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AB  =I58*$H102   <- as written in I103  fmt #,##0
        values: I=48427.95212, J=44091.50645, K=23817.08094, L=26215.76572, M=28160.30565, N=31068.64269, O=33542.53151, P=392036.1749, Q=130682.9173, R=121860.7548, S=29439.35119, T=164811.5381, U=54108.79952, V=63038.92612, W=31697.80668, X=58005.71624, Y=155881.6494, Z=11364.95522, AA=24958.08505, AB=15784.87117
[105] C="Units of value from mortality reduction among people age 5 and older"
[106] E="Value assigned to averting a malaria-attributable death of a person age 5 or older"
    F:AB  =Inputs!F75   <- as written in F106
        values: F=UoV, G=input, H=73.1914, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[107] E="Units of value from 5-and-over deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AB  =I71*$H106   <- as written in I107  fmt #,##0
        values: I=3320.759006, J=2424.671706, K=2492.104329, L=775.2867238, M=832.3928187, N=918.4826374, O=992.3044348, P=58179.50469, Q=3595.507038, R=10841.64337, S=3262.949684, T=8549.638365, U=8719.246638, V=5761.471067, W=6104.688728, X=5971.8918, Y=5015.675907, Z=413.8497502, AA=3576.472996, AB=524.3617569
[109] C="Units of value from long-term income increases for people under age 15"
[110] E="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    F:AB  =Inputs!F77   <- as written in F110
        values: F=UoV, G=input, H=1.442695041, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[111] E="Units of value from long-term income increases (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AB  =I97*$H110   <- as written in I111  fmt #,##0
        values: I=16212.21976, J=9673.738994, K=9755.086407, L=8197.806043, M=9819.307713, N=10368.98052, O=10076.6946, P=152607.4192, Q=31425.52147, R=34168.07293, S=10538.35455, T=33112.11411, U=20047.78899, V=18966.42826, W=15690.1316, X=18951.5615, Y=26736.95262, Z=3130.509508, AA=12498.76369, AB=9654.697191
[112] E="Units of value generated from long-term income increases per year of SMC treatment" | F="UoV" | G="calc" | H="-"
    I:AB  =I111/I36   <- as written in I112  fmt #,##0.00
        values: I=0.1026694882, J=0.06786013317, K=0.1116931014, L=0.05996846239, M=0.07183004601, N=0.07585100391, O=0.07371287857, P=0.06484951357, Q=0.1255488828, R=0.09029555577, S=0.07153718407, T=0.1336573274, U=0.1221033889, V=0.09768014835, W=0.1269157261, X=0.1056314767, Y=0.09488610834, Z=0.06638045901, AA=0.090907741, AB=0.08561037766
[114] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[116] C="Summary of outcomes"
[117] E="Total deaths averted among people under age 5" | G="feed"
    F,H:AB  =F58   <- as written in F117
        values: F=#, H=-, I=416.5751457, J=379.273228, K=204.8734983, L=225.5068808, M=242.233729, N=267.2511182, O=288.5314026, P=3372.278189, Q=1124.128792, R=1048.240933, S=253.2360233, T=1417.70171, U=465.4415489, V=542.258111, W=272.6631596, X=498.9626577, Y=1340.887193, Z=97.76085234, AA=214.6883662, AB=135.7807778
[118] E="Total deaths averted among people age 5 and older" | G="feed"
    F,H:AB  =F71   <- as written in F118
        values: F=#, H=-, I=45.37089065, J=33.12782248, K=34.04914142, L=10.59259317, M=11.37282275, N=12.54905136, O=13.55766435, P=794.895366, Q=49.12472008, R=148.127285, S=44.58105302, T=116.8120621, U=119.1293873, V=78.7178694, W=83.4071862, X=81.59280735, Y=68.5282138, Z=5.654349421, AA=48.86466164, AB=7.164253682
[119] E="Total malaria cases averted among people under age 15" | F="#" | G="calc" | H="-"
    I:AB  =SUM(I82:I83)   <- as written in I119  fmt #,##0
        values: I=69272.89173, J=41334.73909, K=41682.32694, L=35028.25269, M=41956.73696, N=44305.42365, O=43056.52061, P=652073.3979, Q=134277.5251, R=145996.1221, S=45029.13878, T=141484.1354, U=85661.82401, V=81041.29792, W=67042.07097, X=80977.77401, Y=114243.8266, Z=13376.29574, AA=53405.73446, AB=41253.37573
[121] C="Value of individual outcomes"
[122] E="Value assigned to averting a malaria-attributable death of a person under age 5"
    F:AB  =Inputs!F74   <- as written in F122
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[123] E="Value assigned to averting a malaria-attributable death of a person age 5 or older"
    F:AB  =Inputs!F75   <- as written in F123
        values: F=UoV, G=input, H=73.1914, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[124] E="Value of increased income through averting a case of malaria in a person under age 15" | F="UoV" | G="calc"
    H  =H94*H110   <- as written in H124  (pattern 1 of 2 in this row)  fmt 0.00
        values: H=0.2340341129
    I:AB  =I110   <- as written in I124  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[126] C="Total value of outcomes"
[127] E="Units of value from under-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =I117*$H122   <- as written in I127  fmt #,##0
        values: I=48427.95212, J=44091.50645, K=23817.08094, L=26215.76572, M=28160.30565, N=31068.64269, O=33542.53151, P=392036.1749, Q=130682.9173, R=121860.7548, S=29439.35119, T=164811.5381, U=54108.79952, V=63038.92612, W=31697.80668, X=58005.71624, Y=155881.6494, Z=11364.95522, AA=24958.08505, AB=15784.87117
[128] E="Units of value from over-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =I118*$H123   <- as written in I128  fmt #,##0
        values: I=3320.759006, J=2424.671706, K=2492.104329, L=775.2867238, M=832.3928187, N=918.4826374, O=992.3044348, P=58179.50469, Q=3595.507038, R=10841.64337, S=3262.949684, T=8549.638365, U=8719.246638, V=5761.471067, W=6104.688728, X=5971.8918, Y=5015.675907, Z=413.8497502, AA=3576.472996, AB=524.3617569
[129] E="Units of value from long-term income increases (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =I119*$H124   <- as written in I129  fmt #,##0
        values: I=16212.21976, J=9673.738994, K=9755.086407, L=8197.806043, M=9819.307713, N=10368.98052, O=10076.6946, P=152607.4192, Q=31425.52147, R=34168.07293, S=10538.35455, T=33112.11411, U=20047.78899, V=18966.42826, W=15690.1316, X=18951.5615, Y=26736.95262, Z=3130.509508, AA=12498.76369, AB=9654.697191
[131] C="Initial cost-effectiveness (before final adjustments)"
[132] E="Total spending contributed by grantee" | G="feed"
    F,H:AB  =F19   <- as written in F132
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=17456907.13, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000
[133] E="Total units of value from all outcomes (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =SUM(I127:I129)   <- as written in I133  fmt #,##0
        values: I=67960.93089, J=56189.91715, K=36064.27168, L=35188.85848, M=38812.00618, N=42356.10585, O=44611.53055, P=602823.0988, Q=165703.9458, R=166870.4711, S=43240.65542, T=206473.2906, U=82875.83514, V=87766.82545, W=53492.62701, X=82929.16954, Y=187634.2779, Z=14909.31448, AA=41033.32173, AB=25963.93012
[134] E="Units of value generated per dollar (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =I133/I132   <- as written in I134  fmt #,##0.000
        values: I=0.06796093089, J=0.05618991715, K=0.03606427168, L=0.03518885848, M=0.03881200618, N=0.04235610585, O=0.04461153055, P=0.0345320677, Q=0.1657039458, R=0.1668704711, S=0.04324065542, T=0.2064732906, U=0.08287583514, V=0.08776682545, W=0.05349262701, X=0.08292916954, Y=0.1876342779, Z=0.01490931448, AA=0.04103332173, AB=0.02596393012
[135] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" [note]
    F:AB  =Inputs!F82   <- as written in F135
        values: F=UoV, G=input, H=0.0033545, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[136] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AB  =I134/$H135   <- as written in I136  fmt 0.0
        values: I=20.25963061, J=16.75060878, K=10.75101257, L=10.49004575, M=11.57013152, N=12.62665251, O=13.29901045, P=10.29425181, Q=49.39750956, R=49.74525894, S=12.89034295, T=61.55113746, U=24.70586828, V=26.16390683, W=15.94652765, X=24.72176764, Y=55.93509551, Z=4.444571315, AA=12.23232128, AB=7.740029845
[138] C="Proportion of impact attributed to different outcomes"
[139] E="Proportion of total units of value attributed to mortality reduction among people under age 5" | F="%" | G="calc" | H="-"
    I:AB  =I127/I133   <- as written in I139  fmt 0%
        values: I=0.7125851793, J=0.7846871589, K=0.6604065418, L=0.7450018798, M=0.7255565589, N=0.7335103657, O=0.7518803121, P=0.6503336977, Q=0.7886530201, R=0.7302715334, S=0.6808257392, T=0.7982220734, U=0.6528899458, V=0.7182546001, W=0.5925640308, X=0.6994609564, Y=0.830773839, Z=0.7622721512, AA=0.6082394502, AB=0.6079538459
[140] E="Proportion of total units of value attributed to mortality reduction among people over age 5" | F="%" | G="calc" | H="-"
    I:AB  =I128/I133   <- as written in I140  fmt 0%
        values: I=0.04886276516, J=0.04315136646, K=0.06910175121, L=0.02203216465, M=0.02144678672, N=0.02168477529, O=0.02224322776, P=0.09651173753, Q=0.02169837912, R=0.06497041263, S=0.07546022723, T=0.04140796294, U=0.1052085523, V=0.06564520293, W=0.1141220589, X=0.07201195711, Y=0.02673112804, Z=0.02775779872, AA=0.08716021139, AB=0.02019577755
[141] E="Proportion of total units of value attributed to long-term income increases" | F="%" | G="calc" | H="-"
    I:AB  =I129/I133   <- as written in I141  fmt 0%
        values: I=0.2385520556, J=0.1721614746, K=0.270491707, L=0.2329659556, M=0.2529966544, N=0.244804859, O=0.2258764602, P=0.2531545648, Q=0.1896486008, R=0.2047580539, S=0.2437140336, T=0.1603699636, U=0.2419015019, V=0.2161001969, W=0.2933139104, X=0.2285270865, Y=0.142495033, Z=0.2099700501, AA=0.3046003384, AB=0.3718503766
[143] C="Cost per life saved (before final adjustments)"
[144] E="Total spending contributed by grantee" | G="feed"
    F,H:AB  =F19   <- as written in F144
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=17456907.13, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000
[145] E="Total lives saved (before final adjustments)" | F="#" | G="calc" | H="-"
    I:AB  =SUM(I117:I118)   <- as written in I145  fmt #,##0
        values: I=461.9460364, J=412.4010505, K=238.9226397, L=236.0994739, M=253.6065517, N=279.8001696, O=302.089067, P=4167.173555, Q=1173.253512, R=1196.368218, S=297.8170764, T=1534.513772, U=584.5709362, V=620.9759804, W=356.0703458, X=580.555465, Y=1409.415407, Z=103.4152018, AA=263.5530278, AB=142.9450315
[146] E="Cost per life saved (before final adjustments)" | F="$" | G="calc" | H="-"
    I:AB  =I144/I145   <- as written in I146  fmt "$"#,##0
        values: I=2164.755017, J=2424.824085, K=4185.455181, L=4235.502872, M=3943.115796, N=3573.979249, O=3310.281997, P=4189.148088, Q=852.3307106, R=835.8630605, S=3357.765821, T=651.6722223, U=1710.656377, V=1610.368245, W=2808.433816, X=1722.488307, Y=709.5140261, Z=9669.758246, AA=3794.302833, AB=6995.696104
[148] A="Adjustments"
[150] C="Supplemental grantee-level adjustments"
[151] D="Risk of wastage"
[152] E="Double treatment"
    F:J,L:AB  =Inputs!F88   <- as written in F152
        values: F=%, G=input, H=0, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[153] E="Ineffective goods"
    F:J,L:AB  =Inputs!F89   <- as written in F153
        values: F=%, G=input, H=0, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[154] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately"
    F:J,L:AB  =Inputs!F90   <- as written in F154
        values: F=%, G=input, H=0, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[155] D="Quality of monitoring and evaluation"
[156] E="Incomplete or unrepresentative monitoring results"
    F:J,L:AB  =Inputs!F92   <- as written in F156
        values: F=%, G=input, H=0, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[157] E="Biased monitoring results"
    F:J,L:AB  =Inputs!F93   <- as written in F157
        values: F=%, G=input, H=-0.02, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[158] D="Confidence in funds being used for intended purpose"
[159] E="Change of priorities"
    F:J,L:AB  =Inputs!F95   <- as written in F159
        values: F=%, G=input, H=-0.01, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[160] E="Non-funding bottlenecks"
    F:J,L:AB  =Inputs!F96   <- as written in F160
        values: F=%, G=input, H=0, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[161] E="Within-org fungibility"
    F:J,L:AB  =Inputs!F97   <- as written in F161
        values: F=%, G=input, H=-0.05, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[163] D="Total supplemental grantee-level adjustment" | F="%" | G="calc" | I:J="-" | L:AB="-"
    H  =SUM(H152:H154,H156:H157,H159:H161)   <- as written in H163  fmt 0%
        values: H=-0.08
[165] C="Supplemental intervention-level adjustments"
[166] D="Adjustments not affecting cost per life saved"
[167] E="Malaria morbidity"
    F:AB  =Inputs!F100   <- as written in F167
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[168] E="Short-term anemia effects"
    F:AB  =Inputs!F101   <- as written in F168
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[169] E="Investment of income increases"
    F:AB  =Inputs!F102   <- as written in F169
        values: F=%, G=input, H=0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[170] E="Treatment costs averted from prevention"
    F:AB  =Inputs!F103   <- as written in F170
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[171] E="Serious adverse events due to side effects of treatment"
    F:AB  =Inputs!F104   <- as written in F171
        values: F=%, G=input, H=-0.006, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[172] E="Failure to ingest first day of treatment of SMC"
    F:AB  =Inputs!F105   <- as written in F172
        values: F=%, G=input, H=-0.035, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[173] D="Adjustments affecting cost per life saved"
[174] E="Rebound effects / decreased immunity development"
    F:AB  =Inputs!F106   <- as written in F174
        values: F=%, G=input, H=-0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[175] E="Drug resistance"
    F:AB  =Inputs!F107   <- as written in F175
        values: F=%, G=input, H=-, I=-0.04, J=-0.04, K=-0.04, L=-0.2, M=-0.2, N=-0.2, O=-0.2, P=-0.2, Q=-0.04, R=-0.04, S=-0.04, T=-0.04, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.04, Z=-0.04, AA=-0.04, AB=-0.2
[176] E="Subnational adjustments"
    F:AB  =Inputs!F108   <- as written in F176
        values: F=%, G=input, H=0.032, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[177] E="Marginal funding goes to lower priority areas"
    F:AB  =Inputs!F109   <- as written in F177
        values: F=%, G=input, H=-, I=-0.15, J=-0.1, K=-0.2, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=-0.05, AB=0
[179] D="Total supplemental intervention-level adjustment" | F="%" | G="calc" | H="-"
    I:AB  =SUM($H167:$H178,I167:I178)   <- as written in I179  fmt 0%
        values: I=0.191, J=0.241, K=0.141, L=0.181, M=0.181, N=0.181, O=0.181, P=0.181, Q=0.341, R=0.341, S=0.341, T=0.341, U=0.341, V=0.341, W=0.341, X=0.341, Y=0.341, Z=0.341, AA=0.291, AB=0.181
[181] C="Leverage and funging adjustment"
[182] E="Adjustment for the possibility of crowding funding into the program (leverage)" | G="supp"
    F,H:AB  =LeverageFunging!F111   <- as written in F182
        values: F=%, H=-, I=-0.004005444451, J=-0.005978161521, K=-0.008251293564, L=-0.01325496647, M=-0.01201759933, N=-0.01101204018, O=-0.01045530457, P=-0.01033457603, Q=-0.002334426295, R=-0.002607870542, S=-0.01006406082, T=-0.001873480249, U=-0.005250946615, V=-0.00440740143, W=-0.007231344834, X=-0.004664506279, Y=-0.002061582971, Z=-0.02198909007, AA=-0.00428173624, AB=-0.01284532724
[183] E="Adjustment for the possibility of crowding funding out of the program (funging)" | G="supp"
    F,H:AB  =LeverageFunging!F112   <- as written in F183
        values: F=%, H=-, I=-0.3963757375, J=-0.2278305143, K=-0.2369353924, L=-0.08945215206, M=-0.09510436685, N=-0.09969769741, O=-0.1022408304, P=-0.206034612, Q=-0.1849016011, R=-0.09250357399, S=-0.07107046302, T=-0.1878828672, U=-0.0849059483, V=-0.1714941919, W=-0.1532297361, X=-0.1698313115, Y=-0.1866662728, Z=-0.0241459097, AA=-0.444167965, AB=-0.1811723527
[185] D="Overall adjustment for leverage and funging" | F="%" | G="calc"
    H:AB  =LeverageFunging!H113   <- as written in H185
        values: H=-, I=-0.4003811819, J=-0.2338086758, K=-0.2451866859, L=-0.1027071185, M=-0.1071219662, N=-0.1107097376, O=-0.112696135, P=-0.2163691881, Q=-0.1872360274, R=-0.09511144453, S=-0.08113452384, T=-0.1897563475, U=-0.09015689492, V=-0.1759015934, W=-0.160461081, X=-0.1744958178, Y=-0.1887278557, Z=-0.04613499977, AA=-0.4484497013, AB=-0.19401768
[187] A="Cost-effectiveness (after final adustments)"
[189] C="Cost-effectiveness after all adjustments"
[190] E="Total value generated by grantee spending after adjusting for leverage and funging" | G="supp"
    F,H  =LeverageFunging!F108   <- as written in F190  (pattern 1 of 2 in this row)
        values: F=UOV, H=-
    I:AB  =I133*(1+$H163)*(1+I179)*(1+I185)   <- as written in I190  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=44651.30556, J=49153.58864, K=28575.25994, L=34306.55633, M=37652.68539, N=40925.81029, O=43008.78973, P=513262.0024, Q=166155.1856, R=186290.7078, S=49018.58921, T=206393.5504, U=93027.43174, V=89233.11826, W=55405.30699, X=84458.46798, Y=187799.897, Z=17545.31598, AA=26880.4088, AB=22737.0267
[191] E="Total spending contributed by grantee" | G="feed"
    F,H:AB  =F19   <- as written in F191
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=17456907.13, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000
[192] E="Units of value generated per dollar spent by the grantee, after accounting for all adjustments" | F="UoV" | G="calc" | H="-"
    I:AB  =I190/I191   <- as written in I192  fmt #,##0.000
        values: I=0.04465130556, J=0.04915358864, K=0.02857525994, L=0.03430655633, M=0.03765268539, N=0.04092581029, O=0.04300878973, P=0.02940165738, Q=0.1661551856, R=0.1862907078, S=0.04901858921, T=0.2063935504, U=0.09302743174, V=0.08923311826, W=0.05540530699, X=0.08445846798, Y=0.187799897, Z=0.01754531598, AA=0.0268804088, AB=0.0227370267
[193] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program, after all adjustments" [note] | F="xcash" | G="calc" | H="-"
    I:AB  =I192/$H135   <- as written in I193  fmt #,##0.0
        values: I=13.31086766, J=14.65302985, K=8.518485599, L=10.22702529, M=11.22452985, N=12.20027136, O=12.82122216, P=8.764840478, Q=49.5320273, R=55.53456784, S=14.61278558, T=61.52736635, U=27.73213049, V=26.60101901, W=16.51671098, X=25.17766224, Y=55.98446773, Z=5.230381871, AA=8.013238575, AB=6.778067282
[195] A="Counterfactual impact"
[197] C="Adjustments affecting program outputs (people covered)"
[198] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:AB  =F163   <- as written in F198
        values: F=%, H=-0.08, I=-, J=-, K=, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[199] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:AB  =LeverageFunging!F116   <- as written in F199
        values: F=%, H=-, I=-0.4003811819, J=-0.2338086758, K=-0.2451866859, L=-0.1027071185, M=-0.1071219662, N=-0.1107097376, O=-0.112696135, P=-0.2163691881, Q=-0.1872360274, R=-0.09511144453, S=-0.08113452384, T=-0.1897563475, U=-0.09015689492, V=-0.1759015934, W=-0.160461081, X=-0.1744958178, Y=-0.1887278557, Z=-0.04613499977, AA=-0.4484497013, AB=-0.19401768
[200] D="Overall adjustment for program outputs" | F="%" | G="calc" | H="-"
    I:AB  =((1+$H198)*(1+I199))-1   <- as written in I200  fmt 0%
        values: I=-0.4483506874, J=-0.2951039818, K=-0.3055717511, L=-0.174490549, M=-0.1785522089, N=-0.1818529586, O=-0.1836804442, P=-0.279059653, Q=-0.2522571452, R=-0.167502529, S=-0.1546437619, T=-0.2545758397, U=-0.1629443433, V=-0.2418294659, W=-0.2276241945, X=-0.2405361524, Y=-0.2536296273, Z=-0.1224441998, AA=-0.4925737252, AB=-0.2584962656
[202] C="Adjustments affecting program outcomes (lives saved)"
[203] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:AB  =F163   <- as written in F203
        values: F=%, H=-0.08, I=-, J=-, K=, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[204] E="Total supplemental intervention-level adjustment affecting lives saved" | F="%" | G="calc" | H="-"
    I:AB  =SUM($H174:$H178,I174:I178)   <- as written in I204  fmt 0%
        values: I=-0.198, J=-0.148, K=-0.248, L=-0.208, M=-0.208, N=-0.208, O=-0.208, P=-0.208, Q=-0.048, R=-0.048, S=-0.048, T=-0.048, U=-0.048, V=-0.048, W=-0.048, X=-0.048, Y=-0.048, Z=-0.048, AA=-0.098, AB=-0.208
[205] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:AB  =LeverageFunging!F116   <- as written in F205
        values: F=%, H=-, I=-0.4003811819, J=-0.2338086758, K=-0.2451866859, L=-0.1027071185, M=-0.1071219662, N=-0.1107097376, O=-0.112696135, P=-0.2163691881, Q=-0.1872360274, R=-0.09511144453, S=-0.08113452384, T=-0.1897563475, U=-0.09015689492, V=-0.1759015934, W=-0.160461081, X=-0.1744958178, Y=-0.1887278557, Z=-0.04613499977, AA=-0.4484497013, AB=-0.19401768
[206] D="Overall adjustment for program outcomes" | F="%" | G="calc" | H="-"
    I:AB  =((1+$H203)*(1+I204)*(1+I205))-1   <- as written in I206  fmt 0%
        values: I=-0.5575772513, J=-0.3994285925, K=-0.4777899568, L=-0.3461965148, M=-0.3494133494, N=-0.3520275432, O=-0.3534749118, P=-0.4290152452, Q=-0.2881488022, R=-0.2074624076, S=-0.1952208614, T=-0.2903561994, U=-0.2031230148, V=-0.2782216515, W=-0.2646982332, X=-0.2769904171, Y=-0.2894554052, Z=-0.1645668782, AA=-0.5423015001, AB=-0.4127290423
[208] C="Counterfactual program outputs"
[209] E="Total people receiving SMC who wouldn't have received it otherwise" | F="#" | G="calc" | H="-"
    I:AB  =I36*(1+I$200)   <- as written in I209  fmt #,##0
        values: I=87109.22832, J=100485.8049, K=60650.18776, L=112848.7558, M=112293.5189, N=111842.3, O=111592.4791, P=1696556.222, Q=187163.8251, R=315019.2062, S=124531.9322, T=184670.5327, U=137433.6563, V=147212.9935, W=95486.02377, X=136256.9781, Y=210311.8111, Z=41385.62488, AA=69765.24802, AB=83622.96975
[210] E="Cost per person counterfactually receiving SMC" | F="$" | G="calc" | H="-"
    I:AB  =I19/I209   <- as written in I210  fmt "$"#,##0.00
        values: I=11.47983996, J=9.95165438, K=16.48799512, L=8.861418039, M=8.905233442, N=8.941160904, O=8.961177382, P=10.2896131, Q=5.342912817, R=3.174409624, S=8.030068934, T=5.41504909, U=7.276238057, V=6.792878645, W=10.47273685, X=7.339073665, Y=4.754844699, Z=24.16297937, AA=14.33378406, AB=11.95843681
[212] C="Counterfactual program outcomes"
[213] E="Total lives saved that wouldn't have been saved otherwise" | F="#" | G="calc" | H="-"
    I:AB  =I145*(1+I$206)   <- as written in I213  fmt #,##0
        values: I=204.3754352, J=247.6762794, K=124.767802, L=154.3626589, M=164.993037, N=181.3028033, O=195.3081607, P=2379.392571, Q=835.1819181, R=948.166787, S=239.6769702, T=1088.958185, U=465.8311252, V=448.2070175, W=261.8191544, X=419.7471646, Y=1001.452499, Z=86.39648485, AA=120.6278255, AB=83.94746555
[214] E="Cost per life counterfactually saved" [note] | F="$" | G="calc" | H="-"
    I:AB  =I19/I213   <- as written in I214  fmt "$"#,##0
        values: I=4892.955942, J=4037.528352, K=8014.888329, L=6478.25068, M=6060.861827, N=5515.634518, O=5120.113755, P=7336.70742, Q=1197.34393, R=1054.666767, S=4172.282382, T=918.3089062, U=2146.700694, V=2231.111877, W=3819.430257, X=2382.386551, Y=998.5496072, Z=11574.54498, AA=8289.961259, AB=11912.21192
```
