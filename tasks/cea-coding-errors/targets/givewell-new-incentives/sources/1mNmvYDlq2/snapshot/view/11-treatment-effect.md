# Treatment effect

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AT="Nigeria"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna - cohort 17" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kaduna" | AH="Kogi" | AI="Kwara" | AJ="Lagos" | AK="Nasarawa" | AL="Niger" | AM="Ogun" | AN="Ondo" | AO="Osun" | AP="Oyo" | AQ="Plateau" | AR="Rivers" | AS="Taraba" | AT="Yobe"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)"
    F:AT  ='Main CEA'!F241   <- as written in F4
        values: F=xcash, G=calc, H=-, I=22.84069637, J=11.3466175, K=20.72350597, L=10.27405629, M=14.12772103, N=19.07404439, O=34.10761469, P=45.35421795, Q=35.21032538, R=2.105768107, S=4.884027219, T=1.964434995, U=2.242222661, V=3.224340229, W=3.792211195, X=6.359185993, Y=1.713517286, Z=2.652853779, AA=1.187734647, AB=1.891501626, AC=1.430621582, AD=1.212240642, AE=1.710766883, AF=1.369678613, AG=6.626278622, AH=2.596252342, AI=2.548921543, AJ=1.310785535, AK=4.17784626, AL=8.049410915, AM=3.148132152, AN=2.867276186, AO=1.366553566, AP=2.148795994, AQ=2.792120581, AR=1.887943811, AS=8.951685244, AT=7.395039127
[5] A="Vaccination coverage rates for the control group of the New Incentives RCT"
[7] C="Vaccination coverage rates for the control group of the New Incentives RCT"
[8] E="Proportion of children in the New Incentives RCT control group who reported receiving the BCG vaccine"
    F:AT  =Inputs!F203   <- as written in F8
        values: F=%, G=input, H=0.63, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[9] E="Proportion of children in the New Incentives RCT control group who reported receiving the 1st dose of the Penta vaccine"
    F:AT  =Inputs!F204   <- as written in F9
        values: F=%, G=input, H=0.5419, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[10] E="Proportion of children in the New Incentives RCT control group who reported receiving the 2nd dose of the Penta vaccine"
    F:AT  =Inputs!F205   <- as written in F10
        values: F=%, G=input, H=0.3961, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[11] E="Proportion of children in the New Incentives RCT control group who reported receiving the 3rd dose of the Penta vaccine"
    F:AT  =Inputs!F206   <- as written in F11
        values: F=%, G=input, H=0.2978, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[12] E="Proportion of children in the New Incentives RCT control group who reported receiving the 1st dose of the PCV vaccine"
    F:AT  =Inputs!F207   <- as written in F12
        values: F=%, G=input, H=0.4954, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[13] E="Proportion of children in the New Incentives RCT control group who reported receiving the 2nd dose of the PCV vaccine"
    F:AT  =Inputs!F208   <- as written in F13
        values: F=%, G=input, H=0.3554, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[14] E="Proportion of children in the New Incentives RCT control group who reported receiving the 3rd dose of the PCV vaccine"
    F:AT  =Inputs!F209   <- as written in F14
        values: F=%, G=input, H=0.266, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[15] E="Proportion of children in the New Incentives RCT control group who reported receiving the measles vaccine"
    F:AT  =Inputs!F210   <- as written in F15
        values: F=%, G=input, H=0.5894, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[17] C="Adjustment for self-report bias"
[18] E="Adjustment for self-report bias in the New Incentives RCT"
    F:AT  =Inputs!F213   <- as written in F18
        values: F=%, G=input, H=-0.2768959, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[20] C="Vaccination coverage rates for the control group of the New Incentives RCT, adjusted for self-report bias"
[21] E="Proportion of children in the New Incentives RCT control group who received the BCG vaccine" | F="%" | G="calc" | I:AT="-"
    H  =H8*(1+H$18)   <- as written in H21  fmt 0%
        values: H=0.455555583
