# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Malaria Consortium" | R="Malaria Consortium"
[2] I="Burkina Faso" | J="Chad" | K:N="DRC" | O="Mozambique" | P:X="Nigeria" | Y="Togo" | Z="Uganda"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | K="Haut-Katanga" | L="Haut-Lomami" | M="Lualaba" | N="Tanganyika" | O="Nampula" | P="Bauchi" | Q="Borno" | R="FCT (Abuja)" | S="Kebbi" | T="Kogi" | U="Nasarawa" | V="Oyo" | W="Plateau" | X="Sokoto" | Z="Karamoja"
[4] E="Final cost-effectiveness estimate (pulled from below for visibility)" | G="feed"
    F,H:Z  =F191   <- as written in F4
        values: F=xbenchmark, H=-, I=18.0174674, J=8.019128417, K=7.852125556, L=9.246029712, M=9.101271824, N=12.5733096, O=11.49583583, P=21.23317512, Q=18.02657078, R=16.09673298, S=29.42816881, T=21.04785894, U=22.32938367, V=24.33012971, W=16.04591397, X=29.83296948, Y=10.567669, Z=10.36078258
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:Z  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee"
    F:Z  =Inputs!F11   <- as written in F11
        values: F=%, G=input, H=-, I=0.8872139, J=0.8943595, K=0.8943595, L=0.8943595, M=0.8943595, N=0.8943595, O=0.8943595, P=0.8604484, Q=0.8604484, R=0.8604484, S=0.8604484, T=0.8604484, U=0.8604484, V=0.8604484, W=0.8604484, X=0.8604484, Y=0.874083, Z=0.8943595
[12] E="Percentage of total costs covered by other philanthropic actors"
    F:Z  =Inputs!F12   <- as written in F12
        values: F=%, G=input, H=-, I=0.0081278, J=0, K=0, L=0, M=0, N=0, O=0, P=0.0384031, Q=0.0384031, R=0.0384031, S=0.0384031, T=0.0384031, U=0.0384031, V=0.0384031, W=0.0384031, X=0.0384031, Y=0.0244652, Z=0
[13] E="Percentage of total costs covered by domestic governments"
    F:Z  =Inputs!F13   <- as written in F13
        values: F=%, G=input, H=-, I=0.1046583, J=0.1056405, K=0.1056405, L=0.1056405, M=0.1056405, N=0.1056405, O=0.1056405, P=0.1011485, Q=0.1011485, R=0.1011485, S=0.1011485, T=0.1011485, U=0.1011485, V=0.1011485, W=0.1011485, X=0.1011485, Y=0.1014518, Z=0.1056405
[15] C="Total costs"
[16] E="Total spending by all contributors" | F="$" | G="calc" | H="-"
    I:Z  =IF(I8="-",$H8/I11,I8/I11)   <- as written in I16  fmt "$"#,##0
        values: I=1127123.91, J=1118118.609, K=1118118.609, L=1118118.609, M=1118118.609, N=1118118.609, O=1118118.609, P=1162184.74, Q=1162184.74, R=1162184.74, S=1162184.74, T=1162184.74, U=1162184.74, V=1162184.74, W=1162184.74, X=1162184.74, Y=1144056.114, Z=1118118.609
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | F="$" | G="calc" | H="-"
    I:Z  =I$16*I11   <- as written in I19  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000
[20] E="Total spending contributed by other philanthropic actors" | F="$" | G="calc" | H="-"
    I:Z  =I$16*I12   <- as written in I20  fmt "$"#,##0
        values: I=9161.037716, J=0, K=0, L=0, M=0, N=0, O=0, P=44631.49679, Q=44631.49679, R=44631.49679, S=44631.49679, T=44631.49679, U=44631.49679, V=44631.49679, W=44631.49679, X=44631.49679, Y=27989.56163, Z=0
[21] E="Total spending contributed by domestic governments" | F="$" | G="calc" | H="-"
    I:Z  =I$16*I13   <- as written in I21  fmt "$"#,##0
        values: I=117962.8723, J=118118.6089, K=118118.6089, L=118118.6089, M=118118.6089, N=118118.6089, O=118118.6089, P=117553.2432, Q=117553.2432, R=117553.2432, S=117553.2432, T=117553.2432, U=117553.2432, V=117553.2432, W=117553.2432, X=117553.2432, Y=116066.552, Z=118118.6089
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:Z  =SUM(I19:I20)   <- as written in I24  fmt "$"#,##0
        values: I=1009161.038, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1044631.497, Q=1044631.497, R=1044631.497, S=1044631.497, T=1044631.497, U=1044631.497, V=1044631.497, W=1044631.497, X=1044631.497, Y=1027989.562, Z=1000000
[25] E="Total spending causally downstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:Z  =I21   <- as written in I25  fmt "$"#,##0
        values: I=117962.8723, J=118118.6089, K=118118.6089, L=118118.6089, M=118118.6089, N=118118.6089, O=118118.6089, P=117553.2432, Q=117553.2432, R=117553.2432, S=117553.2432, T=117553.2432, U=117553.2432, V=117553.2432, W=117553.2432, X=117553.2432, Y=116066.552, Z=118118.6089
[27] C="Cost per child covered"
[28] E="Cost per seasonal malaria chemoprevention (SMC) cycle administered"
    F:Z  =Inputs!F16   <- as written in F28
        values: F=$, G=input, H=-, I=1.47763, J=1.81008, K=1.81008, L=1.81008, M=1.81008, N=1.81008, O=1.81008, P=1.40255, Q=1.40255, R=1.40255, S=1.40255, T=1.40255, U=1.40255, V=1.40255, W=1.40255, X=1.40255, Y=1.49507, Z=1.81008
[29] E="Number of SMC cycles per year"
    F:Z  =Inputs!F17   <- as written in F29
        values: F=#, G=input, H=-, I=4.3, J=4, K=4, L=4, M=4, N=4, O=4, P=4, Q=4, R=5, S=4, T=5, U=5, V=5, W=5, X=4, Y=4, Z=5
[30] E="Total cost per child treated with all cycles of SMC in a year" | F="$" | G="calc" | H="-"
    I:Z  =I28*I29   <- as written in I30  fmt "$"#,##0.00
        values: I=6.353809, J=7.24032, K=7.24032, L=7.24032, M=7.24032, N=7.24032, O=7.24032, P=5.6102, Q=5.6102, R=7.01275, S=5.6102, T=7.01275, U=7.01275, V=7.01275, W=7.01275, X=5.6102, Y=5.98028, Z=9.0504
