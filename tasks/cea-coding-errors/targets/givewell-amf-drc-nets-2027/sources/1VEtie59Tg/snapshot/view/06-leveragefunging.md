# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation"
[2] I="Chad" | J="DRC" | K="Guinea" | L:M="Nigeria" | N="South Sudan" | O="Togo" | P="Uganda"
[3] A="Supplemental calculations for the leverage/funging adjustment" | F="unit" | G="type" | H="Overall" | L="GF states" | M="PMI states"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:P  ='Main CEA'!F203   <- as written in F4
        values: F=xbenchmark, H=-, I=4.820299402, J=14.62902526, K=22.79223041, L=16.77873555, M=13.25042655, N=7.163000428, O=8.806165397, P=15.60303965
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:P  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee"
    F:P  =Inputs!F11   <- as written in F11
        values: F=%, G=input, H=-, I=0.9562847, J=0.9449092, K=0.9562847, L=0.9613383, M=0.9613383, N=0.936798, O=0.9595745, P=0.9553321
[12] E="Percentage of total costs covered by other philanthropic actors"
    F:P  =Inputs!F12   <- as written in F12
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[13] E="Percentage of total costs covered by domestic governments"
    F:P  =Inputs!F13   <- as written in F13
        values: F=%, G=input, H=-, I=0.0437153, J=0.0550908, K=0.0437153, L=0.0386617, M=0.0386617, N=0.0632021, O=0.0404255, P=0.0446679
[15] C="Total costs"
[16] E="Total spending by all contributors" | G="main"
    F,H:P  ='Main CEA'!F16   <- as written in F16
        values: F=$, H=-, I=1045713.688, J=1058302.745, K=1045713.688, L=1040216.54, M=1040216.54, N=1067465.985, O=1042128.568, P=1046756.411
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | G="main"
    F,H:P  ='Main CEA'!F19   <- as written in F19
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000
[20] E="Total spending contributed by other philanthropic actors" | G="main"
    F,H:P  ='Main CEA'!F20   <- as written in F20
        values: F=$, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[21] E="Total spending contributed by domestic governments" | G="main"
    F,H:P  ='Main CEA'!F21   <- as written in F21
        values: F=$, H=-, I=45713.68757, J=58302.74486, K=45713.68757, L=40216.5398, M=40216.5398, N=67466.09194, O=42128.56844, P=46756.41068
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" | G="main"
    F,H:P  ='Main CEA'!F24   <- as written in F24
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000
[25] E="Total spending causally downstream of donations to grantee" | G="main"
    F,H:P  ='Main CEA'!F25   <- as written in F25
        values: F=$, H=-, I=45713.68757, J=58302.74486, K=45713.68757, L=40216.5398, M=40216.5398, N=67466.09194, O=42128.56844, P=46756.41068
[27] A="Counterfactual funding scenarios"
[29] C="Probability of scenarios in the absence of philanthropic funding"
[30] E="Scenario 1: Domestic governments would replace philanthropic costs"
    F:P  =Inputs!F195   <- as written in F30
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[31] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
    F:P  =Inputs!F196   <- as written in F31
        values: F=%, G=input, H=-, I=0.4, J=0.2, K=0.35, L=0.35, M=0.2, N=0.15, O=0.6, P=0.4
[32] E="Scenario 3: Other upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    F:P  =Inputs!F197   <- as written in F32
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[33] E="Scenario 4: Distributions would go unfunded" | F="%" | G="calc" | H="-"
    I:P  =1-SUM(I30:I32)   <- as written in I33  fmt 0%
        values: I=0.6, J=0.8, K=0.65, L=0.65, M=0.8, N=0.85, O=0.4, P=0.6
