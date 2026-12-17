# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] E="Note: This is based on an older version of our CEA that updated through July 2024" | I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AT="Nigeria"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna - cohort 17" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kaduna" | AH="Kogi" | AI="Kwara" | AJ="Lagos" | AK="Nasarawa" | AL="Niger" | AM="Ogun" | AN="Ondo" | AO="Osun" | AP="Oyo" | AQ="Plateau" | AR="Rivers" | AS="Taraba" | AT="Yobe"
[4] E="Final cost-effectiveness estimate (pulled from below for visibility)" | G="feed"
    F,H:AT  =F241   <- as written in F4
        values: F=xcash, H=-, I=22.84069637, J=11.3466175, K=20.72350597, L=10.27405629, M=14.12772103, N=19.07404439, O=34.10761469, P=45.35421795, Q=35.21032538, R=2.105768107, S=4.884027219, T=1.964434995, U=2.242222661, V=3.224340229, W=3.792211195, X=6.359185993, Y=1.713517286, Z=2.652853779, AA=1.187734647, AB=1.891501626, AC=1.430621582, AD=1.212240642, AE=1.710766883, AF=1.369678613, AG=6.626278622, AH=2.596252342, AI=2.548921543, AJ=1.310785535, AK=4.17784626, AL=8.049410915, AM=3.148132152, AN=2.867276186, AO=1.366553566, AP=2.148795994, AQ=2.792120581, AR=1.887943811, AS=8.951685244, AT=7.395039127
[5] A="Grantee costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:AT  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[10] C="Spending attributable to grantee"
[11] E="Total spending contributed by grantee" | F="$" | G="calc" | H="-"
    I:AT  =IF(I8="-",$H8,I8)   <- as written in I11  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000, AP=1000000, AQ=1000000, AR=1000000, AS=1000000, AT=1000000
[13] C="Cost per child enrolled"
[14] E="Cost per infant enrolled in the program" | F="$" | G="input"
    H  =Inputs!H11   <- as written in H14  fmt "$"#,##0.00
        values: H=16.26
[15] E="Adjustment for repeat enrollments" | F="%" | G="input"
    H  =Inputs!H12   <- as written in H15  fmt 0.00%
        values: H=0.107211
[16] E="Adjusted cost per infant enrolled in the program" | F="$" | G="calc"
    H  =H14/(1-H15)   <- as written in H16  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=18.21258998
    I:AT  =Inputs!I11   <- as written in I16  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[18] A="Outputs"
[20] C="Total children enrolled"
[21] E="Total children enrolled in the program" | F="#" | G="calc" | H="-"
    I:AT  =I11/$H16   <- as written in I21  fmt #,##0
        values: I=54907.07257, J=54907.07257, K=54907.07257, L=54907.07257, M=54907.07257, N=54907.07257, O=54907.07257, P=54907.07257, Q=54907.07257, R=54907.07257, S=54907.07257, T=54907.07257, U=54907.07257, V=54907.07257, W=54907.07257, X=54907.07257, Y=54907.07257, Z=54907.07257, AA=54907.07257, AB=54907.07257, AC=54907.07257, AD=54907.07257, AE=54907.07257, AF=54907.07257, AG=54907.07257, AH=54907.07257, AI=54907.07257, AJ=54907.07257, AK=54907.07257, AL=54907.07257, AM=54907.07257, AN=54907.07257, AO=54907.07257, AP=54907.07257, AQ=54907.07257, AR=54907.07257, AS=54907.07257, AT=54907.07257
[23] C="Counterfactual vaccination coverage"
[24] E="Proportion of children in the target population who would be vaccinated in the absence of the program, aggregated across vaccines" | G="supp"
    F,H  ='Aggregation across vaccines'!F32   <- as written in F24  (pattern 1 of 2 in this row)
        values: F=%, H=-
    I:AT  ='Aggregation across vaccines'!I38   <- as written in I24  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.5507086281, J=0.6700928397, K=0.6266339665, L=0.5940962071, M=0.590691429, N=0.537716255, O=0.3897739781, P=0.3579399955, Q=0.5130545264, R=0.8863991114, S=0.8448564599, T=0.8559191093, U=0.8257699285, V=0.8014838255, W=0.8020574822, X=0.5898875749, Y=0.9242209568, Z=0.8138584465, AA=0.9913151642, AB=0.9032014536, AC=0.9469740368, AD=0.9707381021, AE=0.91356119, AF=0.9349142964, AG=0.7236691133, AH=0.8261029425, AI=0.7052771627, AJ=0.9216771278, AK=0.7375476425, AL=0.6392847895, AM=0.681519634, AN=0.7506335067, AO=0.8952610312, AP=0.7473513465, AQ=0.8077124955, AR=0.896751703, AS=0.7265899546, AT=0.7699892456
[25] E="Corresponding proportion of children who would not be vaccinated in the absence of the program, aggregated across incentivized vaccines" | F="%" | G="calc" | H="-"
    I:AT  =1-I24   <- as written in I25  fmt 0%
        values: I=0.4492913719, J=0.3299071603, K=0.3733660335, L=0.4059037929, M=0.409308571, N=0.462283745, O=0.6102260219, P=0.6420600045, Q=0.4869454736, R=0.1136008886, S=0.1551435401, T=0.1440808907, U=0.1742300715, V=0.1985161745, W=0.1979425178, X=0.4101124251, Y=0.07577904317, Z=0.1861415535, AA=0.008684835789, AB=0.09679854637, AC=0.05302596324, AD=0.02926189794, AE=0.08643881003, AF=0.06508570358, AG=0.2763308867, AH=0.1738970575, AI=0.2947228373, AJ=0.07832287218, AK=0.2624523575, AL=0.3607152105, AM=0.318480366, AN=0.2493664933, AO=0.1047389688, AP=0.2526486535, AQ=0.1922875045, AR=0.103248297, AS=0.2734100454, AT=0.2300107544
[27] C="Effect of the program on vaccination coverage"
[28] E="Reduction in the proportion of children who are unvaccinated as a result of New Incentives' program, based on GW's analysis of the New Incentives RCT, aggregated across vaccines" | G="supp"
    F,H:AT  ='Treatment effect'!F70   <- as written in F28
        values: F=%, H=0.3334054146, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[29] E="Internal validity adjustment"
    F:AT  =Inputs!F228   <- as written in F29
        values: F=%, G=input, H=-0.12, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[30] E="Reduction in the proportion of children who are unvaccinated as a result of New Incentives' program" | F="%" | G="calc" | I:P="-" | R:AT="-"
    H  =H28*(1+H29)   <- as written in H30  fmt 0%
        values: H=0.2933967648
[31] E="Corresponding increase in the proportion of children who are vaccinated as a result of New Incentives' program" | F="ppt" | G="calc" | H="-"
    I:AT  =I25*$H30   <- as written in I31  fmt 0%
        values: I=0.131820635, J=0.09679369351, K=0.1095443863, L=0.1190908597, M=0.1200898106, N=0.1356325552, O=0.1790383407, P=0.1883783282, Q=0.1428682266, R=0.03333013319, S=0.04551861276, T=0.04227286721, U=0.05111853932, V=0.05824400338, W=0.05807569433, X=0.1203256587, Y=0.02223332611, Z=0.0546133296, AA=0.002548102724, AB=0.02840038035, AC=0.01555764607, AD=0.008585346189, AE=0.02536086722, AF=0.01909593487, AG=0.08107458817, AH=0.0510208341, AI=0.08647072699, AJ=0.02297967731, AK=0.07700267261, AL=0.1058326758, AM=0.09344110906, AN=0.07316332239, AO=0.0307300746, AP=0.07412629759, AQ=0.05641653175, AR=0.03029271631, AS=0.08021762278, AT=0.0674844112
[32] E="Total proportion of children in the target population who are vaccinated" | F="%" | G="calc" | H="-"
    I:AT  =I24+I31   <- as written in I32  fmt 0%
        values: I=0.6825292631, J=0.7668865333, K=0.7361783528, L=0.7131870668, M=0.7107812395, N=0.6733488102, O=0.5688123187, P=0.5463183237, Q=0.655922753, R=0.9197292446, S=0.8903750726, T=0.8981919765, U=0.8768884678, V=0.8597278288, W=0.8601331766, X=0.7102132337, Y=0.9464542829, Z=0.8684717761, AA=0.9938632669, AB=0.931601834, AC=0.9625316828, AD=0.9793234482, AE=0.9389220572, AF=0.9540102313, AG=0.8047437015, AH=0.8771237766, AI=0.7917478897, AJ=0.9446568051, AK=0.8145503151, AL=0.7451174653, AM=0.774960743, AN=0.8237968291, AO=0.9259911058, AP=0.821477644, AQ=0.8641290272, AR=0.9270444193, AS=0.8068075774, AT=0.8374736569
[33]
    I:AT  =I31/I24   <- as written in I33  fmt 0%
        values: I=0.2393654798, J=0.1444481836, K=0.1748139938, L=0.2004571957, M=0.2033037973, N=0.2522381534, O=0.4593388752, P=0.5262846581, Q=0.2784659705, R=0.03760172225, S=0.05387733292, T=0.04938885784, U=0.06190409405, V=0.07267021683, W=0.07240839419, X=0.2039806632, Y=0.02405628864, Z=0.06710421183, AA=0.002570426455, AB=0.03144412604, AC=0.01642879896, AD=0.008844142586, AE=0.02776044724, AF=0.02042533197, AG=0.1120326772, AH=0.06176086717, AI=0.1226053126, AJ=0.02493245912, AK=0.1044036591, AL=0.1655485591, AM=0.137106995, AN=0.09746876703, AO=0.03432526775, AP=0.09918534026, AQ=0.06984729352, AR=0.03378049488, AS=0.1104028789, AT=0.08764331656
[34] C="Number of children vaccinated as a result of New Incentives' program"
[35] E="Children in the target population" | F="#" | G="calc" | H="-"
    I:AT  =I21/I32   <- as written in I35  fmt #,##0
        values: I=80446.47394, J=71597.38787, K=74583.92706, L=76988.31783, M=77248.90517, N=81543.28297, O=96529.33096, P=100503.8092, Q=83709.66295, R=59699.17005, S=61667.3515, T=61130.66472, U=62615.7996, V=63865.6453, W=63835.54787, X=77310.68638, Y=58013.44403, Z=63222.63323, AA=55246.10316, AB=58938.34744, AC=57044.43142, AD=56066.33096, AE=58478.8398, AF=57553.96616, AG=68229.26662, AH=62599.00146, AI=69349.18714, AJ=58123.83108, AK=67407.83418, AL=73689.14987, AM=70851.4245, AN=66651.23078, AO=59295.46432, AP=66839.39967, AQ=63540.36358, AR=59228.09245, AS=68054.7309, AT=65562.74591
[36] E="Children counterfactually vaccinated" | F="#" | G="calc" | H="-"
    I:AT  =I35*I31   <- as written in I36  fmt #,##0
        values: I=10604.50528, J=6930.175618, K=8170.250521, L=9168.604955, M=9276.806388, N=11059.92383, O=17282.45124, P=18932.73955, Q=11959.4511, R=1989.781289, S=2807.012293, T=2584.168472, U=3200.828214, V=3719.790861, W=3707.293766, X=9302.459267, Y=1289.83182, Z=3452.798506, AA=140.7727459, AB=1673.871484, AC=887.4770741, AD=481.3488609, AE=1483.074091, AF=1099.046789, AG=5531.659693, AH=3193.853268, AI=5996.674629, AJ=1335.666882, AK=5190.583386, AL=7798.719907, AM=6620.435684, AN=4876.425485, AO=1822.154042, AP=4954.557231, AQ=3584.72694, AR=1794.179802, AS=5459.188732, AT=4424.463305
[38] A="Outcomes"
[40] C="Mortality reduction among people under age 5"
[41] E="Probability that a person will die of a vaccine-preventable cause before reaching age 5, adjusted for deaths occurring before the age of vaccination" | G="supp"
    F,H:AT  ='Disease burden'!F184   <- as written in F41
        values: F=%, H=-, I=0.02955888388, J=0.02107868497, K=0.02920111394, L=0.01270390498, M=0.02024983228, N=0.02153510686, O=0.0233904572, P=0.0355521462, Q=0.03910476381, R=0.007243635893, S=0.01761373893, T=0.0043187638, U=0.004482076979, V=0.007548540815, W=0.009543333363, X=0.00832828319, Y=0.005156642823, Z=0.005780016283, AA=0.007969751062, AB=0.005716833079, AC=0.004563982582, AD=0.003039434599, AE=0.005053193343, AF=0.003226738388, AG=0.01270390498, AH=0.005139181868, AI=0.003351065919, AJ=0.002454159048, AK=0.007560525918, AL=0.01224440673, AM=0.004441710562, AN=0.004973710067, AO=0.002250714683, AP=0.003158836764, AQ=0.005870974149, AR=0.005409570678, AS=0.0193803329, AT=0.01560425886
[42] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who were vaccinated, aggregated across vaccines" | G="supp"
    F,H:AT  ='Aggregation across vaccines'!F70   <- as written in F42
        values: F=%, H=-, I=0.298996268, J=0.3729159806, K=0.4683587466, L=0.5439215485, M=0.3801202136, N=0.3744636711, O=0.4611790792, P=0.1650896723, Q=0.3164602868, R=0.6358636513, S=0.5381971974, T=0.6644326106, U=0.6632579311, V=0.5620206028, W=0.5366332668, X=0.3347270395, Y=0.7396284238, Z=0.6217871113, AA=0.8008006474, AB=0.7350817936, AC=0.7692206559, AD=0.8024898036, AE=0.7343795312, AF=0.7660351759, AG=0.5439215485, AH=0.6631210162, AI=0.5152379251, AJ=0.7324085139, AK=0.5345445678, AL=0.4119220257, AM=0.4755965967, AN=0.5593248367, AO=0.7032978199, AP=0.5602606241, AQ=0.5890291043, AR=0.7136515893, AS=0.4902338804, AT=0.5681074925
