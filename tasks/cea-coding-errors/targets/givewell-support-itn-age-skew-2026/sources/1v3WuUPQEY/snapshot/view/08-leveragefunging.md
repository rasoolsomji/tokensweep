# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] I="Chad" | J="Côte d'Ivoire" | K:M="DRC" | N:O="Nigeria" | P="Zambia" | Q:AC="Nigeria"
[3] A="Supplemental calculations for the leverage/funging adjustment" | F="unit" | G="type" | H="All locations" | L="Ituri" | M="Kasai Oriental" | N="GF states" | O="PMI states" | Q="Abia" | R="Anambra" | S="Bayelsa" | T="Borno" | U="Edo" | V="Ekiti" | W="Enugu" | X="FCT" | Y="Imo" | Z="Kogi" | AA="Lagos" | AB="Ondo" | AC="Rivers"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AC  ='Main CEA'!F239   <- as written in F4
        values: F=xbenchmark, H=-, I=14.52683054, J=15.40929352, K=16.31792191, L=17.46647272, M=13.7276516, N=23.88780109, O=15.23918852, P=8.24394875, Q=19.48647881, R=7.089429813, S=14.57148898, T=18.03925933, U=9.861695031, V=15.12989594, W=9.489055484, X=14.90790508, Y=9.908934222, Z=18.45043611, AA=5.976111583, AB=11.28997602, AC=13.44414222
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:AC  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee"
    F:AC  =Inputs!F11   <- as written in F11
        values: F=%, G=input, H=-, I=0.957403, J=0.956397, K=0.944143, L=0.944143, M=0.944143, N=0.9613383, O=0.962933, P=0.95396, Q=0.958677, R=0.962056, S=0.957101, T=0.959273, U=0.957101, V=0.957101, W=0.957101, X=0.95754, Y=0.957101, Z=0.957205, AA=0.962523, AB=0.957101, AC=0.957101
[12] E="Percentage of total costs covered by other philanthropic actors"
    F:AC  =Inputs!F12   <- as written in F12
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[13] E="Percentage of total costs covered by domestic governments"
    F:AC  =Inputs!F13   <- as written in F13
        values: F=%, G=input, H=-, I=0.042597, J=0.043603, K=0.0560289, L=0.0560289, M=0.0560289, N=0.0386617, O=0.0386617, P=0.04604, Q=0.041323, R=0.037944, S=0.042899, T=0.040727, U=0.042899, V=0.042899, W=0.042899, X=0.04246, Y=0.042899, Z=0.042795, AA=0.037477, AB=0.042899, AC=0.042899
[15] C="Total costs"
[16] E="Total spending by all contributors" | G="main"
    F,H:AC  ='Main CEA'!F16   <- as written in F16
        values: F=$, H=-, I=1044492.236, J=1045590.9, K=1059161.589, L=1059161.589, M=1059161.589, N=1040216.54, O=1038493.852, P=1048261.982, Q=1043104.195, R=1039440.532, S=1044821.811, T=1042456.11, U=1044821.811, V=1044821.811, W=1044821.811, X=1044342.795, Y=1044821.811, Z=1044708.291, AA=1038936.212, AB=1044821.811, AC=1044821.811
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | G="main"
    F,H:AC  ='Main CEA'!F19   <- as written in F19
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000
[20] E="Total spending contributed by other philanthropic actors" | G="main"
    F,H:AC  ='Main CEA'!F20   <- as written in F20
        values: F=$, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[21] E="Total spending contributed by domestic governments" | G="main"
    F,H:AC  ='Main CEA'!F21   <- as written in F21
        values: F=$, H=-, I=44492.23577, J=45590.90001, K=59343.65875, L=59343.65875, M=59343.65875, N=40216.5398, O=40149.93774, P=48261.98163, Q=43104.19463, R=39440.53153, S=44821.81086, T=42456.10999, U=44821.81086, V=44821.81086, W=44821.81086, X=44342.79508, Y=44821.81086, Z=44708.29133, AA=38936.21243, AB=44821.81086, AC=44821.81086
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" | G="main"
    F,H:AC  ='Main CEA'!F24   <- as written in F24
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000
[25] E="Total spending causally downstream of donations to grantee" | G="main"
    F,H:AC  ='Main CEA'!F25   <- as written in F25
        values: F=$, H=-, I=44492.23577, J=45590.90001, K=59343.65875, L=59343.65875, M=59343.65875, N=40216.5398, O=40149.93774, P=48261.98163, Q=43104.19463, R=39440.53153, S=44821.81086, T=42456.10999, U=44821.81086, V=44821.81086, W=44821.81086, X=44342.79508, Y=44821.81086, Z=44708.29133, AA=38936.21243, AB=44821.81086, AC=44821.81086
