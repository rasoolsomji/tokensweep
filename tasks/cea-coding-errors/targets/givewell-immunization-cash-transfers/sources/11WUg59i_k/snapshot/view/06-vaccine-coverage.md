# Vaccine coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AS="Nigeria"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kogi" | AH="Kwara" | AI="Lagos" | AJ="Nasarawa" | AK="Niger" | AL="Ogun" | AM="Ondo" | AN="Osun" | AO="Oyo" | AP="Plateau" | AQ="Rivers" | AR="Taraba" | AS="Yobe"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)"
    F:AS  ='Main CEA'!F241   <- as written in F4
        values: F=xcash, G=calc, H=-, I=23.79888889, J=10.80064073, K=19.89994382, L=5.656827509, M=13.12917563, N=20.32981152, O=31.53213901, P=51.33089054, Q=38.10262623, R=1.867786341, S=4.225686691, T=1.768109683, U=2.150636078, V=2.992986954, W=3.694768058, X=7.445203475, Y=1.470093695, Z=2.491823062, AA=0.9010486621, AB=1.689729482, AC=1.163916063, AD=0.9454095081, AE=1.452673546, AF=1.113372117, AG=2.326412741, AH=2.58552318, AI=1.057455961, AJ=4.122478511, AK=8.328347179, AL=3.316423642, AM=2.891797582, AN=1.109345771, AO=1.997283971, AP=2.667363328, AQ=1.639182556, AR=7.705572783, AS=6.722833091
[5] A="Baseline vaccination coverage among the target population according to New Incentives' coverage surveys"
[7] C="Populations targeted by New Incentives' coverage surveys"
[8] E="Number of local government areas (LGAs) within the state" | F="#" | G="input"
    H:AS  =Inputs!H39   <- as written in H8  fmt 0
        values: H=-, I=20, J=11, K=27, L=23, M=44, N=34, O=21, P=23, Q=14, R=17, S=21, T=31, U=21, V=8, W=23, X=27, Y=18, Z=25, AA=12, AB=18, AC=16, AD=17, AE=6, AF=27, AG=21, AH=16, AI=20, AJ=13, AK=25, AL=20, AM=18, AN=30, AO=33, AP=17, AQ=23, AR=16, AS=17
[9] E="Number of LGAs surveyed by New Incentives' coverage survey" | F="#" | G="input"
    H:AS  =Inputs!H40   <- as written in H9  fmt 0
        values: H=-, I=20, J=11, K=23, L=18, M=44, N=12, O=16, P=14, Q=1, R=0, S=18, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=9, AS=0
[10] E="Proportion of LGAs surveyed" | F="%" | G="calc" | H="-"
    I:AS  =I9/I8   <- as written in I10  fmt 0%
        values: I=1, J=1, K=0.8518518519, L=0.7826086957, M=1, N=0.3529411765, O=0.7619047619, P=0.6086956522, Q=0.07142857143, R=0, S=0.8571428571, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0.5625, AS=0
[11] E="Adjustment for higher confidence in coverage survey results" | F="%" | G="input"
    H:AS  =Inputs!H41   <- as written in H11  fmt 0%
        values: H=0.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[12] E="Weight placed on the results of New Incentives' coverage surveys for estimating BCG, Penta, and PCV coverage" | F="%" | G="calc" | H="-"
    I:AS  =IF(I10=0,0,MIN(1,(I10*(1+$H11))))   <- as written in I12  fmt 0%
        values: I=1, J=1, K=1, L=1, M=1, N=0.5294117647, O=1, P=0.9130434783, Q=0.1071428571, R=0, S=1, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0.84375, AS=0
[14] C="Baseline vaccination coverage found in New Incentives' coverage surveys"
[15] E="Proportion of children reported to have received the BCG vaccine in New Incentives' coverage surveys" | F="%" | G="input"
    H:AS  =Inputs!H44   <- as written in H15  fmt 0
        values: H=-, I=0.5502363, J=0.71897, K=0.607543, L=0.771063, M=0.625174, N=0.42517, O=0.389681, P=0.347098, Q=0.2098, R=-, S=0.8916488, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=0.76868, AS=-
[16] E="Proportion of children reported to have received the 1st dose of the Penta vaccine in New Incentives' coverage surveys" | F="%" | G="input"
    H:AS  =Inputs!H45   <- as written in H16  fmt 0
        values: H=-, I=0.492627, J=0.669297, K=0.570422, L=0.737175, M=0.576081, N=0.391148, O=0.323942, P=0.267364, Q=0.1367, R=-, S=0.8639257, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=0.737023, AS=-
[17] E="Proportion of children reported to have received the 2nd dose of the Penta vaccine in New Incentives' coverage surveys" | F="%" | G="input"
    H:AS  =Inputs!H46   <- as written in H17  fmt 0
        values: H=-, I=0.4492416, J=0.627728, K=0.514389, L=0.666353, M=0.495632, N=0.375029, O=0.232988, P=0.256479, Q=0.1248, R=-, S=0.7891816, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=0.670801, AS=-
[18] E="Proportion of children reported to have received the 3rd dose of the Penta vaccine in New Incentives' coverage surveys" | F="%" | G="input"
    H:AS  =Inputs!H47   <- as written in H18  fmt 0
        values: H=-, I=0.3592128, J=0.498994, K=0.394439, L=0.575903, M=0.379575, N=0.298181, O=0.140453, P=0.184736, Q=0.0871, R=-, S=0.696186, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=0.569836, AS=-
[19] E="Proportion of children reported to have received the 1st dose of the measles vaccine in New Incentives' coverage surveys" | F="%" | G="input"
    H:AS  =Inputs!H48   <- as written in H19  fmt 0
        values: H=-, I=0.3507536, J=0.487185, K=0.376109, L=0.534296, M=0.341451, N=0.267725, O=0.216692, P=0.212981, Q=0.1393, R=-, S=0.5973075, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=0.506814, AS=-
[21] C="Baseline vaccination coverage found in coverage surveys, adjusted for self-report bias"
[22] E="Adjustment for self-report bias in New Incentives' coverage surveys" | F="%" | G="input"
    H  =Inputs!H51   <- as written in H22  fmt 0.0%
        values: H=0.006
[23] E="Estimated proportion of children who receive the BCG vaccine according to New Incentives' coverage surveys" | F="%" | G="calc" | H="-"
    I:AS  =IFERROR(I15*(1+$H$22),"-")   <- as written in I23  fmt 0%
        values: I=0.5535377178, J=0.72328382, K=0.611188258, L=0.775689378, M=0.628925044, N=0.42772102, O=0.392019086, P=0.349180588, Q=0.2110588, R=-, S=0.8969986928, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=0.77329208, AS=-
[24] E="Estimated proportion of children who receive the 1st dose of the Penta vaccine according to New Incentives' coverage surveys" | F="%" | G="calc" | H="-"
    I:AS  =IFERROR(I16*(1+$H$22),"-")   <- as written in I24  fmt 0%
        values: I=0.495582762, J=0.673312782, K=0.573844532, L=0.74159805, M=0.579537486, N=0.393494888, O=0.325885652, P=0.268968184, Q=0.1375202, R=-, S=0.8691092542, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=0.741445138, AS=-
[25] E="Estimated proportion of children who receive the 2nd dose of the Penta vaccine according to New Incentives' coverage surveys" | F="%" | G="calc" | H="-"
    I:AS  =IFERROR(I17*(1+$H$22),"-")   <- as written in I25  fmt 0%
        values: I=0.4519370496, J=0.631494368, K=0.517475334, L=0.670351118, M=0.498605792, N=0.377279174, O=0.234385928, P=0.258017874, Q=0.1255488, R=-, S=0.7939166896, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=0.674825806, AS=-
[26] E="Estimated proportion of children who receive the 3rd dose of the Penta vaccine according to New Incentives' coverage surveys" | F="%" | G="calc" | H="-"
    I:AS  =IFERROR(I18*(1+$H$22),"-")   <- as written in I26  fmt 0%
        values: I=0.3613680768, J=0.501987964, K=0.396805634, L=0.579358418, M=0.38185245, N=0.299970086, O=0.141295718, P=0.185844416, Q=0.0876226, R=-, S=0.700363116, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=0.573255016, AS=-
[27] E="Estimated proportion of children who receive the 1st dose of the measles vaccine according to New Incentives' coverage surveys" | F="%" | G="calc" | H="-"
    I:AS  =IFERROR(I19*(1+$H$22),"-")   <- as written in I27  fmt 0%
        values: I=0.3528581216, J=0.49010811, K=0.378365654, L=0.537501776, M=0.343499706, N=0.26933135, O=0.217992152, P=0.214258886, Q=0.1401358, R=-, S=0.600891345, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=0.509854884, AS=-
[29] A="Baseline vaccination coverage among the target population according to the 2021 MICS survey results"
[31] C="Baseline vaccination coverage found in the 2021 MICS coverage survey"
[32] E="Proportion of children reported to have received the BCG vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AS  =Inputs!H54   <- as written in H32  fmt 0
        values: H=-, I=0.491, J=0.59, K=0.635, L=0.781, M=0.603, N=0.569, O=0.636, P=0.337, Q=0.508, R=0.905, S=0.836, T=0.856, U=0.844, V=0.789, W=0.817, X=0.648, Y=0.931, Z=0.835, AA=0.993, AB=0.923, AC=0.99, AD=0.991, AE=0.952, AF=0.947, AG=0.923, AH=0.723, AI=0.944, AJ=0.792, AK=0.667, AL=0.723, AM=0.751, AN=0.93, AO=0.825, AP=0.877, AQ=0.903, AR=0.711, AS=0.752
