# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation"
[2] I="Chad" | J:L="DRC" | M="Nigeria" | N="Zambia"
[3] A="Supplemental calculations for the leverage/funging adjustment" | F="unit" | G="type" | H="All locations" | K="Ituri" | L="Kasai Oriental" | M="PMI states"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:N  ='Main CEA'!F239   <- as written in F4
        values: F=xcash, H=-, I=11.173963, J=12.00897935, K=18.47067358, L=12.76175008, M=14.76606736, N=9.16033271
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:N  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=1000000, I=25889129, J=-, K=9980000, L=4880000, M=45800000, N=9760000
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee"
    F:N  =Inputs!F11   <- as written in F11
        values: F=%, G=input, H=-, I=0.957403, J=0.944143, K=0.944143, L=0.944143, M=0.962933, N=0.95396
[12] E="Percentage of total costs covered by other philanthropic actors"
    F:N  =Inputs!F12   <- as written in F12
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0
[13] E="Percentage of total costs covered by domestic governments"
    F:N  =Inputs!F13   <- as written in F13
        values: F=%, G=input, H=-, I=0.042597, J=0.0560289, K=0.0560289, L=0.0560289, M=0.0386617, N=0.04604
[15] C="Total costs"
[16] E="Total spending by all contributors" | G="main"
    F,H:N  ='Main CEA'!F16   <- as written in F16
        values: F=$, H=-, I=27040994.23, J=1059161.589, K=10570432.66, L=5168708.554, M=47563018.4, N=10231036.94
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | G="main"
    F,H:N  ='Main CEA'!F19   <- as written in F19
        values: F=$, H=-, I=25889129, J=1000000, K=9980000, L=4880000, M=45800000, N=9760000
[20] E="Total spending contributed by other philanthropic actors" | G="main"
    F,H:N  ='Main CEA'!F20   <- as written in F20
        values: F=$, H=-, I=0, J=0, K=0, L=0, M=0, N=0
[21] E="Total spending contributed by domestic governments" | G="main"
    F,H:N  ='Main CEA'!F21   <- as written in F21
        values: F=$, H=-, I=1151865.231, J=59343.65875, K=592249.7143, L=289597.0547, M=1838867.149, N=471036.9408
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" | G="main"
    F,H:N  ='Main CEA'!F24   <- as written in F24
        values: F=$, H=-, I=25889129, J=1000000, K=9980000, L=4880000, M=45800000, N=9760000
[25] E="Total spending causally downstream of donations to grantee" | G="main"
    F,H:N  ='Main CEA'!F25   <- as written in F25
        values: F=$, H=-, I=1151865.231, J=59343.65875, K=592249.7143, L=289597.0547, M=1838867.149, N=471036.9408
[27] A="Counterfactual funding scenarios"
[29] C="Probability of scenarios in the absence of philanthropic funding"
[30] E="Scenario 1: Domestic governments would replace philanthropic costs"
    F:N  =Inputs!F227   <- as written in F30
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0
[31] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
    F:N  =Inputs!F228   <- as written in F31
        values: F=%, G=input, H=-, I=0.25, J=0.15, K=0.15, L=0.15, M=0.2, N=0.25
[32] E="Scenario 3: Other upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    F:N  =Inputs!F229   <- as written in F32
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0
[33] E="Scenario 4: Distributions would go unfunded" | F="%" | G="calc" | H="-"
    I:N  =1-SUM(I30:I32)   <- as written in I33  fmt 0%
        values: I=0.75, J=0.85, K=0.85, L=0.85, M=0.8, N=0.75
[35] C="Proportion of the program that would still occur in each scenario"
[36] E="Scenario 1: Domestic governments would replace philanthropic costs"
    F:N  =Inputs!F232   <- as written in F36
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-
[37] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
    F:N  =Inputs!F233   <- as written in F37
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-
[38] E="Scenario 3: Other upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" | F="%" | G="calc" | H="-"
    I:N  =I20/I24   <- as written in I38  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0
