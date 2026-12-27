# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AT="Nigeria"
[3] F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna - cohort 17" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kaduna" | AH="Kogi" | AI="Kwara" | AJ="Lagos" | AK="Nasarawa" | AL="Niger" | AM="Ogun" | AN="Ondo" | AO="Osun" | AP="Oyo" | AQ="Plateau" | AR="Rivers" | AS="Taraba" | AT="Yobe"
[4] A="Simple CEA"
[6] C="Grant"
[7] E="Grant size" | F="$" | G="input"
    H:AT  =Inputs!H8   <- as written in H7  fmt "$"#,##0
        values: H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[9] C="Under-five mortality benefits"
[10] E="Cost per child reached" | F="$" | G="input"
    H:AT  ='Main CEA'!H16   <- as written in H10  fmt "$"#,##0.00
        values: H=18.21258998, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[11] E="Number of children reached" | F="#" | G="calc" | H="-"
    I:AT  =IF(I7="-",$H7/$H10,I7/$H10)   <- as written in I11  fmt #,##0
        values: I=54907.07257, J=54907.07257, K=54907.07257, L=54907.07257, M=54907.07257, N=54907.07257, O=54907.07257, P=54907.07257, Q=54907.07257, R=54907.07257, S=54907.07257, T=54907.07257, U=54907.07257, V=54907.07257, W=54907.07257, X=54907.07257, Y=54907.07257, Z=54907.07257, AA=54907.07257, AB=54907.07257, AC=54907.07257, AD=54907.07257, AE=54907.07257, AF=54907.07257, AG=54907.07257, AH=54907.07257, AI=54907.07257, AJ=54907.07257, AK=54907.07257, AL=54907.07257, AM=54907.07257, AN=54907.07257, AO=54907.07257, AP=54907.07257, AQ=54907.07257, AR=54907.07257, AS=54907.07257, AT=54907.07257
[12] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-"
    I:AT  =1-('Main CEA'!I36/'Main CEA'!I21)   <- as written in I12  fmt 0%
        values: I=0.8068644934, J=0.873783553, K=0.8511985772, L=0.8330159572, M=0.8310453289, N=0.798570142, O=0.6852418016, P=0.6551857772, Q=0.7821874207, R=0.9637609292, S=0.948877036, T=0.9529355992, U=0.9417046281, V=0.9322529742, W=0.9324805787, X=0.8305781235, Y=0.9765088219, Z=0.9371155965, AA=0.9974361637, AB=0.969514465, AC=0.9838367439, AD=0.9912333906, AE=0.9729893797, AF=0.9799835115, AG=0.8992541501, AH=0.94183166, AI=0.8907850237, AJ=0.9756740467, AK=0.905466033, AL=0.8579651119, AM=0.8794247194, AN=0.9111876621, AO=0.9668138555, AP=0.9097646806, AQ=0.934712838, AR=0.9673233389, AS=0.900574034, AT=0.9194190639
[13] E="Number of additional children vaccinated as a result of the program" | F="%" | G="calc" | H="-"
    I:AT  =I11*(1-I12)   <- as written in I13  fmt #,##0
        values: I=10604.50528, J=6930.175618, K=8170.250521, L=9168.604955, M=9276.806388, N=11059.92383, O=17282.45124, P=18932.73955, Q=11959.4511, R=1989.781289, S=2807.012293, T=2584.168472, U=3200.828214, V=3719.790861, W=3707.293766, X=9302.459267, Y=1289.83182, Z=3452.798506, AA=140.7727459, AB=1673.871484, AC=887.4770741, AD=481.3488609, AE=1483.074091, AF=1099.046789, AG=5531.659693, AH=3193.853268, AI=5996.674629, AJ=1335.666882, AK=5190.583386, AL=7798.719907, AM=6620.435684, AN=4876.425485, AO=1822.154042, AP=4954.557231, AQ=3584.72694, AR=1794.179802, AS=5459.188732, AT=4424.463305
[14] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input"
    H:AT  ='Main CEA'!H46   <- as written in H14
        values: H=-, I=0.06146510577, J=0.04589055486, K=0.06904244281, L=0.03139966188, M=0.04422112944, N=0.04733083875, O=0.05480458283, P=0.06823283483, Q=0.08272276375, R=0.01857007201, S=0.04286965859, T=0.01171102665, U=0.01222411878, V=0.01876948418, W=0.0230819636, X=0.01768310629, Y=0.0150351888, Z=0.01512007414, AA=0.02439124872, AB=0.01646385081, AC=0.01358171057, AD=0.009445670689, AE=0.01454569096, AF=0.009549672788, AG=0.03139966188, AH=0.01442692145, AI=0.008135080179, AJ=0.007025492284, AK=0.01855331519, AL=0.0273732153, AM=0.01039778318, AN=0.01233637974, AO=0.006346537601, AP=0.007946514214, AQ=0.01493239516, AR=0.01527572341, AS=0.04549388773, AT=0.03999342442
[15] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input"
    H:AT  ='Main CEA'!H43   <- as written in H15
        values: H=-, I=0.5298261631, J=0.5260729942, K=0.5548040201, L=0.5367910036, M=0.522561876, N=0.5441534681, O=0.5488202783, P=0.5341168779, Q=0.5458465425, R=0.4991270607, S=0.5220805793, T=0.5337475454, U=0.5402839821, V=0.5270285104, W=0.5151660839, X=0.5251906492, Y=0.5405412767, Z=0.5323685686, AA=0.5347072578, AB=0.5337336877, AC=0.5355186264, AD=0.5444103583, AE=0.5338486992, AF=0.5335167545, AG=0.5367910036, AH=0.5679387182, AI=0.5417425334, AJ=0.5306963048, AK=0.5366629897, AL=0.5272879093, AM=0.5307805714, AN=0.526429591, AO=0.5394384761, AP=0.5432356751, AQ=0.529603696, AR=0.5328579666, AS=0.5191449309, AT=0.5583475557
[16] E="Number of deaths averted before age five" | F="#" | G="calc" | H="-"
    I:AT  =I13*I14*I15   <- as written in I16  fmt #,##0
        values: I=345.3444223, J=167.3067862, K=312.9616491, L=154.5373501, M=214.3710058, N=284.8509932, O=519.8192595, P=689.9906049, Q=540.0162724, R=18.44293547, S=62.82491038, T=16.15294387, U=21.13985577, V=36.79636941, W=44.08359625, X=86.3919585, Y=10.48264397, Z=27.79313664, AA=1.83598317, AB=14.70883066, AC=6.454850605, AD=2.475250338, AE=11.51636427, AF=5.599544952, AG=93.23643398, AH=26.16917938, AI=26.42805837, AJ=4.979904136, AK=51.68200344, AL=112.5633343, AM=36.53779591, AN=31.66865471, AO=6.238265667, AP=21.38798136, AQ=28.34892279, AR=14.60424845, AS=128.9346893, AT=98.79928663
[18] C="Initial cost-effectiveness estimate"
[19] E="Cost per under-five death averted (before adjustments)" | F="$" | G="calc" | H="-"
    I:AT  =IF(I7="-",$H7/I16,I7/I16)   <- as written in I19  fmt "$"#,##0
        values: I=2895.659913, J=5977.043864, K=3195.279687, L=6470.927574, M=4664.809947, N=3510.607384, O=1923.745574, P=1449.295096, Q=1851.79605, R=54221.3034, S=15917.25311, T=61908.21985, U=47304.01243, V=27176.59422, W=22684.17473, X=11575.15141, Y=95395.7802, Z=35980.10592, AA=544667.3021, AB=67986.36977, AC=154922.2532, AD=403999.5408, AE=86832.96021, AF=178585.9402, AG=10725.42093, AH=38212.89103, AI=37838.5724, AJ=200807.0783, AK=19349.09511, AL=8883.887511, AM=27368.91964, AN=31576.96495, AO=160300.964, AP=46755.23057, AQ=35274.70893, AR=68473.22568, AS=7755.864659, AT=10121.53057
[20] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input"
    H:AT  ='Main CEA'!H$124   <- as written in H20  fmt 0
        values: H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[21] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AT  =IF(I7="-",((I16*$H20)/$H7)/'Main CEA'!$H$177,((I16*$H20)/I7)/'Main CEA'!$H$177)   <- as written in I21  fmt #,##0.0
        values: I=11.96816035, J=5.7981375, K=10.84591196, L=5.355603469, M=7.429182016, N=9.871716879, O=18.01471183, P=23.9121227, Q=18.7146539, R=0.6391532477, S=2.177242639, T=0.5597919347, U=0.7326169681, V=1.275204755, W=1.527748864, X=2.993975711, Y=0.3632835969, Z=0.9631912213, AA=0.06362732265, AB=0.5097451486, AC=0.2236975092, AD=0.08578158801, AE=0.3991079203, AF=0.1940562741, AG=3.231175952, AH=0.9069118099, AI=0.9158834482, AJ=0.1725821742, AK=1.791077152, AL=3.90096364, AM=1.266243703, AN=1.097500099, AO=0.2161916018, AP=0.7412159397, AQ=0.9824523919, AR=0.5061207767, AS=4.468324769, AT=3.423960628
[23] C="Adjustments for other benefits"
[24] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-"
    I:AT  =SUM('Main CEA'!I167:I169)/'Main CEA'!I166   <- as written in I24  fmt 0%
        values: I=0.1853112047, J=0.1731718362, K=0.1705662901, L=0.1714762576, M=0.1651809815, N=0.2058216601, O=0.2016963709, P=0.2022712759, Q=0.1705523426, R=0.1979580032, S=0.1641651454, T=0.2929324044, U=0.2765002296, V=0.2397883526, W=0.2693276318, X=0.309171004, Y=0.3373561859, Z=0.2511561937, AA=0.2140768549, AB=0.2033579555, AC=0.2392019078, AD=0.3523267096, AE=0.222483212, AF=0.3100596216, AG=0.1714762576, AH=0.2746080489, AI=0.4534875804, AJ=0.3447268574, AK=0.2695717648, AL=0.2457165103, AM=0.375382186, AN=0.312523881, AO=0.3928188869, AP=0.3440801767, AQ=0.3357565086, AR=0.2245310854, AS=0.1691622224, AT=0.2351152587
