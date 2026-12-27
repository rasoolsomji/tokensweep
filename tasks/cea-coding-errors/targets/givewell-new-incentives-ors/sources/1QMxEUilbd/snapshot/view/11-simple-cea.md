# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AV="Nigeria"
[3] F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna - cohort 17" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kaduna" | AH="Kogi" | AI="Kwara" | AJ="Lagos" | AK="Nasarawa" | AL="Niger" | AM="Niger - cohorts 32 & 36" | AN="Niger - cohort 34" | AO="Ogun" | AP="Ondo" | AQ="Osun" | AR="Oyo" | AS="Plateau" | AT="Rivers" | AU="Taraba" | AV="Yobe"
[4] A="Simple CEA"
    I:AV  ='Main CEA'!I242   <- as written in I4  fmt #,##0.0
        values: I=21.39114891, J=10.77619826, K=19.52561827, L=9.693123654, M=13.30715077, N=17.80064461, O=31.36997896, P=41.54799237, Q=32.68178926, R=1.785172416, S=4.131099056, T=1.658439343, U=1.878061499, V=2.678268296, W=3.14602545, X=5.132451214, Y=1.471267389, Z=2.212361064, AA=1.056305042, AB=1.612482185, AC=1.242582399, AD=1.066346268, AE=1.465675873, AF=1.188054144, AG=5.48021291, AH=2.169610875, AI=2.088129924, AJ=1.135485463, AK=3.43473097, AL=7.815409297, AM=9.477277401, AN=5.541521515, AO=2.568215017, AP=2.36596712, AQ=1.17499937, AR=1.775570235, AS=2.325215401, AT=1.607487976, AU=6.646152192, AV=11.50633892
[6] C="Grant"
[7] E="Grant size" | F="$" | G="input"
    H:AV  =Inputs!H8   <- as written in H7  fmt "$"#,##0
        values: H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[9] C="Under-five mortality benefits"
[10] E="Cost per child reached" | F="$" | G="input"
    H:AV  ='Main CEA'!H16   <- as written in H10  fmt "$"#,##0.00
        values: H=18.21258998, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[11] E="Number of children reached" | F="#" | G="calc" | H="-"
    I:AV  =IF(I7="-",$H7/$H10,I7/$H10)   <- as written in I11  fmt #,##0
        values: I=54907.07257, J=54907.07257, K=54907.07257, L=54907.07257, M=54907.07257, N=54907.07257, O=54907.07257, P=54907.07257, Q=54907.07257, R=54907.07257, S=54907.07257, T=54907.07257, U=54907.07257, V=54907.07257, W=54907.07257, X=54907.07257, Y=54907.07257, Z=54907.07257, AA=54907.07257, AB=54907.07257, AC=54907.07257, AD=54907.07257, AE=54907.07257, AF=54907.07257, AG=54907.07257, AH=54907.07257, AI=54907.07257, AJ=54907.07257, AK=54907.07257, AL=54907.07257, AM=54907.07257, AN=54907.07257, AO=54907.07257, AP=54907.07257, AQ=54907.07257, AR=54907.07257, AS=54907.07257, AT=54907.07257, AU=54907.07257, AV=54907.07257
[12] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-"
    I:AV  =1-('Main CEA'!I36/'Main CEA'!I21)   <- as written in I12  fmt 0%
        values: I=0.8195482876, J=0.8806398951, K=0.8600309078, L=0.8432239898, M=0.8414601364, N=0.8125768669, O=0.7108392952, P=0.684645401, Q=0.798099564, R=0.9654702218, S=0.9504475718, T=0.955289115, U=0.9447523945, V=0.9359100218, W=0.9361208014, X=0.842018158, Y=0.9774966612, Z=0.9404530252, AA=0.9973173599, AB=0.9708876685, AC=0.9844147052, AD=0.9914292707, AE=0.9741664409, AF=0.9807768063, AG=0.9041547442, AH=0.9448624122, AI=0.8973374562, AJ=0.9767047055, AK=0.9109429973, AL=0.8432367845, AM=0.8119226038, AN=0.8954276613, AO=0.8868399694, AP=0.916268212, AQ=0.9683406765, AR=0.9149409507, AS=0.9381921451, AT=0.9688267323, AU=0.9055511509, AV=0.8543881023
[13] E="Number of additional children vaccinated as a result of the program" | F="%" | G="calc" | H="-"
    I:AV  =I11*(1-I12)   <- as written in I13  fmt #,##0
        values: I=9908.075267, J=6553.713942, K=7685.293101, L=8608.111767, M=8704.959796, N=10290.85557, O=15876.9678, P=17315.19785, Q=11085.76189, R=1895.929035, S=2720.77877, T=2454.943809, U=3033.484285, V=3518.993086, W=3507.419791, X=8674.320463, Y=1235.592456, Z=3269.550069, AA=147.2959157, AB=1598.472899, AC=855.7429116, AD=470.5936534, AE=1418.445106, AF=1055.489291, AG=5262.582415, AH=3027.443537, AI=5636.899745, AJ=1279.076424, AK=4889.859312, AL=8607.409249, AM=10326.77924, AN=5741.76099, AO=6213.286012, AP=4597.467363, AQ=1738.320771, AR=4670.343393, AS=3393.688374, AT=1711.63287, AU=5185.90981, AV=7995.123035
[14] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input"
    H:AV  ='Main CEA'!H46   <- as written in H14
        values: H=-, I=0.06141867571, J=0.04584458832, K=0.06894245848, L=0.03134431609, M=0.0441761802, N=0.0472812226, O=0.05472652662, P=0.06820730259, Q=0.08265234581, R=0.0185306297, S=0.04279406002, T=0.01168287364, U=0.01219568621, V=0.01873395485, W=0.02304112567, X=0.01766693343, Y=0.01498952944, Z=0.01508776985, AA=0.02430293776, AB=0.01641683416, AC=0.01353706977, AD=0.009411495285, AE=0.01450321761, AF=0.009520085838, AG=0.03134431609, AH=0.0143892426, AI=0.008122049955, AJ=0.007005085826, AK=0.01852132171, AL=0.02734133957, AM=0.02734133957, AN=0.02734133957, AO=0.0103832403, AP=0.01231505271, AQ=0.006328667153, AR=0.007931936189, AS=0.01490130145, AT=0.0152340541, AU=0.04542689094, AV=0.03991230417
[15] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input"
    H:AV  ='Main CEA'!H43   <- as written in H15
        values: H=-, I=0.5297500493, J=0.5259788026, K=0.5546799159, L=0.5366448134, M=0.5224691484, N=0.5440511737, O=0.5486883724, P=0.5340718418, Q=0.5457538253, R=0.4989883738, S=0.5219112154, T=0.5335668346, U=0.5401329882, V=0.5268541666, W=0.5149856065, X=0.5250810138, Y=0.5403038427, Z=0.5322039903, AA=0.5344068257, AB=0.53352464, AC=0.5352485044, AD=0.5441281974, AE=0.5336219792, AF=0.5332924117, AG=0.5366448134, AH=0.567741838, AI=0.5416180347, AJ=0.530468257, AK=0.5365166068, AL=0.5271761883, AM=0.5271761883, AN=0.5271761883, AO=0.5306674223, AP=0.5263080479, AQ=0.539199412, AR=0.5430971388, AS=0.5294032625, AT=0.5326533391, AU=0.519011445, AV=0.5581661063
[16] E="Number of deaths averted before age five" | F="#" | G="calc" | H="-"
    I:AV  =I13*I14*I15   <- as written in I16  fmt #,##0
        values: I=322.3745515, J=158.0315503, K=293.893271, L=144.7950222, M=200.9164894, N=264.715842, O=476.7505538, P=630.7510964, Q=500.054706, R=17.53083823, S=60.76777727, T=15.30312277, U=19.98244808, V=34.73268053, W=41.61851039, X=80.4679524, Y=10.00694018, Z=26.25373937, AA=1.913028656, AB=14.00068131, AC=6.200453289, AD=2.409938318, AE=10.97768099, AF=5.358708088, AG=88.52066032, AH=24.73232166, AI=24.79699669, AJ=4.75301687, AK=48.59051574, AL=124.064642, AM=148.8471308, AN=82.76003862, AO=34.23550023, AP=29.79853691, AQ=5.931869451, AR=20.11896061, AS=26.77212071, AT=13.8889932, AU=122.2685913, AV=178.1129158
[18] C="Initial cost-effectiveness estimate"
[19] E="Cost per under-five death averted (before adjustments)" | F="$" | G="calc" | H="-"
    I:AV  =IF(I7="-",$H7/I16,I7/I16)   <- as written in I19  fmt "$"#,##0
        values: I=3101.981826, J=6327.850346, K=3402.595768, L=6906.314766, M=4977.19228, N=3777.635643, O=2097.53296, P=1585.411434, Q=1999.7812, R=57042.33802, S=16456.08981, T=65346.13979, U=50043.91834, V=28791.32807, W=24027.77011, X=12427.30764, Y=99930.64632, Z=38089.81212, AA=522731.3227, AB=71425.09555, AC=161278.5313, AD=414948.3796, AE=91093.92057, AF=186612.143, AG=11296.79779, AH=40432.92069, AI=40327.46435, AJ=210392.689, AK=20580.14789, AL=8060.314233, AM=6718.302159, AN=12083.12631, AO=29209.44614, AP=33558.69461, AQ=168580.9184, AR=49704.35697, AS=37352.28937, AT=71999.45924, AU=8178.715311, AV=5614.415976
[20] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input"
    H:AV  ='Main CEA'!H$124   <- as written in H20  fmt 0
        values: H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[21] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AV  =IF(I7="-",((I16*$H20)/$H7)/'Main CEA'!$H$177,((I16*$H20)/I7)/'Main CEA'!$H$177)   <- as written in I21  fmt #,##0.0
        values: I=11.17045789, J=5.4758813, K=10.18356565, L=5.017228225, M=6.961868344, N=9.172551471, O=16.51967242, P=21.85587706, Q=17.32717428, R=0.6074533159, S=2.105637353, T=0.5302617338, U=0.6924029638, V=1.20350674, W=1.442104582, X=2.788259402, Y=0.3467460549, Z=0.9097067023, AA=0.06628750922, AB=0.4851314109, AC=0.2148491625, AD=0.08350570596, AE=0.380382765, AF=0.1856822221, AG=3.067290219, AH=0.8569887307, AI=0.8592297565, AJ=0.1646946838, AK=1.683688454, AL=4.298908997, AM=5.157636045, AN=2.867681467, AO=1.186279165, AP=1.032535913, AQ=0.2055425828, AR=0.697133199, AS=0.9276689049, AT=0.4812613559, AU=4.23667484, AV=6.171711808