[39] E="Scenario 4: Distributions would go unfunded"
    F:N  =Inputs!F234   <- as written in F39
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-
[41] A="Value of spending"
[43] C="Cost-effectiveness of the program (before leverage and funging)"
[44] E="Units of value generated per dollar spent (before final adjustments)" | G="main"
    F,H:N  ='Main CEA'!F179   <- as written in F44
        values: F=UoV, H=-, I=0.03069685779, J=0.03676399124, K=0.05761167457, L=0.03919269263, M=0.03969148847, N=0.02457409682
[45] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:N  ='Main CEA'!F208   <- as written in F45
        values: F=%, H=-, I=-0.04, J=-0.2, K=-0.2, L=-0.2, M=-0.04, N=-0.04
[46] E="Total supplemental intervention-level adjustment" | G="main"
    F,H:N  ='Main CEA'!F225   <- as written in F46
        values: F=%, H=-, I=0.529, J=0.529, K=0.529, L=0.529, M=0.529, N=0.529
[47] E="Units of value generated per dollar donated to grantee (after supplemental adjustments)" | F="UoV" | G="calc" | H="-"
    I:N  =I44*(1+I45)*(1+I46)   <- as written in I47  fmt #,##0.000
        values: I=0.04505807574, J=0.04496971409, K=0.07047060034, L=0.04794050162, M=0.05826075443, N=0.03607084228
[49] C="Lives saved by the program (before leverage and funging)"
[50] E="Total lives saved (before final adjustments)" | G="main"
    F,H:N  ='Main CEA'!F190   <- as written in F50
        values: F=#, H=-, I=6491.627201, J=228.6075373, K=4399.011052, L=1230.140206, M=12886.30168, N=1505.392181
[51] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:N  ='Main CEA'!F208   <- as written in F51
        values: F=%, H=-, I=-0.04, J=-0.2, K=-0.2, L=-0.2, M=-0.04, N=-0.04
[52] E="Total supplemental intervention-level adjustment affecting lives saved" | G="main"
    F,H:N  ='Main CEA'!F250   <- as written in F52
        values: F=%, H=-, I=0.014, J=0.014, K=0.014, L=0.014, M=0.014, N=0.014
[53] E="Total lives saved (after supplemental adjustments)" | F="#" | G="calc" | H="-"
    I:N  =I50*(1+I51)*(1+I52)   <- as written in I53  fmt 0
        values: I=6319.209582, J=185.4464342, K=3568.477765, L=997.8897353, M=12544.04151, N=1465.408965
[55] C="Counterfactual value of spending from non-philanthropic actors"
[56] E="Counterfactual value per dollar spent by domestic governments on malaria programs"
    F:N  =Inputs!F237   <- as written in F56
        values: F=UoV, G=input, H=0.005057, I=-, J=-, K=-, L=-, M=-, N=-
[57] E="Counterfactual value per dollar spent by the Global Fund or PMI"
    F:N  =Inputs!F238   <- as written in F57
        values: F=UoV, G=input, H=0.015433, I=-, J=-, K=-, L=-, M=-, N=-
[59] A="Value generated across different counterfactual scenarios" [note]
[61] C="Scenario 1: Domestic governments would replace philanthropic spending"
[62] D="Hypothetical impact of shifting government spending"
[63] E="Amount of spending domestic governments would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:N  =I19   <- as written in I63  fmt "$"#,##0
        values: I=25889129, J=1000000, K=9980000, L=4880000, M=45800000, N=9760000
[64] E="Value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:N  =I63*I47   <- as written in I64  fmt #,##0
        values: I=1166514.335, J=44969.71409, K=703296.5914, L=233949.6479, M=2668342.553, N=352051.4206
[65] E="Value lost by shifting spending away from programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:N  =I63*$H56   <- as written in I65  fmt #,##0
        values: I=130921.3254, J=5057, K=50468.86, L=24678.16, M=231610.6, N=49356.32
[66] E="Net value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:N  =I64-I65   <- as written in I66  fmt #,##0
        values: I=1035593.01, J=39912.71409, K=652827.7314, L=209271.4879, M=2436731.953, N=302695.1006
