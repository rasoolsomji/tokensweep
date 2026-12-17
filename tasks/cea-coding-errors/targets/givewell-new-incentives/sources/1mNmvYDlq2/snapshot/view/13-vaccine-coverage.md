# Vaccine coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AT="Nigeria"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna - cohort 17" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kaduna" | AH="Kogi" | AI="Kwara" | AJ="Lagos" | AK="Nasarawa" | AL="Niger" | AM="Ogun" | AN="Ondo" | AO="Osun" | AP="Oyo" | AQ="Plateau" | AR="Rivers" | AS="Taraba" | AT="Yobe"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)"
    F:AT  ='Main CEA'!F241   <- as written in F4
        values: F=xcash, G=calc, H=-, I=22.84069637, J=11.3466175, K=20.72350597, L=10.27405629, M=14.12772103, N=19.07404439, O=34.10761469, P=45.35421795, Q=35.21032538, R=2.105768107, S=4.884027219, T=1.964434995, U=2.242222661, V=3.224340229, W=3.792211195, X=6.359185993, Y=1.713517286, Z=2.652853779, AA=1.187734647, AB=1.891501626, AC=1.430621582, AD=1.212240642, AE=1.710766883, AF=1.369678613, AG=6.626278622, AH=2.596252342, AI=2.548921543, AJ=1.310785535, AK=4.17784626, AL=8.049410915, AM=3.148132152, AN=2.867276186, AO=1.366553566, AP=2.148795994, AQ=2.792120581, AR=1.887943811, AS=8.951685244, AT=7.395039127
[5] A="Baseline vaccination coverage among the target population according to New Incentives' coverage surveys"
[7] C="Populations targeted by New Incentives' coverage surveys"
[8] E="Number of local government areas (LGAs) within the state" | F="#" | G="input"
    H:AT  =Inputs!H40   <- as written in H8  fmt 0
        values: H=-, I=20, J=11, K=27, L=6, M=44, N=34, O=21, P=23, Q=14, R=17, S=21, T=31, U=21, V=8, W=23, X=27, Y=18, Z=25, AA=12, AB=18, AC=16, AD=17, AE=6, AF=27, AG=23, AH=21, AI=16, AJ=20, AK=13, AL=25, AM=20, AN=18, AO=30, AP=33, AQ=17, AR=23, AS=16, AT=17
[9] E="Number of LGAs surveyed by New Incentives' coverage survey" | F="#" | G="input"
    H:AT  =Inputs!H41   <- as written in H9  fmt 0
        values: H=-, I=20, J=11, K=23, L=6, M=44, N=12, O=16, P=14, Q=1, R=0, S=18, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=18, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=9, AT=0
[10] E="Proportion of LGAs surveyed" | F="%" | G="calc" | H="-"
    I:AT  =I9/I8   <- as written in I10  fmt 0%
        values: I=1, J=1, K=0.8518518519, L=1, M=1, N=0.3529411765, O=0.7619047619, P=0.6086956522, Q=0.07142857143, R=0, S=0.8571428571, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0.7826086957, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0.5625, AT=0
[11] E="Adjustment for higher confidence in coverage survey results" | F="%" | G="input"
    H:AT  =Inputs!H44   <- as written in H11  fmt 0%
        values: H=0.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[12] E="Weight placed on the results of New Incentives' coverage surveys for estimating BCG, Penta, and PCV coverage" | F="%" | G="calc" | H="-"
    I:AT  =IF(I10=0,0,MIN(1,(I10*(1+$H11))))   <- as written in I12  fmt 0%
        values: I=1, J=1, K=1, L=1, M=1, N=0.5294117647, O=1, P=0.9130434783, Q=0.1071428571, R=0, S=1, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=1, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0.84375, AT=0
[13] E="Starting year of New Incentives' coverage surveys" | F="#" | G="input"
    I:AT  =Inputs!I42   <- as written in I13
        values: I=2022, J=2022, K=2021, L=2023, M=2022, N=2021, O=2023, P=2022, Q=2022, R=0, S=2023, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=2023, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=2023, AT=0
[14] E="Ending year of New Incentives' coverage surveys" | F="#" | G="input"
    I:AU  =Inputs!I43   <- as written in I14
        values: I=2022, J=2023, K=2022, L=2023, M=2023, N=2022, O=2023, P=2022, Q=2022, R=0, S=2023, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=2023, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=2023, AT=0, AU=
[15] E="Effective year of baseline measurement" | F="#" | G="calc"
    I:AT  =AVERAGE(I13:I14)*I12+2021*(1-I12)   <- as written in I15  fmt @
        values: I=2022, J=2022.5, K=2021.5, L=2023, M=2022.5, N=2021.264706, O=2023, P=2021.913043, Q=2021.107143, R=2021, S=2023, T=2021, U=2021, V=2021, W=2021, X=2021, Y=2021, Z=2021, AA=2021, AB=2021, AC=2021, AD=2021, AE=2021, AF=2021, AG=2023, AH=2021, AI=2021, AJ=2021, AK=2021, AL=2021, AM=2021, AN=2021, AO=2021, AP=2021, AQ=2021, AR=2021, AS=2022.6875, AT=2021
[17] C="Baseline vaccination coverage found in New Incentives' coverage surveys"
[18] E="Proportion of children reported to have received the BCG vaccine in New Incentives' coverage surveys" | F="%" | G="input"
    H:AT  =Inputs!H47   <- as written in H18  fmt 0
        values: H=-, I=0.5502363, J=0.71897, K=0.607543, L=0.633, M=0.625174, N=0.42517, O=0.389681, P=0.347098, Q=0.2098, R=-, S=0.8916488, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0.771063, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=0.76868, AT=-
[19] E="Proportion of children reported to have received the 1st dose of the Penta vaccine in New Incentives' coverage surveys" | F="%" | G="input"
    H:AT  =Inputs!H48   <- as written in H19  fmt 0
        values: H=-, I=0.492627, J=0.669297, K=0.570422, L=0.5921, M=0.576081, N=0.391148, O=0.323942, P=0.267364, Q=0.1367, R=-, S=0.8639257, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0.737175, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=0.737023, AT=-
[20] E="Proportion of children reported to have received the 2nd dose of the Penta vaccine in New Incentives' coverage surveys" | F="%" | G="input"
    H:AT  =Inputs!H49   <- as written in H20  fmt 0
        values: H=-, I=0.4492416, J=0.627728, K=0.514389, L=0.5041, M=0.495632, N=0.375029, O=0.232988, P=0.256479, Q=0.1248, R=-, S=0.7891816, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0.666353, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=0.670801, AT=-
[21] E="Proportion of children reported to have received the 3rd dose of the Penta vaccine in New Incentives' coverage surveys" | F="%" | G="input"
    H:AT  =Inputs!H50   <- as written in H21  fmt 0
        values: H=-, I=0.3592128, J=0.498994, K=0.394439, L=0.4133, M=0.379575, N=0.298181, O=0.140453, P=0.184736, Q=0.0871, R=-, S=0.696186, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0.575903, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=0.569836, AT=-
[22] E="Proportion of children reported to have received the 1st dose of the measles vaccine in New Incentives' coverage surveys" | F="%" | G="input"
    H:AT  =Inputs!H51   <- as written in H22  fmt 0
        values: H=-, I=0.3507536, J=0.487185, K=0.376109, L=0.3322, M=0.341451, N=0.267725, O=0.216692, P=0.212981, Q=0.1393, R=-, S=0.5973075, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0.534296, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=0.506814, AT=-
[24] C="Baseline vaccination coverage found in coverage surveys, adjusted for self-report bias"
[25] E="Adjustment for self-report bias in New Incentives' coverage surveys" | F="%" | G="input"
    H  =Inputs!H54   <- as written in H25  fmt 0.0%
        values: H=0.006
[26] E="Estimated proportion of children who receive the BCG vaccine according to New Incentives' coverage surveys" | F="%" | G="calc" | H="-"
    I:AT  =IFERROR(I18*(1+$H$25),"-")   <- as written in I26  fmt 0%
        values: I=0.5535377178, J=0.72328382, K=0.611188258, L=0.636798, M=0.628925044, N=0.42772102, O=0.392019086, P=0.349180588, Q=0.2110588, R=-, S=0.8969986928, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0.775689378, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=0.77329208, AT=-
[27] E="Estimated proportion of children who receive the 1st dose of the Penta vaccine according to New Incentives' coverage surveys" | F="%" | G="calc" | H="-"
    I:AT  =IFERROR(I19*(1+$H$25),"-")   <- as written in I27  fmt 0%
        values: I=0.495582762, J=0.673312782, K=0.573844532, L=0.5956526, M=0.579537486, N=0.393494888, O=0.325885652, P=0.268968184, Q=0.1375202, R=-, S=0.8691092542, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0.74159805, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=0.741445138, AT=-
[28] E="Estimated proportion of children who receive the 2nd dose of the Penta vaccine according to New Incentives' coverage surveys" | F="%" | G="calc" | H="-"
    I:AT  =IFERROR(I20*(1+$H$25),"-")   <- as written in I28  fmt 0%
        values: I=0.4519370496, J=0.631494368, K=0.517475334, L=0.5071246, M=0.498605792, N=0.377279174, O=0.234385928, P=0.258017874, Q=0.1255488, R=-, S=0.7939166896, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0.670351118, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=0.674825806, AT=-
[29] E="Estimated proportion of children who receive the 3rd dose of the Penta vaccine according to New Incentives' coverage surveys" | F="%" | G="calc" | H="-"
    I:AT  =IFERROR(I21*(1+$H$25),"-")   <- as written in I29  fmt 0%
        values: I=0.3613680768, J=0.501987964, K=0.396805634, L=0.4157798, M=0.38185245, N=0.299970086, O=0.141295718, P=0.185844416, Q=0.0876226, R=-, S=0.700363116, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0.579358418, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=0.573255016, AT=-
[30] E="Estimated proportion of children who receive the 1st dose of the measles vaccine according to New Incentives' coverage surveys" | F="%" | G="calc" | H="-"
    I:AT  =IFERROR(I22*(1+$H$25),"-")   <- as written in I30  fmt 0%
        values: I=0.3528581216, J=0.49010811, K=0.378365654, L=0.3341932, M=0.343499706, N=0.26933135, O=0.217992152, P=0.214258886, Q=0.1401358, R=-, S=0.600891345, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0.537501776, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=0.509854884, AT=-
