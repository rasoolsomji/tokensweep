# Treatment effect

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AS="Nigeria"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kogi" | AH="Kwara" | AI="Lagos" | AJ="Nasarawa" | AK="Niger" | AL="Ogun" | AM="Ondo" | AN="Osun" | AO="Oyo" | AP="Plateau" | AQ="Rivers" | AR="Taraba" | AS="Yobe"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)"
    F:AS  ='Main CEA'!F241   <- as written in F4
        values: F=xcash, G=calc, H=-, I=23.79888889, J=10.80064073, K=19.89994382, L=5.656827509, M=13.12917563, N=20.32981152, O=31.53213901, P=51.33089054, Q=38.10262623, R=1.867786341, S=4.225686691, T=1.768109683, U=2.150636078, V=2.992986954, W=3.694768058, X=7.445203475, Y=1.470093695, Z=2.491823062, AA=0.9010486621, AB=1.689729482, AC=1.163916063, AD=0.9454095081, AE=1.452673546, AF=1.113372117, AG=2.326412741, AH=2.58552318, AI=1.057455961, AJ=4.122478511, AK=8.328347179, AL=3.316423642, AM=2.891797582, AN=1.109345771, AO=1.997283971, AP=2.667363328, AQ=1.639182556, AR=7.705572783, AS=6.722833091
[5] A="Vaccination coverage rates for the control group of the New Incentives RCT"
[7] C="Vaccination coverage rates for the control group of the New Incentives RCT"
[8] E="Proportion of children in the New Incentives RCT control group who reported receiving the BCG vaccine"
    F:AS  =Inputs!F195   <- as written in F8
        values: F=%, G=input, H=0.63, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[9] E="Proportion of children in the New Incentives RCT control group who reported receiving the 1st dose of the Penta vaccine"
    F:AS  =Inputs!F196   <- as written in F9
        values: F=%, G=input, H=0.5419, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[10] E="Proportion of children in the New Incentives RCT control group who reported receiving the 2nd dose of the Penta vaccine"
    F:AS  =Inputs!F197   <- as written in F10
        values: F=%, G=input, H=0.3961, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[11] E="Proportion of children in the New Incentives RCT control group who reported receiving the 3rd dose of the Penta vaccine"
    F:AS  =Inputs!F198   <- as written in F11
        values: F=%, G=input, H=0.2978, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[12] E="Proportion of children in the New Incentives RCT control group who reported receiving the 1st dose of the PCV vaccine"
    F:AS  =Inputs!F199   <- as written in F12
        values: F=%, G=input, H=0.4954, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[13] E="Proportion of children in the New Incentives RCT control group who reported receiving the 2nd dose of the PCV vaccine"
    F:AS  =Inputs!F200   <- as written in F13
        values: F=%, G=input, H=0.3554, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[14] E="Proportion of children in the New Incentives RCT control group who reported receiving the 3rd dose of the PCV vaccine"
    F:AS  =Inputs!F201   <- as written in F14
        values: F=%, G=input, H=0.266, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[15] E="Proportion of children in the New Incentives RCT control group who reported receiving the measles vaccine"
    F:AS  =Inputs!F202   <- as written in F15
        values: F=%, G=input, H=0.5894, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[17] C="Adjustment for self-report bias"
[18] E="Adjustment for self-report bias in the New Incentives RCT"
    F:AS  =Inputs!F205   <- as written in F18
        values: F=%, G=input, H=-0.2768959, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[20] C="Vaccination coverage rates for the control group of the New Incentives RCT, adjusted for self-report bias"
[21] E="Proportion of children in the New Incentives RCT control group who received the BCG vaccine" | F="%" | G="calc" | I:AS="-"
    H  =H8*(1+H$18)   <- as written in H21  fmt 0%
        values: H=0.455555583
[22] E="Proportion of children in the New Incentives RCT control group who received the 1st dose of the Penta vaccine" | F="%" | G="calc" | I:AS="-"
    H  =H9*(1+H$18)   <- as written in H22  fmt 0%
        values: H=0.3918501118
[23] E="Proportion of children in the New Incentives RCT control group who received the 2nd dose of the Penta vaccine" | F="%" | G="calc" | I:AS="-"
    H  =H10*(1+H$18)   <- as written in H23  fmt 0%
        values: H=0.286421534
[24] E="Proportion of children in the New Incentives RCT control group who received the 3rd dose of the Penta vaccine" | F="%" | G="calc" | I:AS="-"
    H  =H11*(1+H$18)   <- as written in H24  fmt 0%
        values: H=0.215340401
[25] E="Proportion of children in the New Incentives RCT control group who received the 1st dose of the PCV vaccine" | F="%" | G="calc" | I:AS="-"
    H  =H12*(1+H$18)   <- as written in H25  fmt 0%
        values: H=0.3582257711
