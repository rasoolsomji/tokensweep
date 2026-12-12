# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Malaria Consortium" | S="Malaria Consortium"
[2] I="Burkina Faso" | J="Chad" | K="Côte d'Ivoire" | L:O="DRC" | P="Mozambique" | Q:Y="Nigeria" | Z="South Sudan" | AA="Togo" | AB="Uganda"
[3] A="Supplemental calculations for the leverage/funging adjustment" | F="unit" | G="type" | H="Overall" | L="Haut-Katanga" | M="Haut-Lomami" | N="Lualaba" | O="Tanganyika" | P="Nampula" | Q="Bauchi" | R="Borno" | S="FCT (Abuja)" | T="Kebbi" | U="Kogi" | V="Nasarawa" | W="Oyo" | X="Plateau" | Y="Sokoto" | Z="Northern Bahr El Ghazal" | AB="Karamoja"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AB  ='Main CEA'!F193   <- as written in F4
        values: F=xcash, H=-, I=18.58283217, J=13.0441385, K=7.920555242, L=8.210814627, M=9.613321522, N=11.31594619, O=12.65687767, P=8.224345383, Q=42.13082475, R=40.41083897, S=12.65488137, T=38.14047605, U=22.38498696, V=19.20755083, W=15.86267302, X=19.0144513, Y=40.93606162, Z=6.648375632, AA=8.013238575, AB=7.568481094
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:AB  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=-, I=0.01, J=3359153, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=1087342, AA=0.01, AB=2731480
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
        values: F=$, H=-, I=0.01117963232, J=3723088.514, K=0.01102950503, L=0.01994019466, M=0.01994019466, N=0.01994019466, O=0.01994019466, P=0.01117963232, Q=0.01225692165, R=0.01117963232, S=0.01117963232, T=0.01117963232, U=0.01117963232, V=0.01117963232, W=0.01117963232, X=0.01117963232, Y=0.01117963232, Z=1189656.179, AA=0.01994019466, AB=3057697.421
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | G="main"
    F,H:AB  ='Main CEA'!F19   <- as written in F19
        values: F=$, H=-, I=0.01, J=3359153, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=1087342, AA=0.01, AB=2731480
[20] E="Total spending contributed by other philanthropic actors" | G="main"
    F,H:AB  ='Main CEA'!F20   <- as written in F20
        values: F=$, H=-, I=0, J=0, K=0, L=0.008761205921, M=0.008761205921, N=0.008761205921, O=0.008761205921, P=0, Q=0.00107728928, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0.008761205921, AB=0
[21] E="Total spending contributed by domestic governments" | G="main"
    F,H:AB  ='Main CEA'!F21   <- as written in F21
        values: F=$, H=-, I=0.00117963232, J=363935.5136, K=0.001029505029, L=0.001178988741, M=0.001178988741, N=0.001178988741, O=0.001178988741, P=0.00117963232, Q=0.001179632369, R=0.00117963232, S=0.00117963232, T=0.00117963232, U=0.00117963232, V=0.00117963232, W=0.00117963232, X=0.00117963232, Y=0.00117963232, Z=102314.1788, AA=0.001178988741, AB=326217.4209
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" [note] | G="main"
    F,H:AB  ='Main CEA'!F24   <- as written in F24
        values: F=$, H=-, I=0.01, J=3359153, K=0.01, L=0.01876120592, M=0.01876120592, N=0.01876120592, O=0.01876120592, P=0.01, Q=0.01107728928, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=1087342, AA=0.01876120592, AB=2731480
[25] E="Total spending causally downstream of donations to grantee" [note] | G="main"
    F,H:AB  ='Main CEA'!F25   <- as written in F25
        values: F=$, H=-, I=0.00117963232, J=363935.5136, K=0.001029505029, L=0.001178988741, M=0.001178988741, N=0.001178988741, O=0.001178988741, P=0.00117963232, Q=0.001179632369, R=0.00117963232, S=0.00117963232, T=0.00117963232, U=0.00117963232, V=0.00117963232, W=0.00117963232, X=0.00117963232, Y=0.00117963232, Z=102314.1788, AA=0.001178988741, AB=326217.4209
