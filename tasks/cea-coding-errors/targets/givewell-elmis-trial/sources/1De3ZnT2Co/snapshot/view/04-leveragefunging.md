# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Malaria Consortium" | S="Malaria Consortium"
[2] I="Burkina Faso" | J="Chad" | K="Côte d'Ivoire" | L:O="DRC" | P="Mozambique" | Q:Y="Nigeria" | Z="South Sudan" | AA="Togo" | AB="Uganda"
[3] A="Supplemental calculations for the leverage/funging adjustment" | F="unit" | G="type" | H="Overall" | L="Haut-Katanga" | M="Haut-Lomami" | N="Lualaba" | O="Tanganyika" | P="Nampula" | Q="Bauchi" | R="Borno" | S="FCT (Abuja)" | T="Kebbi" | U="Kogi" | V="Nasarawa" | W="Oyo" | X="Plateau" | Y="Sokoto" | Z="Northern Bahr El Ghazal" | AB="Karamoja"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AB  ='Main CEA'!F193   <- as written in F4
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
[16] E="Total spending by all contributors" | G="main"
    F,H:AB  ='Main CEA'!F16   <- as written in F16
        values: F=$, H=-, I=1117963.232, J=1108341.452, K=1102950.503, L=1994019.466, M=1994019.466, N=1994019.466, O=1994019.466, P=19516180.32, Q=1225692.165, R=1117963.232, S=1117963.232, T=1117963.232, U=1117963.232, V=1117963.232, W=1117963.232, X=1117963.232, Y=1117963.232, Z=1094095.674, AA=1994019.466, AB=1119428.815
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | G="main"
    F,H:AB  ='Main CEA'!F19   <- as written in F19
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=17456907.13, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000
[20] E="Total spending contributed by other philanthropic actors" | G="main"
    F,H:AB  ='Main CEA'!F20   <- as written in F20
        values: F=$, H=-, I=0, J=0, K=0, L=876120.5921, M=876120.5921, N=876120.5921, O=876120.5921, P=0, Q=107728.928, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=876120.5921, AB=0
[21] E="Total spending contributed by domestic governments" | G="main"
    F,H:AB  ='Main CEA'!F21   <- as written in F21
        values: F=$, H=-, I=117963.232, J=108341.452, K=102950.5029, L=117898.8741, M=117898.8741, N=117898.8741, O=117898.8741, P=2059273.185, Q=117963.2369, R=117963.232, S=117963.232, T=117963.232, U=117963.232, V=117963.232, W=117963.232, X=117963.232, Y=117963.232, Z=94095.6744, AA=117898.8741, AB=119428.8155
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" [note] | G="main"
    F,H:AB  ='Main CEA'!F24   <- as written in F24
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1876120.592, M=1876120.592, N=1876120.592, O=1876120.592, P=17456907.13, Q=1107728.928, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1876120.592, AB=1000000
[25] E="Total spending causally downstream of donations to grantee" [note] | G="main"
    F,H:AB  ='Main CEA'!F25   <- as written in F25
        values: F=$, H=-, I=117963.232, J=108341.452, K=102950.5029, L=117898.8741, M=117898.8741, N=117898.8741, O=117898.8741, P=2059273.185, Q=117963.2369, R=117963.232, S=117963.232, T=117963.232, U=117963.232, V=117963.232, W=117963.232, X=117963.232, Y=117963.232, Z=94095.6744, AA=117898.8741, AB=119428.8155
[27] A="Counterfactual funding scenarios"
[29] C="Probability of scenarios in the absence of philanthropic funding"
[30] E="Scenario 1: Domestic governments would replace the grantee's costs"
    F:AB  =Inputs!F114   <- as written in F30
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0
[31] E="Scenario 2: Global Fund and/or PMI would replace the grantee's costs"
    F:AB  =Inputs!F115   <- as written in F31
        values: F=%, G=input, H=-, I=0.5, J=0.3, K=0.4, L=0.15, M=0.15, N=0.15, O=0.15, P=0.35, Q=0.2, R=0.1, S=0.1, T=0.2, U=0.1, V=0.2, W=0.2, X=0.2, Y=0.2, Z=0.15, AA=0.65, AB=0.4