[25] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AT  ='Main CEA'!I170/SUM('Main CEA'!I166:I169)   <- as written in I25  fmt 0%
        values: I=0.2790562053, J=0.2812036396, K=0.2813337127, L=0.2816311907, M=0.2837793421, N=0.2758284781, O=0.2764684004, P=0.2767403788, Q=0.2820590367, R=0.2740489644, S=0.2818728666, T=0.2580694604, U=0.2623575929, V=0.2666839292, W=0.264953033, X=0.260228792, Y=0.2512404173, Z=0.2671465251, AA=0.2730194664, AB=0.2715932133, AC=0.266011749, AD=0.2497184378, AE=0.2730472012, AF=0.256253116, AG=0.2816311907, AH=0.2642362528, AI=0.2373949519, AJ=0.2557222509, AK=0.2655881868, AL=0.2683006153, AM=0.247897929, AN=0.2572028715, AO=0.2438450416, AP=0.2507860391, AQ=0.2559954561, AR=0.2694690662, AS=0.2813434142, AT=0.2707782102
[26] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AT  ='Main CEA'!I171/SUM('Main CEA'!I166:I170)   <- as written in I26  fmt 0%
        values: I=0.04062831332, J=0.08458822438, K=0.04531624022, L=0.0916797114, M=0.06633663567, N=0.04854115961, O=0.02667755807, P=0.02008422211, Q=0.02624808045, R=0.7556931727, S=0.2268881597, T=0.8096011826, U=0.6244503942, V=0.368114119, W=0.3005232707, X=0.1492396297, Y=1.212675398, Z=0.4827556088, AA=7.496410105, AB=0.9451093834, AC=2.100570457, AD=5.084992612, AE=1.186862626, AF=2.308247157, AG=0.1519571165, AH=0.5044385367, AI=0.4475260657, AJ=2.529616041, AK=0.2561617312, AL=0.1196092825, AM=0.3392020383, AN=0.4070624711, AO=1.968241866, AP=0.5915960422, AQ=0.4472510095, AR=0.936983856, AS=0.1101268367, AT=0.1371741262
[28] C="Percentage of program impact coming from different benefits"
[29] E="Mortalities averted before age five" | F="%" | G="input" | H="-"
    I:AT  =1-SUM(I30:I32)   <- as written in I29  fmt 0%
        values: I=0.6338439411, J=0.6134163153, K=0.6378139831, L=0.6101100818, M=0.62693411, N=0.6199249908, O=0.6349815598, P=0.6386441004, Q=0.6493050484, R=0.3731845601, S=0.5461796028, T=0.339732182, U=0.3820236523, V=0.4654380267, W=0.4788877606, X=0.5274042571, Y=0.2700812517, Z=0.425394683, AA=0.07615234979, AB=0.3359796213, AC=0.2055789227, AD=0.09724026678, AE=0.2938265848, AF=0.1836681447, AG=0.5781854103, AH=0.4124968667, AI=0.3841085214, AJ=0.1677818068, AK=0.495455637, AL=0.5653170525, AM=0.4350622879, AN=0.430699177, AO=0.1944642563, AP=0.3737308498, AQ=0.4118516133, AR=0.3321100836, AS=0.6012942948, AT=0.5602679555
[30] E="Mortalities averted after age five" | F="%" | G="input" | H="-"
    I:AT  =I24/((1+I24)*(1+I25)*(1+I26))   <- as written in I30  fmt 0%
        values: I=0.1174583843, J=0.1062264296, K=0.1087895649, L=0.1046193936, M=0.1035575916, N=0.1275939907, O=0.1280734762, P=0.129179357, Q=0.110740497, R=0.07387487035, S=0.08966365391, T=0.09951856492, U=0.1056296276, V=0.1116066176, W=0.1289777064, X=0.1630581037, Y=0.09111358096, Z=0.1068405094, AA=0.01630245554, AB=0.06832412889, AC=0.04917487051, AD=0.03426034324, AE=0.06537148235, AF=0.05694807544, AG=0.09914507036, AH=0.1132749598, AI=0.174188444, AJ=0.05783889497, AK=0.1335608504, AL=0.1389077334, AM=0.1633146327, AN=0.1346037784, AO=0.07638923272, AP=0.1285933769, AQ=0.1382818598, AR=0.07456903752, AS=0.1017162792, AT=0.1317275453
[31] E="Developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AT  =I25/((1+I25)*(1+I26))   <- as written in I31  fmt 0%
        values: I=0.2096555759, J=0.202366159, K=0.2100447481, L=0.2012901132, M=0.2072984545, N=0.206187023, O=0.2109606052, P=0.2124877544, Q=0.2143777144, R=0.1225161739, S=0.1792269615, T=0.1133572032, U=0.1279395407, V=0.153888533, W=0.1610557991, X=0.1796781861, Y=0.09074674048, Z=0.1421847822, AA=0.02524196162, AB=0.1098061547, AC=0.06776750209, AD=0.0328381269, AE=0.0980780269, AF=0.06165865616, AG=0.1907573897, AH=0.1389279772, AI=0.1325368812, AJ=0.0576962337, AK=0.1670593484, AL=0.1889439433, AM=0.1483363994, AN=0.1453975434, AO=0.06604628029, AP=0.1259759032, AQ=0.1408316694, AR=0.109587443, AS=0.1977873951, AT=0.1873773032
[32] E="Consumption benefits" | F="%" | G="input" | H="-"
    I:AT  =I26/(1+I26)   <- as written in I32  fmt 0%
        values: I=0.0390420987, J=0.07799109605, K=0.04335170399, L=0.08398041151, M=0.06220984392, N=0.04629399539, O=0.02598435883, P=0.01968878811, Q=0.02557674012, R=0.4304243956, S=0.1849297818, T=0.4473920499, U=0.3844071794, V=0.2690668227, W=0.2310787338, X=0.1298594531, Y=0.5480584269, Z=0.3255800254, AA=0.8823032331, AB=0.4858900952, AC=0.6774787047, AD=0.8356612631, AE=0.542723906, AF=0.6977251237, AG=0.1319121296, AH=0.3353001963, AI=0.3091661534, AJ=0.7166830645, AK=0.2039241643, AL=0.1068312708, AM=0.2532866801, AN=0.2892995012, AO=0.6631002307, AP=0.3716998701, AQ=0.3090348575, AR=0.4837334359, AS=0.09920203084, AT=0.120627196
[34] C="Additional adjustments"
[35] E="Adjustment for additional program benefits and downsides" | F="%" | G="input"
    H:AT  ='Main CEA'!H227   <- as written in H35  fmt 0%
        values: H=0.503, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[36] E="Adjustment for grantee-level factors" | F="%" | G="input"
    H:AT  ='Main CEA'!H208   <- as written in H36  fmt 0%
        values: H=-0.07, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[37] E="Adjustment for leverage" | F="%" | G="input"
    H:AT  =LeverageFunging!H95   <- as written in H37  fmt 0%
        values: H=-, I=-0.04030097901, J=-0.05261157372, K=-0.03447732594, L=-0.07495028488, M=-0.0561758475, N=-0.04983894365, O=-0.04371287529, P=-0.03628477835, Q=-0.02977477352, R=-0.08336701462, S=-0.05052929055, T=-0.1125384981, U=-0.1197694032, V=-0.09742506451, W=-0.08338904666, X=-0.1175881005, Y=-0.06881006612, Z=-0.1094261241, AA=-0.0120900607, AB=-0.07916845793, AC=-0.05852545788, AD=-0.039154551, AE=-0.0783490669, AF=-0.07464359914, AG=-0.07102842997, AH=-0.1042415346, AI=-0.1804656111, AJ=-0.09317884623, AK=-0.1030331297, AL=-0.08109867265, AM=-0.1632266063, AN=-0.137322375, AO=-0.1176132623, AP=-0.1792624334, AQ=-0.1078339656, AR=-0.08448198298, AS=-0.05271578772, AT=-0.05195147218
[38] E="Adjustment for funging" | F="%" | G="input"
    H:AT  =LeverageFunging!H96   <- as written in H38  fmt 0%
        values: H=-, I=-0.09428813187, J=-0.08858988449, K=-0.09365763561, L=-0.08771364624, M=-0.09089868535, N=-0.0932271777, O=-0.09619848225, P=-0.09711952572, Q=-0.09625811697, R=-0.03702881072, S=-0.07294472986, T=-0.03454643894, U=-0.04376114015, V=-0.06063546121, W=-0.06619312744, X=-0.08100153179, Y=-0.01981892456, Z=-0.05236756649, AA=0.0290811684, AB=-0.02891416596, AC=-0.0008847077767, AD=0.02225743733, AE=-0.02059936621, AF=0.002077348037, AG=-0.08070122472, AH=-0.05094550322, AI=-0.05476891978, AJ=0.00485089919, AK=-0.07016584729, AL=-0.08437056021, AM=-0.06294409973, AN=-0.05767541562, AO=-0.002988281881, AP=-0.04562022247, AQ=-0.0547881284, AR=-0.02922968571, AS=-0.08548671979, AT=-0.08235221314