[32] A="Baseline vaccination coverage among the target population according to the 2021 MICS survey results"
[34] C="Baseline vaccination coverage found in the 2021 MICS coverage survey"
[35] E="Proportion of children reported to have received the BCG vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AT  =Inputs!H57   <- as written in H35  fmt 0
        values: H=-, I=0.491, J=0.59, K=0.635, L=0.781, M=0.603, N=0.569, O=0.636, P=0.337, Q=0.508, R=0.905, S=0.836, T=0.856, U=0.844, V=0.789, W=0.817, X=0.648, Y=0.931, Z=0.835, AA=0.993, AB=0.923, AC=0.99, AD=0.991, AE=0.952, AF=0.947, AG=0.781, AH=0.923, AI=0.723, AJ=0.944, AK=0.792, AL=0.667, AM=0.723, AN=0.751, AO=0.93, AP=0.825, AQ=0.877, AR=0.903, AS=0.711, AT=0.752
[36] E="Proportion of children reported to have received the 1st dose of the Penta vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AT  =Inputs!H58   <- as written in H36  fmt 0
        values: H=-, I=0.423, J=0.542, K=0.614, L=0.726, M=0.549, N=0.53, O=0.595, P=0.288, Q=0.45, R=0.882, S=0.75, T=0.862, U=0.829, V=0.775, W=0.808, X=0.579, Y=0.931, Z=0.81, AA=0.991, AB=0.922, AC=0.946, AD=0.985, AE=0.905, AF=0.941, AG=0.726, AH=0.862, AI=0.663, AJ=0.924, AK=0.719, AL=0.621, AM=0.667, AN=0.734, AO=0.914, AP=0.756, AQ=0.8, AR=0.896, AS=0.715, AT=0.738
[37] E="Proportion of children reported to have received the 2nd dose of the Penta vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AT  =Inputs!H59   <- as written in H37  fmt 0
        values: H=-, I=0.376, J=0.512, K=0.564, L=0.665, M=0.47, N=0.466, O=0.584, P=0.184, Q=0.353, R=0.86, S=0.666, T=0.823, U=0.754, V=0.76, W=0.745, X=0.453, Y=0.918, Z=0.755, AA=0.99, AB=0.908, AC=0.943, AD=0.967, AE=0.872, AF=0.932, AG=0.665, AH=0.74, AI=0.641, AJ=0.901, AK=0.647, AL=0.497, AM=0.58, AN=0.682, AO=0.882, AP=0.642, AQ=0.779, AR=0.871, AS=0.653, AT=0.712
[38] E="Proportion of children reported to have received the 3rd dose of the Penta vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AT  =Inputs!H60   <- as written in H38  fmt 0
        values: H=-, I=0.313, J=0.38, K=0.488, L=0.603, M=0.424, N=0.412, O=0.551, P=0.115, Q=0.248, R=0.75, S=0.539, T=0.731, U=0.736, V=0.702, W=0.628, X=0.301, Y=0.75, Z=0.699, AA=0.987, AB=0.827, AC=0.849, AD=0.908, AE=0.796, AF=0.888, AG=0.603, AH=0.632, AI=0.551, AJ=0.847, AK=0.54, AL=0.394, AM=0.413, AN=0.626, AO=0.815, AP=0.569, AQ=0.654, AR=0.781, AS=0.524, AT=0.642
[39] E="Proportion of children reported to have received the 1st dose of the PCV vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AT  =Inputs!H61   <- as written in H39  fmt 0
        values: H=-, I=0.415, J=0.522, K=0.606, L=0.72, M=0.544, N=0.518, O=0.596, P=0.218, Q=0.459, R=0.888, S=0.747, T=0.843, U=0.829, V=0.771, W=0.788, X=0.539, Y=0.931, Z=0.792, AA=0.992, AB=0.895, AC=0.956, AD=0.985, AE=0.913, AF=0.935, AG=0.72, AH=0.847, AI=0.636, AJ=0.924, AK=0.709, AL=0.575, AM=0.647, AN=0.721, AO=0.906, AP=0.751, AQ=0.786, AR=0.895, AS=0.708, AT=0.72
[40] E="Proportion of children reported to have received the 2nd dose of the PCV vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AT  =Inputs!H62   <- as written in H40  fmt 0
        values: H=-, I=0.38, J=0.467, K=0.555, L=0.647, M=0.466, N=0.439, O=0.569, P=0.142, Q=0.355, R=0.851, S=0.669, T=0.816, U=0.75, V=0.751, W=0.711, X=0.378, Y=0.918, Z=0.734, AA=0.99, AB=0.855, AC=0.895, AD=0.959, AE=0.872, AF=0.912, AG=0.647, AH=0.719, AI=0.607, AJ=0.886, AK=0.634, AL=0.498, AM=0.566, AN=0.656, AO=0.828, AP=0.626, AQ=0.687, AR=0.853, AS=0.619, AT=0.681
[41] E="Proportion of children reported to have received the 3rd dose of the PCV vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AT  =Inputs!H63   <- as written in H41  fmt 0
        values: H=-, I=0.313, J=0.369, K=0.483, L=0.59, M=0.399, N=0.391, O=0.539, P=0.1, Q=0.268, R=0.665, S=0.538, T=0.705, U=0.736, V=0.665, W=0.563, X=0.305, Y=0.732, Z=0.693, AA=0.987, AB=0.774, AC=0.83, AD=0.906, AE=0.796, AF=0.855, AG=0.59, AH=0.621, AI=0.532, AJ=0.799, AK=0.507, AL=0.396, AM=0.396, AN=0.61, AO=0.689, AP=0.57, AQ=0.61, AR=0.789, AS=0.504, AT=0.631
[42] E="Proportion of children reported to have received the 1st dose of the measles vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AT  =Inputs!H64   <- as written in H42  fmt 0
        values: H=-, I=0.308, J=0.367, K=0.559, L=0.567, M=0.405, N=0.437, O=0.632, P=0.191, Q=0.46, R=0.749, S=0.613, T=0.72, U=0.671, V=0.664, W=0.68, X=0.387, Y=0.796, Z=0.732, AA=0.923, AB=0.798, AC=0.945, AD=0.796, AE=0.895, AF=0.753, AG=0.567, AH=0.723, AI=0.642, AJ=0.863, AK=0.566, AL=0.546, AM=0.56, AN=0.66, AO=0.804, AP=0.611, AQ=0.703, AR=0.846, AS=0.654, AT=0.713
[44] C="Baseline vaccination coverage based on the 2021 MICS survey, adjusted for self-report bias"
[45] E="Proportion of positive responses that came from self-report in the 2021 MICS survey" | F="%" | G="input"
    H:AT  =Inputs!H74   <- as written in H45  fmt 0%
        values: H=0.217176, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[46] E="Adjustment for self-report bias in the 2021 MICS coverage survey" | F="%" | G="calc" | I:AT="-"
    H  =H25*H45   <- as written in H46  fmt 0.0%
        values: H=0.001303056
[47] E="Estimated proportion of children who receive the BCG vaccine" | F="%" | G="calc" | H="-"
    I:AT  =I35*(1+$H$46)   <- as written in I47  fmt 0%
        values: I=0.4916398005, J=0.590768803, K=0.6358274406, L=0.7820176867, M=0.6037857428, N=0.5697414389, O=0.6368287436, P=0.3374391299, Q=0.5086619524, R=0.9061792657, S=0.8370893548, T=0.8571154159, U=0.8450997793, V=0.7900281112, W=0.8180645968, X=0.6488443803, Y=0.9322131451, Z=0.8360880518, AA=0.9942939346, AB=0.9242027207, AC=0.9912900254, AD=0.9922913285, AE=0.9532405093, AF=0.948233994, AG=0.7820176867, AH=0.9242027207, AI=0.7239421095, AJ=0.9452300849, AK=0.7930320204, AL=0.6678691384, AM=0.7239421095, AN=0.7519785951, AO=0.9312118421, AP=0.8260750212, AQ=0.8781427801, AR=0.9041766596, AS=0.7119264728, AT=0.7529798981
[48] E="Estimated proportion of children who receive the 1st dose of the Penta vaccine according to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I36*(1+$H$46)   <- as written in I48  fmt 0%
        values: I=0.4235511927, J=0.5427062564, K=0.6148000764, L=0.7269460187, M=0.5497153777, N=0.5306906197, O=0.5957753183, P=0.2883752801, Q=0.4505863752, R=0.8831492954, S=0.750977292, T=0.8631232343, U=0.8300802334, V=0.7760098684, W=0.8090528692, X=0.5797544694, Y=0.9322131451, Z=0.8110554754, AA=0.9922913285, AB=0.9232014176, AC=0.947232691, AD=0.9862835102, AE=0.9061792657, AF=0.9422261757, AG=0.7269460187, AH=0.8631232343, AI=0.6638639261, AJ=0.9252040237, AK=0.7199368973, AL=0.6218091978, AM=0.6678691384, AN=0.7349564431, AO=0.9151909932, AP=0.7569851103, AQ=0.8010424448, AR=0.8971675382, AS=0.715931685, AT=0.7389616553
[49] E="Estimated proportion of children who receive the 2nd dose of the Penta vaccine according to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I37*(1+$H$46)   <- as written in I49  fmt 0%
        values: I=0.3764899491, J=0.5126671647, K=0.5647349236, L=0.6658665322, M=0.4706124363, N=0.4666072241, O=0.5847609847, P=0.1842397623, Q=0.3534599788, R=0.8611206282, S=0.6668678353, T=0.8240724151, U=0.7549825042, V=0.7609903226, W=0.7459707767, X=0.4535902844, Y=0.9191962054, Z=0.7559838073, AA=0.9912900254, AB=0.9091831748, AC=0.9442287818, AD=0.9682600552, AE=0.8731362648, AF=0.9332144482, AG=0.6658665322, AH=0.7409642614, AI=0.6418352589, AJ=0.9021740535, AK=0.6478430772, AL=0.4976476188, AM=0.5807557725, AN=0.6828886842, AO=0.8831492954, AP=0.642836562, AQ=0.7800150806, AR=0.8721349618, AS=0.6538508956, AT=0.7129277759
