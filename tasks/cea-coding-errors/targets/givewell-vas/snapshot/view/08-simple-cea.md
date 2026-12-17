# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Helen Keller International" | P="Helen Keller International" | X="Helen Keller International" | AL="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Madagascar" | O="Mali" | P="Niger" | Q:AK="Nigeria" | AL="Angola" | AM="Chad" | AN="Togo" | AO="Uganda"
[3] F="unit" | G="type" | H="All locations" | Q="Adamawa" | R="Akwa Ibom" | S="Anambra" | T="Benue" | U="Delta" | V="Ebonyi" | W="Edo" | X="Ekiti" | Y="Imo" | Z="Kogi" | AA="Nasarawa" | AB="Ogun" | AC="Osun" | AD="Rivers" | AE="Taraba" | AF="Kaduna" | AG="Niger" | AH="Plateau" | AI="Sokoto" | AJ="Kebbi" | AK="FCT (Abuja)"
[4] A="Simple CEA"
[6] C="Grant"
[7] E="Grant size" | F="$" | G="input" | AF:AK="-"
    H:AE,AL:AO  =Inputs!H8   <- as written in H7  fmt "$"#,##0
        values: H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AL=-, AM=-, AN=-, AO=-
[9] C="Under-five mortality benefits"
[10] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:AO  ='Main CEA'!I36   <- as written in I10  fmt "$"#,##0.00
        values: I=2.342461127, J=1.726098382, K=1.221941977, L=0.7726989139, M=2.041753339, N=1.177144295, O=1.238651587, P=0.6131335083, Q=1.060714923, R=1.022, S=0.9858121425, T=1.102435308, U=0.9858121425, V=1.333260235, W=0.9858121425, X=1.3104, Y=0.9858121425, Z=0.9858121425, AA=0.7844320475, AB=0.9858121425, AC=0.9858121425, AD=0.9858121425, AE=1.193538285, AF=0.8215229835, AG=0.9036697511, AH=0.9908776309, AI=1.012276181, AJ=1.040016799, AK=0.8337080659, AL=2.136372, AM=1.358, AN=1.5253, AO=1.424248
[11] E="Number of people under age five reached" | F="#" | G="calc" | H="-"
    I:AO  =IF(I7="-",$H7/I10,I7/I10)   <- as written in I11  fmt #,##0
        values: I=426901.4279, J=579341.2534, K=818369.4636, L=1294165.143, M=489775.1265, N=849513.5258, O=807329.527, P=1630966.154, Q=942760.3766, R=978473.5812, S=1014392.05, T=907082.7039, U=1014392.05, V=750041.1199, W=1014392.05, X=763125.7631, Y=1014392.05, Z=1014392.05, AA=1274807.682, AB=1014392.05, AC=1014392.05, AD=1014392.05, AE=837844.9294, AF=1217251.398, AG=1106598.953, AH=1009206.353, AI=987872.6959, AJ=961522.9298, AK=1199460.628, AL=468083.2739, AM=736377.025, AN=655608.7327, AO=702124.9108
[12] E="Proportion of reached children who would have received VAS in the absence of the program" | F="%" | G="input"
    H:AO  ='Main CEA'!H42   <- as written in H12  fmt 0%
        values: H=-, I=0.29, J=0.225, K=0.4, L=0.2, M=0.183, N=0.33, O=0.214, P=0.15, Q=0.4566666667, R=0.4566666667, S=0.4566666667, T=0.4566666667, U=0.4566666667, V=0.4566666667, W=0.4566666667, X=0.4566666667, Y=0.4566666667, Z=0.4566666667, AA=0.4566666667, AB=0.4566666667, AC=0.4566666667, AD=0.4566666667, AE=0.4566666667, AF=0.43, AG=0.4, AH=0.53, AI=0.38, AJ=0.43, AK=0.57, AL=0.3, AM=0.1, AN=0.3, AO=0.3
[13] E="Number of additional children receiving VAS as a result of the program" | F="#" | G="calc" | H="-"
    I:AO  =I11*(1-I12)   <- as written in I13  fmt #,##0
        values: I=303100.0138, J=448989.4714, K=491021.6782, L=1035332.114, M=400146.2784, N=569174.0623, O=634561.0082, P=1386321.231, Q=512233.138, R=531637.3125, S=551153.0137, T=492848.2691, U=551153.0137, V=407522.3418, W=551153.0137, X=414631.6646, Y=551153.0137, Z=551153.0137, AA=692645.5071, AB=551153.0137, AC=551153.0137, AD=551153.0137, AE=455229.0783, AF=693833.2968, AG=663959.3715, AH=474326.9859, AI=612481.0714, AJ=548068.07, AK=515768.0699, AL=327658.2917, AM=662739.3225, AN=458926.1129, AO=491487.4376
[14] E="Mortality rate among people under age five" | F="%" | G="input" | H="-"
    I:AO  ='Main CEA'!I57   <- as written in I14  fmt 0.00%
        values: I=0.00791376435, J=0.007974420725, K=0.00698802485, L=0.008000689165, M=0.01103947453, N=0.005591435732, O=0.01138621406, P=0.01442794725, Q=0.01210388402, R=0.007993338797, S=0.004629411843, T=0.006080858391, U=0.006561213236, V=0.00635968719, W=0.007498221637, X=0.007226249914, Y=0.006281948408, Z=0.008188802422, AA=0.008434111352, AB=0.00499969501, AC=0.004522278355, AD=0.007729537902, AE=0.01409077888, AF=0.01429055947, AG=0.01084378712, AH=0.007079305796, AI=0.02430520116, AJ=0.02340190862, AK=0.005400079258, AL=0.006413465607, AM=0.01488034682, AN=0.006299539017, AO=0.006435961068
[15] E="Effect of VAS on under-five mortality" | F="%" | G="input"
    H  ='Main CEA'!H$58   <- as written in H15  (pattern 1 of 2 in this row)
        values: H=-
    I:AO  ='Main CEA'!I54   <- as written in I15  (pattern 2 of 2 in this row)  fmt 0.0%
        values: I=0.07838157426, J=0.05093724878, K=0.03391123072, L=0.0821653677, M=0.05485420005, N=0.08065721292, O=0.06329668544, P=0.1110232225, Q=0.02726701094, R=0.01754106198, S=0.0130458543, T=0.02398057193, U=0.0134660865, V=0.02939214414, W=0.01380618035, X=0.01785371815, Y=0.01813652892, Z=0.01778952351, AA=0.02657552733, AB=0.01665257754, AC=0.01441990987, AD=0.01985309291, AE=0.0368544287, AF=0.02288632376, AG=0.02966275758, AH=0.0246719308, AI=0.05443664709, AJ=0.04209138069, AK=0.01785699591, AL=0.04918792297, AM=0.09304017585, AN=0.05033091586, AO=0.04692281792
[16] E="Number of deaths averted among people under age five" | F="#" | G="calc" | H="-"
    I:AO  =I13*I14*I15   <- as written in I16  fmt #,##0
        values: I=188.0109102, J=182.3773018, K=116.3586459, L=680.606177, M=242.3131982, N=256.6915954, O=457.3342165, P=2220.660916, Q=169.0557539, R=74.54174545, S=33.28668366, T=71.86834803, U=48.69649897, V=76.17604957, W=57.05635216, X=53.4938822, Y=62.79437245, Z=80.2891564, AA=155.2502267, AB=45.88779225, AC=35.94115447, AD=84.57731477, AE=236.4039227, AF=226.9239876, AG=213.566933, AH=82.84601905, AI=810.3698213, AJ=539.8572674, AK=49.73509888, AL=103.3647401, AM=917.5427661, AN=145.507833, AO=148.4259768
[18] C="Initial cost-effectiveness estimate"
[19] E="Cost per under-five death averted" | F="$" | G="calc" | H="-"
    I:AO  =IF(I7="-",$H7/I16,I7/I16)   <- as written in I19  fmt "$"#,##0
        values: I=5318.840267, J=5483.138472, K=8594.118574, L=1469.278467, M=4126.890353, N=3895.725524, O=2186.584699, P=450.3163868, Q=5915.20831, R=13415.30164, S=30042.04355, T=13914.33124, U=20535.35719, V=13127.48568, W=17526.53232, X=18693.72644, Y=15924.99393, Z=12454.98203, AA=6441.214428, AB=21792.28834, AC=27823.25762, AD=11823.5014, AE=4230.048252, AF=4406.761976, AG=4682.37281, AH=12070.58603, AI=1234.004492, AJ=1852.341462, AK=20106.52482, AL=9674.478926, AM=1089.867456, AN=6872.482252, AO=6737.365129
[20] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input"
    H:AO  ='Main CEA'!H$71   <- as written in H20  fmt 0
        values: H=118.73259, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-
[21] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AO  =IF(I7="-",((I16*$H20)/$H7)/'Main CEA'!$H$96,((I16*$H20)/I7)/'Main CEA'!$H$96)   <- as written in I21  fmt #,##0.0
        values: I=6.654649671, J=6.455247996, K=4.11851644, L=24.09006831, M=8.576680165, N=9.085603802, O=16.18735312, P=78.60033449, Q=5.983731558, R=2.638406469, S=1.178182788, T=2.543781517, U=1.723613488, V=2.696252694, W=2.019510648, X=1.893416957, Y=2.222607983, Z=2.841836187, AA=5.495084666, AB=1.624199261, AC=1.272137832, AD=2.993615632, AE=8.367521248, AF=8.031978768, AG=7.559205571, AH=2.932336388, AI=28.68305492, AJ=19.10825804, AK=1.760374751, AL=3.658596902, AM=32.4764433, AN=5.150252461, AO=5.253540213
[23] C="Adjustments for other benefits"
[24] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AO  ='Main CEA'!I90/'Main CEA'!I89   <- as written in I24  fmt 0%
        values: I=0.245176, J=0.245176, K=0.245176, L=0.245176, M=0.245176, N=0.245176, O=0.245176, P=0.245176, Q=0.245176, R=0.245176, S=0.245176, T=0.245176, U=0.245176, V=0.245176, W=0.245176, X=0.245176, Y=0.245176, Z=0.245176, AA=0.245176, AB=0.245176, AC=0.245176, AD=0.245176, AE=0.245176, AF=0.245176, AG=0.245176, AH=0.245176, AI=0.245176, AJ=0.245176, AK=0.245176, AL=0.245176, AM=0.245176, AN=0.245176, AO=0.245176
[26] C="Percentage of program impact coming from different benefits"
[27] E="Mortalities averted for people under age five" | F="%" | G="input" | H="-"
    I:AO  =1-I28   <- as written in I27  fmt 0%
        values: I=0.8030993209, J=0.8030993209, K=0.8030993209, L=0.8030993209, M=0.8030993209, N=0.8030993209, O=0.8030993209, P=0.8030993209, Q=0.8030993209, R=0.8030993209, S=0.8030993209, T=0.8030993209, U=0.8030993209, V=0.8030993209, W=0.8030993209, X=0.8030993209, Y=0.8030993209, Z=0.8030993209, AA=0.8030993209, AB=0.8030993209, AC=0.8030993209, AD=0.8030993209, AE=0.8030993209, AF=0.8030993209, AG=0.8030993209, AH=0.8030993209, AI=0.8030993209, AJ=0.8030993209, AK=0.8030993209, AL=0.8030993209, AM=0.8030993209, AN=0.8030993209, AO=0.8030993209
[28] E="Developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AO  =I24/(1*(1+I24))   <- as written in I28  fmt 0%
        values: I=0.1969006791, J=0.1969006791, K=0.1969006791, L=0.1969006791, M=0.1969006791, N=0.1969006791, O=0.1969006791, P=0.1969006791, Q=0.1969006791, R=0.1969006791, S=0.1969006791, T=0.1969006791, U=0.1969006791, V=0.1969006791, W=0.1969006791, X=0.1969006791, Y=0.1969006791, Z=0.1969006791, AA=0.1969006791, AB=0.1969006791, AC=0.1969006791, AD=0.1969006791, AE=0.1969006791, AF=0.1969006791, AG=0.1969006791, AH=0.1969006791, AI=0.1969006791, AJ=0.1969006791, AK=0.1969006791, AL=0.1969006791, AM=0.1969006791, AN=0.1969006791, AO=0.1969006791
[30] C="Additional adjustments"
[31] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AO  ='Main CEA'!I139   <- as written in I31  fmt 0%
        values: I=0.565, J=0.565, K=0.565, L=0.565, M=0.565, N=0.565, O=0.565, P=0.565, Q=0.565, R=0.565, S=0.565, T=0.565, U=0.565, V=0.565, W=0.565, X=0.565, Y=0.565, Z=0.565, AA=0.565, AB=0.565, AC=0.565, AD=0.565, AE=0.565, AF=0.565, AG=0.565, AH=0.565, AI=0.565, AJ=0.565, AK=0.565, AL=0.385, AM=0.385, AN=0.385, AO=0.385
[32] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AO  ='Main CEA'!I124   <- as written in I32  fmt 0%
        values: I=-0.04, J=-0.14, K=-0.09, L=-0.04, M=-0.07, N=-0.04, O=-0.12, P=-0.14, Q=-0.14, R=-0.14, S=-0.14, T=-0.14, U=-0.14, V=-0.14, W=-0.14, X=-0.14, Y=-0.14, Z=-0.14, AA=-0.14, AB=-0.14, AC=-0.14, AD=-0.14, AE=-0.14, AF=-0.14, AG=-0.14, AH=-0.14, AI=-0.14, AJ=-0.14, AK=-0.14, AL=-0.24, AM=-0.24, AN=-0.24, AO=-0.24
[33] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:AO  ='Main CEA'!I142   <- as written in I33  fmt 0%
        values: I=-0.01833780533, J=-0.03518310036, K=-0.06549112545, L=-0.01067378404, M=-0.02315151842, N=-0.02420126536, O=-0.01378466208, P=-0.004246113154, Q=-0.05351980769, R=-0.1137931762, S=-0.271815346, T=-0.1258945236, U=-0.1858004503, V=-0.1129104999, W=-0.15857711, X=-0.1526666188, Y=-0.1440866607, Z=-0.1056474168, AA=-0.06321315743, AB=-0.1971729515, AC=-0.2517401449, AD=-0.1069770477, AE=-0.03638296582, AF=-0.03737966207, AG=-0.03971748741, AH=-0.1023868385, AI=-0.01116506464, AJ=-0.01675967331, AK=-0.188136041, AL=-0.06669371383, AM=-0.003794598344, AN=-0.04737736968, AO=-0.04644590218
[34] E="Adjustment for funging" | F="%" | G="input"
    H  ='Main CEA'!H$145   <- as written in H34  (pattern 1 of 2 in this row)
        values: H=-
    I:AO  ='Main CEA'!I143   <- as written in I34  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.4312943169, J=-0.2182221413, K=-0.153989403, L=-0.3262977865, M=-0.243082613, N=-0.284714654, O=-0.3764015403, P=-0.3950269901, Q=-0.1673380867, R=-0.1569156105, S=-0.03411731776, T=-0.1231694547, U=-0.08661023924, V=-0.1275141675, W=-0.1032240205, X=-0.09677914294, Y=-0.11206721, Z=-0.1635789542, AA=-0.2053065202, AB=-0.07966986212, AC=-0.04636875334, AD=-0.1347143571, AE=-0.1766430087, AF=-0.2194229203, AG=-0.2175105468, AH=-0.1662461523, AI=-0.1931862167, AJ=-0.1897719551, AK=-0.1104874018, AL=-0.1636226123, AM=-0.6904205789, AN=-0.2624949456, AO=-0.3842303164
[36] C="Final cost-effectiveness estimate"
[37] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AO  =I21/I27*(1+I32)*(1+I31)*(1+SUM(I33:I34))   <- as written in I37  fmt #,##0.0
        values: I=6.851640881, J=8.076838564, K=5.700474683, L=29.88040629, M=11.40524853, N=11.7462976, O=16.9278126, P=79.13069972, Q=7.813260623, R=3.22467699, S=1.370433022, T=3.201299299, U=2.101695181, V=3.432218904, W=2.498406249, X=2.381616763, Y=2.770700045, Z=3.480370199, AA=6.736286817, AB=1.96840994, AC=1.496399104, AD=3.804394552, AE=11.03572213, AF=10.00392157, AG=9.409687367, AH=3.594120969, AI=38.24637745, AJ=25.40939075, AK=2.06918781, AL=3.690803672, AM=13.01602859, AN=4.658564093, AO=3.920175347