[40] C="Final cost-effectiveness estimate"
[41] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AT  =I21/I29*(1+$H35)*(1+$H36)*(1+SUM(I37:I38))   <- as written in I41  fmt #,##0.0
        values: I=22.84069637, J=11.3466175, K=20.72350597, L=10.27405629, M=14.12772103, N=19.07404439, O=34.10761469, P=45.35421795, Q=35.21032538, R=2.105768107, S=4.884027219, T=1.964434995, U=2.242222661, V=3.224340229, W=3.792211195, X=6.359185993, Y=1.713517286, Z=2.652853779, AA=1.187734647, AB=1.891501626, AC=1.430621582, AD=1.212240642, AE=1.710766883, AF=1.369678613, AG=6.626278622, AH=2.596252342, AI=2.548921543, AJ=1.310785535, AK=4.17784626, AL=8.049410915, AM=3.148132152, AN=2.867276186, AO=1.366553566, AP=2.148795994, AQ=2.792120581, AR=1.887943811, AS=8.951685244, AT=7.395039127
[42] E="Final cost per life saved" | F="$" | G="calc" | H="-"
    I:AT  =I19*('Main CEA'!I48/SUM('Main CEA'!I48,'Main CEA'!I61,'Main CEA'!I74,'Main CEA'!I87))/(1+'Main CEA'!I254)   <- as written in I42  fmt "$"#,##0
        values: I=2313.645822, J=4859.672228, K=2591.373646, L=5456.456243, M=3897.910141, N=2774.189239, O=1514.136925, P=1143.749645, Q=1491.719248, R=41598.91396, S=12850.56087, T=43734.6537, U=35012.33326, V=20717.62121, W=16714.68876, X=8613.153696, Y=59956.39436, Z=27560.51369, AA=367554.1272, AB=51363.2114, AC=105586.2065, AD=237555.4328, AE=64406.59435, AF=114658.8628, AG=8927.379515, AH=28004.16, AI=25646.1556, AJ=129048.9299, AK=14873.13985, AL=6863.078972, AM=19663.28307, AN=23258.30796, AO=97527.73754, AP=34567.88568, AQ=24999.67321, AR=50677.91707, AS=6403.779176, AT=7635.373553
[44] A="25th percentile values (from sensitivity analysis)"
[46] C="Under-five mortality benefits"
[47] E="Cost per child reached" | F="$" | G="input" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!F27   <- as written in I47  (pattern 1 of 10 in this row)  fmt "$"#,##0.00
        values: I=14.57007199, AS=14.57007199
    J,AT  ='Sensitivity analysis'!I27   <- as written in J47  (pattern 2 of 10 in this row)  fmt "$"#,##0.00
        values: J=14.57007199, AT=14.57007199
    K,AL  ='Sensitivity analysis'!L27   <- as written in K47  (pattern 3 of 10 in this row)  fmt "$"#,##0.00
        values: K=14.57007199, AL=14.57007199
    L,AG  ='Sensitivity analysis'!O27   <- as written in L47  (pattern 4 of 10 in this row)  fmt "$"#,##0.00
        values: L=14.57007199, AG=14.57007199
    M  ='Sensitivity analysis'!R27   <- as written in M47  (pattern 5 of 10 in this row)  fmt "$"#,##0.00
        values: M=14.57007199
    N  ='Sensitivity analysis'!U27   <- as written in N47  (pattern 6 of 10 in this row)  fmt "$"#,##0.00
        values: N=14.57007199
    O  ='Sensitivity analysis'!X27   <- as written in O47  (pattern 7 of 10 in this row)  fmt "$"#,##0.00
        values: O=14.57007199
    P  ='Sensitivity analysis'!AA27   <- as written in P47  (pattern 8 of 10 in this row)  fmt "$"#,##0.00
        values: P=14.57007199
    Q  ='Sensitivity analysis'!AD27   <- as written in Q47  (pattern 9 of 10 in this row)  fmt "$"#,##0.00
        values: Q=14.57007199
    S  ='Sensitivity analysis'!AG27   <- as written in S47  (pattern 10 of 10 in this row)  fmt "$"#,##0.00
        values: S=14.57007199
[48] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!F28   <- as written in I48  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.6858348194, AS=0.8105166306
    J,AT  ='Sensitivity analysis'!I28   <- as written in J48  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.7864051977, AT=0.8734481107
    K,AL  ='Sensitivity analysis'!L28   <- as written in K48  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.7660787195, AL=0.7721686007
    L,AG  ='Sensitivity analysis'!O28   <- as written in L48  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.7497143615, AG=0.8093287351
    M  ='Sensitivity analysis'!R28   <- as written in M48  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.747940796
    N  ='Sensitivity analysis'!U28   <- as written in N48  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.6787846207
    O  ='Sensitivity analysis'!X28   <- as written in O48  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.4796692611
    P  ='Sensitivity analysis'!AA28   <- as written in P48  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.3931114663
    Q  ='Sensitivity analysis'!AD28   <- as written in Q48  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.6257499366
    S  ='Sensitivity analysis'!AG28   <- as written in S48  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.9014331842
[49] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!F29   <- as written in I49  (pattern 1 of 10 in this row)  fmt 0.00%
        values: I=0.03687906346, AS=0.02729633264
    J,AT  ='Sensitivity analysis'!I29   <- as written in J49  (pattern 2 of 10 in this row)  fmt 0.00%
        values: J=0.02753433292, AT=0.02399605465
    K,AL  ='Sensitivity analysis'!L29   <- as written in K49  (pattern 3 of 10 in this row)  fmt 0.00%
        values: K=0.04142546569, AL=0.01642392918
    L,AG  ='Sensitivity analysis'!O29   <- as written in L49  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.01883979713, AG=0.01883979713
    M  ='Sensitivity analysis'!R29   <- as written in M49  (pattern 5 of 10 in this row)  fmt 0.00%
        values: M=0.02653267767
    N  ='Sensitivity analysis'!U29   <- as written in N49  (pattern 6 of 10 in this row)  fmt 0.00%
        values: N=0.02839850325
    O  ='Sensitivity analysis'!X29   <- as written in O49  (pattern 7 of 10 in this row)  fmt 0.00%
        values: O=0.0328827497
    P  ='Sensitivity analysis'!AA29   <- as written in P49  (pattern 8 of 10 in this row)  fmt 0.00%
        values: P=0.0409397009
    Q  ='Sensitivity analysis'!AD29   <- as written in Q49  (pattern 9 of 10 in this row)  fmt 0.00%
        values: Q=0.04963365825
    S  ='Sensitivity analysis'!AG29   <- as written in S49  (pattern 10 of 10 in this row)  fmt 0.00%
        values: S=0.02572179515
[50] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!F30   <- as written in I50  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.3708783142, AS=0.3634014516
    J,AT  ='Sensitivity analysis'!I30   <- as written in J50  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.3682510959, AT=0.390843289
    K,AL  ='Sensitivity analysis'!L30   <- as written in K50  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.388362814, AL=0.3691015365
    L,AG  ='Sensitivity analysis'!O30   <- as written in L50  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.3757537025, AG=0.3757537025
    M  ='Sensitivity analysis'!R30   <- as written in M50  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.3657933132
    N  ='Sensitivity analysis'!U30   <- as written in N50  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.3809074277
    O  ='Sensitivity analysis'!X30   <- as written in O50  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.3841741948
    P  ='Sensitivity analysis'!AA30   <- as written in P50  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.3738818145
    Q  ='Sensitivity analysis'!AD30   <- as written in Q50  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.3820925798
    S  ='Sensitivity analysis'!AG30   <- as written in S50  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.3654564055
[51] R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!F31   <- as written in I51  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AT  ='Sensitivity analysis'!I31   <- as written in J51  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=, AT=
    K,AL  ='Sensitivity analysis'!L31   <- as written in K51  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=
    M  ='Sensitivity analysis'!R31   <- as written in M51  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!U31   <- as written in N51  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!X31   <- as written in O51  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AA31   <- as written in P51  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AD31   <- as written in Q51  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AG31   <- as written in S51  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: S=
    AG  ='Sensitivity analysis'!AJ31   <- as written in AG51  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=
    L  EMPTY (no value, no formula)
[52] C="Adjustments for other benefits" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!F32   <- as written in I52  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AT  ='Sensitivity analysis'!I32   <- as written in J52  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=, AT=
    K,AL  ='Sensitivity analysis'!L32   <- as written in K52  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=
    M  ='Sensitivity analysis'!R32   <- as written in M52  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!U32   <- as written in N52  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!X32   <- as written in O52  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AA32   <- as written in P52  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AD32   <- as written in Q52  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AG32   <- as written in S52  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: S=
    AG  ='Sensitivity analysis'!AJ32   <- as written in AG52  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=
    L  EMPTY (no value, no formula)
[53] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!F33   <- as written in I53  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.06485892163, AS=0.05920677784
    J,AT  ='Sensitivity analysis'!I33   <- as written in J53  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.06061014266, AT=0.08229034056
    K,AL  ='Sensitivity analysis'!L33   <- as written in K53  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.05969820153, AL=0.08600077862
    L,AG  ='Sensitivity analysis'!O33   <- as written in L53  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.06001669017, AG=0.06001669017
    M  ='Sensitivity analysis'!R33   <- as written in M53  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.05781334352
    N  ='Sensitivity analysis'!U33   <- as written in N53  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.07203758102
    O  ='Sensitivity analysis'!X33   <- as written in O53  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.07059372983
    P  ='Sensitivity analysis'!AA33   <- as written in P53  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.07079494656
    Q  ='Sensitivity analysis'!AD33   <- as written in Q53  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.05969331989
    S  ='Sensitivity analysis'!AG33   <- as written in S53  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.05745780089
[54] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!F34   <- as written in I54  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.05581124106, AS=0.05626868285
    J,AT  ='Sensitivity analysis'!I34   <- as written in J54  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.05624072791, AT=0.05415564205
    K,AL  ='Sensitivity analysis'!L34   <- as written in K54  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.05626674255, AL=0.05366012306
    L,AG  ='Sensitivity analysis'!O34   <- as written in L54  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.05632623814, AG=0.05632623814
    M  ='Sensitivity analysis'!R34   <- as written in M54  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.05675586843
    N  ='Sensitivity analysis'!U34   <- as written in N54  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.05516569562
    O  ='Sensitivity analysis'!X34   <- as written in O54  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.05529368008
    P  ='Sensitivity analysis'!AA34   <- as written in P54  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.05534807575
    Q  ='Sensitivity analysis'!AD34   <- as written in Q54  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.05641180735
    S  ='Sensitivity analysis'!AG34   <- as written in S54  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.05637457333
