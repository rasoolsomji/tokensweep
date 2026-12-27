# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Main calculations" | F="unit" | G="type" | H="Overall" | I="25th-75th percentile" | J="Cost-effectiveness over this range" | K="Andhra Pradesh" | L="Madhya Pradesh" | M="Rajasthan" | N="Odisha" | O="Jharkhand" | P="Assam" | Q="Telangana" | R="Gujarat" | S="Tamil Nadu" | T="Kerala" | U="Uttarakhand" | V="Maharashtra" | W="Himachal Pradesh" | X="Arunachal Pradesh" | Y="Bihar" | Z="Chattisgarh" | AA="Goa" | AB="Haryana" | AC="Karnataka" | AD="Manipur" | AE="Meghalaya" | AF="Mizoram" | AG="Nagaland" | AH="Punjab" | AI="Sikkim" | AJ="Tripura" | AK="Uttar Pradesh" | AL="West Bengal"
[2] A="Final cost-effectiveness estimate (pulled from below for visibility)" | F="xcash" | G="feed"
    H  =H33   <- as written in H2  fmt #,##0
        values: H=21.63925431
[3] C="Grant"
[4] D="Actual grant size supported by GiveWell" | F="$" | G="input" | K:AL="-"
    H  =Inputs!H10   <- as written in H4  fmt "$"#,##0
        values: H=38803510
[5] D="Adjustment for reduced expected costs due to lower expected reach and risk that Evidence Action's program is discontinued" | F="$" | G="supp" | K:AL="-"
    H  =sum('Program costs'!I18:M18)/sum('Program costs'!I8:M8)   <- as written in H5  fmt 0%
        values: H=0.7960973593
[6] D="Expected grant size supported by GiveWell" [note] | F="$" | G="calc" | K:AL="-"
    H  =H4*H5   <- as written in H6  fmt "$"#,##0
        values: H=30891371.84
[8] C="Number of additional person-years of effective ILC coverage provided"
[9] D="Number of additional person-years of effective ILC coverage provided due to the direct impact of this grant in Andhra Pradesh and Madhya Pradesh" [note] | F="#" | G="main" | I="15,000,000 - 45,000,000" | J="20x - 23x"
    H  ='Main CEA'!H19   <- as written in H9  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=32880756.39
    K:AL  ='Main CEA'!I19   <- as written in K9  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=14110802.54, L=18769953.86, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-
[10] D="Number of additional person-years of effective ILC coverage provided due to this grant opening up a follow-on funding opportunity to continue scaling ILC in Andhra Pradesh and Madhya Pradesh" [note] | F="#" | G="main" | I="40,000,000 - 160,000,000" | J="17x - 27x"
    H  ='Main CEA'!H46   <- as written in H10  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=98641431.62
    K:AL  ='Main CEA'!I46   <- as written in K10  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=43642586.84, L=54998844.78, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-
[11] D="Number of additional person-years of effective ILC coverage provided due to this grant's indirect effect on government scale-up of ILC in other states" [note] | F="#" | G="main" | I="2,000,000 - 100,000,000" | J="17x - 25x"
    H  ='Main CEA'!H70   <- as written in H11  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=60213534.94
    K:AL  ='Main CEA'!I70   <- as written in K11  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: K=-, L=-, M=2543037.702, N=1913264.923, O=1211142.783, P=1954258.278, Q=1202682.542, R=1569405.694, S=3067043.051, T=2809636.176, U=1464921.852, V=17340896.13, W=741816.9028, X=88520.74634, Y=4516311.165, Z=1434576.674, AA=40811.14584, AB=1196803.41, AC=2821323.611, AD=152257.9305, AE=200018.948, AF=45267.77745, AG=144714.6419, AH=3447045.371, AI=39033.1805, AJ=856367.7958, AK=7231953.659, AL=2180422.849
[12] D="Number of additional person-years of effective ILC coverage provided due to this grant opening up funding opportunities to scale ILC in other states" [note] | F="#" | G="main" | I="10,000,000 - 140,000,000" | J="17x - 27x" | N:X="-" | Z:AJ="-" | AL="-"
    H  ='Main CEA'!H96   <- as written in H12  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=70137378.76
    K:L  ='Main CEA'!I71   <- as written in K12  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=-, L=-
    M,Y,AK  ='Main CEA'!K96   <- as written in M12  (pattern 3 of 3 in this row)  fmt #,##0
        values: M=21754531.25, Y=8609043.021, AK=39773804.49