[43] E="Proportion of vaccine-preventable disease incidence averted by full vaccination among people under age 5, aggregated across vaccines" | G="supp"
    F,H:AT  ='Aggregation across vaccines'!F59   <- as written in F43
        values: F=%, H=-, I=0.5298261631, J=0.5260729942, K=0.5548040201, L=0.5367910036, M=0.522561876, N=0.5441534681, O=0.5488202783, P=0.5341168779, Q=0.5458465425, R=0.4991270607, S=0.5220805793, T=0.5337475454, U=0.5402839821, V=0.5270285104, W=0.5151660839, X=0.5251906492, Y=0.5405412767, Z=0.5323685686, AA=0.5347072578, AB=0.5337336877, AC=0.5355186264, AD=0.5444103583, AE=0.5338486992, AF=0.5335167545, AG=0.5367910036, AH=0.5679387182, AI=0.5417425334, AJ=0.5306963048, AK=0.5366629897, AL=0.5272879093, AM=0.5307805714, AN=0.526429591, AO=0.5394384761, AP=0.5432356751, AQ=0.529603696, AR=0.5328579666, AS=0.5191449309, AT=0.5583475557
[44] E="Probability that an unvaccinated person will die of a vaccine-preventable cause before reaching age 5, adjusted for deaths occurring before the age of vaccination" | G="calc"
    F,H  ='Disease burden'!F209   <- as written in F44  (pattern 1 of 2 in this row)
        values: F=%, H=-
    I:AT  =I41/((1-I42)+(I42*(1-I43)))   <- as written in I44  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.03512291758, J=0.02622317421, K=0.03945282446, L=0.01794266393, M=0.02526921682, N=0.02704619357, O=0.03131690447, P=0.03899019133, Q=0.04727015071, R=0.01061146972, S=0.02449694777, T=0.006692015229, U=0.006985210733, V=0.01072541953, W=0.01318969349, X=0.01010463217, Y=0.008591536457, Z=0.008640042368, AA=0.01393785641, AB=0.00940791475, AC=0.007760977467, AD=0.005397526108, AE=0.008311823409, AF=0.005456955879, AG=0.01794266393, AH=0.008243955116, AI=0.004648617245, AJ=0.004014567019, AK=0.01060189439, AL=0.01564183731, AM=0.00594159039, AN=0.00704935985, AO=0.003626592915, AP=0.004540865265, AQ=0.008532797233, AR=0.008728984804, AS=0.02599650727, AT=0.02285338538
[45] E="Mortalities indirectly attributable to vaccine-preventable disease per mortality directly caused by vaccine-preventable disease"
    F:AT  =Inputs!F233   <- as written in F45
        values: F=%, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[46] E="Probability that an unvaccinated person will die of a vaccine-preventable cause before reaching age 5, including mortalities indirectly attributable to vaccine-preventable disease" | F="%" | G="calc" | H="-"
    I:AT  =I44*(1+$H45)   <- as written in I46  fmt 0.00%
        values: I=0.06146510577, J=0.04589055486, K=0.06904244281, L=0.03139966188, M=0.04422112944, N=0.04733083875, O=0.05480458283, P=0.06823283483, Q=0.08272276375, R=0.01857007201, S=0.04286965859, T=0.01171102665, U=0.01222411878, V=0.01876948418, W=0.0230819636, X=0.01768310629, Y=0.0150351888, Z=0.01512007414, AA=0.02439124872, AB=0.01646385081, AC=0.01358171057, AD=0.009445670689, AE=0.01454569096, AF=0.009549672788, AG=0.03139966188, AH=0.01442692145, AI=0.008135080179, AJ=0.007025492284, AK=0.01855331519, AL=0.0273732153, AM=0.01039778318, AN=0.01233637974, AO=0.006346537601, AP=0.007946514214, AQ=0.01493239516, AR=0.01527572341, AS=0.04549388773, AT=0.03999342442
[47] E="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease incidence"
    F:AT  =Inputs!F234   <- as written in F47
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[48] E="Total deaths averted among people under age 5" | F="#" | G="calc" | H="-"
    I:AT  =I36*I43*I46*$H47   <- as written in I48  fmt #,##0
        values: I=345.3444223, J=167.3067862, K=312.9616491, L=154.5373501, M=214.3710058, N=284.8509932, O=519.8192595, P=689.9906049, Q=540.0162724, R=18.44293547, S=62.82491038, T=16.15294387, U=21.13985577, V=36.79636941, W=44.08359625, X=86.3919585, Y=10.48264397, Z=27.79313664, AA=1.83598317, AB=14.70883066, AC=6.454850605, AD=2.475250338, AE=11.51636427, AF=5.599544952, AG=93.23643398, AH=26.16917938, AI=26.42805837, AJ=4.979904136, AK=51.68200344, AL=112.5633343, AM=36.53779591, AN=31.66865471, AO=6.238265667, AP=21.38798136, AQ=28.34892279, AR=14.60424845, AS=128.9346893, AT=98.79928663
[50] C="Mortality reduction among people age 5 through age 14"
[51] E="Probability that a 5-year-old will die of a vaccine-preventable cause before reaching age 15" [note] | G="supp"
    F,H:AT  ='Disease burden'!F229   <- as written in F51
        values: F=%, H=-, I=0.002390211235, J=0.001688536045, K=0.002398010576, L=0.001092860577, M=0.001660038718, N=0.001936982993, O=0.002152831443, P=0.002918927536, Q=0.003081468136, R=0.0005873643498, S=0.001413025548, T=0.0004697125668, U=0.0005102027032, V=0.0006971006603, W=0.001059957588, X=0.0009751827561, Y=0.000679724963, Z=0.0006226273559, AA=0.00088082152, AB=0.000489289897, AC=0.0004575032454, AD=0.0004335721224, AE=0.0005763509365, AF=0.0004067964777, AG=0.001092860577, AH=0.0006469607395, AI=0.0004868226695, AJ=0.0003791501057, AK=0.0008829707577, AL=0.001187330641, AM=0.0005544973584, AN=0.0005926330442, AO=0.0003126006628, AP=0.0003777239327, AQ=0.0008114790674, AR=0.0005206450939, AS=0.001563436681, AT=0.001713642118
[52] E="Proportion of 5-14-year-olds represented in GBD 2021 disease burden estimates who were vaccinated, aggregated across vaccines" [note] | G="supp"
    F,H:AT  ='Aggregation across vaccines'!F103   <- as written in F52
        values: F=%, H=-, I=0.1688178483, J=0.2112173999, K=0.2592548883, L=0.3033887014, M=0.222204436, N=0.2109926479, O=0.2574297366, P=0.09925948535, Q=0.1859795955, R=0.3575748214, S=0.3016784116, T=0.3629304365, U=0.3534813954, V=0.3020544638, W=0.3028699562, X=0.1961683475, Y=0.3883083118, Z=0.3446336391, AA=0.4289024195, AB=0.3925662778, AC=0.4152722502, AD=0.4185375813, AE=0.4043868262, AF=0.4100203966, AG=0.3033887014, AH=0.3474618809, AI=0.2796408832, AJ=0.4123952262, AK=0.2917103683, AL=0.2353973095, AM=0.2699422396, AN=0.3021954539, AO=0.3834981898, AP=0.2945803215, AQ=0.3220230946, AR=0.391833095, AS=0.2775012788, AT=0.3028730154
[53] E="Proportion of vaccine-preventable disease incidence averted by full vaccination among 5-14-year-olds, aggregated across vaccines" [note] | G="supp"
    F,H:AT  ='Aggregation across vaccines'!F91   <- as written in F53
        values: F=%, H=-, I=0.5151101556, J=0.509446276, K=0.5356286706, L=0.5193190728, M=0.5088384156, N=0.5263329315, O=0.5297099071, P=0.5291291721, Q=0.5330380603, R=0.4851856183, S=0.4973212661, T=0.5039537291, U=0.5133490302, V=0.4966342088, W=0.4864601355, X=0.5007223241, Y=0.4877082563, Z=0.5053067711, AA=0.4964391641, AB=0.5005326946, AC=0.4979632964, AD=0.4993151453, AE=0.5004310248, AF=0.4968839823, AG=0.5193190728, AH=0.5332673483, AI=0.5102656887, AJ=0.4980908039, AK=0.5035211143, AL=0.5064551941, AM=0.505146564, AN=0.4942652346, AO=0.5001968053, AP=0.5070521271, AQ=0.4952364485, AR=0.5028168954, AS=0.4983698904, AT=0.5228073575
[54] E="Probability that an unvaccinated 5-year-old will die of a vaccine-preventable cause before reaching age 15" | G="calc"
    F,H  ='Disease burden'!F255   <- as written in F54  (pattern 1 of 2 in this row)
        values: F=%, H=-
    I:AT  =I51/((1-I52)+(I52*(1-I53)))   <- as written in I54  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.002617859765, J=0.001892137447, K=0.002784707124, L=0.001297249407, M=0.001871660129, N=0.002178961895, O=0.002492750596, P=0.003080730878, Q=0.003420562914, R=0.0007106562099, S=0.001662443803, T=0.0005748533242, U=0.0006233077022, V=0.0008201286317, W=0.001243110183, X=0.001081404672, Y=0.0008385259972, Z=0.0007539191411, AA=0.001119106, AB=0.0006089423545, AC=0.0005767746759, AD=0.0005481192671, AE=0.0007225772408, AF=0.000510879211, AG=0.001297249407, AH=0.0007940994952, AI=0.0005678498108, AJ=0.0004771646188, AK=0.001034992931, AL=0.001348041737, AM=0.000642047163, AN=0.000696694634, AO=0.0003867980279, AP=0.0004440507123, AQ=0.0009654460631, AR=0.000648391353, AS=0.00181435948, AT=0.002036036822
[55] E="Mortalities indirectly attributable to vaccine-preventable disease per mortality directly caused by vaccine-preventable disease"
    F:AT  =Inputs!F233   <- as written in F55
        values: F=%, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[56] E="Probability that an unvaccinated 5-year-old will die of a vaccine-preventable cause before reaching age 15, including mortalities indirectly attributable to vaccine-preventable disease" | F="%" | G="calc" | H="-"
    I:AT  =I54*(1+$H55)   <- as written in I56  fmt 0.00%
        values: I=0.004581254589, J=0.003311240532, K=0.004873237467, L=0.002270186462, M=0.003275405226, N=0.003813183316, O=0.004362313543, P=0.005391279036, Q=0.005985985099, R=0.001243648367, S=0.002909276655, T=0.001005993317, U=0.001090788479, V=0.001435225106, W=0.00217544282, X=0.001892458176, Y=0.001467420495, Z=0.001319358497, AA=0.001958435499, AB=0.00106564912, AC=0.001009355683, AD=0.0009592087174, AE=0.001264510171, AF=0.0008940386193, AG=0.002270186462, AH=0.001389674117, AI=0.0009937371689, AJ=0.0008350380829, AK=0.001811237629, AL=0.002359073039, AM=0.001123582535, AN=0.00121921561, AO=0.0006768965488, AP=0.0007770887466, AQ=0.00168953061, AR=0.001134684868, AS=0.00317512909, AT=0.003563064439
[57] E="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease incidence"
    F:AT  =Inputs!F234   <- as written in F57
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[58] E="Deaths averted among people age 5 through 14" | F="#" | G="calc" | H="-"
    I:AT  =I$36*I53*I56*$H57   <- as written in I58  fmt #,##0
        values: I=25.02504989, J=11.69050741, K=21.32636134, L=10.80933716, M=15.46120797, N=22.19731085, O=39.93560916, P=54.00910451, Q=38.1597129, R=1.200634631, S=4.06131212, T=1.310106444, U=1.792320428, V=2.651399541, W=3.923303718, X=8.814973711, Y=0.9230979251, Z=2.301914408, AA=0.1368654692, AB=0.8928300365, AC=0.4460655757, AD=0.2305408047, AE=0.9384894644, AF=0.4882333683, AG=6.521556436, AH=2.366861914, AI=3.040733689, AJ=0.5555369675, AK=4.733793305, AL=9.317635983, AM=3.757586217, AN=2.93861148, AO=0.6169476328, AP=1.952216945, AQ=2.999402469, AR=1.023649052, AS=8.63855876, AT=8.241873891
[59] E="Discount rate for deaths averted in the future"
    F:AT  =Inputs!F$237   <- as written in F59
        values: F=%, G=input, H=0.005, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[60] E="Average years between vaccination and a mortality occuring among 5-15-year-olds"
    F:AU  =Inputs!F238   <- as written in F60
        values: F=#, G=input, H=10, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=