[26] E="Proportion of children in the New Incentives RCT control group who received the 2nd dose of the PCV vaccine" | F="%" | G="calc" | I:AS="-"
    H  =H13*(1+H$18)   <- as written in H26  fmt 0%
        values: H=0.2569911971
[27] E="Proportion of children in the New Incentives RCT control group who received the 3rd dose of the PCV vaccine" | F="%" | G="calc" | I:AS="-"
    H  =H14*(1+H$18)   <- as written in H27  fmt 0%
        values: H=0.1923456906
[28] E="Proportion of children in the New Incentives RCT control group who received the measles vaccine" | F="%" | G="calc" | I:AS="-"
    H  =H15*(1+H$18)   <- as written in H28  fmt 0%
        values: H=0.4261975565
[30] C="Proportion of vaccine-preventable mortalities that could be prevented by each vaccine dose"
[31] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the BCG vaccine" | G="supp"
    F,H:AS  ='Disease burden'!F384   <- as written in F31
        values: F=%, H=-, I=0.2130494036, J=0.1534772233, K=0.2411274816, L=0.1347125857, M=0.152630811, N=0.2059472805, O=0.1911598856, P=0.2052551751, Q=0.2399849055, R=0.125972099, S=0.1609025831, T=0.1194079841, U=0.1133233803, V=0.09678427807, W=0.13204095, X=0.143871286, Y=0.1400925484, Z=0.1355051871, AA=0.1517847974, AB=0.1425932484, AC=0.1588164537, AD=0.1418972091, AE=0.1467348201, AF=0.14907855, AG=0.1011646743, AH=0.1110040628, AI=0.1273899107, AJ=0.142383327, AK=0.1358118583, AL=0.1215179611, AM=0.1291942197, AN=0.1449623727, AO=0.09514353522, AP=0.1596005723, AQ=0.1349291869, AR=0.1372147362, AS=0.1951505796
[32] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the Penta vaccine" | G="supp"
    F,H:AS  ='Disease burden'!F385   <- as written in F32
        values: F=%, H=-, I=0.05313105104, J=0.06606296044, K=0.05930875644, L=0.0706274082, M=0.05782502308, N=0.06288838781, O=0.07047544167, P=0.06018592048, Q=0.06243552596, R=0.05286993322, S=0.0541041895, T=0.07431319738, U=0.08685444157, V=0.08135209325, W=0.06096359258, X=0.08323897138, Y=0.07562192639, Z=0.06869371938, AA=0.06164883059, AB=0.06469276266, AC=0.05619318085, AD=0.07846176605, AE=0.0650115952, AF=0.06112330919, AG=0.1228499249, AH=0.08352599765, AI=0.06878605486, AJ=0.07266269474, AK=0.06765776003, AL=0.07779291999, AM=0.06099694221, AN=0.07257384224, AO=0.09628047141, AP=0.06131634697, AQ=0.06576119412, AR=0.0539035682, AS=0.07107528351
[33] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the Penta vaccine" | G="supp"
    F,H:AS  ='Disease burden'!F386   <- as written in F33
        values: F=%, H=-, I=0.08349165163, J=0.1038132236, K=0.0931994744, L=0.1109859272, M=0.09086789341, N=0.09882460942, O=0.1107471226, P=0.09457787504, Q=0.09811296936, R=0.08308132363, S=0.08502086921, T=0.1167778816, U=0.136485551, V=0.1278390037, W=0.0957999312, X=0.1308040979, Y=0.1188344558, Z=0.1079472733, AA=0.09687673379, AB=0.1016600556, AC=0.0883035699, AD=0.1232970609, AE=0.1021610782, AF=0.09605091444, AG=0.193049882, AH=0.1312551392, AI=0.1080923719, AJ=0.1141842346, AK=0.1063193372, AL=0.1222460171, AM=0.09585233776, AN=0.1140446092, AO=0.1512978836, AP=0.09635425953, AQ=0.1033390193, AR=0.08470560718, AS=0.1116897312
[34] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the Penta vaccine" | G="supp"
    F,H:AS  ='Disease burden'!F387   <- as written in F34
        values: F=%, H=-, I=0.0151803003, J=0.01887513156, K=0.01694535898, L=0.02017925949, M=0.01652143517, N=0.0179681108, O=0.02013584048, P=0.01719597728, Q=0.0178387217, R=0.01510569521, S=0.01545833986, T=0.02123234211, U=0.02481555473, V=0.02324345522, W=0.01741816931, X=0.02378256325, Y=0.02160626468, Z=0.01962677697, AA=0.0176139516, AB=0.01848364647, AC=0.01605519453, AD=0.02241764744, AE=0.01857474148, AF=0.01746380263, AG=0.03509997855, AH=0.02386457076, AI=0.01965315853, AJ=0.02076076993, AK=0.01933078858, AL=0.02222654857, AM=0.01742769777, AN=0.0207353835, AO=0.02750870612, AP=0.01751895628, AQ=0.01878891261, AR=0.01540101949, AS=0.02030722386
