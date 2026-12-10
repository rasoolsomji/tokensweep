# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] I="Chad" | J="Cote d'Ivoire" | K:M="DRC" | N:O="Nigeria" | P="Zambia" | Q:AC="Nigeria"
[3] F="unit" | G="type" | H="All locations" | L="Ituri" | M="Kasai Oriental" | N="GF states" | O="PMI states" | Q="Abia" | R="Anambra" | S="Bayelsa" | T="Borno" | U="Edo" | V="Ekiti" | W="Enugu" | X="FCT" | Y="Imo" | Z="Kogi" | AA="Lagos" | AB="Ondo" | AC="Rivers"
[4] A="Simple CEA"
[6] C="Grant"
[7] E="Grant size" | F="$" | G="input"
    H  entered values: H=1000000  fmt "$"#,##0
    I:AC  =Inputs!I8   <- as written in I7  fmt "$"#,##0
        values: I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[9] C="Under-five mortality benefits"
[10] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:AC  ='Main CEA'!I29/'Main CEA'!I39/'Main CEA'!I40/('Main CEA'!I50*(1+'Main CEA'!I43))   <- as written in I10  fmt "$"#,##0.00
        values: I=17.00765821, J=22.81371636, K=19.24519471, L=23.4293961, M=17.26235647, N=16.93595612, O=20.66957622, P=17.11302517, Q=30.7177703, R=47.54257868, S=20.73605761, T=15.92163785, U=36.76247038, V=30.33449023, W=40.06507184, X=24.82764335, Y=58.1838169, Z=25.16671578, AA=42.74790475, AB=36.15709569, AC=33.30294671
[11] E="Number of people under age five reached" | F="#" | G="calc" | H="-"
    I:AC  =IF(I7="-",$H7/I10,I7/I10)   <- as written in I11  fmt #,##0
        values: I=58797.04236, J=43833.27926, K=51961.02274, L=42681.42448, M=57929.5186, N=59045.97254, O=48380.28556, P=58435.02187, Q=32554.44618, R=21033.77704, S=48225.17467, T=62807.60869, U=27201.65402, V=32965.77567, W=24959.39616, X=40277.68508, Y=17186.90958, Z=39735.0218, AA=23392.95939, AB=27657.08863, AC=30027.37291
[12] E="Proportion of reached children who would have slept under ITNs in the absence of the program" | F="%" | G="input" | H="-"
    I:AC  =Coverage!I71/(SUMPRODUCT({Coverage!I26,Coverage!I33,Coverage!I40},{Coverage!I25,Coverage!I32,Coverage!I39})/SUM(Coverage!I25,Coverage!I32,Coverage!I39))   <- as written in I12  fmt 0%
        values: I=0.258836369, J=0.2524344162, K=0.2526687174, L=0.2315693515, M=0.2611724141, N=0.2374903097, O=0.2092467739, P=0.2654086544, Q=0.2480857505, R=0.2061598855, S=0.2247078064, T=0.4517578334, U=0.1603883828, V=0.1844440402, W=0.1789627504, X=0.3222525317, Y=0.1077742118, Z=0.2275909417, AA=0.228732538, AB=0.213119326, AC=0.2029244444
[13] E="Additional children sleeping under ITNs as a result of the program" | F="#" | G="calc" | H="-"
    I:AC  =I11*(1-I12)   <- as written in I13  fmt #,##0
        values: I=43578.22941, J=32768.251, K=38832.09777, L=32797.71469, M=42799.92638, N=45023.12624, O=38256.86688, P=42925.86134, Q=24478.15197, R=16697.45598, S=37388.60146, T=34433.77947, U=22838.82472, V=26885.43482, W=20492.59397, X=27298.09909, Y=15334.60395, Z=30691.69077, AA=18042.22842, AB=21762.82854, AC=23934.08495
[14] E="Years of coverage provided by ITNs" | F="#" | G="input" | H="-"
    I:AC  =SUM(Coverage!I27/Coverage!I23,Coverage!I34/Coverage!I30,Coverage!I41/Coverage!I37)*(1+'Main CEA'!I63)   <- as written in I14  fmt 0.0
        values: I=1.468875228, J=1.550960241, K=1.358266151, L=1.454894594, M=1.454894594, N=1.764825608, O=1.170667594, P=1.550960241, Q=1.764825608, R=1.764782548, S=1.764782548, T=1.764782548, U=1.764782548, V=1.764782548, W=1.764782548, X=1.764782548, Y=1.764782548, Z=1.764782548, AA=1.764782548, AB=1.764782548, AC=1.764782548
[15] E="Malaria-attributable mortality rate among people under age five" | F="%" | G="input"
    H:AC  ='Main CEA'!H$107   <- as written in H15
        values: H=-, I=0.006123919272, J=0.004690933941, K=0.009241506578, L=0.01360761226, M=0.007124156264, N=0.007057975181, O=0.007464031721, P=0.002289579206, Q=0.009888985319, R=0.005148423314, S=0.004206808695, T=0.00754517693, U=0.004985299026, V=0.007260725388, W=0.00571182052, X=0.00552313254, Y=0.00824235435, Z=0.007156543211, AA=0.004137703598, AB=0.006052679047, AC=0.007289560735