[55] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!F35   <- as written in I55  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.02031415666, AS=0.05506341835
    J,AT  ='Sensitivity analysis'!I35   <- as written in J55  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.04229411219, AT=0.06858706311
    K,AL  ='Sensitivity analysis'!L35   <- as written in K55  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.02265812011, AL=0.05980464123
    L,AG  ='Sensitivity analysis'!O35   <- as written in L55  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.0458398557, AG=0.07597855825
    M  ='Sensitivity analysis'!R35   <- as written in M55  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.03316831783
    N  ='Sensitivity analysis'!U35   <- as written in N55  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.0242705798
    O  ='Sensitivity analysis'!X35   <- as written in O55  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.01333877903
    P  ='Sensitivity analysis'!AA35   <- as written in P55  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.01004211105
    Q  ='Sensitivity analysis'!AD35   <- as written in Q55  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.01312404023
    S  ='Sensitivity analysis'!AG35   <- as written in S55  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.1134440799
[56] R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!F36   <- as written in I56  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AT  ='Sensitivity analysis'!I36   <- as written in J56  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=, AT=
    K,AL  ='Sensitivity analysis'!L36   <- as written in K56  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=
    M  ='Sensitivity analysis'!R36   <- as written in M56  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!U36   <- as written in N56  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!X36   <- as written in O56  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AA36   <- as written in P56  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AD36   <- as written in Q56  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AG36   <- as written in S56  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: S=
    AG  ='Sensitivity analysis'!AJ36   <- as written in AG56  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=
    L  EMPTY (no value, no formula)
[57] C="Additional adjustments" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!F37   <- as written in I57  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AT  ='Sensitivity analysis'!I37   <- as written in J57  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=, AT=
    K,AL  ='Sensitivity analysis'!L37   <- as written in K57  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=
    M  ='Sensitivity analysis'!R37   <- as written in M57  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!U37   <- as written in N57  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!X37   <- as written in O57  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AA37   <- as written in P57  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AD37   <- as written in Q57  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AG37   <- as written in S57  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: S=
    AG  ='Sensitivity analysis'!AJ37   <- as written in AG57  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=
    L  EMPTY (no value, no formula)
[58] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!F38   <- as written in I58  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.22635, AS=0.22635
    J,AT  ='Sensitivity analysis'!I38   <- as written in J58  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.22635, AT=0.22635
    K,AL  ='Sensitivity analysis'!L38   <- as written in K58  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.22635, AL=0.22635
    L,AG  ='Sensitivity analysis'!O38   <- as written in L58  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.22635, AG=0.22635
    M  ='Sensitivity analysis'!R38   <- as written in M58  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.22635
    N  ='Sensitivity analysis'!U38   <- as written in N58  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.22635
    O  ='Sensitivity analysis'!X38   <- as written in O58  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.22635
    P  ='Sensitivity analysis'!AA38   <- as written in P58  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.22635
    Q  ='Sensitivity analysis'!AD38   <- as written in Q58  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.22635
    S  ='Sensitivity analysis'!AG38   <- as written in S58  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.22635
[59] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!F39   <- as written in I59  (pattern 1 of 10 in this row)  fmt 0%
        values: I=-0.1295, AS=-0.1295
    J,AT  ='Sensitivity analysis'!I39   <- as written in J59  (pattern 2 of 10 in this row)  fmt 0%
        values: J=-0.1295, AT=-0.1295
    K,AL  ='Sensitivity analysis'!L39   <- as written in K59  (pattern 3 of 10 in this row)  fmt 0%
        values: K=-0.1295, AL=-0.1295
    L,AG  ='Sensitivity analysis'!O39   <- as written in L59  (pattern 4 of 10 in this row)  fmt 0%
        values: L=-0.1295, AG=-0.1295
    M  ='Sensitivity analysis'!R39   <- as written in M59  (pattern 5 of 10 in this row)  fmt 0%
        values: M=-0.1295
    N  ='Sensitivity analysis'!U39   <- as written in N59  (pattern 6 of 10 in this row)  fmt 0%
        values: N=-0.1295
    O  ='Sensitivity analysis'!X39   <- as written in O59  (pattern 7 of 10 in this row)  fmt 0%
        values: O=-0.1295
    P  ='Sensitivity analysis'!AA39   <- as written in P59  (pattern 8 of 10 in this row)  fmt 0%
        values: P=-0.1295
    Q  ='Sensitivity analysis'!AD39   <- as written in Q59  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=-0.1295
    S  ='Sensitivity analysis'!AG39   <- as written in S59  (pattern 10 of 10 in this row)  fmt 0%
        values: S=-0.1295
[60] E="Adjustment for funging" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!F40   <- as written in I60  (pattern 1 of 10 in this row)  fmt 0%
        values: I=-0.1697186374, AS=-0.1538760956
    J,AT  ='Sensitivity analysis'!I40   <- as written in J60  (pattern 2 of 10 in this row)  fmt 0%
        values: J=-0.1727502748, AT=-0.1523515943
    K,AL  ='Sensitivity analysis'!L40   <- as written in K60  (pattern 3 of 10 in this row)  fmt 0%
        values: K=-0.1685837441, AL=-0.1476484804
    L,AG  ='Sensitivity analysis'!O40   <- as written in L60  (pattern 4 of 10 in this row)  fmt 0%
        values: L=-0.1666559279, AG=-0.1573673882
    M  ='Sensitivity analysis'!R40   <- as written in M60  (pattern 5 of 10 in this row)  fmt 0%
        values: M=-0.1727075022
    N  ='Sensitivity analysis'!U40   <- as written in N60  (pattern 6 of 10 in this row)  fmt 0%
        values: N=-0.1678089199
    O  ='Sensitivity analysis'!X40   <- as written in O60  (pattern 7 of 10 in this row)  fmt 0%
        values: O=-0.1683473439
    P  ='Sensitivity analysis'!AA40   <- as written in P60  (pattern 8 of 10 in this row)  fmt 0%
        values: P=-0.1796711226
    Q  ='Sensitivity analysis'!AD40   <- as written in Q60  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=-0.1684517047
    S  ='Sensitivity analysis'!AG40   <- as written in S60  (pattern 10 of 10 in this row)  fmt 0%
        values: S=-0.1604784057
[62] A="75th percentile values (from sensitivity analysis)"
[64] C="Under-five mortality benefits"
[65] E="Cost per child reached" | F="$" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!H27   <- as written in I65  (pattern 1 of 10 in this row)  fmt "$"#,##0.00
        values: I=21.85510798, AS=21.85510798
    J,AT  ='Sensitivity analysis'!K27   <- as written in J65  (pattern 2 of 10 in this row)  fmt "$"#,##0.00
        values: J=21.85510798, AT=21.85510798
    K,AL  ='Sensitivity analysis'!N27   <- as written in K65  (pattern 3 of 10 in this row)  fmt "$"#,##0.00
        values: K=21.85510798, AL=21.85510798
    L,AG  ='Sensitivity analysis'!Q27   <- as written in L65  (pattern 4 of 10 in this row)  fmt "$"#,##0.00
        values: L=21.85510798, AG=21.85510798
    M  ='Sensitivity analysis'!T27   <- as written in M65  (pattern 5 of 10 in this row)  fmt "$"#,##0.00
        values: M=21.85510798
    N  ='Sensitivity analysis'!W27   <- as written in N65  (pattern 6 of 10 in this row)  fmt "$"#,##0.00
        values: N=21.85510798
    O  ='Sensitivity analysis'!Z27   <- as written in O65  (pattern 7 of 10 in this row)  fmt "$"#,##0.00
        values: O=21.85510798
    P  ='Sensitivity analysis'!AC27   <- as written in P65  (pattern 8 of 10 in this row)  fmt "$"#,##0.00
        values: P=21.85510798
    Q  ='Sensitivity analysis'!AF27   <- as written in Q65  (pattern 9 of 10 in this row)  fmt "$"#,##0.00
        values: Q=21.85510798
    S  ='Sensitivity analysis'!AI27   <- as written in S65  (pattern 10 of 10 in this row)  fmt "$"#,##0.00
        values: S=21.85510798
[66] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!H28   <- as written in I66  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.9278941674, AS=0.9906314374
    J,AT  ='Sensitivity analysis'!K28   <- as written in J66  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.9611619083, AT=0.9653900171
    K,AL  ='Sensitivity analysis'!N28   <- as written in K66  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.9788783638, AL=0.9437616231
    L,AG  ='Sensitivity analysis'!Q28   <- as written in L66  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.9579683508, AG=0.9891795651
    M  ='Sensitivity analysis'!T28   <- as written in M66  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.9557021282
    N  ='Sensitivity analysis'!W28   <- as written in N66  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.9582841704
    O  ='Sensitivity analysis'!Z28   <- as written in O66  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.9250764322
    P  ='Sensitivity analysis'!AC28   <- as written in P66  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.950019377
    Q  ='Sensitivity analysis'!AF28   <- as written in Q66  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.9386249049
    S  ='Sensitivity analysis'!AI28   <- as written in S66  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.9963208878