[27] A="Counterfactual funding scenarios"
[29] C="Probability of scenarios in the absence of philanthropic funding"
[30] E="Scenario 1: Domestic governments would replace philanthropic costs"
    F:AC  =Inputs!F225   <- as written in F30
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1
[31] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
    F:AC  =Inputs!F226   <- as written in F31
        values: F=%, G=input, H=-, I=0.25, J=0, K=0.15, L=0.05, M=0.15, N=0.35, O=0.2, P=0.25, Q=0.03, R=0.03, S=0.03, T=0.03, U=0.03, V=0.03, W=0.03, X=0.03, Y=0.03, Z=0.03, AA=0.03, AB=0.03, AC=0.03
[32] E="Scenario 3: Other upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    F:AC  =Inputs!F227   <- as written in F32
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[33] E="Scenario 4: Distributions would go unfunded" | F="%" | G="calc" | H="-"
    I:AC  =1-SUM(I30:I32)   <- as written in I33  fmt 0%
        values: I=0.75, J=1, K=0.85, L=0.95, M=0.85, N=0.65, O=0.8, P=0.75, Q=0.87, R=0.87, S=0.87, T=0.87, U=0.87, V=0.87, W=0.87, X=0.87, Y=0.87, Z=0.87, AA=0.87, AB=0.87, AC=0.87
[35] C="Proportion of the program that would still occur in each scenario"
[36] E="Scenario 1: Domestic governments would replace philanthropic costs"
    F:AC  =Inputs!F230   <- as written in F36
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[37] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
    F:AC  =Inputs!F231   <- as written in F37
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[38] E="Scenario 3: Other upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" | F="%" | G="calc" | H="-"
    I:AC  =I20/I24   <- as written in I38  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[39] E="Scenario 4: Distributions would go unfunded"
    F:AC  =Inputs!F232   <- as written in F39
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[41] A="Value of spending"
[43] C="Cost-effectiveness of the program (before leverage and funging)"
[44] E="Units of value generated per dollar spent (before final adjustments)" | G="main"
    F,H:AC  ='Main CEA'!F179   <- as written in F44
        values: F=UoV, H=-, I=0.04123739723, J=0.03567518037, K=0.04643951152, L=0.05378730547, M=0.04265508657, N=0.08181009495, O=0.04137452273, P=0.02194273253, Q=0.0510040965, R=0.01814882181, S=0.03798924235, T=0.05590261594, U=0.02551198435, V=0.03946858259, W=0.02452478198, X=0.03887880439, Y=0.02563713114, Z=0.05720297594, AA=0.01519763698, AB=0.02929580815, AC=0.03500265812
[45] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:AC  ='Main CEA'!F208   <- as written in F45
        values: F=%, H=-, I=-0.04, J=-0.04, K=-0.12, L=-0.25, M=-0.2, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.19, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.04, Z=-0.19, AA=-0.04, AB=-0.04, AC=-0.04
[46] E="Total supplemental intervention-level adjustment" | G="main"
    F,H:AC  ='Main CEA'!F225   <- as written in F46
        values: F=%, H=-, I=0.505, J=0.505, K=0.505, L=0.505, M=0.505, N=0.455, O=0.505, P=0.505, Q=0.505, R=0.505, S=0.505, T=0.505, U=0.505, V=0.505, W=0.505, X=0.505, Y=0.505, Z=0.505, AA=0.505, AB=0.505, AC=0.505
