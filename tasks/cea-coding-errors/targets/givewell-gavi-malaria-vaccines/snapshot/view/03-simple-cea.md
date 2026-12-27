# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] AL="Overall" | AM="Among kids getting..."
    I:AK  =CEA!I2   <- as written in I2
        values: I=Angola, J=Benin, K=Burkina Faso, L=Burundi, M=Cameroon, N=Central African Republic, O=Chad, P=Cote d'Ivoire, Q=Democratic Republic of the Congo, R=Ethiopia, S=Gambia, T=Ghana, U=Guinea, V=Guinea-Bissau, W=Kenya, X=Liberia, Y=Malawi, Z=Mali, AA=Mozambique, AB=Niger, AC=Nigeria, AD=Other eligible countries, AE=Senegal, AF=Sierra Leone, AG=South Sudan, AH=Sudan, AI=Togo, AJ=Uganda, AK=Zambia
[3] F="unit" | G="type" | H="All locations" | AM="1 or 2 doses" | AN="3 or 4 doses"
[4] B="Simple CEA"
[6] C="Grant"
[7] E="Grant size" | F="$" | G="input"
    I:AK  =CEA!I21   <- as written in I7  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: I=24633485.74, J=6173938.598, K=6962299.726, L=4399123.486, M=7559823.536, N=1506156.12, O=5270787.953, P=3696832.841, Q=33611563.57, R=2459260.911, S=595172.3272, T=7062376.238, U=5085182.76, V=319333.3779, W=2469713.873, X=809735.9354, Y=4960961.542, Z=7029612.768, AA=12396845.25, AB=7238460.4, AC=12203424.38, AD=11997430.54, AE=182052.8821, AF=5355218.671, AG=3622287.186, AH=14823212.87, AI=2358862.437, AJ=13850982.17, AK=20859489.02
    AL  =SUM(I7:AK7)   <- as written in AL7  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: AL=229493627.1
    AM  =SUMPRODUCT('Children vaccinated'!$I$95:$AK$95+'Children vaccinated'!$I$96:$AK$96, CEA!$I$21:$AK$21)   <- as written in AM7  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: AM=62133369.42
    AN  =SUMPRODUCT('Children vaccinated'!$I$97:$AK$97+'Children vaccinated'!$I$98:$AK$98, CEA!$I$21:$AK$21)   <- as written in AN7  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: AN=167360257.7
[8] E="Cost per child vaccinated" | F="$" | G="input" | H="-"
    I:AK  =CEA!I28   <- as written in I8  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: I=8.453057617, J=11.25257407, K=13.02029173, L=13.91529672, M=11.7756223, N=12.44042318, O=11.60644606, P=2.325112664, Q=11.97377746, R=11.6557665, S=13.56364106, T=3.630109032, U=11.18693267, V=13.1464766, W=3.114129434, X=12.42523414, Y=13.17688758, Z=12.6199505, AA=11.688613, AB=12.82314607, AC=3.191111267, AD=12.44856664, AE=12.61848848, AF=13.41209695, AG=10.29269433, AH=12.14042818, AI=12.51381709, AJ=12.82908697, AK=11.44102916
    AL  =AL7/SUM(I11:AK11)   <- as written in AL8  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: AL=8.864208507
    AM:AN  =AM7/AM11   <- as written in AM8  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: AM=5.152796137, AN=12.09973214