[32] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    F:AB  =Inputs!F116   <- as written in F32
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0
[33] E="Scenario 4: Distributions would go unfunded" | F="%" | G="calc" | H="-"
    I:AB  =1-SUM(I30:I32)   <- as written in I33  fmt 0%
        values: I=0.5, J=0.7, K=0.6, L=0.85, M=0.85, N=0.85, O=0.85, P=0.65, Q=0.8, R=0.9, S=0.9, T=0.8, U=0.9, V=0.8, W=0.8, X=0.8, Y=0.8, Z=0.85, AA=0.35, AB=0.6
[35] C="Proportion of the program that would still occur in each scenario"
[36] E="Scenario 1: Domestic governments would replace the grantee's costs"
    F:AB  =Inputs!F119   <- as written in F36
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[37] E="Scenario 2: Global Fund and/or PMI would replace the grantee's costs"
    F:AB  =Inputs!F120   <- as written in F37
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[38] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" | F="%" | G="calc" | H="-"
    I:AB  =I20/I24   <- as written in I38  fmt 0%
        values: I=0, J=0, K=0, L=0.4669852225, M=0.4669852225, N=0.4669852225, O=0.4669852225, P=0, Q=0.09725206705, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0.4669852225, AB=0
[39] E="Scenario 4: Distributions would go unfunded"
    F:AB  =Inputs!F121   <- as written in F39
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[41] A="Value of spending"
[43] C="Cost-effectiveness of the program (before leverage and funging)"
[44] E="Units of value generated per dollar (before final adjustments)" | G="main"
    F,H:AB  ='Main CEA'!F134   <- as written in F44
        values: F=UoV, H=-, I=0.06796093089, J=0.05618991715, K=0.03606427168, L=0.03518885848, M=0.03881200618, N=0.04235610585, O=0.04461153055, P=0.0345320677, Q=0.1657039458, R=0.1668704711, S=0.04324065542, T=0.2064732906, U=0.08287583514, V=0.08776682545, W=0.05349262701, X=0.08292916954, Y=0.1876342779, Z=0.01490931448, AA=0.04103332173, AB=0.02596393012
[45] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:AB  ='Main CEA'!F163   <- as written in F45
        values: F=%, H=-0.08, I=-, J=-, K=, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[46] E="Total supplemental intervention-level adjustment" | G="main"
    F,H:AB  ='Main CEA'!F179   <- as written in F46
        values: F=%, H=-, I=0.191, J=0.241, K=0.141, L=0.181, M=0.181, N=0.181, O=0.181, P=0.181, Q=0.341, R=0.341, S=0.341, T=0.341, U=0.341, V=0.341, W=0.341, X=0.341, Y=0.341, Z=0.341, AA=0.291, AB=0.181
[47] E="Units of value generated per dollar donated to grantee (after supplemental adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =I44*(1+$H45)*(1+I46)   <- as written in I47  fmt #,##0.000
        values: I=0.07446615119, J=0.06415315221, K=0.03785738726, L=0.03823339852, M=0.04217002095, N=0.04602075612, O=0.04847132017, P=0.03751978219, Q=0.2044322721, R=0.2058714376, S=0.05334686141, T=0.2547302281, U=0.1022455753, V=0.1082796879, W=0.0659949238, X=0.102311375, Y=0.2314881613, Z=0.01839391945, AA=0.04873609689, AB=0.02821032935
