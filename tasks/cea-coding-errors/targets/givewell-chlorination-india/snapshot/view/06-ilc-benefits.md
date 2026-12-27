# ILC benefits

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] E="unit" | F="type" | G="Overall" | H="Andhra Pradesh" | I="Madhya Pradesh" | J="Rajasthan" | K="Odisha" | L="Jharkhand" | M="Assam" | N="Telangana" | O="Gujarat" | P="Tamil Nadu" | Q="Kerala" | R="Uttarakhand" | S="Maharashtra" | T="Himachal Pradesh" | U="Arunachal Pradesh" | V="Bihar" | W="Chattisgarh" | X="Goa" | Y="Haryana" | Z="Karnataka" | AA="Manipur" | AB="Meghalaya" | AC="Mizoram" | AD="Nagaland" | AE="Punjab" | AF="Sikkim" | AG="Tripura" | AH="Uttar Pradesh" | AI="West Bengal"
[2] C="Number of people reached by program (arbitrary value)" | E="#" | F="input"
    G  entered values: G=100000  fmt #,##0
[3]
    C  =HYPERLINK(buildUrl(CELL("address", Inputs!E147)), Inputs!E147)   <- as written in C3  (pattern 1 of 2 in this row)
        values: C=#NAME?
    E:AI  =Inputs!F147   <- as written in E3  (pattern 2 of 2 in this row)
        values: E=%, F=input, G=-, H=0.07, I=0.086, J=0.094, K=0.081, L=0.103, M=0.085, N=0.073, O=0.078, P=0.071, Q=0.062, R=0.078, S=0.074, T=0.065, U=0.083, V=0.121, W=0.079, X=0.049, Y=0.083, Z=0.073, AA=0.097, AB=0.131, AC=0.088, AD=0.081, AE=0.068, AF=0.051, AG=0.079, AH=0.1, AI=0.083
    D  EMPTY (no value, no formula)
[4]
    C  =HYPERLINK(buildUrl(CELL("address", Inputs!E148)), Inputs!E148)   <- as written in C4  (pattern 1 of 2 in this row)
        values: C=#NAME?
    E:AI  =Inputs!F148   <- as written in E4  (pattern 2 of 2 in this row)
        values: E=%, F=input, G=-, H=0.155, I=0.189, J=0.199, K=0.174, L=0.229, M=0.21, N=0.147, O=0.174, P=0.149, Q=0.144, R=0.192, S=0.162, T=0.155, U=0.189, V=0.251, W=0.181, X=0.132, Y=0.18, Z=0.159, AA=0.197, AB=0.261, AC=0.217, AD=0.177, AE=0.158, AF=0.146, AG=0.175, AH=0.224, AI=0.168
    D  EMPTY (no value, no formula)
[5]
    C  =HYPERLINK(buildUrl(CELL("address", Inputs!E149)), Inputs!E149)   <- as written in C5  (pattern 1 of 2 in this row)
        values: C=#NAME?
    E:AI  =Inputs!F149   <- as written in E5  (pattern 2 of 2 in this row)
        values: E=%, F=input, G=-, H=0.93, I=0.914, J=0.906, K=0.919, L=0.897, M=0.915, N=0.927, O=0.922, P=0.929, Q=0.938, R=0.922, S=0.926, T=0.935, U=0.917, V=0.879, W=0.921, X=0.951, Y=0.917, Z=0.927, AA=0.903, AB=0.869, AC=0.912, AD=0.919, AE=0.932, AF=0.949, AG=0.921, AH=0.9, AI=0.917
    D  EMPTY (no value, no formula)
[7] C="Mortality reduction among people under age 5"
[8] E="%" | F="input"
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E202)), Inputs!E202)   <- as written in D8  (pattern 1 of 2 in this row)
        values: D=#NAME?
    G:AI  =Inputs!H202   <- as written in G8  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1152947011, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-