[50] E="Estimated proportion of children who receive the 3rd dose of the Penta vaccine according to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I38*(1+$H$46)   <- as written in I50  fmt 0%
        values: I=0.3134078565, J=0.3804951613, K=0.4886358913, L=0.6037857428, M=0.4245524957, N=0.4125368591, O=0.5517179839, P=0.1151498514, Q=0.2483231579, R=0.750977292, S=0.5397023472, T=0.7319525339, U=0.7369590492, V=0.7029147453, W=0.6288183192, X=0.3013922199, Y=0.750977292, Z=0.6999108361, AA=0.9882861163, AB=0.8280776273, AC=0.8501062945, AD=0.9091831748, AE=0.7970372326, AF=0.8891571137, AG=0.6037857428, AH=0.6328235314, AI=0.5517179839, AJ=0.8481036884, AK=0.5407036502, AL=0.3945134041, AM=0.4135381621, AN=0.6268157131, AO=0.8160619906, AP=0.5697414389, AQ=0.6548521986, AR=0.7820176867, AS=0.5246828013, AT=0.642836562
[51] E="Estimated proportion of children who receive the 1st dose of the PCV vaccine according to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I39*(1+$H$46)   <- as written in I51  fmt 0%
        values: I=0.4155407682, J=0.5226801952, K=0.6067896519, L=0.7209382003, M=0.5447088625, N=0.518674983, O=0.5967766214, P=0.2182840662, Q=0.4595981027, R=0.8891571137, S=0.7479733828, T=0.8440984762, U=0.8300802334, V=0.7720046562, W=0.7890268081, X=0.5397023472, Y=0.9322131451, Z=0.7930320204, AA=0.9932926316, AB=0.8961662351, AC=0.9572457215, AD=0.9862835102, AE=0.9141896901, AF=0.9362183574, AG=0.7209382003, AH=0.8481036884, AI=0.6368287436, AJ=0.9252040237, AK=0.7099238667, AL=0.5757492572, AM=0.6478430772, AN=0.7219395034, AO=0.9071805687, AP=0.7519785951, AQ=0.787024202, AR=0.8961662351, AS=0.7089225636, AT=0.7209382003
[52] E="Estimated proportion of children who receive the 2nd dose of the PCV vaccine according to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I40*(1+$H$46)   <- as written in I52  fmt 0%
        values: I=0.3804951613, J=0.4676085272, K=0.5557231961, L=0.6478430772, M=0.4666072241, N=0.4395720416, O=0.5697414389, P=0.142185034, Q=0.3554625849, R=0.8521089007, S=0.6698717445, T=0.8170632937, U=0.750977292, V=0.7519785951, W=0.7119264728, X=0.3784925552, Y=0.9191962054, Z=0.7349564431, AA=0.9912900254, AB=0.8561141129, AC=0.8961662351, AD=0.9602496307, AE=0.8731362648, AF=0.9131883871, AG=0.6478430772, AH=0.7199368973, AI=0.607790955, AJ=0.8871545076, AK=0.6348261375, AL=0.4986489219, AM=0.5667375297, AN=0.6568548047, AO=0.8290789304, AP=0.6268157131, AQ=0.6878951995, AR=0.8541115068, AS=0.6198065917, AT=0.6818873811
[53] E="Estimated proportion of children who receive the 3rd dose of the PCV vaccine according to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I41*(1+$H$46)   <- as written in I53  fmt 0%
        values: I=0.3134078565, J=0.3694808277, K=0.483629376, L=0.590768803, M=0.3995199193, N=0.3915094949, O=0.5397023472, P=0.1001303056, Q=0.268349219, R=0.6658665322, S=0.5387010441, T=0.7059186545, U=0.7369590492, V=0.6658665322, W=0.5637336205, X=0.3053974321, Y=0.732953837, Z=0.6939030178, AA=0.9882861163, AB=0.7750085653, AC=0.8310815365, AD=0.9071805687, AE=0.7970372326, AF=0.8561141129, AG=0.590768803, AH=0.6218091978, AI=0.5326932258, AJ=0.8000411417, AK=0.5076606494, AL=0.3965160102, AM=0.3965160102, AN=0.6107948642, AO=0.6898978056, AP=0.5707427419, AQ=0.6107948642, AR=0.7900281112, AS=0.5046567402, AT=0.6318222283
[54] E="Estimated proportion of children who receive the 1st dose of the measles vaccine according to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I42*(1+$H$46)   <- as written in I54  fmt 0%
        values: I=0.3084013412, J=0.3674782216, K=0.5597284083, L=0.5677388328, M=0.4055277377, N=0.4375694355, O=0.6328235314, P=0.1912488837, Q=0.4605994058, R=0.7499759889, S=0.6137987733, T=0.7209382003, U=0.6718743506, V=0.6648652292, W=0.6808860781, X=0.3875042827, Y=0.7970372326, Z=0.732953837, AA=0.9242027207, AB=0.7990398387, AC=0.9462313879, AD=0.7970372326, AE=0.8961662351, AF=0.7539812012, AG=0.5677388328, AH=0.7239421095, AI=0.642836562, AJ=0.8641245373, AK=0.5667375297, AL=0.5467114686, AM=0.5607297114, AN=0.660860017, AO=0.805047657, AP=0.6117961672, AQ=0.7039160484, AR=0.8471023854, AS=0.6548521986, AT=0.7139290789
[56] A="Baseline vaccination coverage among the target population according to the 2017 MICS survey results"
[58] C="Baseline vaccination coverage found in the 2017 MICS coverage survey"
[59] E="Proportion of children reported to have received the BCG vaccine in the 2017 MICS survey" | F="%" | G="input"
    H:AT  =Inputs!H70   <- as written in H59
        values: H=-, I=0.412, J=0.544, K=0.256, L=0.514, M=0.337, N=0.285, O=0.226, P=0.163, Q=0.19, R=0.871, S=0.674, T=0.824, U=0.885, V=0.659, W=0.664, X=0.806, Y=0.882, Z=0.809, AA=0.825, AB=0.967, AC=0.865, AD=0.932, AE=0.875, AF=0.956, AG=0.514, AH=0.733, AI=0.721, AJ=0.929, AK=0.638, AL=0.381, AM=0.8, AN=0.831, AO=0.875, AP=0.771, AQ=0.801, AR=0.82, AS=0.397, AT=0.163
[60] E="Proportion of children reported to have received the 1st dose of the Penta vaccine in the 2017 MICS survey" | F="%" | G="input"
    H:AT  =Inputs!H67   <- as written in H60
        values: H=-, I=0.353, J=0.447, K=0.195, L=0.437, M=0.279, N=0.282, O=0.202, P=0.094, Q=0.147, R=0.816, S=0.566, T=0.802, U=0.895, V=0.612, W=0.683, X=0.729, Y=0.835, Z=0.757, AA=0.797, AB=0.886, AC=0.871, AD=0.849, AE=0.877, AF=0.881, AG=0.437, AH=0.637, AI=0.708, AJ=0.936, AK=0.564, AL=0.363, AM=0.711, AN=0.764, AO=0.831, AP=0.691, AQ=0.699, AR=0.82, AS=0.359, AT=0.175
[61] E="Proportion of children reported to have received the 2nd dose of the Penta vaccine in the 2017 MICS survey" | F="%" | G="input"
    H:AT  =Inputs!H68   <- as written in H61
        values: H=-, I=0.252, J=0.291, K=0.09, L=0.325, M=0.209, N=0.183, O=0.167, P=0.052, Q=0.095, R=0.686, S=0.503, T=0.734, U=0.824, V=0.503, W=0.595, X=0.639, Y=0.769, Z=0.637, AA=0.662, AB=0.861, AC=0.801, AD=0.786, AE=0.719, AF=0.717, AG=0.325, AH=0.476, AI=0.613, AJ=0.856, AK=0.447, AL=0.306, AM=0.589, AN=0.714, AO=0.657, AP=0.649, AQ=0.571, AR=0.728, AS=0.2, AT=0.113
[62] E="Proportion of children reported to have received the 3rd dose of the Penta vaccine in the 2017 MICS survey" | F="%" | G="input"
    H:AT  =Inputs!H69   <- as written in H62
        values: H=-, I=0.185, J=0.25, K=0.071, L=0.295, M=0.159, N=0.121, O=0.113, P=0.029, Q=0.089, R=0.548, S=0.379, T=0.684, U=0.762, V=0.426, W=0.574, X=0.477, Y=0.695, Z=0.572, AA=0.544, AB=0.745, AC=0.722, AD=0.738, AE=0.657, AF=0.656, AG=0.295, AH=0.384, AI=0.491, AJ=0.802, AK=0.349, AL=0.2, AM=0.521, AN=0.662, AO=0.6, AP=0.541, AQ=0.452, AR=0.66, AS=0.164, AT=0.087
[63] E="Proportion of children reported to have received the 1st dose of the measles vaccine in the 2017 MICS survey" | F="%" | G="input"
    H:AT  =Inputs!H71   <- as written in H63  fmt 0
        values: H=-, I=0.222, J=0.324, K=0.104, L=0.431, M=0.241, N=0.211, O=0.255, P=0.098, Q=0.162, R=0.704, S=0.488, T=0.637, U=0.75, V=0.516, W=0.536, X=0.581, Y=0.737, Z=0.637, AA=0.576, AB=0.861, AC=0.801, AD=0.812, AE=0.763, AF=0.746, AG=0.431, AH=0.65, AI=0.669, AJ=0.88, AK=0.497, AL=0.312, AM=0.587, AN=0.722, AO=0.67, AP=0.531, AQ=0.653, AR=0.707, AS=0.292, AT=0.147
[65] C="Baseline vaccination coverage based on the 2017 MICS survey, adjusted for self-report bias"
[66] E="Proportion of positive responses that came from self-report in the 2017 MICS survey" | F="%" | G="input"
    H:AT  =Inputs!H75   <- as written in H66  fmt 0%
        values: H=0.4415068, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[67] E="Adjustment for self-report bias in the 2017 MICS coverage survey" | F="%" | G="calc" | I:AT="-"
    H  =H25*H66   <- as written in H67  fmt 0.0%
        values: H=0.0026490408