[10] C="Under-five mortality benefits"
[11] E="Number of children reached by at least 1 dose of the malaria vaccine" | F="#" | G="calc" | H="-"
    I:AK  =I7/I8   <- as written in I11  (pattern 1 of 4 in this row)  fmt #,##0
        values: I=2914150.933, J=548669.003, K=534726.861, L=316135.8019, M=641989.3014, N=121069.5245, O=454125.9162, P=1589958.585, Q=2807097.734, R=210990.9211, S=43879.98212, T=1945499.757, U=454564.5272, V=24290.41542, W=793067.1878, X=65168.66615, Y=376489.631, Z=557023.7985, AA=1060591.642, AB=564483.97, AC=3824192.688, AD=963759.9968, AE=14427.47144, AF=399282.729, AG=351927.9859, AH=1220979.413, AI=188500.6326, AJ=1079654.554, AK=1823217.888
    AL  =SUM(I11:AK11)   <- as written in AL11  (pattern 2 of 4 in this row)  fmt #,##0
        values: AL=25889917.52
    AM  =SUMPRODUCT('Children vaccinated'!$I$66:$AK$66, 1-'Children vaccinated'!$I$80:$AK$80)   <- as written in AM11  (pattern 3 of 4 in this row)  fmt #,##0
        values: AM=12058185.07
    AN  =SUMPRODUCT('Children vaccinated'!$I$66:$AK$66, 'Children vaccinated'!$I$80:$AK$80)   <- as written in AN11  (pattern 4 of 4 in this row)  fmt #,##0
        values: AN=13831732.45
[12] E="Estimated probability of a child dying from malaria before age 5, after adjusting for subnational burden and other GiveWell grants" | F="%" | G="input" | H="-"
    I:AK  =CEA!I31   <- as written in I12  (pattern 1 of 4 in this row)  fmt 0.0%
        values: I=0.01102668869, J=0.02294414029, K=0.01738215873, L=0.01666156305, M=0.01610267088, N=0.02633985223, O=0.01588180069, P=0.01586445344, Q=0.02423305013, R=0.006443989486, S=0.006443989486, T=0.007159988317, U=0.02309656969, V=0.005727990654, W=0.007159988317, X=0.01899900373, Y=0.008938630217, Z=0.0142939188, AA=0.01224499754, AB=0.02586473418, AC=0.02905409336, AD=0.008395941678, AE=0.007159988317, AF=0.03017259283, AG=0.01968468617, AH=0.007159988317, AI=0.01270635475, AJ=0.01269912794, AK=0.009889492357
    AL  =AVERAGE.WEIGHTED(I12:AK12, I11:AK11)   <- Google-only formula recovered from the export wrapper, as in AL12; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: AL=0.01647243196
    AM  =SUMPRODUCT('Children vaccinated'!$I$66:$AK$66, CEA!$I$31:$AK$31, 1-'Children vaccinated'!$I$80:$AK$80)/AM11   <- as written in AM12  (pattern 3 of 4 in this row)  fmt 0.00%
        values: AM=0.01666408128
    AN  =SUMPRODUCT('Children vaccinated'!$I$66:$AK$66, CEA!$I$31:$AK$31, 'Children vaccinated'!$I$80:$AK$80)/AN11   <- as written in AN12  (pattern 4 of 4 in this row)  fmt 0.00%
        values: AN=0.01630535651
[13] E="Average 5-year effect of vaccines on malaria mortality" | F="%" | G="input" | H="-"
    I:AK  =CEA!I32   <- as written in I13  (pattern 1 of 3 in this row)  fmt 0%
        values: I=0.1180056599, J=0.134863922, K=0.1545705382, L=0.1620523733, M=0.1485592292, N=0.1365145249, O=0.1232439886, P=0.1309328509, Q=0.1329801474, R=0.1212386354, S=0.1530056139, T=0.1532240975, U=0.1236989686, V=0.1414260898, W=0.1603570447, X=0.1367012223, Y=0.1460613207, Z=0.1446167936, AA=0.1271071981, AB=0.1418655957, AC=0.1370494507, AD=0.1416832092, AE=0.1447704131, AF=0.1589356451, AG=0.0914335635, AH=0.1392365414, AI=0.1515302828, AJ=0.1552520034, AK=0.1559352394
    AL  =SUMPRODUCT(I11:AK11, I12:AK12, I13:AK13)/SUMPRODUCT(I11:AK11, I12:AK12)   <- as written in AL13  (pattern 2 of 3 in this row)  fmt 0.0%
        values: AL=0.1372933696
    AM:AN  =AM14/(AM11*AM12)   <- as written in AM13  (pattern 3 of 3 in this row)  fmt 0.0%
        values: AM=0.01359315488, AN=0.247504865