[9] E="%" | F="input"
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E208)), Inputs!E208)   <- as written in D9  (pattern 1 of 3 in this row)
        values: D=#NAME?
    G  =Inputs!H208   <- as written in G9  (pattern 2 of 3 in this row)  fmt 0%
        values: G=-0.2490627003
    H:AI  =Inputs!I218   <- as written in H9  (pattern 3 of 3 in this row)  fmt 0%
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-
[10] E="%" | F="supp"
    D  =HYPERLINK(buildUrl(CELL("address", 'External validity'!E42)), 'External validity'!E42)   <- as written in D10  (pattern 1 of 2 in this row)
        values: D=#NAME?
    G:AI  ='External validity'!H42   <- as written in G10  (pattern 2 of 2 in this row)
        values: G=-, H=-0.4086509594, I=-0.1462713225, J=-0.3824551068, K=-0.3489199645, L=-0.1530739884, M=-0.2858823879, N=-0.1962881807, O=-0.4586888689, P=-0.7293312938, Q=-0.9893472328, R=-0.4084016019, S=-0.5659611488, T=-0.6419859528, U=-0.7554052468, V=0.3913377126, W=-0.6353216341, X=-0.9542051454, Y=-0.3867071464, Z=-0.6922595968, AA=-0.5407384919, AB=-0.6415575943, AC=-0.8062745864, AD=-0.9424866582, AE=-0.3580800976, AF=-0.8826640756, AG=-0.7889323833, AH=0.04504402787, AI=-0.5571905416
[11] D="Expected reduction in all-cause mortality among children under age 5 receiving water chlorination" | E="%" | F="calc" | G="-"
    H:AI  =$G$8*(1+$G$9)*(1+H10)   <- as written in H11  fmt 0.0%
        values: H=0.05119846272, I=0.07391505332, J=0.05346647584, K=0.05636991799, L=0.07332608469, M=0.06182765411, N=0.06958463917, O=0.04686622597, P=0.02343425069, Q=0.0009223069051, R=0.05122005187, S=0.03757868943, T=0.03099653096, U=0.02117679152, V=0.1204607552, W=0.03157352163, X=0.003964876906, Y=0.05309833811, Z=0.02664388454, AA=0.03976244415, AB=0.03103361785, AC=0.01677257032, AD=0.004979452886, AE=0.05557684199, AF=0.01015883774, AG=0.01827404251, AH=0.09047896255, AI=0.03833804063
[12]
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E209)), Inputs!E209)   <- as written in D12  (pattern 1 of 2 in this row)
        values: D=#NAME?
    E:AI  =Inputs!F209   <- as written in E12  (pattern 2 of 2 in this row)
        values: E=%, F=input, G=-, H=0.0905, I=0.1775, J=0.1512, K=0.1486, L=0.1463, M=0.1001, N=0.1003, O=0.1084, P=0.0539, Q=0.007, R=0.1249, S=0.1033, T=0.0858, U=0.0408, V=0.1629, W=0.0972, X=0.0159, Y=0.1176, Z=0.0771, AA=0.0724, AB=0.0832, AC=0.0634, AD=0.0161, AE=0.0873, AF=0.0214, AG=0.0595, AH=0.1491, AI=0.1201
[13] D="Expected reduction in all-cause mortality among children under age 5 receiving water chlorination, adjusted for plausibility" | E="%" | F="calc" | G="-"
    H:AI  =min(H11:H12)   <- as written in H13  fmt 0.0%
        values: H=0.05119846272, I=0.07391505332, J=0.05346647584, K=0.05636991799, L=0.07332608469, M=0.06182765411, N=0.06958463917, O=0.04686622597, P=0.02343425069, Q=0.0009223069051, R=0.05122005187, S=0.03757868943, T=0.03099653096, U=0.02117679152, V=0.1204607552, W=0.03157352163, X=0.003964876906, Y=0.05309833811, Z=0.02664388454, AA=0.03976244415, AB=0.03103361785, AC=0.01677257032, AD=0.004979452886, AE=0.05557684199, AF=0.01015883774, AG=0.01827404251, AH=0.09047896255, AI=0.03833804063
