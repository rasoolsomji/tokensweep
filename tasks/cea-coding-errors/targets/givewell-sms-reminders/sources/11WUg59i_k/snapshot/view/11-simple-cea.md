# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AS="Nigeria"
[3] F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kogi" | AH="Kwara" | AI="Lagos" | AJ="Nasarawa" | AK="Niger" | AL="Ogun" | AM="Ondo" | AN="Osun" | AO="Oyo" | AP="Plateau" | AQ="Rivers" | AR="Taraba" | AS="Yobe"
[4] A="Simple CEA"
[6] C="Grant"
[7] E="Grant size" | F="$" | G="input"
    H:AS  =Inputs!H8   <- as written in H7  fmt "$"#,##0
        values: H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[9] C="Under-five mortality benefits"
[10] E="Cost per child reached" | F="$" | G="input"
    H:AS  ='Main CEA'!H14   <- as written in H10  fmt "$"#,##0.00
        values: H=21.27455, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[11] E="Number of children reached" | F="#" | G="calc" | H="-"
    I:AS  =IF(I7="-",$H7/$H10,I7/$H10)   <- as written in I11  fmt #,##0
        values: I=47004.51948, J=47004.51948, K=47004.51948, L=47004.51948, M=47004.51948, N=47004.51948, O=47004.51948, P=47004.51948, Q=47004.51948, R=47004.51948, S=47004.51948, T=47004.51948, U=47004.51948, V=47004.51948, W=47004.51948, X=47004.51948, Y=47004.51948, Z=47004.51948, AA=47004.51948, AB=47004.51948, AC=47004.51948, AD=47004.51948, AE=47004.51948, AF=47004.51948, AG=47004.51948, AH=47004.51948, AI=47004.51948, AJ=47004.51948, AK=47004.51948, AL=47004.51948, AM=47004.51948, AN=47004.51948, AO=47004.51948, AP=47004.51948, AQ=47004.51948, AR=47004.51948, AS=47004.51948
[12] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-"
    I:AS  =1-('Main CEA'!I38/'Main CEA'!I19)   <- as written in I12  fmt 0%
        values: I=0.742839458, J=0.8423463699, K=0.7978559561, L=0.878932448, M=0.7853784959, N=0.713116576, O=0.5977437181, P=0.5024244507, Q=0.681979258, R=0.9522796464, S=0.9394589735, T=0.9375635345, U=0.9220558284, V=0.9090012015, W=0.9092162472, X=0.7587882369, Y=0.9692282, Z=0.9159251399, AA=0.9967626784, AB=0.960007158, AC=0.9788288287, AD=0.9884685171, AE=0.9646082986, AF=0.9738255042, AG=0.9221498224, AH=0.8498354139, AI=0.9681303049, AJ=0.8708113888, AK=0.8001622205, AL=0.8333372611, AM=0.8793815815, AN=0.9564328015, AO=0.8772188432, AP=0.9125392063, AQ=0.9569895822, AR=0.8784412605, AS=0.8904777931
[13] E="Number of additional children vaccinated as a result of the program" | F="%" | G="calc" | H="-"
    I:AS  =I11*(1-I12)   <- as written in I13  fmt #,##0
        values: I=12087.70771, J=7410.433128, K=9501.68365, L=5690.722107, M=10088.18067, N=13484.8175, O=18907.86324, P=23388.2996, Q=14948.41216, R=2243.072291, S=2845.701858, T=2934.796058, U=3663.728334, V=4277.354796, W=4267.246679, X=11338.04302, Y=1446.413673, Z=3951.898399, AA=152.1687448, AB=1879.844323, AC=995.1407344, AD=542.0318103, AE=1663.569919, AF=1230.319597, AG=3659.310189, AH=7058.414215, AI=1498.019702, AJ=6072.448593, AK=9393.278799, AL=7833.901957, AM=5669.610801, AN=2047.855231, AO=5771.269278, AP=4111.05258, AQ=2021.68402, AR=5713.81014, AS=5148.038709
[14] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input"
    H:AS  ='Main CEA'!H48   <- as written in H14
        values: H=-, I=0.06054672743, J=0.04511526194, K=0.06133996053, L=0.02916813329, M=0.04180462245, N=0.04439009848, O=0.04917387969, P=0.06646582697, Q=0.07748245322, R=0.01847011537, S=0.04147298771, T=0.0117810474, U=0.01298781127, V=0.01795773841, W=0.02259519682, X=0.01885971147, Y=0.01501738267, Z=0.01509308533, AA=0.0223139072, AB=0.01710952126, AC=0.01334125427, AD=0.009346093515, AE=0.01442037928, AF=0.009537669304, AG=0.01352941875, AH=0.008316032293, AI=0.007264699163, AJ=0.01792740765, AK=0.02594518189, AL=0.01080508271, AM=0.01289493125, AN=0.00620065671, AO=0.008024663456, AP=0.01466494063, AQ=0.01507610226, AR=0.04154140477, AS=0.03346554251
[15] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input"
    H:AS  ='Main CEA'!H45   <- as written in H15
        values: H=-, I=0.5287084837, J=0.5247627397, K=0.5454354393, L=0.5307904056, M=0.5176692163, N=0.5381405824, O=0.538858141, P=0.531109417, Q=0.5387587382, R=0.4999931305, S=0.5192446133, T=0.5343549238, U=0.5442070874, V=0.523175617, W=0.5128136608, X=0.5322428809, Y=0.5403761152, Z=0.5327682771, AA=0.5291220554, AB=0.536921373, AC=0.5341613979, AD=0.5434280004, AE=0.5336286128, AF=0.5342724363, AG=0.562895648, AH=0.5435486015, AI=0.5332836888, AJ=0.5338991666, AK=0.5222842187, AL=0.533645565, AM=0.5297069041, AN=0.5382112619, AO=0.5441972248, AP=0.5283940919, AQ=0.53219937, AR=0.5114832602, AS=0.5424146878
[16] E="Number of deaths averted before age five" | F="#" | G="calc" | H="-"
    I:AS  =I13*I14*I15   <- as written in I16  fmt #,##0
        values: I=386.9464827, J=175.4405849, K=317.8977189, L=88.10470035, M=218.3179762, N=322.1268501, O=501.0157461, P=825.6216313, Q=624.0117303, R=20.7146174, S=61.28112369, T=18.47530624, U=25.89544782, V=40.18596591, W=49.44512322, X=113.8106768, Y=11.73769744, Z=31.77767767, AA=1.79662296, AB=17.26912905, AC=7.091754042, AD=2.752941032, AE=12.80138178, AF=6.269356567, AG=27.86802905, AH=31.90521611, AI=5.80354639, AJ=58.12200452, AK=127.2860577, AL=45.1709404, AM=38.72646996, AN=6.83423205, AO=25.20313053, AP=31.85600374, AQ=16.22096581, AR=121.4055131, AS=93.44823746
[18] C="Initial cost-effectiveness estimate"
[19] E="Cost per under-five death averted" | F="$" | G="calc" | H="-"
    I:AS  =IF(I7="-",$H7/I16,I7/I16)   <- as written in I19  fmt "$"#,##0
        values: I=2584.33671, J=5699.935397, K=3145.665856, L=11350.13224, M=4580.474852, N=3104.367114, O=1995.945253, P=1211.208576, Q=1602.533977, R=48275.08908, S=16318.23863, T=54126.30171, U=38616.82589, V=24884.30917, W=20224.44146, X=8786.521864, Y=85195.58499, Z=31468.63061, AA=556599.8109, AB=57906.79987, AC=141008.8384, AD=363247.8823, AE=78116.56718, AF=159506.0018, AG=35883.41315, AH=31342.83738, AI=172308.4357, AJ=17205.18775, AK=7856.319991, AL=22138.12666, AM=25822.13151, AN=146322.2192, AO=39677.61064, AP=31391.25699, AQ=61648.61029, AR=8236.858232, AS=10701.11141
[20] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input"
    H:AS  ='Main CEA'!H$123   <- as written in H20  fmt 0
        values: H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[21] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AS  =IF(I7="-",((I16*$H20)/$H7)/'Main CEA'!$H$176,((I16*$H20)/I7)/'Main CEA'!$H$176)   <- as written in I21  fmt #,##0.0
        values: I=13.4099098, J=6.080020167, K=11.01697502, L=3.053332017, M=7.565967128, N=11.16353862, O=17.3630625, P=28.61251387, Q=21.62557715, R=0.7178800253, S=2.123741597, T=0.6402750801, U=0.897425445, V=1.392673669, W=1.713556453, X=3.944191194, Y=0.4067783814, Z=1.101278368, AA=0.06226326615, AB=0.5984741385, AC=0.2457698577, AD=0.09540515954, AE=0.4436411304, AF=0.2172690793, AG=0.965786672, AH=1.105698305, AI=0.2011260912, AJ=2.01426004, AK=4.411190252, AL=1.56543156, AM=1.342093783, AN=0.2368452471, AO=0.8734326893, AP=1.103992815, AQ=0.5621492845, AR=4.207395731, AS=3.238516154
[23] C="Adjustments for other benefits"
[24] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-"
    I:AS  =SUM('Main CEA'!I166:I168)/'Main CEA'!I165   <- as written in I24  fmt 0%
        values: I=0.293301004, J=0.2595881992, K=0.3063399285, L=0.2680135127, M=0.2547956114, N=0.3491284534, O=0.3564076893, P=0.3294559618, Q=0.2830226022, R=0.2916767967, S=0.2433719871, T=0.4402521491, U=0.3886735164, V=0.3622797723, W=0.4076752128, X=0.4360147442, Y=0.4666427247, Z=0.3715702232, AA=0.3459646877, AB=0.2945897451, AC=0.3671936399, AD=0.544950886, AE=0.3277730697, AF=0.4724771253, AG=0.4253778138, AH=0.684338212, AI=0.4804309953, AJ=0.4179848322, AK=0.3922732005, AL=0.5576831242, AM=0.4467773579, AN=0.6146959729, AO=0.4925487521, AP=0.5152437018, AQ=0.3371912395, AR=0.2687365316, AS=0.4504581992
[25] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AS  ='Main CEA'!I169/SUM('Main CEA'!I165:I168)   <- as written in I25  fmt 0%
        values: I=0.2559366722, J=0.2621242633, K=0.2535306558, L=0.2611903988, M=0.2642293825, N=0.247381241, O=0.2464007895, P=0.2505782577, Q=0.2581354983, R=0.2541844902, S=0.2643506979, T=0.2315805478, U=0.2402442225, V=0.2433139166, W=0.2392687399, X=0.2361469566, Y=0.2291197331, Z=0.2437004894, AA=0.2476283311, AB=0.2519701637, AC=0.2413572215, AD=0.2187982674, AE=0.251521404, AF=0.2279941639, AG=0.2373653154, AH=0.2044914315, AI=0.2316097593, AJ=0.2383517938, AK=0.2407988113, AL=0.2182945594, AM=0.2326384879, AN=0.2107080997, AO=0.2256799779, AP=0.2259988017, AQ=0.246937123, AR=0.260408582, AS=0.2332480744
