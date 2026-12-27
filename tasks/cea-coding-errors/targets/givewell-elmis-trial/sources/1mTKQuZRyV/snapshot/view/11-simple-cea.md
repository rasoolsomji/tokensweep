# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AV="Nigeria"
[3] F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna - cohort 17" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kaduna" | AH="Kogi" | AI="Kwara" | AJ="Lagos" | AK="Nasarawa" | AL="Niger" | AM="Niger - cohorts 32 & 36" | AN="Niger - cohort 34" | AO="Ogun" | AP="Ondo" | AQ="Osun" | AR="Oyo" | AS="Plateau" | AT="Rivers" | AU="Taraba" | AV="Yobe"
[4] A="Simple CEA"
    I:AV  ='Main CEA'!I242   <- as written in I4  fmt #,##0.0
        values: I=20.03960646, J=10.02083846, K=18.1775049, L=9.002767152, M=12.61282684, N=16.80973361, O=29.03701301, P=38.57993882, Q=31.32991169, R=1.694686289, S=3.935219868, T=1.609054963, U=1.790338065, V=2.664778133, W=2.997034537, X=5.069321927, Y=1.476570392, Z=2.079573564, AA=1.081805798, AB=1.530220442, AC=1.220357858, AD=1.083937019, AE=1.430095056, AF=1.168377171, AG=5.190946506, AH=2.260662053, AI=1.992350509, AJ=1.120746184, AK=3.261541663, AL=7.304670065, AM=8.772466493, AN=5.309486223, AO=2.397980114, AP=2.149756328, AQ=1.159477323, AR=1.730630738, AS=2.193617991, AT=1.550050732, AU=6.395027811, AV=11.47196265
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
        values: I=0.8147744577, J=0.8800470161, K=0.8577882271, L=0.8423238217, M=0.8323011824, N=0.8104791282, O=0.7193271108, P=0.6846869654, Q=0.7943821971, R=0.9640683828, S=0.9472226391, T=0.9541025378, U=0.9436995469, V=0.9348324466, W=0.9345760614, X=0.8378516527, Y=0.9757198258, Z=0.9397379904, AA=0.9966873034, AB=0.9711064851, AC=0.9838929114, AD=0.9902789473, AE=0.9727093612, AF=0.9800214279, AG=0.9024832751, AH=0.9427685641, AI=0.8966160047, AJ=0.9760150584, AK=0.9081514704, AL=0.8405759735, AM=0.8105172175, AN=0.8909702759, AO=0.8846688373, AP=0.9158672706, AQ=0.9680226586, AR=0.9128044081, AS=0.9370905464, AT=0.9680808096, AU=0.9010858983, AV=0.8479260325
[13] E="Number of additional children vaccinated as a result of the program" | F="%" | G="calc" | H="-"
    I:AV  =I11*(1-I12)   <- as written in I13  fmt #,##0
        values: I=10170.19229, J=6586.267192, K=7808.432134, L=8657.537363, M=9207.851148, N=10406.03626, O=15410.9267, P=17312.91567, Q=11289.87163, R=1972.899914, S=2897.850382, T=2520.095288, U=3091.293062, V=3578.159582, W=3592.236945, X=8903.09107, Y=1333.153289, Z=3308.810537, AA=181.8904703, AB=1586.458319, AC=884.393084, AD=533.7545447, AE=1498.449086, AF=1096.964907, AG=5354.357893, AH=3142.410604, AI=5676.51253, AJ=1316.942928, AK=5043.133879, AL=8753.506592, AM=10403.94489, AN=5986.502973, AO=6332.496522, AP=4619.481876, AQ=1755.782206, AR=4787.654694, AS=3454.173932, AT=1752.589301, AU=5431.083763, AV=8349.936367
[14] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age five" | F="%" | G="input"
    H:AV  ='Main CEA'!H46   <- as written in H14
        values: H=-, I=0.0565350252, J=0.0419922518, K=0.06324757807, L=0.02844017379, M=0.04002462599, N=0.04391236882, O=0.05121048602, P=0.06360765684, Q=0.0777728788, R=0.01631932231, S=0.03812386802, T=0.01055741964, U=0.0108481354, V=0.01752772028, W=0.02098968212, X=0.01661517648, Y=0.01372871814, Z=0.01348058392, AA=0.02216200136, AB=0.01449284322, AC=0.01196131831, AD=0.008734117721, AE=0.01282810218, AF=0.008399463817, AG=0.02844017379, AH=0.01377054854, AI=0.007449134646, AJ=0.006284997296, AK=0.01673948359, AL=0.02498965644, AM=0.02498965644, AN=0.02498965644, AO=0.009378611039, AP=0.01084030339, AQ=0.005798532072, AR=0.007256159985, AS=0.01342144037, AT=0.01357056531, AU=0.04102748597, AV=0.03741833747
[15] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input"
    H:AV  ='Main CEA'!H43   <- as written in H15
        values: H=-, I=0.5225560494, J=0.5273839374, K=0.5508425012, L=0.5437120524, M=0.5159530939, N=0.5458220838, O=0.5582439524, P=0.5300120224, Q=0.5446171515, R=0.4905600146, S=0.5145132201, T=0.545829098, U=0.5514356642, V=0.5509335823, W=0.5188159331, X=0.5415841491, Y=0.5600280829, Z=0.5362105808, AA=0.5507531884, AB=0.536805029, AC=0.5371884011, AD=0.5711738554, AE=0.5365909677, AF=0.5378547429, AG=0.5437120524, AH=0.614032267, AI=0.5589257131, AJ=0.540212726, AK=0.5420717683, AL=0.530293488, AM=0.530293488, AN=0.530293488, AO=0.5368260467, AP=0.5215816456, AQ=0.5565284495, AR=0.5643685212, AS=0.5313482802, AT=0.5380968799, AU=0.5163326919, AV=0.5721852444
[16] E="Number of deaths averted before age five" | F="#" | G="calc" | H="-"
    I:AV  =I13*I14*I15   <- as written in I16  fmt #,##0
        values: I=300.4551374, J=145.8597307, K=272.0415129, L=133.8737968, M=190.1497651, N=249.4154219, O=440.5667112, P=583.6672589, Q=478.1988121, R=15.79426135, S=56.84201363, T=14.52216714, U=18.4922658, V=34.55289062, W=39.11867548, X=80.11460936, Y=10.249906, Z=23.91751109, AA=2.220117414, AB=12.3423778, AC=5.682651361, AD=2.662741133, AE=10.31449001, AF=4.955748984, AG=82.79585641, AH=26.57084498, AI=23.63423311, AJ=4.471331411, AK=45.76140424, AL=116.0001745, AM=137.8715387, AN=79.33225184, AO=31.88211061, AP=26.11902763, AQ=5.665993568, AR=19.60615589, AS=24.63330067, AT=12.79789579, AU=115.0511675, AV=178.7739794
[18] C="Initial cost-effectiveness estimate"
[19] E="Cost per under-five death averted (before adjustments)" | F="$" | G="calc" | H="-"
    I:AV  =IF(I7="-",$H7/I16,I7/I16)   <- as written in I19  fmt "$"#,##0
        values: I=3328.283912, J=6855.901865, K=3675.909567, L=7469.721665, M=5259.012544, N=4009.375172, O=2269.803811, P=1713.304944, Q=2091.180435, R=63314.13531, S=17592.62095, T=68860.24589, U=54076.66161, V=28941.13871, W=25563.2377, X=12482.11791, Y=97561.87031, Z=41810.37049, AA=450426.6278, AB=81021.66502, AC=175974.1952, AD=375552.842, AE=96950.98825, AF=201785.8458, AG=12077.8991, AH=37635.23519, AI=42311.50616, AJ=223647.0322, AK=21852.47626, AL=8620.676687, AM=7253.128596, AN=12605.21385, AO=31365.55206, AP=38286.26449, AQ=176491.5523, AR=51004.38892, AS=40595.45302, AT=78137.8452, AU=8691.784898, AV=5593.655204
[20] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input"
    H:AV  ='Main CEA'!H$124   <- as written in H20  fmt 0
        values: H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[21] E="Initial cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:AV  =IF(I7="-",((I16*$H20)/$H7)/'Main CEA'!$H$177,((I16*$H20)/I7)/'Main CEA'!$H$177)   <- as written in I21  fmt #,##0.0
        values: I=10.48909817, J=5.09206482, K=9.497158746, L=4.673627514, M=6.638260777, N=8.707266146, O=15.38049083, P=20.37623065, Q=16.69425369, R=0.5513886674, S=1.984394297, T=0.5069789723, U=0.6455778825, V=1.206265484, W=1.365660215, X=2.796856828, Y=0.3578313596, Z=0.8349769755, AA=0.07750584567, AB=0.430881008, AC=0.1983853181, AD=0.09295814807, AE=0.3600860324, AF=0.1730086497, AG=2.890461031, AH=0.9276067101, AI=0.8250875438, AJ=0.1560972947, AK=1.597562504, AL=4.049646909, AM=4.813191471, AN=2.769544182, AO=1.113026693, AP=0.9118334515, AQ=0.1978037829, AR=0.6844645616, AS=0.8599656882, AT=0.4467834582, AU=4.016516413, AV=6.241124171
[23] C="Adjustments for other benefits"
[24] E="Adjustment to account for mortalities averted after age five" | F="%" | G="input" | H="-"
    I:AV  =SUM('Main CEA'!I167:I169)/'Main CEA'!I166   <- as written in I24  fmt 0%
        values: I=0.1828063546, J=0.1683225749, K=0.1666117175, L=0.16479314, M=0.1608801044, N=0.1983290736, O=0.1924333576, P=0.1974807771, Q=0.1640051924, R=0.1921833775, S=0.1616556967, T=0.266875545, U=0.2572373622, V=0.2168179432, W=0.2529308615, X=0.2824867826, Y=0.2927471828, Z=0.2354177207, AA=0.194000342, AB=0.1910406561, AC=0.2247291316, AD=0.3036858297, AE=0.2082957003, AF=0.287242871, AG=0.16479314, AH=0.2374577033, AI=0.410771191, AJ=0.3086216219, AK=0.2544295256, AL=0.2348104418, AM=0.2348104418, AN=0.2348104418, AO=0.3459739956, AP=0.3010409504, AQ=0.3457601662, AR=0.3129094785, AS=0.3183361207, AT=0.2084988088, AU=0.1653680149, AV=0.2187348509
