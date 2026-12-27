# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Helen Keller International" | Q="Helen Keller International" | Y="Helen Keller International" | AG="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Kenya" | O="Madagascar" | P="Mali" | Q="Niger" | R:AF="Nigeria" | AG="Angola" | AH="Chad" | AI="Togo" | AJ="Uganda"
[3] A="Supplemental calculations for the leverage/funging adjustment" | F="unit" | G="type" | H="Overall" | R="Adamawa" | S="Akwa Ibom" | T="Anambra" | U="Benue" | V="Delta" | W="Ebonyi" | X="Edo" | Y="Ekiti" | Z="Imo" | AA="Kogi" | AB="Nasarawa" | AC="Ogun" | AD="Osun" | AE="Rivers" | AF="Taraba"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AJ  ='Main CEA'!F149   <- as written in F4
        values: F=xbenchmark, H=-, I=22.60415752, J=15.90795125, K=8.539170255, L=16.91453322, M=10.93220737, N=4.797449632, O=15.91291055, P=32.8307888, Q=59.34334121, R=21.47896702, S=4.41378032, T=2.306263162, U=9.528711546, V=5.198055163, W=13.5193518, X=3.812617409, Y=5.895050222, Z=3.155973833, AA=4.188151971, AB=11.97636056, AC=4.828298764, AD=2.328547655, AE=7.686300139, AF=28.9613448, AG=5.627604036, AH=20.12427722, AI=14.89433335, AJ=6.31059923
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:AJ  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee"
    F:AJ  =Inputs!F11   <- as written in F11
        values: F=%, G=input, H=-, I=0.4310638, J=0.6403403, K=0.4659904, L=0.4659904, M=0.5527665, N=0.4659904, O=0.5983099, P=0.4324667, Q=0.3616872, R=0.4659904, S=0.4659904, T=0.4659904, U=0.4659904, V=0.4659904, W=0.4659904, X=0.4659904, Y=0.4659904, Z=0.4659904, AA=0.4659904, AB=0.4659904, AC=0.4659904, AD=0.4659904, AE=0.4659904, AF=0.4659904, AG=0.7, AH=0.7, AI=0.7, AJ=0.7
[12] E="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)"
    F:AJ  =Inputs!F12   <- as written in F12
        values: F=%, G=input, H=-, I=0.0642112, J=0.0596597, K=0.0697078, L=0.0697078, M=0.0486625, N=0.0697078, O=0.0697078, P=0.0845829, Q=0.078881, R=0.0697078, S=0.0697078, T=0.0697078, U=0.0697078, V=0.0697078, W=0.0697078, X=0.0697078, Y=0.0697078, Z=0.0697078, AA=0.0697078, AB=0.0697078, AC=0.0697078, AD=0.0697078, AE=0.0697078, AF=0.0697078, AG=0, AH=0, AI=0, AJ=0
[13] E="Percentage of total costs covered by other philanthropic actors"
    F:AJ  =Inputs!F13   <- as written in F13
        values: F=%, G=input, H=-, I=0.0565391, J=0, K=0.1323195, L=0.1323195, M=0.098571, N=0.1323195, O=0, P=0.1829504, Q=0.2594317, R=0.1323195, S=0.1323195, T=0.1323195, U=0.1323195, V=0.1323195, W=0.1323195, X=0.1323195, Y=0.1323195, Z=0.1323195, AA=0.1323195, AB=0.1323195, AC=0.1323195, AD=0.1323195, AE=0.1323195, AF=0.1323195, AG=0, AH=0, AI=0, AJ=0
[14] E="Percentage of total costs covered by domestic governments (financial contributions)"
    F:AJ  =Inputs!F14   <- as written in F14
        values: F=%, G=input, H=-, I=0.1481859, J=0, K=0.0319823, L=0.0319823, M=0, N=0.0319823, O=0.0319823, P=0, Q=0, R=0.0319823, S=0.0319823, T=0.0319823, U=0.0319823, V=0.0319823, W=0.0319823, X=0.0319823, Y=0.0319823, Z=0.0319823, AA=0.0319823, AB=0.0319823, AC=0.0319823, AD=0.0319823, AE=0.0319823, AF=0.0319823, AG=0, AH=0, AI=0, AJ=0
[15] E="Percentage of total costs covered by domestic governments (in-kind contributions)"
    F:AJ  =Inputs!F15   <- as written in F15
        values: F=%, G=input, H=-, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3, V=0.3, W=0.3, X=0.3, Y=0.3, Z=0.3, AA=0.3, AB=0.3, AC=0.3, AD=0.3, AE=0.3, AF=0.3, AG=0.3, AH=0.3, AI=0.3, AJ=0.3
[17] C="Total costs"
[18] E="Total spending by all contributors" | G="main"
    F,H:AJ  ='Main CEA'!F18   <- as written in F18
        values: F=$, H=-, I=2319842.214, J=1561669.631, K=2145966.956, L=2145966.956, M=1809082.135, N=2145966.956, O=1671374.65, P=2312316.763, Q=2764819.988, R=2145966.956, S=2145966.956, T=2145966.956, U=2145966.956, V=2145966.956, W=2145966.956, X=2145966.956, Y=2145966.956, Z=2145966.956, AA=2145966.956, AB=2145966.956, AC=2145966.956, AD=2145966.956, AE=2145966.956, AF=2145966.956, AG=1428571.429, AH=1428571.429, AI=1428571.429, AJ=1428571.429
[20] C="Total spending attributable to different actors"
[21] E="Total spending contributed by grantee" | G="main"
    F,H:AJ  ='Main CEA'!F21   <- as written in F21
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000
[22] E="Total spending contributed by Nutrition International (vitamin A capsule procurement)" | G="main"
    F,H:AJ  ='Main CEA'!F22   <- as written in F22
        values: F=$, H=-, I=148959.8523, J=93168.74168, K=149590.6353, L=149590.6353, M=88034.4594, N=149590.6353, O=116507.8499, P=195582.4576, Q=218091.7655, R=149590.6353, S=149590.6353, T=149590.6353, U=149590.6353, V=149590.6353, W=149590.6353, X=149590.6353, Y=149590.6353, Z=149590.6353, AA=149590.6353, AB=149590.6353, AC=149590.6353, AD=149590.6353, AE=149590.6353, AF=149590.6353, AG=0, AH=0, AI=0, AJ=0