[35] C="Proportion of the program that would still occur in each scenario"
[36] E="Scenario 1: Domestic governments would replace philanthropic costs"
    F:P  =Inputs!F200   <- as written in F36
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[37] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs"
    F:P  =Inputs!F201   <- as written in F37
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[38] E="Scenario 3: Other upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" | F="%" | G="calc" | H="-"
    I:P  =I20/I24   <- as written in I38  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[39] E="Scenario 4: Distributions would go unfunded"
    F:P  =Inputs!F202   <- as written in F39
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[41] A="Value of spending"
[43] C="Cost-effectiveness of the program (before leverage and funging)"
[44] E="Units of value generated per dollar spent (before final adjustments)" | G="main"
    F,H:P  ='Main CEA'!F143   <- as written in F44
        values: F=UoV, H=-, I=0.01137397069, J=0.04037772188, K=0.08210013811, L=0.05483156623, M=0.03627171058, N=0.01939797332, O=0.03805208417, P=0.05782016751
[45] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:P  ='Main CEA'!F172   <- as written in F45
        values: F=%, H=-0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[46] E="Total supplemental intervention-level adjustment" | G="main"
    F,H:P  ='Main CEA'!F189   <- as written in F46
        values: F=%, H=-, I=0.529, J=0.479, K=0.379, L=0.479, M=0.479, N=0.379, O=0.379, P=0.379
[47] E="Units of value generated per dollar donated to grantee (after supplemental adjustments)" | F="UoV" | G="calc" | H="-"
    I:P  =I44*(1+$H45)*(1+I46)   <- as written in I47  fmt #,##0.000
        values: I=0.01669516913, J=0.05732990464, K=0.1086874468, L=0.077852051, M=0.05150002555, N=0.025679813, O=0.0503748711, P=0.07654465056
[49] C="Lives saved by the program (before leverage and funging)"
[50] E="Total lives saved (before final adjustments)" | G="main"
    F,H:P  ='Main CEA'!F154   <- as written in F50
        values: F=#, H=-, I=69.00106118, J=250.6642689, K=588.1916968, L=392.1708146, M=243.7834478, N=122.935095, O=260.7354418, P=363.81499
[51] E="Total supplemental grantee-level adjustment" | G="main"
    F,H:P  ='Main CEA'!F172   <- as written in F51
        values: F=%, H=-0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[52] E="Total supplemental intervention-level adjustment affecting lives saved" | G="main"
    F,H:P  ='Main CEA'!F214   <- as written in F52
        values: F=%, H=-, I=0.014, J=-0.036, K=-0.136, L=-0.036, M=-0.036, N=-0.136, O=-0.136, P=-0.136
[53] E="Total lives saved (after supplemental adjustments)" | F="#" | G="calc" | H="-"
    I:P  =I50*(1+$H51)*(1+I52)   <- as written in I53  fmt 0
        values: I=67.168393, J=231.9747411, K=487.869721, L=362.9305587, M=225.6069539, N=101.9672852, O=216.2644048, P=301.7627053
[55] C="Counterfactual value of spending from non-philanthropic actors"
[56] E="Counterfactual value per dollar spent by domestic governments"
    F:P  =Inputs!F205   <- as written in F56
        values: F=UoV, G=input, H=0.005057, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[57] E="Counterfactual value per dollar spent by the Global Fund or PMI"
    F:P  =Inputs!F206   <- as written in F57
        values: F=UoV, G=input, H=0.015433, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[59] A="Value generated across different counterfactual scenarios" [note]
[61] C="Scenario 1: Domestic governments would replace philanthropic spending"
[62] D="Hypothetical impact of shifting government spending"
[63] E="Amount of spending domestic governments would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:P  =I19   <- as written in I63  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000
[64] E="Value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:P  =I63*I47   <- as written in I64  fmt #,##0
        values: I=16695.16913, J=57329.90464, K=108687.4468, L=77852.051, M=51500.02555, N=25679.813, O=50374.8711, P=76544.65056
[65] E="Value lost by shifting spending away from programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:P  =I63*$H56   <- as written in I65  fmt #,##0
        values: I=5057, J=5057, K=5057, L=5057, M=5057, N=5057, O=5057, P=5057