[25] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AV  ='Main CEA'!I170/SUM('Main CEA'!I166:I169)   <- as written in I25  fmt 0%
        values: I=0.2802178229, J=0.2827472661, K=0.2828406239, L=0.2837290535, M=0.2849654572, N=0.2779754152, O=0.2789453801, P=0.278460293, Q=0.2838368371, R=0.2757630444, S=0.2827747483, T=0.2628328414, U=0.2665793389, V=0.2715099633, W=0.2677307929, X=0.2648971955, Y=0.2581308282, Z=0.2704036639, AA=0.276325172, AB=0.2742039295, AC=0.2688583817, AD=0.256859712, AE=0.2755268942, AF=0.2600013693, AG=0.2837290535, AH=0.2715507785, AI=0.2443612111, AJ=0.2608163689, AK=0.2686033082, AL=0.2707726727, AM=0.2707726727, AN=0.2707726727, AO=0.252761735, AP=0.2596611932, AQ=0.2507611977, AR=0.2567758961, AS=0.2589662115, AT=0.2726503718, AU=0.2824303698, AV=0.2739450561
[26] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AV  ='Main CEA'!I171/SUM('Main CEA'!I166:I170)   <- as written in I26  fmt 0%
        values: I=0.04675478943, J=0.09731145904, K=0.05224792387, L=0.1062638393, M=0.07499436694, N=0.05569053102, O=0.03165960299, P=0.02380576441, Q=0.02976665367, R=0.8855046744, S=0.2511342664, T=0.9155709541, U=0.7223762394, V=0.3978995975, W=0.3423457732, X=0.1636754, Y=1.275980305, Z=0.566671942, AA=6.287261571, AB=1.13563533, AC=2.408790583, AD=4.875448355, AE=1.338112563, AF=2.646442393, AG=0.1718195118, AH=0.5087844396, AI=0.5126945438, AJ=2.883370607, AK=0.2921001688, AL=0.116862845, AM=0.09832421212, AN=0.1708776708, AO=0.3956863283, AP=0.4969372322, AQ=2.230412096, AR=0.6575339481, AS=0.5202839446, AT=1.080710455, AU=0.1237130003, AV=0.07663709294
[28] C="Percentage of program impact coming from different benefits"
[29] E="Mortalities averted before age five" | F="%" | G="input" | H="-"
    I:AV  =1-SUM(I30:I32)   <- as written in I29  fmt 0%
        values: I=0.6308956387, J=0.6080877007, K=0.6350133914, L=0.6045317413, M=0.6236127563, N=0.6185357107, O=0.635590593, P=0.6380087501, Q=0.6498250149, R=0.348705909, S=0.5363746603, T=0.3263036534, U=0.3646047282, V=0.4623582885, W=0.4690092999, X=0.5297366478, Y=0.2701419909, Z=0.4066926937, AA=0.09004712592, AB=0.3085370883, AC=0.1887758688, AD=0.1038721776, AE=0.2775055891, AF=0.169082683, AG=0.5707121263, AH=0.4212197557, AI=0.3765699946, AJ=0.1560720844, AK=0.486330727, AL=0.5706003009, AM=0.580231473, AN=0.544277418, AO=0.4249198571, AP=0.4076164415, AQ=0.1839077382, AR=0.365632626, AS=0.3963100312, AT=0.3124877631, AU=0.5954533, AV=0.5982335061
[30] E="Mortalities averted after age five" | F="%" | G="input" | H="-"
    I:AV  =I24/((1+I24)*(1+I25)*(1+I26))   <- as written in I30  fmt 0%
        values: I=0.1153317318, J=0.1023548876, K=0.1058006718, L=0.0996226839, M=0.1003268853, N=0.1226736145, O=0.1223088318, P=0.1259944638, Q=0.1065746766, R=0.06701547936, S=0.0867080194, T=0.08708246532, U=0.09378995852, V=0.1002475731, W=0.1186269263, X=0.1496436013, Y=0.07908330679, Z=0.09574266697, AA=0.01746917322, AB=0.05894312777, AC=0.04242343705, AD=0.03154450844, AE=0.05780322103, AF=0.04856779531, AG=0.09404944334, AH=0.1000218758, AI=0.1546841052, AJ=0.04816721981, AK=0.1237368962, AL=0.1339829087, AM=0.1362444085, AN=0.127802021, AO=0.1470112208, AP=0.122709241, AQ=0.06358797012, AR=0.1144099143, AS=0.1261597979, AT=0.06515332638, AU=0.09846893018, AV=0.1308545168
[31] E="Developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AV  =I25/((1+I25)*(1+I26))   <- as written in I31  fmt 0%
        values: I=0.2091062092, J=0.2008756995, K=0.2095323118, L=0.1997890686, M=0.206297791, N=0.2060379699, O=0.2114125431, P=0.2127445588, Q=0.214694096, R=0.1146405957, S=0.1761920479, T=0.1086514482, U=0.1221985525, V=0.1527530968, W=0.1573283128, X=0.1799659226, Y=0.09014581531, Z=0.1358603624, AA=0.02970945985, AB=0.1007645192, AC=0.06215987122, AD=0.03478309097, AE=0.09238659507, AF=0.0565894224, AG=0.188612171, AH=0.1415435708, AI=0.1298178952, AJ=0.05326895372, AK=0.1638661818, AL=0.1907818788, AM=0.1940020894, AN=0.1819807459, AO=0.1445622915, AP=0.1377049995, AQ=0.06206232024, AR=0.1232633534, AS=0.1353020323, AT=0.1029639835, AU=0.1959847121, AV=0.1997300594
[32] E="Consumption benefits" | F="%" | G="input" | H="-"
    I:AV  =I26/(1+I26)   <- as written in I32  fmt 0%
        values: I=0.04466642035, J=0.08868171223, K=0.04965362504, L=0.09605650616, M=0.06976256736, N=0.05275270488, O=0.03068803208, P=0.02325222736, Q=0.02890621245, R=0.469638016, S=0.2007252724, T=0.4779624331, U=0.4194067608, V=0.2846410416, W=0.2550354611, X=0.1406538284, Y=0.560628887, Z=0.361704277, AA=0.862774241, AB=0.5317552647, AC=0.706640823, AD=0.829800223, AE=0.5723045948, AF=0.7257600993, AG=0.1466262595, AH=0.3372147977, AI=0.3389280049, AJ=0.7424917421, AK=0.2260661951, AL=0.1046349116, AM=0.08952202914, AN=0.1459398151, AO=0.2835066306, AP=0.3319693181, AQ=0.6904419714, AR=0.3966941062, AS=0.3422281386, AT=0.5193949271, AU=0.1100930578, AV=0.0711819177
[34] C="Additional adjustments"
[35] E="Adjustment for additional program benefits and downsides" | F="%" | G="input"
    H:AV  ='Main CEA'!H228   <- as written in H35  fmt 0%
        values: H=-, I=0.503, J=0.503, K=0.503, L=0.503, M=0.503, N=0.503, O=0.503, P=0.503, Q=0.503, R=0.3163333333, S=0.3163333333, T=0.3163333333, U=0.3163333333, V=0.3163333333, W=0.3163333333, X=0.3163333333, Y=0.3163333333, Z=0.3163333333, AA=0.3163333333, AB=0.3163333333, AC=0.3163333333, AD=0.3163333333, AE=0.3163333333, AF=0.3163333333, AG=0.3163333333, AH=0.3163333333, AI=0.3163333333, AJ=0.3163333333, AK=0.3163333333, AL=0.353, AM=0.393, AN=0.353, AO=0.3163333333, AP=0.3163333333, AQ=0.3163333333, AR=0.3163333333, AS=0.3163333333, AT=0.3163333333, AU=0.203, AV=0.393
[36] E="Adjustment for grantee-level factors" | F="%" | G="input"
    H:AV  ='Main CEA'!H208   <- as written in H36  fmt 0%
        values: H=-0.07, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[37] E="Adjustment for leverage" | F="%" | G="input"
    H:AV  =LeverageFunging!H95   <- as written in H37  fmt 0%
        values: H=-, I=-0.04421833055, J=-0.05685457843, K=-0.0377404287, L=-0.08094931709, M=-0.062527746, N=-0.05343454263, O=-0.04603517759, P=-0.03918562727, Q=-0.03176670886, R=-0.1029801284, S=-0.06464919851, T=-0.1338738817, U=-0.1440989235, V=-0.1131989389, W=-0.1018241225, X=-0.1391802151, Y=-0.08306932664, Z=-0.1330180799, AA=-0.01744183793, AB=-0.09376172634, AC=-0.06945910631, AD=-0.0492266479, AE=-0.09531348608, AF=-0.08848526431, AG=-0.0872578047, AH=-0.1177754266, AI=-0.2138327328, AJ=-0.1086785193, AK=-0.1267130231, AL=-0.09904028638, AM=-0.09782004392, AN=-0.0944713686, AO=-0.1995369413, AP=-0.1704418911, AQ=-0.1347357852, AR=-0.2110880744, AS=-0.1313847769, AT=-0.1011726184, AU=-0.07271630744, AV=-0.06242416514
[38] E="Adjustment for funging" | F="%" | G="input"
    H:AV  =LeverageFunging!H96   <- as written in H38  fmt 0%
        values: H=-, I=-0.0934652923, J=-0.08702584485, K=-0.0927356631, L=-0.08594691079, M=-0.08979372015, N=-0.092282267, O=-0.09551033376, P=-0.09659819372, Q=-0.09577101439, R=-0.02154847982, S=-0.06646948879, T=-0.02015791271, U=-0.02993944946, V=-0.05245162943, W=-0.05739714644, X=-0.07650423033, Y=-0.006348747455, Z=-0.0395784638, AA=0.04412366221, AB=-0.0111719932, AC=0.01804207687, AD=0.03861545855, AE=-0.004398358018, AF=0.02123589048, AG=-0.07550655492, AH=-0.04366935255, AI=-0.04338316679, AJ=0.0240308576, AK=-0.06223636916, AL=-0.08299475815, AM=-0.08586867779, AN=-0.07628189469, AO=-0.05264112914, AP=-0.04454559305, AQ=0.01533611082, AR=-0.03373352535, AS=-0.04283189007, AT=-0.01323674784, AU=-0.07987674156, AV=-0.08876371968
[40] C="Final cost-effectiveness estimate"
[41] E="Final cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:AV  =I21/I29*(1+I35)*(1+$H36)*(1+SUM(I37:I38))   <- as written in I41  fmt #,##0.0
        values: I=20.03960646, J=10.02083846, K=18.1775049, L=9.002767152, M=12.61282684, N=16.80973361, O=29.03701301, P=38.57993882, Q=31.32991169, R=1.694686289, S=3.935219868, T=1.609054963, U=1.790338065, V=2.664778133, W=2.997034537, X=5.069321927, Y=1.476570392, Z=2.079573564, AA=1.081805798, AB=1.530220442, AC=1.220357858, AD=1.083937019, AE=1.430095056, AF=1.168377171, AG=5.190946506, AH=2.260662053, AI=1.992350509, AJ=1.120746184, AK=3.261541663, AL=7.304670065, AM=8.772466493, AN=5.309486223, AO=2.397980114, AP=2.149756328, AQ=1.159477323, AR=1.730630738, AS=2.193617991, AT=1.550050732, AU=6.395027811, AV=11.47196265