[27] A="Counterfactual funding scenarios"
[29] C="Probability of scenarios in the absence of philanthropic funding"
[30] E="Scenario 1: Domestic governments would replace the grantee's costs"
    F:AB  =Inputs!F114   <- as written in F30
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0
[31] E="Scenario 2: Global Fund and/or PMI would replace the grantee's costs"
    F:AB  =Inputs!F115   <- as written in F31
        values: F=%, G=input, H=-, I=0.5, J=0.3, K=0.4, L=0.15, M=0.15, N=0.15, O=0.15, P=0.2, Q=0.2, R=0.1, S=0.1, T=0.2, U=0.1, V=0.2, W=0.2, X=0.2, Y=0.2, Z=0.15, AA=0.65, AB=0.4
[32] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    F:AB  =Inputs!F116   <- as written in F32
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0
[33] E="Scenario 4: Distributions would go unfunded" | F="%" | G="calc" | H="-"
    I:AB  =1-SUM(I30:I32)   <- as written in I33  fmt 0%
        values: I=0.5, J=0.7, K=0.6, L=0.85, M=0.85, N=0.85, O=0.85, P=0.8, Q=0.8, R=0.9, S=0.9, T=0.8, U=0.9, V=0.8, W=0.8, X=0.8, Y=0.8, Z=0.85, AA=0.35, AB=0.6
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
        values: F=UoV, H=-, I=0.1002407194, J=0.04943691538, K=0.03287968057, L=0.02569025765, M=0.03038678568, N=0.03608830807, O=0.04057864056, P=0.02649424558, Q=0.1405489938, R=0.1211797971, S=0.03732558228, T=0.1269867342, U=0.06672144663, V=0.0626381607, W=0.05126970534, X=0.06198186068, Y=0.136488274, Z=0.019445247, AA=0.04103332173, AB=0.02768676071
[45] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:AB  ='Main CEA'!F163   <- as written in F45
        values: F=%, H=-0.08, I=-, J=-, K=, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[46] E="Total supplemental intervention-level adjustment" | G="main"
    F,H:AB  ='Main CEA'!F179   <- as written in F46
        values: F=%, H=-, I=0.191, J=0.241, K=0.141, L=0.281, M=0.281, N=0.281, O=0.281, P=0.281, Q=0.341, R=0.341, S=0.341, T=0.341, U=0.341, V=0.341, W=0.341, X=0.341, Y=0.341, Z=0.341, AA=0.291, AB=0.281
[47] E="Units of value generated per dollar donated to grantee (after supplemental adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =I44*(1+$H45)*(1+I46)   <- as written in I47  fmt #,##0.000
        values: I=0.1098357611, J=0.05644311503, K=0.03451445829, L=0.03027648245, M=0.03581143466, N=0.04253079283, O=0.04782273947, P=0.0312239983, Q=0.1733981046, R=0.1495019393, S=0.04604931737, T=0.1566660737, U=0.08231558314, V=0.07727795162, W=0.06325246088, X=0.07646826116, Y=0.1683883134, Z=0.02398999013, AA=0.04873609689, AB=0.03262940123
[49] C="Lives saved by the program (before leverage and funging)"
[50] E="Total lives saved (before final adjustments)" | G="main"
    F,H:AB  ='Main CEA'!F145   <- as written in F50
        values: F=#, H=-, I=6.987069871e-06, J=1184.312711, K=2.162452366e-06, L=1.489969978e-06, M=1.750992139e-06, N=2.198945044e-06, O=2.618762912e-06, P=1.834030657e-06, Q=9.534629096e-06, R=7.844474767e-06, S=2.439490076e-06, T=8.309351623e-06, U=4.34265673e-06, V=3.94170644e-06, W=3.351321384e-06, X=3.904721686e-06, Y=9.613907696e-06, Z=140.5891919, AA=2.635530278e-06, AB=475.3958756
