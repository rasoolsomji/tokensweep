# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Malaria Consortium" | S="Malaria Consortium"
[2] I="Burkina Faso" | J="Chad" | K="Côte d'Ivoire" | L:O="DRC" | P="Mozambique" | Q:Y="Nigeria" | Z="South Sudan" | AA="Togo" | AB="Uganda"
[3] A="Supplemental calculations for the leverage/funging adjustment" | F="unit" | G="type" | H="All locations" | L="Haut-Katanga" | M="Haut-Lomami" | N="Lualaba" | O="Tanganyika" | P="Nampula" | Q="Bauchi" | R="Borno" | S="FCT (Abuja)" | T="Kebbi" | U="Kogi" | V="Nasarawa" | W="Oyo" | X="Plateau" | Y="Sokoto" | Z="Northern Bahr El Ghazal" | AB="Karamoja"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AB  ='Main CEA'!F193   <- as written in F4
        values: F=xcash, H=-, I=13.31086766, J=16.35764776, K=8.518485599, L=10.28276323, M=11.28600674, N=12.26736198, O=12.89188529, P=8.470949855, Q=49.5320273, R=55.53456784, S=14.61278558, T=61.52736635, U=27.73213049, V=26.60101901, W=16.51671098, X=25.17766224, Y=55.98446773, Z=5.230381871, AA=8.013238575, AB=6.664536426
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:AB  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=-, I=0.01, J=10427075, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=0.01, AA=0.01, AB=0.01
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
        values: F=$, H=-, I=0.01117963232, J=11556759.45, K=0.01102950503, L=0.01994019466, M=0.01994019466, N=0.01994019466, O=0.01994019466, P=0.01117963232, Q=0.01225692165, R=0.01117963232, S=0.01117963232, T=0.01117963232, U=0.01117963232, V=0.01117963232, W=0.01117963232, X=0.01117963232, Y=0.01117963232, Z=0.01094095674, AA=0.01994019466, AB=0.01119428815
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | G="main"
    F,H:AB  ='Main CEA'!F19   <- as written in F19
        values: F=$, H=-, I=0.01, J=10427075, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=0.01, AA=0.01, AB=0.01
[20] E="Total spending contributed by other philanthropic actors" | G="main"
    F,H:AB  ='Main CEA'!F20   <- as written in F20
        values: F=$, H=-, I=0, J=0, K=0, L=0.008761205921, M=0.008761205921, N=0.008761205921, O=0.008761205921, P=0, Q=0.00107728928, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0.008761205921, AB=0
[21] E="Total spending contributed by domestic governments" | G="main"
    F,H:AB  ='Main CEA'!F21   <- as written in F21
        values: F=$, H=-, I=0.00117963232, J=1129684.446, K=0.001029505029, L=0.001178988741, M=0.001178988741, N=0.001178988741, O=0.001178988741, P=0.00117963232, Q=0.001179632369, R=0.00117963232, S=0.00117963232, T=0.00117963232, U=0.00117963232, V=0.00117963232, W=0.00117963232, X=0.00117963232, Y=0.00117963232, Z=0.000940956744, AA=0.001178988741, AB=0.001194288155
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" [note] | G="main"
    F,H:AB  ='Main CEA'!F24   <- as written in F24
        values: F=$, H=-, I=0.01, J=10427075, K=0.01, L=0.01876120592, M=0.01876120592, N=0.01876120592, O=0.01876120592, P=0.01, Q=0.01107728928, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=0.01, AA=0.01876120592, AB=0.01
[25] E="Total spending causally downstream of donations to grantee" [note] | G="main"
    F,H:AB  ='Main CEA'!F25   <- as written in F25
        values: F=$, H=-, I=0.00117963232, J=1129684.446, K=0.001029505029, L=0.001178988741, M=0.001178988741, N=0.001178988741, O=0.001178988741, P=0.00117963232, Q=0.001179632369, R=0.00117963232, S=0.00117963232, T=0.00117963232, U=0.00117963232, V=0.00117963232, W=0.00117963232, X=0.00117963232, Y=0.00117963232, Z=0.000940956744, AA=0.001178988741, AB=0.001194288155