[49] C="Lives saved by the program (before leverage and funging)"
[50] E="Total lives saved (before final adjustments)" | G="main"
    F,H:AB  ='Main CEA'!F145   <- as written in F50
        values: F=#, H=-, I=461.9460364, J=412.4010505, K=238.9226397, L=236.0994739, M=253.6065517, N=279.8001696, O=302.089067, P=4167.173555, Q=1173.253512, R=1196.368218, S=297.8170764, T=1534.513772, U=584.5709362, V=620.9759804, W=356.0703458, X=580.555465, Y=1409.415407, Z=103.4152018, AA=263.5530278, AB=142.9450315
[51] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:AB  ='Main CEA'!F163   <- as written in F51
        values: F=%, H=-0.08, I=-, J=-, K=, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[52] E="Total supplemental intervention-level adjustment affecting lives saved" | G="main"
    F,H:AB  ='Main CEA'!F204   <- as written in F52
        values: F=%, H=-, I=-0.198, J=-0.148, K=-0.248, L=-0.208, M=-0.208, N=-0.208, O=-0.208, P=-0.208, Q=-0.048, R=-0.048, S=-0.048, T=-0.048, U=-0.048, V=-0.048, W=-0.048, X=-0.048, Y=-0.048, Z=-0.048, AA=-0.098, AB=-0.208
[53] E="Total lives saved (after supplemental adjustments)" | F="#" | G="calc" | H="-"
    I:AB  =I50*(1+$H51)*(1+I52)   <- as written in I53  fmt 0
        values: I=340.8422635, J=323.2564394, K=165.296239, L=172.0315207, M=184.7878778, N=203.8735955, O=220.1141778, P=3036.369339, Q=1027.582356, R=1047.82714, S=260.8401082, T=1343.988542, U=511.9906088, V=543.8756026, W=311.8606517, X=508.4736985, Y=1234.42239, Z=90.57517031, AA=218.7068446, AB=104.1554678
[55] C="Counterfactual value of spending from non-philanthropic actors"
[56] E="Counterfactual value per dollar spent by domestic governments on malaria programs"
    F:AB  =Inputs!F124   <- as written in F56
        values: F=UoV, G=input, H=0.005057, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[57] E="Counterfactual value per dollar spent by the Global Fund or PMI"
    F:AB  =Inputs!F125   <- as written in F57
        values: F=UoV, G=input, H=0.015433, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[59] A="Value generated across different counterfactual scenarios" [note]
[61] C="Scenario 1: Domestic governments would replace philanthropic spending"
[62] D="Hypothetical impact of shifting government spending"
[63] E="Amount of spending domestic governments would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:AB  =I19   <- as written in I63  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=17456907.13, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000
[64] E="Value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I63*I47   <- as written in I64  fmt #,##0
        values: I=74466.15119, J=64153.15221, K=37857.38726, L=38233.39852, M=42170.02095, N=46020.75612, O=48471.32017, P=654979.3533, Q=204432.2721, R=205871.4376, S=53346.86141, T=254730.2281, U=102245.5753, V=108279.6879, W=65994.9238, X=102311.375, Y=231488.1613, Z=18393.91945, AA=48736.09689, AB=28210.32935
[65] E="Value lost by shifting spending away from programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AB  =I63*$H56   <- as written in I65  fmt #,##0
        values: I=5057, J=5057, K=5057, L=5057, M=5057, N=5057, O=5057, P=88279.57936, Q=5057, R=5057, S=5057, T=5057, U=5057, V=5057, W=5057, X=5057, Y=5057, Z=5057, AA=5057, AB=5057
[66] E="Net value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I64-I65   <- as written in I66  fmt #,##0
        values: I=69409.15119, J=59096.15221, K=32800.38726, L=33176.39852, M=37113.02095, N=40963.75612, O=43414.32017, P=566699.7739, Q=199375.2721, R=200814.4376, S=48289.86141, T=249673.2281, U=97188.57533, V=103222.6879, W=60937.9238, X=97254.37504, Y=226431.1613, Z=13336.91945, AA=43679.09689, AB=23153.32935
