# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AS="Nigeria"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kogi" | AH="Kwara" | AI="Lagos" | AJ="Nasarawa" | AK="Niger" | AL="Ogun" | AM="Ondo" | AN="Osun" | AO="Oyo" | AP="Plateau" | AQ="Rivers" | AR="Taraba" | AS="Yobe"
[4] E="Final cost-effectiveness estimate (pulled from below for visibility)" | G="feed"
    F,H:AS  =F241   <- as written in F4
        values: F=xcash, H=-, I=23.79888889, J=10.80064073, K=19.89994382, L=5.656827509, M=13.12917563, N=20.32981152, O=31.53213901, P=51.33089054, Q=38.10262623, R=1.867786341, S=4.225686691, T=1.768109683, U=2.150636078, V=2.992986954, W=3.694768058, X=7.445203475, Y=1.470093695, Z=2.491823062, AA=0.9010486621, AB=1.689729482, AC=1.163916063, AD=0.9454095081, AE=1.452673546, AF=1.113372117, AG=2.326412741, AH=2.58552318, AI=1.057455961, AJ=4.122478511, AK=8.328347179, AL=3.316423642, AM=2.891797582, AN=1.109345771, AO=1.997283971, AP=2.667363328, AQ=1.639182556, AR=7.705572783, AS=6.722833091
[5] A="Grantee costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:AS  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[10] C="Spending attributable to grantee"
[11] E="Total spending contributed by grantee" | F="$" | G="calc" | H="-"
    I:AS  =IF(I8="-",$H8,I8)   <- as written in I11  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000, AP=1000000, AQ=1000000, AR=1000000, AS=1000000
[13] C="Cost per child enrolled"
[14] E="Cost per infant enrolled in the program"
    F:AS  =Inputs!F11   <- as written in F14
        values: F=$, G=input, H=21.27455, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[16] A="Outputs"
[18] C="Total children enrolled"
[19] E="Total children enrolled in the program" | F="#" | G="calc" | H="-"
    I:AS  =I11/$H14   <- as written in I19  fmt #,##0
        values: I=47004.51948, J=47004.51948, K=47004.51948, L=47004.51948, M=47004.51948, N=47004.51948, O=47004.51948, P=47004.51948, Q=47004.51948, R=47004.51948, S=47004.51948, T=47004.51948, U=47004.51948, V=47004.51948, W=47004.51948, X=47004.51948, Y=47004.51948, Z=47004.51948, AA=47004.51948, AB=47004.51948, AC=47004.51948, AD=47004.51948, AE=47004.51948, AF=47004.51948, AG=47004.51948, AH=47004.51948, AI=47004.51948, AJ=47004.51948, AK=47004.51948, AL=47004.51948, AM=47004.51948, AN=47004.51948, AO=47004.51948, AP=47004.51948, AQ=47004.51948, AR=47004.51948, AS=47004.51948
[21] C="Total children vaccinated"
[22] E="Proportion of vaccinated children who are enrolled in New Incentives' program"
    F:AS  =Inputs!F220   <- as written in F22
        values: F=%, G=input, H=0.95, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[23] E="Total children vaccinated in program areas" | F="%" | G="calc" | H="-"
    I:AS  =I19/$H22   <- as written in I23  fmt #,##0
        values: I=49478.44156, J=49478.44156, K=49478.44156, L=49478.44156, M=49478.44156, N=49478.44156, O=49478.44156, P=49478.44156, Q=49478.44156, R=49478.44156, S=49478.44156, T=49478.44156, U=49478.44156, V=49478.44156, W=49478.44156, X=49478.44156, Y=49478.44156, Z=49478.44156, AA=49478.44156, AB=49478.44156, AC=49478.44156, AD=49478.44156, AE=49478.44156, AF=49478.44156, AG=49478.44156, AH=49478.44156, AI=49478.44156, AJ=49478.44156, AK=49478.44156, AL=49478.44156, AM=49478.44156, AN=49478.44156, AO=49478.44156, AP=49478.44156, AQ=49478.44156, AR=49478.44156, AS=49478.44156
[25] C="Counterfactual vaccination coverage"
[26] E="Proportion of children in the target population who would be vaccinated in the absence of the program, aggregated across vaccines" | G="supp"
    F,H:AS  ='Aggregation across vaccines'!F32   <- as written in F26
        values: F=%, H=-, I=0.4761300281, J=0.6251843528, K=0.5528129733, L=0.6933291563, M=0.5342880238, N=0.4395449628, O=0.3220588437, P=0.2468534974, Q=0.4043043091, R=0.8608670444, S=0.8280267804, T=0.8233143801, U=0.786060012, V=0.7563921052, W=0.75686895, X=0.4970810194, Y=0.9070380793, Z=0.7719426375, AA=0.9896096766, AB=0.8815121049, AC=0.9347043063, AD=0.9636721294, AE=0.8941248143, AF=0.920143366, AG=0.7862790677, AH=0.6384432525, AI=0.9039463062, AJ=0.6774437988, AK=0.5563163881, AL=0.6096694887, AM=0.6942211718, AN=0.8718803815, AO=0.6899389248, AP=0.7642869352, AQ=0.8733713109, AR=0.6923552577, AS=0.7167238763
[27] E="Corresponding proportion of children who would not be vaccinated in the absence of the program, aggregated across incentivized vaccines" | F="%" | G="calc" | H="-"
    I:AS  =1-I26   <- as written in I27  fmt 0%
        values: I=0.5238699719, J=0.3748156472, K=0.4471870267, L=0.3066708437, M=0.4657119762, N=0.5604550372, O=0.6779411563, P=0.7531465026, Q=0.5956956909, R=0.1391329556, S=0.1719732196, T=0.1766856199, U=0.213939988, V=0.2436078948, W=0.24313105, X=0.5029189806, Y=0.09296192075, Z=0.2280573625, AA=0.01039032336, AB=0.1184878951, AC=0.06529569372, AD=0.03632787064, AE=0.1058751857, AF=0.07985663397, AG=0.2137209323, AH=0.3615567475, AI=0.09605369376, AJ=0.3225562012, AK=0.4436836119, AL=0.3903305113, AM=0.3057788282, AN=0.1281196185, AO=0.3100610752, AP=0.2357130648, AQ=0.1266286891, AR=0.3076447423, AS=0.2832761237
[29] C="Effect of the program on vaccination coverage"
[30] E="Reduction in the proportion of children who are unvaccinated as a result of New Incentives' program, based on GW's analysis of the New Incentives RCT, aggregated across vaccines" | G="supp"
    F,H:AS  ='Treatment effect'!F70   <- as written in F30
        values: F=%, H=0.3338868809, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[31] E="Internal validity adjustment"
    F:AS  =Inputs!F223   <- as written in F31
        values: F=%, G=input, H=-0.12, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[32] E="Reduction in the proportion of children who are unvaccinated as a result of New Incentives' program" | F="%" | G="calc" | I:P="-" | R:AS="-"
    H  =H30*(1+H31)   <- as written in H32  fmt 0%
        values: H=0.2938204552
[33] E="Corresponding increase in the proportion of children who are vaccinated as a result of New Incentives' program" | F="ppt" | G="calc" | H="-"
    I:AS  =I27*$H32   <- as written in I33  fmt 0%
        values: I=0.1539237136, J=0.1101285041, K=0.1313926958, L=0.0901061669, M=0.1368357048, N=0.1646731542, O=0.1991929792, P=0.2212898482, Q=0.1750275791, R=0.04088010834, S=0.05052924967, T=0.05191384927, U=0.06285994466, V=0.07157698255, W=0.07143687579, X=0.1477678838, Y=0.02731411387, Z=0.06700791806, AA=0.003052889541, AB=0.03481416728, AC=0.01918521045, AD=0.01067387149, AE=0.03110829526, AF=0.02346351255, AG=0.06279558161, AH=0.1062327681, AI=0.02822254003, AJ=0.09477360986, AK=0.1303633208, AL=0.1146870885, AM=0.08984407449, AN=0.03764416463, AO=0.09110228625, AP=0.06925732001, AQ=0.03720609908, AR=0.09039231825, AS=0.08323231961
[34] E="Total proportion of children in the target population who are vaccinated" | F="%" | G="calc" | H="-"
    I:AS  =I26+I33   <- as written in I34  fmt 0%
        values: I=0.6300537418, J=0.7353128569, K=0.684205669, L=0.7834353232, M=0.6711237287, N=0.604218117, O=0.5212518228, P=0.4681433457, Q=0.5793318882, R=0.9017471528, S=0.8785560301, T=0.8752282294, U=0.8489199567, V=0.8279690878, W=0.8283058258, X=0.6448489032, Y=0.9343521931, Z=0.8389505556, AA=0.9926625662, AB=0.9163262722, AC=0.9538895167, AD=0.9743460008, AE=0.9252331096, AF=0.9436068786, AG=0.8490746493, AH=0.7446760207, AI=0.9321688463, AJ=0.7722174087, AK=0.6866797089, AL=0.7243565772, AM=0.7840652463, AN=0.9095245461, AO=0.7810412111, AP=0.8335442552, AQ=0.91057741, AR=0.7827475759, AS=0.7999561959
[36] C="Number of children vaccinated as a result of New Incentives' program"
[37] E="Children in the target population" | F="#" | G="calc" | H="-"
    I:AS  =I23/I34   <- as written in I37  fmt #,##0
        values: I=78530.50983, J=67288.96564, K=72315.15873, L=63155.74508, M=73724.76855, N=81888.37801, O=94922.33772, P=105690.7933, Q=85406.03853, R=54869.52901, S=56317.91243, T=56532.0449, U=58283.98917, V=59758.80295, W=59734.50871, X=76728.73648, Y=52954.80861, Z=58976.58835, AA=49844.16986, AB=53996.53275, AC=51870.20163, AD=50781.18196, AE=53476.73041, AF=52435.43968, AG=58273.37043, AH=66442.90965, AI=53078.84056, AJ=64073.20141, AK=72054.61428, AL=68306.74715, AM=63105.00535, AN=54400.33672, AO=63349.3353, AP=59359.10572, AQ=54337.43581, AR=63211.23576, AS=61851.43863
[38] E="Children counterfactually vaccinated" | F="#" | G="calc" | H="-"
    I:AS  =I37*I33   <- as written in I38  fmt #,##0
        values: I=12087.70771, J=7410.433128, K=9501.68365, L=5690.722107, M=10088.18067, N=13484.8175, O=18907.86324, P=23388.2996, Q=14948.41216, R=2243.072291, S=2845.701858, T=2934.796058, U=3663.728334, V=4277.354796, W=4267.246679, X=11338.04302, Y=1446.413673, Z=3951.898399, AA=152.1687448, AB=1879.844323, AC=995.1407344, AD=542.0318103, AE=1663.569919, AF=1230.319597, AG=3659.310189, AH=7058.414215, AI=1498.019702, AJ=6072.448593, AK=9393.278799, AL=7833.901957, AM=5669.610801, AN=2047.855231, AO=5771.269278, AP=4111.05258, AQ=2021.68402, AR=5713.81014, AS=5148.038709
[40] A="Outcomes"
[42] C="Mortality reduction among people under age 5"
[43] E="Probability that a person will die of a vaccine-preventable cause before reaching age 5, adjusted for deaths occurring before the age of vaccination" | G="supp"
    F,H:AS  ='Disease burden'!F184   <- as written in F43
        values: F=%, H=-, I=0.02955888388, J=0.02107868497, K=0.02920111394, L=0.01270390498, M=0.02024983228, N=0.02153510686, O=0.0233904572, P=0.0355521462, Q=0.03910476381, R=0.007243635893, S=0.01761373893, T=0.0043187638, U=0.004482076979, V=0.007548540815, W=0.009543333363, X=0.00832828319, Y=0.005156642823, Z=0.005780016283, AA=0.007969751062, AB=0.005716833079, AC=0.004563982582, AD=0.003039434599, AE=0.005053193343, AF=0.003226738388, AG=0.005139181868, AH=0.003351065919, AI=0.002454159048, AJ=0.007560525918, AK=0.01224440673, AL=0.004441710562, AM=0.004973710067, AN=0.002250714683, AO=0.003158836764, AP=0.005870974149, AQ=0.005409570678, AR=0.0193803329, AS=0.01560425886
[44] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who were vaccinated, aggregated across vaccines" | G="supp"
    F,H:AS  ='Aggregation across vaccines'!F64   <- as written in F44
        values: F=%, H=-, I=0.275484179, J=0.3475239619, K=0.306005162, L=0.4480187004, M=0.294229745, N=0.2806274964, O=0.3109917264, P=0.1203823143, Q=0.2167746494, R=0.6273736841, S=0.4945033571, T=0.6708555788, U=0.7278061207, V=0.505350322, W=0.508699365, X=0.4269016185, Y=0.7385375166, Z=0.6190752843, AA=0.7086472797, AB=0.773427137, AC=0.7513327207, AD=0.792900046, AE=0.7247821813, AF=0.7635587998, AG=0.5955959008, AH=0.542384063, AI=0.7666002161, AJ=0.4906778063, AK=0.3333739535, AL=0.5258489091, AM=0.6135594322, AN=0.6777727229, AO=0.5717195691, AP=0.5666293295, AQ=0.699116231, AR=0.3589005072, AS=0.339247523