[33] E="Proportion of children reported to have received the 1st dose of the Penta vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AS  =Inputs!H55   <- as written in H33  fmt 0
        values: H=-, I=0.423, J=0.542, K=0.614, L=0.726, M=0.549, N=0.53, O=0.595, P=0.288, Q=0.45, R=0.882, S=0.75, T=0.862, U=0.829, V=0.775, W=0.808, X=0.579, Y=0.931, Z=0.81, AA=0.991, AB=0.922, AC=0.946, AD=0.985, AE=0.905, AF=0.941, AG=0.862, AH=0.663, AI=0.924, AJ=0.719, AK=0.621, AL=0.667, AM=0.734, AN=0.914, AO=0.756, AP=0.8, AQ=0.896, AR=0.715, AS=0.738
[34] E="Proportion of children reported to have received the 2nd dose of the Penta vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AS  =Inputs!H56   <- as written in H34  fmt 0
        values: H=-, I=0.376, J=0.512, K=0.564, L=0.665, M=0.47, N=0.466, O=0.584, P=0.184, Q=0.353, R=0.86, S=0.666, T=0.823, U=0.754, V=0.76, W=0.745, X=0.453, Y=0.918, Z=0.755, AA=0.99, AB=0.908, AC=0.943, AD=0.967, AE=0.872, AF=0.932, AG=0.74, AH=0.641, AI=0.901, AJ=0.647, AK=0.497, AL=0.58, AM=0.682, AN=0.882, AO=0.642, AP=0.779, AQ=0.871, AR=0.653, AS=0.712
[35] E="Proportion of children reported to have received the 3rd dose of the Penta vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AS  =Inputs!H57   <- as written in H35  fmt 0
        values: H=-, I=0.313, J=0.38, K=0.488, L=0.603, M=0.424, N=0.412, O=0.551, P=0.115, Q=0.248, R=0.75, S=0.539, T=0.731, U=0.736, V=0.702, W=0.628, X=0.301, Y=0.75, Z=0.699, AA=0.987, AB=0.827, AC=0.849, AD=0.908, AE=0.796, AF=0.888, AG=0.632, AH=0.551, AI=0.847, AJ=0.54, AK=0.394, AL=0.413, AM=0.626, AN=0.815, AO=0.569, AP=0.654, AQ=0.781, AR=0.524, AS=0.642
[36] E="Proportion of children reported to have received the 1st dose of the PCV vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AS  =Inputs!H58   <- as written in H36  fmt 0
        values: H=-, I=0.415, J=0.522, K=0.606, L=0.72, M=0.544, N=0.518, O=0.596, P=0.218, Q=0.459, R=0.888, S=0.747, T=0.843, U=0.829, V=0.771, W=0.788, X=0.539, Y=0.931, Z=0.792, AA=0.992, AB=0.895, AC=0.956, AD=0.985, AE=0.913, AF=0.935, AG=0.847, AH=0.636, AI=0.924, AJ=0.709, AK=0.575, AL=0.647, AM=0.721, AN=0.906, AO=0.751, AP=0.786, AQ=0.895, AR=0.708, AS=0.72
[37] E="Proportion of children reported to have received the 2nd dose of the PCV vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AS  =Inputs!H59   <- as written in H37  fmt 0
        values: H=-, I=0.38, J=0.467, K=0.555, L=0.647, M=0.466, N=0.439, O=0.569, P=0.142, Q=0.355, R=0.851, S=0.669, T=0.816, U=0.75, V=0.751, W=0.711, X=0.378, Y=0.918, Z=0.734, AA=0.99, AB=0.855, AC=0.895, AD=0.959, AE=0.872, AF=0.912, AG=0.719, AH=0.607, AI=0.886, AJ=0.634, AK=0.498, AL=0.566, AM=0.656, AN=0.828, AO=0.626, AP=0.687, AQ=0.853, AR=0.619, AS=0.681
[38] E="Proportion of children reported to have received the 3rd dose of the PCV vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AS  =Inputs!H60   <- as written in H38  fmt 0
        values: H=-, I=0.313, J=0.369, K=0.483, L=0.59, M=0.399, N=0.391, O=0.539, P=0.1, Q=0.268, R=0.665, S=0.538, T=0.705, U=0.736, V=0.665, W=0.563, X=0.305, Y=0.732, Z=0.693, AA=0.987, AB=0.774, AC=0.83, AD=0.906, AE=0.796, AF=0.855, AG=0.621, AH=0.532, AI=0.799, AJ=0.507, AK=0.396, AL=0.396, AM=0.61, AN=0.689, AO=0.57, AP=0.61, AQ=0.789, AR=0.504, AS=0.631
[39] E="Proportion of children reported to have received the 1st dose of the measles vaccine in the 2021 MICS survey" | F="%" | G="input"
    H:AS  =Inputs!H61   <- as written in H39  fmt 0
        values: H=-, I=0.308, J=0.367, K=0.559, L=0.567, M=0.405, N=0.437, O=0.632, P=0.191, Q=0.46, R=0.749, S=0.613, T=0.72, U=0.671, V=0.664, W=0.68, X=0.387, Y=0.796, Z=0.732, AA=0.923, AB=0.798, AC=0.945, AD=0.796, AE=0.895, AF=0.753, AG=0.723, AH=0.642, AI=0.863, AJ=0.566, AK=0.546, AL=0.56, AM=0.66, AN=0.804, AO=0.611, AP=0.703, AQ=0.846, AR=0.654, AS=0.713
[41] C="Baseline vaccination coverage based on the 2021 MICS survey, adjusted for self-report bias"
[42] E="Proportion of positive responses that came from self-report in the 2021 MICS survey" | F="%" | G="input"
    H:AS  =Inputs!H71   <- as written in H42  fmt 0%
        values: H=0.217176, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[43] E="Adjustment for self-report bias in the 2021 MICS coverage survey" | F="%" | G="calc" | I:AS="-"
    H  =H22*H42   <- as written in H43  fmt 0.0%
        values: H=0.001303056
[44] E="Estimated proportion of children who receive the BCG vaccine" | F="%" | G="calc" | H="-"
    I:AS  =I32*(1+$H$43)   <- as written in I44  fmt 0%
        values: I=0.4916398005, J=0.590768803, K=0.6358274406, L=0.7820176867, M=0.6037857428, N=0.5697414389, O=0.6368287436, P=0.3374391299, Q=0.5086619524, R=0.9061792657, S=0.8370893548, T=0.8571154159, U=0.8450997793, V=0.7900281112, W=0.8180645968, X=0.6488443803, Y=0.9322131451, Z=0.8360880518, AA=0.9942939346, AB=0.9242027207, AC=0.9912900254, AD=0.9922913285, AE=0.9532405093, AF=0.948233994, AG=0.9242027207, AH=0.7239421095, AI=0.9452300849, AJ=0.7930320204, AK=0.6678691384, AL=0.7239421095, AM=0.7519785951, AN=0.9312118421, AO=0.8260750212, AP=0.8781427801, AQ=0.9041766596, AR=0.7119264728, AS=0.7529798981
[45] E="Estimated proportion of children who receive the 1st dose of the Penta vaccine according to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I33*(1+$H$43)   <- as written in I45  fmt 0%
        values: I=0.4235511927, J=0.5427062564, K=0.6148000764, L=0.7269460187, M=0.5497153777, N=0.5306906197, O=0.5957753183, P=0.2883752801, Q=0.4505863752, R=0.8831492954, S=0.750977292, T=0.8631232343, U=0.8300802334, V=0.7760098684, W=0.8090528692, X=0.5797544694, Y=0.9322131451, Z=0.8110554754, AA=0.9922913285, AB=0.9232014176, AC=0.947232691, AD=0.9862835102, AE=0.9061792657, AF=0.9422261757, AG=0.8631232343, AH=0.6638639261, AI=0.9252040237, AJ=0.7199368973, AK=0.6218091978, AL=0.6678691384, AM=0.7349564431, AN=0.9151909932, AO=0.7569851103, AP=0.8010424448, AQ=0.8971675382, AR=0.715931685, AS=0.7389616553
[46] E="Estimated proportion of children who receive the 2nd dose of the Penta vaccine according to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I34*(1+$H$43)   <- as written in I46  fmt 0%
        values: I=0.3764899491, J=0.5126671647, K=0.5647349236, L=0.6658665322, M=0.4706124363, N=0.4666072241, O=0.5847609847, P=0.1842397623, Q=0.3534599788, R=0.8611206282, S=0.6668678353, T=0.8240724151, U=0.7549825042, V=0.7609903226, W=0.7459707767, X=0.4535902844, Y=0.9191962054, Z=0.7559838073, AA=0.9912900254, AB=0.9091831748, AC=0.9442287818, AD=0.9682600552, AE=0.8731362648, AF=0.9332144482, AG=0.7409642614, AH=0.6418352589, AI=0.9021740535, AJ=0.6478430772, AK=0.4976476188, AL=0.5807557725, AM=0.6828886842, AN=0.8831492954, AO=0.642836562, AP=0.7800150806, AQ=0.8721349618, AR=0.6538508956, AS=0.7129277759
[47] E="Estimated proportion of children who receive the 3rd dose of the Penta vaccine according to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I35*(1+$H$43)   <- as written in I47  fmt 0%
        values: I=0.3134078565, J=0.3804951613, K=0.4886358913, L=0.6037857428, M=0.4245524957, N=0.4125368591, O=0.5517179839, P=0.1151498514, Q=0.2483231579, R=0.750977292, S=0.5397023472, T=0.7319525339, U=0.7369590492, V=0.7029147453, W=0.6288183192, X=0.3013922199, Y=0.750977292, Z=0.6999108361, AA=0.9882861163, AB=0.8280776273, AC=0.8501062945, AD=0.9091831748, AE=0.7970372326, AF=0.8891571137, AG=0.6328235314, AH=0.5517179839, AI=0.8481036884, AJ=0.5407036502, AK=0.3945134041, AL=0.4135381621, AM=0.6268157131, AN=0.8160619906, AO=0.5697414389, AP=0.6548521986, AQ=0.7820176867, AR=0.5246828013, AS=0.642836562