[42] E="Final cost per life saved" | F="$" | G="calc" | H="-"
    I:AV  =I19*('Main CEA'!I48/SUM('Main CEA'!I48,'Main CEA'!I61,'Main CEA'!I74,'Main CEA'!I87))/(1+'Main CEA'!I256)   <- as written in I42  fmt "$"#,##0
        values: I=2684.193824, J=5642.026751, K=3012.074875, L=6404.565903, M=4453.377331, N=3216.578699, O=1816.379076, P=1367.637302, Q=1705.7966, R=58077.46405, S=16966.03167, T=59695.31512, U=49020.08763, V=27062.08043, W=22900.33035, X=11556.73894, Y=76072.13271, Z=39024.39978, AA=369014.152, AB=73062.13788, AC=145594.8559, AD=277497.3748, AE=86275.20635, AF=159193.8012, AG=12137.60701, AH=34370.86074, AI=36436.56614, AJ=179135.2729, AK=20557.69066, AL=7853.199628, AM=6385.589445, AN=11326.77893, AO=28422.137, AP=34613.74019, AQ=135504.8934, AR=47398.97293, AS=35057.38989, AT=69644.91839, AU=9695.897255, AV=4825.639982
[44] A="25th percentile values (from sensitivity analysis)"
[46] C="Under-five mortality benefits"
[47] E="Cost per child reached" | F="$" | G="input" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!F27   <- as written in I47  (pattern 1 of 10 in this row)  fmt "$"#,##0.00
        values: I=14.57007199
    J  ='Confidence intervals'!I27   <- as written in J47  (pattern 2 of 10 in this row)  fmt "$"#,##0.00
        values: J=14.57007199
    K,AL,AU  ='Confidence intervals'!L27   <- as written in K47  (pattern 3 of 10 in this row)  fmt "$"#,##0.00
        values: K=14.57007199, AL=14.57007199, AU=14.57007199
    L,AG,AM,AV  ='Confidence intervals'!O27   <- as written in L47  (pattern 4 of 10 in this row)  fmt "$"#,##0.00
        values: L=14.57007199, AG=14.57007199, AM=14.57007199, AV=14.57007199
    M,AN  ='Confidence intervals'!R27   <- as written in M47  (pattern 5 of 10 in this row)  fmt "$"#,##0.00
        values: M=14.57007199, AN=14.57007199
    N  ='Confidence intervals'!U27   <- as written in N47  (pattern 6 of 10 in this row)  fmt "$"#,##0.00
        values: N=14.57007199
    O  ='Confidence intervals'!X27   <- as written in O47  (pattern 7 of 10 in this row)  fmt "$"#,##0.00
        values: O=14.57007199
    P  ='Confidence intervals'!AA27   <- as written in P47  (pattern 8 of 10 in this row)  fmt "$"#,##0.00
        values: P=14.57007199
    Q  ='Confidence intervals'!AD27   <- as written in Q47  (pattern 9 of 10 in this row)  fmt "$"#,##0.00
        values: Q=14.57007199
    S  ='Confidence intervals'!AG27   <- as written in S47  (pattern 10 of 10 in this row)  fmt "$"#,##0.00
        values: S=14.57007199
[48] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!F28   <- as written in I48  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.692558289
    J  ='Confidence intervals'!I28   <- as written in J48  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.7920423145
    K,AL,AU  ='Confidence intervals'!L28   <- as written in K48  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.729119993, AL=0.7565183762, AU=0.8109773084
    L,AG,AM,AV  ='Confidence intervals'!O28   <- as written in L48  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.7159752485, AG=0.8122349476, AM=0.7294654957, AV=0.7207371277
    M,AN  ='Confidence intervals'!R28   <- as written in M48  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.707456005, AN=0.8018732483
    N  ='Confidence intervals'!U28   <- as written in N48  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.6483833026
    O  ='Confidence intervals'!X28   <- as written in O48  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.5035289776
    P  ='Confidence intervals'!AA28   <- as written in P48  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.4108121793
    Q  ='Confidence intervals'!AD28   <- as written in Q48  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.6355057576
    S  ='Confidence intervals'!AG28   <- as written in S48  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.8998615072
[49] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!F29   <- as written in I49  (pattern 1 of 10 in this row)  fmt 0.00%
        values: I=0.03674776638
    J  ='Confidence intervals'!I29   <- as written in J49  (pattern 2 of 10 in this row)  fmt 0.00%
        values: J=0.02729496367
    K,AL,AU  ='Confidence intervals'!L29   <- as written in K49  (pattern 3 of 10 in this row)  fmt 0.00%
        values: K=0.04111092574, AL=0.01624327668, AU=0.02666786588
    L,AG,AM,AV  ='Confidence intervals'!O29   <- as written in L49  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.01848611297, AG=0.01848611297, AM=0.01624327668, AV=0.02432191935
    M,AN  ='Confidence intervals'!R29   <- as written in M49  (pattern 5 of 10 in this row)  fmt 0.00%
        values: M=0.02601600689, AN=0.01624327668
    N  ='Confidence intervals'!U29   <- as written in N49  (pattern 6 of 10 in this row)  fmt 0.00%
        values: N=0.02854303973
    O  ='Confidence intervals'!X29   <- as written in O49  (pattern 7 of 10 in this row)  fmt 0.00%
        values: O=0.03328681591
    P  ='Confidence intervals'!AA29   <- as written in P49  (pattern 8 of 10 in this row)  fmt 0.00%
        values: P=0.04134497694
    Q  ='Confidence intervals'!AD29   <- as written in Q49  (pattern 9 of 10 in this row)  fmt 0.00%
        values: Q=0.05055237122
    S  ='Confidence intervals'!AG29   <- as written in S49  (pattern 10 of 10 in this row)  fmt 0.00%
        values: S=0.02478051421
[50] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!F30   <- as written in I50  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.4180448395
    J  ='Confidence intervals'!I30   <- as written in J50  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.4219071499
    K,AL,AU  ='Confidence intervals'!L30   <- as written in K50  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.4406740009, AL=0.4242347904, AU=0.4130661535
    L,AG,AM,AV  ='Confidence intervals'!O30   <- as written in L50  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.4349696419, AG=0.4349696419, AM=0.4242347904, AV=0.4577481956
    M,AN  ='Confidence intervals'!R30   <- as written in M50  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.4127624751, AN=0.4242347904
    N  ='Confidence intervals'!U30   <- as written in N50  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.436657667
    O  ='Confidence intervals'!X30   <- as written in O50  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.4465951619
    P  ='Confidence intervals'!AA30   <- as written in P50  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.4240096179
    Q  ='Confidence intervals'!AD30   <- as written in Q50  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.4356937212
    S  ='Confidence intervals'!AG30   <- as written in S50  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.4116105761
[51]
    I  ='Confidence intervals'!F31   <- as written in I51  (pattern 1 of 8 in this row)  fmt #,##0.0
        values: I=
    J  ='Confidence intervals'!I31   <- as written in J51  (pattern 2 of 8 in this row)  fmt #,##0.0
        values: J=
    K  ='Confidence intervals'!L31   <- as written in K51  (pattern 3 of 8 in this row)  fmt #,##0.0
        values: K=
    M  ='Confidence intervals'!R31   <- as written in M51  (pattern 4 of 8 in this row)  fmt #,##0.0
        values: M=
    N  ='Confidence intervals'!U31   <- as written in N51  (pattern 5 of 8 in this row)  fmt #,##0.0
        values: N=
    O  ='Confidence intervals'!X31   <- as written in O51  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: O=
    P  ='Confidence intervals'!AA31   <- as written in P51  (pattern 7 of 8 in this row)  fmt #,##0.0
        values: P=
    Q  ='Confidence intervals'!AD31   <- as written in Q51  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=
    L  EMPTY (no value, no formula)
[52] C="Adjustments for other benefits"
    I  ='Confidence intervals'!F32   <- as written in I52  (pattern 1 of 8 in this row)  fmt #,##0.0
        values: I=
    J  ='Confidence intervals'!I32   <- as written in J52  (pattern 2 of 8 in this row)  fmt #,##0.0
        values: J=
    K  ='Confidence intervals'!L32   <- as written in K52  (pattern 3 of 8 in this row)  fmt #,##0.0
        values: K=
    M  ='Confidence intervals'!R32   <- as written in M52  (pattern 4 of 8 in this row)  fmt #,##0.0
        values: M=
    N  ='Confidence intervals'!U32   <- as written in N52  (pattern 5 of 8 in this row)  fmt #,##0.0
        values: N=
    O  ='Confidence intervals'!X32   <- as written in O52  (pattern 6 of 8 in this row)  fmt #,##0.0
        values: O=
    P  ='Confidence intervals'!AA32   <- as written in P52  (pattern 7 of 8 in this row)  fmt #,##0.0
        values: P=
    Q  ='Confidence intervals'!AD32   <- as written in Q52  (pattern 8 of 8 in this row)  fmt #,##0.0
        values: Q=
    L  EMPTY (no value, no formula)
[53] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!F33   <- as written in I53  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.07312254183
    J  ='Confidence intervals'!I33   <- as written in J53  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.06732902998
    K,AL,AU  ='Confidence intervals'!L33   <- as written in K53  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.066644687, AL=0.09392417671, AU=0.06614720596
    L,AG,AM,AV  ='Confidence intervals'!O33   <- as written in L53  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.06591725601, AG=0.06591725601, AM=0.09392417671, AV=0.08749394037
    M,AN  ='Confidence intervals'!R33   <- as written in M53  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.06435204177, AN=0.09392417671
    N  ='Confidence intervals'!U33   <- as written in N53  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.07933162945
    O  ='Confidence intervals'!X33   <- as written in O53  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.07697334302
    P  ='Confidence intervals'!AA33   <- as written in P53  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.07899231083
    Q  ='Confidence intervals'!AD33   <- as written in Q53  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.06560207696
    S  ='Confidence intervals'!AG33   <- as written in S53  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.06466227868
[54] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!F34   <- as written in I54  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0
    J  ='Confidence intervals'!I34   <- as written in J54  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0
    K,AL,AU  ='Confidence intervals'!L34   <- as written in K54  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0, AL=0, AU=0
    L,AG,AM,AV  ='Confidence intervals'!O34   <- as written in L54  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0, AG=0, AM=0, AV=0
    M,AN  ='Confidence intervals'!R34   <- as written in M54  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0, AN=0
    N  ='Confidence intervals'!U34   <- as written in N54  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0
    O  ='Confidence intervals'!X34   <- as written in O54  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0
    P  ='Confidence intervals'!AA34   <- as written in P54  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0
    Q  ='Confidence intervals'!AD34   <- as written in Q54  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0
    S  ='Confidence intervals'!AG34   <- as written in S54  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0
