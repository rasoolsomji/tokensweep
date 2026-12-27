# CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2]
    I:AK  =Inputs!I2   <- as written in I2
        values: I=Angola, J=Benin, K=Burkina Faso, L=Burundi, M=Cameroon, N=Central African Republic, O=Chad, P=Cote d'Ivoire, Q=Democratic Republic of the Congo, R=Ethiopia, S=Gambia, T=Ghana, U=Guinea, V=Guinea-Bissau, W=Kenya, X=Liberia, Y=Malawi, Z=Mali, AA=Mozambique, AB=Niger, AC=Nigeria, AD=Other eligible countries, AE=Senegal, AF=Sierra Leone, AG=South Sudan, AH=Sudan, AI=Togo, AJ=Uganda, AK=Zambia
[3]
    I:AK  =Inputs!I3   <- as written in I3
        values: I=Angola, J=Benin, K=Burkina Faso, L=Burundi, M=Cameroon, N=Central African Republic, O=Chad, P=Cote d'Ivoire, Q=Democratic Republic of the Congo, R=Ethiopia, S=Gambia, T=Ghana, U=Guinea, V=Guinea-Bissau, W=Kenya, X=Liberia, Y=Malawi, Z=Mali, AA=Mozambique, AB=Niger, AC=Nigeria, AD=Other eligible countries, AE=Senegal, AF=Sierra Leone, AG=South Sudan, AH=Sudan, AI=Togo, AJ=Uganda, AK=Zambia
[4] F="unit" | G="type" | H="Overall"
[5] E="Final cost-effectiveness estimate (pulled from below for visibility, includes toggles below)" | F="xbenchmark" | G="feed"
    H  =SUMPRODUCT(IF(I16:AK16=0,0,I58:AK58),I16:AK16)/SUM(I16:AK16)   <- as written in H5  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: H=10.38130652
    I:AK  =I58   <- as written in I5  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: I=7.422440055, J=13.27960498, K=10.49055834, L=9.746202544, M=10.40782025, N=14.07824509, O=7.942254878, P=34.65630816, Q=12.95706922, R=3.94928351, S=4.308983091, T=11.26012524, U=11.46072398, V=3.785096511, W=13.32271691, X=11.01223294, Y=5.738737586, Z=8.165106517, AA=6.4861115, AB=12.839485, AC=57.8222616, AD=5.085784443, AE=4.539689285, AF=16.6738709, AG=8.551130655, AH=4.840696663, AI=8.116310493, AJ=6.897377444, AK=5.871214714
[7] A="Core changes (toggle on/off)"
[8] C="Use expected value (EV) in breakdowns on this page, instead of total grant" | F="binary" | G="input"
    H  entered values: H=1
[11] A="Expected value of the grant"
[12] B="Expected grant amount, given partial uptake"
    H  =SUMPRODUCT(I25:AK25)   <- as written in H12  fmt "$"#,##0
        values: H=192217538.8
[13] B="Expected CE, given partial uptake"
    H  =SUMPRODUCT(IF(I25:AK25=0,0,I58:AK58) * I25:AK25) / H12   <- as written in H13  fmt #,##0.0
        values: H=10.38130652
[15] A="Weights used for summary values (hidden for legibility)"
[16] B="Weight used in summary calculation (if toggled, this row includes the EV vs. total grant)" | F="$" | G="calc"
    H  =SUM(I16:AK16)   <- as written in H16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: H=192217538.8
    I:AK  =IF($H$8=1, I25, I21)   <- as written in I16  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=14780091.44, J=5556544.739, K=6962299.726, L=4399123.486, M=6803841.182, N=1506156.12, O=4216630.362, P=3696832.841, Q=33611563.57, R=1229630.455, S=535655.0945, T=7062376.238, U=5085182.76, V=79833.34447, W=2469713.873, X=728762.3418, Y=3968769.233, Z=6326651.491, AA=12396845.25, AB=7238460.4, AC=2440684.875, AD=6035480.451, AE=145642.3057, AF=5355218.671, AG=3622287.186, AH=8893927.723, AI=2358862.437, AJ=13850982.17, AK=20859489.02