[23] E="Total spending contributed by other philanthropic actors" | G="main"
    F,H:AJ  ='Main CEA'!F23   <- as written in F23
        values: F=$, H=-, I=131161.7909, J=0, K=283953.2746, L=283953.2746, M=178323.0351, N=283953.2746, O=0, P=423039.2768, Q=717281.9497, R=283953.2746, S=283953.2746, T=283953.2746, U=283953.2746, V=283953.2746, W=283953.2746, X=283953.2746, Y=283953.2746, Z=283953.2746, AA=283953.2746, AB=283953.2746, AC=283953.2746, AD=283953.2746, AE=283953.2746, AF=283953.2746, AG=0, AH=0, AI=0, AJ=0
[24] E="Total spending contributed by domestic governments (financial contributions)" | G="main"
    F,H:AJ  ='Main CEA'!F24   <- as written in F24
        values: F=$, H=-, I=343767.9063, J=0, K=68632.95896, L=68632.95896, M=0, N=68632.95896, O=53454.40548, P=0, Q=0, R=68632.95896, S=68632.95896, T=68632.95896, U=68632.95896, V=68632.95896, W=68632.95896, X=68632.95896, Y=68632.95896, Z=68632.95896, AA=68632.95896, AB=68632.95896, AC=68632.95896, AD=68632.95896, AE=68632.95896, AF=68632.95896, AG=0, AH=0, AI=0, AJ=0
[25] E="Total spending contributed by domestic governments (in-kind contributions)" | G="main"
    F,H:AJ  ='Main CEA'!F25   <- as written in F25
        values: F=$, H=-, I=695952.6641, J=468500.8893, K=643790.0867, L=643790.0867, M=542724.6405, N=643790.0867, O=501412.3951, P=693695.029, Q=829445.9964, R=643790.0867, S=643790.0867, T=643790.0867, U=643790.0867, V=643790.0867, W=643790.0867, X=643790.0867, Y=643790.0867, Z=643790.0867, AA=643790.0867, AB=643790.0867, AC=643790.0867, AD=643790.0867, AE=643790.0867, AF=643790.0867, AG=428571.4286, AH=428571.4286, AI=428571.4286, AJ=428571.4286
[27] C="Upstream / downstream spending"
[28] G="main"
    E:F,H:AJ  ='Main CEA'!E28   <- as written in E28
        values: E=Total spending causally upstream of dona…, F=$, H=-, I=1474929.697, J=1000000, K=1352586.234, L=1352586.234, M=1178323.035, N=1352586.234, O=1053454.405, P=1423039.277, Q=1717281.95, R=1352586.234, S=1352586.234, T=1352586.234, U=1352586.234, V=1352586.234, W=1352586.234, X=1352586.234, Y=1352586.234, Z=1352586.234, AA=1352586.234, AB=1352586.234, AC=1352586.234, AD=1352586.234, AE=1352586.234, AF=1352586.234, AG=1000000, AH=1000000, AI=1000000, AJ=1000000
[29] G="main"
    E:F,H:AJ  ='Main CEA'!E29   <- as written in E29
        values: E=Total spending causally downstream of do…, F=$, H=-, I=844912.5164, J=561669.631, K=793380.722, L=793380.722, M=630759.0999, N=793380.722, O=617920.245, P=889277.4866, Q=1047537.762, R=793380.722, S=793380.722, T=793380.722, U=793380.722, V=793380.722, W=793380.722, X=793380.722, Y=793380.722, Z=793380.722, AA=793380.722, AB=793380.722, AC=793380.722, AD=793380.722, AE=793380.722, AF=793380.722, AG=428571.4286, AH=428571.4286, AI=428571.4286, AJ=428571.4286
[31] A="Counterfactual funding scenarios"
[33] C="Probability of scenarios in the absence of philanthropic funding"
[34] E="Scenario 1: Domestic governments would replace the grantee's costs"
    F:AJ  =Inputs!F193   <- as written in F34
        values: F=%, G=input, H=-, I=0.1, J=0.05, K=0.1, L=0.1, M=0.1, N=0.1, O=0.05, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1
[35] E="Scenario 2: Other philanthropic actors would replace the grantee's costs"
    F:AJ  =Inputs!F194   <- as written in F35
        values: F=%, G=input, H=-, I=0.2, J=0.33, K=0.35, L=0.1, M=0.35, N=0.25, O=0.2, P=0.25, Q=0.2, R=0.15, S=0.15, T=0.15, U=0.15, V=0.15, W=0.15, X=0.15, Y=0.15, Z=0.15, AA=0.15, AB=0.15, AC=0.15, AD=0.15, AE=0.15, AF=0.15, AG=0.3, AH=0.4, AI=0.3, AJ=0.3
[36] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    F:AJ  =Inputs!F195   <- as written in F36
        values: F=%, G=input, H=-, I=0.7, J=0.62, K=0.55, L=0.8, M=0.55, N=0.65, O=0.75, P=0.65, Q=0.7, R=0.75, S=0.75, T=0.75, U=0.75, V=0.75, W=0.75, X=0.75, Y=0.75, Z=0.75, AA=0.75, AB=0.75, AC=0.75, AD=0.75, AE=0.75, AF=0.75, AG=0.6, AH=0.5, AI=0.6, AJ=0.6
[37] E="Scenario 4: Distributions would go unfunded" | F="%" | G="calc" | H="-"
    I:AJ  =1-SUM(I34:I36)   <- as written in I37  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
[39] C="Proportion of the program that would still occur in each scenario"
[40] E="Scenario 1: Domestic governments would replace the grantee's costs"
    F:AJ  =Inputs!F198   <- as written in F40
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[41] E="Scenario 2: Other philanthropic actors would replace the grantee's costs"
    F:AJ  =Inputs!F199   <- as written in F41
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[42] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" | F="%" | G="calc" | H="-"
    I:AJ  =SUM(I23:I24)/I28   <- as written in I42  fmt 0%
        values: I=0.3220015829, J=0, K=0.2606756041, L=0.2606756041, M=0.1513362888, N=0.2606756041, O=0.05074202092, P=0.2972787074, Q=0.4176844401, R=0.2606756041, S=0.2606756041, T=0.2606756041, U=0.2606756041, V=0.2606756041, W=0.2606756041, X=0.2606756041, Y=0.2606756041, Z=0.2606756041, AA=0.2606756041, AB=0.2606756041, AC=0.2606756041, AD=0.2606756041, AE=0.2606756041, AF=0.2606756041, AG=0, AH=0, AI=0, AJ=0