[55] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!F35   <- as written in I55  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.02337739471
    J  ='Confidence intervals'!I35   <- as written in J55  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.04865572952
    K,AL,AU  ='Confidence intervals'!L35   <- as written in K55  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.02612396193, AL=0.05843142252, AU=0.06185650014
    L,AG,AM,AV  ='Confidence intervals'!O35   <- as written in L55  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.05313191965, AG=0.08590975588, AM=0.04916210606, AV=0.03831854647
    M,AN  ='Confidence intervals'!R35   <- as written in M55  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.03749718347, AN=0.08543883542
    N  ='Confidence intervals'!U35   <- as written in N55  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.02784526551
    O  ='Confidence intervals'!X35   <- as written in O55  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.0158298015
    P  ='Confidence intervals'!AA35   <- as written in P55  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.0119028822
    Q  ='Confidence intervals'!AD35   <- as written in Q55  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.01488332683
    S  ='Confidence intervals'!AG35   <- as written in S55  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.1255671332
[56] R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!F36   <- as written in I56  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=
    J  ='Confidence intervals'!I36   <- as written in J56  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=
    K,AL,AU  ='Confidence intervals'!L36   <- as written in K56  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=, AU=
    M  ='Confidence intervals'!R36   <- as written in M56  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: M=
    N  ='Confidence intervals'!U36   <- as written in N56  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: N=
    O  ='Confidence intervals'!X36   <- as written in O56  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: O=
    P  ='Confidence intervals'!AA36   <- as written in P56  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: P=
    Q  ='Confidence intervals'!AD36   <- as written in Q56  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: Q=
    S  ='Confidence intervals'!AG36   <- as written in S56  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: S=
    AG,AV  ='Confidence intervals'!AJ36   <- as written in AG56  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=, AV=
    L,AM:AN  EMPTY (no value, no formula)
[57] C="Additional adjustments" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!F37   <- as written in I57  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=
    J  ='Confidence intervals'!I37   <- as written in J57  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=
    K,AL,AU  ='Confidence intervals'!L37   <- as written in K57  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=, AU=
    M  ='Confidence intervals'!R37   <- as written in M57  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: M=
    N  ='Confidence intervals'!U37   <- as written in N57  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: N=
    O  ='Confidence intervals'!X37   <- as written in O57  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: O=
    P  ='Confidence intervals'!AA37   <- as written in P57  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: P=
    Q  ='Confidence intervals'!AD37   <- as written in Q57  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: Q=
    S  ='Confidence intervals'!AG37   <- as written in S57  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: S=
    AG,AV  ='Confidence intervals'!AJ37   <- as written in AG57  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=, AV=
    L,AM:AN  EMPTY (no value, no formula)
[58] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!F38   <- as written in I58  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.22635
    J  ='Confidence intervals'!I38   <- as written in J58  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.22635
    K,AL,AU  ='Confidence intervals'!L38   <- as written in K58  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.22635, AL=0.15885, AU=0.09135
    L,AG,AM,AV  ='Confidence intervals'!O38   <- as written in L58  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.22635, AG=0.14235, AM=0.17685, AV=0.17685
    M,AN  ='Confidence intervals'!R38   <- as written in M58  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.22635, AN=0.14235
    N  ='Confidence intervals'!U38   <- as written in N58  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.22635
    O  ='Confidence intervals'!X38   <- as written in O58  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.22635
    P  ='Confidence intervals'!AA38   <- as written in P58  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.22635
    Q  ='Confidence intervals'!AD38   <- as written in Q58  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.22635
    S  ='Confidence intervals'!AG38   <- as written in S58  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.14235
[59] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!F39   <- as written in I59  (pattern 1 of 10 in this row)  fmt 0%
        values: I=-0.119
    J  ='Confidence intervals'!I39   <- as written in J59  (pattern 2 of 10 in this row)  fmt 0%
        values: J=-0.119
    K,AL,AU  ='Confidence intervals'!L39   <- as written in K59  (pattern 3 of 10 in this row)  fmt 0%
        values: K=-0.119, AL=-0.119, AU=-0.119
    L,AG,AM,AV  ='Confidence intervals'!O39   <- as written in L59  (pattern 4 of 10 in this row)  fmt 0%
        values: L=-0.119, AG=-0.119, AM=-0.119, AV=-0.119
    M,AN  ='Confidence intervals'!R39   <- as written in M59  (pattern 5 of 10 in this row)  fmt 0%
        values: M=-0.119, AN=-0.119
    N  ='Confidence intervals'!U39   <- as written in N59  (pattern 6 of 10 in this row)  fmt 0%
        values: N=-0.119
    O  ='Confidence intervals'!X39   <- as written in O59  (pattern 7 of 10 in this row)  fmt 0%
        values: O=-0.119
    P  ='Confidence intervals'!AA39   <- as written in P59  (pattern 8 of 10 in this row)  fmt 0%
        values: P=-0.119
    Q  ='Confidence intervals'!AD39   <- as written in Q59  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=-0.119
    S  ='Confidence intervals'!AG39   <- as written in S59  (pattern 10 of 10 in this row)  fmt 0%
        values: S=-0.119
[60] E="Adjustment for funging" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!F40   <- as written in I60  (pattern 1 of 10 in this row)  fmt 0%
        values: I=-0.1588909969
    J  ='Confidence intervals'!I40   <- as written in J60  (pattern 2 of 10 in this row)  fmt 0%
        values: J=-0.1479439363
    K,AL,AU  ='Confidence intervals'!L40   <- as written in K60  (pattern 3 of 10 in this row)  fmt 0%
        values: K=-0.1576506273, AL=-0.1410910889, AU=-0.1357904607
    L,AG,AM,AV  ='Confidence intervals'!O40   <- as written in L60  (pattern 4 of 10 in this row)  fmt 0%
        values: L=-0.1461097483, AG=-0.1283611434, AM=-0.1459767522, AV=-0.1508983235
    M,AN  ='Confidence intervals'!R40   <- as written in M60  (pattern 5 of 10 in this row)  fmt 0%
        values: M=-0.1526493243, AN=-0.129679221
    N  ='Confidence intervals'!U40   <- as written in N60  (pattern 6 of 10 in this row)  fmt 0%
        values: N=-0.1568798539
    O  ='Confidence intervals'!X40   <- as written in O60  (pattern 7 of 10 in this row)  fmt 0%
        values: O=-0.1623675674
    P  ='Confidence intervals'!AA40   <- as written in P60  (pattern 8 of 10 in this row)  fmt 0%
        values: P=-0.1642169293
    Q  ='Confidence intervals'!AD40   <- as written in Q60  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=-0.1628107245
    S  ='Confidence intervals'!AG40   <- as written in S60  (pattern 10 of 10 in this row)  fmt 0%
        values: S=-0.112998131
[62] A="75th percentile values (from sensitivity analysis)"
[64] C="Under-five mortality benefits"
[65] E="Cost per child reached" | F="$" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!H27   <- as written in I65  (pattern 1 of 10 in this row)  fmt "$"#,##0.00
        values: I=21.85510798
    J  ='Confidence intervals'!K27   <- as written in J65  (pattern 2 of 10 in this row)  fmt "$"#,##0.00
        values: J=21.85510798
    K,AL,AU  ='Confidence intervals'!N27   <- as written in K65  (pattern 3 of 10 in this row)  fmt "$"#,##0.00
        values: K=21.85510798, AL=21.85510798, AU=21.85510798
    L,AG,AM,AV  ='Confidence intervals'!Q27   <- as written in L65  (pattern 4 of 10 in this row)  fmt "$"#,##0.00
        values: L=21.85510798, AG=21.85510798, AM=21.85510798, AV=21.85510798
    M,AN  ='Confidence intervals'!T27   <- as written in M65  (pattern 5 of 10 in this row)  fmt "$"#,##0.00
        values: M=21.85510798, AN=21.85510798
    N  ='Confidence intervals'!W27   <- as written in N65  (pattern 6 of 10 in this row)  fmt "$"#,##0.00
        values: N=21.85510798
    O  ='Confidence intervals'!Z27   <- as written in O65  (pattern 7 of 10 in this row)  fmt "$"#,##0.00
        values: O=21.85510798
    P  ='Confidence intervals'!AC27   <- as written in P65  (pattern 8 of 10 in this row)  fmt "$"#,##0.00
        values: P=21.85510798
    Q  ='Confidence intervals'!AF27   <- as written in Q65  (pattern 9 of 10 in this row)  fmt "$"#,##0.00
        values: Q=21.85510798
    S  ='Confidence intervals'!AI27   <- as written in S65  (pattern 10 of 10 in this row)  fmt "$"#,##0.00
        values: S=21.85510798
[66] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!H28   <- as written in I66  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.9369906263
    J  ='Confidence intervals'!K28   <- as written in J66  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.9680517177
    K,AL,AU  ='Confidence intervals'!N28   <- as written in K66  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.9864564612, AL=0.9246335709, AU=0.9911944881
    L,AG,AM,AV  ='Confidence intervals'!Q28   <- as written in L66  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.968672395, AG=0.9927316026, AM=0.8915689392, AV=0.9751149374
    M,AN  ='Confidence intervals'!T28   <- as written in M66  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.9571463598, AN=0.9800673035
    N  ='Confidence intervals'!W28   <- as written in N66  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.9725749539
    O  ='Confidence intervals'!Z28   <- as written in O66  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.935125244
    P  ='Confidence intervals'!AC28   <- as written in P66  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.9585617516
    Q  ='Confidence intervals'!AF28   <- as written in Q66  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.9532586365
    S  ='Confidence intervals'!AI28   <- as written in S66  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.9945837711
[67] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!H29   <- as written in I67  (pattern 1 of 10 in this row)  fmt 0.00%
        values: I=0.07632228402
    J  ='Confidence intervals'!K29   <- as written in J67  (pattern 2 of 10 in this row)  fmt 0.00%
        values: J=0.05668953993
    K,AL,AU  ='Confidence intervals'!N29   <- as written in K67  (pattern 3 of 10 in this row)  fmt 0.00%
        values: K=0.08538423039, AL=0.03373603619, AU=0.05538710605
    L,AG,AM,AV  ='Confidence intervals'!Q29   <- as written in L67  (pattern 4 of 10 in this row)  fmt 0.00%
        values: L=0.03839423462, AG=0.03839423462, AM=0.03373603619, AV=0.05051475558
    M,AN  ='Confidence intervals'!T29   <- as written in M67  (pattern 5 of 10 in this row)  fmt 0.00%
        values: M=0.05403324508, AN=0.03373603619
    N  ='Confidence intervals'!W29   <- as written in N67  (pattern 6 of 10 in this row)  fmt 0.00%
        values: N=0.0592816979
    O  ='Confidence intervals'!Z29   <- as written in O67  (pattern 7 of 10 in this row)  fmt 0.00%
        values: O=0.06913415613
    P  ='Confidence intervals'!AC29   <- as written in P67  (pattern 8 of 10 in this row)  fmt 0.00%
        values: P=0.08587033673
    Q  ='Confidence intervals'!AF29   <- as written in Q67  (pattern 9 of 10 in this row)  fmt 0.00%
        values: Q=0.1049933864
    S  ='Confidence intervals'!AI29   <- as written in S67  (pattern 10 of 10 in this row)  fmt 0.00%
        values: S=0.05146722182