[66] E="Net value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:P  =I64-I65   <- as written in I66  fmt #,##0
        values: I=11638.16913, J=52272.90464, K=103630.4468, L=72795.051, M=46443.02555, N=20622.813, O=45317.8711, P=71487.65056
[67] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:P  =-I66   <- as written in I67  fmt #,##0
        values: I=-11638.16913, J=-52272.90464, K=-103630.4468, L=-72795.051, M=-46443.02555, N=-20622.813, O=-45317.8711, P=-71487.65056
[68] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:P  =F30   <- as written in F68
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[69] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:P  =I67*I68   <- as written in I69  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[71] C="Scenario 2: The Global Fund and/or PMI would replace philanthropic spending"
[72] D="Hypothetical impact of shifting Global Fund and/or PMI spending"
[73] E="Amount of spending the Global Fund and/or PMI would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:P  =I19   <- as written in I73  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000
[74] E="Value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:P  =I73*I47   <- as written in I74  fmt #,##0
        values: I=16695.16913, J=57329.90464, K=108687.4468, L=77852.051, M=51500.02555, N=25679.813, O=50374.8711, P=76544.65056
[75] E="Value lost by shifting spending away from programs the Global Fund and/or PMI would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:P  =I73*$H57   <- as written in I75  fmt #,##0
        values: I=15433, J=15433, K=15433, L=15433, M=15433, N=15433, O=15433, P=15433
[76] E="Net value generated by shifting Global Fund and/or PMI spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:P  =I74-I75   <- as written in I76  fmt #,##0
        values: I=1262.169131, J=41896.90464, K=93254.44684, L=62419.051, M=36067.02555, N=10246.813, O=34941.8711, P=61111.65056
[77] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:P  =-I76   <- as written in I77  fmt #,##0
        values: I=-1262.169131, J=-41896.90464, K=-93254.44684, L=-62419.051, M=-36067.02555, N=-10246.813, O=-34941.8711, P=-61111.65056
[78] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:P  =F31   <- as written in F78
        values: F=%, H=-, I=0.4, J=0.2, K=0.35, L=0.35, M=0.2, N=0.15, O=0.6, P=0.4
[79] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:P  =I77*I78   <- as written in I79  fmt #,##0
        values: I=-504.8676526, J=-8379.380928, K=-32639.05639, L=-21846.66785, M=-7213.405111, N=-1537.021949, O=-20965.12266, P=-24444.66022
[81] C="Scenario 3: Other upstream costs would stay the same and the program would be smaller"
[82] D="Hypothetical impact of shifting government spending"
[83] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:P  =I21*(1-I38)   <- as written in I83  fmt "$"#,##0
        values: I=45713.68757, J=58302.74486, K=45713.68757, L=40216.5398, M=40216.5398, N=67466.09194, O=42128.56844, P=46756.41068
[84] E="Value generated by shifting spending toward programs domestic governments would otherwise have supported" | F="UoV" | G="calc" | H="-"
    I:P  =I83*$H56   <- as written in I84  fmt #,##0
        values: I=231.174118, J=294.8369807, K=231.174118, L=203.3750418, M=203.3750418, N=341.176027, O=213.0441706, P=236.4471688
[85] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:P  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt #,##0
[86] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:P  =I84-I85   <- as written in I86  fmt #,##0
        values: I=231.174118, J=294.8369807, K=231.174118, L=203.3750418, M=203.3750418, N=341.176027, O=213.0441706, P=236.4471688
[87] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:P  =-I86   <- as written in I87  fmt #,##0
        values: I=-231.174118, J=-294.8369807, K=-231.174118, L=-203.3750418, M=-203.3750418, N=-341.176027, O=-213.0441706, P=-236.4471688