[31] E="Upstream costs per child treated with all cycles of SMC in a year" | F="$" | G="calc" | H="-"
    I:Z  =(I24/I16)*I30   <- as written in I31  fmt "$"#,##0.00
        values: I=5.688830152, J=6.475448975, K=6.475448975, L=6.475448975, M=6.475448975, N=6.475448975, O=6.475448975, P=5.042736685, Q=5.042736685, R=6.303420857, S=5.042736685, T=6.303420857, U=6.303420857, V=6.303420857, W=6.303420857, X=5.042736685, Y=5.373569829, Z=8.094311219
[33] A="Outputs"
[35] C="Total children covered"
[36] E="Total people under age 5 receiving a year of SMC" | F="#" | G="calc" | H="-"
    I:Z  =I19/I31   <- as written in I36  fmt #,##0
        values: I=175783.0649, J=154429.4463, K=154429.4463, L=154429.4463, M=154429.4463, N=154429.4463, O=154429.4463, P=198305.0202, Q=198305.0202, R=158644.0161, S=198305.0202, T=158644.0161, U=158644.0161, V=158644.0161, W=158644.0161, X=198305.0202, Y=186096.0277, Z=123543.5571
[38] A="Outcomes"
[40] C="Mortality reduction among people under age 5 (treated population)"
[41] E="Reduction in malaria incidence for children under age 5 targeted for SMC found in GiveWell's adjusted version of the Meremikwu et al. 2012 meta-analysis"
    F:Z  =Inputs!F45   <- as written in F41
        values: F=%, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[42] E="Estimated proportion of children targeted for SMC in trials that received SMC" | I:Z="-"
    F:H  =Inputs!F46   <- as written in F42
        values: F=%, G=input, H=0.8977
[43] E="Implied reduction in malaria incidence among children under age 5 receiving SMC" | F="%" | G="calc" | I:Z="-"
    H  =H41/H42   <- as written in H43  fmt 0%
        values: H=0.8354684193
[44] E="Internal validity adjustment"
    F:Z  =Inputs!F47   <- as written in F44
        values: F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[45] E="External validity adjustment"
    F:Z  =Inputs!F48   <- as written in F45
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[46] E="Adjustment for lower effectiveness outside the Sahel region of Africa"
    F:Z  =Inputs!F49   <- as written in F46
        values: F=%, G=input, H=-, I=0, J=0, K=-0.1955888, L=-0.1955888, M=-0.1955888, N=-0.1955888, O=-0.1955888, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=-0.1955888
[47] E="Expected reduction in malaria incidence among children under age 5 receiving SMC" | F="%" | G="calc" | H="-"
    I:Z  =$H43*(1+$H44)*(1+$H45)*(1+I46)   <- as written in I47  fmt 0%
        values: I=0.7936949983, J=0.7936949983, K=0.638457146, L=0.638457146, M=0.638457146, N=0.638457146, O=0.638457146, P=0.7936949983, Q=0.7936949983, R=0.7936949983, S=0.7936949983, T=0.7936949983, U=0.7936949983, V=0.7936949983, W=0.7936949983, X=0.7936949983, Y=0.7936949983, Z=0.638457146
[48] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence"
    F:Z  =Inputs!F50   <- as written in F48
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[49] E="Expected reduction in malaria mortality among children under age 5 receiving SMC" | F="%" | G="calc" | H="-"
    I:Z  =I47*$H48   <- as written in I49  fmt 0%
        values: I=0.7936949983, J=0.7936949983, K=0.638457146, L=0.638457146, M=0.638457146, N=0.638457146, O=0.638457146, P=0.7936949983, Q=0.7936949983, R=0.7936949983, S=0.7936949983, T=0.7936949983, U=0.7936949983, V=0.7936949983, W=0.7936949983, X=0.7936949983, Y=0.7936949983, Z=0.638457146
[50] E="Annual malaria mortality rate among 3-59-month-olds" | G="supp"
    F,H:Z  ='Counterfactual malaria'!F30   <- as written in F50
        values: F=%, H=-, I=0.003845882582, J=0.001283230903, K=0.001839785021, L=0.002178215374, M=0.002163167287, N=0.003252598731, O=0.002775899074, P=0.002434872822, Q=0.001642610743, R=0.001738516111, S=0.00313015187, T=0.00211605307, U=0.002716600747, V=0.0022301902, W=0.001885488333, X=0.00343439301, Y=0.001599172302, Z=0.003089129587
[51] E="Indirect malaria deaths per direct malaria death"
    F:Z  =Inputs!F51   <- as written in F51
        values: F=#, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[52] E="Total malaria-attributable mortality rate (including direct and indirect malaria deaths)" | F="%" | G="calc" | H="-"
    I:Z  =I50*(1+$H51)   <- as written in I52  fmt 0.00%
        values: I=0.006730294518, J=0.002245654081, K=0.003219623787, L=0.003811876904, M=0.003785542753, N=0.005692047779, O=0.00485782338, P=0.004261027438, Q=0.002874568801, R=0.003042403195, S=0.005477765772, T=0.003703092873, U=0.004754051306, V=0.00390283285, W=0.003299604583, X=0.006010187767, Y=0.002798551529, Z=0.005405976778
[53] E="Expected number of annual malaria-attributable mortalities among the target population in the absence of SMC" | F="#" | G="calc" | H="-"
    I:Z  =I36*I52   <- as written in I53  fmt #,##0
        values: I=1183.071798, J=346.7951164, K=497.2047188, L=588.6660398, M=584.5992714, N=879.019787, O=750.190975, P=844.9831319, Q=570.041424, R=482.6590615, S=1086.268452, T=587.4735255, U=754.2017921, V=619.1610776, W=523.4625227, X=1191.850406, Y=520.7993229, Z=667.8736006
[54] E="Proportion of annual malaria mortality that occurs during the SMC season"
    F:Z  =Inputs!F52   <- as written in F54
        values: F=%, G=input, H=-, I=0.7, J=0.7, K=0.515, L=0.515, M=0.515, N=0.515, O=0.515, P=0.7, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7, Z=0.62
[55] E="Expected number of malaria-attributable mortalities among the target population during the SMC season in the absence of SMC" | F="#" | G="calc" | H="-"
    I:Z  =I53*I54   <- as written in I55  fmt #,##0
        values: I=828.1502589, J=242.7565814, K=256.0604302, L=303.1630105, M=301.0686248, N=452.6951903, O=386.3483521, P=591.4881923, Q=399.0289968, R=337.8613431, S=760.3879163, T=411.2314678, U=527.9412545, V=433.4127544, W=366.4237659, X=834.2952843, Y=364.559526, Z=414.0816324