[45] E="Proportion of vaccine-preventable disease incidence averted by full vaccination among people under age 5, aggregated across vaccines" | G="supp"
    F,H:AS  ='Aggregation across vaccines'!F53   <- as written in F45
        values: F=%, H=-, I=0.5287084837, J=0.5247627397, K=0.5454354393, L=0.5307904056, M=0.5176692163, N=0.5381405824, O=0.538858141, P=0.531109417, Q=0.5387587382, R=0.4999931305, S=0.5192446133, T=0.5343549238, U=0.5442070874, V=0.523175617, W=0.5128136608, X=0.5322428809, Y=0.5403761152, Z=0.5327682771, AA=0.5291220554, AB=0.536921373, AC=0.5341613979, AD=0.5434280004, AE=0.5336286128, AF=0.5342724363, AG=0.562895648, AH=0.5435486015, AI=0.5332836888, AJ=0.5338991666, AK=0.5222842187, AL=0.533645565, AM=0.5297069041, AN=0.5382112619, AO=0.5441972248, AP=0.5283940919, AQ=0.53219937, AR=0.5114832602, AS=0.5424146878
[46] E="Probability that an unvaccinated person will die of a vaccine-preventable cause before reaching age 5, adjusted for deaths occurring before the age of vaccination" | G="calc"
    F,H  ='Disease burden'!F209   <- as written in F46  (pattern 1 of 2 in this row)
        values: F=%, H=-
    I:AS  =I43/((1-I44)+(I44*(1-I45)))   <- as written in I46  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.03459812996, J=0.02578014968, K=0.03505140602, L=0.01666750474, M=0.02388835568, N=0.02536577056, O=0.02809935982, P=0.03798047256, Q=0.04427568756, R=0.01055435164, S=0.02369885012, T=0.006732027086, U=0.007421606442, V=0.01026156481, W=0.01291154104, X=0.01077697798, Y=0.008581361525, Z=0.008624620188, AA=0.01275080411, AB=0.00977686929, AC=0.007623573869, AD=0.005340624866, AE=0.008240216729, AF=0.005450096745, AG=0.007731096426, AH=0.004752018453, AI=0.004151256665, AJ=0.01024423294, AK=0.01482581822, AL=0.006174332977, AM=0.007368532141, AN=0.003543232406, AO=0.004585521975, AP=0.008379966077, AQ=0.008614915577, AR=0.02373794559, AS=0.01912316715
[47] E="Mortalities indirectly attributable to vaccine-preventable disease per mortality directly caused by vaccine-preventable disease"
    F:AS  =Inputs!F228   <- as written in F47
        values: F=%, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[48] E="Probability that an unvaccinated person will die of a vaccine-preventable cause before reaching age 5, including mortalities indirectly attributable to vaccine-preventable disease" | F="%" | G="calc" | H="-"
    I:AS  =I46*(1+$H47)   <- as written in I48  fmt 0.00%
        values: I=0.06054672743, J=0.04511526194, K=0.06133996053, L=0.02916813329, M=0.04180462245, N=0.04439009848, O=0.04917387969, P=0.06646582697, Q=0.07748245322, R=0.01847011537, S=0.04147298771, T=0.0117810474, U=0.01298781127, V=0.01795773841, W=0.02259519682, X=0.01885971147, Y=0.01501738267, Z=0.01509308533, AA=0.0223139072, AB=0.01710952126, AC=0.01334125427, AD=0.009346093515, AE=0.01442037928, AF=0.009537669304, AG=0.01352941875, AH=0.008316032293, AI=0.007264699163, AJ=0.01792740765, AK=0.02594518189, AL=0.01080508271, AM=0.01289493125, AN=0.00620065671, AO=0.008024663456, AP=0.01466494063, AQ=0.01507610226, AR=0.04154140477, AS=0.03346554251
[49] E="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease incidence"
    F:AS  =Inputs!F229   <- as written in F49
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[50] E="Total deaths averted among people under age 5" | F="#" | G="calc" | H="-"
    I:AS  =I38*I45*I48*$H49   <- as written in I50  fmt #,##0
        values: I=386.9464827, J=175.4405849, K=317.8977189, L=88.10470035, M=218.3179762, N=322.1268501, O=501.0157461, P=825.6216313, Q=624.0117303, R=20.7146174, S=61.28112369, T=18.47530624, U=25.89544782, V=40.18596591, W=49.44512322, X=113.8106768, Y=11.73769744, Z=31.77767767, AA=1.79662296, AB=17.26912905, AC=7.091754042, AD=2.752941032, AE=12.80138178, AF=6.269356567, AG=27.86802905, AH=31.90521611, AI=5.80354639, AJ=58.12200452, AK=127.2860577, AL=45.1709404, AM=38.72646996, AN=6.83423205, AO=25.20313053, AP=31.85600374, AQ=16.22096581, AR=121.4055131, AS=93.44823746
[52] C="Mortality reduction among people age 5 through age 14"
[53] E="Probability that a 5-year-old will die of a vaccine-preventable cause before reaching age 15" [note] | G="supp"
    F,H:AS  ='Disease burden'!F229   <- as written in F53
        values: F=%, H=-, I=0.002390211235, J=0.001688536045, K=0.002398010576, L=0.001092860577, M=0.001660038718, N=0.001936982993, O=0.002152831443, P=0.002918927536, Q=0.003081468136, R=0.0005873643498, S=0.001413025548, T=0.0004697125668, U=0.0005102027032, V=0.0006971006603, W=0.001059957588, X=0.0009751827561, Y=0.000679724963, Z=0.0006226273559, AA=0.00088082152, AB=0.000489289897, AC=0.0004575032454, AD=0.0004335721224, AE=0.0005763509365, AF=0.0004067964777, AG=0.0006469607395, AH=0.0004868226695, AI=0.0003791501057, AJ=0.0008829707577, AK=0.001187330641, AL=0.0005544973584, AM=0.0005926330442, AN=0.0003126006628, AO=0.0003777239327, AP=0.0008114790674, AQ=0.0005206450939, AR=0.001563436681, AS=0.001713642118
[54] E="Proportion of 5-14-year-olds represented in GBD 2021 disease burden estimates who were vaccinated, aggregated across vaccines" [note] | G="supp"
    F,H:AS  ='Aggregation across vaccines'!F97   <- as written in F54
        values: F=%, H=-, I=0.1565354678, J=0.1981607759, K=0.1737030522, L=0.2547921966, M=0.1755117843, N=0.1613670685, O=0.1790049693, P=0.07352943014, Q=0.1303854195, R=0.3531172649, S=0.280083559, T=0.3660440914, U=0.3850658921, V=0.2751407644, W=0.289017218, X=0.2435731333, Y=0.3880840603, Z=0.3430762584, AA=0.3856455282, AB=0.4112540674, AC=0.4067561884, AD=0.4157325811, AE=0.3996252109, AF=0.4096834865, AG=0.3146292925, AH=0.2933379004, AI=0.4290892463, AJ=0.2702739734, AK=0.1937429704, AL=0.2959541554, AM=0.3290901154, AN=0.3714009029, AO=0.2999532058, AP=0.3116792053, AQ=0.3846277018, AR=0.2094321301, AS=0.1883330759
[55] E="Proportion of vaccine-preventable disease incidence averted by full vaccination among 5-14-year-olds, aggregated across vaccines" [note] | G="supp"
    F,H:AS  ='Aggregation across vaccines'!F85   <- as written in F55
        values: F=%, H=-, I=0.5148036186, J=0.5091190737, K=0.5334415252, L=0.518074605, M=0.5076136972, N=0.524764731, O=0.5271355573, P=0.5281628386, Q=0.5312330287, R=0.4852246218, S=0.4967135615, T=0.5040817348, U=0.5140933036, V=0.4957041663, W=0.4858804052, X=0.5024843273, Y=0.4876922865, Z=0.5054268344, AA=0.4956954926, AB=0.5011217506, AC=0.4977602392, AD=0.4992869104, AE=0.5004460705, AF=0.4971559016, AG=0.5321899292, AH=0.5106984869, AI=0.4984372876, AJ=0.5029460792, AK=0.5051022165, AL=0.505755014, AM=0.4950014743, AN=0.5001096678, AO=0.5072820708, AP=0.4950650426, AQ=0.5027371693, AR=0.4963916722, AS=0.518719681
[56] E="Probability that an unvaccinated 5-year-old will die of a vaccine-preventable cause before reaching age 15" | G="calc"
    F,H  ='Disease burden'!F255   <- as written in F56  (pattern 1 of 2 in this row)
        values: F=%, H=-
    I:AS  =I53/((1-I54)+(I54*(1-I55)))   <- as written in I56  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.002599708837, J=0.001878002935, K=0.002642903089, L=0.001259057947, M=0.001822400349, N=0.002116180632, O=0.0023771379, P=0.003036865775, Q=0.003310790153, R=0.0007088132578, S=0.0016413759, T=0.0005759924753, U=0.000636131083, V=0.0008071923525, W=0.001233122234, X=0.001111182217, Y=0.0008384064686, Z=0.0007532389501, AA=0.001088997224, AB=0.0006163027108, AC=0.0005736480854, AD=0.0005471423756, AE=0.0007204304456, AF=0.0005108432816, AG=0.0007770763836, AH=0.0005726026873, AI=0.0004823020029, AJ=0.001021877931, AK=0.001316126816, AL=0.0006521045639, AM=0.0007079597534, AN=0.0003839082315, AO=0.0004455136891, AP=0.000959537054, AQ=0.0006454544543, AR=0.001744829827, AS=0.001899176618
[57] E="Mortalities indirectly attributable to vaccine-preventable disease per mortality directly caused by vaccine-preventable disease"
    F:AS  =Inputs!F228   <- as written in F57
        values: F=%, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[58] E="Probability that an unvaccinated 5-year-old will die of a vaccine-preventable cause before reaching age 15, including mortalities indirectly attributable to vaccine-preventable disease" | F="%" | G="calc" | H="-"
    I:AS  =I56*(1+$H57)   <- as written in I58  fmt 0.00%
        values: I=0.004549490465, J=0.003286505137, K=0.004625080406, L=0.002203351407, M=0.00318920061, N=0.003703316106, O=0.004159991324, P=0.005314515107, Q=0.005793882767, R=0.001240423201, S=0.002872407825, T=0.001007986832, U=0.001113229395, V=0.001412586617, W=0.00215796391, X=0.001944568879, Y=0.00146721132, Z=0.001318168163, AA=0.001905745142, AB=0.001078529744, AC=0.001003884149, AD=0.0009574991573, AE=0.00126075328, AF=0.0008939757427, AG=0.001359883671, AH=0.001002054703, AI=0.0008440285051, AJ=0.001788286379, AK=0.002303221928, AL=0.001141182987, AM=0.001238929568, AN=0.0006718394052, AO=0.000779648956, AP=0.001679189845, AQ=0.001129545295, AR=0.003053452198, AS=0.003323559082
[59] E="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease incidence"
    F:AS  =Inputs!F229   <- as written in F59
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[60] E="Deaths averted among people age 5 through 14" | F="#" | G="calc" | H="-"
    I:AS  =I$38*I55*I58*$H59   <- as written in I60  fmt #,##0
        values: I=28.31054955, J=12.39930308, K=23.44264841, L=6.495961617, M=16.33157322, N=26.20598546, O=41.46266276, P=65.6493054, Q=46.00974606, R=1.35006905, S=4.060144741, T=1.491192624, U=2.096765565, V=2.995111067, W=4.474260968, X=11.07857627, Y=1.034977895, Z=2.632903154, AA=0.1437491382, AB=1.016008322, AC=0.4972654704, AD=0.2591274109, AE=1.049611182, AF=0.5468097825, AG=2.648302777, AH=3.612128091, AI=0.6302098162, AJ=5.461630844, AK=10.92778832, AL=4.521407156, AM=3.477013345, AN=0.6880658044, AO=2.282548178, AP=3.417551688, AQ=1.148042392, AR=8.660469125, AS=8.875195604
[61] E="Discount rate for deaths averted in the future"
    F:AS  =Inputs!F$232   <- as written in F61
        values: F=%, G=input, H=0.005, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[62] E="Average years between vaccination and a mortality occuring among 5-15-year-olds"
    F:AT  =Inputs!F233   <- as written in F62
        values: F=#, G=input, H=10, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=