[27] A="Counterfactual funding scenarios"
[29] C="Probability of scenarios in the absence of philanthropic funding"
[30] E="Scenario 1: Domestic governments would replace the grantee's costs"
    F:AB  =Inputs!F114   <- as written in F30
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0
[31] E="Scenario 2: Global Fund and/or PMI would replace the grantee's costs"
    F:AB  =Inputs!F115   <- as written in F31
        values: F=%, G=input, H=-, I=0.5, J=0.1, K=0.4, L=0.15, M=0.15, N=0.15, O=0.15, P=0.35, Q=0.2, R=0.1, S=0.1, T=0.2, U=0.1, V=0.2, W=0.2, X=0.2, Y=0.2, Z=0.15, AA=0.65, AB=0.4
[32] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    F:AB  =Inputs!F116   <- as written in F32
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0
[33] E="Scenario 4: Distributions would go unfunded" | F="%" | G="calc" | H="-"
    I:AB  =1-SUM(I30:I32)   <- as written in I33  fmt 0%
        values: I=0.5, J=0.9, K=0.6, L=0.85, M=0.85, N=0.85, O=0.85, P=0.65, Q=0.8, R=0.9, S=0.9, T=0.8, U=0.9, V=0.8, W=0.8, X=0.8, Y=0.8, Z=0.85, AA=0.35, AB=0.6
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
        values: F=UoV, H=-, I=0.06796093089, J=0.0484726625, K=0.03606427168, L=0.0353913105, M=0.03903530324, N=0.04259979318, O=0.04486819401, P=0.03313614154, Q=0.1657039458, R=0.1668704711, S=0.04324065542, T=0.2064732906, U=0.08287583514, V=0.08776682545, W=0.05349262701, X=0.08292916954, Y=0.1876342779, Z=0.01490931448, AA=0.04103332173, AB=0.02537974198
[45] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:AB  ='Main CEA'!F163   <- as written in F45
        values: F=%, H=-0.08, I=-, J=-, K=, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[46] E="Total supplemental intervention-level adjustment" | G="main"
    F,H:AB  ='Main CEA'!F179   <- as written in F46
        values: F=%, H=-, I=0.191, J=0.341, K=0.141, L=0.181, M=0.181, N=0.181, O=0.181, P=0.181, Q=0.341, R=0.341, S=0.341, T=0.341, U=0.341, V=0.341, W=0.341, X=0.341, Y=0.341, Z=0.341, AA=0.291, AB=0.181
[47] E="Units of value generated per dollar donated to grantee (after supplemental adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =I44*(1+$H45)*(1+I46)   <- as written in I47  fmt #,##0.000
        values: I=0.07446615119, J=0.05980169318, K=0.03785738726, L=0.03845336668, M=0.04241263768, N=0.04628552728, O=0.04875019016, P=0.03600308051, Q=0.2044322721, R=0.2058714376, S=0.05334686141, T=0.2547302281, U=0.1022455753, V=0.1082796879, W=0.0659949238, X=0.102311375, Y=0.2314881613, Z=0.01839391945, AA=0.04873609689, AB=0.02757559725
[49] C="Lives saved by the program (before leverage and funging)"
[50] E="Total lives saved (before final adjustments)" | G="main"
    F,H:AB  ='Main CEA'!F145   <- as written in F50
        values: F=#, H=-, I=4.619460364e-06, J=3740.249881, K=2.389226397e-06, L=2.374578247e-06, M=2.55065626e-06, N=2.814099435e-06, O=3.038270756e-06, P=2.29062312e-06, Q=1.173253512e-05, R=1.196368218e-05, S=2.978170764e-06, T=1.534513772e-05, U=5.845709362e-06, V=6.209759804e-06, W=3.560703458e-06, X=5.80555465e-06, Y=1.409415407e-05, Z=1.034152018e-06, AA=2.635530278e-06, AB=1.397287699e-06