[56] E="Total deaths averted among people under age 5" | F="#" | G="calc" | H="-"
    I:Z  =I49*I55   <- as written in I56  fmt #,##0
        values: I=657.2987183, J=192.6746845, K=163.4836115, L=193.5565905, M=192.2194149, N=289.0264792, O=246.6668663, P=469.4612198, Q=316.7073189, R=268.1588581, S=603.516086, T=326.3923592, U=419.0243331, V=343.9975353, W=290.8287103, X=662.1759943, Y=289.3490724, Z=264.3733772
[58] C="Mortality reduction among people over age 5 (untreated population)"
[59] E="Reduction in malaria incidence among the SMC-eligible population found in Cisse et al. 2016"
    F:Z  =Inputs!F55   <- as written in F59
        values: F=%, G=input, H=0.6, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[60] E="Reduction in malaria incidence among the population too old to be eligible for SMC found in Cisse et al. 2016"
    F:Z  =Inputs!F56   <- as written in F60
        values: F=%, G=input, H=0.26, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[61] E="Implied proportion of the protective effect of SMC received by the population too old to be eligible for SMC" | F="%" | G="calc" | I:Z="-"
    H  =H60/H59   <- as written in H61  fmt 0%
        values: H=0.4333333333
[62] E="Adjustment for differences in program coverage and transmission intensity in the populations studied by the Cisse et al. 2016 trial and the populations targeted by grantee programs"
    F:Z  =Inputs!F57   <- as written in F62
        values: F=%, G=input, H=-0.6912579, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[63] E="Expected proportion of the protective effect of SMC received by the population too old to be eligible for SMC" | F="%" | G="calc" | I:Z="-"
    H  =H61*(1+H62)   <- as written in H63  fmt 0%
        values: H=0.1337882433
[64] E="Expected reduction in malaria incidence among people over age 5" | F="%" | G="calc" | H="-"
    I:Z  =I49*$H63   <- as written in I64  fmt 0%
        values: I=0.1061870596, J=0.1061870596, K=0.08541806001, L=0.08541806001, M=0.08541806001, N=0.08541806001, O=0.08541806001, P=0.1061870596, Q=0.1061870596, R=0.1061870596, S=0.1061870596, T=0.1061870596, U=0.1061870596, V=0.1061870596, W=0.1061870596, X=0.1061870596, Y=0.1061870596, Z=0.08541806001
[65] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" | G="feed"
    F,H:Z  =F48   <- as written in F65
        values: F=%, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[66] E="Expected reduction in malaria mortality among people over age 5" | F="%" | G="calc" | H="-"
    I:Z  =I64*$H65   <- as written in I66  fmt 0%
        values: I=0.1061870596, J=0.1061870596, K=0.08541806001, L=0.08541806001, M=0.08541806001, N=0.08541806001, O=0.08541806001, P=0.1061870596, Q=0.1061870596, R=0.1061870596, S=0.1061870596, T=0.1061870596, U=0.1061870596, V=0.1061870596, W=0.1061870596, X=0.1061870596, Y=0.1061870596, Z=0.08541806001
[67] E="Malaria mortalities among people over age 5 per malaria mortality among 3-59-month-olds" | G="supp"
    F,H:Z  ='Counterfactual malaria'!F35   <- as written in F67
        values: F=#, H=-, I=0.6705216366, J=0.6568127222, K=0.3460824726, L=0.3460824716, M=0.3460824712, N=0.3460824727, O=1.492391445, P=0.2780192248, Q=0.8801180673, R=1.525862462, S=0.494511006, T=2.365255888, U=1.0668013, V=3.268097528, W=1.300463773, X=0.2839494226, Y=2.099411354, Z=0.3460014359
[68] E="Expected number of malaria-attributable mortalities among the target population during the SMC season in the absence of SMC" | F="#" | G="calc" | H="-"
    I:Z  =I55*I67   <- as written in I68  fmt #,##0
        values: I=555.2926669, J=159.4456111, K=88.61802682, L=104.919404, M=104.1945737, N=156.6698709, O=576.5829756, P=164.4450887, Q=351.1926294, R=515.5299406, S=376.0201934, T=972.6676506, U=563.2084168, V=1416.435151, W=476.520833, X=236.8976643, Y=765.3604083, Z=143.2728394
[69] E="Total deaths averted among people age 5 and older" | F="#" | G="calc" | H="-"
    I:Z  =I66*I68   <- as written in I69  fmt #,##0
        values: I=58.9648955, J=16.9310606, K=7.569579933, L=8.962011944, M=8.900098345, N=13.38243643, O=49.25059921, P=17.46194043, Q=37.29211266, R=54.74260851, S=39.92847868, T=103.2847178, U=59.80544571, V=150.4070838, W=50.60034608, X=25.15546639, Y=81.27137126, Z=12.23808799
[71] C="Malaria incidence reduction among people under age 15"
[72] E="Adjusted malaria incidence among people age 1 to 4" | G="supp"
    F,H:Z  ='Counterfactual malaria'!F43   <- as written in F72
        values: F=%, H=-, I=0.6006098378, J=0.3742326557, K=0.3073136, L=0.374479, M=0.3536466, N=0.3510289, O=0.3632733, P=0.4527881093, Q=0.4674592072, R=0.528961104, S=0.8157557485, T=0.7237381858, U=0.8530870117, V=1.237740389, W=0.6047253034, X=0.6610169432, Y=0.7910601535, Z=0.3452223
[73] E="Adjusted malaria incidence among people age 5 to 14" | G="supp"
    F,H:Z  ='Counterfactual malaria'!F44   <- as written in F73
        values: F=%, H=-, I=0.2469360871, J=0.162226214, K=0.3073136, L=0.374479, M=0.3536466, N=0.3510289, O=0.3632733, P=0.1861349076, Q=0.1974461118, R=0.2024878825, S=0.3210584764, T=0.2832143658, U=0.318519161, V=0.4625273302, W=0.2390864559, X=0.2724633648, Y=0.308450741, Z=0.3452223