[38] E="Final cost per life saved" | F="$" | G="calc" | H="-"
    I:AO  =I19*('Main CEA'!I58/SUM('Main CEA'!I58))/(1+'Main CEA'!I166)   <- as written in I38  fmt "$"#,##0
        values: I=11001.99751, J=9333.074486, K=13223.76471, L=2522.781491, M=6609.390033, N=6417.489027, O=4453.129162, P=952.6231438, Q=9647.922881, R=23376.52303, S=55005.779, T=23547.23158, U=35867.11176, V=21962.97441, W=30171.92899, X=31651.49705, Y=27206.74729, Z=21659.11429, AA=11190.3988, AB=38295.75049, AC=50375.42174, AD=19814.38437, AE=6830.702608, AF=7535.218605, AG=8011.077626, AH=20973.62237, AI=1970.951002, AJ=2966.688052, AK=36430.59154, AL=18075.09639, AM=5125.344622, AN=14320.21344, AO=17017.51228
[40] A="25th percentile values (from Sensitivity analysis)"
[42] C="Under-five mortality benefits"
[43] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I  ='Sensitivity analysis'!F24   <- as written in I43  (pattern 1 of 33 in this row)  fmt "$"#,##0.00
        values: I=1.054107507
    J  ='Sensitivity analysis'!I24   <- as written in J43  (pattern 2 of 33 in this row)  fmt "$"#,##0.00
        values: J=0.7767442718
    K  ='Sensitivity analysis'!L24   <- as written in K43  (pattern 3 of 33 in this row)  fmt "$"#,##0.00
        values: K=0.5498738895
    L  ='Sensitivity analysis'!O24   <- as written in L43  (pattern 4 of 33 in this row)  fmt "$"#,##0.00
        values: L=0.502254294
    M  ='Sensitivity analysis'!R24   <- as written in M43  (pattern 5 of 33 in this row)  fmt "$"#,##0.00
        values: M=0.9187890026
    N  ='Sensitivity analysis'!U24   <- as written in N43  (pattern 6 of 33 in this row)  fmt "$"#,##0.00
        values: N=0.5297149325
    O  ='Sensitivity analysis'!X24   <- as written in O43  (pattern 7 of 33 in this row)  fmt "$"#,##0.00
        values: O=0.5573932143
    P  ='Sensitivity analysis'!AA24   <- as written in P43  (pattern 8 of 33 in this row)  fmt "$"#,##0.00
        values: P=0.4905068066
    Q  ='Sensitivity analysis'!AD24   <- as written in Q43  (pattern 9 of 33 in this row)  fmt "$"#,##0.00
        values: Q=0.5833932075
    R  ='Sensitivity analysis'!AG24   <- as written in R43  (pattern 10 of 33 in this row)  fmt "$"#,##0.00
        values: R=0.5621
    S  ='Sensitivity analysis'!AJ24   <- as written in S43  (pattern 11 of 33 in this row)  fmt "$"#,##0.00
        values: S=0.5421966784
    T  ='Sensitivity analysis'!AM24   <- as written in T43  (pattern 12 of 33 in this row)  fmt "$"#,##0.00
        values: T=0.6063394194
    U  ='Sensitivity analysis'!AP24   <- as written in U43  (pattern 13 of 33 in this row)  fmt "$"#,##0.00
        values: U=0.5421966784
    V  ='Sensitivity analysis'!AS24   <- as written in V43  (pattern 14 of 33 in this row)  fmt "$"#,##0.00
        values: V=0.7332931294
    W  ='Sensitivity analysis'!AV24   <- as written in W43  (pattern 15 of 33 in this row)  fmt "$"#,##0.00
        values: W=0.5421966784
    X  ='Sensitivity analysis'!AY24   <- as written in X43  (pattern 16 of 33 in this row)  fmt "$"#,##0.00
        values: X=0.72072
    Y  ='Sensitivity analysis'!BB24   <- as written in Y43  (pattern 17 of 33 in this row)  fmt "$"#,##0.00
        values: Y=0.5421966784
    Z  ='Sensitivity analysis'!BE24   <- as written in Z43  (pattern 18 of 33 in this row)  fmt "$"#,##0.00
        values: Z=0.5421966784
    AA  ='Sensitivity analysis'!BH24   <- as written in AA43  (pattern 19 of 33 in this row)  fmt "$"#,##0.00
        values: AA=0.5098808309
    AB  ='Sensitivity analysis'!BK24   <- as written in AB43  (pattern 20 of 33 in this row)  fmt "$"#,##0.00
        values: AB=0.5421966784
    AC  ='Sensitivity analysis'!BN24   <- as written in AC43  (pattern 21 of 33 in this row)  fmt "$"#,##0.00
        values: AC=0.5421966784
    AD  ='Sensitivity analysis'!BQ24   <- as written in AD43  (pattern 22 of 33 in this row)  fmt "$"#,##0.00
        values: AD=0.5421966784
    AE  ='Sensitivity analysis'!BT24   <- as written in AE43  (pattern 23 of 33 in this row)  fmt "$"#,##0.00
        values: AE=0.6564460567
    AF  ='Sensitivity analysis'!BW24   <- as written in AF43  (pattern 24 of 33 in this row)  fmt "$"#,##0.00
        values: AF=0.4929137901
    AG  ='Sensitivity analysis'!BZ24   <- as written in AG43  (pattern 25 of 33 in this row)  fmt "$"#,##0.00
        values: AG=0.4970183631
    AH  ='Sensitivity analysis'!CC24   <- as written in AH43  (pattern 26 of 33 in this row)  fmt "$"#,##0.00
        values: AH=0.544982697
    AI  ='Sensitivity analysis'!CF24   <- as written in AI43  (pattern 27 of 33 in this row)  fmt "$"#,##0.00
        values: AI=0.5567518996
    AJ  ='Sensitivity analysis'!CI24   <- as written in AJ43  (pattern 28 of 33 in this row)  fmt "$"#,##0.00
        values: AJ=0.5720092397
    AK  ='Sensitivity analysis'!CL24   <- as written in AK43  (pattern 29 of 33 in this row)  fmt "$"#,##0.00
        values: AK=0.5002248395
    AL  ='Sensitivity analysis'!CO24   <- as written in AL43  (pattern 30 of 33 in this row)  fmt "$"#,##0.00
        values: AL=0.9613674
    AM  ='Sensitivity analysis'!CR24   <- as written in AM43  (pattern 31 of 33 in this row)  fmt "$"#,##0.00
        values: AM=0.6111
    AN  ='Sensitivity analysis (old)'!CU24   <- as written in AN43  (pattern 32 of 33 in this row)  fmt "$"#,##0.00
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CX24   <- as written in AO43  (pattern 33 of 33 in this row)  fmt "$"#,##0.00
        values: AO=#REF!
[44] E="Proportion of reached children who would have received VAS in the absence of the program" | F="%" | G="input" | H="-"
    I  ='Sensitivity analysis'!F25   <- as written in I44  (pattern 1 of 33 in this row)  fmt 0%
        values: I=0.174
    J  ='Sensitivity analysis'!I25   <- as written in J44  (pattern 2 of 33 in this row)  fmt 0%
        values: J=0.14625
    K  ='Sensitivity analysis'!L25   <- as written in K44  (pattern 3 of 33 in this row)  fmt 0%
        values: K=0.24
    L  ='Sensitivity analysis'!O25   <- as written in L44  (pattern 4 of 33 in this row)  fmt 0%
        values: L=0.15
    M  ='Sensitivity analysis'!R25   <- as written in M44  (pattern 5 of 33 in this row)  fmt 0%
        values: M=0.1464
    N  ='Sensitivity analysis'!U25   <- as written in N44  (pattern 6 of 33 in this row)  fmt 0%
        values: N=0.2475
    O  ='Sensitivity analysis'!X25   <- as written in O44  (pattern 7 of 33 in this row)  fmt 0%
        values: O=0.1498
    P  ='Sensitivity analysis'!AA25   <- as written in P44  (pattern 8 of 33 in this row)  fmt 0%
        values: P=0.15
    Q  ='Sensitivity analysis'!AD25   <- as written in Q44  (pattern 9 of 33 in this row)  fmt 0%
        values: Q=0.2968333333
    R  ='Sensitivity analysis'!AG25   <- as written in R44  (pattern 10 of 33 in this row)  fmt 0%
        values: R=0.2968333333
    S  ='Sensitivity analysis'!AJ25   <- as written in S44  (pattern 11 of 33 in this row)  fmt 0%
        values: S=0.2968333333
    T  ='Sensitivity analysis'!AM25   <- as written in T44  (pattern 12 of 33 in this row)  fmt 0%
        values: T=0.2968333333
    U  ='Sensitivity analysis'!AP25   <- as written in U44  (pattern 13 of 33 in this row)  fmt 0%
        values: U=0.2968333333
    V  ='Sensitivity analysis'!AS25   <- as written in V44  (pattern 14 of 33 in this row)  fmt 0%
        values: V=0.2968333333
    W  ='Sensitivity analysis'!AV25   <- as written in W44  (pattern 15 of 33 in this row)  fmt 0%
        values: W=0.2968333333
    X  ='Sensitivity analysis'!AY25   <- as written in X44  (pattern 16 of 33 in this row)  fmt 0%
        values: X=0.2968333333
    Y  ='Sensitivity analysis'!BB25   <- as written in Y44  (pattern 17 of 33 in this row)  fmt 0%
        values: Y=0.2968333333
    Z  ='Sensitivity analysis'!BE25   <- as written in Z44  (pattern 18 of 33 in this row)  fmt 0%
        values: Z=0.2968333333
    AA  ='Sensitivity analysis'!BH25   <- as written in AA44  (pattern 19 of 33 in this row)  fmt 0%
        values: AA=0.2968333333
    AB  ='Sensitivity analysis'!BK25   <- as written in AB44  (pattern 20 of 33 in this row)  fmt 0%
        values: AB=0.2968333333
    AC  ='Sensitivity analysis'!BN25   <- as written in AC44  (pattern 21 of 33 in this row)  fmt 0%
        values: AC=0.2968333333
    AD  ='Sensitivity analysis'!BQ25   <- as written in AD44  (pattern 22 of 33 in this row)  fmt 0%
        values: AD=0.2968333333
    AE  ='Sensitivity analysis'!BT25   <- as written in AE44  (pattern 23 of 33 in this row)  fmt 0%
        values: AE=0.2968333333
    AF  ='Sensitivity analysis'!BW25   <- as written in AF44  (pattern 24 of 33 in this row)  fmt 0%
        values: AF=0.3225
    AG  ='Sensitivity analysis'!BZ25   <- as written in AG44  (pattern 25 of 33 in this row)  fmt 0%
        values: AG=0.3
    AH  ='Sensitivity analysis'!CC25   <- as written in AH44  (pattern 26 of 33 in this row)  fmt 0%
        values: AH=0.3975
    AI  ='Sensitivity analysis'!CF25   <- as written in AI44  (pattern 27 of 33 in this row)  fmt 0%
        values: AI=0.285
    AJ  ='Sensitivity analysis'!CI25   <- as written in AJ44  (pattern 28 of 33 in this row)  fmt 0%
        values: AJ=0.3225
    AK  ='Sensitivity analysis'!CL25   <- as written in AK44  (pattern 29 of 33 in this row)  fmt 0%
        values: AK=0.4275
    AL  ='Sensitivity analysis'!CO25   <- as written in AL44  (pattern 30 of 33 in this row)  fmt 0%
        values: AL=0.18
    AM  ='Sensitivity analysis'!CR25   <- as written in AM44  (pattern 31 of 33 in this row)  fmt 0%
        values: AM=0.06
    AN  ='Sensitivity analysis (old)'!CU25   <- as written in AN44  (pattern 32 of 33 in this row)  fmt 0%
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CX25   <- as written in AO44  (pattern 33 of 33 in this row)  fmt 0%
        values: AO=#REF!
[45] E="Mortality rate among people under age five" | F="%" | G="input" | H="-"
    I  ='Sensitivity analysis'!F26   <- as written in I45  (pattern 1 of 33 in this row)  fmt 0.00%
        values: I=0.005935323263
    J  ='Sensitivity analysis'!I26   <- as written in J45  (pattern 2 of 33 in this row)  fmt 0.00%
        values: J=0.005980815544
    K  ='Sensitivity analysis'!L26   <- as written in K45  (pattern 3 of 33 in this row)  fmt 0.00%
        values: K=0.005241018637
    L  ='Sensitivity analysis'!O26   <- as written in L45  (pattern 4 of 33 in this row)  fmt 0.00%
        values: L=0.006000516874
    M  ='Sensitivity analysis'!R26   <- as written in M45  (pattern 5 of 33 in this row)  fmt 0.00%
        values: M=0.008279605895
    N  ='Sensitivity analysis'!U26   <- as written in N45  (pattern 6 of 33 in this row)  fmt 0.00%
        values: N=0.004193576799
    O  ='Sensitivity analysis'!X26   <- as written in O45  (pattern 7 of 33 in this row)  fmt 0.00%
        values: O=0.008539660545
    P  ='Sensitivity analysis'!AA26   <- as written in P45  (pattern 8 of 33 in this row)  fmt 0.00%
        values: P=0.01082096044
    Q  ='Sensitivity analysis'!AD26   <- as written in Q45  (pattern 9 of 33 in this row)  fmt 0.00%
        values: Q=0.009077913012
    R  ='Sensitivity analysis'!AG26   <- as written in R45  (pattern 10 of 33 in this row)  fmt 0.00%
        values: R=0.005995004098
    S  ='Sensitivity analysis'!AJ26   <- as written in S45  (pattern 11 of 33 in this row)  fmt 0.00%
        values: S=0.003472058882
    T  ='Sensitivity analysis'!AM26   <- as written in T45  (pattern 12 of 33 in this row)  fmt 0.00%
        values: T=0.004560643793
    U  ='Sensitivity analysis'!AP26   <- as written in U45  (pattern 13 of 33 in this row)  fmt 0.00%
        values: U=0.004920909927
    V  ='Sensitivity analysis'!AS26   <- as written in V45  (pattern 14 of 33 in this row)  fmt 0.00%
        values: V=0.004769765392
    W  ='Sensitivity analysis'!AV26   <- as written in W45  (pattern 15 of 33 in this row)  fmt 0.00%
        values: W=0.005623666228
    X  ='Sensitivity analysis'!AY26   <- as written in X45  (pattern 16 of 33 in this row)  fmt 0.00%
        values: X=0.005419687436
    Y  ='Sensitivity analysis'!BB26   <- as written in Y45  (pattern 17 of 33 in this row)  fmt 0.00%
        values: Y=0.004711461306
    Z  ='Sensitivity analysis'!BE26   <- as written in Z45  (pattern 18 of 33 in this row)  fmt 0.00%
        values: Z=0.006141601817
    AA  ='Sensitivity analysis'!BH26   <- as written in AA45  (pattern 19 of 33 in this row)  fmt 0.00%
        values: AA=0.006325583514
    AB  ='Sensitivity analysis'!BK26   <- as written in AB45  (pattern 20 of 33 in this row)  fmt 0.00%
        values: AB=0.003749771257
    AC  ='Sensitivity analysis'!BN26   <- as written in AC45  (pattern 21 of 33 in this row)  fmt 0.00%
        values: AC=0.003391708766
    AD  ='Sensitivity analysis'!BQ26   <- as written in AD45  (pattern 22 of 33 in this row)  fmt 0.00%
        values: AD=0.005797153427
    AE  ='Sensitivity analysis'!BT26   <- as written in AE45  (pattern 23 of 33 in this row)  fmt 0.00%
        values: AE=0.01056808416
    AF  ='Sensitivity analysis'!BW26   <- as written in AF45  (pattern 24 of 33 in this row)  fmt 0.00%
        values: AF=0.0107179196
    AG  ='Sensitivity analysis'!BZ26   <- as written in AG45  (pattern 25 of 33 in this row)  fmt 0.00%
        values: AG=0.008132840339
    AH  ='Sensitivity analysis'!CC26   <- as written in AH45  (pattern 26 of 33 in this row)  fmt 0.00%
        values: AH=0.005309479347
    AI  ='Sensitivity analysis'!CF26   <- as written in AI45  (pattern 27 of 33 in this row)  fmt 0.00%
        values: AI=0.01822890087
    AJ  ='Sensitivity analysis'!CI26   <- as written in AJ45  (pattern 28 of 33 in this row)  fmt 0.00%
        values: AJ=0.01755143146
    AK  ='Sensitivity analysis'!CL26   <- as written in AK45  (pattern 29 of 33 in this row)  fmt 0.00%
        values: AK=0.004050059444
    AL  ='Sensitivity analysis'!CO26   <- as written in AL45  (pattern 30 of 33 in this row)  fmt 0.00%
        values: AL=0.004810099205
    AM  ='Sensitivity analysis'!CR26   <- as written in AM45  (pattern 31 of 33 in this row)  fmt 0.00%
        values: AM=0.01116026011
    AN  ='Sensitivity analysis (old)'!CU26   <- as written in AN45  (pattern 32 of 33 in this row)  fmt 0.00%
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CX26   <- as written in AO45  (pattern 33 of 33 in this row)  fmt 0.00%
        values: AO=#REF!