[67] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AB  =-I66   <- as written in I67  fmt #,##0
        values: I=-69409.15119, J=-59096.15221, K=-32800.38726, L=-33176.39852, M=-37113.02095, N=-40963.75612, O=-43414.32017, P=-566699.7739, Q=-199375.2721, R=-200814.4376, S=-48289.86141, T=-249673.2281, U=-97188.57533, V=-103222.6879, W=-60937.9238, X=-97254.37504, Y=-226431.1613, Z=-13336.91945, AA=-43679.09689, AB=-23153.32935
[68] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AB  =F30   <- as written in F68
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0
[69] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I67*I68   <- as written in I69  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0
[71] C="Scenario 2: The Global Fund and/or PMI would replace philanthropic spending"
[72] D="Hypothetical impact of shifting Global Fund and/or PMI spending"
[73] E="Amount of spending Global Fund and/or PMI would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:AB  =I19   <- as written in I73  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=17456907.13, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000
[74] E="Value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I73*I47   <- as written in I74  fmt #,##0
        values: I=74466.15119, J=64153.15221, K=37857.38726, L=38233.39852, M=42170.02095, N=46020.75612, O=48471.32017, P=654979.3533, Q=204432.2721, R=205871.4376, S=53346.86141, T=254730.2281, U=102245.5753, V=108279.6879, W=65994.9238, X=102311.375, Y=231488.1613, Z=18393.91945, AA=48736.09689, AB=28210.32935
[75] E="Value lost by shifting spending away from programs the Global Fund and/or PMI would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AB  =I73*$H57   <- as written in I75  fmt #,##0
        values: I=15433, J=15433, K=15433, L=15433, M=15433, N=15433, O=15433, P=269412.4477, Q=15433, R=15433, S=15433, T=15433, U=15433, V=15433, W=15433, X=15433, Y=15433, Z=15433, AA=15433, AB=15433
[76] E="Net value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I74-I75   <- as written in I76  fmt #,##0
        values: I=59033.15119, J=48720.15221, K=22424.38726, L=22800.39852, M=26737.02095, N=30587.75612, O=33038.32017, P=385566.9056, Q=188999.2721, R=190438.4376, S=37913.86141, T=239297.2281, U=86812.57533, V=92846.68789, W=50561.9238, X=86878.37504, Y=216055.1613, Z=2960.919455, AA=33303.09689, AB=12777.32935
[77] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AB  =-I76   <- as written in I77  fmt #,##0
        values: I=-59033.15119, J=-48720.15221, K=-22424.38726, L=-22800.39852, M=-26737.02095, N=-30587.75612, O=-33038.32017, P=-385566.9056, Q=-188999.2721, R=-190438.4376, S=-37913.86141, T=-239297.2281, U=-86812.57533, V=-92846.68789, W=-50561.9238, X=-86878.37504, Y=-216055.1613, Z=-2960.919455, AA=-33303.09689, AB=-12777.32935
[78] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AB  =F31   <- as written in F78
        values: F=%, H=-, I=0.5, J=0.3, K=0.4, L=0.15, M=0.15, N=0.15, O=0.15, P=0.35, Q=0.2, R=0.1, S=0.1, T=0.2, U=0.1, V=0.2, W=0.2, X=0.2, Y=0.2, Z=0.15, AA=0.65, AB=0.4
[79] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I77*I78   <- as written in I79  fmt #,##0
        values: I=-29516.57559, J=-14616.04566, K=-8969.754906, L=-3420.059778, M=-4010.553143, N=-4588.163418, O=-4955.748026, P=-134948.4169, Q=-37799.85441, R=-19043.84376, S=-3791.386141, T=-47859.44562, U=-8681.257533, V=-18569.33758, W=-10112.38476, X=-17375.67501, Y=-43211.03226, Z=-444.1379182, AA=-21647.01298, AB=-5110.93174