[51] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:AB  ='Main CEA'!F163   <- as written in F51
        values: F=%, H=-0.08, I=-, J=-, K=, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[52] E="Total supplemental intervention-level adjustment affecting lives saved" | G="main"
    F,H:AB  ='Main CEA'!F204   <- as written in F52
        values: F=%, H=-, I=-0.198, J=-0.148, K=-0.248, L=-0.108, M=-0.108, N=-0.108, O=-0.108, P=-0.108, Q=-0.048, R=-0.048, S=-0.048, T=-0.048, U=-0.048, V=-0.048, W=-0.048, X=-0.048, Y=-0.048, Z=-0.048, AA=-0.098, AB=-0.108
[53] E="Total lives saved (after supplemental adjustments)" | F="#" | G="calc" | H="-"
    I:AB  =I50*(1+$H51)*(1+I52)   <- as written in I53  fmt 0
        values: I=5.155339634e-06, J=928.3116756, K=1.496071045e-06, L=1.222728963e-06, M=1.436934189e-06, N=1.804542261e-06, O=2.149061596e-06, P=1.505078918e-06, Q=8.350809547e-06, R=6.87050478e-06, S=2.136602988e-06, T=7.277662525e-06, U=3.80347247e-06, V=3.452304168e-06, W=2.935221321e-06, X=3.419911441e-06, Y=8.420244916e-06, Z=123.1336378, AA=2.187068446e-06, AB=390.1288714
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
        values: I=0.01, J=3359153, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=1087342, AA=0.01, AB=2731480
[64] E="Value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I63*I47   <- as written in I64  fmt #,##0
        values: I=0.001098357611, J=189601.0592, K=0.0003451445829, L=0.0003027648245, M=0.0003581143466, N=0.0004253079283, O=0.0004782273947, P=0.000312239983, Q=0.001733981046, R=0.001495019393, S=0.0004604931737, T=0.001566660737, U=0.0008231558314, V=0.0007727795162, W=0.0006325246088, X=0.0007646826116, Y=0.001683883134, Z=26085.32384, AA=0.0004873609689, AB=89126.55688
[65] E="Value lost by shifting spending away from programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AB  =I63*$H56   <- as written in I65  fmt #,##0
        values: I=5.057e-05, J=16987.23672, K=5.057e-05, L=5.057e-05, M=5.057e-05, N=5.057e-05, O=5.057e-05, P=5.057e-05, Q=5.057e-05, R=5.057e-05, S=5.057e-05, T=5.057e-05, U=5.057e-05, V=5.057e-05, W=5.057e-05, X=5.057e-05, Y=5.057e-05, Z=5498.688494, AA=5.057e-05, AB=13813.09436
[66] E="Net value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I64-I65   <- as written in I66  fmt #,##0
        values: I=0.001047787611, J=172613.8225, K=0.0002945745829, L=0.0002521948245, M=0.0003075443466, N=0.0003747379283, O=0.0004276573947, P=0.000261669983, Q=0.001683411046, R=0.001444449393, S=0.0004099231737, T=0.001516090737, U=0.0007725858314, V=0.0007222095162, W=0.0005819546088, X=0.0007141126116, Y=0.001633313134, Z=20586.63535, AA=0.0004367909689, AB=75313.46252
[67] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AB  =-I66   <- as written in I67  fmt #,##0
        values: I=-0.001047787611, J=-172613.8225, K=-0.0002945745829, L=-0.0002521948245, M=-0.0003075443466, N=-0.0003747379283, O=-0.0004276573947, P=-0.000261669983, Q=-0.001683411046, R=-0.001444449393, S=-0.0004099231737, T=-0.001516090737, U=-0.0007725858314, V=-0.0007222095162, W=-0.0005819546088, X=-0.0007141126116, Y=-0.001633313134, Z=-20586.63535, AA=-0.0004367909689, AB=-75313.46252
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
        values: I=0.01, J=3359153, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=1087342, AA=0.01, AB=2731480