[61] E="Discounted deaths averted among people age 5 through age 14" | F="#" | G="calc" | H="-"
    I:AT  =I58*((1/(1+$H59))^$H60)   <- as written in I61  fmt #,##0
        values: I=23.80752967, J=11.12174015, K=20.28878994, L=10.28344065, M=14.70898836, N=21.11736597, O=37.99265953, P=51.38145036, Q=36.30316428, R=1.142221283, S=3.863720922, T=1.246367067, U=1.705120348, V=2.522403493, W=3.732426913, X=8.386107087, Y=0.8781873101, Z=2.189921532, AA=0.1302066822, AB=0.8493920167, AC=0.4243635668, AD=0.2193245198, AE=0.8928300194, AF=0.4644798095, AG=6.204269286, AH=2.251709208, AI=2.892795734, AJ=0.52850895, AK=4.503484512, AL=8.864313805, AM=3.574771909, AN=2.79564198, AO=0.58693186, AP=1.85723757, AQ=2.853475363, AR=0.973846418, AS=8.218275087, AT=7.840889754
[63] C="Mortality reduction among people age 15 through age 49"
[64] E="Probability that a 15-year-old will die of a vaccine-preventable cause before reaching age 50" [note] | G="supp"
    F,H:AT  ='Disease burden'!F273   <- as written in F64
        values: F=%, H=-, I=0.007874368215, J=0.004711469878, K=0.00896694419, L=0.00347858487, M=0.004436055667, N=0.007367229531, O=0.007879416132, P=0.01070886751, Q=0.009382640467, R=0.002324104512, S=0.004273091338, T=0.002550457188, U=0.002483182266, V=0.003195170648, W=0.004329819083, X=0.003715465465, Y=0.003592493428, Z=0.002794233073, AA=0.003601942127, AB=0.002629963939, AC=0.002400989745, AD=0.002543464878, AE=0.002295541923, AF=0.002203933099, AG=0.00347858487, AH=0.002769046129, AI=0.003119120797, AJ=0.001693761596, AK=0.003953460116, AL=0.004944105945, AM=0.003005259072, AN=0.002761560973, AO=0.00176768773, AP=0.002118095687, AQ=0.004069358334, AR=0.002473267267, AS=0.005431353517, AT=0.007403519727
[65] E="Proportion of 15-49-year-olds represented in GBD 2021 disease burden estimates who were vaccinated, aggregated across vaccines" [note] | G="supp"
    F,H:AT  ='Aggregation across vaccines'!F134   <- as written in F65
        values: F=%, H=-, I=0.06765008182, J=0.08387898368, K=0.09953074561, L=0.1200552542, M=0.0883774649, N=0.0826003488, O=0.09579259128, P=0.04305469337, Q=0.07237985659, R=0.1458849918, S=0.1175965523, T=0.1407026566, U=0.1390494029, V=0.116920082, W=0.1171002479, X=0.08173281967, Y=0.1506508485, Z=0.1342269459, AA=0.160374923, AB=0.1522886988, AC=0.159699012, AD=0.1619189179, AE=0.1571471427, AF=0.1606616984, AG=0.1200552542, AH=0.1342439141, AI=0.108992628, AJ=0.160791741, AK=0.1155231858, AL=0.09208031874, AM=0.1088593359, AN=0.1171138951, AO=0.1486291093, AP=0.1170802161, AQ=0.1248453745, AR=0.1509115514, AS=0.102875229, AT=0.1125238789
[66] E="Proportion of vaccine-preventable disease incidence averted by full vaccination among 15-49-year-olds, aggregated across vaccines" [note] | G="supp"
    F,H:AT  ='Aggregation across vaccines'!F122   <- as written in F66
        values: F=%, H=-, I=0.1927268109, J=0.2008998979, K=0.1905146307, L=0.2082181751, M=0.2011234628, N=0.1920622043, O=0.1926248108, P=0.1918551384, Q=0.1924114356, R=0.2160646339, S=0.2098593693, T=0.2136080269, U=0.2151589559, V=0.216752852, W=0.2091260174, X=0.2055348524, Y=0.2293676578, Z=0.2135041981, AA=0.2104427186, AB=0.2138075252, AC=0.2139427297, AD=0.2137299015, AE=0.2150139556, AF=0.2151196558, AG=0.2082181751, AH=0.2171021847, AI=0.2114808526, AJ=0.2210831409, AK=0.2088509056, AL=0.2061570278, AM=0.2117779838, AN=0.2128621695, AO=0.216552301, AP=0.2201548148, AQ=0.2095196941, AR=0.2159189658, AS=0.2058723785, AT=0.1943498045
[67] E="Probability that an unvaccinated 15-year-old will die of a vaccine-preventable cause before reaching age 50" | G="calc"
    F,H  ='Disease burden'!F300   <- as written in F67  (pattern 1 of 2 in this row)
        values: F=%, H=-
    I:AT  =I64/((1-I65)+(I65*(1-I66)))   <- as written in I67  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.007978390344, J=0.004792225, K=0.009140262425, L=0.003567770886, M=0.004516332492, N=0.007485990314, O=0.008027540549, P=0.01079806236, Q=0.009515155295, R=0.002399745913, S=0.004381214176, T=0.00262948699, U=0.002559764598, V=0.003278250569, W=0.004438512523, X=0.003778947793, Y=0.003721072993, Z=0.002876672809, AA=0.003727752795, AB=0.002718478888, AC=0.002485924958, AD=0.002634641698, AE=0.002375818032, AF=0.002282831143, AG=0.003567770886, AH=0.002852171665, AI=0.00319271235, AJ=0.001756191287, AK=0.004051204009, AL=0.005039776038, AM=0.003076177296, AN=0.002832164331, AO=0.001826474597, AP=0.002174135717, AQ=0.004178661954, AR=0.002556572322, AS=0.005548874053, AT=0.007569047173
[68] E="Mortalities indirectly attributable to vaccine-preventable disease per mortality directly caused by vaccine-preventable disease"
    F:AT  =Inputs!F233   <- as written in F68
        values: F=%, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[69] E="Probability that an unvaccinated 15-year-old will die of a vaccine-preventable cause before reaching age 50, including mortalities indirectly attributable to vaccine-preventable disease" | F="%" | G="calc" | H="-"
    I:AT  =I67*(1+$H68)   <- as written in I69  fmt 0.00%
        values: I=0.0139621831, J=0.008386393749, K=0.01599545924, L=0.00624359905, M=0.00790358186, N=0.01310048305, O=0.01404819596, P=0.01889660913, Q=0.01665152177, R=0.004199555347, S=0.007667124808, T=0.004601602233, U=0.004479588046, V=0.005736938496, W=0.007767396915, X=0.006613158638, Y=0.006511877737, Z=0.005034177416, AA=0.006523567391, AB=0.004757338055, AC=0.004350368676, AD=0.004610622971, AE=0.004157681556, AF=0.0039949545, AG=0.00624359905, AH=0.004991300414, AI=0.005587246613, AJ=0.003073334752, AK=0.007089607016, AL=0.008819608067, AM=0.005383310268, AN=0.004956287579, AO=0.003196330544, AP=0.003804737504, AQ=0.007312658419, AR=0.004474001564, AS=0.009710529592, AT=0.01324583255
[70] E="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease incidence"
    F:AT  =Inputs!F234   <- as written in F70
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[71] E="Deaths averted among people age 15 through 49" | F="#" | G="calc" | H="-"
    I:AT  =I$36*I66*I69*$H70   <- as written in I71  fmt #,##0
        values: I=28.53552563, J=11.67613763, K=24.89776825, L=11.91946884, M=14.74637203, N=27.82795898, O=46.76685036, P=68.63897283, Q=38.3174021, R=1.805478571, S=4.51653324, T=2.540080423, U=3.08503341, V=4.625551681, W=6.02199743, X=12.64422436, Y=1.92651105, Z=3.711130027, AA=0.1932580704, AB=1.702586207, AC=0.8260013151, AD=0.4743346422, AE=1.325808259, AF=0.9445133778, AG=7.191327976, AH=3.460930383, AI=7.08564482, AJ=0.9075355588, AK=7.68554549, AL=14.17982115, AM=7.547737566, AN=5.144658764, AO=1.261245345, AP=4.150092117, AQ=5.492324881, AR=1.733216785, AS=10.913627, AT=11.39000635
[72] E="Discount rate for deaths averted in the future"
    F:AT  =Inputs!F$237   <- as written in F72
        values: F=%, G=input, H=0.005, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[73] E="Average years between vaccination and a mortality occuring among 15-49-year-olds"
    F:AT  =Inputs!F239   <- as written in F73
        values: F=#, G=input, H=32.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[74] E="Discounted deaths averted among people age 15 through age 49" | F="#" | G="calc" | H="-"
    I:AT  =I71*((1/(1+$H72))^$H73)   <- as written in I74  fmt #,##0
        values: I=24.26547905, J=9.92892427, K=21.17207448, L=10.13584348, M=12.53972982, N=23.66379244, O=39.7686744, P=58.36785974, Q=32.58359878, R=1.535307357, S=3.840680706, T=2.159983632, U=2.623390036, V=3.933385664, W=5.120867735, X=10.75214683, Y=1.638228576, Z=3.155797763, AA=0.1643389969, AB=1.447811773, AC=0.7023987527, AD=0.4033553639, AE=1.127414751, AF=0.8031767097, AG=6.115220047, AH=2.94303791, AI=6.025351283, AJ=0.7717322392, AK=6.535483016, AL=12.05795743, AM=6.418296623, AN=4.374813736, AO=1.072513011, AP=3.529073712, AQ=4.67045521, AR=1.473858801, AS=9.280515485, AT=9.685609585
[76] C="Mortality reduction among people age 50 through age 74"
[77] E="Probability that a 50-year-old will die of a vaccine-preventable cause before reaching age 75" [note] | G="supp"
    F,H:AT  ='Disease burden'!F318   <- as written in F77
        values: F=%, H=-, I=0.03149324591, J=0.02209640878, K=0.03103961682, L=0.01259074241, M=0.01673551623, N=0.02680742873, O=0.03317837165, P=0.03401542278, Q=0.04010080411, R=0.009643299727, S=0.01767777767, T=0.01040300667, U=0.009508826741, V=0.01265433628, W=0.01645781044, X=0.01662762721, Y=0.01497888417, Z=0.009384000127, AA=0.01378564442, AB=0.008500569025, AC=0.009502629296, AD=0.01068211005, AE=0.007176422934, AF=0.00876311059, AG=0.01259074241, AH=0.01214562069, AI=0.01089383043, AJ=0.006036439091, AK=0.01148289114, AL=0.01795541669, AM=0.01179394573, AN=0.0112592694, AO=0.008896085666, AP=0.00791210257, AQ=0.01171646082, AR=0.00925114851, AS=0.01552163235, AT=0.02792182024
[78] E="Proportion of 50-74-year-olds represented in GBD 2021 disease burden estimates who were vaccinated, aggregated across vaccines" [note] | G="supp"
    F,H:AT  ='Aggregation across vaccines'!F165   <- as written in F78
        values: F=%, H=-, I=0.0331147554, J=0.0397762647, K=0.04855562004, L=0.05914876686, M=0.04327729525, N=0.04024415248, O=0.04605223292, P=0.02102821807, Q=0.0350553902, R=0.07437337161, S=0.05830893025, T=0.07013603235, U=0.06978244264, V=0.05924019647, W=0.05848789439, X=0.04015971343, Y=0.07650974339, Z=0.0668812122, AA=0.07967242837, AB=0.07615163525, AC=0.07995606949, AD=0.08154513347, AE=0.07883429777, AF=0.0807409126, AG=0.05914876686, AH=0.06724746546, AI=0.0543719882, AJ=0.0808546978, AK=0.0572584018, AL=0.04516600362, AM=0.05427671622, AN=0.05840323664, AO=0.07525768777, AP=0.0581178776, AQ=0.06174551596, AR=0.07560920986, AS=0.05019541275, AT=0.05458102517
[79] E="Proportion of vaccine-preventable disease incidence averted by full vaccination among 50-74-year-olds, aggregated across vaccines" [note] | G="supp"
    F,H:AT  ='Aggregation across vaccines'!F153   <- as written in F79
        values: F=%, H=-, I=0.09567579231, J=0.1019830666, K=0.09383056553, L=0.1038277959, M=0.1003589069, N=0.09521821863, O=0.09545307673, P=0.09430132955, Q=0.0947040463, R=0.1071279894, S=0.1048145578, T=0.1084063768, U=0.1078146555, V=0.1090870729, W=0.1050752072, X=0.1030167184, Y=0.1169719844, Z=0.1080719738, AA=0.1058018643, AB=0.1079171824, AC=0.1080840923, AD=0.1073389897, AE=0.10572856, AF=0.1070200924, AG=0.1038277959, AH=0.1080116349, AI=0.1070062357, AJ=0.11069001, AK=0.1044368286, AL=0.1021179876, AM=0.1057688827, AN=0.1077118115, AO=0.1072487547, AP=0.1126167987, AQ=0.1049349088, AR=0.1080515918, AS=0.1026526107, AT=0.0960760852
[80] E="Probability that an unvaccinated 50-year-old will die of a vaccine-preventable cause before reaching age 75" | G="calc"
    F,H  ='Disease burden'!F345   <- as written in F80  (pattern 1 of 2 in this row)
        values: F=%, H=-
    I:AT  =I77/((1-I78)+(I78*(1-I79)))   <- as written in I80  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.03159334248, J=0.02218640807, K=0.0311816806, L=0.01266854356, M=0.01680852004, N=0.02691054932, O=0.03332486199, P=0.03408300901, Q=0.04023437771, R=0.009720749505, S=0.01778648197, T=0.01048270873, U=0.009580909384, V=0.01273664481, W=0.01655957945, X=0.0166967035, Y=0.01511414819, Z=0.009452321361, AA=0.01390283827, AB=0.008571006152, AC=0.0095854667, AD=0.0107764359, AE=0.007236741441, AF=0.008839491754, AG=0.01266854356, AH=0.01223448598, AI=0.0109575832, AJ=0.006090951937, AK=0.01155197061, AL=0.0180386155, AM=0.01186204321, AN=0.01133054668, AO=0.008968472841, AP=0.00796422884, AQ=0.01179286989, AR=0.009327350121, AS=0.01560202475, AT=0.02806901221