[22] E="Proportion of children in the New Incentives RCT control group who received the 1st dose of the Penta vaccine" | F="%" | G="calc" | I:AT="-"
    H  =H9*(1+H$18)   <- as written in H22  fmt 0%
        values: H=0.3918501118
[23] E="Proportion of children in the New Incentives RCT control group who received the 2nd dose of the Penta vaccine" | F="%" | G="calc" | I:AT="-"
    H  =H10*(1+H$18)   <- as written in H23  fmt 0%
        values: H=0.286421534
[24] E="Proportion of children in the New Incentives RCT control group who received the 3rd dose of the Penta vaccine" | F="%" | G="calc" | I:AT="-"
    H  =H11*(1+H$18)   <- as written in H24  fmt 0%
        values: H=0.215340401
[25] E="Proportion of children in the New Incentives RCT control group who received the 1st dose of the PCV vaccine" | F="%" | G="calc" | I:AT="-"
    H  =H12*(1+H$18)   <- as written in H25  fmt 0%
        values: H=0.3582257711
[26] E="Proportion of children in the New Incentives RCT control group who received the 2nd dose of the PCV vaccine" | F="%" | G="calc" | I:AT="-"
    H  =H13*(1+H$18)   <- as written in H26  fmt 0%
        values: H=0.2569911971
[27] E="Proportion of children in the New Incentives RCT control group who received the 3rd dose of the PCV vaccine" | F="%" | G="calc" | I:AT="-"
    H  =H14*(1+H$18)   <- as written in H27  fmt 0%
        values: H=0.1923456906
[28] E="Proportion of children in the New Incentives RCT control group who received the measles vaccine" | F="%" | G="calc" | I:AT="-"
    H  =H15*(1+H$18)   <- as written in H28  fmt 0%
        values: H=0.4261975565
[30] C="Proportion of vaccine-preventable mortalities that could be prevented by each vaccine dose"
[31] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the BCG vaccine" | G="supp"
    F,H:AT  ='Disease burden'!F386   <- as written in F31
        values: F=%, H=-, I=0.2132518516, J=0.1496942153, K=0.2540833682, L=0.1426526892, M=0.1615659591, N=0.2173586269, O=0.2065736238, P=0.2122063815, Q=0.2553855433, R=0.1190324684, S=0.1659952044, T=0.1151901722, U=0.1086984583, V=0.09606553322, W=0.1369049395, X=0.1332548262, Y=0.1345563057, Z=0.1293863395, AA=0.149390503, AB=0.129743713, AC=0.1614810983, AD=0.1348211406, AE=0.1436423053, AF=0.1339593931, AG=0.1426526892, AH=0.1038136872, AI=0.1084804024, AJ=0.1223496536, AK=0.1456655078, AL=0.1466846129, AM=0.1137146847, AN=0.1205663622, AO=0.1368081727, AP=0.09441035268, AQ=0.1555894879, AR=0.1328799115, AS=0.1452214792, AT=0.2206874313
[32] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the Penta vaccine" | G="supp"
    F,H:AT  ='Disease burden'!F387   <- as written in F32
        values: F=%, H=-, I=0.05398199809, J=0.06903602447, K=0.06377799126, L=0.07585501647, M=0.0604894716, N=0.06534782594, O=0.07518734008, P=0.06144028285, Q=0.06405717921, R=0.05512994188, S=0.05572874168, T=0.07470448093, U=0.08336946497, V=0.08611107667, W=0.06206811822, X=0.07959358175, Y=0.07807823423, Z=0.0698814149, AA=0.06788236584, AB=0.0653108956, AC=0.05665951776, AD=0.0834495904, AE=0.0659119459, AF=0.06558558685, AG=0.07585501647, AH=0.1293871197, AI=0.08276188417, AJ=0.06761414408, AK=0.0753541632, AL=0.06937196495, AM=0.07708753088, AN=0.06001169239, AO=0.07654763928, AP=0.09476901166, AQ=0.06448728847, AR=0.0668660558, AS=0.05939011872, AT=0.07843428791
