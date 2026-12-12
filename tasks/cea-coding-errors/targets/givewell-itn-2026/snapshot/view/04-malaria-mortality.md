# Malaria mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] I="Chad" | J="Côte d'Ivoire" | K:M="DRC" | N:O="Nigeria" | P="Zambia" | Q:AC="Nigeria"
[3] A="Supplemental calculations for counterfactual malaria mortality and incidence" | F="unit" | G="type" | H="All locations" | L="Ituri" | M="Kasai Oriental" | N="GF states" | O="PMI states" | Q="Abia" | R="Anambra" | S="Bayelsa" | T="Borno" | U="Edo" | V="Ekiti" | W="Enugu" | X="FCT" | Y="Imo" | Z="Kogi" | AA="Lagos" | AB="Ondo" | AC="Rivers"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AC  ='Main CEA'!F239   <- as written in F4
        values: F=xbenchmark, H=-, I=14.52683054, J=15.40929352, K=16.31792191, L=17.46647272, M=13.7276516, N=23.88780109, O=15.23918852, P=8.24394875, Q=19.48647881, R=7.089429813, S=14.57148898, T=18.03925933, U=9.861695031, V=15.12989594, W=9.489055484, X=14.90790508, Y=9.908934222, Z=18.45043611, AA=5.976111583, AB=11.28997602, AC=13.44414222
[5] A="Counterfactual malaria mortality among 1-59-month-olds"
[7] C="Population estimates"
[8] E="Population age 1-5 months"
    F:AC  =Inputs!F121   <- as written in F8
        values: F=#, G=input, H=-, I=380509.25, J=460638.79, K=1289532.68, L=1289532.68, M=1289532.68, N=-, O=-, P=277072.53, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[9] E="Population age 6-11 months"
    F:AC  =Inputs!F122   <- as written in F9
        values: F=#, G=input, H=-, I=431450.68, J=528818.87, K=1493352.94, L=1493352.94, M=1493352.94, N=-, O=-, P=322654.46, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[10] E="Population under age 5"
    F:AC  =Inputs!F123   <- as written in F10
        values: F=#, G=input, H=-, I=3996775.92, J=4970274.94, K=14606227.34, L=14606227.34, M=14606227.34, N=-, O=-, P=3229105.56, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[11] E="Population under age 1"
    F:AC  =Inputs!F124   <- as written in F11
        values: F=#, G=input, H=-, I=882620.84, J=1074191.36, K=3018667.5, L=3018667.5, M=3018667.5, N=-, O=-, P=650208.67, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[12] E="Population age 12-59 months" | F="#" | G="calc" | H="-" | N:O="-" | Q:AC="-"
    I:M,P  =I10-I11   <- as written in I12  fmt #,##0
        values: I=3114155.08, J=3896083.58, K=11587559.84, L=11587559.84, M=11587559.84, P=2578896.89
[13] E="Total population age 1-59-months" | F="#" | G="calc" | H="-" | N:O="-" | Q:AC="-"
    I:M,P  =SUM(I8:I9,I12)   <- as written in I13  fmt #,##0
        values: I=3926115.01, J=4885541.24, K=14370445.46, L=14370445.46, M=14370445.46, P=3178623.88
[15] C="Baseline malaria mortality for people under age 5"
[16] E="Annual malaria mortalities among 1-5-month-olds"
    F:AC  =Inputs!F127   <- as written in F16
        values: F=#, G=input, H=-, I=654.45, J=2573.82, K=10650.16, L=10650.16, M=10650.16, N=-, O=-, P=466.56, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[17] E="Annual malaria mortalities among 6-11-month-olds"
    F:AC  =Inputs!F128   <- as written in F17
        values: F=#, G=input, H=-, I=964.42, J=3065.2, K=15293.35, L=15293.35, M=15293.35, N=-, O=-, P=790.2, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[18] E="Annual malaria mortalities among people under age 5"
    F:AC  =Inputs!F129   <- as written in F18
        values: F=#, G=input, H=-, I=4838.38, J=13760.45, K=60666.62, L=60666.62, M=60666.62, N=-, O=-, P=3440.18, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[19] E="Annual malaria mortalities among people under age 1"
    F:AC  =Inputs!F130   <- as written in F19
        values: F=#, G=input, H=-, I=1878.83, J=6297.28, K=28251.44, L=28251.44, M=28251.44, N=-, O=-, P=1488.9, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[20] E="Annual malaria mortalities among 12-59-month-olds" | F="#" | G="calc" | H="-" | N:O="-" | Q:AC="-"
    I:M,P  =I18-I19   <- as written in I20  fmt #,##0
        values: I=2959.55, J=7463.17, K=32415.18, L=32415.18, M=32415.18, P=1951.28