[14] E="%" | F="input"
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E190)), Inputs!E190)   <- as written in D14  (pattern 1 of 2 in this row)
        values: D=#NAME?
    G:AI  =Inputs!H190   <- as written in G14  (pattern 2 of 2 in this row)
        values: G=-, H=0.006080777652, I=0.009130672492, J=0.008600257292, K=0.008045147769, L=0.007095514466, M=0.008681540686, N=0.005270210931, O=0.006118775479, P=0.003241268647, Q=0.001924785822, R=0.005196619973, S=0.004052648936, T=0.00506899526, U=0.0049399614, V=0.007938941643, W=0.008032472011, X=0.003064630761, Y=0.006115144483, Z=0.004866807327, AA=0.00474121554, AB=0.006400319044, AC=0.005966386799, AD=0.006056644387, AE=0.004585784481, AF=0.00380546874, AG=0.005386894085, AH=0.01021228075, AI=0.004864530924
[15] D="Total deaths averted among people under age 5 (per 100,000 total people reached)" | E="#" | F="calc" | G="-"
    H:AI  =$G$2*H3*H13*H14   <- as written in H15  fmt #,##0
        values: H=2.179285275, I=5.804089639, J=4.322359218, K=3.673384992, L=5.358948835, M=4.562454004, N=2.6770978, O=2.236758531, P=0.5392925844, Q=0.01100650818, R=2.076134927, S=1.126969945, T=1.021288245, U=0.8682840214, V=11.57160396, W=2.003546087, X=0.05953933027, Y=2.695043278, Z=0.9465957631, AA=1.828666486, AB=2.601988225, AC=0.8806304507, AD=0.2442860805, AE=1.733071253, AF=0.1971616112, AG=0.7776786188, AH=9.239965676, AI=1.547921649
[16]
    D:F  =HYPERLINK(buildUrl(CELL("address", Inputs!E275)), Inputs!E275)   <- as written in D16  (pattern 1 of 2 in this row)
        values: D=#NAME?, E=#NAME?, F=#NAME?
    G:AI  =Inputs!H275   <- as written in G16  (pattern 2 of 2 in this row)  fmt 0
        values: G=-, H=110.5823607, I=112.6757513, J=111.576535, K=109.3454594, L=107.8807973, M=109.9721239, N=106.4759454, O=108.9948348, P=110.4431361, Q=108.7752765, R=111.7883716, S=111.0265399, T=110.3680396, U=109.9919066, V=108.6193149, W=108.9493996, X=107.4626996, Y=109.8909628, Z=109.1249989, AA=112.4855219, AB=108.4521493, AC=114.9476005, AD=115.2436788, AE=111.7491801, AF=113.8840528, AG=104.7073064, AH=107.2957769, AI=108.8526308
[17] D="Total units of value from averting deaths among people under age 5 (per 100,000 total people reached)" | E="UoV" | F="calc" | G="-"
    H:AI  =H16*H15   <- as written in H17  fmt 0
        values: H=240.9905103, I=653.9801605, J=482.2738645, K=401.6679694, L=578.1276729, M=501.7427569, N=285.0465191, O=243.7951266, P=59.56116428, Q=1.19723597, R=232.0877428, S=125.1235735, T=112.7175815, U=95.50421498, V=1256.899694, W=218.2851434, X=6.398257164, Y=296.1609006, Z=103.2972616, AA=205.6985041, AB=282.1912156, AC=101.2263572, AD=28.15242659, AE=193.6692915, AF=22.45356334, AG=81.42863345, AH=991.4092953, AI=168.4953437
[19] C="Mortality reduction among people over age 5"
[20]
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E212)), Inputs!E212)   <- as written in D20  (pattern 1 of 2 in this row)
        values: D=#NAME?
    E:AI  =Inputs!F212   <- as written in E20  (pattern 2 of 2 in this row)
        values: E=%, F=input, G=0.1152947011, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-