[51] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:AB  ='Main CEA'!F163   <- as written in F51
        values: F=%, H=-0.08, I=-, J=-, K=, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[52] E="Total supplemental intervention-level adjustment affecting lives saved" | G="main"
    F,H:AB  ='Main CEA'!F204   <- as written in F52
        values: F=%, H=-, I=-0.198, J=-0.048, K=-0.248, L=-0.208, M=-0.208, N=-0.208, O=-0.208, P=-0.208, Q=-0.048, R=-0.048, S=-0.048, T=-0.048, U=-0.048, V=-0.048, W=-0.048, X=-0.048, Y=-0.048, Z=-0.048, AA=-0.098, AB=-0.208
[53] E="Total lives saved (after supplemental adjustments)" | F="#" | G="calc" | H="-"
    I:AB  =I50*(1+$H51)*(1+I52)   <- as written in I53  fmt 0
        values: I=3.408422635e-06, J=3275.860456, K=1.65296239e-06, L=1.730212694e-06, M=1.858510177e-06, N=2.050465413e-06, O=2.213805604e-06, P=1.66903963e-06, Q=1.027582356e-05, R=1.04782714e-05, S=2.608401082e-06, T=1.343988542e-05, U=5.119906088e-06, V=5.438756026e-06, W=3.118606517e-06, X=5.084736985e-06, Y=1.23442239e-05, Z=9.057517031e-07, AA=2.187068446e-06, AB=1.018119709e-06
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
        values: I=0.01, J=10427075, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=0.01, AA=0.01, AB=0.01
[64] E="Value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I63*I47   <- as written in I64  fmt #,##0
        values: I=0.0007446615119, J=623556.74, K=0.0003785738726, L=0.0003845336668, M=0.0004241263768, N=0.0004628552728, O=0.0004875019016, P=0.0003600308051, Q=0.002044322721, R=0.002058714376, S=0.0005334686141, T=0.002547302281, U=0.001022455753, V=0.001082796879, W=0.000659949238, X=0.00102311375, Y=0.002314881613, Z=0.0001839391945, AA=0.0004873609689, AB=0.0002757559725
[65] E="Value lost by shifting spending away from programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AB  =I63*$H56   <- as written in I65  fmt #,##0
        values: I=5.057e-05, J=52729.71828, K=5.057e-05, L=5.057e-05, M=5.057e-05, N=5.057e-05, O=5.057e-05, P=5.057e-05, Q=5.057e-05, R=5.057e-05, S=5.057e-05, T=5.057e-05, U=5.057e-05, V=5.057e-05, W=5.057e-05, X=5.057e-05, Y=5.057e-05, Z=5.057e-05, AA=5.057e-05, AB=5.057e-05
[66] E="Net value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I64-I65   <- as written in I66  fmt #,##0
        values: I=0.0006940915119, J=570827.0217, K=0.0003280038726, L=0.0003339636668, M=0.0003735563768, N=0.0004122852728, O=0.0004369319016, P=0.0003094608051, Q=0.001993752721, R=0.002008144376, S=0.0004828986141, T=0.002496732281, U=0.0009718857533, V=0.001032226879, W=0.000609379238, X=0.0009725437504, Y=0.002264311613, Z=0.0001333691945, AA=0.0004367909689, AB=0.0002251859725
[67] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AB  =-I66   <- as written in I67  fmt #,##0
        values: I=-0.0006940915119, J=-570827.0217, K=-0.0003280038726, L=-0.0003339636668, M=-0.0003735563768, N=-0.0004122852728, O=-0.0004369319016, P=-0.0003094608051, Q=-0.001993752721, R=-0.002008144376, S=-0.0004828986141, T=-0.002496732281, U=-0.0009718857533, V=-0.001032226879, W=-0.000609379238, X=-0.0009725437504, Y=-0.002264311613, Z=-0.0001333691945, AA=-0.0004367909689, AB=-0.0002251859725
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
        values: I=0.01, J=10427075, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=0.01, AA=0.01, AB=0.01