[63] E="Discounted deaths averted among people age 5 through age 14" | F="#" | G="calc" | H="-"
    I:AS  =I60*((1/(1+$H61))^$H62)   <- as written in I63  fmt #,##0
        values: I=26.93318302, J=11.79605145, K=22.30211528, L=6.179919708, M=15.53700855, N=24.9310103, O=39.44541883, P=62.4553315, Q=43.77127716, R=1.284385411, S=3.862610338, T=1.418643032, U=1.994753602, V=2.849392745, W=4.256578958, X=10.53958072, Y=0.984624089, Z=2.504806994, AA=0.1367554466, AB=0.9665774248, AC=0.4730724812, AD=0.2465203287, AE=0.9985454368, AF=0.5202063605, AG=2.519457394, AH=3.436390621, AI=0.5995488108, AJ=5.195911256, AK=10.39612891, AL=4.301431387, AM=3.307849486, AN=0.6545899861, AO=2.171497509, AP=3.25128076, AQ=1.092187765, AR=8.239119468, AS=8.443399061
[65] C="Mortality reduction among people age 15 through age 49"
[66] E="Probability that a 15-year-old will die of a vaccine-preventable cause before reaching age 50" [note] | G="supp"
    F,H:AS  ='Disease burden'!F273   <- as written in F66
        values: F=%, H=-, I=0.007874368215, J=0.004711469878, K=0.00896694419, L=0.00347858487, M=0.004436055667, N=0.007367229531, O=0.007879416132, P=0.01070886751, Q=0.009382640467, R=0.002324104512, S=0.004273091338, T=0.002550457188, U=0.002483182266, V=0.003195170648, W=0.004329819083, X=0.003715465465, Y=0.003592493428, Z=0.002794233073, AA=0.003601942127, AB=0.002629963939, AC=0.002400989745, AD=0.002543464878, AE=0.002295541923, AF=0.002203933099, AG=0.002769046129, AH=0.003119120797, AI=0.001693761596, AJ=0.003953460116, AK=0.004944105945, AL=0.003005259072, AM=0.002761560973, AN=0.00176768773, AO=0.002118095687, AP=0.004069358334, AQ=0.002473267267, AR=0.005431353517, AS=0.007403519727
[67] E="Proportion of 15-49-year-olds represented in GBD 2021 disease burden estimates who were vaccinated, aggregated across vaccines" [note] | G="supp"
    F,H:AS  ='Aggregation across vaccines'!F128   <- as written in F67
        values: F=%, H=-, I=0.07715205985, J=0.09666623169, K=0.07990560578, L=0.114754482, M=0.08190650167, N=0.07490353631, O=0.07687098996, P=0.04149937581, Q=0.06081291956, R=0.1595099751, S=0.1281389066, T=0.1540372907, U=0.1604361908, V=0.1234588325, W=0.1277985407, X=0.1201044426, Y=0.1623762277, Z=0.1481669327, AA=0.1629122922, AB=0.1732274107, AC=0.1694105107, AD=0.1753106565, AE=0.1678948984, AF=0.1749937361, AG=0.1414223277, AH=0.1274814133, AI=0.1756672087, AJ=0.1237125333, AK=0.08900224759, AL=0.1344067565, AM=0.1412846212, AN=0.160894706, AO=0.1354316941, AP=0.1425565635, AQ=0.1591951682, AR=0.09404419818, AS=0.08123133352
[68] E="Proportion of vaccine-preventable disease incidence averted by full vaccination among 15-49-year-olds, aggregated across vaccines" [note] | G="supp"
    F,H:AS  ='Aggregation across vaccines'!F116   <- as written in F68
        values: F=%, H=-, I=0.377540968, J=0.3741781203, K=0.3870917611, L=0.3743965798, M=0.3759197742, N=0.3814882277, O=0.3819057078, P=0.3834251261, Q=0.383342413, R=0.366132114, S=0.3654249714, T=0.3689290735, U=0.3700486274, V=0.3571947012, W=0.3625030193, X=0.3667113119, Y=0.351526335, Z=0.3699474763, AA=0.3675479276, AB=0.3699773131, AC=0.3683376656, AD=0.3671143963, AE=0.3703581685, AF=0.3699500893, AG=0.3647326557, AH=0.3684600552, AI=0.366590264, AJ=0.3690238109, AK=0.368850485, AL=0.3714953093, AM=0.3670769478, AN=0.3662694285, AO=0.3597005528, AP=0.365635979, AQ=0.3684452967, AR=0.3660741019, AS=0.3783638229
[69] E="Probability that an unvaccinated 15-year-old will die of a vaccine-preventable cause before reaching age 50" | G="calc"
    F,H  ='Disease burden'!F299   <- as written in F69  (pattern 1 of 2 in this row)
        values: F=%, H=-
    I:AS  =I66/((1-I67)+(I67*(1-I68)))   <- as written in I69  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.008110614714, J=0.004888280899, K=0.009253151587, L=0.003634746997, M=0.004576982201, N=0.007583939208, O=0.00811773221, P=0.01088202118, Q=0.009606590961, R=0.002468254852, S=0.004483008932, T=0.00270412973, U=0.002639911691, V=0.0033425743, W=0.004540152341, X=0.003886647643, Y=0.003809964366, Z=0.00295627847, AA=0.003831356372, AB=0.002810061367, AC=0.002560783321, AD=0.00271841984, AE=0.00244774581, AF=0.002356489768, AG=0.002919645352, AH=0.003272852603, AI=0.001810343922, AJ=0.004142580821, AK=0.005111922817, AL=0.00316320245, AM=0.002912616019, AN=0.001878382326, AO=0.00222656235, AP=0.004293132764, AQ=0.0026273752, AR=0.005625006431, AS=0.007638282318
[70] E="Mortalities indirectly attributable to vaccine-preventable disease per mortality directly caused by vaccine-preventable disease"
    F:AS  =Inputs!F228   <- as written in F70
        values: F=%, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[71] E="Probability that an unvaccinated 15-year-old will die of a vaccine-preventable cause before reaching age 50, including mortalities indirectly attributable to vaccine-preventable disease" | F="%" | G="calc" | H="-"
    I:AS  =I69*(1+$H70)   <- as written in I71  fmt 0.00%
        values: I=0.01419357575, J=0.008554491573, K=0.01619301528, L=0.006360807245, M=0.008009718852, N=0.01327189361, O=0.01420603137, P=0.01904353707, Q=0.01681153418, R=0.00431944599, S=0.007845265631, T=0.004732227028, U=0.004619845459, V=0.005849505024, W=0.007945266597, X=0.006801633375, Y=0.006667437641, Z=0.005173487322, AA=0.006704873652, AB=0.004917607393, AC=0.004481370812, AD=0.004757234719, AE=0.004283555168, AF=0.004123857094, AG=0.005109379365, AH=0.005727492055, AI=0.003168101864, AJ=0.007249516437, AK=0.00894586493, AL=0.005535604288, AM=0.005097078032, AN=0.00328716907, AO=0.003896484112, AP=0.007512982338, AQ=0.0045979066, AR=0.009843761254, AS=0.01336699406
[72] E="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease incidence"
    F:AS  =Inputs!F229   <- as written in F72
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[73] E="Deaths averted among people age 15 through 49" | F="#" | G="calc" | H="-"
    I:AS  =I$38*I68*I71*$H72   <- as written in I73  fmt #,##0
        values: I=64.77387138, J=23.72008191, K=59.55829004, L=13.55225255, M=30.37563005, N=68.27459073, O=102.5820493, P=170.7759985, Q=96.33614956, R=3.547391668, S=8.158217357, T=5.123731697, U=6.263390781, V=8.937157289, W=12.2904519, X=28.27975391, Y=3.390075318, Z=7.563611768, AA=0.3749989356, AB=3.420194721, AC=1.64263668, AD=0.946631104, AE=2.639169911, AF=1.877001783, AG=6.819334965, AH=14.89573883, AI=1.739793039, AJ=16.24528278, AK=30.99487635, AL=16.11003573, AM=10.60795433, AN=2.465596271, AO=8.088823392, AP=11.2931299, AQ=3.424888524, AR=20.58997802, AS=26.0366535
[74] E="Discount rate for deaths averted in the future"
    F:AS  =Inputs!F$232   <- as written in F74
        values: F=%, G=input, H=0.005, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[75] E="Average years between vaccination and a mortality occuring among 15-49-year-olds"
    F:AS  =Inputs!F234   <- as written in F75
        values: F=#, G=input, H=32.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[76] E="Discounted deaths averted among people age 15 through age 49" | F="#" | G="calc" | H="-"
    I:AS  =I73*((1/(1+$H74))^$H75)   <- as written in I76  fmt #,##0
        values: I=55.08113078, J=20.17061673, K=50.6460073, L=11.52429798, M=25.83023086, N=58.05800365, O=87.23170555, P=145.2211348, Q=81.92044014, R=3.016561157, S=6.937424422, T=4.357018188, U=5.326139065, V=7.599804041, W=10.45131276, X=24.04798093, Y=2.882785574, Z=6.431795416, AA=0.3188842195, AB=2.908397919, AC=1.396833073, AD=0.8049775401, AE=2.244245402, AF=1.59612786, AG=5.798891946, AH=12.66674542, AI=1.479450987, AJ=13.81434406, AK=26.35681335, AL=13.69933533, AM=9.02058357, AN=2.096645264, AO=6.878414547, AP=9.603229691, AQ=2.912389343, AR=17.50890055, AS=22.14053732
[78] C="Mortality reduction among people age 50 through age 74"
[79] E="Probability that a 50-year-old will die of a vaccine-preventable cause before reaching age 75" [note] | G="supp"
    F,H:AS  ='Disease burden'!F317   <- as written in F79
        values: F=%, H=-, I=0.03149324591, J=0.02209640878, K=0.03103961682, L=0.01259074241, M=0.01673551623, N=0.02680742873, O=0.03317837165, P=0.03401542278, Q=0.04010080411, R=0.009643299727, S=0.01767777767, T=0.01040300667, U=0.009508826741, V=0.01265433628, W=0.01645781044, X=0.01662762721, Y=0.01497888417, Z=0.009384000127, AA=0.01378564442, AB=0.008500569025, AC=0.009502629296, AD=0.01068211005, AE=0.007176422934, AF=0.00876311059, AG=0.01214562069, AH=0.01089383043, AI=0.006036439091, AJ=0.01148289114, AK=0.01795541669, AL=0.01179394573, AM=0.0112592694, AN=0.008896085666, AO=0.00791210257, AP=0.01171646082, AQ=0.00925114851, AR=0.01552163235, AS=0.02792182024
[80] E="Proportion of 50-74-year-olds represented in GBD 2021 disease burden estimates who were vaccinated, aggregated across vaccines" [note] | G="supp"
    F,H:AS  ='Aggregation across vaccines'!F159   <- as written in F80
        values: F=%, H=-, I=0.0381211365, J=0.04658850657, K=0.03956062036, L=0.05673611181, M=0.04040875402, N=0.03695695596, O=0.03769540789, P=0.02057490037, Q=0.02998402797, R=0.08046715632, S=0.06343697581, T=0.07645868928, U=0.08014399855, V=0.06175065795, W=0.06351127673, X=0.05908440922, Y=0.08141805447, Z=0.07347566778, AA=0.08071085741, AB=0.08619062535, AC=0.08435897764, AD=0.08764262875, AE=0.08404848314, AF=0.08755106907, AG=0.07045589116, AH=0.06324446623, AI=0.08791798463, AJ=0.06128020387, AK=0.04396751269, AL=0.06684908032, AM=0.0700966847, AN=0.08086630503, AO=0.06658386161, AP=0.07041951371, AQ=0.07946170364, AR=0.0462837205, AS=0.04002598841
[81] E="Proportion of vaccine-preventable disease incidence averted by full vaccination among 50-74-year-olds, aggregated across vaccines" [note] | G="supp"
    F,H:AS  ='Aggregation across vaccines'!F147   <- as written in F81
        values: F=%, H=-, I=0.1864386124, J=0.1812769231, K=0.1914083337, L=0.1841534233, M=0.1852700575, N=0.1882716976, O=0.187703504, P=0.1894543332, Q=0.1889176151, R=0.1827750836, S=0.1802360383, T=0.1809159787, U=0.1829034845, V=0.1761814422, W=0.1790479795, X=0.1803320397, Y=0.1727998978, Z=0.1817736425, AA=0.1809093615, AB=0.1822678234, AC=0.1815006822, AD=0.1814680484, AE=0.1847197816, AF=0.1837097818, AG=0.1799803257, AH=0.1812610964, AI=0.1815566569, AJ=0.1821791468, AK=0.1821869804, AL=0.1836884147, AM=0.1805407529, AN=0.1826627634, AO=0.1752476207, AP=0.18042628, AQ=0.1823096736, AR=0.180455327, AS=0.1868157788