[68] E="Estimated proportion of children who receive the BCG vaccine according to the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I59*(1+$H$67)   <- as written in I68  fmt 0%
        values: I=0.4130914048, J=0.5454410782, K=0.2566781544, L=0.515361607, M=0.3378927267, N=0.2857549766, O=0.2265986832, P=0.1634317937, Q=0.1905033178, R=0.8733073145, S=0.6757854535, T=0.8261828096, U=0.8873444011, V=0.6607457179, W=0.6657589631, X=0.8081351269, Y=0.884336454, Z=0.811143074, AA=0.8271854587, AB=0.9695616225, AC=0.8672914203, AD=0.934468906, AE=0.8773179107, AF=0.958532483, AG=0.515361607, AH=0.7349417469, AI=0.7229099584, AJ=0.9314609589, AK=0.639690088, AL=0.3820092845, AM=0.8021192326, AN=0.8332013529, AO=0.8773179107, AP=0.7730424105, AQ=0.8031218817, AR=0.8221722135, AS=0.3980516692, AT=0.1634317937
[69] E="Estimated proportion of children who receive the 1st dose of the Penta vaccine according to the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I60*(1+$H$67)   <- as written in I69  fmt 0%
        values: I=0.3539351114, J=0.4481841212, K=0.195516563, L=0.4381576308, M=0.2797390824, N=0.2827470295, O=0.2025351062, P=0.09424900984, Q=0.147389409, R=0.8181616173, S=0.5674993571, T=0.8041245307, U=0.8973708915, V=0.613621213, W=0.6848092949, X=0.7309311507, Y=0.8372119491, Z=0.7590053239, AA=0.7991112855, AB=0.8883470501, AC=0.8733073145, AD=0.8512490356, AE=0.8793232088, AF=0.8833338049, AG=0.4381576308, AH=0.638687439, AI=0.7098755209, AJ=0.9384795022, AK=0.565494059, AL=0.3639616018, AM=0.712883468, AN=0.7660238672, AO=0.8332013529, AP=0.6928304872, AQ=0.7008516795, AR=0.8221722135, AS=0.3599510056, AT=0.1754635821
[70] E="Estimated proportion of children who receive the 2nd dose of the Penta vaccine according to the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I61*(1+$H$67)   <- as written in I70  fmt 0%
        values: I=0.2526675583, J=0.2917708709, K=0.09023841367, L=0.3258609383, M=0.2095536495, N=0.1834847745, O=0.1674423898, P=0.05213775012, Q=0.09525165888, R=0.687817242, S=0.5043324675, T=0.7359443959, U=0.8261828096, V=0.5043324675, W=0.5965761793, X=0.6406927371, Y=0.7710371124, Z=0.638687439, AA=0.663753665, AB=0.8632808241, AC=0.8031218817, AD=0.7880821461, AE=0.7209046603, AF=0.7188993623, AG=0.3258609383, AH=0.4772609434, AI=0.614623862, AJ=0.8582675789, AK=0.4481841212, AL=0.3068106065, AM=0.590560285, AN=0.7158914151, AO=0.6587404198, AP=0.6507192275, AQ=0.5725126023, AR=0.7299285017, AS=0.2005298082, AT=0.1132993416
[71] E="Estimated proportion of children who receive the 3rd dose of the Penta vaccine according to the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I62*(1+$H$67)   <- as written in I71  fmt 0%
        values: I=0.1854900725, J=0.2506622602, K=0.0711880819, L=0.295781467, M=0.1594211975, N=0.1213205339, O=0.1132993416, P=0.02907682218, Q=0.08923576463, R=0.5494516744, S=0.3800039865, T=0.6858119439, U=0.7640185691, V=0.4271284914, W=0.5755205494, X=0.4782635925, Y=0.6968410834, Z=0.5735152513, AA=0.5454410782, AB=0.7469735354, AC=0.7239126075, AD=0.7399549921, AE=0.6587404198, AF=0.6577377708, AG=0.295781467, AH=0.3850172317, AI=0.492300679, AJ=0.8041245307, AK=0.3499245152, AL=0.2005298082, AM=0.5223801503, AN=0.663753665, AO=0.6015894245, AP=0.5424331311, AQ=0.4531973664, AR=0.6617483669, AS=0.1644344427, AT=0.08723046655
[72] E="Estimated proportion of children who receive the 1st dose of the measles vaccine according to the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I63*(1+$H$67)   <- as written in I72  fmt 0%
        values: I=0.2225880871, J=0.3248582892, K=0.1042755002, L=0.4321417366, M=0.2416384188, N=0.2115589476, O=0.2556755054, P=0.098259606, Q=0.1624291446, R=0.7058649247, S=0.4892927319, T=0.638687439, U=0.7519867806, V=0.5173669051, W=0.5374198859, X=0.5825390927, Y=0.7389523431, Z=0.638687439, AA=0.5775258475, AB=0.8632808241, AC=0.8031218817, AD=0.8141510211, AE=0.7650212181, AF=0.7479761844, AG=0.4321417366, AH=0.6517218765, AI=0.6707722083, AJ=0.8823311559, AK=0.4983165733, AL=0.3128265007, AM=0.5885549869, AN=0.7239126075, AO=0.6717748573, AP=0.5324066407, AQ=0.6547298236, AR=0.7088728718, AS=0.2927735199, AT=0.147389409
[74] C="Ratio of 2017 MICS coverage results to 2021 MICS coverage results"
[75] E="Ratio of BCG vaccine coverage from the 2017 MICS survey to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I68/I47   <- as written in I75  fmt 0%
        values: I=0.8402318209, J=0.9232733269, K=0.4036915334, L=0.6590152828, M=0.5596235598, N=0.5015520324, O=0.3558235797, P=0.4843297033, Q=0.3745185124, R=0.9637246708, S=0.8073038435, T=0.9639108039, U=1.049987733, V=0.8363572239, W=0.8138219961, X=1.245499154, Y=0.9486419051, Z=0.9701646523, AA=0.83193252, AB=1.049078953, AC=0.8749118805, AD=0.9417283808, AE=0.9203531555, AF=1.010860704, AG=0.6590152828, AH=0.7952170346, AI=0.998574263, AJ=0.985433043, AK=0.8066384101, AL=0.5719822381, AM=1.107988087, AN=1.108012061, AO=0.9421249506, AP=0.9358017016, AQ=0.9145686782, AR=0.9093048408, AS=0.5591190725, AT=0.2170466888
[76] E="Ratio of 1st dose Penta vaccine coverage from the 2017 MICS survey to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I69/I48   <- as written in I76  fmt 0%
        values: I=0.8356371497, J=0.8258318676, K=0.318016491, L=0.6027375068, M=0.5088798562, N=0.5327907052, O=0.3399521598, P=0.3268276317, Q=0.3271057828, R=0.9264137123, S=0.7556811146, T=0.9316450986, U=1.081065246, V=0.79073893, W=0.846433306, X=1.260759838, Y=0.8980906925, Z=0.9358241784, AA=0.8053192269, AB=0.9622461937, AC=0.9219564769, AD=0.8630875675, AE=0.9703634171, AF=0.9374965669, AG=0.6027375068, AH=0.7399724786, AI=1.069308774, AJ=1.014348704, AK=0.7854772566, AL=0.5853268223, AM=1.067399925, AN=1.042271109, AO=0.9104125359, AP=0.9152498216, AQ=0.8749245237, AR=0.9164087848, AS=0.5027728388, AT=0.2374461258
[77] E="Ratio of 2nd dose Penta vaccine coverage from the 2017 MICS survey to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I70/I49   <- as written in I77  fmt 0%
        values: I=0.6711136882, J=0.5691233825, K=0.1597889734, L=0.4893787606, M=0.4452786058, N=0.3932317482, O=0.2863432996, P=0.2829885876, Q=0.2694835755, R=0.798746679, S=0.7562704944, T=0.8930579188, U=1.094307226, V=0.6627317754, W=0.7997313003, X=1.412492196, Y=0.8388166834, Z=0.8448427504, AA=0.6695857398, AB=0.9495125383, AC=0.8505585692, AD=0.8139157883, AE=0.8256496602, AF=0.7703474412, AG=0.4893787606, AH=0.6441079122, AI=0.9576037675, AJ=0.95133259, AK=0.6918096943, AL=0.6165218015, AM=1.016882333, AN=1.048328127, AO=0.7458992757, AP=1.012262317, AQ=0.733976325, AR=0.8369444337, AS=0.3066904236, AT=0.1589212055
[78] E="Ratio of 3rd dose Penta vaccine coverage from the 2017 MICS survey to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I71/I50   <- as written in I78  fmt 0%
        values: I=0.5918488279, J=0.6587791008, K=0.1456873782, L=0.4898781904, M=0.3755040874, N=0.2940841073, O=0.2053573473, P=0.2525128936, Q=0.359353374, R=0.7316488531, S=0.7040991918, T=0.9369623194, U=1.036717807, V=0.6076533381, W=0.9152413851, X=1.586847838, Y=0.9279123228, Z=0.8194118761, AA=0.5519060414, AB=0.9020573806, AC=0.8515554021, AD=0.81386789, AE=0.8264863834, AF=0.7397317759, AG=0.4898781904, AH=0.608411686, AI=0.8923049337, AJ=0.9481441263, AK=0.6471650692, AL=0.5082965651, AM=1.263196962, AN=1.058929525, AO=0.7371859385, AP=0.9520689458, AQ=0.6920605404, AR=0.8462063942, AS=0.3133978134, AT=0.1356961811
[79] E="Ratio of measles vaccine coverage from the 2017 MICS survey to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I72/I54   <- as written in I79  fmt 0%
        values: I=0.7217481161, J=0.8840205219, K=0.1862966015, L=0.7611629004, M=0.5958616301, N=0.4834865748, O=0.4040233852, P=0.5137787165, Q=0.3526473169, R=0.9411833647, S=0.7971549524, T=0.8859114952, U=1.11923722, V=0.7781530487, W=0.7892948662, X=1.503310076, Y=0.9271239948, Z=0.8713883559, AA=0.6248908757, AB=1.080397725, AC=0.8487584453, AD=1.021471755, AE=0.853659944, AF=0.9920355883, AG=0.7611629004, AH=0.9002403203, AI=1.043456841, AJ=1.021069438, AK=0.879272233, AL=0.5721967047, AM=1.04962333, AN=1.095409904, AO=0.8344535277, AP=0.870235332, AQ=0.9301248709, AR=0.8368207717, AS=0.4470833579, AT=0.20644825