[74] E="Value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I73*I47   <- as written in I74  fmt #,##0
        values: I=0.001098357611, J=189601.0592, K=0.0003451445829, L=0.0003027648245, M=0.0003581143466, N=0.0004253079283, O=0.0004782273947, P=0.000312239983, Q=0.001733981046, R=0.001495019393, S=0.0004604931737, T=0.001566660737, U=0.0008231558314, V=0.0007727795162, W=0.0006325246088, X=0.0007646826116, Y=0.001683883134, Z=26085.32384, AA=0.0004873609689, AB=89126.55688
[75] E="Value lost by shifting spending away from programs the Global Fund and/or PMI would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AB  =I73*$H57   <- as written in I75  fmt #,##0
        values: I=0.00015433, J=51841.80825, K=0.00015433, L=0.00015433, M=0.00015433, N=0.00015433, O=0.00015433, P=0.00015433, Q=0.00015433, R=0.00015433, S=0.00015433, T=0.00015433, U=0.00015433, V=0.00015433, W=0.00015433, X=0.00015433, Y=0.00015433, Z=16780.94909, AA=0.00015433, AB=42154.93084
[76] E="Net value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I74-I75   <- as written in I76  fmt #,##0
        values: I=0.0009440276106, J=137759.2509, K=0.0001908145829, L=0.0001484348245, M=0.0002037843466, N=0.0002709779283, O=0.0003238973947, P=0.000157909983, Q=0.001579651046, R=0.001340689393, S=0.0003061631737, T=0.001412330737, U=0.0006688258314, V=0.0006184495162, W=0.0004781946088, X=0.0006103526116, Y=0.001529553134, Z=9304.374759, AA=0.0003330309689, AB=46971.62604
[77] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AB  =-I76   <- as written in I77  fmt #,##0
        values: I=-0.0009440276106, J=-137759.2509, K=-0.0001908145829, L=-0.0001484348245, M=-0.0002037843466, N=-0.0002709779283, O=-0.0003238973947, P=-0.000157909983, Q=-0.001579651046, R=-0.001340689393, S=-0.0003061631737, T=-0.001412330737, U=-0.0006688258314, V=-0.0006184495162, W=-0.0004781946088, X=-0.0006103526116, Y=-0.001529553134, Z=-9304.374759, AA=-0.0003330309689, AB=-46971.62604
[78] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AB  =F31   <- as written in F78
        values: F=%, H=-, I=0.5, J=0.3, K=0.4, L=0.15, M=0.15, N=0.15, O=0.15, P=0.2, Q=0.2, R=0.1, S=0.1, T=0.2, U=0.1, V=0.2, W=0.2, X=0.2, Y=0.2, Z=0.15, AA=0.65, AB=0.4
[79] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I77*I78   <- as written in I79  fmt #,##0
        values: I=-0.0004720138053, J=-41327.77528, K=-7.632583317e-05, L=-2.226522367e-05, M=-3.056765199e-05, N=-4.064668924e-05, O=-4.85846092e-05, P=-3.15819966e-05, Q=-0.0003159302092, R=-0.0001340689393, S=-3.061631737e-05, T=-0.0002824661474, U=-6.688258314e-05, V=-0.0001236899032, W=-9.563892175e-05, X=-0.0001220705223, Y=-0.0003059106269, Z=-1395.656214, AA=-0.0002164701298, AB=-18788.65042
[81] C="Scenario 3: The government would spend the same amount and the program would be smaller"
[82] D="Hypothetical impact of shifting government spending"
[83] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AB  =I21*(1-I38)   <- as written in I83  fmt "$"#,##0
        values: I=0.00117963232, J=363935.5136, K=0.001029505029, L=0.0006284184216, M=0.0006284184216, N=0.0006284184216, O=0.0006284184216, P=0.00117963232, Q=0.001064910683, R=0.00117963232, S=0.00117963232, T=0.00117963232, U=0.00117963232, V=0.00117963232, W=0.00117963232, X=0.00117963232, Y=0.00117963232, Z=102314.1788, AA=0.0006284184216, AB=326217.4209