[88] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:P  =F32   <- as written in F88
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[89] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:P  =I87*I88   <- as written in I89  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[91] C="Scenario 4: The grantee program would go unfunded"
[92] D="Hypothetical impact of shifting government spending"
[93] E="Amount of spending domestic governments would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:P  =I21   <- as written in I93  fmt "$"#,##0
        values: I=45713.68757, J=58302.74486, K=45713.68757, L=40216.5398, M=40216.5398, N=67466.09194, O=42128.56844, P=46756.41068
[94] E="Value generated by shifting spending to programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:P  =I93*$H56   <- as written in I94  fmt #,##0
        values: I=231.174118, J=294.8369807, K=231.174118, L=203.3750418, M=203.3750418, N=341.176027, O=213.0441706, P=236.4471688
[95] E="Value lost by shifting government spending away from the grantee program" [note] | F="UoV" | G="calc" | H="-"
    I:P  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt #,##0
[96] E="Net value generated by shifting government spending away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:P  =I94-I95   <- as written in I96  fmt #,##0
        values: I=231.174118, J=294.8369807, K=231.174118, L=203.3750418, M=203.3750418, N=341.176027, O=213.0441706, P=236.4471688
[97] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:P  =-I96   <- as written in I97  fmt #,##0
        values: I=-231.174118, J=-294.8369807, K=-231.174118, L=-203.3750418, M=-203.3750418, N=-341.176027, O=-213.0441706, P=-236.4471688
[98] E="Probability of this scenario representing the true counterfactual" | G="feed"
    F,H:P  =F33   <- as written in F98
        values: F=%, H=-, I=0.6, J=0.8, K=0.65, L=0.65, M=0.8, N=0.85, O=0.4, P=0.6
[99] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:P  =I97*I98   <- as written in I99  fmt #,##0
        values: I=-138.7044708, J=-235.8695846, K=-150.2631767, L=-132.1937771, M=-162.7000334, N=-289.9996229, O=-85.21766825, P=-141.8683013
[101] A="Final leverage and funging adjustment"
[103] C="Change in value generated as a result of leverage and funging"
[104] E="Total value generated by grantee spending before adjusting for leverage and funging" | F="UoV" | G="calc" | H="-"
    I:P  =I19*I47   <- as written in I104  fmt #,##0
        values: I=16695.16913, J=57329.90464, K=108687.4468, L=77852.051, M=51500.02555, N=25679.813, O=50374.8711, P=76544.65056
[105] E="Change in value generated as a result of crowding funding into the program (leverage)" | F="UoV" | G="calc" | H="-"
    I:P  =SUM(I89,I99)   <- as written in I105  fmt #,##0
        values: I=-138.7044708, J=-235.8695846, K=-150.2631767, L=-132.1937771, M=-162.7000334, N=-289.9996229, O=-85.21766825, P=-141.8683013
[106] E="Change in value generated as a result of crowding funding out of the program (funging)" | F="UoV" | G="calc" | H="-"
    I:P  =SUM(I69,I79)   <- as written in I106  fmt #,##0
        values: I=-504.8676526, J=-8379.380928, K=-32639.05639, L=-21846.66785, M=-7213.405111, N=-1537.021949, O=-20965.12266, P=-24444.66022
[107] E="Total expected change in value generated as a result of leverage and funging" | F="UoV" | G="calc" | H="-"
    I:P  =SUM(I69,I79,I89,I99)   <- as written in I107  fmt #,##0
        values: I=-643.5721234, J=-8615.250513, K=-32789.31957, L=-21978.86163, M=-7376.105144, N=-1827.021572, O=-21050.34033, P=-24586.52852
[108] E="Total value generated by grantee spending after adjusting for leverage and funging" | F="UOV" | G="calc" | H="-"
    I:P  =SUM(I104,I107)   <- as written in I108  fmt #,##0
        values: I=16051.59701, J=48714.65413, K=75898.12727, L=55873.18937, M=44123.92041, N=23852.79142, O=29324.53077, P=51958.12203
