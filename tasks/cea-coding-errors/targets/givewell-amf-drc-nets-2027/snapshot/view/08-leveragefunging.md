# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation" | V="Malaria Consortium"
[2] I="Chad" | J="Côte d'Ivoire" | K:M="DRC" | N="Ghana" | O="Guinea" | P:Q="Nigeria" | R="South Sudan" | S="Togo" | T="Uganda" | U="Zambia" | V:AH="Nigeria"
[3] A="Supplemental calculations for the leverage/funging adjustment" | F="unit" | G="type" | H="All locations" | L="Ituri" | M="Kasai Oriental" | P="GF states" | Q="PMI states" | V="Abia" | W="Anambra" | X="Bayelsa" | Y="Borno" | Z="Edo" | AA="Ekiti" | AB="Enugu" | AC="FCT" | AD="Imo" | AE="Kogi" | AF="Lagos" | AG="Ondo" | AH="Rivers"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AH  ='Main CEA'!F239   <- as written in F4
        values: F=xbenchmark, H=-, I=11.69648357, J=14.99934524, K=15.47104338, L=17.03192501, M=13.4441615, N=6.263384155, O=19.83900932, P=26.06005878, Q=15.38091501, R=13.81751614, S=9.191672825, T=21.30939782, U=8.709837798, V=17.07764648, W=7.608106722, X=14.47939377, Y=19.41460083, Z=9.799847742, AA=15.05153964, AB=9.444652476, AC=14.83791207, AD=9.866810079, AE=18.36011648, AF=5.714369176, AG=11.28997602, AH=13.4126089
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:G,I:AH  =Inputs!F8   <- as written in F8
        values: F=$, G=input, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
    H  entered values: H=276000000
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee"
    F:AH  =Inputs!F11   <- as written in F11
        values: F=%, G=input, H=-, I=0.957403, J=0.956397, K=0.946536, L=0.944143, M=0.944143, N=0.9562847, O=0.9562847, P=0.9613383, Q=0.962933, R=0.936798, S=0.9595745, T=0.9553321, U=0.95396, V=0.958677, W=0.957101, X=0.957101, Y=0.959273, Z=0.957101, AA=0.957101, AB=0.957101, AC=0.95754, AD=0.957101, AE=0.957205, AF=0.957101, AG=0.957101, AH=0.957101
[12] E="Percentage of total costs covered by other philanthropic actors"
    F:AH  =Inputs!F12   <- as written in F12
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0
[13] E="Percentage of total costs covered by domestic governments"
    F:AH  =Inputs!F13   <- as written in F13
        values: F=%, G=input, H=-, I=0.042597, J=0.043603, K=0.0534641, L=0.0560289, M=0.0560289, N=0.0437153, O=0.0437153, P=0.0386617, Q=0.0386617, R=0.0632021, S=0.0404255, T=0.0446679, U=0.04604, V=0.041323, W=0.042899, X=0.042899, Y=0.040727, Z=0.042899, AA=0.042899, AB=0.042899, AC=0.04246, AD=0.042899, AE=0.042795, AF=0.042899, AG=0.042899, AH=0.042899
[15] C="Total costs"
[16] E="Total spending by all contributors" | G="main"
    F,H:AH  ='Main CEA'!F16   <- as written in F16
        values: F=$, H=-, I=288279857.1, J=288583088.4, K=291589543.3, L=292328598.5, M=292328598.5, N=288616977.8, O=288616977.8, P=287099765, Q=286624303, R=294620611.9, S=287627484.9, T=288904769.3, U=289320306.9, V=287896757.7, W=288370819.8, X=288370819.8, Y=287717886.4, Z=288370819.8, AA=288370819.8, AB=288370819.8, AC=288238611.4, AD=288370819.8, AE=288339488.4, AF=288370819.8, AG=288370819.8, AH=288370819.8
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | G="main"
    F,H:AH  ='Main CEA'!F19   <- as written in F19
        values: F=$, H=-, I=276000000, J=276000000, K=276000000, L=276000000, M=276000000, N=276000000, O=276000000, P=276000000, Q=276000000, R=276000000, S=276000000, T=276000000, U=276000000, V=276000000, W=276000000, X=276000000, Y=276000000, Z=276000000, AA=276000000, AB=276000000, AC=276000000, AD=276000000, AE=276000000, AF=276000000, AG=276000000, AH=276000000
[20] E="Total spending contributed by other philanthropic actors" | G="main"
    F,H:AH  ='Main CEA'!F20   <- as written in F20
        values: F=$, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0