[74] E="Expected reduction in malaria incidence among people age 1 to 4" | F="ppt" | G="calc" | H="-"
    I:Z  =I47*I54*I72   <- as written in I74  fmt 0%
        values: I=0.3336907169, J=0.2079186109, K=0.1010463805, L=0.1231307287, M=0.1162809225, N=0.1154202085, O=0.1194462337, P=0.2515629603, Q=0.2597140243, R=0.2938836478, S=0.4532228802, T=0.4020991647, U=0.473963626, V=0.6876718492, W=0.335977214, X=0.3672520891, Y=0.439502341, Z=0.1366539795
[75] E="Expected reduction in malaria incidence among people age 5 to 14" | F="ppt" | G="calc" | H="-"
    I:Z  =I64*I54*I73   <- as written in I75  fmt 0%
        values: I=0.01835499189, J=0.01205842725, K=0.01351881774, L=0.01647344389, M=0.01555702035, N=0.01544186694, O=0.01598050178, P=0.01383558297, Q=0.01467635542, R=0.01505111499, S=0.02386457889, T=0.02105159051, U=0.02367582919, V=0.03438009202, W=0.01777152142, X=0.02025245848, Y=0.02292743405, Z=0.01828269587
[76] E="National population age 1 to 4"
    F:Z  =Inputs!F60   <- as written in F76
        values: F=#, G=input, H=-, I=3159819.734, J=2593740.178, K=10821148.61, L=10821148.61, M=10821148.61, N=10821148.61, O=4037237.425, P=26401071.4, Q=26401071.4, R=26401071.4, S=26401071.4, T=26401071.4, U=26401071.4, V=26401071.4, W=26401071.4, X=26401071.4, Y=887125.4327, Z=5581405.246
[77] E="National population age 5 to 14"
    F:Z  =Inputs!F61   <- as written in F77
        values: F=#, G=input, H=-, I=6348445.622, J=4977421.002, K=24065680.16, L=24065680.16, M=24065680.16, N=24065680.16, O=8658112.544, P=60226436.53, Q=60226436.53, R=60226436.53, S=60226436.53, T=60226436.53, U=60226436.53, V=60226436.53, W=60226436.53, X=60226436.53, Y=2032780.787, Z=11987722.12
[78] E="Number of 5-14-year-olds exposed to spillover effects per person targeted to receive SMC" | F="#" | G="calc" | H="-"
    I:Z  =I77/I76   <- as written in I78  fmt #,##0.0
        values: I=2.009116392, J=1.919012954, K=2.223948772, L=2.223948772, M=2.223948772, N=2.223948772, O=2.144563629, P=2.281211835, Q=2.281211835, R=2.281211835, S=2.281211835, T=2.281211835, U=2.281211835, V=2.281211835, W=2.281211835, X=2.281211835, Y=2.291424315, Z=2.147796405
[79] E="Total 5-14-year-olds exposed to spillover effects from SMC" | F="#" | G="calc" | H="-"
    I:Z  =I36*I78   <- as written in I79  fmt #,##0
        values: I=353168.6371, J=296352.1081, K=343443.1775, L=343443.1775, M=343443.1775, N=343443.1775, O=331183.7739, P=452375.7589, Q=452375.7589, R=361900.6071, S=452375.7589, T=361900.6071, U=361900.6071, V=361900.6071, W=361900.6071, X=452375.7589, Y=426424.9629, Z=265346.4077
[80] E="Malaria cases averted among people under age 5" | F="#" | G="calc" | H="-"
    I:Z  =I36*I74   <- as written in I80  fmt #,##0
        values: I=58657.17697, J=32108.75597, K=15604.53659, L=19015.01026, M=17957.19847, N=17824.27889, O=18446.01574, P=49886.19792, Q=51502.59482, R=46622.88215, S=89876.3724, T=63790.62637, U=75191.49313, V=109095.0239, W=53300.77456, X=72827.93293, Y=81789.63985, Z=16882.71872
[81] E="Malaria cases averted among people age 5 to 14" | F="#" | G="calc" | H="-"
    I:Z  =I75*I79   <- as written in I81  fmt #,##0
        values: I=6482.407472, J=3573.540337, K=4642.94572, L=5657.691915, M=5342.952501, N=5303.403848, O=5292.482888, P=6258.882344, Q=6639.227422, R=5447.007652, S=10795.75698, T=7618.583386, U=8568.296957, V=12442.17617, W=6431.52439, X=9161.721276, Y=9776.830212, Z=4851.247671
[83] C="Long-term income increases for people under age 15"
[84] E="Increase in annual income per malaria case averted among people under age 15"
    F:Z  =Inputs!F64   <- as written in F84
        values: F=%, G=input, H=0.0064543, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[85] E="Adjusted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:Z="-"
    H  =(ln(1+H84)-ln(1))   <- as written in H85  fmt 0.000
        values: H=0.006433560199
[86] E="Average number of years between receiving SMC and the beginning of long-term benefits"
    F:Z  =Inputs!F65   <- as written in F86
        values: F=#, G=input, H=12.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[87] E="Discount rate for future benefits"
    F:Z  =Inputs!F66   <- as written in F87
        values: F=%, G=input, H=0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[88] E="Discounted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:Z="-"
    H  =H85/(1+H87)^H86   <- as written in H88  fmt 0.000
        values: H=0.003940348441
[89] E="Expected number of years the long-term benefits of receiving SMC will last"
    F:Z  =Inputs!F67   <- as written in F89
        values: F=#, G=input, H=40, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[90] E="Present value of individual lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:Z="-"
    H  =pv(H87,H89,-H88,,1)   <- as written in H90  fmt #,##0.00
        values: H=0.08111004275
[91] E="Multiplier for resource sharing within households"
    F:Z  =Inputs!F68   <- as written in F91
        values: F=#, G=input, H=2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[92] E="Present value of total lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:Z="-"
    H  =H90*H91   <- as written in H92  fmt 0.00
        values: H=0.1622200855
[93] E="Present value of increase in units of annual ln(income) among people under age 5" | F="ln($)" | G="calc" | H="-"
    I:Z  =I80*$H92   <- as written in I93  fmt #,##0
        values: I=9515.372263, J=5208.685138, K=2531.369259, L=3084.61659, M=2913.018272, N=2891.456046, O=2992.31425, P=8092.543292, Q=8354.755335, R=7563.167929, S=14579.75281, T=10348.12086, U=12197.57044, V=17697.40411, W=8646.456206, X=11814.15351, Y=13267.92237, Z=2738.716074