[47] E="Units of value generated per dollar donated to grantee (after supplemental adjustments)" | F="UoV" | G="calc" | H="-"
    I:AC  =I44*(1+I45)*(1+I46)   <- as written in I47  fmt #,##0.000
        values: I=0.05957979152, J=0.0515435006, K=0.06150448906, L=0.06071242105, M=0.05135672423, N=0.1142723406, O=0.05977791044, P=0.03170285996, Q=0.07369071863, R=0.02622141775, S=0.05488685735, T=0.06814808396, U=0.03685971499, V=0.05702420812, W=0.035433405, X=0.05617209659, Y=0.03704052707, Z=0.06973328782, AA=0.02195754591, AB=0.04232658361, AC=0.05057184045
[49] C="Lives saved by the program (before leverage and funging)"
[50] E="Total lives saved (before final adjustments)" | G="main"
    F,H:AC  ='Main CEA'!F190   <- as written in F50
        values: F=#, H=-, I=346.2772788, J=225.3977606, K=334.7012808, L=422.3990155, M=288.7349053, N=578.7487812, O=297.131563, P=126.2579285, Q=399.2929861, R=137.4581143, S=245.9342363, T=403.3019584, U=180.883613, V=292.5602795, W=187.3979844, X=281.6672745, Y=202.33079, Z=448.2250583, AA=127.393847, AB=201.5499535, AC=271.6561424
[51] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:AC  ='Main CEA'!F208   <- as written in F51
        values: F=%, H=-, I=-0.04, J=-0.04, K=-0.12, L=-0.25, M=-0.2, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.19, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.04, Z=-0.19, AA=-0.04, AB=-0.04, AC=-0.04
[52] E="Total supplemental intervention-level adjustment affecting lives saved" | G="main"
    F,H:AC  ='Main CEA'!F250   <- as written in F52
        values: F=%, H=-, I=-0.01, J=-0.01, K=-0.01, L=-0.01, M=-0.01, N=-0.06, O=-0.01, P=-0.01, Q=-0.01, R=-0.01, S=-0.01, T=-0.01, U=-0.01, V=-0.01, W=-0.01, X=-0.01, Y=-0.01, Z=-0.01, AA=-0.01, AB=-0.01, AC=-0.01
[53] E="Total lives saved (after supplemental adjustments)" | F="#" | G="calc" | H="-"
    I:AC  =I50*(1+I51)*(1+I52)   <- as written in I53  fmt 0
        values: I=329.1019257, J=214.2180317, K=291.5917558, L=313.631269, M=228.678045, N=522.2629002, O=282.3938375, P=119.9955352, Q=379.488054, R=130.6401918, S=233.7358981, T=323.4078404, U=171.9117858, V=278.0492896, W=178.1030444, X=267.6965777, Y=192.2951829, Z=359.4316743, AA=121.0751122, AB=191.5530758, AC=258.1819978
[55] C="Counterfactual value of spending from non-philanthropic actors"
[56] E="Counterfactual value per dollar spent by domestic governments on malaria programs"
    F:AC  =Inputs!F235   <- as written in F56
        values: F=UoV, G=input, H=0.005057, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[57] E="Counterfactual value per dollar spent by the Global Fund or PMI"
    F:AC  =Inputs!F236   <- as written in F57
        values: F=UoV, G=input, H=0.015433, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[59] A="Value generated across different counterfactual scenarios" [note]
[61] C="Scenario 1: Domestic governments would replace philanthropic spending"
[62] D="Hypothetical impact of shifting government spending"
[63] E="Amount of spending domestic governments would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:AC  =I19   <- as written in I63  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000
[64] E="Value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AC  =I63*I47   <- as written in I64  fmt #,##0
        values: I=59579.79152, J=51543.5006, K=61504.48906, L=60712.42105, M=51356.72423, N=114272.3406, O=59777.91044, P=31702.85996, Q=73690.71863, R=26221.41775, S=54886.85735, T=68148.08396, U=36859.71499, V=57024.20812, W=35433.405, X=56172.09659, Y=37040.52707, Z=69733.28782, AA=21957.54591, AB=42326.58361, AC=50571.84045
[65] E="Value lost by shifting spending away from programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AC  =I63*$H56   <- as written in I65  fmt #,##0
        values: I=5057, J=5057, K=5057, L=5057, M=5057, N=5057, O=5057, P=5057, Q=5057, R=5057, S=5057, T=5057, U=5057, V=5057, W=5057, X=5057, Y=5057, Z=5057, AA=5057, AB=5057, AC=5057