[84] E="Value generated by shifting spending toward programs domestic governments would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:AB  =I83*$H56   <- as written in I84  fmt #,##0
        values: I=5.965400641e-06, J=1840.421892, K=5.206206931e-06, L=3.177911958e-06, M=3.177911958e-06, N=3.177911958e-06, O=3.177911958e-06, P=5.965400641e-06, Q=5.385253324e-06, R=5.965400641e-06, S=5.965400641e-06, T=5.965400641e-06, U=5.965400641e-06, V=5.965400641e-06, W=5.965400641e-06, X=5.965400641e-06, Y=5.965400641e-06, Z=517.4028022, AA=3.177911958e-06, AB=1649.681497
[85] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[86] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I84-I85   <- as written in I86  fmt #,##0
        values: I=5.965400641e-06, J=1840.421892, K=5.206206931e-06, L=3.177911958e-06, M=3.177911958e-06, N=3.177911958e-06, O=3.177911958e-06, P=5.965400641e-06, Q=5.385253324e-06, R=5.965400641e-06, S=5.965400641e-06, T=5.965400641e-06, U=5.965400641e-06, V=5.965400641e-06, W=5.965400641e-06, X=5.965400641e-06, Y=5.965400641e-06, Z=517.4028022, AA=3.177911958e-06, AB=1649.681497
[87] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AB  =-I86   <- as written in I87  fmt #,##0
        values: I=-5.965400641e-06, J=-1840.421892, K=-5.206206931e-06, L=-3.177911958e-06, M=-3.177911958e-06, N=-3.177911958e-06, O=-3.177911958e-06, P=-5.965400641e-06, Q=-5.385253324e-06, R=-5.965400641e-06, S=-5.965400641e-06, T=-5.965400641e-06, U=-5.965400641e-06, V=-5.965400641e-06, W=-5.965400641e-06, X=-5.965400641e-06, Y=-5.965400641e-06, Z=-517.4028022, AA=-3.177911958e-06, AB=-1649.681497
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
        values: I=0.00117963232, J=363935.5136, K=0.001029505029, L=0.001178988741, M=0.001178988741, N=0.001178988741, O=0.001178988741, P=0.00117963232, Q=0.001179632369, R=0.00117963232, S=0.00117963232, T=0.00117963232, U=0.00117963232, V=0.00117963232, W=0.00117963232, X=0.00117963232, Y=0.00117963232, Z=102314.1788, AA=0.001178988741, AB=326217.4209
[94] E="Value generated by shifting spending to programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AB  =I93*$H56   <- as written in I94  fmt #,##0
        values: I=5.965400641e-06, J=1840.421892, K=5.206206931e-06, L=5.962146064e-06, M=5.962146064e-06, N=5.962146064e-06, O=5.962146064e-06, P=5.965400641e-06, Q=5.965400892e-06, R=5.965400641e-06, S=5.965400641e-06, T=5.965400641e-06, U=5.965400641e-06, V=5.965400641e-06, W=5.965400641e-06, X=5.965400641e-06, Y=5.965400641e-06, Z=517.4028022, AA=5.962146064e-06, AB=1649.681497
[95] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[96] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I94-I95   <- as written in I96  fmt #,##0
        values: I=5.965400641e-06, J=1840.421892, K=5.206206931e-06, L=5.962146064e-06, M=5.962146064e-06, N=5.962146064e-06, O=5.962146064e-06, P=5.965400641e-06, Q=5.965400892e-06, R=5.965400641e-06, S=5.965400641e-06, T=5.965400641e-06, U=5.965400641e-06, V=5.965400641e-06, W=5.965400641e-06, X=5.965400641e-06, Y=5.965400641e-06, Z=517.4028022, AA=5.962146064e-06, AB=1649.681497
[97] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AB  =-I96   <- as written in I97  fmt #,##0
        values: I=-5.965400641e-06, J=-1840.421892, K=-5.206206931e-06, L=-5.962146064e-06, M=-5.962146064e-06, N=-5.962146064e-06, O=-5.962146064e-06, P=-5.965400641e-06, Q=-5.965400892e-06, R=-5.965400641e-06, S=-5.965400641e-06, T=-5.965400641e-06, U=-5.965400641e-06, V=-5.965400641e-06, W=-5.965400641e-06, X=-5.965400641e-06, Y=-5.965400641e-06, Z=-517.4028022, AA=-5.962146064e-06, AB=-1649.681497
