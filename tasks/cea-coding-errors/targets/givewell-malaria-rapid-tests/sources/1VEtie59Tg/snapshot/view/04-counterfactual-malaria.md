# Counterfactual malaria

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation"
[2] I="Chad" | J="DRC" | K="Guinea" | L:M="Nigeria" | N="South Sudan" | O="Togo" | P="Uganda"
[3] A="Supplemental calculations for counterfactual malaria mortality and incidence" | F="unit" | G="type" | H="Overall" | L="GF states" | M="PMI states"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:P  ='Main CEA'!F203   <- as written in F4
        values: F=xbenchmark, H=-, I=4.820299402, J=14.62902526, K=22.79223041, L=16.77873555, M=13.25042655, N=7.163000428, O=8.806165397, P=15.60303965
[5] A="Counterfactual malaria mortality among 1-59-month-olds"
[7] C="Population estimates"
[8] E="Population age 1-11 months (2019)"
    F:P  =Inputs!F85   <- as written in F8
        values: F=#, G=input, H=-, I=679765.5845, J=2588275.621, K=418381.7553, L=3254748, M=1982320, N=312473.8751, O=209954.9274, P=1389726.819
[9] E="Population age 12-59 months (2019)"
    F:P  =Inputs!F86   <- as written in F9
        values: F=#, G=input, H=-, I=2593740.178, J=10821148.61, K=1689051.292, L=12757890, M=7939853, N=1176806.224, O=887125.4327, P=5581405.246
[11] C="Baseline malaria mortality"
[12] E="Annual malaria mortality rate among 1-11-month-olds (2019)"
    F:P  =Inputs!F89   <- as written in F12
        values: F=per 100k, G=input, H=-, I=206.3169556, J=676.6709689, K=597.0245755, L=279.38, M=339.26, N=633.5822854, O=273.9085238, P=535.9722374
[13] E="Annual malaria mortality rate among 12-59-month-olds (2019)"
    F:P  =Inputs!F90   <- as written in F13
        values: F=per 100k, G=input, H=-, I=112.3965653, J=216.900166, K=310.5104231, L=268.21, M=278.52, N=150.1960967, O=137.8812522, P=160.1204666
[14] E="Total malaria deaths among children aged 1-59 months per year (2019)" [note] | F="#" | G="calc" | H="-"
    I:P  =(I12*I8+I13*I9)/100000   <- as written in I14  fmt #,##0
        values: I=4317.746532, J=40985.19902, K=7742.522212, L=43311.05173, M=28839.29741, N=3747.296133, O=1798.264097, P=16385.52205
[15] E="Annual malaria mortality rate among 1-59-month-olds (2019)" | F="%" | G="calc" | H="-"
    I:P  =I14/SUM(I8:I9)   <- as written in I15  fmt 0.00%
        values: I=0.001318997688, J=0.00305644734, K=0.003673911359, L=0.002704804276, M=0.002906550552, N=0.002516179553, O=0.001639136168, P=0.002350482231
[17] C="Adjusting for deaths averted by seasonal malaria chemoprevention (SMC)"
[18] E="Target population of 3-59 month-olds for seasonal malaria chemoprevention programs (SMC)"
    F:P  =Inputs!F93   <- as written in F18
        values: F=#, G=input, H=-, I=-, J=-, K=-, L=6450000, M=8960943, N=-, O=490000, P=-
[19] E="Total population age 1-59 months" | F="#" | G="calc" | H:K="-" | P="-"
    L:O  =SUM(L8:L9)   <- as written in L19  fmt #,##0
        values: L=16012638, M=9922173, N=1489280.099, O=1097080.36
[20] E="Proportion of total population age 1-59 months living in areas where SMC is implemented (calculated)" | F="%" | G="calc"
    H:P  =IF(H18="-","-",H18/H19)   <- as written in H20  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=0.402806833, M=0.9031230356, N=-, O=0.4466400255, P=-