[21]
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E213)), Inputs!E213)   <- as written in D21  (pattern 1 of 2 in this row)
        values: D=#NAME?
    E:AI  =Inputs!F213   <- as written in E21  (pattern 2 of 2 in this row)
        values: E=%, F=input, G=-, H=-0.505282021, I=-0.505282021, J=-0.505282021, K=-0.505282021, L=-0.505282021, M=-0.505282021, N=-0.505282021, O=-0.505282021, P=-0.505282021, Q=-0.505282021, R=-0.505282021, S=-0.505282021, T=-0.505282021, U=-0.505282021, V=-0.505282021, W=-0.505282021, X=-0.505282021, Y=-0.505282021, Z=-0.505282021, AA=-0.505282021, AB=-0.505282021, AC=-0.505282021, AD=-0.505282021, AE=-0.505282021, AF=-0.505282021, AG=-0.505282021, AH=-0.505282021, AI=-0.505282021
[22] E="%" | F="supp"
    D  =HYPERLINK(buildUrl(CELL("address", 'External validity'!E43)), 'External validity'!E43)   <- as written in D22  (pattern 1 of 2 in this row)
        values: D=#NAME?
    G:AI  ='External validity'!H43   <- as written in G22  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=-, H=-0.4377432461, I=-0.1074731992, J=-0.4407156647, K=-0.001560993287, L=-0.02010559601, M=-0.6283395539, N=-0.4631996682, O=-0.6739072793, P=-0.8293661182, Q=-0.9804000148, R=-0.6839405936, S=-0.6607263559, T=-0.7890270311, U=-0.8840515166, V=0.02602848049, W=-0.5125354857, X=-0.977908323, Y=-0.6484169469, Z=-0.6924675518, AA=-0.7609119611, AB=-0.7071017293, AC=-0.875985076, AD=-0.9652888222, AE=-0.7770246589, AF=-0.9564263426, AG=-0.8266276575, AH=-0.2543432123, AI=-0.5206462111
[23] D="Expected reduction in all-cause mortality among people over age 5 receiving water chlorination" | E="%" | F="calc" | G="-"
    H:AI  =$G$20*(1+H21)*(1+H22)   <- as written in H23  fmt 0.0%
        values: H=0.032070204, I=0.05090826635, J=0.03190066212, K=0.05694932504, L=0.05589157128, M=0.02119890289, N=0.0306182114, O=0.0185997945, P=0.009732677043, Q=0.001117951044, R=0.01802751069, S=0.01935161277, T=0.01203355247, U=0.006613511514, V=0.05852298342, W=0.0278041772, X=0.001260073059, Y=0.02005372129, Z=0.01754114697, AA=0.01363719, AB=0.01670643746, AC=0.007073608069, AD=0.001979868707, AE=0.01271814812, AF=0.002485370023, AG=0.009888874353, AH=0.04253104144, AI=0.02734155472
[24]
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E214)), Inputs!E214)   <- as written in D24  (pattern 1 of 2 in this row)
        values: D=#NAME?
    E:AI  =Inputs!F214   <- as written in E24  (pattern 2 of 2 in this row)
        values: E=%, F=input, G=-, H=0.0502, I=0.0798, J=0.0624, K=0.0886, L=0.0758, M=0.0413, N=0.0478, O=0.0484, P=0.0217, Q=0.0021, R=0.0447, S=0.0426, T=0.0289, U=0.0152, V=0.0746, W=0.0516, X=0.0037, Y=0.0409, Z=0.0309, AA=0.0331, AB=0.0374, AC=0.0223, AD=0.0069, AE=0.0245, AF=0.0069, AG=0.0196, AH=0.0725, AI=0.0428
[25] D="Expected reduction in all-cause mortality among people over age 5 receiving water chlorination, adjusted for plausibility" | E="%" | F="calc" | G="-"
    H:AI  =min(H23:H24)   <- as written in H25  fmt 0.0%
        values: H=0.032070204, I=0.05090826635, J=0.03190066212, K=0.05694932504, L=0.05589157128, M=0.02119890289, N=0.0306182114, O=0.0185997945, P=0.009732677043, Q=0.001117951044, R=0.01802751069, S=0.01935161277, T=0.01203355247, U=0.006613511514, V=0.05852298342, W=0.0278041772, X=0.001260073059, Y=0.02005372129, Z=0.01754114697, AA=0.01363719, AB=0.01670643746, AC=0.007073608069, AD=0.001979868707, AE=0.01271814812, AF=0.002485370023, AG=0.009888874353, AH=0.04253104144, AI=0.02734155472