[21] E="Total spending contributed by domestic governments" | G="main"
    F,H:AH  ='Main CEA'!F21   <- as written in F21
        values: F=$, H=-, I=12279857.07, J=12583088.4, K=15589572.5, L=16378849.81, M=16378849.81, N=12616977.77, O=12616977.77, P=11099764.98, Q=11081382.82, R=18620641.38, S=11627484.89, T=12904769.35, U=13320306.93, V=11896757.72, W=12370819.8, X=12370819.8, Y=11717886.36, Z=12370819.8, AA=12370819.8, AB=12370819.8, AC=12238611.44, AD=12370819.8, AE=12339488.41, AF=12370819.8, AG=12370819.8, AH=12370819.8
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" | G="main"
    F,H:AH  ='Main CEA'!F24   <- as written in F24
        values: F=$, H=-, I=276000000, J=276000000, K=276000000, L=276000000, M=276000000, N=276000000, O=276000000, P=276000000, Q=276000000, R=276000000, S=276000000, T=276000000, U=276000000, V=276000000, W=276000000, X=276000000, Y=276000000, Z=276000000, AA=276000000, AB=276000000, AC=276000000, AD=276000000, AE=276000000, AF=276000000, AG=276000000, AH=276000000
[25] E="Total spending causally downstream of donations to grantee" | G="main"
    F,H:AH  ='Main CEA'!F25   <- as written in F25
        values: F=$, H=-, I=12279857.07, J=12583088.4, K=15589572.5, L=16378849.81, M=16378849.81, N=12616977.77, O=12616977.77, P=11099764.98, Q=11081382.82, R=18620641.38, S=11627484.89, T=12904769.35, U=13320306.93, V=11896757.72, W=12370819.8, X=12370819.8, Y=11717886.36, Z=12370819.8, AA=12370819.8, AB=12370819.8, AC=12238611.44, AD=12370819.8, AE=12339488.41, AF=12370819.8, AG=12370819.8, AH=12370819.8
[27] A="Counterfactual funding scenarios"
[29] C="Probability of scenarios in the absence of philanthropic funding"
[30] E="Scenario 1: Domestic governments would replace philanthropic costs"
    F:AH  =Inputs!F225   <- as written in F30
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1
[31] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
    F:AH  =Inputs!F226   <- as written in F31
        values: F=%, G=input, H=-, I=0.25, J=0, K=0.15, L=0.05, M=0.15, N=0.15, O=0, P=0.35, Q=0.2, R=0.15, S=0.6, T=0.4, U=0.25, V=0.03, W=0.03, X=0.03, Y=0.03, Z=0.03, AA=0.03, AB=0.03, AC=0.03, AD=0.03, AE=0.03, AF=0.03, AG=0.03, AH=0.03
[32] E="Scenario 3: Other upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    F:AH  =Inputs!F227   <- as written in F32
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0
[33] E="Scenario 4: Distributions would go unfunded" | F="%" | G="calc" | H="-"
    I:AH  =1-SUM(I30:I32)   <- as written in I33  fmt 0%
        values: I=0.75, J=1, K=0.85, L=0.95, M=0.85, N=0.85, O=1, P=0.65, Q=0.8, R=0.85, S=0.4, T=0.6, U=0.75, V=0.87, W=0.87, X=0.87, Y=0.87, Z=0.87, AA=0.87, AB=0.87, AC=0.87, AD=0.87, AE=0.87, AF=0.87, AG=0.87, AH=0.87
[35] C="Proportion of the program that would still occur in each scenario"
[36] E="Scenario 1: Domestic governments would replace philanthropic costs"
    F:AH  =Inputs!F230   <- as written in F36
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[37] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
    F:AH  =Inputs!F231   <- as written in F37
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[38] E="Scenario 3: Other upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" | F="%" | G="calc" | H="-"
    I:AH  =I20/I24   <- as written in I38  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0
[39] E="Scenario 4: Distributions would go unfunded"
    F:AH  =Inputs!F232   <- as written in F39
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[41] A="Value of spending"
[43] C="Cost-effectiveness of the program (before leverage and funging)"
[44] E="Units of value generated per dollar spent (before final adjustments)" | G="main"
    F,H:AH  ='Main CEA'!F179   <- as written in F44
        values: F=UoV, H=-, I=0.03253948708, J=0.03473032448, K=0.04392347959, L=0.05243784449, M=0.04173264954, N=0.01525846625, O=0.05096484866, P=0.08977733666, Q=0.04178283982, R=0.03978310033, S=0.04119328139, T=0.0831910658, U=0.02337445136, V=0.04462258115, W=0.01954174382, X=0.0377452623, Y=0.06022092787, Z=0.02534813757, AA=0.0392609999, AB=0.02440714885, AC=0.03869337785, AD=0.02552553522, AE=0.0569193894, AF=0.01452482541, AG=0.02929580815, AH=0.03491911956