[23] C="Adjustments for other benefits"
[24] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-"
    I:AV  =SUM('Main CEA'!I167:I169)/'Main CEA'!I166   <- as written in I24  fmt 0%
        values: I=0.185443043, J=0.1733344986, K=0.1707986788, L=0.1717621275, M=0.1653337603, N=0.2060277659, O=0.2019725715, P=0.2023419447, Q=0.1706888767, R=0.1983608491, S=0.1644501987, T=0.2936409765, U=0.2771253371, V=0.2402515568, W=0.2698156607, X=0.3094580242, Y=0.3384170713, Z=0.2516822661, AA=0.2148720528, AB=0.2039416287, AC=0.2400161314, AD=0.3536543878, AE=0.2231261005, AF=0.3110352844, AG=0.1717621275, AH=0.2753179401, AI=0.4542131601, AJ=0.3457325613, AK=0.2700285991, AL=0.2459963495, AM=0.2459963495, AN=0.2459963495, AO=0.37590025, AP=0.3130511839, AQ=0.3939741768, AR=0.3447110521, AS=0.336474808, AT=0.2251429862, AU=0.1694004463, AV=0.2355892333
[25] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AV  ='Main CEA'!I170/SUM('Main CEA'!I166:I169)   <- as written in I25  fmt 0%
        values: I=0.279035533, J=0.2811783914, K=0.2812980019, L=0.2815884354, M=0.2837563231, N=0.2757971427, O=0.2764268078, P=0.2767291357, Q=0.2820378272, R=0.2739848026, S=0.2818291278, T=0.257967179, U=0.2622678987, V=0.2666130958, W=0.2648837693, X=0.260188926, Y=0.2510972591, Z=0.267070094, AA=0.2729043907, AB=0.2715000807, AC=0.2658885442, AD=0.2495444164, AE=0.2729562135, AF=0.2561184778, AG=0.2815884354, AH=0.2641379728, AI=0.237307399, AJ=0.2555960225, AK=0.2655241076, AL=0.2682586321, AM=0.2682586321, AN=0.2682586321, AO=0.2478292643, AP=0.257129457, AQ=0.2436979281, AR=0.2506997351, AS=0.2559021821, AT=0.2693757304, AU=0.2813066372, AV=0.2707099847
[26] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AV  ='Main CEA'!I171/SUM('Main CEA'!I166:I170)   <- as written in I26  fmt 0%
        values: I=0.04351902981, J=0.08954225187, K=0.04824821412, L=0.09782764278, M=0.07077090555, N=0.05222571491, O=0.0290818197, P=0.02196941417, Q=0.02834284278, R=0.7947832694, S=0.2345194415, T=0.8541617539, U=0.6603428898, V=0.3898622647, W=0.3182185022, X=0.1601965162, Y=1.269461149, Z=0.5108781736, AA=7.190439825, AB=0.9925039972, AC=2.185531212, AD=5.218405669, AE=1.244537402, AF=2.410450257, AG=0.1600186404, AH=0.5334889466, AI=0.4767585534, AJ=2.648653884, AK=0.2723753654, AL=0.1085002239, AM=0.09043534372, AN=0.1626514639, AO=0.3618965674, AP=0.4324607114, AQ=2.068435743, AR=0.6286597932, AS=0.4733734449, AT=0.9848169704, AU=0.1161106398, AV=0.07606542337
[28] C="Percentage of program impact coming from different benefits"
[29] E="Mortalities averted before age five" | F="%" | G="input" | H="-"
    I:AV  =1-SUM(I30:I32)   <- as written in I29  fmt 0%
        values: I=0.6320280085, J=0.6105545586, K=0.6359214823, L=0.6065656342, M=0.6242671952, N=0.6176638117, O=0.6333731081, P=0.6374341611, Q=0.6479175427, R=0.3649523195, S=0.5426889902, T=0.3314128226, U=0.3736088495, V=0.4580094949, W=0.472303646, X=0.5223254688, Y=0.2631447486, Z=0.4173263557, AA=0.07895260247, AB=0.327852859, AC=0.1999840368, AD=0.09507393207, AE=0.2861465106, AF=0.1780505404, AG=0.5740463965, AH=0.4044887098, AI=0.3763438509, AJ=0.1622029096, AK=0.4889909534, AL=0.570873151, AM=0.5803306169, AN=0.5442843667, AO=0.4276748962, AP=0.4229174669, AQ=0.1879807281, AR=0.3650796225, AS=0.4043622179, AT=0.3239683371, AU=0.5979659032, AV=0.591889677
[30] E="Mortalities averted after age five" | F="%" | G="input" | H="-"
    I:AV  =I24/((1+I24)*(1+I25)*(1+I26))   <- as written in I30  fmt 0%
        values: I=0.1172051972, J=0.1058301683, K=0.108614549, L=0.1041850038, M=0.1032124428, N=0.1272558952, O=0.1279239954, P=0.1289796678, Q=0.1105923176, R=0.07239225197, S=0.08924531227, T=0.09731638485, U=0.1035364784, V=0.1100374942, W=0.1274349203, X=0.1616378076, Y=0.08905267515, Z=0.1050336429, AA=0.01696470777, AB=0.06686284606, AC=0.04799939486, AD=0.03362331324, AE=0.0638467551, AF=0.05538000045, AG=0.09859943035, AH=0.1113629984, AI=0.1709403298, AJ=0.05607882739, AK=0.1320415421, AL=0.1404327112, AM=0.1427592133, AN=0.1338919673, AO=0.1607631004, AP=0.1323948137, AQ=0.07405955263, AR=0.1258469808, AS=0.1360576996, AT=0.07293919885, AU=0.1012956909, AV=0.1394428352
[31] E="Developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AV  =I25/((1+I25)*(1+I26))   <- as written in I31  fmt 0%
        values: I=0.2090626868, J=0.2014319051, K=0.2094364979, L=0.2001391602, M=0.2064269472, N=0.2054467267, O=0.2104429281, P=0.2120890365, Q=0.2139284729, R=0.1198257661, S=0.1780974933, T=0.1105980642, U=0.1251399025, V=0.1514487663, W=0.1588610121, X=0.1779596703, Y=0.08843580776, Z=0.1395067339, AA=0.02617625511, AB=0.1071653458, AC=0.06593595363, AD=0.03211567897, AE=0.09553283657, AF=0.05978587479, AG=0.189409286, AH=0.1362560245, AI=0.1298745854, AJ=0.05579194377, AK=0.1648990992, AL=0.1908139376, AM=0.1939750887, AN=0.1819266557, AO=0.1458321558, AP=0.1427871452, AQ=0.06385867351, AR=0.1230751694, AS=0.1382946362, AT=0.1069172574, AU=0.1967069276, AV=0.1979790132
[32] E="Consumption benefits" | F="%" | G="input" | H="-"
    I:AV  =I26/(1+I26)   <- as written in I32  fmt 0%
        values: I=0.04170410751, J=0.08218336803, K=0.04602747085, L=0.08911020179, M=0.06609341473, N=0.04963356642, O=0.02825996839, P=0.02149713471, Q=0.02756166679, R=0.4428296625, S=0.1899682043, T=0.4606727283, U=0.3977147695, V=0.2805042447, W=0.2414004216, X=0.1380770533, Y=0.5593667685, Z=0.3381332675, AA=0.8779064346, AB=0.4981189491, AC=0.6860806147, AD=0.8391870757, AE=0.5544738977, AF=0.7067835844, AG=0.1379448871, AH=0.3478922673, AI=0.3228412338, AJ=0.7259263192, AK=0.2140684053, AL=0.09788020022, AM=0.08293508115, AN=0.1398970104, AO=0.2657298477, AP=0.3019005743, AQ=0.6741010457, AR=0.3859982274, AS=0.3212854463, AT=0.4961752066, AU=0.1040314783, AV=0.07068847462
[34] C="Additional adjustments"
[35] E="Adjustment for additional program benefits and downsides" | F="%" | G="input"
    H:AV  ='Main CEA'!H228   <- as written in H35  fmt 0%
        values: H=-, I=0.503, J=0.503, K=0.503, L=0.503, M=0.503, N=0.503, O=0.503, P=0.503, Q=0.503, R=0.3096666667, S=0.3096666667, T=0.3096666667, U=0.3096666667, V=0.3096666667, W=0.3096666667, X=0.3096666667, Y=0.3096666667, Z=0.3096666667, AA=0.3096666667, AB=0.3096666667, AC=0.3096666667, AD=0.3096666667, AE=0.3096666667, AF=0.3096666667, AG=0.3096666667, AH=0.3096666667, AI=0.3096666667, AJ=0.3096666667, AK=0.3096666667, AL=0.353, AM=0.393, AN=0.353, AO=0.3096666667, AP=0.3096666667, AQ=0.3096666667, AR=0.3096666667, AS=0.3096666667, AT=0.3096666667, AU=0.183, AV=0.393
[36] E="Adjustment for grantee-level factors" | F="%" | G="input"
    H:AV  ='Main CEA'!H208   <- as written in H36  fmt 0%
        values: H=-0.07, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[37] E="Adjustment for leverage" | F="%" | G="input"
    H:AV  =LeverageFunging!H95   <- as written in H37  fmt 0%
        values: H=-, I=-0.04022167544, J=-0.05242801868, K=-0.03443258082, L=-0.07466676801, M=-0.05600373459, N=-0.04971861181, O=-0.04367483416, P=-0.03623264719, Q=-0.02974151265, R=-0.09378837618, S=-0.05773835188, T=-0.1263351773, U=-0.1347732508, V=-0.1102676417, W=-0.09458363651, X=-0.1337972564, Y=-0.07720797194, Z=-0.1234997643, AA=-0.01444538669, AB=-0.08894644109, AC=-0.06558562991, AD=-0.04411589432, AE=-0.08785851829, AF=-0.0833355912, AG=-0.08109512611, AH=-0.1176551828, AI=-0.2032916516, AJ=-0.1037240037, AK=-0.1169335603, AL=-0.09110044832, AM=-0.08995039192, AN=-0.08685738632, AO=-0.1844386435, AP=-0.1550503779, AQ=-0.1309016604, AR=-0.2013837202, AS=-0.1218016717, AT=-0.0948715317, AU=-0.06671999331, AV=-0.05935723393