[26] E="%" | F="supp" | G="-"
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E194)), Inputs!E194)   <- as written in D26  (pattern 1 of 2 in this row)
        values: D=#NAME?
    H:AI  =Inputs!I194   <- as written in H26  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.007515444179, I=0.006508646261, J=0.006449026903, K=0.00728237873, L=0.005051893077, M=0.006543795708, N=0.005889812716, O=0.006758800267, P=0.008002321891, Q=0.007657080605, R=0.007922762616, S=0.00685736372, T=0.007539950816, U=0.004065185574, V=0.005226088841, W=0.007699696312, X=0.007125342435, Y=0.006180190025, Z=0.008144793593, AA=0.00574000885, AB=0.004492180831, AC=0.005289504742, AD=0.005128924466, AE=0.007202556211, AF=0.005202116535, AG=0.00650217105, AH=0.007071562348, AI=0.006009095391
[27] D="Total deaths averted among people over age 5 (per 100,000 total people reached)" | E="#" | F="calc" | G="-"
    H:AI  =$G$2*H5*H25*H26   <- as written in H27  fmt #,##0
        values: H=22.41503, I=30.28483222, J=18.63897748, K=38.11337025, L=25.32753431, M=12.69299801, N=16.71710371, O=11.59067369, P=7.235424952, Q=0.8029506299, R=13.16871281, S=12.28811698, T=8.483478819, U=2.465368402, V=26.8838907, W=19.71711067, X=0.8538507886, Y=11.36491362, Z=13.24395829, AA=7.068466495, AB=6.521700581, AC=3.412328568, AD=0.933207469, AE=8.53741607, AF=1.226979608, AG=5.921951949, AH=27.06848201, AI=15.06612756
[28]
    D:F  =HYPERLINK(buildUrl(CELL("address", Inputs!E276)), Inputs!E276)   <- as written in D28  (pattern 1 of 2 in this row)
        values: D=#NAME?, E=#NAME?, F=#NAME?
    G:AI  =Inputs!H276   <- as written in G28  (pattern 2 of 2 in this row)  fmt 0
        values: G=-, H=28.82085472, I=43.63520993, J=52.54131294, K=34.08225871, L=32.70076546, M=46.46672958, N=34.9975859, O=42.18320392, P=34.94948614, Q=23.40049782, R=45.17137174, S=34.93334514, T=32.5946509, U=45.31200666, V=41.79407297, W=37.39195284, X=24.22354525, Y=46.66039827, Z=31.55196215, AA=40.18083484, AB=49.22457134, AC=57.25974003, AD=48.05229995, AE=39.5251489, AF=45.07056558, AG=32.03656347, AH=43.90642565, AI=35.8424422
[29] D="Total units of value from averting deaths among people over age 5 (per 100,000 total people reached)" | E="UoV" | F="calc" | G="-"
    H:AI  =H27*H28   <- as written in H29  fmt #,##0
        values: H=646.0203232, I=1321.485012, J=979.3163484, K=1298.989745, L=828.2297592, M=589.8021061, N=585.0582729, O=488.9317519, P=252.8743841, Q=18.78944446, R=594.8488217, S=429.2650317, T=276.5160305, U=111.7107894, V=1123.58729, W=737.2612724, X=20.68329321, Y=530.2913959, Z=417.8728705, AA=284.0168848, AB=321.0279155, AC=195.3890467, AD=44.84276522, AE=337.4426414, AF=55.3006649, AG=189.7189895, AH=1188.480293, AI=540.0068061
[31] C="Morbidity reduction among all ages"
[32]
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E217)), Inputs!E217)   <- as written in D32  (pattern 1 of 2 in this row)
        values: D=#NAME?
    E:AI  =Inputs!F217   <- as written in E32  (pattern 2 of 2 in this row)
        values: E=%, F=input, G=0.262826087, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-
