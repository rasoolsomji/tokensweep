# 4. Tree Survival Rates (2020)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="General: 1) OAF produced and distributed tree seedlings in 128 Kebeles in 8 woredas in 2020 tree planting season 2) the distribution model was: gesho seedlings on sale, grevillea seedlings on a subsidized selling price and decurrens and wanza were for free 3) 3-4 Treatment and 3-4 Control kebeles per woreda were selected for tree adoption study 4) households who planted either one or more of the 4…"
[3] B="Results"
[4] B="Table 1 - Overall survival rates by species" | I="Table 2 - Survival rates by species and by woreda"
[5] B="Tree Species" | C="2020 Survival Rate Study Sample Size" | D="2020 Survival Rates (~12 months)" | E="2019 Survival Rates (~15 months)" | F="Increase from 2019" | I="Woreda" | J="Banja" | K="Burie Zuriya" | L="Jabi Tehnan" | M="Quarit" | N="Gonji" | O="Bibugn" | P="Hulet Eju Enesie" | Q="Goncha Siso Enesie"
[6] B="Decurrens" | I="Decurrens (Obs)" | J="28.8% (75)" | K="23.0% (35)" | L="32.0% (69)" | M="33.5% (62)" | N="56.9% (48)" | O="8.8% (61)" | P="35.6% (40)" | Q="52.6% (135)"
    C  entered values: C=525
    D  entered values: D=0.3626421  fmt 0.0%
    E  entered values: E=0.42  fmt 0%
    F  =D6-E6   <- as written in F6  fmt 0.0%
        values: F=-0.0573579
[7] B="Grevillea" | I="Grevillea (Obs)" | J="53.7% (70)" | K="59.8% (66)" | L="67.1% (108)" | M="64.9% (77)" | N="62.0% (83)" | O="6.9% (66)" | P="57.5% (58)" | Q="47.1% (115)"
    C  entered values: C=643
    D  entered values: D=0.5335217  fmt 0.0%
    E  entered values: E=0.5  fmt 0%
    F  =D7-E7   <- as written in F7  fmt 0.0%
        values: F=0.0335217
[8] B="Gesho" | I="Gesho (Obs)" | J="54.9% (113)" | K="57.1% (86)" | L="58.5% (182)" | M="70.4% (153)" | N="65.9% (118)" | O="56.8% (119)" | P="54.4% (112)" | Q="50.8% (189)"
    C  entered values: C=1072
    D  entered values: D=0.585511  fmt 0.0%
    E  entered values: E=0.58  fmt 0%
    F  =D8-E8   <- as written in F8  fmt 0.0%
        values: F=0.005511
[9] B="Wanza" | I="Wanza (Obs)" | J="NA" | K="27.1% (45)" | L="28.8% (70)" | M="26.9% (38)" | N="65.1% (28)" | O="NA" | P="20.7% (26)" | Q="35.0% (141)"
    C  entered values: C=349
    D  entered values: D=0.3309658  fmt 0.0%
    E  entered values: E=0.25  fmt 0%
    F  =D9-E9   <- as written in F9  fmt 0.0%
        values: F=0.0809658
[11] J="Banja" | K="Burie Zuriya" | L="Jabi Tehnan" | M="Quarit" | N="Gonji" | O="Bibugn" | P="Hulet Eju Enesie" | Q="Goncha Siso Enesie"
[12] B="Table 3 - Tree survival rate difference between treatment groups for each species" | I="Decurrens"
    J:Q  entered values: J=28.8, K=23, L=32, M=33.5, N=56.9, O=8.8, P=35.6, Q=52.6
[13] B="Treatment Group" | C="Species>>" | D="Decurrens" | E="Grevillea" | F="Gesho" | G="Wanza" | I="Grevillea"
    J:Q  entered values: J=53.7, K=59.8, L=67.1, M=64.9, N=62, O=6.9, P=57.5, Q=47.1
[14] B="Control" | C="sample" | I="Gesho"
    D:G,J:Q  entered values: D=96, E=40, F=402, G=54, J=54.9, K=57.1, L=58.5, M=70.4, N=65.9, O=56.8, P=54.4, Q=50.8
    H  EMPTY (no value, no formula)