[38] E="Adjustment for funging" | F="%" | G="input"
    H:AV  =LeverageFunging!H96   <- as written in H38  fmt 0%
        values: H=-, I=-0.09389867936, J=-0.08797655412, K=-0.0932661703, L=-0.08696315673, M=-0.09033051804, N=-0.09273859768, O=-0.09586556005, P=-0.09685496419, Q=-0.09596772173, R=-0.02565017894, S=-0.06810488729, T=-0.02265437973, U=-0.03322483913, V=-0.05290414766, W=-0.05946956659, X=-0.07681726163, Y=-0.0060839355, Z=-0.04322840121, AA=0.04739795424, AB=-0.01636726743, AC=0.01519095322, AD=0.04089708573, AE=-0.006905434369, AF=0.01866692203, AG=-0.07683945196, AH=-0.04158989332, AI=-0.04579588949, AJ=0.02188093191, AK=-0.06405853317, AL=-0.08409253229, AM=-0.08690844739, AN=-0.07726396994, AO=-0.05538472623, AP=-0.04931176572, AQ=0.0131796182, AR=-0.03519201271, AS=-0.0460571017, AT=-0.01669361618, AU=-0.08066322593, AV=-0.08884161115
[40] C="Final cost-effectiveness estimate"
[41] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AV  =I21/I29*(1+I35)*(1+$H36)*(1+SUM(I37:I38))   <- as written in I41  fmt #,##0.0
        values: I=21.39114891, J=10.77619826, K=19.52561827, L=9.693123654, M=13.30715077, N=17.80064461, O=31.36997896, P=41.54799237, Q=32.68178926, R=1.785172416, S=4.131099056, T=1.658439343, U=1.878061499, V=2.678268296, W=3.14602545, X=5.132451214, Y=1.471267389, Z=2.212361064, AA=1.056305042, AB=1.612482185, AC=1.242582399, AD=1.066346268, AE=1.465675873, AF=1.188054144, AG=5.48021291, AH=2.169610875, AI=2.088129924, AJ=1.135485463, AK=3.43473097, AL=7.815409297, AM=9.477277401, AN=5.541521515, AO=2.568215017, AP=2.36596712, AQ=1.17499937, AR=1.775570235, AS=2.325215401, AT=1.607487976, AU=6.646152192, AV=11.50633892
[42] E="Final cost per life saved" | F="$" | G="calc" | H="-"
    I:AV  =I19*('Main CEA'!I48/SUM('Main CEA'!I48,'Main CEA'!I61,'Main CEA'!I74,'Main CEA'!I87))/(1+'Main CEA'!I256)   <- as written in I42  fmt "$"#,##0
        values: I=2476.762174, J=5139.088847, K=2757.371727, L=5814.446935, M=4154.571315, N=2982.369282, O=1649.66989, P=1250.609689, Q=1610.063805, R=51796.33385, S=15786.23717, T=54802.73397, U=44113.81628, V=26163.27251, W=21087.14504, X=11125.37779, Y=73936.22982, Z=34771.15257, AA=418778.4715, AB=63725.64802, AC=131038.3278, AD=290338.3512, AE=79669.18942, AF=143225.3239, AG=11224.84399, AH=35267.19415, AI=32976.53626, AJ=162001.8878, AK=18921.98671, AL=7168.186466, AM=5774.126811, AN=10603.4149, AO=25310.21547, AP=29629.22886, AQ=122878.9288, AR=44200.38737, AS=31555.54835, AT=62971.47047, AU=9207.600182, AV=4722.423979
[44] A="25th percentile values (from sensitivity analysis)"
[46] C="Under-five mortality benefits"
[47] E="Cost per child reached" | F="$" | G="input" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!F27   <- as written in I47  (pattern 1 of 10 in this row)  fmt "$"#,##0.00
        values: I=14.57007199
    J  ='Sensitivity analysis'!I27   <- as written in J47  (pattern 2 of 10 in this row)  fmt "$"#,##0.00
        values: J=14.57007199
    K,AL,AU  ='Sensitivity analysis'!L27   <- as written in K47  (pattern 3 of 10 in this row)  fmt "$"#,##0.00
        values: K=14.57007199, AL=14.57007199, AU=14.57007199
    L,AG,AM,AV  ='Sensitivity analysis'!O27   <- as written in L47  (pattern 4 of 10 in this row)  fmt "$"#,##0.00
        values: L=14.57007199, AG=14.57007199, AM=14.57007199, AV=14.57007199
    M,AN  ='Sensitivity analysis'!R27   <- as written in M47  (pattern 5 of 10 in this row)  fmt "$"#,##0.00
        values: M=14.57007199, AN=14.57007199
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
[48] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!F28   <- as written in I48  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.6966160445
    J  ='Sensitivity analysis'!I28   <- as written in J48  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.7925759056
    K,AL,AU  ='Sensitivity analysis'!L28   <- as written in K48  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.7740278171, AL=0.7589131061, AU=0.8149960358
    L,AG,AM,AV  ='Sensitivity analysis'!O28   <- as written in L48  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.7589015909, AG=0.8137392698, AM=0.7307303434, AV=0.7689492921
    M,AN  ='Sensitivity analysis'!R28   <- as written in M48  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.7573141228, AN=0.8058848952
    N  ='Sensitivity analysis'!U28   <- as written in N48  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.6906903369
    O  ='Sensitivity analysis'!X28   <- as written in O48  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.4975875066
    P  ='Sensitivity analysis'!AA28   <- as written in P48  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.4107872406
    Q  ='Sensitivity analysis'!AD28   <- as written in Q48  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.6384796512
    S  ='Sensitivity analysis'!AG28   <- as written in S48  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.9029251932
[49] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!F29   <- as written in I49  (pattern 1 of 10 in this row)  fmt 0.00%
        values: I=0.03685120543
    J  ='Sensitivity analysis'!I29   <- as written in J49  (pattern 2 of 10 in this row)  fmt 0.00%
        values: J=0.02750675299
    K,AL,AU  ='Sensitivity analysis'!L29   <- as written in K49  (pattern 3 of 10 in this row)  fmt 0.00%
        values: K=0.04136547509, AL=0.01640480374, AU=0.02725613456
    L,AG,AM,AV  ='Sensitivity analysis'!O29   <- as written in L49  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.01880658965, AG=0.01880658965, AM=0.01640480374, AV=0.0239473825
    M,AN  ='Sensitivity analysis'!R29   <- as written in M49  (pattern 5 of 10 in this row)  fmt 0.00%
        values: M=0.02650570812, AN=0.01640480374
    N  ='Sensitivity analysis'!U29   <- as written in N49  (pattern 6 of 10 in this row)  fmt 0.00%
        values: N=0.02836873356
    O  ='Sensitivity analysis'!X29   <- as written in O49  (pattern 7 of 10 in this row)  fmt 0.00%
        values: O=0.03283591597
    P  ='Sensitivity analysis'!AA29   <- as written in P49  (pattern 8 of 10 in this row)  fmt 0.00%
        values: P=0.04092438155
    Q  ='Sensitivity analysis'!AD29   <- as written in Q49  (pattern 9 of 10 in this row)  fmt 0.00%
        values: Q=0.04959140748
    S  ='Sensitivity analysis'!AG29   <- as written in S49  (pattern 10 of 10 in this row)  fmt 0.00%
        values: S=0.02567643601
[50] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!F30   <- as written in I50  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.3708250345
    J  ='Sensitivity analysis'!I30   <- as written in J50  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.3681851618
    K,AL,AU  ='Sensitivity analysis'!L30   <- as written in K50  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.3882759411, AL=0.3690233318, AU=0.3633080115
    L,AG,AM,AV  ='Sensitivity analysis'!O30   <- as written in L50  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.3756513694, AG=0.3756513694, AM=0.3690233318, AV=0.3907162744
    M,AN  ='Sensitivity analysis'!R30   <- as written in M50  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.3657284039, AN=0.3690233318
    N  ='Sensitivity analysis'!U30   <- as written in N50  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.3808358216
    O  ='Sensitivity analysis'!X30   <- as written in O50  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.3840818607
    P  ='Sensitivity analysis'!AA30   <- as written in P50  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.3738502893
    Q  ='Sensitivity analysis'!AD30   <- as written in Q50  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.3820276777
    S  ='Sensitivity analysis'!AG30   <- as written in S50  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.3653378508
