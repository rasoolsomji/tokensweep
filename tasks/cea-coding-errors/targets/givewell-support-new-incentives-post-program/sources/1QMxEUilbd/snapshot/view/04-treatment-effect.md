# Treatment effect

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AV="Nigeria"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna - cohort 17" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kaduna" | AH="Kogi" | AI="Kwara" | AJ="Lagos" | AK="Nasarawa" | AL="Niger" | AM="Niger - cohorts 32 & 36" | AN="Niger - cohort 34" | AO="Ogun" | AP="Ondo" | AQ="Osun" | AR="Oyo" | AS="Plateau" | AT="Rivers" | AU="Taraba" | AV="Yobe"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)"
    F:AV  ='Main CEA'!F242   <- as written in F4
        values: F=xcash, G=calc, H=-, I=21.39114891, J=10.77619826, K=19.52561827, L=9.693123654, M=13.30715077, N=17.80064461, O=31.36997896, P=41.54799237, Q=32.68178926, R=1.785172416, S=4.131099056, T=1.658439343, U=1.878061499, V=2.678268296, W=3.14602545, X=5.132451214, Y=1.471267389, Z=2.212361064, AA=1.056305042, AB=1.612482185, AC=1.242582399, AD=1.066346268, AE=1.465675873, AF=1.188054144, AG=5.48021291, AH=2.169610875, AI=2.088129924, AJ=1.135485463, AK=3.43473097, AL=7.815409297, AM=9.477277401, AN=5.541521515, AO=2.568215017, AP=2.36596712, AQ=1.17499937, AR=1.775570235, AS=2.325215401, AT=1.607487976, AU=6.646152192, AV=11.50633892
[5] A="Vaccination coverage rates for the control group of the New Incentives RCT"
[7] C="Vaccination coverage rates for the control group of the New Incentives RCT"
[8] E="Proportion of children in the New Incentives RCT control group who reported receiving the BCG vaccine"
    F:AV  =Inputs!F203   <- as written in F8
        values: F=%, G=input, H=0.63, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[9] E="Proportion of children in the New Incentives RCT control group who reported receiving the 1st dose of the Penta vaccine"
    F:AV  =Inputs!F204   <- as written in F9
        values: F=%, G=input, H=0.5419, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[10] E="Proportion of children in the New Incentives RCT control group who reported receiving the 2nd dose of the Penta vaccine"
    F:AV  =Inputs!F205   <- as written in F10
        values: F=%, G=input, H=0.3961, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[11] E="Proportion of children in the New Incentives RCT control group who reported receiving the 3rd dose of the Penta vaccine"
    F:AV  =Inputs!F206   <- as written in F11
        values: F=%, G=input, H=0.2978, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[12] E="Proportion of children in the New Incentives RCT control group who reported receiving the 1st dose of the PCV vaccine"
    F:AV  =Inputs!F207   <- as written in F12
        values: F=%, G=input, H=0.4954, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[13] E="Proportion of children in the New Incentives RCT control group who reported receiving the 2nd dose of the PCV vaccine"
    F:AV  =Inputs!F208   <- as written in F13
        values: F=%, G=input, H=0.3554, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[14] E="Proportion of children in the New Incentives RCT control group who reported receiving the 3rd dose of the PCV vaccine"
    F:AV  =Inputs!F209   <- as written in F14
        values: F=%, G=input, H=0.266, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[15] E="Proportion of children in the New Incentives RCT control group who reported receiving the measles vaccine"
    F:AV  =Inputs!F210   <- as written in F15
        values: F=%, G=input, H=0.5894, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[17] C="Adjustment for self-report bias"
[18] E="Adjustment for self-report bias in the New Incentives RCT"
    F:AV  =Inputs!F213   <- as written in F18
        values: F=%, G=input, H=-0.2768959, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[20] C="Vaccination coverage rates for the control group of the New Incentives RCT, adjusted for self-report bias"
[21] E="Proportion of children in the New Incentives RCT control group who received the BCG vaccine" | F="%" | G="calc" | I:AV="-"
    H  =H8*(1+H$18)   <- as written in H21  fmt 0%
        values: H=0.455555583
[22] E="Proportion of children in the New Incentives RCT control group who received the 1st dose of the Penta vaccine" | F="%" | G="calc" | I:AV="-"
    H  =H9*(1+H$18)   <- as written in H22  fmt 0%
        values: H=0.3918501118
[23] E="Proportion of children in the New Incentives RCT control group who received the 2nd dose of the Penta vaccine" | F="%" | G="calc" | I:AV="-"
    H  =H10*(1+H$18)   <- as written in H23  fmt 0%
        values: H=0.286421534
[24] E="Proportion of children in the New Incentives RCT control group who received the 3rd dose of the Penta vaccine" | F="%" | G="calc" | I:AV="-"
    H  =H11*(1+H$18)   <- as written in H24  fmt 0%
        values: H=0.215340401