[67] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!H29   <- as written in I67  (pattern 1 of 10 in this row)  fmt 0.00%
        values: I=0.0799046375, AS=0.05914205404
    J,AT  ='Sensitivity analysis'!K29   <- as written in J67  (pattern 2 of 10 in this row)  fmt 0.00%
        values: J=0.05965772132, AT=0.05199145175
    K,AL  ='Sensitivity analysis'!N29   <- as written in K67  (pattern 3 of 10 in this row)  fmt 0.00%
        values: K=0.08975517566, AL=0.03558517989
    L,AG  ='Sensitivity analysis'!Q29   <- as written in L67  (pattern 4 of 10 in this row)  fmt 0.00%
        values: L=0.04081956045, AG=0.04081956045
    M  ='Sensitivity analysis'!T29   <- as written in M67  (pattern 5 of 10 in this row)  fmt 0.00%
        values: M=0.05748746828
    N  ='Sensitivity analysis'!W29   <- as written in N67  (pattern 6 of 10 in this row)  fmt 0.00%
        values: N=0.06153009037
    O  ='Sensitivity analysis'!Z29   <- as written in O67  (pattern 7 of 10 in this row)  fmt 0.00%
        values: O=0.07124595768
    P  ='Sensitivity analysis'!AC29   <- as written in P67  (pattern 8 of 10 in this row)  fmt 0.00%
        values: P=0.08870268527
    Q  ='Sensitivity analysis'!AF29   <- as written in Q67  (pattern 9 of 10 in this row)  fmt 0.00%
        values: Q=0.1075395929
    S  ='Sensitivity analysis'!AI29   <- as written in S67  (pattern 10 of 10 in this row)  fmt 0.00%
        values: S=0.05573055617
[68] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!H30   <- as written in I68  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.688774012, AS=0.6748884102
    J,AT  ='Sensitivity analysis'!K30   <- as written in J68  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.6838948924, AT=0.7258518225
    K,AL  ='Sensitivity analysis'!N30   <- as written in K68  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.7212452261, AL=0.6854742821
    L,AG  ='Sensitivity analysis'!Q30   <- as written in L68  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.6978283047, AG=0.6978283047
    M  ='Sensitivity analysis'!T30   <- as written in M68  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.6793304388
    N  ='Sensitivity analysis'!W30   <- as written in N68  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.7073995085
    O  ='Sensitivity analysis'!Z30   <- as written in O68  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.7134663618
    P  ='Sensitivity analysis'!AC30   <- as written in P68  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.6943519412
    Q  ='Sensitivity analysis'!AF30   <- as written in Q68  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.7096005053
    S  ='Sensitivity analysis'!AI30   <- as written in S68  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.6787047532
[69] R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!H31   <- as written in I69  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AT  ='Sensitivity analysis'!K31   <- as written in J69  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=, AT=
    K,AL  ='Sensitivity analysis'!N31   <- as written in K69  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=
    M  ='Sensitivity analysis'!T31   <- as written in M69  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!W31   <- as written in N69  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!Z31   <- as written in O69  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AC31   <- as written in P69  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AF31   <- as written in Q69  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AI31   <- as written in S69  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: S=
    AG  ='Sensitivity analysis'!AL31   <- as written in AG69  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=
    L  EMPTY (no value, no formula)
[70] C="Adjustments for other benefits" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!H32   <- as written in I70  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AT  ='Sensitivity analysis'!K32   <- as written in J70  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=, AT=
    K,AL  ='Sensitivity analysis'!N32   <- as written in K70  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=
    M  ='Sensitivity analysis'!T32   <- as written in M70  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!W32   <- as written in N70  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!Z32   <- as written in O70  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AC32   <- as written in P70  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AF32   <- as written in Q70  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AI32   <- as written in S70  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: S=
    AG  ='Sensitivity analysis'!AL32   <- as written in AG70  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=
    L  EMPTY (no value, no formula)
[71] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!H33   <- as written in I71  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.277966807, AS=0.2537433336
    J,AT  ='Sensitivity analysis'!K33   <- as written in J71  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.2597577542, AT=0.3526728881
    K,AL  ='Sensitivity analysis'!N33   <- as written in K71  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.2558494351, AL=0.3685747655
    L,AG  ='Sensitivity analysis'!Q33   <- as written in L71  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.2572143864, AG=0.2572143864
    M  ='Sensitivity analysis'!T33   <- as written in M71  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.2477714722
    N  ='Sensitivity analysis'!W33   <- as written in N71  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.3087324901
    O  ='Sensitivity analysis'!Z33   <- as written in O71  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.3025445564
    P  ='Sensitivity analysis'!AC33   <- as written in P71  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.3034069138
    Q  ='Sensitivity analysis'!AF33   <- as written in Q71  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.2558285138
    S  ='Sensitivity analysis'!AI33   <- as written in S71  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.2462477181
[72] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!H34   <- as written in I72  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.6418292721, AS=0.6470898527
    J,AT  ='Sensitivity analysis'!K34   <- as written in J72  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.646768371, AT=0.6227898835
    K,AL  ='Sensitivity analysis'!N34   <- as written in K72  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.6470675393, AL=0.6170914152
    L,AG  ='Sensitivity analysis'!Q34   <- as written in L72  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.6477517386, AG=0.6477517386
    M  ='Sensitivity analysis'!T34   <- as written in M72  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.6526924869
    N  ='Sensitivity analysis'!W34   <- as written in N72  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.6344054996
    O  ='Sensitivity analysis'!Z34   <- as written in O72  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.6358773209
    P  ='Sensitivity analysis'!AC34   <- as written in P72  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.6365028711
    Q  ='Sensitivity analysis'!AF34   <- as written in Q72  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.6487357845
    S  ='Sensitivity analysis'!AI34   <- as written in S72  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.6483075933
[73] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!H35   <- as written in I73  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.06094246998, AS=0.165190255
    J,AT  ='Sensitivity analysis'!K35   <- as written in J73  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.1268823366, AT=0.2057611893
    K,AL  ='Sensitivity analysis'!N35   <- as written in K73  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.06797436033, AL=0.1794139237
    L,AG  ='Sensitivity analysis'!Q35   <- as written in L73  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.1375195671, AG=0.2279356747
    M  ='Sensitivity analysis'!T35   <- as written in M73  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.0995049535
    N  ='Sensitivity analysis'!W35   <- as written in N73  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.07281173941
    O  ='Sensitivity analysis'!Z35   <- as written in O73  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.0400163371
    P  ='Sensitivity analysis'!AC35   <- as written in P73  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.03012633316
    Q  ='Sensitivity analysis'!AF35   <- as written in Q73  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.03937212068
    S  ='Sensitivity analysis'!AI35   <- as written in S73  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.3403322396
[74] R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!H36   <- as written in I74  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AT  ='Sensitivity analysis'!K36   <- as written in J74  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=, AT=
    K,AL  ='Sensitivity analysis'!N36   <- as written in K74  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=
    M  ='Sensitivity analysis'!T36   <- as written in M74  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!W36   <- as written in N74  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!Z36   <- as written in O74  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AC36   <- as written in P74  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AF36   <- as written in Q74  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AI36   <- as written in S74  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: S=
    AG  ='Sensitivity analysis'!AL36   <- as written in AG74  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=
    L  EMPTY (no value, no formula)
[75] C="Additional adjustments" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!H37   <- as written in I75  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AT  ='Sensitivity analysis'!K37   <- as written in J75  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=, AT=
    K,AL  ='Sensitivity analysis'!N37   <- as written in K75  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=
    M  ='Sensitivity analysis'!T37   <- as written in M75  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!W37   <- as written in N75  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!Z37   <- as written in O75  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AC37   <- as written in P75  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AF37   <- as written in Q75  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AI37   <- as written in S75  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: S=
    AG  ='Sensitivity analysis'!AL37   <- as written in AG75  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=
    L  EMPTY (no value, no formula)
[76] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!H38   <- as written in I76  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.7545, AS=0.7545
    J,AT  ='Sensitivity analysis'!K38   <- as written in J76  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.7545, AT=0.7545
    K,AL  ='Sensitivity analysis'!N38   <- as written in K76  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.7545, AL=0.7545
    L,AG  ='Sensitivity analysis'!Q38   <- as written in L76  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.7545, AG=0.7545
    M  ='Sensitivity analysis'!T38   <- as written in M76  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.7545
    N  ='Sensitivity analysis'!W38   <- as written in N76  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.7545
    O  ='Sensitivity analysis'!Z38   <- as written in O76  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.7545
    P  ='Sensitivity analysis'!AC38   <- as written in P76  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.7545
    Q  ='Sensitivity analysis'!AF38   <- as written in Q76  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.7545
    S  ='Sensitivity analysis'!AI38   <- as written in S76  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.7545
[77] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!H39   <- as written in I77  (pattern 1 of 10 in this row)  fmt 0%
        values: I=-0.0315, AS=-0.0315
    J,AT  ='Sensitivity analysis'!K39   <- as written in J77  (pattern 2 of 10 in this row)  fmt 0%
        values: J=-0.0315, AT=-0.0315
    K,AL  ='Sensitivity analysis'!N39   <- as written in K77  (pattern 3 of 10 in this row)  fmt 0%
        values: K=-0.0315, AL=-0.0315
    L,AG  ='Sensitivity analysis'!Q39   <- as written in L77  (pattern 4 of 10 in this row)  fmt 0%
        values: L=-0.0315, AG=-0.0315
    M  ='Sensitivity analysis'!T39   <- as written in M77  (pattern 5 of 10 in this row)  fmt 0%
        values: M=-0.0315
    N  ='Sensitivity analysis'!W39   <- as written in N77  (pattern 6 of 10 in this row)  fmt 0%
        values: N=-0.0315
    O  ='Sensitivity analysis'!Z39   <- as written in O77  (pattern 7 of 10 in this row)  fmt 0%
        values: O=-0.0315
    P  ='Sensitivity analysis'!AC39   <- as written in P77  (pattern 8 of 10 in this row)  fmt 0%
        values: P=-0.0315
    Q  ='Sensitivity analysis'!AF39   <- as written in Q77  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=-0.0315
    S  ='Sensitivity analysis'!AI39   <- as written in S77  (pattern 10 of 10 in this row)  fmt 0%
        values: S=-0.0315
