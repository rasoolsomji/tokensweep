# Malaria mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation" | V="Malaria Consortium"
[2] I="Chad" | J="Côte d'Ivoire" | K:M="DRC" | N="Ghana" | O="Guinea" | P:Q="Nigeria" | R="South Sudan" | S="Togo" | T="Uganda" | U="Zambia" | V:AH="Nigeria"
[3] A="Supplemental calculations for counterfactual malaria mortality and incidence" | F="unit" | G="type" | H="All locations" | L="Ituri" | M="Kasai Oriental" | P="GF states" | Q="PMI states" | V="Abia" | W="Anambra" | X="Bayelsa" | Y="Borno" | Z="Edo" | AA="Ekiti" | AB="Enugu" | AC="FCT" | AD="Imo" | AE="Kogi" | AF="Lagos" | AG="Ondo" | AH="Rivers"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AH  ='Main CEA'!F239   <- as written in F4
        values: F=xbenchmark, H=-, I=11.69648357, J=14.99934524, K=15.47104338, L=17.03192501, M=13.4441615, N=6.263384155, O=19.83900932, P=26.06005878, Q=15.38091501, R=13.81751614, S=9.191672825, T=21.30939782, U=8.709837798, V=17.07764648, W=7.608106722, X=14.47939377, Y=19.41460083, Z=9.799847742, AA=15.05153964, AB=9.444652476, AC=14.83791207, AD=9.866810079, AE=18.36011648, AF=5.714369176, AG=11.28997602, AH=13.4126089
[5] A="Counterfactual malaria mortality among 1-59-month-olds"
[7] C="Population estimates"
[8] E="Population age 1-5 months"
    F:AH  =Inputs!F121   <- as written in F8
        values: F=#, G=input, H=-, I=348179.8928, J=460639, K=1289532.68, L=1289532.68, M=1289532.68, N=400679.2934, O=202721.3191, P=-, Q=-, R=153356.4554, S=100441.3988, T=650512.7709, U=250468.0602, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[9] E="Population age 6-11 months"
    F:AH  =Inputs!F122   <- as written in F9
        values: F=#, G=input, H=-, I=394608.2, J=528819, K=1493352.94, L=1493352.94, M=1493352.94, N=466965.2368, O=233068.6589, P=-, Q=-, R=173928.3589, S=117273.9087, T=754689.6702, U=292466.3823, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[10] E="Population under age 5"
    F:AH  =Inputs!F123   <- as written in F10
        values: F=#, G=input, H=-, I=3635515.155, J=4970275, K=14606227.34, L=14606227.34, M=14606227.34, N=4640134.604, O=2250476.014, P=-, Q=-, R=1562333.959, S=1172509.557, T=7317718.23, U=2925037.659, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[11] E="Population under age 1"
    F:AH  =Inputs!F124   <- as written in F11
        values: F=#, G=input, H=-, I=807490.1309, J=1074191, K=3018667.5, L=3018667.5, M=3018667.5, N=940668.212, O=473098.3641, P=-, Q=-, R=355855.6909, S=235998.2267, T=1524054.291, U=588502.3523, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[12] E="Population age 12-59 months" | F="#" | G="calc" | H="-" | P:Q="-" | V:AH="-"
    I:O,R:U  =I10-I11   <- as written in I12  fmt #,##0
        values: I=2828025.024, J=3896084, K=11587559.84, L=11587559.84, M=11587559.84, N=3699466.392, O=1777377.65, R=1206478.268, S=936511.3299, T=5793663.939, U=2336535.307
[13] E="Total population age 1-59-months" | F="#" | G="calc" | H="-" | P:Q="-" | V:AH="-"
    I:O,R:U  =SUM(I8:I9,I12)   <- as written in I13  fmt #,##0
        values: I=3570813.117, J=4885542, K=14370445.46, L=14370445.46, M=14370445.46, N=4567110.922, O=2213167.628, R=1533763.082, S=1154226.637, T=7198866.38, U=2879469.749