[26] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AS  ='Main CEA'!I170/SUM('Main CEA'!I165:I169)   <- as written in I26  fmt 0%
        values: I=0.02681981767, J=0.06043844961, K=0.03238139158, L=0.1196383637, M=0.04867273078, N=0.03109529236, O=0.019900993, P=0.0122802777, Q=0.01673476444, R=0.5023216315, S=0.1749760987, T=0.5143764561, U=0.3779577797, V=0.2476581169, W=0.1954261422, X=0.08343765153, Y=0.7966593297, Z=0.3109696981, AA=5.587251759, AB=0.6022509643, AC=1.400533855, AD=3.251851209, AE=0.792419389, AF=1.486983845, AG=0.3429571751, AH=0.2604230217, AI=1.593013036, AJ=0.1651649438, AK=0.07665975244, AL=0.1966452811, AM=0.2440780594, AN=1.261694326, AO=0.3656065558, AP=0.2848460844, AQ=0.623245705, AR=0.08682661605, AS=0.1008433589
[28] C="Percentage of program impact coming from different benefits"
[29] E="Mortalities averted before age five" | F="%" | G="input" | H="-"
    I:AS  =1-SUM(I30:I32)   <- as written in I29  fmt 0%
        values: I=0.5995679391, J=0.5931763604, K=0.5915189624, L=0.5584929452, M=0.6011199675, N=0.5763000877, O=0.5799546393, P=0.5941750271, Q=0.6092991937, R=0.4108864273, S=0.5413801605, T=0.3722757936, U=0.4213633161, V=0.4732136906, W=0.4795228345, X=0.5199565733, Y=0.3087562372, Z=0.4471708584, AA=0.09040175126, AB=0.3850732202, AC=0.2454513134, AD=0.124903738, AE=0.3357362455, AF=0.222373062, AG=0.4221919063, AH=0.391066538, AI=0.2115115117, AJ=0.4887614758, AK=0.5376450962, AL=0.440355219, AM=0.4507284189, AN=0.2261704601, AO=0.4002845148, AP=0.4189636664, AQ=0.3694687066, AR=0.5753828828, AS=0.5078305339
[30] E="Mortalities averted after age five" | F="%" | G="input" | H="-"
    I:AS  =I24/((1+I24)*(1+I25)*(1+I26))   <- as written in I30  fmt 0%
        values: I=0.1758538785, J=0.1539815832, K=0.1812058766, L=0.1496836561, M=0.1531627296, N=0.2012027583, O=0.2067002929, P=0.195754505, Q=0.1724454433, R=0.1198460369, S=0.1317567654, T=0.1638952182, U=0.1637727618, V=0.1714357481, W=0.1954895736, X=0.2267087323, Y=0.1440788518, Z=0.1661553756, AA=0.03127581365, AB=0.1134386218, AC=0.0901281612, AD=0.06806640271, AE=0.1100452998, AF=0.1050661851, AG=0.1795910701, AH=0.2676217754, AI=0.1016166861, AJ=0.2042948835, AK=0.2109037626, AL=0.2455786743, AM=0.2013752521, AN=0.139026071, AO=0.1971596383, AP=0.2158683904, AQ=0.1245816111, AR=0.1546264002, AS=0.2287564278
[31] E="Developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AS  =I25/((1+I25)*(1+I26))   <- as written in I31  fmt 0%
        values: I=0.1984588796, J=0.1958482255, K=0.1959094352, L=0.1849689289, M=0.1993036513, N=0.192339619, O=0.1938323964, P=0.1979391659, Q=0.2017960414, R=0.1349039608, S=0.1779442162, T=0.1241667766, U=0.1405755621, V=0.1568521798, W=0.1615093683, X=0.1763227395, Y=0.1037534548, Z=0.1494679034, AA=0.03013081233, AB=0.1256101104, AC=0.08099452958, AD=0.04222153245, AE=0.1121236001, AF=0.07465423738, AG=0.142842406, AH=0.1346961161, AI=0.0725235465, AJ=0.1651912264, AK=0.1802496754, AL=0.149735637, AM=0.151704412, AN=0.07694986708, AO=0.1348311833, AP=0.1434712841, AQ=0.1219993641, AR=0.1901006823, AS=0.1718074905
[32] E="Consumption benefits" | F="%" | G="input" | H="-"
    I:AS  =I26/(1+I26)   <- as written in I32  fmt 0%
        values: I=0.02611930273, J=0.05699383084, K=0.03136572573, L=0.1068544698, M=0.04641365161, N=0.03015753499, O=0.01951267146, P=0.01213130195, Q=0.01645932157, R=0.334363575, S=0.1489188579, T=0.3396622115, U=0.2742883601, V=0.1984983815, W=0.1634782236, X=0.07701195488, Y=0.4434114562, Z=0.2372058626, AA=0.8481916228, AB=0.3758780477, AC=0.5834259958, AD=0.7648083268, AE=0.4420948545, AF=0.5979065155, AG=0.2553746176, AH=0.2066155705, AI=0.6143482558, AJ=0.1417524142, AK=0.07120146571, AL=0.1643304697, AM=0.1961919171, AN=0.5578536018, AO=0.2677246636, AP=0.2216966591, AQ=0.3839503182, AR=0.07989003468, AS=0.09160554777
[34] C="Additional adjustments"
[35] E="Adjustment for additional program benefits and downsides" | F="%" | G="input"
    H:AS  ='Main CEA'!H227   <- as written in H35  fmt 0%
        values: H=0.328, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[36] E="Adjustment for grantee-level factors" | F="%" | G="input"
    H:AS  ='Main CEA'!H207   <- as written in H36  fmt 0%
        values: H=-0.07, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[37] E="Adjustment for leverage" | F="%" | G="input"
    H:AS  =LeverageFunging!H95   <- as written in H37  fmt 0%
        values: H=-, I=-0.04389222939, J=-0.05871560674, K=-0.04143220233, L=-0.08453609522, M=-0.06509396122, N=-0.05653573269, O=-0.05129101533, P=-0.03944465594, Q=-0.03420496148, R=-0.1042663911, S=-0.05891436564, T=-0.1385821425, U=-0.1397052583, V=-0.1180359655, W=-0.09698169505, X=-0.1213887277, Y=-0.08916235679, Z=-0.130320669, AA=-0.0179432682, AB=-0.09823154147, AC=-0.08071465435, AD=-0.05763144302, AE=-0.1022441881, AF=-0.1022664874, AG=-0.1299149306, AH=-0.202746002, AI=-0.1279423332, AJ=-0.1196675563, AK=-0.09297972513, AL=-0.1789692178, AM=-0.1546380873, AN=-0.1588186883, AO=-0.2148037363, AP=-0.126705157, AQ=-0.107912169, AR=-0.06346006704, AS=-0.06556101841
[38] E="Adjustment for funging" | F="%" | G="input"
    H:AS  =LeverageFunging!H96   <- as written in H38  fmt 0%
        values: H=-, I=-0.09454246312, J=-0.08809133855, K=-0.0934462414, L=-0.07767313257, M=-0.09030202996, N=-0.09369868863, O=-0.0959228956, P=-0.09746520692, Q=-0.09656088237, R=-0.03013590142, S=-0.06888392591, T=-0.02902876987, U=-0.04268840727, V=-0.05852445801, W=-0.06584179742, X=-0.0839086216, Y=-0.007350728345, Z=-0.05043666533, AA=0.07722667056, AB=-0.02146159767, AC=0.02190481959, AD=0.05980402274, AE=-0.007625827666, AF=0.0249304735, AG=-0.04664036756, AH=-0.05682839979, AI=0.02836591757, AJ=-0.07038132924, AK=-0.08512270297, AL=-0.06566372359, AM=-0.05900638568, AN=0.01656155738, AO=-0.04405986868, AP=-0.05367725911, AQ=-0.01977492499, AR=-0.0833072569, AS=-0.08085934145
[40] C="Final cost-effectiveness estimate"
[41] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AS  =I21/I29*(1+$H35)*(1+$H36)*(1+SUM(I37:I38))   <- as written in I41  fmt #,##0.0
        values: I=23.79888889, J=10.80064073, K=19.89994382, L=5.656827509, M=13.12917563, N=20.32981152, O=31.53213901, P=51.33089054, Q=38.10262623, R=1.867786341, S=4.225686691, T=1.768109683, U=2.150636078, V=2.992986954, W=3.694768058, X=7.445203475, Y=1.470093695, Z=2.491823062, AA=0.9010486621, AB=1.689729482, AC=1.163916063, AD=0.9454095081, AE=1.452673546, AF=1.113372117, AG=2.326412741, AH=2.58552318, AI=1.057455961, AJ=4.122478511, AK=8.328347179, AL=3.316423642, AM=2.891797582, AN=1.109345771, AO=1.997283971, AP=2.667363328, AQ=1.639182556, AR=7.705572783, AS=6.722833091
[42] E="Final cost per life saved" | F="$" | G="calc" | H="-"
    I:AS  =I19*('Main CEA'!I50/SUM('Main CEA'!I50,'Main CEA'!I63,'Main CEA'!I76,'Main CEA'!I89))/(1+'Main CEA'!I254)   <- as written in I42  fmt "$"#,##0
        values: I=2098.444589, J=4833.199767, K=2526.146723, L=9843.173171, M=3998.812456, N=2419.441217, O=1524.275516, P=956.836408, Q=1301.769857, R=38823.81502, S=13860.17991, T=38740.36558, U=29866.53829, V=19539.28122, W=15047.2437, X=6627.157653, Y=54796.00786, Z=25006.86887, AA=375843.3226, AB=46168.62542, AC=98474.74691, AD=207912.6016, AE=60194.32321, AF=102954.2122, AG=26429.2006, AH=20715.15394, AI=115978.0218, AJ=13369.02125, AK=6052.446062, AL=15749.44405, AM=19523.78241, AN=86592.83093, AO=30640.75286, AP=22084.39378, AQ=47114.95684, AR=7077.1339, AS=7481.395159
[44] A="25th percentile values (from sensitivity analysis)"
[46] C="Under-five mortality benefits"
[47] E="Cost per child reached" | F="$" | G="input" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!F9   <- as written in I47  (pattern 1 of 11 in this row)  fmt "$"#,##0.00
        values: I=16.5, AS=16.5
    J,AK  ='Sensitivity analysis'!I9   <- as written in J47  (pattern 2 of 11 in this row)  fmt "$"#,##0.00
        values: J=16.5, AK=16.5
    K  ='Sensitivity analysis'!L9   <- as written in K47  (pattern 3 of 11 in this row)  fmt "$"#,##0.00
        values: K=16.5
    L  ='Sensitivity analysis'!O9   <- as written in L47  (pattern 4 of 11 in this row)  fmt "$"#,##0.00
        values: L=16.5
    M  ='Sensitivity analysis'!R9   <- as written in M47  (pattern 5 of 11 in this row)  fmt "$"#,##0.00
        values: M=16.5
    N  ='Sensitivity analysis'!U9   <- as written in N47  (pattern 6 of 11 in this row)  fmt "$"#,##0.00
        values: N=16.5
    O  ='Sensitivity analysis'!X9   <- as written in O47  (pattern 7 of 11 in this row)  fmt "$"#,##0.00
        values: O=16.5
    P  ='Sensitivity analysis'!AA9   <- as written in P47  (pattern 8 of 11 in this row)  fmt "$"#,##0.00
        values: P=16.5
    Q  ='Sensitivity analysis'!AD9   <- as written in Q47  (pattern 9 of 11 in this row)  fmt "$"#,##0.00
        values: Q=16.5
    S  ='Sensitivity analysis'!AG9   <- as written in S47  (pattern 10 of 11 in this row)  fmt "$"#,##0.00
        values: S=16.5
    AR  ='Sensitivity analysis'!AM9   <- as written in AR47  (pattern 11 of 11 in this row)  fmt "$"#,##0.00
        values: AR=16.5