[15] C="mean" | I="Wanza"
    D:G  entered values: D=0.378, E=0.534, F=0.582, G=0.317  fmt 0.0%
    K:N,P:Q  entered values: K=27.1, L=28.8, M=26.9, N=65.1, P=20.7, Q=35
    H,J,O  EMPTY (no value, no formula)
[16] B="Treatment" | C="sample"
    D:G  entered values: D=429, E=603, F=670, G=295
[17] C="mean"
    D:G  entered values: D=0.359, E=0.534, F=0.588, G=0.334  fmt 0.0%
[18] B="Overall" | C="sample"
    D:G  entered values: D=525, E=643, F=1072, G=349
[19] C="mean"
    D:G  entered values: D=0.363, E=0.534, F=0.586, G=0.331  fmt 0.0%
[20] B="TvC" | C="difference"
    D,F:G  entered values: D=-0.0183, F=0.0063, G=0.017  fmt 0.00%
    E  entered values: E=0  fmt 0%
[21] C="Significance" | D:G="NS"
[22] D="NS=statistically not significant"
[25] B="Table 4 - Survival rate difference by woreda for each tree species"
[26] B="Woreda" | C="Species>>" | D="Grevillea" | E="Gesho" | F="Decurrens" | G="Wanza"
[27] B="Gonji vs Bibugn" | C="difference" | D="55.1%***" | E="9.1%(NS)" | F="48.1%***" | G="NA"
[28] B="Gonji vs Hulet Eju Enesie" | C="difference" | D="4.5%(NS)" | E="11.5%(NS)" | F="21.3%(NS)" | G="44.5%***"
[29] B="Gonji vs Goncha Siso Enesie" | C="difference" | D="14.9%(NS)" | E="15.1%(NS)" | F="4.3%(NS)" | G="30.2%***"
[30] B="Gonji vs Banja" | C="difference" | D="8.3%(NS)" | E="11.1%(NS)" | F="28.1%*" | G="65.1%***"
[31] B="Gonji vs Burie Zuriya" | C="difference" | D="2.2%(NS)" | E="8.8% (NS)" | F="34.0%**" | G="38.0%***"
[32] B="Gonji vs Jabi Tehnan" | C="difference" | D="-5.1%(NS)" | E="7.5%(NS)" | F="24.9%(NS)" | G="36.3%***"
[33] B="Gonji vs Quarit" | C="difference" | D="-2.9%(NS)" | E="-4.5%(NS)" | F="23.4%(NS)" | G="38.2%***"
[34] B="Hulet Eju Enesie vs Bibugn" | C="difference" | D="50.6%***" | E="-2.4%(NS)" | F="26.8%***" | G="NA"
[35] B="Hulet Eju Enesie vs Goncha Siso Enesie" | C="difference" | D="10.4%(NS)" | E="3.6%(NS)" | F="-17.0%***" | G="-14.3%***" | I="Table 5 - Major tree death causes as perceived by farmers"
[36] B="Hulet Eju Enesie vs Banja" | C="difference" | D="3.8%(NS)" | E="-0.5%(NS)" | F="6.7%(NS)" | G="20.7%***" | I="Causes" | J="%Response"
[37] B="Hulet Eju Enesie vs Burie Zuriya" | C="difference" | D="-2.3%(NS)" | E="-2.7%(NS)" | F="12.6%***" | G="-6.4%(NS)" | I="animal_damage"
    J  entered values: J=0.4659182  fmt 0.0%
[38] B="Hulet Eju Enesie vs Jabi Tehnan" | C="difference" | D="-9.6%(NS)" | E="-4.1%(NS)" | F="3.5%(NS)" | G="-8.1%*" | I="water_shortage"
    J  entered values: J=0.3817161  fmt 0.0%
[39] B="Hulet Eju Enesie vs Quarit" | C="difference" | D="-7.4%(NS)" | E="-16.1%***" | F="2.0%(NS)" | G="-6.3%(NS)" | I="pests"
    J  entered values: J=0.137931  fmt 0.0%