[48] E="Estimated proportion of children who receive the 1st dose of the PCV vaccine according to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I36*(1+$H$43)   <- as written in I48  fmt 0%
        values: I=0.4155407682, J=0.5226801952, K=0.6067896519, L=0.7209382003, M=0.5447088625, N=0.518674983, O=0.5967766214, P=0.2182840662, Q=0.4595981027, R=0.8891571137, S=0.7479733828, T=0.8440984762, U=0.8300802334, V=0.7720046562, W=0.7890268081, X=0.5397023472, Y=0.9322131451, Z=0.7930320204, AA=0.9932926316, AB=0.8961662351, AC=0.9572457215, AD=0.9862835102, AE=0.9141896901, AF=0.9362183574, AG=0.8481036884, AH=0.6368287436, AI=0.9252040237, AJ=0.7099238667, AK=0.5757492572, AL=0.6478430772, AM=0.7219395034, AN=0.9071805687, AO=0.7519785951, AP=0.787024202, AQ=0.8961662351, AR=0.7089225636, AS=0.7209382003
[49] E="Estimated proportion of children who receive the 2nd dose of the PCV vaccine according to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I37*(1+$H$43)   <- as written in I49  fmt 0%
        values: I=0.3804951613, J=0.4676085272, K=0.5557231961, L=0.6478430772, M=0.4666072241, N=0.4395720416, O=0.5697414389, P=0.142185034, Q=0.3554625849, R=0.8521089007, S=0.6698717445, T=0.8170632937, U=0.750977292, V=0.7519785951, W=0.7119264728, X=0.3784925552, Y=0.9191962054, Z=0.7349564431, AA=0.9912900254, AB=0.8561141129, AC=0.8961662351, AD=0.9602496307, AE=0.8731362648, AF=0.9131883871, AG=0.7199368973, AH=0.607790955, AI=0.8871545076, AJ=0.6348261375, AK=0.4986489219, AL=0.5667375297, AM=0.6568548047, AN=0.8290789304, AO=0.6268157131, AP=0.6878951995, AQ=0.8541115068, AR=0.6198065917, AS=0.6818873811
[50] E="Estimated proportion of children who receive the 3rd dose of the PCV vaccine according to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I38*(1+$H$43)   <- as written in I50  fmt 0%
        values: I=0.3134078565, J=0.3694808277, K=0.483629376, L=0.590768803, M=0.3995199193, N=0.3915094949, O=0.5397023472, P=0.1001303056, Q=0.268349219, R=0.6658665322, S=0.5387010441, T=0.7059186545, U=0.7369590492, V=0.6658665322, W=0.5637336205, X=0.3053974321, Y=0.732953837, Z=0.6939030178, AA=0.9882861163, AB=0.7750085653, AC=0.8310815365, AD=0.9071805687, AE=0.7970372326, AF=0.8561141129, AG=0.6218091978, AH=0.5326932258, AI=0.8000411417, AJ=0.5076606494, AK=0.3965160102, AL=0.3965160102, AM=0.6107948642, AN=0.6898978056, AO=0.5707427419, AP=0.6107948642, AQ=0.7900281112, AR=0.5046567402, AS=0.6318222283
[51] E="Estimated proportion of children who receive the 1st dose of the measles vaccine according to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I39*(1+$H$43)   <- as written in I51  fmt 0%
        values: I=0.3084013412, J=0.3674782216, K=0.5597284083, L=0.5677388328, M=0.4055277377, N=0.4375694355, O=0.6328235314, P=0.1912488837, Q=0.4605994058, R=0.7499759889, S=0.6137987733, T=0.7209382003, U=0.6718743506, V=0.6648652292, W=0.6808860781, X=0.3875042827, Y=0.7970372326, Z=0.732953837, AA=0.9242027207, AB=0.7990398387, AC=0.9462313879, AD=0.7970372326, AE=0.8961662351, AF=0.7539812012, AG=0.7239421095, AH=0.642836562, AI=0.8641245373, AJ=0.5667375297, AK=0.5467114686, AL=0.5607297114, AM=0.660860017, AN=0.805047657, AO=0.6117961672, AP=0.7039160484, AQ=0.8471023854, AR=0.6548521986, AS=0.7139290789
[53] A="Baseline vaccination coverage among the target population according to the 2017 MICS survey results"
[55] C="Baseline vaccination coverage found in the 2017 MICS coverage survey"
[56] E="Proportion of children reported to have received the BCG vaccine in the 2017 MICS survey" | F="%" | G="input"
    H:AS  =Inputs!H67   <- as written in H56
        values: H=-, I=0.412, J=0.544, K=0.256, L=0.514, M=0.337, N=0.285, O=0.226, P=0.163, Q=0.19, R=0.871, S=0.674, T=0.824, U=0.885, V=0.659, W=0.664, X=0.806, Y=0.882, Z=0.809, AA=0.825, AB=0.967, AC=0.865, AD=0.932, AE=0.875, AF=0.956, AG=0.733, AH=0.721, AI=0.929, AJ=0.638, AK=0.381, AL=0.8, AM=0.831, AN=0.875, AO=0.771, AP=0.801, AQ=0.82, AR=0.397, AS=0.163
[57] E="Proportion of children reported to have received the 1st dose of the Penta vaccine in the 2017 MICS survey" | F="%" | G="input"
    H:AS  =Inputs!H64   <- as written in H57
        values: H=-, I=0.353, J=0.447, K=0.195, L=0.437, M=0.279, N=0.282, O=0.202, P=0.094, Q=0.147, R=0.816, S=0.566, T=0.802, U=0.895, V=0.612, W=0.683, X=0.729, Y=0.835, Z=0.757, AA=0.797, AB=0.886, AC=0.871, AD=0.849, AE=0.877, AF=0.881, AG=0.637, AH=0.708, AI=0.936, AJ=0.564, AK=0.363, AL=0.711, AM=0.764, AN=0.831, AO=0.691, AP=0.699, AQ=0.82, AR=0.359, AS=0.175
[58] E="Proportion of children reported to have received the 2nd dose of the Penta vaccine in the 2017 MICS survey" | F="%" | G="input"
    H:AS  =Inputs!H65   <- as written in H58
        values: H=-, I=0.252, J=0.291, K=0.09, L=0.325, M=0.209, N=0.183, O=0.167, P=0.052, Q=0.095, R=0.686, S=0.503, T=0.734, U=0.824, V=0.503, W=0.595, X=0.639, Y=0.769, Z=0.637, AA=0.662, AB=0.861, AC=0.801, AD=0.786, AE=0.719, AF=0.717, AG=0.476, AH=0.613, AI=0.856, AJ=0.447, AK=0.306, AL=0.589, AM=0.714, AN=0.657, AO=0.649, AP=0.571, AQ=0.728, AR=0.2, AS=0.113
[59] E="Proportion of children reported to have received the 3rd dose of the Penta vaccine in the 2017 MICS survey" | F="%" | G="input"
    H:AS  =Inputs!H66   <- as written in H59
        values: H=-, I=0.185, J=0.25, K=0.071, L=0.295, M=0.159, N=0.121, O=0.113, P=0.029, Q=0.089, R=0.548, S=0.379, T=0.684, U=0.762, V=0.426, W=0.574, X=0.477, Y=0.695, Z=0.572, AA=0.544, AB=0.745, AC=0.722, AD=0.738, AE=0.657, AF=0.656, AG=0.384, AH=0.491, AI=0.802, AJ=0.349, AK=0.2, AL=0.521, AM=0.662, AN=0.6, AO=0.541, AP=0.452, AQ=0.66, AR=0.164, AS=0.087
[60] E="Proportion of children reported to have received the 1st dose of the measles vaccine in the 2017 MICS survey" | F="%" | G="input"
    H:AS  =Inputs!H68   <- as written in H60  fmt 0
        values: H=-, I=0.222, J=0.324, K=0.104, L=0.431, M=0.241, N=0.211, O=0.255, P=0.098, Q=0.162, R=0.704, S=0.488, T=0.637, U=0.75, V=0.516, W=0.536, X=0.581, Y=0.737, Z=0.637, AA=0.576, AB=0.861, AC=0.801, AD=0.812, AE=0.763, AF=0.746, AG=0.65, AH=0.669, AI=0.88, AJ=0.497, AK=0.312, AL=0.587, AM=0.722, AN=0.67, AO=0.531, AP=0.653, AQ=0.707, AR=0.292, AS=0.147
[62] C="Baseline vaccination coverage based on the 2017 MICS survey, adjusted for self-report bias"
[63] E="Proportion of positive responses that came from self-report in the 2017 MICS survey" | F="%" | G="input"
    H:AS  =Inputs!H72   <- as written in H63  fmt 0%
        values: H=0.4415068, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[64] E="Adjustment for self-report bias in the 2017 MICS coverage survey" | F="%" | G="calc" | I:AS="-"
    H  =H22*H63   <- as written in H64  fmt 0.0%
        values: H=0.0026490408