[81] E="Mortalities indirectly attributable to vaccine-preventable disease per mortality directly caused by vaccine-preventable disease"
    F:AT  =Inputs!F233   <- as written in F81
        values: F=%, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[82] E="Probability that an unvaccinated 50-year-old will die of a vaccine-preventable cause before reaching age 75, including mortalities indirectly attributable to vaccine-preventable disease" | F="%" | G="calc" | H="-"
    I:AT  =I80*(1+$H81)   <- as written in I82  fmt 0.00%
        values: I=0.05528834934, J=0.03882621412, K=0.05456794105, L=0.02216995123, M=0.02941491007, N=0.04709346131, O=0.05831850848, P=0.05964526577, Q=0.07041016099, R=0.01701131163, S=0.03112634345, T=0.01834474028, U=0.01676659142, V=0.02228912841, W=0.02897926404, X=0.02921923113, Y=0.02644975933, Z=0.01654156238, AA=0.02432996698, AB=0.01499926077, AC=0.01677456672, AD=0.01885876282, AE=0.01266429752, AF=0.01546911057, AG=0.02216995123, AH=0.02141035047, AI=0.0191757706, AJ=0.01065916589, AK=0.02021594857, AL=0.03156757712, AM=0.02075857561, AN=0.01982845668, AO=0.01569482747, AP=0.01393740047, AQ=0.0206375223, AR=0.01632286271, AS=0.02730354332, AT=0.04912077136
[83] E="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease incidence"
    F:AT  =Inputs!F234   <- as written in F83
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[84] E="Deaths averted among people age 50 through 74" | F="#" | G="calc" | H="-"
    I:AT  =I$36*I79*I82*$H83   <- as written in I84  fmt #,##0
        values: I=56.09525208, J=27.44083689, K=41.83283278, L=21.10481906, M=27.38557978, N=49.59441821, O=96.20589408, P=106.4896144, Q=79.74714051, R=3.626152773, S=9.157860549, T=5.139101797, U=5.786086839, V=9.04450697, W=11.28871757, X=28.0010471, Y=3.990585949, Z=6.172496403, AA=0.3623709894, AB=2.70945888, AC=1.609052572, AD=0.9743851357, AE=1.985803493, AF=1.819478162, AG=12.73309053, AH=7.385999534, AI=12.30473875, AJ=1.575904173, AK=10.95882449, AL=25.14008957, AM=14.53590372, AN=10.41486956, AO=3.067142069, AP=7.776600807, AQ=7.763072189, AR=3.16441519, AS=15.30090501, AT=20.88050867
[85] E="Discount rate for deaths averted in the future"
    F:AT  =Inputs!F$237   <- as written in F85
        values: F=%, G=input, H=0.005, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[86] E="Average years between vaccination and a mortality occuring among 50-74-year-olds"
    F:AT  =Inputs!F240   <- as written in F86
        values: F=#, G=input, H=62.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[87] E="Discounted deaths averted among people age 50 through age 74" | F="#" | G="calc" | H="-"
    I:AT  =I84*((1/(1+$H85))^$H86)   <- as written in I87  fmt #,##0
        values: I=41.07213173, J=20.09178363, K=30.62939473, L=15.45264307, M=20.05132518, N=36.31231525, O=70.44056329, P=77.97015449, Q=58.38970213, R=2.655016581, S=6.705252955, T=3.76277596, U=4.236489043, V=6.622257105, W=8.265435631, X=20.50196144, Y=2.921849278, Z=4.519412534, AA=0.265322794, AB=1.983826579, AC=1.178125006, AD=0.7134306945, AE=1.453976578, AF=1.332195577, AG=9.322984603, AH=5.407921964, AI=9.009351631, AJ=1.153854228, AK=8.023892687, AL=18.40720974, AM=10.64297833, AN=7.625616764, AO=2.245717034, AP=5.693914563, AQ=5.684009105, AR=2.316939005, AS=11.2031012, AT=15.28840625
[89] C="Long-term income increases"
[90] E="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by seasonal malaria chemoprevention (SMC)"
    F:AT  =Inputs!F243   <- as written in F90
        values: F=#, G=input, H=0.30647, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[91] E="Adjustment for income increases generated by New Incentives' program compared to SMC"
    F:AT  =Inputs!F244   <- as written in F91
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[92] E="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by New Incentives' program" | F="#" | G="calc" | I:AT="-"
    H  =H90*(1+H91)   <- as written in H92  fmt #,##0.00
        values: H=0.30647
[93] E="Value assigned to averting a death from vaccine-preventable disease of a person under age 5"
    F:AT  =Inputs!F264   <- as written in F93  fmt #,##0
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[94] E="Value assigned to averting a death from vaccine-preventable disease of a person age 5-14"
    F:AT  =Inputs!F265   <- as written in F94  fmt #,##0
        values: F=UoV, G=input, H=133.7, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[95] E="Units of value generated from deaths averted among people under age 15" | F="UoV" | G="calc" | H="-"
    I:AT  =(I48*$H93)+(I61*$H94)   <- as written in I95  fmt #,##0
        values: I=43330.26061, J=20936.8289, K=39095.22288, L=19340.26785, M=26887.78282, N=35938.0661, O=65509.96942, P=87082.91551, Q=67632.03958, R=2296.754555, S=7820.13992, T=2044.461322, U=2685.53821, V=4614.919697, W=5623.859041, X=11164.51404, Y=1336.048469, Z=3523.817461, AA=230.8464872, AB=1823.503814, AC=807.1307034, AD=317.0780253, AE=1458.178892, AF=713.062722, AG=11668.49053, AH=3343.289188, AI=3459.097816, AJ=649.5885498, AK=6610.284186, AL=14270.94129, AM=4725.561508, AN=4055.341415, AO=803.6875178, AP=2734.721533, AQ=3677.146205, AR=1827.985411, AS=16087.77882, AT=12534.00289
[96] E="Units of value generated from long-term income increases" | F="UoV" | G="calc" | H="-"
    I:AT  =I95*$H92   <- as written in I96  fmt #,##0
        values: I=13279.42497, J=6416.509953, K=11981.51296, L=5927.211889, M=8240.2988, N=11013.93912, O=20076.84033, P=26688.30111, Q=20727.19117, R=703.8863685, S=2396.638281, T=626.5660613, U=823.0368952, V=1414.33444, W=1723.54408, X=3421.588618, Y=409.4587744, Z=1079.944337, AA=70.74752295, AB=558.8492138, AC=247.3613467, AD=97.17490241, AE=446.8880851, AF=218.5323324, AG=3576.042294, AH=1024.617837, AI=1060.109708, AJ=199.0794029, AK=2025.853794, AL=4373.615376, AM=1448.242835, AN=1242.840483, AO=246.3061136, AP=838.1101081, AQ=1126.934997, AR=560.2226891, AS=4930.421574, AT=3841.295864
[98] C="Consumption increases"
[99] E="Travel cost of bringing a child to a health clinic for vaccination (when travel is not free)"
    F:AT  =Inputs!F247   <- as written in F99
        values: F=₦, G=input, H=298, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[100] E="Percentage of disbursements where a caregiver reported no transportation cost"
    F:H  =Inputs!F248   <- as written in F100
        values: F=%, G=input, H=0.6772
[101] E="Number of routine vaccination visits incentivized by New Incentives' program"
    F:AT  =Inputs!F249   <- as written in F101
        values: F=#, G=input, H=6, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[102] E="Total travel costs of bringing a child to all incentivized vaccination visits" | G="calc"
    F,I:AT  =Inputs!F250   <- as written in F102  (pattern 1 of 2 in this row)
        values: F=₦, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
    H  =(H99*H101)*(1-H100)   <- as written in H102  (pattern 2 of 2 in this row)  fmt [$₦]#,##0
        values: H=577.1664
[103] E="Size of cash transfer disbursed for the routine vaccination visit at birth"
    F:K,M:AT  =Inputs!F250   <- as written in F103  (pattern 1 of 2 in this row)
        values: F=₦, G=input, H=1000, I=-, J=-, K=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
    L  =Inputs!L251   <- as written in L103  (pattern 2 of 2 in this row)
        values: L=-
[104] E="Size of cash transfer disbursed for the routine vaccination visit at 6 weeks"
    F:K,M:AT  =Inputs!F251   <- as written in F104  (pattern 1 of 2 in this row)
        values: F=₦, G=input, H=1000, I=-, J=-, K=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
    L  =Inputs!L252   <- as written in L104  (pattern 2 of 2 in this row)
        values: L=-
[105] E="Size of cash transfer disbursed for the routine vaccination visit at 10 weeks"
    F:K,M:AT  =Inputs!F252   <- as written in F105  (pattern 1 of 2 in this row)
        values: F=₦, G=input, H=1000, I=-, J=-, K=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
    L  =Inputs!L253   <- as written in L105  (pattern 2 of 2 in this row)
        values: L=-
[106] E="Size of cash transfer disbursed for the routine vaccination visit at 14 weeks"
    F:K,M:AT  =Inputs!F253   <- as written in F106  (pattern 1 of 2 in this row)
        values: F=₦, G=input, H=1000, I=-, J=-, K=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
    L  =Inputs!L254   <- as written in L106  (pattern 2 of 2 in this row)
        values: L=-
[107] E="Size of cash transfer disbursed for the routine vaccination visit at 9 months"
    F:K,M:AT  =Inputs!F254   <- as written in F107  (pattern 1 of 2 in this row)
        values: F=₦, G=input, H=1000, I=-, J=-, K=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
    L  =Inputs!L257   <- as written in L107  (pattern 2 of 2 in this row)
        values: L=-
[108] E="Size of cash transfer disbursed for the routine vaccination visit at 15 months"
    F:H  =Inputs!F255   <- as written in F108
        values: F=₦, G=input, H=1000
[109] E="Size of cash transfer for completion of the full routine immunization schedule"
    F:H  =Inputs!F256   <- as written in F109
        values: F=₦, G=input, H=5000
[110] E="Total cash transfer disbursed across the full routine immunization schedule" | F="₦" | G="calc" | I:AT="-"
    H  =SUM(H103:H109)   <- as written in H110  fmt [$₦]#,##0
        values: H=11000
[111] E="Nigerian naira per U.S. dollar"
    F:AT  =Inputs!F257   <- as written in F111
        values: F=₦, G=input, H=1165, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[112] E="Total travel costs of bringing a child to all incentivized vaccination visits (in U.S. dollars)" | F="$" | G="calc" | I:AT="-"
    H  =H102/H111   <- as written in H112  fmt "$"#,##0.00
        values: H=0.4954218026
[113] E="Total cash transfer disbursed across the full routine immunization schedule (in U.S. dollars)" | F="$" | G="calc" | I:AT="-"
    H  =H110/H111   <- as written in H113  fmt "$"#,##0.00
        values: H=9.442060086
[114] E="Net increase in household consumption from bringing a child to all incentivized vaccination visits" | F="$" | G="calc" | I:AT="-"
    H  =H113-H112   <- as written in H114  fmt "$"#,##0.00
        values: H=8.946638283
[115] E="Average number of people per household"
    F:AT  =Inputs!F258   <- as written in F115
        values: F=#, G=input, H=6.7, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[116] E="Increase in consumption per person" | F="$" | G="calc" | I:AT="-"
    H  =H114/H115   <- as written in H116  fmt "$"#,##0.00
        values: H=1.335319147
[117] E="Baseline annual consumption per capita"
    F:AT  =Inputs!F259   <- as written in F117  fmt @
        values: F=$, G=input, H=285.92, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[118] E="Increase in ln(consumption) per person" | F="ln($)" | G="calc" | I:AT="-"
    H  =LN(SUM(H116:H117))-LN(H117)   <- as written in H118  fmt 0.000
        values: H=0.004659382628
[119] E="Total units of increase in ln(consumption)" | F="ln($)" | G="calc" | H="-"
    I:AT  =I21*$H115*$H118   <- as written in I119  fmt #,##0
        values: I=1714.081503, J=1714.081503, K=1714.081503, L=1714.081503, M=1714.081503, N=1714.081503, O=1714.081503, P=1714.081503, Q=1714.081503, R=1714.081503, S=1714.081503, T=1714.081503, U=1714.081503, V=1714.081503, W=1714.081503, X=1714.081503, Y=1714.081503, Z=1714.081503, AA=1714.081503, AB=1714.081503, AC=1714.081503, AD=1714.081503, AE=1714.081503, AF=1714.081503, AG=1714.081503, AH=1714.081503, AI=1714.081503, AJ=1714.081503, AK=1714.081503, AL=1714.081503, AM=1714.081503, AN=1714.081503, AO=1714.081503, AP=1714.081503, AQ=1714.081503, AR=1714.081503, AS=1714.081503, AT=1714.081503