[33]
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E218)), Inputs!E218)   <- as written in D33  (pattern 1 of 2 in this row)
        values: D=#NAME?
    E:AI  =Inputs!F218   <- as written in E33  (pattern 2 of 2 in this row)
        values: E=%, F=input, G=-0.1, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-
[34] E="%" | F="supp"
    D  =HYPERLINK(buildUrl(CELL("address", 'External validity'!E42)), 'External validity'!E41)   <- as written in D34  (pattern 1 of 2 in this row)
        values: D=#NAME?
    G:AI  ='External validity'!H41   <- as written in G34  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=-, H=0.2038068291, I=0.5596272728, J=0.2397209111, K=0.3218627484, L=0.268656701, M=-0.1071110088, N=0.2689842372, O=0.2038068291, P=-0.2790380511, Q=-0.8869171427, R=0.1000550367, S=0.2038118307, T=-0.03162993067, U=-0.6528105341, V=0.3155395286, W=-0.07020431504, X=-0.8483427583, Y=0.112824488, Z=0.0002936977732, AA=-0.3265859543, AB=-0.3199351984, AC=-0.5517190441, AD=-0.8736106292, AE=-0.1087786994, AF=-0.8257301882, AG=-0.441311494, AH=0.2942571097, AI=0.3009078656
[35] D="Expected reduction in morbidity among all people receiving water chlorination" | E="%" | F="calc" | G="-"
    H:AI  =$G$32*(1+$G$33)*(1+H34)   <- as written in H35  fmt 0%
        values: H=0.2847526545, I=0.3689196599, J=0.2932478964, K=0.3126780123, L=0.3000924688, M=0.2112070677, N=0.3001699453, O=0.2847526545, P=0.1705388471, Q=0.0267490124, R=0.2602108446, S=0.2847538376, T=0.2290616244, U=0.08212540387, V=0.3111822959, W=0.2199371054, X=0.03587353145, Y=0.2632313751, Z=0.2366129506, AA=0.1592917007, AB=0.1608648936, AC=0.1060379366, AD=0.02989658138, AE=0.2108125863, AF=0.04122238744, AG=0.1321541225, AH=0.3061480785, AI=0.3077212714
[36]
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E197)), Inputs!E197)   <- as written in D36  (pattern 1 of 2 in this row)
        values: D=#NAME?
    E:AI  =Inputs!F197   <- as written in E36  (pattern 2 of 2 in this row)
        values: E=per 100k, F=input, G=-, H=201.8328263, I=230.3982463, J=211.4326085, K=248.7395384, L=205.7038163, M=171.0835661, N=160.8034174, O=185.8052705, P=171.7897978, Q=169.6437397, R=214.0661834, S=191.7734987, T=160.1494002, U=173.6196987, V=227.8487103, W=187.0510485, X=174.271613, Y=179.4459086, Z=179.4623202, AA=180.1819927, AB=180.3285954, AC=204.4542382, AD=152.5420134, AE=172.419766, AF=184.7974973, AG=180.8666393, AH=232.5670123, AI=175.6458816
[37] D="Total YLDs averted (per 100,000 total people reached)" | E="#" | F="calc" | G="-"
    H:AI  =H35*H36/100000*$G$2   <- as written in H37  fmt #,##0
        values: H=57.47243306, I=84.99844266, J=62.00216767, K=77.77538445, L=61.73016607, M=36.13405832, N=48.26835301, O=52.908544, P=29.29683406, Q=4.537802496, R=55.70234239, S=54.60823971, T=36.68408176, U=14.25858788, V=70.90248479, W=41.13946617, X=6.251738189, Y=47.23579328, Z=42.4631091, AA=28.70149605, AB=29.00854031, AC=21.67990554, AD=4.560484718, AE=36.34825681, AF=7.617794032, AG=23.902272, AH=71.19994394, AI=54.04997401
[38]
    D:F  =HYPERLINK(buildUrl(CELL("address", Inputs!E277)), Inputs!E277)   <- as written in D38  (pattern 1 of 2 in this row)
        values: D=#NAME?, E=#NAME?, F=#NAME?
    G:AI  =Inputs!H277   <- as written in G38  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=2.3, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-