[14] E="Number of deaths averted among people under 5" | F="#" | G="calc"
    I:AK  =I11*I12*I13   <- as written in I14  (pattern 1 of 4 in this row)  fmt #,##0
        values: I=3791.927217, J=1697.766658, K=1436.687891, L=853.5811553, M=1535.767047, N=435.3384563, O=888.8772148, P=3302.62718, Q=9045.913371, R=164.8388707, S=43.26419534, T=2134.37422, U=1298.700785, V=19.67735755, W=910.5637132, X=169.2552147, Y=491.5403951, Z=1151.446568, AA=1650.733816, AB=2071.270019, AC=15227.35223, AD=1146.454159, AE=14.95485996, AF=1914.760529, AG=633.4144192, AH=1217.233461, AI=362.9386523, AJ=2128.60919, AK=2811.621423
    AL  =SUM(I14:AK14)   <- as written in AL14  (pattern 2 of 4 in this row)  fmt #,##0
        values: AL=58551.49027
    AM  =SUMPRODUCT(CEA!$I$33:$AK$33, ('Vaccine efficacy'!$I$17:$AK$17*'Vaccine efficacy'!$I$92:$AK$92 + 'Vaccine efficacy'!$I$18:$AK$18*'Vaccine efficacy'!$I$93:$AK$93)/'Vaccine efficacy'!$I$94:$AK$94)   <- as written in AM14  (pattern 3 of 4 in this row)  fmt #,##0
        values: AM=2731.389187
    AN  =AL14-AM14   <- as written in AN14  (pattern 4 of 4 in this row)  fmt #,##0
        values: AN=55820.10108
[16] C="Initial cost-effectiveness estimate"
[17] E="Cost per death averted (before adjustments)" | F="$" | G="calc" | H="-"
    I:AN  =I7/I14   <- as written in I17  fmt "$"#,##0
        values: I=6496.297089, J=3636.505977, K=4846.07671, L=5153.726109, M=4922.506671, N=3459.735977, O=5929.714324, P=1119.361236, Q=3715.662774, R=14919.18077, S=13756.69471, T=3308.874411, U=3915.592273, V=16228.46854, W=2712.291119, X=4784.112188, Y=10092.68331, Z=6105.027331, AA=7509.899619, AB=3494.696652, AC=801.4147299, AD=10464.81488, AE=12173.49294, AF=2796.808577, AG=5718.668657, AH=12177.78951, AI=6499.34203, AJ=6507.057397, AK=7419.024783, AL=3919.518121, AM=22747.90049, AN=2998.207714
[18] E="Moral weight for averting the death of a person under five" | F="UoV" | G="input"
    H  =CEA!H34   <- as written in H18  (pattern 1 of 2 in this row)  fmt 0
        values: H=116.25262
    AL  =H18   <- as written in AL18  (pattern 2 of 2 in this row)  fmt 0
        values: AL=116.25262
[19] E="Value generated per dollar spent, benchmark" | F="UoV" | G="input"
    H  =CEA!H40   <- as written in H19  (pattern 1 of 2 in this row)  fmt 0.00000
        values: H=0.00333
    AL  =H19   <- as written in AL19  (pattern 2 of 2 in this row)  fmt 0.00000
        values: AL=0.00333
