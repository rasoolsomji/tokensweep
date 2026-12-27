# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="India" | D="Madhya Pradesh" | E="Maharashtra" | F="Pakistan" | G="Indonesia" | H="Egypt" | I="Kenya" | J="United Republic of Tanzania" | K="Ethiopia" | L="Uganda" | M="Malawi" | N="Rwanda" | O="Mozambique" | P="Sudan" | Q="Zambia" | R="Zimbabwe" | S="Nigeria" | T="India"
[2] A="Anemia morbidity averted"
[3] A="Anemia YLDs averted"
[4] B="Annual anemia YLDs per person, all ages, GBD 2019"
    C,F:T  =index('GBD 2019 data'!$A$1:$K$721,match("YLDs (Years Lived with Disability)"&C1&"Both"&"All ages"&"All causes"&"Anemia"&"Rate",'GBD 2019 data'!$A$1:$A$721&'GBD 2019 data'!$B$1:$B$721&'GBD 2019 data'!$C$1:$C$721&'GBD 2019 data'!$D$1:$D$721&'GBD 2019 data'!$E$1:$E$721&'GBD 2019 data'!$F$1:$F$721&'GBD 2019 data'!$G$1:$G$721,0),match("val",'GBD 2019 data'!$A$1:$K$1,0))/100000   <- as written in C4  (pattern 1 of 2 in this row)  fmt 0.000
        values: C=0.01388382656, F=0.01298191895, G=0.004731612594, H=0.004031509329, I=0.006873074188, J=0.01298924513, K=0.008721340685, L=0.009715816828, M=0.01324681694, N=0.006008782283, O=0.01429565979, P=0.007657706893, Q=0.01897681729, R=0.007591526415, S=0.01652726008, T=0.01388382656
    D:E  =index('State-level GBD 2019 data'!$A$1:$L$97,match("All causes"&"All ages"&D1&"YLDs"&"Rate (per 100,000)",'State-level GBD 2019 data'!$B$1:$B$97&'State-level GBD 2019 data'!$D$1:$D$97&'State-level GBD 2019 data'!$E$1:$E$97&'State-level GBD 2019 data'!$F$1:$F$97&'State-level GBD 2019 data'!$G$1:$G$97,0),match("Value",'State-level GBD 2019 data'!$A$1:$L$1,0)) / 100000   <- as written in D4  (pattern 2 of 2 in this row)  fmt 0.000
        values: D=0.01771605175, E=0.01022002759