[78] E="Adjustment for funging" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AM:AR="-"
    I,AS  ='Sensitivity analysis'!H40   <- as written in I78  (pattern 1 of 10 in this row)  fmt 0%
        values: I=-0.03771525275, AS=-0.02992035193
    J,AT  ='Sensitivity analysis'!K40   <- as written in J78  (pattern 2 of 10 in this row)  fmt 0%
        values: J=-0.03986544802, AT=-0.0288232746
    K,AL  ='Sensitivity analysis'!N40   <- as written in K78  (pattern 3 of 10 in this row)  fmt 0%
        values: K=-0.04214593603, AL=-0.02952969607
    L,AG  ='Sensitivity analysis'!Q40   <- as written in L78  (pattern 4 of 10 in this row)  fmt 0%
        values: L=-0.03947114081, AG=-0.03228048989
    M  ='Sensitivity analysis'!T40   <- as written in M78  (pattern 5 of 10 in this row)  fmt 0%
        values: M=-0.04090440841
    N  ='Sensitivity analysis'!W40   <- as written in N78  (pattern 6 of 10 in this row)  fmt 0%
        values: N=-0.04195222996
    O  ='Sensitivity analysis'!Z40   <- as written in O78  (pattern 7 of 10 in this row)  fmt 0%
        values: O=-0.0384793929
    P  ='Sensitivity analysis'!AC40   <- as written in P78  (pattern 8 of 10 in this row)  fmt 0%
        values: P=-0.04855976286
    Q  ='Sensitivity analysis'!AF40   <- as written in Q78  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=-0.03850324679
    S  ='Sensitivity analysis'!AI40   <- as written in S78  (pattern 10 of 10 in this row)  fmt 0%
        values: S=-0.03282512844
[80] A="Copy of simple CEA (for sensitivity analysis)"
[82] C="Grant"
[83] E="Grant size" | F="$" | G="input" | I:AT="-"
    H  entered values: H=1000000  fmt "$"#,##0
[85] C="Under-five mortality benefits"
[86] E="Cost per child reached" | F="$" | G="input" | I:AT="-"
    H  entered values: H=18.21258998  fmt "$"#,##0.00
[87] E="Number of children reached" | F="#" | G="calc" | H="-"
    I:AT  =IFERROR(IFERROR(IFERROR($H83/$H86,I83/$H86),$H83/I86),I83/I86)   <- as written in I87  fmt #,##0
        values: I=54907.07257, J=54907.07257, K=54907.07257, L=54907.07257, M=54907.07257, N=54907.07257, O=54907.07257, P=54907.07257, Q=54907.07257, R=54907.07257, S=54907.07257, T=54907.07257, U=54907.07257, V=54907.07257, W=54907.07257, X=54907.07257, Y=54907.07257, Z=54907.07257, AA=54907.07257, AB=54907.07257, AC=54907.07257, AD=54907.07257, AE=54907.07257, AF=54907.07257, AG=54907.07257, AH=54907.07257, AI=54907.07257, AJ=54907.07257, AK=54907.07257, AL=54907.07257, AM=54907.07257, AN=54907.07257, AO=54907.07257, AP=54907.07257, AQ=54907.07257, AR=54907.07257, AS=54907.07257, AT=54907.07257
[88] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-"
    I:AT  entered values: I=0.8068644934, J=0.873783553, K=0.8511985772, L=0.8330159572, M=0.8310453289, N=0.798570142, O=0.6852418016, P=0.6551857772, Q=0.7821874207, R=0.9637609292, S=0.948877036, T=0.9529355992, U=0.9417046281, V=0.9322529742, W=0.9324805787, X=0.8305781235, Y=0.9765088219, Z=0.9371155965, AA=0.9974361637, AB=0.969514465, AC=0.9838367439, AD=0.9912333906, AE=0.9729893797, AF=0.9799835115, AG=0.8992541501, AH=0.94183166, AI=0.8907850237, AJ=0.9756740467, AK=0.905466033, AL=0.8579651119, AM=0.8794247194, AN=0.9111876621, AO=0.9668138555, AP=0.9097646806, AQ=0.934712838, AR=0.9673233389, AS=0.900574034, AT=0.9194190639  fmt 0%
[89] E="Number of additional children vaccinated as a result of the program" | F="%" | G="calc" | H="-"
    I:AT  =I87*(1-I88)   <- as written in I89  fmt #,##0
        values: I=10604.50528, J=6930.175618, K=8170.250521, L=9168.604955, M=9276.806388, N=11059.92383, O=17282.45124, P=18932.73955, Q=11959.4511, R=1989.781289, S=2807.012293, T=2584.168472, U=3200.828214, V=3719.790861, W=3707.293766, X=9302.459267, Y=1289.83182, Z=3452.798506, AA=140.7727459, AB=1673.871484, AC=887.4770741, AD=481.3488609, AE=1483.074091, AF=1099.046789, AG=5531.659693, AH=3193.853268, AI=5996.674629, AJ=1335.666882, AK=5190.583386, AL=7798.719907, AM=6620.435684, AN=4876.425485, AO=1822.154042, AP=4954.557231, AQ=3584.72694, AR=1794.179802, AS=5459.188732, AT=4424.463305
[90] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-"
    I:AT  entered values: I=0.06146510577, J=0.04589055486, K=0.06904244281, L=0.03139966188, M=0.04422112944, N=0.04733083875, O=0.05480458283, P=0.06823283483, Q=0.08272276375, R=0.01857007201, S=0.04286965859, T=0.01171102665, U=0.01222411878, V=0.01876948418, W=0.0230819636, X=0.01768310629, Y=0.0150351888, Z=0.01512007414, AA=0.02439124872, AB=0.01646385081, AC=0.01358171057, AD=0.009445670689, AE=0.01454569096, AF=0.009549672788, AG=0.03139966188, AH=0.01442692145, AI=0.008135080179, AJ=0.007025492284, AK=0.01855331519, AL=0.0273732153, AM=0.01039778318, AN=0.01233637974, AO=0.006346537601, AP=0.007946514214, AQ=0.01493239516, AR=0.01527572341, AS=0.04549388773, AT=0.03999342442  fmt 0.00%
[91] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-"
    I:AT  entered values: I=0.5298261631, J=0.5260729942, K=0.5548040201, L=0.5367910036, M=0.522561876, N=0.5441534681, O=0.5488202783, P=0.5341168779, Q=0.5458465425, R=0.4991270607, S=0.5220805793, T=0.5337475454, U=0.5402839821, V=0.5270285104, W=0.5151660839, X=0.5251906492, Y=0.5405412767, Z=0.5323685686, AA=0.5347072578, AB=0.5337336877, AC=0.5355186264, AD=0.5444103583, AE=0.5338486992, AF=0.5335167545, AG=0.5367910036, AH=0.5679387182, AI=0.5417425334, AJ=0.5306963048, AK=0.5366629897, AL=0.5272879093, AM=0.5307805714, AN=0.526429591, AO=0.5394384761, AP=0.5432356751, AQ=0.529603696, AR=0.5328579666, AS=0.5191449309, AT=0.5583475557  fmt 0%
[92] E="Number of deaths averted before age five" | F="#" | G="calc" | H="-"
    I:AT  =I89*I90*I91   <- as written in I92  fmt #,##0
        values: I=345.3444223, J=167.3067862, K=312.9616491, L=154.5373501, M=214.3710058, N=284.8509932, O=519.8192595, P=689.9906049, Q=540.0162724, R=18.44293547, S=62.82491038, T=16.15294387, U=21.13985577, V=36.79636941, W=44.08359625, X=86.3919585, Y=10.48264397, Z=27.79313664, AA=1.83598317, AB=14.70883066, AC=6.454850605, AD=2.475250338, AE=11.51636427, AF=5.599544952, AG=93.23643398, AH=26.16917938, AI=26.42805837, AJ=4.979904136, AK=51.68200344, AL=112.5633343, AM=36.53779591, AN=31.66865471, AO=6.238265667, AP=21.38798136, AQ=28.34892279, AR=14.60424845, AS=128.9346893, AT=98.79928663
[94] C="Initial cost-effectiveness estimate"
[95] E="Cost per under-five death averted (before adjusments)" | F="$" | G="calc" | H="-"
    I:AT  =IFERROR(I83/I92,$H83/I92)   <- as written in I95  fmt "$"#,##0
        values: I=2895.659913, J=5977.043864, K=3195.279687, L=6470.927574, M=4664.809947, N=3510.607384, O=1923.745574, P=1449.295096, Q=1851.79605, R=54221.3034, S=15917.25311, T=61908.21985, U=47304.01243, V=27176.59422, W=22684.17473, X=11575.15141, Y=95395.7802, Z=35980.10592, AA=544667.3021, AB=67986.36977, AC=154922.2532, AD=403999.5408, AE=86832.96021, AF=178585.9402, AG=10725.42093, AH=38212.89103, AI=37838.5724, AJ=200807.0783, AK=19349.09511, AL=8883.887511, AM=27368.91964, AN=31576.96495, AO=160300.964, AP=46755.23057, AQ=35274.70893, AR=68473.22568, AS=7755.864659, AT=10121.53057
[96] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input" | I:AT="-"
    H  entered values: H=116.25262  fmt 0
[97] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AT  =IFERROR(((I92*$H96)/I83)/'Main CEA'!$H$177,((I92*$H96)/$H83)/'Main CEA'!$H$177)   <- as written in I97  fmt #,##0.0
        values: I=11.96816035, J=5.7981375, K=10.84591196, L=5.355603469, M=7.429182016, N=9.871716879, O=18.01471183, P=23.9121227, Q=18.7146539, R=0.6391532477, S=2.177242639, T=0.5597919347, U=0.7326169681, V=1.275204755, W=1.527748864, X=2.993975711, Y=0.3632835969, Z=0.9631912213, AA=0.06362732265, AB=0.5097451486, AC=0.2236975092, AD=0.08578158801, AE=0.3991079203, AF=0.1940562741, AG=3.231175952, AH=0.9069118099, AI=0.9158834482, AJ=0.1725821742, AK=1.791077152, AL=3.90096364, AM=1.266243703, AN=1.097500099, AO=0.2161916018, AP=0.7412159397, AQ=0.9824523919, AR=0.5061207767, AS=4.468324769, AT=3.423960628