[39] D="Total units of value from averting YLDs among people of all ages (per 100,000 total people reached)" | E="UoV" | F="calc" | G="-"
    H:AI  =H37*$G$38   <- as written in H39  fmt #,##0
        values: H=132.186596, I=195.4964181, J=142.6049856, K=178.8833842, L=141.979382, M=83.10833415, N=111.0172119, O=121.6896512, P=67.38271833, Q=10.43694574, R=128.1153875, S=125.5989513, T=84.37338806, U=32.79475212, V=163.075715, W=94.62077219, X=14.37899784, Y=108.6423245, Z=97.66515092, AA=66.01344091, AB=66.71964272, AC=49.86378274, AD=10.48911485, AE=83.60099066, AF=17.52092627, AG=54.9752256, AH=163.7598711, AI=124.3149402
[41] C="Long-term income increases for people under age 15"
[42] E="UoV" | F="input"
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E221)), Inputs!E221)   <- as written in D42  (pattern 1 of 2 in this row)
        values: D=#NAME?
    G:AI  =Inputs!H221   <- as written in G42  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.126, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-
[43] E="UoV" | F="input"
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E222)), Inputs!E222)   <- as written in D43  (pattern 1 of 2 in this row)
        values: D=#NAME?
    G:AI  =Inputs!H222   <- as written in G43  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.4, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-
[44]
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E198)), Inputs!E198)   <- as written in D44  (pattern 1 of 2 in this row)
        values: D=#NAME?
    E:AI  =Inputs!F198   <- as written in E44  (pattern 2 of 2 in this row)
        values: E=per 100k, F=input, G=-, H=129.9271739, I=143.6193323, J=137.8914248, K=162.0148222, L=154.5276434, M=147.5267869, N=102.4097544, O=121.8275375, P=119.454598, Q=117.9080361, R=146.3928213, S=127.0592942, T=114.4397719, U=128.6403523, V=166.2454384, W=116.7586733, X=123.2674383, Y=116.6829731, Z=109.3256895, AA=151.8809943, AB=135.6294423, AC=147.5462493, AD=112.5025925, AE=112.26972, AF=143.2440511, AG=123.4042775, AH=170.6271909, AI=103.0371031
[45]
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E199)), Inputs!E199)   <- as written in D45  (pattern 1 of 2 in this row)
        values: D=#NAME?
    E:AI  =Inputs!F199   <- as written in E45  (pattern 2 of 2 in this row)
        values: E=per 100k, F=input, G=-, H=188.9791433, I=245.9143379, J=225.4089468, K=231.2037128, L=205.6121202, M=178.490099, N=162.6822114, O=191.8122924, P=172.9531378, Q=170.006907, R=213.6496955, S=188.6527633, T=171.2881544, U=185.5121662, V=239.8144508, W=191.6360548, X=183.8124661, Y=184.4632445, Z=182.4345936, AA=188.595277, AB=184.8875718, AC=235.5470185, AD=169.1157254, AE=174.1456119, AF=209.0955643, AG=185.3257991, AH=245.8211598, AI=179.8015399
[46] D="Adjustment for difference in enteric disease burden between children under five and children 5-14" | E="%" | F="calc" | G="-"
    H:AI  =H45/H44-1   <- as written in H46  fmt "+"0%;"-"0%;
        values: H=0.45450053, I=0.7122648738, J=0.6346842969, K=0.4270528441, L=0.330584714, M=0.209882644, N=0.5885421497, O=0.5744576008, P=0.4478566811, Q=0.4418602211, R=0.4594274064, S=0.4847616185, T=0.4967537208, U=0.4420993326, V=0.4425325176, W=0.6413003795, X=0.4911680541, Y=0.5808925638, Z=0.6687257536, AA=0.2417305922, AB=0.3631816858, AC=0.5964283716, AD=0.5032162517, AE=0.5511360668, AF=0.4597155183, AG=0.5017777573, AH=0.440691595, AI=0.7450174208