[74] E="Value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I73*I47   <- as written in I74  fmt #,##0
        values: I=0.0007446615119, J=623556.74, K=0.0003785738726, L=0.0003845336668, M=0.0004241263768, N=0.0004628552728, O=0.0004875019016, P=0.0003600308051, Q=0.002044322721, R=0.002058714376, S=0.0005334686141, T=0.002547302281, U=0.001022455753, V=0.001082796879, W=0.000659949238, X=0.00102311375, Y=0.002314881613, Z=0.0001839391945, AA=0.0004873609689, AB=0.0002757559725
[75] E="Value lost by shifting spending away from programs the Global Fund and/or PMI would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AB  =I73*$H57   <- as written in I75  fmt #,##0
        values: I=0.00015433, J=160921.0485, K=0.00015433, L=0.00015433, M=0.00015433, N=0.00015433, O=0.00015433, P=0.00015433, Q=0.00015433, R=0.00015433, S=0.00015433, T=0.00015433, U=0.00015433, V=0.00015433, W=0.00015433, X=0.00015433, Y=0.00015433, Z=0.00015433, AA=0.00015433, AB=0.00015433
[76] E="Net value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I74-I75   <- as written in I76  fmt #,##0
        values: I=0.0005903315119, J=462635.6915, K=0.0002242438726, L=0.0002302036668, M=0.0002697963768, N=0.0003085252728, O=0.0003331719016, P=0.0002057008051, Q=0.001889992721, R=0.001904384376, S=0.0003791386141, T=0.002392972281, U=0.0008681257533, V=0.0009284668789, W=0.000505619238, X=0.0008687837504, Y=0.002160551613, Z=2.960919455e-05, AA=0.0003330309689, AB=0.0001214259725
[77] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AB  =-I76   <- as written in I77  fmt #,##0
        values: I=-0.0005903315119, J=-462635.6915, K=-0.0002242438726, L=-0.0002302036668, M=-0.0002697963768, N=-0.0003085252728, O=-0.0003331719016, P=-0.0002057008051, Q=-0.001889992721, R=-0.001904384376, S=-0.0003791386141, T=-0.002392972281, U=-0.0008681257533, V=-0.0009284668789, W=-0.000505619238, X=-0.0008687837504, Y=-0.002160551613, Z=-2.960919455e-05, AA=-0.0003330309689, AB=-0.0001214259725
[78] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AB  =F31   <- as written in F78
        values: F=%, H=-, I=0.5, J=0.1, K=0.4, L=0.15, M=0.15, N=0.15, O=0.15, P=0.35, Q=0.2, R=0.1, S=0.1, T=0.2, U=0.1, V=0.2, W=0.2, X=0.2, Y=0.2, Z=0.15, AA=0.65, AB=0.4
[79] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I77*I78   <- as written in I79  fmt #,##0
        values: I=-0.0002951657559, J=-46263.56915, K=-8.969754906e-05, L=-3.453055003e-05, M=-4.046945652e-05, N=-4.627879092e-05, O=-4.997578523e-05, P=-7.199528177e-05, Q=-0.0003779985441, R=-0.0001904384376, S=-3.791386141e-05, T=-0.0004785944562, U=-8.681257533e-05, V=-0.0001856933758, W=-0.0001011238476, X=-0.0001737567501, Y=-0.0004321103226, Z=-4.441379182e-06, AA=-0.0002164701298, AB=-4.857038901e-05
[81] C="Scenario 3: The government would spend the same amount and the program would be smaller"
[82] D="Hypothetical impact of shifting government spending"
[83] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AB  =I21*(1-I38)   <- as written in I83  fmt "$"#,##0
        values: I=0.00117963232, J=1129684.446, K=0.001029505029, L=0.0006284184216, M=0.0006284184216, N=0.0006284184216, O=0.0006284184216, P=0.00117963232, Q=0.001064910683, R=0.00117963232, S=0.00117963232, T=0.00117963232, U=0.00117963232, V=0.00117963232, W=0.00117963232, X=0.00117963232, Y=0.00117963232, Z=0.000940956744, AA=0.0006284184216, AB=0.001194288155
