# External validity

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] H="Overall" | I="Andhra Pradesh" | J="Madhya Pradesh" | K="Rajasthan" | L="Odisha" | M="Jharkhand" | N="Assam" | O="Telangana" | P="Gujarat" | Q="Tamil Nadu" | R="Kerala" | S="Uttarakhand" | T="Maharashtra" | U="Himachal Pradesh" | V="Arunachal Pradesh" | W="Bihar" | X="Chattisgarh" | Y="Goa" | Z="Haryana" | AA="Karnataka" | AB="Manipur" | AC="Meghalaya" | AD="Mizoram" | AE="Nagaland" | AF="Punjab" | AG="Sikkim" | AH="Tripura" | AI="Uttar Pradesh" | AJ="West Bengal"
[2] A="Final external validity adjustment for the effect of chlorination on morbidity" | F="%" | G="feed" | H="-"
    I:AJ  =I41   <- as written in I2  fmt "+"0%;"-"0%;
        values: I=0.2038068291, J=0.5596272728, K=0.2397209111, L=0.3218627484, M=0.268656701, N=-0.1071110088, O=0.2689842372, P=0.2038068291, Q=-0.2790380511, R=-0.8869171427, S=0.1000550367, T=0.2038118307, U=-0.03162993067, V=-0.6528105341, W=0.3155395286, X=-0.07020431504, Y=-0.8483427583, Z=0.112824488, AA=0.0002936977732, AB=-0.3265859543, AC=-0.3199351984, AD=-0.5517190441, AE=-0.8736106292, AF=-0.1087786994, AG=-0.8257301882, AH=-0.441311494, AI=0.2942571097, AJ=0.3009078656
[3] A="Final external validity adjustment for the effect of chlorination on mortality among children under five" | F="%" | G="feed" | H="-"
    I:AJ  =I42   <- as written in I3  fmt "+"0%;"-"0%;
        values: I=-0.4086509594, J=-0.1462713225, K=-0.3824551068, L=-0.3489199645, M=-0.1530739884, N=-0.2858823879, O=-0.1962881807, P=-0.4586888689, Q=-0.7293312938, R=-0.9893472328, S=-0.4084016019, T=-0.5659611488, U=-0.6419859528, V=-0.7554052468, W=0.3913377126, X=-0.6353216341, Y=-0.9542051454, Z=-0.3867071464, AA=-0.6922595968, AB=-0.5407384919, AC=-0.6415575943, AD=-0.8062745864, AE=-0.9424866582, AF=-0.3580800976, AG=-0.8826640756, AH=-0.7889323833, AI=0.04504402787, AJ=-0.5571905416
[4] A="Final external validity adjustment for the effect of chlorination on mortality among people over five" | F="%" | G="feed" | H="-"
    I:AJ  =I43   <- as written in I4  fmt "+"0%;"-"0%;
        values: I=-0.4377432461, J=-0.1074731992, K=-0.4407156647, L=-0.001560993287, M=-0.02010559601, N=-0.6283395539, O=-0.4631996682, P=-0.6739072793, Q=-0.8293661182, R=-0.9804000148, S=-0.6839405936, T=-0.6607263559, U=-0.7890270311, V=-0.8840515166, W=0.02602848049, X=-0.5125354857, Y=-0.977908323, Z=-0.6484169469, AA=-0.6924675518, AB=-0.7609119611, AC=-0.7071017293, AD=-0.875985076, AE=-0.9652888222, AF=-0.7770246589, AG=-0.9564263426, AH=-0.8266276575, AI=-0.2543432123, AJ=-0.5206462111
[5] A="Proportion of all-cause mortality due to enteric infections"
[7] C="Proportion of all-cause mortality due to enteric infections"
[8]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E161)), Inputs!E161)   <- as written in E8  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:H  =Inputs!F161   <- as written in F8  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=0.1162476841
[9]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E166)), Inputs!E166)   <- as written in E9  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F166   <- as written in F9  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=-, I=0.0571046407, J=0.06363314064, K=0.05790671353, L=0.0572574924, M=0.07760427809, N=0.09297294443, O=0.0736255305, P=0.05227264361, Q=0.04364253938, R=0.010950904, S=0.06251682088, T=0.04191353662, U=0.04297768505, V=0.08189641791, W=0.1229455925, X=0.04559390429, Y=0.03510248326, Z=0.06406569469, AA=0.03576360547, AB=0.07927973443, AC=0.06127077807, AD=0.05023664373, AE=0.05289837862, AF=0.08372971109, AG=0.07826960578, AH=0.04391735531, AI=0.09386384443, AJ=0.0395689621
[10] E="Adjustment for proportion of all-cause mortality among children under five due to enteric infection" | F="%" | G="calc"
    I:AJ  =(I9/$H$8)-1   <- as written in I10  fmt "+"0%;"-"0%;
        values: I=-0.508767498, J=-0.4526072399, K=-0.5018678094, L=-0.5074526185, M=-0.332423018, N=-0.2002168029, O=-0.3666494857, P=-0.5503338925, Q=-0.6245728272, R=-0.9057967986, S=-0.4622101818, T=-0.6394462655, U=-0.6302921182, V=-0.2955006497, W=0.05761756476, X=-0.607786558, Y=-0.6980371391, Z=-0.4488862708, AA=-0.692349953, AB=-0.3180102033, AC=-0.4729290432, AD=-0.5678482188, AE=-0.5449511185, AF=-0.2797300716, AG=-0.3266996551, AH=-0.6222087721, AI=-0.1925529943, AJ=-0.6596150503