[35] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the PCV vaccine" | G="supp"
    F,H:AS  ='Disease burden'!F388   <- as written in F35
        values: F=%, H=-, I=0.1177932586, J=0.1355054412, K=0.1165614753, L=0.1496414886, M=0.1452454828, N=0.1088722329, O=0.1087302008, P=0.110556421, Q=0.09126439138, R=0.1683903934, S=0.1517016283, T=0.1642502774, U=0.174794253, V=0.1345991099, W=0.1415562365, X=0.1016502681, Y=0.1567861315, Z=0.1661982196, AA=0.1635058455, AB=0.1800078045, AC=0.1709022513, AD=0.1611456454, AE=0.1730560427, AF=0.1803411259, AG=0.1309207147, AH=0.14469534, AI=0.1702780438, AJ=0.1492042019, AK=0.1368384264, AL=0.1559269674, AM=0.1776234878, AN=0.154028313, AO=0.1516427291, AP=0.1494287052, AQ=0.1728088252, AR=0.1500882372, AS=0.1101612567
[36] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the PCV vaccine" | G="supp"
    F,H:AS  ='Disease burden'!F389   <- as written in F36
        values: F=%, H=-, I=0.1851036921, J=0.2129371218, K=0.1831680326, L=0.2351509106, M=0.2282429015, N=0.1710849375, O=0.1708617441, P=0.1737315186, Q=0.1434154722, R=0.2646134753, S=0.2383882731, T=0.2581075787, U=0.2746766832, V=0.211512887, W=0.2224455144, X=0.1597361355, Y=0.2463782066, Z=0.2611686308, AA=0.2569377572, AB=0.2828694071, AC=0.2685606806, AD=0.2532288713, AE=0.27194521, AF=0.2833931979, AG=0.2057325517, AH=0.2273783915, AI=0.2675797831, AJ=0.2344637459, AK=0.2150318129, AL=0.2450280917, AM=0.2791226236, AN=0.2420444919, AO=0.2382957171, AP=0.2348165368, AQ=0.2715567253, AR=0.2358529441, AS=0.1731105463
[37] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the PCV vaccine" | G="supp"
    F,H:AS  ='Disease burden'!F390   <- as written in F37
        values: F=%, H=-, I=0.03365521675, J=0.03871584033, K=0.03330327866, L=0.04275471101, M=0.04149870937, N=0.03110635227, O=0.03106577165, P=0.03158754884, Q=0.02607554039, R=0.04811154097, S=0.04334332238, T=0.04692865068, U=0.04994121513, V=0.03845688855, W=0.04044463899, X=0.02904293373, Y=0.04479603756, Z=0.0474852056, AA=0.04671595585, AB=0.0514308013, AC=0.04882921465, AD=0.04604161297, AE=0.04944458363, AF=0.05152603598, AG=0.03740591848, AH=0.04134152573, AI=0.04865086966, AJ=0.04262977198, AK=0.03909669325, AL=0.04455056212, AM=0.05074956793, AN=0.04400808944, AO=0.04332649402, AP=0.04269391578, AQ=0.04937395006, AR=0.04288235347, AS=0.03147464478
[38] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the measles vaccine" | G="supp"
    F,H:AS  ='Disease burden'!F393   <- as written in F38
        values: F=%, H=-, I=0.05980571719, J=0.04687034295, K=0.06597866013, L=0.05386773431, M=0.03495333291, N=0.08130872617, O=0.07653078417, P=0.06475882135, Q=0.07194286203, R=0.02547100281, S=0.03388947478, T=0.05070978582, U=0.03528729256, V=0.05794745695, W=0.03614093555, X=0.07745085134, Y=0.05402043912, Z=0.04227202779, AA=0.0379414913, AB=0.04130336744, AC=0.05370577388, AD=0.04681750596, AE=0.03454126151, AF=0.03591068113, AG=0.05614286278, AH=0.08892205291, AI=0.0471734457, AJ=0.05001200826, AK=0.05105760957, AL=0.04675739277, AM=0.04684463929, AN=0.05502207695, AO=0.0587819625, AP=0.04771936573, AQ=0.04090578849, AR=0.03537713748, AS=0.07972845517
[40] C="Average proportion of vaccine-preventable mortalities that could be prevented by each vaccine dose in RCT states (Jigawa, Katsina, Zamfara)"
[41] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the BCG vaccine in RCT states" | F="%" | G="calc" | I:AS="-"
    H  =AVERAGE(K31,N31,Q31)   <- as written in H41  fmt 0%
        values: H=0.2290198892