[110] C="Final leverage and funging adjustment"
[111] E="Adjustment for the possibility of crowding funding into the program (leverage)" | F="%" | G="calc" | H="-"
    I:P  =I105/I104   <- as written in I111  fmt 0%
        values: I=-0.008308060237, J=-0.004114250426, K=-0.001382525591, L=-0.001698012775, M=-0.003159222382, N=-0.01129290244, O=-0.001691670199, P=-0.001853405826
[112] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="calc" | H="-"
    I:P  =I106/I104   <- as written in I112  fmt 0%
        values: I=-0.0302403437, J=-0.1461607338, K=-0.3003019883, L=-0.280617756, M=-0.1400660492, N=-0.05985331551, O=-0.4161821599, P=-0.319351647
[113] E="Adjustment for leverage and funging" | F="%" | G="calc" | H="-"
    I:P  =I107/I104   <- as written in I113  fmt 0%
        values: I=-0.03854840393, J=-0.1502749842, K=-0.3016845139, L=-0.2823157688, M=-0.1432252715, N=-0.07114621795, O=-0.4178738301, P=-0.3212050528
[115] A="Leverage and funging adjustment for counterfactual impact estimates"
[117] C="Leverage and funging adjustment for counterfactual output estimates"
[118] E="Leverage and funging adjustment for counterfactual output estimates" | F="%" | G="calc" | H="-"
    I:P  =((MIN(I67,0)*I68)+(MIN(I77,0)*I78)+I105)/I104   <- as written in I118  fmt 0%
        values: I=-0.03854840393, J=-0.1502749842, K=-0.3016845139, L=-0.2823157688, M=-0.1432252715, N=-0.07114621795, O=-0.4178738301, P=-0.3212050528
[120] C="Leverage and funging adjustment for counterfactual outcome estimates (lives saved)"
[121] E="Value assigned to averting a malaria-attributable death of a person under age 5"
    F:P  =Inputs!F154   <- as written in F121
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[122] E="Mortalities averted among people under age 5 by the counterfactual usage of leveraged funds, assuming they would have been spent on exclusively life-saving programs" | F="#" | G="calc" | H="-"
    I:P  =-(I105/$H121)   <- as written in I122  fmt #,##0
        values: I=1.193129848, J=2.028939946, K=1.292557335, L=1.137125143, M=1.399538638, N=2.494564191, O=0.7330386898, P=1.22034498
[123] E="Total lives saved (after supplemental adjustments)" | G="feed"
    F,H:P  =F53   <- as written in F123
        values: F=#, H=-, I=67.168393, J=231.9747411, K=487.869721, L=362.9305587, M=225.6069539, N=101.9672852, O=216.2644048, P=301.7627053
[124] E="Leverage adjustment for counterfactual outcome estimates" | F="%" | G="calc" | H="-"
    I:P  =((I123-I122)/I123)-1   <- as written in I124  fmt 0%
        values: I=-0.01776326326, J=-0.008746383064, K=-0.002649390359, L=-0.003133175523, M=-0.006203437498, N=-0.02446435821, O=-0.003389548504, P=-0.004044055011
[125] E="Funging adjustment for counterfactual outcome estimates" | G="feed"
    F,H  =F118   <- as written in F125  (pattern 1 of 2 in this row)
        values: F=%, H=-
    I:P  =((MIN(I67,0)*I68)+(MIN(I77,0)*I78))/I104   <- as written in I125  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.0302403437, J=-0.1461607338, K=-0.3003019883, L=-0.280617756, M=-0.1400660492, N=-0.05985331551, O=-0.4161821599, P=-0.319351647
[126] E="Leverage and funging adjustment for counterfactual outcome estimates" | F="%" | G="calc" | H="-"
    I:P  =SUM(I124:I125)   <- as written in I126  fmt 0%
        values: I=-0.04800360696, J=-0.1549071168, K=-0.3029513787, L=-0.2837509315, M=-0.1462694867, N=-0.08431767372, O=-0.4195717084, P=-0.323395702
```