[45] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:AH  ='Main CEA'!F208   <- as written in F45
        values: F=%, H=-, I=-0.04, J=-0.04, K=-0.12, L=-0.25, M=-0.2, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.04, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.19, Z=-0.04, AA=-0.04, AB=-0.04, AC=-0.04, AD=-0.04, AE=-0.19, AF=-0.04, AG=-0.04, AH=-0.04
[46] E="Total supplemental intervention-level adjustment" | G="main"
    F,H:AH  ='Main CEA'!F225   <- as written in F46
        values: F=%, H=-, I=0.505, J=0.505, K=0.505, L=0.505, M=0.505, N=0.505, O=0.355, P=0.455, Q=0.505, R=0.355, S=0.355, T=0.355, U=0.505, V=0.505, W=0.505, X=0.505, Y=0.505, Z=0.505, AA=0.505, AB=0.505, AC=0.505, AD=0.505, AE=0.505, AF=0.505, AG=0.505, AH=0.505
[47] E="Units of value generated per dollar donated to grantee (after supplemental adjustments)" | F="UoV" | G="calc" | H="-"
    I:AH  =I44*(1+I45)*(1+I46)   <- as written in I47  fmt #,##0.000
        values: I=0.04701305094, J=0.05017837282, K=0.05817225636, L=0.05918921696, M=0.05024611005, N=0.02204543204, O=0.06629507514, P=0.1254009838, Q=0.06036784697, R=0.0517498569, S=0.05358422044, T=0.1082149384, U=0.03377140733, V=0.06447070525, W=0.02823391147, X=0.05453435498, Y=0.07341232212, Z=0.03662298916, AA=0.05672429265, AB=0.03526344866, AC=0.05590419231, AD=0.03687929328, AE=0.06938758165, AF=0.02098546775, AG=0.04232658361, AH=0.05045114393
[49] C="Lives saved by the program (before leverage and funging)"
[50] E="Total lives saved (before final adjustments)" | G="main"
    F,H:AH  ='Main CEA'!F190   <- as written in F50
        values: F=#, H=-, I=71763.77904, J=65071.35487, K=87372.96654, L=113032.5765, M=77264.5036, N=29336.55312, O=95941.43226, P=179063.763, Q=82734.24306, R=79279.31689, S=83468.09218, T=182841.4289, U=40110.53956, V=92650.25949, W=40850.21464, X=67441.91419, Y=123407.8545, Z=49603.2488, AA=80321.95494, AB=51473.75985, AC=77369.39785, AD=55600.21764, AE=123096.8172, AF=32385.57828, AG=55627.78717, AH=74798.15236
[51] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:AH  ='Main CEA'!F208   <- as written in F51
        values: F=%, H=-, I=-0.04, J=-0.04, K=-0.12, L=-0.25, M=-0.2, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.04, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.19, Z=-0.04, AA=-0.04, AB=-0.04, AC=-0.04, AD=-0.04, AE=-0.19, AF=-0.04, AG=-0.04, AH=-0.04
[52] E="Total supplemental intervention-level adjustment affecting lives saved" | G="main"
    F,H:AH  ='Main CEA'!F250   <- as written in F52
        values: F=%, H=-, I=-0.01, J=-0.01, K=-0.01, L=-0.01, M=-0.01, N=-0.01, O=-0.16, P=-0.06, Q=-0.01, R=-0.16, S=-0.16, T=-0.16, U=-0.01, V=-0.01, W=-0.01, X=-0.01, Y=-0.01, Z=-0.01, AA=-0.01, AB=-0.01, AC=-0.01, AD=-0.01, AE=-0.01, AF=-0.01, AG=-0.01, AH=-0.01
[53] E="Total lives saved (after supplemental adjustments)" | F="#" | G="calc" | H="-"
    I:AH  =I50*(1+I51)*(1+I52)   <- as written in I53  fmt 0
        values: I=68204.2956, J=61843.81567, K=76119.32845, L=83926.68802, M=61193.48685, N=27881.46009, O=77367.17097, P=161587.1397, Q=78630.6246, R=63930.84114, S=67308.66953, T=147443.3283, U=38121.0568, V=88054.80662, W=38824.04399, X=64096.79525, Y=98960.75856, Z=47142.92766, AA=76337.98597, AB=48920.66136, AC=73531.87571, AD=52842.44684, AE=98711.33769, AF=30779.2536, AG=52868.64892, AH=71088.164