[66] E="Net value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AC  =I64-I65   <- as written in I66  fmt #,##0
        values: I=54522.79152, J=46486.5006, K=56447.48906, L=55655.42105, M=46299.72423, N=109215.3406, O=54720.91044, P=26645.85996, Q=68633.71863, R=21164.41775, S=49829.85735, T=63091.08396, U=31802.71499, V=51967.20812, W=30376.405, X=51115.09659, Y=31983.52707, Z=64676.28782, AA=16900.54591, AB=37269.58361, AC=45514.84045
[67] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AC  =-I66   <- as written in I67  fmt #,##0
        values: I=-54522.79152, J=-46486.5006, K=-56447.48906, L=-55655.42105, M=-46299.72423, N=-109215.3406, O=-54720.91044, P=-26645.85996, Q=-68633.71863, R=-21164.41775, S=-49829.85735, T=-63091.08396, U=-31802.71499, V=-51967.20812, W=-30376.405, X=-51115.09659, Y=-31983.52707, Z=-64676.28782, AA=-16900.54591, AB=-37269.58361, AC=-45514.84045
[68] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AC  =F30   <- as written in F68
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1
[69] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:AC  =I67*I68   <- as written in I69  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=-6863.371863, R=-2116.441775, S=-4982.985735, T=-6309.108396, U=-3180.271499, V=-5196.720812, W=-3037.6405, X=-5111.509659, Y=-3198.352707, Z=-6467.628782, AA=-1690.054591, AB=-3726.958361, AC=-4551.484045
[71] C="Scenario 2: The Global Fund and/or PMI would replace philanthropic spending"
[72] D="Hypothetical impact of shifting Global Fund and/or PMI spending"
[73] E="Amount of spending the Global Fund and/or PMI would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:AC  =I19   <- as written in I73  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000
[74] E="Value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AC  =I73*I47   <- as written in I74  fmt #,##0
        values: I=59579.79152, J=51543.5006, K=61504.48906, L=60712.42105, M=51356.72423, N=114272.3406, O=59777.91044, P=31702.85996, Q=73690.71863, R=26221.41775, S=54886.85735, T=68148.08396, U=36859.71499, V=57024.20812, W=35433.405, X=56172.09659, Y=37040.52707, Z=69733.28782, AA=21957.54591, AB=42326.58361, AC=50571.84045
[75] E="Value lost by shifting spending away from programs the Global Fund and/or PMI would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AC  =I73*$H57   <- as written in I75  fmt #,##0
        values: I=15433, J=15433, K=15433, L=15433, M=15433, N=15433, O=15433, P=15433, Q=15433, R=15433, S=15433, T=15433, U=15433, V=15433, W=15433, X=15433, Y=15433, Z=15433, AA=15433, AB=15433, AC=15433
[76] E="Net value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AC  =I74-I75   <- as written in I76  fmt #,##0
        values: I=44146.79152, J=36110.5006, K=46071.48906, L=45279.42105, M=35923.72423, N=98839.34063, O=44344.91044, P=16269.85996, Q=58257.71863, R=10788.41775, S=39453.85735, T=52715.08396, U=21426.71499, V=41591.20812, W=20000.405, X=40739.09659, Y=21607.52707, Z=54300.28782, AA=6524.54591, AB=26893.58361, AC=35138.84045
[77] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AC  =-I76   <- as written in I77  fmt #,##0
        values: I=-44146.79152, J=-36110.5006, K=-46071.48906, L=-45279.42105, M=-35923.72423, N=-98839.34063, O=-44344.91044, P=-16269.85996, Q=-58257.71863, R=-10788.41775, S=-39453.85735, T=-52715.08396, U=-21426.71499, V=-41591.20812, W=-20000.405, X=-40739.09659, Y=-21607.52707, Z=-54300.28782, AA=-6524.54591, AB=-26893.58361, AC=-35138.84045
[78] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AC  =F31   <- as written in F78
        values: F=%, H=-, I=0.25, J=0, K=0.15, L=0.05, M=0.15, N=0.35, O=0.2, P=0.25, Q=0.03, R=0.03, S=0.03, T=0.03, U=0.03, V=0.03, W=0.03, X=0.03, Y=0.03, Z=0.03, AA=0.03, AB=0.03, AC=0.03