[43] E="Scenario 4: Distributions would go unfunded"
    F:AJ  =Inputs!F200   <- as written in F43
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[45] A="Value of spending"
[47] C="Cost-effectiveness of the program (before leverage and funging)"
[48] E="Units of value generated per dollar spent (before final adjustments)" | G="main"
    F,H:AJ  ='Main CEA'!F93   <- as written in F48
        values: F=UoV, H=-, I=0.08181052064, J=0.06265940594, K=0.03540336054, L=0.05487526784, M=0.04634401264, N=0.01898934294, O=0.05394945995, P=0.1297358643, Q=0.218010191, R=0.0743783535, S=0.01603583487, T=0.00883064801, U=0.03352277924, V=0.01871711639, W=0.04716599379, X=0.01398057706, Y=0.02110000548, Z=0.01173564176, AA=0.0152644559, AB=0.04189081004, AC=0.01745299195, AD=0.00890683431, AE=0.02722393682, AF=0.09995913225, AG=0.02086506621, AH=0.09904818395, AI=0.06150861584, AJ=0.02649654505
[49] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:AJ  ='Main CEA'!F121   <- as written in F49
        values: F=%, H=-, I=-0.22, J=-0.22, K=-0.22, L=-0.22, M=-0.22, N=-0.22, O=-0.22, P=-0.22, Q=-0.22, R=-0.22, S=-0.22, T=-0.22, U=-0.22, V=-0.22, W=-0.22, X=-0.22, Y=-0.22, Z=-0.22, AA=-0.22, AB=-0.22, AC=-0.22, AD=-0.22, AE=-0.22, AF=-0.22, AG=-0.24, AH=-0.24, AI=-0.24, AJ=-0.24
[50] E="Total supplemental intervention-level adjustment" | G="main"
    F,H:AJ  ='Main CEA'!F135   <- as written in F50
        values: F=%, H=-, I=0.665, J=0.665, K=0.665, L=0.665, M=0.665, N=0.665, O=0.665, P=0.665, Q=0.665, R=0.665, S=0.665, T=0.665, U=0.665, V=0.665, W=0.665, X=0.665, Y=0.665, Z=0.665, AA=0.665, AB=0.665, AC=0.665, AD=0.665, AE=0.665, AF=0.665, AG=0.665, AH=0.665, AI=0.665, AJ=0.665
[51] E="Units of value generated per dollar donated to grantee (after supplemental adjustments)" | F="UoV" | G="calc" | H="-"
    I:AJ  =I48*(1+I49)*(1+I50)   <- as written in I51  fmt #,##0.000
        values: I=0.1062473232, J=0.08137577049, K=0.04597834434, L=0.07126651034, M=0.06018696921, N=0.02466145968, O=0.07006416363, P=0.1684879669, Q=0.283129835, R=0.09659516769, S=0.02082573875, T=0.01146836257, U=0.0435360334, V=0.02430791905, W=0.06125447613, X=0.01815657542, Y=0.02740257711, Z=0.01524107795, AA=0.01982394888, AB=0.054403595, AC=0.02266620064, AD=0.01156730572, AE=0.03535572675, AF=0.1298169251, AG=0.02640265478, AH=0.125335572, AI=0.07783300248, AJ=0.03352872811
[53] C="Lives saved by the program (before leverage and funging)"
[54] E="Total lives saved (before final adjustments)" | G="main"
    F,H:AJ  ='Main CEA'!F103   <- as written in F54
        values: F=#, H=-, I=553.3609059, J=423.8240432, K=239.4659698, L=371.1726522, M=313.4678109, N=128.4426493, O=364.9105494, P=877.5247342, Q=1474.606393, R=503.0902231, S=108.4653177, T=59.72991425, U=226.7458432, V=126.6013271, W=319.0276366, X=94.5636909, Y=142.71903, Z=79.37909823, AA=103.2477618, AB=283.3466456, AC=118.0508736, AD=60.24523331, AE=184.1408932, AF=676.1169046, AG=141.1299164, AH=669.9553111, AI=416.0401757, AJ=179.2208638
[55]
    E  ='Main CEA'!D121   <- as written in E55  (pattern 1 of 2 in this row)
        values: E=Total supplemental grantee-level adjustm…
    F:AJ  ='Main CEA'!F121   <- as written in F55  (pattern 2 of 2 in this row)
        values: F=%, G=calc, H=-, I=-0.22, J=-0.22, K=-0.22, L=-0.22, M=-0.22, N=-0.22, O=-0.22, P=-0.22, Q=-0.22, R=-0.22, S=-0.22, T=-0.22, U=-0.22, V=-0.22, W=-0.22, X=-0.22, Y=-0.22, Z=-0.22, AA=-0.22, AB=-0.22, AC=-0.22, AD=-0.22, AE=-0.22, AF=-0.22, AG=-0.24, AH=-0.24, AI=-0.24, AJ=-0.24
[56] E="Total supplemental intervention-level adjustment affecting lives saved" | G="main"
    F,H:AJ  ='Main CEA'!F160   <- as written in F56
        values: F=%, H=-, I=0.015, J=0.015, K=0.015, L=0.015, M=0.015, N=0.015, O=0.015, P=0.015, Q=0.015, R=0.015, S=0.015, T=0.015, U=0.015, V=0.015, W=0.015, X=0.015, Y=0.015, Z=0.015, AA=0.015, AB=0.015, AC=0.015, AD=0.015, AE=0.015, AF=0.015, AG=0.015, AH=0.015, AI=0.015, AJ=0.015
[57] E="Total lives saved (after supplemental adjustments)" | F="#" | G="calc" | H="-"
    I:AJ  =I54*(1+I55)*(1+I56)   <- as written in I57  fmt 0
        values: I=438.0958292, J=335.541495, K=189.5852083, L=293.8573888, M=248.1724659, N=101.6880455, O=288.8996819, P=694.7363321, Q=1167.445882, R=398.2965296, S=85.87199203, T=47.28817311, U=179.5146841, V=100.2302706, W=252.5741799, X=74.86607408, Y=112.990656, Z=62.84443207, AA=81.74125301, AB=224.3255393, AC=93.46087667, AD=47.69615121, AE=145.7843451, AF=535.2817534, AG=108.8676175, AH=516.803527, AI=320.9333915, AJ=138.2509743