[46] E="Effect of VAS on under-five mortality" | F="%" | G="input" | H="-"
    I  ='Sensitivity analysis'!F27   <- as written in I46  (pattern 1 of 33 in this row)  fmt 0.00%
        values: I=0.01567631485
    J  ='Sensitivity analysis'!I27   <- as written in J46  (pattern 2 of 33 in this row)  fmt 0.00%
        values: J=0.01018744976
    K  ='Sensitivity analysis'!L27   <- as written in K46  (pattern 3 of 33 in this row)  fmt 0.00%
        values: K=0.006782246144
    L  ='Sensitivity analysis'!O27   <- as written in L46  (pattern 4 of 33 in this row)  fmt 0.00%
        values: L=0.01643307354
    M  ='Sensitivity analysis'!R27   <- as written in M46  (pattern 5 of 33 in this row)  fmt 0.00%
        values: M=0.01097084001
    N  ='Sensitivity analysis'!U27   <- as written in N46  (pattern 6 of 33 in this row)  fmt 0.00%
        values: N=0.01613144258
    O  ='Sensitivity analysis'!X27   <- as written in O46  (pattern 7 of 33 in this row)  fmt 0.00%
        values: O=0.01265933709
    P  ='Sensitivity analysis'!AA27   <- as written in P46  (pattern 8 of 33 in this row)  fmt 0.00%
        values: P=0.02220464449
    Q  ='Sensitivity analysis'!AD27   <- as written in Q46  (pattern 9 of 33 in this row)  fmt 0.00%
        values: Q=0.005453402187
    R  ='Sensitivity analysis'!AG27   <- as written in R46  (pattern 10 of 33 in this row)  fmt 0.00%
        values: R=0.003508212396
    S  ='Sensitivity analysis'!AJ27   <- as written in S46  (pattern 11 of 33 in this row)  fmt 0.00%
        values: S=0.00260917086
    T  ='Sensitivity analysis'!AM27   <- as written in T46  (pattern 12 of 33 in this row)  fmt 0.00%
        values: T=0.004796114387
    U  ='Sensitivity analysis'!AP27   <- as written in U46  (pattern 13 of 33 in this row)  fmt 0.00%
        values: U=0.002693217301
    V  ='Sensitivity analysis'!AS27   <- as written in V46  (pattern 14 of 33 in this row)  fmt 0.00%
        values: V=0.005878428827
    W  ='Sensitivity analysis'!AV27   <- as written in W46  (pattern 15 of 33 in this row)  fmt 0.00%
        values: W=0.002761236069
    X  ='Sensitivity analysis'!AY27   <- as written in X46  (pattern 16 of 33 in this row)  fmt 0.00%
        values: X=0.00357074363
    Y  ='Sensitivity analysis'!BB27   <- as written in Y46  (pattern 17 of 33 in this row)  fmt 0.00%
        values: Y=0.003627305784
    Z  ='Sensitivity analysis'!BE27   <- as written in Z46  (pattern 18 of 33 in this row)  fmt 0.00%
        values: Z=0.003557904701
    AA  ='Sensitivity analysis'!BH27   <- as written in AA46  (pattern 19 of 33 in this row)  fmt 0.00%
        values: AA=0.005315105467
    AB  ='Sensitivity analysis'!BK27   <- as written in AB46  (pattern 20 of 33 in this row)  fmt 0.00%
        values: AB=0.003330515507
    AC  ='Sensitivity analysis'!BN27   <- as written in AC46  (pattern 21 of 33 in this row)  fmt 0.00%
        values: AC=0.002883981975
    AD  ='Sensitivity analysis'!BQ27   <- as written in AD46  (pattern 22 of 33 in this row)  fmt 0.00%
        values: AD=0.003970618582
    AE  ='Sensitivity analysis'!BT27   <- as written in AE46  (pattern 23 of 33 in this row)  fmt 0.00%
        values: AE=0.00737088574
    AF  ='Sensitivity analysis'!BW27   <- as written in AF46  (pattern 24 of 33 in this row)  fmt 0.00%
        values: AF=0.004577264753
    AG  ='Sensitivity analysis'!BZ27   <- as written in AG46  (pattern 25 of 33 in this row)  fmt 0.00%
        values: AG=0.005932551516
    AH  ='Sensitivity analysis'!CC27   <- as written in AH46  (pattern 26 of 33 in this row)  fmt 0.00%
        values: AH=0.00493438616
    AI  ='Sensitivity analysis'!CF27   <- as written in AI46  (pattern 27 of 33 in this row)  fmt 0.00%
        values: AI=0.01088732942
    AJ  ='Sensitivity analysis'!CI27   <- as written in AJ46  (pattern 28 of 33 in this row)  fmt 0.00%
        values: AJ=0.008418276137
    AK  ='Sensitivity analysis'!CL27   <- as written in AK46  (pattern 29 of 33 in this row)  fmt 0.00%
        values: AK=0.003571399182
    AL  ='Sensitivity analysis'!CO27   <- as written in AL46  (pattern 30 of 33 in this row)  fmt 0.00%
        values: AL=0.009837584594
    AM  ='Sensitivity analysis'!CR27   <- as written in AM46  (pattern 31 of 33 in this row)  fmt 0.00%
        values: AM=0.01860803517
    AN  ='Sensitivity analysis (old)'!CU27   <- as written in AN46  (pattern 32 of 33 in this row)  fmt 0.00%
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CX27   <- as written in AO46  (pattern 33 of 33 in this row)  fmt 0.00%
        values: AO=#REF!
[48] C="Adjustments for other benefits"
[49] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I  ='Sensitivity analysis'!F30   <- as written in I49  (pattern 1 of 33 in this row)  fmt 0%
        values: I=0.0490352
    J  ='Sensitivity analysis'!I30   <- as written in J49  (pattern 2 of 33 in this row)  fmt 0%
        values: J=0.0490352
    K  ='Sensitivity analysis'!L30   <- as written in K49  (pattern 3 of 33 in this row)  fmt 0%
        values: K=0.0490352
    L  ='Sensitivity analysis'!O30   <- as written in L49  (pattern 4 of 33 in this row)  fmt 0%
        values: L=0.0490352
    M  ='Sensitivity analysis'!R30   <- as written in M49  (pattern 5 of 33 in this row)  fmt 0%
        values: M=0.0490352
    N  ='Sensitivity analysis'!U30   <- as written in N49  (pattern 6 of 33 in this row)  fmt 0%
        values: N=0.0490352
    O  ='Sensitivity analysis'!X30   <- as written in O49  (pattern 7 of 33 in this row)  fmt 0%
        values: O=0.0490352
    P  ='Sensitivity analysis'!AA30   <- as written in P49  (pattern 8 of 33 in this row)  fmt 0%
        values: P=0.0490352
    Q  ='Sensitivity analysis'!AD30   <- as written in Q49  (pattern 9 of 33 in this row)  fmt 0%
        values: Q=0.0490352
    R  ='Sensitivity analysis'!AG30   <- as written in R49  (pattern 10 of 33 in this row)  fmt 0%
        values: R=0.0490352
    S  ='Sensitivity analysis'!AJ30   <- as written in S49  (pattern 11 of 33 in this row)  fmt 0%
        values: S=0.0490352
    T  ='Sensitivity analysis'!AM30   <- as written in T49  (pattern 12 of 33 in this row)  fmt 0%
        values: T=0.0490352
    U  ='Sensitivity analysis'!AP30   <- as written in U49  (pattern 13 of 33 in this row)  fmt 0%
        values: U=0.0490352
    V  ='Sensitivity analysis'!AS30   <- as written in V49  (pattern 14 of 33 in this row)  fmt 0%
        values: V=0.0490352
    W  ='Sensitivity analysis'!AV30   <- as written in W49  (pattern 15 of 33 in this row)  fmt 0%
        values: W=0.0490352
    X  ='Sensitivity analysis'!AY30   <- as written in X49  (pattern 16 of 33 in this row)  fmt 0%
        values: X=0.0490352
    Y  ='Sensitivity analysis'!BB30   <- as written in Y49  (pattern 17 of 33 in this row)  fmt 0%
        values: Y=0.0490352
    Z  ='Sensitivity analysis'!BE30   <- as written in Z49  (pattern 18 of 33 in this row)  fmt 0%
        values: Z=0.0490352
    AA  ='Sensitivity analysis'!BH30   <- as written in AA49  (pattern 19 of 33 in this row)  fmt 0%
        values: AA=0.0490352
    AB  ='Sensitivity analysis'!BK30   <- as written in AB49  (pattern 20 of 33 in this row)  fmt 0%
        values: AB=0.0490352
    AC  ='Sensitivity analysis'!BN30   <- as written in AC49  (pattern 21 of 33 in this row)  fmt 0%
        values: AC=0.0490352
    AD  ='Sensitivity analysis'!BQ30   <- as written in AD49  (pattern 22 of 33 in this row)  fmt 0%
        values: AD=0.0490352
    AE  ='Sensitivity analysis'!BT30   <- as written in AE49  (pattern 23 of 33 in this row)  fmt 0%
        values: AE=0.0490352
    AF  ='Sensitivity analysis'!BW30   <- as written in AF49  (pattern 24 of 33 in this row)  fmt 0%
        values: AF=0.0490352
    AG  ='Sensitivity analysis'!BZ30   <- as written in AG49  (pattern 25 of 33 in this row)  fmt 0%
        values: AG=0.0490352
    AH  ='Sensitivity analysis'!CC30   <- as written in AH49  (pattern 26 of 33 in this row)  fmt 0%
        values: AH=0.0490352
    AI  ='Sensitivity analysis'!CF30   <- as written in AI49  (pattern 27 of 33 in this row)  fmt 0%
        values: AI=0.0490352
    AJ  ='Sensitivity analysis'!CI30   <- as written in AJ49  (pattern 28 of 33 in this row)  fmt 0%
        values: AJ=0.0490352
    AK  ='Sensitivity analysis'!CL30   <- as written in AK49  (pattern 29 of 33 in this row)  fmt 0%
        values: AK=0.0490352
    AL  ='Sensitivity analysis'!CO30   <- as written in AL49  (pattern 30 of 33 in this row)  fmt 0%
        values: AL=0
    AM  ='Sensitivity analysis'!CR30   <- as written in AM49  (pattern 31 of 33 in this row)  fmt 0%
        values: AM=0.0490352
    AN  ='Sensitivity analysis (old)'!CU30   <- as written in AN49  (pattern 32 of 33 in this row)  fmt 0%
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CX30   <- as written in AO49  (pattern 33 of 33 in this row)  fmt 0%
        values: AO=#REF!
[51] C="Supplemental adjustments"
[52] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I  ='Sensitivity analysis'!F33   <- as written in I52  (pattern 1 of 33 in this row)  fmt 0%
        values: I=0.3955
    J  ='Sensitivity analysis'!I33   <- as written in J52  (pattern 2 of 33 in this row)  fmt 0%
        values: J=0.3955
    K  ='Sensitivity analysis'!L33   <- as written in K52  (pattern 3 of 33 in this row)  fmt 0%
        values: K=0.3955
    L  ='Sensitivity analysis'!O33   <- as written in L52  (pattern 4 of 33 in this row)  fmt 0%
        values: L=0.3955
    M  ='Sensitivity analysis'!R33   <- as written in M52  (pattern 5 of 33 in this row)  fmt 0%
        values: M=0.3955
    N  ='Sensitivity analysis'!U33   <- as written in N52  (pattern 6 of 33 in this row)  fmt 0%
        values: N=0.3955
    O  ='Sensitivity analysis'!X33   <- as written in O52  (pattern 7 of 33 in this row)  fmt 0%
        values: O=0.3955
    P  ='Sensitivity analysis'!AA33   <- as written in P52  (pattern 8 of 33 in this row)  fmt 0%
        values: P=0.3955
    Q  ='Sensitivity analysis'!AD33   <- as written in Q52  (pattern 9 of 33 in this row)  fmt 0%
        values: Q=0.3955
    R  ='Sensitivity analysis'!AG33   <- as written in R52  (pattern 10 of 33 in this row)  fmt 0%
        values: R=0.3955
    S  ='Sensitivity analysis'!AJ33   <- as written in S52  (pattern 11 of 33 in this row)  fmt 0%
        values: S=0.3955
    T  ='Sensitivity analysis'!AM33   <- as written in T52  (pattern 12 of 33 in this row)  fmt 0%
        values: T=0.3955
    U  ='Sensitivity analysis'!AP33   <- as written in U52  (pattern 13 of 33 in this row)  fmt 0%
        values: U=0.3955
    V  ='Sensitivity analysis'!AS33   <- as written in V52  (pattern 14 of 33 in this row)  fmt 0%
        values: V=0.3955
    W  ='Sensitivity analysis'!AV33   <- as written in W52  (pattern 15 of 33 in this row)  fmt 0%
        values: W=0.3955
    X  ='Sensitivity analysis'!AY33   <- as written in X52  (pattern 16 of 33 in this row)  fmt 0%
        values: X=0.3955
    Y  ='Sensitivity analysis'!BB33   <- as written in Y52  (pattern 17 of 33 in this row)  fmt 0%
        values: Y=0.3955
    Z  ='Sensitivity analysis'!BE33   <- as written in Z52  (pattern 18 of 33 in this row)  fmt 0%
        values: Z=0.3955
    AA  ='Sensitivity analysis'!BH33   <- as written in AA52  (pattern 19 of 33 in this row)  fmt 0%
        values: AA=0.3955
    AB  ='Sensitivity analysis'!BK33   <- as written in AB52  (pattern 20 of 33 in this row)  fmt 0%
        values: AB=0.3955
    AC  ='Sensitivity analysis'!BN33   <- as written in AC52  (pattern 21 of 33 in this row)  fmt 0%
        values: AC=0.3955
    AD  ='Sensitivity analysis'!BQ33   <- as written in AD52  (pattern 22 of 33 in this row)  fmt 0%
        values: AD=0.3955
    AE  ='Sensitivity analysis'!BT33   <- as written in AE52  (pattern 23 of 33 in this row)  fmt 0%
        values: AE=0.3955
    AF  ='Sensitivity analysis'!BW33   <- as written in AF52  (pattern 24 of 33 in this row)  fmt 0%
        values: AF=0.3955
    AG  ='Sensitivity analysis'!BZ33   <- as written in AG52  (pattern 25 of 33 in this row)  fmt 0%
        values: AG=0.3955
    AH  ='Sensitivity analysis'!CC33   <- as written in AH52  (pattern 26 of 33 in this row)  fmt 0%
        values: AH=0.3955
    AI  ='Sensitivity analysis'!CF33   <- as written in AI52  (pattern 27 of 33 in this row)  fmt 0%
        values: AI=0.3955
    AJ  ='Sensitivity analysis'!CI33   <- as written in AJ52  (pattern 28 of 33 in this row)  fmt 0%
        values: AJ=0.3955
    AK  ='Sensitivity analysis'!CL33   <- as written in AK52  (pattern 29 of 33 in this row)  fmt 0%
        values: AK=0.3955
    AL  ='Sensitivity analysis'!CO33   <- as written in AL52  (pattern 30 of 33 in this row)  fmt 0%
        values: AL=0.2695
    AM  ='Sensitivity analysis'!CR33   <- as written in AM52  (pattern 31 of 33 in this row)  fmt 0%
        values: AM=0.2695
    AN  ='Sensitivity analysis (old)'!CU33   <- as written in AN52  (pattern 32 of 33 in this row)  fmt 0%
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CX33   <- as written in AO52  (pattern 33 of 33 in this row)  fmt 0%
        values: AO=#REF!
