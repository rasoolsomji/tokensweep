# Treatment effect

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AV="Nigeria"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna - cohort 17" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kaduna" | AH="Kogi" | AI="Kwara" | AJ="Lagos" | AK="Nasarawa" | AL="Niger" | AM="Niger - cohorts 32 & 36" | AN="Niger - cohort 34" | AO="Ogun" | AP="Ondo" | AQ="Osun" | AR="Oyo" | AS="Plateau" | AT="Rivers" | AU="Taraba" | AV="Yobe"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)"
    F:AV  ='Main CEA'!F242   <- as written in F4
        values: F=xbenchmark, G=calc, H=-, I=20.03960646, J=10.02083846, K=18.1775049, L=9.002767152, M=12.61282684, N=16.80973361, O=29.03701301, P=38.57993882, Q=31.32991169, R=1.694686289, S=3.935219868, T=1.609054963, U=1.790338065, V=2.664778133, W=2.997034537, X=5.069321927, Y=1.476570392, Z=2.079573564, AA=1.081805798, AB=1.530220442, AC=1.220357858, AD=1.083937019, AE=1.430095056, AF=1.168377171, AG=5.190946506, AH=2.260662053, AI=1.992350509, AJ=1.120746184, AK=3.261541663, AL=7.304670065, AM=8.772466493, AN=5.309486223, AO=2.397980114, AP=2.149756328, AQ=1.159477323, AR=1.730630738, AS=2.193617991, AT=1.550050732, AU=6.395027811, AV=11.47196265
[5] A="Vaccination coverage rates for the control group of the New Incentives RCT"
[7] C="Vaccination coverage rates for the control group of the New Incentives RCT"
[8] E="Proportion of children in the New Incentives RCT control group who reported receiving the BCG vaccine"
    F:AV  =Inputs!F208   <- as written in F8
        values: F=%, G=input, H=0.63, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[9] E="Proportion of children in the New Incentives RCT control group who reported receiving the 1st dose of the Penta vaccine"
    F:AV  =Inputs!F209   <- as written in F9
        values: F=%, G=input, H=0.5419, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[10] E="Proportion of children in the New Incentives RCT control group who reported receiving the 2nd dose of the Penta vaccine"
    F:AV  =Inputs!F210   <- as written in F10
        values: F=%, G=input, H=0.3961, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[11] E="Proportion of children in the New Incentives RCT control group who reported receiving the 3rd dose of the Penta vaccine"
    F:AV  =Inputs!F211   <- as written in F11
        values: F=%, G=input, H=0.2978, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[12] E="Proportion of children in the New Incentives RCT control group who reported receiving the 1st dose of the PCV vaccine"
    F:AV  =Inputs!F212   <- as written in F12
        values: F=%, G=input, H=0.4954, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[13] E="Proportion of children in the New Incentives RCT control group who reported receiving the 2nd dose of the PCV vaccine"
    F:AV  =Inputs!F213   <- as written in F13
        values: F=%, G=input, H=0.3554, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[14] E="Proportion of children in the New Incentives RCT control group who reported receiving the 3rd dose of the PCV vaccine"
    F:AV  =Inputs!F214   <- as written in F14
        values: F=%, G=input, H=0.266, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[15] E="Proportion of children in the New Incentives RCT control group who reported receiving the measles vaccine"
    F:AV  =Inputs!F215   <- as written in F15
        values: F=%, G=input, H=0.5894, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[17] C="Adjustment for self-report bias"