[59] C="Counterfactual value of spending from non-philanthropic actors"
[60] E="Counterfactual value per dollar spent by domestic governments on VAS programs"
    F:AJ  =Inputs!F203   <- as written in F60
        values: F=UoV, G=input, H=0.005057, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[61] E="Counterfactual value per dollar spent by Nutrition International"
    F:AJ  =Inputs!F204   <- as written in F61
        values: F=UoV, G=input, H=0.0056391, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[62] E="Counterfactual value per dollar spent by other philanthropic actors supporting VAS campaigns"
    F:AJ  =Inputs!F205   <- as written in F62
        values: F=UoV, G=input, H=-, I=0.01231, J=0.01231, K=0.01231, L=0.01231, M=0.01231, N=0.0056391, O=0.01231, P=0.0056391, Q=0.0056391, R=0.0056391, S=0.0056391, T=0.0056391, U=0.0056391, V=0.0056391, W=0.0056391, X=0.0056391, Y=0.0056391, Z=0.0056391, AA=0.0056391, AB=0.0056391, AC=0.0056391, AD=0.0056391, AE=0.0056391, AF=0.0056391, AG=0.01231, AH=0.01231, AI=0.01231, AJ=0.0056391
[64] A="Value generated across different counterfactual scenarios" [note]
[66] C="Scenario 1: Domestic governments would replace the grantee's spending"
[67] D="Hypothetical impact of shifting government spending"
[68] E="Amount of spending domestic governments would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:AJ  =I21   <- as written in I68  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000
[69] E="Value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I68*I51   <- as written in I69  fmt #,##0
        values: I=106247.3232, J=81375.77049, K=45978.34434, L=71266.51034, M=60186.96921, N=24661.45968, O=70064.16363, P=168487.9669, Q=283129.835, R=96595.16769, S=20825.73875, T=11468.36257, U=43536.0334, V=24307.91905, W=61254.47613, X=18156.57542, Y=27402.57711, Z=15241.07795, AA=19823.94888, AB=54403.595, AC=22666.20064, AD=11567.30572, AE=35355.72675, AF=129816.9251, AG=26402.65478, AH=125335.572, AI=77833.00248, AJ=33528.72811
[70] E="Value lost by shifting spending away from programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AJ  =I68*$H60   <- as written in I70  fmt #,##0
        values: I=5057, J=5057, K=5057, L=5057, M=5057, N=5057, O=5057, P=5057, Q=5057, R=5057, S=5057, T=5057, U=5057, V=5057, W=5057, X=5057, Y=5057, Z=5057, AA=5057, AB=5057, AC=5057, AD=5057, AE=5057, AF=5057, AG=5057, AH=5057, AI=5057, AJ=5057
[71] E="Net value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I69-I70   <- as written in I71  fmt #,##0
        values: I=101190.3232, J=76318.77049, K=40921.34434, L=66209.51034, M=55129.96921, N=19604.45968, O=65007.16363, P=163430.9669, Q=278072.835, R=91538.16769, S=15768.73875, T=6411.36257, U=38479.0334, V=19250.91905, W=56197.47613, X=13099.57542, Y=22345.57711, Z=10184.07795, AA=14766.94888, AB=49346.595, AC=17609.20064, AD=6510.305718, AE=30298.72675, AF=124759.9251, AG=21345.65478, AH=120278.572, AI=72776.00248, AJ=28471.72811
[72] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AJ  =-I71   <- as written in I72  fmt #,##0
        values: I=-101190.3232, J=-76318.77049, K=-40921.34434, L=-66209.51034, M=-55129.96921, N=-19604.45968, O=-65007.16363, P=-163430.9669, Q=-278072.835, R=-91538.16769, S=-15768.73875, T=-6411.36257, U=-38479.0334, V=-19250.91905, W=-56197.47613, X=-13099.57542, Y=-22345.57711, Z=-10184.07795, AA=-14766.94888, AB=-49346.595, AC=-17609.20064, AD=-6510.305718, AE=-30298.72675, AF=-124759.9251, AG=-21345.65478, AH=-120278.572, AI=-72776.00248, AJ=-28471.72811
[73] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AJ  =F34   <- as written in F73
        values: F=%, H=-, I=0.1, J=0.05, K=0.1, L=0.1, M=0.1, N=0.1, O=0.05, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1
[74] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I72*I73   <- as written in I74  fmt #,##0
        values: I=-10119.03232, J=-3815.938525, K=-4092.134434, L=-6620.951034, M=-5512.996921, N=-1960.445968, O=-3250.358182, P=-16343.09669, Q=-27807.2835, R=-9153.816769, S=-1576.873875, T=-641.136257, U=-3847.90334, V=-1925.091905, W=-5619.747613, X=-1309.957542, Y=-2234.557711, Z=-1018.407795, AA=-1476.694888, AB=-4934.6595, AC=-1760.920064, AD=-651.0305718, AE=-3029.872675, AF=-12475.99251, AG=-2134.565478, AH=-12027.8572, AI=-7277.600248, AJ=-2847.172811
[76] C="Scenario 2: Other philanthropic actors would replace the grantee's spending"
[77] D="Hypothetical impact of shifting other philanthropic actors' spending"
[78] E="Amount of spending other philanthropic actors would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:AJ  =I21   <- as written in I78  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000
[79] E="Value generated by shifting other philanthropic actors' spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I78*I51   <- as written in I79  fmt #,##0
        values: I=106247.3232, J=81375.77049, K=45978.34434, L=71266.51034, M=60186.96921, N=24661.45968, O=70064.16363, P=168487.9669, Q=283129.835, R=96595.16769, S=20825.73875, T=11468.36257, U=43536.0334, V=24307.91905, W=61254.47613, X=18156.57542, Y=27402.57711, Z=15241.07795, AA=19823.94888, AB=54403.595, AC=22666.20064, AD=11567.30572, AE=35355.72675, AF=129816.9251, AG=26402.65478, AH=125335.572, AI=77833.00248, AJ=33528.72811