[65] E="Estimated proportion of children who receive the BCG vaccine according to the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I56*(1+$H$64)   <- as written in I65  fmt 0%
        values: I=0.4130914048, J=0.5454410782, K=0.2566781544, L=0.515361607, M=0.3378927267, N=0.2857549766, O=0.2265986832, P=0.1634317937, Q=0.1905033178, R=0.8733073145, S=0.6757854535, T=0.8261828096, U=0.8873444011, V=0.6607457179, W=0.6657589631, X=0.8081351269, Y=0.884336454, Z=0.811143074, AA=0.8271854587, AB=0.9695616225, AC=0.8672914203, AD=0.934468906, AE=0.8773179107, AF=0.958532483, AG=0.7349417469, AH=0.7229099584, AI=0.9314609589, AJ=0.639690088, AK=0.3820092845, AL=0.8021192326, AM=0.8332013529, AN=0.8773179107, AO=0.7730424105, AP=0.8031218817, AQ=0.8221722135, AR=0.3980516692, AS=0.1634317937
[66] E="Estimated proportion of children who receive the 1st dose of the Penta vaccine according to the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I57*(1+$H$64)   <- as written in I66  fmt 0%
        values: I=0.3539351114, J=0.4481841212, K=0.195516563, L=0.4381576308, M=0.2797390824, N=0.2827470295, O=0.2025351062, P=0.09424900984, Q=0.147389409, R=0.8181616173, S=0.5674993571, T=0.8041245307, U=0.8973708915, V=0.613621213, W=0.6848092949, X=0.7309311507, Y=0.8372119491, Z=0.7590053239, AA=0.7991112855, AB=0.8883470501, AC=0.8733073145, AD=0.8512490356, AE=0.8793232088, AF=0.8833338049, AG=0.638687439, AH=0.7098755209, AI=0.9384795022, AJ=0.565494059, AK=0.3639616018, AL=0.712883468, AM=0.7660238672, AN=0.8332013529, AO=0.6928304872, AP=0.7008516795, AQ=0.8221722135, AR=0.3599510056, AS=0.1754635821
[67] E="Estimated proportion of children who receive the 2nd dose of the Penta vaccine according to the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I58*(1+$H$64)   <- as written in I67  fmt 0%
        values: I=0.2526675583, J=0.2917708709, K=0.09023841367, L=0.3258609383, M=0.2095536495, N=0.1834847745, O=0.1674423898, P=0.05213775012, Q=0.09525165888, R=0.687817242, S=0.5043324675, T=0.7359443959, U=0.8261828096, V=0.5043324675, W=0.5965761793, X=0.6406927371, Y=0.7710371124, Z=0.638687439, AA=0.663753665, AB=0.8632808241, AC=0.8031218817, AD=0.7880821461, AE=0.7209046603, AF=0.7188993623, AG=0.4772609434, AH=0.614623862, AI=0.8582675789, AJ=0.4481841212, AK=0.3068106065, AL=0.590560285, AM=0.7158914151, AN=0.6587404198, AO=0.6507192275, AP=0.5725126023, AQ=0.7299285017, AR=0.2005298082, AS=0.1132993416
[68] E="Estimated proportion of children who receive the 3rd dose of the Penta vaccine according to the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I59*(1+$H$64)   <- as written in I68  fmt 0%
        values: I=0.1854900725, J=0.2506622602, K=0.0711880819, L=0.295781467, M=0.1594211975, N=0.1213205339, O=0.1132993416, P=0.02907682218, Q=0.08923576463, R=0.5494516744, S=0.3800039865, T=0.6858119439, U=0.7640185691, V=0.4271284914, W=0.5755205494, X=0.4782635925, Y=0.6968410834, Z=0.5735152513, AA=0.5454410782, AB=0.7469735354, AC=0.7239126075, AD=0.7399549921, AE=0.6587404198, AF=0.6577377708, AG=0.3850172317, AH=0.492300679, AI=0.8041245307, AJ=0.3499245152, AK=0.2005298082, AL=0.5223801503, AM=0.663753665, AN=0.6015894245, AO=0.5424331311, AP=0.4531973664, AQ=0.6617483669, AR=0.1644344427, AS=0.08723046655
[69] E="Estimated proportion of children who receive the 1st dose of the measles vaccine according to the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I60*(1+$H$64)   <- as written in I69  fmt 0%
        values: I=0.2225880871, J=0.3248582892, K=0.1042755002, L=0.4321417366, M=0.2416384188, N=0.2115589476, O=0.2556755054, P=0.098259606, Q=0.1624291446, R=0.7058649247, S=0.4892927319, T=0.638687439, U=0.7519867806, V=0.5173669051, W=0.5374198859, X=0.5825390927, Y=0.7389523431, Z=0.638687439, AA=0.5775258475, AB=0.8632808241, AC=0.8031218817, AD=0.8141510211, AE=0.7650212181, AF=0.7479761844, AG=0.6517218765, AH=0.6707722083, AI=0.8823311559, AJ=0.4983165733, AK=0.3128265007, AL=0.5885549869, AM=0.7239126075, AN=0.6717748573, AO=0.5324066407, AP=0.6547298236, AQ=0.7088728718, AR=0.2927735199, AS=0.147389409
[71] C="Ratio of 2017 MICS coverage results to 2021 MICS coverage results"
[72] E="Ratio of BCG vaccine coverage from the 2017 MICS survey to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I65/I44   <- as written in I72  fmt 0%
        values: I=0.8402318209, J=0.9232733269, K=0.4036915334, L=0.6590152828, M=0.5596235598, N=0.5015520324, O=0.3558235797, P=0.4843297033, Q=0.3745185124, R=0.9637246708, S=0.8073038435, T=0.9639108039, U=1.049987733, V=0.8363572239, W=0.8138219961, X=1.245499154, Y=0.9486419051, Z=0.9701646523, AA=0.83193252, AB=1.049078953, AC=0.8749118805, AD=0.9417283808, AE=0.9203531555, AF=1.010860704, AG=0.7952170346, AH=0.998574263, AI=0.985433043, AJ=0.8066384101, AK=0.5719822381, AL=1.107988087, AM=1.108012061, AN=0.9421249506, AO=0.9358017016, AP=0.9145686782, AQ=0.9093048408, AR=0.5591190725, AS=0.2170466888
[73] E="Ratio of 1st dose Penta vaccine coverage from the 2017 MICS survey to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I66/I45   <- as written in I73  fmt 0%
        values: I=0.8356371497, J=0.8258318676, K=0.318016491, L=0.6027375068, M=0.5088798562, N=0.5327907052, O=0.3399521598, P=0.3268276317, Q=0.3271057828, R=0.9264137123, S=0.7556811146, T=0.9316450986, U=1.081065246, V=0.79073893, W=0.846433306, X=1.260759838, Y=0.8980906925, Z=0.9358241784, AA=0.8053192269, AB=0.9622461937, AC=0.9219564769, AD=0.8630875675, AE=0.9703634171, AF=0.9374965669, AG=0.7399724786, AH=1.069308774, AI=1.014348704, AJ=0.7854772566, AK=0.5853268223, AL=1.067399925, AM=1.042271109, AN=0.9104125359, AO=0.9152498216, AP=0.8749245237, AQ=0.9164087848, AR=0.5027728388, AS=0.2374461258
[74] E="Ratio of 2nd dose Penta vaccine coverage from the 2017 MICS survey to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I67/I46   <- as written in I74  fmt 0%
        values: I=0.6711136882, J=0.5691233825, K=0.1597889734, L=0.4893787606, M=0.4452786058, N=0.3932317482, O=0.2863432996, P=0.2829885876, Q=0.2694835755, R=0.798746679, S=0.7562704944, T=0.8930579188, U=1.094307226, V=0.6627317754, W=0.7997313003, X=1.412492196, Y=0.8388166834, Z=0.8448427504, AA=0.6695857398, AB=0.9495125383, AC=0.8505585692, AD=0.8139157883, AE=0.8256496602, AF=0.7703474412, AG=0.6441079122, AH=0.9576037675, AI=0.95133259, AJ=0.6918096943, AK=0.6165218015, AL=1.016882333, AM=1.048328127, AN=0.7458992757, AO=1.012262317, AP=0.733976325, AQ=0.8369444337, AR=0.3066904236, AS=0.1589212055
[75] E="Ratio of 3rd dose Penta vaccine coverage from the 2017 MICS survey to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I68/I47   <- as written in I75  fmt 0%
        values: I=0.5918488279, J=0.6587791008, K=0.1456873782, L=0.4898781904, M=0.3755040874, N=0.2940841073, O=0.2053573473, P=0.2525128936, Q=0.359353374, R=0.7316488531, S=0.7040991918, T=0.9369623194, U=1.036717807, V=0.6076533381, W=0.9152413851, X=1.586847838, Y=0.9279123228, Z=0.8194118761, AA=0.5519060414, AB=0.9020573806, AC=0.8515554021, AD=0.81386789, AE=0.8264863834, AF=0.7397317759, AG=0.608411686, AH=0.8923049337, AI=0.9481441263, AJ=0.6471650692, AK=0.5082965651, AL=1.263196962, AM=1.058929525, AN=0.7371859385, AO=0.9520689458, AP=0.6920605404, AQ=0.8462063942, AR=0.3133978134, AS=0.1356961811
[76] E="Ratio of measles vaccine coverage from the 2017 MICS survey to the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I69/I51   <- as written in I76  fmt 0%
        values: I=0.7217481161, J=0.8840205219, K=0.1862966015, L=0.7611629004, M=0.5958616301, N=0.4834865748, O=0.4040233852, P=0.5137787165, Q=0.3526473169, R=0.9411833647, S=0.7971549524, T=0.8859114952, U=1.11923722, V=0.7781530487, W=0.7892948662, X=1.503310076, Y=0.9271239948, Z=0.8713883559, AA=0.6248908757, AB=1.080397725, AC=0.8487584453, AD=1.021471755, AE=0.853659944, AF=0.9920355883, AG=0.9002403203, AH=1.043456841, AI=1.021069438, AJ=0.879272233, AK=0.5721967047, AL=1.04962333, AM=1.095409904, AN=0.8344535277, AO=0.870235332, AP=0.9301248709, AQ=0.8368207717, AR=0.4470833579, AS=0.20644825