[67] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:N  =-I66   <- as written in I67  fmt #,##0
        values: I=-1035593.01, J=-39912.71409, K=-652827.7314, L=-209271.4879, M=-2436731.953, N=-302695.1006
[68] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:N  =F30   <- as written in F68
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0
[69] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:N  =I67*I68   <- as written in I69  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0
[71] C="Scenario 2: The Global Fund and/or PMI would replace philanthropic spending"
[72] D="Hypothetical impact of shifting Global Fund and/or PMI spending"
[73] E="Amount of spending the Global Fund and/or PMI would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:N  =I19   <- as written in I73  fmt "$"#,##0
        values: I=25889129, J=1000000, K=9980000, L=4880000, M=45800000, N=9760000
[74] E="Value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:N  =I73*I47   <- as written in I74  fmt #,##0
        values: I=1166514.335, J=44969.71409, K=703296.5914, L=233949.6479, M=2668342.553, N=352051.4206
[75] E="Value lost by shifting spending away from programs the Global Fund and/or PMI would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:N  =I73*$H57   <- as written in I75  fmt #,##0
        values: I=399546.9279, J=15433, K=154021.34, L=75313.04, M=706831.4, N=150626.08
[76] E="Net value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:N  =I74-I75   <- as written in I76  fmt #,##0
        values: I=766967.4075, J=29536.71409, K=549275.2514, L=158636.6079, M=1961511.153, N=201425.3406
[77] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:N  =-I76   <- as written in I77  fmt #,##0
        values: I=-766967.4075, J=-29536.71409, K=-549275.2514, L=-158636.6079, M=-1961511.153, N=-201425.3406
[78] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:N  =F31   <- as written in F78
        values: F=%, H=-, I=0.25, J=0.15, K=0.15, L=0.15, M=0.2, N=0.25
[79] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:N  =I77*I78   <- as written in I79  fmt #,##0
        values: I=-191741.8519, J=-4430.507114, K=-82391.28771, L=-23795.49119, M=-392302.2306, N=-50356.33516
[81] C="Scenario 3: Other upstream costs would stay the same and the program would be smaller"
[82] D="Hypothetical impact of shifting government spending"
[83] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:N  =I21*(1-I38)   <- as written in I83  fmt "$"#,##0
        values: I=1151865.231, J=59343.65875, K=592249.7143, L=289597.0547, M=1838867.149, N=471036.9408
[84] E="Value generated by shifting spending toward programs domestic governments would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:N  =I83*$H56   <- as written in I84  fmt #,##0
        values: I=5824.982475, J=300.1008823, K=2995.006805, L=1464.492306, M=9299.15117, N=2382.033809
[85] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:N  entered values: I=0, J=0, K=0, L=0, M=0, N=0  fmt #,##0
[86] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:N  =I84-I85   <- as written in I86  fmt #,##0
        values: I=5824.982475, J=300.1008823, K=2995.006805, L=1464.492306, M=9299.15117, N=2382.033809
[87] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:N  =-I86   <- as written in I87  fmt #,##0
        values: I=-5824.982475, J=-300.1008823, K=-2995.006805, L=-1464.492306, M=-9299.15117, N=-2382.033809
[88] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:N  =F32   <- as written in F88
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0
[89] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:N  =I87*I88   <- as written in I89  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0
[91] C="Scenario 4: The grantee program would go unfunded"
[92] D="Hypothetical impact of shifting government spending"
[93] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:N  =I21   <- as written in I93  fmt "$"#,##0
        values: I=1151865.231, J=59343.65875, K=592249.7143, L=289597.0547, M=1838867.149, N=471036.9408
[94] E="Value generated by shifting spending to programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:N  =I93*$H56   <- as written in I94  fmt #,##0
        values: I=5824.982475, J=300.1008823, K=2995.006805, L=1464.492306, M=9299.15117, N=2382.033809