[80] E="Value lost by shifting spending away from programs the other philanthropic actors would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AJ  =I78*I62   <- as written in I80  fmt #,##0
        values: I=12310, J=12310, K=12310, L=12310, M=12310, N=5639.1, O=12310, P=5639.1, Q=5639.1, R=5639.1, S=5639.1, T=5639.1, U=5639.1, V=5639.1, W=5639.1, X=5639.1, Y=5639.1, Z=5639.1, AA=5639.1, AB=5639.1, AC=5639.1, AD=5639.1, AE=5639.1, AF=5639.1, AG=12310, AH=12310, AI=12310, AJ=5639.1
[81] E="Net value generated by shifting other philanthropic actors' spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I79-I80   <- as written in I81  fmt #,##0
        values: I=93937.32315, J=69065.77049, K=33668.34434, L=58956.51034, M=47876.96921, N=19022.35968, O=57754.16363, P=162848.8669, Q=277490.735, R=90956.06769, S=15186.63875, T=5829.26257, U=37896.9334, V=18668.81905, W=55615.37613, X=12517.47542, Y=21763.47711, Z=9601.977949, AA=14184.84888, AB=48764.495, AC=17027.10064, AD=5928.205718, AE=29716.62675, AF=124177.8251, AG=14092.65478, AH=113025.572, AI=65523.00248, AJ=27889.62811
[82] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AJ  =-I81   <- as written in I82  fmt #,##0
        values: I=-93937.32315, J=-69065.77049, K=-33668.34434, L=-58956.51034, M=-47876.96921, N=-19022.35968, O=-57754.16363, P=-162848.8669, Q=-277490.735, R=-90956.06769, S=-15186.63875, T=-5829.26257, U=-37896.9334, V=-18668.81905, W=-55615.37613, X=-12517.47542, Y=-21763.47711, Z=-9601.977949, AA=-14184.84888, AB=-48764.495, AC=-17027.10064, AD=-5928.205718, AE=-29716.62675, AF=-124177.8251, AG=-14092.65478, AH=-113025.572, AI=-65523.00248, AJ=-27889.62811
[83] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AJ  =F35   <- as written in F83
        values: F=%, H=-, I=0.2, J=0.33, K=0.35, L=0.1, M=0.35, N=0.25, O=0.2, P=0.25, Q=0.2, R=0.15, S=0.15, T=0.15, U=0.15, V=0.15, W=0.15, X=0.15, Y=0.15, Z=0.15, AA=0.15, AB=0.15, AC=0.15, AD=0.15, AE=0.15, AF=0.15, AG=0.3, AH=0.4, AI=0.3, AJ=0.3
[84] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I82*I83   <- as written in I84  fmt #,##0
        values: I=-18787.46463, J=-22791.70426, K=-11783.92052, L=-5895.651034, M=-16756.93922, N=-4755.58992, O=-11550.83273, P=-40712.21673, Q=-55498.147, R=-13643.41015, S=-2277.995812, T=-874.3893855, U=-5684.540009, V=-2800.322858, W=-8342.306419, X=-1877.621314, Y=-3264.521567, Z=-1440.296692, AA=-2127.727332, AB=-7314.67425, AC=-2554.065096, AD=-889.2308577, AE=-4457.494012, AF=-18626.67376, AG=-4227.796434, AH=-45210.22879, AI=-19656.90074, AJ=-8366.888433
[86] C="Scenario 3: Other actors would spend the same amount and the program would be smaller"
[87] D="Hypothetical impact of shifting government spending"
[88] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AJ  =I25*(1-I42)   <- as written in I88  fmt "$"#,##0
        values: I=471854.8046, J=468500.8893, K=475969.7169, L=475969.7169, M=460590.7076, N=475969.7169, O=475969.7169, P=487474.2675, Q=482999.3098, R=475969.7169, S=475969.7169, T=475969.7169, U=475969.7169, V=475969.7169, W=475969.7169, X=475969.7169, Y=475969.7169, Z=475969.7169, AA=475969.7169, AB=475969.7169, AC=475969.7169, AD=475969.7169, AE=475969.7169, AF=475969.7169, AG=428571.4286, AH=428571.4286, AI=428571.4286, AJ=428571.4286
[89] E="Value generated by shifting spending toward programs domestic governments would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:AJ  =I88*$H60   <- as written in I89  fmt #,##0
        values: I=2386.169747, J=2369.208997, K=2406.978858, L=2406.978858, M=2329.207208, N=2406.978858, O=2406.978858, P=2465.157371, Q=2442.52751, R=2406.978858, S=2406.978858, T=2406.978858, U=2406.978858, V=2406.978858, W=2406.978858, X=2406.978858, Y=2406.978858, Z=2406.978858, AA=2406.978858, AB=2406.978858, AC=2406.978858, AD=2406.978858, AE=2406.978858, AF=2406.978858, AG=2167.285714, AH=2167.285714, AI=2167.285714, AJ=2167.285714
[90] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt #,##0
[91] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I89-I90   <- as written in I91  fmt #,##0
        values: I=2386.169747, J=2369.208997, K=2406.978858, L=2406.978858, M=2329.207208, N=2406.978858, O=2406.978858, P=2465.157371, Q=2442.52751, R=2406.978858, S=2406.978858, T=2406.978858, U=2406.978858, V=2406.978858, W=2406.978858, X=2406.978858, Y=2406.978858, Z=2406.978858, AA=2406.978858, AB=2406.978858, AC=2406.978858, AD=2406.978858, AE=2406.978858, AF=2406.978858, AG=2167.285714, AH=2167.285714, AI=2167.285714, AJ=2167.285714
[92] D="Hypothetical impact of shifting Nutrition International's spending"
[93] E="Amount of spending Nutrition International would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AJ  =I22*(1-I42)   <- as written in I93  fmt "$"#,##0
        values: I=100994.5441, J=93168.74168, K=110596.0061, L=110596.0061, M=74711.65103, N=110596.0061, O=110596.0061, P=137439.9574, Q=126998.2285, R=110596.0061, S=110596.0061, T=110596.0061, U=110596.0061, V=110596.0061, W=110596.0061, X=110596.0061, Y=110596.0061, Z=110596.0061, AA=110596.0061, AB=110596.0061, AC=110596.0061, AD=110596.0061, AE=110596.0061, AF=110596.0061, AG=0, AH=0, AI=0, AJ=0