[18] E="Adjustment for self-report bias in the New Incentives RCT"
    F:AV  =Inputs!F218   <- as written in F18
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
    F,H:AV  ='Disease burden'!F388   <- as written in F31
        values: F=%, H=-, I=0.1782349073, J=0.1203335906, K=0.2030213616, L=0.1065706465, M=0.1327762775, N=0.1733297403, O=0.1578965315, P=0.18003357, Q=0.2055157123, R=0.08644994566, S=0.1262181503, T=0.08233124757, U=0.0796192129, V=0.06718777858, W=0.1006389542, X=0.09950085865, Y=0.08927550034, Z=0.09606846602, AA=0.09533082911, AB=0.09250961696, AC=0.1094520505, AD=0.08314302052, AE=0.100122233, AF=0.09370492827, AG=0.1065706465, AH=0.06350413719, AI=0.08074745526, AJ=0.08352429428, AK=0.108970206, AL=0.1148108911, AM=0.1148108911, AN=0.1148108911, AO=0.08765625677, AP=0.09622422835, AQ=0.09116531324, AR=0.06671598947, AS=0.1122708694, AT=0.0947934804, AU=0.1144120014, AV=0.1598644238
[32] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the Penta vaccine" | G="supp"
    F,H:AV  ='Disease burden'!F389   <- as written in F32
        values: F=%, H=-, I=0.07364431546, J=0.09622371017, K=0.09177259407, L=0.1123244321, M=0.08557590775, N=0.08962916834, O=0.1046620826, P=0.08002381085, Q=0.08523582556, R=0.09083060394, S=0.08498153407, T=0.1186443774, U=0.1311076095, V=0.1260971653, W=0.09467928776, X=0.105435393, Y=0.1301603744, Z=0.1091873021, AA=0.1244135483, AB=0.1119352415, AC=0.09932308177, AD=0.1464363431, AE=0.1112701194, AF=0.1154748351, AG=0.1123244321, AH=0.1835688899, AI=0.1175180704, AJ=0.1140892107, AK=0.1114146225, AL=0.09725309835, AM=0.09725309835, AN=0.09725309835, AO=0.1108417252, AP=0.09193668948, AQ=0.1253284141, AR=0.1365398718, AS=0.1006048056, AT=0.1111996677, AU=0.08807155383, AV=0.1145960577
[33] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the Penta vaccine" | G="supp"
    F,H:AV  ='Disease burden'!F390   <- as written in F33
        values: F=%, H=-, I=0.1157267814, J=0.1512086874, K=0.1442140764, L=0.1765098218, M=0.1344764265, N=0.140845836, O=0.1644689869, P=0.1257517028, Q=0.1339420116, R=0.1427338062, S=0.1335424107, T=0.1864411644, U=0.2060262436, V=0.1981526884, W=0.1487817379, X=0.1656841891, Y=0.2045377312, Z=0.1715800462, AA=0.1955070044, AB=0.1758982367, AC=0.1560791285, AD=0.2301142535, AE=0.1748530448, AF=0.1814604552, AG=0.1765098218, AH=0.2884653984, AI=0.1846712534, AJ=0.1792830453, AK=0.1750801211, AL=0.1528262974, AM=0.1528262974, AN=0.1528262974, AO=0.1741798538, AP=0.1444719406, AQ=0.1969446507, AR=0.2145626557, AS=0.158093266, AT=0.174742335, AU=0.138398156, AV=0.1800795193
[34] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the Penta vaccine" | G="supp"
    F,H:AV  ='Disease burden'!F391   <- as written in F34
        values: F=%, H=-, I=0.02104123299, J=0.02749248862, K=0.02622074116, L=0.03209269488, M=0.02445025936, N=0.02560833381, O=0.02990345216, P=0.02286394596, Q=0.02435309302, R=0.02595160112, S=0.0242804383, T=0.03389839353, U=0.03745931701, V=0.03602776152, W=0.02705122507, X=0.03012439801, Y=0.0371886784, Z=0.03119637203, AA=0.03554672807, AB=0.03198149759, AC=0.02837802336, AD=0.04183895518, AE=0.0317914627, AF=0.03299281003, AG=0.03209269488, AH=0.05244825425, AI=0.03357659153, AJ=0.03259691733, AK=0.03183274929, AL=0.02778659953, AM=0.02778659953, AN=0.02778659953, AO=0.03166906433, AP=0.02626762557, AQ=0.03580811831, AR=0.03901139194, AS=0.02874423018, AT=0.03177133364, AU=0.0251633011, AV=0.03274173077