[84] E="Value generated by shifting spending toward programs domestic governments would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:AB  =I83*$H56   <- as written in I84  fmt #,##0
        values: I=5.965400641e-06, J=5712.814243, K=5.206206931e-06, L=3.177911958e-06, M=3.177911958e-06, N=3.177911958e-06, O=3.177911958e-06, P=5.965400641e-06, Q=5.385253324e-06, R=5.965400641e-06, S=5.965400641e-06, T=5.965400641e-06, U=5.965400641e-06, V=5.965400641e-06, W=5.965400641e-06, X=5.965400641e-06, Y=5.965400641e-06, Z=4.758418254e-06, AA=3.177911958e-06, AB=6.039515199e-06
[85] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[86] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I84-I85   <- as written in I86  fmt #,##0
        values: I=5.965400641e-06, J=5712.814243, K=5.206206931e-06, L=3.177911958e-06, M=3.177911958e-06, N=3.177911958e-06, O=3.177911958e-06, P=5.965400641e-06, Q=5.385253324e-06, R=5.965400641e-06, S=5.965400641e-06, T=5.965400641e-06, U=5.965400641e-06, V=5.965400641e-06, W=5.965400641e-06, X=5.965400641e-06, Y=5.965400641e-06, Z=4.758418254e-06, AA=3.177911958e-06, AB=6.039515199e-06
[87] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AB  =-I86   <- as written in I87  fmt #,##0
        values: I=-5.965400641e-06, J=-5712.814243, K=-5.206206931e-06, L=-3.177911958e-06, M=-3.177911958e-06, N=-3.177911958e-06, O=-3.177911958e-06, P=-5.965400641e-06, Q=-5.385253324e-06, R=-5.965400641e-06, S=-5.965400641e-06, T=-5.965400641e-06, U=-5.965400641e-06, V=-5.965400641e-06, W=-5.965400641e-06, X=-5.965400641e-06, Y=-5.965400641e-06, Z=-4.758418254e-06, AA=-3.177911958e-06, AB=-6.039515199e-06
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
        values: I=0.00117963232, J=1129684.446, K=0.001029505029, L=0.001178988741, M=0.001178988741, N=0.001178988741, O=0.001178988741, P=0.00117963232, Q=0.001179632369, R=0.00117963232, S=0.00117963232, T=0.00117963232, U=0.00117963232, V=0.00117963232, W=0.00117963232, X=0.00117963232, Y=0.00117963232, Z=0.000940956744, AA=0.001178988741, AB=0.001194288155
[94] E="Value generated by shifting spending to programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AB  =I93*$H56   <- as written in I94  fmt #,##0
        values: I=5.965400641e-06, J=5712.814243, K=5.206206931e-06, L=5.962146064e-06, M=5.962146064e-06, N=5.962146064e-06, O=5.962146064e-06, P=5.965400641e-06, Q=5.965400892e-06, R=5.965400641e-06, S=5.965400641e-06, T=5.965400641e-06, U=5.965400641e-06, V=5.965400641e-06, W=5.965400641e-06, X=5.965400641e-06, Y=5.965400641e-06, Z=4.758418254e-06, AA=5.962146064e-06, AB=6.039515199e-06
[95] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[96] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AB  =I94-I95   <- as written in I96  fmt #,##0
        values: I=5.965400641e-06, J=5712.814243, K=5.206206931e-06, L=5.962146064e-06, M=5.962146064e-06, N=5.962146064e-06, O=5.962146064e-06, P=5.965400641e-06, Q=5.965400892e-06, R=5.965400641e-06, S=5.965400641e-06, T=5.965400641e-06, U=5.965400641e-06, V=5.965400641e-06, W=5.965400641e-06, X=5.965400641e-06, Y=5.965400641e-06, Z=4.758418254e-06, AA=5.962146064e-06, AB=6.039515199e-06
[97] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AB  =-I96   <- as written in I97  fmt #,##0
        values: I=-5.965400641e-06, J=-5712.814243, K=-5.206206931e-06, L=-5.962146064e-06, M=-5.962146064e-06, N=-5.962146064e-06, O=-5.962146064e-06, P=-5.965400641e-06, Q=-5.965400892e-06, R=-5.965400641e-06, S=-5.965400641e-06, T=-5.965400641e-06, U=-5.965400641e-06, V=-5.965400641e-06, W=-5.965400641e-06, X=-5.965400641e-06, Y=-5.965400641e-06, Z=-4.758418254e-06, AA=-5.962146064e-06, AB=-6.039515199e-06