[18] A="CEA"
[20] C="Grant"
[21] F="$" | G="supp"
    E,I:AK  =Inputs!E61   <- as written in E21  (pattern 1 of 2 in this row)
        values: E=Grant budget including indirect costs an…, I=24633485.74, J=6173938.598, K=6962299.726, L=4399123.486, M=7559823.536, N=1506156.12, O=5270787.953, P=3696832.841, Q=33611563.57, R=2459260.911, S=595172.3272, T=7062376.238, U=5085182.76, V=319333.3779, W=2469713.873, X=809735.9354, Y=4960961.542, Z=7029612.768, AA=12396845.25, AB=7238460.4, AC=12203424.38, AD=11997430.54, AE=182052.8821, AF=5355218.671, AG=3622287.186, AH=14823212.87, AI=2358862.437, AJ=13850982.17, AK=20859489.02
    H  =SUM(I21:AK21)   <- as written in H21  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=229493627.1
[23] C="Likelihood that each country takes up the funding"
[24] F="%" | G="input" | H="-"
    E,I:AK  =Inputs!E68   <- as written in E24
        values: E=Likelihood of taking up the grant fundin…, I=0.6, J=0.9, K=1, L=1, M=0.9, N=1, O=0.8, P=1, Q=1, R=0.5, S=0.9, T=1, U=1, V=0.25, W=1, X=0.9, Y=0.8, Z=0.9, AA=1, AB=1, AC=0.2, AD=0.5030644211, AE=0.8, AF=1, AG=1, AH=0.6, AI=1, AJ=1, AK=1
[25] E="Expected grant, accounting for the likelihood of uptake" [note] | F="$" | G="calc"
    H  =SUM(I25:AK25)   <- as written in H25  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: H=192217538.8
    I:AK  =I21*I24   <- as written in I25  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=14780091.44, J=5556544.739, K=6962299.726, L=4399123.486, M=6803841.182, N=1506156.12, O=4216630.362, P=3696832.841, Q=33611563.57, R=1229630.455, S=535655.0945, T=7062376.238, U=5085182.76, V=79833.34447, W=2469713.873, X=728762.3418, Y=3968769.233, Z=6326651.491, AA=12396845.25, AB=7238460.4, AC=2440684.875, AD=6035480.451, AE=145642.3057, AF=5355218.671, AG=3622287.186, AH=8893927.723, AI=2358862.437, AJ=13850982.17, AK=20859489.02
[27] C="Under-five mortality benefits"
[28] E="Cost per child vaccinated" | G="supp" | H="-"
    F  ='Children vaccinated'!F63   <- as written in F28  (pattern 1 of 2 in this row)
        values: F=$
    I:AK  ='Children vaccinated'!I67   <- as written in I28  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=8.453057617, J=11.25257407, K=13.02029173, L=13.91529672, M=11.7756223, N=12.44042318, O=11.60644606, P=2.325112664, Q=11.97377746, R=11.6557665, S=13.56364106, T=3.630109032, U=11.18693267, V=13.1464766, W=3.114129434, X=12.42523414, Y=13.17688758, Z=12.6199505, AA=11.688613, AB=12.82314607, AC=3.191111267, AD=12.44856664, AE=12.61848848, AF=13.41209695, AG=10.29269433, AH=12.14042818, AI=12.51381709, AJ=12.82908697, AK=11.44102916