[21] E="Proportion of total population age 1-59 months living in areas where SMC is implemented"
    F:Q  =Inputs!F94   <- as written in F21
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=0.3, O=-, P=-, Q=
[22] E="Probability that available bed nets would be targeted across the country evenly in the absence of grantee support" | N="-"
    F:M,O:P  =Inputs!F95   <- as written in F22
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, O=0.7, P=-
[23] E="Probability that available bed nets would be targeted at non-SMC areas in the absence of grantee support" | N="-"
    F:M,O:P  =Inputs!F96   <- as written in F23
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, O=0.3, P=-
[24] E="Proportion of counterfactually distributed nets distributed in areas where SMC is implemented" | F="%" | G="calc" | H="-"
    I  entered values: I=1  fmt 0%
    J:P  =IF(J22="-",IF(J20="-",IF(J21="-","-",J21),J20),(J20*J22)+J23)   <- as written in J24  fmt 0%
        values: J=-, K=-, L=0.402806833, M=0.9031230356, N=0.3, O=0.6126480178, P=-
[25] E="Malaria-attributable deaths averted by SMC per year among 1-59-month-olds living in areas where SMC is implemented"
    F:P  =Inputs!F97   <- as written in F25
        values: F=per 1k, G=input, H=-, I=0.91339, J=0, K=0, L=1.57538, M=1.57538, N=1.44814, O=1.15931, P=0
[26] E="Malaria-attributable mortality reduction as a result of seasonal malaria chemoprevention (SMC)" | F="ppt" | G="calc" | H="-"
    I:P  =IF(I24="-",0,(I24*I25/1000))   <- as written in I26  fmt 0.00%
        values: I=0.00091339, J=0, K=0, L=0.0006345738285, M=0.001422761968, N=0.000434442, O=0.0007102489736, P=0
[28] A="Counterfactual malaria incidence"
[30] C="Malaria incidence among people under age 15"
[31] E="Malaria incidence among people under age 5"
    F:P  =Inputs!F100   <- as written in F31
        values: F=per 100k, G=input, H=-, I=22099.69987, J=87914.33967, K=71510.2768, L=61766.0557, M=75404.46357, N=58925.09826, O=73532.86785, P=65525.52366
[32] E="Malaria incidence among people age 5 to 14"
    F:P  =Inputs!F101   <- as written in F32
        values: F=per 100k, G=input, H=-, I=22099.69987, J=35845.96564, K=29839.07359, L=26873.55512, M=32080.31149, N=24977.74508, O=30845.0741, P=27394.99883
[33] E="Expected reduction in malaria incidence among people under age 5 sleeping under nets" | G="main"
    F,H:P  ='Main CEA'!F67   <- as written in F33
        values: F=%, H=-, I=0.2402078397, J=0.558318464, K=0.4600684292, L=0.5016739686, M=0.5016739686, N=0.4018858601, O=0.3892651892, P=0.513467417
[34] E="Baseline proportion of 1-59-month-old children sleeping under nets"
    F:P  =Inputs!F137   <- as written in F34
        values: F=%, G=input, H=-, I=0.313, J=0.591, K=0.586, L=0.51, M=0.471, N=0.494, O=0.795, P=0.704
[35] E="Expected increase in malaria incidence in the absence of an ITN distribution" | F="%" | G="calc" | H="-"
    I:P  =1/((1-I33)*I34+(1-I34))-1   <- as written in I35  fmt 0%
        values: I=0.08129740348, J=0.4924620493, K=0.3691130014, L=0.343821816, M=0.3093948702, N=0.2477098518, O=0.4481542504, P=0.56612426
[36] E="Malaria incidence among people under age 5 in the absence of a distribution" | F="%" | G="calc" | H="-"
    I:P  =I31*(1+I$35)/100000   <- as written in I36  fmt 0%
        values: I=0.2389634809, J=1.312088155, K=0.979056497, L=0.8300257314, M=0.9873421779, N=0.7352142562, O=1.064869351, P=1.026211123
[37] E="Malaria incidence among people age 5 to 14 in the absence of a distribution" | F="%" | G="calc" | H="-"
    I:P  =I32*(1+I$35)/100000   <- as written in I37  fmt 0%
        values: I=0.2389634809, J=0.5349874334, K=0.408530636, L=0.3611326964, M=0.420057953, N=0.3116497861, O=0.4466842516, P=0.4290397227
```