[13] D="Number of additional person-years of effective ILC coverage provided" | F="#" | G="calc"
    H,K:AL  =sum(H9:H12)   <- as written in H13  fmt #,##0
        values: H=261873101.7, K=57753389.38, L=73768798.64, M=24297568.95, N=1913264.923, O=1211142.783, P=1954258.278, Q=1202682.542, R=1569405.694, S=3067043.051, T=2809636.176, U=1464921.852, V=17340896.13, W=741816.9028, X=88520.74634, Y=13125354.19, Z=1434576.674, AA=40811.14584, AB=1196803.41, AC=2821323.611, AD=152257.9305, AE=200018.948, AF=45267.77745, AG=144714.6419, AH=3447045.371, AI=39033.1805, AJ=856367.7958, AK=47005758.15, AL=2180422.849
    I:J  EMPTY (no value, no formula)
[15] C="Mortality benefits"
[16] D="Annual all-cause mortality rate among people reached" [note] | F="%" | G="supp" | I="0.5% - 0.9%" | J="16x - 28x"
    H  =average.weighted(K16:AL16,K13:AL13)   <- Google-only formula recovered from the export wrapper, as in H16; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.0%
        values: H=0.006953572249
    K:AL  =average.weighted('ILC benefits'!H14,'ILC benefits'!H3*K13,'ILC benefits'!H26,'ILC benefits'!H5*K13)   <- Google-only formula recovered from the export wrapper, as in K16; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00%
        values: K=0.007415017522, L=0.006734140517, M=0.006651242559, N=0.007344163022, O=0.00526238608, P=0.006725504031, Q=0.005844581785, R=0.006708878333, S=0.007664287111, T=0.007301678329, U=0.00771012349, V=0.006649814826, W=0.007379338705, X=0.004137791967, Y=0.00555434403, Z=0.007725985592, AA=0.006926367563, AB=0.006174791245, AC=0.007905500595, AD=0.005643125899, AE=0.004742146937, AF=0.005349070363, AG=0.00520406978, AH=0.007024615733, AI=0.005130887497, AJ=0.00641406417, AK=0.007385634188, AL=0.00591409654
[17] D="Reduction in all-cause mortality from receiving ILC among people reached" [note] | F="%" | G="supp" | I="1% - 7%" | J="5x - 37x"
    H  =sumproduct(K13:AL13,K16:AL16,K17:AL17)/sumproduct(K13:AL13,K16:AL16)   <- as written in H17  (pattern 1 of 2 in this row)  fmt 0.00%
        values: H=0.04121644472
    K:AL  =average.weighted('ILC benefits'!H13,'ILC benefits'!H3*K13*'ILC benefits'!H14,'ILC benefits'!H25,'ILC benefits'!H5*K13*'ILC benefits'!H26)   <- Google-only formula recovered from the export wrapper, as in K17; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00%
        values: K=0.03316824971, L=0.05359098429, M=0.03452187541, N=0.05689791351, O=0.05831286925, P=0.02565674177, Q=0.03318321519, R=0.02061064687, S=0.01014408441, T=0.001114753487, U=0.01977250787, V=0.0201736248, W=0.01288024231, X=0.008056597454, Y=0.06923498878, Z=0.02811376814, AA=0.001318714479, AB=0.02276993074, AC=0.0179502283, AD=0.01576632019, AE=0.01923957424, AF=0.008025617028, AG=0.002262639817, AH=0.01462071053, AI=0.002775623555, AJ=0.01044521912, AK=0.04916090719, AL=0.0280922861
[18] D="Number of deaths averted as a result of this grant" | F="#" | G="calc"
    H,K:AL  =product(H13:H17)   <- as written in H18  fmt #,##0
        values: H=75053.23063, K=14204.05067, L=26622.3641, M=5579.046615, N=799.4913304, O=371.6571259, P=337.2160994, Q=233.2506757, R=217.0085087, S=238.453934, T=22.86923421, U=223.3251059, V=2326.29629, W=70.50796865, X=2.950974005, Y=5047.419878, Z=311.5994752, AA=0.3727649735, AB=168.2700436, AC=400.3614518, AD=13.54659055, AE=18.24910637, AF=1.943327135, AG=1.704005574, AH=354.0283579, AI=0.5558876128, AJ=57.37347861, AK=17067.06111, AL=362.256525
    I:J  EMPTY (no value, no formula)