[20] E="Initial cost-effectiveness estimate in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:AK  =((I14*$H$18)/I7)/$H$19   <- as written in I20  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: I=5.373937833, J=9.600065811, K=7.203909221, L=6.773875049, M=7.092056757, N=10.09056672, O=5.887416288, P=31.18805224, Q=9.395550355, R=2.339987512, S=2.537724172, T=10.55062609, U=8.915815096, V=2.151200935, W=12.87129411, X=7.297215309, Y=3.459010416, Z=5.718352237, AA=4.648623613, AB=9.989621468, AC=43.56133646, AD=3.336007097, AE=2.867763334, AF=12.48233325, AG=6.104689534, AH=2.866751528, AI=5.371420143, AJ=5.365051293, AK=4.705564103
    AL  =AL14*H18/AL7/H19   <- as written in AL20  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: AL=8.906884882
    AM:AN  =AM14*$H$18/AM7/$H$19   <- as written in AM20  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: AM=1.534677748, AN=11.64385527
[22] C="Adjustments for other benefits"
[23] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AK  =CEA!I46   <- as written in I23  (pattern 1 of 4 in this row)  fmt 0%
        values: I=0.3450933106, J=0.3012871753, K=0.2788886013, L=0.2560029631, M=0.3017578198, N=0.2298066287, O=0.1774077761, P=0.3642820061, Q=0.2143412019, R=0.4462283574, S=0.4382251288, T=0.4295953132, U=0.2012513813, V=0.4823104262, W=0.3974176644, X=0.3208303819, Y=0.424234397, Z=0.2500893498, AA=0.4292413669, AB=0.1281622868, AC=0.1938655564, AD=0.4364332062, AE=0.4341539417, AF=0.1771348007, AG=0.2243889337, AH=0.3921007126, AI=0.3270715613, AJ=0.3238856714, AK=0.3026173943
    AL  =SUMPRODUCT(I23:AK23, I37:AK37)/AL37   <- as written in AL23  (pattern 2 of 4 in this row)  fmt 0%
        values: AL=0.2786112367
    AM  =AL23   <- as written in AM23  (pattern 3 of 4 in this row)  fmt 0%
        values: AM=0.2786112367
    AN  =AL23   <- as written in AN23  (pattern 4 of 4 in this row)  fmt 0%
        values: AN=0.2786112367
[25] C="Percentage of program impact coming from different benefits"
[26] E="Reduced child mortality" | F="%" | G="calc" | H="-"
    I:AL  =1-I27   <- as written in I26  (pattern 1 of 3 in this row)  fmt 0%
        values: I=0.7434428467, J=0.7684698804, K=0.7819289335, L=0.7961764656, M=0.7681920437, N=0.8131359652, O=0.8493234207, P=0.7329862855, Q=0.8234917817, R=0.6914537354, S=0.6953014379, T=0.6994986559, U=0.8324652238, V=0.6746225233, W=0.7156056671, X=0.7570994836, Y=0.7021316169, Z=0.7999428202, AA=0.6996718841, AB=0.8863972956, AC=0.837615253, AD=0.6961688129, AE=0.6972752163, AF=0.8495203773, AG=0.8167339417, AH=0.718338832, AI=0.7535388665, AJ=0.7553522344, AK=0.7676851272, AL=0.7820985545
    AM  =AL26   <- as written in AM26  (pattern 2 of 3 in this row)  fmt 0%
        values: AM=0.7820985545
    AN  =AL26   <- as written in AN26  (pattern 3 of 3 in this row)  fmt 0%
        values: AN=0.7820985545
[27] E="Income increases in later life" | F="%" | G="calc" | H="-"
    I:AL  =I23/(1+I23)   <- as written in I27  (pattern 1 of 3 in this row)  fmt 0%
        values: I=0.2565571533, J=0.2315301196, K=0.2180710665, L=0.2038235344, M=0.2318079563, N=0.1868640348, O=0.1506765793, P=0.2670137145, Q=0.1765082183, R=0.3085462646, S=0.3046985621, T=0.3005013441, U=0.1675347762, V=0.3253774767, W=0.2843943329, X=0.2429005164, Y=0.2978683831, Z=0.2000571798, AA=0.3003281159, AB=0.1136027044, AC=0.162384747, AD=0.3038311871, AE=0.3027247837, AF=0.1504796227, AG=0.1832660583, AH=0.281661168, AI=0.2464611335, AJ=0.2446477656, AK=0.2323148728, AL=0.2179014455
    AM  =AL27   <- as written in AM27  (pattern 2 of 3 in this row)  fmt 0%
        values: AM=0.2179014455
    AN  =AL27   <- as written in AN27  (pattern 3 of 3 in this row)  fmt 0%
        values: AN=0.2179014455