[82] E="Probability that an unvaccinated 50-year-old will die of a vaccine-preventable cause before reaching age 75" | G="calc"
    F,H  ='Disease burden'!F343   <- as written in F82  (pattern 1 of 2 in this row)
        values: F=%, H=-
    I:AS  =I79/((1-I80)+(I80*(1-I81)))   <- as written in I82  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.03171867854, J=0.02228461171, K=0.03127644937, L=0.01272368133, M=0.01686175228, N=0.02699526037, O=0.03341480008, P=0.0341485339, Q=0.04032924959, R=0.009787244562, S=0.01788223653, T=0.01054892573, U=0.009650286593, V=0.01279352109, W=0.0166471142, X=0.01680669943, Y=0.01519262976, Z=0.009511028856, AA=0.01398991607, AB=0.008636242474, AC=0.009650388439, AD=0.01085474761, AE=0.00728959697, AF=0.008906360382, AG=0.01230161344, AH=0.01102016294, AI=0.00613435627, AJ=0.01161253318, AK=0.01810040652, AL=0.01194056877, AM=0.01140358528, AN=0.009029462225, AO=0.008005516243, AP=0.01186724041, AQ=0.009387136553, AR=0.01565236314, AS=0.02813217821
[83] E="Mortalities indirectly attributable to vaccine-preventable disease per mortality directly caused by vaccine-preventable disease"
    F:AS  =Inputs!F228   <- as written in F83
        values: F=%, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[84] E="Probability that an unvaccinated 50-year-old will die of a vaccine-preventable cause before reaching age 75, including mortalities indirectly attributable to vaccine-preventable disease" | F="%" | G="calc" | H="-"
    I:AS  =I82*(1+$H83)   <- as written in I84  fmt 0.00%
        values: I=0.05550768745, J=0.03899807049, K=0.05473378639, L=0.02226644233, M=0.02950806649, N=0.04724170564, O=0.05847590014, P=0.05975993433, Q=0.07057618678, R=0.01712767798, S=0.03129391393, T=0.01846062002, U=0.01688800154, V=0.02238866191, W=0.02913244985, X=0.029411724, Y=0.02658710208, Z=0.0166443005, AA=0.02448235313, AB=0.01511342433, AC=0.01688817977, AD=0.01899580832, AE=0.0127567947, AF=0.01558613067, AG=0.02152782352, AH=0.01928528515, AI=0.01073512347, AJ=0.02032193306, AK=0.03167571142, AL=0.02089599535, AM=0.01995627425, AN=0.01580155889, AO=0.01400965343, AP=0.02076767071, AQ=0.01642748897, AR=0.0273916355, AS=0.04923131187
[85] E="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease incidence"
    F:AS  =Inputs!F229   <- as written in F85
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[86] E="Deaths averted among people age 50 through 74" | F="#" | G="calc" | H="-"
    I:AS  =I$38*I81*I84*$H85   <- as written in I86  fmt #,##0
        values: I=125.0929821, J=52.38768816, K=99.54441586, L=23.33447354, M=55.15169204, N=119.9376902, O=207.5351906, P=264.7971478, Q=199.3084483, R=7.021966461, S=16.05058678, T=9.80169391, U=11.31679639, V=16.87188374, W=22.25841222, X=60.13557628, Y=6.645183877, Z=11.95644936, AA=0.67396859, AB=5.178390158, AC=3.05032145, AD=1.868455342, AE=3.920089941, AF=3.522804447, AG=14.17830723, AH=24.67390045, AI=2.919690028, AJ=22.48161609, AK=54.20769342, AL=30.06927528, AM=20.42715856, AN=5.910840081, AO=14.16938042, AP=15.40425203, AQ=6.054721562, AR=28.24317234, AS=47.34746885
[87] E="Discount rate for deaths averted in the future"
    F:AS  =Inputs!F$232   <- as written in F87
        values: F=%, G=input, H=0.005, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[88] E="Average years between vaccination and a mortality occuring among 50-74-year-olds"
    F:AS  =Inputs!F235   <- as written in F88
        values: F=#, G=input, H=62.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[89] E="Discounted deaths averted among people age 50 through age 74" | F="#" | G="calc" | H="-"
    I:AS  =I86*((1/(1+$H87))^$H88)   <- as written in I89  fmt #,##0
        values: I=91.59127109, J=38.35750708, K=72.88498062, L=17.08516382, M=40.38127072, N=87.81664098, O=151.954263, P=193.8806393, Q=145.9307613, R=5.141382216, S=11.75200735, T=7.176658424, U=8.285994535, V=12.3533491, W=16.29728729, X=44.03039863, Y=4.865507461, Z=8.754339178, AA=0.4934700475, AB=3.791542329, AC=2.233401219, AD=1.36805596, AE=2.870233121, AF=2.579346432, AG=10.38115136, AH=18.06587281, AI=2.137754783, AJ=16.46071393, AK=39.69008859, AL=22.01628818, AM=14.95646986, AN=4.327831562, AO=10.37461527, AP=11.27877039, AQ=4.4331795, AR=20.67924203, AS=34.66713145
[91] C="Long-term income increases"
[92] E="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by seasonal malaria chemoprevention (SMC)"
    F:AS  =Inputs!F238   <- as written in F92
        values: F=#, G=input, H=0.30647, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[93] E="Adjustment for income increases generated by New Incentives' program compared to SMC"
    F:AS  =Inputs!F239   <- as written in F93
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[94] E="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by New Incentives' program" | F="#" | G="calc" | I:AS="-"
    H  =H92*(1+H93)   <- as written in H94  fmt #,##0.00
        values: H=0.30647
[95] E="Value assigned to averting a death from vaccine-preventable disease of a person under age 5"
    F:AS  =Inputs!F256   <- as written in F95  fmt #,##0
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[96] E="Value assigned to averting a death from vaccine-preventable disease of a person age 5-14"
    F:AS  =Inputs!F257   <- as written in F96  fmt #,##0
        values: F=UoV, G=input, H=133.7, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[97] E="Units of value generated from deaths averted among people under age 15" | F="UoV" | G="calc" | H="-"
    I:AS  =(I50*$H95)+(I63*$H96)   <- as written in I97  fmt #,##0
        values: I=48584.50898, J=21972.55973, K=39938.23553, L=11068.65751, M=27457.33477, N=40781.36638, O=63518.24564, P=104330.9556, Q=78395.21832, R=2579.850874, S=7640.522188, T=2337.47533, U=3277.112212, V=5052.687634, W=6317.229727, X=14639.9313, Y=1496.182321, Z=4029.130981, AA=227.1463295, AB=2136.812899, AC=887.6847785, AD=352.9963756, AE=1621.699697, AF=798.380717, AG=3576.582845, AH=4168.51039, AI=754.8371491, AJ=7451.52864, AK=16187.30014, AL=5826.341546, AM=4944.313072, AN=882.0160627, AO=3220.259173, AP=4138.040135, AQ=2031.755279, AR=15215.27925, AS=11992.48489
[98] E="Units of value generated from long-term income increases" | F="UoV" | G="calc" | H="-"
    I:AS  =I97*$H94   <- as written in I98  fmt #,##0
        values: I=14889.69447, J=6733.93038, K=12239.87104, L=3392.211468, M=8414.849388, N=12498.26535, O=19466.43674, P=31974.30796, Q=24025.78256, R=790.6468974, S=2341.590835, T=716.3660643, U=1004.33658, V=1548.497179, W=1936.041394, X=4486.699746, Y=458.5349959, Z=1234.807772, AA=69.6135356, AB=654.8690492, AC=272.0487541, AD=108.1827992, AE=497.0023061, AF=244.6797383, AG=1096.115344, AH=1277.523379, AI=231.3349411, AJ=2283.669982, AK=4960.921873, AL=1785.598893, AM=1515.283627, AN=270.3114627, AO=986.9128288, AP=1268.18516, AQ=622.6720404, AR=4663.026633, AS=3675.336845
[100] C="Consumption increases" [note]
[101] E="Travel cost of bringing a child to a health clinic for vaccination"
    F:AS  =Inputs!F242   <- as written in F101
        values: F=₦, G=input, H=200, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[102] E="Number of routine vaccination visits incentivized by New Incentives' program"
    F:AS  =Inputs!F243   <- as written in F102
        values: F=#, G=input, H=5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[103] E="Total travel costs of bringing a child to all incentivized vaccination visits" | G="calc"
    F,I:AS  =Inputs!F244   <- as written in F103  (pattern 1 of 2 in this row)
        values: F=₦, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
    H  =H101*H102   <- as written in H103  (pattern 2 of 2 in this row)  fmt [$₦]#,##0
        values: H=1000
[104] E="Size of cash transfer disbursed for the routine vaccination visit at birth"
    F:AS  =Inputs!F244   <- as written in F104
        values: F=₦, G=input, H=500, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[105] E="Size of cash transfer disbursed for the routine vaccination visit at 6 weeks"
    F:AS  =Inputs!F245   <- as written in F105
        values: F=₦, G=input, H=500, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[106] E="Size of cash transfer disbursed for the routine vaccination visit at 10 weeks"
    F:AS  =Inputs!F246   <- as written in F106
        values: F=₦, G=input, H=500, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[107] E="Size of cash transfer disbursed for the routine vaccination visit at 14 weeks"
    F:AS  =Inputs!F247   <- as written in F107
        values: F=₦, G=input, H=500, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[108] E="Size of cash transfer disbursed for the routine vaccination visit at 9 months"
    F:AS  =Inputs!F248   <- as written in F108
        values: F=₦, G=input, H=2000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[109] E="Total cash transfer disbursed for all incentivized routine vaccination visits" | F="₦" | G="calc" | I:AS="-"
    H  =SUM(H104:H108)   <- as written in H109  fmt [$₦]#,##0
        values: H=4000
[110] E="Nigerian naira per U.S. dollar"
    F:AS  =Inputs!F249   <- as written in F110
        values: F=₦, G=input, H=362.3188406, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[111] E="Total travel costs of bringing a child to all incentivized vaccination visits (in U.S. dollars)" | F="$" | G="calc" | I:AS="-"
    H  =H103/H110   <- as written in H111  fmt "$"#,##0.00
        values: H=2.76
[112] E="Total cash transfer disbursed for all incentivized routine vaccination visits (in U.S. dollars)" | F="$" | G="calc" | I:AS="-"
    H  =H109/H110   <- as written in H112  fmt "$"#,##0.00
        values: H=11.04
[113] E="Net increase in household consumption from bringing a child to all incentivized vaccination visits" | F="$" | G="calc" | I:AS="-"
    H  =H112-H111   <- as written in H113  fmt "$"#,##0.00
        values: H=8.28
[114] E="Average number of people per household"
    F:AS  =Inputs!F250   <- as written in F114
        values: F=#, G=input, H=6.8, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[115] E="Increase in consumption per person" | F="$" | G="calc" | I:AS="-"
    H  =H113/H114   <- as written in H115  fmt "$"#,##0.00
        values: H=1.217647059
[116] E="Baseline annual consumption per capita"
    F:AS  =Inputs!F251   <- as written in F116  fmt @
        values: F=$, G=input, H=285.92, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[117] E="Increase in ln(consumption) per person" | F="ln($)" | G="calc" | I:AS="-"
    H  =LN(SUM(H115:H116))-LN(H116)   <- as written in H117  fmt 0.000
        values: H=0.004249655851
[118] E="Total units of increase in ln(consumption)" | F="ln($)" | G="calc" | H="-"
    I:AS  =I19*$H114*$H117   <- as written in I118  fmt #,##0
        values: I=1358.320612, J=1358.320612, K=1358.320612, L=1358.320612, M=1358.320612, N=1358.320612, O=1358.320612, P=1358.320612, Q=1358.320612, R=1358.320612, S=1358.320612, T=1358.320612, U=1358.320612, V=1358.320612, W=1358.320612, X=1358.320612, Y=1358.320612, Z=1358.320612, AA=1358.320612, AB=1358.320612, AC=1358.320612, AD=1358.320612, AE=1358.320612, AF=1358.320612, AG=1358.320612, AH=1358.320612, AI=1358.320612, AJ=1358.320612, AK=1358.320612, AL=1358.320612, AM=1358.320612, AN=1358.320612, AO=1358.320612, AP=1358.320612, AQ=1358.320612, AR=1358.320612, AS=1358.320612
[120] A="Value of outcomes"
[122] C="Units of value from mortality reduction among people under age 5"
[123] E="Value assigned to averting a death from vaccine-preventable disease of a person under age 5"
    F:AS  =Inputs!F256   <- as written in F123
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[124] E="Units of value from under-5 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AS  =I50*$H123   <- as written in I124  fmt #,##0
        values: I=44983.54241, J=20395.42765, K=36956.44271, L=10242.40225, M=25380.03673, N=37448.0903, O=58244.39314, P=95980.67777, Q=72542.99856, R=2408.128545, S=7124.091186, T=2147.802756, U=3010.413655, V=4671.723824, W=5748.12512, X=13230.78936, Y=1364.53808, Z=3694.238286, AA=208.8621263, AB=2007.581497, AC=824.4349878, AD=320.0366077, AE=1488.194172, AF=728.8291266, AG=3239.731391, AH=3709.064964, AI=674.6774731, AJ=6756.835306, AK=14797.3377, AL=5251.240169, AM=4502.053596, AN=794.4973815, AO=2929.929956, AP=3703.343898, AQ=1885.729775, AR=14113.70898, AS=10863.60244