[94] E="Present value of increase in units of annual ln(income) among people age 5 to 14" | F="ln($)" | G="calc" | H="-"
    I:Z  =I81*$H92   <- as written in I94  fmt #,##0
        values: I=1051.576694, J=579.700019, K=753.1790515, L=917.7912661, M=866.7342115, N=860.3186256, O=858.5470265, P=1015.316429, Q=1077.01604, R=883.6140469, S=1751.288621, T=1235.887248, U=1389.949865, V=2018.370882, W=1043.322436, X=1486.215209, Y=1585.998233, Z=786.9698119
[95] E="Total present value of units of increase in units of annual ln(income) among people under age 15" | F="ln($)" | G="calc" | H="-"
    I:Z  =SUM(I93:I94)   <- as written in I95  fmt #,##0
        values: I=10566.94896, J=5788.385157, K=3284.548311, L=4002.407856, M=3779.752483, N=3751.774671, O=3850.861276, P=9107.85972, Q=9431.771375, R=8446.781976, S=16331.04143, T=11584.00811, U=13587.52031, V=19715.77499, W=9689.778642, X=13300.36872, Y=14853.9206, Z=3525.685886
[97] A="Value of outcomes"
[99] C="Units of value from mortality reduction among people under age 5"
[100] E="Value assigned to averting a malaria-attributable death of a person under age 5"
    F:Z  =Inputs!F73   <- as written in F100
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[101] E="Units of value from under-5 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:Z  =I56*$H100   <- as written in I101  fmt #,##0
        values: I=76412.69813, J=22398.93688, K=19005.39816, L=22501.46076, M=22346.0106, N=33600.08546, O=28675.66947, P=54576.09679, Q=36818.0556, R=31174.16983, S=70160.32621, T=37943.9669, U=48712.67656, V=39990.61476, W=33809.59954, X=76979.69424, Y=33637.58776, Z=30734.09776
[103] C="Units of value from mortality reduction among people age 5 and older"
[104] E="Value assigned to averting a malaria-attributable death of a person age 5 or older"
    F:Z  =Inputs!F74   <- as written in F104
        values: F=UoV, G=input, H=73.1914, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[105] E="Units of value from 5-and-over deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:Z  =I69*$H104   <- as written in I105  fmt #,##0
        values: I=4315.723253, J=1239.208029, K=554.0281527, L=655.942201, M=651.410658, N=979.4792579, O=3604.720307, P=1278.063867, Q=2729.461935, R=4006.688156, S=2922.421254, T=7559.553091, U=4377.244299, V=11008.50503, W=3703.51017, X=1841.163803, Y=5948.365443, Z=895.7227935
[107] C="Units of value from long-term income increases for people under age 15"
[108] E="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    F:Z  =Inputs!F76   <- as written in F108
        values: F=UoV, G=input, H=1.442695041, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[109] E="Units of value from long-term income increases (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:Z  =I95*$H108   <- as written in I109  fmt #,##0
        values: I=15244.88486, J=8350.874561, K=4738.60156, L=5774.253966, M=5453.030163, N=5412.666713, O=5555.618466, P=13139.86405, Q=13607.16979, R=12186.13047, S=23560.71249, T=16712.19106, U=19602.64817, V=28443.85081, W=13979.39559, X=19188.37599, Y=21429.67759, Z=5086.489543
[110] E="Units of value generated from long-term income increases per year of SMC treatment" | F="UoV" | G="calc" | H="-"
    I:Z  =I109/I36   <- as written in I110  fmt #,##0.00
        values: I=0.08672556063, J=0.05407566212, K=0.03068457261, L=0.03739088692, M=0.03531081858, N=0.03504944712, O=0.0359751239, P=0.06626087449, Q=0.06861737428, R=0.07681430895, S=0.1188104692, T=0.1053439737, U=0.1235637413, V=0.1792935624, W=0.08811801375, X=0.09676192752, Y=0.1151538689, Z=0.04117162937
[112] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[114] C="Summary of outcomes"
[115] E="Total deaths averted among people under age 5" | G="feed"
    F,H:Z  =F56   <- as written in F115
        values: F=#, H=-, I=657.2987183, J=192.6746845, K=163.4836115, L=193.5565905, M=192.2194149, N=289.0264792, O=246.6668663, P=469.4612198, Q=316.7073189, R=268.1588581, S=603.516086, T=326.3923592, U=419.0243331, V=343.9975353, W=290.8287103, X=662.1759943, Y=289.3490724, Z=264.3733772
[116] E="Total deaths averted among people age 5 and older" | G="feed"
    F,H:Z  =F69   <- as written in F116
        values: F=#, H=-, I=58.9648955, J=16.9310606, K=7.569579933, L=8.962011944, M=8.900098345, N=13.38243643, O=49.25059921, P=17.46194043, Q=37.29211266, R=54.74260851, S=39.92847868, T=103.2847178, U=59.80544571, V=150.4070838, W=50.60034608, X=25.15546639, Y=81.27137126, Z=12.23808799
[117] E="Total malaria cases averted among people under age 15" | F="#" | G="calc" | H="-"
    I:Z  =SUM(I80:I81)   <- as written in I117  fmt #,##0
        values: I=65139.58444, J=35682.29631, K=20247.48231, L=24672.70218, M=23300.15098, N=23127.68274, O=23738.49862, P=56145.08026, Q=58141.82224, R=52069.88981, S=100672.1294, T=71409.20976, U=83759.79009, V=121537.2001, W=59732.29895, X=81989.65421, Y=91566.47006, Z=21733.96639
[119] C="Value of individual outcomes"
[120] E="Value assigned to averting a malaria-attributable death of a person under age 5"
    F:Z  =Inputs!F73   <- as written in F120
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[121] E="Value assigned to averting a malaria-attributable death of a person age 5 or older"
    F:Z  =Inputs!F74   <- as written in F121
        values: F=UoV, G=input, H=73.1914, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[122] E="Value of increased income through averting a case of malaria in a person under age 15" | F="UoV" | G="calc"
    H  =H92*H108   <- as written in H122  (pattern 1 of 2 in this row)  fmt 0.00
        values: H=0.2340341129
    I:Z  =I108   <- as written in I122  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[124] C="Total value of outcomes"
[125] E="Units of value from under-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:Z  =I115*$H120   <- as written in I125  fmt #,##0
        values: I=76412.69813, J=22398.93688, K=19005.39816, L=22501.46076, M=22346.0106, N=33600.08546, O=28675.66947, P=54576.09679, Q=36818.0556, R=31174.16983, S=70160.32621, T=37943.9669, U=48712.67656, V=39990.61476, W=33809.59954, X=76979.69424, Y=33637.58776, Z=30734.09776