[5] B="Proportion of anemia YLDs attributed to dietary iron deficiency, all ages, GBD 2019"
    C,F:T  =index('GBD 2019 data'!$A$1:$K$721,match("YLDs (Years Lived with Disability)"&C1&"Both"&"All ages"&"Dietary iron deficiency"&"Anemia"&"Number",'GBD 2019 data'!$A$1:$A$721&'GBD 2019 data'!$B$1:$B$721&'GBD 2019 data'!$C$1:$C$721&'GBD 2019 data'!$D$1:$D$721&'GBD 2019 data'!$E$1:$E$721&'GBD 2019 data'!$F$1:$F$721&'GBD 2019 data'!$G$1:$G$721,0),match("val",'GBD 2019 data'!$A$1:$K$1,0)) / index('GBD 2019 data'!$A$1:$K$721,match("YLDs (Years Lived with Disability)"&C1&"Both"&"All ages"&"All causes"&"Anemia"&"Number",'GBD 2019 data'!$A$1:$A$721&'GBD 2019 data'!$B$1:$B$721&'GBD 2019 data'!$C$1:$C$721&'G…   <- as written in C5  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.625007795, F=0.6453918297, G=0.6306558079, H=0.5612873496, I=0.457169198, J=0.5558166433, K=0.5608716059, L=0.4348882647, M=0.5298548672, N=0.5618651763, O=0.4806628355, P=0.5037564964, Q=0.5870696191, R=0.5494823525, S=0.5223206704, T=0.625007795
    D:E  =index('State-level GBD 2019 data'!$A$1:$L$97,match("Dietary iron deficiency"&"All ages"&D1&"YLDs"&"Number",'State-level GBD 2019 data'!$B$1:$B$97&'State-level GBD 2019 data'!$D$1:$D$97&'State-level GBD 2019 data'!$E$1:$E$97&'State-level GBD 2019 data'!$F$1:$F$97&'State-level GBD 2019 data'!$G$1:$G$97,0),match("Value",'State-level GBD 2019 data'!$A$1:$L$1,0)) / index('State-level GBD 2019 data'!$A$1:$L$97,match("All causes"&"All ages"&D1&"YLDs"&"Number",'State-level GBD 2019 data'!$B$1:$B$97&'State-level GBD 2019 data'!$D$1:$D$97&'State-level GBD 2019 data'!$E$1:$E$97&'State-level GBD 2019 data…   <- as written in D5  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.639546999, E=0.627011052
[6] B="Inflammation-exposure index rating, Petry et al. 2016, preschool-aged children" [note] | C:G="Medium" | H="Low" | I="High" | J="Very High" | K="High" | L="Very High" | M:N="High" | O="Very High" | P="High" | Q="Very High" | R="High" | S="Very High" | T="Medium"
[7] B="Inflammation-exposure index rating, Petry et al. 2016, women aged 15-49 years" [note] | C:G="Low" | H="Medium" | I="High" | J="Very High" | K="High" | L:M="Very High" | N="High" | O="Very High" | P="High" | Q="Very High" | R="High" | S="Very High" | T="Low"
[8] B="Adjustment to proportion of anemia YLDs attriuted to dietary iron deficiency"
    C:T  entered values: C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.3, J=0.4, K=0.3, L=0.4, M=0.35, N=0.3, O=0.4, P=0.3, Q=0.4, R=0.3, S=0.4, T=0.2  fmt 0%
[9] B="Adjusted proportion of anemia YLDs attriuted to dietary iron deficiency"
    C:T  =C5*(1-C8)   <- as written in C9  fmt 0%
        values: C=0.500006236, D=0.5116375992, E=0.5016088416, F=0.5163134638, G=0.5045246463, H=0.4490298797, I=0.3200184386, J=0.333489986, K=0.3926101241, L=0.2609329588, M=0.3444056637, N=0.3933056234, O=0.2883977013, P=0.3526295475, Q=0.3522417715, R=0.3846376467, S=0.3133924022, T=0.500006236
[10] B="Risk ratio for anemia, wheat flour fortification with iron, Field et al. 2021" [note]
    C:T  entered values: C=0.73, D=0.73, E=0.73, F=0.73, G=0.73, H=0.73, I=0.73, J=0.73, K=0.73, L=0.73, M=0.73, N=0.73, O=0.73, P=0.73, Q=0.73, R=0.73, S=0.73, T=0.73
[11] B="Adjustment for iron absorption (NaFeEDTA)" [note]
    C:T  entered values: C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15, K=0.15, L=0.15, M=0.15, N=0.15, O=0.15, P=0.15, Q=0.15, R=0.15, S=0.15, T=0.15  fmt 0%
[12] B="Risk ratio for anemia, wheat flour fortification with iron, Field et al. 2021, after adjustment for iron absorption"
    C:T  =1-(1-C10)*(1+C11)   <- as written in C12  fmt 0.00
        values: C=0.6895, D=0.6895, E=0.6895, F=0.6895, G=0.6895, H=0.6895, I=0.6895, J=0.6895, K=0.6895, L=0.6895, M=0.6895, N=0.6895, O=0.6895, P=0.6895, Q=0.6895, R=0.6895, S=0.6895, T=0.6895
[13] B="Internal validity adjustment" [note]
    C:T  entered values: C=0.9, D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9, J=0.9, K=0.9, L=0.9, M=0.9, N=0.9, O=0.9, P=0.9, Q=0.9, R=0.9, S=0.9, T=0.9  fmt 0%
[14] B="External validity adjustment" [note]
    C:T  entered values: C=1, D=1, E=1, F=1, G=1, H=1, I=0.8, J=0.8, K=0.8, L=0.8, M=0.8, N=0.8, O=0.8, P=0.8, Q=0.8, R=0.8, S=0.8, T=1  fmt 0%
[15] B="Estimate of proportion of anemia YLDs attributed to dietary iron deficiency, trials included in Field et al. 2021" [note]
    C:T  =$C$9   <- as written in C15  fmt 0%
        values: C=0.500006236, D=0.500006236, E=0.500006236, F=0.500006236, G=0.500006236, H=0.500006236, I=0.500006236, J=0.500006236, K=0.500006236, L=0.500006236, M=0.500006236, N=0.500006236, O=0.500006236, P=0.500006236, Q=0.500006236, R=0.500006236, S=0.500006236, T=0.500006236
[16] B="Adjustment for differences in proportion of anemia YLDs attributed to dietary iron deficiency"
    C:T  =C9/C15   <- as written in C16  fmt 0%
        values: C=1, D=1.023262436, E=1.003205171, F=1.032614049, G=1.009036708, H=0.8980485589, I=0.6400288947, J=0.6669716535, K=0.7852104551, L=0.521859409, M=0.6888027366, N=0.7866014363, O=0.5767882089, P=0.7052502991, Q=0.7044747568, R=0.7692656992, S=0.6267769873, T=1
[17] B="Annual anemia YLDs per person (all ages) averted by iron fortification"
    C:T  =C4-(C4*(1-(1-C10)*(1+C11)*C13*C14*C16))   <- as written in C17  fmt 0.000
        values: C=0.003879835332, D=0.005065917184, E=0.002865140638, F=0.003746114405, G=0.001334197919, H=0.00101174625, I=0.0009834328559, J=0.001936802738, K=0.001530958528, L=0.001133514128, M=0.002039860646, N=0.00105666009, O=0.001843379183, P=0.001207358153, Q=0.002988704056, R=0.00130556824, S=0.002315837088, T=0.003879835332
[18] B="Value assigned to 1 YLD averted" [note]
    C:T  entered values: C=2.3, D=2.3, E=2.3, F=2.3, G=2.3, H=2.3, I=2.3, J=2.3, K=2.3, L=2.3, M=2.3, N=2.3, O=2.3, P=2.3, Q=2.3, R=2.3, S=2.3, T=2.3
[19] B="Units of value per person"
    C:T  =C17*C18   <- as written in C19  fmt 0.000
        values: C=0.008923621263, D=0.01165160952, E=0.006589823467, F=0.008616063132, G=0.003068655213, H=0.002327016375, I=0.002261895568, J=0.004454646297, K=0.003521204615, L=0.002607082494, M=0.004691679486, N=0.002430318207, O=0.00423977212, P=0.002776923752, Q=0.006874019328, R=0.003002806951, S=0.005326425302, T=0.008923621263
[21] A="Reduction in anemia prevalence (intuition check)"
[22] B="Anemia prevalence, all ages, GBD 2019"
    C,F:T  =index('GBD 2019 data'!$A$1:$K$721,match("Prevalence"&C1&"Both"&"All ages"&"All causes"&"Anemia"&"Rate",'GBD 2019 data'!$A$1:$A$721&'GBD 2019 data'!$B$1:$B$721&'GBD 2019 data'!$C$1:$C$721&'GBD 2019 data'!$D$1:$D$721&'GBD 2019 data'!$E$1:$E$721&'GBD 2019 data'!$F$1:$F$721&'GBD 2019 data'!$G$1:$G$721,0),match("val",'GBD 2019 data'!$A$1:$K$1,0))/100000   <- as written in C22  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.419489839, F=0.3926457218, G=0.210458593, H=0.1941828852, I=0.236962455, J=0.4287062698, K=0.2747626268, L=0.3111793519, M=0.4101562082, N=0.2365024774, O=0.4247766565, P=0.2689449291, Q=0.5025995702, R=0.2747845853, S=0.4594188098, T=0.419489839
    D:E  =index('State-level GBD 2019 data'!$A$1:$L$97,match("All causes"&"All ages"&D1&"Prevalence"&"Rate (per 100,000)",'State-level GBD 2019 data'!$B$1:$B$97&'State-level GBD 2019 data'!$D$1:$D$97&'State-level GBD 2019 data'!$E$1:$E$97&'State-level GBD 2019 data'!$F$1:$F$97&'State-level GBD 2019 data'!$G$1:$G$97,0),match("Value",'State-level GBD 2019 data'!$A$1:$L$1,0)) / 100000   <- as written in D22  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.4622214027, E=0.365329946
[23] B="Expected anemia prevalence (all ages) following iron fortification, among population reached"
    C:T  =C22*(1-(1-C10)*(1+C11)*C13*C14*C16)   <- as written in C23  fmt 0%
        values: C=0.3022634035, D=0.3300488747, E=0.262911272, F=0.2793423034, G=0.1511144664, H=0.1454508125, I=0.2030567154, J=0.364782657, K=0.2265303421, L=0.2748750248, M=0.3469967706, N=0.1949128978, O=0.3700030778, P=0.2265415233, Q=0.4234439694, R=0.2275279457, S=0.3950440064, T=0.3022634035
[25] A="Cognitive benefits in children"
[26] B="Percent of population that is 5-14 years old, GBD 2019 population data"
    C,F:T  =index('Population size data'!$A:$N,match(C1&"5-14 years",'Population size data'!$B:$B&'Population size data'!$F:$F,0),match("val",'Population size data'!$1:$1,0)) / index('Population size data'!$A:$N,match(C1&"All ages",'Population size data'!$B:$B&'Population size data'!$F:$F,0),match("val",'Population size data'!$1:$1,0))   <- as written in C26  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.1862941885, F=0.252693806, G=0.1749788549, H=0.2203767932, I=0.2537253491, J=0.2690895028, K=0.27313856, L=0.2915454065, M=0.286943778, N=0.2516713603, O=0.2932166662, P=0.2521067145, Q=0.2694573056, R=0.2569170474, S=0.2803527376, T=0.1862941885
    D  ='State-level GBD 2019 data'!I103/'State-level GBD 2019 data'!I102   <- as written in D26  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.2074120159
    E  ='State-level GBD 2019 data'!I109/'State-level GBD 2019 data'!I108   <- as written in E26  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.1610076027
[27] B="Proportion of children 5 to 14 with anemia, GBD 2019"
    C,F:T  =index('GBD 2019 data'!$A$1:$K$721,match("Prevalence"&C1&"5-14 years"&"All causes"&"Rate",'GBD 2019 data'!$A:$A&'GBD 2019 data'!$B:$B&'GBD 2019 data'!$D:$D&'GBD 2019 data'!$E:$E&'GBD 2019 data'!$G:$G,0),match("val",'GBD 2019 data'!$1:$1,0))/100000   <- as written in C27  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.4132332944, F=0.3951987751, G=0.1283022577, H=0.2097128115, I=0.1931011726, J=0.4437233562, K=0.3092774504, L=0.3397908286, M=0.4319335393, N=0.2277896244, O=0.4211869821, P=0.2467842071, Q=0.5471964294, R=0.2575175597, S=0.5436191318, T=0.4132332944
    D:E  =index('State-level GBD 2019 data'!$A$1:$L$97,match("All causes"&"5 to 14"&D1&"Prevalence"&"Rate (per 100,000)",'State-level GBD 2019 data'!$B$1:$B$97&'State-level GBD 2019 data'!$D$1:$D$97&'State-level GBD 2019 data'!$E$1:$E$97&'State-level GBD 2019 data'!$F$1:$F$97&'State-level GBD 2019 data'!$G$1:$G$97,0),match("Value",'State-level GBD 2019 data'!$A$1:$L$1,0)) / 100000   <- as written in D27  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.4796754294, E=0.3538793885
[28] B="Increase in IQ from iron supplementation in children with anemia (standard deviations)" [note]
    C:T  entered values: C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3
[29] B="Internal validity adjustment for IQ in children" [note]
    C:T  entered values: C=0.7, D=0.7, E=0.7, F=0.7, G=0.7, H=0.7, I=0.7, J=0.7, K=0.7, L=0.7, M=0.7, N=0.7, O=0.7, P=0.7, Q=0.7, R=0.7, S=0.7, T=0.7  fmt 0%
[30] B="External validity adjustment for IQ in children" [note]
    C:T  entered values: C=0.7, D=0.7, E=0.7, F=0.7, G=0.7, H=0.7, I=0.7, J=0.7, K=0.7, L=0.7, M=0.7, N=0.7, O=0.7, P=0.7, Q=0.7, R=0.7, S=0.7, T=0.7  fmt 0%
[31] B="Relative risk of anemia in iron supplementation trials" [note]
    C:T  entered values: C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5, M=0.5, N=0.5, O=0.5, P=0.5, Q=0.5, R=0.5, S=0.5, T=0.5
[32] B="Adjustment for lower effectiveness of iron fortification vs. supplementation" [note]
    C:T  =(1-C12)/(1-C31)   <- as written in C32  fmt 0.0%
        values: C=0.621, D=0.621, E=0.621, F=0.621, G=0.621, H=0.621, I=0.621, J=0.621, K=0.621, L=0.621, M=0.621, N=0.621, O=0.621, P=0.621, Q=0.621, R=0.621, S=0.621, T=0.621
[33] B="IQ points per standard deviation" [note]
    C:T  entered values: C=15, D=15, E=15, F=15, G=15, H=15, I=15, J=15, K=15, L=15, M=15, N=15, O=15, P=15, Q=15, R=15, S=15, T=15
[34] B="Increase in IQ from iron fortification in children with anemia (points)"
    C:T  =C28*C33*C29*C30*C32*C16   <- as written in C34  fmt 0.00
        values: C=1.369305, D=1.40115837, E=1.373693857, F=1.41396358, G=1.381679009, H=1.229702382, I=0.8763947657, J=0.91328762, K=1.075192602, L=0.714584698, M=0.9431810313, N=1.07709728, O=0.7897989784, P=0.9657027608, Q=0.9646408068, R=1.053359368, S=0.8582488625, T=1.369305
[35] B="Percentage increase in wages/consumption for every 1 point increase in IQ" [note]
    C:T  entered values: C=0.0067, D=0.0067, E=0.0067, F=0.0067, G=0.0067, H=0.0067, I=0.0067, J=0.0067, K=0.0067, L=0.0067, M=0.0067, N=0.0067, O=0.0067, P=0.0067, Q=0.0067, R=0.0067, S=0.0067, T=0.0067  fmt 0.0%
[36] B="Adjustment to amortize benefits" [note]
    C:T  entered values: C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1  fmt 0.0%
[37] B="Percent of cognitive benefit that is retained into adulthood" [note]
    C:T  entered values: C=0.33, D=0.33, E=0.33, F=0.33, G=0.33, H=0.33, I=0.33, J=0.33, K=0.33, L=0.33, M=0.33, N=0.33, O=0.33, P=0.33, Q=0.33, R=0.33, S=0.33, T=0.33  fmt 0%
[38] B="Multiplier for resource sharing" [note]
    C:T  entered values: C=2, D=2, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2, M=2, N=2, O=2, P=2, Q=2, R=2, S=2, T=2
[39] B="Percent increase in consumption from one year of iron fortification (cohort mean)"
    C:T  =C26*C27*C34*C35*C36*C37*C38   <- as written in C39  fmt 0.000%
        values: C=4.661369658e-05, D=6.164350854e-05, E=3.461069707e-05, F=6.244061157e-05, G=1.371657766e-05, H=2.513098867e-05, I=1.898747797e-05, J=4.822090472e-05, K=4.016393705e-05, L=3.130331317e-05, M=5.169249997e-05, N=2.730495105e-05, O=4.313193055e-05, P=2.656831352e-05, Q=6.289521204e-05, R=3.081733439e-05, S=5.784042943e-05, T=4.661369658e-05
[40] B="Mean increase in annual ln(consumption)"
    C:T  =LN(1+C39)-LN(1)   <- as written in C40  fmt 0.00000
        values: C=4.66126102e-05, D=6.164160866e-05, E=3.461009813e-05, F=6.243866224e-05, G=1.371648359e-05, H=2.513067289e-05, I=1.898729771e-05, J=4.821974213e-05, K=4.01631305e-05, L=3.130282323e-05, M=5.169116395e-05, N=2.730457828e-05, O=4.313100039e-05, P=2.656796059e-05, Q=6.289323422e-05, R=3.081685955e-05, S=5.783875673e-05, T=4.66126102e-05
[41] B="Mean number of years between supplementation and initial consumption benefits" [note]
    C:T  entered values: C=11, D=11, E=11, F=11, G=11, H=11, I=11, J=11, K=11, L=11, M=11, N=11, O=11, P=11, Q=11, R=11, S=11, T=11
[42] B="Median duration of consumption benefits" [note]
    C:T  entered values: C=40, D=40, E=40, F=40, G=40, H=40, I=40, J=40, K=40, L=40, M=40, N=40, O=40, P=40, Q=40, R=40, S=40, T=40
[43] B="Discount rate" [note]
    C:T  entered values: C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04, Q=0.04, R=0.04, S=0.04, T=0.04  fmt 0%
[44] B="Present value of lifetime benefits"
    C:T  =PV(C43,C41+C42,-C40)-PV(C43,C41,-C40)   <- as written in C44  fmt #,##0.0000
        values: C=0.0005992987254, D=0.0007925266863, E=0.0004449823258, F=0.000802774411, G=0.0001763529461, H=0.0003231052749, I=0.000244119848, J=0.0006199616343, K=0.0005163777101, L=0.0004024606642, M=0.0006645937342, N=0.0003510551949, O=0.0005545356386, P=0.000341584495, Q=0.0008086188467, R=0.000396212625, S=0.0007436333868, T=0.0005992987254
[45] B="Value assigned to increasing ln(consumption) by one unit for one person for one year" [note]
    C:T  entered values: C=1.44, D=1.44, E=1.44, F=1.44, G=1.44, H=1.44, I=1.44, J=1.44, K=1.44, L=1.44, M=1.44, N=1.44, O=1.44, P=1.44, Q=1.44, R=1.44, S=1.44, T=1.44  fmt 0.00
[46] B="Units of value per beneficiary"
    C:T  =C44*C45   <- as written in C46  fmt 0.00000
        values: C=0.0008629901645, D=0.001141238428, E=0.0006407745491, F=0.001155995152, G=0.0002539482423, H=0.0004652715958, I=0.0003515325812, J=0.0008927447534, K=0.0007435839026, L=0.0005795433565, M=0.0009570149773, N=0.0005055194807, O=0.0007985313195, P=0.0004918816728, Q=0.001164411139, R=0.0005705461801, S=0.001070832077, T=0.0008629901645
[47] A="Cognitive benefits in adults"
[48] B="Percent of population that is 15-64 years old, GBD 2019 population data"
    C,F:T  =(index('Population size data'!$A:$N,match(C1&"15-49 years",'Population size data'!$B:$B&'Population size data'!$F:$F,0),match("val",'Population size data'!$1:$1,0)) + index('Population size data'!$A:$N,match(C1&"50 to 54",'Population size data'!$B:$B&'Population size data'!$F:$F,0),match("val",'Population size data'!$1:$1,0)) + index('Population size data'!$A:$N,match(C1&"55 to 59",'Population size data'!$B:$B&'Population size data'!$F:$F,0),match("val",'Population size data'!$1:$1,0)) + index('Population size data'!$A:$N,match(C1&"60 to 64",'Population size data'!$B:$B&'Population size data'!…   <- as written in C48  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.6625343689, F=0.5768574596, G=0.68975376, H=0.6243674492, I=0.5884985311, J=0.5353525028, K=0.5435306951, L=0.5123711815, M=0.5433748408, N=0.5850029527, O=0.507819096, P=0.5800193882, Q=0.5514461093, R=0.5684389244, S=0.536347642, T=0.6625343689
    D  =sum('State-level GBD 2019 data'!I104:I107)/'State-level GBD 2019 data'!I102   <- as written in D48  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.6428060341
    E  =sum('State-level GBD 2019 data'!I110:I113)/'State-level GBD 2019 data'!I108   <- as written in E48  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.6870389688
[49] B="Proportion of working-age adults that have anemia, GBD 2019"
    C,F:T  =(index('GBD 2019 data'!$A$1:$K$721,match("Prevalence"&C1&"15-49 years"&"All causes"&"Number",'GBD 2019 data'!$A:$A&'GBD 2019 data'!$B:$B&'GBD 2019 data'!$D:$D&'GBD 2019 data'!$E:$E&'GBD 2019 data'!$G:$G,0),match("val",'GBD 2019 data'!$1:$1,0)) + index('GBD 2019 data'!$A$1:$K$721,match("Prevalence"&C1&"50-54 years"&"All causes"&"Number",'GBD 2019 data'!$A:$A&'GBD 2019 data'!$B:$B&'GBD 2019 data'!$D:$D&'GBD 2019 data'!$E:$E&'GBD 2019 data'!$G:$G,0),match("val",'GBD 2019 data'!$1:$1,0)) + index('GBD 2019 data'!$A$1:$K$721,match("Prevalence"&C1&"55-59 years"&"All causes"&"Number",'GBD 2019 data'!$…   <- as written in C49  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.3829491255, F=0.3582905004, G=0.2135055783, H=0.1719854611, I=0.212622079, J=0.3736093463, K=0.1690856554, L=0.2240033418, M=0.3368221926, N=0.1970131694, O=0.340439743, P=0.224067452, Q=0.4460344637, R=0.235819836, S=0.3452041344, T=0.3829491255
    D  =(index('State-level GBD 2019 data'!$A$1:$L$97,match("All causes"&"15 to 49"&D1&"Prevalence"&"Number",'State-level GBD 2019 data'!$B$1:$B$97&'State-level GBD 2019 data'!$D$1:$D$97&'State-level GBD 2019 data'!$E$1:$E$97&'State-level GBD 2019 data'!$F$1:$F$97&'State-level GBD 2019 data'!$G$1:$G$97,0),match("Value",'State-level GBD 2019 data'!$A$1:$L$1,0)) + index('State-level GBD 2019 data'!$A$1:$L$97,match("All causes"&"50 to 54"&D1&"Prevalence"&"Number",'State-level GBD 2019 data'!$B$1:$B$97&'State-level GBD 2019 data'!$D$1:$D$97&'State-level GBD 2019 data'!$E$1:$E$97&'State-level GBD 2019 data…   <- as written in D49  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.4177768255
    E  =(index('State-level GBD 2019 data'!$A$1:$L$97,match("All causes"&"15 to 49"&E1&"Prevalence"&"Number",'State-level GBD 2019 data'!$B$1:$B$97&'State-level GBD 2019 data'!$D$1:$D$97&'State-level GBD 2019 data'!$E$1:$E$97&'State-level GBD 2019 data'!$F$1:$F$97&'State-level GBD 2019 data'!$G$1:$G$97,0),match("Value",'State-level GBD 2019 data'!$A$1:$L$1,0)) + index('State-level GBD 2019 data'!$A$1:$L$97,match("All causes"&"50 to 54"&E1&"Prevalence"&"Number",'State-level GBD 2019 data'!$B$1:$B$97&'State-level GBD 2019 data'!$D$1:$D$97&'State-level GBD 2019 data'!$E$1:$E$97&'State-level GBD 2019 data…   <- as written in E49  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.327855264
[50] B="Increase in IQ from iron supplementation in adults with anemia (standard deviations)" [note]
    C:T  entered values: C=0.35, D=0.35, E=0.35, F=0.35, G=0.35, H=0.35, I=0.35, J=0.35, K=0.35, L=0.35, M=0.35, N=0.35, O=0.35, P=0.35, Q=0.35, R=0.35, S=0.35, T=0.35
[51] B="Internal validity adjustment for IQ in adults" [note]
    C:T  entered values: C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85, M=0.85, N=0.85, O=0.85, P=0.85, Q=0.85, R=0.85, S=0.85, T=0.85  fmt 0%
[52] B="External validity adjustment for IQ in adults" [note]
    C:T  entered values: C=0.6, D=0.6, E=0.6, F=0.6, G=0.6, H=0.6, I=0.6, J=0.6, K=0.6, L=0.6, M=0.6, N=0.6, O=0.6, P=0.6, Q=0.6, R=0.6, S=0.6, T=0.6  fmt 0%
[53] B="Adjustment for lower effectiveness of iron fortification vs. supplementation" [note]
    C:T  =(1-C12)/(1-C31)   <- as written in C53  fmt 0.0%
        values: C=0.621, D=0.621, E=0.621, F=0.621, G=0.621, H=0.621, I=0.621, J=0.621, K=0.621, L=0.621, M=0.621, N=0.621, O=0.621, P=0.621, Q=0.621, R=0.621, S=0.621, T=0.621
[54] B="IQ points per standard deviation" [note]
    C:T  entered values: C=15, D=15, E=15, F=15, G=15, H=15, I=15, J=15, K=15, L=15, M=15, N=15, O=15, P=15, Q=15, R=15, S=15, T=15
[55] B="Increase in IQ from iron fortification in average adult (points)"
    C:T  =C48*C49*C50*C51*C52*C53*C54*C16   <- as written in C55  fmt 0.00
        values: C=0.4218621619, D=0.456911829, E=0.3757287034, F=0.3548647943, G=0.2470764475, H=0.1603440646, I=0.1331601894, J=0.2218125046, K=0.1199880496, L=0.09958955455, M=0.2096120128, N=0.150740215, O=0.1658008434, P=0.152400238, Q=0.2881097854, R=0.1714595146, S=0.1929551997, T=0.4218621619
[56] B="Percentage increase in wages/consumption for every 1 point increase in IQ" [note]
    C:T  entered values: C=0.0067, D=0.0067, E=0.0067, F=0.0067, G=0.0067, H=0.0067, I=0.0067, J=0.0067, K=0.0067, L=0.0067, M=0.0067, N=0.0067, O=0.0067, P=0.0067, Q=0.0067, R=0.0067, S=0.0067, T=0.0067  fmt 0.0%
[57] B="Multiplier for resource sharing" [note]
    C:T  entered values: C=2, D=2, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2, M=2, N=2, O=2, P=2, Q=2, R=2, S=2, T=2
[58] B="Percentage increase in consumption from iron fortification in average adult"
    C:T  =C55*C56*C57   <- as written in C58  fmt 0.00%
        values: C=0.00565295297, D=0.006122618509, E=0.005034764625, F=0.004755188243, G=0.003310824397, H=0.002148610466, I=0.001784346538, J=0.002972287562, K=0.001607839864, L=0.001334500031, M=0.002808800971, N=0.002019918882, O=0.002221731301, P=0.002042163189, Q=0.003860671125, R=0.002297557495, S=0.002585599676, T=0.00565295297
[59] B="Increase in annual ln(consumption)"
    C:T  =LN(1+C58)-LN(1)   <- as written in C59  fmt 0.0000
        values: C=0.005637034992, D=0.006103951436, E=0.00502213258, F=0.004743918049, G=0.003305355685, H=0.002146305504, I=0.001782756483, J=0.002967879049, K=0.001606548674, L=0.001333610377, M=0.002804863661, N=0.002017881588, O=0.002219266906, P=0.002040080808, Q=0.003853237859, R=0.002294922146, S=0.002582262764, T=0.005637034992
[60] B="Value assigned to increasing ln(consumption) by one unit for one person for one year" [note]
    C:T  entered values: C=1.44, D=1.44, E=1.44, F=1.44, G=1.44, H=1.44, I=1.44, J=1.44, K=1.44, L=1.44, M=1.44, N=1.44, O=1.44, P=1.44, Q=1.44, R=1.44, S=1.44, T=1.44  fmt 0.00
[61] B="Units of value per beneficiary"
    C:T  =C59*C60   <- as written in C61  fmt 0.000
        values: C=0.008117330389, D=0.008789690067, E=0.007231870915, F=0.006831241991, G=0.004759712187, H=0.003090679925, I=0.002567169335, J=0.00427374583, K=0.00231343009, L=0.001920398943, M=0.004039003671, N=0.002905749487, O=0.003195744344, P=0.002937716364, Q=0.005548662518, R=0.00330468789, S=0.00371845838, T=0.008117330389
[62] A="Cost-effectiveness"
[63] B="Annual cost per person" [note]
    C:T  entered values: C=0.45, D=0.45, E=0.45, F=0.45, G=0.45, H=0.45, I=0.45, J=0.45, K=0.45, L=0.45, M=0.45, N=0.45, O=0.45, P=0.45, Q=0.45, R=0.45, S=0.45, T=0.45  fmt "$"#,##0.00
[64] B="Units of value per dollar"
    C:T  =sum(C19,C46,C61)/C63   <- as written in C64  fmt #,##0.000
        values: C=0.03978653737, D=0.0479611956, E=0.03213881985, F=0.03689622283, G=0.01796070143, H=0.01307326199, I=0.01151243886, J=0.02138030418, K=0.01461826357, L=0.01134894399, M=0.02152821808, N=0.01298130483, O=0.01829788397, P=0.01379227064, Q=0.03019353997, R=0.0152845356, S=0.02247936835, T=0.03978653737
[65] B="Cost-effectiveness, in multiples of cash transfers from GiveDirectly" [note]
    C:T  =C64/0.00335   <- as written in C65  fmt 0.0
        values: C=11.87657832, D=14.3167748, E=9.593677566, F=11.01379786, G=5.361403411, H=3.902466266, I=3.436548912, J=6.382180352, K=4.363660768, L=3.387744474, M=6.426333754, N=3.875016368, O=5.462054915, P=4.117095714, Q=9.012997005, R=4.562547941, S=6.71025921, T=11.87657832
[67] B="Percentage of benefits from:"
[68] B="Averted anemia YLDs"
    C:T  =C19/sum(C$19,C$46,C$61)   <- as written in C68  fmt 0%
        values: C=0.4984165696, D=0.5398628054, E=0.4556499653, F=0.518936777, G=0.3796752501, H=0.3955514319, I=0.4366090157, J=0.4630062281, K=0.5352823956, L=0.5104894923, M=0.4842924935, N=0.4160373087, O=0.5149073981, P=0.4474202858, Q=0.5059227412, R=0.4365788081, S=0.5265495224, T=0.4984165696
[69] B="Cognitive benefits in children"
    C:T  =C46/sum(C$19,C$46,C$61)   <- as written in C69  fmt 0%
        values: C=0.04820112651, D=0.05287786021, E=0.04430602771, F=0.06962442, G=0.03142023321, H=0.07908790325, I=0.06785560588, J=0.09278994411, K=0.1130372745, L=0.1134796442, M=0.09878662237, N=0.0865380359, O=0.09697919425, P=0.07925238798, Q=0.08569979911, R=0.08295184316, S=0.1058582608, T=0.04820112651
[70] B="Cognitive benefits in adults"
    C:T  =C61/sum(C$19,C$46,C$61)   <- as written in C70  fmt 0%
        values: C=0.4533823039, D=0.4072593344, E=0.500044007, F=0.411438803, G=0.5889045166, H=0.5253606649, I=0.4955353785, J=0.4442038278, K=0.3516803299, L=0.3760308635, M=0.4169208841, N=0.4974246554, O=0.3881134077, P=0.4733273263, Q=0.4083774597, R=0.4804693487, S=0.3675922168, T=0.4533823039
[72] A="Supplemental adjustments"
[73] B="Change in cost-effectiveness due to folic acid fortification"
    C:E  entered values: C=0, D=0, E=0  fmt 0%
    F:T  entered values: F=0.075, G=0.075, H=0.075, I=0.075, J=0.075, K=0.075, L=0.075, M=0.075, N=0.075, O=0.075, P=0.075, Q=0.075, R=0.075, S=0.075, T=0  fmt 0.00%
[74] B="Change in cost-effectiveness due to reaching wealthier populations with lower rates of anemia"
    F  entered values: F=-0.075  fmt 0.00%
[75] B="Cost-effectiveness, in multiples of cash transfers from GiveDirectly, after supplemental adjustments"
    C:T  =C65*(1+sum(C73:C74))   <- as written in C75  fmt 0.0
        values: C=11.87657832, D=14.3167748, E=9.593677566, F=11.01379786, G=5.763508667, H=4.195151236, I=3.694290081, J=6.860843878, K=4.690935325, L=3.641825309, M=6.908308786, N=4.165642596, O=5.871709034, P=4.425877893, Q=9.68897178, R=4.904739037, S=7.213528651, T=11.87657832
```