[126] C="Units of value from mortality reduction among people age 5 through 14"
[127] E="Value assigned to averting a death from vaccine-preventable disease of a person age 5-14"
    F:AS  =Inputs!F257   <- as written in F127
        values: F=UoV, G=input, H=133.7, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[128] E="Units of value from 5-14 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AS  =I63*$H127   <- as written in I128  fmt #,##0
        values: I=3600.96657, J=1577.132079, K=2981.792814, L=826.2552649, M=2077.298043, N=3333.276078, O=5273.852498, P=8350.277822, Q=5852.219757, R=171.7223294, S=516.4310022, T=189.6725734, U=266.6985566, V=380.9638101, W=569.1046067, X=1409.141942, Y=131.6442407, Z=334.892695, AA=18.28420321, AB=129.2314017, AC=63.24979074, AD=32.95976795, AE=133.5055249, AF=69.5515904, AG=336.8514535, AH=459.445426, AI=80.15967601, AJ=694.6933349, AK=1389.962435, AL=575.1013764, AM=442.2594762, AN=87.51868114, AO=290.3292169, AP=434.6962377, AQ=146.0255042, AR=1101.570273, AS=1128.882454
[130] C="Units of value from mortality reduction among people age 15 through 49"
[131] E="Value assigned to averting a death from vaccine-preventable disease of a person age 15-49"
    F:AS  =Inputs!F258   <- as written in F131
        values: F=UoV, G=input, H=103.58571, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[132] E="Units of value from 15-49 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AS  =I76*$H131   <- as written in I132  fmt #,##0
        values: I=5705.618039, J=2089.387655, K=5246.202625, L=1193.752588, M=2675.642803, N=6013.97953, O=9035.958154, P=15042.83435, Q=8485.786955, R=312.4726292, S=718.6180343, T=451.3248224, U=551.7118967, V=787.2310975, W=1082.606653, X=2491.027178, Y=298.6153904, Z=666.2420947, AA=33.03184828, AB=301.2684634, AC=144.6919456, AD=83.38417002, AE=232.4717534, AF=165.3360376, AG=600.6823394, AH=1312.093818, AI=153.2499809, AJ=1430.968637, AK=2730.189224, AL=1419.055377, AM=934.4035537, AN=217.1824883, AO=712.5054545, AP=994.7573658, AQ=301.6819179, AR=1813.671894, AS=2293.443278
[134] C="Units of value from mortality reduction among people age 50 through 74"
[135] E="Value assigned to averting a death from vaccine-preventable disease of a person age 50-74"
    F:AS  =Inputs!F259   <- as written in F135
        values: F=UoV, G=input, H=42.44, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[136] E="Units of value from 50-74 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AS  =I89*$H135   <- as written in I136  fmt #,##0
        values: I=3887.133545, J=1627.892601, K=3093.238578, L=725.0943523, M=1713.781129, N=3726.938243, O=6448.938921, P=8228.294333, Q=6193.301512, R=218.2002613, S=498.7551917, T=304.5773835, U=351.6576081, V=524.2761356, W=691.6568724, X=1868.650118, Y=206.4921367, Z=371.5341547, AA=20.94286881, AB=160.9130564, AC=94.78554775, AD=58.06029493, AE=121.8126936, AF=109.4674626, AG=440.5760637, AH=766.7156422, AI=90.72631299, AJ=698.5926993, AK=1684.44736, AL=934.3712702, AM=634.7525809, AN=183.6731715, AO=440.2986722, AP=478.6710155, AQ=188.144138, AR=877.6270319, AS=1471.273059
[138] C="Units of value from long-term income increases for people under age 15"
[139] E="Units of value generated from long-term income increases per infant counterfactually vaccinated" | F="UoV" | G="calc" | H="-"
    I:AS  =I98/I38   <- as written in I139  fmt #,##0.00
        values: I=1.231804642, J=0.9087094187, K=1.288179179, L=0.5960950833, M=0.8341295288, N=0.9268397854, O=1.029541863, P=1.367106994, Q=1.607246462, R=0.3524839127, S=0.8228517786, T=0.2440939848, U=0.2741296538, V=0.3620221499, W=0.4536980259, X=0.3957208259, Y=0.3170151144, Z=0.3124593922, AA=0.4574759139, AB=0.3483634475, AC=0.2733771663, AD=0.1995875467, AE=0.2987564877, AF=0.1988749419, AG=0.2995415223, AH=0.1809929738, AI=0.1544271686, AJ=0.3760706982, AK=0.5281352741, AL=0.2279322493, AM=0.2672641351, AN=0.1319973495, AO=0.1710044673, AP=0.3084818633, AQ=0.3079967167, AR=0.8160975809, AS=0.713929528
[140] E="Units of value from long-term income increases (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AS  =I38*I139   <- as written in I140  fmt #,##0
        values: I=14889.69447, J=6733.93038, K=12239.87104, L=3392.211468, M=8414.849388, N=12498.26535, O=19466.43674, P=31974.30796, Q=24025.78256, R=790.6468974, S=2341.590835, T=716.3660643, U=1004.33658, V=1548.497179, W=1936.041394, X=4486.699746, Y=458.5349959, Z=1234.807772, AA=69.6135356, AB=654.8690492, AC=272.0487541, AD=108.1827992, AE=497.0023061, AF=244.6797383, AG=1096.115344, AH=1277.523379, AI=231.3349411, AJ=2283.669982, AK=4960.921873, AL=1785.598893, AM=1515.283627, AN=270.3114627, AO=986.9128288, AP=1268.18516, AQ=622.6720404, AR=4663.026633, AS=3675.336845
[142] C="Units of value from consumption increases"
[143] E="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    F:AS  =Inputs!F261   <- as written in F143
        values: F=UoV, G=input, H=1.442695041, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[144] E="Units of value from consumption increases (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AS  =I118*$H143   <- as written in I144  fmt #,##0
        values: I=1959.642412, J=1959.642412, K=1959.642412, L=1959.642412, M=1959.642412, N=1959.642412, O=1959.642412, P=1959.642412, Q=1959.642412, R=1959.642412, S=1959.642412, T=1959.642412, U=1959.642412, V=1959.642412, W=1959.642412, X=1959.642412, Y=1959.642412, Z=1959.642412, AA=1959.642412, AB=1959.642412, AC=1959.642412, AD=1959.642412, AE=1959.642412, AF=1959.642412, AG=1959.642412, AH=1959.642412, AI=1959.642412, AJ=1959.642412, AK=1959.642412, AL=1959.642412, AM=1959.642412, AN=1959.642412, AO=1959.642412, AP=1959.642412, AQ=1959.642412, AR=1959.642412, AS=1959.642412
[146] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[148] C="Summary of outcomes"
[149] E="Total deaths averted among people under age 5" | G="feed"
    F,H:AS  =F50   <- as written in F149
        values: F=#, H=-, I=386.9464827, J=175.4405849, K=317.8977189, L=88.10470035, M=218.3179762, N=322.1268501, O=501.0157461, P=825.6216313, Q=624.0117303, R=20.7146174, S=61.28112369, T=18.47530624, U=25.89544782, V=40.18596591, W=49.44512322, X=113.8106768, Y=11.73769744, Z=31.77767767, AA=1.79662296, AB=17.26912905, AC=7.091754042, AD=2.752941032, AE=12.80138178, AF=6.269356567, AG=27.86802905, AH=31.90521611, AI=5.80354639, AJ=58.12200452, AK=127.2860577, AL=45.1709404, AM=38.72646996, AN=6.83423205, AO=25.20313053, AP=31.85600374, AQ=16.22096581, AR=121.4055131, AS=93.44823746
[150] E="Discounted deaths averted among people age 5 through age 14" | G="feed"
    F,H:AS  =F63   <- as written in F150
        values: F=#, H=-, I=26.93318302, J=11.79605145, K=22.30211528, L=6.179919708, M=15.53700855, N=24.9310103, O=39.44541883, P=62.4553315, Q=43.77127716, R=1.284385411, S=3.862610338, T=1.418643032, U=1.994753602, V=2.849392745, W=4.256578958, X=10.53958072, Y=0.984624089, Z=2.504806994, AA=0.1367554466, AB=0.9665774248, AC=0.4730724812, AD=0.2465203287, AE=0.9985454368, AF=0.5202063605, AG=2.519457394, AH=3.436390621, AI=0.5995488108, AJ=5.195911256, AK=10.39612891, AL=4.301431387, AM=3.307849486, AN=0.6545899861, AO=2.171497509, AP=3.25128076, AQ=1.092187765, AR=8.239119468, AS=8.443399061
[151] E="Discounted deaths averted among people age 15 through age 49" | G="feed"
    F,H:AS  =F76   <- as written in F151
        values: F=#, H=-, I=55.08113078, J=20.17061673, K=50.6460073, L=11.52429798, M=25.83023086, N=58.05800365, O=87.23170555, P=145.2211348, Q=81.92044014, R=3.016561157, S=6.937424422, T=4.357018188, U=5.326139065, V=7.599804041, W=10.45131276, X=24.04798093, Y=2.882785574, Z=6.431795416, AA=0.3188842195, AB=2.908397919, AC=1.396833073, AD=0.8049775401, AE=2.244245402, AF=1.59612786, AG=5.798891946, AH=12.66674542, AI=1.479450987, AJ=13.81434406, AK=26.35681335, AL=13.69933533, AM=9.02058357, AN=2.096645264, AO=6.878414547, AP=9.603229691, AQ=2.912389343, AR=17.50890055, AS=22.14053732
[152] E="Discounted deaths averted among people age 50 through age 74" | G="feed"
    F,H:AS  =F89   <- as written in F152
        values: F=#, H=-, I=91.59127109, J=38.35750708, K=72.88498062, L=17.08516382, M=40.38127072, N=87.81664098, O=151.954263, P=193.8806393, Q=145.9307613, R=5.141382216, S=11.75200735, T=7.176658424, U=8.285994535, V=12.3533491, W=16.29728729, X=44.03039863, Y=4.865507461, Z=8.754339178, AA=0.4934700475, AB=3.791542329, AC=2.233401219, AD=1.36805596, AE=2.870233121, AF=2.579346432, AG=10.38115136, AH=18.06587281, AI=2.137754783, AJ=16.46071393, AK=39.69008859, AL=22.01628818, AM=14.95646986, AN=4.327831562, AO=10.37461527, AP=11.27877039, AQ=4.4331795, AR=20.67924203, AS=34.66713145
[153] E="Children counterfactually vaccinated" | G="feed"
    F,H:AS  =F38   <- as written in F153
        values: F=#, H=-, I=12087.70771, J=7410.433128, K=9501.68365, L=5690.722107, M=10088.18067, N=13484.8175, O=18907.86324, P=23388.2996, Q=14948.41216, R=2243.072291, S=2845.701858, T=2934.796058, U=3663.728334, V=4277.354796, W=4267.246679, X=11338.04302, Y=1446.413673, Z=3951.898399, AA=152.1687448, AB=1879.844323, AC=995.1407344, AD=542.0318103, AE=1663.569919, AF=1230.319597, AG=3659.310189, AH=7058.414215, AI=1498.019702, AJ=6072.448593, AK=9393.278799, AL=7833.901957, AM=5669.610801, AN=2047.855231, AO=5771.269278, AP=4111.05258, AQ=2021.68402, AR=5713.81014, AS=5148.038709
[154] E="People benefiting from consumption increases" | F="#" | G="calc" | H="-"
    I:AS  =I19*$H114   <- as written in I154  fmt #,##0
        values: I=319630.7325, J=319630.7325, K=319630.7325, L=319630.7325, M=319630.7325, N=319630.7325, O=319630.7325, P=319630.7325, Q=319630.7325, R=319630.7325, S=319630.7325, T=319630.7325, U=319630.7325, V=319630.7325, W=319630.7325, X=319630.7325, Y=319630.7325, Z=319630.7325, AA=319630.7325, AB=319630.7325, AC=319630.7325, AD=319630.7325, AE=319630.7325, AF=319630.7325, AG=319630.7325, AH=319630.7325, AI=319630.7325, AJ=319630.7325, AK=319630.7325, AL=319630.7325, AM=319630.7325, AN=319630.7325, AO=319630.7325, AP=319630.7325, AQ=319630.7325, AR=319630.7325, AS=319630.7325