[33] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the Penta vaccine" | G="supp"
    F,H:AT  ='Disease burden'!F388   <- as written in F33
        values: F=%, H=-, I=0.08482885414, J=0.1084851813, K=0.1002225577, L=0.1192007402, M=0.09505488394, N=0.1026894408, O=0.1181515344, P=0.09654901591, Q=0.1006612816, R=0.08663276582, S=0.08757373693, T=0.1173927557, U=0.1310091592, V=0.1353174062, W=0.09753561435, X=0.1250756285, Y=0.1226943681, Z=0.109813652, AA=0.1066722892, AB=0.1026314074, AC=0.08903638506, AD=0.1311350706, AE=0.103575915, AF=0.1030630651, AG=0.1192007402, AH=0.2033226166, AI=0.1300543894, AJ=0.1062507978, AK=0.118413685, AL=0.1090130878, AM=0.1211375485, AN=0.09430408804, AO=0.1202891474, AP=0.1489227326, AQ=0.1013371676, AR=0.1050752305, AS=0.09332732942, AT=0.123253881
[34] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the Penta vaccine" | G="supp"
    F,H:AT  ='Disease burden'!F389   <- as written in F34
        values: F=%, H=-, I=0.01542342803, J=0.01972457842, K=0.01822228322, L=0.02167286185, M=0.01728270617, N=0.01867080741, O=0.02148209716, P=0.01755436653, Q=0.0183020512, R=0.01575141197, S=0.01592249762, T=0.02134413741, U=0.02381984713, V=0.02460316476, W=0.01773374806, X=0.02274102336, Y=0.02230806692, Z=0.01996611854, AA=0.01939496167, AB=0.01866025589, AC=0.01618843365, AD=0.02384274011, AE=0.01883198454, AF=0.0187387391, AG=0.02167286185, AH=0.03696774848, AI=0.02364625262, AJ=0.01931832688, AK=0.02152976091, AL=0.01982056141, AM=0.02202500882, AN=0.01714619783, AO=0.02187075408, AP=0.02707686047, AQ=0.01842493956, AR=0.01910458737, AS=0.01696860535, AT=0.02240979655
[35] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the PCV vaccine" | G="supp"
    F,H:AT  ='Disease burden'!F390   <- as written in F35
        values: F=%, H=-, I=0.1181605981, J=0.1356263355, K=0.1147091709, L=0.1476091734, M=0.144741072, N=0.1078550842, O=0.1068024928, P=0.109612984, Q=0.08993211495, R=0.1692917851, S=0.1511953371, T=0.1646625115, U=0.1775673962, V=0.1341656609, W=0.1407525903, X=0.1027130038, Y=0.1565608333, Z=0.1669737634, AA=0.16237003, AB=0.1827742332, AC=0.1699990208, AD=0.1603664659, AE=0.1733324173, AF=0.1816683405, AG=0.1476091734, AH=0.1276813691, AI=0.1457747283, AJ=0.1718528654, AK=0.1482514755, AL=0.1357405214, AM=0.156761029, AN=0.1794246663, AO=0.1539813846, AP=0.152348207, AQ=0.149493917, AR=0.1727240177, AS=0.1497171969, AT=0.1057462474