[29] H="-"
    E:G  ='Children vaccinated'!E66   <- as written in E29  (pattern 1 of 2 in this row)
        values: E=Total additional children vaccinated if …, F=#, G=calc
    I:AK  =I21/I28   <- as written in I29  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=2914150.933, J=548669.003, K=534726.861, L=316135.8019, M=641989.3014, N=121069.5245, O=454125.9162, P=1589958.585, Q=2807097.734, R=210990.9211, S=43879.98212, T=1945499.757, U=454564.5272, V=24290.41542, W=793067.1878, X=65168.66615, Y=376489.631, Z=557023.7985, AA=1060591.642, AB=564483.97, AC=3824192.688, AD=963759.9968, AE=14427.47144, AF=399282.729, AG=351927.9859, AH=1220979.413, AI=188500.6326, AJ=1079654.554, AK=1823217.888
[30] E="Total additional children vaccinated if we make the grant (at least one dose), accounting for the likelihood of uptake" | F="#" | G="calc"
    H  =SUM(I30:AK30)   <- as written in H30  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=20219255.62
    I:AC,AE:AK  =I29*I24   <- as written in I30  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=1748490.56, J=493802.1027, K=534726.861, L=316135.8019, M=577790.3712, N=121069.5245, O=363300.733, P=1589958.585, Q=2807097.734, R=105495.4606, S=39491.98391, T=1945499.757, U=454564.5272, V=6072.603855, W=793067.1878, X=58651.79953, Y=301191.7048, Z=501321.4187, AA=1060591.642, AB=564483.97, AC=764838.5377, AE=11541.97715, AF=399282.729, AG=351927.9859, AH=732587.6478, AI=188500.6326, AJ=1079654.554, AK=1823217.888
    AD  entered values: AD=484899.335  fmt #,##0
[31]
    E:AK  ='Malaria mortality'!E17   <- as written in E31  fmt 0.00%
        values: E=Probability of a child dying from malari…, F=%, G=calc, H=-, I=0.01102668869, J=0.02294414029, K=0.01738215873, L=0.01666156305, M=0.01610267088, N=0.02633985223, O=0.01588180069, P=0.01586445344, Q=0.02423305013, R=0.006443989486, S=0.006443989486, T=0.007159988317, U=0.02309656969, V=0.005727990654, W=0.007159988317, X=0.01899900373, Y=0.008938630217, Z=0.0142939188, AA=0.01224499754, AB=0.02586473418, AC=0.02905409336, AD=0.008395941678, AE=0.007159988317, AF=0.03017259283, AG=0.01968468617, AH=0.007159988317, AI=0.01270635475, AJ=0.01269912794, AK=0.009889492357
[32] E="Average five-year effect of vaccination on mortality, after adjustments" | F="%" | G="supp" | H="-"
    I:AK  ='Vaccine efficacy'!I100   <- as written in I32  fmt 0%
        values: I=0.1180056599, J=0.134863922, K=0.1545705382, L=0.1620523733, M=0.1485592292, N=0.1365145249, O=0.1232439886, P=0.1309328509, Q=0.1329801474, R=0.1212386354, S=0.1530056139, T=0.1532240975, U=0.1236989686, V=0.1414260898, W=0.1603570447, X=0.1367012223, Y=0.1460613207, Z=0.1446167936, AA=0.1271071981, AB=0.1418655957, AC=0.1370494507, AD=0.1416832092, AE=0.1447704131, AF=0.1589356451, AG=0.0914335635, AH=0.1392365414, AI=0.1515302828, AJ=0.1552520034, AK=0.1559352394
[33] E="Malaria deaths averted in people under 5" | F="#" | G="calc" | H="-"
    I:AK  =I29*I31*I32   <- as written in I33  fmt #,##0
        values: I=3791.927217, J=1697.766658, K=1436.687891, L=853.5811553, M=1535.767047, N=435.3384563, O=888.8772148, P=3302.62718, Q=9045.913371, R=164.8388707, S=43.26419534, T=2134.37422, U=1298.700785, V=19.67735755, W=910.5637132, X=169.2552147, Y=491.5403951, Z=1151.446568, AA=1650.733816, AB=2071.270019, AC=15227.35223, AD=1146.454159, AE=14.95485996, AF=1914.760529, AG=633.4144192, AH=1217.233461, AI=362.9386523, AJ=2128.60919, AK=2811.621423