[35] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the PCV vaccine" | G="supp"
    F,H:AV  ='Disease burden'!F392   <- as written in F35
        values: F=%, H=-, I=0.08990052497, J=0.101356031, K=0.08564804463, L=0.1079030006, M=0.1109400863, N=0.07977539802, O=0.07646206579, P=0.08359671028, Q=0.06730625974, R=0.1247556426, S=0.1150239465, T=0.1167064137, U=0.1278282457, V=0.09080436546, W=0.10172656, X=0.0729101274, Y=0.1063139688, Z=0.122596032, AA=0.1097120303, AB=0.1335345357, AC=0.1233994014, AD=0.1051478179, AE=0.1265856886, AF=0.1313524431, AG=0.1079030006, AH=0.08136266314, AI=0.1036451154, AJ=0.1217265593, AK=0.1090389157, AL=0.1007271679, AM=0.1007271679, AN=0.1007271679, AO=0.1159764219, AP=0.1366960695, AQ=0.1060892404, AR=0.1072112159, AS=0.1100165681, AT=0.124846749, AU=0.111926, AV=0.07376110257
[36] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the PCV vaccine" | G="supp"
    F,H:AV  ='Disease burden'!F393   <- as written in F36
        values: F=%, H=-, I=0.1412722535, J=0.1592737631, K=0.1345897844, L=0.169561858, M=0.1743344213, N=0.1253613397, O=0.1201546748, P=0.131366259, Q=0.1057669796, R=0.1960445812, S=0.1807519159, T=0.183395793, U=0.2008729576, V=0.1426925743, W=0.1598560228, X=0.1145730573, Y=0.1670648081, Z=0.1926509074, AA=0.1724046191, AB=0.2098399847, AC=0.193913345, AD=0.1652322853, AE=0.1989203677, AF=0.2064109821, AG=0.169561858, AH=0.1278556135, AI=0.1628708956, AJ=0.1912845931, AK=0.1713468676, AL=0.1582855496, AM=0.1582855496, AN=0.1582855496, AO=0.1822486629, AP=0.2148081092, AQ=0.1667116635, AR=0.1684747678, AS=0.1728831784, AT=0.1961877485, AU=0.1758837142, AV=0.115910304
[37] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the PCV vaccine" | G="supp"
    F,H:AV  ='Disease burden'!F394   <- as written in F37
        values: F=%, H=-, I=0.02568586428, J=0.02895886601, K=0.02447086989, L=0.03082942873, M=0.0316971675, N=0.02279297086, O=0.02184630451, P=0.02388477437, Q=0.01923035993, R=0.03564446931, S=0.03286398471, T=0.03334468964, U=0.03652235593, V=0.02594410442, W=0.02906473142, X=0.02083146497, Y=0.03037541966, Z=0.03502743772, AA=0.03134629437, AB=0.0381527245, AC=0.03525697182, AD=0.0300422337, AE=0.03616733959, AF=0.03752926947, AG=0.03082942873, AH=0.02324647518, AI=0.0296128901, AJ=0.03477901693, AK=0.03115397592, AL=0.02877919083, AM=0.02877919083, AN=0.02877919083, AO=0.03313612053, AP=0.03905601986, AQ=0.03031121155, AR=0.03063177596, AS=0.03143330517, AT=0.03567049972, AU=0.03197885713, AV=0.02107460073