[15] C="Baseline malaria mortality for people under age 5"
[16] E="Annual malaria mortalities among 1-5-month-olds"
    F:AH  =Inputs!F127   <- as written in F16
        values: F=#, G=input, H=-, I=650.3517367, J=2574, K=10650.16, L=10650.16, M=10650.16, N=1047.472994, O=1349.261615, P=-, Q=-, R=1237.543817, S=265.0778583, T=6513.85671, U=450.1029591, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[17] E="Annual malaria mortalities among 6-11-month-olds"
    F:AH  =Inputs!F128   <- as written in F17
        values: F=#, G=input, H=-, I=978.1746059, J=3065, K=15293.35, L=15293.35, M=15293.35, N=1357.031388, O=1907.276627, P=-, Q=-, R=1414.655933, S=426.2000588, T=8128.453763, U=733.0507259, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[18] E="Annual malaria mortalities among people under age 5"
    F:AH  =Inputs!F129   <- as written in F18
        values: F=#, G=input, H=-, I=5530.913131, J=13760, K=60666.62, L=60666.62, M=60666.62, N=7314.956735, O=8827.404592, P=-, Q=-, R=5489.937084, S=2278.182123, T=33276.60431, U=3223.687175, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[19] E="Annual malaria mortalities among people under age 1"
    F:AH  =Inputs!F130   <- as written in F19
        values: F=#, G=input, H=-, I=1860.809084, J=6297, K=28251.44, L=28251.44, M=28251.44, N=2788.053574, O=3838.034164, P=-, Q=-, R=3056.621134, S=787.5353792, T=16709.06993, U=1399.70808, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[20] E="Annual malaria mortalities among 12-59-month-olds" | F="#" | G="calc" | H="-" | P:Q="-" | V:AH="-"
    I:O,R:U  =I18-I19   <- as written in I20  fmt #,##0
        values: I=3670.104047, J=7463, K=32415.18, L=32415.18, M=32415.18, N=4526.903161, O=4989.370428, R=2433.31595, S=1490.646744, T=16567.53438, U=1823.979095
[21] E="Annual malaria mortalities among 1-59-month-olds" | F="#" | G="calc" | H="-" | P:Q="-" | V:AH="-"
    I:O,R:U  =SUM(I16:I17,I20)   <- as written in I21  fmt #,##0
        values: I=5298.63039, J=13102, K=58358.69, L=58358.69, M=58358.69, N=6931.407543, O=8245.908669, R=5085.515701, S=2181.924661, T=31209.84485, U=3007.13278
[22] E="Annual malaria mortality rate among 1-59-month-olds (Nigerian states)"
    F:AH  =Inputs!F131   <- as written in F22
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=0.0036724, Q=0.0031619, R=-, S=-, T=-, U=-, V=0.0043, W=0.0028, X=0.0028, Y=0.0031, Z=0.0032, AA=0.0042, AB=0.0029, AC=0.0032, AD=0.0041, AE=0.0027, AF=0.0026, AG=0.0033, AH=0.005
[23] E="Annual malaria mortality rate among 1-59-month-olds (other countries)" | F="%" | G="calc" | P:Q="-" | V:AH="-"
    I:O,R:U  =I21/I13   <- as written in I23  fmt 0.00%
        values: I=0.001483872221, J=0.002681790475, K=0.004061021641, L=0.004061021641, M=0.004061021641, N=0.001517678826, O=0.003725840087, R=0.003315711377, S=0.001890378016, T=0.004335383268, U=0.001044335604
[24] E="Adjustment for differences between all-cause mortality estimates for people under age 5 in GBD and other sources"
    F:AH  =Inputs!F132   <- as written in F24  fmt 0%
        values: F=%, G=input, H=-, I=-0.02439, J=0.006685768863, K=0.231226, L=0.31415, M=0.31415, N=-0.0513, O=0.06828, P=0, Q=0.067341, R=0, S=0, T=0, U=0.1206, V=0.08295, W=0.10615, X=-0.19855, Y=0.25548, Z=-0.14894, AA=0.00843, AB=0.1465, AC=-0.06711, AD=0.25025, AE=0.38902, AF=-0.19452, AG=-0.02181, AH=-0.14897
[25] E="Adjustment for differences between the estimated share of deaths among people under age 5 that are caused by malaria in GBD and other sources"
    F:AH  =Inputs!F133   <- as written in F25  fmt 0%
        values: F=%, G=input, H=-, I=0.75998, J=-0.04314, K=-0.07614, L=-0.16079, M=-0.16079, N=-0.28396, O=-0.05621, P=0, Q=0.09, R=0, S=0, T=0, U=-0.10936, V=0.05474, W=0.05474, X=0.05474, Y=0.05474, Z=0.05474, AA=0.05474, AB=0.05474, AC=0.05474, AD=0.05474, AE=0.05474, AF=0.05474, AG=0.05474, AH=0.05474