[99] C="Adjustments for other benefits"
[100] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-"
    I:AT  entered values: I=0.1853112047, J=0.1731718362, K=0.1705662901, L=0.1714762576, M=0.1651809815, N=0.2058216601, O=0.2016963709, P=0.2022712759, Q=0.1705523426, R=0.1979580032, S=0.1641651454, T=0.2929324044, U=0.2765002296, V=0.2397883526, W=0.2693276318, X=0.309171004, Y=0.3373561859, Z=0.2511561937, AA=0.2140768549, AB=0.2033579555, AC=0.2392019078, AD=0.3523267096, AE=0.222483212, AF=0.3100596216, AG=0.1714762576, AH=0.2746080489, AI=0.4534875804, AJ=0.3447268574, AK=0.2695717648, AL=0.2457165103, AM=0.375382186, AN=0.312523881, AO=0.3928188869, AP=0.3440801767, AQ=0.3357565086, AR=0.2245310854, AS=0.1691622224, AT=0.2351152587  fmt 0%
[101] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AT  entered values: I=0.2790562053, J=0.2812036396, K=0.2813337127, L=0.2816311907, M=0.2837793421, N=0.2758284781, O=0.2764684004, P=0.2767403788, Q=0.2820590367, R=0.2740489644, S=0.2818728666, T=0.2580694604, U=0.2623575929, V=0.2666839292, W=0.264953033, X=0.260228792, Y=0.2512404173, Z=0.2671465251, AA=0.2730194664, AB=0.2715932133, AC=0.266011749, AD=0.2497184378, AE=0.2730472012, AF=0.256253116, AG=0.2816311907, AH=0.2642362528, AI=0.2373949519, AJ=0.2557222509, AK=0.2655881868, AL=0.2683006153, AM=0.247897929, AN=0.2572028715, AO=0.2438450416, AP=0.2507860391, AQ=0.2559954561, AR=0.2694690662, AS=0.2813434142, AT=0.2707782102  fmt 0%
[102] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AT  entered values: I=0.04062831332, J=0.08458822438, K=0.04531624022, L=0.0916797114, M=0.06633663567, N=0.04854115961, O=0.02667755807, P=0.02008422211, Q=0.02624808045, R=0.7556931727, S=0.2268881597, T=0.8096011826, U=0.6244503942, V=0.368114119, W=0.3005232707, X=0.1492396297, Y=1.212675398, Z=0.4827556088, AA=7.496410105, AB=0.9451093834, AC=2.100570457, AD=5.084992612, AE=1.186862626, AF=2.308247157, AG=0.1519571165, AH=0.5044385367, AI=0.4475260657, AJ=2.529616041, AK=0.2561617312, AL=0.1196092825, AM=0.3392020383, AN=0.4070624711, AO=1.968241866, AP=0.5915960422, AQ=0.4472510095, AR=0.936983856, AS=0.1101268367, AT=0.1371741262  fmt 0%
[104] C="Percentage of program impact coming from different benefits"
[105] E="Mortalities averted before age five" | F="%" | G="input" | H="-"
    I:AT  =1-SUM(I106:I108)   <- as written in I105  fmt 0%
        values: I=0.6338439411, J=0.6134163153, K=0.6378139831, L=0.6101100818, M=0.62693411, N=0.6199249908, O=0.6349815598, P=0.6386441004, Q=0.6493050484, R=0.3731845601, S=0.5461796028, T=0.339732182, U=0.3820236523, V=0.4654380267, W=0.4788877606, X=0.5274042571, Y=0.2700812517, Z=0.425394683, AA=0.07615234979, AB=0.3359796213, AC=0.2055789227, AD=0.09724026678, AE=0.2938265848, AF=0.1836681447, AG=0.5781854103, AH=0.4124968667, AI=0.3841085214, AJ=0.1677818068, AK=0.495455637, AL=0.5653170525, AM=0.4350622879, AN=0.430699177, AO=0.1944642563, AP=0.3737308498, AQ=0.4118516133, AR=0.3321100836, AS=0.6012942948, AT=0.5602679555
[106] E="Mortalities averted after age five" | F="%" | G="input" | H="-"
    I:AT  =I100/((1+I100)*(1+I101)*(1+I102))   <- as written in I106  fmt 0%
        values: I=0.1174583843, J=0.1062264296, K=0.1087895649, L=0.1046193936, M=0.1035575916, N=0.1275939907, O=0.1280734762, P=0.129179357, Q=0.110740497, R=0.07387487035, S=0.08966365391, T=0.09951856492, U=0.1056296276, V=0.1116066176, W=0.1289777064, X=0.1630581037, Y=0.09111358096, Z=0.1068405094, AA=0.01630245554, AB=0.06832412889, AC=0.04917487051, AD=0.03426034324, AE=0.06537148235, AF=0.05694807544, AG=0.09914507036, AH=0.1132749598, AI=0.174188444, AJ=0.05783889497, AK=0.1335608504, AL=0.1389077334, AM=0.1633146327, AN=0.1346037784, AO=0.07638923272, AP=0.1285933769, AQ=0.1382818598, AR=0.07456903752, AS=0.1017162792, AT=0.1317275453
[107] E="Developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AT  =I101/((1+I101)*(1+I102))   <- as written in I107  fmt 0%
        values: I=0.2096555759, J=0.202366159, K=0.2100447481, L=0.2012901132, M=0.2072984545, N=0.206187023, O=0.2109606052, P=0.2124877544, Q=0.2143777144, R=0.1225161739, S=0.1792269615, T=0.1133572032, U=0.1279395407, V=0.153888533, W=0.1610557991, X=0.1796781861, Y=0.09074674048, Z=0.1421847822, AA=0.02524196162, AB=0.1098061547, AC=0.06776750209, AD=0.0328381269, AE=0.0980780269, AF=0.06165865616, AG=0.1907573897, AH=0.1389279772, AI=0.1325368812, AJ=0.0576962337, AK=0.1670593484, AL=0.1889439433, AM=0.1483363994, AN=0.1453975434, AO=0.06604628029, AP=0.1259759032, AQ=0.1408316694, AR=0.109587443, AS=0.1977873951, AT=0.1873773032
[108] E="Consumption benefits" | F="%" | G="input" | H="-"
    I:AT  =I102/(1+I102)   <- as written in I108  fmt 0%
        values: I=0.0390420987, J=0.07799109605, K=0.04335170399, L=0.08398041151, M=0.06220984392, N=0.04629399539, O=0.02598435883, P=0.01968878811, Q=0.02557674012, R=0.4304243956, S=0.1849297818, T=0.4473920499, U=0.3844071794, V=0.2690668227, W=0.2310787338, X=0.1298594531, Y=0.5480584269, Z=0.3255800254, AA=0.8823032331, AB=0.4858900952, AC=0.6774787047, AD=0.8356612631, AE=0.542723906, AF=0.6977251237, AG=0.1319121296, AH=0.3353001963, AI=0.3091661534, AJ=0.7166830645, AK=0.2039241643, AL=0.1068312708, AM=0.2532866801, AN=0.2892995012, AO=0.6631002307, AP=0.3716998701, AQ=0.3090348575, AR=0.4837334359, AS=0.09920203084, AT=0.120627196
[110] C="Additional adjustments"
[111] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | I:AT="-"
    H  entered values: H=0.503  fmt 0%
[112] E="Adjustment for grantee-level factors" | F="%" | G="input" | I:AT="-"
    H  entered values: H=-0.07  fmt 0%
[113] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:AT  entered values: I=-0.04030097901, J=-0.05261157372, K=-0.03447732594, L=-0.07495028488, M=-0.0561758475, N=-0.04983894365, O=-0.04371287529, P=-0.03628477835, Q=-0.02977477352, R=-0.08336701462, S=-0.05052929055, T=-0.1125384981, U=-0.1197694032, V=-0.09742506451, W=-0.08338904666, X=-0.1175881005, Y=-0.06881006612, Z=-0.1094261241, AA=-0.0120900607, AB=-0.07916845793, AC=-0.05852545788, AD=-0.039154551, AE=-0.0783490669, AF=-0.07464359914, AG=-0.07102842997, AH=-0.1042415346, AI=-0.1804656111, AJ=-0.09317884623, AK=-0.1030331297, AL=-0.08109867265, AM=-0.1632266063, AN=-0.137322375, AO=-0.1176132623, AP=-0.1792624334, AQ=-0.1078339656, AR=-0.08448198298, AS=-0.05271578772, AT=-0.05195147218  fmt 0%
[114] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AT  entered values: I=-0.09428813187, J=-0.08858988449, K=-0.09365763561, L=-0.08771364624, M=-0.09089868535, N=-0.0932271777, O=-0.09619848225, P=-0.09711952572, Q=-0.09625811697, R=-0.03702881072, S=-0.07294472986, T=-0.03454643894, U=-0.04376114015, V=-0.06063546121, W=-0.06619312744, X=-0.08100153179, Y=-0.01981892456, Z=-0.05236756649, AA=0.0290811684, AB=-0.02891416596, AC=-0.0008847077767, AD=0.02225743733, AE=-0.02059936621, AF=0.002077348037, AG=-0.08070122472, AH=-0.05094550322, AI=-0.05476891978, AJ=0.00485089919, AK=-0.07016584729, AL=-0.08437056021, AM=-0.06294409973, AN=-0.05767541562, AO=-0.002988281881, AP=-0.04562022247, AQ=-0.0547881284, AR=-0.02922968571, AS=-0.08548671979, AT=-0.08235221314  fmt 0%
[116] C="Final cost-effectiveness estimate"
[117] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AT  =I97/I105*IFERROR((1+$H111),(1+I111))*IFERROR((1+$H112),(1+I112))*(1+SUM(I113:I114))   <- as written in I117  fmt #,##0.0
        values: I=22.84069637, J=11.3466175, K=20.72350597, L=10.27405629, M=14.12772103, N=19.07404439, O=34.10761469, P=45.35421795, Q=35.21032538, R=2.105768107, S=4.884027219, T=1.964434995, U=2.242222661, V=3.224340229, W=3.792211195, X=6.359185993, Y=1.713517286, Z=2.652853779, AA=1.187734647, AB=1.891501626, AC=1.430621582, AD=1.212240642, AE=1.710766883, AF=1.369678613, AG=6.626278622, AH=2.596252342, AI=2.548921543, AJ=1.310785535, AK=4.17784626, AL=8.049410915, AM=3.148132152, AN=2.867276186, AO=1.366553566, AP=2.148795994, AQ=2.792120581, AR=1.887943811, AS=8.951685244, AT=7.395039127