[53] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I  ='Sensitivity analysis'!F34   <- as written in I53  (pattern 1 of 33 in this row)  fmt 0%
        values: I=-0.072
    J  ='Sensitivity analysis'!I34   <- as written in J53  (pattern 2 of 33 in this row)  fmt 0%
        values: J=-0.252
    K  ='Sensitivity analysis'!L34   <- as written in K53  (pattern 3 of 33 in this row)  fmt 0%
        values: K=-0.162
    L  ='Sensitivity analysis'!O34   <- as written in L53  (pattern 4 of 33 in this row)  fmt 0%
        values: L=-0.072
    M  ='Sensitivity analysis'!R34   <- as written in M53  (pattern 5 of 33 in this row)  fmt 0%
        values: M=-0.126
    N  ='Sensitivity analysis'!U34   <- as written in N53  (pattern 6 of 33 in this row)  fmt 0%
        values: N=-0.072
    O  ='Sensitivity analysis'!X34   <- as written in O53  (pattern 7 of 33 in this row)  fmt 0%
        values: O=-0.216
    P  ='Sensitivity analysis'!AA34   <- as written in P53  (pattern 8 of 33 in this row)  fmt 0%
        values: P=-0.252
    Q  ='Sensitivity analysis'!AD34   <- as written in Q53  (pattern 9 of 33 in this row)  fmt 0%
        values: Q=-0.252
    R  ='Sensitivity analysis'!AG34   <- as written in R53  (pattern 10 of 33 in this row)  fmt 0%
        values: R=-0.252
    S  ='Sensitivity analysis'!AJ34   <- as written in S53  (pattern 11 of 33 in this row)  fmt 0%
        values: S=-0.252
    T  ='Sensitivity analysis'!AM34   <- as written in T53  (pattern 12 of 33 in this row)  fmt 0%
        values: T=-0.252
    U  ='Sensitivity analysis'!AP34   <- as written in U53  (pattern 13 of 33 in this row)  fmt 0%
        values: U=-0.252
    V  ='Sensitivity analysis'!AS34   <- as written in V53  (pattern 14 of 33 in this row)  fmt 0%
        values: V=-0.252
    W  ='Sensitivity analysis'!AV34   <- as written in W53  (pattern 15 of 33 in this row)  fmt 0%
        values: W=-0.252
    X  ='Sensitivity analysis'!AY34   <- as written in X53  (pattern 16 of 33 in this row)  fmt 0%
        values: X=-0.252
    Y  ='Sensitivity analysis'!BB34   <- as written in Y53  (pattern 17 of 33 in this row)  fmt 0%
        values: Y=-0.252
    Z  ='Sensitivity analysis'!BE34   <- as written in Z53  (pattern 18 of 33 in this row)  fmt 0%
        values: Z=-0.252
    AA  ='Sensitivity analysis'!BH34   <- as written in AA53  (pattern 19 of 33 in this row)  fmt 0%
        values: AA=-0.252
    AB  ='Sensitivity analysis'!BK34   <- as written in AB53  (pattern 20 of 33 in this row)  fmt 0%
        values: AB=-0.252
    AC  ='Sensitivity analysis'!BN34   <- as written in AC53  (pattern 21 of 33 in this row)  fmt 0%
        values: AC=-0.252
    AD  ='Sensitivity analysis'!BQ34   <- as written in AD53  (pattern 22 of 33 in this row)  fmt 0%
        values: AD=-0.252
    AE  ='Sensitivity analysis'!BT34   <- as written in AE53  (pattern 23 of 33 in this row)  fmt 0%
        values: AE=-0.252
    AF  ='Sensitivity analysis'!BW34   <- as written in AF53  (pattern 24 of 33 in this row)  fmt 0%
        values: AF=-0.252
    AG  ='Sensitivity analysis'!BZ34   <- as written in AG53  (pattern 25 of 33 in this row)  fmt 0%
        values: AG=-0.252
    AH  ='Sensitivity analysis'!CC34   <- as written in AH53  (pattern 26 of 33 in this row)  fmt 0%
        values: AH=-0.252
    AI  ='Sensitivity analysis'!CF34   <- as written in AI53  (pattern 27 of 33 in this row)  fmt 0%
        values: AI=-0.252
    AJ  ='Sensitivity analysis'!CI34   <- as written in AJ53  (pattern 28 of 33 in this row)  fmt 0%
        values: AJ=-0.252
    AK  ='Sensitivity analysis'!CL34   <- as written in AK53  (pattern 29 of 33 in this row)  fmt 0%
        values: AK=-0.252
    AL  ='Sensitivity analysis'!CO34   <- as written in AL53  (pattern 30 of 33 in this row)  fmt 0%
        values: AL=-0.408
    AM  ='Sensitivity analysis'!CR34   <- as written in AM53  (pattern 31 of 33 in this row)  fmt 0%
        values: AM=-0.432
    AN  ='Sensitivity analysis (old)'!CU34   <- as written in AN53  (pattern 32 of 33 in this row)  fmt 0%
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CX34   <- as written in AO53  (pattern 33 of 33 in this row)  fmt 0%
        values: AO=#REF!
[54] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I  ='Sensitivity analysis'!F35   <- as written in I54  (pattern 1 of 33 in this row)  fmt 0%
        values: I=-0.6469414753
    J  ='Sensitivity analysis'!I35   <- as written in J54  (pattern 2 of 33 in this row)  fmt 0%
        values: J=-0.327333212
    K  ='Sensitivity analysis'!L35   <- as written in K54  (pattern 3 of 33 in this row)  fmt 0%
        values: K=-0.2309841046
    L  ='Sensitivity analysis'!O35   <- as written in L54  (pattern 4 of 33 in this row)  fmt 0%
        values: L=-0.4894466798
    M  ='Sensitivity analysis'!R35   <- as written in M54  (pattern 5 of 33 in this row)  fmt 0%
        values: M=-0.3646239196
    N  ='Sensitivity analysis'!U35   <- as written in N54  (pattern 6 of 33 in this row)  fmt 0%
        values: N=-0.4270719811
    O  ='Sensitivity analysis'!X35   <- as written in O54  (pattern 7 of 33 in this row)  fmt 0%
        values: O=-0.5646023104
    P  ='Sensitivity analysis'!AA35   <- as written in P54  (pattern 8 of 33 in this row)  fmt 0%
        values: P=-0.5925404851
    Q  ='Sensitivity analysis'!AD35   <- as written in Q54  (pattern 9 of 33 in this row)  fmt 0%
        values: Q=-0.2510071301
    R  ='Sensitivity analysis'!AG35   <- as written in R54  (pattern 10 of 33 in this row)  fmt 0%
        values: R=-0.2353734158
    S  ='Sensitivity analysis'!AJ35   <- as written in S54  (pattern 11 of 33 in this row)  fmt 0%
        values: S=-0.05117597665
    T  ='Sensitivity analysis'!AM35   <- as written in T54  (pattern 12 of 33 in this row)  fmt 0%
        values: T=-0.1847541821
    U  ='Sensitivity analysis'!AP35   <- as written in U54  (pattern 13 of 33 in this row)  fmt 0%
        values: U=-0.1299153589
    V  ='Sensitivity analysis'!AS35   <- as written in V54  (pattern 14 of 33 in this row)  fmt 0%
        values: V=-0.1912712513
    W  ='Sensitivity analysis'!AV35   <- as written in W54  (pattern 15 of 33 in this row)  fmt 0%
        values: W=-0.1548360307
    X  ='Sensitivity analysis'!AY35   <- as written in X54  (pattern 16 of 33 in this row)  fmt 0%
        values: X=-0.1451687144
    Y  ='Sensitivity analysis'!BB35   <- as written in Y54  (pattern 17 of 33 in this row)  fmt 0%
        values: Y=-0.1681008149
    Z  ='Sensitivity analysis'!BE35   <- as written in Z54  (pattern 18 of 33 in this row)  fmt 0%
        values: Z=-0.2453684313
    AA  ='Sensitivity analysis'!BH35   <- as written in AA54  (pattern 19 of 33 in this row)  fmt 0%
        values: AA=-0.3079597804
    AB  ='Sensitivity analysis'!BK35   <- as written in AB54  (pattern 20 of 33 in this row)  fmt 0%
        values: AB=-0.1195047932
    AC  ='Sensitivity analysis'!BN35   <- as written in AC54  (pattern 21 of 33 in this row)  fmt 0%
        values: AC=-0.06955313001
    AD  ='Sensitivity analysis'!BQ35   <- as written in AD54  (pattern 22 of 33 in this row)  fmt 0%
        values: AD=-0.2020715357
    AE  ='Sensitivity analysis'!BT35   <- as written in AE54  (pattern 23 of 33 in this row)  fmt 0%
        values: AE=-0.264964513
    AF  ='Sensitivity analysis'!BW35   <- as written in AF54  (pattern 24 of 33 in this row)  fmt 0%
        values: AF=-0.3291343804
    AG  ='Sensitivity analysis'!BZ35   <- as written in AG54  (pattern 25 of 33 in this row)  fmt 0%
        values: AG=-0.3262658203
    AH  ='Sensitivity analysis'!CC35   <- as written in AH54  (pattern 26 of 33 in this row)  fmt 0%
        values: AH=-0.2493692284
    AI  ='Sensitivity analysis'!CF35   <- as written in AI54  (pattern 27 of 33 in this row)  fmt 0%
        values: AI=-0.289779325
    AJ  ='Sensitivity analysis'!CI35   <- as written in AJ54  (pattern 28 of 33 in this row)  fmt 0%
        values: AJ=-0.2846579327
    AK  ='Sensitivity analysis'!CL35   <- as written in AK54  (pattern 29 of 33 in this row)  fmt 0%
        values: AK=-0.1657311028
    AL  ='Sensitivity analysis'!CO35   <- as written in AL54  (pattern 30 of 33 in this row)  fmt 0%
        values: AL=-0.2699773104
    AM  ='Sensitivity analysis'!CR35   <- as written in AM54  (pattern 31 of 33 in this row)  fmt 0%
        values: AM=-0.7939836658
    AN  ='Sensitivity analysis (old)'!CU35   <- as written in AN54  (pattern 32 of 33 in this row)  fmt 0%
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CX35   <- as written in AO54  (pattern 33 of 33 in this row)  fmt 0%
        values: AO=#REF!
[56] A="75th percentile values (from Sensitivity analysis)"
[58] C="Under-five mortality benefits"
[59] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I  ='Sensitivity analysis'!H24   <- as written in I59  (pattern 1 of 33 in this row)  fmt "$"#,##0.00
        values: I=3.513691691
    J  ='Sensitivity analysis'!K24   <- as written in J59  (pattern 2 of 33 in this row)  fmt "$"#,##0.00
        values: J=3.106977087
    K  ='Sensitivity analysis'!N24   <- as written in K59  (pattern 3 of 33 in this row)  fmt "$"#,##0.00
        values: K=2.199495558
    L  ='Sensitivity analysis'!Q24   <- as written in L59  (pattern 4 of 33 in this row)  fmt "$"#,##0.00
        values: L=1.390858045
    M  ='Sensitivity analysis'!T24   <- as written in M59  (pattern 5 of 33 in this row)  fmt "$"#,##0.00
        values: M=3.470980677
    N  ='Sensitivity analysis'!W24   <- as written in N59  (pattern 6 of 33 in this row)  fmt "$"#,##0.00
        values: N=2.11885973
    O  ='Sensitivity analysis'!Z24   <- as written in O59  (pattern 7 of 33 in this row)  fmt "$"#,##0.00
        values: O=2.229572857
    P  ='Sensitivity analysis'!AC24   <- as written in P59  (pattern 8 of 33 in this row)  fmt "$"#,##0.00
        values: P=1.103640315
    Q  ='Sensitivity analysis'!AF24   <- as written in Q59  (pattern 9 of 33 in this row)  fmt "$"#,##0.00
        values: Q=1.909286861
    R  ='Sensitivity analysis'!AI24   <- as written in R59  (pattern 10 of 33 in this row)  fmt "$"#,##0.00
        values: R=1.8396
    S  ='Sensitivity analysis'!AL24   <- as written in S59  (pattern 11 of 33 in this row)  fmt "$"#,##0.00
        values: S=1.774461857
    T  ='Sensitivity analysis'!AO24   <- as written in T59  (pattern 12 of 33 in this row)  fmt "$"#,##0.00
        values: T=1.984383554
    U  ='Sensitivity analysis'!AR24   <- as written in U59  (pattern 13 of 33 in this row)  fmt "$"#,##0.00
        values: U=1.774461857
    V  ='Sensitivity analysis'!AU24   <- as written in V59  (pattern 14 of 33 in this row)  fmt "$"#,##0.00
        values: V=2.399868424
    W  ='Sensitivity analysis'!AX24   <- as written in W59  (pattern 15 of 33 in this row)  fmt "$"#,##0.00
        values: W=1.774461857
    X  ='Sensitivity analysis'!BA24   <- as written in X59  (pattern 16 of 33 in this row)  fmt "$"#,##0.00
        values: X=2.2932
    Y  ='Sensitivity analysis'!BD24   <- as written in Y59  (pattern 17 of 33 in this row)  fmt "$"#,##0.00
        values: Y=1.774461857
    Z  ='Sensitivity analysis'!BG24   <- as written in Z59  (pattern 18 of 33 in this row)  fmt "$"#,##0.00
        values: Z=1.774461857
    AA  ='Sensitivity analysis'!BJ24   <- as written in AA59  (pattern 19 of 33 in this row)  fmt "$"#,##0.00
        values: AA=1.372756083
    AB  ='Sensitivity analysis'!BM24   <- as written in AB59  (pattern 20 of 33 in this row)  fmt "$"#,##0.00
        values: AB=1.774461857
    AC  ='Sensitivity analysis'!BP24   <- as written in AC59  (pattern 21 of 33 in this row)  fmt "$"#,##0.00
        values: AC=1.774461857
    AD  ='Sensitivity analysis'!BS24   <- as written in AD59  (pattern 22 of 33 in this row)  fmt "$"#,##0.00
        values: AD=1.774461857
    AE  ='Sensitivity analysis'!BV24   <- as written in AE59  (pattern 23 of 33 in this row)  fmt "$"#,##0.00
        values: AE=2.148368913
    AF  ='Sensitivity analysis'!BY24   <- as written in AF59  (pattern 24 of 33 in this row)  fmt "$"#,##0.00
        values: AF=1.47874137
    AG  ='Sensitivity analysis'!CB24   <- as written in AG59  (pattern 25 of 33 in this row)  fmt "$"#,##0.00
        values: AG=1.626605552
    AH  ='Sensitivity analysis'!CE24   <- as written in AH59  (pattern 26 of 33 in this row)  fmt "$"#,##0.00
        values: AH=1.783579736
    AI  ='Sensitivity analysis'!CH24   <- as written in AI59  (pattern 27 of 33 in this row)  fmt "$"#,##0.00
        values: AI=1.822097126
    AJ  ='Sensitivity analysis'!CK24   <- as written in AJ59  (pattern 28 of 33 in this row)  fmt "$"#,##0.00
        values: AJ=1.872030239
    AK  ='Sensitivity analysis'!CN24   <- as written in AK59  (pattern 29 of 33 in this row)  fmt "$"#,##0.00
        values: AK=1.500674519
    AL  ='Sensitivity analysis'!CQ24   <- as written in AL59  (pattern 30 of 33 in this row)  fmt "$"#,##0.00
        values: AL=3.8454696
    AM  ='Sensitivity analysis'!CT24   <- as written in AM59  (pattern 31 of 33 in this row)  fmt "$"#,##0.00
        values: AM=2.4444
    AN  ='Sensitivity analysis (old)'!CW24   <- as written in AN59  (pattern 32 of 33 in this row)  fmt "$"#,##0.00
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CZ24   <- as written in AO59  (pattern 33 of 33 in this row)  fmt "$"#,##0.00
        values: AO=#REF!