[81] C="Scenario 3: The government would spend the same amount and the program would be smaller"
[82] D="Hypothetical impact of shifting government spending"
[83] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AB  =I21*(1-I38)   <- as written in I83  fmt "$"#,##0
        values: I=117963.232, J=108341.452, K=102950.5029, L=62841.84216, M=62841.84216, N=62841.84216, O=62841.84216, P=2059273.185, Q=106491.0683, R=117963.232, S=117963.232, T=117963.232, U=117963.232, V=117963.232, W=117963.232, X=117963.232, Y=117963.232, Z=94095.6744, AA=62841.84216, AB=119428.8155
[84] E="Value generated by shifting spending toward programs domestic governments would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:AB  =I83*$H56   <- as written in I84  fmt #,##0
        values: I=596.5400641, J=547.8827229, K=520.6206931, L=317.7911958, M=317.7911958, N=317.7911958, O=317.7911958, P=10413.7445, Q=538.5253324, R=596.5400641, S=596.5400641, T=596.5400641, U=596.5400641, V=596.5400641, W=596.5400641, X=596.5400641, Y=596.5400641, Z=475.8418254, AA=317.7911958, AB=603.9515199
[85] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[86] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I84-I85   <- as written in I86  fmt #,##0
        values: I=596.5400641, J=547.8827229, K=520.6206931, L=317.7911958, M=317.7911958, N=317.7911958, O=317.7911958, P=10413.7445, Q=538.5253324, R=596.5400641, S=596.5400641, T=596.5400641, U=596.5400641, V=596.5400641, W=596.5400641, X=596.5400641, Y=596.5400641, Z=475.8418254, AA=317.7911958, AB=603.9515199
[87] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AB  =-I86   <- as written in I87  fmt #,##0
        values: I=-596.5400641, J=-547.8827229, K=-520.6206931, L=-317.7911958, M=-317.7911958, N=-317.7911958, O=-317.7911958, P=-10413.7445, Q=-538.5253324, R=-596.5400641, S=-596.5400641, T=-596.5400641, U=-596.5400641, V=-596.5400641, W=-596.5400641, X=-596.5400641, Y=-596.5400641, Z=-475.8418254, AA=-317.7911958, AB=-603.9515199
[88] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AB  =F32   <- as written in F88
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0
[89] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AB  =I87*I88   <- as written in I89  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0
[91] C="Scenario 4: The grantee program would go unfunded"
[92] D="Hypothetical impact of shifting government spending"
[93] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AB  =I21   <- as written in I93  fmt "$"#,##0
        values: I=117963.232, J=108341.452, K=102950.5029, L=117898.8741, M=117898.8741, N=117898.8741, O=117898.8741, P=2059273.185, Q=117963.2369, R=117963.232, S=117963.232, T=117963.232, U=117963.232, V=117963.232, W=117963.232, X=117963.232, Y=117963.232, Z=94095.6744, AA=117898.8741, AB=119428.8155
[94] E="Value generated by shifting spending to programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AB  =I93*$H56   <- as written in I94  fmt #,##0
        values: I=596.5400641, J=547.8827229, K=520.6206931, L=596.2146064, M=596.2146064, N=596.2146064, O=596.2146064, P=10413.7445, Q=596.5400892, R=596.5400641, S=596.5400641, T=596.5400641, U=596.5400641, V=596.5400641, W=596.5400641, X=596.5400641, Y=596.5400641, Z=475.8418254, AA=596.2146064, AB=603.9515199
[95] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[96] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I94-I95   <- as written in I96  fmt #,##0
        values: I=596.5400641, J=547.8827229, K=520.6206931, L=596.2146064, M=596.2146064, N=596.2146064, O=596.2146064, P=10413.7445, Q=596.5400892, R=596.5400641, S=596.5400641, T=596.5400641, U=596.5400641, V=596.5400641, W=596.5400641, X=596.5400641, Y=596.5400641, Z=475.8418254, AA=596.2146064, AB=603.9515199