[126] E="Units of value from over-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:Z  =I116*$H121   <- as written in I126  fmt #,##0
        values: I=4315.723253, J=1239.208029, K=554.0281527, L=655.942201, M=651.410658, N=979.4792579, O=3604.720307, P=1278.063867, Q=2729.461935, R=4006.688156, S=2922.421254, T=7559.553091, U=4377.244299, V=11008.50503, W=3703.51017, X=1841.163803, Y=5948.365443, Z=895.7227935
[127] E="Units of value from long-term income increases (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:Z  =I117*$H122   <- as written in I127  fmt #,##0
        values: I=15244.88486, J=8350.874561, K=4738.60156, L=5774.253966, M=5453.030163, N=5412.666713, O=5555.618466, P=13139.86405, Q=13607.16979, R=12186.13047, S=23560.71249, T=16712.19106, U=19602.64817, V=28443.85081, W=13979.39559, X=19188.37599, Y=21429.67759, Z=5086.489543
[129] C="Initial cost-effectiveness (before final adjustments)"
[130] E="Total spending contributed by grantee" | G="feed"
    F,H:Z  =F19   <- as written in F130
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000
[131] E="Total units of value from all outcomes (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:Z  =SUM(I125:I127)   <- as written in I131  fmt #,##0
        values: I=95973.30624, J=31989.01947, K=24298.02787, L=28931.65693, M=28450.45142, N=39992.23143, O=37836.00824, P=68994.02471, Q=53154.68732, R=47366.98846, S=96643.45995, T=62215.71105, U=72692.56903, V=79442.97059, W=51492.50531, X=98009.23403, Y=61015.63079, Z=36716.3101
[132] E="Units of value generated per dollar (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:Z  =I131/I130   <- as written in I132  fmt #,##0.000
        values: I=0.09597330624, J=0.03198901947, K=0.02429802787, L=0.02893165693, M=0.02845045142, N=0.03999223143, O=0.03783600824, P=0.06899402471, Q=0.05315468732, R=0.04736698846, S=0.09664345995, T=0.06221571105, U=0.07269256903, V=0.07944297059, W=0.05149250531, X=0.09800923403, Y=0.06101563079, Z=0.0367163101
[133] E="Units of value per dollar spent, benchmark" [note]
    F:Z  =Inputs!F81   <- as written in F133
        values: F=UoV, G=input, H=0.00333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[134] E="Cost-effectiveness in terms of multiples of our benchmark (before final adjustments)" | F="xbenchmark" | G="calc" | H="-"
    I:Z  =I132/$H133   <- as written in I134  fmt 0.0
        values: I=28.82081268, J=9.606312154, K=7.296705067, L=8.688185264, M=8.543679106, N=12.00967911, O=11.36216464, P=20.71892634, Q=15.96236857, R=14.22432086, S=29.02206005, T=18.68339671, U=21.82960031, V=23.85674793, W=15.46321481, X=29.43220241, Y=18.32301225, Z=11.02591895
[136] C="Proportion of impact attributed to different outcomes"
[137] E="Proportion of total units of value attributed to mortality reduction among people under age 5" | F="%" | G="calc" | H="-"
    I:Z  =I125/I131   <- as written in I137  fmt 0%
        values: I=0.7961869933, J=0.7002070477, K=0.7821786303, L=0.7777453195, M=0.7854360646, N=0.8401653086, O=0.7578936257, P=0.7910264262, Q=0.6926586808, R=0.6581412677, S=0.7259707614, T=0.6098775737, U=0.6701190674, V=0.5033877064, W=0.6565926311, X=0.7854330768, Y=0.5512945998, Z=0.8370693482
[138] E="Proportion of total units of value attributed to mortality reduction among people over age 5" | F="%" | G="calc" | H="-"
    I:Z  =I126/I131   <- as written in I138  fmt 0%
        values: I=0.04496795434, J=0.03873854371, K=0.02280136296, L=0.02267212703, M=0.02289632064, N=0.02449173809, O=0.09527221486, P=0.01852426891, Q=0.05134941192, R=0.08458819712, S=0.03023920352, T=0.1215055323, U=0.06021584265, V=0.1385711656, W=0.07192328569, X=0.01878561567, Y=0.09748920671, Z=0.02439577374
[139] E="Proportion of total units of value attributed to long-term income increases" | F="%" | G="calc" | H="-"
    I:Z  =I127/I131   <- as written in I139  fmt 0%
        values: I=0.1588450524, J=0.2610544086, K=0.1950200068, L=0.1995825535, M=0.1916676148, N=0.1353429533, O=0.1468341594, P=0.1904493049, Q=0.2559919073, R=0.2572705351, S=0.2437900351, T=0.2686168939, U=0.26966509, V=0.358041128, W=0.2714840832, X=0.1957813075, Y=0.3512161935, Z=0.1385348781
[141] C="Cost per life saved (before final adjustments)"
[142] E="Total spending contributed by grantee" | G="feed"
    F,H:Z  =F19   <- as written in F142
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000
[143] E="Total lives saved (before final adjustments)" | F="#" | G="calc" | H="-"
    I:Z  =SUM(I115:I116)   <- as written in I143  fmt #,##0
        values: I=716.2636138, J=209.6057451, K=171.0531914, L=202.5186024, M=201.1195133, N=302.4089157, O=295.9174655, P=486.9231603, Q=353.9994316, R=322.9014666, S=643.4445646, T=429.6770769, U=478.8297788, V=494.4046191, W=341.4290564, X=687.3314607, Y=370.6204436, Z=276.6114652
[144] E="Cost per life saved (before final adjustments)" | F="$" | G="calc" | H="-"
    I:Z  =I142/I143   <- as written in I144  fmt "$"#,##0
        values: I=1396.134022, J=4770.861598, K=5846.134713, L=4937.817998, M=4972.16796, N=3306.780813, O=3379.320644, P=2053.712129, Q=2824.863293, R=3096.919969, S=1554.135438, T=2327.329182, U=2088.424831, V=2022.634824, W=2928.866133, X=1454.902121, Y=2698.178196, Z=3615.179144
[146] A="Adjustments"
[148] C="Supplemental grantee-level adjustments"
[149] D="Risk of wastage"
[150] E="Double treatment"
    F:Z  =Inputs!F87   <- as written in F150
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[151] E="Ineffective goods"
    F:Z  =Inputs!F88   <- as written in F151
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[152] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately"
    F:Z  =Inputs!F89   <- as written in F152
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[153] D="Quality of monitoring and evaluation"
[154] E="Misappropriation without monitoring results"
    F:Z  =Inputs!F91   <- as written in F154
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[155] E="False monitoring results"
    F:Z  =Inputs!F92   <- as written in F155
        values: F=%, G=input, H=-0.02, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[156] D="Confidence in funds being used for intended purpose"