[79] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:AC  =I77*I78   <- as written in I79  fmt #,##0
        values: I=-11036.69788, J=0, K=-6910.723359, L=-2263.971053, M=-5388.558634, N=-34593.76922, O=-8868.982089, P=-4067.464989, Q=-1747.731559, R=-323.6525326, S=-1183.61572, T=-1581.452519, U=-642.8014498, V=-1247.736244, W=-600.0121501, X=-1222.172898, Y=-648.2258121, Z=-1629.008634, AA=-195.7363773, AB=-806.8075084, AC=-1054.165213
[81] C="Scenario 3: Other upstream costs would stay the same and the program would be smaller"
[82] D="Hypothetical impact of shifting government spending"
[83] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AC  =I21*(1-I38)   <- as written in I83  fmt "$"#,##0
        values: I=44492.23577, J=45590.90001, K=59343.65875, L=59343.65875, M=59343.65875, N=40216.5398, O=40149.93774, P=48261.98163, Q=43104.19463, R=39440.53153, S=44821.81086, T=42456.10999, U=44821.81086, V=44821.81086, W=44821.81086, X=44342.79508, Y=44821.81086, Z=44708.29133, AA=38936.21243, AB=44821.81086, AC=44821.81086
[84] E="Value generated by shifting spending toward programs domestic governments would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:AC  =I83*$H56   <- as written in I84  fmt #,##0
        values: I=224.9972363, J=230.5531814, K=300.1008823, L=300.1008823, M=300.1008823, N=203.3750418, O=203.0382352, P=244.0608411, Q=217.9779123, R=199.4507679, S=226.6638975, T=214.7005482, U=226.6638975, V=226.6638975, W=226.6638975, X=224.2415147, Y=226.6638975, Z=226.0898292, AA=196.9004263, AB=226.6638975, AC=226.6638975
[85] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AC  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0  fmt #,##0
[86] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AC  =I84-I85   <- as written in I86  fmt #,##0
        values: I=224.9972363, J=230.5531814, K=300.1008823, L=300.1008823, M=300.1008823, N=203.3750418, O=203.0382352, P=244.0608411, Q=217.9779123, R=199.4507679, S=226.6638975, T=214.7005482, U=226.6638975, V=226.6638975, W=226.6638975, X=224.2415147, Y=226.6638975, Z=226.0898292, AA=196.9004263, AB=226.6638975, AC=226.6638975
[87] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AC  =-I86   <- as written in I87  fmt #,##0
        values: I=-224.9972363, J=-230.5531814, K=-300.1008823, L=-300.1008823, M=-300.1008823, N=-203.3750418, O=-203.0382352, P=-244.0608411, Q=-217.9779123, R=-199.4507679, S=-226.6638975, T=-214.7005482, U=-226.6638975, V=-226.6638975, W=-226.6638975, X=-224.2415147, Y=-226.6638975, Z=-226.0898292, AA=-196.9004263, AB=-226.6638975, AC=-226.6638975
[88] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AC  =F32   <- as written in F88
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[89] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AC  =I87*I88   <- as written in I89  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[91] C="Scenario 4: The grantee program would go unfunded"
[92] D="Hypothetical impact of shifting government spending"
[93] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AC  =I21   <- as written in I93  fmt "$"#,##0
        values: I=44492.23577, J=45590.90001, K=59343.65875, L=59343.65875, M=59343.65875, N=40216.5398, O=40149.93774, P=48261.98163, Q=43104.19463, R=39440.53153, S=44821.81086, T=42456.10999, U=44821.81086, V=44821.81086, W=44821.81086, X=44342.79508, Y=44821.81086, Z=44708.29133, AA=38936.21243, AB=44821.81086, AC=44821.81086
[94] E="Value generated by shifting spending to programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AC  =I93*$H56   <- as written in I94  fmt #,##0
        values: I=224.9972363, J=230.5531814, K=300.1008823, L=300.1008823, M=300.1008823, N=203.3750418, O=203.0382352, P=244.0608411, Q=217.9779123, R=199.4507679, S=226.6638975, T=214.7005482, U=226.6638975, V=226.6638975, W=226.6638975, X=224.2415147, Y=226.6638975, Z=226.0898292, AA=196.9004263, AB=226.6638975, AC=226.6638975