[55] C="Counterfactual value of spending from non-philanthropic actors"
[56] E="Counterfactual value per dollar spent by domestic governments on malaria programs"
    F:AH  =Inputs!F235   <- as written in F56
        values: F=UoV, G=input, H=0.005057, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[57] E="Counterfactual value per dollar spent by the Global Fund or PMI"
    F:AH  =Inputs!F236   <- as written in F57
        values: F=UoV, G=input, H=0.015433, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[59] A="Value generated across different counterfactual scenarios" [note]
[61] C="Scenario 1: Domestic governments would replace philanthropic spending"
[62] D="Hypothetical impact of shifting government spending"
[63] E="Amount of spending domestic governments would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:AH  =I19   <- as written in I63  fmt "$"#,##0
        values: I=276000000, J=276000000, K=276000000, L=276000000, M=276000000, N=276000000, O=276000000, P=276000000, Q=276000000, R=276000000, S=276000000, T=276000000, U=276000000, V=276000000, W=276000000, X=276000000, Y=276000000, Z=276000000, AA=276000000, AB=276000000, AC=276000000, AD=276000000, AE=276000000, AF=276000000, AG=276000000, AH=276000000
[64] E="Value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AH  =I63*I47   <- as written in I64  fmt #,##0
        values: I=12975602.06, J=13849230.9, K=16055542.76, L=16336223.88, M=13867926.37, N=6084539.244, O=18297440.74, P=34610671.54, Q=16661525.76, R=14282960.51, S=14789244.84, T=29867323, U=9320908.423, V=17793914.65, W=7792559.565, X=15051481.97, Y=20261800.9, Z=10107945.01, AA=15655904.77, AB=9732711.831, AC=15429557.08, AD=10178684.94, AE=19150972.53, AF=5791989.1, AG=11682137.08, AH=13924515.73
[65] E="Value lost by shifting spending away from programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AH  =I63*$H56   <- as written in I65  fmt #,##0
        values: I=1395732, J=1395732, K=1395732, L=1395732, M=1395732, N=1395732, O=1395732, P=1395732, Q=1395732, R=1395732, S=1395732, T=1395732, U=1395732, V=1395732, W=1395732, X=1395732, Y=1395732, Z=1395732, AA=1395732, AB=1395732, AC=1395732, AD=1395732, AE=1395732, AF=1395732, AG=1395732, AH=1395732
[66] E="Net value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AH  =I64-I65   <- as written in I66  fmt #,##0
        values: I=11579870.06, J=12453498.9, K=14659810.76, L=14940491.88, M=12472194.37, N=4688807.244, O=16901708.74, P=33214939.54, Q=15265793.76, R=12887228.51, S=13393512.84, T=28471591, U=7925176.423, V=16398182.65, W=6396827.565, X=13655749.97, Y=18866068.9, Z=8712213.008, AA=14260172.77, AB=8336979.831, AC=14033825.08, AD=8782952.945, AE=17755240.53, AF=4396257.1, AG=10286405.08, AH=12528783.73
[67] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AH  =-I66   <- as written in I67  fmt #,##0
        values: I=-11579870.06, J=-12453498.9, K=-14659810.76, L=-14940491.88, M=-12472194.37, N=-4688807.244, O=-16901708.74, P=-33214939.54, Q=-15265793.76, R=-12887228.51, S=-13393512.84, T=-28471591, U=-7925176.423, V=-16398182.65, W=-6396827.565, X=-13655749.97, Y=-18866068.9, Z=-8712213.008, AA=-14260172.77, AB=-8336979.831, AC=-14033825.08, AD=-8782952.945, AE=-17755240.53, AF=-4396257.1, AG=-10286405.08, AH=-12528783.73
[68] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AH  =F30   <- as written in F68
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1
[69] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:AH  =I67*I68   <- as written in I69  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=-1639818.265, W=-639682.7565, X=-1365574.997, Y=-1886606.89, Z=-871221.3008, AA=-1426017.277, AB=-833697.9831, AC=-1403382.508, AD=-878295.2945, AE=-1775524.053, AF=-439625.71, AG=-1028640.508, AH=-1252878.373
[71] C="Scenario 2: The Global Fund and/or PMI would replace philanthropic spending"
[72] D="Hypothetical impact of shifting Global Fund and/or PMI spending"
[73] E="Amount of spending the Global Fund and/or PMI would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:AH  =I19   <- as written in I73  fmt "$"#,##0
        values: I=276000000, J=276000000, K=276000000, L=276000000, M=276000000, N=276000000, O=276000000, P=276000000, Q=276000000, R=276000000, S=276000000, T=276000000, U=276000000, V=276000000, W=276000000, X=276000000, Y=276000000, Z=276000000, AA=276000000, AB=276000000, AC=276000000, AD=276000000, AE=276000000, AF=276000000, AG=276000000, AH=276000000