[48] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!F10   <- as written in I48  (pattern 1 of 11 in this row)  fmt 0%
        values: I=0.62, AS=0.82
    J,AK  ='Sensitivity analysis'!I10   <- as written in J48  (pattern 2 of 11 in this row)  fmt 0%
        values: J=0.76, AK=0.71
    K  ='Sensitivity analysis'!L10   <- as written in K48  (pattern 3 of 11 in this row)  fmt 0%
        values: K=0.71
    L  ='Sensitivity analysis'!O10   <- as written in L48  (pattern 4 of 11 in this row)  fmt 0%
        values: L=0.81
    M  ='Sensitivity analysis'!R10   <- as written in M48  (pattern 5 of 11 in this row)  fmt 0%
        values: M=0.69
    N  ='Sensitivity analysis'!U10   <- as written in N48  (pattern 6 of 11 in this row)  fmt 0%
        values: N=0.59
    O  ='Sensitivity analysis'!X10   <- as written in O48  (pattern 7 of 11 in this row)  fmt 0%
        values: O=0.44
    P  ='Sensitivity analysis'!AA10   <- as written in P48  (pattern 8 of 11 in this row)  fmt 0%
        values: P=0.31
    Q  ='Sensitivity analysis'!AD10   <- as written in Q48  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=0.55
    S  ='Sensitivity analysis'!AG10   <- as written in S48  (pattern 10 of 11 in this row)  fmt 0%
        values: S=0.89
    AR  ='Sensitivity analysis'!AM10   <- as written in AR48  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=0.81
[49] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!F11   <- as written in I49  (pattern 1 of 11 in this row)  fmt 0.00%
        values: I=0.0371, AS=0.0191
    J,AK  ='Sensitivity analysis'!I11   <- as written in J49  (pattern 2 of 11 in this row)  fmt 0.00%
        values: J=0.0272, AK=0.0154
    K  ='Sensitivity analysis'!L11   <- as written in K49  (pattern 3 of 11 in this row)  fmt 0.00%
        values: K=0.0403
    L  ='Sensitivity analysis'!O11   <- as written in L49  (pattern 4 of 11 in this row)  fmt 0.00%
        values: L=0.0166
    M  ='Sensitivity analysis'!R11   <- as written in M49  (pattern 5 of 11 in this row)  fmt 0.00%
        values: M=0.0235
    N  ='Sensitivity analysis'!U11   <- as written in N49  (pattern 6 of 11 in this row)  fmt 0.00%
        values: N=0.0286
    O  ='Sensitivity analysis'!X11   <- as written in O49  (pattern 7 of 11 in this row)  fmt 0.00%
        values: O=0.0286
    P  ='Sensitivity analysis'!AA11   <- as written in P49  (pattern 8 of 11 in this row)  fmt 0.00%
        values: P=0.0412
    Q  ='Sensitivity analysis'!AD11   <- as written in Q49  (pattern 9 of 11 in this row)  fmt 0.00%
        values: Q=0.0498
    S  ='Sensitivity analysis'!AG11   <- as written in S49  (pattern 10 of 11 in this row)  fmt 0.00%
        values: S=0.0229
    AR  ='Sensitivity analysis'!AM11   <- as written in AR49  (pattern 11 of 11 in this row)  fmt 0.00%
        values: AR=0.0241
[50] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!F12   <- as written in I50  (pattern 1 of 11 in this row)  fmt 0%
        values: I=0.38, AS=0.39
    J,AK  ='Sensitivity analysis'!I12   <- as written in J50  (pattern 2 of 11 in this row)  fmt 0%
        values: J=0.37, AK=0.37
    K  ='Sensitivity analysis'!L12   <- as written in K50  (pattern 3 of 11 in this row)  fmt 0%
        values: K=0.4
    L  ='Sensitivity analysis'!O12   <- as written in L50  (pattern 4 of 11 in this row)  fmt 0%
        values: L=0.38
    M  ='Sensitivity analysis'!R12   <- as written in M50  (pattern 5 of 11 in this row)  fmt 0%
        values: M=0.37
    N  ='Sensitivity analysis'!U12   <- as written in N50  (pattern 6 of 11 in this row)  fmt 0%
        values: N=0.39
    O  ='Sensitivity analysis'!X12   <- as written in O50  (pattern 7 of 11 in this row)  fmt 0%
        values: O=0.39
    P  ='Sensitivity analysis'!AA12   <- as written in P50  (pattern 8 of 11 in this row)  fmt 0%
        values: P=0.38
    Q  ='Sensitivity analysis'!AD12   <- as written in Q50  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=0.39
    S  ='Sensitivity analysis'!AG12   <- as written in S50  (pattern 10 of 11 in this row)  fmt 0%
        values: S=0.37
    AR  ='Sensitivity analysis'!AM12   <- as written in AR50  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=0.36