[98] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AB  =F33   <- as written in F98
        values: F=%, H=-, I=0.5, J=0.7, K=0.6, L=0.85, M=0.85, N=0.85, O=0.85, P=0.8, Q=0.8, R=0.9, S=0.9, T=0.8, U=0.9, V=0.8, W=0.8, X=0.8, Y=0.8, Z=0.85, AA=0.35, AB=0.6
[99] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AB  =I97*I98   <- as written in I99  fmt #,##0
        values: I=-2.982700321e-06, J=-1288.295325, K=-3.123724159e-06, L=-5.067824155e-06, M=-5.067824155e-06, N=-5.067824155e-06, O=-5.067824155e-06, P=-4.772320513e-06, Q=-4.772320713e-06, R=-5.368860577e-06, S=-5.368860577e-06, T=-4.772320513e-06, U=-5.368860577e-06, V=-4.772320513e-06, W=-4.772320513e-06, X=-4.772320513e-06, Y=-4.772320513e-06, Z=-439.7923818, AA=-2.086751123e-06, AB=-989.8088985
[101] A="Final leverage and funging adjustment"
[103] C="Change in value generated as a result of leverage and funging"
[104] E="Total value generated by grantee spending before adjusting for leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AB  =I19*I47   <- as written in I104  fmt #,##0
        values: I=0.001098357611, J=189601.0592, K=0.0003451445829, L=0.0003027648245, M=0.0003581143466, N=0.0004253079283, O=0.0004782273947, P=0.000312239983, Q=0.001733981046, R=0.001495019393, S=0.0004604931737, T=0.001566660737, U=0.0008231558314, V=0.0007727795162, W=0.0006325246088, X=0.0007646826116, Y=0.001683883134, Z=26085.32384, AA=0.0004873609689, AB=89126.55688
[105] E="Change in value generated as a result of crowding funding into the program (leverage)" | F="UoV" | G="calc" | H="-"
    I:AB  =SUM(I89,I99)   <- as written in I105  fmt #,##0
        values: I=-2.982700321e-06, J=-1288.295325, K=-3.123724159e-06, L=-5.067824155e-06, M=-5.067824155e-06, N=-5.067824155e-06, O=-5.067824155e-06, P=-4.772320513e-06, Q=-4.772320713e-06, R=-5.368860577e-06, S=-5.368860577e-06, T=-4.772320513e-06, U=-5.368860577e-06, V=-4.772320513e-06, W=-4.772320513e-06, X=-4.772320513e-06, Y=-4.772320513e-06, Z=-439.7923818, AA=-2.086751123e-06, AB=-989.8088985
[106] E="Change in value generated as a result of crowding funding out of the program (funging)" | F="UoV" | G="calc" | H="-"
    I:AB  =SUM(I69,I79)   <- as written in I106  fmt #,##0
        values: I=-0.0004720138053, J=-41327.77528, K=-7.632583317e-05, L=-2.226522367e-05, M=-3.056765199e-05, N=-4.064668924e-05, O=-4.85846092e-05, P=-3.15819966e-05, Q=-0.0003159302092, R=-0.0001340689393, S=-3.061631737e-05, T=-0.0002824661474, U=-6.688258314e-05, V=-0.0001236899032, W=-9.563892175e-05, X=-0.0001220705223, Y=-0.0003059106269, Z=-1395.656214, AA=-0.0002164701298, AB=-18788.65042