[77] E="Average ratio across vaccine doses" | F="%" | G="calc" | H="-"
    I:AS  =AVERAGE(I72:I76)   <- as written in I77  fmt 0%
        values: I=0.7321159206, J=0.7722056399, K=0.2426961955, L=0.6004345282, M=0.4970295479, N=0.4410290336, O=0.3182999543, P=0.3720875065, Q=0.3366217123, R=0.872343456, S=0.7641019193, T=0.9222975272, U=1.076263046, V=0.7351268632, W=0.8329045708, X=1.401781821, Y=0.9081171197, Z=0.8883263626, AA=0.6967268808, AB=0.9886585581, AC=0.8695481548, AD=0.8908142764, AE=0.8793025121, AF=0.8900944153, AG=0.7375898863, AH=0.9922497158, AI=0.9840655803, AJ=0.7620725327, AK=0.5708648263, AL=1.101018127, AM=1.070590145, AN=0.8340152457, AO=0.9371236235, AP=0.8291309876, AQ=0.8691370451, AR=0.4258127013, AS=0.1911116903
[79] C="Extrapolated 2017 vaccination coverage for the PCV vaccine"
[80] E="Extrapolated proportion of children who receive the 1st dose of the PCV vaccine based on the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I48*I$77   <- as written in I80  fmt 0%
        values: I=0.3042240121, J=0.4036165946, K=0.14726554, L=0.4328761881, M=0.2707363996, N=0.2287507265, O=0.1899539713, P=0.08122077391, Q=0.1547107003, R=0.7756503895, S=0.5715278974, T=0.7785099373, U=0.8933846806, V=0.5675213613, W=0.6571840349, X=0.7565449388, Y=0.8465587163, Z=0.7044712501, AA=0.6920536769, AB=0.8860024179, AC=0.8323712508, AD=0.8785954314, AE=0.803849291, AF=0.8333227314, AG=0.6255527031, AH=0.6318931399, AI=0.9104614345, AJ=0.5410134791, AK=0.3286749997, AL=0.7132869718, AM=0.7729013176, AN=0.7566024249, AO=0.7046969058, AP=0.6525461539, AQ=0.7788912735, AR=0.3018682318, AS=0.137779718
[81] E="Extrapolated proportion of children who receive the 2nd dose of the PCV vaccine based on the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I49*I$77   <- as written in I81  fmt 0%
        values: I=0.2785665653, J=0.361089942, K=0.1348719054, L=0.3889873524, M=0.2319175776, N=0.1938640327, O=0.181348674, P=0.05290527475, Q=0.119656424, R=0.7433316233, S=0.5118502857, T=0.7535754553, U=0.8082491079, V=0.5527996658, W=0.5929668132, X=0.530563983, Y=0.8347378105, Z=0.6528811838, AA=0.6906584074, AB=0.8464045444, AC=0.7792596961, AD=0.8554040799, AE=0.767750911, AF=0.8128238834, AG=0.5310181742, AH=0.6030804024, AI=0.8730182153, AJ=0.4837835624, AK=0.2846611302, AL=0.6239882937, AM=0.7032222807, AN=0.6914644678, AO=0.5874038123, AP=0.5703552261, AQ=0.7423399511, AR=0.2639215191, AS=0.13031665
[82] E="Extrapolated proportion of children who receive the 3rd dose of the PCV vaccine based on the 2017 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =I50*I$77   <- as written in I82  fmt 0%
        values: I=0.2294508814, J=0.285315179, K=0.1173750096, L=0.3547179875, M=0.1985732049, N=0.1726670542, O=0.1717872325, P=0.03725723574, Q=0.09033217361, R=0.580864312, S=0.4116225018, T=0.6510670294, U=0.7931617912, V=0.4894963752, W=0.4695363092, X=0.4281005683, Y=0.6656079273, Z=0.6164123438, AA=0.6885655031, AB=0.7662188508, AC=0.7226654165, AD=0.8081294019, AE=0.7008368408, AF=0.7620223907, AG=0.4586401755, AH=0.5285647019, AI=0.7872929504, AJ=0.3868742368, AK=0.2263570433, AL=0.436571315, AM=0.6539109622, AN=0.5753852878, AO=0.5348565064, AP=0.506428949, AQ=0.6866426981, AR=0.2148892498, AS=0.120748614
[84] A="Estimated baseline vaccination coverage among target populations for New Incentives program"
[86] C="Weighting of coverage estimates from different sources for the BCG, Penta, and PCV vaccines"
[87] E="Weight placed on the results of New Incentives' coverage surveys for estimating BCG, Penta, and PCV coverage" | F="%" | G="feed"
    H:AS  =H12   <- as written in H87
        values: H=-, I=1, J=1, K=1, L=1, M=1, N=0.5294117647, O=1, P=0.9130434783, Q=0.1071428571, R=0, S=1, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0.84375, AS=0
[88] E="Weight placed on the results of the 2021 MICS survey for estimating BCG, Penta, and PCV coverage" | F="%" | G="calc" | H="-"
    I:AS  =1-I87   <- as written in I88  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0.4705882353, O=0, P=0.08695652174, Q=0.8928571429, R=1, S=0, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1, AI=1, AJ=1, AK=1, AL=1, AM=1, AN=1, AO=1, AP=1, AQ=1, AR=0.15625, AS=1
[90] C="Estimated baseline coverage for the BCG and Penta vaccines"
[91] E="Baseline proportion of children in the target population who receive the BCG vaccine" | F="%" | G="calc" | H="-"
    I:Q,S:AS  =IF(I23="-",I44,(I23*I87)+(I44*I88))   <- as written in I91  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.5535377178, J=0.72328382, K=0.611188258, L=0.775689378, M=0.628925044, N=0.4945541583, O=0.392019086, P=0.3481595916, Q=0.4767759004, S=0.8969986928, T=0.8571154159, U=0.8450997793, V=0.7900281112, W=0.8180645968, X=0.6488443803, Y=0.9322131451, Z=0.8360880518, AA=0.9942939346, AB=0.9242027207, AC=0.9912900254, AD=0.9922913285, AE=0.9532405093, AF=0.948233994, AG=0.9242027207, AH=0.7239421095, AI=0.9452300849, AJ=0.7930320204, AK=0.6678691384, AL=0.7239421095, AM=0.7519785951, AN=0.9312118421, AO=0.8260750212, AP=0.8781427801, AQ=0.9041766596, AR=0.7637037039, AS=0.7529798981
    R  =IF(R23="-",R44,(R23*R$87)+(R44*R$88))   <- as written in R91  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.9061792657
[92] E="Baseline proportion of children in the target population who receive the 1st dose of the Penta vaccine" | F="%" | G="calc" | H="-"
    I:AS  =IF(I24="-",I45,(I24*I$87)+(I45*I$88))   <- as written in I92  fmt 0%
        values: I=0.495582762, J=0.673312782, K=0.573844532, L=0.74159805, M=0.579537486, N=0.4580575853, O=0.325885652, P=0.2706557576, Q=0.4170435707, R=0.8831492954, S=0.8691092542, T=0.8631232343, U=0.8300802334, V=0.7760098684, W=0.8090528692, X=0.5797544694, Y=0.9322131451, Z=0.8110554754, AA=0.9922913285, AB=0.9232014176, AC=0.947232691, AD=0.9862835102, AE=0.9061792657, AF=0.9422261757, AG=0.8631232343, AH=0.6638639261, AI=0.9252040237, AJ=0.7199368973, AK=0.6218091978, AL=0.6678691384, AM=0.7349564431, AN=0.9151909932, AO=0.7569851103, AP=0.8010424448, AQ=0.8971675382, AR=0.737458661, AS=0.7389616553
[93] E="Baseline proportion of children in the target population who receive the 2nd dose of the Penta vaccine" | F="%" | G="calc" | H="-"
    I:AS  =IF(I25="-",I46,(I25*I$87)+(I46*I$88))   <- as written in I93  fmt 0%
        values: I=0.4519370496, J=0.631494368, K=0.517475334, L=0.670351118, M=0.498605792, N=0.4193159035, O=0.234385928, P=0.251602386, Q=0.3290409239, R=0.8611206282, S=0.7939166896, T=0.8240724151, U=0.7549825042, V=0.7609903226, W=0.7459707767, X=0.4535902844, Y=0.9191962054, Z=0.7559838073, AA=0.9912900254, AB=0.9091831748, AC=0.9442287818, AD=0.9682600552, AE=0.8731362648, AF=0.9332144482, AG=0.7409642614, AH=0.6418352589, AI=0.9021740535, AJ=0.6478430772, AK=0.4976476188, AL=0.5807557725, AM=0.6828886842, AN=0.8831492954, AO=0.642836562, AP=0.7800150806, AQ=0.8721349618, AR=0.6715484762, AS=0.7129277759
[94] E="Baseline proportion of children in the target population who receive the 3rd dose of the Penta vaccine" | F="%" | G="calc" | H="-"
    I:AS  =IF(I26="-",I47,(I26*I$87)+(I47*I$88))   <- as written in I94  fmt 0%
        values: I=0.3613680768, J=0.501987964, K=0.396805634, L=0.579358418, M=0.38185245, N=0.3529426851, O=0.141295718, P=0.1796970626, Q=0.231105241, R=0.750977292, S=0.700363116, T=0.7319525339, U=0.7369590492, V=0.7029147453, W=0.6288183192, X=0.3013922199, Y=0.750977292, Z=0.6999108361, AA=0.9882861163, AB=0.8280776273, AC=0.8501062945, AD=0.9091831748, AE=0.7970372326, AF=0.8891571137, AG=0.6328235314, AH=0.5517179839, AI=0.8481036884, AJ=0.5407036502, AK=0.3945134041, AL=0.4135381621, AM=0.6268157131, AN=0.8160619906, AO=0.5697414389, AP=0.6548521986, AQ=0.7820176867, AR=0.5656656075, AS=0.642836562