[38] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the measles vaccine" | G="supp"
    F,H:K,M:AV  ='Disease burden'!F398   <- as written in F38  (pattern 1 of 2 in this row)
        values: F=%, H=-, I=0.07460615085, J=0.05711713764, K=0.09007219474, M=0.04405250946, N=0.1011255494, O=0.1012424106, P=0.07792178888, Q=0.09201877719, R=0.03552455377, S=0.04576203708, T=0.0687274182, U=0.0471759505, V=0.07237393468, W=0.04850060422, X=0.08830786182, Y=0.07145011373, Z=0.05923352476, AA=0.06022180305, AB=0.05581647437, AC=0.0854589088, AD=0.05733623549, AE=0.0523183394, AF=0.04799325528, AG=0.0662066086, AH=0.06303172599, AI=0.109801654, AJ=0.06584046946, AK=0.06240636799, AL=0.06645139583, AM=0.06645139583, AN=0.06645139583, AO=0.06078612507, AP=0.06388548772, AQ=0.0752080161, AR=0.07600649775, AS=0.06185974634, AT=0.0604756214, AU=0.05002700932, AV=0.1084550742
    L  ='Disease burden'!L395   <- as written in L38  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.1455802518
[39] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the measles vaccine" | G="supp"
    F,H:K,M:AV  ='Disease burden'!F399   <- as written in F39  (pattern 1 of 2 in this row)
        values: F=%, H=-, I=0.004388597109, J=0.003359831626, K=0.005298364397, M=0.002591324086, N=0.005948561727, O=0.005955435919, P=0.00458363464, Q=0.005412869246, R=0.002089679633, S=0.002691884534, T=0.004042789306, U=0.002775055912, V=0.004257290275, W=0.002852976719, X=0.005194580107, Y=0.004202947867, Z=0.003484324986, AA=0.003542459003, AB=0.003283322022, AC=0.005026994635, AD=0.003372719735, AE=0.003077549376, AF=0.002823132664, AG=0.003894506389, AH=0.003707748588, AI=0.006458920824, AJ=0.003872968792, AK=0.003670962823, AL=0.003908905637, AM=0.003908905637, AN=0.003908905637, AO=0.003575654416, AP=0.003757969866, AQ=0.004424000947, AR=0.004470970456, AS=0.003638808608, AT=0.003557389494, AU=0.002942765254, AV=0.006379710245
    L  ='Disease burden'!L396   <- as written in L39  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.02911605037
[41] C="Average proportion of vaccine-preventable mortalities that could be prevented by each vaccine dose in RCT states (Jigawa, Katsina, Zamfara)"
[42] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the BCG vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K31,N31,Q31)   <- as written in H42  fmt 0%
        values: H=0.1939556048
[43] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the Penta vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K32,N32,Q32)   <- as written in H43  fmt 0%
        values: H=0.08887919599
[44] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the Penta vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K33,N33,Q33)   <- as written in H44  fmt 0%
        values: H=0.139667308
[45] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the Penta vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K34,N34,Q34)   <- as written in H45  fmt 0%
        values: H=0.025394056
[46] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the PCV vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K35,N35,Q35)   <- as written in H46  fmt 0%
        values: H=0.07757656746
[47] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the PCV vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K36,N36,Q36)   <- as written in H47  fmt 0%
        values: H=0.1219060346
[48] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the PCV vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K37,N37,Q37)   <- as written in H48  fmt 0%
        values: H=0.02216473356
[49] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the measles vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K38,N38,Q38)   <- as written in H49  fmt 0%
        values: H=0.0944055071
[51] C="Vaccination coverage rates for the control group of the New Incentives RCT, adjusted for self-report bias, aggregated across vaccines"
[52] E="Proportion of children in the New Incentives RCT control group who were vaccinated, aggregated across vaccines" | F="%" | G="calc" | I:AV="-"
    H  =SUMPRODUCT(H21:H28,H42:H49)/SUM(H42:H49)   <- as written in H52  fmt 0%
        values: H=0.3564038444
[53] E="Corresponding proportion of children in the New Incentives RCT control group who were not vaccinated, aggregated across vaccines" | F="%" | G="calc" | I:AV="-"
    H  =1-H52   <- as written in H53  fmt 0%
        values: H=0.6435961556