[107] E="Total expected change in value generated as a result of leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AB  =SUM(I69,I79,I89,I99)   <- as written in I107  fmt #,##0
        values: I=-0.0004749965056, J=-42616.0706, K=-7.944955733e-05, L=-2.733304783e-05, M=-3.563547615e-05, N=-4.57145134e-05, O=-5.365243336e-05, P=-3.635431711e-05, Q=-0.00032070253, R=-0.0001394377999, S=-3.598517794e-05, T=-0.0002872384679, U=-7.225144371e-05, V=-0.0001284622237, W=-0.0001004112423, X=-0.0001268428428, Y=-0.0003106829474, Z=-1835.448596, AA=-0.0002185568809, AB=-19778.45932
[108] E="Total value generated by grantee spending after adjusting for leverage and funging" | F="UOV" | G="calc" | H="-"
    I:AB  =SUM(I104,I107)   <- as written in I108  fmt #,##0
        values: I=0.000623361105, J=146984.9886, K=0.0002656950256, L=0.0002754317767, M=0.0003224788705, N=0.0003795934149, O=0.0004245749613, P=0.0002758856659, Q=0.001413278516, R=0.001355581593, S=0.0004245079957, T=0.001279422269, U=0.0007509043877, V=0.0006443172924, W=0.0005321133665, X=0.0006378397688, Y=0.001373200187, Z=24249.87525, AA=0.000268804088, AB=69348.09757
[110] C="Final leverage and funging adjustment"
[111] E="Adjustment for the possibility of crowding funding into the program (leverage)" | F="%" | G="calc" | H="-"
    I:AB  =I105/I104   <- as written in I111  fmt 0%
        values: I=-0.002715600358, J=-0.006794768606, K=-0.00905048004, L=-0.01673848395, M=-0.01415141338, N=-0.01191565879, O=-0.01059710132, P=-0.01528414288, Q=-0.002752233494, R=-0.003591164504, S=-0.0116589363, T=-0.003046173559, U=-0.006522289429, V=-0.006175526671, W=-0.007544877222, X=-0.006240916742, Y=-0.002834116226, Z=-0.01685976315, AA=-0.00428173624, AB=-0.01110565619
[112] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="calc" | H="-"
    I:AB  =I106/I104   <- as written in I112  fmt 0%
        values: I=-0.4297451037, J=-0.2179722806, K=-0.2211416228, L=-0.07353966469, M=-0.08535723933, N=-0.09557002477, O=-0.1015931119, P=-0.1011465485, Q=-0.1821993441, R=-0.08967705699, S=-0.06648593099, T=-0.1802982233, U=-0.08125142359, V=-0.1600584651, W=-0.1512018986, X=-0.1596355409, Y=-0.1816697493, Z=-0.05350350343, AA=-0.444167965, AB=-0.2108086644
[113] E="Adjustment for leverage and funging" | F="%" | G="calc" | H="-"
    I:AB  =I107/I104   <- as written in I113  fmt 0%
        values: I=-0.4324607041, J=-0.2247670492, K=-0.2301921028, L=-0.09027814864, M=-0.09950865271, N=-0.1074856836, O=-0.1121902132, P=-0.1164306914, Q=-0.1849515776, R=-0.09326822149, S=-0.07814486729, T=-0.1833443969, U=-0.08777371302, V=-0.1662339918, W=-0.1587467758, X=-0.1658764576, Y=-0.1845038655, Z=-0.07036326659, AA=-0.4484497013, AB=-0.2219143206
[115] C="Leverage and funging adjustment for counterfactual impact estimates"
[116] E="Leverage and funging adjustment for counterfactual impact estimates" | F="%" | G="calc" | H="-"
    I:AB  =((MIN(I67,0)*I68)+(MIN(I77,0)*I78)+I105)/I104   <- as written in I116  fmt 0%
        values: I=-0.4324607041, J=-0.2247670492, K=-0.2301921028, L=-0.09027814864, M=-0.09950865271, N=-0.1074856836, O=-0.1121902132, P=-0.1164306914, Q=-0.1849515776, R=-0.09326822149, S=-0.07814486729, T=-0.1833443969, U=-0.08777371302, V=-0.1662339918, W=-0.1587467758, X=-0.1658764576, Y=-0.1845038655, Z=-0.07036326659, AA=-0.4484497013, AB=-0.2219143206
```