[29] C="Additional adjustments"
[30] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AK  =CEA!$H$53   <- as written in I30  (pattern 1 of 4 in this row)  fmt 0%
        values: I=0.4, J=0.4, K=0.4, L=0.4, M=0.4, N=0.4, O=0.4, P=0.4, Q=0.4, R=0.4, S=0.4, T=0.4, U=0.4, V=0.4, W=0.4, X=0.4, Y=0.4, Z=0.4, AA=0.4, AB=0.4, AC=0.4, AD=0.4, AE=0.4, AF=0.4, AG=0.4, AH=0.4, AI=0.4, AJ=0.4, AK=0.4
    AL  =CEA!H53   <- as written in AL30  (pattern 2 of 4 in this row)  fmt 0%
        values: AL=0.4
    AM  =AL30   <- as written in AM30  (pattern 3 of 4 in this row)  fmt 0%
        values: AM=0.4
    AN  =AL30   <- as written in AN30  (pattern 4 of 4 in this row)  fmt 0%
        values: AN=0.4
[31] E="Adjustments for diverting other actors' spending into vaccines ("leverage")" | F="%" | G="input" | H="-"
    I:AK  =LeverageFunging!I65/SUMPRODUCT(LeverageFunging!I10,LeverageFunging!I51)   <- as written in I31  (pattern 1 of 4 in this row)  fmt 0%
        values: I=-0.06546911118, J=-0.01901524393, K=-0.0195014254, L=-0.01731981244, M=-0.02752119961, N=-0.01403704451, O=-0.02524523765, P=-0.0789303298, Q=-0.01533807695, R=-0.05582864817, S=-0.03960046074, T=-0.1469839268, U=-0.01867549365, V=-0.0470035078, W=-0.1462723581, X=-0.01528792628, Y=-0.02934768206, Z=-0.02644862005, AA=-0.02130620785, AB=-0.01307865096, AC=-0.06066965462, AD=-0.03347865031, AE=-0.04756413434, AF=-0.01002681741, AG=-0.02330393645, AH=-0.0465939663, AI=-0.02914696617, AJ=-0.02054964392, AK=-0.04019454499
    AL  =SUMPRODUCT(I31:AK31, I37:AK37, 1+I23:AK23)/SUMPRODUCT(I37:AK37, 1+I23:AK23)   <- as written in AL31  (pattern 2 of 4 in this row)  fmt 0%
        values: AL=-0.0411212979
    AM  =AL31   <- as written in AM31  (pattern 3 of 4 in this row)  fmt 0%
        values: AM=-0.0411212979
    AN  =AL31   <- as written in AN31  (pattern 4 of 4 in this row)  fmt 0%
        values: AN=-0.0411212979