[26] E="Adjustment for rurality in Ghana campaign" [note] | F="%" | G="input" | H="-%"
    N  =Inputs!N134   <- as written in N26  fmt 0%
        values: N=0.2
[27] E="Adjustment for malaria mortality in targeted subnational areas"
    F:AH  =Inputs!F135   <- as written in F27  fmt 0%
        values: F=%, G=input, H=-, I=0.0343, J=-0.092, K=-0.21, L=0.2637, M=-0.3384, N=0.07, O=0, P=0, Q=0, R=0, S=0, T=0, U=-0.0756, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0
[28] E="Annual malaria mortality rate among 1-59-month-olds" | F="%" | G="calc" | H="-"
    I:M,O:AH  =IF(I22="-",I23*(1+I24)*(1+I25)*(1+I27),I22*(1+I24)*(1+I25)*(1+I27))   <- as written in I28  (pattern 1 of 2 in this row)  fmt 0.00%
        values: I=0.00263528145, J=0.00234559497, K=0.003649272859, L=0.005659719124, M=0.002963100556, O=0.003756511133, P=0.0036724, Q=0.003678559804, R=0.003315711377, S=0.001890378016, T=0.004335383268, U=0.0009635024768, V=0.004911591937, W=0.003266761823, X=0.002366899844, Y=0.004105035423, Z=0.002872470478, AA=0.004467252124, AB=0.003506852289, AC=0.003148660476, AD=0.005406623609, AE=0.003955648378, AF=0.002208887136, AG=0.003404729198, AH=0.004488076911
    N  =IF(N22="-",N23*(1+N24)*(1+N25)*(1+N26)*(1+N27),N22*(1+N24)*(1+N25)*(1+N26)*(1+N27))   <- as written in N28  (pattern 2 of 2 in this row)  fmt 0.00%
        values: N=0.001323765576
[30] C="Adjusting for deaths averted by seasonal malaria chemoprevention (SMC)"
[31] E="Target population of 3-59 month-olds for seasonal malaria chemoprevention programs (SMC)"
    F:AH  =Inputs!F138   <- as written in F31
        values: F=#, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=1187354, P=6450000, Q=8960943, R=-, S=490000, T=-, U=-, V=-, W=-, X=-, Y=2051770, Z=-, AA=-, AB=-, AC=1107681, AD=-, AE=384155, AF=-, AG=-, AH=-