[40] B="Bibugn vs Goncha Siso Enesie" | C="difference" | D="-40.2%***" | E="5.96%(NS)" | F="-43.8%***" | G="NA" | I="desease"
    J  entered values: J=0.149158  fmt 0.0%
[41] B="Bibugn vs Banja" | C="difference" | D="-46.8%***" | E="1.9%(NS)" | F="-20.1%***" | G="NA" | I="poor_planting_site"
    J  entered values: J=0.2750601  fmt 0.0%
[42] B="Bibugn vs Burie Zuriya" | C="difference" | D="-52.9%***" | E="-0.3%(NS)" | F="-14.2%***" | G="NA" | I="poor_planting_practice"
    J  entered values: J=0.0417001  fmt 0.0%
[43] B="Bibugn vs Jabi Tehnan" | C="difference" | D="-60.2%***" | E="1.7%(NS)" | F="-23.3%***" | G="NA" | I="weed_competition"
    J  entered values: J=0.0858059  fmt 0.0%
[44] B="Bibign vs Quarit" | C="difference" | D="-58.0%***" | E="-13.7%***" | F="-24.8%***" | G="NA" | I="poor_seedling_quality"
    J  entered values: J=0.0777867  fmt 0.0%
[45] B="Goncha Siso Enesie vs Banja" | C="difference" | D="-6.6%(NS)" | E="-4.0%(NS)" | F="23.7%***" | G="35.0%***" | I="frost"
    J  entered values: J=0.0930233  fmt 0.0%
[46] B="Goncha Siso Enesie vs Burie Zuriya" | C="difference" | D="-12.7%**" | E="-6.3%(NS)" | F="29.6%***" | G="7.9%(NS)" | I="farmer_remove"
    J  entered values: J=0.0673617  fmt 0.0%
[47] B="Goncha Siso Enesie vs Jabi Tehnan" | C="difference" | D="-20.0%***" | E="-7.6%(NS)" | F="20.5%***" | G="6.1%*" | I="dnk"
    J  entered values: J=0.2630313  fmt 0.0%
[48] B="Goncha Siso Enesie vs Quarit" | C="difference" | D="-17.8%***" | E="-19.6%***" | F="19.0%***" | G="8.0%(NS)" | I="other"
    J  entered values: J=0.042502  fmt 0.0%
[49] B="Banja vs Burie Zuriya" | C="difference" | D="-6.1%(NS)" | E="-2.2%(NS)" | F="5.9%(NS)" | G="-27.1%***"
[50] B="Banja vs Jabi Tehnan" | C="difference" | D="-13.4%**" | E="-3.6%(NS)" | F="-3.2%(NS)" | G="-28.8%***"
[51] B="Banja vs Quarit" | C="difference" | D="-11.2%(NS)" | E="-15.6%***" | F="-4.7%(NS)" | G="-26.9%***"
[52] B="Burie Zuriya vs Jabi Tehnan" | C="difference" | D="-7.3%(NS)" | E="-1.3%(NS)" | F="-9.1%*" | G="-1.7%(NS)"
[53] B="Burie Zuriya vs Quarit" | C="difference" | D="-5.1%(NS)" | E="-13.3%***" | F="-10.6%*" | G="0.18(NS)"
[54] B="Jabi Tehnan vs Quarit" | C="difference" | D="2.1%(NS)" | E="-12.0%**" | F="-1.5%(NS)" | G="1.9%(NS)"
[55] C="Significance level: *** (p<0.01), ** (p<0.05), *(p<0.1); NS = statistically not significant"
[58] B="Table 6 - Effects of some tree management practices and planting site selections on the tree survival rates"
[59] B="Factor" | C="Decurrens" | F="Grevillea" | I="Gesho" | L="Wanza"
[60] C="Observation" | D="Mean" | E="Effect on Surv Rate" | F="Observation" | G="Mean" | H="Effect on Surv Rate" | I="Observation" | J="Mean" | K="Effect on Surv Rate" | L="Observation" | M="Mean" | N="Effect on Surv Rate"
[61] B="plot fenced" | E="1.9% (NS)" | H="-1.5% (NS)" | K="1.1% (NS)" | N="-1.1% (NS)"
    C,F,I,L  entered values: C=524, F=643, I=1072, L=349
    D,G,J,M  entered values: D=0.3835878, G=0.3965785, J=0.4449627, M=0.3753582  fmt 0.0%