[95] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AC  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0  fmt #,##0
[96] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AC  =I94-I95   <- as written in I96  fmt #,##0
        values: I=224.9972363, J=230.5531814, K=300.1008823, L=300.1008823, M=300.1008823, N=203.3750418, O=203.0382352, P=244.0608411, Q=217.9779123, R=199.4507679, S=226.6638975, T=214.7005482, U=226.6638975, V=226.6638975, W=226.6638975, X=224.2415147, Y=226.6638975, Z=226.0898292, AA=196.9004263, AB=226.6638975, AC=226.6638975
[97] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AC  =-I96   <- as written in I97  fmt #,##0
        values: I=-224.9972363, J=-230.5531814, K=-300.1008823, L=-300.1008823, M=-300.1008823, N=-203.3750418, O=-203.0382352, P=-244.0608411, Q=-217.9779123, R=-199.4507679, S=-226.6638975, T=-214.7005482, U=-226.6638975, V=-226.6638975, W=-226.6638975, X=-224.2415147, Y=-226.6638975, Z=-226.0898292, AA=-196.9004263, AB=-226.6638975, AC=-226.6638975
[98] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AC  =F33   <- as written in F98
        values: F=%, H=-, I=0.75, J=1, K=0.85, L=0.95, M=0.85, N=0.65, O=0.8, P=0.75, Q=0.87, R=0.87, S=0.87, T=0.87, U=0.87, V=0.87, W=0.87, X=0.87, Y=0.87, Z=0.87, AA=0.87, AB=0.87, AC=0.87
[99] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AC  =I97*I98   <- as written in I99  fmt #,##0
        values: I=-168.7479272, J=-230.5531814, K=-255.0857499, L=-285.0958382, M=-255.0857499, N=-132.1937771, O=-162.4305881, P=-183.0456308, Q=-189.6407837, R=-173.5221681, S=-197.1975909, T=-186.789477, U=-197.1975909, V=-197.1975909, W=-197.1975909, X=-195.0901178, Y=-197.1975909, Z=-196.6981514, AA=-171.3033709, AB=-197.1975909, AC=-197.1975909
[101] A="Final leverage and funging adjustment"
[103] C="Change in value generated as a result of leverage and funging"
[104] E="Total value generated by grantee spending before adjusting for leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AC  =I19*I47   <- as written in I104  fmt #,##0
        values: I=59579.79152, J=51543.5006, K=61504.48906, L=60712.42105, M=51356.72423, N=114272.3406, O=59777.91044, P=31702.85996, Q=73690.71863, R=26221.41775, S=54886.85735, T=68148.08396, U=36859.71499, V=57024.20812, W=35433.405, X=56172.09659, Y=37040.52707, Z=69733.28782, AA=21957.54591, AB=42326.58361, AC=50571.84045
[105] E="Change in value generated as a result of crowding funding into the program (leverage)" | F="UoV" | G="calc" | H="-"
    I:AC  =SUM(I89,I99)   <- as written in I105  fmt #,##0
        values: I=-168.7479272, J=-230.5531814, K=-255.0857499, L=-285.0958382, M=-255.0857499, N=-132.1937771, O=-162.4305881, P=-183.0456308, Q=-189.6407837, R=-173.5221681, S=-197.1975909, T=-186.789477, U=-197.1975909, V=-197.1975909, W=-197.1975909, X=-195.0901178, Y=-197.1975909, Z=-196.6981514, AA=-171.3033709, AB=-197.1975909, AC=-197.1975909
[106] E="Change in value generated as a result of crowding funding out of the program (funging)" | F="UoV" | G="calc" | H="-"
    I:AC  =SUM(I69,I79)   <- as written in I106  fmt #,##0
        values: I=-11036.69788, J=0, K=-6910.723359, L=-2263.971053, M=-5388.558634, N=-34593.76922, O=-8868.982089, P=-4067.464989, Q=-8611.103422, R=-2440.094308, S=-6166.601455, T=-7890.560915, U=-3823.072949, V=-6444.457056, W=-3637.652651, X=-6333.682557, Y=-3846.578519, Z=-8096.637416, AA=-1885.790968, AB=-4533.76587, AC=-5605.649258