[21] E="Annual malaria mortalities among 1-59-month-olds" | F="#" | G="calc" | H="-" | N:O="-" | Q:AC="-"
    I:M,P  =SUM(I16:I17,I20)   <- as written in I21  fmt #,##0
        values: I=4578.42, J=13102.19, K=58358.69, L=58358.69, M=58358.69, P=3208.04
[22] E="Annual malaria mortality rate among 1-59-month-olds (Nigerian states)"
    F:AC  =Inputs!F131   <- as written in F22
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=0.0031444, O=0.0031757, P=-, Q=0.0051, R=0.0028, S=0.0028, T=0.0028, U=0.0032, V=0.0042, W=0.0029, X=0.0032, Y=0.0041, Z=0.0027, AA=0.0026, AB=0.0033, AC=0.005
[23] E="Annual malaria mortality rate among 1-59-month-olds (other countries)" | F="%" | G="calc" | N:O="-" | Q:AC="-"
    I:M,P  =I21/I13   <- as written in I23  fmt 0.00%
        values: I=0.001166145156, J=0.002681829782, K=0.004061021641, L=0.004061021641, M=0.004061021641, P=0.001009254357
[24] E="Adjustment for differences between all-cause mortality estimates for people under age 5 in GBD and other sources"
    F:AC  =Inputs!F132   <- as written in F24  fmt 0%
        values: F=%, G=input, H=-, I=-0.0310274, J=-0.0182324, K=0.231226, L=0.231226, M=0.231226, N=0, O=0.067341, P=-0.0746566, Q=0.08295, R=0.10615, S=-0.19855, T=0.25548, U=-0.14894, V=0.00843, W=0.1465, X=-0.06711, Y=0.25025, Z=0.38902, AA=-0.19452, AB=-0.02181, AC=-0.14897
[25] E="Adjustment for differences between the estimated share of deaths among people under age 5 that are caused by malaria in GBD and other sources"
    F:AC  =Inputs!F133   <- as written in F25  fmt 0%
        values: F=%, G=input, H=-, I=1.42696, J=-0.21367, K=-0.07614, L=-0.07614, M=-0.07614, N=0, O=0.09, P=-0.00254, Q=0.05474, R=0.05474, S=0.05474, T=0.05474, U=0.05474, V=0.05474, W=0.05474, X=0.05474, Y=0.05474, Z=0.05474, AA=0.05474, AB=0.05474, AC=0.05474
[26] E="Adjustment for rurality in Ghana campaign" [note] | F="%" | G="input" | H="-%"
[27] E="Adjustment for malaria mortality in targeted subnational areas"
    F:AC  =Inputs!F135   <- as written in F27  fmt 0%
        values: F=%, G=input, H=-, I=0.0343, J=-0.092, K=-0.21, L=0.2637, M=-0.3384, N=0, O=0, P=-0.0756, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0.18746, AB=0, AC=0
[28] E="Annual malaria mortality rate among 1-59-month-olds" | F="%" | G="calc" | H="-"
    I:AC  =IF(I22="-",I23*(1+I24)*(1+I25)*(1+I27),I22*(1+I24)*(1+I25)*(1+I27))   <- as written in I28  fmt 0.00%
        values: I=0.002836437721, J=0.001879882039, K=0.003649272859, L=0.005837450775, M=0.003056150536, N=0.0031444, O=0.003694614747, P=0.0008611107088, Q=0.005825376483, R=0.003266761823, S=0.002366899844, T=0.003707773931, U=0.002872470478, V=0.004467252124, W=0.003506852289, X=0.003148660476, Y=0.005406623609, Z=0.003955648378, AA=0.002622965118, AB=0.003404729198, AC=0.004488076911
[30] C="Adjusting for deaths averted by seasonal malaria chemoprevention (SMC)"
[31] E="Target population of 3-59 month-olds for seasonal malaria chemoprevention programs (SMC)"
    F:AC  =Inputs!F138   <- as written in F31
        values: F=#, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=6450000, O=8960943, P=-, Q=-, R=-, S=-, T=2051770, U=-, V=-, W=-, X=1107681, Y=-, Z=384155, AA=-, AB=-, AC=-