[51] R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!F13   <- as written in I51  (pattern 1 of 11 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AK  ='Sensitivity analysis'!I13   <- as written in J51  (pattern 2 of 11 in this row)  fmt #,##0.0
        values: J=, AK=
    K  ='Sensitivity analysis'!L13   <- as written in K51  (pattern 3 of 11 in this row)  fmt #,##0.0
        values: K=
    L  ='Sensitivity analysis'!O13   <- as written in L51  (pattern 4 of 11 in this row)  fmt #,##0.0
        values: L=
    M  ='Sensitivity analysis'!R13   <- as written in M51  (pattern 5 of 11 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!U13   <- as written in N51  (pattern 6 of 11 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!X13   <- as written in O51  (pattern 7 of 11 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AA13   <- as written in P51  (pattern 8 of 11 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AD13   <- as written in Q51  (pattern 9 of 11 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AG13   <- as written in S51  (pattern 10 of 11 in this row)  fmt #,##0.0
        values: S=
    AR  ='Sensitivity analysis'!AM13   <- as written in AR51  (pattern 11 of 11 in this row)  fmt #,##0.0
        values: AR=
[52] C="Adjustments for other benefits" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!F14   <- as written in I52  (pattern 1 of 11 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AK  ='Sensitivity analysis'!I14   <- as written in J52  (pattern 2 of 11 in this row)  fmt #,##0.0
        values: J=, AK=
    K  ='Sensitivity analysis'!L14   <- as written in K52  (pattern 3 of 11 in this row)  fmt #,##0.0
        values: K=
    L  ='Sensitivity analysis'!O14   <- as written in L52  (pattern 4 of 11 in this row)  fmt #,##0.0
        values: L=
    M  ='Sensitivity analysis'!R14   <- as written in M52  (pattern 5 of 11 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!U14   <- as written in N52  (pattern 6 of 11 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!X14   <- as written in O52  (pattern 7 of 11 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AA14   <- as written in P52  (pattern 8 of 11 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AD14   <- as written in Q52  (pattern 9 of 11 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AG14   <- as written in S52  (pattern 10 of 11 in this row)  fmt #,##0.0
        values: S=
    AR  ='Sensitivity analysis'!AM14   <- as written in AR52  (pattern 11 of 11 in this row)  fmt #,##0.0
        values: AR=
[53] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!F15   <- as written in I53  (pattern 1 of 11 in this row)  fmt 0%
        values: I=0.1, AS=0.19
    J,AK  ='Sensitivity analysis'!I15   <- as written in J53  (pattern 2 of 11 in this row)  fmt 0%
        values: J=0.08, AK=0.15
    K  ='Sensitivity analysis'!L15   <- as written in K53  (pattern 3 of 11 in this row)  fmt 0%
        values: K=0.11
    L  ='Sensitivity analysis'!O15   <- as written in L53  (pattern 4 of 11 in this row)  fmt 0%
        values: L=0.09
    M  ='Sensitivity analysis'!R15   <- as written in M53  (pattern 5 of 11 in this row)  fmt 0%
        values: M=0.08
    N  ='Sensitivity analysis'!U15   <- as written in N53  (pattern 6 of 11 in this row)  fmt 0%
        values: N=0.13
    O  ='Sensitivity analysis'!X15   <- as written in O53  (pattern 7 of 11 in this row)  fmt 0%
        values: O=0.13
    P  ='Sensitivity analysis'!AA15   <- as written in P53  (pattern 8 of 11 in this row)  fmt 0%
        values: P=0.12
    Q  ='Sensitivity analysis'!AD15   <- as written in Q53  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=0.09
    S  ='Sensitivity analysis'!AG15   <- as written in S53  (pattern 10 of 11 in this row)  fmt 0%
        values: S=0.07
    AR  ='Sensitivity analysis'!AM15   <- as written in AR53  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=0.09
[54] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!F16   <- as written in I54  (pattern 1 of 11 in this row)  fmt 0%
        values: I=0.05, AS=0.04
    J,AK  ='Sensitivity analysis'!I16   <- as written in J54  (pattern 2 of 11 in this row)  fmt 0%
        values: J=0.05, AK=0.04
    K  ='Sensitivity analysis'!L16   <- as written in K54  (pattern 3 of 11 in this row)  fmt 0%
        values: K=0.05
    L  ='Sensitivity analysis'!O16   <- as written in L54  (pattern 4 of 11 in this row)  fmt 0%
        values: L=0.05
    M  ='Sensitivity analysis'!R16   <- as written in M54  (pattern 5 of 11 in this row)  fmt 0%
        values: M=0.05
    N  ='Sensitivity analysis'!U16   <- as written in N54  (pattern 6 of 11 in this row)  fmt 0%
        values: N=0.05
    O  ='Sensitivity analysis'!X16   <- as written in O54  (pattern 7 of 11 in this row)  fmt 0%
        values: O=0.05
    P  ='Sensitivity analysis'!AA16   <- as written in P54  (pattern 8 of 11 in this row)  fmt 0%
        values: P=0.05
    Q  ='Sensitivity analysis'!AD16   <- as written in Q54  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=0.05
    S  ='Sensitivity analysis'!AG16   <- as written in S54  (pattern 10 of 11 in this row)  fmt 0%
        values: S=0.05
    AR  ='Sensitivity analysis'!AM16   <- as written in AR54  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=0.05
[55] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!F17   <- as written in I55  (pattern 1 of 11 in this row)  fmt 0%
        values: I=0.02, AS=0.07
    J,AK  ='Sensitivity analysis'!I17   <- as written in J55  (pattern 2 of 11 in this row)  fmt 0%
        values: J=0.04, AK=0.05
    K  ='Sensitivity analysis'!L17   <- as written in K55  (pattern 3 of 11 in this row)  fmt 0%
        values: K=0.02
    L  ='Sensitivity analysis'!O17   <- as written in L55  (pattern 4 of 11 in this row)  fmt 0%
        values: L=0.08
    M  ='Sensitivity analysis'!R17   <- as written in M55  (pattern 5 of 11 in this row)  fmt 0%
        values: M=0.03
    N  ='Sensitivity analysis'!U17   <- as written in N55  (pattern 6 of 11 in this row)  fmt 0%
        values: N=0.02
    O  ='Sensitivity analysis'!X17   <- as written in O55  (pattern 7 of 11 in this row)  fmt 0%
        values: O=0.01
    P  ='Sensitivity analysis'!AA17   <- as written in P55  (pattern 8 of 11 in this row)  fmt 0%
        values: P=0
    Q  ='Sensitivity analysis'!AD17   <- as written in Q55  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=0.01
    S  ='Sensitivity analysis'!AG17   <- as written in S55  (pattern 10 of 11 in this row)  fmt 0%
        values: S=0.12
    AR  ='Sensitivity analysis'!AM17   <- as written in AR55  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=0.06
[56] R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!F18   <- as written in I56  (pattern 1 of 11 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AK  ='Sensitivity analysis'!I18   <- as written in J56  (pattern 2 of 11 in this row)  fmt #,##0.0
        values: J=, AK=
    K  ='Sensitivity analysis'!L18   <- as written in K56  (pattern 3 of 11 in this row)  fmt #,##0.0
        values: K=
    L  ='Sensitivity analysis'!O18   <- as written in L56  (pattern 4 of 11 in this row)  fmt #,##0.0
        values: L=
    M  ='Sensitivity analysis'!R18   <- as written in M56  (pattern 5 of 11 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!U18   <- as written in N56  (pattern 6 of 11 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!X18   <- as written in O56  (pattern 7 of 11 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AA18   <- as written in P56  (pattern 8 of 11 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AD18   <- as written in Q56  (pattern 9 of 11 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AG18   <- as written in S56  (pattern 10 of 11 in this row)  fmt #,##0.0
        values: S=
    AR  ='Sensitivity analysis'!AM18   <- as written in AR56  (pattern 11 of 11 in this row)  fmt #,##0.0
        values: AR=
[57] C="Additional adjustments" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!F19   <- as written in I57  (pattern 1 of 11 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AK  ='Sensitivity analysis'!I19   <- as written in J57  (pattern 2 of 11 in this row)  fmt #,##0.0
        values: J=, AK=
    K  ='Sensitivity analysis'!L19   <- as written in K57  (pattern 3 of 11 in this row)  fmt #,##0.0
        values: K=
    L  ='Sensitivity analysis'!O19   <- as written in L57  (pattern 4 of 11 in this row)  fmt #,##0.0
        values: L=
    M  ='Sensitivity analysis'!R19   <- as written in M57  (pattern 5 of 11 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!U19   <- as written in N57  (pattern 6 of 11 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!X19   <- as written in O57  (pattern 7 of 11 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AA19   <- as written in P57  (pattern 8 of 11 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AD19   <- as written in Q57  (pattern 9 of 11 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AG19   <- as written in S57  (pattern 10 of 11 in this row)  fmt #,##0.0
        values: S=
    AR  ='Sensitivity analysis'!AM19   <- as written in AR57  (pattern 11 of 11 in this row)  fmt #,##0.0
        values: AR=
[58] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!F20   <- as written in I58  (pattern 1 of 11 in this row)  fmt 0%
        values: I=0.14, AS=0.14
    J,AK  ='Sensitivity analysis'!I20   <- as written in J58  (pattern 2 of 11 in this row)  fmt 0%
        values: J=0.14, AK=0.14
    K  ='Sensitivity analysis'!L20   <- as written in K58  (pattern 3 of 11 in this row)  fmt 0%
        values: K=0.14
    L  ='Sensitivity analysis'!O20   <- as written in L58  (pattern 4 of 11 in this row)  fmt 0%
        values: L=0.14
    M  ='Sensitivity analysis'!R20   <- as written in M58  (pattern 5 of 11 in this row)  fmt 0%
        values: M=0.14
    N  ='Sensitivity analysis'!U20   <- as written in N58  (pattern 6 of 11 in this row)  fmt 0%
        values: N=0.14
    O  ='Sensitivity analysis'!X20   <- as written in O58  (pattern 7 of 11 in this row)  fmt 0%
        values: O=0.14
    P  ='Sensitivity analysis'!AA20   <- as written in P58  (pattern 8 of 11 in this row)  fmt 0%
        values: P=0.14
    Q  ='Sensitivity analysis'!AD20   <- as written in Q58  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=0.14
    S  ='Sensitivity analysis'!AG20   <- as written in S58  (pattern 10 of 11 in this row)  fmt 0%
        values: S=0.14
    AR  ='Sensitivity analysis'!AM20   <- as written in AR58  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=0.14
[59] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!F21   <- as written in I59  (pattern 1 of 11 in this row)  fmt 0%
        values: I=-0.13, AS=-0.13
    J,AK  ='Sensitivity analysis'!I21   <- as written in J59  (pattern 2 of 11 in this row)  fmt 0%
        values: J=-0.13, AK=-0.13
    K  ='Sensitivity analysis'!L21   <- as written in K59  (pattern 3 of 11 in this row)  fmt 0%
        values: K=-0.13
    L  ='Sensitivity analysis'!O21   <- as written in L59  (pattern 4 of 11 in this row)  fmt 0%
        values: L=-0.13
    M  ='Sensitivity analysis'!R21   <- as written in M59  (pattern 5 of 11 in this row)  fmt 0%
        values: M=-0.13
    N  ='Sensitivity analysis'!U21   <- as written in N59  (pattern 6 of 11 in this row)  fmt 0%
        values: N=-0.13
    O  ='Sensitivity analysis'!X21   <- as written in O59  (pattern 7 of 11 in this row)  fmt 0%
        values: O=-0.13
    P  ='Sensitivity analysis'!AA21   <- as written in P59  (pattern 8 of 11 in this row)  fmt 0%
        values: P=-0.13
    Q  ='Sensitivity analysis'!AD21   <- as written in Q59  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=-0.13
    S  ='Sensitivity analysis'!AG21   <- as written in S59  (pattern 10 of 11 in this row)  fmt 0%
        values: S=-0.13
    AR  ='Sensitivity analysis'!AM21   <- as written in AR59  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=-0.13
[60] E="Adjustment for funging" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!F22   <- as written in I60  (pattern 1 of 11 in this row)  fmt 0%
        values: I=-0.17, AS=-0.15
    J,AK  ='Sensitivity analysis'!I22   <- as written in J60  (pattern 2 of 11 in this row)  fmt 0%
        values: J=-0.17, AK=-0.15
    K  ='Sensitivity analysis'!L22   <- as written in K60  (pattern 3 of 11 in this row)  fmt 0%
        values: K=-0.17
    L  ='Sensitivity analysis'!O22   <- as written in L60  (pattern 4 of 11 in this row)  fmt 0%
        values: L=-0.15
    M  ='Sensitivity analysis'!R22   <- as written in M60  (pattern 5 of 11 in this row)  fmt 0%
        values: M=-0.17
    N  ='Sensitivity analysis'!U22   <- as written in N60  (pattern 6 of 11 in this row)  fmt 0%
        values: N=-0.17
    O  ='Sensitivity analysis'!X22   <- as written in O60  (pattern 7 of 11 in this row)  fmt 0%
        values: O=-0.17
    P  ='Sensitivity analysis'!AA22   <- as written in P60  (pattern 8 of 11 in this row)  fmt 0%
        values: P=-0.18
    Q  ='Sensitivity analysis'!AD22   <- as written in Q60  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=-0.17
    S  ='Sensitivity analysis'!AG22   <- as written in S60  (pattern 10 of 11 in this row)  fmt 0%
        values: S=-0.15
    AR  ='Sensitivity analysis'!AM22   <- as written in AR60  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=-0.15
[62] A="75th percentile values (from sensitivity analysis)"
[64] C="Under-five mortality benefits"
[65] E="Cost per child reached" | F="$" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!H9   <- as written in I65  (pattern 1 of 11 in this row)  fmt "$"#,##0.00
        values: I=26, AS=26
    J,AK  ='Sensitivity analysis'!K9   <- as written in J65  (pattern 2 of 11 in this row)  fmt "$"#,##0.00
        values: J=26, AK=26
    K  ='Sensitivity analysis'!N9   <- as written in K65  (pattern 3 of 11 in this row)  fmt "$"#,##0.00
        values: K=26
    L  ='Sensitivity analysis'!Q9   <- as written in L65  (pattern 4 of 11 in this row)  fmt "$"#,##0.00
        values: L=26
    M  ='Sensitivity analysis'!T9   <- as written in M65  (pattern 5 of 11 in this row)  fmt "$"#,##0.00
        values: M=26
    N  ='Sensitivity analysis'!W9   <- as written in N65  (pattern 6 of 11 in this row)  fmt "$"#,##0.00
        values: N=26
    O  ='Sensitivity analysis'!Z9   <- as written in O65  (pattern 7 of 11 in this row)  fmt "$"#,##0.00
        values: O=26
    P  ='Sensitivity analysis'!AC9   <- as written in P65  (pattern 8 of 11 in this row)  fmt "$"#,##0.00
        values: P=26
    Q  ='Sensitivity analysis'!AF9   <- as written in Q65  (pattern 9 of 11 in this row)  fmt "$"#,##0.00
        values: Q=26
    S  ='Sensitivity analysis'!AI9   <- as written in S65  (pattern 10 of 11 in this row)  fmt "$"#,##0.00
        values: S=26
    AR  ='Sensitivity analysis'!AO9   <- as written in AR65  (pattern 11 of 11 in this row)  fmt "$"#,##0.00
        values: AR=26
[66] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!H10   <- as written in I66  (pattern 1 of 11 in this row)  fmt 0%
        values: I=0.87, AS=0.97
    J,AK  ='Sensitivity analysis'!K10   <- as written in J66  (pattern 2 of 11 in this row)  fmt 0%
        values: J=0.94, AK=0.91
    K  ='Sensitivity analysis'!N10   <- as written in K66  (pattern 3 of 11 in this row)  fmt 0%
        values: K=0.91
    L  ='Sensitivity analysis'!Q10   <- as written in L66  (pattern 4 of 11 in this row)  fmt 0%
        values: L=0.96
    M  ='Sensitivity analysis'!T10   <- as written in M66  (pattern 5 of 11 in this row)  fmt 0%
        values: M=0.9
    N  ='Sensitivity analysis'!W10   <- as written in N66  (pattern 6 of 11 in this row)  fmt 0%
        values: N=0.85
    O  ='Sensitivity analysis'!Z10   <- as written in O66  (pattern 7 of 11 in this row)  fmt 0%
        values: O=0.78
    P  ='Sensitivity analysis'!AC10   <- as written in P66  (pattern 8 of 11 in this row)  fmt 0%
        values: P=0.73
    Q  ='Sensitivity analysis'!AF10   <- as written in Q66  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=0.83
    S  ='Sensitivity analysis'!AI10   <- as written in S66  (pattern 10 of 11 in this row)  fmt 0%
        values: S=0.99
    AR  ='Sensitivity analysis'!AO10   <- as written in AR66  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=0.96
[67] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!H11   <- as written in I67  (pattern 1 of 11 in this row)  fmt 0.00%
        values: I=0.0793, AS=0.0461
    J,AK  ='Sensitivity analysis'!K11   <- as written in J67  (pattern 2 of 11 in this row)  fmt 0.00%
        values: J=0.0589, AK=0.0356
    K  ='Sensitivity analysis'!N11   <- as written in K67  (pattern 3 of 11 in this row)  fmt 0.00%
        values: K=0.0811
    L  ='Sensitivity analysis'!Q11   <- as written in L67  (pattern 4 of 11 in this row)  fmt 0.00%
        values: L=0.0396
    M  ='Sensitivity analysis'!T11   <- as written in M67  (pattern 5 of 11 in this row)  fmt 0.00%
        values: M=0.0549
    N  ='Sensitivity analysis'!W11   <- as written in N67  (pattern 6 of 11 in this row)  fmt 0.00%
        values: N=0.0605
    O  ='Sensitivity analysis'!Z11   <- as written in O67  (pattern 7 of 11 in this row)  fmt 0.00%
        values: O=0.0645
    P  ='Sensitivity analysis'!AC11   <- as written in P67  (pattern 8 of 11 in this row)  fmt 0.00%
        values: P=0.0874
    Q  ='Sensitivity analysis'!AF11   <- as written in Q67  (pattern 9 of 11 in this row)  fmt 0.00%
        values: Q=0.0999
    S  ='Sensitivity analysis'!AI11   <- as written in S67  (pattern 10 of 11 in this row)  fmt 0.00%
        values: S=0.0549
    AR  ='Sensitivity analysis'!AO11   <- as written in AR67  (pattern 11 of 11 in this row)  fmt 0.00%
        values: AR=0.0544
[68] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!H12   <- as written in I68  (pattern 1 of 11 in this row)  fmt 0%
        values: I=0.68, AS=0.69
    J,AK  ='Sensitivity analysis'!K12   <- as written in J68  (pattern 2 of 11 in this row)  fmt 0%
        values: J=0.66, AK=0.66
    K  ='Sensitivity analysis'!N12   <- as written in K68  (pattern 3 of 11 in this row)  fmt 0%
        values: K=0.7
    L  ='Sensitivity analysis'!Q12   <- as written in L68  (pattern 4 of 11 in this row)  fmt 0%
        values: L=0.68
    M  ='Sensitivity analysis'!T12   <- as written in M68  (pattern 5 of 11 in this row)  fmt 0%
        values: M=0.66
    N  ='Sensitivity analysis'!W12   <- as written in N68  (pattern 6 of 11 in this row)  fmt 0%
        values: N=0.69
    O  ='Sensitivity analysis'!Z12   <- as written in O68  (pattern 7 of 11 in this row)  fmt 0%
        values: O=0.69
    P  ='Sensitivity analysis'!AC12   <- as written in P68  (pattern 8 of 11 in this row)  fmt 0%
        values: P=0.68
    Q  ='Sensitivity analysis'!AF12   <- as written in Q68  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=0.69
    S  ='Sensitivity analysis'!AI12   <- as written in S68  (pattern 10 of 11 in this row)  fmt 0%
        values: S=0.66
    AR  ='Sensitivity analysis'!AO12   <- as written in AR68  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=0.65
[69] R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!H13   <- as written in I69  (pattern 1 of 11 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AK  ='Sensitivity analysis'!K13   <- as written in J69  (pattern 2 of 11 in this row)  fmt #,##0.0
        values: J=, AK=
    K  ='Sensitivity analysis'!N13   <- as written in K69  (pattern 3 of 11 in this row)  fmt #,##0.0
        values: K=
    L  ='Sensitivity analysis'!Q13   <- as written in L69  (pattern 4 of 11 in this row)  fmt #,##0.0
        values: L=
    M  ='Sensitivity analysis'!T13   <- as written in M69  (pattern 5 of 11 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!W13   <- as written in N69  (pattern 6 of 11 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!Z13   <- as written in O69  (pattern 7 of 11 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AC13   <- as written in P69  (pattern 8 of 11 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AF13   <- as written in Q69  (pattern 9 of 11 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AI13   <- as written in S69  (pattern 10 of 11 in this row)  fmt #,##0.0
        values: S=
    AR  ='Sensitivity analysis'!AO13   <- as written in AR69  (pattern 11 of 11 in this row)  fmt #,##0.0
        values: AR=
[70] C="Adjustments for other benefits" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!H14   <- as written in I70  (pattern 1 of 11 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AK  ='Sensitivity analysis'!K14   <- as written in J70  (pattern 2 of 11 in this row)  fmt #,##0.0
        values: J=, AK=
    K  ='Sensitivity analysis'!N14   <- as written in K70  (pattern 3 of 11 in this row)  fmt #,##0.0
        values: K=
    L  ='Sensitivity analysis'!Q14   <- as written in L70  (pattern 4 of 11 in this row)  fmt #,##0.0
        values: L=
    M  ='Sensitivity analysis'!T14   <- as written in M70  (pattern 5 of 11 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!W14   <- as written in N70  (pattern 6 of 11 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!Z14   <- as written in O70  (pattern 7 of 11 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AC14   <- as written in P70  (pattern 8 of 11 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AF14   <- as written in Q70  (pattern 9 of 11 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AI14   <- as written in S70  (pattern 10 of 11 in this row)  fmt #,##0.0
        values: S=
    AR  ='Sensitivity analysis'!AO14   <- as written in AR70  (pattern 11 of 11 in this row)  fmt #,##0.0
        values: AR=
[71] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!H15   <- as written in I71  (pattern 1 of 11 in this row)  fmt 0%
        values: I=0.44, AS=0.65
    J,AK  ='Sensitivity analysis'!K15   <- as written in J71  (pattern 2 of 11 in this row)  fmt 0%
        values: J=0.4, AK=0.57
    K  ='Sensitivity analysis'!N15   <- as written in K71  (pattern 3 of 11 in this row)  fmt 0%
        values: K=0.47
    L  ='Sensitivity analysis'!Q15   <- as written in L71  (pattern 4 of 11 in this row)  fmt 0%
        values: L=0.41
    M  ='Sensitivity analysis'!T15   <- as written in M71  (pattern 5 of 11 in this row)  fmt 0%
        values: M=0.38
    N  ='Sensitivity analysis'!W15   <- as written in N71  (pattern 6 of 11 in this row)  fmt 0%
        values: N=0.52
    O  ='Sensitivity analysis'!Z15   <- as written in O71  (pattern 7 of 11 in this row)  fmt 0%
        values: O=0.53
    P  ='Sensitivity analysis'!AC15   <- as written in P71  (pattern 8 of 11 in this row)  fmt 0%
        values: P=0.49
    Q  ='Sensitivity analysis'!AF15   <- as written in Q71  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=0.42
    S  ='Sensitivity analysis'!AI15   <- as written in S71  (pattern 10 of 11 in this row)  fmt 0%
        values: S=0.37
    AR  ='Sensitivity analysis'!AO15   <- as written in AR71  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=0.41
[72] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!H16   <- as written in I72  (pattern 1 of 11 in this row)  fmt 0%
        values: I=0.6, AS=0.54
    J,AK  ='Sensitivity analysis'!K16   <- as written in J72  (pattern 2 of 11 in this row)  fmt 0%
        values: J=0.6, AK=0.56
    K  ='Sensitivity analysis'!N16   <- as written in K72  (pattern 3 of 11 in this row)  fmt 0%
        values: K=0.58
    L  ='Sensitivity analysis'!Q16   <- as written in L72  (pattern 4 of 11 in this row)  fmt 0%
        values: L=0.6
    M  ='Sensitivity analysis'!T16   <- as written in M72  (pattern 5 of 11 in this row)  fmt 0%
        values: M=0.6
    N  ='Sensitivity analysis'!W16   <- as written in N72  (pattern 6 of 11 in this row)  fmt 0%
        values: N=0.58
    O  ='Sensitivity analysis'!Z16   <- as written in O72  (pattern 7 of 11 in this row)  fmt 0%
        values: O=0.58
    P  ='Sensitivity analysis'!AC16   <- as written in P72  (pattern 8 of 11 in this row)  fmt 0%
        values: P=0.58
    Q  ='Sensitivity analysis'!AF16   <- as written in Q72  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=0.6
    S  ='Sensitivity analysis'!AI16   <- as written in S72  (pattern 10 of 11 in this row)  fmt 0%
        values: S=0.6
    AR  ='Sensitivity analysis'!AO16   <- as written in AR72  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=0.6
[73] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!H17   <- as written in I73  (pattern 1 of 11 in this row)  fmt 0%
        values: I=0.05, AS=0.13
    J,AK  ='Sensitivity analysis'!K17   <- as written in J73  (pattern 2 of 11 in this row)  fmt 0%
        values: J=0.08, AK=0.11
    K  ='Sensitivity analysis'!N17   <- as written in K73  (pattern 3 of 11 in this row)  fmt 0%
        values: K=0.05
    L  ='Sensitivity analysis'!Q17   <- as written in L73  (pattern 4 of 11 in this row)  fmt 0%
        values: L=0.16
    M  ='Sensitivity analysis'!T17   <- as written in M73  (pattern 5 of 11 in this row)  fmt 0%
        values: M=0.07
    N  ='Sensitivity analysis'!W17   <- as written in N73  (pattern 6 of 11 in this row)  fmt 0%
        values: N=0.05
    O  ='Sensitivity analysis'!Z17   <- as written in O73  (pattern 7 of 11 in this row)  fmt 0%
        values: O=0.03
    P  ='Sensitivity analysis'!AC17   <- as written in P73  (pattern 8 of 11 in this row)  fmt 0%
        values: P=0.02
    Q  ='Sensitivity analysis'!AF17   <- as written in Q73  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=0.03
    S  ='Sensitivity analysis'!AI17   <- as written in S73  (pattern 10 of 11 in this row)  fmt 0%
        values: S=0.22
    AR  ='Sensitivity analysis'!AO17   <- as written in AR73  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=0.12
[74] R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!H18   <- as written in I74  (pattern 1 of 11 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AK  ='Sensitivity analysis'!K18   <- as written in J74  (pattern 2 of 11 in this row)  fmt #,##0.0
        values: J=, AK=
    K  ='Sensitivity analysis'!N18   <- as written in K74  (pattern 3 of 11 in this row)  fmt #,##0.0
        values: K=
    L  ='Sensitivity analysis'!Q18   <- as written in L74  (pattern 4 of 11 in this row)  fmt #,##0.0
        values: L=
    M  ='Sensitivity analysis'!T18   <- as written in M74  (pattern 5 of 11 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!W18   <- as written in N74  (pattern 6 of 11 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!Z18   <- as written in O74  (pattern 7 of 11 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AC18   <- as written in P74  (pattern 8 of 11 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AF18   <- as written in Q74  (pattern 9 of 11 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AI18   <- as written in S74  (pattern 10 of 11 in this row)  fmt #,##0.0
        values: S=
    AR  ='Sensitivity analysis'!AO18   <- as written in AR74  (pattern 11 of 11 in this row)  fmt #,##0.0
        values: AR=
[75] C="Additional adjustments" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!H19   <- as written in I75  (pattern 1 of 11 in this row)  fmt #,##0.0
        values: I=, AS=
    J,AK  ='Sensitivity analysis'!K19   <- as written in J75  (pattern 2 of 11 in this row)  fmt #,##0.0
        values: J=, AK=
    K  ='Sensitivity analysis'!N19   <- as written in K75  (pattern 3 of 11 in this row)  fmt #,##0.0
        values: K=
    L  ='Sensitivity analysis'!Q19   <- as written in L75  (pattern 4 of 11 in this row)  fmt #,##0.0
        values: L=
    M  ='Sensitivity analysis'!T19   <- as written in M75  (pattern 5 of 11 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!W19   <- as written in N75  (pattern 6 of 11 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!Z19   <- as written in O75  (pattern 7 of 11 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AC19   <- as written in P75  (pattern 8 of 11 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AF19   <- as written in Q75  (pattern 9 of 11 in this row)  fmt #,##0.0
        values: Q=
    S  ='Sensitivity analysis'!AI19   <- as written in S75  (pattern 10 of 11 in this row)  fmt #,##0.0
        values: S=
    AR  ='Sensitivity analysis'!AO19   <- as written in AR75  (pattern 11 of 11 in this row)  fmt #,##0.0
        values: AR=
[76] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!H20   <- as written in I76  (pattern 1 of 11 in this row)  fmt 0%
        values: I=0.5, AS=0.5
    J,AK  ='Sensitivity analysis'!K20   <- as written in J76  (pattern 2 of 11 in this row)  fmt 0%
        values: J=0.5, AK=0.5
    K  ='Sensitivity analysis'!N20   <- as written in K76  (pattern 3 of 11 in this row)  fmt 0%
        values: K=0.5
    L  ='Sensitivity analysis'!Q20   <- as written in L76  (pattern 4 of 11 in this row)  fmt 0%
        values: L=0.5
    M  ='Sensitivity analysis'!T20   <- as written in M76  (pattern 5 of 11 in this row)  fmt 0%
        values: M=0.5
    N  ='Sensitivity analysis'!W20   <- as written in N76  (pattern 6 of 11 in this row)  fmt 0%
        values: N=0.5
    O  ='Sensitivity analysis'!Z20   <- as written in O76  (pattern 7 of 11 in this row)  fmt 0%
        values: O=0.5
    P  ='Sensitivity analysis'!AC20   <- as written in P76  (pattern 8 of 11 in this row)  fmt 0%
        values: P=0.5
    Q  ='Sensitivity analysis'!AF20   <- as written in Q76  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=0.5
    S  ='Sensitivity analysis'!AI20   <- as written in S76  (pattern 10 of 11 in this row)  fmt 0%
        values: S=0.5
    AR  ='Sensitivity analysis'!AO20   <- as written in AR76  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=0.5
[77] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!H21   <- as written in I77  (pattern 1 of 11 in this row)  fmt 0%
        values: I=-0.03, AS=-0.03
    J,AK  ='Sensitivity analysis'!K21   <- as written in J77  (pattern 2 of 11 in this row)  fmt 0%
        values: J=-0.03, AK=-0.03
    K  ='Sensitivity analysis'!N21   <- as written in K77  (pattern 3 of 11 in this row)  fmt 0%
        values: K=-0.03
    L  ='Sensitivity analysis'!Q21   <- as written in L77  (pattern 4 of 11 in this row)  fmt 0%
        values: L=-0.03
    M  ='Sensitivity analysis'!T21   <- as written in M77  (pattern 5 of 11 in this row)  fmt 0%
        values: M=-0.03
    N  ='Sensitivity analysis'!W21   <- as written in N77  (pattern 6 of 11 in this row)  fmt 0%
        values: N=-0.03
    O  ='Sensitivity analysis'!Z21   <- as written in O77  (pattern 7 of 11 in this row)  fmt 0%
        values: O=-0.03
    P  ='Sensitivity analysis'!AC21   <- as written in P77  (pattern 8 of 11 in this row)  fmt 0%
        values: P=-0.03
    Q  ='Sensitivity analysis'!AF21   <- as written in Q77  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=-0.03
    S  ='Sensitivity analysis'!AI21   <- as written in S77  (pattern 10 of 11 in this row)  fmt 0%
        values: S=-0.03
    AR  ='Sensitivity analysis'!AO21   <- as written in AR77  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=-0.03
[78] E="Adjustment for funging" | F="%" | G="input" | H="-" | R="-" | T:AJ="-" | AL:AQ="-"
    I,AS  ='Sensitivity analysis'!H22   <- as written in I78  (pattern 1 of 11 in this row)  fmt 0%
        values: I=-0.04, AS=-0.03
    J,AK  ='Sensitivity analysis'!K22   <- as written in J78  (pattern 2 of 11 in this row)  fmt 0%
        values: J=-0.04, AK=-0.03
    K  ='Sensitivity analysis'!N22   <- as written in K78  (pattern 3 of 11 in this row)  fmt 0%
        values: K=-0.04
    L  ='Sensitivity analysis'!Q22   <- as written in L78  (pattern 4 of 11 in this row)  fmt 0%
        values: L=-0.03
    M  ='Sensitivity analysis'!T22   <- as written in M78  (pattern 5 of 11 in this row)  fmt 0%
        values: M=-0.04
    N  ='Sensitivity analysis'!W22   <- as written in N78  (pattern 6 of 11 in this row)  fmt 0%
        values: N=-0.04
    O  ='Sensitivity analysis'!Z22   <- as written in O78  (pattern 7 of 11 in this row)  fmt 0%
        values: O=-0.04
    P  ='Sensitivity analysis'!AC22   <- as written in P78  (pattern 8 of 11 in this row)  fmt 0%
        values: P=-0.05
    Q  ='Sensitivity analysis'!AF22   <- as written in Q78  (pattern 9 of 11 in this row)  fmt 0%
        values: Q=-0.04
    S  ='Sensitivity analysis'!AI22   <- as written in S78  (pattern 10 of 11 in this row)  fmt 0%
        values: S=-0.03
    AR  ='Sensitivity analysis'!AO22   <- as written in AR78  (pattern 11 of 11 in this row)  fmt 0%
        values: AR=-0.03
[80] A="Copy of simple CEA (for sensitivity analysis)"
[82] C="Grant"
[83] E="Grant size" | F="$" | G="input" | H="-"
    I:AS  entered values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000, AP=1000000, AQ=1000000, AR=1000000, AS=1000000  fmt "$"#,##0
[85] C="Under-five mortality benefits"
[86] E="Cost per child reached" | F="$" | G="input" | I:AS="-"
    H  entered values: H=21.27455  fmt "$"#,##0.00
[87] E="Number of children reached" | F="#" | G="calc" | H="-"
    I:AS  =IFERROR(I83/$H86,I83/I86)   <- as written in I87  fmt #,##0
        values: I=47004.51948, J=47004.51948, K=47004.51948, L=47004.51948, M=47004.51948, N=47004.51948, O=47004.51948, P=47004.51948, Q=47004.51948, R=47004.51948, S=47004.51948, T=47004.51948, U=47004.51948, V=47004.51948, W=47004.51948, X=47004.51948, Y=47004.51948, Z=47004.51948, AA=47004.51948, AB=47004.51948, AC=47004.51948, AD=47004.51948, AE=47004.51948, AF=47004.51948, AG=47004.51948, AH=47004.51948, AI=47004.51948, AJ=47004.51948, AK=47004.51948, AL=47004.51948, AM=47004.51948, AN=47004.51948, AO=47004.51948, AP=47004.51948, AQ=47004.51948, AR=47004.51948, AS=47004.51948
[88] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-"
    I:AS  entered values: I=0.742839458, J=0.8423463699, K=0.7978559561, L=0.878932448, M=0.7853784959, N=0.713116576, O=0.5977437181, P=0.5024244507, Q=0.681979258, R=0.9522796464, S=0.9394589735, T=0.9375635345, U=0.9220558284, V=0.9090012015, W=0.9092162472, X=0.7587882369, Y=0.9692282, Z=0.9159251399, AA=0.9967626784, AB=0.960007158, AC=0.9788288287, AD=0.9884685171, AE=0.9646082986, AF=0.9738255042, AG=0.9221498224, AH=0.8498354139, AI=0.9681303049, AJ=0.8708113888, AK=0.8001622205, AL=0.8333372611, AM=0.8793815815, AN=0.9564328015, AO=0.8772188432, AP=0.9125392063, AQ=0.9569895822, AR=0.8784412605, AS=0.8904777931  fmt 0%
[89] E="Number of additional children vaccinated as a result of the program" | F="%" | G="calc" | H="-"
    I:AS  =I87*(1-I88)   <- as written in I89  fmt #,##0
        values: I=12087.70771, J=7410.433128, K=9501.68365, L=5690.722107, M=10088.18067, N=13484.8175, O=18907.86324, P=23388.2996, Q=14948.41216, R=2243.072291, S=2845.701858, T=2934.796058, U=3663.728334, V=4277.354796, W=4267.246679, X=11338.04302, Y=1446.413673, Z=3951.898399, AA=152.1687448, AB=1879.844323, AC=995.1407344, AD=542.0318103, AE=1663.569919, AF=1230.319597, AG=3659.310189, AH=7058.414215, AI=1498.019702, AJ=6072.448593, AK=9393.278799, AL=7833.901957, AM=5669.610801, AN=2047.855231, AO=5771.269278, AP=4111.05258, AQ=2021.68402, AR=5713.81014, AS=5148.038709
[90] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-"
    I:AS  entered values: I=0.06054672743, J=0.04511526194, K=0.06133996053, L=0.02916813329, M=0.04180462245, N=0.04439009848, O=0.04917387969, P=0.06646582697, Q=0.07748245322, R=0.01847011537, S=0.04147298771, T=0.0117810474, U=0.01298781127, V=0.01795773841, W=0.02259519682, X=0.01885971147, Y=0.01501738267, Z=0.01509308533, AA=0.0223139072, AB=0.01710952126, AC=0.01334125427, AD=0.009346093515, AE=0.01442037928, AF=0.009537669304, AG=0.01352941875, AH=0.008316032293, AI=0.007264699163, AJ=0.01792740765, AK=0.02594518189, AL=0.01080508271, AM=0.01289493125, AN=0.00620065671, AO=0.008024663456, AP=0.01466494063, AQ=0.01507610226, AR=0.04154140477, AS=0.03346554251  fmt 0.00%
[91] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-"
    I:AS  entered values: I=0.5287084837, J=0.5247627397, K=0.5454354393, L=0.5307904056, M=0.5176692163, N=0.5381405824, O=0.538858141, P=0.531109417, Q=0.5387587382, R=0.4999931305, S=0.5192446133, T=0.5343549238, U=0.5442070874, V=0.523175617, W=0.5128136608, X=0.5322428809, Y=0.5403761152, Z=0.5327682771, AA=0.5291220554, AB=0.536921373, AC=0.5341613979, AD=0.5434280004, AE=0.5336286128, AF=0.5342724363, AG=0.562895648, AH=0.5435486015, AI=0.5332836888, AJ=0.5338991666, AK=0.5222842187, AL=0.533645565, AM=0.5297069041, AN=0.5382112619, AO=0.5441972248, AP=0.5283940919, AQ=0.53219937, AR=0.5114832602, AS=0.5424146878  fmt 0%
[92] E="Number of deaths averted before age five" | F="#" | G="calc" | H="-"
    I:AS  =I89*I90*I91   <- as written in I92  fmt #,##0
        values: I=386.9464827, J=175.4405849, K=317.8977189, L=88.10470035, M=218.3179762, N=322.1268501, O=501.0157461, P=825.6216313, Q=624.0117303, R=20.7146174, S=61.28112369, T=18.47530624, U=25.89544782, V=40.18596591, W=49.44512322, X=113.8106768, Y=11.73769744, Z=31.77767767, AA=1.79662296, AB=17.26912905, AC=7.091754042, AD=2.752941032, AE=12.80138178, AF=6.269356567, AG=27.86802905, AH=31.90521611, AI=5.80354639, AJ=58.12200452, AK=127.2860577, AL=45.1709404, AM=38.72646996, AN=6.83423205, AO=25.20313053, AP=31.85600374, AQ=16.22096581, AR=121.4055131, AS=93.44823746
[94] C="Initial cost-effectiveness estimate"
[95] E="Cost per under-five death averted" | F="$" | G="calc" | H="-"
    I:AS  =I83/I92   <- as written in I95  fmt "$"#,##0
        values: I=2584.33671, J=5699.935397, K=3145.665856, L=11350.13224, M=4580.474852, N=3104.367114, O=1995.945253, P=1211.208576, Q=1602.533977, R=48275.08908, S=16318.23863, T=54126.30171, U=38616.82589, V=24884.30917, W=20224.44146, X=8786.521864, Y=85195.58499, Z=31468.63061, AA=556599.8109, AB=57906.79987, AC=141008.8384, AD=363247.8823, AE=78116.56718, AF=159506.0018, AG=35883.41315, AH=31342.83738, AI=172308.4357, AJ=17205.18775, AK=7856.319991, AL=22138.12666, AM=25822.13151, AN=146322.2192, AO=39677.61064, AP=31391.25699, AQ=61648.61029, AR=8236.858232, AS=10701.11141
[96] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input" | I:AS="-"
    H  entered values: H=116.25262  fmt 0
[97] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AS  =((I92*$H96)/I83)/'Main CEA'!$H$176   <- as written in I97  fmt #,##0.0
        values: I=13.4099098, J=6.080020167, K=11.01697502, L=3.053332017, M=7.565967128, N=11.16353862, O=17.3630625, P=28.61251387, Q=21.62557715, R=0.7178800253, S=2.123741597, T=0.6402750801, U=0.897425445, V=1.392673669, W=1.713556453, X=3.944191194, Y=0.4067783814, Z=1.101278368, AA=0.06226326615, AB=0.5984741385, AC=0.2457698577, AD=0.09540515954, AE=0.4436411304, AF=0.2172690793, AG=0.965786672, AH=1.105698305, AI=0.2011260912, AJ=2.01426004, AK=4.411190252, AL=1.56543156, AM=1.342093783, AN=0.2368452471, AO=0.8734326893, AP=1.103992815, AQ=0.5621492845, AR=4.207395731, AS=3.238516154
[99] C="Adjustments for other benefits"
[100] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-"
    I:AS  entered values: I=0.293301004, J=0.2595881992, K=0.3063399285, L=0.2680135127, M=0.2547956114, N=0.3491284534, O=0.3564076893, P=0.3294559618, Q=0.2830226022, R=0.2916767967, S=0.2433719871, T=0.4402521491, U=0.3886735164, V=0.3622797723, W=0.4076752128, X=0.4360147442, Y=0.4666427247, Z=0.3715702232, AA=0.3459646877, AB=0.2945897451, AC=0.3671936399, AD=0.544950886, AE=0.3277730697, AF=0.4724771253, AG=0.4253778138, AH=0.684338212, AI=0.4804309953, AJ=0.4179848322, AK=0.3922732005, AL=0.5576831242, AM=0.4467773579, AN=0.6146959729, AO=0.4925487521, AP=0.5152437018, AQ=0.3371912395, AR=0.2687365316, AS=0.4504581992  fmt 0%
[101] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AS  entered values: I=0.2559366722, J=0.2621242633, K=0.2535306558, L=0.2611903988, M=0.2642293825, N=0.247381241, O=0.2464007895, P=0.2505782577, Q=0.2581354983, R=0.2541844902, S=0.2643506979, T=0.2315805478, U=0.2402442225, V=0.2433139166, W=0.2392687399, X=0.2361469566, Y=0.2291197331, Z=0.2437004894, AA=0.2476283311, AB=0.2519701637, AC=0.2413572215, AD=0.2187982674, AE=0.251521404, AF=0.2279941639, AG=0.2373653154, AH=0.2044914315, AI=0.2316097593, AJ=0.2383517938, AK=0.2407988113, AL=0.2182945594, AM=0.2326384879, AN=0.2107080997, AO=0.2256799779, AP=0.2259988017, AQ=0.246937123, AR=0.260408582, AS=0.2332480744  fmt 0%
[102] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AS  entered values: I=0.02681981767, J=0.06043844961, K=0.03238139158, L=0.1196383637, M=0.04867273078, N=0.03109529236, O=0.019900993, P=0.0122802777, Q=0.01673476444, R=0.5023216315, S=0.1749760987, T=0.5143764561, U=0.3779577797, V=0.2476581169, W=0.1954261422, X=0.08343765153, Y=0.7966593297, Z=0.3109696981, AA=5.587251759, AB=0.6022509643, AC=1.400533855, AD=3.251851209, AE=0.792419389, AF=1.486983845, AG=0.3429571751, AH=0.2604230217, AI=1.593013036, AJ=0.1651649438, AK=0.07665975244, AL=0.1966452811, AM=0.2440780594, AN=1.261694326, AO=0.3656065558, AP=0.2848460844, AQ=0.623245705, AR=0.08682661605, AS=0.1008433589  fmt 0%
[104] C="Percentage of program impact coming from different benefits"
[105] E="Mortalities averted before age five" | F="%" | G="input" | H="-"
    I:AS  =1-SUM(I106:I108)   <- as written in I105  fmt 0%
        values: I=0.5995679391, J=0.5931763604, K=0.5915189624, L=0.5584929452, M=0.6011199675, N=0.5763000877, O=0.5799546393, P=0.5941750271, Q=0.6092991937, R=0.4108864273, S=0.5413801605, T=0.3722757936, U=0.4213633161, V=0.4732136906, W=0.4795228345, X=0.5199565733, Y=0.3087562372, Z=0.4471708584, AA=0.09040175126, AB=0.3850732202, AC=0.2454513134, AD=0.124903738, AE=0.3357362455, AF=0.222373062, AG=0.4221919063, AH=0.391066538, AI=0.2115115117, AJ=0.4887614758, AK=0.5376450962, AL=0.440355219, AM=0.4507284189, AN=0.2261704601, AO=0.4002845148, AP=0.4189636664, AQ=0.3694687066, AR=0.5753828828, AS=0.5078305339
[106] E="Mortalities averted after age five" | F="%" | G="input" | H="-"
    I:AS  =I100/((1+I100)*(1+I101)*(1+I102))   <- as written in I106  fmt 0%
        values: I=0.1758538785, J=0.1539815832, K=0.1812058766, L=0.1496836561, M=0.1531627296, N=0.2012027583, O=0.2067002929, P=0.195754505, Q=0.1724454433, R=0.1198460369, S=0.1317567654, T=0.1638952182, U=0.1637727618, V=0.1714357481, W=0.1954895736, X=0.2267087323, Y=0.1440788518, Z=0.1661553756, AA=0.03127581365, AB=0.1134386218, AC=0.0901281612, AD=0.06806640271, AE=0.1100452998, AF=0.1050661851, AG=0.1795910701, AH=0.2676217754, AI=0.1016166861, AJ=0.2042948835, AK=0.2109037626, AL=0.2455786743, AM=0.2013752521, AN=0.139026071, AO=0.1971596383, AP=0.2158683904, AQ=0.1245816111, AR=0.1546264002, AS=0.2287564278
[107] E="Developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AS  =I101/((1+I101)*(1+I102))   <- as written in I107  fmt 0%
        values: I=0.1984588796, J=0.1958482255, K=0.1959094352, L=0.1849689289, M=0.1993036513, N=0.192339619, O=0.1938323964, P=0.1979391659, Q=0.2017960414, R=0.1349039608, S=0.1779442162, T=0.1241667766, U=0.1405755621, V=0.1568521798, W=0.1615093683, X=0.1763227395, Y=0.1037534548, Z=0.1494679034, AA=0.03013081233, AB=0.1256101104, AC=0.08099452958, AD=0.04222153245, AE=0.1121236001, AF=0.07465423738, AG=0.142842406, AH=0.1346961161, AI=0.0725235465, AJ=0.1651912264, AK=0.1802496754, AL=0.149735637, AM=0.151704412, AN=0.07694986708, AO=0.1348311833, AP=0.1434712841, AQ=0.1219993641, AR=0.1901006823, AS=0.1718074905
[108] E="Consumption benefits" | F="%" | G="input" | H="-"
    I:AS  =I102/(1+I102)   <- as written in I108  fmt 0%
        values: I=0.02611930273, J=0.05699383084, K=0.03136572573, L=0.1068544698, M=0.04641365161, N=0.03015753499, O=0.01951267146, P=0.01213130195, Q=0.01645932157, R=0.334363575, S=0.1489188579, T=0.3396622115, U=0.2742883601, V=0.1984983815, W=0.1634782236, X=0.07701195488, Y=0.4434114562, Z=0.2372058626, AA=0.8481916228, AB=0.3758780477, AC=0.5834259958, AD=0.7648083268, AE=0.4420948545, AF=0.5979065155, AG=0.2553746176, AH=0.2066155705, AI=0.6143482558, AJ=0.1417524142, AK=0.07120146571, AL=0.1643304697, AM=0.1961919171, AN=0.5578536018, AO=0.2677246636, AP=0.2216966591, AQ=0.3839503182, AR=0.07989003468, AS=0.09160554777
[110] C="Additional adjustments"
[111] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | I:AS="-"
    H  entered values: H=0.328  fmt 0%
[112] E="Adjustment for grantee-level factors" | F="%" | G="input" | I:AS="-"
    H  entered values: H=-0.07  fmt 0%
[113] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:AS  entered values: I=-0.04389222939, J=-0.05871560674, K=-0.04143220233, L=-0.08453609522, M=-0.06509396122, N=-0.05653573269, O=-0.05129101533, P=-0.03944465594, Q=-0.03420496148, R=-0.1042663911, S=-0.05891436564, T=-0.1385821425, U=-0.1397052583, V=-0.1180359655, W=-0.09698169505, X=-0.1213887277, Y=-0.08916235679, Z=-0.130320669, AA=-0.0179432682, AB=-0.09823154147, AC=-0.08071465435, AD=-0.05763144302, AE=-0.1022441881, AF=-0.1022664874, AG=-0.1299149306, AH=-0.202746002, AI=-0.1279423332, AJ=-0.1196675563, AK=-0.09297972513, AL=-0.1789692178, AM=-0.1546380873, AN=-0.1588186883, AO=-0.2148037363, AP=-0.126705157, AQ=-0.107912169, AR=-0.06346006704, AS=-0.06556101841  fmt 0%
[114] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AS  entered values: I=-0.09454246312, J=-0.08809133855, K=-0.0934462414, L=-0.07767313257, M=-0.09030202996, N=-0.09369868863, O=-0.0959228956, P=-0.09746520692, Q=-0.09656088237, R=-0.03013590142, S=-0.06888392591, T=-0.02902876987, U=-0.04268840727, V=-0.05852445801, W=-0.06584179742, X=-0.0839086216, Y=-0.007350728345, Z=-0.05043666533, AA=0.07722667056, AB=-0.02146159767, AC=0.02190481959, AD=0.05980402274, AE=-0.007625827666, AF=0.0249304735, AG=-0.04664036756, AH=-0.05682839979, AI=0.02836591757, AJ=-0.07038132924, AK=-0.08512270297, AL=-0.06566372359, AM=-0.05900638568, AN=0.01656155738, AO=-0.04405986868, AP=-0.05367725911, AQ=-0.01977492499, AR=-0.0833072569, AS=-0.08085934145  fmt 0%
[116] C="Final cost-effectiveness estimate"
[117] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AS  =I97/I105*IFERROR((1+$H111),(1+I111))*IFERROR((1+$H112),(1+I112))*(1+SUM(I113:I114))   <- as written in I117  fmt #,##0.0
        values: I=23.79888889, J=10.80064073, K=19.89994382, L=5.656827509, M=13.12917563, N=20.32981152, O=31.53213901, P=51.33089054, Q=38.10262623, R=1.867786341, S=4.225686691, T=1.768109683, U=2.150636078, V=2.992986954, W=3.694768058, X=7.445203475, Y=1.470093695, Z=2.491823062, AA=0.9010486621, AB=1.689729482, AC=1.163916063, AD=0.9454095081, AE=1.452673546, AF=1.113372117, AG=2.326412741, AH=2.58552318, AI=1.057455961, AJ=4.122478511, AK=8.328347179, AL=3.316423642, AM=2.891797582, AN=1.109345771, AO=1.997283971, AP=2.667363328, AQ=1.639182556, AR=7.705572783, AS=6.722833091
[119] A="Cost-effectiveness estimates from 25th percentile values (for sensitivity analysis)"
[121] C="Under-five mortality benefits"
[122] E="Cost per child reached" | F="$" | G="input" | H="-"
    I:AS  entered values: I=30.68549404, J=13.92598613, K=25.65832423, L=7.29372483, M=16.92832141, N=26.21258131, O=40.65648897, P=66.18433923, Q=49.12825617, R=#VALUE!, S=5.448459563, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=10.73829324, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=9.935308694, AS=8.668196893  fmt #,##0.0
[123] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-"
    I:AS  entered values: I=35.16705055, J=16.44208111, K=28.54886841, L=8.877665477, M=18.96382407, N=29.05438943, O=43.89738244, P=71.18178239, Q=53.91529399, R=#VALUE!, S=7.677860174, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=12.08590632, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=12.04404418, AS=11.04899171  fmt #,##0.0
[124] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-"
    I:AS  entered values: I=14.58276632, J=6.511708347, K=13.07414823, L=3.219381087, M=7.380418939, N=13.09825005, O=18.33939444, P=31.81834615, Q=24.48955482, R=#VALUE!, S=2.333283194, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=4.943366637, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=4.470342423, AS=3.836964903  fmt #,##0.0
[125] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-"
    I:AS  entered values: I=17.10503625, J=7.61532168, K=14.59380333, L=4.049799, M=9.383974997, N=14.73337405, O=22.82146873, P=36.72640285, Q=27.5819642, R=#VALUE!, S=3.01111275, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=5.900022144, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=5.423454525, AS=4.83376458  fmt #,##0.0
[127] C="Adjustments for other benefits"
[128] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-"
    I:AS  entered values: I=20.24182901, J=9.260718695, K=16.9090274, L=4.862678452, M=11.30025444, N=17.02779818, O=26.26888462, P=43.24370197, Q=32.37032809, R=#VALUE!, S=3.636469862, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=6.879109109, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=6.620030341, AS=5.51561664  fmt #,##0.0
[129] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AS  entered values: I=19.89657113, J=8.985385268, K=16.66887117, L=4.709573503, M=10.90437748, N=17.11289331, O=26.56348282, P=43.09801064, Q=31.79924387, R=#VALUE!, S=3.509288232, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=6.980568475, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=6.41922908, AS=5.669375497  fmt #,##0.0
[130] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AS  entered values: I=23.64082408, J=10.59247367, K=19.661283, L=5.456559822, M=12.89539672, N=20.11104881, O=31.22603137, P=50.70818, Q=37.85023768, R=#VALUE!, S=4.027970525, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=8.122124486, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=7.515372765, AS=6.534473183  fmt #,##0.0
[132] C="Additional adjustments"
[133] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AS  entered values: I=20.42976908, J=9.271634358, K=17.0827831, L=4.856011567, M=11.27052727, N=17.45179603, O=27.06825186, P=44.06416808, Q=32.70857974, R=#VALUE!, S=3.627472009, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=7.149334175, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=6.614723624, AS=5.77110672  fmt #,##0.0
[134] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AS  entered values: I=22.2634767, J=10.1038252, K=18.61607648, L=5.291870896, M=12.28213204, N=19.01821078, O=29.49780746, P=48.01922018, Q=35.64439228, R=#VALUE!, S=3.953061743, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=7.791034458, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=7.208439055, AS=6.289101924  fmt #,##0.0
[135] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AS  entered values: I=21.7145367, J=9.763752275, K=18.1390173, L=5.168470957, M=11.89028896, N=18.50437717, O=28.79310564, P=46.42226715, Q=34.88344388, R=1.932813575, S=3.832691456, T=1.82977081, U=2.262923893, V=3.205708014, W=3.985352144, X=8.231304742, Y=1.48205431, Z=2.645232121, AA=0.8353580376, AB=1.730924543, AC=1.136827625, AD=0.8889927862, AE=1.465118737, AF=1.083288691, AG=2.458182057, AH=2.783964651, AI=1.024143074, AJ=4.480704473, AK=7.670940865, AL=3.604718879, AM=3.108791699, AN=1.087926189, AO=2.116020643, AP=2.842050592, AQ=1.676342056, AR=7.103268394, AS=6.178278037  fmt #,##0.0
[137] A="Cost-effectiveness estimates from 75th percentile values (for sensitivity analysis)"
[139] C="Under-five mortality benefits"
[140] E="Cost per child reached" | F="$" | G="input" | H="-"
    I:AS  entered values: I=19.4734866, J=8.837645045, K=16.2831673, L=4.628709988, M=10.74297321, N=16.63490737, O=25.80123339, P=42.00159989, Q=31.17754718, R=#VALUE!, S=3.457676261, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=6.814686095, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=6.305099748, AS=5.500971105  fmt #,##0.0
[141] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-"
    I:AS  entered values: I=12.03083308, J=4.110520279, K=8.859993644, L=1.868982206, M=6.117362603, N=10.62965467, O=17.24540025, P=27.85374093, Q=20.36799995, R=#VALUE!, S=0.6979872886, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=3.750798513, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=2.535588248, AS=1.841498619  fmt #,##0.0
[142] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-"
    I:AS  entered values: I=31.17017168, J=14.10072138, K=26.31050673, L=7.679969339, M=17.24191488, N=27.70783664, O=41.35982313, P=67.49814208, Q=49.12663709, R=#VALUE!, S=5.59376626, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=11.42752288, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=10.09073144, AS=9.260946702  fmt #,##0.0
[143] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-"
    I:AS  entered values: I=30.60901223, J=13.58408732, K=25.53915582, L=7.247008736, M=16.73898243, N=26.06673871, O=40.37644468, P=65.72093141, Q=48.79885974, R=#VALUE!, S=5.371174094, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=10.52436383, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=9.792348448, AS=8.552045027  fmt #,##0.0
[145] C="Adjustments for other benefits"
[146] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-"
    I:AS  entered values: I=26.49839434, J=12.00463535, K=22.39303629, L=6.290253778, M=14.43921401, N=22.90464887, O=35.56760484, P=57.52956781, Q=42.17051917, R=#VALUE!, S=4.656040852, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=9.391479392, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=8.563525487, AS=7.647703744  fmt #,##0.0
[147] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AS  entered values: I=30.31858458, J=13.69201565, K=25.08268234, L=7.176492957, M=16.61619426, N=25.75082993, O=39.97171701, P=64.85224459, Q=48.45599067, R=#VALUE!, S=5.347486829, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=10.47085271, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=9.781682407, AS=8.395036794  fmt #,##0.0
[148] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AS  entered values: I=24.33614243, J=10.9998765, K=20.23955603, L=5.860749438, M=13.39618883, N=20.70255024, O=31.84436863, P=51.7223436, Q=38.59974733, R=#VALUE!, S=4.387610751, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=8.586245885, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=7.940771223, AS=6.90089224  fmt #,##0.0
[150] C="Additional adjustments"
[151] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AS  entered values: I=26.8812751, J=12.19951889, K=22.47734619, L=6.389488904, M=14.82964115, N=22.96288952, O=35.61612087, P=57.97916853, Q=43.03760492, R=#VALUE!, S=4.772989485, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=9.407018651, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=8.703583716, AS=7.593561473  fmt #,##0.0
[152] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AS  entered values: I=24.82249701, J=11.26518441, K=20.75585539, L=5.900131918, M=13.69387135, N=21.20421202, O=32.88836004, P=53.53867077, Q=39.74144886, R=#VALUE!, S=4.407436656, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=8.68655566, AL=#VALUE!, AM=#VALUE!, AN=#VALUE!, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=8.036995268, AS=7.011987203  fmt #,##0.0
[153] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AS  entered values: I=25.30550714, J=11.40943292, K=21.12934008, L=5.978720155, M=13.91110915, N=21.6145002, O=33.59991256, P=54.15380698, Q=40.58195604, R=1.932813575, S=4.41407349, T=1.82977081, U=2.262923893, V=3.205708014, W=3.985352144, X=8.231304742, Y=1.48205431, Z=2.645232121, AA=0.8353580376, AB=1.730924543, AC=1.136827625, AD=0.8889927862, AE=1.465118737, AF=1.083288691, AG=2.458182057, AH=2.783964651, AI=1.024143074, AJ=4.480704473, AK=8.886909491, AL=3.604718879, AM=3.108791699, AN=1.087926189, AO=2.116020643, AP=2.842050592, AQ=1.676342056, AR=8.1869924, AS=7.123403639  fmt #,##0.0
```