[121] A="Value of outcomes"
[123] C="Units of value from mortality reduction among people under age 5"
[124] E="Value assigned to averting a death from vaccine-preventable disease of a person under age 5"
    F:AT  =Inputs!F264   <- as written in F124
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[125] E="Units of value from under-5 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AT  =I48*$H124   <- as written in I125  fmt #,##0
        values: I=40147.1939, J=19449.85224, K=36382.61166, L=17965.37184, M=24921.19107, N=33114.67427, O=60430.35084, P=80213.21559, Q=62778.30651, R=2144.039569, S=7303.560433, T=1877.822045, U=2457.56362, V=4277.67435, W=5124.833563, X=10043.29152, Y=1218.634826, Z=3231.024952, AA=213.4378538, AB=1709.940101, AC=750.3932945, AD=287.754337, AE=1338.807519, AF=650.9617715, AG=10838.97973, AH=3042.235666, AI=3072.331027, AJ=578.9269032, AK=6008.168307, AL=13085.78253, AM=4247.614503, AN=3681.564082, AO=725.2147281, AP=2486.40887, AQ=3295.636549, AR=1697.782145, AS=14988.99544, AT=11485.67593
[127] C="Units of value from mortality reduction among people age 5 through 14"
[128] E="Value assigned to averting a death from vaccine-preventable disease of a person age 5-14"
    F:AT  =Inputs!F265   <- as written in F128
        values: F=UoV, G=input, H=133.7, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[129] E="Units of value from 5-14 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AT  =I61*$H128   <- as written in I129  fmt #,##0
        values: I=3183.066717, J=1486.976659, K=2712.611216, L=1374.896014, M=1966.591744, N=2823.39183, O=5079.618579, P=6869.699912, Q=4853.733065, R=152.7149856, S=516.5794872, T=166.6392769, U=227.9745905, V=337.245347, W=499.0254783, X=1121.222518, Y=117.4136434, Z=292.7925088, AA=17.40863342, AB=113.5637126, AC=56.73740888, AD=29.3236883, AE=119.3713736, AF=62.10095053, AG=829.5108035, AH=301.0535211, AI=386.7667896, AJ=70.66164661, AK=602.1158793, AL=1185.158756, AM=477.9470043, AN=373.7773328, AO=78.47278968, AP=248.3126632, AQ=381.509656, AR=130.2032661, AS=1098.783379, AT=1048.32696
[131] C="Units of value from mortality reduction among people age 15 through 49"
[132] E="Value assigned to averting a death from vaccine-preventable disease of a person age 15-49"
    F:AT  =Inputs!F266   <- as written in F132
        values: F=UoV, G=input, H=103.58571, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[133] E="Units of value from 15-49 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AT  =I74*$H132   <- as written in I133  fmt #,##0
        values: I=2513.556876, J=1028.49467, K=2193.124367, L=1049.928543, M=1298.936816, N=2451.230741, O=4119.466374, P=6046.076192, Q=3375.195214, R=159.0359027, S=397.8396379, T=223.7434381, U=271.7457194, V=407.4425467, W=530.4487202, X=1113.768763, Y=169.6970702, Z=326.8955519, AA=17.02317168, AB=149.9726104, AC=72.7584735, AD=41.78185175, AE=116.7840575, AF=83.19762973, AG=633.4494104, AH=304.8566715, AI=624.1402907, AJ=79.94043193, AK=676.9826484, AL=1249.032081, AM=664.8438127, AN=453.1681869, AO=111.0970217, AP=365.5616061, AQ=483.792419, AR=152.6707104, AS=961.3287857, AT=1003.290746
[135] C="Units of value from mortality reduction among people age 50 through 74"
[136] E="Value assigned to averting a death from vaccine-preventable disease of a person age 50-74"
    F:AT  =Inputs!F267   <- as written in F136
        values: F=UoV, G=input, H=42.44, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[137] E="Units of value from 50-74 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AT  =I87*$H136   <- as written in I137  fmt #,##0
        values: I=1743.101271, J=852.6952974, K=1299.911512, L=655.810172, M=850.9782404, N=1541.094659, O=2989.497506, P=3309.053357, Q=2478.058958, R=112.6789037, S=284.5709354, T=159.6922117, U=179.796595, V=281.0485915, W=350.7850882, X=870.1032433, Y=124.0032833, Z=191.803868, AA=11.26029938, AB=84.1936, AC=49.99962527, AD=30.27799867, AE=61.70676596, AF=56.5383803, AG=395.6674666, AH=229.5122082, AI=382.3568832, AJ=48.96957344, AK=340.5340056, AL=781.2019815, AM=451.6880004, AN=323.6311755, AO=95.30823091, AP=241.649734, AQ=241.2293464, AR=98.33089137, AS=475.459615, AT=648.8399612
[139] C="Units of value from long-term income increases for people under age 15"
[140] E="Units of value generated from long-term income increases per infant counterfactually vaccinated" | F="UoV" | G="calc" | H="-"
    I:AT  =I96/I36   <- as written in I140  fmt #,##0.00
        values: I=1.252243704, J=0.9258798489, K=1.466480486, L=0.6464682378, M=0.8882689209, N=0.9958422216, O=1.161689395, P=1.409637577, Q=1.733122282, R=0.3537506219, S=0.853803985, T=0.2424633177, U=0.2571324796, V=0.380218806, W=0.4649062602, X=0.3678154905, Y=0.3174512895, Z=0.3127736342, AA=0.5025654822, AB=0.333866261, AC=0.2787242103, AD=0.2018804038, AE=0.301325529, AF=0.1988380609, AG=0.6464682378, AH=0.3208093019, AI=0.1767829294, AJ=0.1490486928, AK=0.3902940467, AL=0.5608119574, AM=0.218753403, AN=0.2548671127, AO=0.1351730468, AP=0.1691594363, AQ=0.3143712245, AR=0.312244452, AS=0.9031418067, AT=0.8681947617
[141] E="Units of value from long-term income increases (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AT  =I36*I140   <- as written in I141  fmt #,##0
        values: I=13279.42497, J=6416.509953, K=11981.51296, L=5927.211889, M=8240.2988, N=11013.93912, O=20076.84033, P=26688.30111, Q=20727.19117, R=703.8863685, S=2396.638281, T=626.5660613, U=823.0368952, V=1414.33444, W=1723.54408, X=3421.588618, Y=409.4587744, Z=1079.944337, AA=70.74752295, AB=558.8492138, AC=247.3613467, AD=97.17490241, AE=446.8880851, AF=218.5323324, AG=3576.042294, AH=1024.617837, AI=1060.109708, AJ=199.0794029, AK=2025.853794, AL=4373.615376, AM=1448.242835, AN=1242.840483, AO=246.3061136, AP=838.1101081, AQ=1126.934997, AR=560.2226891, AS=4930.421574, AT=3841.295864
[143] C="Units of value from consumption increases"
[144] E="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    F:AT  =Inputs!F269   <- as written in F144
        values: F=UoV, G=input, H=1.442695041, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[145] E="Units of value from consumption increases (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AT  =I119*$H144   <- as written in I145  fmt #,##0
        values: I=2472.896884, J=2472.896884, K=2472.896884, L=2472.896884, M=2472.896884, N=2472.896884, O=2472.896884, P=2472.896884, Q=2472.896884, R=2472.896884, S=2472.896884, T=2472.896884, U=2472.896884, V=2472.896884, W=2472.896884, X=2472.896884, Y=2472.896884, Z=2472.896884, AA=2472.896884, AB=2472.896884, AC=2472.896884, AD=2472.896884, AE=2472.896884, AF=2472.896884, AG=2472.896884, AH=2472.896884, AI=2472.896884, AJ=2472.896884, AK=2472.896884, AL=2472.896884, AM=2472.896884, AN=2472.896884, AO=2472.896884, AP=2472.896884, AQ=2472.896884, AR=2472.896884, AS=2472.896884, AT=2472.896884
[147] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[149] C="Summary of outcomes"
[150] E="Total deaths averted among people under age 5" | G="feed"
    F,H:AT  =F48   <- as written in F150
        values: F=#, H=-, I=345.3444223, J=167.3067862, K=312.9616491, L=154.5373501, M=214.3710058, N=284.8509932, O=519.8192595, P=689.9906049, Q=540.0162724, R=18.44293547, S=62.82491038, T=16.15294387, U=21.13985577, V=36.79636941, W=44.08359625, X=86.3919585, Y=10.48264397, Z=27.79313664, AA=1.83598317, AB=14.70883066, AC=6.454850605, AD=2.475250338, AE=11.51636427, AF=5.599544952, AG=93.23643398, AH=26.16917938, AI=26.42805837, AJ=4.979904136, AK=51.68200344, AL=112.5633343, AM=36.53779591, AN=31.66865471, AO=6.238265667, AP=21.38798136, AQ=28.34892279, AR=14.60424845, AS=128.9346893, AT=98.79928663
[151] E="Discounted deaths averted among people age 5 through age 14" | G="feed"
    F,H:AT  =F61   <- as written in F151
        values: F=#, H=-, I=23.80752967, J=11.12174015, K=20.28878994, L=10.28344065, M=14.70898836, N=21.11736597, O=37.99265953, P=51.38145036, Q=36.30316428, R=1.142221283, S=3.863720922, T=1.246367067, U=1.705120348, V=2.522403493, W=3.732426913, X=8.386107087, Y=0.8781873101, Z=2.189921532, AA=0.1302066822, AB=0.8493920167, AC=0.4243635668, AD=0.2193245198, AE=0.8928300194, AF=0.4644798095, AG=6.204269286, AH=2.251709208, AI=2.892795734, AJ=0.52850895, AK=4.503484512, AL=8.864313805, AM=3.574771909, AN=2.79564198, AO=0.58693186, AP=1.85723757, AQ=2.853475363, AR=0.973846418, AS=8.218275087, AT=7.840889754
[152] E="Discounted deaths averted among people age 15 through age 49" | G="feed"
    F,H:AT  =F74   <- as written in F152
        values: F=#, H=-, I=24.26547905, J=9.92892427, K=21.17207448, L=10.13584348, M=12.53972982, N=23.66379244, O=39.7686744, P=58.36785974, Q=32.58359878, R=1.535307357, S=3.840680706, T=2.159983632, U=2.623390036, V=3.933385664, W=5.120867735, X=10.75214683, Y=1.638228576, Z=3.155797763, AA=0.1643389969, AB=1.447811773, AC=0.7023987527, AD=0.4033553639, AE=1.127414751, AF=0.8031767097, AG=6.115220047, AH=2.94303791, AI=6.025351283, AJ=0.7717322392, AK=6.535483016, AL=12.05795743, AM=6.418296623, AN=4.374813736, AO=1.072513011, AP=3.529073712, AQ=4.67045521, AR=1.473858801, AS=9.280515485, AT=9.685609585
[153] E="Discounted deaths averted among people age 50 through age 74" | G="feed"
    F,H:AT  =F87   <- as written in F153
        values: F=#, H=-, I=41.07213173, J=20.09178363, K=30.62939473, L=15.45264307, M=20.05132518, N=36.31231525, O=70.44056329, P=77.97015449, Q=58.38970213, R=2.655016581, S=6.705252955, T=3.76277596, U=4.236489043, V=6.622257105, W=8.265435631, X=20.50196144, Y=2.921849278, Z=4.519412534, AA=0.265322794, AB=1.983826579, AC=1.178125006, AD=0.7134306945, AE=1.453976578, AF=1.332195577, AG=9.322984603, AH=5.407921964, AI=9.009351631, AJ=1.153854228, AK=8.023892687, AL=18.40720974, AM=10.64297833, AN=7.625616764, AO=2.245717034, AP=5.693914563, AQ=5.684009105, AR=2.316939005, AS=11.2031012, AT=15.28840625
[154] E="Children counterfactually vaccinated" | G="feed"
    F,H:AT  =F36   <- as written in F154
        values: F=#, H=-, I=10604.50528, J=6930.175618, K=8170.250521, L=9168.604955, M=9276.806388, N=11059.92383, O=17282.45124, P=18932.73955, Q=11959.4511, R=1989.781289, S=2807.012293, T=2584.168472, U=3200.828214, V=3719.790861, W=3707.293766, X=9302.459267, Y=1289.83182, Z=3452.798506, AA=140.7727459, AB=1673.871484, AC=887.4770741, AD=481.3488609, AE=1483.074091, AF=1099.046789, AG=5531.659693, AH=3193.853268, AI=5996.674629, AJ=1335.666882, AK=5190.583386, AL=7798.719907, AM=6620.435684, AN=4876.425485, AO=1822.154042, AP=4954.557231, AQ=3584.72694, AR=1794.179802, AS=5459.188732, AT=4424.463305
[155] E="People benefiting from consumption increases" | F="#" | G="calc" | H="-"
    I:AT  =I21*$H115   <- as written in I155  fmt #,##0
        values: I=367877.3862, J=367877.3862, K=367877.3862, L=367877.3862, M=367877.3862, N=367877.3862, O=367877.3862, P=367877.3862, Q=367877.3862, R=367877.3862, S=367877.3862, T=367877.3862, U=367877.3862, V=367877.3862, W=367877.3862, X=367877.3862, Y=367877.3862, Z=367877.3862, AA=367877.3862, AB=367877.3862, AC=367877.3862, AD=367877.3862, AE=367877.3862, AF=367877.3862, AG=367877.3862, AH=367877.3862, AI=367877.3862, AJ=367877.3862, AK=367877.3862, AL=367877.3862, AM=367877.3862, AN=367877.3862, AO=367877.3862, AP=367877.3862, AQ=367877.3862, AR=367877.3862, AS=367877.3862, AT=367877.3862