[94] E="Value generated by shifting spending toward programs Nutrition International would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:AJ  =I93*$H61   <- as written in I94  fmt #,##0
        values: I=569.5183336, J=525.3878512, K=623.661938, L=623.661938, M=421.3064713, N=623.661938, O=623.661938, P=775.0376637, Q=716.1557104, R=623.661938, S=623.661938, T=623.661938, U=623.661938, V=623.661938, W=623.661938, X=623.661938, Y=623.661938, Z=623.661938, AA=623.661938, AB=623.661938, AC=623.661938, AD=623.661938, AE=623.661938, AF=623.661938, AG=0, AH=0, AI=0, AJ=0
[95] E="Value lost by shifting Nutrition International's spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt #,##0
[96] E="Net value generated by shifting Nutrition International's spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I94-I95   <- as written in I96  fmt #,##0
        values: I=569.5183336, J=525.3878512, K=623.661938, L=623.661938, M=421.3064713, N=623.661938, O=623.661938, P=775.0376637, Q=716.1557104, R=623.661938, S=623.661938, T=623.661938, U=623.661938, V=623.661938, W=623.661938, X=623.661938, Y=623.661938, Z=623.661938, AA=623.661938, AB=623.661938, AC=623.661938, AD=623.661938, AE=623.661938, AF=623.661938, AG=0, AH=0, AI=0, AJ=0
[97] D="Overall impact of shifting spending"
[98] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AJ  =-SUM(I91,I96)   <- as written in I98  fmt #,##0
        values: I=-2955.688081, J=-2894.596848, K=-3030.640796, L=-3030.640796, M=-2750.51368, N=-3030.640796, O=-3030.640796, P=-3240.195034, Q=-3158.68322, R=-3030.640796, S=-3030.640796, T=-3030.640796, U=-3030.640796, V=-3030.640796, W=-3030.640796, X=-3030.640796, Y=-3030.640796, Z=-3030.640796, AA=-3030.640796, AB=-3030.640796, AC=-3030.640796, AD=-3030.640796, AE=-3030.640796, AF=-3030.640796, AG=-2167.285714, AH=-2167.285714, AI=-2167.285714, AJ=-2167.285714
[99] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AJ  =F36   <- as written in F99
        values: F=%, H=-, I=0.7, J=0.62, K=0.55, L=0.8, M=0.55, N=0.65, O=0.75, P=0.65, Q=0.7, R=0.75, S=0.75, T=0.75, U=0.75, V=0.75, W=0.75, X=0.75, Y=0.75, Z=0.75, AA=0.75, AB=0.75, AC=0.75, AD=0.75, AE=0.75, AF=0.75, AG=0.6, AH=0.5, AI=0.6, AJ=0.6
[100] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I98*I99   <- as written in I100  fmt #,##0
        values: I=-2068.981656, J=-1794.650046, K=-1666.852438, L=-2424.512637, M=-1512.782524, N=-1969.916518, O=-2272.980597, P=-2106.126772, Q=-2211.078254, R=-2272.980597, S=-2272.980597, T=-2272.980597, U=-2272.980597, V=-2272.980597, W=-2272.980597, X=-2272.980597, Y=-2272.980597, Z=-2272.980597, AA=-2272.980597, AB=-2272.980597, AC=-2272.980597, AD=-2272.980597, AE=-2272.980597, AF=-2272.980597, AG=-1300.371429, AH=-1083.642857, AI=-1300.371429, AJ=-1300.371429
[102] C="Scenario 4: The grantee program would go unfunded"
[103] D="Hypothetical impact of shifting government spending"
[104] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AJ  =I25   <- as written in I104  fmt "$"#,##0
        values: I=695952.6641, J=468500.8893, K=643790.0867, L=643790.0867, M=542724.6405, N=643790.0867, O=501412.3951, P=693695.029, Q=829445.9964, R=643790.0867, S=643790.0867, T=643790.0867, U=643790.0867, V=643790.0867, W=643790.0867, X=643790.0867, Y=643790.0867, Z=643790.0867, AA=643790.0867, AB=643790.0867, AC=643790.0867, AD=643790.0867, AE=643790.0867, AF=643790.0867, AG=428571.4286, AH=428571.4286, AI=428571.4286, AJ=428571.4286
[105] E="Value generated by shifting spending to programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AJ  =I104*$H60   <- as written in I105  fmt #,##0
        values: I=3519.432622, J=2369.208997, K=3255.646468, L=3255.646468, M=2744.558507, N=3255.646468, O=2535.642482, P=3508.015762, Q=4194.508404, R=3255.646468, S=3255.646468, T=3255.646468, U=3255.646468, V=3255.646468, W=3255.646468, X=3255.646468, Y=3255.646468, Z=3255.646468, AA=3255.646468, AB=3255.646468, AC=3255.646468, AD=3255.646468, AE=3255.646468, AF=3255.646468, AG=2167.285714, AH=2167.285714, AI=2167.285714, AJ=2167.285714
[106] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt #,##0
[107] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I105-I106   <- as written in I107  fmt #,##0
        values: I=3519.432622, J=2369.208997, K=3255.646468, L=3255.646468, M=2744.558507, N=3255.646468, O=2535.642482, P=3508.015762, Q=4194.508404, R=3255.646468, S=3255.646468, T=3255.646468, U=3255.646468, V=3255.646468, W=3255.646468, X=3255.646468, Y=3255.646468, Z=3255.646468, AA=3255.646468, AB=3255.646468, AC=3255.646468, AD=3255.646468, AE=3255.646468, AF=3255.646468, AG=2167.285714, AH=2167.285714, AI=2167.285714, AJ=2167.285714
[108] D="Hypothetical impact of shifting Nutrition International's spending"
[109] E="Amount of spending Nutrition International would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AJ  =I22   <- as written in I109  fmt "$"#,##0
        values: I=148959.8523, J=93168.74168, K=149590.6353, L=149590.6353, M=88034.4594, N=149590.6353, O=116507.8499, P=195582.4576, Q=218091.7655, R=149590.6353, S=149590.6353, T=149590.6353, U=149590.6353, V=149590.6353, W=149590.6353, X=149590.6353, Y=149590.6353, Z=149590.6353, AA=149590.6353, AB=149590.6353, AC=149590.6353, AD=149590.6353, AE=149590.6353, AF=149590.6353, AG=0, AH=0, AI=0, AJ=0