[32] E="Adjustments for diverting other actors' spending away from vaccines ("funging")" | F="%" | G="input" | H="-"
    I:AK  =SUM(LeverageFunging!I62, LeverageFunging!I63)/SUMPRODUCT(LeverageFunging!I10, LeverageFunging!I51)   <- as written in I32  (pattern 1 of 4 in this row)  fmt 0%
        values: I=-0.2010756546, J=-0.2216911182, K=-0.1671632788, L=-0.1644423633, M=-0.1672313661, N=-0.1756214233, O=-0.1563575534, P=-0.3392855582, Q=-0.1734846247, R=-0.1106055985, S=-0.1171124229, T=-0.3197747009, U=-0.2169801481, V=-0.1051274459, W=-0.3246537618, X=-0.1686125146, Y=-0.1385916549, Z=-0.1576796963, AA=-0.2813829579, AB=-0.1731564392, AC=-0.1451659358, AD=-0.2084370344, AE=-0.1640133565, AF=-0.1794108337, AG=-0.1595258482, AH=-0.08700467481, AI=-0.157559815, AJ=-0.2858144016, AK=-0.2756239025
    AL  =SUMPRODUCT(I32:AK32, I37:AK37, 1+I23:AK23)/SUMPRODUCT(I37:AK37, 1+I23:AK23)   <- as written in AL32  (pattern 2 of 4 in this row)  fmt 0%
        values: AL=-0.215597112
    AM  =AL32   <- as written in AM32  (pattern 3 of 4 in this row)  fmt 0%
        values: AM=-0.215597112
    AN  =AL32   <- as written in AN32  (pattern 4 of 4 in this row)  fmt 0%
        values: AN=-0.215597112
[34] C="Adjusting for the likelihood that the grant funding is taken up"
[35] E="Likelihood that the grant funding is taken up (weighted by grant $)" | F="%" | G="input" | H="-"
    I:AK  =Inputs!I68   <- as written in I35  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.6, J=0.9, K=1, L=1, M=0.9, N=1, O=0.8, P=1, Q=1, R=0.5, S=0.9, T=1, U=1, V=0.25, W=1, X=0.9, Y=0.8, Z=0.9, AA=1, AB=1, AC=0.2, AD=0.5030644211, AE=0.8, AF=1, AG=1, AH=0.6, AI=1, AJ=1, AK=1
    AL:AN  =AL38/AL7   <- as written in AL35  (pattern 2 of 2 in this row)  fmt 0%
        values: AL=0.8375724468, AM=0.8273759107, AN=0.8413579641
[36] E="Likelihood that the grant funding is taken up (weighted by deaths averted)" | F="%" | G="calc" | H="-"
    AL:AN  =AL37/AL14   <- as written in AL36  fmt 0%
        values: AL=0.7337170794, AM=0.7292942594, AN=0.7339334968
[37] E="Expected number of under-five deaths averted, accounting for the likelihood that grant funding is taken up" | F="#" | G="calc" | H="-"
    I:AK  =I14*I35   <- as written in I37  (pattern 1 of 4 in this row)  fmt #,##0
        values: I=2275.15633, J=1527.989992, K=1436.687891, L=853.5811553, M=1382.190343, N=435.3384563, O=711.1017718, P=3302.62718, Q=9045.913371, R=82.41943537, S=38.93777581, T=2134.37422, U=1298.700785, V=4.919339387, W=910.5637132, X=152.3296932, Y=393.2323161, Z=1036.301911, AA=1650.733816, AB=2071.270019, AC=3045.470446, AD=576.740298, AE=11.96388797, AF=1914.760529, AG=633.4144192, AH=730.3400763, AI=362.9386523, AJ=2128.60919, AK=2811.621423
    AL  =SUM(I37:AK37)   <- as written in AL37  (pattern 2 of 4 in this row)  fmt #,##0
        values: AL=42960.22843
    AM  =SUMPRODUCT(CEA!$I$33:$AK$33, $I$35:$AK$35, ('Vaccine efficacy'!$I$17:$AK$17*'Vaccine efficacy'!$I$92:$AK$92 + 'Vaccine efficacy'!$I$18:$AK$18*'Vaccine efficacy'!$I$93:$AK$93)/'Vaccine efficacy'!$I$94:$AK$94)   <- as written in AM37  (pattern 3 of 4 in this row)  fmt #,##0
        values: AM=1991.986454
    AN  =AL37-AM37   <- as written in AN37  (pattern 4 of 4 in this row)  fmt #,##0
        values: AN=40968.24198