[96] C="Estimated baseline coverage for the PCV vaccine"
[97] E="Average coverage rate for the Penta vaccine across doses from the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =AVERAGE(I45:I47)   <- as written in I97  fmt 0%
        values: I=0.3711496661, J=0.4786228608, K=0.5560569638, L=0.6655327646, M=0.4816267699, N=0.4699449009, O=0.5774180956, P=0.1959216313, Q=0.3507898373, R=0.8317490719, S=0.6525158248, T=0.8063827278, U=0.7740072623, V=0.7466383121, W=0.7279473217, X=0.4449123245, Y=0.8674622142, Z=0.7556500396, AA=0.9906224901, AB=0.8868207399, AC=0.9138559224, AD=0.9545755801, AE=0.8587842544, AF=0.9215325792, AG=0.745637009, AH=0.6191390563, AI=0.8918272552, AJ=0.6361612082, AK=0.5046567402, AL=0.5540543577, AM=0.6815536135, AN=0.8714674264, AO=0.6565210371, AP=0.7453032413, AQ=0.8504400622, AR=0.6314884607, AS=0.6982419977
[98] E="Average coverage rate for the PCV vaccine across doses from the 2021 MICS survey" | F="%" | G="calc" | H="-"
    I:AS  =AVERAGE(I48:I50)   <- as written in I98  fmt 0%
        values: I=0.3698145953, J=0.4532565167, K=0.5487140747, L=0.6531833602, M=0.4702786686, N=0.4499188398, O=0.5687401358, P=0.1535331353, Q=0.3611366355, R=0.8023775155, S=0.6521820571, T=0.7890268081, U=0.7726721915, V=0.7299499278, W=0.6882289672, X=0.4078641115, Y=0.8614543958, Z=0.7406304938, AA=0.9909562578, AB=0.8424296378, AC=0.8948311644, AD=0.9512379032, AE=0.8614543958, AF=0.9018402858, AG=0.7299499278, AH=0.5924376415, AI=0.870799891, AJ=0.6174702179, AK=0.4903047298, AL=0.5370322057, AM=0.6631963908, AN=0.8087191016, AO=0.6498456833, AP=0.6952380885, AQ=0.8467686177, AR=0.6111286318, AS=0.6782159366
[99] E="Estimated difference between PCV vaccine coverage and Penta vaccine coverage" | F="%" | G="calc" | H="-"
    I:AS  =(I98-I97)/I97   <- as written in I99  fmt 0%
        values: I=-0.003597122302, J=-0.0529986053, K=-0.01320528211, L=-0.018555667, M=-0.02356202356, N=-0.04261363636, O=-0.01502890173, P=-0.2163543441, Q=0.02949571836, R=-0.03531300161, S=-0.0005115089514, T=-0.02152317881, U=-0.001724881414, V=-0.02235136343, W=-0.05456212746, X=-0.0832708177, Y=-0.006925740669, Z=-0.01987632509, AA=0.0003369272237, AB=-0.05005645465, AC=-0.02081811541, AD=-0.003496503497, AE=0.003109211038, AF=-0.02136906918, AG=-0.02103849597, AH=-0.04312668464, AI=-0.02357784431, AJ=-0.02938090241, AK=-0.02843915344, AL=-0.03072289157, AM=-0.02693437806, AN=-0.07200306396, AO=-0.01016776817, AP=-0.06717420511, AQ=-0.00431711146, AR=-0.0322410148, AS=-0.02868068834
[100] E="Extrapolated proportion of children surveyed in New Incentives' coverage surveys who received the 1st dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AS  =IF(I24="-","-",I24*(1+I$99))   <- as written in I100  fmt 0%
        values: I=0.4938000902, J=0.6376281436, K=0.5662667531, L=0.7278372035, M=0.5658824101, N=0.3767266399, O=0.3209879486, P=0.210775749, Q=0.1415764571, R=-, S=0.868664697, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=0.7175401943, AS=-
[101] E="Extrapolated proportion of children surveyed in New Incentives' coverage surveys who received the 2nd dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AS  =IF(I25="-","-",I25*(1+I$99))   <- as written in I101  fmt 0%
        values: I=0.4503113768, J=0.5980260472, K=0.5106419262, L=0.6579123059, M=0.4868576306, N=0.3612019365, O=0.2308633649, P=0.2021945861, Q=0.129251952, R=-, S=0.7935105941, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=0.6530687372, AS=-
[102] E="Extrapolated proportion of children surveyed in New Incentives' coverage surveys who received the 3rd dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AS  =IF(I26="-","-",I26*(1+I$99))   <- as written in I102  fmt 0%
        values: I=0.3600681916, J=0.475383302, K=0.3915657037, L=0.5686080361, M=0.3728552336, N=0.2871872698, O=0.1391721985, P=0.1456361693, Q=0.09020709153, R=-, S=0.700004874, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=0.5547726925, AS=-
[103] E="Baseline proportion of children in the target population who receive the 1st dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AS  =IF(I100="-",I48,(I100*I$87)+(I48*I$88))   <- as written in I103  fmt 0%
        values: I=0.4938000902, J=0.6376281436, K=0.5662667531, L=0.7278372035, M=0.5658824101, N=0.4435258602, O=0.3209879486, P=0.2114286461, Q=0.425524355, R=0.8891571137, S=0.868664697, T=0.8440984762, U=0.8300802334, V=0.7720046562, W=0.7890268081, X=0.5397023472, Y=0.9322131451, Z=0.7930320204, AA=0.9932926316, AB=0.8961662351, AC=0.9572457215, AD=0.9862835102, AE=0.9141896901, AF=0.9362183574, AG=0.8481036884, AH=0.6368287436, AI=0.9252040237, AJ=0.7099238667, AK=0.5757492572, AL=0.6478430772, AM=0.7219395034, AN=0.9071805687, AO=0.7519785951, AP=0.787024202, AQ=0.8961662351, AR=0.7161936895, AS=0.7209382003
[104] E="Baseline proportion of children in the target population who receive the 2nd dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AS  =IF(I101="-",I49,(I101*I$87)+(I49*I$88))   <- as written in I104  fmt 0%
        values: I=0.4503113768, J=0.5980260472, K=0.5106419262, L=0.6579123059, M=0.4868576306, N=0.3980819859, O=0.2308633649, P=0.1969763642, Q=0.3312257314, R=0.8521089007, S=0.7935105941, T=0.8170632937, U=0.750977292, V=0.7519785951, W=0.7119264728, X=0.3784925552, Y=0.9191962054, Z=0.7349564431, AA=0.9912900254, AB=0.8561141129, AC=0.8961662351, AD=0.9602496307, AE=0.8731362648, AF=0.9131883871, AG=0.7199368973, AH=0.607790955, AI=0.8871545076, AJ=0.6348261375, AK=0.4986489219, AL=0.5667375297, AM=0.6568548047, AN=0.8290789304, AO=0.6268157131, AP=0.6878951995, AQ=0.8541115068, AR=0.647871527, AS=0.6818873811
[105] E="Baseline proportion of children in the target population who receive the 3rd dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AS  =IF(I102="-",I50,(I102*I$87)+(I50*I$88))   <- as written in I105  fmt 0%
        values: I=0.3600681916, J=0.475383302, K=0.3915657037, L=0.5686080361, M=0.3728552336, N=0.3362800816, O=0.1391721985, P=0.1416791376, Q=0.2492625625, R=0.6658665322, S=0.700004874, T=0.7059186545, U=0.7369590492, V=0.6658665322, W=0.5637336205, X=0.3053974321, Y=0.732953837, Z=0.6939030178, AA=0.9882861163, AB=0.7750085653, AC=0.8310815365, AD=0.9071805687, AE=0.7970372326, AF=0.8561141129, AG=0.6218091978, AH=0.5326932258, AI=0.8000411417, AJ=0.5076606494, AK=0.3965160102, AL=0.3965160102, AM=0.6107948642, AN=0.6898978056, AO=0.5707427419, AP=0.6107948642, AQ=0.7900281112, AR=0.546942075, AS=0.6318222283
[107] C="Weighting of coverage estimates from different sources for the rotavirus vaccine"
[108] E="Weight placed on estimated coverage for the Penta vaccine for estimating rotavirus vaccine coverage" | F="%" | G="input"
    H:AS  =Inputs!H75   <- as written in H108  fmt 0%
        values: H=0.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[109] E="Weight placed on estimated coverage for the PCV vaccine for estimating rotavirus vaccine coverage" | F="%" | G="input"
    H:AS  =Inputs!H76   <- as written in H109  fmt 0%
        values: H=0.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[110] E="Baseline proportion of children in the target popullation who receive the 1st dose of the rotavirus vaccine" | F="%" | G="calc" | H="-"
    I:AS  =(I92*$H$108)+(I103*$H$109)   <- as written in I110  fmt 0%
        values: I=0.4946914261, J=0.6554704628, K=0.5700556425, L=0.7347176268, M=0.572709948, N=0.4507917227, O=0.3234368003, P=0.2410422018, Q=0.4212839628, R=0.8861532046, S=0.8688869756, T=0.8536108552, U=0.8300802334, V=0.7740072623, W=0.7990398387, X=0.5597284083, Y=0.9322131451, Z=0.8020437479, AA=0.99279198, AB=0.9096838264, AC=0.9522392063, AD=0.9862835102, AE=0.9101844779, AF=0.9392222665, AG=0.8556134614, AH=0.6503463349, AI=0.9252040237, AJ=0.714930382, AK=0.5987792275, AL=0.6578561078, AM=0.7284479732, AN=0.911185781, AO=0.7544818527, AP=0.7940333234, AQ=0.8966668866, AR=0.7268261753, AS=0.7299499278