[36] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the PCV vaccine" | G="supp"
    F,H:AT  ='Disease burden'!F391   <- as written in F36
        values: F=%, H=-, I=0.1856809398, J=0.2131270987, K=0.1802572685, L=0.2319572725, M=0.227450256, N=0.1694865609, O=0.1678324886, P=0.1722489748, Q=0.1413218949, R=0.266029948, S=0.2375926726, T=0.2587553752, U=0.2790344798, V=0.2108317529, W=0.2211826419, X=0.1614061489, Y=0.2460241667, Z=0.2623873425, AA=0.2551529043, AB=0.2872166522, AC=0.2671413185, AD=0.2520044464, AE=0.2723795128, AF=0.2854788208, AG=0.2319572725, AH=0.2006421514, AI=0.229074573, AJ=0.2700545027, AK=0.2329666044, AL=0.2133065336, AM=0.2463387599, AN=0.281953047, AO=0.2419707473, AP=0.2394043253, AQ=0.2349190125, AR=0.2714234564, AS=0.2352698809, AT=0.1661726745
[37] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the PCV vaccine" | G="supp"
    F,H:AT  ='Disease burden'!F392   <- as written in F37
        values: F=%, H=-, I=0.03376017088, J=0.03875038159, K=0.03277404882, L=0.04217404954, M=0.041354592, N=0.03081573834, O=0.03051499793, P=0.03131799542, Q=0.02569488999, R=0.04836908146, S=0.04319866775, T=0.04704643185, U=0.05073354178, V=0.03833304598, W=0.0402150258, X=0.02934657252, Y=0.04473166667, Z=0.04770678954, AA=0.04639143714, AB=0.05222120948, AC=0.04857114881, AD=0.04581899026, AE=0.04952354779, AF=0.05190524014, AG=0.04217404954, AH=0.03648039116, AI=0.04164992237, AJ=0.04910081867, AK=0.04235756444, AL=0.0387830061, AM=0.04478886544, AN=0.05126419036, AO=0.04399468132, AP=0.04352805914, AQ=0.04271254772, AR=0.04934971935, AS=0.04277634197, AT=0.03021321354
[38] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the measles vaccine" | G="supp"
    F,H:K,M:AT  ='Disease burden'!F395   <- as written in F38  (pattern 1 of 2 in this row)
        values: F=%, H=-, I=0.06018652261, J=0.04614131267, K=0.06964455887, M=0.0345916071, N=0.08187040089, O=0.07938336965, P=0.06451834356, Q=0.07451217581, R=0.02489573082, S=0.03381915716, T=0.05157557097, U=0.03465888101, V=0.05777614904, W=0.03688848895, X=0.07519717816, Y=0.05339367249, Z=0.04293808654, AA=0.04158725009, AB=0.03916997243, AC=0.05508896051, AD=0.0434306811, AE=0.03552177042, AF=0.03446870353, AG=0.05162913708, AH=0.052368993, AI=0.08674818942, AJ=0.04549627428, AK=0.04848621993, AL=0.05242159916, AM=0.04685104599, AN=0.04577815532, AO=0.05580300027, AP=0.06021735944, AQ=0.04632468819, AR=0.04207713869, AS=0.03729903428, AT=0.08456684285
    L  ='Disease burden'!L393   <- as written in L38  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.1421617008
[40] C="Average proportion of vaccine-preventable mortalities that could be prevented by each vaccine dose in RCT states (Jigawa, Katsina, Zamfara)"
[41] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the BCG vaccine in RCT states" | F="%" | G="calc" | I:AT="-"
    H  =AVERAGE(K31,N31,Q31)   <- as written in H41  fmt 0%
        values: H=0.2422758461
[42] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the Penta vaccine in RCT states" | F="%" | G="calc" | I:AT="-"
    H  =AVERAGE(K32,N32,Q32)   <- as written in H42  fmt 0%
        values: H=0.06439433214
[43] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the Penta vaccine in RCT states" | F="%" | G="calc" | I:AT="-"
    H  =AVERAGE(K33,N33,Q33)   <- as written in H43  fmt 0%
        values: H=0.1011910934
[44] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the Penta vaccine in RCT states" | F="%" | G="calc" | I:AT="-"
    H  =AVERAGE(K34,N34,Q34)   <- as written in H44  fmt 0%
        values: H=0.01839838061