[19] D="Moral value of averting one death among people reached" [note] | F="UoV" | G="supp"
    H  =average.weighted(K19:AL19,K18:AL18)   <- Google-only formula recovered from the export wrapper, as in H19; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0
        values: H=52.66600306
    K:AL  =average.weighted('ILC benefits'!H16,'ILC benefits'!H15,'ILC benefits'!H28,'ILC benefits'!H27)   <- Google-only formula recovered from the export wrapper, as in K19; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=36.06568524, L=54.73882484, M=63.65440447, N=40.69848699, O=45.8298667, P=63.25796983, Q=44.86417199, R=52.99081324, S=40.18609639, T=24.55495443, U=54.2436749, V=41.3257557, W=40.9514099, X=62.15855108, Y=61.90238885, Z=43.99251949, AA=29.64948911, AB=58.78057112, AC=36.72655277, AD=55.04193204, AE=66.11570647, AF=69.09346272, AG=61.99200993, AH=51.71243741, AI=54.5972739, AJ=40.47202606, AK=60.03808279, AL=42.64476053
    I:J  EMPTY (no value, no formula)
[20] D="Units of value from deaths averted as a result of this grant" | F="UoV" | G="calc"
    H  =H19*H18   <- as written in H20  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3952753.674
    K:AL  =K18*K19   <- as written in K20  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=512278.8205, L=1457276.925, M=355130.8897, N=32538.08751, O=17032.99654, P=21331.60584, Q=10464.59843, R=11499.45735, S=9582.532776, T=561.5530039, U=12113.97444, V=96135.95218, W=2887.400725, X=183.4282684, Y=312447.348, Z=13708.04599, AA=11.05229102, AB=9891.009268, AC=14703.89599, AD=745.6305164, AE=1206.55256, AF=134.2712009, AG=105.6347305, AH=18307.6693, AI=30.34994825, AJ=2322.020922, AK=1024673.628, AL=15448.34276
    I:J  EMPTY (no value, no formula)
[22] C="Percentage of program impact coming from different benefits"
[23] D="Mortality averted" | F="%" | G="supp"
    H  =average.weighted(K23:AL23,$K$26:$AL$26)   <- Google-only formula recovered from the export wrapper, as in H23; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.6150269928
    K:AL  =sum('ILC benefits'!H17,'ILC benefits'!H29)/sum('ILC benefits'!H$17,'ILC benefits'!H$29,'ILC benefits'!H$39,'ILC benefits'!H$51,'ILC benefits'!H$52)   <- as written in K23  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.5975083057, L=0.6420695731, M=0.6409972756, N=0.6934541147, O=0.566593252, P=0.5931607342, Q=0.534659094, R=0.5407638312, S=0.5325487345, T=0.5247920767, U=0.5443487805, V=0.5318888628, W=0.5152614762, X=0.439039352, Y=0.548981442, Z=0.678675911, AA=0.3797375204, AB=0.541240511, AC=0.5857881287, AD=0.4971378054, AE=0.5292077042, AF=0.5230604503, AG=0.5353594295, AH=0.4642180825, AI=0.4374041125, AJ=0.5242414612, AK=0.6189138263, AL=0.5610324656
    I:J  EMPTY (no value, no formula)
[24] D="Morbidity averted" | F="%" | G="supp"
    H  =average.weighted(K24:AL24,$K$26:$AL$26)   <- Google-only formula recovered from the export wrapper, as in H24; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.06255391069
    K:AL  =sum('ILC benefits'!H$39)/sum('ILC benefits'!H$17,'ILC benefits'!H$29,'ILC benefits'!H$39,'ILC benefits'!H$51,'ILC benefits'!H$52)   <- as written in K24  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.08904354495, L=0.06354063007, M=0.06254106416, N=0.07294084975, O=0.05720065036, P=0.04516223031, Q=0.06821748655, R=0.08980885501, S=0.1148543485, T=0.2740438288, U=0.0843347095, V=0.1205015449, W=0.111692195, X=0.06948428642, Y=0.03760807842, Z=0.06720431127, AA=0.2016223188, AB=0.07114945109, AC=0.1097742992, AD=0.06701397972, AE=0.05853353638, AF=0.08793128176, AG=0.07692899222, AH=0.07307139829, AI=0.09856345283, AJ=0.1062900434, AK=0.04649467062, AL=0.09843966943
    I:J  EMPTY (no value, no formula)