[51]
    I  ='Sensitivity analysis'!F31   <- as written in I51  (pattern 1 of 8 in this row)  fmt #,##0.0
        values: I=
    J  ='Sensitivity analysis'!I31   <- as written in J51  (pattern 2 of 8 in this row)  fmt #,##0.0
        values: J=
    K  ='Sensitivity analysis'!L31   <- as written in K51  (pattern 3 of 8 in this row)  fmt #,##0.0
        values: K=
    M  ='Sensitivity analysis'!R31   <- as written in M51  (pattern 4 of 8 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!U31   <- as written in N51  (pattern 5 of 8 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!X31   <- as written in O51  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AA31   <- as written in P51  (pattern 7 of 8 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AD31   <- as written in Q51  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=
    L  EMPTY (no value, no formula)
[52] C="Adjustments for other benefits"
    I  ='Sensitivity analysis'!F32   <- as written in I52  (pattern 1 of 8 in this row)  fmt #,##0.0
        values: I=
    J  ='Sensitivity analysis'!I32   <- as written in J52  (pattern 2 of 8 in this row)  fmt #,##0.0
        values: J=
    K  ='Sensitivity analysis'!L32   <- as written in K52  (pattern 3 of 8 in this row)  fmt #,##0.0
        values: K=
    M  ='Sensitivity analysis'!R32   <- as written in M52  (pattern 4 of 8 in this row)  fmt #,##0.0
        values: M=
    N  ='Sensitivity analysis'!U32   <- as written in N52  (pattern 5 of 8 in this row)  fmt #,##0.0
        values: N=
    O  ='Sensitivity analysis'!X32   <- as written in O52  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: O=
    P  ='Sensitivity analysis'!AA32   <- as written in P52  (pattern 7 of 8 in this row)  fmt #,##0.0
        values: P=
    Q  ='Sensitivity analysis'!AD32   <- as written in Q52  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=
    L  EMPTY (no value, no formula)
[53] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!F33   <- as written in I53  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.06490506506
    J  ='Sensitivity analysis'!I33   <- as written in J53  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.06066707451
    K,AL,AU  ='Sensitivity analysis'!L33   <- as written in K53  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.05977953757, AL=0.08609872233, AU=0.05929015621
    L,AG,AM,AV  ='Sensitivity analysis'!O33   <- as written in L53  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.06011674462, AG=0.06011674462, AM=0.08609872233, AV=0.08245623166
    M,AN  ='Sensitivity analysis'!R33   <- as written in M53  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.05786681611, AN=0.08609872233
    N  ='Sensitivity analysis'!U33   <- as written in N53  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.07210971806
    O  ='Sensitivity analysis'!X33   <- as written in O53  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.07069040002
    P  ='Sensitivity analysis'!AA33   <- as written in P53  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.07081968064
    Q  ='Sensitivity analysis'!AD33   <- as written in Q53  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.05974110686
    S  ='Sensitivity analysis'!AG33   <- as written in S53  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.05755756955
[54] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!F34   <- as written in I54  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.05580710659
    J  ='Sensitivity analysis'!I34   <- as written in J54  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.05623567827
    K,AL,AU  ='Sensitivity analysis'!L34   <- as written in K54  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.05625960037, AL=0.05365172641, AU=0.05626132744
    L,AG,AM,AV  ='Sensitivity analysis'!O34   <- as written in L54  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.05631768709, AG=0.05631768709, AM=0.05365172641, AV=0.05414199693
    M,AN  ='Sensitivity analysis'!R34   <- as written in M54  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.05675126461, AN=0.05365172641
    N  ='Sensitivity analysis'!U34   <- as written in N54  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.05515942854
    O  ='Sensitivity analysis'!X34   <- as written in O54  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.05528536157
    P  ='Sensitivity analysis'!AA34   <- as written in P54  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.05534582715
    Q  ='Sensitivity analysis'!AD34   <- as written in Q54  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.05640756543
    S  ='Sensitivity analysis'!AG34   <- as written in S54  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.05636582555
[55] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!F35   <- as written in I55  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.0217595149
    J  ='Sensitivity analysis'!I35   <- as written in J55  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.04477112594
    K,AL,AU  ='Sensitivity analysis'!L35   <- as written in K55  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.02412410706, AL=0.05425011193, AU=0.05805531989
    L,AG,AM,AV  ='Sensitivity analysis'!O35   <- as written in L55  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.04891382139, AG=0.08000932019, AM=0.04521767186, AV=0.03803271169
    M,AN  ='Sensitivity analysis'!R35   <- as written in M55  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.03538545277, AN=0.08132573194
    N  ='Sensitivity analysis'!U35   <- as written in N55  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.02611285745
    O  ='Sensitivity analysis'!X35   <- as written in O55  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.01454090985
    P  ='Sensitivity analysis'!AA35   <- as written in P55  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.01098470708
    Q  ='Sensitivity analysis'!AD35   <- as written in Q55  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.01417142139
    S  ='Sensitivity analysis'!AG35   <- as written in S55  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.1172597207
[56] R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!F36   <- as written in I56  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=
    J  ='Sensitivity analysis'!I36   <- as written in J56  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=
    K,AL,AU  ='Sensitivity analysis'!L36   <- as written in K56  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=, AU=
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
    AG,AV  ='Sensitivity analysis'!AJ36   <- as written in AG56  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=, AV=
    L,AM:AN  EMPTY (no value, no formula)
[57] C="Additional adjustments" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!F37   <- as written in I57  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=
    J  ='Sensitivity analysis'!I37   <- as written in J57  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=
    K,AL,AU  ='Sensitivity analysis'!L37   <- as written in K57  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=, AU=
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
    AG,AV  ='Sensitivity analysis'!AJ37   <- as written in AG57  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=, AV=
    L,AM:AN  EMPTY (no value, no formula)
[58] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!F38   <- as written in I58  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.22635
    J  ='Sensitivity analysis'!I38   <- as written in J58  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.22635
    K,AL,AU  ='Sensitivity analysis'!L38   <- as written in K58  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.22635, AL=0.15885, AU=0.08235
    L,AG,AM,AV  ='Sensitivity analysis'!O38   <- as written in L58  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.22635, AG=0.13935, AM=0.17685, AV=0.17685
    M,AN  ='Sensitivity analysis'!R38   <- as written in M58  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.22635, AN=0.13935
    N  ='Sensitivity analysis'!U38   <- as written in N58  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.22635
    O  ='Sensitivity analysis'!X38   <- as written in O58  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.22635
    P  ='Sensitivity analysis'!AA38   <- as written in P58  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.22635
    Q  ='Sensitivity analysis'!AD38   <- as written in Q58  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.22635
    S  ='Sensitivity analysis'!AG38   <- as written in S58  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.13935
[59] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!F39   <- as written in I59  (pattern 1 of 10 in this row)  fmt 0%
        values: I=-0.1295
    J  ='Sensitivity analysis'!I39   <- as written in J59  (pattern 2 of 10 in this row)  fmt 0%
        values: J=-0.1295
    K,AL,AU  ='Sensitivity analysis'!L39   <- as written in K59  (pattern 3 of 10 in this row)  fmt 0%
        values: K=-0.1295, AL=-0.1295, AU=-0.1295
    L,AG,AM,AV  ='Sensitivity analysis'!O39   <- as written in L59  (pattern 4 of 10 in this row)  fmt 0%
        values: L=-0.1295, AG=-0.1295, AM=-0.1295, AV=-0.1295
    M,AN  ='Sensitivity analysis'!R39   <- as written in M59  (pattern 5 of 10 in this row)  fmt 0%
        values: M=-0.1295, AN=-0.1295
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
[60] E="Adjustment for funging" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!F40   <- as written in I60  (pattern 1 of 10 in this row)  fmt 0%
        values: I=-0.1690176229
    J  ='Sensitivity analysis'!I40   <- as written in J60  (pattern 2 of 10 in this row)  fmt 0%
        values: J=-0.1715542805
    K,AL,AU  ='Sensitivity analysis'!L40   <- as written in K60  (pattern 3 of 10 in this row)  fmt 0%
        values: K=-0.1678791065, AL=-0.1471619315, AU=-0.1451938067
    L,AG,AM,AV  ='Sensitivity analysis'!O40   <- as written in L60  (pattern 4 of 10 in this row)  fmt 0%
        values: L=-0.1652299978, AG=-0.1498369313, AM=-0.1520897829, AV=-0.1643569806
    M,AN  ='Sensitivity analysis'!R40   <- as written in M60  (pattern 5 of 10 in this row)  fmt 0%
        values: M=-0.1716279843, AN=-0.1352119474
    N  ='Sensitivity analysis'!U40   <- as written in N60  (pattern 6 of 10 in this row)  fmt 0%
        values: N=-0.1669294758
    O  ='Sensitivity analysis'!X40   <- as written in O60  (pattern 7 of 10 in this row)  fmt 0%
        values: O=-0.1677647301
    P  ='Sensitivity analysis'!AA40   <- as written in P60  (pattern 8 of 10 in this row)  fmt 0%
        values: P=-0.1791816837
    Q  ='Sensitivity analysis'!AD40   <- as written in Q60  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=-0.167943513
    S  ='Sensitivity analysis'!AG40   <- as written in S60  (pattern 10 of 10 in this row)  fmt 0%
        values: S=-0.149830752
[62] A="75th percentile values (from sensitivity analysis)"
[64] C="Under-five mortality benefits"
[65] E="Cost per child reached" | F="$" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!H27   <- as written in I65  (pattern 1 of 10 in this row)  fmt "$"#,##0.00
        values: I=21.85510798
    J  ='Sensitivity analysis'!K27   <- as written in J65  (pattern 2 of 10 in this row)  fmt "$"#,##0.00
        values: J=21.85510798
    K,AL,AU  ='Sensitivity analysis'!N27   <- as written in K65  (pattern 3 of 10 in this row)  fmt "$"#,##0.00
        values: K=21.85510798, AL=21.85510798, AU=21.85510798
    L,AG,AM,AV  ='Sensitivity analysis'!Q27   <- as written in L65  (pattern 4 of 10 in this row)  fmt "$"#,##0.00
        values: L=21.85510798, AG=21.85510798, AM=21.85510798, AV=21.85510798
    M,AN  ='Sensitivity analysis'!T27   <- as written in M65  (pattern 5 of 10 in this row)  fmt "$"#,##0.00
        values: M=21.85510798, AN=21.85510798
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
[66] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!H28   <- as written in I66  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.9424805308
    J  ='Sensitivity analysis'!K28   <- as written in J66  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.9687038846
    K,AL,AU  ='Sensitivity analysis'!N28   <- as written in K66  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.989035544, AL=0.927560463, AU=0.996106266
    L,AG,AM,AV  ='Sensitivity analysis'!Q28   <- as written in L66  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.9697075883, AG=0.9945702186, AM=0.8931148642, AV=0.9825463176
    M,AN  ='Sensitivity analysis'!T28   <- as written in M66  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.9676791569, AN=0.9849704274
    N  ='Sensitivity analysis'!W28   <- as written in N66  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.9750922403
    O  ='Sensitivity analysis'!Z28   <- as written in O66  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.9596330485
    P  ='Sensitivity analysis'!AC28   <- as written in P66  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.9927358315
    Q  ='Sensitivity analysis'!AF28   <- as written in Q66  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.9577194768
    S  ='Sensitivity analysis'!AI28   <- as written in S66  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.9979699504
[67] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!H29   <- as written in I67  (pattern 1 of 10 in this row)  fmt 0.00%
        values: I=0.07984427842
    J  ='Sensitivity analysis'!K29   <- as written in J67  (pattern 2 of 10 in this row)  fmt 0.00%
        values: J=0.05959796482
    K,AL,AU  ='Sensitivity analysis'!N29   <- as written in K67  (pattern 3 of 10 in this row)  fmt 0.00%
        values: K=0.08962519603, AL=0.03554374143, AU=0.05905495822
    L,AG,AM,AV  ='Sensitivity analysis'!Q29   <- as written in L67  (pattern 4 of 10 in this row)  fmt 0.00%
        values: L=0.04074761092, AG=0.04074761092, AM=0.03554374143, AV=0.05188599543
    M,AN  ='Sensitivity analysis'!T29   <- as written in M67  (pattern 5 of 10 in this row)  fmt 0.00%
        values: M=0.05742903426, AN=0.03554374143
    N  ='Sensitivity analysis'!W29   <- as written in N67  (pattern 6 of 10 in this row)  fmt 0.00%
        values: N=0.06146558938
    O  ='Sensitivity analysis'!Z29   <- as written in O67  (pattern 7 of 10 in this row)  fmt 0.00%
        values: O=0.0711444846
    P  ='Sensitivity analysis'!AC29   <- as written in P67  (pattern 8 of 10 in this row)  fmt 0.00%
        values: P=0.08866949336
    Q  ='Sensitivity analysis'!AF29   <- as written in Q67  (pattern 9 of 10 in this row)  fmt 0.00%
        values: Q=0.1074480496
    S  ='Sensitivity analysis'!AI29   <- as written in S67  (pattern 10 of 10 in this row)  fmt 0.00%
        values: S=0.05563227803
[68] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!H30   <- as written in I68  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.6886750641
    J  ='Sensitivity analysis'!K30   <- as written in J68  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.6837724433
    K,AL,AU  ='Sensitivity analysis'!N30   <- as written in K68  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.7210838906, AL=0.6853290449, AU=0.6747148786
    L,AG,AM,AV  ='Sensitivity analysis'!Q30   <- as written in L68  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.6976382575, AG=0.6976382575, AM=0.6853290449, AV=0.7256159382
    M,AN  ='Sensitivity analysis'!T30   <- as written in M68  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.6792098929, AN=0.6853290449
    N  ='Sensitivity analysis'!W30   <- as written in N68  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.7072665258
    O  ='Sensitivity analysis'!Z30   <- as written in O68  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.7132948841
    P  ='Sensitivity analysis'!AC30   <- as written in P68  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.6942933944
    Q  ='Sensitivity analysis'!AF30   <- as written in Q68  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.7094799728
    S  ='Sensitivity analysis'!AI30   <- as written in S68  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.67848458
[69] R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!H31   <- as written in I69  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=
    J  ='Sensitivity analysis'!K31   <- as written in J69  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=
    K,AL,AU  ='Sensitivity analysis'!N31   <- as written in K69  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=, AU=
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
    AG,AV  ='Sensitivity analysis'!AL31   <- as written in AG69  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=, AV=
    L,AM:AN  EMPTY (no value, no formula)
[70] C="Adjustments for other benefits" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!H32   <- as written in I70  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=
    J  ='Sensitivity analysis'!K32   <- as written in J70  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=
    K,AL,AU  ='Sensitivity analysis'!N32   <- as written in K70  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=, AU=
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
    AG,AV  ='Sensitivity analysis'!AL32   <- as written in AG70  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=, AV=
    L,AM:AN  EMPTY (no value, no formula)
[71] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!H33   <- as written in I71  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.2781645645
    J  ='Sensitivity analysis'!K33   <- as written in J71  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.2600017479
    K,AL,AU  ='Sensitivity analysis'!N33   <- as written in K71  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.2561980182, AL=0.3689945243, AU=0.2541006695
    L,AG,AM,AV  ='Sensitivity analysis'!Q33   <- as written in L71  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.2576431912, AG=0.2576431912, AM=0.3689945243, AV=0.35338385
    M,AN  ='Sensitivity analysis'!T33   <- as written in M71  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.2480006405, AN=0.3689945243
    N  ='Sensitivity analysis'!W33   <- as written in N71  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.3090416488
    O  ='Sensitivity analysis'!Z33   <- as written in O71  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.3029588572
    P  ='Sensitivity analysis'!AC33   <- as written in P71  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.303512917
    Q  ='Sensitivity analysis'!AF33   <- as written in Q71  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.2560333151
    S  ='Sensitivity analysis'!AI33   <- as written in S71  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.2466752981
[72] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!H34   <- as written in I72  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.6417817258
    J  ='Sensitivity analysis'!K34   <- as written in J72  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.6467103002
    K,AL,AU  ='Sensitivity analysis'!N34   <- as written in K72  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.6469854043, AL=0.6169948538, AU=0.6470052656
    L,AG,AM,AV  ='Sensitivity analysis'!Q34   <- as written in L72  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.6476534015, AG=0.6476534015, AM=0.6169948538, AV=0.6226329647
    M,AN  ='Sensitivity analysis'!T34   <- as written in M72  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.652639543, AN=0.6169948538
    N  ='Sensitivity analysis'!W34   <- as written in N72  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.6343334282
    O  ='Sensitivity analysis'!Z34   <- as written in O72  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.635781658
    P  ='Sensitivity analysis'!AC34   <- as written in P72  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.6364770122
    Q  ='Sensitivity analysis'!AF34   <- as written in Q72  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.6486870025
    S  ='Sensitivity analysis'!AI34   <- as written in S72  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.6482069939
[73] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!H35   <- as written in I73  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.06527854471
    J  ='Sensitivity analysis'!K35   <- as written in J73  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.1343133778
    K,AL,AU  ='Sensitivity analysis'!N35   <- as written in K73  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.07237232118, AL=0.1627503358, AU=0.1741659597
    L,AG,AM,AV  ='Sensitivity analysis'!Q35   <- as written in L73  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.1467414642, AG=0.2400279606, AM=0.1356530156, AV=0.1140981351
    M,AN  ='Sensitivity analysis'!T35   <- as written in M73  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.1061563583, AN=0.2439771958
    N  ='Sensitivity analysis'!W35   <- as written in N73  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.07833857236
    O  ='Sensitivity analysis'!Z35   <- as written in O73  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.04362272955
    P  ='Sensitivity analysis'!AC35   <- as written in P73  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.03295412125
    Q  ='Sensitivity analysis'!AF35   <- as written in Q73  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.04251426417
    S  ='Sensitivity analysis'!AI35   <- as written in S73  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.3517791622
[74] R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!H36   <- as written in I74  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=
    J  ='Sensitivity analysis'!K36   <- as written in J74  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=
    K,AL,AU  ='Sensitivity analysis'!N36   <- as written in K74  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=, AU=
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
    AG,AV  ='Sensitivity analysis'!AL36   <- as written in AG74  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=, AV=
    L,AM:AN  EMPTY (no value, no formula)
[75] C="Additional adjustments" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!H37   <- as written in I75  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=
    J  ='Sensitivity analysis'!K37   <- as written in J75  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=
    K,AL,AU  ='Sensitivity analysis'!N37   <- as written in K75  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=, AU=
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
    AG,AV  ='Sensitivity analysis'!AL37   <- as written in AG75  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=, AV=
    L,AM:AN  EMPTY (no value, no formula)
[76] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!H38   <- as written in I76  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.7545
    J  ='Sensitivity analysis'!K38   <- as written in J76  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.7545
    K,AL,AU  ='Sensitivity analysis'!N38   <- as written in K76  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.7545, AL=0.5295, AU=0.2745
    L,AG,AM,AV  ='Sensitivity analysis'!Q38   <- as written in L76  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.7545, AG=0.4645, AM=0.5895, AV=0.5895
    M,AN  ='Sensitivity analysis'!T38   <- as written in M76  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.7545, AN=0.4645
    N  ='Sensitivity analysis'!W38   <- as written in N76  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.7545
    O  ='Sensitivity analysis'!Z38   <- as written in O76  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.7545
    P  ='Sensitivity analysis'!AC38   <- as written in P76  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.7545
    Q  ='Sensitivity analysis'!AF38   <- as written in Q76  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.7545
    S  ='Sensitivity analysis'!AI38   <- as written in S76  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.4645
[77] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!H39   <- as written in I77  (pattern 1 of 10 in this row)  fmt 0%
        values: I=-0.0315
    J  ='Sensitivity analysis'!K39   <- as written in J77  (pattern 2 of 10 in this row)  fmt 0%
        values: J=-0.0315
    K,AL,AU  ='Sensitivity analysis'!N39   <- as written in K77  (pattern 3 of 10 in this row)  fmt 0%
        values: K=-0.0315, AL=-0.0315, AU=-0.0315
    L,AG,AM,AV  ='Sensitivity analysis'!Q39   <- as written in L77  (pattern 4 of 10 in this row)  fmt 0%
        values: L=-0.0315, AG=-0.0315, AM=-0.0315, AV=-0.0315
    M,AN  ='Sensitivity analysis'!T39   <- as written in M77  (pattern 5 of 10 in this row)  fmt 0%
        values: M=-0.0315, AN=-0.0315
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
[78] E="Adjustment for funging" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Sensitivity analysis'!H40   <- as written in I78  (pattern 1 of 10 in this row)  fmt 0%
        values: I=-0.03755947174
    J  ='Sensitivity analysis'!K40   <- as written in J78  (pattern 2 of 10 in this row)  fmt 0%
        values: J=-0.03958944936
    K,AL,AU  ='Sensitivity analysis'!N40   <- as written in K78  (pattern 3 of 10 in this row)  fmt 0%
        values: K=-0.04196977663, AL=-0.0294323863, AU=-0.02823212908
    L,AG,AM,AV  ='Sensitivity analysis'!Q40   <- as written in L78  (pattern 4 of 10 in this row)  fmt 0%
        values: L=-0.03913342053, AG=-0.03073578078, AM=-0.03041795659, AV=-0.0310945639
    M,AN  ='Sensitivity analysis'!T40   <- as written in M78  (pattern 5 of 10 in this row)  fmt 0%
        values: M=-0.04064873312, AN=-0.02704238948
    N  ='Sensitivity analysis'!W40   <- as written in N78  (pattern 6 of 10 in this row)  fmt 0%
        values: N=-0.04173236896
    O  ='Sensitivity analysis'!Z40   <- as written in O78  (pattern 7 of 10 in this row)  fmt 0%
        values: O=-0.03834622402
    P  ='Sensitivity analysis'!AC40   <- as written in P78  (pattern 8 of 10 in this row)  fmt 0%
        values: P=-0.04842748209
    Q  ='Sensitivity analysis'!AF40   <- as written in Q78  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=-0.03838708869
    S  ='Sensitivity analysis'!AI40   <- as written in S78  (pattern 10 of 10 in this row)  fmt 0%
        values: S=-0.03064719928
[80] A="Copy of simple CEA (for sensitivity analysis)"
[82] C="Grant"
[83] E="Grant size" | F="$" | G="input" | I:AV="-"
    H  entered values: H=1000000  fmt "$"#,##0
[85] C="Under-five mortality benefits"
[86] E="Cost per child reached" | F="$" | G="input" | I:AV="-"
    H  entered values: H=18.21258998  fmt "$"#,##0.00
[87] E="Number of children reached" | F="#" | G="calc" | H="-"
    I:AV  =IFERROR(IFERROR(IFERROR($H83/$H86,I83/$H86),$H83/I86),I83/I86)   <- as written in I87  fmt #,##0
        values: I=54907.07257, J=54907.07257, K=54907.07257, L=54907.07257, M=54907.07257, N=54907.07257, O=54907.07257, P=54907.07257, Q=54907.07257, R=54907.07257, S=54907.07257, T=54907.07257, U=54907.07257, V=54907.07257, W=54907.07257, X=54907.07257, Y=54907.07257, Z=54907.07257, AA=54907.07257, AB=54907.07257, AC=54907.07257, AD=54907.07257, AE=54907.07257, AF=54907.07257, AG=54907.07257, AH=54907.07257, AI=54907.07257, AJ=54907.07257, AK=54907.07257, AL=54907.07257, AM=54907.07257, AN=54907.07257, AO=54907.07257, AP=54907.07257, AQ=54907.07257, AR=54907.07257, AS=54907.07257, AT=54907.07257, AU=54907.07257, AV=54907.07257
[88] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-"
    I:AV  entered values: I=0.8195482876, J=0.8806398951, K=0.8600309078, L=0.8432239898, M=0.8414601364, N=0.8125768669, O=0.7108392952, P=0.684645401, Q=0.798099564, R=0.9654702218, S=0.9504475718, T=0.955289115, U=0.9447523945, V=0.9359100218, W=0.9361208014, X=0.842018158, Y=0.9774966612, Z=0.9404530252, AA=0.9973173599, AB=0.9708876685, AC=0.9844147052, AD=0.9914292707, AE=0.9741664409, AF=0.9807768063, AG=0.9041547442, AH=0.9448624122, AI=0.8973374562, AJ=0.9767047055, AK=0.9109429973, AL=0.8432367845, AM=0.8119226038, AN=0.8954276613, AO=0.8868399694, AP=0.916268212, AQ=0.9683406765, AR=0.9149409507, AS=0.9381921451, AT=0.9688267323, AU=0.9055511509, AV=0.8543881023  fmt 0%
[89] E="Number of additional children vaccinated as a result of the program" | F="%" | G="calc" | H="-"
    I:AV  =I87*(1-I88)   <- as written in I89  fmt #,##0
        values: I=9908.075267, J=6553.713942, K=7685.293101, L=8608.111767, M=8704.959796, N=10290.85557, O=15876.9678, P=17315.19785, Q=11085.76189, R=1895.929035, S=2720.77877, T=2454.943809, U=3033.484285, V=3518.993086, W=3507.419791, X=8674.320463, Y=1235.592456, Z=3269.550069, AA=147.2959157, AB=1598.472899, AC=855.7429116, AD=470.5936534, AE=1418.445106, AF=1055.489291, AG=5262.582415, AH=3027.443537, AI=5636.899745, AJ=1279.076424, AK=4889.859312, AL=8607.409249, AM=10326.77924, AN=5741.76099, AO=6213.286012, AP=4597.467363, AQ=1738.320771, AR=4670.343393, AS=3393.688374, AT=1711.63287, AU=5185.90981, AV=7995.123035
[90] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-"
    I:AV  entered values: I=0.06141867571, J=0.04584458832, K=0.06894245848, L=0.03134431609, M=0.0441761802, N=0.0472812226, O=0.05472652662, P=0.06820730259, Q=0.08265234581, R=0.0185306297, S=0.04279406002, T=0.01168287364, U=0.01219568621, V=0.01873395485, W=0.02304112567, X=0.01766693343, Y=0.01498952944, Z=0.01508776985, AA=0.02430293776, AB=0.01641683416, AC=0.01353706977, AD=0.009411495285, AE=0.01450321761, AF=0.009520085838, AG=0.03134431609, AH=0.0143892426, AI=0.008122049955, AJ=0.007005085826, AK=0.01852132171, AL=0.02734133957, AM=0.02734133957, AN=0.02734133957, AO=0.0103832403, AP=0.01231505271, AQ=0.006328667153, AR=0.007931936189, AS=0.01490130145, AT=0.0152340541, AU=0.04542689094, AV=0.03991230417  fmt 0.00%
[91] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-"
    I:AV  entered values: I=0.5297500493, J=0.5259788026, K=0.5546799159, L=0.5366448134, M=0.5224691484, N=0.5440511737, O=0.5486883724, P=0.5340718418, Q=0.5457538253, R=0.4989883738, S=0.5219112154, T=0.5335668346, U=0.5401329882, V=0.5268541666, W=0.5149856065, X=0.5250810138, Y=0.5403038427, Z=0.5322039903, AA=0.5344068257, AB=0.53352464, AC=0.5352485044, AD=0.5441281974, AE=0.5336219792, AF=0.5332924117, AG=0.5366448134, AH=0.567741838, AI=0.5416180347, AJ=0.530468257, AK=0.5365166068, AL=0.5271761883, AM=0.5271761883, AN=0.5271761883, AO=0.5306674223, AP=0.5263080479, AQ=0.539199412, AR=0.5430971388, AS=0.5294032625, AT=0.5326533391, AU=0.519011445, AV=0.5581661063  fmt 0%
[92] E="Number of deaths averted before age five" | F="#" | G="calc" | H="-"
    I:AV  =I89*I90*I91   <- as written in I92  fmt #,##0
        values: I=322.3745515, J=158.0315503, K=293.893271, L=144.7950222, M=200.9164894, N=264.715842, O=476.7505538, P=630.7510964, Q=500.054706, R=17.53083823, S=60.76777727, T=15.30312277, U=19.98244808, V=34.73268053, W=41.61851039, X=80.4679524, Y=10.00694018, Z=26.25373937, AA=1.913028656, AB=14.00068131, AC=6.200453289, AD=2.409938318, AE=10.97768099, AF=5.358708088, AG=88.52066032, AH=24.73232166, AI=24.79699669, AJ=4.75301687, AK=48.59051574, AL=124.064642, AM=148.8471308, AN=82.76003862, AO=34.23550023, AP=29.79853691, AQ=5.931869451, AR=20.11896061, AS=26.77212071, AT=13.8889932, AU=122.2685913, AV=178.1129158
[94] C="Initial cost-effectiveness estimate"
[95] E="Cost per under-five death averted (before adjusments)" | F="$" | G="calc" | H="-"
    I:AV  =IFERROR(I83/I92,$H83/I92)   <- as written in I95  fmt "$"#,##0
        values: I=3101.981826, J=6327.850346, K=3402.595768, L=6906.314766, M=4977.19228, N=3777.635643, O=2097.53296, P=1585.411434, Q=1999.7812, R=57042.33802, S=16456.08981, T=65346.13979, U=50043.91834, V=28791.32807, W=24027.77011, X=12427.30764, Y=99930.64632, Z=38089.81212, AA=522731.3227, AB=71425.09555, AC=161278.5313, AD=414948.3796, AE=91093.92057, AF=186612.143, AG=11296.79779, AH=40432.92069, AI=40327.46435, AJ=210392.689, AK=20580.14789, AL=8060.314233, AM=6718.302159, AN=12083.12631, AO=29209.44614, AP=33558.69461, AQ=168580.9184, AR=49704.35697, AS=37352.28937, AT=71999.45924, AU=8178.715311, AV=5614.415976
[96] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input" | I:AV="-"
    H  entered values: H=116.25262  fmt 0
[97] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AV  =IFERROR(((I92*$H96)/I83)/'Main CEA'!$H$177,((I92*$H96)/$H83)/'Main CEA'!$H$177)   <- as written in I97  fmt #,##0.0
        values: I=11.17045789, J=5.4758813, K=10.18356565, L=5.017228225, M=6.961868344, N=9.172551471, O=16.51967242, P=21.85587706, Q=17.32717428, R=0.6074533159, S=2.105637353, T=0.5302617338, U=0.6924029638, V=1.20350674, W=1.442104582, X=2.788259402, Y=0.3467460549, Z=0.9097067023, AA=0.06628750922, AB=0.4851314109, AC=0.2148491625, AD=0.08350570596, AE=0.380382765, AF=0.1856822221, AG=3.067290219, AH=0.8569887307, AI=0.8592297565, AJ=0.1646946838, AK=1.683688454, AL=4.298908997, AM=5.157636045, AN=2.867681467, AO=1.186279165, AP=1.032535913, AQ=0.2055425828, AR=0.697133199, AS=0.9276689049, AT=0.4812613559, AU=4.23667484, AV=6.171711808
[99] C="Adjustments for other benefits"
[100] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-"
    I:AV  entered values: I=0.185443043, J=0.1733344986, K=0.1707986788, L=0.1717621275, M=0.1653337603, N=0.2060277659, O=0.2019725715, P=0.2023419447, Q=0.1706888767, R=0.1983608491, S=0.1644501987, T=0.2936409765, U=0.2771253371, V=0.2402515568, W=0.2698156607, X=0.3094580242, Y=0.3384170713, Z=0.2516822661, AA=0.2148720528, AB=0.2039416287, AC=0.2400161314, AD=0.3536543878, AE=0.2231261005, AF=0.3110352844, AG=0.1717621275, AH=0.2753179401, AI=0.4542131601, AJ=0.3457325613, AK=0.2700285991, AL=0.2459963495, AM=0.2459963495, AN=0.2459963495, AO=0.37590025, AP=0.3130511839, AQ=0.3939741768, AR=0.3447110521, AS=0.336474808, AT=0.2251429862, AU=0.1694004463, AV=0.2355892333  fmt 0%
[101] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AV  entered values: I=0.279035533, J=0.2811783914, K=0.2812980019, L=0.2815884354, M=0.2837563231, N=0.2757971427, O=0.2764268078, P=0.2767291357, Q=0.2820378272, R=0.2739848026, S=0.2818291278, T=0.257967179, U=0.2622678987, V=0.2666130958, W=0.2648837693, X=0.260188926, Y=0.2510972591, Z=0.267070094, AA=0.2729043907, AB=0.2715000807, AC=0.2658885442, AD=0.2495444164, AE=0.2729562135, AF=0.2561184778, AG=0.2815884354, AH=0.2641379728, AI=0.237307399, AJ=0.2555960225, AK=0.2655241076, AL=0.2682586321, AM=0.2682586321, AN=0.2682586321, AO=0.2478292643, AP=0.257129457, AQ=0.2436979281, AR=0.2506997351, AS=0.2559021821, AT=0.2693757304, AU=0.2813066372, AV=0.2707099847  fmt 0%
[102] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AV  entered values: I=0.04351902981, J=0.08954225187, K=0.04824821412, L=0.09782764278, M=0.07077090555, N=0.05222571491, O=0.0290818197, P=0.02196941417, Q=0.02834284278, R=0.7947832694, S=0.2345194415, T=0.8541617539, U=0.6603428898, V=0.3898622647, W=0.3182185022, X=0.1601965162, Y=1.269461149, Z=0.5108781736, AA=7.190439825, AB=0.9925039972, AC=2.185531212, AD=5.218405669, AE=1.244537402, AF=2.410450257, AG=0.1600186404, AH=0.5334889466, AI=0.4767585534, AJ=2.648653884, AK=0.2723753654, AL=0.1085002239, AM=0.09043534372, AN=0.1626514639, AO=0.3618965674, AP=0.4324607114, AQ=2.068435743, AR=0.6286597932, AS=0.4733734449, AT=0.9848169704, AU=0.1161106398, AV=0.07606542337  fmt 0%
[104] C="Percentage of program impact coming from different benefits"
[105] E="Mortalities averted before age five" | F="%" | G="input" | H="-"
    I:AV  =1-SUM(I106:I108)   <- as written in I105  fmt 0%
        values: I=0.6320280085, J=0.6105545586, K=0.6359214823, L=0.6065656342, M=0.6242671952, N=0.6176638117, O=0.6333731081, P=0.6374341611, Q=0.6479175427, R=0.3649523195, S=0.5426889902, T=0.3314128226, U=0.3736088495, V=0.4580094949, W=0.472303646, X=0.5223254688, Y=0.2631447486, Z=0.4173263557, AA=0.07895260247, AB=0.327852859, AC=0.1999840368, AD=0.09507393207, AE=0.2861465106, AF=0.1780505404, AG=0.5740463965, AH=0.4044887098, AI=0.3763438509, AJ=0.1622029096, AK=0.4889909534, AL=0.570873151, AM=0.5803306169, AN=0.5442843667, AO=0.4276748962, AP=0.4229174669, AQ=0.1879807281, AR=0.3650796225, AS=0.4043622179, AT=0.3239683371, AU=0.5979659032, AV=0.591889677
[106] E="Mortalities averted after age five" | F="%" | G="input" | H="-"
    I:AV  =I100/((1+I100)*(1+I101)*(1+I102))   <- as written in I106  fmt 0%
        values: I=0.1172051972, J=0.1058301683, K=0.108614549, L=0.1041850038, M=0.1032124428, N=0.1272558952, O=0.1279239954, P=0.1289796678, Q=0.1105923176, R=0.07239225197, S=0.08924531227, T=0.09731638485, U=0.1035364784, V=0.1100374942, W=0.1274349203, X=0.1616378076, Y=0.08905267515, Z=0.1050336429, AA=0.01696470777, AB=0.06686284606, AC=0.04799939486, AD=0.03362331324, AE=0.0638467551, AF=0.05538000045, AG=0.09859943035, AH=0.1113629984, AI=0.1709403298, AJ=0.05607882739, AK=0.1320415421, AL=0.1404327112, AM=0.1427592133, AN=0.1338919673, AO=0.1607631004, AP=0.1323948137, AQ=0.07405955263, AR=0.1258469808, AS=0.1360576996, AT=0.07293919885, AU=0.1012956909, AV=0.1394428352
[107] E="Developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AV  =I101/((1+I101)*(1+I102))   <- as written in I107  fmt 0%
        values: I=0.2090626868, J=0.2014319051, K=0.2094364979, L=0.2001391602, M=0.2064269472, N=0.2054467267, O=0.2104429281, P=0.2120890365, Q=0.2139284729, R=0.1198257661, S=0.1780974933, T=0.1105980642, U=0.1251399025, V=0.1514487663, W=0.1588610121, X=0.1779596703, Y=0.08843580776, Z=0.1395067339, AA=0.02617625511, AB=0.1071653458, AC=0.06593595363, AD=0.03211567897, AE=0.09553283657, AF=0.05978587479, AG=0.189409286, AH=0.1362560245, AI=0.1298745854, AJ=0.05579194377, AK=0.1648990992, AL=0.1908139376, AM=0.1939750887, AN=0.1819266557, AO=0.1458321558, AP=0.1427871452, AQ=0.06385867351, AR=0.1230751694, AS=0.1382946362, AT=0.1069172574, AU=0.1967069276, AV=0.1979790132
[108] E="Consumption benefits" | F="%" | G="input" | H="-"
    I:AV  =I102/(1+I102)   <- as written in I108  fmt 0%
        values: I=0.04170410751, J=0.08218336803, K=0.04602747085, L=0.08911020179, M=0.06609341473, N=0.04963356642, O=0.02825996839, P=0.02149713471, Q=0.02756166679, R=0.4428296625, S=0.1899682043, T=0.4606727283, U=0.3977147695, V=0.2805042447, W=0.2414004216, X=0.1380770533, Y=0.5593667685, Z=0.3381332675, AA=0.8779064346, AB=0.4981189491, AC=0.6860806147, AD=0.8391870757, AE=0.5544738977, AF=0.7067835844, AG=0.1379448871, AH=0.3478922673, AI=0.3228412338, AJ=0.7259263192, AK=0.2140684053, AL=0.09788020022, AM=0.08293508115, AN=0.1398970104, AO=0.2657298477, AP=0.3019005743, AQ=0.6741010457, AR=0.3859982274, AS=0.3212854463, AT=0.4961752066, AU=0.1040314783, AV=0.07068847462
[110] C="Additional adjustments"
[111] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AV  entered values: I=0.503, J=0.503, K=0.503, L=0.503, M=0.503, N=0.503, O=0.503, P=0.503, Q=0.503, R=0.3096666667, S=0.3096666667, T=0.3096666667, U=0.3096666667, V=0.3096666667, W=0.3096666667, X=0.3096666667, Y=0.3096666667, Z=0.3096666667, AA=0.3096666667, AB=0.3096666667, AC=0.3096666667, AD=0.3096666667, AE=0.3096666667, AF=0.3096666667, AG=0.3096666667, AH=0.3096666667, AI=0.3096666667, AJ=0.3096666667, AK=0.3096666667, AL=0.353, AM=0.403, AN=0.353, AO=0.3096666667, AP=0.3096666667, AQ=0.3096666667, AR=0.3096666667, AS=0.3096666667, AT=0.3096666667, AU=0.183, AV=0.393  fmt 0%
[112] E="Adjustment for grantee-level factors" | F="%" | G="input" | I:AV="-"
    H  entered values: H=-0.07  fmt 0%
[113] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:AV  entered values: I=-0.04022167544, J=-0.05242801868, K=-0.03443258082, L=-0.07466676801, M=-0.05600373459, N=-0.04971861181, O=-0.04367483416, P=-0.03623264719, Q=-0.02974151265, R=-0.09378837618, S=-0.05773835188, T=-0.1263351773, U=-0.1347732508, V=-0.1102676417, W=-0.09458363651, X=-0.1337972564, Y=-0.07720797194, Z=-0.1234997643, AA=-0.01444538669, AB=-0.08894644109, AC=-0.06558562991, AD=-0.04411589432, AE=-0.08785851829, AF=-0.0833355912, AG=-0.08109512611, AH=-0.1176551828, AI=-0.2032916516, AJ=-0.1037240037, AK=-0.1169335603, AL=-0.09110044832, AM=-0.08930926297, AN=-0.08685738632, AO=-0.1844386435, AP=-0.1550503779, AQ=-0.1309016604, AR=-0.2013837202, AS=-0.1218016717, AT=-0.0948715317, AU=-0.06671999331, AV=-0.05935723393  fmt 0%
[114] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AV  entered values: I=-0.09389867936, J=-0.08797655412, K=-0.0932661703, L=-0.08696315673, M=-0.09033051804, N=-0.09273859768, O=-0.09586556005, P=-0.09685496419, Q=-0.09596772173, R=-0.02565017894, S=-0.06810488729, T=-0.02265437973, U=-0.03322483913, V=-0.05290414766, W=-0.05946956659, X=-0.07681726163, Y=-0.0060839355, Z=-0.04322840121, AA=0.04739795424, AB=-0.01636726743, AC=0.01519095322, AD=0.04089708573, AE=-0.006905434369, AF=0.01866692203, AG=-0.07683945196, AH=-0.04158989332, AI=-0.04579588949, AJ=0.02188093191, AK=-0.06405853317, AL=-0.08409253229, AM=-0.08700175853, AN=-0.07726396994, AO=-0.05538472623, AP=-0.04931176572, AQ=0.0131796182, AR=-0.03519201271, AS=-0.0460571017, AT=-0.01669361618, AU=-0.08066322593, AV=-0.08884161115  fmt 0%
[116] C="Final cost-effectiveness estimate"
[117] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AV  =I97/I105*IFERROR((1+$H111),(1+I111))*IFERROR((1+$H112),(1+I112))*(1+SUM(I113:I114))   <- as written in I117  fmt #,##0.0
        values: I=21.39114891, J=10.77619826, K=19.52561827, L=9.693123654, M=13.30715077, N=17.80064461, O=31.36997896, P=41.54799237, Q=32.68178926, R=1.785172416, S=4.131099056, T=1.658439343, U=1.878061499, V=2.678268296, W=3.14602545, X=5.132451214, Y=1.471267389, Z=2.212361064, AA=1.056305042, AB=1.612482185, AC=1.242582399, AD=1.066346268, AE=1.465675873, AF=1.188054144, AG=5.48021291, AH=2.169610875, AI=2.088129924, AJ=1.135485463, AK=3.43473097, AL=7.815409297, AM=9.551665022, AN=5.541521515, AO=2.568215017, AP=2.36596712, AQ=1.17499937, AR=1.775570235, AS=2.325215401, AT=1.607487976, AU=6.646152192, AV=11.50633892
[119] A="Cost-effectiveness estimates from 25th percentile values (for sensitivity analysis)"
[121] C="Under-five mortality benefits"
[122] E="Cost per child reached" | F="$" | G="input" | H="-"
    I:AV  entered values: I=26.73893613, J=13.47024782, K=24.40702284, L=12.11640457, M=16.63393847, N=22.25080576, O=39.2124737, P=51.93499046, Q=40.85223658, R=#VALUE!, S=5.16387382, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=6.850266138, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=9.769261621, AM=11.93958128, AN=6.926901894, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=8.30769024, AV=14.38292365  fmt #,##0.0
[123] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-"
    I:AV  entered values: I=35.9638115, J=18.72688673, K=31.52300637, L=14.9065963, M=20.37000339, N=29.37690399, O=54.50487941, P=77.62882581, Q=58.51959554, R=#VALUE!, S=8.092956438, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=10.64996332, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=12.01935509, AM=13.67508064, AN=10.28659245, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=13.01831112, AV=18.25776462  fmt #,##0.0
[124] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-"
    I:AV  entered values: I=12.83468934, J=6.465718956, K=11.71537096, L=5.815874192, M=7.984290464, N=10.68038676, O=18.82198737, P=24.92879542, Q=19.60907356, R=#VALUE!, S=2.478659434, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=3.288127746, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=4.689245578, AM=5.730999013, AN=3.324912909, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=3.987691315, AV=6.903803354  fmt #,##0.0
[125] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-"
    I:AV  entered values: I=14.97380424, J=7.543338782, K=13.66793279, L=6.785186558, M=9.315005542, N=12.46045122, O=21.95898527, P=29.08359466, Q=22.87725248, R=#VALUE!, S=2.891769339, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=3.836149037, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=5.470786508, AM=6.686165515, AN=3.879065061, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=4.652306534, AV=8.054437246  fmt #,##0.0
[127] C="Adjustments for other benefits"
[128] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-"
    I:AV  entered values: I=19.21605846, J=9.741432384, K=17.67413226, L=8.769563764, M=12.07996687, N=15.82405033, O=27.94367868, P=37.00312388, Q=29.58449185, R=#VALUE!, S=3.751877996, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=4.958058751, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=6.812464623, AM=8.325908162, AN=4.830382882, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=6.020353093, AV=10.08029848  fmt #,##0.0
[129] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AV  entered values: I=17.6577792, J=8.884168789, K=16.09627247, L=7.989318314, M=10.9540636, N=14.7221822, O=25.93511777, P=34.34362007, Q=26.93000838, R=#VALUE!, S=3.404472383, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=4.516930448, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=6.492933925, AM=7.935391162, AN=4.603819413, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=5.478839594, AV=9.545305566  fmt #,##0.0
[130] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AV  entered values: I=20.94509952, J=10.33338613, K=19.07626086, L=9.261245551, M=12.86739326, N=17.35888987, O=30.92672165, P=41.10141098, Q=32.23140697, R=#VALUE!, S=3.738710322, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=5.102229235, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=7.432922383, AM=9.155580965, AN=5.153900369, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=6.300447673, AV=11.09965615  fmt #,##0.0
[132] C="Additional adjustments"
[133] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AV  entered values: I=17.45378274, J=8.79267514, K=15.93163138, L=7.908956881, M=10.85776737, N=14.52416535, O=25.59585741, P=33.90045272, Q=26.66620909, R=#VALUE!, S=3.59386692, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=4.767534166, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=6.693929832, AM=8.042665341, AN=4.666468986, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=6.080695541, AV=9.720915263  fmt #,##0.0
[134] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AV  entered values: I=20.0225754, J=10.08675332, K=18.27639861, L=9.072972194, M=12.4557793, N=16.66178616, O=29.36297493, P=38.88981436, Q=30.59085758, R=#VALUE!, S=3.866797558, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=5.129597138, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=7.315391175, AM=8.940563873, AN=5.186983311, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=6.22094138, AV=10.77018068  fmt #,##0.0
[135] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AV  entered values: I=19.53537078, J=9.728437742, K=17.85547999, L=8.788212815, M=12.03986596, N=16.26061014, O=28.74873394, P=37.60236884, Q=29.99126829, R=1.837173321, S=3.74487812, T=1.702587937, U=1.953059273, V=2.847587996, W=3.367189205, X=5.631904089, Y=1.48103178, Z=2.327133732, AA=1.007835538, AB=1.641980712, AC=1.222704655, AD=1.022594986, AE=1.476856524, AF=1.164343494, AG=5.005140881, AH=2.276935712, AI=2.21547868, AJ=1.108425296, AK=3.703377739, AL=7.217798998, AM=8.794997449, AN=5.157350958, AO=2.755329274, AP=2.512604205, AQ=1.15744703, AR=1.857419729, AS=2.453910722, AT=1.63769254, AU=6.143135983, AV=10.48625879  fmt #,##0.0
[137] A="Cost-effectiveness estimates from 75th percentile values (for sensitivity analysis)"
[139] C="Under-five mortality benefits"
[140] E="Cost per child reached" | F="$" | G="input" | H="-"
    I:AV  entered values: I=17.82595742, J=8.980165216, K=16.27134856, L=8.077603045, M=11.08929231, N=14.83387051, O=26.14164913, P=34.62332698, Q=27.23482439, R=#VALUE!, S=3.442582547, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=4.566844092, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=6.51284108, AM=7.959720851, AN=4.617934596, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=5.53846016, AV=9.588615769  fmt #,##0.0
[141] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-"
    I:AV  entered values: I=6.818486315, J=2.825509784, K=1.52953612, L=1.872914688, M=2.712871848, N=2.365632091, O=4.379261765, P=0.9570547572, Q=6.843982989, R=#VALUE!, S=0.1692416748, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=0.3104625027, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=3.611463502, AM=5.4282494, AN=0.7964505799, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=0.2739932661, AV=1.379200382  fmt #,##0.0
[142] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-"
    I:AV  entered values: I=27.80849358, J=14.00905774, K=25.38330375, L=12.60106075, M=17.29929601, N=23.14083799, O=40.78097264, P=54.01239008, Q=42.48632604, R=#VALUE!, S=5.370428773, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=7.124276783, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=10.16003209, AM=12.41716453, AN=7.20397797, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=8.63999785, AV=14.9582406  fmt #,##0.0
[143] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-"
    I:AV  entered values: I=27.80849358, J=14.00905774, K=25.38330375, L=12.60106075, M=17.29929601, N=23.14083799, O=40.78097264, P=54.01239008, Q=42.48632604, R=#VALUE!, S=5.370428773, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=7.124276783, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=10.16003209, AM=12.41716453, AN=7.20397797, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=8.63999785, AV=14.9582406  fmt #,##0.0
[145] C="Adjustments for other benefits"
[146] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-"
    I:AV  entered values: I=23.0642954, J=11.57217201, K=20.94983828, L=10.40355434, M=14.25113839, N=19.32110174, O=34.00559456, P=45.04404506, Q=35.06432574, R=#VALUE!, S=4.422807564, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=5.881869956, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=8.586905199, AM=10.49455491, AN=6.088551233, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=7.127536114, AV=12.60329311  fmt #,##0.0
[147] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AV  entered values: I=27.45787468, J=13.85074615, K=25.0983052, L=12.46180733, M=17.13091743, N=22.80314601, O=40.20162839, P=53.25509735, Q=42.0284332, R=#VALUE!, S=5.311867401, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=7.045546911, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=9.964431775, AM=12.17811004, AN=7.065287431, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=8.543035163, AV=14.69301813  fmt #,##0.0
[148] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AV  entered values: I=21.83719829, J=11.21901039, K=19.97497569, L=10.12500176, M=13.74690829, N=18.24239935, O=31.81323626, P=41.99457377, Q=33.13217156, R=#VALUE!, S=4.523487791, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=5.858196586, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=8.19789621, AM=9.947749079, AN=5.929142661, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=6.991856711, AV=11.9130217  fmt #,##0.0
[150] C="Additional adjustments"
[151] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AV  entered values: I=24.97057269, J=12.5794011, K=22.79287908, L=11.31509345, M=15.53386296, N=20.77926212, O=36.61918036, P=48.50030114, Q=38.15049851, R=#VALUE!, S=4.619491907, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=6.128102678, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=8.834936082, AM=10.92348291, AN=5.998195313, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=7.160203693, AV=13.12945134  fmt #,##0.0
[152] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AV  entered values: I=22.27669647, J=11.22230969, K=20.33393688, L=10.09439813, M=13.8580382, N=18.53755301, O=32.66862862, P=43.2679899, Q=34.03474506, R=#VALUE!, S=4.302117673, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=5.707081939, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=8.138950434, AM=9.947083412, AN=5.770928589, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=6.9212886, AV=11.98267661  fmt #,##0.0
[153] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AV  entered values: I=22.7829825, J=11.38279645, K=20.67383834, L=10.24612472, M=14.08160261, N=18.8594183, O=33.46697497, P=43.86894739, Q=34.83420604, R=1.837173321, S=4.308116985, T=1.702587937, U=1.953059273, V=2.847587996, W=3.367189205, X=5.631904089, Y=1.48103178, Z=2.327133732, AA=1.007835538, AB=1.641980712, AC=1.222704655, AD=1.022594986, AE=1.476856524, AF=1.164343494, AG=5.780258402, AH=2.276935712, AI=2.21547868, AJ=1.108425296, AK=3.703377739, AL=8.333338222, AM=10.20744359, AN=5.874469331, AO=2.755329274, AP=2.512604205, AQ=1.15744703, AR=1.857419729, AS=2.453910722, AT=1.63769254, AU=7.054852862, AV=12.2864002  fmt #,##0.0
```