[98] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AB  =F33   <- as written in F98
        values: F=%, H=-, I=0.5, J=0.9, K=0.6, L=0.85, M=0.85, N=0.85, O=0.85, P=0.65, Q=0.8, R=0.9, S=0.9, T=0.8, U=0.9, V=0.8, W=0.8, X=0.8, Y=0.8, Z=0.85, AA=0.35, AB=0.6
[99] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AB  =I97*I98   <- as written in I99  fmt #,##0
        values: I=-2.982700321e-06, J=-5141.532819, K=-3.123724159e-06, L=-5.067824155e-06, M=-5.067824155e-06, N=-5.067824155e-06, O=-5.067824155e-06, P=-3.877510417e-06, Q=-4.772320713e-06, R=-5.368860577e-06, S=-5.368860577e-06, T=-4.772320513e-06, U=-5.368860577e-06, V=-4.772320513e-06, W=-4.772320513e-06, X=-4.772320513e-06, Y=-4.772320513e-06, Z=-4.044655516e-06, AA=-2.086751123e-06, AB=-3.623709119e-06
[101] A="Final leverage and funging adjustment"
[103] C="Change in value generated as a result of leverage and funging"
[104] E="Total value generated by grantee spending before adjusting for leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AB  =I19*I47   <- as written in I104  fmt #,##0
        values: I=0.0007446615119, J=623556.74, K=0.0003785738726, L=0.0003845336668, M=0.0004241263768, N=0.0004628552728, O=0.0004875019016, P=0.0003600308051, Q=0.002044322721, R=0.002058714376, S=0.0005334686141, T=0.002547302281, U=0.001022455753, V=0.001082796879, W=0.000659949238, X=0.00102311375, Y=0.002314881613, Z=0.0001839391945, AA=0.0004873609689, AB=0.0002757559725
[105] E="Change in value generated as a result of crowding funding into the program (leverage)" | F="UoV" | G="calc" | H="-"
    I:AB  =SUM(I89,I99)   <- as written in I105  fmt #,##0
        values: I=-2.982700321e-06, J=-5141.532819, K=-3.123724159e-06, L=-5.067824155e-06, M=-5.067824155e-06, N=-5.067824155e-06, O=-5.067824155e-06, P=-3.877510417e-06, Q=-4.772320713e-06, R=-5.368860577e-06, S=-5.368860577e-06, T=-4.772320513e-06, U=-5.368860577e-06, V=-4.772320513e-06, W=-4.772320513e-06, X=-4.772320513e-06, Y=-4.772320513e-06, Z=-4.044655516e-06, AA=-2.086751123e-06, AB=-3.623709119e-06
[106] E="Change in value generated as a result of crowding funding out of the program (funging)" | F="UoV" | G="calc" | H="-"
    I:AB  =SUM(I69,I79)   <- as written in I106  fmt #,##0
        values: I=-0.0002951657559, J=-46263.56915, K=-8.969754906e-05, L=-3.453055003e-05, M=-4.046945652e-05, N=-4.627879092e-05, O=-4.997578523e-05, P=-7.199528177e-05, Q=-0.0003779985441, R=-0.0001904384376, S=-3.791386141e-05, T=-0.0004785944562, U=-8.681257533e-05, V=-0.0001856933758, W=-0.0001011238476, X=-0.0001737567501, Y=-0.0004321103226, Z=-4.441379182e-06, AA=-0.0002164701298, AB=-4.857038901e-05