[11]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E171)), Inputs!E171)   <- as written in E11  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F171   <- as written in F11  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=-, I=0.07868883163, J=0.09641301491, K=0.07600531225, L=0.1272536929, M=0.1301278872, N=0.07012681168, O=0.07126753979, P=0.04563725561, Q=0.03987384769, R=0.02920076233, S=0.04840492205, T=0.04748175198, U=0.03670461521, V=0.0562644077, W=0.1313985984, X=0.08832643429, Y=0.02454148004, Z=0.05322755018, AA=0.05179628738, AB=0.05981510895, AC=0.07256074429, AD=0.04660782973, AE=0.04626941587, AF=0.04215086563, AG=0.04212472423, AH=0.05228117015, AI=0.09706298317, AJ=0.06207901876
[12]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E172)), Inputs!E172)   <- as written in E12  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F172   <- as written in F12  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=-0.31, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[13] E="Adjustment for proportion of all-cause mortality among people over five due to enteric infection" | F="%" | G="calc" | H="-"
    I:AJ  =(I11*(1+$H$12)/$H$8)-1   <- as written in I13  fmt "+"0%;"-"0%;
        values: I=-0.5329344042, J=-0.4277307044, K=-0.5488627075, L=-0.2446727106, M=-0.2276126369, N=-0.5837551479, O=-0.5769842398, P=-0.7291154089, Q=-0.7633247051, R=-0.8266758932, S=-0.7126876421, T=-0.7181672123, U=-0.7821360082, V=-0.6660368624, W=-0.2200702007, X=-0.4757294294, Y=-0.8543315391, Z=-0.6840624403, AA=-0.6925578468, AB=-0.6449613125, AC=-0.5693082924, AD=-0.7233544671, AE=-0.7253631571, AF=-0.7498092326, AG=-0.7499643976, AH=-0.6896797756, AI=-0.4238727513, AJ=-0.6315236447
[15] A="Baseline water contamination"
[17] C="Baseline water contamination"
[18]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E175)), Inputs!E175)   <- as written in E18  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F175   <- as written in F18  (pattern 2 of 2 in this row)
        values: F=arbitrary units, G=input, H=2.141414141, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[19]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E176)), Inputs!E176)   <- as written in E19  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F176   <- as written in F19  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=-, I=0.954, J=0.855, K=0.956, L=0.895, M=0.842, N=0.852, O=0.984, P=0.96, Q=0.982, R=0.934, S=0.935, T=0.889, U=0.961, V=0.934, W=0.991, X=0.947, Y=0.974, Z=0.982, AA=0.943, AB=0.685, AC=0.752, AD=0.926, AE=0.898, AF=0.985, AG=0.909, AH=0.844, AI=0.991, AJ=0.97
[20]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E177)), Inputs!E177)   <- as written in E20  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F177   <- as written in F20  (pattern 2 of 2 in this row)
        values: F=arbitrary units, G=input, H=-, I=2, J=2.5, K=2, L=2.5, M=2.5, N=2.5, O=2, P=2, Q=2, R=2, S=2, T=2.5, U=2, V=2, W=2, X=2, Y=2, Z=2, AA=2, AB=2.5, AC=2.5, AD=2, AE=2.5, AF=2, AG=2, AH=2.5, AI=2, AJ=2
[21] E="Adjustment for baseline water contamination" | F="%" | G="calc" | H="-"
    I:AJ  =I20/$H$18-1   <- as written in I21  fmt "+"0%;"-"0%;
        values: I=-0.06603773567, J=0.1674528304, K=-0.06603773567, L=0.1674528304, M=0.1674528304, N=0.1674528304, O=-0.06603773567, P=-0.06603773567, Q=-0.06603773567, R=-0.06603773567, S=-0.06603773567, T=0.1674528304, U=-0.06603773567, V=-0.06603773567, W=-0.06603773567, X=-0.06603773567, Y=-0.06603773567, Z=-0.06603773567, AA=-0.06603773567, AB=0.1674528304, AC=0.1674528304, AD=-0.06603773567, AE=0.1674528304, AF=-0.06603773567, AG=-0.06603773567, AH=0.1674528304, AI=-0.06603773567, AJ=-0.06603773567