[80] E="Average ratio across vaccine doses" | F="%" | G="calc" | H="-"
    I:AT  =AVERAGE(I75:I79)   <- as written in I80  fmt 0%
        values: I=0.7321159206, J=0.7722056399, K=0.2426961955, L=0.6004345282, M=0.4970295479, N=0.4410290336, O=0.3182999543, P=0.3720875065, Q=0.3366217123, R=0.872343456, S=0.7641019193, T=0.9222975272, U=1.076263046, V=0.7351268632, W=0.8329045708, X=1.401781821, Y=0.9081171197, Z=0.8883263626, AA=0.6967268808, AB=0.9886585581, AC=0.8695481548, AD=0.8908142764, AE=0.8793025121, AF=0.8900944153, AG=0.6004345282, AH=0.7375898863, AI=0.9922497158, AJ=0.9840655803, AK=0.7620725327, AL=0.5708648263, AM=1.101018127, AN=1.070590145, AO=0.8340152457, AP=0.9371236235, AQ=0.8291309876, AR=0.8691370451, AS=0.4258127013, AT=0.1911116903
[82] C="Extrapolated 2017 vaccination coverage for the PCV vaccine"
[83] E="Extrapolated proportion of children who receive the 1st dose of the PCV vaccine based on the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I51*I$80   <- as written in I83  fmt 0%
        values: I=0.3042240121, J=0.4036165946, K=0.14726554, L=0.4328761881, M=0.2707363996, N=0.2287507265, O=0.1899539713, P=0.08122077391, Q=0.1547107003, R=0.7756503895, S=0.5715278974, T=0.7785099373, U=0.8933846806, V=0.5675213613, W=0.6571840349, X=0.7565449388, Y=0.8465587163, Z=0.7044712501, AA=0.6920536769, AB=0.8860024179, AC=0.8323712508, AD=0.8785954314, AE=0.803849291, AF=0.8333227314, AG=0.4328761881, AH=0.6255527031, AI=0.6318931399, AJ=0.9104614345, AK=0.5410134791, AL=0.3286749997, AM=0.7132869718, AN=0.7729013176, AO=0.7566024249, AP=0.7046969058, AQ=0.6525461539, AR=0.7788912735, AS=0.3018682318, AT=0.137779718
[84] E="Extrapolated proportion of children who receive the 2nd dose of the PCV vaccine based on the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I52*I$80   <- as written in I84  fmt 0%
        values: I=0.2785665653, J=0.361089942, K=0.1348719054, L=0.3889873524, M=0.2319175776, N=0.1938640327, O=0.181348674, P=0.05290527475, Q=0.119656424, R=0.7433316233, S=0.5118502857, T=0.7535754553, U=0.8082491079, V=0.5527996658, W=0.5929668132, X=0.530563983, Y=0.8347378105, Z=0.6528811838, AA=0.6906584074, AB=0.8464045444, AC=0.7792596961, AD=0.8554040799, AE=0.767750911, AF=0.8128238834, AG=0.3889873524, AH=0.5310181742, AI=0.6030804024, AJ=0.8730182153, AK=0.4837835624, AL=0.2846611302, AM=0.6239882937, AN=0.7032222807, AO=0.6914644678, AP=0.5874038123, AQ=0.5703552261, AR=0.7423399511, AS=0.2639215191, AT=0.13031665
[85] E="Extrapolated proportion of children who receive the 3rd dose of the PCV vaccine based on the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =I53*I$80   <- as written in I85  fmt 0%
        values: I=0.2294508814, J=0.285315179, K=0.1173750096, L=0.3547179875, M=0.1985732049, N=0.1726670542, O=0.1717872325, P=0.03725723574, Q=0.09033217361, R=0.580864312, S=0.4116225018, T=0.6510670294, U=0.7931617912, V=0.4894963752, W=0.4695363092, X=0.4281005683, Y=0.6656079273, Z=0.6164123438, AA=0.6885655031, AB=0.7662188508, AC=0.7226654165, AD=0.8081294019, AE=0.7008368408, AF=0.7620223907, AG=0.3547179875, AH=0.4586401755, AI=0.5285647019, AJ=0.7872929504, AK=0.3868742368, AL=0.2263570433, AM=0.436571315, AN=0.6539109622, AO=0.5753852878, AP=0.5348565064, AQ=0.506428949, AR=0.6866426981, AS=0.2148892498, AT=0.120748614
[87] A="Estimated baseline vaccination coverage among target populations for New Incentives program"
[89] C="Weighting of coverage estimates from different sources for the BCG, Penta, and PCV vaccines"
[90] E="Weight placed on the results of New Incentives' coverage surveys for estimating BCG, Penta, and PCV coverage" | F="%" | G="feed"
    H:AT  =H12   <- as written in H90
        values: H=-, I=1, J=1, K=1, L=1, M=1, N=0.5294117647, O=1, P=0.9130434783, Q=0.1071428571, R=0, S=1, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=1, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0.84375, AT=0
[91] E="Weight placed on the results of the 2021 MICS survey for estimating BCG, Penta, and PCV coverage" | F="%" | G="calc" | H="-"
    I:AT  =1-I90   <- as written in I91  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0.4705882353, O=0, P=0.08695652174, Q=0.8928571429, R=1, S=0, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=0, AH=1, AI=1, AJ=1, AK=1, AL=1, AM=1, AN=1, AO=1, AP=1, AQ=1, AR=1, AS=0.15625, AT=1
[93] C="Estimated baseline coverage for the BCG and Penta vaccines"
[94] E="Baseline proportion of children in the target population who receive the BCG vaccine" | F="%" | G="calc" | H="-"
    I:Q,S:AT  =IF(I26="-",I47,(I26*I90)+(I47*I91))   <- as written in I94  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.5535377178, J=0.72328382, K=0.611188258, L=0.636798, M=0.628925044, N=0.4945541583, O=0.392019086, P=0.3481595916, Q=0.4767759004, S=0.8969986928, T=0.8571154159, U=0.8450997793, V=0.7900281112, W=0.8180645968, X=0.6488443803, Y=0.9322131451, Z=0.8360880518, AA=0.9942939346, AB=0.9242027207, AC=0.9912900254, AD=0.9922913285, AE=0.9532405093, AF=0.948233994, AG=0.775689378, AH=0.9242027207, AI=0.7239421095, AJ=0.9452300849, AK=0.7930320204, AL=0.6678691384, AM=0.7239421095, AN=0.7519785951, AO=0.9312118421, AP=0.8260750212, AQ=0.8781427801, AR=0.9041766596, AS=0.7637037039, AT=0.7529798981
    R  =IF(R26="-",R47,(R26*R$90)+(R47*R$91))   <- as written in R94  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.9061792657
[95] E="Baseline proportion of children in the target population who receive the 1st dose of the Penta vaccine" | F="%" | G="calc" | H="-"
    I:AT  =IF(I27="-",I48,(I27*I$90)+(I48*I$91))   <- as written in I95  fmt 0%
        values: I=0.495582762, J=0.673312782, K=0.573844532, L=0.5956526, M=0.579537486, N=0.4580575853, O=0.325885652, P=0.2706557576, Q=0.4170435707, R=0.8831492954, S=0.8691092542, T=0.8631232343, U=0.8300802334, V=0.7760098684, W=0.8090528692, X=0.5797544694, Y=0.9322131451, Z=0.8110554754, AA=0.9922913285, AB=0.9232014176, AC=0.947232691, AD=0.9862835102, AE=0.9061792657, AF=0.9422261757, AG=0.74159805, AH=0.8631232343, AI=0.6638639261, AJ=0.9252040237, AK=0.7199368973, AL=0.6218091978, AM=0.6678691384, AN=0.7349564431, AO=0.9151909932, AP=0.7569851103, AQ=0.8010424448, AR=0.8971675382, AS=0.737458661, AT=0.7389616553
[96] E="Baseline proportion of children in the target population who receive the 2nd dose of the Penta vaccine" | F="%" | G="calc" | H="-"
    I:AT  =IF(I28="-",I49,(I28*I$90)+(I49*I$91))   <- as written in I96  fmt 0%
        values: I=0.4519370496, J=0.631494368, K=0.517475334, L=0.5071246, M=0.498605792, N=0.4193159035, O=0.234385928, P=0.251602386, Q=0.3290409239, R=0.8611206282, S=0.7939166896, T=0.8240724151, U=0.7549825042, V=0.7609903226, W=0.7459707767, X=0.4535902844, Y=0.9191962054, Z=0.7559838073, AA=0.9912900254, AB=0.9091831748, AC=0.9442287818, AD=0.9682600552, AE=0.8731362648, AF=0.9332144482, AG=0.670351118, AH=0.7409642614, AI=0.6418352589, AJ=0.9021740535, AK=0.6478430772, AL=0.4976476188, AM=0.5807557725, AN=0.6828886842, AO=0.8831492954, AP=0.642836562, AQ=0.7800150806, AR=0.8721349618, AS=0.6715484762, AT=0.7129277759
[97] E="Baseline proportion of children in the target population who receive the 3rd dose of the Penta vaccine" | F="%" | G="calc" | H="-"
    I:AT  =IF(I29="-",I50,(I29*I$90)+(I50*I$91))   <- as written in I97  fmt 0%
        values: I=0.3613680768, J=0.501987964, K=0.396805634, L=0.4157798, M=0.38185245, N=0.3529426851, O=0.141295718, P=0.1796970626, Q=0.231105241, R=0.750977292, S=0.700363116, T=0.7319525339, U=0.7369590492, V=0.7029147453, W=0.6288183192, X=0.3013922199, Y=0.750977292, Z=0.6999108361, AA=0.9882861163, AB=0.8280776273, AC=0.8501062945, AD=0.9091831748, AE=0.7970372326, AF=0.8891571137, AG=0.579358418, AH=0.6328235314, AI=0.5517179839, AJ=0.8481036884, AK=0.5407036502, AL=0.3945134041, AM=0.4135381621, AN=0.6268157131, AO=0.8160619906, AP=0.5697414389, AQ=0.6548521986, AR=0.7820176867, AS=0.5656656075, AT=0.642836562
[99] C="Estimated baseline coverage for the PCV vaccine"
[100] E="Average coverage rate for the Penta vaccine across doses from the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =AVERAGE(I48:I50)   <- as written in I100  fmt 0%
        values: I=0.3711496661, J=0.4786228608, K=0.5560569638, L=0.6655327646, M=0.4816267699, N=0.4699449009, O=0.5774180956, P=0.1959216313, Q=0.3507898373, R=0.8317490719, S=0.6525158248, T=0.8063827278, U=0.7740072623, V=0.7466383121, W=0.7279473217, X=0.4449123245, Y=0.8674622142, Z=0.7556500396, AA=0.9906224901, AB=0.8868207399, AC=0.9138559224, AD=0.9545755801, AE=0.8587842544, AF=0.9215325792, AG=0.6655327646, AH=0.745637009, AI=0.6191390563, AJ=0.8918272552, AK=0.6361612082, AL=0.5046567402, AM=0.5540543577, AN=0.6815536135, AO=0.8714674264, AP=0.6565210371, AQ=0.7453032413, AR=0.8504400622, AS=0.6314884607, AT=0.6982419977