[25] E="Proportion of children in the New Incentives RCT control group who received the 1st dose of the PCV vaccine" | F="%" | G="calc" | I:AV="-"
    H  =H12*(1+H$18)   <- as written in H25  fmt 0%
        values: H=0.3582257711
[26] E="Proportion of children in the New Incentives RCT control group who received the 2nd dose of the PCV vaccine" | F="%" | G="calc" | I:AV="-"
    H  =H13*(1+H$18)   <- as written in H26  fmt 0%
        values: H=0.2569911971
[27] E="Proportion of children in the New Incentives RCT control group who received the 3rd dose of the PCV vaccine" | F="%" | G="calc" | I:AV="-"
    H  =H14*(1+H$18)   <- as written in H27  fmt 0%
        values: H=0.1923456906
[28] E="Proportion of children in the New Incentives RCT control group who received the measles vaccine" | F="%" | G="calc" | I:AV="-"
    H  =H15*(1+H$18)   <- as written in H28  fmt 0%
        values: H=0.4261975565
[30] C="Proportion of vaccine-preventable mortalities that could be prevented by each vaccine dose"
[31] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the BCG vaccine" | G="supp"
    F,H:AV  ='Disease burden'!F386   <- as written in F31
        values: F=%, H=-, I=0.2130561229, J=0.1495066174, K=0.2538059152, L=0.142352577, M=0.1613508026, N=0.2171292656, O=0.2063449503, P=0.2120756039, Q=0.2551576016, R=0.1186511644, S=0.1655407642, T=0.1149178118, U=0.1084451346, V=0.09587263585, W=0.1365687874, X=0.1330226305, Y=0.1341690754, Z=0.1290801497, AA=0.1488661535, AB=0.1293601178, AC=0.1608629671, AD=0.1343483114, AE=0.1431503, AF=0.1335375507, AG=0.142352577, AH=0.1034767696, AI=0.1082965186, AJ=0.1219491987, AK=0.1453348816, AL=0.1464433153, AM=0.1464433153, AN=0.1464433153, AO=0.1134969532, AP=0.1203433377, AQ=0.1363873528, AR=0.09416593052, AS=0.1551285662, AT=0.1325162609, AU=0.1449771876, AV=0.220363738
[32] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the Penta vaccine" | G="supp"
    F,H:AV  ='Disease burden'!F387   <- as written in F32
        values: F=%, H=-, I=0.05396255018, J=0.06898822961, K=0.06374029672, L=0.07577903142, M=0.06045396912, N=0.06531547806, O=0.0751368699, P=0.06143148058, Q=0.06404446842, R=0.05500902725, S=0.05567526944, T=0.07457158448, U=0.08325652291, V=0.08597770583, W=0.06196902407, X=0.07954548647, Y=0.07790999376, Z=0.06978329496, AA=0.06767866343, AB=0.06515864194, AC=0.05653063757, AD=0.0832324011, AE=0.06579264245, AF=0.06542216694, AG=0.07577903142, AH=0.129263489, AI=0.08268829394, AJ=0.06746272567, AK=0.07528719225, AL=0.06932922137, AM=0.06932922137, AN=0.06932922137, AO=0.07702742243, AP=0.05994067732, AQ=0.0763891088, AR=0.09468309769, AS=0.0643942058, AT=0.06673432889, AU=0.05932175074, AV=0.0783569416
[33] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the Penta vaccine" | G="supp"
    F,H:AV  ='Disease burden'!F388   <- as written in F33
        values: F=%, H=-, I=0.08479829314, J=0.1084100751, K=0.1001633234, L=0.1190813351, M=0.09499909433, N=0.1026386084, O=0.1180722241, P=0.09653518376, Q=0.1006413075, R=0.08644275711, S=0.08748970912, T=0.1171839185, U=0.1308316789, V=0.1351078234, W=0.09737989497, X=0.1250000502, Y=0.1224299902, Z=0.1096594635, AA=0.1063521854, AB=0.1023921516, AC=0.08883385904, AD=0.1307937732, AE=0.1033884381, AF=0.1028062623, AG=0.1190813351, AH=0.2031283398, AI=0.1299387476, AJ=0.1060128546, AK=0.118308445, AL=0.1089459193, AM=0.1089459193, AN=0.1089459193, AO=0.1210430924, AP=0.09419249292, AQ=0.1200400281, AR=0.1487877249, AS=0.1011908948, AT=0.1048682311, AU=0.09321989403, AV=0.1231323368