[111] E="Estimated proportion of children in the target population who receive the 2nd dose of the rotavirus vaccine" | F="%" | G="calc" | H="-"
    I:AS  =(I93*$H$108)+(I104*$H$109)   <- as written in I111  fmt 0%
        values: I=0.4511242132, J=0.6147602076, K=0.5140586301, L=0.6641317119, M=0.4927317113, N=0.4086989447, O=0.2326246465, P=0.2242893751, Q=0.3301333276, R=0.8566147644, S=0.7937136419, T=0.8205678544, U=0.7529798981, V=0.7564844588, W=0.7289486248, X=0.4160414198, Y=0.9191962054, Z=0.7454701252, AA=0.9912900254, AB=0.8826486439, AC=0.9201975085, AD=0.9642548429, AE=0.8731362648, AF=0.9232014176, AG=0.7304505794, AH=0.6248131069, AI=0.8946642805, AJ=0.6413346074, AK=0.4981482704, AL=0.5737466511, AM=0.6698717445, AN=0.8561141129, AO=0.6348261375, AP=0.73395514, AQ=0.8631232343, AR=0.6597100016, AS=0.6974075785
[113] C="Weighting of coverage estimates from different sources for the measles vaccine"
[114] E="Weight placed on the results of New Incentives' coverage surveys for estimating measles vaccine coverage" | F="%" | G="input"
    H:AS  =Inputs!H83   <- as written in H114  fmt 0%
        values: H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[115] E="Weight placed on the results of the 2021 MICS survey for estimating measles vaccine coverage" | F="%" | G="input"
    H:AS  =Inputs!H84   <- as written in H115  fmt 0%
        values: H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[117] C="Estimated baseline coverage for the measles vaccine"
[118] E="Baseline proportion of children in the target population who receive the 1st dose of the measles vaccine" | F="%" | G="calc" | H="-"
    I:AS  =IF(I27="-",I51,(I27*$H114)+(I51*$H115))   <- as written in I118  fmt 0%
        values: I=0.3084013412, J=0.3674782216, K=0.5597284083, L=0.5677388328, M=0.4055277377, N=0.4375694355, O=0.6328235314, P=0.1912488837, Q=0.4605994058, R=0.7499759889, S=0.6137987733, T=0.7209382003, U=0.6718743506, V=0.6648652292, W=0.6808860781, X=0.3875042827, Y=0.7970372326, Z=0.732953837, AA=0.9242027207, AB=0.7990398387, AC=0.9462313879, AD=0.7970372326, AE=0.8961662351, AF=0.7539812012, AG=0.7239421095, AH=0.642836562, AI=0.8641245373, AJ=0.5667375297, AK=0.5467114686, AL=0.5607297114, AM=0.660860017, AN=0.805047657, AO=0.6117961672, AP=0.7039160484, AQ=0.8471023854, AR=0.6548521986, AS=0.7139290789
[120] A="Estimated vaccination coverage for populations represented by GBD 2021"
[122] C="Average vaccination coverage across the 2017 and 2021 MICS surveys, adjusted for self-report bias"
[123] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the BCG vaccine" | F="%" | G="calc" | H="-"
    I:AS  =AVERAGE(I44,I65)   <- as written in I123  fmt 0%
        values: I=0.4523656027, J=0.5681049406, K=0.4462527975, L=0.6486896469, M=0.4708392348, N=0.4277482077, O=0.4317137134, P=0.2504354618, Q=0.3495826351, R=0.8897432901, S=0.7564374042, T=0.8416491128, U=0.8662220902, V=0.7253869145, W=0.7419117799, X=0.7284897536, Y=0.9082747996, Z=0.8236155629, AA=0.9107396966, AB=0.9468821716, AC=0.9292907229, AD=0.9633801173, AE=0.91527921, AF=0.9533832385, AG=0.8295722338, AH=0.723426034, AI=0.9383455219, AJ=0.7163610542, AK=0.5249392114, AL=0.7630306711, AM=0.792589974, AN=0.9042648764, AO=0.7995587158, AP=0.8406323309, AQ=0.8631744365, AR=0.554989071, AS=0.4582058459
[124] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 1st dose of the Penta vaccine" | F="%" | G="calc" | H="-"
    I:AS  =AVERAGE(I45,I66)   <- as written in I124  fmt 0%
        values: I=0.388743152, J=0.4954451888, K=0.4051583197, L=0.5825518247, M=0.4147272301, N=0.4067188246, O=0.3991552123, P=0.191312145, Q=0.2989878921, R=0.8506554563, S=0.6592383245, T=0.8336238825, U=0.8637255625, V=0.6948155407, W=0.7469310821, X=0.6553428101, Y=0.8847125471, Z=0.7850303996, AA=0.895701307, AB=0.9057742339, AC=0.9102700028, AD=0.9187662729, AE=0.8927512372, AF=0.9127799903, AG=0.7509053366, AH=0.6868697235, AI=0.931841763, AJ=0.6427154781, AK=0.4928853998, AL=0.6903763032, AM=0.7504901551, AN=0.874196173, AO=0.7249077988, AP=0.7509470622, AQ=0.8596698758, AR=0.5379413453, AS=0.4572126187
[125] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 2nd dose of the Penta vaccine" | F="%" | G="calc" | H="-"
    I:AS  =AVERAGE(I46,I67)   <- as written in I125  fmt 0%
        values: I=0.3145787537, J=0.4022190178, K=0.3274866686, L=0.4958637353, M=0.3400830429, N=0.3250459993, O=0.3761016873, P=0.1181887562, Q=0.2243558188, R=0.7744689351, S=0.5856001514, T=0.7800084055, U=0.7905826569, V=0.632661395, W=0.671273478, X=0.5471415107, Y=0.8451166589, Z=0.6973356231, AA=0.8275218452, AB=0.8862319995, AC=0.8736753317, AD=0.8781711006, AE=0.7970204626, AF=0.8260569052, AG=0.6091126024, AH=0.6282295605, AI=0.8802208162, AJ=0.5480135992, AK=0.4022291127, AL=0.5856580288, AM=0.6993900497, AN=0.7709448576, AO=0.6467778947, AP=0.6762638415, AQ=0.8010317317, AR=0.4271903519, AS=0.4131135587
[126] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 3rd dose of the Penta vaccine" | F="%" | G="calc" | H="-"
    I:AS  =AVERAGE(I47,I68)   <- as written in I126  fmt 0%
        values: I=0.2494489645, J=0.3155787107, K=0.2799119866, L=0.4497836049, M=0.2919868466, N=0.2669286965, O=0.3325086627, P=0.07211333681, Q=0.1687794613, R=0.6502144832, S=0.4598531668, T=0.7088822389, U=0.7504888092, V=0.5650216183, W=0.6021694343, X=0.3898279062, Y=0.7239091877, Z=0.6367130437, AA=0.7668635972, AB=0.7875255814, AC=0.787009451, AD=0.8245690835, AE=0.7278888262, AF=0.7734474422, AG=0.5089203815, AH=0.5220093314, AI=0.8261141096, AJ=0.4453140827, AK=0.2975216061, AL=0.4679591562, AM=0.645284689, AN=0.7088257076, AO=0.556087285, AP=0.5540247825, AQ=0.7218830268, AR=0.344558622, AS=0.3650335143
[127] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 1st dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AS  =AVERAGE(I48,I80)   <- as written in I127  fmt 0%
        values: I=0.3598823902, J=0.4631483949, K=0.377027596, L=0.5769071942, M=0.4077226311, N=0.3737128548, O=0.3933652964, P=0.1497524201, Q=0.3071544015, R=0.8324037516, S=0.6597506401, T=0.8113042068, U=0.861732457, V=0.6697630087, W=0.7231054215, X=0.648123643, Y=0.8893859307, Z=0.7487516352, AA=0.8426731542, AB=0.8910843265, AC=0.8948084862, AD=0.9324394708, AE=0.8590194906, AF=0.8847705444, AG=0.7368281958, AH=0.6343609418, AI=0.9178327291, AJ=0.6254686729, AK=0.4522121285, AL=0.6805650245, AM=0.7474204105, AN=0.8318914968, AO=0.7283377504, AP=0.719785178, AQ=0.8375287543, AR=0.5053953977, AS=0.4293589592
[128] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 2nd dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AS  =AVERAGE(I49,I81)   <- as written in I128  fmt 0%
        values: I=0.3295308633, J=0.4143492346, K=0.3452975508, L=0.5184152148, M=0.3492624009, N=0.3167180371, O=0.3755450564, P=0.09754515435, Q=0.2375595044, R=0.797720262, S=0.5908610151, T=0.7853193745, U=0.7796132, V=0.6523891304, W=0.652446643, X=0.4545282691, Y=0.876967008, Z=0.6939188134, AA=0.8409742164, AB=0.8512593287, AC=0.8377129656, AD=0.9078268553, AE=0.8204435879, AF=0.8630061353, AG=0.6254775357, AH=0.6054356787, AI=0.8800863615, AJ=0.55930485, AK=0.391655026, AL=0.5953629117, AM=0.6800385427, AN=0.7602716991, AO=0.6071097627, AP=0.6291252128, AQ=0.798225729, AR=0.4418640554, AS=0.4061020156