[60] E="Proportion of reached children who would have received VAS in the absence of the program" | F="%" | G="input" | H="-"
    I  ='Sensitivity analysis'!H25   <- as written in I60  (pattern 1 of 33 in this row)  fmt 0%
        values: I=0.406
    J  ='Sensitivity analysis'!K25   <- as written in J60  (pattern 2 of 33 in this row)  fmt 0%
        values: J=0.315
    K  ='Sensitivity analysis'!N25   <- as written in K60  (pattern 3 of 33 in this row)  fmt 0%
        values: K=0.56
    L  ='Sensitivity analysis'!Q25   <- as written in L60  (pattern 4 of 33 in this row)  fmt 0%
        values: L=0.28
    M  ='Sensitivity analysis'!T25   <- as written in M60  (pattern 5 of 33 in this row)  fmt 0%
        values: M=0.2562
    N  ='Sensitivity analysis'!W25   <- as written in N60  (pattern 6 of 33 in this row)  fmt 0%
        values: N=0.4125
    O  ='Sensitivity analysis'!Z25   <- as written in O60  (pattern 7 of 33 in this row)  fmt 0%
        values: O=0.2996
    P  ='Sensitivity analysis'!AC25   <- as written in P60  (pattern 8 of 33 in this row)  fmt 0%
        values: P=0.21
    Q  ='Sensitivity analysis'!AF25   <- as written in Q60  (pattern 9 of 33 in this row)  fmt 0%
        values: Q=0.6165
    R  ='Sensitivity analysis'!AI25   <- as written in R60  (pattern 10 of 33 in this row)  fmt 0%
        values: R=0.6165
    S  ='Sensitivity analysis'!AL25   <- as written in S60  (pattern 11 of 33 in this row)  fmt 0%
        values: S=0.6165
    T  ='Sensitivity analysis'!AO25   <- as written in T60  (pattern 12 of 33 in this row)  fmt 0%
        values: T=0.6165
    U  ='Sensitivity analysis'!AR25   <- as written in U60  (pattern 13 of 33 in this row)  fmt 0%
        values: U=0.6165
    V  ='Sensitivity analysis'!AU25   <- as written in V60  (pattern 14 of 33 in this row)  fmt 0%
        values: V=0.6165
    W  ='Sensitivity analysis'!AX25   <- as written in W60  (pattern 15 of 33 in this row)  fmt 0%
        values: W=0.6165
    X  ='Sensitivity analysis'!BA25   <- as written in X60  (pattern 16 of 33 in this row)  fmt 0%
        values: X=0.6165
    Y  ='Sensitivity analysis'!BD25   <- as written in Y60  (pattern 17 of 33 in this row)  fmt 0%
        values: Y=0.6165
    Z  ='Sensitivity analysis'!BG25   <- as written in Z60  (pattern 18 of 33 in this row)  fmt 0%
        values: Z=0.6165
    AA  ='Sensitivity analysis'!BJ25   <- as written in AA60  (pattern 19 of 33 in this row)  fmt 0%
        values: AA=0.6165
    AB  ='Sensitivity analysis'!BM25   <- as written in AB60  (pattern 20 of 33 in this row)  fmt 0%
        values: AB=0.6165
    AC  ='Sensitivity analysis'!BP25   <- as written in AC60  (pattern 21 of 33 in this row)  fmt 0%
        values: AC=0.6165
    AD  ='Sensitivity analysis'!BS25   <- as written in AD60  (pattern 22 of 33 in this row)  fmt 0%
        values: AD=0.6165
    AE  ='Sensitivity analysis'!BV25   <- as written in AE60  (pattern 23 of 33 in this row)  fmt 0%
        values: AE=0.6165
    AF  ='Sensitivity analysis'!BY25   <- as written in AF60  (pattern 24 of 33 in this row)  fmt 0%
        values: AF=0.5375
    AG  ='Sensitivity analysis'!CB25   <- as written in AG60  (pattern 25 of 33 in this row)  fmt 0%
        values: AG=0.5
    AH  ='Sensitivity analysis'!CE25   <- as written in AH60  (pattern 26 of 33 in this row)  fmt 0%
        values: AH=0.6625
    AI  ='Sensitivity analysis'!CH25   <- as written in AI60  (pattern 27 of 33 in this row)  fmt 0%
        values: AI=0.475
    AJ  ='Sensitivity analysis'!CK25   <- as written in AJ60  (pattern 28 of 33 in this row)  fmt 0%
        values: AJ=0.5375
    AK  ='Sensitivity analysis'!CN25   <- as written in AK60  (pattern 29 of 33 in this row)  fmt 0%
        values: AK=0.7125
    AL  ='Sensitivity analysis'!CQ25   <- as written in AL60  (pattern 30 of 33 in this row)  fmt 0%
        values: AL=0.42
    AM  ='Sensitivity analysis'!CT25   <- as written in AM60  (pattern 31 of 33 in this row)  fmt 0%
        values: AM=0.18
    AN  ='Sensitivity analysis (old)'!CW25   <- as written in AN60  (pattern 32 of 33 in this row)  fmt 0%
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CZ25   <- as written in AO60  (pattern 33 of 33 in this row)  fmt 0%
        values: AO=#REF!
[61] E="Mortality rate among people under age five" | F="%" | G="input" | H="-"
    I  ='Sensitivity analysis'!H26   <- as written in I61  (pattern 1 of 33 in this row)  fmt 0.00%
        values: I=0.009892205438
    J  ='Sensitivity analysis'!K26   <- as written in J61  (pattern 2 of 33 in this row)  fmt 0.00%
        values: J=0.009968025906
    K  ='Sensitivity analysis'!N26   <- as written in K61  (pattern 3 of 33 in this row)  fmt 0.00%
        values: K=0.008735031062
    L  ='Sensitivity analysis'!Q26   <- as written in L61  (pattern 4 of 33 in this row)  fmt 0.00%
        values: L=0.01000086146
    M  ='Sensitivity analysis'!T26   <- as written in M61  (pattern 5 of 33 in this row)  fmt 0.00%
        values: M=0.01379934316
    N  ='Sensitivity analysis'!W26   <- as written in N61  (pattern 6 of 33 in this row)  fmt 0.00%
        values: N=0.006989294665
    O  ='Sensitivity analysis'!Z26   <- as written in O61  (pattern 7 of 33 in this row)  fmt 0.00%
        values: O=0.01423276757
    P  ='Sensitivity analysis'!AC26   <- as written in P61  (pattern 8 of 33 in this row)  fmt 0.00%
        values: P=0.01803493407
    Q  ='Sensitivity analysis'!AF26   <- as written in Q61  (pattern 9 of 33 in this row)  fmt 0.00%
        values: Q=0.01512985502
    R  ='Sensitivity analysis'!AI26   <- as written in R61  (pattern 10 of 33 in this row)  fmt 0.00%
        values: R=0.009991673497
    S  ='Sensitivity analysis'!AL26   <- as written in S61  (pattern 11 of 33 in this row)  fmt 0.00%
        values: S=0.005786764804
    T  ='Sensitivity analysis'!AO26   <- as written in T61  (pattern 12 of 33 in this row)  fmt 0.00%
        values: T=0.007601072989
    U  ='Sensitivity analysis'!AR26   <- as written in U61  (pattern 13 of 33 in this row)  fmt 0.00%
        values: U=0.008201516545
    V  ='Sensitivity analysis'!AU26   <- as written in V61  (pattern 14 of 33 in this row)  fmt 0.00%
        values: V=0.007949608987
    W  ='Sensitivity analysis'!AX26   <- as written in W61  (pattern 15 of 33 in this row)  fmt 0.00%
        values: W=0.009372777046
    X  ='Sensitivity analysis'!BA26   <- as written in X61  (pattern 16 of 33 in this row)  fmt 0.00%
        values: X=0.009032812393
    Y  ='Sensitivity analysis'!BD26   <- as written in Y61  (pattern 17 of 33 in this row)  fmt 0.00%
        values: Y=0.00785243551
    Z  ='Sensitivity analysis'!BG26   <- as written in Z61  (pattern 18 of 33 in this row)  fmt 0.00%
        values: Z=0.01023600303
    AA  ='Sensitivity analysis'!BJ26   <- as written in AA61  (pattern 19 of 33 in this row)  fmt 0.00%
        values: AA=0.01054263919
    AB  ='Sensitivity analysis'!BM26   <- as written in AB61  (pattern 20 of 33 in this row)  fmt 0.00%
        values: AB=0.006249618762
    AC  ='Sensitivity analysis'!BP26   <- as written in AC61  (pattern 21 of 33 in this row)  fmt 0.00%
        values: AC=0.005652847944
    AD  ='Sensitivity analysis'!BS26   <- as written in AD61  (pattern 22 of 33 in this row)  fmt 0.00%
        values: AD=0.009661922378
    AE  ='Sensitivity analysis'!BV26   <- as written in AE61  (pattern 23 of 33 in this row)  fmt 0.00%
        values: AE=0.0176134736
    AF  ='Sensitivity analysis'!BY26   <- as written in AF61  (pattern 24 of 33 in this row)  fmt 0.00%
        values: AF=0.01786319933
    AG  ='Sensitivity analysis'!CB26   <- as written in AG61  (pattern 25 of 33 in this row)  fmt 0.00%
        values: AG=0.0135547339
    AH  ='Sensitivity analysis'!CE26   <- as written in AH61  (pattern 26 of 33 in this row)  fmt 0.00%
        values: AH=0.008849132245
    AI  ='Sensitivity analysis'!CH26   <- as written in AI61  (pattern 27 of 33 in this row)  fmt 0.00%
        values: AI=0.03038150145
    AJ  ='Sensitivity analysis'!CK26   <- as written in AJ61  (pattern 28 of 33 in this row)  fmt 0.00%
        values: AJ=0.02925238577
    AK  ='Sensitivity analysis'!CN26   <- as written in AK61  (pattern 29 of 33 in this row)  fmt 0.00%
        values: AK=0.006750099073
    AL  ='Sensitivity analysis'!CQ26   <- as written in AL61  (pattern 30 of 33 in this row)  fmt 0.00%
        values: AL=0.008016832009
    AM  ='Sensitivity analysis'!CT26   <- as written in AM61  (pattern 31 of 33 in this row)  fmt 0.00%
        values: AM=0.01860043352
    AN  ='Sensitivity analysis (old)'!CW26   <- as written in AN61  (pattern 32 of 33 in this row)  fmt 0.00%
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CZ26   <- as written in AO61  (pattern 33 of 33 in this row)  fmt 0.00%
        values: AO=#REF!
[62] E="Effect of VAS on under-five mortality" | F="%" | G="input" | H="-"
    I  ='Sensitivity analysis'!H27   <- as written in I62  (pattern 1 of 33 in this row)  fmt 0.00%
        values: I=0.1371677549
    J  ='Sensitivity analysis'!K27   <- as written in J62  (pattern 2 of 33 in this row)  fmt 0.00%
        values: J=0.08914018536
    K  ='Sensitivity analysis'!N27   <- as written in K62  (pattern 3 of 33 in this row)  fmt 0.00%
        values: K=0.05934465376
    L  ='Sensitivity analysis'!Q27   <- as written in L62  (pattern 4 of 33 in this row)  fmt 0.00%
        values: L=0.1437893935
    M  ='Sensitivity analysis'!T27   <- as written in M62  (pattern 5 of 33 in this row)  fmt 0.00%
        values: M=0.09599485008
    N  ='Sensitivity analysis'!W27   <- as written in N62  (pattern 6 of 33 in this row)  fmt 0.00%
        values: N=0.1411501226
    O  ='Sensitivity analysis'!Z27   <- as written in O62  (pattern 7 of 33 in this row)  fmt 0.00%
        values: O=0.1107691995
    P  ='Sensitivity analysis'!AC27   <- as written in P62  (pattern 8 of 33 in this row)  fmt 0.00%
        values: P=0.1942906393
    Q  ='Sensitivity analysis'!AF27   <- as written in Q62  (pattern 9 of 33 in this row)  fmt 0.00%
        values: Q=0.04771726914
    R  ='Sensitivity analysis'!AI27   <- as written in R62  (pattern 10 of 33 in this row)  fmt 0.00%
        values: R=0.03069685846
    S  ='Sensitivity analysis'!AL27   <- as written in S62  (pattern 11 of 33 in this row)  fmt 0.00%
        values: S=0.02283024502
    T  ='Sensitivity analysis'!AO27   <- as written in T62  (pattern 12 of 33 in this row)  fmt 0.00%
        values: T=0.04196600088
    U  ='Sensitivity analysis'!AR27   <- as written in U62  (pattern 13 of 33 in this row)  fmt 0.00%
        values: U=0.02356565138
    V  ='Sensitivity analysis'!AU27   <- as written in V62  (pattern 14 of 33 in this row)  fmt 0.00%
        values: V=0.05143625224
    W  ='Sensitivity analysis'!AX27   <- as written in W62  (pattern 15 of 33 in this row)  fmt 0.00%
        values: W=0.0241608156
    X  ='Sensitivity analysis'!BA27   <- as written in X62  (pattern 16 of 33 in this row)  fmt 0.00%
        values: X=0.03124400676
    Y  ='Sensitivity analysis'!BD27   <- as written in Y62  (pattern 17 of 33 in this row)  fmt 0.00%
        values: Y=0.03173892561
    Z  ='Sensitivity analysis'!BG27   <- as written in Z62  (pattern 18 of 33 in this row)  fmt 0.00%
        values: Z=0.03113166613
    AA  ='Sensitivity analysis'!BJ27   <- as written in AA62  (pattern 19 of 33 in this row)  fmt 0.00%
        values: AA=0.04650717283
    AB  ='Sensitivity analysis'!BM27   <- as written in AB62  (pattern 20 of 33 in this row)  fmt 0.00%
        values: AB=0.02914201069
    AC  ='Sensitivity analysis'!BP27   <- as written in AC62  (pattern 21 of 33 in this row)  fmt 0.00%
        values: AC=0.02523484228
    AD  ='Sensitivity analysis'!BS27   <- as written in AD62  (pattern 22 of 33 in this row)  fmt 0.00%
        values: AD=0.0347429126
    AE  ='Sensitivity analysis'!BV27   <- as written in AE62  (pattern 23 of 33 in this row)  fmt 0.00%
        values: AE=0.06449525023
    AF  ='Sensitivity analysis'!BY27   <- as written in AF62  (pattern 24 of 33 in this row)  fmt 0.00%
        values: AF=0.04005106659
    AG  ='Sensitivity analysis'!CB27   <- as written in AG62  (pattern 25 of 33 in this row)  fmt 0.00%
        values: AG=0.05190982577
    AH  ='Sensitivity analysis'!CE27   <- as written in AH62  (pattern 26 of 33 in this row)  fmt 0.00%
        values: AH=0.0431758789
    AI  ='Sensitivity analysis'!CH27   <- as written in AI62  (pattern 27 of 33 in this row)  fmt 0.00%
        values: AI=0.0952641324
    AJ  ='Sensitivity analysis'!CK27   <- as written in AJ62  (pattern 28 of 33 in this row)  fmt 0.00%
        values: AJ=0.0736599162
    AK  ='Sensitivity analysis'!CN27   <- as written in AK62  (pattern 29 of 33 in this row)  fmt 0.00%
        values: AK=0.03124974284
    AL  ='Sensitivity analysis'!CQ27   <- as written in AL62  (pattern 30 of 33 in this row)  fmt 0.00%
        values: AL=0.08853826135
    AM  ='Sensitivity analysis'!CT27   <- as written in AM62  (pattern 31 of 33 in this row)  fmt 0.00%
        values: AM=0.1628203077
    AN  ='Sensitivity analysis (old)'!CW27   <- as written in AN62  (pattern 32 of 33 in this row)  fmt 0.00%
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CZ27   <- as written in AO62  (pattern 33 of 33 in this row)  fmt 0.00%
        values: AO=#REF!