[157] C="Value of individual outcomes"
[158] E="Value assigned to averting a death from vaccine-preventable disease of a person under age 5" | F="UoV" | G="feed"
    H:AT  =H124   <- as written in H158  fmt 0
        values: H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[159] E="Value assigned to averting a death from vaccine-preventable disease of a person age 5-14"
    F:AT  =Inputs!F265   <- as written in F159
        values: F=UoV, G=input, H=133.7, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[160] E="Value assigned to averting a death from vaccine-preventable disease of a person age 15-49"
    F:AT  =Inputs!F266   <- as written in F160
        values: F=UoV, G=input, H=103.58571, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[161] E="Value assigned to averting a death from vaccine-preventable disease of a person age 50-74"
    F:AT  =Inputs!F267   <- as written in F161
        values: F=UoV, G=input, H=42.44, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[162] E="Units of value generated from long-term income increases per infant counterfactually vaccinated" | G="feed"
    F,H:AT  =F140   <- as written in F162
        values: F=UoV, H=-, I=1.252243704, J=0.9258798489, K=1.466480486, L=0.6464682378, M=0.8882689209, N=0.9958422216, O=1.161689395, P=1.409637577, Q=1.733122282, R=0.3537506219, S=0.853803985, T=0.2424633177, U=0.2571324796, V=0.380218806, W=0.4649062602, X=0.3678154905, Y=0.3174512895, Z=0.3127736342, AA=0.5025654822, AB=0.333866261, AC=0.2787242103, AD=0.2018804038, AE=0.301325529, AF=0.1988380609, AG=0.6464682378, AH=0.3208093019, AI=0.1767829294, AJ=0.1490486928, AK=0.3902940467, AL=0.5608119574, AM=0.218753403, AN=0.2548671127, AO=0.1351730468, AP=0.1691594363, AQ=0.3143712245, AR=0.312244452, AS=0.9031418067, AT=0.8681947617
[163] E="Value generated per person benefiting from consumption increases" | F="UoV" | G="calc" | I:AT="-"
    H  =H118*H144   <- as written in H163  fmt 0.00
        values: H=0.006722068212
[165] C="Total value of outcomes"
[166] E="Units of value from under-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AT  =I150*$H158   <- as written in I166  fmt #,##0
        values: I=40147.1939, J=19449.85224, K=36382.61166, L=17965.37184, M=24921.19107, N=33114.67427, O=60430.35084, P=80213.21559, Q=62778.30651, R=2144.039569, S=7303.560433, T=1877.822045, U=2457.56362, V=4277.67435, W=5124.833563, X=10043.29152, Y=1218.634826, Z=3231.024952, AA=213.4378538, AB=1709.940101, AC=750.3932945, AD=287.754337, AE=1338.807519, AF=650.9617715, AG=10838.97973, AH=3042.235666, AI=3072.331027, AJ=578.9269032, AK=6008.168307, AL=13085.78253, AM=4247.614503, AN=3681.564082, AO=725.2147281, AP=2486.40887, AQ=3295.636549, AR=1697.782145, AS=14988.99544, AT=11485.67593
[167] E="Units of value from 5-14 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AT  =I151*$H159   <- as written in I167  fmt #,##0
        values: I=3183.066717, J=1486.976659, K=2712.611216, L=1374.896014, M=1966.591744, N=2823.39183, O=5079.618579, P=6869.699912, Q=4853.733065, R=152.7149856, S=516.5794872, T=166.6392769, U=227.9745905, V=337.245347, W=499.0254783, X=1121.222518, Y=117.4136434, Z=292.7925088, AA=17.40863342, AB=113.5637126, AC=56.73740888, AD=29.3236883, AE=119.3713736, AF=62.10095053, AG=829.5108035, AH=301.0535211, AI=386.7667896, AJ=70.66164661, AK=602.1158793, AL=1185.158756, AM=477.9470043, AN=373.7773328, AO=78.47278968, AP=248.3126632, AQ=381.509656, AR=130.2032661, AS=1098.783379, AT=1048.32696
[168] E="Units of value from 15-49 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AT  =I152*$H160   <- as written in I168  fmt #,##0
        values: I=2513.556876, J=1028.49467, K=2193.124367, L=1049.928543, M=1298.936816, N=2451.230741, O=4119.466374, P=6046.076192, Q=3375.195214, R=159.0359027, S=397.8396379, T=223.7434381, U=271.7457194, V=407.4425467, W=530.4487202, X=1113.768763, Y=169.6970702, Z=326.8955519, AA=17.02317168, AB=149.9726104, AC=72.7584735, AD=41.78185175, AE=116.7840575, AF=83.19762973, AG=633.4494104, AH=304.8566715, AI=624.1402907, AJ=79.94043193, AK=676.9826484, AL=1249.032081, AM=664.8438127, AN=453.1681869, AO=111.0970217, AP=365.5616061, AQ=483.792419, AR=152.6707104, AS=961.3287857, AT=1003.290746
[169] E="Units of value from 50-74 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AT  =I153*$H161   <- as written in I169  fmt #,##0
        values: I=1743.101271, J=852.6952974, K=1299.911512, L=655.810172, M=850.9782404, N=1541.094659, O=2989.497506, P=3309.053357, Q=2478.058958, R=112.6789037, S=284.5709354, T=159.6922117, U=179.796595, V=281.0485915, W=350.7850882, X=870.1032433, Y=124.0032833, Z=191.803868, AA=11.26029938, AB=84.1936, AC=49.99962527, AD=30.27799867, AE=61.70676596, AF=56.5383803, AG=395.6674666, AH=229.5122082, AI=382.3568832, AJ=48.96957344, AK=340.5340056, AL=781.2019815, AM=451.6880004, AN=323.6311755, AO=95.30823091, AP=241.649734, AQ=241.2293464, AR=98.33089137, AS=475.459615, AT=648.8399612
[170] E="Units of value from long-term income increases (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AT  =I154*I162   <- as written in I170  fmt #,##0
        values: I=13279.42497, J=6416.509953, K=11981.51296, L=5927.211889, M=8240.2988, N=11013.93912, O=20076.84033, P=26688.30111, Q=20727.19117, R=703.8863685, S=2396.638281, T=626.5660613, U=823.0368952, V=1414.33444, W=1723.54408, X=3421.588618, Y=409.4587744, Z=1079.944337, AA=70.74752295, AB=558.8492138, AC=247.3613467, AD=97.17490241, AE=446.8880851, AF=218.5323324, AG=3576.042294, AH=1024.617837, AI=1060.109708, AJ=199.0794029, AK=2025.853794, AL=4373.615376, AM=1448.242835, AN=1242.840483, AO=246.3061136, AP=838.1101081, AQ=1126.934997, AR=560.2226891, AS=4930.421574, AT=3841.295864
[171] E="Units of value from consumption increases (before final adjustments)" | F="UoV" | G="calc"
    I:AT  =I155*$H163   <- as written in I171  fmt #,##0
        values: I=2472.896884, J=2472.896884, K=2472.896884, L=2472.896884, M=2472.896884, N=2472.896884, O=2472.896884, P=2472.896884, Q=2472.896884, R=2472.896884, S=2472.896884, T=2472.896884, U=2472.896884, V=2472.896884, W=2472.896884, X=2472.896884, Y=2472.896884, Z=2472.896884, AA=2472.896884, AB=2472.896884, AC=2472.896884, AD=2472.896884, AE=2472.896884, AF=2472.896884, AG=2472.896884, AH=2472.896884, AI=2472.896884, AJ=2472.896884, AK=2472.896884, AL=2472.896884, AM=2472.896884, AN=2472.896884, AO=2472.896884, AP=2472.896884, AQ=2472.896884, AR=2472.896884, AS=2472.896884, AT=2472.896884
[173] C="Initial cost-effectiveness (before final adjustments)"
[174] E="Total spending contributed by grantee" | G="feed"
    F,H:AT  =F11   <- as written in F174
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000, AP=1000000, AQ=1000000, AR=1000000, AS=1000000, AT=1000000
[175] E="Total units of value from all outcomes (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AT  =SUM(I166:I171)   <- as written in I175  fmt #,##0
        values: I=63339.24061, J=31707.42571, K=57042.6686, L=29446.11534, M=39750.89356, N=53417.2275, O=95168.67052, P=125599.2431, Q=96685.3818, R=5745.252614, S=13372.08566, T=5527.359917, U=6433.014303, V=9190.642159, W=10701.53381, X=19042.87155, Y=4512.104481, Z=7595.358102, AA=2802.774365, AB=5089.416122, AC=3650.147033, AD=2959.209662, AE=4556.454685, AF=3544.227948, AG=18746.54659, AH=7375.172788, AI=7998.601582, AJ=3450.474842, AK=12126.55152, AL=23147.68761, AM=9763.23304, AN=8547.878145, AO=3729.295768, AP=6652.939865, AQ=8001.999851, AR=5112.106586, AS=24927.88568, AT=20500.32634
[176] E="Units of value generated per dollar (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AT  =I175/I174   <- as written in I176  fmt #,##0.000
        values: I=0.06333924061, J=0.03170742571, K=0.0570426686, L=0.02944611534, M=0.03975089356, N=0.0534172275, O=0.09516867052, P=0.1255992431, Q=0.0966853818, R=0.005745252614, S=0.01337208566, T=0.005527359917, U=0.006433014303, V=0.009190642159, W=0.01070153381, X=0.01904287155, Y=0.004512104481, Z=0.007595358102, AA=0.002802774365, AB=0.005089416122, AC=0.003650147033, AD=0.002959209662, AE=0.004556454685, AF=0.003544227948, AG=0.01874654659, AH=0.007375172788, AI=0.007998601582, AJ=0.003450474842, AK=0.01212655152, AL=0.02314768761, AM=0.00976323304, AN=0.008547878145, AO=0.003729295768, AP=0.006652939865, AQ=0.008001999851, AR=0.005112106586, AS=0.02492788568, AT=0.02050032634
[177] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" | F="UoV" | G="input"
    H:AT  =Inputs!H274   <- as written in H177  fmt 0.000
        values: H=0.0033545, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[178] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AT  =I176/$H177   <- as written in I178  fmt 0.0
        values: I=18.88187229, J=9.452206202, K=17.00481997, L=8.778093707, M=11.85002044, N=15.92405053, O=28.3704488, P=37.44201611, Q=28.82259109, R=1.712700138, S=3.986312613, T=1.647744796, U=1.917726726, V=2.73979495, W=3.190202359, X=5.676813697, Y=1.345090023, Z=2.264229573, AA=0.8355267149, AB=1.517190676, AC=1.088134456, AD=0.8821611751, AE=1.35831113, AF=1.056559233, AG=5.588477146, AH=2.198590785, AI=2.384439285, AJ=1.028610774, AK=3.615010141, AL=6.900488183, AM=2.910488311, AN=2.548182485, AO=1.11172925, AP=1.98328808, AQ=2.385452333, AR=1.523954862, AS=7.431177724, AT=6.111291203
[180] C="Proportion of impact attributed to different outcomes"
[181] E="Proportion of total units of value attributed to mortality reduction among people under age 5" | F="%" | G="calc" | H="-"
    I:AT  =I166/I$175   <- as written in I181  fmt 0%
        values: I=0.6338439411, J=0.6134163153, K=0.6378139831, L=0.6101100818, M=0.62693411, N=0.6199249908, O=0.6349815598, P=0.6386441004, Q=0.6493050484, R=0.3731845601, S=0.5461796028, T=0.339732182, U=0.3820236523, V=0.4654380267, W=0.4788877606, X=0.5274042571, Y=0.2700812517, Z=0.425394683, AA=0.07615234979, AB=0.3359796213, AC=0.2055789227, AD=0.09724026678, AE=0.2938265848, AF=0.1836681447, AG=0.5781854103, AH=0.4124968667, AI=0.3841085214, AJ=0.1677818068, AK=0.495455637, AL=0.5653170525, AM=0.4350622879, AN=0.430699177, AO=0.1944642563, AP=0.3737308498, AQ=0.4118516133, AR=0.3321100836, AS=0.6012942948, AT=0.5602679555
[182] E="Proportion of total units of value attributed to mortality reduction among 5-14-year-olds" | F="%" | G="calc" | H="-"
    I:AT  =I167/I$175   <- as written in I182  fmt 0%
        values: I=0.05025426081, J=0.04689679548, K=0.04755407281, L=0.04669193197, M=0.04947289403, N=0.05285545435, O=0.05337490323, P=0.05469539263, Q=0.05020131249, R=0.02658107413, S=0.03863118293, T=0.03014807781, U=0.03543822223, V=0.03669442692, W=0.04663121072, X=0.05887885736, Y=0.02602192477, Z=0.03854887484, AA=0.006211214728, AB=0.02231370159, AC=0.01554386943, AD=0.009909297295, AE=0.0261983015, AF=0.01752171458, AG=0.04424872601, AH=0.04081986006, AI=0.04835430114, AJ=0.02047881809, AK=0.04965268802, AL=0.05119987688, AM=0.04895376381, AN=0.04372749897, AO=0.02104225424, AP=0.03732374983, AQ=0.04767678869, AR=0.02546959143, AS=0.04407848277, AT=0.05113708644