[101] E="Average coverage rate for the PCV vaccine across doses from the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AT  =AVERAGE(I51:I53)   <- as written in I101  fmt 0%
        values: I=0.3698145953, J=0.4532565167, K=0.5487140747, L=0.6531833602, M=0.4702786686, N=0.4499188398, O=0.5687401358, P=0.1535331353, Q=0.3611366355, R=0.8023775155, S=0.6521820571, T=0.7890268081, U=0.7726721915, V=0.7299499278, W=0.6882289672, X=0.4078641115, Y=0.8614543958, Z=0.7406304938, AA=0.9909562578, AB=0.8424296378, AC=0.8948311644, AD=0.9512379032, AE=0.8614543958, AF=0.9018402858, AG=0.6531833602, AH=0.7299499278, AI=0.5924376415, AJ=0.870799891, AK=0.6174702179, AL=0.4903047298, AM=0.5370322057, AN=0.6631963908, AO=0.8087191016, AP=0.6498456833, AQ=0.6952380885, AR=0.8467686177, AS=0.6111286318, AT=0.6782159366
[102] E="Estimated difference between PCV vaccine coverage and Penta vaccine coverage" | F="%" | G="calc" | H="-"
    I:AT  =(I101-I100)/I100   <- as written in I102  fmt 0%
        values: I=-0.003597122302, J=-0.0529986053, K=-0.01320528211, L=-0.018555667, M=-0.02356202356, N=-0.04261363636, O=-0.01502890173, P=-0.2163543441, Q=0.02949571836, R=-0.03531300161, S=-0.0005115089514, T=-0.02152317881, U=-0.001724881414, V=-0.02235136343, W=-0.05456212746, X=-0.0832708177, Y=-0.006925740669, Z=-0.01987632509, AA=0.0003369272237, AB=-0.05005645465, AC=-0.02081811541, AD=-0.003496503497, AE=0.003109211038, AF=-0.02136906918, AG=-0.018555667, AH=-0.02103849597, AI=-0.04312668464, AJ=-0.02357784431, AK=-0.02938090241, AL=-0.02843915344, AM=-0.03072289157, AN=-0.02693437806, AO=-0.07200306396, AP=-0.01016776817, AQ=-0.06717420511, AR=-0.00431711146, AS=-0.0322410148, AT=-0.02868068834
[103] E="Extrapolated proportion of children surveyed in New Incentives' coverage surveys who received the 1st dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AT  =IF(I27="-","-",I27*(1+I$102))   <- as written in I103  fmt 0%
        values: I=0.4938000902, J=0.6376281436, K=0.5662667531, L=0.5845998687, M=0.5658824101, N=0.3767266399, O=0.3209879486, P=0.210775749, Q=0.1415764571, R=-, S=0.868664697, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0.7278372035, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=0.7175401943, AT=-
[104] E="Extrapolated proportion of children surveyed in New Incentives' coverage surveys who received the 2nd dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AT  =IF(I28="-","-",I28*(1+I$102))   <- as written in I104  fmt 0%
        values: I=0.4503113768, J=0.5980260472, K=0.5106419262, L=0.4977145648, M=0.4868576306, N=0.3612019365, O=0.2308633649, P=0.2021945861, Q=0.129251952, R=-, S=0.7935105941, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0.6579123059, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=0.6530687372, AT=-
[105] E="Extrapolated proportion of children surveyed in New Incentives' coverage surveys who received the 3rd dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AT  =IF(I29="-","-",I29*(1+I$102))   <- as written in I105  fmt 0%
        values: I=0.3600681916, J=0.475383302, K=0.3915657037, L=0.4080647285, M=0.3728552336, N=0.2871872698, O=0.1391721985, P=0.1456361693, Q=0.09020709153, R=-, S=0.700004874, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0.5686080361, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=0.5547726925, AT=-
[106] E="Baseline proportion of children in the target population who receive the 1st dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AT  =IF(I103="-",I51,(I103*I$90)+(I51*I$91))   <- as written in I106  fmt 0%
        values: I=0.4938000902, J=0.6376281436, K=0.5662667531, L=0.5845998687, M=0.5658824101, N=0.4435258602, O=0.3209879486, P=0.2114286461, Q=0.425524355, R=0.8891571137, S=0.868664697, T=0.8440984762, U=0.8300802334, V=0.7720046562, W=0.7890268081, X=0.5397023472, Y=0.9322131451, Z=0.7930320204, AA=0.9932926316, AB=0.8961662351, AC=0.9572457215, AD=0.9862835102, AE=0.9141896901, AF=0.9362183574, AG=0.7278372035, AH=0.8481036884, AI=0.6368287436, AJ=0.9252040237, AK=0.7099238667, AL=0.5757492572, AM=0.6478430772, AN=0.7219395034, AO=0.9071805687, AP=0.7519785951, AQ=0.787024202, AR=0.8961662351, AS=0.7161936895, AT=0.7209382003
[107] E="Baseline proportion of children in the target population who receive the 2nd dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AT  =IF(I104="-",I52,(I104*I$90)+(I52*I$91))   <- as written in I107  fmt 0%
        values: I=0.4503113768, J=0.5980260472, K=0.5106419262, L=0.4977145648, M=0.4868576306, N=0.3980819859, O=0.2308633649, P=0.1969763642, Q=0.3312257314, R=0.8521089007, S=0.7935105941, T=0.8170632937, U=0.750977292, V=0.7519785951, W=0.7119264728, X=0.3784925552, Y=0.9191962054, Z=0.7349564431, AA=0.9912900254, AB=0.8561141129, AC=0.8961662351, AD=0.9602496307, AE=0.8731362648, AF=0.9131883871, AG=0.6579123059, AH=0.7199368973, AI=0.607790955, AJ=0.8871545076, AK=0.6348261375, AL=0.4986489219, AM=0.5667375297, AN=0.6568548047, AO=0.8290789304, AP=0.6268157131, AQ=0.6878951995, AR=0.8541115068, AS=0.647871527, AT=0.6818873811
[108] E="Baseline proportion of children in the target population who receive the 3rd dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AT  =IF(I105="-",I53,(I105*I$90)+(I53*I$91))   <- as written in I108  fmt 0%
        values: I=0.3600681916, J=0.475383302, K=0.3915657037, L=0.4080647285, M=0.3728552336, N=0.3362800816, O=0.1391721985, P=0.1416791376, Q=0.2492625625, R=0.6658665322, S=0.700004874, T=0.7059186545, U=0.7369590492, V=0.6658665322, W=0.5637336205, X=0.3053974321, Y=0.732953837, Z=0.6939030178, AA=0.9882861163, AB=0.7750085653, AC=0.8310815365, AD=0.9071805687, AE=0.7970372326, AF=0.8561141129, AG=0.5686080361, AH=0.6218091978, AI=0.5326932258, AJ=0.8000411417, AK=0.5076606494, AL=0.3965160102, AM=0.3965160102, AN=0.6107948642, AO=0.6898978056, AP=0.5707427419, AQ=0.6107948642, AR=0.7900281112, AS=0.546942075, AT=0.6318222283
[110] C="Weighting of coverage estimates from different sources for the rotavirus vaccine"
[111] E="Weight placed on estimated coverage for the Penta vaccine for estimating rotavirus vaccine coverage" | F="%" | G="input"
    H:AT  =Inputs!H81   <- as written in H111  fmt 0%
        values: H=0.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[112] E="Weight placed on estimated coverage for the PCV vaccine for estimating rotavirus vaccine coverage" | F="%" | G="input"
    H:AT  =Inputs!H82   <- as written in H112  fmt 0%
        values: H=0.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[113] E="Baseline proportion of children in the target popullation who receive the 1st dose of the rotavirus vaccine" | F="%" | G="calc" | H="-"
    I:AT  =(I95*$H$111)+(I106*$H$112)   <- as written in I113  fmt 0%
        values: I=0.4946914261, J=0.6554704628, K=0.5700556425, L=0.5901262344, M=0.572709948, N=0.4507917227, O=0.3234368003, P=0.2410422018, Q=0.4212839628, R=0.8861532046, S=0.8688869756, T=0.8536108552, U=0.8300802334, V=0.7740072623, W=0.7990398387, X=0.5597284083, Y=0.9322131451, Z=0.8020437479, AA=0.99279198, AB=0.9096838264, AC=0.9522392063, AD=0.9862835102, AE=0.9101844779, AF=0.9392222665, AG=0.7347176268, AH=0.8556134614, AI=0.6503463349, AJ=0.9252040237, AK=0.714930382, AL=0.5987792275, AM=0.6578561078, AN=0.7284479732, AO=0.911185781, AP=0.7544818527, AQ=0.7940333234, AR=0.8966668866, AS=0.7268261753, AT=0.7299499278
[114] E="Estimated proportion of children in the target population who receive the 2nd dose of the rotavirus vaccine" | F="%" | G="calc" | H="-"
    I:AT  =(I96*$H$111)+(I107*$H$112)   <- as written in I114  fmt 0%
        values: I=0.4511242132, J=0.6147602076, K=0.5140586301, L=0.5024195824, M=0.4927317113, N=0.4086989447, O=0.2326246465, P=0.2242893751, Q=0.3301333276, R=0.8566147644, S=0.7937136419, T=0.8205678544, U=0.7529798981, V=0.7564844588, W=0.7289486248, X=0.4160414198, Y=0.9191962054, Z=0.7454701252, AA=0.9912900254, AB=0.8826486439, AC=0.9201975085, AD=0.9642548429, AE=0.8731362648, AF=0.9232014176, AG=0.6641317119, AH=0.7304505794, AI=0.6248131069, AJ=0.8946642805, AK=0.6413346074, AL=0.4981482704, AM=0.5737466511, AN=0.6698717445, AO=0.8561141129, AP=0.6348261375, AQ=0.73395514, AR=0.8631232343, AS=0.6597100016, AT=0.6974075785