[68] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!H30   <- as written in I68  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.6270672593
    J  ='Confidence intervals'!K30   <- as written in J68  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.6328607249
    K,AL,AU  ='Confidence intervals'!N30   <- as written in K68  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.6610110014, AL=0.6363521856, AU=0.6195992303
    L,AG,AM,AV  ='Confidence intervals'!Q30   <- as written in L68  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.6524544628, AG=0.6524544628, AM=0.6363521856, AV=0.6866222933
    M,AN  ='Confidence intervals'!T30   <- as written in M68  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.6191437127, AN=0.6363521856
    N  ='Confidence intervals'!W30   <- as written in N68  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.6549865005
    O  ='Confidence intervals'!Z30   <- as written in O68  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.6698927429
    P  ='Confidence intervals'!AC30   <- as written in P68  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.6360144269
    Q  ='Confidence intervals'!AF30   <- as written in Q68  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.6535405818
    S  ='Confidence intervals'!AI30   <- as written in S68  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.6174158641
[69] R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!H31   <- as written in I69  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=
    J  ='Confidence intervals'!K31   <- as written in J69  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=
    K,AL,AU  ='Confidence intervals'!N31   <- as written in K69  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=, AU=
    M  ='Confidence intervals'!T31   <- as written in M69  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: M=
    N  ='Confidence intervals'!W31   <- as written in N69  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: N=
    O  ='Confidence intervals'!Z31   <- as written in O69  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: O=
    P  ='Confidence intervals'!AC31   <- as written in P69  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: P=
    Q  ='Confidence intervals'!AF31   <- as written in Q69  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: Q=
    S  ='Confidence intervals'!AI31   <- as written in S69  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: S=
    AG,AV  ='Confidence intervals'!AL31   <- as written in AG69  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=, AV=
    L,AM:AN  EMPTY (no value, no formula)
[70] C="Adjustments for other benefits" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!H32   <- as written in I70  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=
    J  ='Confidence intervals'!K32   <- as written in J70  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=
    K,AL,AU  ='Confidence intervals'!N32   <- as written in K70  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=, AU=
    M  ='Confidence intervals'!T32   <- as written in M70  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: M=
    N  ='Confidence intervals'!W32   <- as written in N70  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: N=
    O  ='Confidence intervals'!Z32   <- as written in O70  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: O=
    P  ='Confidence intervals'!AC32   <- as written in P70  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: P=
    Q  ='Confidence intervals'!AF32   <- as written in Q70  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: Q=
    S  ='Confidence intervals'!AI32   <- as written in S70  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: S=
    AG,AV  ='Confidence intervals'!AL32   <- as written in AG70  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=, AV=
    L,AM:AN  EMPTY (no value, no formula)
[71] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!H33   <- as written in I71  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.2924901673
    J  ='Confidence intervals'!K33   <- as written in J71  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.2693161199
    K,AL,AU  ='Confidence intervals'!N33   <- as written in K71  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.266578748, AL=0.3756967068, AU=0.2645888238
    L,AG,AM,AV  ='Confidence intervals'!Q33   <- as written in L71  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.2636690241, AG=0.2636690241, AM=0.3756967068, AV=0.3499757615
    M,AN  ='Confidence intervals'!T33   <- as written in M71  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.2574081671, AN=0.3756967068
    N  ='Confidence intervals'!W33   <- as written in N71  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.3173265178
    O  ='Confidence intervals'!Z33   <- as written in O71  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.3078933721
    P  ='Confidence intervals'!AC33   <- as written in P71  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.3159692433
    Q  ='Confidence intervals'!AF33   <- as written in Q71  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.2624083078
    S  ='Confidence intervals'!AI33   <- as written in S71  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.2586491147
[72] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!H34   <- as written in I72  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.5604356459
    J  ='Confidence intervals'!K34   <- as written in J72  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.5654945322
    K,AL,AU  ='Confidence intervals'!N34   <- as written in K72  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.5656812478, AL=0.5415453454, AU=0.5648607396
    L,AG,AM,AV  ='Confidence intervals'!Q34   <- as written in L72  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.567458107, AG=0.567458107, AM=0.5415453454, AV=0.5478901123
    M,AN  ='Confidence intervals'!T34   <- as written in M72  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.5699309144, AN=0.5415453454
    N  ='Confidence intervals'!W34   <- as written in N72  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.5559508305
    O  ='Confidence intervals'!Z34   <- as written in O72  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.5578907601
    P  ='Confidence intervals'!AC34   <- as written in P72  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.5569205861
    Q  ='Confidence intervals'!AF34   <- as written in Q72  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.5676736742
    S  ='Confidence intervals'!AI34   <- as written in S72  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.5655494967
[73] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!H35   <- as written in I73  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.07013218414
    J  ='Confidence intervals'!K35   <- as written in J73  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.1459671886
    K,AL,AU  ='Confidence intervals'!N35   <- as written in K73  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.0783718858, AL=0.1752942675, AU=0.1855695004
    L,AG,AM,AV  ='Confidence intervals'!Q35   <- as written in L73  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.1593957589, AG=0.2577292676, AM=0.1474863182, AV=0.1149556394
    M,AN  ='Confidence intervals'!T35   <- as written in M73  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.1124915504, AN=0.2563165063
    N  ='Confidence intervals'!W35   <- as written in N73  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.08353579654
    O  ='Confidence intervals'!Z35   <- as written in O73  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.04748940449
    P  ='Confidence intervals'!AC35   <- as written in P73  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.03570864661
    Q  ='Confidence intervals'!AF35   <- as written in Q73  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.0446499805
    S  ='Confidence intervals'!AI35   <- as written in S73  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.3767013996
[74] R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!H36   <- as written in I74  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=
    J  ='Confidence intervals'!K36   <- as written in J74  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=
    K,AL,AU  ='Confidence intervals'!N36   <- as written in K74  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=, AU=
    M  ='Confidence intervals'!T36   <- as written in M74  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: M=
    N  ='Confidence intervals'!W36   <- as written in N74  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: N=
    O  ='Confidence intervals'!Z36   <- as written in O74  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: O=
    P  ='Confidence intervals'!AC36   <- as written in P74  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: P=
    Q  ='Confidence intervals'!AF36   <- as written in Q74  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: Q=
    S  ='Confidence intervals'!AI36   <- as written in S74  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: S=
    AG,AV  ='Confidence intervals'!AL36   <- as written in AG74  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=, AV=
    L,AM:AN  EMPTY (no value, no formula)
[75] C="Additional adjustments" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!H37   <- as written in I75  (pattern 1 of 10 in this row)  fmt #,##0.0
        values: I=
    J  ='Confidence intervals'!K37   <- as written in J75  (pattern 2 of 10 in this row)  fmt #,##0.0
        values: J=
    K,AL,AU  ='Confidence intervals'!N37   <- as written in K75  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: K=, AL=, AU=
    M  ='Confidence intervals'!T37   <- as written in M75  (pattern 4 of 10 in this row)  fmt #,##0.0
        values: M=
    N  ='Confidence intervals'!W37   <- as written in N75  (pattern 5 of 10 in this row)  fmt #,##0.0
        values: N=
    O  ='Confidence intervals'!Z37   <- as written in O75  (pattern 6 of 10 in this row)  fmt #,##0.0
        values: O=
    P  ='Confidence intervals'!AC37   <- as written in P75  (pattern 7 of 10 in this row)  fmt #,##0.0
        values: P=
    Q  ='Confidence intervals'!AF37   <- as written in Q75  (pattern 8 of 10 in this row)  fmt #,##0.0
        values: Q=
    S  ='Confidence intervals'!AI37   <- as written in S75  (pattern 9 of 10 in this row)  fmt #,##0.0
        values: S=
    AG,AV  ='Confidence intervals'!AL37   <- as written in AG75  (pattern 10 of 10 in this row)  fmt #,##0.0
        values: AG=, AV=
    L,AM:AN  EMPTY (no value, no formula)
[76] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!H38   <- as written in I76  (pattern 1 of 10 in this row)  fmt 0%
        values: I=0.77965
    J  ='Confidence intervals'!K38   <- as written in J76  (pattern 2 of 10 in this row)  fmt 0%
        values: J=0.77965
    K,AL,AU  ='Confidence intervals'!N38   <- as written in K76  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.77965, AL=0.54715, AU=0.31465
    L,AG,AM,AV  ='Confidence intervals'!Q38   <- as written in L76  (pattern 4 of 10 in this row)  fmt 0%
        values: L=0.77965, AG=0.4903166667, AM=0.60915, AV=0.60915
    M,AN  ='Confidence intervals'!T38   <- as written in M76  (pattern 5 of 10 in this row)  fmt 0%
        values: M=0.77965, AN=0.4903166667
    N  ='Confidence intervals'!W38   <- as written in N76  (pattern 6 of 10 in this row)  fmt 0%
        values: N=0.77965
    O  ='Confidence intervals'!Z38   <- as written in O76  (pattern 7 of 10 in this row)  fmt 0%
        values: O=0.77965
    P  ='Confidence intervals'!AC38   <- as written in P76  (pattern 8 of 10 in this row)  fmt 0%
        values: P=0.77965
    Q  ='Confidence intervals'!AF38   <- as written in Q76  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=0.77965
    S  ='Confidence intervals'!AI38   <- as written in S76  (pattern 10 of 10 in this row)  fmt 0%
        values: S=0.4903166667