[97] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AB  =-I96   <- as written in I97  fmt #,##0
        values: I=-596.5400641, J=-547.8827229, K=-520.6206931, L=-596.2146064, M=-596.2146064, N=-596.2146064, O=-596.2146064, P=-10413.7445, Q=-596.5400892, R=-596.5400641, S=-596.5400641, T=-596.5400641, U=-596.5400641, V=-596.5400641, W=-596.5400641, X=-596.5400641, Y=-596.5400641, Z=-475.8418254, AA=-596.2146064, AB=-603.9515199
[98] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AB  =F33   <- as written in F98
        values: F=%, H=-, I=0.5, J=0.7, K=0.6, L=0.85, M=0.85, N=0.85, O=0.85, P=0.65, Q=0.8, R=0.9, S=0.9, T=0.8, U=0.9, V=0.8, W=0.8, X=0.8, Y=0.8, Z=0.85, AA=0.35, AB=0.6
[99] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AB  =I97*I98   <- as written in I99  fmt #,##0
        values: I=-298.2700321, J=-383.517906, K=-312.3724159, L=-506.7824155, M=-506.7824155, N=-506.7824155, O=-506.7824155, P=-6768.933924, Q=-477.2320713, R=-536.8860577, S=-536.8860577, T=-477.2320513, U=-536.8860577, V=-477.2320513, W=-477.2320513, X=-477.2320513, Y=-477.2320513, Z=-404.4655516, AA=-208.6751123, AB=-362.3709119
[101] A="Final leverage and funging adjustment"
[103] C="Change in value generated as a result of leverage and funging"
[104] E="Total value generated by grantee spending before adjusting for leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AB  =I19*I47   <- as written in I104  fmt #,##0
        values: I=74466.15119, J=64153.15221, K=37857.38726, L=38233.39852, M=42170.02095, N=46020.75612, O=48471.32017, P=654979.3533, Q=204432.2721, R=205871.4376, S=53346.86141, T=254730.2281, U=102245.5753, V=108279.6879, W=65994.9238, X=102311.375, Y=231488.1613, Z=18393.91945, AA=48736.09689, AB=28210.32935
[105] E="Change in value generated as a result of crowding funding into the program (leverage)" | F="UoV" | G="calc" | H="-"
    I:AB  =SUM(I89,I99)   <- as written in I105  fmt #,##0
        values: I=-298.2700321, J=-383.517906, K=-312.3724159, L=-506.7824155, M=-506.7824155, N=-506.7824155, O=-506.7824155, P=-6768.933924, Q=-477.2320713, R=-536.8860577, S=-536.8860577, T=-477.2320513, U=-536.8860577, V=-477.2320513, W=-477.2320513, X=-477.2320513, Y=-477.2320513, Z=-404.4655516, AA=-208.6751123, AB=-362.3709119
[106] E="Change in value generated as a result of crowding funding out of the program (funging)" | F="UoV" | G="calc" | H="-"
    I:AB  =SUM(I69,I79)   <- as written in I106  fmt #,##0
        values: I=-29516.57559, J=-14616.04566, K=-8969.754906, L=-3420.059778, M=-4010.553143, N=-4588.163418, O=-4955.748026, P=-134948.4169, Q=-37799.85441, R=-19043.84376, S=-3791.386141, T=-47859.44562, U=-8681.257533, V=-18569.33758, W=-10112.38476, X=-17375.67501, Y=-43211.03226, Z=-444.1379182, AA=-21647.01298, AB=-5110.93174