[34] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the Penta vaccine" | G="supp"
    F,H:AV  ='Disease burden'!F389   <- as written in F34
        values: F=%, H=-, I=0.01541787148, J=0.01971092275, K=0.01821151335, L=0.02165115183, M=0.01727256261, N=0.01866156516, O=0.02146767711, P=0.01755185159, Q=0.01829841955, R=0.01571686493, S=0.01590721984, T=0.02130616699, U=0.02378757797, V=0.02456505881, W=0.01770543545, X=0.02272728185, Y=0.02225999822, Z=0.01993808427, AA=0.01933676098, AB=0.01861675484, AC=0.01615161074, AD=0.02378068603, AE=0.01879789784, AF=0.0186920477, AG=0.02165115183, AH=0.03693242542, AI=0.02362522684, AJ=0.01927506448, AK=0.02151062636, AL=0.01980834896, AM=0.01980834896, AN=0.01980834896, AO=0.02200783498, AP=0.0171259078, AQ=0.02182545966, AR=0.02705231363, AS=0.01839834451, AT=0.01906695111, AU=0.01694907164, AV=0.0223876976
[35] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the PCV vaccine" | G="supp"
    F,H:AV  ='Disease burden'!F390   <- as written in F35
        values: F=%, H=-, I=0.1181738708, J=0.135647368, K=0.1147533453, L=0.1476701442, M=0.1447613288, N=0.1078821433, O=0.1068395772, P=0.1096306136, Q=0.08995384177, R=0.1693488583, S=0.15125692, T=0.1647514362, U=0.1776677642, V=0.1342047935, W=0.1407934023, X=0.102736709, Y=0.1566944498, Z=0.1670590839, AA=0.1625472847, AB=0.182926756, AC=0.170192775, AD=0.1605594617, AE=0.1734791492, AF=0.181821525, AG=0.1476701442, AH=0.1278103276, AI=0.1458337075, AJ=0.1719865706, AK=0.1483171175, AL=0.1357733847, AM=0.1357733847, AN=0.1357733847, AO=0.1568062398, AP=0.179480581, AQ=0.1541256077, AR=0.1524209293, AS=0.149593629, AT=0.1728443275, AU=0.1497479586, AV=0.1058149714
[36] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the PCV vaccine" | G="supp"
    F,H:AV  ='Disease burden'!F391   <- as written in F36
        values: F=%, H=-, I=0.185701797, J=0.2131601497, K=0.1803266855, L=0.2320530837, M=0.2274820882, N=0.1695290824, O=0.1678907642, P=0.1722766785, Q=0.1413560371, R=0.2661196345, S=0.2376894457, T=0.258895114, U=0.2791922008, V=0.210893247, W=0.2212467751, X=0.1614433999, Y=0.2462341353, Z=0.2625214176, AA=0.2554314474, AB=0.2874563309, AC=0.2674457893, AD=0.2523077255, AE=0.2726100916, AF=0.2857195393, AG=0.2320530837, AH=0.2008448005, AI=0.2291672547, AJ=0.270264611, AK=0.2330697561, AL=0.2133581759, AM=0.2133581759, AN=0.2133581759, AO=0.2464098054, AP=0.282040913, AQ=0.2421973836, AR=0.2395186031, AS=0.2350757028, AT=0.2716125146, AU=0.2353182207, AV=0.1662806693
[37] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the PCV vaccine" | G="supp"
    F,H:AV  ='Disease burden'!F392   <- as written in F37
        values: F=%, H=-, I=0.03376396308, J=0.03875639086, K=0.03278667009, L=0.04219146976, M=0.04136037967, N=0.03082346952, O=0.03052559349, P=0.03132303246, Q=0.02570109765, R=0.0483853881, S=0.04321626286, T=0.0470718389, U=0.05076221833, V=0.03834422673, W=0.04022668638, X=0.02935334544, Y=0.04476984279, Z=0.04773116683, AA=0.04644208134, AB=0.05226478744, AC=0.04862650714, AD=0.04587413191, AE=0.0495654712, AF=0.05194900715, AG=0.04219146976, AH=0.03651723645, AI=0.04166677359, AJ=0.04913902018, AK=0.0423763193, AL=0.03879239562, AM=0.03879239562, AN=0.03879239562, AO=0.04480178279, AP=0.05128016599, AQ=0.04403588792, AR=0.04354883694, AS=0.04274103686, AT=0.04938409356, AU=0.04278513104, AV=0.03023284896