[38] E="Expected grant size, accounting for the likelihood that grant funding is taken up" | F="$" | G="calc" | H="-"
    I:AK  =I35*I7   <- as written in I38  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: I=14780091.44, J=5556544.739, K=6962299.726, L=4399123.486, M=6803841.182, N=1506156.12, O=4216630.362, P=3696832.841, Q=33611563.57, R=1229630.455, S=535655.0945, T=7062376.238, U=5085182.76, V=79833.34447, W=2469713.873, X=728762.3418, Y=3968769.233, Z=6326651.491, AA=12396845.25, AB=7238460.4, AC=2440684.875, AD=6035480.451, AE=145642.3057, AF=5355218.671, AG=3622287.186, AH=8893927.723, AI=2358862.437, AJ=13850982.17, AK=20859489.02
    AL  =SUM(I38:AK38)   <- as written in AL38  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: AL=192217538.8
    AM  =SUMPRODUCT('Children vaccinated'!$I$95:$AK$95+'Children vaccinated'!$I$96:$AK$96, $I$38:$AK$38)   <- as written in AM38  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: AM=51407653.11
    AN  =SUMPRODUCT('Children vaccinated'!$I$97:$AK$97+'Children vaccinated'!$I$98:$AK$98, $I$38:$AK$38)   <- as written in AN38  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: AN=140809885.7
[40] C="Final cost-effectiveness estimate"
[41] E="Final cost-effectiveness in terms of multiples of our benchmark, accounting for the likelihood that each country takes up the grant funding" | F="xbenchmark" | G="calc" | H="-"
    I:AK  =I20/I26*(1+I30)*(1+SUM(I31:I32))   <- as written in I41  (pattern 1 of 2 in this row)  fmt 0.0
        values: I=7.422440055, J=13.27960498, K=10.49055834, L=9.746202544, M=10.40782025, N=14.07824509, O=7.942254878, P=34.65630816, Q=12.95706922, R=3.94928351, S=4.308983091, T=11.26012524, U=11.46072398, V=3.785096511, W=13.32271691, X=11.01223294, Y=5.738737586, Z=8.165106517, AA=6.4861115, AB=12.839485, AC=57.8222616, AD=5.085784443, AE=4.539689285, AF=16.6738709, AG=8.551130655, AH=4.840696663, AI=8.116310493, AJ=6.897377444, AK=5.871214714
    AL:AN  =(AL37*$H$18/AL38/$H$19)/AL26*(1+AL30)*(1+SUM(AL31:AL32))   <- as written in AL41  (pattern 2 of 2 in this row)  fmt 0.0
        values: AL=10.38130652, AM=1.799853047, AN=13.5142711
[42] E="Final cost per life-saved equivalent" | F="$" | G="calc" | H="-"
    I:AK  =I17/((1+I30)*(1+SUM(I31:I32)))   <- as written in I42  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: I=6326.510453, J=3420.948286, K=4255.9119, L=4498.976735, M=4366.454389, N=3049.627701, O=5175.372283, P=1374.296278, Q=3271.84309, R=12784.30364, S=11652.27159, T=4432.292476, U=3659.151262, V=13671.64339, W=3661.777442, X=4187.262392, Y=8664.103265, Z=5344.877014, AA=7692.715715, AB=3067.485294, AC=720.8067824, AD=9860.206337, AE=11028.79738, AF=2464.610422, AG=4998.668882, AH=10039.71311, AI=5708.134602, AJ=6700.774535, AK=7745.463755
    AL  =AL38/SUMPRODUCT(I38:AK38/I42:AK42)   <- as written in AL42  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: AL=4274.847966
    AM:AN  =AM38/AM37/((1+AM30)*(1+SUM(AM31:AM32)))   <- as written in AM42  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: AM=24800.47421, AN=3302.968303
```