[183] E="Proportion of total units of value attributed to mortality reduction among 15-49-year-olds" | F="%" | G="calc" | H="-"
    I:AT  =I168/I$175   <- as written in I183  fmt 0%
        values: I=0.03968403871, J=0.03243702846, K=0.03844708569, L=0.03565592714, M=0.0326769212, N=0.04588839324, O=0.04328595064, P=0.04813783941, Q=0.034909054, R=0.02768127241, S=0.02975150235, T=0.04047925981, U=0.04224236207, V=0.04433232626, W=0.04956754138, X=0.05848743768, Y=0.03760929538, Z=0.04303885972, AA=0.006073686091, AB=0.02946754733, AC=0.0199330254, AD=0.01411926039, AE=0.02563046613, AF=0.02347411931, AG=0.0337901921, AH=0.04133552938, AI=0.07803117636, AJ=0.02316795096, AK=0.05582647692, AL=0.05395925944, AM=0.0680966858, AN=0.05301528394, AO=0.0297903488, AP=0.05494737868, AQ=0.06045893876, AR=0.02986453976, AS=0.03856439323, AT=0.0489402329
[184] E="Proportion of total units of value attributed to mortality reduction among 50-74-year-olds" | F="%" | G="calc" | H="-"
    I:AT  =I169/I$175   <- as written in I184  fmt 0%
        values: I=0.02752008476, J=0.0268926057, K=0.02278840637, L=0.02227153444, M=0.02140777639, N=0.02885014314, O=0.03141262235, P=0.02634612499, Q=0.02563013055, R=0.01961252381, S=0.02128096863, T=0.0288912273, U=0.02794904325, V=0.03057986446, W=0.03277895433, X=0.04569180867, Y=0.02748236081, Z=0.02525277484, AA=0.004017554719, AB=0.01654287997, AC=0.01369797568, AD=0.01023178556, AE=0.01354271473, AF=0.01595224154, AG=0.02110615226, AH=0.03111957031, AI=0.04780296647, AJ=0.01419212592, AK=0.02808168548, AL=0.03374859704, AM=0.04626418304, AN=0.03786099544, AO=0.02555662968, AP=0.03632224835, AQ=0.03014613233, AR=0.01923490634, AS=0.01907340322, AT=0.03165022598
[185] E="Proportion of total units of value attributed to long-term income increases" | F="%" | G="calc" | H="-"
    I:AT  =I170/I$175   <- as written in I185  fmt 0%
        values: I=0.2096555759, J=0.202366159, K=0.2100447481, L=0.2012901132, M=0.2072984545, N=0.206187023, O=0.2109606052, P=0.2124877544, Q=0.2143777144, R=0.1225161739, S=0.1792269615, T=0.1133572032, U=0.1279395407, V=0.153888533, W=0.1610557991, X=0.1796781861, Y=0.09074674048, Z=0.1421847822, AA=0.02524196162, AB=0.1098061547, AC=0.06776750209, AD=0.0328381269, AE=0.0980780269, AF=0.06165865616, AG=0.1907573897, AH=0.1389279772, AI=0.1325368812, AJ=0.0576962337, AK=0.1670593484, AL=0.1889439433, AM=0.1483363994, AN=0.1453975434, AO=0.06604628029, AP=0.1259759032, AQ=0.1408316694, AR=0.109587443, AS=0.1977873951, AT=0.1873773032
[186] E="Proportion of total units of value attributed to consumption increases" | F="%" | G="calc" | H="-"
    I:AT  =I171/I$175   <- as written in I186  fmt 0%
        values: I=0.0390420987, J=0.07799109605, K=0.04335170399, L=0.08398041151, M=0.06220984392, N=0.04629399539, O=0.02598435883, P=0.01968878811, Q=0.02557674012, R=0.4304243956, S=0.1849297818, T=0.4473920499, U=0.3844071794, V=0.2690668227, W=0.2310787338, X=0.1298594531, Y=0.5480584269, Z=0.3255800254, AA=0.8823032331, AB=0.4858900952, AC=0.6774787047, AD=0.8356612631, AE=0.542723906, AF=0.6977251237, AG=0.1319121296, AH=0.3353001963, AI=0.3091661534, AJ=0.7166830645, AK=0.2039241643, AL=0.1068312708, AM=0.2532866801, AN=0.2892995012, AO=0.6631002307, AP=0.3716998701, AQ=0.3090348575, AR=0.4837334359, AS=0.09920203084, AT=0.120627196
[188] C="Cost per life saved (before final adjustments)"
[189] E="Total spending contributed by grantee" | F="$" | G="feed"
    H:AT  =H11   <- as written in H189
        values: H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000, AP=1000000, AQ=1000000, AR=1000000, AS=1000000, AT=1000000
[190] E="Total lives saved (before final adjustments)" | F="#" | G="calc" | H="-"
    I:AT  =SUM(I150:I153)   <- as written in I190  fmt #,##0
        values: I=434.4895628, J=208.4492343, K=385.0519082, L=190.4092773, M=261.6710491, N=365.9444669, O=668.0211567, P=877.7100695, Q=667.2927376, R=23.7754807, S=77.23456497, T=23.32207052, U=29.7048552, V=49.87441567, W=61.20232653, X=126.0321738, Y=15.92090913, Z=37.65826846, AA=2.395851643, AB=18.98986103, AC=8.759737931, AD=3.811360916, AE=14.99058561, AF=8.199397049, AG=114.8789079, AH=36.77184846, AI=44.35555702, AJ=7.433999554, AK=70.74486365, AL=151.8928153, AM=57.17384277, AN=46.46472719, AO=10.14342757, AP=32.4682072, AQ=41.55686247, AR=19.36889267, AS=157.6365811, AT=131.6141922
[191] E="Cost per life saved (before final adjustments)" | F="$" | G="calc" | H="-"
    I:AT  =I189/I190   <- as written in I191  fmt "$"#,##0
        values: I=2301.551259, J=4797.331127, K=2597.052446, L=5251.844942, M=3821.592046, N=2732.655063, O=1496.958577, P=1139.32839, Q=1498.592662, R=42060.13804, S=12947.57082, T=42877.83964, U=33664.53037, V=20050.36022, W=16339.24814, X=7934.481882, Y=62810.48348, Z=26554.59321, AA=417388.1145, AB=52659.67974, AC=114158.6664, AD=262373.4729, AE=66708.53466, AF=121960.1873, AG=8704.818127, AH=27194.71666, AI=22545.08944, AJ=134517.0917, AK=14135.30182, AL=6583.589869, AM=17490.51579, AN=21521.70174, AO=98586.00487, AP=30799.35993, AQ=24063.41433, AR=51629.17761, AS=6343.705206, AT=7597.964802
[193] A="Adjustments"
[195] C="Supplemental grantee-level adjustments"
[196] D="Risk of wastage"
[197] E="Double treatment" | F="%" | G="input"
    H:AT  =Inputs!H280   <- as written in H197  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[198] E="Ineffective goods" | F="%" | G="input"
    H:AT  =Inputs!H281   <- as written in H198  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[199] E="Goods purchased and left in storage until they expire / recipients don't receive cash or it is taken back from them inappropriately" | F="%" | G="input"
    H:AT  =Inputs!H282   <- as written in H199  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[200] D="Quality of monitoring and evaluation"
[201] E="Misappropriation without monitoring results" | F="%" | G="input"
    H:AT  =Inputs!H284   <- as written in H201  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[202] E="False monitoring results" | F="%" | G="input"
    H:AT  =Inputs!H285   <- as written in H202  fmt 0%
        values: H=-0.02, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[203] D="Confidence in funds being used for intended purpose"
[204] E="Change of priorities" | F="%" | G="input"
    H:AT  =Inputs!H287   <- as written in H204  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[205] E="Non-funding bottlenecks" | F="%" | G="input"
    H:AT  =Inputs!H288   <- as written in H205  fmt 0%
        values: H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[206] E="Within-org fungibility" | F="%" | G="input"
    H:AT  =Inputs!H289   <- as written in H206  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[208] D="Total supplemental grantee-level adjustment" | F="%" | G="calc" | I:AT="-"
    H  =SUM(H197:H206)   <- as written in H208  fmt 0%
        values: H=-0.07
[210] C="Supplemental intervention-level adjustments"
[211] D="Adjustments not affecting cost per life saved"
[212] E="Morbidity effects from directly incentivized vaccines and rotavirus"
    F:AT  =Inputs!F292   <- as written in F212
        values: F=%, G=input, H=0.06, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[213] E="Morbidity effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)"
    F:AT  =Inputs!F293   <- as written in F213
        values: F=%, G=input, H=0.007, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[214] E="Inflation"
    F:AT  =Inputs!F294   <- as written in F214
        values: F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[215] E="Treatment costs averted from prevention"
    F:AT  =Inputs!F295   <- as written in F215
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[216] E="Investment of income increases"
    F:AT  =Inputs!F296   <- as written in F216
        values: F=%, G=input, H=0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[217] E="Increased clinic utilization"
    F:AT  =Inputs!F297   <- as written in F217
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[218] D="Adjustments affecting cost per life saved"
[219] E="Lower likelihood of infecting others"
    F:AT  =Inputs!F298   <- as written in F219
        values: F=%, G=input, H=0.06, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[220] E="Herd immunity"
    F:AT  =Inputs!F299   <- as written in F220
        values: F=%, G=input, H=0.125, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[221] E="Mortality effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)"
    F:AT  =Inputs!F300   <- as written in F221
        values: F=%, G=input, H=0.036, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[222] E="Effects during outbreaks"
    F:AT  =Inputs!F301   <- as written in F222
        values: F=%, G=input, H=0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[223] E="Vaccine-derived polio outbreaks"
    F:AT  =Inputs!F302   <- as written in F223
        values: F=%, G=input, H=-0.02, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[224] E="Serotype replacement"
    F:AT  =Inputs!F303   <- as written in F224
        values: F=%, G=input, H=-0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[225] E="Increased timeliness of vaccination"
    F:AT  =Inputs!F304   <- as written in F225
        values: F=%, G=input, H=0.035, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[227] D="Total supplemental intervention-level adjustment" | F="%" | G="calc" | I:AT="-"
    H  =SUM(H212:H226)   <- as written in H227  fmt 0%
        values: H=0.503
[229] C="Leverage and funging adjustment"
[230] E="Adjustment for the possibility of crowding funding into the program (leverage)" | F="%" | G="supp"
    H:AT  =LeverageFunging!H95   <- as written in H230
        values: H=-, I=-0.04030097901, J=-0.05261157372, K=-0.03447732594, L=-0.07495028488, M=-0.0561758475, N=-0.04983894365, O=-0.04371287529, P=-0.03628477835, Q=-0.02977477352, R=-0.08336701462, S=-0.05052929055, T=-0.1125384981, U=-0.1197694032, V=-0.09742506451, W=-0.08338904666, X=-0.1175881005, Y=-0.06881006612, Z=-0.1094261241, AA=-0.0120900607, AB=-0.07916845793, AC=-0.05852545788, AD=-0.039154551, AE=-0.0783490669, AF=-0.07464359914, AG=-0.07102842997, AH=-0.1042415346, AI=-0.1804656111, AJ=-0.09317884623, AK=-0.1030331297, AL=-0.08109867265, AM=-0.1632266063, AN=-0.137322375, AO=-0.1176132623, AP=-0.1792624334, AQ=-0.1078339656, AR=-0.08448198298, AS=-0.05271578772, AT=-0.05195147218
[231] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="supp"
    H:AT  =LeverageFunging!H96   <- as written in H231
        values: H=-, I=-0.09428813187, J=-0.08858988449, K=-0.09365763561, L=-0.08771364624, M=-0.09089868535, N=-0.0932271777, O=-0.09619848225, P=-0.09711952572, Q=-0.09625811697, R=-0.03702881072, S=-0.07294472986, T=-0.03454643894, U=-0.04376114015, V=-0.06063546121, W=-0.06619312744, X=-0.08100153179, Y=-0.01981892456, Z=-0.05236756649, AA=0.0290811684, AB=-0.02891416596, AC=-0.0008847077767, AD=0.02225743733, AE=-0.02059936621, AF=0.002077348037, AG=-0.08070122472, AH=-0.05094550322, AI=-0.05476891978, AJ=0.00485089919, AK=-0.07016584729, AL=-0.08437056021, AM=-0.06294409973, AN=-0.05767541562, AO=-0.002988281881, AP=-0.04562022247, AQ=-0.0547881284, AR=-0.02922968571, AS=-0.08548671979, AT=-0.08235221314
[233] D="Overall adjustment for leverage and funging" | F="%" | G="supp"
    H:AT  =LeverageFunging!H97   <- as written in H233
        values: H=-, I=-0.1345891109, J=-0.1412014582, K=-0.1281349616, L=-0.1626639311, M=-0.1470745329, N=-0.1430661213, O=-0.1399113575, P=-0.1334043041, Q=-0.1260328905, R=-0.1203958253, S=-0.1234740204, T=-0.147084937, U=-0.1635305433, V=-0.1580605257, W=-0.1495821741, X=-0.1985896323, Y=-0.08862899067, Z=-0.1617936906, AA=0.0169911077, AB=-0.1080826239, AC=-0.05941016565, AD=-0.01689711366, AE=-0.09894843311, AF=-0.07256625111, AG=-0.1517296547, AH=-0.1551870378, AI=-0.2352345309, AJ=-0.08832794704, AK=-0.173198977, AL=-0.1654692329, AM=-0.226170706, AN=-0.1949977906, AO=-0.1206015442, AP=-0.2248826559, AQ=-0.162622094, AR=-0.1137116687, AS=-0.1382025075, AT=-0.1343036853