[23] A="Expected increase in chlorination due to intervention"
[25] C="Expected increase in chlorination"
[26]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E180)), Inputs!E180)   <- as written in E26  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F180   <- as written in F26  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=0.4680983008, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[27]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E181)), Inputs!E181)   <- as written in E27  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F181   <- as written in F27  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=-, I=0.129, J=0.096, K=0.102, L=0.239, M=0.271, N=0.497, O=0.08, P=0.129, Q=0.492, R=0.949, S=0.207, T=0.31, U=0.306, V=0.773, W=0.045, X=0.335, Y=0.92, Z=0.1974, AA=0.282, AB=0.629, AC=0.625, AD=0.697, AE=0.958, AF=0.364, AG=0.903, AH=0.698, AI=0.061, AJ=0.056
[28]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E182)), Inputs!E182)   <- as written in E28  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F182   <- as written in F28  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=-0.3333333333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[29]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E183)), Inputs!E183)   <- as written in E29  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F183   <- as written in F29  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=0.02134336055, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[30] E="Percentage of rural households chlorinating water, adjusted for self-report bias" | F="%" | G="calc" | H="-"
    I:AJ  =I27*(1+$H$28)-$H$29   <- as written in I30  fmt 0%
        values: I=0.06465663945, J=0.04265663945, K=0.04665663945, L=0.1379899728, M=0.1593233061, N=0.3099899728, O=0.03198997279, P=0.06465663945, Q=0.3066566395, R=0.6113233061, S=0.1166566395, T=0.1853233061, U=0.1826566395, V=0.4939899728, W=0.008656639453, X=0.2019899728, Y=0.5919899728, Z=0.1102566395, AA=0.1666566395, AB=0.3979899728, AC=0.3953233061, AD=0.4433233061, AE=0.6173233061, AF=0.2213233061, AG=0.5806566395, AH=0.4439899728, AI=0.01932330612, AJ=0.01598997279
[31]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E184)), Inputs!E184)   <- as written in E31  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F184   <- as written in F31  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=0.656, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[32]
    E  =HYPERLINK(buildUrl(CELL("address", Inputs!E185)), Inputs!E185)   <- as written in E32  (pattern 1 of 2 in this row)
        values: E=#NAME?
    F:AJ  =Inputs!F185   <- as written in F32  (pattern 2 of 2 in this row)
        values: F=%, G=input, H=0.68, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[33] E="Increase in water chlorination due to intervention based on adherence in Pickering et al. 2019" | F="ppt" | G="calc" | H="-"
    I:AJ  =$H31-I$30   <- as written in I33  fmt 0%
        values: I=0.5913433605, J=0.6133433605, K=0.6093433605, L=0.5180100272, M=0.4966766939, N=0.3460100272, O=0.6240100272, P=0.5913433605, Q=0.3493433605, R=0.04467669388, S=0.5393433605, T=0.4706766939, U=0.4733433605, V=0.1620100272, W=0.6473433605, X=0.4540100272, Y=0.06401002721, Z=0.5457433605, AA=0.4893433605, AB=0.2580100272, AC=0.2606766939, AD=0.2126766939, AE=0.03867669388, AF=0.4346766939, AG=0.07534336055, AH=0.2120100272, AI=0.6366766939, AJ=0.6400100272
[34] E="Increase in water chlorination due to intervention based on adherence in ILC Kenya pilot" | F="ppt" | G="calc" | H="-"
    I:AJ  =$H32-I$30   <- as written in I34  fmt 0%
        values: I=0.6153433605, J=0.6373433605, K=0.6333433605, L=0.5420100272, M=0.5206766939, N=0.3700100272, O=0.6480100272, P=0.6153433605, Q=0.3733433605, R=0.06867669388, S=0.5633433605, T=0.4946766939, U=0.4973433605, V=0.1860100272, W=0.6713433605, X=0.4780100272, Y=0.08801002721, Z=0.5697433605, AA=0.5133433605, AB=0.2820100272, AC=0.2846766939, AD=0.2366766939, AE=0.06267669388, AF=0.4586766939, AG=0.09934336055, AH=0.2360100272, AI=0.6606766939, AJ=0.6640100272