[119] A="Cost-effectiveness estimates from 25th percentile values (for sensitivity analysis)"
[121] C="Under-five mortality benefits"
[122] E="Cost per child reached" | F="$" | G="input" | H="-"
    I:AT  entered values: I=28.55087046, J=14.18327187, K=25.90438246, L=12.84257037, M=17.65965128, N=23.84255549, O=42.63451836, P=56.69277243, Q=44.01290672, R=#VALUE!, S=6.105034024, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=8.282848277, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=10.06176364, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=11.18960656, AT=9.243798909  fmt #,##0.0
[123] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-"
    I:AT  entered values: I=37.15397353, J=19.20176474, K=32.57810955, L=15.39936809, M=21.07678996, N=30.41692262, O=56.38372707, P=79.82546255, Q=60.49910685, R=#VALUE!, S=9.416570828, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=12.54087317, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=12.91167668, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=17.05988435, AT=11.61386574  fmt #,##0.0
[124] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-"
    I:AT  entered values: I=13.70441782, J=6.807970499, K=12.43410358, L=6.164433776, M=8.476632616, N=11.44442663, O=20.46456881, P=27.21253077, Q=21.12619523, R=#VALUE!, S=2.930416332, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=3.975767173, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=4.829646549, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=5.371011147, AT=4.437023476  fmt #,##0.0
[125] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-"
    I:AT  entered values: I=15.98848746, J=7.942632249, K=14.50645418, L=7.191839406, M=9.889404719, N=13.35183107, O=23.87533028, P=31.74795256, Q=24.64722776, R=#VALUE!, S=3.418819053, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=4.638395035, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=5.634587641, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=6.266179671, AT=5.176527389  fmt #,##0.0
[127] C="Adjustments for other benefits"
[128] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-"
    I:AT  entered values: I=20.51960634, J=10.25794963, K=18.76071624, L=9.296535953, M=12.82589748, N=16.95780818, O=30.38654298, P=40.39443373, Q=31.87567547, R=#VALUE!, S=4.436357422, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=5.995824403, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=7.017380318, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=8.109811883, AT=6.480026345  fmt #,##0.0
[129] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AT  entered values: I=18.85410812, J=9.354297129, K=17.08341077, L=8.467923779, M=11.62937556, N=15.77506512, O=28.19776048, P=37.48960042, Q=29.01317522, R=#VALUE!, S=4.024862609, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=5.461408883, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=6.687171159, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=7.3792745, AT=6.134447503  fmt #,##0.0
[130] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AT  entered values: I=22.39482201, J=10.90414993, K=20.27430632, L=9.842646556, M=13.68827937, N=18.63253753, O=33.66448244, P=44.90773315, Q=34.76004271, R=#VALUE!, S=4.432426175, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=6.18923536, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=7.619446517, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=8.507672566, AT=6.94901771  fmt #,##0.0
[132] C="Additional adjustments"
[133] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AT  entered values: I=18.63651896, J=9.258100047, K=16.90902964, L=8.382960037, M=11.52729919, N=15.56317654, O=27.82958967, P=37.00608462, Q=28.72932969, R=#VALUE!, S=3.985047758, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=5.406611303, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=6.567794462, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=7.303991483, AT=6.033869749  fmt #,##0.0
[134] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AT  entered values: I=21.379383, J=10.62067799, K=19.39764725, L=9.616737638, M=13.2238507, N=17.85371574, O=31.92546084, P=42.45252336, Q=32.95762176, R=#VALUE!, S=4.57155451, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=6.202339291, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=7.534421722, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=8.378969898, AT=6.921915656  fmt #,##0.0
[135] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AT  entered values: I=20.84986716, J=10.23467365, K=18.94257476, L=9.305439898, M=12.77265287, N=17.41396828, O=31.2464845, P=41.03379132, Q=32.3017952, R=2.1944149, S=4.396287135, T=2.044002394, U=2.359527865, V=3.456553307, W=4.087381771, X=7.001932614, Y=1.750779904, Z=2.818592804, AA=1.153771015, AB=1.952820301, AC=1.431967208, AD=1.184795529, AE=1.749877534, AF=1.366610686, AG=6.027399546, AH=2.752816443, AI=2.731463362, AJ=1.303811, AK=4.532396042, AL=7.439067952, AM=3.404204578, AN=3.072705865, AO=1.371197249, AP=2.275265298, AQ=2.974804002, AR=1.950207977, AS=8.241309348, AT=6.797083292  fmt #,##0.0
[137] A="Cost-effectiveness estimates from 75th percentile values (for sensitivity analysis)"
[139] C="Under-five mortality benefits"
[140] E="Cost per child reached" | F="$" | G="input" | H="-"
    I:AT  entered values: I=19.03391364, J=9.455514583, K=17.26958831, L=8.561713578, M=11.77310086, N=15.89503699, O=28.42301224, P=37.79518162, Q=29.34193781, R=#VALUE!, S=4.070022683, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=5.521898852, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=6.707842429, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=7.459737704, AT=6.162532606  fmt #,##0.0
[141] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-"
    I:AT  entered values: I=8.527419209, J=3.491470262, K=2.9416006, L=2.586088604, M=3.704117622, N=3.950206752, O=8.118816904, P=6.574067771, Q=9.921543908, R=#VALUE!, S=0.3514836108, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=0.71168407, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=3.187145151, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=0.8434861352, AT=3.176212514  fmt #,##0.0
[142] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-"
    I:AT  entered values: I=29.69290528, J=14.75060275, K=26.94055776, L=13.35627318, M=18.36603733, N=24.79625771, O=44.33989909, P=58.96048333, Q=45.77342299, R=#VALUE!, S=6.349235385, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=8.614162209, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=10.46423419, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=11.63719082, AT=9.613550865  fmt #,##0.0
[143] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-"
    I:AT  entered values: I=29.69290528, J=14.75060275, K=26.94055776, L=13.35627318, M=18.36603733, N=24.79625771, O=44.33989909, P=58.96048333, Q=45.77342299, R=#VALUE!, S=6.349235385, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=8.614162209, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=10.46423419, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=11.63719082, AT=9.613550865  fmt #,##0.0
[145] C="Adjustments for other benefits"
[146] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-"
    I:AT  entered values: I=24.62615024, J=12.18405432, K=22.23334423, L=11.02599502, M=15.12912375, N=20.7019184, O=36.96997754, P=49.16943657, Q=37.77544069, R=#VALUE!, S=5.228388602, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=7.111243406, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=8.843280606, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=9.599280138, AT=8.098895114  fmt #,##0.0
[147] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AT  entered values: I=29.31890228, J=14.5841381, K=26.63866067, L=13.20902163, M=18.18753241, N=24.43488571, O=43.71112776, P=58.13422143, Q=45.28069439, R=#VALUE!, S=6.280169712, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=8.519191948, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=10.26305052, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=11.5068527, AT=9.443500516  fmt #,##0.0
[148] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AT  entered values: I=23.28657073, J=11.78908507, K=21.17270562, L=10.70546603, M=14.56716269, N=19.51555125, O=34.55074693, P=45.80070274, Q=35.66060805, R=#VALUE!, S=5.335628263, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=7.063321884, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=8.479375314, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=9.395697922, AT=7.841060544  fmt #,##0.0
[150] C="Additional adjustments"
[151] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AT  entered values: I=26.66267584, J=13.24526973, K=24.19121173, L=11.99323471, M=16.49174088, N=22.26574244, O=39.81491016, P=52.94343006, Q=41.10213964, R=#VALUE!, S=5.701281275, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=7.735067094, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=9.396334964, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=10.44958866, AT=8.632465834  fmt #,##0.0
[152] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AT  entered values: I=23.78625208, J=11.81634306, K=21.58141455, L=10.69938013, M=14.71257829, N=19.86366881, O=35.51959658, P=47.23178503, Q=36.66795713, R=#VALUE!, S=5.086215443, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=6.900592307, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=8.382639217, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=9.322265762, AT=7.701177844  fmt #,##0.0
[153] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AT  entered values: I=24.33381827, J=11.99037446, K=21.94789618, L=10.86598854, M=14.95581823, N=20.21534672, O=36.39651883, P=47.89564537, Q=37.53714952, R=2.1944149, S=5.107574758, T=2.044002394, U=2.359527865, V=3.456553307, W=4.087381771, X=7.001932614, Y=1.750779904, Z=2.818592804, AA=1.153771015, AB=1.952820301, AC=1.431967208, AD=1.184795529, AE=1.749877534, AF=1.366610686, AG=7.004518038, AH=2.752816443, AI=2.731463362, AJ=1.303811, AK=4.532396042, AL=8.578374817, AM=3.404204578, AN=3.072705865, AO=1.371197249, AP=2.275265298, AQ=2.974804002, AR=1.950207977, AS=9.52886566, AT=7.852299471  fmt #,##0.0
```