[157] E="Change of priorities"
    F:Z  =Inputs!F94   <- as written in F157
        values: F=%, G=input, H=-0.01, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[158] E="Non-funding bottlenecks"
    F:Z  =Inputs!F95   <- as written in F158
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[159] E="Within-org fungibility"
    F:Z  =Inputs!F96   <- as written in F159
        values: F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[161] D="Total supplemental grantee-level adjustment" | F="%" | G="calc" | I:Z="-"
    H  =SUM(H150:H152,H154:H155,H157:H159)   <- as written in H161  fmt 0%
        values: H=-0.08
[163] C="Supplemental intervention-level adjustments"
[164] D="Adjustments not affecting cost per life saved"
[165] E="Malaria morbidity"
    F:Z  =Inputs!F99   <- as written in F165
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[166] E="Short-term anemia effects"
    F:Z  =Inputs!F100   <- as written in F166
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[167] E="Investment of income increases"
    F:Z  =Inputs!F101   <- as written in F167
        values: F=%, G=input, H=0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[168] E="Treatment costs averted from prevention"
    F:Z  =Inputs!F102   <- as written in F168
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[169] E="Serious adverse events due to side effects of treatment"
    F:Z  =Inputs!F103   <- as written in F169
        values: F=%, G=input, H=-0.006, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[170] E="Failure to ingest first day of treatment of SMC"
    F:Z  =Inputs!F104   <- as written in F170
        values: F=%, G=input, H=-0.035, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[171] D="Adjustments affecting cost per life saved"
[172] E="Rebound effects / decreased immunity development"
    F:Z  =Inputs!F105   <- as written in F172
        values: F=%, G=input, H=-0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[173] E="Drug resistance"
    F:Z  =Inputs!F106   <- as written in F173
        values: F=%, G=input, H=-, I=-0.04, J=-0.04, K=-0.1, L=-0.1, M=-0.1, N=-0.1, O=-0.1, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.04, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.04, Z=-0.1
[174] E="Subnational adjustments"
    F:Z  =Inputs!F107   <- as written in F174
        values: F=%, G=input, H=0.032, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[175] E="Marginal funding goes to lower priority areas"
    F:Z  =Inputs!F108   <- as written in F175
        values: F=%, G=input, H=-, I=-0.15, J=-0.1, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=-0.05, Z=0
[177] D="Total supplemental intervention-level adjustment" | F="%" | G="calc" | H="-"
    I:Z  =SUM($H165:$H176,I165:I176)   <- as written in I177  fmt 0%
        values: I=0.191, J=0.241, K=0.281, L=0.281, M=0.281, N=0.281, O=0.281, P=0.341, Q=0.341, R=0.341, S=0.341, T=0.341, U=0.341, V=0.341, W=0.341, X=0.341, Y=0.291, Z=0.281
[179] C="Leverage and funging adjustment"
[180] E="Adjustment for the possibility of crowding funding into the program (leverage)" | G="supp"
    F,H:Z  =LeverageFunging!F111   <- as written in F180
        values: F=%, H=-, I=-0.002836339751, J=-0.008995253969, K=-0.0177305505, L=-0.01489086544, M=-0.0151427267, N=-0.01077252744, O=-0.01071664873, P=-0.005587138932, Q=-0.008158529823, R=-0.009155407931, S=-0.003988673437, T=-0.006970331038, U=-0.005302869423, V=-0.004852275773, W=-0.007486122481, X=-0.003933090646, Y=-0.002834737873, Z=-0.009663030069
[181] E="Adjustment for the possibility of crowding funding out of the program (funging)" | G="supp"
    F,H:Z  =LeverageFunging!F112   <- as written in F181
        values: F=%, H=-, I=-0.426621249, J=-0.2598473716, K=-0.06915863606, L=-0.08210600695, M=-0.08095766091, N=-0.100883318, O=-0.1307789658, P=-0.1637379572, Q=-0.07646619323, R=-0.07359063388, S=-0.1741124306, T=-0.07989362945, U=-0.1655829432, V=-0.1685074178, W=-0.1514130403, X=-0.1744731779, Y=-0.5115769106, Z=-0.1930020087
[183] D="Overall adjustment for leverage and funging" | F="%" | G="calc"
    H:Z  =LeverageFunging!H113   <- as written in H183
        values: H=-, I=-0.4294575887, J=-0.2688426256, K=-0.08688918656, L=-0.0969968724, M=-0.09610038761, N=-0.1116558454, O=-0.1414956146, P=-0.1693250961, Q=-0.08462472306, R=-0.08274604181, S=-0.178101104, T=-0.08686396049, U=-0.1708858126, V=-0.1733596936, W=-0.1588991628, X=-0.1784062686, Y=-0.5144116485, Z=-0.2026650388
[185] A="Cost-effectiveness (after final adustments)"
[187] C="Cost-effectiveness after all adjustments"
[188] E="Total value generated by grantee spending after adjusting for leverage and funging" | G="supp"
    F,H  =LeverageFunging!F108   <- as written in F188  (pattern 1 of 2 in this row)
        values: F=UOV, H=-
    I:Z  =I131*(1+$H161)*(1+I177)*(1+I183)   <- as written in I188  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=59998.16643, J=26703.69763, K=26147.5781, L=30789.27894, M=30307.23517, N=41869.12096, O=38281.1333, P=70706.47313, Q=60028.48068, R=53602.12082, S=97995.80213, T=70089.37026, U=74356.84761, V=81019.33194, W=53432.89352, X=99343.78837, Y=35190.33776, Z=34501.40598
[189] E="Total spending contributed by grantee" | G="feed"
    F,H:Z  =F19   <- as written in F189
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000
[190] E="Units of value generated per dollar spent by the grantee, after accounting for all adjustments" | F="UoV" | G="calc" | H="-"
    I:Z  =I188/I189   <- as written in I190  fmt #,##0.000
        values: I=0.05999816643, J=0.02670369763, K=0.0261475781, L=0.03078927894, M=0.03030723517, N=0.04186912096, O=0.0382811333, P=0.07070647313, Q=0.06002848068, R=0.05360212082, S=0.09799580213, T=0.07008937026, U=0.07435684761, V=0.08101933194, W=0.05343289352, X=0.09934378837, Y=0.03519033776, Z=0.03450140598