[235] A="Cost-effectiveness (after final adustments)"
[237] C="Cost-effectiveness after all adjustments"
[238] E="Total value generated by grantee spending after adjusting for leverage and funging" | F="UoV" | G="supp"
    H  =LeverageFunging!H92   <- as written in H238  (pattern 1 of 2 in this row)  fmt 0
        values: H=-
    I:AT  =I175*(1+$H208)*(1+$H227)*(1+I233)   <- as written in I238  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=76619.11597, J=38062.2284, K=69517.00078, L=34464.32184, M=47391.44018, N=63983.88191, O=114413.9935, P=152140.7241, Q=118113.0365, R=7063.799115, S=16383.46931, T=6589.69719, U=7521.535917, V=10816.0493, W=12720.97245, X=21331.88941, Y=5747.993736, Z=8898.998002, AA=3984.255872, AB=6345.042204, AC=4799.020096, AD=4066.461235, AE=5738.767509, AF=4594.586907, AG=22227.85164, AH=8709.12848, AI=8550.357317, AJ=4397.030076, AK=14014.58528, AL=27001.74892, AM=10560.4093, AN=9618.277965, AO=4584.103938, AP=7208.136162, AQ=9366.168489, AR=6333.107513, AS=30028.42815, AT=24806.65875
[239] F="$" | G="feed"
    E,H:AT  =E11   <- as written in E239
        values: E=Total spending contributed by grantee, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=1000000, AM=1000000, AN=1000000, AO=1000000, AP=1000000, AQ=1000000, AR=1000000, AS=1000000, AT=1000000
[240] E="Units of value generated per dollar spent by the grantee, after accounting for all adjustments" | F="UoV" | G="calc" | H="-"
    I:AT  =I238/I239   <- as written in I240  fmt #,##0.000
        values: I=0.07661911597, J=0.0380622284, K=0.06951700078, L=0.03446432184, M=0.04739144018, N=0.06398388191, O=0.1144139935, P=0.1521407241, Q=0.1181130365, R=0.007063799115, S=0.01638346931, T=0.00658969719, U=0.007521535917, V=0.0108160493, W=0.01272097245, X=0.02133188941, Y=0.005747993736, Z=0.008898998002, AA=0.003984255872, AB=0.006345042204, AC=0.004799020096, AD=0.004066461235, AE=0.005738767509, AF=0.004594586907, AG=0.02222785164, AH=0.00870912848, AI=0.008550357317, AJ=0.004397030076, AK=0.01401458528, AL=0.02700174892, AM=0.0105604093, AN=0.009618277965, AO=0.004584103938, AP=0.007208136162, AQ=0.009366168489, AR=0.006333107513, AS=0.03002842815, AT=0.02480665875
[241] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program, after all adjustments" | F="xcash" | G="calc" | H="-"
    I:AT  =I240/$H177   <- as written in I241  fmt #,##0.0
        values: I=22.84069637, J=11.3466175, K=20.72350597, L=10.27405629, M=14.12772103, N=19.07404439, O=34.10761469, P=45.35421795, Q=35.21032538, R=2.105768107, S=4.884027219, T=1.964434995, U=2.242222661, V=3.224340229, W=3.792211195, X=6.359185993, Y=1.713517286, Z=2.652853779, AA=1.187734647, AB=1.891501626, AC=1.430621582, AD=1.212240642, AE=1.710766883, AF=1.369678613, AG=6.626278622, AH=2.596252342, AI=2.548921543, AJ=1.310785535, AK=4.17784626, AL=8.049410915, AM=3.148132152, AN=2.867276186, AO=1.366553566, AP=2.148795994, AQ=2.792120581, AR=1.887943811, AS=8.951685244, AT=7.395039127
[243] A="Counterfactual impact"
[245] C="Adjustments affecting program outputs (people counterfactually vaccinated)"
[246] E="Total supplemental grantee-level adjustment" | F="%" | G="feed"
    H:AT  =H208   <- as written in H246  fmt 0%
        values: H=-0.07, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[247] E="Leverage and funging adjustment for counterfactual impact estimates" | F="%" | G="supp"
    H:AT  =LeverageFunging!H100   <- as written in H247
        values: H=-, I=-0.1345891109, J=-0.1412014582, K=-0.1281349616, L=-0.1626639311, M=-0.1470745329, N=-0.1430661213, O=-0.1399113575, P=-0.1334043041, Q=-0.1260328905, R=-0.1203958253, S=-0.1234740204, T=-0.147084937, U=-0.1635305433, V=-0.1580605257, W=-0.1495821741, X=-0.1985896323, Y=-0.08862899067, Z=-0.1617936906, AA=-0.0120900607, AB=-0.1080826239, AC=-0.05941016565, AD=-0.039154551, AE=-0.09894843311, AF=-0.07464359914, AG=-0.1517296547, AH=-0.1551870378, AI=-0.2352345309, AJ=-0.09317884623, AK=-0.173198977, AL=-0.1654692329, AM=-0.226170706, AN=-0.1949977906, AO=-0.1206015442, AP=-0.2248826559, AQ=-0.162622094, AR=-0.1137116687, AS=-0.1382025075, AT=-0.1343036853
[248] D="Overall adjustment for program outputs" | F="%" | G="calc" | H="-"
    I:AT  =((1+$H246)*(1+I247))-1   <- as written in I248  fmt 0%
        values: I=-0.1951678731, J=-0.2013173561, K=-0.1891655142, L=-0.2212774559, M=-0.2067793156, N=-0.2030514929, O=-0.2001175625, P=-0.1940660028, Q=-0.1872105881, R=-0.1819681176, S=-0.184830839, T=-0.2067889914, U=-0.2220834053, V=-0.2169962889, W=-0.2091114219, X=-0.2546883581, Y=-0.1524249613, Z=-0.2204681322, AA=-0.08124375645, AB=-0.1705168402, AC=-0.1252514541, AD=-0.1064137324, AE=-0.1620220428, AF=-0.1394185472, AG=-0.2111085789, AH=-0.2143239452, AI=-0.2887681137, AJ=-0.156656327, AK=-0.2310750486, AL=-0.2238863866, AM=-0.2803387566, AN=-0.2513479453, AO=-0.1821594361, AP=-0.2791408699, AQ=-0.2212385474, AR=-0.1757518519, AS=-0.198528332, AT=-0.1949024274
[250] C="Adjustments affecting program outcomes (lives saved)"
[251] E="Total supplemental grantee-level adjustment" | F="%" | G="feed"
    H:AT  =H208   <- as written in H251  fmt 0%
        values: H=-0.07, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[252] E="Total supplemental intervention-level adjustment affecting lives saved" | F="%" | G="calc" | H="-"
    I:AT  =SUM($H219:$H226,I219:I226)   <- as written in I252  fmt 0%
        values: I=0.236, J=0.236, K=0.236, L=0.236, M=0.236, N=0.236, O=0.236, P=0.236, Q=0.236, R=0.236, S=0.236, T=0.236, U=0.236, V=0.236, W=0.236, X=0.236, Y=0.236, Z=0.236, AA=0.236, AB=0.236, AC=0.236, AD=0.236, AE=0.236, AF=0.236, AG=0.236, AH=0.236, AI=0.236, AJ=0.236, AK=0.236, AL=0.236, AM=0.236, AN=0.236, AO=0.236, AP=0.236, AQ=0.236, AR=0.236, AS=0.236, AT=0.236
[253] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:AT  =LeverageFunging!F100   <- as written in F253
        values: F=%, H=-, I=-0.1345891109, J=-0.1412014582, K=-0.1281349616, L=-0.1626639311, M=-0.1470745329, N=-0.1430661213, O=-0.1399113575, P=-0.1334043041, Q=-0.1260328905, R=-0.1203958253, S=-0.1234740204, T=-0.147084937, U=-0.1635305433, V=-0.1580605257, W=-0.1495821741, X=-0.1985896323, Y=-0.08862899067, Z=-0.1617936906, AA=-0.0120900607, AB=-0.1080826239, AC=-0.05941016565, AD=-0.039154551, AE=-0.09894843311, AF=-0.07464359914, AG=-0.1517296547, AH=-0.1551870378, AI=-0.2352345309, AJ=-0.09317884623, AK=-0.173198977, AL=-0.1654692329, AM=-0.226170706, AN=-0.1949977906, AO=-0.1206015442, AP=-0.2248826559, AQ=-0.162622094, AR=-0.1137116687, AS=-0.1382025075, AT=-0.1343036853
[254] D="Overall adjustment for program outcomes" | F="%" | G="calc" | H="-"
    I:AT  =((1+$H251)*(1+I252)*(1+I253))-1   <- as written in I254  fmt 0%
        values: I=-0.005227491174, J=-0.01282825219, K=0.002191424391, L=-0.03749893555, M=-0.01957923402, N=-0.01497164516, O=-0.01134530727, P=-0.00386557944, Q=0.004607713048, R=0.01108740669, S=0.00754908302, T=-0.01959119341, U=-0.03849508894, V=-0.0322074131, W=-0.02246171749, X=-0.07879481058, Y=0.0476027478, Z=-0.03649861143, AA=0.135582717, AB=0.02524118549, AC=0.08118920278, AD=0.1044726267, AE=0.03574075511, AF=0.06367867566, AG=-0.02493020347, AH=-0.02890439625, AI=-0.1209173886, AJ=0.04237277984, AK=-0.04960876012, AL=-0.04072357379, AM=-0.1104987032, AN=-0.07466606033, AO=0.01085093699, AP=-0.1090181153, AQ=-0.0374508446, AR=0.01877071108, AS=-0.009381018337, AT=-0.004899400207
[256] C="Counterfactual program outputs"
[257] E="Total people vaccinated who wouldn't have been vaccinated otherwise" | F="#" | G="calc" | H="-"
    I:AT  =I36*(1+I$248)   <- as written in I257  fmt #,##0
        values: I=8534.846537, J=5535.010985, K=6624.72088, L=7139.799376, M=7358.554713, N=8814.189785, O=13823.92922, P=15258.53847, Q=9720.515222, R=1627.704534, S=2288.189856, T=2049.79088, U=2489.977384, V=2912.610048, W=2932.056295, X=6933.23119, Y=1093.229255, Z=2691.566469, AA=129.3358393, AB=1388.448208, AC=776.3192801, AD=430.126732, AE=1242.783397, AF=945.8192826, AG=4363.878876, AH=2509.334035, AI=4265.026207, AJ=1126.426214, AK=3991.169078, AL=6052.692687, AM=4764.470976, AN=3650.745959, AO=1490.231489, AP=3571.537815, AQ=2791.647159, AR=1478.849379, AS=4375.385099, AT=3562.124667
[258] E="Cost per person counterfactually vaccinated" | F="$" | G="calc" | H="-"
    I:AT  =I11/I257   <- as written in I258  fmt "$"#,##0
        values: I=117.166723, J=180.6681148, K=150.9497559, L=140.0599579, M=135.8962512, N=113.4534228, O=72.33833332, P=65.53707632, Q=102.8752054, R=614.3621151, S=437.0266731, T=487.8546439, U=401.6100734, V=343.3346666, W=341.0575717, X=144.2328941, Y=914.7212223, Z=371.5308582, AA=7731.808954, AB=720.2285215, AC=1288.129801, AD=2324.896189, AE=804.6454451, AF=1057.284429, AG=229.1539313, AH=398.5121096, AI=234.4651478, AJ=887.7634303, AK=250.5531538, AL=165.2157233, AM=209.8868909, AN=273.9166217, AO=671.0366861, AP=279.9914356, AQ=358.2114584, AR=676.201386, AS=228.5513109, AT=280.7313313
[260] C="Counterfactual program outcomes"
[261] E="Total lives saved that wouldn't have been saved otherwise" | F="#" | G="calc" | H="-"
    I:AT  =I190*(1+I$254)   <- as written in I261  fmt #,##0
        values: I=432.2182724, J=205.7751949, K=385.8957204, L=183.2691321, M=256.5477304, N=360.4656762, O=660.4422514, P=874.3172115, Q=670.3674311, R=24.03908912, S=77.81761511, T=22.86516333, U=28.56136415, V=48.26808976, W=59.82761716, X=116.1014926, Y=16.67878815, Z=36.28379396, AA=2.720687719, AB=19.46918763, AC=9.47093407, AD=4.209543803, AE=15.52636046, AF=8.721523794, AG=112.0149534, AH=35.70898039, AI=38.99219889, AJ=7.74899878, AK=67.23529868, AL=145.707197, AM=50.85620729, AN=42.99538907, AO=10.25349326, AP=28.92858445, AQ=40.00052287, AR=19.73246056, AS=156.1577894, AT=130.9693616
[262] E="Cost per life counterfactually saved" [note] | F="$" | G="calc" | H="-"
    I:AT  =I11/I261   <- as written in I262  fmt "$"#,##0
        values: I=2313.645822, J=4859.672228, K=2591.373646, L=5456.456243, M=3897.910141, N=2774.189239, O=1514.136925, P=1143.749645, Q=1491.719248, R=41598.91396, S=12850.56087, T=43734.6537, U=35012.33326, V=20717.62121, W=16714.68876, X=8613.153696, Y=59956.39436, Z=27560.51369, AA=367554.1272, AB=51363.2114, AC=105586.2065, AD=237555.4328, AE=64406.59435, AF=114658.8628, AG=8927.379515, AH=28004.16, AI=25646.1556, AJ=129048.9299, AK=14873.13985, AL=6863.078972, AM=19663.28307, AN=23258.30796, AO=97527.73754, AP=34567.88568, AQ=24999.67321, AR=50677.91707, AS=6403.779176, AT=7635.373553
```