[116] C="Weighting of coverage estimates from different sources for the measles vaccine"
[117] E="Weight placed on the results of New Incentives' coverage surveys for estimating measles vaccine coverage" | F="%" | G="input"
    H:AT  =Inputs!H89   <- as written in H117  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[118] E="Weight placed on the results of the 2021 MICS survey for estimating measles vaccine coverage" | F="%" | G="input"
    H:AT  =Inputs!H90   <- as written in H118  fmt 0%
        values: H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[120] C="Estimated baseline coverage for the measles vaccine"
[121] E="Baseline proportion of children in the target population who receive the 1st dose of the measles vaccine" | F="%" | G="calc" | H="-"
    I:AT  =IF(I30="-",I54,(I30*$H117)+(I54*$H118))   <- as written in I121  fmt 0%
        values: I=0.3084013412, J=0.3674782216, K=0.5597284083, L=0.5677388328, M=0.4055277377, N=0.4375694355, O=0.6328235314, P=0.1912488837, Q=0.4605994058, R=0.7499759889, S=0.6137987733, T=0.7209382003, U=0.6718743506, V=0.6648652292, W=0.6808860781, X=0.3875042827, Y=0.7970372326, Z=0.732953837, AA=0.9242027207, AB=0.7990398387, AC=0.9462313879, AD=0.7970372326, AE=0.8961662351, AF=0.7539812012, AG=0.5677388328, AH=0.7239421095, AI=0.642836562, AJ=0.8641245373, AK=0.5667375297, AL=0.5467114686, AM=0.5607297114, AN=0.660860017, AO=0.805047657, AP=0.6117961672, AQ=0.7039160484, AR=0.8471023854, AS=0.6548521986, AT=0.7139290789
[123] A="Estimated vaccination coverage for populations represented by GBD 2021"
[125] C="Average annual increase in vaccination coverage rates between MICS 2017 and MICS 2021"
[126] E="Average vaccination coverage for BCG, Penta 1-3, & Measles 1, MICS 2017, adjusted for self-report bias" | F="%" | G="calc"
    H  =AVERAGE(I126:K126,M126:AT126)   <- as written in H126  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.5515328486
    I:AT  =AVERAGE(I68:I72)   <- as written in I126  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.2855544468, J=0.3721833239, K=0.1435793426, L=0.4014606759, M=0.245649015, N=0.2169732524, O=0.1931102053, P=0.08743099636, Q=0.136961859, R=0.7269205546, S=0.5233827993, T=0.7381502238, U=0.8253806904, V=0.544638959, W=0.6120169745, X=0.64811234, Y=0.7856757884, Z=0.6842077054, AA=0.682603467, AB=0.8662887713, AC=0.8141510211, AD=0.8255812202, AE=0.7802614836, AF=0.7932959211, AG=0.4014606759, AH=0.5775258475, AI=0.6420964457, AJ=0.8829327453, AK=0.5003218714, AL=0.3132275603, AM=0.6432996246, AN=0.7405565815, AO=0.728524793, AP=0.6382863794, AQ=0.6368826707, AR=0.7489788335, AS=0.2831480891, AT=0.1373629186
[127] E="Average vaccination coverage for BCG, Penta 1-3, & Measles 1, MICS 2021, adjusted for self-report bias" | F="%" | G="calc"
    H  =AVERAGE(I127:K127,M127:AT127)   <- as written in H127  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.6974968839
    I:AT  =AVERAGE(I47:I50,I54)   <- as written in I127  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.382698028, J=0.4788231214, K=0.572745348, L=0.6692709626, M=0.4908387581, N=0.4834291154, O=0.6003813124, P=0.2232905815, Q=0.404326174, R=0.830280494, S=0.6816871205, T=0.7994403599, U=0.7677991833, V=0.7389616553, W=0.736558528, X=0.4742171273, Y=0.8663274041, Z=0.7671984015, AA=0.9780728251, AB=0.8767409558, AC=0.9358178361, AD=0.9306110602, AE=0.8851519015, AF=0.8933625866, AG=0.6692709626, AH=0.7770111715, AI=0.6448391681, AJ=0.8969672776, AK=0.653650635, AL=0.5457101655, AM=0.5893669788, AN=0.6914998905, AO=0.8701323557, AP=0.6814868599, AQ=0.7635937105, AR=0.8605198463, AS=0.6522488107, AT=0.712326994
[128] E="Average annual growth rate in vaccination coverage between MICS 2017 and MICS 2021" | F="%" | G="calc"
    H  =POWER(H127/H126,(1/(2021-2016)))-1   <- as written in H128  fmt 0.0%
        values: H=0.0480793822
[129] E="Adjustment from MICS 2021 coverage to average vaccination coverage for the population represented by GBD 2021" | F="%" | G="calc"
    H  =1/(1+H128)   <- as written in H129  fmt 0.0%
        values: H=0.9541262017
[131] C="Estimated vaccination coverage for the GBD 2021 under 5 population, adjusted for self-report bias"
[132] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the BCG vaccine" | F="%" | G="calc" | H="-"
    I:AT  =I47*$H$129   <- as written in I132  fmt 0%
        values: I=0.4690864154, J=0.5636679941, K=0.6066596208, L=0.7461435651, M=0.5760877974, N=0.543605235, O=0.6076149903, P=0.3219595153, Q=0.4853276966, R=0.8646093808, S=0.7986888866, T=0.8177962762, U=0.8063318424, V=0.7537865209, W=0.7805368664, X=0.619079424, Y=0.8894489873, Z=0.7977335171, AA=0.9486818952, AB=0.8818060315, AC=0.9458157867, AD=0.9467711562, AE=0.9095117464, AF=0.904734899, AG=0.7461435651, AH=0.8818060315, AI=0.6907321352, AJ=0.9018687906, AK=0.7566526294, AL=0.6372314442, AM=0.6907321352, AN=0.7174824807, AO=0.8884936178, AP=0.7881798223, AQ=0.8378590353, AR=0.8626986418, AS=0.6792677014, AT=0.7184378501
[133] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 1st dose of the Penta vaccine" | F="%" | G="calc" | H="-"
    I:AT  =I48*$H$129   <- as written in I133  fmt 0%
        values: I=0.4041212907, J=0.517810259, K=0.5865968617, L=0.6935982436, M=0.5244978454, N=0.5063458252, O=0.5684448415, P=0.2751464107, Q=0.4299162667, R=0.8426358827, S=0.7165271112, T=0.8235284931, U=0.7920013002, V=0.7404113482, W=0.7719385411, X=0.5531589298, Y=0.8894489873, Z=0.7738492801, AA=0.9467711562, AB=0.880850662, AC=0.9037795296, AD=0.9410389393, AE=0.8646093808, AF=0.8990026821, AG=0.6935982436, AH=0.8235284931, AI=0.6334099663, AJ=0.882761401, AK=0.6869106572, AL=0.593284448, AM=0.6372314442, AN=0.7012411995, AO=0.8732077061, AP=0.7222593281, AQ=0.7642955852, AR=0.8560110555, AS=0.6830891793, AT=0.7050626774
[134] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 2nd dose of the Penta vaccine" | F="%" | G="calc" | H="-"
    I:AT  =I49*$H$129   <- as written in I134  fmt 0%
        values: I=0.3592189251, J=0.4891491746, K=0.5388283876, L=0.6353207052, M=0.4490236563, N=0.4452021784, O=0.5579357772, P=0.1757879846, Q=0.337245427, R=0.8216177541, S=0.6362760747, T=0.7862690833, U=0.7203485891, V=0.726080806, W=0.7117502638, X=0.4327823751, Y=0.8770291841, Z=0.7213039586, AA=0.9458157867, AB=0.8674754893, AC=0.9009134211, AD=0.9238422887, AE=0.8330821879, AF=0.8904043568, AG=0.6353207052, AH=0.7069734164, AI=0.6123918377, AJ=0.8607879029, AK=0.6181240546, AL=0.4748186323, AM=0.5541142993, AN=0.6515619864, AO=0.8426358827, AP=0.6133472072, AQ=0.7442328261, AR=0.8321268184, AS=0.6238562715, AT=0.6802230709
[135] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 3rd dose of the Penta vaccine" | F="%" | G="calc" | H="-"
    I:AT  =I50*$H$129   <- as written in I135  fmt 0%
        values: I=0.2990306477, J=0.363040403, K=0.466220307, L=0.5760877974, M=0.4050766602, N=0.3936122264, O=0.5264085843, P=0.1098674904, Q=0.2369316314, R=0.7165271112, S=0.5149441506, T=0.698375091, U=0.7031519384, V=0.6706693761, W=0.5999720344, X=0.2875662139, Y=0.7165271112, Z=0.6678032676, AA=0.9429496783, AB=0.7900905612, AC=0.8111086898, AD=0.8674754893, AE=0.7604741073, AF=0.8483680996, AG=0.5760877974, AH=0.6037935123, AI=0.5264085843, AJ=0.8091979509, AK=0.51589952, AL=0.3764155757, AM=0.3945675959, AN=0.5980612955, AO=0.7786261275, AP=0.543605235, AQ=0.6248116409, AR=0.7461435651, AS=0.5006136083, AT=0.6133472072
[136] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 1st dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AT  =I51*$H$129   <- as written in I136  fmt 0%
        values: I=0.3964783348, J=0.4987028694, K=0.5789539058, L=0.6878660267, M=0.519720998, N=0.4948813914, O=0.569400211, P=0.208270547, Q=0.438514592, R=0.8483680996, S=0.7136610027, T=0.805376473, U=0.7920013002, V=0.7365898703, W=0.7528311515, X=0.5149441506, Y=0.8894489873, Z=0.7566526294, AA=0.9477265257, AB=0.855055686, AC=0.9133332244, AD=0.9410389393, AE=0.8722523367, AF=0.8932704653, AG=0.6878660267, AH=0.8091979509, AI=0.6076149903, AJ=0.882761401, AK=0.6773569624, AL=0.5493374519, AM=0.6181240546, AN=0.6888213962, AO=0.8655647503, AP=0.7174824807, AQ=0.7509204125, AR=0.855055686, AS=0.6764015929, AT=0.6878660267