[34]
    E:AK  =Inputs!E156   <- as written in E34
        values: E=Value assigned to averting a malaria-att…, F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-
[35] E="Units of value generated via deaths averted in the treated population" | F="UoV" | G="calc" | H="-"
    I:AK  =$H34*I33   <- as written in I35  fmt #,##0
        values: I=440821.4738, J=197369.8221, K=167018.7314, L=99231.04569, M=178536.943, N=50609.23613, O=103334.3051, P=383939.0625, Q=1051611.13, R=19162.9506, S=5029.576061, T=248126.5951, U=150977.3689, V=2287.544369, W=105855.4173, X=19676.36215, Y=57142.85876, Z=133858.6803, AA=191902.131, AB=240790.5664, AC=1770219.593, AD=133278.2997, AE=1738.541652, AF=222595.9281, AG=73636.08578, AH=141506.5789, AI=42192.56922, AJ=247456.3953, AK=326858.3569
[37] C="Initial cost-effectiveness estimate (mortalities averted among people under age 5 only)"
[38] E="Initial cost per life saved" | F="$" | G="calc" | H="-"
    I:AK  =I21/I33   <- as written in I38  fmt "$"#,##0
        values: I=6496.297089, J=3636.505977, K=4846.07671, L=5153.726109, M=4922.506671, N=3459.735977, O=5929.714324, P=1119.361236, Q=3715.662774, R=14919.18077, S=13756.69471, T=3308.874411, U=3915.592273, V=16228.46854, W=2712.291119, X=4784.112188, Y=10092.68331, Z=6105.027331, AA=7509.899619, AB=3494.696652, AC=801.4147299, AD=10464.81488, AE=12173.49294, AF=2796.808577, AG=5718.668657, AH=12177.78951, AI=6499.34203, AJ=6507.057397, AK=7419.024783
[39] E="Units of value generated per dollar (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AK  =I35/I21   <- as written in I39  fmt #,##0.000
        values: I=0.01789521298, J=0.03196821915, K=0.02398901771, L=0.02255700391, M=0.023616549, N=0.03360158716, O=0.01960509624, P=0.103856214, Q=0.03128718268, R=0.007792158416, S=0.008450621493, T=0.03513358489, U=0.02968966427, V=0.007163499113, W=0.04286140937, X=0.02429972698, Y=0.01151850469, Z=0.01904211295, AA=0.01547991663, AB=0.03326543949, AC=0.1450592504, AD=0.01110890363, AE=0.009549651901, AF=0.04156616972, AG=0.02032861615, AH=0.009546282588, AI=0.01788682908, AJ=0.0178656208, AK=0.01566952846
[40] E="Value generated per dollar spent, benchmark" [note] | F="UoV" | G="input" | I:AK="-"
    H  =Inputs!H162   <- as written in H40  fmt 0.00000
        values: H=0.00333
[41] E="Initial cost-effectiveness in terms of multiples of our benchmark (given full grant uptake)" | F="xbenchmark" | G="calc"
    H  =SUMPRODUCT(IF(I21:AK21=0,0,I41:AK41),I21:AK21)/SUM(I21:AK21)   <- as written in H41  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: H=8.906884882
    I:AK  =I39/$H40   <- as written in I41  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: I=5.373937833, J=9.600065811, K=7.203909221, L=6.773875049, M=7.092056757, N=10.09056672, O=5.887416288, P=31.18805224, Q=9.395550355, R=2.339987512, S=2.537724172, T=10.55062609, U=8.915815096, V=2.151200935, W=12.87129411, X=7.297215309, Y=3.459010416, Z=5.718352237, AA=4.648623613, AB=9.989621468, AC=43.56133646, AD=3.336007097, AE=2.867763334, AF=12.48233325, AG=6.104689534, AH=2.866751528, AI=5.371420143, AJ=5.365051293, AK=4.705564103