[64] C="Adjustments for other benefits"
[65] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I  ='Sensitivity analysis'!H30   <- as written in I65  (pattern 1 of 33 in this row)  fmt 0%
        values: I=0.6006812
    J  ='Sensitivity analysis'!K30   <- as written in J65  (pattern 2 of 33 in this row)  fmt 0%
        values: J=0.6006812
    K  ='Sensitivity analysis'!N30   <- as written in K65  (pattern 3 of 33 in this row)  fmt 0%
        values: K=0.6006812
    L  ='Sensitivity analysis'!Q30   <- as written in L65  (pattern 4 of 33 in this row)  fmt 0%
        values: L=0.6006812
    M  ='Sensitivity analysis'!T30   <- as written in M65  (pattern 5 of 33 in this row)  fmt 0%
        values: M=0.6006812
    N  ='Sensitivity analysis'!W30   <- as written in N65  (pattern 6 of 33 in this row)  fmt 0%
        values: N=0.6006812
    O  ='Sensitivity analysis'!Z30   <- as written in O65  (pattern 7 of 33 in this row)  fmt 0%
        values: O=0.6006812
    P  ='Sensitivity analysis'!AC30   <- as written in P65  (pattern 8 of 33 in this row)  fmt 0%
        values: P=0.6006812
    Q  ='Sensitivity analysis'!AF30   <- as written in Q65  (pattern 9 of 33 in this row)  fmt 0%
        values: Q=0.6006812
    R  ='Sensitivity analysis'!AI30   <- as written in R65  (pattern 10 of 33 in this row)  fmt 0%
        values: R=0.6006812
    S  ='Sensitivity analysis'!AL30   <- as written in S65  (pattern 11 of 33 in this row)  fmt 0%
        values: S=0.6006812
    T  ='Sensitivity analysis'!AO30   <- as written in T65  (pattern 12 of 33 in this row)  fmt 0%
        values: T=0.6006812
    U  ='Sensitivity analysis'!AR30   <- as written in U65  (pattern 13 of 33 in this row)  fmt 0%
        values: U=0.6006812
    V  ='Sensitivity analysis'!AU30   <- as written in V65  (pattern 14 of 33 in this row)  fmt 0%
        values: V=0.6006812
    W  ='Sensitivity analysis'!AX30   <- as written in W65  (pattern 15 of 33 in this row)  fmt 0%
        values: W=0.6006812
    X  ='Sensitivity analysis'!BA30   <- as written in X65  (pattern 16 of 33 in this row)  fmt 0%
        values: X=0.6006812
    Y  ='Sensitivity analysis'!BD30   <- as written in Y65  (pattern 17 of 33 in this row)  fmt 0%
        values: Y=0.6006812
    Z  ='Sensitivity analysis'!BG30   <- as written in Z65  (pattern 18 of 33 in this row)  fmt 0%
        values: Z=0.6006812
    AA  ='Sensitivity analysis'!BJ30   <- as written in AA65  (pattern 19 of 33 in this row)  fmt 0%
        values: AA=0.6006812
    AB  ='Sensitivity analysis'!BM30   <- as written in AB65  (pattern 20 of 33 in this row)  fmt 0%
        values: AB=0.6006812
    AC  ='Sensitivity analysis'!BP30   <- as written in AC65  (pattern 21 of 33 in this row)  fmt 0%
        values: AC=0.6006812
    AD  ='Sensitivity analysis'!BS30   <- as written in AD65  (pattern 22 of 33 in this row)  fmt 0%
        values: AD=0.6006812
    AE  ='Sensitivity analysis'!BV30   <- as written in AE65  (pattern 23 of 33 in this row)  fmt 0%
        values: AE=0.6006812
    AF  ='Sensitivity analysis'!BY30   <- as written in AF65  (pattern 24 of 33 in this row)  fmt 0%
        values: AF=0.6006812
    AG  ='Sensitivity analysis'!CB30   <- as written in AG65  (pattern 25 of 33 in this row)  fmt 0%
        values: AG=0.6006812
    AH  ='Sensitivity analysis'!CE30   <- as written in AH65  (pattern 26 of 33 in this row)  fmt 0%
        values: AH=0.6006812
    AI  ='Sensitivity analysis'!CH30   <- as written in AI65  (pattern 27 of 33 in this row)  fmt 0%
        values: AI=0.6006812
    AJ  ='Sensitivity analysis'!CK30   <- as written in AJ65  (pattern 28 of 33 in this row)  fmt 0%
        values: AJ=0.6006812
    AK  ='Sensitivity analysis'!CN30   <- as written in AK65  (pattern 29 of 33 in this row)  fmt 0%
        values: AK=0.6006812
    AL  ='Sensitivity analysis'!CQ30   <- as written in AL65  (pattern 30 of 33 in this row)  fmt 0%
        values: AL=0.490352
    AM  ='Sensitivity analysis'!CT30   <- as written in AM65  (pattern 31 of 33 in this row)  fmt 0%
        values: AM=0.6006812
    AN  ='Sensitivity analysis (old)'!CW30   <- as written in AN65  (pattern 32 of 33 in this row)  fmt 0%
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CZ30   <- as written in AO65  (pattern 33 of 33 in this row)  fmt 0%
        values: AO=#REF!
[67] C="Supplemental adjustments"
[68] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I  ='Sensitivity analysis'!H33   <- as written in I68  (pattern 1 of 33 in this row)  fmt 0%
        values: I=0.70625
    J  ='Sensitivity analysis'!K33   <- as written in J68  (pattern 2 of 33 in this row)  fmt 0%
        values: J=0.70625
    K  ='Sensitivity analysis'!N33   <- as written in K68  (pattern 3 of 33 in this row)  fmt 0%
        values: K=0.70625
    L  ='Sensitivity analysis'!Q33   <- as written in L68  (pattern 4 of 33 in this row)  fmt 0%
        values: L=0.70625
    M  ='Sensitivity analysis'!T33   <- as written in M68  (pattern 5 of 33 in this row)  fmt 0%
        values: M=0.70625
    N  ='Sensitivity analysis'!W33   <- as written in N68  (pattern 6 of 33 in this row)  fmt 0%
        values: N=0.70625
    O  ='Sensitivity analysis'!Z33   <- as written in O68  (pattern 7 of 33 in this row)  fmt 0%
        values: O=0.70625
    P  ='Sensitivity analysis'!AC33   <- as written in P68  (pattern 8 of 33 in this row)  fmt 0%
        values: P=0.70625
    Q  ='Sensitivity analysis'!AF33   <- as written in Q68  (pattern 9 of 33 in this row)  fmt 0%
        values: Q=0.70625
    R  ='Sensitivity analysis'!AI33   <- as written in R68  (pattern 10 of 33 in this row)  fmt 0%
        values: R=0.70625
    S  ='Sensitivity analysis'!AL33   <- as written in S68  (pattern 11 of 33 in this row)  fmt 0%
        values: S=0.70625
    T  ='Sensitivity analysis'!AO33   <- as written in T68  (pattern 12 of 33 in this row)  fmt 0%
        values: T=0.70625
    U  ='Sensitivity analysis'!AR33   <- as written in U68  (pattern 13 of 33 in this row)  fmt 0%
        values: U=0.70625
    V  ='Sensitivity analysis'!AU33   <- as written in V68  (pattern 14 of 33 in this row)  fmt 0%
        values: V=0.70625
    W  ='Sensitivity analysis'!AX33   <- as written in W68  (pattern 15 of 33 in this row)  fmt 0%
        values: W=0.70625
    X  ='Sensitivity analysis'!BA33   <- as written in X68  (pattern 16 of 33 in this row)  fmt 0%
        values: X=0.70625
    Y  ='Sensitivity analysis'!BD33   <- as written in Y68  (pattern 17 of 33 in this row)  fmt 0%
        values: Y=0.70625
    Z  ='Sensitivity analysis'!BG33   <- as written in Z68  (pattern 18 of 33 in this row)  fmt 0%
        values: Z=0.70625
    AA  ='Sensitivity analysis'!BJ33   <- as written in AA68  (pattern 19 of 33 in this row)  fmt 0%
        values: AA=0.70625
    AB  ='Sensitivity analysis'!BM33   <- as written in AB68  (pattern 20 of 33 in this row)  fmt 0%
        values: AB=0.70625
    AC  ='Sensitivity analysis'!BP33   <- as written in AC68  (pattern 21 of 33 in this row)  fmt 0%
        values: AC=0.70625
    AD  ='Sensitivity analysis'!BS33   <- as written in AD68  (pattern 22 of 33 in this row)  fmt 0%
        values: AD=0.70625
    AE  ='Sensitivity analysis'!BV33   <- as written in AE68  (pattern 23 of 33 in this row)  fmt 0%
        values: AE=0.70625
    AF  ='Sensitivity analysis'!BY33   <- as written in AF68  (pattern 24 of 33 in this row)  fmt 0%
        values: AF=0.70625
    AG  ='Sensitivity analysis'!CB33   <- as written in AG68  (pattern 25 of 33 in this row)  fmt 0%
        values: AG=0.70625
    AH  ='Sensitivity analysis'!CE33   <- as written in AH68  (pattern 26 of 33 in this row)  fmt 0%
        values: AH=0.70625
    AI  ='Sensitivity analysis'!CH33   <- as written in AI68  (pattern 27 of 33 in this row)  fmt 0%
        values: AI=0.70625
    AJ  ='Sensitivity analysis'!CK33   <- as written in AJ68  (pattern 28 of 33 in this row)  fmt 0%
        values: AJ=0.70625
    AK  ='Sensitivity analysis'!CN33   <- as written in AK68  (pattern 29 of 33 in this row)  fmt 0%
        values: AK=0.70625
    AL  ='Sensitivity analysis'!CQ33   <- as written in AL68  (pattern 30 of 33 in this row)  fmt 0%
        values: AL=0.5005
    AM  ='Sensitivity analysis'!CT33   <- as written in AM68  (pattern 31 of 33 in this row)  fmt 0%
        values: AM=0.48125
    AN  ='Sensitivity analysis (old)'!CW33   <- as written in AN68  (pattern 32 of 33 in this row)  fmt 0%
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CZ33   <- as written in AO68  (pattern 33 of 33 in this row)  fmt 0%
        values: AO=#REF!
[69] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I  ='Sensitivity analysis'!H34   <- as written in I69  (pattern 1 of 33 in this row)  fmt 0%
        values: I=-0.018
    J  ='Sensitivity analysis'!K34   <- as written in J69  (pattern 2 of 33 in this row)  fmt 0%
        values: J=-0.063
    K  ='Sensitivity analysis'!N34   <- as written in K69  (pattern 3 of 33 in this row)  fmt 0%
        values: K=-0.0405
    L  ='Sensitivity analysis'!Q34   <- as written in L69  (pattern 4 of 33 in this row)  fmt 0%
        values: L=-0.018
    M  ='Sensitivity analysis'!T34   <- as written in M69  (pattern 5 of 33 in this row)  fmt 0%
        values: M=-0.0315
    N  ='Sensitivity analysis'!W34   <- as written in N69  (pattern 6 of 33 in this row)  fmt 0%
        values: N=-0.018
    O  ='Sensitivity analysis'!Z34   <- as written in O69  (pattern 7 of 33 in this row)  fmt 0%
        values: O=-0.054
    P  ='Sensitivity analysis'!AC34   <- as written in P69  (pattern 8 of 33 in this row)  fmt 0%
        values: P=-0.063
    Q  ='Sensitivity analysis'!AF34   <- as written in Q69  (pattern 9 of 33 in this row)  fmt 0%
        values: Q=-0.063
    R  ='Sensitivity analysis'!AI34   <- as written in R69  (pattern 10 of 33 in this row)  fmt 0%
        values: R=-0.063
    S  ='Sensitivity analysis'!AL34   <- as written in S69  (pattern 11 of 33 in this row)  fmt 0%
        values: S=-0.063
    T  ='Sensitivity analysis'!AO34   <- as written in T69  (pattern 12 of 33 in this row)  fmt 0%
        values: T=-0.063
    U  ='Sensitivity analysis'!AR34   <- as written in U69  (pattern 13 of 33 in this row)  fmt 0%
        values: U=-0.063
    V  ='Sensitivity analysis'!AU34   <- as written in V69  (pattern 14 of 33 in this row)  fmt 0%
        values: V=-0.063
    W  ='Sensitivity analysis'!AX34   <- as written in W69  (pattern 15 of 33 in this row)  fmt 0%
        values: W=-0.063
    X  ='Sensitivity analysis'!BA34   <- as written in X69  (pattern 16 of 33 in this row)  fmt 0%
        values: X=-0.063
    Y  ='Sensitivity analysis'!BD34   <- as written in Y69  (pattern 17 of 33 in this row)  fmt 0%
        values: Y=-0.063
    Z  ='Sensitivity analysis'!BG34   <- as written in Z69  (pattern 18 of 33 in this row)  fmt 0%
        values: Z=-0.063
    AA  ='Sensitivity analysis'!BJ34   <- as written in AA69  (pattern 19 of 33 in this row)  fmt 0%
        values: AA=-0.063
    AB  ='Sensitivity analysis'!BM34   <- as written in AB69  (pattern 20 of 33 in this row)  fmt 0%
        values: AB=-0.063
    AC  ='Sensitivity analysis'!BP34   <- as written in AC69  (pattern 21 of 33 in this row)  fmt 0%
        values: AC=-0.063
    AD  ='Sensitivity analysis'!BS34   <- as written in AD69  (pattern 22 of 33 in this row)  fmt 0%
        values: AD=-0.063
    AE  ='Sensitivity analysis'!BV34   <- as written in AE69  (pattern 23 of 33 in this row)  fmt 0%
        values: AE=-0.063
    AF  ='Sensitivity analysis'!BY34   <- as written in AF69  (pattern 24 of 33 in this row)  fmt 0%
        values: AF=-0.063
    AG  ='Sensitivity analysis'!CB34   <- as written in AG69  (pattern 25 of 33 in this row)  fmt 0%
        values: AG=-0.063
    AH  ='Sensitivity analysis'!CE34   <- as written in AH69  (pattern 26 of 33 in this row)  fmt 0%
        values: AH=-0.063
    AI  ='Sensitivity analysis'!CH34   <- as written in AI69  (pattern 27 of 33 in this row)  fmt 0%
        values: AI=-0.063
    AJ  ='Sensitivity analysis'!CK34   <- as written in AJ69  (pattern 28 of 33 in this row)  fmt 0%
        values: AJ=-0.063
    AK  ='Sensitivity analysis'!CN34   <- as written in AK69  (pattern 29 of 33 in this row)  fmt 0%
        values: AK=-0.063
    AL  ='Sensitivity analysis'!CQ34   <- as written in AL69  (pattern 30 of 33 in this row)  fmt 0%
        values: AL=-0.072
    AM  ='Sensitivity analysis'!CT34   <- as written in AM69  (pattern 31 of 33 in this row)  fmt 0%
        values: AM=-0.108
    AN  ='Sensitivity analysis (old)'!CW34   <- as written in AN69  (pattern 32 of 33 in this row)  fmt 0%
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CZ34   <- as written in AO69  (pattern 33 of 33 in this row)  fmt 0%
        values: AO=#REF!