[110] E="Value generated by shifting spending toward programs Nutrition International would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:AJ  =I109*$H61   <- as written in I110  fmt #,##0
        values: I=839.9995034, J=525.3878512, K=843.5565518, L=843.5565518, M=496.43512, N=843.5565518, O=656.9994162, P=1102.909036, Q=1229.841275, R=843.5565518, S=843.5565518, T=843.5565518, U=843.5565518, V=843.5565518, W=843.5565518, X=843.5565518, Y=843.5565518, Z=843.5565518, AA=843.5565518, AB=843.5565518, AC=843.5565518, AD=843.5565518, AE=843.5565518, AF=843.5565518, AG=0, AH=0, AI=0, AJ=0
[111] E="Value lost by shifting Nutrition International's spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt #,##0
[112] E="Net value generated by shifting Nutrition International's spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I110-I111   <- as written in I112  fmt #,##0
        values: I=839.9995034, J=525.3878512, K=843.5565518, L=843.5565518, M=496.43512, N=843.5565518, O=656.9994162, P=1102.909036, Q=1229.841275, R=843.5565518, S=843.5565518, T=843.5565518, U=843.5565518, V=843.5565518, W=843.5565518, X=843.5565518, Y=843.5565518, Z=843.5565518, AA=843.5565518, AB=843.5565518, AC=843.5565518, AD=843.5565518, AE=843.5565518, AF=843.5565518, AG=0, AH=0, AI=0, AJ=0
[113] D="Hypothetical impact of shifting other philanthropic actors' spending"
[114] E="Amount of spending other philanthropic actors would saway from the grantee program" | F="$" | G="calc" | H="-"
    I:AJ  =I23   <- as written in I114  fmt "$"#,##0
        values: I=131161.7909, J=0, K=283953.2746, L=283953.2746, M=178323.0351, N=283953.2746, O=0, P=423039.2768, Q=717281.9497, R=283953.2746, S=283953.2746, T=283953.2746, U=283953.2746, V=283953.2746, W=283953.2746, X=283953.2746, Y=283953.2746, Z=283953.2746, AA=283953.2746, AB=283953.2746, AC=283953.2746, AD=283953.2746, AE=283953.2746, AF=283953.2746, AG=0, AH=0, AI=0, AJ=0
[115] E="Value generated by shifting spending toward programs the other philanthropic actors would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AJ  =I114*I51   <- as written in I115  fmt #,##0
        values: I=13935.58918, J=0, K=13055.70143, L=20236.35898, M=10732.72302, N=7002.702232, O=0, P=71277.02767, Q=203083.9201, R=27428.51417, S=5913.536713, T=3256.479106, U=12362.19924, V=6902.313213, W=17393.40908, X=5155.619047, Y=7781.051503, Z=4327.753992, AA=5629.075199, AB=15448.07895, AC=6436.141894, AD=3284.574337, AE=10039.37438, AF=36861.94097, AG=0, AH=0, AI=0, AJ=0
[116] E="Value lost by shifting other philanthropic actors' spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AJ  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt #,##0
[117] E="Net value generated by shifting other philanthropic actors' spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I115-I116   <- as written in I117  fmt #,##0
        values: I=13935.58918, J=0, K=13055.70143, L=20236.35898, M=10732.72302, N=7002.702232, O=0, P=71277.02767, Q=203083.9201, R=27428.51417, S=5913.536713, T=3256.479106, U=12362.19924, V=6902.313213, W=17393.40908, X=5155.619047, Y=7781.051503, Z=4327.753992, AA=5629.075199, AB=15448.07895, AC=6436.141894, AD=3284.574337, AE=10039.37438, AF=36861.94097, AG=0, AH=0, AI=0, AJ=0
[118] D="Overall impact of shifting spending"
[119] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AJ  =-SUM(I107,I112,I117)   <- as written in I119  fmt #,##0
        values: I=-18295.02131, J=-2894.596848, K=-17154.90445, L=-24335.562, M=-13973.71665, N=-11101.90525, O=-3192.641898, P=-75887.95246, Q=-208508.2697, R=-31527.71719, S=-10012.73973, T=-7355.682126, U=-16461.40226, V=-11001.51623, W=-21492.6121, X=-9254.822067, Y=-11880.25452, Z=-8426.957012, AA=-9728.278219, AB=-19547.28197, AC=-10535.34491, AD=-7383.777357, AE=-14138.5774, AF=-40961.14399, AG=-2167.285714, AH=-2167.285714, AI=-2167.285714, AJ=-2167.285714
[120] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AJ  =F37   <- as written in F120
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
[121] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AJ  =I119*I120   <- as written in I121  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
[123] A="Final leverage and funging adjustment"
[125] C="Change in value generated as a result of leverage and funging"
[126] E="Total value generated by grantee spending before adjusting for leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AJ  =I21*I51   <- as written in I126  fmt #,##0
        values: I=106247.3232, J=81375.77049, K=45978.34434, L=71266.51034, M=60186.96921, N=24661.45968, O=70064.16363, P=168487.9669, Q=283129.835, R=96595.16769, S=20825.73875, T=11468.36257, U=43536.0334, V=24307.91905, W=61254.47613, X=18156.57542, Y=27402.57711, Z=15241.07795, AA=19823.94888, AB=54403.595, AC=22666.20064, AD=11567.30572, AE=35355.72675, AF=129816.9251, AG=26402.65478, AH=125335.572, AI=77833.00248, AJ=33528.72811
[127] E="Change in value generated as a result of crowding funding into the program (leverage)" | F="UoV" | G="calc" | H="-"
    I:AJ  =SUM(I100,I121)   <- as written in I127  fmt #,##0
        values: I=-2068.981656, J=-1794.650046, K=-1666.852438, L=-2424.512637, M=-1512.782524, N=-1969.916518, O=-2272.980597, P=-2106.126772, Q=-2211.078254, R=-2272.980597, S=-2272.980597, T=-2272.980597, U=-2272.980597, V=-2272.980597, W=-2272.980597, X=-2272.980597, Y=-2272.980597, Z=-2272.980597, AA=-2272.980597, AB=-2272.980597, AC=-2272.980597, AD=-2272.980597, AE=-2272.980597, AF=-2272.980597, AG=-1300.371429, AH=-1083.642857, AI=-1300.371429, AJ=-1300.371429