[16] E="Effect of ITN distributions on deaths related to malaria" | F="%" | G="input" | H="-"
    I:AC  =('Main CEA'!$H84*(1+(SUMPRODUCT({'Main CEA'!I87,'Main CEA'!I91,'Main CEA'!I95},{'Main CEA'!I86,'Main CEA'!I90,'Main CEA'!I94})/SUM('Main CEA'!I86,'Main CEA'!I90,'Main CEA'!I94)))*(1+'Main CEA'!I62))   <- as written in I16  fmt 0%
        values: I=0.5646918944, J=0.5460457102, K=0.5060900643, L=0.4794626727, M=0.4797116265, N=0.6350177567, O=0.5479674419, P=0.5067043415, Q=0.5781660461, R=0.4955910866, S=0.5433925705, T=0.5781660461, U=0.5079831122, V=0.5036789872, W=0.4983534355, X=0.610286382, Y=0.5031457896, Z=0.610286382, AA=0.4976275159, AB=0.5113043549, AC=0.5078353586
[17] E="Number of deaths averted among people under age five" | F="#" | G="calc" | H="-"
    I:AC  =I13*I14*I15*I16   <- as written in I17  fmt #,##0
        values: I=221.3581407, J=130.1793932, K=246.6870313, L=311.3234551, M=212.8081388, N=356.1258023, O=183.1771206, P=77.23781522, Q=246.9930534, R=75.18639161, S=150.8331774, T=265.0927836, U=102.0717214, V=173.5170316, W=102.9437879, X=162.3838188, Y=112.2299807, Z=236.5641831, AA=65.56093526, AB=118.8594395, AC=156.3623983
[19] C="Initial cost-effectiveness estimate"
[20] E="Cost per under-five death averted (before adjustments)" | F="$" | G="calc" | H="-"
    I:AC  =IF(I7="-",$H7/I17,I7/I17)   <- as written in I20  fmt "$"#,##0
        values: I=4517.565953, J=7681.707336, K=4053.719382, L=3212.093351, M=4699.068399, N=2807.996482, O=5459.197068, P=12947.02598, Q=4048.696861, R=13300.27919, S=6629.841109, T=3772.264135, U=9797.032771, V=5763.123026, W=9714.039289, X=6158.249064, Y=8910.275076, Z=4227.182605, AA=15252.98558, AB=8413.298972, AC=6395.399476
[21] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input"
    H:AC  ='Main CEA'!H$148   <- as written in H21  fmt 0
        values: H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[22] E="Initial cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:AC  =IF(I7="-",((I17*$H21)/$H7)/'Main CEA'!$H$180,((I17*$H21)/I7)/'Main CEA'!$H$180)   <- as written in I22  fmt #,##0.0
        values: I=7.727766912, J=4.544653314, K=8.612016128, L=10.86851872, M=7.429280388, N=12.43259987, O=6.394840901, P=2.696425941, Q=8.622699573, R=2.624809313, S=5.265691307, T=9.254573764, U=3.563394909, V=6.057600461, W=3.593839355, X=5.668932246, Y=3.918026817, Z=8.258620447, AA=2.288777926, AB=4.149465841, AC=5.458720261
[24] C="Adjustments for other benefits"
[25] E="Adjustment to account for mortalities averted among people age 5 and older" | F="%" | G="input" | H="-"
    I:AC  ='Main CEA'!I173/'Main CEA'!I172   <- as written in I25  fmt 0%
        values: I=0.3552963824, J=0.4605065296, K=0.2246280445, L=0.2246280445, M=0.2246280445, N=0.3935716923, O=0.3916673209, P=0.3995780608, Q=0.3882149692, R=0.5214455227, S=0.3969591141, T=0.3282436049, U=0.486120143, V=0.4319365578, W=0.5165095967, X=0.4624819279, Y=0.5054487288, Z=0.5633118682, AA=0.59378861, AB=0.4380052527, AC=0.4642273518
[26] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AC  ='Main CEA'!I174/SUM('Main CEA'!I172:I173)   <- as written in I26  fmt 0%
        values: I=0.1823844769, J=0.6140525942, K=0.3223133244, L=0.2135592828, M=0.4079124329, N=0.417984197, O=0.396122706, P=0.746066794, Q=0.2795605656, R=0.3647403695, S=0.5508768293, T=0.3656950728, U=0.4467121557, V=0.3664158605, W=0.3513165589, X=0.4082407034, Y=0.3052443377, Z=0.3305195421, AA=0.2511156536, AB=0.4743771216, AC=0.3150959446
[28] C="Percentage of program impact coming from different benefits"
[29] E="Mortalities averted for people under age five" | F="%" | G="calc" | H="-"
    I:AC  =1-SUM(I30:I31)   <- as written in I29  fmt 0%
        values: I=0.6240322024, J=0.4242079613, K=0.6175347838, L=0.6728756349, M=0.5799895319, N=0.506056833, O=0.5146843708, P=0.4092060262, Q=0.5629663409, R=0.4816078478, S=0.4615715125, T=0.5512752868, U=0.4651188587, V=0.5110852281, W=0.4879751862, X=0.4855484801, Y=0.508911439, Z=0.4807653035, AA=0.501501023, AB=0.471662061, AC=0.5193188016