[55] A="Treatment effects found by the New Incentives' RCT"
[57] C="Treatment effects found by the New Incentives' RCT"
[58] E="Increase in the proportion of children receiving the BCG vaccine"
    F:AV  =Inputs!F221   <- as written in F58
        values: F=%, G=input, H=0.1642, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[59] E="Increase in the proportion of children receiving the 1st dose of the Penta vaccine"
    F:AV  =Inputs!F222   <- as written in F59
        values: F=%, G=input, H=0.2093, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[60] E="Increase in the proportion of children receiving the 2nd dose of the Penta vaccine"
    F:AV  =Inputs!F223   <- as written in F60
        values: F=%, G=input, H=0.2659, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[61] E="Increase in the proportion of children receiving the 3rd dose of the Penta vaccine"
    F:AV  =Inputs!F224   <- as written in F61
        values: F=%, G=input, H=0.275, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[62] E="Increase in the proportion of children receiving the 1st dose of the PCV vaccine"
    F:AV  =Inputs!F225   <- as written in F62
        values: F=%, G=input, H=0.2227, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[63] E="Increase in the proportion of children receiving the 2nd dose of the PCV vaccine"
    F:AV  =Inputs!F226   <- as written in F63
        values: F=%, G=input, H=0.2726, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[64] E="Increase in the proportion of children receiving the 3rd dose of the PCV vaccine"
    F:AV  =Inputs!F227   <- as written in F64
        values: F=%, G=input, H=0.2471, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[65] E="Increase in the proportion of children receiving the 1st dose of the measles vaccine"
    F:AV  =Inputs!F228   <- as written in F65
        values: F=%, G=input, H=0.1432, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
[67] C="Treatment effect found by the New Incentives RCT, aggregated across vaccines"
[68] E="Increase in proportion of children who are vaccinated, aggregated across vaccines" | F="%" | G="calc" | I:AV="-"
    H  =SUMPRODUCT(H42:H49,H58:H65)/SUM(H42:H49)   <- as written in H68  fmt 0%
        values: H=0.21477152
[70] C="Implied reduction in the proportion of children who are unvaccinated as a result of New Incentives program"
[71] E="Reduction in the proportion of children who are unvaccinated as a result of New Incentives' program, based on GW's analysis of the New Incentives RCT, aggregated across vaccines" | F="%" | G="calc" | I:AV="-"
    H  =H68/H53   <- as written in H71  fmt 0%
        values: H=0.3337054115
[73] A="Treatment effects, adjusted for second measles dose"
[75] C="Treatment effect"
[76] E="Reduction in the proportion of children who do not receive the second dose of the measles vaccine as a result of New Incentives' program, relative to the program's impact on the first dose" | G="input"
    F,I:AV  =Inputs!F241   <- as written in F76
        values: F=%, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
    H  entered values: H=0.85  fmt 0%
[77] E="Reduction in the proportion of children who do not receive the second dose of the measles vaccine as a result of New Incentives' program" | G="calc"
    F,I:AV  =Inputs!F242   <- as written in F77  (pattern 1 of 2 in this row)
        values: F=%, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-, AV=-
    H  =(H65/(1-H28))*H76   <- as written in H77  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2121287586
[79] C="Average proportion of vaccine-preventable mortalities that could be prevented by each vaccine in RCT states (Jigawa, Katsina, Zamfara)"
[80] E="Average proportion of vaccine-preventable mortalities that could be prevented by the second dose of the vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =AVERAGE(K39,N39,Q39)   <- as written in H80  fmt 0.0%
        values: H=0.005553265123
[81] E="Average proportion of vaccine-preventable mortalities that could be prevented by all other doses of the vaccine in RCT states" | F="%" | G="calc" | I:AV="-"
    H  =1-H80   <- as written in H81  fmt 0.0%
        values: H=0.9944467349
[83] C="Implied reduction in the proportion of children who are unvaccinated as a result of New Incentives program"
[84] E="Reduction in the proportion of children who are unvaccinated as a result of New Incentives' program, based on GW's analysis of the New Incentives RCT, aggregated across vaccines" | F="%" | G="calc" | I:AV="-"
    H  =H77*H80+H71*H81   <- as written in H84  fmt 0%
        values: H=0.3330302641
```