[74] E="Value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AH  =I73*I47   <- as written in I74  fmt #,##0
        values: I=12975602.06, J=13849230.9, K=16055542.76, L=16336223.88, M=13867926.37, N=6084539.244, O=18297440.74, P=34610671.54, Q=16661525.76, R=14282960.51, S=14789244.84, T=29867323, U=9320908.423, V=17793914.65, W=7792559.565, X=15051481.97, Y=20261800.9, Z=10107945.01, AA=15655904.77, AB=9732711.831, AC=15429557.08, AD=10178684.94, AE=19150972.53, AF=5791989.1, AG=11682137.08, AH=13924515.73
[75] E="Value lost by shifting spending away from programs the Global Fund and/or PMI would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AH  =I73*$H57   <- as written in I75  fmt #,##0
        values: I=4259508, J=4259508, K=4259508, L=4259508, M=4259508, N=4259508, O=4259508, P=4259508, Q=4259508, R=4259508, S=4259508, T=4259508, U=4259508, V=4259508, W=4259508, X=4259508, Y=4259508, Z=4259508, AA=4259508, AB=4259508, AC=4259508, AD=4259508, AE=4259508, AF=4259508, AG=4259508, AH=4259508
[76] E="Net value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AH  =I74-I75   <- as written in I76  fmt #,##0
        values: I=8716094.059, J=9589722.897, K=11796034.76, L=12076715.88, M=9608418.374, N=1825031.244, O=14037932.74, P=30351163.54, Q=12402017.76, R=10023452.51, S=10529736.84, T=25607815, U=5061400.423, V=13534406.65, W=3533051.565, X=10791973.97, Y=16002292.9, Z=5848437.008, AA=11396396.77, AB=5473203.831, AC=11170049.08, AD=5919176.945, AE=14891464.53, AF=1532481.1, AG=7422629.077, AH=9665007.726
[77] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AH  =-I76   <- as written in I77  fmt #,##0
        values: I=-8716094.059, J=-9589722.897, K=-11796034.76, L=-12076715.88, M=-9608418.374, N=-1825031.244, O=-14037932.74, P=-30351163.54, Q=-12402017.76, R=-10023452.51, S=-10529736.84, T=-25607815, U=-5061400.423, V=-13534406.65, W=-3533051.565, X=-10791973.97, Y=-16002292.9, Z=-5848437.008, AA=-11396396.77, AB=-5473203.831, AC=-11170049.08, AD=-5919176.945, AE=-14891464.53, AF=-1532481.1, AG=-7422629.077, AH=-9665007.726
[78] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AH  =F31   <- as written in F78
        values: F=%, H=-, I=0.25, J=0, K=0.15, L=0.05, M=0.15, N=0.15, O=0, P=0.35, Q=0.2, R=0.15, S=0.6, T=0.4, U=0.25, V=0.03, W=0.03, X=0.03, Y=0.03, Z=0.03, AA=0.03, AB=0.03, AC=0.03, AD=0.03, AE=0.03, AF=0.03, AG=0.03, AH=0.03
[79] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:AH  =I77*I78   <- as written in I79  fmt #,##0
        values: I=-2179023.515, J=0, K=-1769405.214, L=-603835.7941, M=-1441262.756, N=-273754.6867, O=0, P=-10622907.24, Q=-2480403.553, R=-1503517.876, S=-6317842.104, T=-10243126, U=-1265350.106, V=-406032.1995, W=-105991.5469, X=-323759.2192, Y=-480068.7871, Z=-175453.1103, AA=-341891.9031, AB=-164196.1149, AC=-335101.4724, AD=-177575.3083, AE=-446743.936, AF=-45974.43301, AG=-222678.8723, AH=-289950.2318
[81] C="Scenario 3: Other upstream costs would stay the same and the program would be smaller"
[82] D="Hypothetical impact of shifting government spending"
[83] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AH  =I21*(1-I38)   <- as written in I83  fmt "$"#,##0
        values: I=12279857.07, J=12583088.4, K=15589572.5, L=16378849.81, M=16378849.81, N=12616977.77, O=12616977.77, P=11099764.98, Q=11081382.82, R=18620641.38, S=11627484.89, T=12904769.35, U=13320306.93, V=11896757.72, W=12370819.8, X=12370819.8, Y=11717886.36, Z=12370819.8, AA=12370819.8, AB=12370819.8, AC=12238611.44, AD=12370819.8, AE=12339488.41, AF=12370819.8, AG=12370819.8, AH=12370819.8