[107] E="Total expected change in value generated as a result of leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AB  =SUM(I69,I79,I89,I99)   <- as written in I107  fmt #,##0
        values: I=-29814.84563, J=-14999.56357, K=-9282.127322, L=-3926.842193, M=-4517.335558, N=-5094.945834, O=-5462.530441, P=-141717.3509, Q=-38277.08648, R=-19580.72982, S=-4328.272199, T=-48336.67767, U=-9218.143591, V=-19046.56963, W=-10589.61681, X=-17852.90706, Y=-43688.26431, Z=-848.6034698, AA=-21855.68809, AB=-5473.302652
[108] E="Total value generated by grantee spending after adjusting for leverage and funging" | F="UOV" | G="calc" | H="-"
    I:AB  =SUM(I104,I107)   <- as written in I108  fmt #,##0
        values: I=44651.30556, J=49153.58864, K=28575.25994, L=34306.55633, M=37652.68539, N=40925.81029, O=43008.78973, P=513262.0024, Q=166155.1856, R=186290.7078, S=49018.58921, T=206393.5504, U=93027.43174, V=89233.11826, W=55405.30699, X=84458.46798, Y=187799.897, Z=17545.31598, AA=26880.4088, AB=22737.0267
[110] C="Final leverage and funging adjustment"
[111] E="Adjustment for the possibility of crowding funding into the program (leverage)" | F="%" | G="calc" | H="-"
    I:AB  =I105/I104   <- as written in I111  fmt 0%
        values: I=-0.004005444451, J=-0.005978161521, K=-0.008251293564, L=-0.01325496647, M=-0.01201759933, N=-0.01101204018, O=-0.01045530457, P=-0.01033457603, Q=-0.002334426295, R=-0.002607870542, S=-0.01006406082, T=-0.001873480249, U=-0.005250946615, V=-0.00440740143, W=-0.007231344834, X=-0.004664506279, Y=-0.002061582971, Z=-0.02198909007, AA=-0.00428173624, AB=-0.01284532724
[112] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="calc" | H="-"
    I:AB  =I106/I104   <- as written in I112  fmt 0%
        values: I=-0.3963757375, J=-0.2278305143, K=-0.2369353924, L=-0.08945215206, M=-0.09510436685, N=-0.09969769741, O=-0.1022408304, P=-0.206034612, Q=-0.1849016011, R=-0.09250357399, S=-0.07107046302, T=-0.1878828672, U=-0.0849059483, V=-0.1714941919, W=-0.1532297361, X=-0.1698313115, Y=-0.1866662728, Z=-0.0241459097, AA=-0.444167965, AB=-0.1811723527
[113] E="Adjustment for leverage and funging" | F="%" | G="calc" | H="-"
    I:AB  =I107/I104   <- as written in I113  fmt 0%
        values: I=-0.4003811819, J=-0.2338086758, K=-0.2451866859, L=-0.1027071185, M=-0.1071219662, N=-0.1107097376, O=-0.112696135, P=-0.2163691881, Q=-0.1872360274, R=-0.09511144453, S=-0.08113452384, T=-0.1897563475, U=-0.09015689492, V=-0.1759015934, W=-0.160461081, X=-0.1744958178, Y=-0.1887278557, Z=-0.04613499977, AA=-0.4484497013, AB=-0.19401768
[115] C="Leverage and funging adjustment for counterfactual impact estimates"
[116] E="Leverage and funging adjustment for counterfactual impact estimates" | F="%" | G="calc" | H="-"
    I:AB  =((MIN(I67,0)*I68)+(MIN(I77,0)*I78)+I105)/I104   <- as written in I116  fmt 0%
        values: I=-0.4003811819, J=-0.2338086758, K=-0.2451866859, L=-0.1027071185, M=-0.1071219662, N=-0.1107097376, O=-0.112696135, P=-0.2163691881, Q=-0.1872360274, R=-0.09511144453, S=-0.08113452384, T=-0.1897563475, U=-0.09015689492, V=-0.1759015934, W=-0.160461081, X=-0.1744958178, Y=-0.1887278557, Z=-0.04613499977, AA=-0.4484497013, AB=-0.19401768
```