[107] E="Total expected change in value generated as a result of leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AC  =SUM(I69,I79,I89,I99)   <- as written in I107  fmt #,##0
        values: I=-11205.44581, J=-230.5531814, K=-7165.809108, L=-2549.066891, M=-5643.644384, N=-34725.963, O=-9031.412677, P=-4250.51062, Q=-8800.744205, R=-2613.616476, S=-6363.799046, T=-8077.350392, U=-4020.27054, V=-6641.654647, W=-3834.850241, X=-6528.772674, Y=-4043.77611, Z=-8293.335568, AA=-2057.094339, AB=-4730.963461, AC=-5802.846849
[108] E="Total value generated by grantee spending after adjusting for leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AC  =SUM(I104,I107)   <- as written in I108  fmt #,##0
        values: I=48374.34571, J=51312.94742, K=54338.67995, L=58163.35416, M=45713.07984, N=79546.37763, O=50746.49777, P=27452.34934, Q=64889.97442, R=23607.80128, S=48523.0583, T=60070.73357, U=32839.44445, V=50382.55348, W=31598.55476, X=49643.32391, Y=32996.75096, Z=61439.95225, AA=19900.45157, AB=37595.62015, AC=44768.9936
[110] C="Final leverage and funging adjustment"
[111] E="Adjustment for the possibility of crowding funding into the program (leverage)" | F="%" | G="calc" | H="-"
    I:AC  =I105/I104   <- as written in I111  fmt 0%
        values: I=-0.002832301405, J=-0.004472982601, K=-0.004147433039, L=-0.004695840377, M=-0.004966939652, N=-0.001156830922, O=-0.002717234291, P=-0.005773789213, Q=-0.00257346905, R=-0.006617573838, S=-0.003592801636, T=-0.002740935124, U=-0.005349948878, V=-0.003458138172, W=-0.00556530175, X=-0.0034730788, Y=-0.005323833284, Z=-0.00282072103, AA=-0.007801571795, AB=-0.004658953641, AC=-0.003899355632
[112] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="calc" | H="-"
    I:AC  =I106/I104   <- as written in I112  fmt 0%
        values: I=-0.1852423045, J=0, K=-0.1123612839, L=-0.03729008024, M=-0.104924111, N=-0.3027309061, O=-0.1483655421, P=-0.1282996233, Q=-0.1168546539, R=-0.09305729884, S=-0.1123511484, T=-0.1157855138, U=-0.1037195472, V=-0.1130126532, W=-0.1026616734, X=-0.1127549609, Y=-0.1038478343, Z=-0.1161086429, AA=-0.08588350338, AB=-0.10711391, AC=-0.110845269
[113] E="Adjustment for leverage and funging" | F="%" | G="calc" | H="-"
    I:AC  =I107/I104   <- as written in I113  fmt 0%
        values: I=-0.1880746059, J=-0.004472982601, K=-0.116508717, L=-0.04198592062, M=-0.1098910507, N=-0.303887737, O=-0.1510827764, P=-0.1340734125, Q=-0.119428123, R=-0.09967487268, S=-0.11594395, T=-0.1185264489, U=-0.1090694961, V=-0.1164707914, W=-0.1082269751, X=-0.1162280397, Y=-0.1091716676, Z=-0.118929364, AA=-0.09368507517, AB=-0.1117728637, AC=-0.1147446246
[115] C="Leverage and funging adjustment for counterfactual impact estimates"
[116] E="Leverage and funging adjustment for counterfactual impact estimates" | F="%" | G="calc" | H="-"
    I:AC  =((MIN(I67,0)*I68)+(MIN(I77,0)*I78)+I105)/I104   <- as written in I116  fmt 0%
        values: I=-0.1880746059, J=-0.004472982601, K=-0.116508717, L=-0.04198592062, M=-0.1098910507, N=-0.303887737, O=-0.1510827764, P=-0.1340734125, Q=-0.119428123, R=-0.09967487268, S=-0.11594395, T=-0.1185264489, U=-0.1090694961, V=-0.1164707914, W=-0.1082269751, X=-0.1162280397, Y=-0.1091716676, Z=-0.118929364, AA=-0.09368507517, AB=-0.1117728637, AC=-0.1147446246
```