[84] E="Value generated by shifting spending toward programs domestic governments would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:AH  =I83*$H56   <- as written in I84  fmt #,##0
        values: I=62099.23721, J=63632.67806, K=78836.46815, L=82827.84351, M=82827.84351, N=63804.05657, O=63804.05657, P=56131.51152, Q=56038.5529, R=94164.58344, S=58800.19109, T=65259.41859, U=67360.79215, V=60161.90379, W=62559.23572, X=62559.23572, Y=59257.35131, Z=62559.23572, AA=62559.23572, AB=62559.23572, AC=61890.65806, AD=62559.23572, AE=62400.79287, AF=62559.23572, AG=62559.23572, AH=62559.23572
[85] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AH  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0  fmt #,##0
[86] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AH  =I84-I85   <- as written in I86  fmt #,##0
        values: I=62099.23721, J=63632.67806, K=78836.46815, L=82827.84351, M=82827.84351, N=63804.05657, O=63804.05657, P=56131.51152, Q=56038.5529, R=94164.58344, S=58800.19109, T=65259.41859, U=67360.79215, V=60161.90379, W=62559.23572, X=62559.23572, Y=59257.35131, Z=62559.23572, AA=62559.23572, AB=62559.23572, AC=61890.65806, AD=62559.23572, AE=62400.79287, AF=62559.23572, AG=62559.23572, AH=62559.23572
[87] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AH  =-I86   <- as written in I87  fmt #,##0
        values: I=-62099.23721, J=-63632.67806, K=-78836.46815, L=-82827.84351, M=-82827.84351, N=-63804.05657, O=-63804.05657, P=-56131.51152, Q=-56038.5529, R=-94164.58344, S=-58800.19109, T=-65259.41859, U=-67360.79215, V=-60161.90379, W=-62559.23572, X=-62559.23572, Y=-59257.35131, Z=-62559.23572, AA=-62559.23572, AB=-62559.23572, AC=-61890.65806, AD=-62559.23572, AE=-62400.79287, AF=-62559.23572, AG=-62559.23572, AH=-62559.23572
[88] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AH  =F32   <- as written in F88
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0
[89] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AH  =I87*I88   <- as written in I89  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0
[91] C="Scenario 4: The grantee program would go unfunded"
[92] D="Hypothetical impact of shifting government spending"
[93] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AH  =I21   <- as written in I93  fmt "$"#,##0
        values: I=12279857.07, J=12583088.4, K=15589572.5, L=16378849.81, M=16378849.81, N=12616977.77, O=12616977.77, P=11099764.98, Q=11081382.82, R=18620641.38, S=11627484.89, T=12904769.35, U=13320306.93, V=11896757.72, W=12370819.8, X=12370819.8, Y=11717886.36, Z=12370819.8, AA=12370819.8, AB=12370819.8, AC=12238611.44, AD=12370819.8, AE=12339488.41, AF=12370819.8, AG=12370819.8, AH=12370819.8
[94] E="Value generated by shifting spending to programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AH  =I93*$H56   <- as written in I94  fmt #,##0
        values: I=62099.23721, J=63632.67806, K=78836.46815, L=82827.84351, M=82827.84351, N=63804.05657, O=63804.05657, P=56131.51152, Q=56038.5529, R=94164.58344, S=58800.19109, T=65259.41859, U=67360.79215, V=60161.90379, W=62559.23572, X=62559.23572, Y=59257.35131, Z=62559.23572, AA=62559.23572, AB=62559.23572, AC=61890.65806, AD=62559.23572, AE=62400.79287, AF=62559.23572, AG=62559.23572, AH=62559.23572
[95] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:AH  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0  fmt #,##0
[96] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AH  =I94-I95   <- as written in I96  fmt #,##0
        values: I=62099.23721, J=63632.67806, K=78836.46815, L=82827.84351, M=82827.84351, N=63804.05657, O=63804.05657, P=56131.51152, Q=56038.5529, R=94164.58344, S=58800.19109, T=65259.41859, U=67360.79215, V=60161.90379, W=62559.23572, X=62559.23572, Y=59257.35131, Z=62559.23572, AA=62559.23572, AB=62559.23572, AC=61890.65806, AD=62559.23572, AE=62400.79287, AF=62559.23572, AG=62559.23572, AH=62559.23572