[137] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 2nd dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AT  =I52*$H$129   <- as written in I137  fmt 0%
        values: I=0.363040403, J=0.4461575479, K=0.5302300623, L=0.6181240546, M=0.4452021784, N=0.4194072024, O=0.543605235, P=0.1356624664, Q=0.339156166, R=0.8130194288, S=0.6391421832, T=0.779581497, U=0.7165271112, V=0.7174824807, W=0.6792677014, X=0.361129664, Y=0.8770291841, Z=0.7012411995, AA=0.9458157867, AB=0.8168409067, AC=0.855055686, AD=0.9161993328, AE=0.8330821879, AF=0.8712969672, AG=0.6181240546, AH=0.6869106572, AI=0.5799092753, AJ=0.8464573607, AK=0.6057042513, AL=0.4757740018, AM=0.5407391266, AN=0.6267223799, AO=0.7910459307, AP=0.5980612955, AQ=0.6563388338, AR=0.8149301678, AS=0.5913737091, AT=0.6506066169
[138] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 3rd dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AT  =I53*$H$129   <- as written in I138  fmt 0%
        values: I=0.2990306477, J=0.3525313387, K=0.4614434596, L=0.5636679941, M=0.3811924231, N=0.3735494673, O=0.5149441506, P=0.09553694816, Q=0.2560390211, R=0.6353207052, S=0.5139887811, T=0.6735354845, U=0.7031519384, V=0.6353207052, W=0.5378730181, X=0.2913876919, Y=0.6993304605, Z=0.6620710507, AA=0.9429496783, AB=0.7394559787, AC=0.7929566697, AD=0.8655647503, AE=0.7604741073, AF=0.8168409067, AG=0.5636679941, AH=0.593284448, AI=0.5082565642, AJ=0.7633402158, AK=0.4843723271, AL=0.3783263147, AM=0.3783263147, AN=0.5827753838, AO=0.6582495728, AP=0.5445606045, AQ=0.5827753838, AR=0.7537865209, AS=0.4815062187, AT=0.6028381429
[139] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 1st dose of the rotavirus vaccine"
    F:AT  =Inputs!F85   <- as written in F139
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[140] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 2nd dose of the rotavirus vaccine"
    F:AT  =Inputs!F86   <- as written in F140
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[141] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 1st dose of the measles vaccine" | F="%" | G="calc" | H="-"
    I:AT  =I54*$H$129   <- as written in I141  fmt 0%
        values: I=0.2942538003, J=0.3506205997, K=0.5340515402, L=0.541694496, M=0.38692464, N=0.4174964634, O=0.6037935123, P=0.182475571, Q=0.4394699615, R=0.7155717417, S=0.5856414922, T=0.6878660267, U=0.6410529221, V=0.6343653358, W=0.6496512475, X=0.3697279894, Y=0.7604741073, Z=0.6993304605, AA=0.8818060315, AB=0.7623848463, AC=0.9028241601, AD=0.7604741073, AE=0.855055686, AF=0.7193932196, AG=0.541694496, AH=0.6907321352, AI=0.6133472072, AJ=0.8244838626, AK=0.5407391266, AL=0.5216317369, AM=0.5350069097, AN=0.6305438578, AO=0.7681170632, AP=0.5837307532, AQ=0.6716247455, AR=0.8082425814, AS=0.6248116409, AT=0.6811784404
[143] C="Proportion of vaccine efficacy provided by individual doses"
[144] E="Proportion of total Penta vaccine efficacy provided by the 1st dose"
    F:AT  =Inputs!F93   <- as written in F144
        values: F=%, G=input, H=0.35, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[145] E="Proportion of total Penta vaccine efficacy provided by the 2nd dose"
    F:AT  =Inputs!F94   <- as written in F145
        values: F=%, G=input, H=0.55, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[146] E="Proportion of total Penta vaccine efficacy provided by the 3rd dose"
    F:AT  =Inputs!F95   <- as written in F146
        values: F=%, G=input, H=0.1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[147] E="Proportion of total PCV vaccine efficacy provided by the 1st dose"
    F:AT  =Inputs!F96   <- as written in F147
        values: F=%, G=input, H=0.35, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[148] E="Proportion of total PCV vaccine efficacy provided by the 2nd dose"
    F:AT  =Inputs!F97   <- as written in F148
        values: F=%, G=input, H=0.55, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[149] E="Proportion of total PCV vaccine efficacy provided by the 3rd dose"
    F:AT  =Inputs!F98   <- as written in F149
        values: F=%, G=input, H=0.1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[150] E="Proportion of total rotavirus vaccine efficacy provided by the 1st dose"
    F:AT  =Inputs!F99   <- as written in F150
        values: F=%, G=input, H=0.85, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[151] E="Proportion of total rotavirus vaccine efficacy provided by the 2nd dose"
    F:AT  =Inputs!F100   <- as written in F151
        values: F=%, G=input, H=0.15, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[152] E="Proportion of total measles vaccine efficacy provided by the 1st dose"
    F:AT  =Inputs!F101   <- as written in F152
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-
[154] C="Vaccine coverage for populations under age 5 represented by GBD 2021, aggregated across doses"
[155] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the BCG vaccine" | G="feed"
    F,H:AT  =F132   <- as written in F155
        values: F=%, H=-, I=0.4690864154, J=0.5636679941, K=0.6066596208, L=0.7461435651, M=0.5760877974, N=0.543605235, O=0.6076149903, P=0.3219595153, Q=0.4853276966, R=0.8646093808, S=0.7986888866, T=0.8177962762, U=0.8063318424, V=0.7537865209, W=0.7805368664, X=0.619079424, Y=0.8894489873, Z=0.7977335171, AA=0.9486818952, AB=0.8818060315, AC=0.9458157867, AD=0.9467711562, AE=0.9095117464, AF=0.904734899, AG=0.7461435651, AH=0.8818060315, AI=0.6907321352, AJ=0.9018687906, AK=0.7566526294, AL=0.6372314442, AM=0.6907321352, AN=0.7174824807, AO=0.8884936178, AP=0.7881798223, AQ=0.8378590353, AR=0.8626986418, AS=0.6792677014, AT=0.7184378501
[156] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the DTP vaccine, aggregated across doses" | F="%" | G="calc" | H="-"
    I:AT  =SUMPRODUCT(I133:I135,$H144:$H146)   <- as written in I156  fmt 0%
        values: I=0.3689159253, J=0.486569677, K=0.5482865455, L=0.6497945529, M=0.4710449229, N=0.4614434596, O=0.5584612304, P=0.2039713843, Q=0.3596488413, R=0.8184650349, S=0.6522307451, T=0.7905204775, U=0.7437073729, V=0.7255553528, W=0.7216383379, X=0.4603925532, Y=0.8653259079, Z=0.734344752, AA=0.9458635552, AB=0.8644183069, AC=0.8929360859, AD=0.9242244365, AE=0.8368558974, AF=0.889210145, AG=0.6497945529, AH=0.7374497028, AI=0.6111498574, AJ=0.863319632, AK=0.6319769121, AL=0.5064413622, AM=0.5672506297, AN=0.6635996419, AO=0.8469350454, AP=0.6444922523, AQ=0.7393126733, AR=0.8318879761, AS=0.6322635229, AT=0.6822293468
[157] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the Hib vaccine, aggregated across doses" | F="%" | G="calc" | H="-"
    I:AT  =SUMPRODUCT(I133:I135,$H144:$H146)   <- as written in I157  fmt 0%
        values: I=0.3689159253, J=0.486569677, K=0.5482865455, L=0.6497945529, M=0.4710449229, N=0.4614434596, O=0.5584612304, P=0.2039713843, Q=0.3596488413, R=0.8184650349, S=0.6522307451, T=0.7905204775, U=0.7437073729, V=0.7255553528, W=0.7216383379, X=0.4603925532, Y=0.8653259079, Z=0.734344752, AA=0.9458635552, AB=0.8644183069, AC=0.8929360859, AD=0.9242244365, AE=0.8368558974, AF=0.889210145, AG=0.6497945529, AH=0.7374497028, AI=0.6111498574, AJ=0.863319632, AK=0.6319769121, AL=0.5064413622, AM=0.5672506297, AN=0.6635996419, AO=0.8469350454, AP=0.6444922523, AQ=0.7393126733, AR=0.8318879761, AS=0.6322635229, AT=0.6822293468
[158] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the PCV vaccine, aggregated across doses" | F="%" | G="calc" | H="-"
    I:AT  =SUMPRODUCT(I136:I138,$H147:$H149)   <- as written in I158  fmt 0%
        values: I=0.3683427036, J=0.4551857895, K=0.5404047472, L=0.6370881388, M=0.4648827897, N=0.4412373951, O=0.5497673682, P=0.1570627428, Q=0.3656199006, R=0.8076215912, S=0.6527084298, T=0.7780051373, U=0.7416055601, V=0.7159538895, W=0.6908754406, X=0.4079905371, Y=0.8636062429, Z=0.7167181851, AA=0.9461979345, AB=0.8224775867, AC=0.8692429228, AD=0.9198297368, AE=0.8395309319, AF=0.8735420855, AG=0.6370881388, AH=0.7203485891, AI=0.5824410044, AJ=0.8508520603, AK=0.6186495078, AL=0.4917764406, AM=0.5515825702, AN=0.644062336, AO=0.8038478818, AP=0.6345086412, AQ=0.6820860414, AR=0.8228597345, AS=0.6101467194, AT=0.658870563
[159] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the rotavirus vaccine, aggregated across doses" | F="%" | G="calc" | H="-"
    I:AT  =SUMPRODUCT($H139:$H140,$H150:$H151)   <- as written in I159  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0
[160] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the measles vaccine" | G="calc"
    F,H  =F141   <- as written in F160  (pattern 1 of 2 in this row)
        values: F=%, H=-
    I:AT  =PRODUCT(I141,$H152)   <- as written in I160  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.2942538003, J=0.3506205997, K=0.5340515402, L=0.541694496, M=0.38692464, N=0.4174964634, O=0.6037935123, P=0.182475571, Q=0.4394699615, R=0.7155717417, S=0.5856414922, T=0.6878660267, U=0.6410529221, V=0.6343653358, W=0.6496512475, X=0.3697279894, Y=0.7604741073, Z=0.6993304605, AA=0.8818060315, AB=0.7623848463, AC=0.9028241601, AD=0.7604741073, AE=0.855055686, AF=0.7193932196, AG=0.541694496, AH=0.6907321352, AI=0.6133472072, AJ=0.8244838626, AK=0.5407391266, AL=0.5216317369, AM=0.5350069097, AN=0.6305438578, AO=0.7681170632, AP=0.5837307532, AQ=0.6716247455, AR=0.8082425814, AS=0.6248116409, AT=0.6811784404
```