[45] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the PCV vaccine in RCT states" | F="%" | G="calc" | I:AT="-"
    H  =AVERAGE(K35,N35,Q35)   <- as written in H45  fmt 0%
        values: H=0.1041654567
[46] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the PCV vaccine in RCT states" | F="%" | G="calc" | I:AT="-"
    H  =AVERAGE(K36,N36,Q36)   <- as written in H46  fmt 0%
        values: H=0.1636885748
[47] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the PCV vaccine in RCT states" | F="%" | G="calc" | I:AT="-"
    H  =AVERAGE(K37,N37,Q37)   <- as written in H47  fmt 0%
        values: H=0.02976155905
[48] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the measles vaccine in RCT states" | F="%" | G="calc" | I:AT="-"
    H  =AVERAGE(K38,N38,Q38)   <- as written in H48  fmt 0%
        values: H=0.07534237852
[50] C="Vaccination coverage rates for the control group of the New Incentives RCT, adjusted for self-report bias, aggregated across vaccines"
[51] E="Proportion of children in the New Incentives RCT control group who were vaccinated, aggregated across vaccines" | F="%" | G="calc" | I:AT="-"
    H  =SUMPRODUCT(H21:H28,H41:H48)/SUM(H41:H48)   <- as written in H51  fmt 0%
        values: H=0.3575556581
[52] E="Corresponding proportion of children in the New Incentives RCT control group who were not vaccinated, aggregated across vaccines" | F="%" | G="calc" | I:AT="-"
    H  =1-H51   <- as written in H52  fmt 0%
        values: H=0.6424443419
[56] C="Treatment effects found by the New Incentives' RCT"
[57] E="Increase in the proportion of children receiving the BCG vaccine"
    F:AT  =Inputs!F216   <- as written in F57
        values: F=%, G=input, H=0.1642, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[58] E="Increase in the proportion of children receiving the 1st dose of the Penta vaccine"
    F:AT  =Inputs!F217   <- as written in F58
        values: F=%, G=input, H=0.2093, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[59] E="Increase in the proportion of children receiving the 2nd dose of the Penta vaccine"
    F:AT  =Inputs!F218   <- as written in F59
        values: F=%, G=input, H=0.2659, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[60] E="Increase in the proportion of children receiving the 3rd dose of the Penta vaccine"
    F:AT  =Inputs!F219   <- as written in F60
        values: F=%, G=input, H=0.275, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[61] E="Increase in the proportion of children receiving the 1st dose of the PCV vaccine"
    F:AT  =Inputs!F220   <- as written in F61
        values: F=%, G=input, H=0.2227, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[62] E="Increase in the proportion of children receiving the 2nd dose of the PCV vaccine"
    F:AT  =Inputs!F221   <- as written in F62
        values: F=%, G=input, H=0.2726, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[63] E="Increase in the proportion of children receiving the 3rd dose of the PCV vaccine"
    F:AT  =Inputs!F222   <- as written in F63
        values: F=%, G=input, H=0.2471, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[64] E="Increase in the proportion of children receiving the measles vaccine"
    F:AT  =Inputs!F223   <- as written in F64
        values: F=%, G=input, H=0.1432, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[66] C="Treatment effect found by the New Incentives RCT, aggregated across vaccines"
[67] E="Increase in proportion of children who are vaccinated, aggregated across vaccines" | F="%" | G="calc" | I:AT="-"
    H  =SUMPRODUCT(H41:H48,H57:H64)/SUM(H41:H48)   <- as written in H67  fmt 0%
        values: H=0.2141944222
[69] C="Implied reduction in the proportion of children who are unvaccinated as a result of New Incentives program"
[70] E="Reduction in the proportion of children who are unvaccinated as a result of New Incentives' program, based on GW's analysis of the New Incentives RCT, aggregated across vaccines" | F="%" | G="calc" | I:AT="-"
    H  =H67/H52   <- as written in H70  fmt 0%
        values: H=0.3334054146
```