[38] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the measles vaccine" | G="supp"
    F,H:K,M:AV  ='Disease burden'!F395   <- as written in F38  (pattern 1 of 2 in this row)
        values: F=%, H=-, I=0.06018870098, J=0.04614604414, K=0.06962504338, M=0.03459041188, N=0.08186004324, O=0.07932676199, P=0.06451631358, Q=0.07447915914, R=0.02488238446, S=0.03381332414, T=0.05156302075, U=0.03465796305, V=0.05775526289, W=0.0368672625, X=0.07519471089, Y=0.05338590456, Z=0.04291087739, AA=0.04155260531, AB=0.03915457499, AC=0.05500502443, AD=0.04345313136, AE=0.03547487865, AF=0.0344780951, AG=0.05163118786, AH=0.05236637295, AI=0.08669531866, AJ=0.04545251513, AK=0.04848657665, AL=0.05239504851, AM=0.05239504851, AN=0.05239504851, AO=0.04683484918, AP=0.04575073597, AQ=0.05577858206, AR=0.06020780696, AS=0.04630623306, AT=0.0420349813, AU=0.03726959264, AV=0.08451777711
    L  ='Disease burden'!L393   <- as written in L38  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.1424515162
[40] C="Average proportion of vaccine-preventable mortalities that could be prevented by each vaccine dose in RCT states (Jigawa, Katsina, Zamfara)"
[41] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the BCG vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K31,N31,Q31)   <- as written in H41  fmt 0%
        values: H=0.2420309275
[42] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the Penta vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K32,N32,Q32)   <- as written in H42  fmt 0%
        values: H=0.06436674773
[43] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the Penta vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K33,N33,Q33)   <- as written in H43  fmt 0%
        values: H=0.1011477464
[44] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the Penta vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K34,N34,Q34)   <- as written in H44  fmt 0%
        values: H=0.01839049935
[45] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the PCV vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K35,N35,Q35)   <- as written in H45  fmt 0%
        values: H=0.1041964435
[46] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the PCV vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K36,N36,Q36)   <- as written in H46  fmt 0%
        values: H=0.1637372683
[47] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the PCV vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K37,N37,Q37)   <- as written in H47  fmt 0%
        values: H=0.02977041242
[48] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the measles vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K38,N38,Q38)   <- as written in H48  fmt 0%
        values: H=0.07532141525
[50] C="Vaccination coverage rates for the control group of the New Incentives RCT, adjusted for self-report bias, aggregated across vaccines"
[51] E="Proportion of children in the New Incentives RCT control group who were vaccinated, aggregated across vaccines" | F="%" | G="calc" | I:AV="-"
    H  =SUMPRODUCT(H21:H28,H41:H48)/SUM(H41:H48)   <- as written in H51  fmt 0%
        values: H=0.35751996
[52] E="Corresponding proportion of children in the New Incentives RCT control group who were not vaccinated, aggregated across vaccines" | F="%" | G="calc" | I:AV="-"
    H  =1-H51   <- as written in H52  fmt 0%
        values: H=0.64248004
[56] C="Treatment effects found by the New Incentives' RCT"
[57] E="Increase in the proportion of children receiving the BCG vaccine"
    F:AV  =Inputs!F216   <- as written in F57
        values: F=%, G=input, H=0.1642, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[58] E="Increase in the proportion of children receiving the 1st dose of the Penta vaccine"
    F:AV  =Inputs!F217   <- as written in F58
        values: F=%, G=input, H=0.2093, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[59] E="Increase in the proportion of children receiving the 2nd dose of the Penta vaccine"
    F:AV  =Inputs!F218   <- as written in F59
        values: F=%, G=input, H=0.2659, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[60] E="Increase in the proportion of children receiving the 3rd dose of the Penta vaccine"
    F:AV  =Inputs!F219   <- as written in F60
        values: F=%, G=input, H=0.275, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[61] E="Increase in the proportion of children receiving the 1st dose of the PCV vaccine"
    F:AV  =Inputs!F220   <- as written in F61
        values: F=%, G=input, H=0.2227, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[62] E="Increase in the proportion of children receiving the 2nd dose of the PCV vaccine"
    F:AV  =Inputs!F221   <- as written in F62
        values: F=%, G=input, H=0.2726, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[63] E="Increase in the proportion of children receiving the 3rd dose of the PCV vaccine"
    F:AV  =Inputs!F222   <- as written in F63
        values: F=%, G=input, H=0.2471, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[64] E="Increase in the proportion of children receiving the measles vaccine"
    F:AV  =Inputs!F223   <- as written in F64
        values: F=%, G=input, H=0.1432, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[66] C="Treatment effect found by the New Incentives RCT, aggregated across vaccines"
[67] E="Increase in proportion of children who are vaccinated, aggregated across vaccines" | F="%" | G="calc" | I:AV="-"
    H  =SUMPRODUCT(H41:H48,H57:H64)/SUM(H41:H48)   <- as written in H67  fmt 0%
        values: H=0.2142126286
[69] C="Implied reduction in the proportion of children who are unvaccinated as a result of New Incentives program"
[70] E="Reduction in the proportion of children who are unvaccinated as a result of New Incentives' program, based on GW's analysis of the New Incentives RCT, aggregated across vaccines" | F="%" | G="calc" | I:AV="-"
    H  =H67/H52   <- as written in H70  fmt 0%
        values: H=0.3334152273
```