[32]
    E:AC  =Inputs!E139   <- as written in E32
        values: E=Total population age 1-59-months (Nigeri…, F=#, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=18615632, O=11309555, P=-, Q=-, R=-, S=-, T=843151.7275, U=-, V=-, W=-, X=996089, Y=-, Z=375520, AA=-, AB=-, AC=-
[33] E="Total population age 1-59 months (other countries)" | F="#" | G="calc" | H:AC="-"
[34] E="Proportion of total population age 1-59 months living in areas where SMC is implemented (calculated)" | F="%" | G="calc"
    H  =IF(H31="-","-",H31/H33)   <- as written in H34  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: H=-
    I:AC  =IF(I31="-",IF(I32="-","-"),IF(I32="-",MIN(1,I31/I33),MIN(1,I31/I32)))   <- as written in I34  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-, J=-, K=-, L=-, M=-, N=0.3464829988, O=0.7923338275, P=-, Q=-, R=-, S=-, T=1, U=-, V=-, W=-, X=1, Y=-, Z=1, AA=-, AB=-, AC=-
[35] E="Proportion of total population age 1-59 months living in areas where SMC is implemented"
    F:AD  =Inputs!F140   <- as written in F35
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=
[36] E="Probability that available bed nets would be targeted across the country evenly in the absence of grantee support"
    F:AC  =Inputs!F141   <- as written in F36
        values: F=%, G=input, H=-, I=-, J=, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[37] E="Probability that available bed nets would be targeted at non-SMC areas in the absence of grantee support"
    F:AC  =Inputs!F142   <- as written in F37
        values: F=%, G=input, H=-, I=-, J=, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[38] E="Proportion of counterfactually distributed nets distributed in areas where SMC is implemented" | F="%" | G="calc" | H="-"
    I:J  entered values: I=1, J=0.2  fmt 0%
    K:AC  =IF(K36="-",IF(K34="-",IF(K35="-","-",K35),K34),(K34*K36)+K37)   <- as written in K38  fmt 0%
        values: K=-, L=-, M=-, N=0.3464829988, O=0.7923338275, P=-, Q=-, R=-, S=-, T=1, U=-, V=-, W=-, X=1, Y=-, Z=1, AA=-, AB=-, AC=-
[39] E="Malaria-attributable deaths averted by SMC per year among 1-59-month-olds living in areas where SMC is implemented"
    F:AC  =Inputs!F143   <- as written in F39
        values: F=per 1k, G=input, H=-, I=1.5615, J=1.221251492, K=0, L=0, M=0, N=1.57538, O=1.904, P=0, Q=0, R=0, S=0, T=2.3, U=0, V=0, W=0, X=1.3, Y=0, Z=2.1, AA=0, AB=0, AC=0
[40] E="Malaria-attributable mortality reduction as a result of seasonal malaria chemoprevention (SMC)" | F="ppt" | G="calc" | H="-"
    I:AC  =IF(I38="-",0,(I38*I39/1000))   <- as written in I40  fmt 0.00%
        values: I=0.0015615, J=0.0002442502984, K=0, L=0, M=0, N=0.0005458423867, O=0.001508603607, P=0, Q=0, R=0, S=0, T=0.0023, U=0, V=0, W=0, X=0.0013, Y=0, Z=0.0021, AA=0, AB=0, AC=0
[41] E="Proportion of deaths averted by SMC that are already captured by GBD mortality estimates"
    F:AC  =Inputs!F144   <- as written in F41
        values: F=%, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[42] E="Malaria-attributable mortality reduction among children targeted with seasonal malaria chemoprevention (SMC) that is not already accounted for in our mortality estimates" | F="ppt" | G="calc" | H="-"
    I:AC  =I40*(1-$H41)   <- as written in I42  fmt 0.00%
        values: I=0.000390375, J=6.106257459e-05, K=0, L=0, M=0, N=0.0001364605967, O=0.0003771509019, P=0, Q=0, R=0, S=0, T=0.000575, U=0, V=0, W=0, X=0.000325, Y=0, Z=0.000525, AA=0, AB=0, AC=0
[44] C="Baseline malaria mortality for people age 5 and older"
[45]
    E:AC  =Inputs!E147   <- as written in E45
        values: E=Malaria deaths among people under age 5 …, F=#, G=input, H=-, I=4838.38, J=13760.45, K=60666.62, L=60666.62, M=60666.62, N=66102.3, O=35706.2, P=3440.18, Q=3634.460948, R=2554.891137, S=276.2287377, T=2476.100258, U=1565.604419, V=936.0201636, W=1755.669988, X=3373.566995, Y=6733.634097, Z=1060.868486, AA=1659.333075, AB=1652.918387, AC=2178.390498
[46]
    E:AC  =Inputs!E148   <- as written in E46
        values: E=Total malaria deaths per year across all…, F=#, G=input, H=-, I=7988.05, J=27317.17, K=74976.99, L=74976.99, M=74976.99, N=107424.47, O=63075.53, P=6163.58, Q=6380.469856, R=5566.54024, S=492.6056365, T=3875.191713, U=3235.416458, V=1773.231258, W=3797.686291, X=6718.356525, Y=14328.91246, Z=2452.487762, AA=3996.650206, AB=3163.215201, AC=4350.277117
[47] E="Malaria deaths among people age 5 and older according to GBD" | F="#" | G="calc" | H="-"
    I:AC  =I46-I45   <- as written in I47  fmt #,##0
        values: I=3149.67, J=13556.72, K=14310.37, L=14310.37, M=14310.37, N=41322.17, O=27369.33, P=2723.4, Q=2746.008908, R=3011.649103, S=216.3768988, T=1399.091455, U=1669.812039, V=837.2110944, W=2042.016303, X=3344.78953, Y=7595.278363, Z=1391.619276, AA=2337.317131, AB=1510.296814, AC=2171.886619
[48] E="Malaria deaths among people age 5 and older per malaria death among people under age 5 according to GBD" | F="#" | G="calc" | H="-"
    I:AC  =I47/I45   <- as written in I48  fmt #,##0.00
        values: I=0.6509761532, J=0.9851945249, K=0.2358854012, L=0.2358854012, M=0.2358854012, N=0.6251245418, O=0.7665147789, P=0.7916446232, Q=0.755547782, R=1.178777858, S=0.7833250827, T=0.5650382897, U=1.066560632, V=0.8944370292, W=1.163098029, X=0.9914697218, Y=1.127961254, Z=1.311773603, AA=1.408588285, AB=0.9137152965, AC=0.997014365
[49] E="Global malaria deaths among people age 5 and older per malaria death among people under age 5 according to GBD"
    F:AC  =Inputs!F149   <- as written in F49  fmt #,##0.00
        values: F=#, G=input, H=0.63958, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[50] E="Global malaria deaths among people age 5 and older per malaria death among people under age 5 according to WHO"
    F:AC  =Inputs!F150   <- as written in F50  fmt #,##0.00
        values: F=#, G=input, H=0.3157894737, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[51] E="Weight placed on GBD's location-specific estimates of malaria mortality for people age 5 and older"
    F:AC  =Inputs!F151   <- as written in F51  fmt 0%
        values: F=%, G=input, H=0.5, I=-, J=-, K=-, L=-, M=-, N=1, O=, P=-, Q=0.5, R=0.5, S=0.5, T=0.5, U=0.5, V=0.5, W=0.5, X=0.5, Y=0.5, Z=0.5, AA=0.5, AB=0.5, AC=0.5
[52] E="Weight placed on GBD's global estimates of malaria mortality for people age 5 and older"
    F:AC  =Inputs!F152   <- as written in F52  fmt 0%
        values: F=%, G=input, H=0.25, I=-, J=-, K=-, L=-, M=-, N=0, O=, P=-, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25
[53] E="Weight placed on WHO's estimates of malaria mortality for people age 5 and older"
    F:AC  =Inputs!F153   <- as written in F53  fmt 0%
        values: F=%, G=input, H=0.25, I=-, J=-, K=-, L=-, M=-, N=0, O=, P=-, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25
[54] E="Malaria deaths among people age 5 and older per malaria death among people under age 5" | F="#" | G="calc" | H="-"
    I:M,O:P  =I48*$H$51+$H$49*$H$52+$H$50*$H$53   <- as written in I54  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: I=0.564330445, J=0.7314396309, K=0.356785069, L=0.356785069, M=0.356785069, O=0.6220997579, P=0.63466468
    N,Q:AC  =IF(N51="-",N48,SUMPRODUCT({N48,$H49,$H50},{N51,N52,N53}))   <- as written in N54  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: N=0.6251245418, Q=0.6166162594, R=0.8282312976, S=0.6305049098, T=0.5213615133, U=0.7721226846, V=0.686060883, W=0.820391383, X=0.7345772293, Y=0.8028229956, Z=0.8947291698, AA=0.9431365111, AB=0.6957000167, AC=0.7373495509
```