[70] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I  ='Sensitivity analysis'!H35   <- as written in I70  (pattern 1 of 33 in this row)  fmt 0%
        values: I=-0.08625886337
    J  ='Sensitivity analysis'!K35   <- as written in J70  (pattern 2 of 33 in this row)  fmt 0%
        values: J=-0.04364442827
    K  ='Sensitivity analysis'!N35   <- as written in K70  (pattern 3 of 33 in this row)  fmt 0%
        values: K=-0.03079788061
    L  ='Sensitivity analysis'!Q35   <- as written in L70  (pattern 4 of 33 in this row)  fmt 0%
        values: L=-0.0652595573
    M  ='Sensitivity analysis'!T35   <- as written in M70  (pattern 5 of 33 in this row)  fmt 0%
        values: M=-0.04861652261
    N  ='Sensitivity analysis'!W35   <- as written in N70  (pattern 6 of 33 in this row)  fmt 0%
        values: N=-0.05694293081
    O  ='Sensitivity analysis'!Z35   <- as written in O70  (pattern 7 of 33 in this row)  fmt 0%
        values: O=-0.07528030806
    P  ='Sensitivity analysis'!AC35   <- as written in P70  (pattern 8 of 33 in this row)  fmt 0%
        values: P=-0.07900539802
    Q  ='Sensitivity analysis'!AF35   <- as written in Q70  (pattern 9 of 33 in this row)  fmt 0%
        values: Q=-0.03346761735
    R  ='Sensitivity analysis'!AI35   <- as written in R70  (pattern 10 of 33 in this row)  fmt 0%
        values: R=-0.03138312211
    S  ='Sensitivity analysis'!AL35   <- as written in S70  (pattern 11 of 33 in this row)  fmt 0%
        values: S=-0.006823463553
    T  ='Sensitivity analysis'!AO35   <- as written in T70  (pattern 12 of 33 in this row)  fmt 0%
        values: T=-0.02463389094
    U  ='Sensitivity analysis'!AR35   <- as written in U70  (pattern 13 of 33 in this row)  fmt 0%
        values: U=-0.01732204785
    V  ='Sensitivity analysis'!AU35   <- as written in V70  (pattern 14 of 33 in this row)  fmt 0%
        values: V=-0.02550283351
    W  ='Sensitivity analysis'!AX35   <- as written in W70  (pattern 15 of 33 in this row)  fmt 0%
        values: W=-0.0206448041
    X  ='Sensitivity analysis'!BA35   <- as written in X70  (pattern 16 of 33 in this row)  fmt 0%
        values: X=-0.01935582859
    Y  ='Sensitivity analysis'!BD35   <- as written in Y70  (pattern 17 of 33 in this row)  fmt 0%
        values: Y=-0.02241344199
    Z  ='Sensitivity analysis'!BG35   <- as written in Z70  (pattern 18 of 33 in this row)  fmt 0%
        values: Z=-0.03271579084
    AA  ='Sensitivity analysis'!BJ35   <- as written in AA70  (pattern 19 of 33 in this row)  fmt 0%
        values: AA=-0.04106130405
    AB  ='Sensitivity analysis'!BM35   <- as written in AB70  (pattern 20 of 33 in this row)  fmt 0%
        values: AB=-0.01593397242
    AC  ='Sensitivity analysis'!BP35   <- as written in AC70  (pattern 21 of 33 in this row)  fmt 0%
        values: AC=-0.009273750668
    AD  ='Sensitivity analysis'!BS35   <- as written in AD70  (pattern 22 of 33 in this row)  fmt 0%
        values: AD=-0.02694287142
    AE  ='Sensitivity analysis'!BV35   <- as written in AE70  (pattern 23 of 33 in this row)  fmt 0%
        values: AE=-0.03532860174
    AF  ='Sensitivity analysis'!BY35   <- as written in AF70  (pattern 24 of 33 in this row)  fmt 0%
        values: AF=-0.04388458405
    AG  ='Sensitivity analysis'!CB35   <- as written in AG70  (pattern 25 of 33 in this row)  fmt 0%
        values: AG=-0.04350210937
    AH  ='Sensitivity analysis'!CE35   <- as written in AH70  (pattern 26 of 33 in this row)  fmt 0%
        values: AH=-0.03324923045
    AI  ='Sensitivity analysis'!CH35   <- as written in AI70  (pattern 27 of 33 in this row)  fmt 0%
        values: AI=-0.03863724334
    AJ  ='Sensitivity analysis'!CK35   <- as written in AJ70  (pattern 28 of 33 in this row)  fmt 0%
        values: AJ=-0.03795439102
    AK  ='Sensitivity analysis'!CN35   <- as written in AK70  (pattern 29 of 33 in this row)  fmt 0%
        values: AK=-0.02209748037
    AL  ='Sensitivity analysis'!CQ35   <- as written in AL70  (pattern 30 of 33 in this row)  fmt 0%
        values: AL=-0.05726791432
    AM  ='Sensitivity analysis'!CT35   <- as written in AM70  (pattern 31 of 33 in this row)  fmt 0%
        values: AM=-0.1380841158
    AN  ='Sensitivity analysis (old)'!CW35   <- as written in AN70  (pattern 32 of 33 in this row)  fmt 0%
        values: AN=#REF!
    AO  ='Sensitivity analysis (old)'!CZ35   <- as written in AO70  (pattern 33 of 33 in this row)  fmt 0%
        values: AO=#REF!
[72] A="Copy of simple CEA (for Sensitivity analysis)"
[74] C="Grant"
[75] E="Grant size" | F="$" | G="input" | I:AO="-"
    H  entered values: H=1000000  fmt "$"#,##0
[77] C="Under-five mortality benefits"
[78] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:AO  entered values: I=2.342461127, J=1.726098382, K=1.221941977, L=0.7726989139, M=2.041753339, N=1.177144295, O=1.238651587, P=0.6131335083, Q=1.060714923, R=1.022, S=0.9858121425, T=1.102435308, U=0.9858121425, V=1.333260235, W=0.9858121425, X=1.3104, Y=0.9858121425, Z=0.9858121425, AA=0.7844320475, AB=0.9858121425, AC=0.9858121425, AD=0.9858121425, AE=1.193538285, AF=0.8215229835, AG=0.9036697511, AH=0.9908776309, AI=1.012276181, AJ=1.040016799, AK=0.8337080659, AL=2.136372, AM=1.358, AN=1.5253, AO=1.424248  fmt "$"#,##0.00
[79] E="Number of people under age five reached" | F="#" | G="calc" | H="-"
    I:AO  =IFERROR($H75/I78,I75/I78)   <- as written in I79  fmt #,##0
        values: I=426901.4279, J=579341.2534, K=818369.4636, L=1294165.143, M=489775.1265, N=849513.5258, O=807329.527, P=1630966.154, Q=942760.3766, R=978473.5812, S=1014392.05, T=907082.7039, U=1014392.05, V=750041.1199, W=1014392.05, X=763125.7631, Y=1014392.05, Z=1014392.05, AA=1274807.682, AB=1014392.05, AC=1014392.05, AD=1014392.05, AE=837844.9294, AF=1217251.398, AG=1106598.953, AH=1009206.353, AI=987872.6959, AJ=961522.9298, AK=1199460.628, AL=468083.2739, AM=736377.025, AN=655608.7327, AO=702124.9108
[80] E="Proportion of reached children who would have received VAS in the absence of the program" | F="%" | G="input" | H="-"
    I:AO  entered values: I=0.29, J=0.225, K=0.4, L=0.2, M=0.183, N=0.33, O=0.214, P=0.15, Q=0.4566666667, R=0.4566666667, S=0.4566666667, T=0.4566666667, U=0.4566666667, V=0.4566666667, W=0.4566666667, X=0.4566666667, Y=0.4566666667, Z=0.4566666667, AA=0.4566666667, AB=0.4566666667, AC=0.4566666667, AD=0.4566666667, AE=0.4566666667, AF=0.43, AG=0.4, AH=0.53, AI=0.38, AJ=0.43, AK=0.57, AL=0.3, AM=0.1, AN=0.3, AO=0.3  fmt 0%
[81] E="Number of additional children receiving VAS as a result of the program" | F="#" | G="calc" | H="-"
    I:AO  =I79*(1-I80)   <- as written in I81  fmt #,##0
        values: I=303100.0138, J=448989.4714, K=491021.6782, L=1035332.114, M=400146.2784, N=569174.0623, O=634561.0082, P=1386321.231, Q=512233.138, R=531637.3125, S=551153.0137, T=492848.2691, U=551153.0137, V=407522.3418, W=551153.0137, X=414631.6646, Y=551153.0137, Z=551153.0137, AA=692645.5071, AB=551153.0137, AC=551153.0137, AD=551153.0137, AE=455229.0783, AF=693833.2968, AG=663959.3715, AH=474326.9859, AI=612481.0714, AJ=548068.07, AK=515768.0699, AL=327658.2917, AM=662739.3225, AN=458926.1129, AO=491487.4376
[82] E="Mortality rate among people under age five" | F="%" | G="input" | H="-"
    I:AO  entered values: I=0.00791376435, J=0.007974420725, K=0.00698802485, L=0.008000689165, M=0.01103947453, N=0.005591435732, O=0.01138621406, P=0.01442794725, Q=0.01210388402, R=0.007993338797, S=0.004629411843, T=0.006080858391, U=0.006561213236, V=0.00635968719, W=0.007498221637, X=0.007226249914, Y=0.006281948408, Z=0.008188802422, AA=0.008434111352, AB=0.00499969501, AC=0.004522278355, AD=0.007729537902, AE=0.01409077888, AF=0.01429055947, AG=0.01084378712, AH=0.007079305796, AI=0.02430520116, AJ=0.02340190862, AK=0.005400079258, AL=0.006413465607, AM=0.01488034682, AN=0.006299539017, AO=0.006435961068  fmt 0.00%
[83] E="Effect of VAS on under-five mortality" | F="%" | G="input" | H="-"
    I:AO  entered values: I=0.07838157426, J=0.05093724878, K=0.03391123072, L=0.0821653677, M=0.05485420005, N=0.08065721292, O=0.06329668544, P=0.1110232225, Q=0.02726701094, R=0.01754106198, S=0.0130458543, T=0.02398057193, U=0.0134660865, V=0.02939214414, W=0.01380618035, X=0.01785371815, Y=0.01813652892, Z=0.01778952351, AA=0.02657552733, AB=0.01665257754, AC=0.01441990987, AD=0.01985309291, AE=0.0368544287, AF=0.02288632376, AG=0.02966275758, AH=0.0246719308, AI=0.05443664709, AJ=0.04209138069, AK=0.01785699591, AL=0.04918792297, AM=0.09304017585, AN=0.05033091586, AO=0.04692281792  fmt 0.0%
[84] E="Number of deaths averted among people under age five" | F="#" | G="calc" | H="-"
    I:AO  =I81*I82*I83   <- as written in I84  fmt #,##0
        values: I=188.0109102, J=182.3773018, K=116.3586459, L=680.606177, M=242.3131982, N=256.6915954, O=457.3342165, P=2220.660916, Q=169.0557539, R=74.54174545, S=33.28668366, T=71.86834803, U=48.69649897, V=76.17604957, W=57.05635216, X=53.4938822, Y=62.79437245, Z=80.2891564, AA=155.2502267, AB=45.88779225, AC=35.94115447, AD=84.57731477, AE=236.4039227, AF=226.9239876, AG=213.566933, AH=82.84601905, AI=810.3698213, AJ=539.8572674, AK=49.73509888, AL=103.3647401, AM=917.5427661, AN=145.507833, AO=148.4259768
[86] C="Initial cost-effectiveness estimate"
[87] E="Cost per under-five death averted" | F="$" | G="calc" | H="-"
    I:AO  =IFERROR($H75/I84,I75/I84)   <- as written in I87  fmt "$"#,##0
        values: I=5318.840267, J=5483.138472, K=8594.118574, L=1469.278467, M=4126.890353, N=3895.725524, O=2186.584699, P=450.3163868, Q=5915.20831, R=13415.30164, S=30042.04355, T=13914.33124, U=20535.35719, V=13127.48568, W=17526.53232, X=18693.72644, Y=15924.99393, Z=12454.98203, AA=6441.214428, AB=21792.28834, AC=27823.25762, AD=11823.5014, AE=4230.048252, AF=4406.761976, AG=4682.37281, AH=12070.58603, AI=1234.004492, AJ=1852.341462, AK=20106.52482, AL=9674.478926, AM=1089.867456, AN=6872.482252, AO=6737.365129
[88] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input" | I:AO="-"
    H  entered values: H=118.73259  fmt 0
[89] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AO  =IFERROR(((I84*$H88)/$H75)/'Main CEA'!$H$96,((I84*$H88)/I75)/'Main CEA'!$H$96)   <- as written in I89  fmt #,##0.0
        values: I=6.654649671, J=6.455247996, K=4.11851644, L=24.09006831, M=8.576680165, N=9.085603802, O=16.18735312, P=78.60033449, Q=5.983731558, R=2.638406469, S=1.178182788, T=2.543781517, U=1.723613488, V=2.696252694, W=2.019510648, X=1.893416957, Y=2.222607983, Z=2.841836187, AA=5.495084666, AB=1.624199261, AC=1.272137832, AD=2.993615632, AE=8.367521248, AF=8.031978768, AG=7.559205571, AH=2.932336388, AI=28.68305492, AJ=19.10825804, AK=1.760374751, AL=3.658596902, AM=32.4764433, AN=5.150252461, AO=5.253540213
[91] C="Adjustments for other benefits"
[92] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AO  entered values: I=0.245176, J=0.245176, K=0.245176, L=0.245176, M=0.245176, N=0.245176, O=0.245176, P=0.245176, Q=0.245176, R=0.245176, S=0.245176, T=0.245176, U=0.245176, V=0.245176, W=0.245176, X=0.245176, Y=0.245176, Z=0.245176, AA=0.245176, AB=0.245176, AC=0.245176, AD=0.245176, AE=0.245176, AF=0.245176, AG=0.245176, AH=0.245176, AI=0.245176, AJ=0.245176, AK=0.245176, AL=0.245176, AM=0.245176, AN=0.245176, AO=0.245176  fmt 0%
[94] C="Percentage of program impact coming from different benefits"
[95] E="Mortalities averted for people under age five" | F="%" | G="input" | H="-"
    I:AO  =1-I96   <- as written in I95  fmt 0%
        values: I=0.8030993209, J=0.8030993209, K=0.8030993209, L=0.8030993209, M=0.8030993209, N=0.8030993209, O=0.8030993209, P=0.8030993209, Q=0.8030993209, R=0.8030993209, S=0.8030993209, T=0.8030993209, U=0.8030993209, V=0.8030993209, W=0.8030993209, X=0.8030993209, Y=0.8030993209, Z=0.8030993209, AA=0.8030993209, AB=0.8030993209, AC=0.8030993209, AD=0.8030993209, AE=0.8030993209, AF=0.8030993209, AG=0.8030993209, AH=0.8030993209, AI=0.8030993209, AJ=0.8030993209, AK=0.8030993209, AL=0.8030993209, AM=0.8030993209, AN=0.8030993209, AO=0.8030993209
[96] E="Developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AO  =I92/(1*(1+I92))   <- as written in I96  fmt 0%
        values: I=0.1969006791, J=0.1969006791, K=0.1969006791, L=0.1969006791, M=0.1969006791, N=0.1969006791, O=0.1969006791, P=0.1969006791, Q=0.1969006791, R=0.1969006791, S=0.1969006791, T=0.1969006791, U=0.1969006791, V=0.1969006791, W=0.1969006791, X=0.1969006791, Y=0.1969006791, Z=0.1969006791, AA=0.1969006791, AB=0.1969006791, AC=0.1969006791, AD=0.1969006791, AE=0.1969006791, AF=0.1969006791, AG=0.1969006791, AH=0.1969006791, AI=0.1969006791, AJ=0.1969006791, AK=0.1969006791, AL=0.1969006791, AM=0.1969006791, AN=0.1969006791, AO=0.1969006791