[95] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:N  entered values: I=0, J=0, K=0, L=0, M=0, N=0  fmt #,##0
[96] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:N  =I94-I95   <- as written in I96  fmt #,##0
        values: I=5824.982475, J=300.1008823, K=2995.006805, L=1464.492306, M=9299.15117, N=2382.033809
[97] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:N  =-I96   <- as written in I97  fmt #,##0
        values: I=-5824.982475, J=-300.1008823, K=-2995.006805, L=-1464.492306, M=-9299.15117, N=-2382.033809
[98] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:N  =F33   <- as written in F98
        values: F=%, H=-, I=0.75, J=0.85, K=0.85, L=0.85, M=0.8, N=0.75
[99] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:N  =I97*I98   <- as written in I99  fmt #,##0
        values: I=-4368.736856, J=-255.0857499, K=-2545.755784, L=-1244.81846, M=-7439.320936, N=-1786.525357
[101] A="Final leverage and funging adjustment"
[103] C="Change in value generated as a result of leverage and funging"
[104] E="Total value generated by grantee spending before adjusting for leverage and funging" | F="UoV" | G="calc" | H="-"
    I:N  =I19*I47   <- as written in I104  fmt #,##0
        values: I=1166514.335, J=44969.71409, K=703296.5914, L=233949.6479, M=2668342.553, N=352051.4206
[105] E="Change in value generated as a result of crowding funding into the program (leverage)" | F="UoV" | G="calc" | H="-"
    I:N  =SUM(I89,I99)   <- as written in I105  fmt #,##0
        values: I=-4368.736856, J=-255.0857499, K=-2545.755784, L=-1244.81846, M=-7439.320936, N=-1786.525357
[106] E="Change in value generated as a result of crowding funding out of the program (funging)" | F="UoV" | G="calc" | H="-"
    I:N  =SUM(I69,I79)   <- as written in I106  fmt #,##0
        values: I=-191741.8519, J=-4430.507114, K=-82391.28771, L=-23795.49119, M=-392302.2306, N=-50356.33516
[107] E="Total expected change in value generated as a result of leverage and funging" | F="UoV" | G="calc" | H="-"
    I:N  =SUM(I69,I79,I89,I99)   <- as written in I107  fmt #,##0
        values: I=-196110.5887, J=-4685.592863, K=-84937.04349, L=-25040.30965, M=-399741.5515, N=-52142.86051
[108] E="Total value generated by grantee spending after adjusting for leverage and funging" | F="UOV" | G="calc" | H="-"
    I:N  =SUM(I104,I107)   <- as written in I108  fmt #,##0
        values: I=970403.7466, J=40284.12123, K=618359.5479, L=208909.3383, M=2268601.001, N=299908.5601
[110] C="Final leverage and funging adjustment"
[111] E="Adjustment for the possibility of crowding funding into the program (leverage)" | F="%" | G="calc" | H="-"
    I:N  =I105/I104   <- as written in I111  fmt 0%
        values: I=-0.00374512059, J=-0.005672389854, K=-0.003619747082, L=-0.005320881954, M=-0.002787993216, N=-0.005074614822
[112] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="calc" | H="-"
    I:N  =I106/I104   <- as written in I112  fmt 0%
        values: I=-0.1643716207, J=-0.09852202095, K=-0.1171501309, L=-0.1017120197, M=-0.1470209401, N=-0.1430368753
[113] E="Adjustment for leverage and funging" | F="%" | G="calc" | H="-"
    I:N  =I107/I104   <- as written in I113  fmt 0%
        values: I=-0.1681167413, J=-0.1041944108, K=-0.1207698779, L=-0.1070329016, M=-0.1498089333, N=-0.1481114901
[115] C="Leverage and funging adjustment for counterfactual impact estimates"
[116] E="Leverage and funging adjustment for counterfactual impact estimates" | F="%" | G="calc" | H="-"
    I:N  =((MIN(I67,0)*I68)+(MIN(I77,0)*I78)+I105)/I104   <- as written in I116  fmt 0%
        values: I=-0.1681167413, J=-0.1041944108, K=-0.1207698779, L=-0.1070329016, M=-0.1498089333, N=-0.1481114901
```