[97] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AH  =-I96   <- as written in I97  fmt #,##0
        values: I=-62099.23721, J=-63632.67806, K=-78836.46815, L=-82827.84351, M=-82827.84351, N=-63804.05657, O=-63804.05657, P=-56131.51152, Q=-56038.5529, R=-94164.58344, S=-58800.19109, T=-65259.41859, U=-67360.79215, V=-60161.90379, W=-62559.23572, X=-62559.23572, Y=-59257.35131, Z=-62559.23572, AA=-62559.23572, AB=-62559.23572, AC=-61890.65806, AD=-62559.23572, AE=-62400.79287, AF=-62559.23572, AG=-62559.23572, AH=-62559.23572
[98] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:AH  =F33   <- as written in F98
        values: F=%, H=-, I=0.75, J=1, K=0.85, L=0.95, M=0.85, N=0.85, O=1, P=0.65, Q=0.8, R=0.85, S=0.4, T=0.6, U=0.75, V=0.87, W=0.87, X=0.87, Y=0.87, Z=0.87, AA=0.87, AB=0.87, AC=0.87, AD=0.87, AE=0.87, AF=0.87, AG=0.87, AH=0.87
[99] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AH  =I97*I98   <- as written in I99  fmt #,##0
        values: I=-46574.42791, J=-63632.67806, K=-67010.99793, L=-78686.45133, M=-70403.66698, N=-54233.44809, O=-63804.05657, P=-36485.48249, Q=-44830.84232, R=-80039.89592, S=-23520.07644, T=-39155.65115, U=-50520.59411, V=-52340.85629, W=-54426.53508, X=-54426.53508, Y=-51553.89564, Z=-54426.53508, AA=-54426.53508, AB=-54426.53508, AC=-53844.87251, AD=-54426.53508, AE=-54288.6898, AF=-54426.53508, AG=-54426.53508, AH=-54426.53508
[101] A="Final leverage and funging adjustment"
[103] C="Change in value generated as a result of leverage and funging"
[104] E="Total value generated by grantee spending before adjusting for leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AH  =I19*I47   <- as written in I104  fmt #,##0
        values: I=12975602.06, J=13849230.9, K=16055542.76, L=16336223.88, M=13867926.37, N=6084539.244, O=18297440.74, P=34610671.54, Q=16661525.76, R=14282960.51, S=14789244.84, T=29867323, U=9320908.423, V=17793914.65, W=7792559.565, X=15051481.97, Y=20261800.9, Z=10107945.01, AA=15655904.77, AB=9732711.831, AC=15429557.08, AD=10178684.94, AE=19150972.53, AF=5791989.1, AG=11682137.08, AH=13924515.73
[105] E="Change in value generated as a result of crowding funding into the program (leverage)" | F="UoV" | G="calc" | H="-"
    I:AH  =SUM(I89,I99)   <- as written in I105  fmt #,##0
        values: I=-46574.42791, J=-63632.67806, K=-67010.99793, L=-78686.45133, M=-70403.66698, N=-54233.44809, O=-63804.05657, P=-36485.48249, Q=-44830.84232, R=-80039.89592, S=-23520.07644, T=-39155.65115, U=-50520.59411, V=-52340.85629, W=-54426.53508, X=-54426.53508, Y=-51553.89564, Z=-54426.53508, AA=-54426.53508, AB=-54426.53508, AC=-53844.87251, AD=-54426.53508, AE=-54288.6898, AF=-54426.53508, AG=-54426.53508, AH=-54426.53508
[106] E="Change in value generated as a result of crowding funding out of the program (funging)" | F="UoV" | G="calc" | H="-"
    I:AH  =SUM(I69,I79)   <- as written in I106  fmt #,##0
        values: I=-2179023.515, J=0, K=-1769405.214, L=-603835.7941, M=-1441262.756, N=-273754.6867, O=0, P=-10622907.24, Q=-2480403.553, R=-1503517.876, S=-6317842.104, T=-10243126, U=-1265350.106, V=-2045850.464, W=-745674.3034, X=-1689334.217, Y=-2366675.678, Z=-1046674.411, AA=-1767909.18, AB=-997894.098, AC=-1738483.98, AD=-1055870.603, AE=-2222267.99, AF=-485600.143, AG=-1251319.38, AH=-1542828.604
[107] E="Total expected change in value generated as a result of leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AH  =SUM(I69,I79,I89,I99)   <- as written in I107  fmt #,##0
        values: I=-2225597.943, J=-63632.67806, K=-1836416.211, L=-682522.2454, M=-1511666.423, N=-327988.1347, O=-63804.05657, P=-10659392.72, Q=-2525234.395, R=-1583557.772, S=-6341362.181, T=-10282281.65, U=-1315870.7, V=-2098191.321, W=-800100.8385, X=-1743760.752, Y=-2418229.573, Z=-1101100.946, AA=-1822335.715, AB=-1052320.633, AC=-1792328.853, AD=-1110297.138, AE=-2276556.679, AF=-540026.6781, AG=-1305745.915, AH=-1597255.139