[77] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!H39   <- as written in I77  (pattern 1 of 10 in this row)  fmt 0%
        values: I=-0.021
    J  ='Confidence intervals'!K39   <- as written in J77  (pattern 2 of 10 in this row)  fmt 0%
        values: J=-0.021
    K,AL,AU  ='Confidence intervals'!N39   <- as written in K77  (pattern 3 of 10 in this row)  fmt 0%
        values: K=-0.021, AL=-0.021, AU=-0.021
    L,AG,AM,AV  ='Confidence intervals'!Q39   <- as written in L77  (pattern 4 of 10 in this row)  fmt 0%
        values: L=-0.021, AG=-0.021, AM=-0.021, AV=-0.021
    M,AN  ='Confidence intervals'!T39   <- as written in M77  (pattern 5 of 10 in this row)  fmt 0%
        values: M=-0.021, AN=-0.021
    N  ='Confidence intervals'!W39   <- as written in N77  (pattern 6 of 10 in this row)  fmt 0%
        values: N=-0.021
    O  ='Confidence intervals'!Z39   <- as written in O77  (pattern 7 of 10 in this row)  fmt 0%
        values: O=-0.021
    P  ='Confidence intervals'!AC39   <- as written in P77  (pattern 8 of 10 in this row)  fmt 0%
        values: P=-0.021
    Q  ='Confidence intervals'!AF39   <- as written in Q77  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=-0.021
    S  ='Confidence intervals'!AI39   <- as written in S77  (pattern 10 of 10 in this row)  fmt 0%
        values: S=-0.021
[78] E="Adjustment for funging" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-"
    I  ='Confidence intervals'!H40   <- as written in I78  (pattern 1 of 10 in this row)  fmt 0%
        values: I=-0.02803958769
    J  ='Confidence intervals'!K40   <- as written in J78  (pattern 2 of 10 in this row)  fmt 0%
        values: J=-0.02610775346
    K,AL,AU  ='Confidence intervals'!N40   <- as written in K78  (pattern 3 of 10 in this row)  fmt 0%
        values: K=-0.02782069893, AL=-0.02489842745, AU=-0.02396302247
    L,AG,AM,AV  ='Confidence intervals'!Q40   <- as written in L78  (pattern 4 of 10 in this row)  fmt 0%
        values: L=-0.02578407324, AG=-0.02265196648, AM=-0.02576060334, AV=-0.0266291159
    M,AN  ='Confidence intervals'!T40   <- as written in M78  (pattern 5 of 10 in this row)  fmt 0%
        values: M=-0.02693811605, AN=-0.02288456841
    N  ='Confidence intervals'!W40   <- as written in N78  (pattern 6 of 10 in this row)  fmt 0%
        values: N=-0.0276846801
    O  ='Confidence intervals'!Z40   <- as written in O78  (pattern 7 of 10 in this row)  fmt 0%
        values: O=-0.02865310013
    P  ='Confidence intervals'!AC40   <- as written in P78  (pattern 8 of 10 in this row)  fmt 0%
        values: P=-0.02897945812
    Q  ='Confidence intervals'!AF40   <- as written in Q78  (pattern 9 of 10 in this row)  fmt 0%
        values: Q=-0.02873130432
    S  ='Confidence intervals'!AI40   <- as written in S78  (pattern 10 of 10 in this row)  fmt 0%
        values: S=-0.01994084664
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
    I:AV  entered values: I=0.8147744577, J=0.8800470161, K=0.8577882271, L=0.8423238217, M=0.8323011824, N=0.8104791282, O=0.7193271108, P=0.6846869654, Q=0.7943821971, R=0.9640683828, S=0.9472226391, T=0.9541025378, U=0.9436995469, V=0.9348324466, W=0.9345760614, X=0.8378516527, Y=0.9757198258, Z=0.9397379904, AA=0.9966873034, AB=0.9711064851, AC=0.9838929114, AD=0.9902789473, AE=0.9727093612, AF=0.9800214279, AG=0.9024832751, AH=0.9427685641, AI=0.8966160047, AJ=0.9760150584, AK=0.9081514704, AL=0.8405759735, AM=0.8105172175, AN=0.8909702759, AO=0.8846688373, AP=0.9158672706, AQ=0.9680226586, AR=0.9128044081, AS=0.9370905464, AT=0.9680808096, AU=0.9010858983, AV=0.8479260325  fmt 0%
[89] E="Number of additional children vaccinated as a result of the program" | F="%" | G="calc" | H="-"
    I:AV  =I87*(1-I88)   <- as written in I89  fmt #,##0
        values: I=10170.19229, J=6586.267192, K=7808.432134, L=8657.537363, M=9207.851148, N=10406.03626, O=15410.9267, P=17312.91567, Q=11289.87163, R=1972.899914, S=2897.850382, T=2520.095288, U=3091.293062, V=3578.159582, W=3592.236945, X=8903.09107, Y=1333.153289, Z=3308.810537, AA=181.8904703, AB=1586.458319, AC=884.393084, AD=533.7545447, AE=1498.449086, AF=1096.964907, AG=5354.357893, AH=3142.410604, AI=5676.51253, AJ=1316.942928, AK=5043.133879, AL=8753.506592, AM=10403.94489, AN=5986.502973, AO=6332.496522, AP=4619.481876, AQ=1755.782206, AR=4787.654694, AS=3454.173932, AT=1752.589301, AU=5431.083763, AV=8349.936367
[90] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-"
    I:AV  entered values: I=0.0565350252, J=0.0419922518, K=0.06324757807, L=0.02844017379, M=0.04002462599, N=0.04391236882, O=0.05121048602, P=0.06360765684, Q=0.0777728788, R=0.01631932231, S=0.03812386802, T=0.01055741964, U=0.0108481354, V=0.01752772028, W=0.02098968212, X=0.01661517648, Y=0.01372871814, Z=0.01348058392, AA=0.02216200136, AB=0.01449284322, AC=0.01196131831, AD=0.008734117721, AE=0.01282810218, AF=0.008399463817, AG=0.02844017379, AH=0.01377054854, AI=0.007449134646, AJ=0.006284997296, AK=0.01673948359, AL=0.02498965644, AM=0.02498965644, AN=0.02498965644, AO=0.009378611039, AP=0.01084030339, AQ=0.005798532072, AR=0.007256159985, AS=0.01342144037, AT=0.01357056531, AU=0.04102748597, AV=0.03741833747  fmt 0.00%
[91] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-"
    I:AV  entered values: I=0.5225560494, J=0.5273839374, K=0.5508425012, L=0.5437120524, M=0.5159530939, N=0.5458220838, O=0.5582439524, P=0.5300120224, Q=0.5446171515, R=0.4905600146, S=0.5145132201, T=0.545829098, U=0.5514356642, V=0.5509335823, W=0.5188159331, X=0.5415841491, Y=0.5600280829, Z=0.5362105808, AA=0.5507531884, AB=0.536805029, AC=0.5371884011, AD=0.5711738554, AE=0.5365909677, AF=0.5378547429, AG=0.5437120524, AH=0.614032267, AI=0.5589257131, AJ=0.540212726, AK=0.5420717683, AL=0.530293488, AM=0.530293488, AN=0.530293488, AO=0.5368260467, AP=0.5215816456, AQ=0.5565284495, AR=0.5643685212, AS=0.5313482802, AT=0.5380968799, AU=0.5163326919, AV=0.5721852444  fmt 0%
[92] E="Number of deaths averted before age five" | F="#" | G="calc" | H="-"
    I:AV  =I89*I90*I91   <- as written in I92  fmt #,##0
        values: I=300.4551374, J=145.8597307, K=272.0415129, L=133.8737968, M=190.1497651, N=249.4154219, O=440.5667112, P=583.6672589, Q=478.1988121, R=15.79426135, S=56.84201363, T=14.52216714, U=18.4922658, V=34.55289062, W=39.11867548, X=80.11460936, Y=10.249906, Z=23.91751109, AA=2.220117414, AB=12.3423778, AC=5.682651361, AD=2.662741133, AE=10.31449001, AF=4.955748984, AG=82.79585641, AH=26.57084498, AI=23.63423311, AJ=4.471331411, AK=45.76140424, AL=116.0001745, AM=137.8715387, AN=79.33225184, AO=31.88211061, AP=26.11902763, AQ=5.665993568, AR=19.60615589, AS=24.63330067, AT=12.79789579, AU=115.0511675, AV=178.7739794
[94] C="Initial cost-effectiveness estimate"
[95] E="Cost per under-five death averted (before adjusments)" | F="$" | G="calc" | H="-"
    I:AV  =IFERROR(I83/I92,$H83/I92)   <- as written in I95  fmt "$"#,##0
        values: I=3328.283912, J=6855.901865, K=3675.909567, L=7469.721665, M=5259.012544, N=4009.375172, O=2269.803811, P=1713.304944, Q=2091.180435, R=63314.13531, S=17592.62095, T=68860.24589, U=54076.66161, V=28941.13871, W=25563.2377, X=12482.11791, Y=97561.87031, Z=41810.37049, AA=450426.6278, AB=81021.66502, AC=175974.1952, AD=375552.842, AE=96950.98825, AF=201785.8458, AG=12077.8991, AH=37635.23519, AI=42311.50616, AJ=223647.0322, AK=21852.47626, AL=8620.676687, AM=7253.128596, AN=12605.21385, AO=31365.55206, AP=38286.26449, AQ=176491.5523, AR=51004.38892, AS=40595.45302, AT=78137.8452, AU=8691.784898, AV=5593.655204
[96] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input" | I:AV="-"
    H  entered values: H=116.25262  fmt 0
[97] E="Initial cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:AV  =IFERROR(((I92*$H96)/I83)/'Main CEA'!$H$177,((I92*$H96)/$H83)/'Main CEA'!$H$177)   <- as written in I97  fmt #,##0.0
        values: I=10.48909817, J=5.09206482, K=9.497158746, L=4.673627514, M=6.638260777, N=8.707266146, O=15.38049083, P=20.37623065, Q=16.69425369, R=0.5513886674, S=1.984394297, T=0.5069789723, U=0.6455778825, V=1.206265484, W=1.365660215, X=2.796856828, Y=0.3578313596, Z=0.8349769755, AA=0.07750584567, AB=0.430881008, AC=0.1983853181, AD=0.09295814807, AE=0.3600860324, AF=0.1730086497, AG=2.890461031, AH=0.9276067101, AI=0.8250875438, AJ=0.1560972947, AK=1.597562504, AL=4.049646909, AM=4.813191471, AN=2.769544182, AO=1.113026693, AP=0.9118334515, AQ=0.1978037829, AR=0.6844645616, AS=0.8599656882, AT=0.4467834582, AU=4.016516413, AV=6.241124171
[99] C="Adjustments for other benefits"
[100] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-"
    I:AV  entered values: I=0.1828063546, J=0.1683225749, K=0.1666117175, L=0.16479314, M=0.1608801044, N=0.1983290736, O=0.1924333576, P=0.1974807771, Q=0.1640051924, R=0.1921833775, S=0.1616556967, T=0.266875545, U=0.2572373622, V=0.2168179432, W=0.2529308615, X=0.2824867826, Y=0.2927471828, Z=0.2354177207, AA=0.194000342, AB=0.1910406561, AC=0.2247291316, AD=0.3036858297, AE=0.2082957003, AF=0.287242871, AG=0.16479314, AH=0.2374577033, AI=0.410771191, AJ=0.3086216219, AK=0.2544295256, AL=0.2348104418, AM=0.2348104418, AN=0.2348104418, AO=0.3459739956, AP=0.3010409504, AQ=0.3457601662, AR=0.3129094785, AS=0.3183361207, AT=0.2084988088, AU=0.1653680149, AV=0.2187348509  fmt 0%