[30] E="Mortalities averted for people age five and older" | F="%" | G="calc" | H="-"
    I:AC  =I25/((1+I25)*(1+I26))   <- as written in I30  fmt 0%
        values: I=0.221716384, J=0.1953505361, K=0.1387156309, L=0.1511467381, M=0.1302819144, N=0.1991696442, O=0.2015850486, P=0.1635097504, Q=0.2185519607, R=0.2511322559, S=0.1832250187, T=0.1809525874, U=0.2261036461, V=0.2207563941, W=0.2520438666, X=0.2245573971, Y=0.2572286399, Z=0.2708208013, AA=0.2977855954, AB=0.2065904602, AC=0.241081992
[31] E="Developmental benefits (long-term income increases)" | F="%" | G="calc" | H="-"
    I:AC  =I26/(1+I26)   <- as written in I31  fmt 0%
        values: I=0.1542514135, J=0.3804415026, K=0.2437495852, L=0.175977627, M=0.2897285537, N=0.2947735228, O=0.2837305806, P=0.4272842234, Q=0.2184816984, R=0.2672598962, S=0.3552034687, T=0.2677721258, U=0.3087774952, V=0.2681583778, W=0.2599809471, X=0.2898941228, Y=0.233859921, Z=0.2484138952, AA=0.2007133816, AB=0.3217474788, AC=0.2395992063
[33] C="Additional adjustments"
[34] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AC  ='Main CEA'!I225   <- as written in I34  fmt 0%
        values: I=0.505, J=0.505, K=0.505, L=0.505, M=0.505, N=0.455, O=0.505, P=0.505, Q=0.505, R=0.505, S=0.505, T=0.505, U=0.505, V=0.505, W=0.505, X=0.505, Y=0.505, Z=0.505, AA=0.505, AB=0.505, AC=0.505
[35] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AC  ='Main CEA'!I208   <- as written in I35  fmt 0%
        values: I=-0.04, J=-0.04, K=-0.12, L=-0.25, M=-0.2, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.19, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.04, Z=-0.19, AA=-0.04, AB=-0.04, AC=-0.04
[36] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:AC  =LeverageFunging!I111   <- as written in I36  fmt 0%
        values: I=-0.002832301405, J=-0.004472982601, K=-0.004147433039, L=-0.004695840377, M=-0.004966939652, N=-0.001156830922, O=-0.002717234291, P=-0.005773789213, Q=-0.00257346905, R=-0.006617573838, S=-0.003592801636, T=-0.002740935124, U=-0.005349948878, V=-0.003458138172, W=-0.00556530175, X=-0.0034730788, Y=-0.005323833284, Z=-0.00282072103, AA=-0.007801571795, AB=-0.004658953641, AC=-0.003899355632
[37] E="Adjustment for funging" | F="%" | G="input"
    H  ='Main CEA'!H$231   <- as written in H37  (pattern 1 of 2 in this row)  fmt 0%
        values: H=-
    I:AC  =LeverageFunging!I112   <- as written in I37  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.1852423045, J=0, K=-0.1123612839, L=-0.03729008024, M=-0.104924111, N=-0.3027309061, O=-0.1483655421, P=-0.1282996233, Q=-0.1168546539, R=-0.09305729884, S=-0.1123511484, T=-0.1157855138, U=-0.1037195472, V=-0.1130126532, W=-0.1026616734, X=-0.1127549609, Y=-0.1038478343, Z=-0.1161086429, AA=-0.08588350338, AB=-0.10711391, AC=-0.110845269
[39] C="Final cost-effectiveness estimate"
[40] E="Final cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:AC  =I22/I29*(1+I34)*(1+I35)*(1+SUM(I36:I37))   <- as written in I40  fmt #,##0.0
        values: I=14.52683054, J=15.40929352, K=16.31792191, L=17.46647272, M=13.7276516, N=23.88780109, O=15.23918852, P=8.24394875, Q=19.48647881, R=7.089429813, S=14.57148898, T=18.03925933, U=9.861695031, V=15.12989594, W=9.489055484, X=14.90790508, Y=9.908934222, Z=18.45043611, AA=5.976111583, AB=11.28997602, AC=13.44414222
[41] E="Final cost per life saved" | F="$" | G="calc" | H="-"
    I:AC  =I20*('Main CEA'!I110/SUM('Main CEA'!I110,'Main CEA'!I115))/(1+'Main CEA'!I252)   <- as written in I41  fmt "$"#,##0
        values: I=3742.427981, J=4689.115442, K=3881.70467, L=3328.194917, M=4912.837075, N=2750.625972, O=4171.376977, P=9623.960642, Q=2992.520124, R=8502.053225, S=4839.436338, T=3507.843181, U=6529.057893, V=4070.589413, W=6296.139265, X=4226.85123, Y=5837.64356, Z=3157.714975, AA=9113.096897, AB=5877.42144, AC=4375.276164
```