[62] B="plot weeded" | E="1.8% (NS)" | H="7.0%***" | K="6.8%***" | N="4.6% (NS)"
    C,F,I,L  entered values: C=524, F=643, I=1072, L=349
    D,G,J,M  entered values: D=0.4141221, G=0.4510109, J=0.4962687, M=0.4126074  fmt 0.0%
[63] B="plot watered" | E="-1.5% (NS)" | H="-0.3% (NS)" | K="1.1% (NS)" | N="-4.6% (NS)"
    C,F,I,L  entered values: C=333, F=505, I=958, L=201
    D,G,J,M  entered values: D=0.9129129, G=0.8594059, J=0.5626305, M=0.8756219  fmt 0.0%
[64] B="no termites" | E="-5.7% (NS)" | H="6.4% (NS)" | K="5.5% (NS)" | N="-0.3% (NS)"
    C,F,I,L  entered values: C=524, F=643, I=1072, L=349
    D,G,J,M  entered values: D=0.9064885, G=0.9300156, J=0.9272388, M=0.8825215  fmt 0.0%
[65] B="no pest attack" | E="-8.8% (NS)" | H="2.5% (NS)" | K="-6.2%*" | N="1.2% ((NS)"
    C,F,I,L  entered values: C=524, F=643, I=1072, L=349
    D,G,J,M  entered values: D=0.898855, G=0.9160187, J=0.9281716, M=0.9255014  fmt 0.0%
[66] B="plot not gully" | E="1.0% (NS)" | H="10.4%**" | K="6.9%**" | N="7.0% ((NS)"
    C,F,I,L  entered values: C=524, F=643, I=1072, L=349
    D,G,J,M  entered values: D=0.8473282, G=0.8880249, J=0.9244403, M=0.8853868  fmt 0.0%
[67] B="plot not on roadside" | E="13.8%***" | H="6.0%**" | K="0.3% (NS)" | N="9.1%**"
    C,F,I,L  entered values: C=524, F=643, I=1072, L=349
    D,G,J,M  entered values: D=0.5496183, G=0.6189736, J=0.6781716, M=0.5959885  fmt 0.0%
[68] C="*** statistically significant @99% CL" | E="** statistically significant @95% CL" | G="* statistically significant @90% CL" | I="NS=statistically not significant"
[71] L="Tree Death Causes" | M="%Response"
[72] A="Group" | B="Woreda>>" | C="Banja" | D="Burie Zuriya" | E="Jabi Tehnan" | F="Quarit" | G="Gonji" | H="Bibugn" | I="Hulet Eju Enesie" | J="Goncha Siso Enesie" | L="woreda>>" | M="Overall" | N="Banja" | O="Bibugn" | P="Burie Zuriya" | Q="GSE" | R="Gonji" | S="HEE" | T="Jabi" | U="Quarit"
[73] A="Control" | B="Decurrens (Obs)" | C="31.9% (47)" | D="NA" | E="60% (1)" | F="14.3% (1)" | G="39.6% (6)" | H="0% (1)" | I="56.9% (5)" | J="43.7% (35)" | L="animal_damage"
    M:U  entered values: M=0.4659182, N=0.2933333, O=0.4604317, P=0.5789474, Q=0.5168067, R=0.56, S=0.5522388, T=0.5876289, U=0.2151163  fmt 0.0%
[74] A="Treatment" | B="Decurrens (Obs)" | C="23.6% (28)" | D="23.0% (35)" | E="31.6% (68)" | F="33.8% (61)" | G="59.4% (42)" | H="8.9% (60)" | I="32.5% (35)" | J="55.7% (100)" | L="water_shortage"
    M:U  entered values: M=0.3817161, N=0.1333333, O=0.3741007, P=0.3789474, Q=0.487395, R=0.44, S=0.3731343, T=0.5051546, U=0.2848837  fmt 0.0%