[101] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AV  entered values: I=0.2802178229, J=0.2827472661, K=0.2828406239, L=0.2837290535, M=0.2849654572, N=0.2779754152, O=0.2789453801, P=0.278460293, Q=0.2838368371, R=0.2757630444, S=0.2827747483, T=0.2628328414, U=0.2665793389, V=0.2715099633, W=0.2677307929, X=0.2648971955, Y=0.2581308282, Z=0.2704036639, AA=0.276325172, AB=0.2742039295, AC=0.2688583817, AD=0.256859712, AE=0.2755268942, AF=0.2600013693, AG=0.2837290535, AH=0.2715507785, AI=0.2443612111, AJ=0.2608163689, AK=0.2686033082, AL=0.2707726727, AM=0.2707726727, AN=0.2707726727, AO=0.252761735, AP=0.2596611932, AQ=0.2507611977, AR=0.2567758961, AS=0.2589662115, AT=0.2726503718, AU=0.2824303698, AV=0.2739450561  fmt 0%
[102] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AV  entered values: I=0.04675478943, J=0.09731145904, K=0.05224792387, L=0.1062638393, M=0.07499436694, N=0.05569053102, O=0.03165960299, P=0.02380576441, Q=0.02976665367, R=0.8855046744, S=0.2511342664, T=0.9155709541, U=0.7223762394, V=0.3978995975, W=0.3423457732, X=0.1636754, Y=1.275980305, Z=0.566671942, AA=6.287261571, AB=1.13563533, AC=2.408790583, AD=4.875448355, AE=1.338112563, AF=2.646442393, AG=0.1718195118, AH=0.5087844396, AI=0.5126945438, AJ=2.883370607, AK=0.2921001688, AL=0.116862845, AM=0.09832421212, AN=0.1708776708, AO=0.3956863283, AP=0.4969372322, AQ=2.230412096, AR=0.6575339481, AS=0.5202839446, AT=1.080710455, AU=0.1237130003, AV=0.07663709294  fmt 0%
[104] C="Percentage of program impact coming from different benefits"
[105] E="Mortalities averted before age five" | F="%" | G="input" | H="-"
    I:AV  =1-SUM(I106:I108)   <- as written in I105  fmt 0%
        values: I=0.6308956387, J=0.6080877007, K=0.6350133914, L=0.6045317413, M=0.6236127563, N=0.6185357107, O=0.635590593, P=0.6380087501, Q=0.6498250149, R=0.348705909, S=0.5363746603, T=0.3263036534, U=0.3646047282, V=0.4623582885, W=0.4690092999, X=0.5297366478, Y=0.2701419909, Z=0.4066926937, AA=0.09004712592, AB=0.3085370883, AC=0.1887758688, AD=0.1038721776, AE=0.2775055891, AF=0.169082683, AG=0.5707121263, AH=0.4212197557, AI=0.3765699946, AJ=0.1560720844, AK=0.486330727, AL=0.5706003009, AM=0.580231473, AN=0.544277418, AO=0.4249198571, AP=0.4076164415, AQ=0.1839077382, AR=0.365632626, AS=0.3963100312, AT=0.3124877631, AU=0.5954533, AV=0.5982335061
[106] E="Mortalities averted after age five" | F="%" | G="input" | H="-"
    I:AV  =I100/((1+I100)*(1+I101)*(1+I102))   <- as written in I106  fmt 0%
        values: I=0.1153317318, J=0.1023548876, K=0.1058006718, L=0.0996226839, M=0.1003268853, N=0.1226736145, O=0.1223088318, P=0.1259944638, Q=0.1065746766, R=0.06701547936, S=0.0867080194, T=0.08708246532, U=0.09378995852, V=0.1002475731, W=0.1186269263, X=0.1496436013, Y=0.07908330679, Z=0.09574266697, AA=0.01746917322, AB=0.05894312777, AC=0.04242343705, AD=0.03154450844, AE=0.05780322103, AF=0.04856779531, AG=0.09404944334, AH=0.1000218758, AI=0.1546841052, AJ=0.04816721981, AK=0.1237368962, AL=0.1339829087, AM=0.1362444085, AN=0.127802021, AO=0.1470112208, AP=0.122709241, AQ=0.06358797012, AR=0.1144099143, AS=0.1261597979, AT=0.06515332638, AU=0.09846893018, AV=0.1308545168
[107] E="Developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AV  =I101/((1+I101)*(1+I102))   <- as written in I107  fmt 0%
        values: I=0.2091062092, J=0.2008756995, K=0.2095323118, L=0.1997890686, M=0.206297791, N=0.2060379699, O=0.2114125431, P=0.2127445588, Q=0.214694096, R=0.1146405957, S=0.1761920479, T=0.1086514482, U=0.1221985525, V=0.1527530968, W=0.1573283128, X=0.1799659226, Y=0.09014581531, Z=0.1358603624, AA=0.02970945985, AB=0.1007645192, AC=0.06215987122, AD=0.03478309097, AE=0.09238659507, AF=0.0565894224, AG=0.188612171, AH=0.1415435708, AI=0.1298178952, AJ=0.05326895372, AK=0.1638661818, AL=0.1907818788, AM=0.1940020894, AN=0.1819807459, AO=0.1445622915, AP=0.1377049995, AQ=0.06206232024, AR=0.1232633534, AS=0.1353020323, AT=0.1029639835, AU=0.1959847121, AV=0.1997300594
[108] E="Consumption benefits" | F="%" | G="input" | H="-"
    I:AV  =I102/(1+I102)   <- as written in I108  fmt 0%
        values: I=0.04466642035, J=0.08868171223, K=0.04965362504, L=0.09605650616, M=0.06976256736, N=0.05275270488, O=0.03068803208, P=0.02325222736, Q=0.02890621245, R=0.469638016, S=0.2007252724, T=0.4779624331, U=0.4194067608, V=0.2846410416, W=0.2550354611, X=0.1406538284, Y=0.560628887, Z=0.361704277, AA=0.862774241, AB=0.5317552647, AC=0.706640823, AD=0.829800223, AE=0.5723045948, AF=0.7257600993, AG=0.1466262595, AH=0.3372147977, AI=0.3389280049, AJ=0.7424917421, AK=0.2260661951, AL=0.1046349116, AM=0.08952202914, AN=0.1459398151, AO=0.2835066306, AP=0.3319693181, AQ=0.6904419714, AR=0.3966941062, AS=0.3422281386, AT=0.5193949271, AU=0.1100930578, AV=0.0711819177
[110] C="Additional adjustments"
[111] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AV  entered values: I=0.503, J=0.503, K=0.503, L=0.503, M=0.503, N=0.503, O=0.503, P=0.503, Q=0.503, R=0.3163333333, S=0.3163333333, T=0.3163333333, U=0.3163333333, V=0.3163333333, W=0.3163333333, X=0.3163333333, Y=0.3163333333, Z=0.3163333333, AA=0.3163333333, AB=0.3163333333, AC=0.3163333333, AD=0.3163333333, AE=0.3163333333, AF=0.3163333333, AG=0.3163333333, AH=0.3163333333, AI=0.3163333333, AJ=0.3163333333, AK=0.3163333333, AL=0.353, AM=0.393, AN=0.353, AO=0.3163333333, AP=0.3163333333, AQ=0.3163333333, AR=0.3163333333, AS=0.3163333333, AT=0.3163333333, AU=0.203, AV=0.393  fmt 0%
[112] E="Adjustment for grantee-level factors" | F="%" | G="input" | I:AV="-"
    H  entered values: H=-0.07  fmt 0%
[113] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:AV  entered values: I=-0.04421833055, J=-0.05685457843, K=-0.0377404287, L=-0.08094931709, M=-0.062527746, N=-0.05343454263, O=-0.04603517759, P=-0.03918562727, Q=-0.03176670886, R=-0.1029801284, S=-0.06464919851, T=-0.1338738817, U=-0.1440989235, V=-0.1131989389, W=-0.1018241225, X=-0.1391802151, Y=-0.08306932664, Z=-0.1330180799, AA=-0.01744183793, AB=-0.09376172634, AC=-0.06945910631, AD=-0.0492266479, AE=-0.09531348608, AF=-0.08848526431, AG=-0.0872578047, AH=-0.1177754266, AI=-0.2138327328, AJ=-0.1086785193, AK=-0.1267130231, AL=-0.09904028638, AM=-0.09782004392, AN=-0.0944713686, AO=-0.1995369413, AP=-0.1704418911, AQ=-0.1347357852, AR=-0.2110880744, AS=-0.1313847769, AT=-0.1011726184, AU=-0.07271630744, AV=-0.06242416514  fmt 0%
[114] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AV  entered values: I=-0.0934652923, J=-0.08702584485, K=-0.0927356631, L=-0.08594691079, M=-0.08979372015, N=-0.092282267, O=-0.09551033376, P=-0.09659819372, Q=-0.09577101439, R=-0.02154847982, S=-0.06646948879, T=-0.02015791271, U=-0.02993944946, V=-0.05245162943, W=-0.05739714644, X=-0.07650423033, Y=-0.006348747455, Z=-0.0395784638, AA=0.04412366221, AB=-0.0111719932, AC=0.01804207687, AD=0.03861545855, AE=-0.004398358018, AF=0.02123589048, AG=-0.07550655492, AH=-0.04366935255, AI=-0.04338316679, AJ=0.0240308576, AK=-0.06223636916, AL=-0.08299475815, AM=-0.08586867779, AN=-0.07628189469, AO=-0.05264112914, AP=-0.04454559305, AQ=0.01533611082, AR=-0.03373352535, AS=-0.04283189007, AT=-0.01323674784, AU=-0.07987674156, AV=-0.08876371968  fmt 0%
[116] C="Final cost-effectiveness estimate"
[117] E="Final cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:AV  =I97/I105*IFERROR((1+$H111),(1+I111))*IFERROR((1+$H112),(1+I112))*(1+SUM(I113:I114))   <- as written in I117  fmt #,##0.0
        values: I=20.03960646, J=10.02083846, K=18.1775049, L=9.002767152, M=12.61282684, N=16.80973361, O=29.03701301, P=38.57993882, Q=31.32991169, R=1.694686289, S=3.935219868, T=1.609054963, U=1.790338065, V=2.664778133, W=2.997034537, X=5.069321927, Y=1.476570392, Z=2.079573564, AA=1.081805798, AB=1.530220442, AC=1.220357858, AD=1.083937019, AE=1.430095056, AF=1.168377171, AG=5.190946506, AH=2.260662053, AI=1.992350509, AJ=1.120746184, AK=3.261541663, AL=7.304670065, AM=8.772466493, AN=5.309486223, AO=2.397980114, AP=2.149756328, AQ=1.159477323, AR=1.730630738, AS=2.193617991, AT=1.550050732, AU=6.395027811, AV=11.47196265