[98] C="Supplemental adjustments"
[99] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AO  entered values: I=0.565, J=0.565, K=0.565, L=0.565, M=0.565, N=0.565, O=0.565, P=0.565, Q=0.565, R=0.565, S=0.565, T=0.565, U=0.565, V=0.565, W=0.565, X=0.565, Y=0.565, Z=0.565, AA=0.565, AB=0.565, AC=0.565, AD=0.565, AE=0.565, AF=0.565, AG=0.565, AH=0.565, AI=0.565, AJ=0.565, AK=0.565, AL=0.385, AM=0.385, AN=0.385, AO=0.385  fmt 0%
[100] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AO  entered values: I=-0.04, J=-0.14, K=-0.09, L=-0.04, M=-0.07, N=-0.04, O=-0.12, P=-0.14, Q=-0.14, R=-0.14, S=-0.14, T=-0.14, U=-0.14, V=-0.14, W=-0.14, X=-0.14, Y=-0.14, Z=-0.14, AA=-0.14, AB=-0.14, AC=-0.14, AD=-0.14, AE=-0.14, AF=-0.14, AG=-0.14, AH=-0.14, AI=-0.14, AJ=-0.14, AK=-0.14, AL=-0.24, AM=-0.24, AN=-0.24, AO=-0.24  fmt 0%
[101] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:AO  entered values: I=-0.01833780533, J=-0.03518310036, K=-0.06549112545, L=-0.01067378404, M=-0.02315151842, N=-0.02420126536, O=-0.01378466208, P=-0.004246113154, Q=-0.05351980769, R=-0.1137931762, S=-0.271815346, T=-0.1258945236, U=-0.1858004503, V=-0.1129104999, W=-0.15857711, X=-0.1526666188, Y=-0.1440866607, Z=-0.1056474168, AA=-0.06321315743, AB=-0.1971729515, AC=-0.2517401449, AD=-0.1069770477, AE=-0.03638296582, AF=-0.03737966207, AG=-0.03971748741, AH=-0.1023868385, AI=-0.01116506464, AJ=-0.01675967331, AK=-0.188136041, AL=-0.06669371383, AM=-0.003794598344, AN=-0.04737736968, AO=-0.04644590218  fmt 0%
[102] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AO  entered values: I=-0.4312943169, J=-0.2182221413, K=-0.153989403, L=-0.3262977865, M=-0.243082613, N=-0.284714654, O=-0.3764015403, P=-0.3950269901, Q=-0.1673380867, R=-0.1569156105, S=-0.03411731776, T=-0.1231694547, U=-0.08661023924, V=-0.1275141675, W=-0.1032240205, X=-0.09677914294, Y=-0.11206721, Z=-0.1635789542, AA=-0.2053065202, AB=-0.07966986212, AC=-0.04636875334, AD=-0.1347143571, AE=-0.1766430087, AF=-0.2194229203, AG=-0.2175105468, AH=-0.1662461523, AI=-0.1931862167, AJ=-0.1897719551, AK=-0.1104874018, AL=-0.1636226123, AM=-0.6904205789, AN=-0.2624949456, AO=-0.3842303164  fmt 0%
[104] C="Final cost-effectiveness estimate"
[105] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AO  =I89/I95*(1+I100)*(1+I99)*(1+SUM(I101:I102))   <- as written in I105  fmt #,##0.0
        values: I=6.851640881, J=8.076838564, K=5.700474683, L=29.88040629, M=11.40524853, N=11.7462976, O=16.9278126, P=79.13069972, Q=7.813260623, R=3.22467699, S=1.370433022, T=3.201299299, U=2.101695181, V=3.432218904, W=2.498406249, X=2.381616763, Y=2.770700045, Z=3.480370199, AA=6.736286817, AB=1.96840994, AC=1.496399104, AD=3.804394552, AE=11.03572213, AF=10.00392157, AG=9.409687367, AH=3.594120969, AI=38.24637745, AJ=25.40939075, AK=2.06918781, AL=3.690803672, AM=13.01602859, AN=4.658564093, AO=3.920175347
[107] A="Cost-effectiveness estimates from 25th percentile values (for Sensitivity analysis)"
[109] C="Under-five mortality benefits"
[110] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:AO  entered values: I=15.22586862, J=17.94853014, K=12.66772152, L=45.96985583, M=25.34499673, N=26.10288355, O=37.61736133, P=98.91337465, Q=14.20592841, R=5.863049073, S=2.491696403, T=5.82054418, U=3.821263965, V=6.240398007, W=4.542556817, X=4.330212296, Y=5.037636445, Z=6.327945817, AA=10.36351818, AB=3.578927164, AC=2.720725643, AD=6.917081003, AE=20.06494933, AF=16.67320262, AG=17.10852249, AH=6.534765398, AI=69.53886808, AJ=46.19889226, AK=3.448646351, AL=8.201785937, AM=28.92450797, AN=#REF!, AO=#REF!  fmt #,##0.0
[111] E="Proportion of reached children who would have received VAS in the absence of the program" | F="%" | G="input" | H="-"
    I:AO  entered values: I=7.971063898, J=8.89754958, K=7.220601266, L=31.74793168, M=11.91618133, N=13.19267006, O=18.31046599, P=79.13069972, Q=10.1117014, R=4.173285958, S=1.773575742, T=4.143031209, U=2.719954591, V=4.441880845, W=3.233366861, X=3.082221203, Y=3.585761807, Z=4.504196893, AA=8.717912295, AB=2.547460594, AC=1.93659749, AD=4.923540065, AE=14.28212014, AF=11.89062608, AG=10.97796859, AH=4.607357199, AI=44.10670947, AJ=30.20151268, AK=2.754907027, AL=4.323512872, AM=13.59451875, AN=#REF!, AO=#REF!  fmt #,##0.0
[112] E="Mortality rate among people under age five" | F="%" | G="input" | H="-"
    I:AO  entered values: I=5.138730661, J=6.057628923, K=4.275356013, L=22.41030472, M=8.553936395, N=8.809723198, O=12.69585945, P=59.34802479, Q=5.859945467, R=2.418507743, S=1.027824766, T=2.400974474, U=1.576271386, V=2.574164178, W=1.873804687, X=1.786212572, Y=2.078025034, Z=2.61027765, AA=5.052215113, AB=1.476307455, AC=1.122299328, AD=2.853295914, AE=8.276791598, AF=7.502941177, AG=7.057265525, AH=2.695590726, AI=28.68478308, AJ=19.05704306, AK=1.551890858, AL=2.768102754, AM=9.762021441, AN=#REF!, AO=#REF!  fmt #,##0.0
[113] E="Effect of VAS on under-five mortality" | F="%" | G="input" | H="-"
    I:AO  entered values: I=1.370328176, J=1.615367713, K=1.140094937, L=5.976081258, M=2.281049705, N=2.34925952, O=3.38556252, P=15.82613994, Q=1.562652125, R=0.6449353981, S=0.2740866044, T=0.6402598598, U=0.4203390362, V=0.6864437807, W=0.4996812499, X=0.4763233526, Y=0.554140009, Z=0.6960740399, AA=1.347257363, AB=0.393681988, AC=0.2992798208, AD=0.7608789103, AE=2.207144426, AF=2.000784314, AG=1.881937473, AH=0.7188241937, AI=7.649275489, AJ=5.081878149, AK=0.4138375621, AL=0.7381607343, AM=2.603205718, AN=#REF!, AO=#REF!  fmt #,##0.0
[115] C="Adjustments for other benefits"
[116] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AO  entered values: I=5.772366687, J=6.804570566, K=4.802532814, L=25.17362846, M=9.608687583, N=9.896014418, O=14.26133436, P=66.66598891, Q=6.582511565, R=2.716724119, S=1.154561668, T=2.697028894, U=1.770635014, V=2.891573917, W=2.10485594, X=2.006463197, Y=2.334257869, Z=2.932140395, AA=5.675183258, AB=1.658344937, AC=1.260685504, AD=3.205124255, AE=9.297369185, AF=8.428098409, AG=7.927468301, AH=3.027973081, AI=32.22178729, AJ=21.40688971, AK=1.743248222, AL=2.964081922, AM=10.96573669, AN=#REF!, AO=#REF!  fmt #,##0.0
[118] C="Supplemental adjustments"
[119] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AO  entered values: I=6.109562204, J=7.202062758, K=5.083075029, L=26.64415781, M=10.16998359, N=10.47409476, O=15.09441692, P=70.56031403, Q=6.967032076, R=2.875422837, S=1.222005931, T=2.854577106, U=1.874067492, V=3.060486569, W=2.22781209, X=2.123671689, Y=2.470614641, Z=3.103422756, AA=6.00670176, AB=1.755217937, AC=1.334329041, AD=3.392353097, AE=9.840479382, AF=8.920429745, AG=8.390555093, AH=3.204853554, AI=34.10403816, AJ=22.65738325, AK=1.845080888, AL=3.383014629, AM=11.93057638, AN=#REF!, AO=#REF!  fmt #,##0.0
[120] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AO  entered values: I=6.623252851, J=7.024971216, K=5.249448115, L=28.88439275, M=10.71848087, N=11.35475434, O=15.08114213, P=68.82530627, Q=6.795719704, R=2.804719057, S=1.191958024, T=2.784385902, U=1.827986041, V=2.985232256, W=2.173032412, X=2.071452719, Y=2.40986469, Z=3.027112685, AA=5.859002953, AB=1.712058878, AC=1.30151922, AD=3.308938517, AE=9.598511806, AF=8.701085272, AG=8.18423971, AH=3.126049401, AI=33.26545387, AJ=22.10026079, AK=1.799712189, AL=2.874941807, AM=9.727768734, AN=#REF!, AO=#REF!  fmt #,##0.0
[121] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AO  entered values: I=4.167005846, J=6.896449212, K=5.138148742, L=22.52784794, M=9.516078062, N=9.326662165, O=11.70355008, P=53.11325127, Q=6.974224923, R=2.877763337, S=1.336750772, T=2.938758764, U=1.976605161, V=3.144125993, W=2.323727346, X=2.228069679, Y=2.561984417, Z=3.090841011, AA=5.790941082, AB=1.859980576, AC=1.446971094, AD=3.46646711, AE=9.797191317, AF=8.52713382, AG=8.031938651, AH=3.185633319, AI=33.60320214, AJ=22.37083878, AK=1.906208892, AL=3.180809341, AM=8.607765003, AN=#REF!, AO=#REF!  fmt #,##0.0
[123] A="Cost-effectiveness estimates from 75th percentile values (for Sensitivity analysis)"
[125] C="Under-five mortality benefits"
[126] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:AO  entered values: I=4.567760587, J=4.487132536, K=3.16693038, L=16.60022572, M=6.708969722, N=6.525720888, O=9.404340333, P=43.96149984, Q=4.340700346, R=1.791487217, S=0.7613516788, T=1.77849961, U=1.167608434, V=1.90678828, W=1.388003472, X=1.360923865, Y=1.539277803, Z=1.933539, AA=3.849306753, AB=1.093561078, AC=0.8313328354, AD=2.113552529, AE=6.130956739, AF=5.557734206, AG=5.227604093, AH=1.996733871, AI=21.24798747, AJ=14.11632819, AK=1.149548784, AL=2.050446484, AM=7.231126993, AN=#REF!, AO=#REF!  fmt #,##0.0
[127] E="Proportion of reached children who would have received VAS in the absence of the program" | F="%" | G="input" | H="-"
    I:AO  entered values: I=5.732217864, J=7.138883118, K=4.180348101, L=26.89236566, M=10.38338293, N=10.29992513, O=15.08427474, P=73.54500327, Q=5.514819844, R=2.276068023, S=0.9672903016, T=2.259567389, U=1.48343577, V=2.422556962, W=1.763445638, X=1.681012323, Y=1.955638283, Z=2.456543506, AA=4.754661339, AB=1.389359286, AC=1.056200717, AD=2.685249038, AE=7.789324117, AF=8.117217063, AG=7.841406139, AH=2.580884738, AI=32.38604542, AJ=20.61726881, AK=1.383468594, AL=3.058094471, AM=11.85904827, AN=#REF!, AO=#REF!  fmt #,##0.0
[128] E="Mortality rate among people under age five" | F="%" | G="input" | H="-"
    I:AO  entered values: I=8.564551101, J=10.09604821, K=7.125593354, L=37.35050786, M=14.25656066, N=14.682872, O=21.15976575, P=98.91337465, Q=9.766575778, R=4.030846238, S=1.713041277, T=4.001624124, U=2.627118976, V=4.290273629, W=3.123007812, X=2.977020954, Y=3.463375056, Z=4.350462749, AA=8.420358522, AB=2.460512425, AC=1.87049888, AD=4.755493189, AE=13.79465266, AF=12.50490196, AG=11.76210921, AH=4.492651211, AI=47.80797181, AJ=31.76173843, AK=2.586484763, AL=4.613504589, AM=16.27003574, AN=#REF!, AO=#REF!  fmt #,##0.0
[129] E="Effect of VAS on under-five mortality" | F="%" | G="input" | H="-"
    I:AO  entered values: I=11.99037154, J=14.13446749, K=9.975830696, L=52.29071101, M=19.95918492, N=20.5560208, O=29.62367205, P=138.4787245, Q=13.67320609, R=5.643184733, S=2.398257788, T=5.602273773, U=3.677966567, V=6.006383081, W=4.372210936, X=4.167829335, Y=4.848725079, Z=6.090647849, AA=11.78850193, AB=3.444717395, AC=2.618698432, AD=6.657690465, AE=19.31251373, AF=17.50686275, AG=16.46695289, AH=6.289711695, AI=66.93116053, AJ=44.4664338, AK=3.621078668, AL=6.643446609, AM=22.77805003, AN=#REF!, AO=#REF!  fmt #,##0.0
[131] C="Adjustments for other benefits"
[132] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AO  entered values: I=8.807825357, J=10.38282431, K=7.327994321, L=38.41144111, M=14.66151524, N=15.09993586, O=21.7608044, P=101.7229881, Q=10.04399329, R=4.14534157, S=1.761699851, T=4.115289407, U=2.701741733, V=4.412137941, W=3.211716186, X=3.061582602, Y=3.56175149, Z=4.47403672, AA=8.659537018, AB=2.530402758, AC=1.923630003, AD=4.890571964, AE=14.18648684, AF=12.86010105, AG=12.09620942, AH=4.620264015, AI=49.1659471, AJ=32.66392387, AK=2.659953314, AL=4.417525421, AM=16.73218265, AN=#REF!, AO=#REF!  fmt #,##0.0
[134] C="Supplemental adjustments"
[135] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AO  entered values: I=7.470039778, J=8.805818403, K=6.214974395, L=32.57728002, M=12.43463597, N=12.80646663, O=18.45564233, P=86.27268779, Q=8.518451078, R=3.515722118, S=1.494122264, T=3.490234459, U=2.291384922, V=3.741995849, W=2.723901382, X=2.596570992, Y=3.020771215, Z=3.794493069, AA=7.344274366, AB=2.146069943, AC=1.631457489, AD=4.14776243, AE=12.03175775, AF=10.90683142, AG=10.25896426, AH=3.918510481, AI=41.69832685, AJ=27.70273033, AK=2.255943579, AL=3.998592714, AM=13.92057209, AN=#REF!, AO=#REF!  fmt #,##0.0
[136] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AO  entered values: I=7.008657651, J=8.799997366, K=6.010555449, L=30.5651656, M=11.87740129, N=12.01548358, O=18.19739854, P=86.21565772, Q=8.512820004, R=3.51339807, S=1.493134583, T=3.487927259, U=2.289870215, V=3.739522224, W=2.722100762, X=2.594854543, Y=3.018774351, Z=3.791984741, AA=7.339419474, AB=2.144651295, AC=1.630379024, AD=4.145020575, AE=12.02380423, AF=10.89962152, AG=10.25218263, AH=3.915920172, AI=41.6707624, AJ=27.68441759, AK=2.254452301, AL=4.506665536, AM=15.27670724, AN=#REF!, AO=#REF!  fmt #,##0.0
[137] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AO  entered values: I=11.14705694, J=9.965461528, K=6.60019619, L=41.64449965, M=14.42792127, N=15.61771429, O=25.28663263, P=120.7586172, Q=9.155717743, R=3.779738836, S=1.424324622, T=3.621364154, U=2.301839212, V=3.89316756, W=2.777892495, X=2.627292097, Y=3.104645049, Z=4.103616901, AA=8.248839993, AB=2.141896924, AC=1.57548392, AD=4.345078457, AE=13.01737143, AF=12.36678197, AG=11.61408531, AH=4.247701209, AI=45.67545793, AJ=30.27107389, AK=2.32995408, AL=4.200798002, AM=36.52676771, AN=#REF!, AO=#REF!  fmt #,##0.0
```