[47] D="Total units of value from long-term income increases of children under age 15 receiving a year of ILC (per 100,000 total people reached)" | E="UoV" | F="calc"
    H:AI  =(($G$42*$G$43*H3)+($G$42*$G$43*H4*(1+H46)))*100000   <- as written in H47  fmt #,##0
        values: H=1489.055814, I=2064.475028, J=2113.282962, K=1659.708262, L=2054.827654, M=1708.93979, N=1544.839108, O=1773.856338, P=1445.122453, Q=1358.924474, R=1805.378713, S=1585.238166, T=1496.864007, U=1792.00614, V=2434.701336, W=1895.419858, X=1239.004283, Y=1852.505734, Z=1705.17007, AA=1721.76947, AB=2453.423717, AC=2189.501781, AD=1749.229154, AE=1577.920673, AF=1331.157067, AG=1722.727982, AH=2130.483183, AI=1895.861151
[48] E="UoV" | F="input"
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E223)), Inputs!E223)   <- as written in D48  (pattern 1 of 2 in this row)
        values: D=#NAME?
    G:AI  =Inputs!H223   <- as written in G48  (pattern 2 of 2 in this row)  fmt 0%
        values: G=-0.2490627003, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-
[49] E="UoV" | F="input"
    D  =HYPERLINK(buildUrl(CELL("address", Inputs!E224)), Inputs!E224)   <- as written in D49  (pattern 1 of 2 in this row)
        values: D=#NAME?
    G:AI  =Inputs!H224   <- as written in G49  (pattern 2 of 2 in this row)  fmt 0%
        values: G=-0.6245313502, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-
[50]
    D:AI  =D10   <- as written in D50
        values: D=#NAME?, E=%, F=supp, G=-, H=-0.4086509594, I=-0.1462713225, J=-0.3824551068, K=-0.3489199645, L=-0.1530739884, M=-0.2858823879, N=-0.1962881807, O=-0.4586888689, P=-0.7293312938, Q=-0.9893472328, R=-0.4084016019, S=-0.5659611488, T=-0.6419859528, U=-0.7554052468, V=0.3913377126, W=-0.6353216341, X=-0.9542051454, Y=-0.3867071464, Z=-0.6922595968, AA=-0.5407384919, AB=-0.6415575943, AC=-0.8062745864, AD=-0.9424866582, AE=-0.3580800976, AF=-0.8826640756, AG=-0.7889323833, AH=0.04504402787, AI=-0.5571905416
[51] D="Total units of value from long-term income increases of children under five receiving a year of ILC (per 100,000 total people reached)" | E="UoV" | F="calc" | G="-"
    H:AI  =(H44/sum(H44:H45)*H47*(1+$G$48)*(1+H$50))   <- as written in H51  fmt #,##0
        values: H=269.3986528, I=487.9789421, J=371.9643175, K=334.3417249, L=560.7375713, M=414.6970744, N=360.1903272, O=280.0807976, P=119.9942362, Q=4.451851123, R=326.1106448, S=207.9419307, T=161.179715, U=134.7804747, V=1041.457552, W=196.5175356, X=17.10370284, Y=330.5683083, Z=147.6562891, AA=264.8837453, AB=279.4463922, AC=122.6758936, AD=30.180096, AE=298.1508563, AF=47.68470463, AG=109.1423408, AH=685.0203435, AI=229.6582164
[52] D="Total units of value from long-term income increases of children 5-14 receiving a year of ILC (per 100,000 total people reached)" | E="UoV" | F="calc" | G="-"
    H:AI  =(H45/sum(H44:H45)*H47*(1+$G$49)*(1+H$50))   <- as written in H52  fmt #,##0
        values: H=195.9202416, I=417.7746009, J=304.0221144, K=238.5616547, L=373.0544205, M=250.8673964, N=286.0887583, O=220.4876703, P=86.86722829, Q=3.209473522, R=237.9674062, S=154.3720988, T=120.6231691, U=97.18341634, V=751.1681921, W=161.2721529, X=12.75224764, Y=261.2964902, Z=123.1989261, AA=164.457125, AB=190.468102, AC=97.92163853, AD=22.68360539, AE=231.2362733, AF=34.80305167, AG=81.95376987, AH=493.4515257, AI=200.3787943
```