[156] C="Value of individual outcomes"
[157] E="Value assigned to averting a death from vaccine-preventable disease of a person under age 5" | F="UoV" | G="feed"
    H:AS  =H123   <- as written in H157  fmt 0
        values: H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[158] E="Value assigned to averting a death from vaccine-preventable disease of a person age 5-14"
    F:AS  =Inputs!F257   <- as written in F158
        values: F=UoV, G=input, H=133.7, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[159] E="Value assigned to averting a death from vaccine-preventable disease of a person age 15-49"
    F:AS  =Inputs!F258   <- as written in F159
        values: F=UoV, G=input, H=103.58571, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[160] E="Value assigned to averting a death from vaccine-preventable disease of a person age 50-74"
    F:AS  =Inputs!F259   <- as written in F160
        values: F=UoV, G=input, H=42.44, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[161] E="Units of value generated from long-term income increases per infant counterfactually vaccinated" | G="feed"
    F,H:AS  =F139   <- as written in F161
        values: F=UoV, H=-, I=1.231804642, J=0.9087094187, K=1.288179179, L=0.5960950833, M=0.8341295288, N=0.9268397854, O=1.029541863, P=1.367106994, Q=1.607246462, R=0.3524839127, S=0.8228517786, T=0.2440939848, U=0.2741296538, V=0.3620221499, W=0.4536980259, X=0.3957208259, Y=0.3170151144, Z=0.3124593922, AA=0.4574759139, AB=0.3483634475, AC=0.2733771663, AD=0.1995875467, AE=0.2987564877, AF=0.1988749419, AG=0.2995415223, AH=0.1809929738, AI=0.1544271686, AJ=0.3760706982, AK=0.5281352741, AL=0.2279322493, AM=0.2672641351, AN=0.1319973495, AO=0.1710044673, AP=0.3084818633, AQ=0.3079967167, AR=0.8160975809, AS=0.713929528
[162] E="Value generated per person benefiting from consumption increases" | F="UoV" | G="calc" | I:AS="-"
    H  =H117*H143   <- as written in H162  fmt 0.00
        values: H=0.006130957421
[164] C="Total value of outcomes"
[165] E="Units of value from under-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AS  =I149*$H157   <- as written in I165  fmt #,##0
        values: I=44983.54241, J=20395.42765, K=36956.44271, L=10242.40225, M=25380.03673, N=37448.0903, O=58244.39314, P=95980.67777, Q=72542.99856, R=2408.128545, S=7124.091186, T=2147.802756, U=3010.413655, V=4671.723824, W=5748.12512, X=13230.78936, Y=1364.53808, Z=3694.238286, AA=208.8621263, AB=2007.581497, AC=824.4349878, AD=320.0366077, AE=1488.194172, AF=728.8291266, AG=3239.731391, AH=3709.064964, AI=674.6774731, AJ=6756.835306, AK=14797.3377, AL=5251.240169, AM=4502.053596, AN=794.4973815, AO=2929.929956, AP=3703.343898, AQ=1885.729775, AR=14113.70898, AS=10863.60244
[166] E="Units of value from 5-14 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AS  =I150*$H158   <- as written in I166  fmt #,##0
        values: I=3600.96657, J=1577.132079, K=2981.792814, L=826.2552649, M=2077.298043, N=3333.276078, O=5273.852498, P=8350.277822, Q=5852.219757, R=171.7223294, S=516.4310022, T=189.6725734, U=266.6985566, V=380.9638101, W=569.1046067, X=1409.141942, Y=131.6442407, Z=334.892695, AA=18.28420321, AB=129.2314017, AC=63.24979074, AD=32.95976795, AE=133.5055249, AF=69.5515904, AG=336.8514535, AH=459.445426, AI=80.15967601, AJ=694.6933349, AK=1389.962435, AL=575.1013764, AM=442.2594762, AN=87.51868114, AO=290.3292169, AP=434.6962377, AQ=146.0255042, AR=1101.570273, AS=1128.882454
[167] E="Units of value from 15-49 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AS  =I151*$H159   <- as written in I167  fmt #,##0
        values: I=5705.618039, J=2089.387655, K=5246.202625, L=1193.752588, M=2675.642803, N=6013.97953, O=9035.958154, P=15042.83435, Q=8485.786955, R=312.4726292, S=718.6180343, T=451.3248224, U=551.7118967, V=787.2310975, W=1082.606653, X=2491.027178, Y=298.6153904, Z=666.2420947, AA=33.03184828, AB=301.2684634, AC=144.6919456, AD=83.38417002, AE=232.4717534, AF=165.3360376, AG=600.6823394, AH=1312.093818, AI=153.2499809, AJ=1430.968637, AK=2730.189224, AL=1419.055377, AM=934.4035537, AN=217.1824883, AO=712.5054545, AP=994.7573658, AQ=301.6819179, AR=1813.671894, AS=2293.443278
[168] E="Units of value from 50-74 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AS  =I152*$H160   <- as written in I168  fmt #,##0
        values: I=3887.133545, J=1627.892601, K=3093.238578, L=725.0943523, M=1713.781129, N=3726.938243, O=6448.938921, P=8228.294333, Q=6193.301512, R=218.2002613, S=498.7551917, T=304.5773835, U=351.6576081, V=524.2761356, W=691.6568724, X=1868.650118, Y=206.4921367, Z=371.5341547, AA=20.94286881, AB=160.9130564, AC=94.78554775, AD=58.06029493, AE=121.8126936, AF=109.4674626, AG=440.5760637, AH=766.7156422, AI=90.72631299, AJ=698.5926993, AK=1684.44736, AL=934.3712702, AM=634.7525809, AN=183.6731715, AO=440.2986722, AP=478.6710155, AQ=188.144138, AR=877.6270319, AS=1471.273059
[169] E="Units of value from long-term income increases (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AS  =I153*I161   <- as written in I169  fmt #,##0
        values: I=14889.69447, J=6733.93038, K=12239.87104, L=3392.211468, M=8414.849388, N=12498.26535, O=19466.43674, P=31974.30796, Q=24025.78256, R=790.6468974, S=2341.590835, T=716.3660643, U=1004.33658, V=1548.497179, W=1936.041394, X=4486.699746, Y=458.5349959, Z=1234.807772, AA=69.6135356, AB=654.8690492, AC=272.0487541, AD=108.1827992, AE=497.0023061, AF=244.6797383, AG=1096.115344, AH=1277.523379, AI=231.3349411, AJ=2283.669982, AK=4960.921873, AL=1785.598893, AM=1515.283627, AN=270.3114627, AO=986.9128288, AP=1268.18516, AQ=622.6720404, AR=4663.026633, AS=3675.336845
[170] E="Units of value from consumption increases (before final adjustments)" | F="UoV" | G="calc"
    I:AS  =I154*$H162   <- as written in I170  fmt #,##0
        values: I=1959.642412, J=1959.642412, K=1959.642412, L=1959.642412, M=1959.642412, N=1959.642412, O=1959.642412, P=1959.642412, Q=1959.642412, R=1959.642412, S=1959.642412, T=1959.642412, U=1959.642412, V=1959.642412, W=1959.642412, X=1959.642412, Y=1959.642412, Z=1959.642412, AA=1959.642412, AB=1959.642412, AC=1959.642412, AD=1959.642412, AE=1959.642412, AF=1959.642412, AG=1959.642412, AH=1959.642412, AI=1959.642412, AJ=1959.642412, AK=1959.642412, AL=1959.642412, AM=1959.642412, AN=1959.642412, AO=1959.642412, AP=1959.642412, AQ=1959.642412, AR=1959.642412, AS=1959.642412
[172] C="Initial cost-effectiveness (before final adjustments)"
[173] E="Total spending contributed by grantee" | G="feed"
    F,H:AS  =F11   <- as written in F173
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000, AP=1000000, AQ=1000000, AR=1000000, AS=1000000
[174] E="Total units of value from all outcomes (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AS  =SUM(I165:I170)   <- as written in I174  fmt #,##0
        values: I=75026.59744, J=34383.41278, K=62477.19018, L=18339.35833, M=42221.25051, N=64980.19192, O=100429.2219, P=161536.0346, Q=119059.7318, R=5860.813074, S=13159.12866, T=5769.386011, U=7144.460708, V=9872.334458, W=11987.17706, X=25445.95076, Y=4419.467256, Z=8261.357414, AA=2310.376994, AB=5213.50588, AC=3358.853437, AD=2562.266051, AE=4432.628861, AF=3277.506367, AG=7673.599004, AH=9484.485641, AI=3189.790796, AJ=13824.40237, AK=27522.50101, AL=11925.0095, AM=9988.395246, AN=3512.825597, AO=7319.61854, AP=8839.296088, AQ=5103.895787, AR=24529.24722, AS=21392.18049
[175] E="Units of value generated per dollar (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AS  =I174/I173   <- as written in I175  fmt #,##0.000
        values: I=0.07502659744, J=0.03438341278, K=0.06247719018, L=0.01833935833, M=0.04222125051, N=0.06498019192, O=0.1004292219, P=0.1615360346, Q=0.1190597318, R=0.005860813074, S=0.01315912866, T=0.005769386011, U=0.007144460708, V=0.009872334458, W=0.01198717706, X=0.02544595076, Y=0.004419467256, Z=0.008261357414, AA=0.002310376994, AB=0.00521350588, AC=0.003358853437, AD=0.002562266051, AE=0.004432628861, AF=0.003277506367, AG=0.007673599004, AH=0.009484485641, AI=0.003189790796, AJ=0.01382440237, AK=0.02752250101, AL=0.0119250095, AM=0.009988395246, AN=0.003512825597, AO=0.00731961854, AP=0.008839296088, AQ=0.005103895787, AR=0.02452924722, AS=0.02139218049
[176] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" | F="UoV" | G="input"
    H:AS  =Inputs!H266   <- as written in H176  fmt 0.000
        values: H=0.0033545, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[177] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AS  =I175/$H176   <- as written in I177  fmt 0.0
        values: I=22.36595542, J=10.24993673, K=18.62488901, L=5.46709147, M=12.58645119, N=19.3710514, O=29.93865609, P=48.15502598, Q=35.49254188, R=1.747149523, S=3.922828636, T=1.719894474, U=2.129813894, V=2.94301221, W=3.573461636, X=7.585616562, Y=1.317474215, Z=2.462768643, AA=0.6887396016, AB=1.554182704, AC=1.00129779, AD=0.7638294981, AE=1.321397782, AF=0.9770476575, AG=2.287553735, AH=2.827391755, AI=0.9508990298, AJ=4.1211514, AK=8.204650769, AL=3.55492905, AM=2.977610745, AN=1.047197972, AO=2.182029674, AP=2.635056219, AQ=1.521507166, AR=7.312340803, AS=6.377159185
[179] C="Proportion of impact attributed to different outcomes"
[180] E="Proportion of total units of value attributed to mortality reduction among people under age 5" | F="%" | G="calc" | H="-"
    I:AS  =I165/I$174   <- as written in I180  fmt 0%
        values: I=0.5995679391, J=0.5931763604, K=0.5915189624, L=0.5584929452, M=0.6011199675, N=0.5763000877, O=0.5799546393, P=0.5941750271, Q=0.6092991937, R=0.4108864273, S=0.5413801605, T=0.3722757936, U=0.4213633161, V=0.4732136906, W=0.4795228345, X=0.5199565733, Y=0.3087562372, Z=0.4471708584, AA=0.09040175126, AB=0.3850732202, AC=0.2454513134, AD=0.124903738, AE=0.3357362455, AF=0.222373062, AG=0.4221919063, AH=0.391066538, AI=0.2115115117, AJ=0.4887614758, AK=0.5376450962, AL=0.440355219, AM=0.4507284189, AN=0.2261704601, AO=0.4002845148, AP=0.4189636664, AQ=0.3694687066, AR=0.5753828828, AS=0.5078305339
[181] E="Proportion of total units of value attributed to mortality reduction among 5-14-year-olds" | F="%" | G="calc" | H="-"
    I:AS  =I166/I$174   <- as written in I181  fmt 0%
        values: I=0.0479958667, J=0.04586898019, K=0.047726103, L=0.04505366272, M=0.04920029649, N=0.0512968026, O=0.05251312716, P=0.05169297265, Q=0.04915364474, R=0.0293000864, S=0.03924507583, T=0.03287569475, U=0.03732941751, V=0.03858902995, W=0.04747611585, X=0.055377846, Y=0.02978735515, Z=0.04053724809, AA=0.007913947923, AB=0.02478781163, AC=0.01883076827, AD=0.01286352287, AE=0.03011881416, AF=0.02122088643, AG=0.04389745325, AH=0.04844178623, AI=0.02513007315, AJ=0.05025123808, AK=0.05050276627, AL=0.04822649211, AM=0.04427733038, AN=0.02491404106, AO=0.03966452833, AP=0.04917769846, AQ=0.02861059675, AR=0.04490844186, AS=0.0527707989
[182] E="Proportion of total units of value attributed to mortality reduction among 15-49-year-olds" | F="%" | G="calc" | H="-"
    I:AS  =I167/I$174   <- as written in I182  fmt 0%
        values: I=0.07604793812, J=0.06076731442, K=0.08396988741, L=0.06509238581, M=0.0633719459, N=0.09255096595, O=0.08997339605, P=0.09312370696, Q=0.0712733586, R=0.05331557675, S=0.05460984939, T=0.07822753089, U=0.07722232919, V=0.0797411292, W=0.09031372835, X=0.09789483609, Y=0.0675681871, Z=0.08064559628, AA=0.01429716811, AB=0.05778615587, AC=0.04307777885, AD=0.032543135, AE=0.05244557139, AF=0.05044568007, AG=0.07827908901, AH=0.1383410622, AI=0.04804389714, AJ=0.1035103434, AK=0.09919844217, AL=0.1189982597, AM=0.09354891659, AN=0.06182558236, AO=0.0973418834, AP=0.112538075, AQ=0.05910816571, AR=0.07393915833, AS=0.1072094207