[42] E="Initial cost-effectiveness in terms of multiples of our benchmark (accounting for partial grant uptake)" | F="xbenchmark" | G="calc"
    H  =SUMPRODUCT(IF(I25:AK25=0,0,I41:AK41),I25:AK25)/SUM(I25:AK25)   <- as written in H42  fmt #,##0.0
        values: H=7.80246961
[44] C="Adjustments for other benefits"
[45] G="supp"
    E:F,H:AK  ='Income increases'!E41   <- as written in E45
        values: E=Units of value for long-term income incr…, F=UoV, H=-, I=152124.5418, J=59464.99621, K=46579.62039, L=25403.44173, M=53874.91866, N=11630.33794, O=18332.30926, P=139862.0919, Q=225403.5935, R=8551.05197, S=2204.086617, T=106594.0223, U=30384.40404, V=1103.3065, W=42068.81273, X=6312.774784, Y=24241.96623, Z=33476.63032, AA=82372.33302, AB=30860.26963, AC=343184.6062, AD=58167.07568, AE=754.794711, AF=39429.48537, AG=16523.12277, AH=55484.83044, AI=13799.98949, AJ=80147.58071, AK=98913.02428
[46] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="calc" | H="-"
    I:AK  =I45/(I35)   <- as written in I46  fmt 0%
        values: I=0.3450933106, J=0.3012871753, K=0.2788886013, L=0.2560029631, M=0.3017578198, N=0.2298066287, O=0.1774077761, P=0.3642820061, Q=0.2143412019, R=0.4462283574, S=0.4382251288, T=0.4295953132, U=0.2012513813, V=0.4823104262, W=0.3974176644, X=0.3208303819, Y=0.424234397, Z=0.2500893498, AA=0.4292413669, AB=0.1281622868, AC=0.1938655564, AD=0.4364332062, AE=0.4341539417, AF=0.1771348007, AG=0.2243889337, AH=0.3921007126, AI=0.3270715613, AJ=0.3238856714, AK=0.3026173943
[48] C="Percentage of program impact coming from different benefits"
[49] E="Mortality reduction in the vaccinated population" | F="%" | G="calc" | H="-"
    I:AK  =1/(1+I46)   <- as written in I49  fmt 0%
        values: I=0.7434428467, J=0.7684698804, K=0.7819289335, L=0.7961764656, M=0.7681920437, N=0.8131359652, O=0.8493234207, P=0.7329862855, Q=0.8234917817, R=0.6914537354, S=0.6953014379, T=0.6994986559, U=0.8324652238, V=0.6746225233, W=0.7156056671, X=0.7570994836, Y=0.7021316169, Z=0.7999428202, AA=0.6996718841, AB=0.8863972956, AC=0.837615253, AD=0.6961688129, AE=0.6972752163, AF=0.8495203773, AG=0.8167339417, AH=0.718338832, AI=0.7535388665, AJ=0.7553522344, AK=0.7676851272
[50] E="Long-term income increases in the vaccinated population" | F="%" | G="calc" | H="-"
    I:AK  =I46/(1+I46)   <- as written in I50  fmt 0%
        values: I=0.2565571533, J=0.2315301196, K=0.2180710665, L=0.2038235344, M=0.2318079563, N=0.1868640348, O=0.1506765793, P=0.2670137145, Q=0.1765082183, R=0.3085462646, S=0.3046985621, T=0.3005013441, U=0.1675347762, V=0.3253774767, W=0.2843943329, X=0.2429005164, Y=0.2978683831, Z=0.2000571798, AA=0.3003281159, AB=0.1136027044, AC=0.162384747, AD=0.3038311871, AE=0.3027247837, AF=0.1504796227, AG=0.1832660583, AH=0.281661168, AI=0.2464611335, AJ=0.2446477656, AK=0.2323148728