[129] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 3rd dose of the PCV vaccine" | F="%" | G="calc" | H="-"
    I:AS  =AVERAGE(I50,I82)   <- as written in I129  fmt 0%
        values: I=0.271429369, J=0.3273980033, K=0.3005021928, L=0.4727433953, M=0.2990465621, N=0.2820882745, O=0.3557447898, P=0.06869377067, Q=0.1793406963, R=0.6233654221, S=0.475161773, T=0.678492842, U=0.7650604202, V=0.5776814537, W=0.5166349649, X=0.3667490002, Y=0.6992808822, Z=0.6551576808, AA=0.8384258097, AB=0.7706137081, AC=0.7768734765, AD=0.8576549853, AE=0.7489370367, AF=0.8090682518, AG=0.5402246866, AH=0.5306289639, AI=0.7936670461, AJ=0.4472674431, AK=0.3114365267, AL=0.4165436626, AM=0.6323529132, AN=0.6326415467, AO=0.5527996242, AP=0.5586119066, AQ=0.7383354046, AR=0.359772995, AS=0.3762854212
[130] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 1st dose of the rotavirus vaccine"
    F:AS  =Inputs!F79   <- as written in F130
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[131] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 2nd dose of the rotavirus vaccine"
    F:AS  =Inputs!F80   <- as written in F131
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[132] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 1st dose of the measles vaccine" | F="%" | G="calc" | H="-"
    I:AS  =AVERAGE(I51,I69)   <- as written in I132  fmt 0%
        values: I=0.2654947142, J=0.3461682554, K=0.3320019543, L=0.4999402847, M=0.3235830783, N=0.3245641915, O=0.4442495184, P=0.1447542448, Q=0.3115142752, R=0.7279204568, S=0.5515457526, T=0.6798128197, U=0.7119305656, V=0.5911160671, W=0.609152982, X=0.4850216877, Y=0.7679947878, Z=0.685820638, AA=0.7508642841, AB=0.8311603314, AC=0.8746766348, AD=0.8055941269, AE=0.8305937266, AF=0.7509786928, AG=0.687831993, AH=0.6568043851, AI=0.8732278466, AJ=0.5325270515, AK=0.4297689847, AL=0.5746423492, AM=0.6923863122, AN=0.7384112572, AO=0.5721014039, AP=0.679322936, AQ=0.7779876286, AR=0.4738128593, AS=0.430659244
[134] C="Proportion of vaccine efficacy provided by individual doses"
[135] E="Proportion of total Penta vaccine efficacy provided by the 1st dose"
    F:AS  =Inputs!F87   <- as written in F135
        values: F=%, G=input, H=0.35, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[136] E="Proportion of total Penta vaccine efficacy provided by the 2nd dose"
    F:AS  =Inputs!F88   <- as written in F136
        values: F=%, G=input, H=0.55, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[137] E="Proportion of total Penta vaccine efficacy provided by the 3rd dose"
    F:AS  =Inputs!F89   <- as written in F137
        values: F=%, G=input, H=0.1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[138] E="Proportion of total PCV vaccine efficacy provided by the 1st dose"
    F:AS  =Inputs!F90   <- as written in F138
        values: F=%, G=input, H=0.35, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[139] E="Proportion of total PCV vaccine efficacy provided by the 2nd dose"
    F:AS  =Inputs!F91   <- as written in F139
        values: F=%, G=input, H=0.55, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[140] E="Proportion of total PCV vaccine efficacy provided by the 3rd dose"
    F:AS  =Inputs!F92   <- as written in F140
        values: F=%, G=input, H=0.1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[141] E="Proportion of total rotavirus vaccine efficacy provided by the 1st dose"
    F:AS  =Inputs!F93   <- as written in F141
        values: F=%, G=input, H=0.85, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[142] E="Proportion of total rotavirus vaccine efficacy provided by the 2nd dose"
    F:AS  =Inputs!F94   <- as written in F142
        values: F=%, G=input, H=0.15, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[143] E="Proportion of total measles vaccine efficacy provided by the 1st dose"
    F:AS  =Inputs!F95   <- as written in F143
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-
[145] C="Vaccine coverage for populations under age 5 represented by GBD 2021, aggregated across doses"
[146] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the BCG vaccine" | G="feed"
    F,H:AS  =F123   <- as written in F146
        values: F=%, H=-, I=0.4523656027, J=0.5681049406, K=0.4462527975, L=0.6486896469, M=0.4708392348, N=0.4277482077, O=0.4317137134, P=0.2504354618, Q=0.3495826351, R=0.8897432901, S=0.7564374042, T=0.8416491128, U=0.8662220902, V=0.7253869145, W=0.7419117799, X=0.7284897536, Y=0.9082747996, Z=0.8236155629, AA=0.9107396966, AB=0.9468821716, AC=0.9292907229, AD=0.9633801173, AE=0.91527921, AF=0.9533832385, AG=0.8295722338, AH=0.723426034, AI=0.9383455219, AJ=0.7163610542, AK=0.5249392114, AL=0.7630306711, AM=0.792589974, AN=0.9042648764, AO=0.7995587158, AP=0.8406323309, AQ=0.8631744365, AR=0.554989071, AS=0.4582058459
[147] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the DTP vaccine, aggregated across doses" | F="%" | G="calc" | H="-"
    I:AS  =SUMPRODUCT(I124:I126,$H135:$H137)   <- as written in I147  fmt 0%
        values: I=0.3340233142, J=0.4261841469, K=0.3499142783, L=0.5215965535, M=0.3613988888, N=0.3478197579, O=0.3798111186, P=0.1391744003, Q=0.2449194087, R=0.7887087723, S=0.5987988135, T=0.7916612058, U=0.8121732891, V=0.6476513683, W=0.690843235, X=0.569280605, Y=0.8468544726, Z=0.721966537, AA=0.845318832, AB=0.8832011397, AC=0.8778168785, AD=0.8870192092, AE=0.8236130701, AF=0.8511490387, AG=0.6487208373, AH=0.6381315946, AI=0.8928774769, AJ=0.5708893052, AK=0.4234880625, AL=0.6105395375, AM=0.7118645505, AN=0.800870903, AO=0.6650543002, AP=0.6901790628, AQ=0.8136402117, AR=0.4576900266, AS=0.4237402253
[148] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the Hib vaccine, aggregated across doses" | F="%" | G="calc" | H="-"
    I:AS  =SUMPRODUCT(I124:I126,$H135:$H137)   <- as written in I148  fmt 0%
        values: I=0.3340233142, J=0.4261841469, K=0.3499142783, L=0.5215965535, M=0.3613988888, N=0.3478197579, O=0.3798111186, P=0.1391744003, Q=0.2449194087, R=0.7887087723, S=0.5987988135, T=0.7916612058, U=0.8121732891, V=0.6476513683, W=0.690843235, X=0.569280605, Y=0.8468544726, Z=0.721966537, AA=0.845318832, AB=0.8832011397, AC=0.8778168785, AD=0.8870192092, AE=0.8236130701, AF=0.8511490387, AG=0.6487208373, AH=0.6381315946, AI=0.8928774769, AJ=0.5708893052, AK=0.4234880625, AL=0.6105395375, AM=0.7118645505, AN=0.800870903, AO=0.6650543002, AP=0.6901790628, AQ=0.8136402117, AR=0.4576900266, AS=0.4237402253
[149] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the PCV vaccine, aggregated across doses" | F="%" | G="calc" | H="-"
    I:AS  =SUMPRODUCT(I127:I129,$H138:$H140)   <- as written in I149  fmt 0%
        values: I=0.3343437483, J=0.4227338176, K=0.3519235308, L=0.5343202257, M=0.3647018976, N=0.333203247, O=0.3798021137, P=0.112932559, Q=0.2560958376, R=0.7924239994, S=0.6034024596, T=0.7837314125, U=0.806899662, V=0.6509992202, W=0.6635960477, X=0.5135087231, Y=0.8635450183, Z=0.7092341878, AA=0.841314004, AB=0.8571335158, AC=0.8516124489, AD=0.9114240837, AE=0.8267944987, AF=0.8652298901, AG=0.6559249818, AH=0.6080788493, AI=0.8846556586, AJ=0.5712584473, AK=0.404828162, AL=0.6073017263, AM=0.6988536335, AN=0.7725756131, AO=0.6441085445, AP=0.65380487, AQ=0.8059927554, AR=0.4558909192, AS=0.4112602864
[150] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the rotavirus vaccine, aggregated across doses" | F="%" | G="calc" | H="-"
    I:AS  =SUMPRODUCT($H130:$H131,$H141:$H142)   <- as written in I150  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0
[151] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the measles vaccine" | G="calc"
    F,H  =F132   <- as written in F151  (pattern 1 of 2 in this row)
        values: F=%, H=-
    I:AS  =PRODUCT(I132,$H143)   <- as written in I151  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.2654947142, J=0.3461682554, K=0.3320019543, L=0.4999402847, M=0.3235830783, N=0.3245641915, O=0.4442495184, P=0.1447542448, Q=0.3115142752, R=0.7279204568, S=0.5515457526, T=0.6798128197, U=0.7119305656, V=0.5911160671, W=0.609152982, X=0.4850216877, Y=0.7679947878, Z=0.685820638, AA=0.7508642841, AB=0.8311603314, AC=0.8746766348, AD=0.8055941269, AE=0.8305937266, AF=0.7509786928, AG=0.687831993, AH=0.6568043851, AI=0.8732278466, AJ=0.5325270515, AK=0.4297689847, AL=0.5746423492, AM=0.6923863122, AN=0.7384112572, AO=0.5721014039, AP=0.679322936, AQ=0.7779876286, AR=0.4738128593, AS=0.430659244
```