[75] A="Control" | B="Grevillea (Obs)" | C="0% (1)" | D="63.9% (3)" | E="56.3% (11)" | F="60% (1)" | G="47.9% (15)" | H="NA" | I="100% (2)" | J="49.4% (7)" | L="pests"
    M:U  entered values: M=0.137931, N=0.2266667, O=0.1510791, P=0.0736842, Q=0.1470588, R=0.2, S=0.1119403, T=0.056701, U=0.1395349  fmt 0.0%
[76] A="Treatment" | B="Grevillea (Obs)" | C="54.4% (69)" | D="59.6% (63)" | E="68.3% (97)" | F="65% (76)" | G="65.1% (68)" | H="6.9% (66)" | I="56% (56)" | J="47% (108)" | L="desease"
    M:U  entered values: M=0.149158, N=0.6, O=0.1007194, P=0, Q=0.092437, R=0.152, S=0.0373134, T=0.1134021, U=0.0813953  fmt 0.0%
[77] A="Control" | B="Gesho (Obs)" | C="53.6% (31)" | D="52.8% (27)" | E="59.8% (67)" | F="71.2% (68)" | G="53.3% (38)" | H="65.8% (45)" | I="60.1% (42)" | J="46.8% (84)" | L="poor_planting_site"
    M:U  entered values: M=0.2750601, N=0.2933333, O=0.4532374, P=0.3052632, Q=0.3319328, R=0.176, S=0.2761194, T=0.128866, U=0.255814  fmt 0.0%
[78] A="Treatment" | B="Gesho (Obs)" | C="55.4% (82)" | D="59.1% (59)" | E="57.7% (115)" | F="69.9% (85)" | G="71.9% (80)" | H="51.3% (74)" | I="51% (70)" | J="54.1% (105)" | L="poor_planting_practice"
    M:U  entered values: M=0.0417001, N=0.0133333, O=0.1942446, P=0.0210526, Q=0.0252101, R=0.008, S=0.0597015, T=0.0257732, U=0.005814  fmt 0.0%
[79] A="Control" | B="Wanza (Obs)" | C="NA" | D="41.2% (8)" | E="24% (7)" | F="35.6% (3)" | G="100% (1)" | H="NA" | I="20% (4)" | J="29.9% (31)" | L="weed_competition"
    M:U  entered values: M=0.0858059, N=0.0333333, O=0.2446043, P=0.1578947, Q=0.1134454, R=0.008, S=0.0895522, T=0.056701, U=0.0116279  fmt 0.0%
[80] A="Treatment" | B="Wanza (Obs)" | C="0%(1)" | D="24.1% (37)" | E="29.3% (63)" | F="26.2% (35)" | G="63.8% (27)" | H="NA" | I="20.8% (22)" | J="36.4% (110)" | L="poor_seedling_quality"
    M:U  entered values: M=0.0777867, N=0.12, O=0.1151079, P=0.0421053, Q=0.1092437, R=0.128, S=0.0447761, T=0.0412371, U=0.0174419  fmt 0.0%
[81] L="frost"
    M:U  entered values: M=0.0930233, N=0.0866667, O=0.3021583, P=0, Q=0.2184874, R=0.016, S=0.0447761, T=0.0051546, U=0  fmt 0.0%
[82] L="farmer_remove"
    M:U  entered values: M=0.0673617, N=0.1466667, O=0.0359712, P=0.0526316, Q=0.0966387, R=0.024, S=0.1567164, T=0.0103093, U=0.0174419  fmt 0.0%
[83] L="doesn't know"
    M:U  entered values: M=0.2630313, N=0.4866667, O=0.057554, P=0.1789474, Q=0.2352941, R=0.152, S=0.2164179, T=0.1804124, U=0.5290698  fmt 0.0%
[84] L="other"
    M:U  entered values: M=0.042502, N=0.0333333, O=0, P=0.1263158, Q=0.0840336, R=0, S=0.0149254, T=0.0618557, U=0.0116279  fmt 0.0%
```