[52] C="Supplemental adjustments"
[53] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | I:AK="-"
    H  =Inputs!H189   <- as written in H53  fmt 0%
        values: H=0.4
[54] E="Adjustment for grantee-level factors" | F="%" | G="input" | I:AK="-"
    H  =Inputs!H178   <- as written in H54  fmt 0%
        values: H=0
[55] G="supp"
    E:F,H:AK  =LeverageFunging!E67   <- as written in E55
        values: E=Adjustment for leverage and funging, F=%, H=-, I=-0.2665447657, J=-0.2407063621, K=-0.1866647042, L=-0.1817621757, M=-0.1947525657, N=-0.1896584678, O=-0.1816027911, P=-0.418215888, Q=-0.1888227016, R=-0.1664342466, S=-0.1567128836, T=-0.4667586278, U=-0.2356556417, V=-0.1521309537, W=-0.4709261199, X=-0.1839004409, Y=-0.1679393369, Z=-0.1841283164, AA=-0.3026891657, AB=-0.1862350902, AC=-0.2058355904, AD=-0.2419156847, AE=-0.2115774909, AF=-0.1894376511, AG=-0.1828297846, AH=-0.1335986411, AI=-0.1867067812, AJ=-0.3063640455, AK=-0.3158184475
[57] C="Final cost-effectiveness estimate"
[58] E="Final cost-effectiveness in terms of multiples of our benchmark (given full grant uptake)" | F="xbenchmark" | G="calc"
    H  =SUMPRODUCT(IF(I21:AK21=0,0,I58:AK58),I21:AK21)/SUM(I21:AK21)   <- as written in H58  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: H=11.9178963
    I:AK  =I41/I49*(1+$H53)*(1+$H54)*(1+I55)   <- as written in I58  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: I=7.422440055, J=13.27960498, K=10.49055834, L=9.746202544, M=10.40782025, N=14.07824509, O=7.942254878, P=34.65630816, Q=12.95706922, R=3.94928351, S=4.308983091, T=11.26012524, U=11.46072398, V=3.785096511, W=13.32271691, X=11.01223294, Y=5.738737586, Z=8.165106517, AA=6.4861115, AB=12.839485, AC=57.8222616, AD=5.085784443, AE=4.539689285, AF=16.6738709, AG=8.551130655, AH=4.840696663, AI=8.116310493, AJ=6.897377444, AK=5.871214714
[59] E="Final cost-effectiveness in terms of multiples of our benchmark (accounting for partial grant uptake)" | F="xbenchmark" | G="calc"
    H  =SUMPRODUCT(IF(I25:AK25=0,0,I58:AK58),I25:AK25)/SUM(I25:AK25)   <- as written in H59  fmt #,##0.0
        values: H=10.38130652
[60] E="Adjustment for grantee-level factors" [note] | F="%" | G="input"
    H  =Inputs!H178   <- as written in H60  fmt 0%
        values: H=0
[61] E="Final cost per life-saved equivalent" | F="$" | G="calc"
    H  =H25/SUMPRODUCT(I25:AK25/I61:AK61)   <- as written in H61  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: H=4274.847966
    I:AK  =I38/((1+$H$53)*(1+$H$60)*(1+I55))   <- as written in I61  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=6326.510453, J=3420.948286, K=4255.9119, L=4498.976735, M=4366.454389, N=3049.627701, O=5175.372283, P=1374.296278, Q=3271.84309, R=12784.30364, S=11652.27159, T=4432.292476, U=3659.151262, V=13671.64339, W=3661.777442, X=4187.262392, Y=8664.103265, Z=5344.877014, AA=7692.715715, AB=3067.485294, AC=720.8067824, AD=9860.206337, AE=11028.79738, AF=2464.610422, AG=4998.668882, AH=10039.71311, AI=5708.134602, AJ=6700.774535, AK=7745.463755
```