[107] E="Total expected change in value generated as a result of leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AB  =SUM(I69,I79,I89,I99)   <- as written in I107  fmt #,##0
        values: I=-0.0002981484563, J=-51405.10197, K=-9.282127322e-05, L=-3.959837418e-05, M=-4.553728067e-05, N=-5.134661508e-05, O=-5.504360939e-05, P=-7.587279219e-05, Q=-0.0003827708648, R=-0.0001958072982, S=-4.328272199e-05, T=-0.0004833667767, U=-9.218143591e-05, V=-0.0001904656963, W=-0.0001058961681, X=-0.0001785290706, Y=-0.0004368826431, Z=-8.486034698e-06, AA=-0.0002185568809, AB=-5.219409813e-05
[108] E="Total value generated by grantee spending after adjusting for leverage and funging" | F="UOV" | G="calc" | H="-"
    I:AB  =SUM(I104,I107)   <- as written in I108  fmt #,##0
        values: I=0.0004465130556, J=572151.638, K=0.0002857525994, L=0.0003449352927, M=0.0003785890961, N=0.0004115086577, O=0.0004324582922, P=0.0002841580129, Q=0.001661551856, R=0.001862907078, S=0.0004901858921, T=0.002063935504, U=0.0009302743174, V=0.0008923311826, W=0.0005540530699, X=0.0008445846798, Y=0.00187799897, Z=0.0001754531598, AA=0.000268804088, AB=0.0002235618744
[110] C="Final leverage and funging adjustment"
[111] E="Adjustment for the possibility of crowding funding into the program (leverage)" | F="%" | G="calc" | H="-"
    I:AB  =I105/I104   <- as written in I111  fmt 0%
        values: I=-0.004005444451, J=-0.008245493135, K=-0.008251293564, L=-0.01317914293, M=-0.011948854, N=-0.01094904704, O=-0.01039549618, P=-0.01076994069, Q=-0.002334426295, R=-0.002607870542, S=-0.01006406082, T=-0.001873480249, U=-0.005250946615, V=-0.00440740143, W=-0.007231344834, X=-0.004664506279, Y=-0.002061582971, Z=-0.02198909007, AA=-0.00428173624, AB=-0.01314099958
[112] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="calc" | H="-"
    I:AB  =I106/I104   <- as written in I112  fmt 0%
        values: I=-0.3963757375, J=-0.07419303839, K=-0.2369353924, L=-0.08979850922, M=-0.09541839115, N=-0.09998544608, O=-0.1025140314, P=-0.1999697825, Q=-0.1849016011, R=-0.09250357399, S=-0.07107046302, T=-0.1878828672, U=-0.0849059483, V=-0.1714941919, W=-0.1532297361, X=-0.1698313115, Y=-0.1866662728, Z=-0.0241459097, AA=-0.444167965, AB=-0.1761354018
[113] E="Adjustment for leverage and funging" | F="%" | G="calc" | H="-"
    I:AB  =I107/I104   <- as written in I113  fmt 0%
        values: I=-0.4003811819, J=-0.08243853153, K=-0.2451866859, L=-0.1029776521, M=-0.1073672452, N=-0.1109344931, O=-0.1129095276, P=-0.2107397232, Q=-0.1872360274, R=-0.09511144453, S=-0.08113452384, T=-0.1897563475, U=-0.09015689492, V=-0.1759015934, W=-0.160461081, X=-0.1744958178, Y=-0.1887278557, Z=-0.04613499977, AA=-0.4484497013, AB=-0.1892764014
[115] C="Leverage and funging adjustment for counterfactual impact estimates"
[116] E="Leverage and funging adjustment for counterfactual impact estimates" | F="%" | G="calc" | H="-"
    I:AB  =((MIN(I67,0)*I68)+(MIN(I77,0)*I78)+I105)/I104   <- as written in I116  fmt 0%
        values: I=-0.4003811819, J=-0.08243853153, K=-0.2451866859, L=-0.1029776521, M=-0.1073672452, N=-0.1109344931, O=-0.1129095276, P=-0.2107397232, Q=-0.1872360274, R=-0.09511144453, S=-0.08113452384, T=-0.1897563475, U=-0.09015689492, V=-0.1759015934, W=-0.160461081, X=-0.1744958178, Y=-0.1887278557, Z=-0.04613499977, AA=-0.4484497013, AB=-0.1892764014
```