[25] D="Income increases in later life" | F="%" | G="supp"
    H  =average.weighted(K25:AL25,$K$26:$AL$26)   <- Google-only formula recovered from the export wrapper, as in H25; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.3224190965
    K:AL  =sum('ILC benefits'!H$51,'ILC benefits'!H$52)/sum('ILC benefits'!H$17,'ILC benefits'!H$29,'ILC benefits'!H$39,'ILC benefits'!H$51,'ILC benefits'!H$52)   <- as written in K25  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.3134481494, L=0.2943897968, M=0.2964616603, N=0.2336050356, O=0.3762060976, P=0.3616770355, Q=0.3971234195, R=0.3694273138, S=0.352596917, T=0.2011640945, U=0.37131651, V=0.3476095924, W=0.3730463289, X=0.4914763616, Y=0.4134104796, Z=0.2541197778, AA=0.4186401608, AB=0.3876100379, AC=0.3044375721, AD=0.4358482149, AE=0.4122587594, AF=0.3890082679, AG=0.3877115782, AH=0.4627105192, AI=0.4640324347, AJ=0.3694684954, AK=0.334591503, AL=0.340527865
    I:J  EMPTY (no value, no formula)
[26] D="Total units of value gained by supporting this grant, before adjustments" | F="UoV" | G="calc"
    H,K:AL  =H20/H23   <- as written in H26  fmt #,##0
        values: H=6426959.662, K=857358.4929, L=2269655.791, M=554028.7038, N=46921.75996, O=30062.1239, P=35962.60611, Q=19572.46879, R=21265.2117, S=17993.71993, T=1070.048556, U=22254.06738, V=180744.4354, W=5603.758206, X=417.7945954, Y=569140.0913, Z=20198.22092, AA=29.10508029, AB=18274.70241, AC=25101.04809, AD=1499.846739, AE=2279.922515, AF=256.703027, AG=197.3155316, AH=39437.64792, AI=69.38651784, AJ=4429.2966, AK=1655599.833, AL=27535.55936
    I:J  EMPTY (no value, no formula)
[28] C="Supplemental adjustments for unmodeled effects and funging"
[29] D="Adjustment for additional program benefits and mitigating factors" [note] | F="%" | G="supp" | I="60% - 100%" | J="16x - 27x"
    H  =sumproduct(K26:AL26,K29:AL29)/sum(K26:AL26)   <- as written in H29  (pattern 1 of 3 in this row)  fmt 0%
        values: H=0.7936720043
    K:L  =average.weighted((1+sum(Inputs!$H$308:$H$309))*(1+Inputs!$H$311),K9,(1+sum(Inputs!$H$308:$H$309))*(1+Inputs!$H$312),K10)   <- Google-only formula recovered from the export wrapper, as in K29; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.7721968728, L=0.7744094045
    M:AL  =(1+sum(Inputs!$H$308:$H$309))*(1+Inputs!$H$313)   <- as written in M29  (pattern 3 of 3 in this row)  fmt 0%
        values: M=0.8125, N=0.8125, O=0.8125, P=0.8125, Q=0.8125, R=0.8125, S=0.8125, T=0.8125, U=0.8125, V=0.8125, W=0.8125, X=0.8125, Y=0.8125, Z=0.8125, AA=0.8125, AB=0.8125, AC=0.8125, AD=0.8125, AE=0.8125, AF=0.8125, AG=0.8125, AH=0.8125, AI=0.8125, AJ=0.8125, AK=0.8125, AL=0.8125
[30] D="Adjustment for chance someone else would fund this without us ("funging")" [note] | F="%" | G="supp" | K:AL="-"
    H  =(1+Inputs!H305)   <- as written in H30  fmt 0%
        values: H=0.925
[31] D="Adjustment for value lost due to diverting funding away from alternative spending opportunities ("leverage")" [note] | F="UoV" | G="main" | I="10% - 80%" | J="5x - 36x" | K:AL="-"
    H  =sum('Main CEA'!H32,'Main CEA'!H59,'Main CEA'!H80,'Main CEA'!H108)/sum('Main CEA'!H25,'Main CEA'!H52,'Main CEA'!H76,'Main CEA'!H102)   <- as written in H31  fmt 0%
        values: H=0.4752464855
[33] C="Cost-effectiveness of this grant" | F="xcash" | G="calc" | J="3x - 34x" [note]
    H  =(H26*H29*H30*H31)/H6/Inputs!H289   <- as written in H33  fmt #,##0
        values: H=21.63925431
```