[42] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the Penta vaccine in RCT states" | F="%" | G="calc" | I:AS="-"
    H  =AVERAGE(K32,N32,Q32)   <- as written in H42  fmt 0%
        values: H=0.0615442234
[43] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the Penta vaccine in RCT states" | F="%" | G="calc" | I:AS="-"
    H  =AVERAGE(K33,N33,Q33)   <- as written in H43  fmt 0%
        values: H=0.09671235106
[44] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the Penta vaccine in RCT states" | F="%" | G="calc" | I:AS="-"
    H  =AVERAGE(K34,N34,Q34)   <- as written in H44  fmt 0%
        values: H=0.01758406383
[45] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the PCV vaccine in RCT states" | F="%" | G="calc" | I:AS="-"
    H  =AVERAGE(K35,N35,Q35)   <- as written in H45  fmt 0%
        values: H=0.1055660332
[46] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 2nd dose of the PCV vaccine in RCT states" | F="%" | G="calc" | I:AS="-"
    H  =AVERAGE(K36,N36,Q36)   <- as written in H46  fmt 0%
        values: H=0.1658894808
[47] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 3rd dose of the PCV vaccine in RCT states" | F="%" | G="calc" | I:AS="-"
    H  =AVERAGE(K37,N37,Q37)   <- as written in H47  fmt 0%
        values: H=0.03016172378
[48] E="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by the 1st dose of the measles vaccine in RCT states" | F="%" | G="calc" | I:AS="-"
    H  =AVERAGE(K38,N38,Q38)   <- as written in H48  fmt 0%
        values: H=0.07307674944
[50] C="Vaccination coverage rates for the control group of the New Incentives RCT, adjusted for self-report bias, aggregated across vaccines"
[51] E="Proportion of children in the New Incentives RCT control group who were vaccinated, aggregated across vaccines" | F="%" | G="calc" | I:AS="-"
    H  =SUMPRODUCT(H21:H28,H41:H48)/SUM(H41:H48)   <- as written in H51  fmt 0%
        values: H=0.3557540539
[52] E="Corresponding proportion of children in the New Incentives RCT control group who were not vaccinated, aggregated across vaccines" | F="%" | G="calc" | I:AS="-"
    H  =1-H51   <- as written in H52  fmt 0%
        values: H=0.6442459461
[56] C="Treatment effects found by the New Incentives' RCT"
[57] E="Increase in the proportion of children receiving the BCG vaccine"
    F:AS  =Inputs!F208   <- as written in F57
        values: F=%, G=input, H=0.1642, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[58] E="Increase in the proportion of children receiving the 1st dose of the Penta vaccine"
    F:AS  =Inputs!F209   <- as written in F58
        values: F=%, G=input, H=0.2093, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[59] E="Increase in the proportion of children receiving the 2nd dose of the Penta vaccine"
    F:AS  =Inputs!F210   <- as written in F59
        values: F=%, G=input, H=0.2659, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[60] E="Increase in the proportion of children receiving the 3rd dose of the Penta vaccine"
    F:AS  =Inputs!F211   <- as written in F60
        values: F=%, G=input, H=0.275, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[61] E="Increase in the proportion of children receiving the 1st dose of the PCV vaccine"
    F:AS  =Inputs!F212   <- as written in F61
        values: F=%, G=input, H=0.2227, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[62] E="Increase in the proportion of children receiving the 2nd dose of the PCV vaccine"
    F:AS  =Inputs!F213   <- as written in F62
        values: F=%, G=input, H=0.2726, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[63] E="Increase in the proportion of children receiving the 3rd dose of the PCV vaccine"
    F:AS  =Inputs!F214   <- as written in F63
        values: F=%, G=input, H=0.2471, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[64] E="Increase in the proportion of children receiving the measles vaccine"
    F:AS  =Inputs!F215   <- as written in F64
        values: F=%, G=input, H=0.1432, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[66] C="Treatment effect found by the New Incentives RCT, aggregated across vaccines"
[67] E="Increase in proportion of children who are vaccinated, aggregated across vaccines" | F="%" | G="calc" | I:AS="-"
    H  =SUMPRODUCT(H41:H48,H57:H64)/SUM(H41:H48)   <- as written in H67  fmt 0%
        values: H=0.2151052695
[69] C="Implied reduction in the proportion of children who are unvaccinated as a result of New Incentives program"
[70] E="Reduction in the proportion of children who are unvaccinated as a result of New Incentives' program, based on GW's analysis of the New Incentives RCT, aggregated across vaccines" | F="%" | G="calc" | I:AS="-"
    H  =H67/H52   <- as written in H70  fmt 0%
        values: H=0.3338868809
```