[108] E="Total value generated by grantee spending after adjusting for leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AH  =SUM(I104,I107)   <- as written in I108  fmt #,##0
        values: I=10750004.12, J=13785598.22, K=14219126.55, L=15653701.64, M=12356259.95, N=5756551.11, O=18233636.68, P=23951278.82, Q=14136291.37, R=12699402.73, S=8447882.66, T=19585041.35, U=8005037.723, V=15695723.33, W=6992458.726, X=13307721.22, Y=17843571.33, Z=9006844.062, AA=13833569.06, AB=8680391.198, AC=13637228.23, AD=9068387.807, AE=16874415.86, AF=5251962.422, AG=10376391.16, AH=12327260.59
[110] C="Final leverage and funging adjustment"
[111] E="Adjustment for the possibility of crowding funding into the program (leverage)" | F="%" | G="calc" | H="-"
    I:AH  =I105/I104   <- as written in I111  fmt 0%
        values: I=-0.003589384731, J=-0.004594672335, K=-0.0041736987, L=-0.004816685417, M=-0.005076726331, N=-0.008913320452, O=-0.003487048133, P=-0.001054168581, Q=-0.002690680491, R=-0.005603872943, S=-0.001590350061, T=-0.001310986296, U=-0.005420136302, V=-0.002941503167, W=-0.006984423362, X=-0.003616024998, Y=-0.00254438862, Z=-0.005384530192, AA=-0.003476422211, AB=-0.005592124376, AC=-0.003489722501, AD=-0.005347108725, AE=-0.002834774563, AF=-0.009396864209, AG=-0.004658953641, AH=-0.003908684234
[112] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="calc" | H="-"
    I:AH  =I106/I104   <- as written in I112  fmt 0%
        values: I=-0.167932363, J=0, K=-0.1102052569, L=-0.03696299699, M=-0.1039277767, N=-0.04499185159, O=0, P=-0.3069257765, Q=-0.1488701328, R=-0.105266543, S=-0.4271916634, T=-0.3429542715, U=-0.1357539468, V=-0.1149747262, W=-0.09569054907, X=-0.1122370687, Y=-0.1168048037, Z=-0.1035496741, AA=-0.1129228369, AB=-0.1025299131, AC=-0.1126723192, AD=-0.1037334988, AE=-0.1160394327, AF=-0.08383996148, AG=-0.10711391, AH=-0.1107994443
[113] E="Adjustment for leverage and funging" | F="%" | G="calc" | H="-"
    I:AH  =I107/I104   <- as written in I113  fmt 0%
        values: I=-0.1715217477, J=-0.004594672335, K=-0.1143789556, L=-0.0417796824, M=-0.1090045031, N=-0.05390517204, O=-0.003487048133, P=-0.3079799451, Q=-0.1515608133, R=-0.1108704159, S=-0.4287820135, T=-0.3442652578, U=-0.1411740831, V=-0.1179162293, W=-0.1026749724, X=-0.1158530937, Y=-0.1193491923, Z=-0.1089342043, AA=-0.1163992591, AB=-0.1081220375, AC=-0.1161620417, AD=-0.1090806076, AE=-0.1188742073, AF=-0.09323682568, AG=-0.1117728637, AH=-0.1147081285
[115] C="Leverage and funging adjustment for counterfactual impact estimates"
[116] E="Leverage and funging adjustment for counterfactual impact estimates" | F="%" | G="calc" | H="-"
    I:AH  =((MIN(I67,0)*I68)+(MIN(I77,0)*I78)+I105)/I104   <- as written in I116  fmt 0%
        values: I=-0.1715217477, J=-0.004594672335, K=-0.1143789556, L=-0.0417796824, M=-0.1090045031, N=-0.05390517204, O=-0.003487048133, P=-0.3079799451, Q=-0.1515608133, R=-0.1108704159, S=-0.4287820135, T=-0.3442652578, U=-0.1411740831, V=-0.1179162293, W=-0.1026749724, X=-0.1158530937, Y=-0.1193491923, Z=-0.1089342043, AA=-0.1163992591, AB=-0.1081220375, AC=-0.1161620417, AD=-0.1090806076, AE=-0.1188742073, AF=-0.09323682568, AG=-0.1117728637, AH=-0.1147081285
```