[32]
    E:AH  =Inputs!E139   <- as written in E32
        values: E=Total population age 1-59-months (Nigeri…, F=#, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=17313778, Q=10853571, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=857054.8368, Z=-, AA=-, AB=-, AC=1012923.763, AD=-, AE=381222.1366, AF=-, AG=-, AH=-
[33] E="Total population age 1-59 months (other countries)" | F="#" | G="calc" | H:N="-" | P:Q="-" | T:AH="-"
    O,R:S  =O13   <- as written in O33  fmt #,##0
        values: O=2213167.628, R=1533763.082, S=1154226.637
[34] E="Proportion of total population age 1-59 months living in areas where SMC is implemented (calculated)" | F="%" | G="calc"
    H  =IF(H31="-","-",H31/H33)   <- as written in H34  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: H=-
    I:AH  =IF(I31="-",IF(I32="-","-"),IF(I32="-",MIN(1,I31/I33),MIN(1,I31/I32)))   <- as written in I34  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-, J=-, K=-, L=-, M=-, N=-, O=0.5364952861, P=0.3725356765, Q=0.8256216318, R=-, S=0.424526678, T=-, U=-, V=-, W=-, X=-, Y=1, Z=-, AA=-, AB=-, AC=1, AD=-, AE=1, AF=-, AG=-, AH=-
[35] E="Proportion of total population age 1-59 months living in areas where SMC is implemented"
    F:AI  =Inputs!F140   <- as written in F35
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.3, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=
[36] E="Probability that available bed nets would be targeted across the country evenly in the absence of grantee support" | R="-"
    F:Q,S:AH  =Inputs!F141   <- as written in F36
        values: F=%, G=input, H=-, I=-, J=, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, S=0.7, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[37] E="Probability that available bed nets would be targeted at non-SMC areas in the absence of grantee support" | R="-"
    F:Q,S:AH  =Inputs!F142   <- as written in F37
        values: F=%, G=input, H=-, I=-, J=, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, S=0.3, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[38] E="Proportion of counterfactually distributed nets distributed in areas where SMC is implemented" | F="%" | G="calc" | H="-"
    I:J  entered values: I=1, J=0.2  fmt 0%
    K:AH  =IF(K36="-",IF(K34="-",IF(K35="-","-",K35),K34),(K34*K36)+K37)   <- as written in K38  fmt 0%
        values: K=-, L=-, M=-, N=-, O=0.5364952861, P=0.3725356765, Q=0.8256216318, R=0.3, S=0.5971686746, T=-, U=-, V=-, W=-, X=-, Y=1, Z=-, AA=-, AB=-, AC=1, AD=-, AE=1, AF=-, AG=-, AH=-
[39] E="Malaria-attributable deaths averted by SMC per year among 1-59-month-olds living in areas where SMC is implemented"
    F:AH  =Inputs!F143   <- as written in F39
        values: F=per 1k, G=input, H=-, I=1.5615, J=1.221251492, K=0, L=0, M=0, N=0, O=2.3, P=1.57538, Q=1.904, R=1.44814, S=1.15931, T=0, U=0, V=0, W=0, X=0, Y=2.3, Z=0, AA=0, AB=0, AC=1.3, AD=0, AE=2.1, AF=0, AG=0, AH=0
[40] E="Malaria-attributable mortality reduction as a result of seasonal malaria chemoprevention (SMC)" | F="ppt" | G="calc" | H="-"
    I:AH  =IF(I38="-",0,(I38*I39/1000))   <- as written in I40  fmt 0.00%
        values: I=0.0015615, J=0.0002442502984, K=0, L=0, M=0, N=0, O=0.001233939158, P=0.000586885254, Q=0.001571983587, R=0.000434442, S=0.0006923036161, T=0, U=0, V=0, W=0, X=0, Y=0.0023, Z=0, AA=0, AB=0, AC=0.0013, AD=0, AE=0.0021, AF=0, AG=0, AH=0
[41] E="Proportion of deaths averted by SMC that are already captured by GBD mortality estimates"
    F:AH  =Inputs!F144   <- as written in F41
        values: F=%, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[42] E="Malaria-attributable mortality reduction among children targeted with seasonal malaria chemoprevention (SMC) that is not already accounted for in our mortality estimates" | F="ppt" | G="calc" | H="-"
    I:AH  =I40*(1-$H41)   <- as written in I42  fmt 0.00%
        values: I=0.000390375, J=6.106257459e-05, K=0, L=0, M=0, N=0, O=0.0003084847895, P=0.0001467213135, Q=0.0003929958967, R=0.0001086105, S=0.000173075904, T=0, U=0, V=0, W=0, X=0, Y=0.000575, Z=0, AA=0, AB=0, AC=0.000325, AD=0, AE=0.000525, AF=0, AG=0, AH=0
[44] C="Baseline malaria mortality for people age 5 and older"
[45]
    E:AH  =Inputs!E147   <- as written in E45
        values: E=Malaria deaths among people under age 5 …, F=#, G=input, H=-, I=5530.913131, J=13760, K=60666.62, L=60666.62, M=60666.62, N=7314.956735, O=8827.404592, P=66102.3, Q=35706.2, R=5489.937084, S=2278.182123, T=33276.60431, U=3223.687175, V=3634.460948, W=2554.891137, X=276.2287377, Y=2476.100258, Z=1565.604419, AA=936.0201636, AB=1755.669988, AC=3373.566995, AD=6733.634097, AE=1060.868486, AF=1659.333075, AG=1652.918387, AH=2178.390498
[46]
    E:AH  =Inputs!E148   <- as written in E46
        values: E=Total malaria deaths per year across all…, F=#, G=input, H=-, I=8798.15584, J=27317, K=74976.99, L=74976.99, M=74976.99, N=15733.63782, O=12582.80609, P=107424.47, Q=63075.53, R=7457.541571, S=5776.359003, T=45361.02134, U=6521.253983, V=6380.469856, W=5566.54024, X=492.6056365, Y=3875.191713, Z=3235.416458, AA=1773.231258, AB=3797.686291, AC=6718.356525, AD=14328.91246, AE=2452.487762, AF=3996.650206, AG=3163.215201, AH=4350.277117
[47] E="Malaria deaths among people age 5 and older according to GBD 2021" | F="#" | G="calc" | H="-"
    I:AH  =I46-I45   <- as written in I47  fmt #,##0
        values: I=3267.242709, J=13557, K=14310.37, L=14310.37, M=14310.37, N=8418.681084, O=3755.401501, P=41322.17, Q=27369.33, R=1967.604487, S=3498.17688, T=12084.41703, U=3297.566808, V=2746.008908, W=3011.649103, X=216.3768988, Y=1399.091455, Z=1669.812039, AA=837.2110944, AB=2042.016303, AC=3344.78953, AD=7595.278363, AE=1391.619276, AF=2337.317131, AG=1510.296814, AH=2171.886619
[48] E="Malaria deaths among people age 5 and older per malaria death among people under age 5 according to GBD 2021" | F="#" | G="calc" | H="-"
    I:AH  =I47/I45   <- as written in I48  fmt #,##0.00
        values: I=0.5907239242, J=0.985247093, K=0.2358854012, L=0.2358854012, M=0.2358854012, N=1.150885971, O=0.4254253289, P=0.6251245418, Q=0.7665147789, R=0.3584020103, S=1.535512391, T=0.3631505463, U=1.022917743, V=0.755547782, W=1.178777858, X=0.7833250827, Y=0.5650382897, Z=1.066560632, AA=0.8944370292, AB=1.163098029, AC=0.9914697218, AD=1.127961254, AE=1.311773603, AF=1.408588285, AG=0.9137152965, AH=0.997014365
[49] E="Global malaria deaths among people age 5 and older per malaria death among people under age 5 according to GBD 2023"
    F:AH  =Inputs!F149   <- as written in F49  fmt #,##0.00
        values: F=#, G=input, H=0.63958, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[50] E="Global malaria deaths among people age 5 and older per malaria death among people under age 5 according to WHO"
    F:AH  =Inputs!F150   <- as written in F50  fmt #,##0.00
        values: F=#, G=input, H=0.3157894737, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[51] E="Weight placed on GBD 2023's location-specific estimates of malaria mortality for people age 5 and older"
    F:AH  =Inputs!F151   <- as written in F51  fmt 0%
        values: F=%, G=input, H=0.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=1, Q=, R=-, S=-, T=-, U=-, V=0.5, W=0.5, X=0.5, Y=0.5, Z=0.5, AA=0.5, AB=0.5, AC=0.5, AD=0.5, AE=0.5, AF=0.5, AG=0.5, AH=0.5
[52] E="Weight placed on GBD 2023's global estimates of malaria mortality for people age 5 and older"
    F:AH  =Inputs!F152   <- as written in F52  fmt 0%
        values: F=%, G=input, H=0.25, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=0, Q=, R=-, S=-, T=-, U=-, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25
[53] E="Weight placed on WHO's estimates of malaria mortality for people age 5 and older"
    F:AH  =Inputs!F153   <- as written in F53  fmt 0%
        values: F=%, G=input, H=0.25, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=0, Q=, R=-, S=-, T=-, U=-, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25
[54] E="Malaria deaths among people age 5 and older per malaria death among people under age 5" | F="#" | G="calc" | H="-"
    I:U  =I48*$H$51+$H$49*$H$52+$H$50*$H$53   <- as written in I54  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: I=0.5342043305, J=0.7314659149, K=0.356785069, L=0.356785069, M=0.356785069, N=0.8142853539, O=0.4515550329, P=0.5514046393, Q=0.6220997579, R=0.4180433736, S=1.006598564, T=0.4204176416, U=0.7503012398
    V:AH  =IF(V51="-",V48,SUMPRODUCT({V48,$H49,$H50},{V51,V52,V53}))   <- as written in V54  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: V=0.6166162594, W=0.8282312976, X=0.6305049098, Y=0.5213615133, Z=0.7721226846, AA=0.686060883, AB=0.820391383, AC=0.7345772293, AD=0.8028229956, AE=0.8947291698, AF=0.9431365111, AG=0.6957000167, AH=0.7373495509
```