[119] A="Cost-effectiveness estimates from 25th percentile values (for sensitivity analysis)"
[121] C="Under-five mortality benefits"
[122] E="Cost per child reached" | F="$" | G="input" | H="-"
    I:AV  entered values: I=24.86285004, J=12.43270942, K=22.55256755, L=11.16960306, M=15.64855193, N=20.85559348, O=36.02580229, P=47.86557238, Q=38.87056853, R=#VALUE!, S=4.882370403, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=6.44033229, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=9.062798553, AM=10.88387236, AN=6.587402803, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=7.934218558, AV=14.23309822  fmt #,##0.0
[123] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-"
    I:AV  entered values: I=33.01435454, J=17.24327243, K=34.36587298, L=16.09599507, M=21.83862695, N=30.95458494, O=50.97967801, P=71.55254414, Q=55.12401445, R=#VALUE!, S=7.410953569, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=9.920508146, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=11.07298546, AM=12.43158022, AN=9.576402988, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=12.12969492, AV=20.90969787  fmt #,##0.0
[124] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-"
    I:AV  entered values: I=12.92868202, J=6.465008898, K=11.72733513, L=5.808193592, M=8.137247005, N=10.84490861, O=18.73341719, P=24.89009764, Q=20.21269564, R=#VALUE!, S=2.538832609, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=3.348972791, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=4.712655248, AM=5.659613629, AN=3.425449458, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=4.12579365, AV=7.401211074  fmt #,##0.0
[125] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-"
    I:AV  entered values: I=15.91222403, J=7.956934028, K=14.43364323, L=7.148545959, M=10.01507324, N=13.34757983, O=23.05651346, P=30.63396632, Q=24.87716386, R=#VALUE!, S=3.124717058, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=4.121812665, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=5.800191074, AM=6.965678312, AN=4.215937794, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=5.077899877, AV=9.109182861  fmt #,##0.0
[127] C="Adjustments for other benefits"
[128] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-"
    I:AV  entered values: I=18.04581771, J=9.08638896, K=16.49602931, L=8.177158492, M=11.47789036, N=15.02765956, O=26.03001902, P=34.50349136, Q=28.46761085, R=#VALUE!, S=3.579770228, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=4.71490505, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=6.423019508, AM=7.713657553, AN=4.668648041, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=5.806951856, AV=10.1603121  fmt #,##0.0
[129] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AV  entered values: I=15.53663734, J=7.75380139, K=14.06414305, L=6.960723078, M=9.742551036, N=13.05539574, O=22.53469325, P=29.95201189, Q=24.22150068, R=#VALUE!, S=3.044880894, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=4.013515015, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=5.705378309, AM=6.851813922, AN=4.147022009, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=4.949488873, AV=8.937966768  fmt #,##0.0
[130] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AV  entered values: I=19.44606623, J=9.505145951, K=17.59412735, L=8.506517231, M=12.08216828, N=16.2443992, O=28.37841744, P=37.84726543, Q=30.64701446, R=#VALUE!, S=3.513890271, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=4.774537098, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=6.870924792, AM=8.317359355, AN=4.885376504, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=5.997973893, AV=10.98122289  fmt #,##0.0
[132] C="Additional adjustments"
[133] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AV  entered values: I=16.2291716, J=8.115424189, K=14.7211397, L=7.290934246, M=10.21455844, N=13.61344355, O=23.51576454, P=31.24414887, Q=25.37267956, R=#VALUE!, S=3.389643452, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=4.471276936, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=6.209859041, AM=7.356028824, AN=4.449442479, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=5.758277256, AV=9.61965349  fmt #,##0.0
[134] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AV  entered values: I=18.84229754, J=9.422122149, K=17.09145119, L=8.464877675, M=11.85924667, N=15.80540031, O=27.30213489, P=36.27489829, Q=29.45803946, R=#VALUE!, S=3.700101785, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=4.880802363, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=6.868237011, AM=8.248336819, AN=4.992259673, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=6.012943268, AV=10.78654583  fmt #,##0.0
[135] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AV  entered values: I=18.38116386, J=9.238437494, K=16.69511087, L=8.290389474, M=11.59056589, N=15.42285941, O=26.57606345, P=35.29634692, Q=28.70701362, R=1.723459688, S=3.696735359, T=1.635120194, U=1.841409825, V=2.811195147, W=3.177774873, X=5.522338109, Y=1.475785843, Z=2.162811684, AA=1.027598372, AB=1.53777541, AC=1.188225999, AD=1.033869597, AE=1.426373278, AF=1.133268758, AG=4.82700389, AH=2.360667585, AI=2.093002816, AJ=1.083191032, AK=3.485649138, AL=6.735287351, AM=8.065961473, AN=4.93057842, AO=2.547653638, AP=2.254816358, AQ=1.130794973, AR=1.794465377, AS=2.290203276, AT=1.561496089, AU=5.928561508, AV=10.55296746  fmt #,##0.0
[137] A="Cost-effectiveness estimates from 75th percentile values (for sensitivity analysis)"
[139] C="Under-five mortality benefits"
[140] E="Cost per child reached" | F="$" | G="input" | H="-"
    I:AV  entered values: I=16.57523336, J=8.288472946, K=15.03504503, L=7.446402041, M=10.43236796, N=13.90372899, O=24.01720152, P=31.91038159, Q=25.91371235, R=#VALUE!, S=3.254913602, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=4.29355486, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=6.041865702, AM=7.255914908, AN=4.391601869, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=5.289479039, AV=9.488732146  fmt #,##0.0
[141] E="Proportion of reached children who would be vaccinated in the absence of the program" | F="%" | G="input" | H="-"
    I:AV  entered values: I=6.766205519, J=2.649062639, K=1.718235097, L=1.775369833, M=3.199056139, N=2.414364636, O=6.661605654, P=5.032371671, Q=7.068895196, R=#VALUE!, S=0.4008390752, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=0.3840235175, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=3.427492229, AM=4.98261556, AN=0.963441497, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=0.5650547687, AV=1.863259285  fmt #,##0.0
[142] E="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5" | F="%" | G="input" | H="-"
    I:AV  entered values: I=26.85187804, J=13.42732617, K=24.35677295, L=12.06317131, M=16.90043609, N=22.52404096, O=38.90786647, P=51.69481817, Q=41.98021401, R=#VALUE!, S=5.272960035, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=6.955558873, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=9.787822437, AM=11.75458215, AN=7.114395027, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=8.568956042, AV=15.37174608  fmt #,##0.0
[143] E="Effect of vaccination on under-five deaths attributable to vaccine-preventable disease" | F="%" | G="input" | H="-"
    I:AV  entered values: I=23.86833604, J=11.93540104, K=21.65046485, L=10.72281894, M=15.02260986, N=20.02136974, O=34.5847702, P=45.95094948, Q=37.31574579, R=#VALUE!, S=4.687075587, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=6.182718998, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=8.700286611, AM=10.44851747, AN=6.323906691, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=7.616849815, AV=13.66377429  fmt #,##0.0
[145] C="Adjustments for other benefits"
[146] E="Adjustment to account for mortalities averted after age 5" | F="%" | G="input" | H="-"
    I:AV  entered values: I=21.73474235, J=10.80594611, K=19.58807877, L=9.694206406, M=13.55979273, N=18.34129001, O=31.61126464, P=42.08142445, Q=33.7252988, R=#VALUE!, S=4.232022416, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=5.589626614, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=8.077458176, AM=9.700538227, AN=5.871196444, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=6.887797836, AV=12.61264505  fmt #,##0.0
[147] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AV  entered values: I=24.24392272, J=12.13853368, K=22.01996503, L=10.91064182, M=15.29513206, N=20.31355384, O=35.1065904, P=46.63290391, Q=37.97140897, R=#VALUE!, S=4.766911751, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=6.291016648, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=8.795099376, AM=10.56238186, AN=6.392822476, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=7.745260819, AV=13.83499038  fmt #,##0.0
[148] E="Adjustment to account for consumption benefits" | F="%" | G="input" | H="-"
    I:AV  entered values: I=20.33449384, J=10.38718912, K=18.48998073, L=9.364847667, M=12.95551481, N=17.12455037, O=29.26286622, P=38.73765037, Q=31.54589519, R=#VALUE!, S=4.297902374, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=5.529994565, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=7.629552892, AM=9.096836426, AN=5.654467981, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=6.696775799, AV=11.79173427  fmt #,##0.0
[150] C="Additional adjustments"
[151] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AV  entered values: I=23.55138846, J=11.77691088, K=21.36296838, L=10.58043065, M=14.82312466, N=19.75550602, O=34.12551912, P=45.34076694, Q=36.82023009, R=#VALUE!, S=4.422149193, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=5.833254728, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=8.290618644, AM=10.05816696, AN=5.804769364, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=6.936472437, AV=13.15330366  fmt #,##0.0
[152] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AV  entered values: I=20.93826253, J=10.47021292, K=18.99265689, L=9.406487223, M=13.17843642, N=17.56354926, O=30.33914876, P=40.31001751, Q=32.73487019, R=#VALUE!, S=4.11169086, T=#VALUE!, U=#VALUE!, V=#VALUE!, W=#VALUE!, X=#VALUE!, Y=#VALUE!, Z=#VALUE!, AA=#VALUE!, AB=#VALUE!, AC=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=5.4237293, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!, AK=#VALUE!, AL=7.632240674, AM=9.165858962, AN=5.547584812, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=6.681806424, AV=11.98641132  fmt #,##0.0
[153] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AV  entered values: I=21.3993962, J=10.65389758, K=19.38899721, L=9.580975424, M=13.4471172, N=17.94609016, O=31.06522021, P=41.28856889, Q=33.48589603, R=1.723459688, S=4.115057285, T=1.635120194, U=1.841409825, V=2.811195147, W=3.177774873, X=5.522338109, Y=1.475785843, Z=2.162811684, AA=1.027598372, AB=1.53777541, AC=1.188225999, AD=1.033869597, AE=1.426373278, AF=1.133268758, AG=5.477527773, AH=2.360667585, AI=2.093002816, AJ=1.083191032, AK=3.485649138, AL=7.765190333, AM=9.348234307, AN=5.609266065, AO=2.547653638, AP=2.254816358, AQ=1.130794973, AR=1.794465377, AS=2.290203276, AT=1.561496089, AU=6.766188185, AV=12.21998969  fmt #,##0.0
```