[183] E="Proportion of total units of value attributed to mortality reduction among 50-74-year-olds" | F="%" | G="calc" | H="-"
    I:AS  =I168/I$174   <- as written in I183  fmt 0%
        values: I=0.05181007373, J=0.04734528859, K=0.04950988623, L=0.03953760754, M=0.04059048723, N=0.05735498978, O=0.06421376966, P=0.05093782542, Q=0.05201843999, R=0.03723037376, S=0.0379018402, T=0.05279199258, U=0.04922101506, V=0.05310558894, W=0.05769972939, X=0.07343605023, Y=0.04672330956, Z=0.04497253128, AA=0.009064697611, AB=0.03086465426, AC=0.02821961408, AD=0.02265974484, AE=0.02748091425, AF=0.03339961858, AG=0.05741452784, AH=0.08083892698, AI=0.02844271578, AJ=0.05053330195, AK=0.06120255421, AL=0.07835392252, AM=0.06354900515, AN=0.0522864476, AO=0.06015322654, AP=0.05415261698, AQ=0.03686284866, AR=0.03577880005, AS=0.06877620819
[184] E="Proportion of total units of value attributed to long-term income increases" | F="%" | G="calc" | H="-"
    I:AS  =I169/I$174   <- as written in I184  fmt 0%
        values: I=0.1984588796, J=0.1958482255, K=0.1959094352, L=0.1849689289, M=0.1993036513, N=0.192339619, O=0.1938323964, P=0.1979391659, Q=0.2017960414, R=0.1349039608, S=0.1779442162, T=0.1241667766, U=0.1405755621, V=0.1568521798, W=0.1615093683, X=0.1763227395, Y=0.1037534548, Z=0.1494679034, AA=0.03013081233, AB=0.1256101104, AC=0.08099452958, AD=0.04222153245, AE=0.1121236001, AF=0.07465423738, AG=0.142842406, AH=0.1346961161, AI=0.0725235465, AJ=0.1651912264, AK=0.1802496754, AL=0.149735637, AM=0.151704412, AN=0.07694986708, AO=0.1348311833, AP=0.1434712841, AQ=0.1219993641, AR=0.1901006823, AS=0.1718074905
[185] E="Proportion of total units of value attributed to consumption increases" | F="%" | G="calc" | H="-"
    I:AS  =I170/I$174   <- as written in I185  fmt 0%
        values: I=0.02611930273, J=0.05699383084, K=0.03136572573, L=0.1068544698, M=0.04641365161, N=0.03015753499, O=0.01951267146, P=0.01213130195, Q=0.01645932157, R=0.334363575, S=0.1489188579, T=0.3396622115, U=0.2742883601, V=0.1984983815, W=0.1634782236, X=0.07701195488, Y=0.4434114562, Z=0.2372058626, AA=0.8481916228, AB=0.3758780477, AC=0.5834259958, AD=0.7648083268, AE=0.4420948545, AF=0.5979065155, AG=0.2553746176, AH=0.2066155705, AI=0.6143482558, AJ=0.1417524142, AK=0.07120146571, AL=0.1643304697, AM=0.1961919171, AN=0.5578536018, AO=0.2677246636, AP=0.2216966591, AQ=0.3839503182, AR=0.07989003468, AS=0.09160554777
[187] C="Cost per life saved (before final adjustments)"
[188] E="Total spending contributed by grantee" | F="$" | G="feed"
    H:AS  =H11   <- as written in H188
        values: H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000, AP=1000000, AQ=1000000, AR=1000000, AS=1000000
[189] E="Total lives saved (before final adjustments)" | F="#" | G="calc" | H="-"
    I:AS  =SUM(I149:I152)   <- as written in I189  fmt #,##0
        values: I=560.5520676, J=245.7647602, K=463.7308221, L=122.8940818, M=300.0664864, N=492.9325051, O=779.6471334, P=1227.178737, Q=895.634209, R=30.15694618, S=83.8331658, T=31.42762589, U=41.50233502, V=62.98851179, W=80.45030222, X=192.4286371, Y=20.47061457, Z=49.46861925, AA=2.745732674, AB=24.93564672, AC=11.19506082, AD=5.17249486, AE=18.91440574, AF=10.96503722, AG=46.56752975, AH=66.07422496, AI=10.02030097, AJ=93.59297377, AK=203.7290886, AL=85.18799529, AM=66.01137287, AN=13.91329886, AO=44.62765786, AP=55.98928458, AQ=24.65872242, AR=167.8327752, AS=158.6993053
[190] E="Cost per life saved (before final adjustments)" | F="$" | G="calc" | H="-"
    I:AS  =I188/I189   <- as written in I190  fmt "$"#,##0
        values: I=1783.9556, J=4068.931605, K=2156.423408, L=8137.088336, M=3332.59476, N=2028.675305, O=1282.631536, P=814.877222, Q=1116.52725, R=33159.85624, S=11928.45326, T=31819.13911, U=24095.02982, V=15875.91089, W=12430.0341, X=5196.731709, Y=48850.51188, Z=20214.83549, AA=364201.5151, AB=40103.23097, AC=89325.10654, AD=193330.3033, AE=52869.75513, AF=91198.96085, AG=21474.19039, AH=15134.49459, AI=99797.40159, AJ=10684.56274, AK=4908.47923, AL=11738.74319, AM=15148.90475, AN=71873.68071, AO=22407.62899, AP=17860.56042, AQ=40553.60139, AR=5958.311773, AS=6301.224811
[192] A="Adjustments"
[194] C="Supplemental grantee-level adjustments"
[195] D="Risk of wastage"
[196] E="Double treatment" | F="%" | G="input"
    H:AS  =Inputs!H272   <- as written in H196  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[197] E="Ineffective goods" | F="%" | G="input"
    H:AS  =Inputs!H273   <- as written in H197  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[198] E="Goods purchased and left in storage until they expire / recipients don't receive cash or it is taken back from them inappropriately" | F="%" | G="input"
    H:AS  =Inputs!H274   <- as written in H198  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[199] D="Quality of monitoring and evaluation"
[200] E="Misappropriation without monitoring results" | F="%" | G="input"
    H:AS  =Inputs!H276   <- as written in H200  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[201] E="False monitoring results" | F="%" | G="input"
    H:AS  =Inputs!H277   <- as written in H201  fmt 0%
        values: H=-0.02, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[202] D="Confidence in funds being used for intended purpose"
[203] E="Change of priorities" | F="%" | G="input"
    H:AS  =Inputs!H279   <- as written in H203  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[204] E="Non-funding bottlenecks" | F="%" | G="input"
    H:AS  =Inputs!H280   <- as written in H204  fmt 0%
        values: H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[205] E="Within-org fungibility" | F="%" | G="input"
    H:AS  =Inputs!H281   <- as written in H205  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[207] D="Total supplemental grantee-level adjustment" | F="%" | G="calc" | I:AS="-"
    H  =SUM(H196:H205)   <- as written in H207  fmt 0%
        values: H=-0.07
[209] C="Supplemental intervention-level adjustments"
[210] D="Adjustments not affecting cost per life saved"
[211] E="Morbidity effects from directly incentivized vaccines and rotavirus"
    F:AS  =Inputs!F284   <- as written in F211
        values: F=%, G=input, H=0.06, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[212] E="Morbidity effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)"
    F:AS  =Inputs!F285   <- as written in F212
        values: F=%, G=input, H=0.007, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[213] E="Inflation"
    F:AS  =Inputs!F286   <- as written in F213
        values: F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[214] E="Treatment costs averted from prevention"
    F:AS  =Inputs!F287   <- as written in F214
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[215] E="Investment of income increases"
    F:AS  =Inputs!F288   <- as written in F215
        values: F=%, G=input, H=0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[216] E="Increased clinic utilization"
    F:AS  =Inputs!F289   <- as written in F216
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[217] D="Adjustments affecting cost per life saved"
[218] E="Lower likelihood of infecting others"
    F:AS  =Inputs!F290   <- as written in F218
        values: F=%, G=input, H=0.06, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[219] E="Herd immunity"
    F:AS  =Inputs!F291   <- as written in F219
        values: F=%, G=input, H=0.125, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[220] E="Mortality effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)"
    F:AS  =Inputs!F292   <- as written in F220
        values: F=%, G=input, H=0.036, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[221] E="Effects during outbreaks"
    F:AS  =Inputs!F293   <- as written in F221
        values: F=%, G=input, H=0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[222] E="Increasing vaccination rates independent of New Incentives' program"
    F:AS  =Inputs!F294   <- as written in F222
        values: F=%, G=input, H=-0.175, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[223] E="Vaccine-derived polio outbreaks"
    F:AS  =Inputs!F295   <- as written in F223
        values: F=%, G=input, H=-0.02, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[224] E="Serotype replacement"
    F:AS  =Inputs!F296   <- as written in F224
        values: F=%, G=input, H=-0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[225] E="Increased timeliness of vaccination"
    F:AS  =Inputs!F297   <- as written in F225
        values: F=%, G=input, H=0.035, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[227] D="Total supplemental intervention-level adjustment" | F="%" | G="calc" | I:AS="-"
    H  =SUM(H211:H226)   <- as written in H227  fmt 0%
        values: H=0.328
[229] C="Leverage and funging adjustment"
[230] E="Adjustment for the possibility of crowding funding into the program (leverage)" | F="%" | G="supp"
    H:AS  =LeverageFunging!H95   <- as written in H230
        values: H=-, I=-0.04389222939, J=-0.05871560674, K=-0.04143220233, L=-0.08453609522, M=-0.06509396122, N=-0.05653573269, O=-0.05129101533, P=-0.03944465594, Q=-0.03420496148, R=-0.1042663911, S=-0.05891436564, T=-0.1385821425, U=-0.1397052583, V=-0.1180359655, W=-0.09698169505, X=-0.1213887277, Y=-0.08916235679, Z=-0.130320669, AA=-0.0179432682, AB=-0.09823154147, AC=-0.08071465435, AD=-0.05763144302, AE=-0.1022441881, AF=-0.1022664874, AG=-0.1299149306, AH=-0.202746002, AI=-0.1279423332, AJ=-0.1196675563, AK=-0.09297972513, AL=-0.1789692178, AM=-0.1546380873, AN=-0.1588186883, AO=-0.2148037363, AP=-0.126705157, AQ=-0.107912169, AR=-0.06346006704, AS=-0.06556101841
[231] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="supp"
    H:AS  =LeverageFunging!H96   <- as written in H231
        values: H=-, I=-0.09454246312, J=-0.08809133855, K=-0.0934462414, L=-0.07767313257, M=-0.09030202996, N=-0.09369868863, O=-0.0959228956, P=-0.09746520692, Q=-0.09656088237, R=-0.03013590142, S=-0.06888392591, T=-0.02902876987, U=-0.04268840727, V=-0.05852445801, W=-0.06584179742, X=-0.0839086216, Y=-0.007350728345, Z=-0.05043666533, AA=0.07722667056, AB=-0.02146159767, AC=0.02190481959, AD=0.05980402274, AE=-0.007625827666, AF=0.0249304735, AG=-0.04664036756, AH=-0.05682839979, AI=0.02836591757, AJ=-0.07038132924, AK=-0.08512270297, AL=-0.06566372359, AM=-0.05900638568, AN=0.01656155738, AO=-0.04405986868, AP=-0.05367725911, AQ=-0.01977492499, AR=-0.0833072569, AS=-0.08085934145
[233] D="Overall adjustment for leverage and funging" | F="%" | G="supp"
    H:AS  =LeverageFunging!H97   <- as written in H233
        values: H=-, I=-0.1384346925, J=-0.1468069453, K=-0.1348784437, L=-0.1622092278, M=-0.1553959912, N=-0.1502344213, O=-0.1472139109, P=-0.1369098629, Q=-0.1307658439, R=-0.1344022925, S=-0.1277982916, T=-0.1676109124, U=-0.1823936656, V=-0.1765604235, W=-0.1628234925, X=-0.2052973493, Y=-0.09651308513, Z=-0.1807573343, AA=0.05928340236, AB=-0.1196931391, AC=-0.05880983476, AD=0.002172579726, AE=-0.1098700157, AF=-0.07733601386, AG=-0.1765552982, AH=-0.2595744018, AI=-0.09957641561, AJ=-0.1900488856, AK=-0.1781024281, AL=-0.2446329413, AM=-0.213644473, AN=-0.1422571309, AO=-0.258863605, AP=-0.1803824161, AQ=-0.127687094, AR=-0.1467673239, AS=-0.1464203599