[191] E="Cost-effectiveness in terms of multiples of our benchmark, after all adjustments" | F="xbenchmark" | G="calc" | H="-"
    I:Z  =I190/$H133   <- as written in I191  fmt #,##0.0
        values: I=18.0174674, J=8.019128417, K=7.852125556, L=9.246029712, M=9.101271824, N=12.5733096, O=11.49583583, P=21.23317512, Q=18.02657078, R=16.09673298, S=29.42816881, T=21.04785894, U=22.32938367, V=24.33012971, W=16.04591397, X=29.83296948, Y=10.567669, Z=10.36078258
[193] A="Counterfactual impact"
[195] C="Adjustments affecting program outputs (people covered)"
[196] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:Z  =F161   <- as written in F196
        values: F=%, H=-0.08, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[197] E="Leverage and funging adjustment for counterfactual output estimates" | G="supp"
    F,H:Z  =LeverageFunging!F118   <- as written in F197
        values: F=%, H=-, I=-0.4294575887, J=-0.2688426256, K=-0.08688918656, L=-0.0969968724, M=-0.09610038761, N=-0.1116558454, O=-0.1414956146, P=-0.1693250961, Q=-0.08462472306, R=-0.08274604181, S=-0.178101104, T=-0.08686396049, U=-0.1708858126, V=-0.1733596936, W=-0.1588991628, X=-0.1784062686, Y=-0.5144116485, Z=-0.2026650388
[198] D="Overall adjustment for program outputs" | F="%" | G="calc" | H="-"
    I:Z  =((1+$H196)*(1+I197))-1   <- as written in I198  fmt 0%
        values: I=-0.4751009816, J=-0.3273352155, K=-0.1599380516, L=-0.1692371226, M=-0.1684123566, N=-0.1827233778, O=-0.2101759654, P=-0.2357790884, Q=-0.1578547452, R=-0.1561263585, S=-0.2438530157, T=-0.1599148437, U=-0.2372149476, V=-0.2394909181, W=-0.2261872298, X=-0.2441337671, Y=-0.5532587166, Z=-0.2664518357
[200] C="Adjustments affecting program outcomes (lives saved)"
[201] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:Z  =F161   <- as written in F201
        values: F=%, H=-0.08, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-
[202] E="Total supplemental intervention-level adjustment affecting lives saved" | F="%" | G="calc" | H="-"
    I:Z  =SUM($H172:$H176,I172:I176)   <- as written in I202  fmt 0%
        values: I=-0.198, J=-0.148, K=-0.108, L=-0.108, M=-0.108, N=-0.108, O=-0.108, P=-0.048, Q=-0.048, R=-0.048, S=-0.048, T=-0.048, U=-0.048, V=-0.048, W=-0.048, X=-0.048, Y=-0.098, Z=-0.108
[203] E="Leverage and funging adjustment for counterfactual outcome estimates" | G="supp"
    F,H:Z  =LeverageFunging!F126   <- as written in F203
        values: F=%, H=-, I=-0.4314760391, J=-0.2770478534, K=-0.1002717579, L=-0.1083850684, M=-0.1074195328, N=-0.1184820015, O=-0.1477057803, P=-0.1733304084, Q=-0.09130981873, R=-0.0898638179, S=-0.1813714656, T=-0.0921228948, U=-0.17533753, V=-0.1779547136, W=-0.1650931491, X=-0.1812687153, Y=-0.5173225927, Z=-0.2088466973
[204] D="Overall adjustment for program outcomes" | F="%" | G="calc" | H="-"
    I:Z  =((1+$H201)*(1+I202)*(1+I203))-1   <- as written in I204  fmt 0%
        values: I=-0.5805202807, J=-0.4333211894, K=-0.2616470154, L=-0.2683051225, M=-0.2675127654, N=-0.2765910697, O=-0.3005732716, P=-0.2759697049, Q=-0.2041327916, R=-0.2028663263, S=-0.2830123845, T=-0.2048449162, U=-0.2777276223, V=-0.2800198563, W=-0.2687551837, X=-0.2829223916, Y=-0.5994549804, Z=-0.3507479537
[206] C="Counterfactual program outputs"
[207] E="Total people receiving SMC who wouldn't have received it otherwise" | F="#" | G="calc" | H="-"
    I:Z  =I36*(1+I$198)   <- as written in I207  fmt #,##0
        values: I=92268.35824, J=103879.2502, K=129730.3016, L=128294.2512, M=128421.6194, N=126211.5763, O=121972.0884, P=151548.8433, Q=167001.6317, R=133875.5036, S=149947.743, T=133274.4831, U=121011.2842, V=120650.215, W=122760.7656, X=149892.0686, Y=83136.77826, Z=90625.1495
[208] E="Cost per person counterfactually receiving SMC" | F="$" | G="calc" | H="-"
    I:Z  =I19/I207   <- as written in I208  fmt "$"#,##0.00
        values: I=10.83795159, J=9.626561587, K=7.708299355, L=7.794581524, M=7.786850883, N=7.923203477, O=8.198597018, P=6.598532713, Q=5.987965445, R=7.46962643, S=6.668990011, T=7.503311788, U=8.263692159, V=8.288422856, W=8.145925085, X=6.671467074, Y=12.02837085, Z=11.03446456
[210] C="Counterfactual program outcomes"
[211] E="Total lives saved that wouldn't have been saved otherwise" | F="#" | G="calc" | H="-"
    I:Z  =I143*(1+I$204)   <- as written in I211  fmt #,##0
        values: I=300.4580597, J=118.7791343, K=126.2976344, L=148.181824, M=147.3174761, N=218.7653102, O=206.9725848, P=352.5471194, Q=281.7365394, R=257.3956323, S=461.3417841, T=341.6599121, U=345.8455229, V=355.9615087, W=249.6682276, X=492.87, Y=148.4501729, Z=179.5905598
[212] E="Cost per life counterfactually saved" [note] | F="$" | G="calc" | H="-"
    I:Z  =I19/I211   <- as written in I212  fmt "$"#,##0
        values: I=3328.251541, J=8418.987103, K=7917.804675, L=6748.465993, M=6788.060904, N=4571.108642, O=4831.55777, P=2836.500272, Q=3549.415359, R=3885.069808, S=2167.590351, T=2926.887131, U=2891.46435, V=2809.292509, W=4005.315413, X=2028.932579, Y=6736.266995, Z=5568.221408
```