[35] E="Increase in water chlorination due to intervention based on adherence, average from Pickering et al. 2019 and ILC Kenya pilot" | F="ppt" | G="calc" | H="-"
    I:AJ  =average(I33:I34)   <- as written in I35  fmt 0%
        values: I=0.6033433605, J=0.6253433605, K=0.6213433605, L=0.5300100272, M=0.5086766939, N=0.3580100272, O=0.6360100272, P=0.6033433605, Q=0.3613433605, R=0.05667669388, S=0.5513433605, T=0.4826766939, U=0.4853433605, V=0.1740100272, W=0.6593433605, X=0.4660100272, Y=0.07601002721, Z=0.5577433605, AA=0.5013433605, AB=0.2700100272, AC=0.2726766939, AD=0.2246766939, AE=0.05067669388, AF=0.4466766939, AG=0.08734336055, AH=0.2240100272, AI=0.6486766939, AJ=0.6520100272
[36] E="Adjustment for expected increase in chlorination due to intervention" | F="%" | G="calc" | H="-"
    I:AJ  =I35/$H$26-1   <- as written in I36  fmt "+"0%;"-"0%;
        values: I=0.2889244834, J=0.3359231586, K=0.327377945, L=0.1322622328, M=0.08668775985, N=-0.2351819551, O=0.3587103951, P=0.2889244834, Q=-0.2280609438, R=-0.8789213851, S=0.1778367057, T=0.03114387098, U=0.03684068009, V=-0.6282617841, W=0.4085574748, X=-0.004461185991, Y=-0.8376195191, Z=0.1915090476, AA=0.07102153478, AB=-0.4231766559, AC=-0.4174798468, AD=-0.5200224109, AE=-0.8917392056, AF=-0.04576305207, AG=-0.8134080803, AH=-0.5214466132, AI=0.3857702384, AJ=0.3928912498
[38] A="Final external validity adjustment"
[40] C="Final external validity adjustment"
[41] E="External validity adjustment for the effect of chlorination on morbidity" | F="%" | G="calc" | H="-"
    I:AJ  =((1+I21)*(1+I36))-1   <- as written in I41  fmt "+"0%;"-"0%;
        values: I=0.2038068291, J=0.5596272728, K=0.2397209111, L=0.3218627484, M=0.268656701, N=-0.1071110088, O=0.2689842372, P=0.2038068291, Q=-0.2790380511, R=-0.8869171427, S=0.1000550367, T=0.2038118307, U=-0.03162993067, V=-0.6528105341, W=0.3155395286, X=-0.07020431504, Y=-0.8483427583, Z=0.112824488, AA=0.0002936977732, AB=-0.3265859543, AC=-0.3199351984, AD=-0.5517190441, AE=-0.8736106292, AF=-0.1087786994, AG=-0.8257301882, AH=-0.441311494, AI=0.2942571097, AJ=0.3009078656
[42] E="External validity adjustment for the effect of chlorination on mortality among children under five" | F="%" | G="calc" | H="-"
    I:AJ  =((1+I10)*(1+I21)*(1+I36))-1   <- as written in I42  fmt "+"0%;"-"0%;
        values: I=-0.4086509594, J=-0.1462713225, K=-0.3824551068, L=-0.3489199645, M=-0.1530739884, N=-0.2858823879, O=-0.1962881807, P=-0.4586888689, Q=-0.7293312938, R=-0.9893472328, S=-0.4084016019, T=-0.5659611488, U=-0.6419859528, V=-0.7554052468, W=0.3913377126, X=-0.6353216341, Y=-0.9542051454, Z=-0.3867071464, AA=-0.6922595968, AB=-0.5407384919, AC=-0.6415575943, AD=-0.8062745864, AE=-0.9424866582, AF=-0.3580800976, AG=-0.8826640756, AH=-0.7889323833, AI=0.04504402787, AJ=-0.5571905416
[43] E="External validity adjustment for the effect of chlorination on mortality among people over five" | F="%" | G="calc" | H="-"
    I:AJ  =((1+I13)*(1+I21)*(1+I36))-1   <- as written in I43  fmt "+"0%;"-"0%;
        values: I=-0.4377432461, J=-0.1074731992, K=-0.4407156647, L=-0.001560993287, M=-0.02010559601, N=-0.6283395539, O=-0.4631996682, P=-0.6739072793, Q=-0.8293661182, R=-0.9804000148, S=-0.6839405936, T=-0.6607263559, U=-0.7890270311, V=-0.8840515166, W=0.02602848049, X=-0.5125354857, Y=-0.977908323, Z=-0.6484169469, AA=-0.6924675518, AB=-0.7609119611, AC=-0.7071017293, AD=-0.875985076, AE=-0.9652888222, AF=-0.7770246589, AG=-0.9564263426, AH=-0.8266276575, AI=-0.2543432123, AJ=-0.5206462111
```