[128] E="Change in value generated as a result of crowding funding out of the program (funging)" | F="UoV" | G="calc" | H="-"
    I:AJ  =SUM(I74,I84)   <- as written in I128  fmt #,##0
        values: I=-28906.49695, J=-26607.64279, K=-15876.05495, L=-12516.60207, M=-22269.93614, N=-6716.035888, O=-14801.19091, P=-57055.31342, Q=-83305.4305, R=-22797.22692, S=-3854.869687, T=-1515.525643, U=-9532.443349, V=-4725.414763, W=-13962.05403, X=-3187.578856, Y=-5499.079279, Z=-2458.704487, AA=-3604.42222, AB=-12249.33375, AC=-4314.98516, AD=-1540.26143, AE=-7487.366686, AF=-31102.66626, AG=-6362.361911, AH=-57238.08599, AI=-26934.50099, AJ=-11214.06124
[129] E="Total expected change in value generated as a result of leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AJ  =SUM(I74,I84,I100,I121)   <- as written in I129  fmt #,##0
        values: I=-30975.4786, J=-28402.29283, K=-17542.90739, L=-14941.11471, M=-23782.71867, N=-8685.952406, O=-17074.17151, P=-59161.44019, Q=-85516.50875, R=-25070.20752, S=-6127.850285, T=-3788.50624, U=-11805.42395, V=-6998.39536, W=-16235.03463, X=-5460.559453, Y=-7772.059876, Z=-4731.685085, AA=-5877.402817, AB=-14522.31435, AC=-6587.965758, AD=-3813.242027, AE=-9760.347284, AF=-33375.64686, AG=-7662.73334, AH=-58321.72884, AI=-28234.87242, AJ=-12514.43267
[130] E="Total value generated by grantee spending after adjusting for leverage and funging" | F="UOV" | G="calc" | H="-"
    I:AJ  =SUM(I126,I129)   <- as written in I130  fmt #,##0
        values: I=75271.84455, J=52973.47766, K=28435.43695, L=56325.39564, M=36404.25054, N=15975.50727, O=52989.99213, P=109326.5267, Q=197613.3262, R=71524.96017, S=14697.88846, T=7679.85633, U=31730.60945, V=17309.52369, W=45019.4415, X=12696.01597, Y=19630.51724, Z=10509.39286, AA=13946.54606, AB=39881.28065, AC=16078.23488, AD=7754.063691, AE=25595.37946, AF=96441.2782, AG=18739.92144, AH=67013.84313, AI=49598.13006, AJ=21014.29544
[132] C="Final leverage and funging adjustment"
[133] E="Adjustment for the possibility of crowding funding into the program (leverage)" | F="%" | G="calc" | H="-"
    I:AJ  =I127/I126   <- as written in I133  fmt 0%
        values: I=-0.01947325914, J=-0.02205386241, K=-0.03625298958, L=-0.0340203642, M=-0.02513471842, N=-0.07987834229, O=-0.03244141483, P=-0.01250016135, Q=-0.007809414554, R=-0.02353099696, S=-0.1091428556, T=-0.1981957392, U=-0.05220917985, V=-0.09350782321, W=-0.03710717552, X=-0.1251877375, Y=-0.08294769458, Z=-0.1491351599, AA=-0.1146583161, AB=-0.04177997056, AC=-0.1002806175, AD=-0.1965004343, AE=-0.0642888948, AF=-0.01750912369, AG=-0.04925154078, AH=-0.008645932197, AI=-0.01670719858, AJ=-0.03878379831
[134] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="calc" | H="-"
    I:AJ  =I128/I126   <- as written in I134  fmt 0%
        values: I=-0.2720680022, J=-0.3269725451, K=-0.3452941854, L=-0.1756309101, M=-0.3700125864, N=-0.2723292123, O=-0.2112519459, P=-0.338631384, Q=-0.2942304915, R=-0.236007944, S=-0.1851012218, T=-0.1321483894, U=-0.2189552563, V=-0.1943981611, W=-0.2279352451, X=-0.1755605769, Y=-0.2006774493, Z=-0.161320905, AA=-0.1818216059, AB=-0.2251566969, AC=-0.1903709064, AD=-0.1331564555, AE=-0.2117723881, AF=-0.2395886842, AG=-0.2409743249, AH=-0.4566786993, AI=-0.3460550169, AJ=-0.3344612777
[135] E="Adjustment for leverage and funging" | F="%" | G="calc" | H="-"
    I:AJ  =I129/I126   <- as written in I135  fmt 0%
        values: I=-0.2915412613, J=-0.3490264075, K=-0.3815471749, L=-0.2096512743, M=-0.3951473048, N=-0.3522075546, O=-0.2436933608, P=-0.3511315453, Q=-0.302039906, R=-0.2595389409, S=-0.2942440774, T=-0.3303441286, U=-0.2711644361, V=-0.2879059843, W=-0.2650424207, X=-0.3007483144, Y=-0.2836251438, Z=-0.3104560649, AA=-0.296479922, AB=-0.2669366675, AC=-0.2906515239, AD=-0.3296568898, AE=-0.2760612829, AF=-0.2570978079, AG=-0.2902258657, AH=-0.4653246315, AI=-0.3627622155, AJ=-0.373245076
[137] C="Leverage and funging adjustment for counterfactual impact estimates"
[138] E="Leverage and funging adjustment for counterfactual impact estimates" | F="%" | G="calc" | H="-"
    I:AJ  =((MIN(I72,0)*I73)+(MIN(I82,0)*I83)+I127)/I126   <- as written in I138  fmt 0%
        values: I=-0.2915412613, J=-0.3490264075, K=-0.3815471749, L=-0.2096512743, M=-0.3951473048, N=-0.3522075546, O=-0.2436933608, P=-0.3511315453, Q=-0.302039906, R=-0.2595389409, S=-0.2942440774, T=-0.3303441286, U=-0.2711644361, V=-0.2879059843, W=-0.2650424207, X=-0.3007483144, Y=-0.2836251438, Z=-0.3104560649, AA=-0.296479922, AB=-0.2669366675, AC=-0.2906515239, AD=-0.3296568898, AE=-0.2760612829, AF=-0.2570978079, AG=-0.2902258657, AH=-0.4653246315, AI=-0.3627622155, AJ=-0.373245076
```