[235] A="Cost-effectiveness (after final adustments)"
[237] C="Cost-effectiveness after all adjustments"
[238] E="Total value generated by grantee spending after adjusting for leverage and funging" | F="UoV" | G="supp"
    H  =LeverageFunging!H92   <- as written in H238  (pattern 1 of 2 in this row)  fmt 0
        values: H=-
    I:AS  =I174*(1+$H207)*(1+$H227)*(1+I233)   <- as written in I238  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=79833.37278, J=36230.74932, K=66754.36156, L=18975.82788, M=44041.81964, N=68196.35274, O=105774.5603, P=172189.4723, Q=127815.2597, R=6265.489279, S=14175.066, T=5931.123933, U=7214.308723, V=10039.97474, W=12394.09945, X=24974.93506, Y=4931.4293, Z=8358.820463, AA=3022.567737, AB=5668.197548, AC=3904.356433, AD=3171.376195, AE=4872.99341, AF=3734.806767, AG=7803.951539, AH=8673.137506, AI=3547.236021, AJ=13828.85417, AK=27937.44061, AL=11124.94311, AM=9700.534989, AN=3721.30039, AO=6699.88908, AP=8947.670285, AQ=5498.637883, AR=25848.3439, AS=22551.7436
[239] F="$" | G="feed"
    E,H:AS  =E11   <- as written in E239
        values: E=Total spending contributed by grantee, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000, AP=1000000, AQ=1000000, AR=1000000, AS=1000000
[240] E="Units of value generated per dollar spent by the grantee, after accounting for all adjustments" | F="UoV" | G="calc" | H="-"
    I:AS  =I238/I239   <- as written in I240  fmt #,##0.000
        values: I=0.07983337278, J=0.03623074932, K=0.06675436156, L=0.01897582788, M=0.04404181964, N=0.06819635274, O=0.1057745603, P=0.1721894723, Q=0.1278152597, R=0.006265489279, S=0.014175066, T=0.005931123933, U=0.007214308723, V=0.01003997474, W=0.01239409945, X=0.02497493506, Y=0.0049314293, Z=0.008358820463, AA=0.003022567737, AB=0.005668197548, AC=0.003904356433, AD=0.003171376195, AE=0.00487299341, AF=0.003734806767, AG=0.007803951539, AH=0.008673137506, AI=0.003547236021, AJ=0.01382885417, AK=0.02793744061, AL=0.01112494311, AM=0.009700534989, AN=0.00372130039, AO=0.00669988908, AP=0.008947670285, AQ=0.005498637883, AR=0.0258483439, AS=0.0225517436
[241] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program, after all adjustments" | F="xcash" | G="calc" | H="-"
    I:AS  =I240/$H176   <- as written in I241  fmt #,##0.0
        values: I=23.79888889, J=10.80064073, K=19.89994382, L=5.656827509, M=13.12917563, N=20.32981152, O=31.53213901, P=51.33089054, Q=38.10262623, R=1.867786341, S=4.225686691, T=1.768109683, U=2.150636078, V=2.992986954, W=3.694768058, X=7.445203475, Y=1.470093695, Z=2.491823062, AA=0.9010486621, AB=1.689729482, AC=1.163916063, AD=0.9454095081, AE=1.452673546, AF=1.113372117, AG=2.326412741, AH=2.58552318, AI=1.057455961, AJ=4.122478511, AK=8.328347179, AL=3.316423642, AM=2.891797582, AN=1.109345771, AO=1.997283971, AP=2.667363328, AQ=1.639182556, AR=7.705572783, AS=6.722833091
[243] A="Counterfactual impact"
[245] C="Adjustments affecting program outputs (people covered)"
[246] E="Total supplemental grantee-level adjustment" | F="%" | G="feed"
    H:AS  =H207   <- as written in H246  fmt 0%
        values: H=-0.07, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[247] E="Leverage and funging adjustment for counterfactual impact estimates" | F="%" | G="supp"
    H:AS  =LeverageFunging!H100   <- as written in H247
        values: H=-, I=-0.1384346925, J=-0.1468069453, K=-0.1348784437, L=-0.1622092278, M=-0.1553959912, N=-0.1502344213, O=-0.1472139109, P=-0.1369098629, Q=-0.1307658439, R=-0.1344022925, S=-0.1277982916, T=-0.1676109124, U=-0.1823936656, V=-0.1765604235, W=-0.1628234925, X=-0.2052973493, Y=-0.09651308513, Z=-0.1807573343, AA=-0.0179432682, AB=-0.1196931391, AC=-0.08071465435, AD=-0.05763144302, AE=-0.1098700157, AF=-0.1022664874, AG=-0.1765552982, AH=-0.2595744018, AI=-0.1279423332, AJ=-0.1900488856, AK=-0.1781024281, AL=-0.2446329413, AM=-0.213644473, AN=-0.1588186883, AO=-0.258863605, AP=-0.1803824161, AQ=-0.127687094, AR=-0.1467673239, AS=-0.1464203599
[248] D="Overall adjustment for program outputs" | F="%" | G="calc" | H="-"
    I:AS  =((1+$H246)*(1+I247))-1   <- as written in I248  fmt 0%
        values: I=-0.198744264, J=-0.2065304591, K=-0.1954369527, L=-0.2208545818, M=-0.2145182718, N=-0.2097180118, O=-0.2069089372, P=-0.1973261725, Q=-0.1916122348, R=-0.194994132, S=-0.1888524111, T=-0.2258781485, U=-0.239626109, V=-0.2342011939, W=-0.221425848, X=-0.2609265349, Y=-0.1597571692, Z=-0.2381043209, AA=-0.08668723942, AB=-0.1813146194, AC=-0.1450646285, AD=-0.123597242, AE=-0.1721791146, AF=-0.1651078332, AG=-0.2341964273, AH=-0.3114041937, AI=-0.1889863699, AJ=-0.2467454636, AK=-0.2356352581, AL=-0.2975086355, AM=-0.2686893599, AN=-0.2177013801, AO=-0.3107431527, AP=-0.237755647, AQ=-0.1887489974, AR=-0.2064936113, AS=-0.2061709347
[250] C="Adjustments affecting program outcomes (lives saved)"
[251] E="Total supplemental grantee-level adjustment" | F="%" | G="feed"
    H:AS  =H207   <- as written in H251  fmt 0%
        values: H=-0.07, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[252] E="Total supplemental intervention-level adjustment affecting lives saved" | F="%" | G="calc" | H="-"
    I:AS  =SUM($H218:$H226,I218:I226)   <- as written in I252  fmt 0%
        values: I=0.061, J=0.061, K=0.061, L=0.061, M=0.061, N=0.061, O=0.061, P=0.061, Q=0.061, R=0.061, S=0.061, T=0.061, U=0.061, V=0.061, W=0.061, X=0.061, Y=0.061, Z=0.061, AA=0.061, AB=0.061, AC=0.061, AD=0.061, AE=0.061, AF=0.061, AG=0.061, AH=0.061, AI=0.061, AJ=0.061, AK=0.061, AL=0.061, AM=0.061, AN=0.061, AO=0.061, AP=0.061, AQ=0.061, AR=0.061, AS=0.061
[253] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:AS  =LeverageFunging!F100   <- as written in F253
        values: F=%, H=-, I=-0.1384346925, J=-0.1468069453, K=-0.1348784437, L=-0.1622092278, M=-0.1553959912, N=-0.1502344213, O=-0.1472139109, P=-0.1369098629, Q=-0.1307658439, R=-0.1344022925, S=-0.1277982916, T=-0.1676109124, U=-0.1823936656, V=-0.1765604235, W=-0.1628234925, X=-0.2052973493, Y=-0.09651308513, Z=-0.1807573343, AA=-0.0179432682, AB=-0.1196931391, AC=-0.08071465435, AD=-0.05763144302, AE=-0.1098700157, AF=-0.1022664874, AG=-0.1765552982, AH=-0.2595744018, AI=-0.1279423332, AJ=-0.1900488856, AK=-0.1781024281, AL=-0.2446329413, AM=-0.213644473, AN=-0.1588186883, AO=-0.258863605, AP=-0.1803824161, AQ=-0.127687094, AR=-0.1467673239, AS=-0.1464203599
[254] D="Overall adjustment for program outcomes" | F="%" | G="calc" | H="-"
    I:AS  =((1+$H251)*(1+I252)*(1+I253))-1   <- as written in I254  fmt 0%
        values: I=-0.1498676641, J=-0.1581288171, K=-0.1463586068, L=-0.1733267113, M=-0.1666038864, N=-0.1615108105, O=-0.1585303823, P=-0.148363069, Q=-0.1423005811, R=-0.1458887741, S=-0.1393724082, T=-0.1786567156, U=-0.1932433016, V=-0.1874874667, W=-0.1739328247, X=-0.2158430535, Y=-0.1085023565, Z=-0.1916286845, AA=-0.03097516103, AB=-0.1313748112, AC=-0.09291357089, AD=-0.07013667377, AE=-0.1216820406, AF=-0.1141794111, AG=-0.1874824094, AH=-0.2693998495, AI=-0.1395145384, AJ=-0.2007969369, AK=-0.1890090089, AL=-0.2546566622, AM=-0.2240794109, AN=-0.1699811643, AO=-0.268698485, AP=-0.1912587414, AQ=-0.1392626862, AR=-0.1580897216, AS=-0.1577473617
[256] C="Counterfactual program outputs"
[257] E="Total people vaccinated who wouldn't have been vaccinated otherwise" | F="#" | G="calc" | H="-"
    I:AS  =I38*(1+I$248)   <- as written in I257  fmt #,##0
        values: I=9685.345134, J=5879.952972, K=7644.703553, L=4433.900056, M=7924.081586, N=10656.80838, O=14995.65735, P=18773.17596, Q=12084.1135, R=1805.686356, S=2308.284201, T=2271.889758, U=2785.803369, V=3275.593196, W=3322.367965, X=8379.646741, Y=1215.338719, Z=3010.934315, AA=138.9776564, AB=1539.001065, AC=850.7810134, AD=475.0381735, AE=1377.137923, AF=1027.184194, AG=2802.312816, AH=4860.394428, AI=1214.914397, AJ=4574.09945, AK=7179.891125, AL=5503.248475, AM=4146.246704, AN=1602.034321, AO=3977.886868, AP=3133.626614, AQ=1640.093188, AR=4533.94485, AS=4086.662757
[258] E="Cost per person counterfactually vaccinated" | F="$" | G="calc" | H="-"
    I:AS  =I11/I257   <- as written in I258  fmt "$"#,##0
        values: I=103.2487729, J=170.0693874, K=130.8095197, L=225.5350791, M=126.1975901, N=93.83672525, O=66.68597291, P=53.26749199, Q=82.75327766, R=553.8060342, S=433.2222175, T=440.1622026, U=358.9628799, V=305.2882151, W=300.9901404, X=119.3367729, Y=822.8158821, Z=332.1228215, AA=7195.401231, AB=649.7721298, AC=1175.390593, AD=2105.093982, AE=726.1436803, AF=973.5352295, AG=356.8480986, AH=205.744619, AI=823.1032595, AJ=218.6222689, AK=139.277878, AL=181.7108576, AM=241.1819825, AN=624.2063524, AO=251.3897537, AP=319.1190665, AQ=609.7214518, AR=220.5584834, AS=244.6984397
[260] C="Counterfactual program outcomes"
[261] E="Total lives saved that wouldn't have been saved otherwise" | F="#" | G="calc" | H="-"
    I:AS  =I189*(1+I$254)   <- as written in I261  fmt #,##0
        values: I=476.5434386, J=206.9022694, K=395.859825, L=101.5932548, M=250.0742436, N=413.3185766, O=656.0493753, P=1045.110733, Q=768.1849406, R=25.75738627, S=72.14913559, T=25.81286947, U=33.48228678, V=51.17895528, W=66.45735391, X=150.8942525, Y=18.24950465, Z=39.98901282, AA=2.660683162, AB=21.65973084, AC=10.15488774, AD=4.809713276, AE=16.61286225, AF=9.713055727, AG=37.83693707, AH=48.2738387, AI=8.622323305, AJ=74.79979133, AK=165.2224555, AL=63.49430475, AM=51.21958333, AN=11.54830012, AO=32.6362738, AP=45.28084448, AQ=21.2246825, AR=141.3001385, AS=133.6649086
[262] E="Cost per life counterfactually saved" [note] | F="$" | G="calc" | H="-"
    I:AS  =I11/I261   <- as written in I262  fmt "$"#,##0
        values: I=2098.444589, J=4833.199767, K=2526.146723, L=9843.173171, M=3998.812456, N=2419.441217, O=1524.275516, P=956.836408, Q=1301.769857, R=38823.81502, S=13860.17991, T=38740.36558, U=29866.53829, V=19539.28122, W=15047.2437, X=6627.157653, Y=54796.00786, Z=25006.86887, AA=375843.3226, AB=46168.62542, AC=98474.74691, AD=207912.6016, AE=60194.32321, AF=102954.2122, AG=26429.2006, AH=20715.15394, AI=115978.0218, AJ=13369.02125, AK=6052.446062, AL=15749.44405, AM=19523.78241, AN=86592.83093, AO=30640.75286, AP=22084.39378, AQ=47114.95684, AR=7077.1339, AS=7481.395159
```
