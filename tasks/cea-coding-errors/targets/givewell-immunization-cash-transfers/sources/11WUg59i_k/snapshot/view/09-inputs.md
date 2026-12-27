# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AS="Nigeria"
[3] A="Inputs" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kogi" | AH="Kwara" | AI="Lagos" | AJ="Nasarawa" | AK="Niger" | AL="Ogun" | AM="Ondo" | AN="Osun" | AO="Oyo" | AP="Plateau" | AQ="Rivers" | AR="Taraba" | AS="Yobe" | AU="Source" | AV="GW analysis and discussion"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)"
    F:AS  ='Main CEA'!F241   <- as written in F4
        values: F=xcash, G=calc, H=-, I=23.79888889, J=10.80064073, K=19.89994382, L=5.656827509, M=13.12917563, N=20.32981152, O=31.53213901, P=51.33089054, Q=38.10262623, R=1.867786341, S=4.225686691, T=1.768109683, U=2.150636078, V=2.992986954, W=3.694768058, X=7.445203475, Y=1.470093695, Z=2.491823062, AA=0.9010486621, AB=1.689729482, AC=1.163916063, AD=0.9454095081, AE=1.452673546, AF=1.113372117, AG=2.326412741, AH=2.58552318, AI=1.057455961, AJ=4.122478511, AK=8.328347179, AL=3.316423642, AM=2.891797582, AN=1.109345771, AO=1.997283971, AP=2.667363328, AQ=1.639182556, AR=7.705572783, AS=6.722833091
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" [note] | F="$" | G="input" | I:AS="-" | AU="Arbitrary value"
    H  entered values: H=1000000  fmt "$"#,##0
[10] C="Cost per child covered"
[11] E="Cost per infant enrolled in the program" | F="$" | G="input" | I:AS="-" | AU="GW analysis" | AV="GW's analysis of New Incentives cost per infant immunized"
    H  entered values: H=21.27455  fmt "$"#,##0.00
[13] A="Vaccine efficacy"
[15] C="Vaccine efficacy rates from meta-analyses"
[16] E="BCG vaccine efficacy rate from Mangtani et al. 2014" [note] | F="%" | G="input" | I:AS="-" | AU="Mangtani et al. 2014"
    H  entered values: H=0.85  fmt 0%
[17] E="DTP vaccine efficacy rate from the LiST meta-analysis (part of the Penta vaccine)" [note] | F="%" | G="input" | I:AS="-" | AU="Lives Saved Tool (LiST)" [note]
    H  entered values: H=0.84  fmt 0%
[18] E="Hib vaccine efficacy rate from Thumburu et al. 2015 (part of the Penta vaccine)" [note] | F="%" | G="input" | I:AS="-" | AU="Thumburu et al. 2015"
    H  entered values: H=0.82  fmt 0%
[19] E="PCV vaccine efficacy rate from the LiST meta-analysis" [note] | F="%" | G="input" | I:AS="-" | AU="Lives Saved Tool (LiST)" [note]
    H  entered values: H=0.58  fmt 0%
[20] E="Rotavirus vaccine efficacy rate from the LiST meta-analysis" [note] | F="%" | G="input" | I:AS="-" | AU="Lives Saved Tool (LiST)" [note]
    H  entered values: H=0.46  fmt 0%
[21] E="Measles vaccine efficacy rate from the LiST meta-analysis" [note] | F="%" | G="input" | I:AS="-" | AU="Lives Saved Tool (LiST)" [note]
    H  entered values: H=0.85  fmt 0%
[23] C="Adjustment for geography-specific vaccine efficacy"
[24] E="Measles vaccine efficacy rate GiveWell infers from the results of IDinsight's biomarkers pilot, assuming the results are entirely explained by vaccine efficacy" [note] | F="%" | G="input" | I:AS="-" | AU="GW analysis" | AV="GW's analysis of the biomarkers pilot results for Nigeria"
    H  entered values: H=0.2572674  fmt 0%
[25] E="Measles vaccine efficacy rate implied by the results of Fowotade et al. 2015" [note] | F="%" | G="input" | I:AS="-" | AU="Fowotade et al. 2015"
    H  entered values: H=0.686  fmt 0%
[26] E="Measles vaccine efficacy rate from Uzicanin and Zimmerman 2011" [note] | F="%" | G="input" | I:AS="-" | AU="Uzicanin and Zimmerman 2011"
    H  entered values: H=0.73  fmt 0%
[27] E="Weight assigned to the vaccine efficacy rate from the LiST meta-analysis" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[28] E="Weight assigned to the vaccine efficacy rate GiveWell infers from the results of IDinsight's biomarkers pilot" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.2  fmt 0%
[29] E="Weight assigned to the vaccine efficacy rate implied by the results of Fowotade et al. 2015" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.35  fmt 0%
[30] E="Weight assigned to the vaccine efficacy rate from Uzicanin and Zimmerman 2011" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.35  fmt 0%
[31] E="Proportion of the adjustment for geography-specific measles vaccine efficacy that applies to other vaccines" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.75  fmt 0%
[33] C="Vaccine coverage in trials"
[34] E="Vaccination coverage rate in the trials informing our vaccine efficacy estimates" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.95  fmt 0%
[36] A="Baseline vaccination coverage"
[38] C="Populations targeted by New Incentives' coverage surveys"
[39] E="Number of local government areas (LGAs) within the state" | F="#" | G="input" | H="-" | AU="Local government areas of Nigeria"
    I:AS  entered values: I=20, J=11, K=27, L=23, M=44, N=34, O=21, P=23, Q=14, R=17, S=21, T=31, U=21, V=8, W=23, X=27, Y=18, Z=25, AA=12, AB=18, AC=16, AD=17, AE=6, AF=27, AG=21, AH=16, AI=20, AJ=13, AK=25, AL=20, AM=18, AN=30, AO=33, AP=17, AQ=23, AR=16, AS=17  fmt 0
[40] E="Number of LGAs surveyed by New Incentives' coverage surveys" | F="#" | G="input" | H="-" | AU="GW analysis" | AV="GW's analysis of vaccination coverage found in New Incentives' rapid assessments"
    I:AS  entered values: I=20, J=11, K=23, L=18, M=44, N=12, O=16, P=14, Q=1, R=0, S=18, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=9, AS=0  fmt 0
[41] E="Adjustment for higher confidence in coverage survey results" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[43] C="Baseline vaccination coverage found in New Incentives' coverage surveys"
[44] E="Proportion of children reported to have received the BCG vaccine in New Incentives' coverage surveys" | F="%" | G="input" | H="-" | R="-" | T:AQ="-" | AS="-" | AU="GW analysis" | AV="GW's analysis of vaccination coverage found in New Incentives' rapid assessments"
    I:Q,S,AR  entered values: I=0.5502363, J=0.71897, K=0.607543, L=0.771063, M=0.625174, N=0.42517, O=0.389681, P=0.347098, Q=0.2098, S=0.8916488, AR=0.76868  fmt 0%
[45] E="Proportion of children reported to have received the 1st dose of the Penta vaccine in New Incentives' coverage surveys" | F="%" | G="input" | H="-" | R="-" | T:AQ="-" | AS="-" | AU="GW analysis" | AV="GW's analysis of vaccination coverage found in New Incentives' rapid assessments"
    I:Q,S,AR  entered values: I=0.492627, J=0.669297, K=0.570422, L=0.737175, M=0.576081, N=0.391148, O=0.323942, P=0.267364, Q=0.1367, S=0.8639257, AR=0.737023  fmt 0%
[46] E="Proportion of children reported to have received the 2nd dose of the Penta vaccine in New Incentives' coverage surveys" | F="%" | G="input" | H="-" | R="-" | T:AQ="-" | AS="-" | AU="GW analysis" | AV="GW's analysis of vaccination coverage found in New Incentives' rapid assessments"
    I:Q,S,AR  entered values: I=0.4492416, J=0.627728, K=0.514389, L=0.666353, M=0.495632, N=0.375029, O=0.232988, P=0.256479, Q=0.1248, S=0.7891816, AR=0.670801  fmt 0%
[47] E="Proportion of children reported to have received the 3rd dose of the Penta vaccine in New Incentives' coverage surveys" | F="%" | G="input" | H="-" | R="-" | T:AQ="-" | AS="-" | AU="GW analysis" | AV="GW's analysis of vaccination coverage found in New Incentives' rapid assessments"
    I:Q,S,AR  entered values: I=0.3592128, J=0.498994, K=0.394439, L=0.575903, M=0.379575, N=0.298181, O=0.140453, P=0.184736, Q=0.0871, S=0.696186, AR=0.569836  fmt 0%
[48] E="Proportion of children reported to have received the 1st dose of the measles vaccine in New Incentives' coverage surveys" | F="%" | G="input" | H="-" | R="-" | T:AQ="-" | AS="-" | AU="GW analysis" | AV="GW's analysis of vaccination coverage found in New Incentives' rapid assessments"
    I:Q,S,AR  entered values: I=0.3507536, J=0.487185, K=0.376109, L=0.534296, M=0.341451, N=0.267725, O=0.216692, P=0.212981, Q=0.1393, S=0.5973075, AR=0.506814  fmt 0%
[50] C="Baseline vaccination coverage found in coverage surveys, adjusted for self-report bias"
[51] E="Adjustment for self-report bias in New Incentives' coverage surveys" [note] | F="%" | G="input" | I:AS="-" | AU="GW analysis" | AV="GW's analysis of vaccination coverage found in New Incentives' rapid assessments"
    H  entered values: H=0.006  fmt 0.0%
[53] C="Baseline vaccination coverage found in 2021 MICS coverage surveys"
[54] E="Proportion of children reported to have received the BCG vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AU="Nigeria MICS report, 2021" [note]
    I:AS  entered values: I=0.491, J=0.59, K=0.635, L=0.781, M=0.603, N=0.569, O=0.636, P=0.337, Q=0.508, R=0.905, S=0.836, T=0.856, U=0.844, V=0.789, W=0.817, X=0.648, Y=0.931, Z=0.835, AA=0.993, AB=0.923, AC=0.99, AD=0.991, AE=0.952, AF=0.947, AG=0.923, AH=0.723, AI=0.944, AJ=0.792, AK=0.667, AL=0.723, AM=0.751, AN=0.93, AO=0.825, AP=0.877, AQ=0.903, AR=0.711, AS=0.752  fmt 0%
[55] E="Proportion of children reported to have received the 1st dose of the Penta vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AU="Nigeria MICS report, 2021" [note]
    I:AS  entered values: I=0.423, J=0.542, K=0.614, L=0.726, M=0.549, N=0.53, O=0.595, P=0.288, Q=0.45, R=0.882, S=0.75, T=0.862, U=0.829, V=0.775, W=0.808, X=0.579, Y=0.931, Z=0.81, AA=0.991, AB=0.922, AC=0.946, AD=0.985, AE=0.905, AF=0.941, AG=0.862, AH=0.663, AI=0.924, AJ=0.719, AK=0.621, AL=0.667, AM=0.734, AN=0.914, AO=0.756, AP=0.8, AQ=0.896, AR=0.715, AS=0.738  fmt 0%
[56] E="Proportion of children reported to have received the 2nd dose of the Penta vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AU="Nigeria MICS report, 2021" [note]
    I:AS  entered values: I=0.376, J=0.512, K=0.564, L=0.665, M=0.47, N=0.466, O=0.584, P=0.184, Q=0.353, R=0.86, S=0.666, T=0.823, U=0.754, V=0.76, W=0.745, X=0.453, Y=0.918, Z=0.755, AA=0.99, AB=0.908, AC=0.943, AD=0.967, AE=0.872, AF=0.932, AG=0.74, AH=0.641, AI=0.901, AJ=0.647, AK=0.497, AL=0.58, AM=0.682, AN=0.882, AO=0.642, AP=0.779, AQ=0.871, AR=0.653, AS=0.712  fmt 0%
[57] E="Proportion of children reported to have received the 3rd dose of the Penta vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AU="Nigeria MICS report, 2021" [note]
    I:AS  entered values: I=0.313, J=0.38, K=0.488, L=0.603, M=0.424, N=0.412, O=0.551, P=0.115, Q=0.248, R=0.75, S=0.539, T=0.731, U=0.736, V=0.702, W=0.628, X=0.301, Y=0.75, Z=0.699, AA=0.987, AB=0.827, AC=0.849, AD=0.908, AE=0.796, AF=0.888, AG=0.632, AH=0.551, AI=0.847, AJ=0.54, AK=0.394, AL=0.413, AM=0.626, AN=0.815, AO=0.569, AP=0.654, AQ=0.781, AR=0.524, AS=0.642  fmt 0%
[58] E="Proportion of children reported to have received the 1st dose of the PCV vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AU="Nigeria MICS report, 2021" [note]
    I:AS  entered values: I=0.415, J=0.522, K=0.606, L=0.72, M=0.544, N=0.518, O=0.596, P=0.218, Q=0.459, R=0.888, S=0.747, T=0.843, U=0.829, V=0.771, W=0.788, X=0.539, Y=0.931, Z=0.792, AA=0.992, AB=0.895, AC=0.956, AD=0.985, AE=0.913, AF=0.935, AG=0.847, AH=0.636, AI=0.924, AJ=0.709, AK=0.575, AL=0.647, AM=0.721, AN=0.906, AO=0.751, AP=0.786, AQ=0.895, AR=0.708, AS=0.72  fmt 0%
[59] E="Proportion of children reported to have received the 2nd dose of the PCV vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AU="Nigeria MICS report, 2021" [note]
    I:AS  entered values: I=0.38, J=0.467, K=0.555, L=0.647, M=0.466, N=0.439, O=0.569, P=0.142, Q=0.355, R=0.851, S=0.669, T=0.816, U=0.75, V=0.751, W=0.711, X=0.378, Y=0.918, Z=0.734, AA=0.99, AB=0.855, AC=0.895, AD=0.959, AE=0.872, AF=0.912, AG=0.719, AH=0.607, AI=0.886, AJ=0.634, AK=0.498, AL=0.566, AM=0.656, AN=0.828, AO=0.626, AP=0.687, AQ=0.853, AR=0.619, AS=0.681  fmt 0%
[60] E="Proportion of children reported to have received the 3rd dose of the PCV vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AU="Nigeria MICS report, 2021" [note]
    I:AS  entered values: I=0.313, J=0.369, K=0.483, L=0.59, M=0.399, N=0.391, O=0.539, P=0.1, Q=0.268, R=0.665, S=0.538, T=0.705, U=0.736, V=0.665, W=0.563, X=0.305, Y=0.732, Z=0.693, AA=0.987, AB=0.774, AC=0.83, AD=0.906, AE=0.796, AF=0.855, AG=0.621, AH=0.532, AI=0.799, AJ=0.507, AK=0.396, AL=0.396, AM=0.61, AN=0.689, AO=0.57, AP=0.61, AQ=0.789, AR=0.504, AS=0.631  fmt 0%
[61] E="Proportion of children reported to have received the 1st dose of the measles vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AU="Nigeria MICS report, 2021" [note]
    I:AS  entered values: I=0.308, J=0.367, K=0.559, L=0.567, M=0.405, N=0.437, O=0.632, P=0.191, Q=0.46, R=0.749, S=0.613, T=0.72, U=0.671, V=0.664, W=0.68, X=0.387, Y=0.796, Z=0.732, AA=0.923, AB=0.798, AC=0.945, AD=0.796, AE=0.895, AF=0.753, AG=0.723, AH=0.642, AI=0.863, AJ=0.566, AK=0.546, AL=0.56, AM=0.66, AN=0.804, AO=0.611, AP=0.703, AQ=0.846, AR=0.654, AS=0.713  fmt 0%
[63] C="Baseline vaccination coverage found in 2017 MICS coverage surveys"
[64] E="Proportion of children reported to have received the 1st dose of the Penta vaccine in the 2017 MICS survey" | F="%" | G="input" | H="-" | AU="Nigeria MICS report, 2017" [note]
    I:AS  entered values: I=0.353, J=0.447, K=0.195, L=0.437, M=0.279, N=0.282, O=0.202, P=0.094, Q=0.147, R=0.816, S=0.566, T=0.802, U=0.895, V=0.612, W=0.683, X=0.729, Y=0.835, Z=0.757, AA=0.797, AB=0.886, AC=0.871, AD=0.849, AE=0.877, AF=0.881, AG=0.637, AH=0.708, AI=0.936, AJ=0.564, AK=0.363, AL=0.711, AM=0.764, AN=0.831, AO=0.691, AP=0.699, AQ=0.82, AR=0.359, AS=0.175  fmt 0%
[65] E="Proportion of children reported to have received the 2nd dose of the Penta vaccine in the 2017 MICS survey" | F="%" | G="input" | H="-" | AU="Nigeria MICS report, 2017" [note]
    I:AS  entered values: I=0.252, J=0.291, K=0.09, L=0.325, M=0.209, N=0.183, O=0.167, P=0.052, Q=0.095, R=0.686, S=0.503, T=0.734, U=0.824, V=0.503, W=0.595, X=0.639, Y=0.769, Z=0.637, AA=0.662, AB=0.861, AC=0.801, AD=0.786, AE=0.719, AF=0.717, AG=0.476, AH=0.613, AI=0.856, AJ=0.447, AK=0.306, AL=0.589, AM=0.714, AN=0.657, AO=0.649, AP=0.571, AQ=0.728, AR=0.2, AS=0.113  fmt 0%
[66] E="Proportion of children reported to have received the 3rd dose of the Penta vaccine in the 2017 MICS survey" | F="%" | G="input" | H="-" | AU="Nigeria MICS report, 2017" [note]
    I:AS  entered values: I=0.185, J=0.25, K=0.071, L=0.295, M=0.159, N=0.121, O=0.113, P=0.029, Q=0.089, R=0.548, S=0.379, T=0.684, U=0.762, V=0.426, W=0.574, X=0.477, Y=0.695, Z=0.572, AA=0.544, AB=0.745, AC=0.722, AD=0.738, AE=0.657, AF=0.656, AG=0.384, AH=0.491, AI=0.802, AJ=0.349, AK=0.2, AL=0.521, AM=0.662, AN=0.6, AO=0.541, AP=0.452, AQ=0.66, AR=0.164, AS=0.087  fmt 0%
[67] E="Proportion of children reported to have received the BCG vaccine in the 2017 MICS survey" | F="%" | G="input" | H="-" | AU="Nigeria MICS report, 2017" [note]
    I:AS  entered values: I=0.412, J=0.544, K=0.256, L=0.514, M=0.337, N=0.285, O=0.226, P=0.163, Q=0.19, R=0.871, S=0.674, T=0.824, U=0.885, V=0.659, W=0.664, X=0.806, Y=0.882, Z=0.809, AA=0.825, AB=0.967, AC=0.865, AD=0.932, AE=0.875, AF=0.956, AG=0.733, AH=0.721, AI=0.929, AJ=0.638, AK=0.381, AL=0.8, AM=0.831, AN=0.875, AO=0.771, AP=0.801, AQ=0.82, AR=0.397, AS=0.163  fmt 0%
[68] E="Proportion of children reported to have received the 1st dose of the measles vaccine in the 2017 MICS survey" | F="%" | G="input" | H="-" | AU="Nigeria MICS report, 2017" [note]
    I:AS  entered values: I=0.222, J=0.324, K=0.104, L=0.431, M=0.241, N=0.211, O=0.255, P=0.098, Q=0.162, R=0.704, S=0.488, T=0.637, U=0.75, V=0.516, W=0.536, X=0.581, Y=0.737, Z=0.637, AA=0.576, AB=0.861, AC=0.801, AD=0.812, AE=0.763, AF=0.746, AG=0.65, AH=0.669, AI=0.88, AJ=0.497, AK=0.312, AL=0.587, AM=0.722, AN=0.67, AO=0.531, AP=0.653, AQ=0.707, AR=0.292, AS=0.147  fmt 0%
[70] C="Self-report adjustments for MICS surveys"
[71] E="Proportion of positive responses that came from self-report in the 2021 MICS survey" [note] | F="%" | G="input" | I:AS="-" | AU="GW analysis" | AV="GW's analysis of self-report bias in vaccine coverage sources for New Incentives"
    H  entered values: H=0.217176  fmt 0%
[72] E="Proportion of positive responses that came from self-report in the 2017 MICS survey" [note] | F="%" | G="input" | I:AS="-" | AU="GW analysis" | AV="GW's analysis of self-report bias in vaccine coverage sources for New Incentives"
    H  entered values: H=0.4415068  fmt 0%
[74] C="Weighting of coverage estimates from different sources for the rotavirus vaccine"
[75] E="Weight placed on estimated coverage for the Penta vaccine for estimating rotavirus vaccine coverage" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[76] E="Weight placed on estimated coverage for the PCV vaccine for estimating rotavirus vaccine coverage" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  =1-H75   <- as written in H76  fmt 0%
        values: H=0.5
[78] C="Baseline coverage for the rotavirus vaccine"
[79] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 1st dose of the rotavirus vaccine" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0  fmt 0%
[80] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 2nd dose of the rotavirus vaccine" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0  fmt 0%
[82] C="Weighting of vaccination coverage estimates from different sources for the measles vaccine"
[83] E="Weight placed on the results of New Incentives' coverage surveys for estimating measles vaccine coverage" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0  fmt 0%
[84] E="Weight placed on the results of the 2021 MICS survey for estimating measles vaccine coverage" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=1  fmt 0%
[86] C="Proportion of vaccine efficacy provided by individual doses"
[87] E="Proportion of total Penta vaccine efficacy provided by the 1st dose" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.35  fmt 0%
[88] E="Proportion of total Penta vaccine efficacy provided by the 2nd dose" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.55  fmt 0%
[89] E="Proportion of total Penta vaccine efficacy provided by the 3rd dose" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[90] E="Proportion of total PCV vaccine efficacy provided by the 1st dose" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.35  fmt 0%
[91] E="Proportion of total PCV vaccine efficacy provided by the 2nd dose" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.55  fmt 0%
[92] E="Proportion of total PCV vaccine efficacy provided by the 3rd dose" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[93] E="Proportion of total rotavirus vaccine efficacy provided by the 1st dose" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.85  fmt 0%
[94] E="Proportion of total rotavirus vaccine efficacy provided by the 2nd dose" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.15  fmt 0%
[95] E="Proportion of total measles vaccine efficacy provided by the 1st dose" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=1  fmt 0%
[97] A="Disease burden"
[99] C="Tuberculosis"
[100] E="Probability that a person will die of tuberculosis before reaching age 5" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tuberculosis",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I100; the stored result is all the export keeps  fmt 0.00%
        values: I=0.003629763, J=0.001693533, K=0.004321809, L=0.000876042, M=0.001723095, N=0.002687563, O=0.002755632, P=0.004692335, Q=0.005920174, R=0.000340487, S=0.001242071, T=0.000232857, U=0.000236873, V=0.000342083, W=0.000561141, X=0.000540748, Y=0.000308884, Z=0.00034876, AA=0.000484387, AB=0.000327009, AC=0.000293915, AD=0.000173117, AE=0.000302269, AF=0.000186819, AG=0.000243976, AH=0.000189327, AI=0.000125611, AJ=0.000519729, AK=0.000903152, AL=0.00024853, AM=0.000298102, AN=0.000132551, AO=0.000138701, AP=0.000383821, AQ=0.000322044, AR=0.001380717, AS=0.00187352
[101] E="Probability that a 5-year-old will die of tuberculosis before reaching age 15" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tuberculosis",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I101; the stored result is all the export keeps  fmt 0.00%
        values: I=0.000531146, J=0.000260845, K=0.000599109, L=0.000139527, M=0.000283003, N=0.000411465, O=0.000446374, P=0.000662009, Q=0.000743129, R=6.21e-05, S=0.000209726, T=5.57e-05, U=6.09e-05, V=6.31e-05, W=0.000151165, X=0.000139579, Y=6.49e-05, Z=7.6e-05, AA=0.000116521, AB=6.15e-05, AC=5.64e-05, AD=5.95e-05, AE=7.68e-05, AF=5.32e-05, AG=5.79e-05, AH=5.45e-05, AI=4.73e-05, AJ=0.000116059, AK=0.000179674, AL=7.43e-05, AM=6.96e-05, AN=3.91e-05, AO=3.29e-05, AP=0.000114084, AQ=6.51e-05, AR=0.000235176, AS=0.000388626
[102] E="Probability that a 15-year-old will die of tuberculosis before reaching age 50" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tuberculosis",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I102; the stored result is all the export keeps  fmt 0.00%
        values: I=0.007150253, J=0.004007767, K=0.008685948, L=0.002843472, M=0.003815045, N=0.006867301, O=0.007345394, P=0.010104002, Q=0.008822924, R=0.001712444, S=0.003254575, T=0.001947567, U=0.001891574, V=0.002199333, W=0.00325216, X=0.002925094, Y=0.002153522, Z=0.002148009, AA=0.002777193, AB=0.002017867, AC=0.001820839, AD=0.00191537, AE=0.001753646, AF=0.00167821, AG=0.002003066, AH=0.002403157, AI=0.001213453, AJ=0.003105895, AK=0.003950397, AL=0.00235567, AM=0.002089846, AN=0.001299033, AO=0.001446772, AP=0.00310694, AQ=0.001856172, AR=0.004273474, AS=0.006708114
[103] E="Probability that a 50-year-old will die of tuberculosis before reaching age 75" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tuberculosis",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I103; the stored result is all the export keeps  fmt 0.00%
        values: I=0.049361812, J=0.030242318, K=0.052337352, L=0.017468647, M=0.024547523, N=0.043092487, O=0.052878712, P=0.055929714, Q=0.065277222, R=0.012599879, S=0.023004763, T=0.013029136, U=0.012334946, V=0.014655927, W=0.021009252, X=0.022167906, Y=0.014441764, Z=0.011944601, AA=0.01787577, AB=0.01091559, AC=0.012048696, AD=0.013674896, AE=0.00979287, AF=0.011610331, AG=0.015085468, AH=0.013966852, AI=0.007392705, AJ=0.015409974, AK=0.024823515, AL=0.015866669, AM=0.01415755, AN=0.011586001, AO=0.008549682, AP=0.015257187, AQ=0.011869172, AR=0.020851106, AS=0.043770944
[104] E="Proportion of tuberculosis mortalities among people under age 5 that occur prior to the age of BCG vaccination (birth)" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0  fmt 0%
[106] C="Diphtheria"
[107] E="Probability that a person will die of diphtheria before reaching age 5" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diphtheria",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I107; the stored result is all the export keeps  fmt 0.00%
        values: I=0.000501357, J=0.000347103, K=0.000579052, L=0.000105863, M=0.000247733, N=0.000380731, O=0.000728763, P=0.001418658, Q=0.001618551, R=8.6e-06, S=6.78e-05, T=6.75e-06, U=3.9e-06, V=1.97e-05, W=1.97e-05, X=4.71e-05, Y=6.97e-06, Z=9.24e-06, AA=1.09e-05, AB=7.59e-06, AC=4.02e-06, AD=3.45e-06, AE=7.94e-06, AF=3.61e-06, AG=1.13e-05, AH=6.94e-06, AI=1.67e-06, AJ=3.13e-05, AK=0.00011796, AL=1.32e-05, AM=7.03e-06, AN=2.14e-06, AO=9.46e-06, AP=1.22e-05, AQ=7.55e-06, AR=0.000140862, AS=0.000257334
[108] E="Probability that a 5-year-old will die of diphtheria before reaching age 15" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diphtheria",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I108; the stored result is all the export keeps  fmt 0.00%
        values: I=5.88e-05, J=4.39e-05, K=6.71e-05, L=1.99e-05, M=3.53e-05, N=4.59e-05, O=0.000109744, P=0.000181069, Q=0.000177977, R=1.73e-06, S=1.08e-05, T=1.72e-06, U=1.09e-06, V=3.69e-06, W=5.81e-06, X=1.11e-05, Y=1.8e-06, Z=2.39e-06, AA=3.31e-06, AB=1.29e-06, AC=9.22e-07, AD=1.21e-06, AE=2.29e-06, AF=1.1e-06, AG=2.65e-06, AH=2.12e-06, AI=7.23e-07, AJ=7.4e-06, AK=2.42e-05, AL=3.91e-06, AM=1.75e-06, AN=7.36e-07, AO=2.21e-06, AP=4.13e-06, AQ=1.64e-06, AR=2.6e-05, AS=4.46e-05
[109] E="Probability that a 15-year-old will die of diphtheria before reaching age 50" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diphtheria",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I109; the stored result is all the export keeps  fmt 0.00%
        values: I=2.77e-05, J=2.01e-05, K=3.52e-05, L=1.12e-05, M=1.33e-05, N=2.68e-05, O=5.9e-05, P=9.35e-05, Q=8.01e-05, R=1.33e-06, S=5.37e-06, T=1.61e-06, U=9.81e-07, V=3.66e-06, W=3.95e-06, X=8.26e-06, Y=1.75e-06, Z=1.85e-06, AA=2.24e-06, AB=1.15e-06, AC=8.56e-07, AD=1.27e-06, AE=1.5e-06, AF=1.01e-06, AG=2.62e-06, AH=2.66e-06, AI=5.6e-07, AJ=5.77e-06, AK=1.63e-05, AL=3.58e-06, AM=1.37e-06, AN=7.63e-07, AO=2.52e-06, AP=3.35e-06, AQ=1.33e-06, AR=1.36e-05, AS=3.04e-05
[110] E="Probability that a 50-year-old will die of diphtheria before reaching age 75" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diphtheria",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I110; the stored result is all the export keeps  fmt 0.00%
        values: I=4.12e-05, J=3.15e-05, K=4.55e-05, L=1.6e-05, M=2.15e-05, N=3.93e-05, O=8.1e-05, P=0.000127981, Q=0.000112303, R=1.62e-06, S=6.74e-06, T=1.93e-06, U=1.22e-06, V=3.89e-06, W=4.12e-06, X=1.26e-05, Y=1.97e-06, Z=2.21e-06, AA=2.4e-06, AB=1.45e-06, AC=9.39e-07, AD=1.53e-06, AE=2.1e-06, AF=1.21e-06, AG=2.93e-06, AH=3.27e-06, AI=8.27e-07, AJ=6.82e-06, AK=2.05e-05, AL=4.03e-06, AM=1.48e-06, AN=9.36e-07, AO=3.23e-06, AP=4.25e-06, AQ=1.58e-06, AR=2.03e-05, AS=4.25e-05
[111] E="Diphtheria mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$R$3:$R$1371,'GBD estimates'!$K$3:$K$1371=I$3,'GBD estimates'!$L$3:$L$1371="Diphtheria",'GBD estimates'!$N$3:$N$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I111; the stored result is all the export keeps  fmt #,##0
        values: I=140.5925717, J=45.34226006, K=133.2007348, L=41.32786631, M=169.1040064, N=160.2021903, O=145.3019295, P=421.4909505, Q=259.6096777, R=1.190982076, S=7.614581744, T=0.404695933, U=0.736387658, V=0.427061552, W=5.977126705, X=7.83703306, Y=0.442144401, Z=1.107272456, AA=1.131173934, AB=0.768267778, AC=0.18189512, AD=0.435656185, AE=1.471213539, AF=1.111986737, AG=0.946029637, AH=0.634968963, AI=0.222869375, AJ=6.108897635, AK=49.73510111, AL=4.554478784, AM=0.689545242, AN=0.242134115, AO=1.497399123, AP=4.711166399, AQ=0.727269737, AR=41.61988576, AS=43.77835685
[112] E="Diphtheria mortalities per year among people under age 1" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =SUM(FILTER('GBD estimates'!$R$3:$R$1371,'GBD estimates'!$K$3:$K$1371=I$3,'GBD estimates'!$L$3:$L$1371="Diphtheria",'GBD estimates'!$N$3:$N$1371="Early Neonatal"),FILTER('GBD estimates'!$R$3:$R$1371,'GBD estimates'!$K$3:$K$1371=I$3,'GBD estimates'!$L$3:$L$1371="Diphtheria",'GBD estimates'!$N$3:$N$1371="Late Neonatal"),FILTER('GBD estimates'!$R$3:$R$1371,'GBD estimates'!$K$3:$K$1371=I$3,'GBD estimates'!$L$3:$L$1371="Diphtheria",'GBD estimates'!$N$3:$N$1371="Post Neonatal"))   <- Google-only formula recovered from the export wrapper, as in I112; the stored result is all the export keeps  fmt #,##0
        values: I=17.73593433, J=7.34543864, K=17.62269744, L=10.45679282, M=24.367067, N=29.1714306, O=26.00676359, P=63.04011149, Q=45.4811006, R=0.372585776, S=1.846267923, T=0.09461251, U=0.226625696, V=0.082234531, W=2.270374832, X=2.079454236, Y=0.108272675, Z=0.316802014, AA=0.44419353, AB=0.113344909, AC=0.044328215, AD=0.134094899, AE=0.481958407, AF=0.325161876, AG=0.168110394, AH=0.164143709, AI=0.075080269, AJ=1.656832671, AK=12.71493864, AL=1.144057378, AM=0.084029561, AN=0.066767652, AO=0.288561387, AP=1.722023852, AQ=0.195401276, AR=10.43434373, AS=7.820044894
[113] E="Assumed proportion of diphtheria mortalities among people under age 1 occurring before the age of Penta vaccination (6 weeks)" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.15  fmt 0%
[115] C="Pertussis"
[116] E="Probability that a person will die of pertussis before reaching age 5" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Pertussis",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I116; the stored result is all the export keeps  fmt 0.00%
        values: I=0.001926586, J=0.001715755, K=0.002305103, L=0.001196296, M=0.001434608, N=0.001871217, O=0.002022091, P=0.002327154, Q=0.002749402, R=0.000328459, S=0.001064752, T=0.000357013, U=0.000476822, V=0.000791876, W=0.000626519, X=0.000996955, Y=0.000432579, Z=0.000463026, AA=0.000463607, AB=0.000329156, AC=0.000215045, AD=0.00026046, AE=0.000333012, AF=0.000186305, AG=0.001066403, AH=0.00039724, AI=0.000158837, AJ=0.000753801, AK=0.001116255, AL=0.000471182, AM=0.000323322, AN=0.000185004, AO=0.000430089, AP=0.00041336, AQ=0.000357551, AR=0.001203361, AS=0.001569238
[117] E="Probability that a 5-year-old will die of pertussis before reaching age 15" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Pertussis",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I117; the stored result is all the export keeps  fmt 0.00%
        values: I=0.000230744, J=0.000206465, K=0.000290793, L=0.000172137, M=0.000177755, N=0.000245196, O=0.00027482, P=0.000297079, Q=0.000315217, R=5.06e-05, S=0.000128866, T=5.64e-05, U=9.33e-05, V=0.000116541, W=8.28e-05, X=0.000125805, Y=5.94e-05, Z=7.84e-05, AA=7.19e-05, AB=4.67e-05, AC=3.46e-05, AD=4.08e-05, AE=5.01e-05, AF=3e-05, AG=0.000207429, AH=7.59e-05, AI=2.91e-05, AJ=0.000108955, AK=0.000139744, AL=6.64e-05, AM=5.5e-05, AN=2.99e-05, AO=7.09e-05, AP=7.02e-05, AQ=5.5e-05, AR=0.000146813, AS=0.000187811
[118] E="Probability that a 15-year-old will die of pertussis before reaching age 50" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Pertussis",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I118; the stored result is all the export keeps  fmt 0.00%
        values: I=4.74e-05, J=3.78e-05, K=6.91e-05, L=3.12e-05, M=3.37e-05, N=5.12e-05, O=5.8e-05, P=6.76e-05, Q=6.69e-05, R=1.07e-05, S=2.92e-05, T=1.4e-05, U=2.08e-05, V=3.01e-05, W=2.31e-05, X=3.33e-05, Y=1.53e-05, Z=1.7e-05, AA=1.64e-05, AB=1.04e-05, AC=7.72e-06, AD=1.11e-05, AE=1.12e-05, AF=7.78e-06, AG=4.61e-05, AH=1.74e-05, AI=6.99e-06, AJ=2.56e-05, AK=3.68e-05, AL=1.91e-05, AM=1.23e-05, AN=7.68e-06, AO=1.7e-05, AP=1.81e-05, AQ=1.23e-05, AR=3.29e-05, AS=5.25e-05
[119] E="Probability that a 50-year-old will die of pertussis before reaching age 75" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Pertussis",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I119; the stored result is all the export keeps  fmt 0.00%
        values: I=4.66e-05, J=3.85e-05, K=5.41e-05, L=2.93e-05, M=3.67e-05, N=4.68e-05, O=5.17e-05, P=6.07e-05, Q=5.99e-05, R=7.78e-06, S=2.21e-05, T=9.84e-06, U=1.33e-05, V=1.89e-05, W=1.42e-05, X=2.91e-05, Y=1e-05, Z=1.16e-05, AA=1.1e-05, AB=8.02e-06, AC=5.39e-06, AD=7.3e-06, AE=8.41e-06, AF=5.45e-06, AG=2.71e-05, AH=1.29e-05, AI=5.48e-06, AJ=1.87e-05, AK=2.96e-05, AL=1.28e-05, AM=7.79e-06, AN=5.38e-06, AO=1.23e-05, AP=1.31e-05, AQ=9.29e-06, AR=3.27e-05, AS=4.43e-05
[120] E="Pertussis mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Pertussis",'GBD estimates'!$N$3:$N$1713="Under 5")   <- Google-only formula recovered from the export wrapper, as in I120; the stored result is all the export keeps  fmt #,##0
        values: I=540.8011157, J=224.345146, K=530.8905851, L=467.3780154, M=980.0860812, N=788.1841524, O=403.5331121, P=691.8503844, Q=441.3439874, R=45.51206907, S=119.6846827, T=21.4097731, U=90.01817195, V=17.17539435, W=189.8240928, X=165.9417811, Y=27.43035327, Z=55.49172414, AA=48.19076233, AB=33.34002946, AC=9.735488309, AD=32.85350986, AE=61.69118541, AF=57.44254279, AG=89.28366102, AH=36.36779927, AI=21.25609156, AJ=147.1413366, AK=470.9719226, AL=162.4752605, AM=31.70792364, AN=20.91062685, AO=68.1150623, AP=160.2433634, AQ=34.47277344, AR=355.815953, AS=267.2085607
[121] E="Pertussis mortalities per year among people under age 1" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =SUM(FILTER('GBD estimates'!$R$3:$R$1371,'GBD estimates'!$K$3:$K$1371=I$3,'GBD estimates'!$L$3:$L$1371="Pertussis",'GBD estimates'!$N$3:$N$1371="Early Neonatal"),FILTER('GBD estimates'!$R$3:$R$1371,'GBD estimates'!$K$3:$K$1371=I$3,'GBD estimates'!$L$3:$L$1371="Pertussis",'GBD estimates'!$N$3:$N$1371="Late Neonatal"),FILTER('GBD estimates'!$R$3:$R$1371,'GBD estimates'!$K$3:$K$1371=I$3,'GBD estimates'!$L$3:$L$1371="Pertussis",'GBD estimates'!$N$3:$N$1371="Post Neonatal"))   <- Google-only formula recovered from the export wrapper, as in I121; the stored result is all the export keeps  fmt #,##0
        values: I=189.8339379, J=81.0002238, K=199.569061, L=197.5509697, M=363.1260394, N=306.1586707, O=151.4564727, P=250.6856765, Q=155.0955003, R=18.67439503, S=45.45611919, T=8.546008622, U=39.5919197, V=6.177657033, W=83.11093737, X=67.36193672, Y=10.73802738, Z=23.25069983, AA=21.17100073, AB=11.7975463, AC=3.796313255, AD=13.54920366, AE=27.25101399, AF=23.74188118, AG=35.1694165, AH=15.15255535, AI=9.340011027, AJ=59.51532439, AK=192.6364774, AL=68.78692763, AM=10.67714035, AN=8.796109199, AO=25.89045487, AP=69.51014856, AQ=13.6339952, AR=138.0998402, AS=102.6045024
[122] E="Assumed proportion of pertussis mortalities among people under age 1 occurring before the age of Penta vaccination (6 weeks)" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.15  fmt 0%
[124] C="Tetanus"
[125] E="Probability that a person will die of tetanus before reaching age 5" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tetanus",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I125; the stored result is all the export keeps  fmt 0.00%
        values: I=0.000194494, J=0.000165483, K=0.000136302, L=0.0001208, M=0.000125013, N=0.000144148, O=0.000289399, P=0.000383113, Q=0.000356266, R=6.91e-05, S=0.000107375, T=6.96e-05, U=5.67e-05, V=6.48e-05, W=7.98e-05, X=5.96e-05, Y=6.6e-05, Z=9.39e-05, AA=0.000127965, AB=7.68e-05, AC=8.61e-05, AD=6.07e-05, AE=9.34e-05, AF=5.84e-05, AG=7.44e-05, AH=7.84e-05, AI=6.53e-05, AJ=9.15e-05, AK=0.000120712, AL=9.74e-05, AM=7.27e-05, AN=6.5e-05, AO=5.18e-05, AP=7.79e-05, AQ=8.49e-05, AR=0.000101093, AS=0.000133492
[126] E="Probability that a 5-year-old will die of tetanus before reaching age 15" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tetanus",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I126; the stored result is all the export keeps  fmt 0.00%
        values: I=4.07e-05, J=4.22e-05, K=4.08e-05, L=2.54e-05, M=2.96e-05, N=3.15e-05, O=5e-05, P=7.96e-05, Q=7.61e-05, R=9.49e-06, S=2.35e-05, T=7.33e-06, U=6.22e-06, V=1.07e-05, W=1.14e-05, X=1.16e-05, Y=7.74e-06, Z=9.08e-06, AA=1.38e-05, AB=8.51e-06, AC=7.81e-06, AD=6.88e-06, AE=1e-05, AF=7.27e-06, AG=1.02e-05, AH=8.73e-06, AI=5.24e-06, AJ=1.32e-05, AK=2.49e-05, AL=1.05e-05, AM=9.4e-06, AN=5.24e-06, AO=7.28e-06, AP=1.07e-05, AQ=8.63e-06, AR=2.69e-05, AS=2.88e-05
[127] E="Probability that a 15-year-old will die of tetanus before reaching age 50" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tetanus",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I127; the stored result is all the export keeps  fmt 0.00%
        values: I=7.96e-05, J=7.32e-05, K=9.69e-05, L=5.84e-05, M=4.9e-05, N=7.43e-05, O=0.000110427, P=0.000183691, Q=0.000144104, R=2.93e-05, S=5.09e-05, T=2.8e-05, U=2.31e-05, V=3.97e-05, W=3.32e-05, X=3.02e-05, Y=2.75e-05, Z=2.88e-05, AA=3.84e-05, AB=3.04e-05, AC=2.61e-05, AD=2.74e-05, AE=2.85e-05, AF=2.63e-05, AG=3.78e-05, AH=3.87e-05, AI=1.7e-05, AJ=4.11e-05, AK=7.03e-05, AL=3.94e-05, AM=2.99e-05, AN=1.99e-05, AO=3.24e-05, AP=3.64e-05, AQ=2.83e-05, AR=6.25e-05, AS=7.93e-05
[128] E="Probability that a 50-year-old will die of tetanus before reaching age 75" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tetanus",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I128; the stored result is all the export keeps  fmt 0.00%
        values: I=0.000285466, J=0.000340228, K=0.000269698, L=0.00019924, M=0.000175487, N=0.000234563, O=0.000414794, P=0.000479564, Q=0.000503219, R=0.000100875, S=0.000174205, T=9.71e-05, U=7.32e-05, V=0.000138815, W=0.000113005, X=0.000120993, Y=0.000100775, Z=8.46e-05, AA=0.000137671, AB=8.71e-05, AC=9.21e-05, AD=0.000101209, AE=6.95e-05, AF=8.62e-05, AG=0.000147611, AH=0.000117909, AI=4.66e-05, AJ=0.000111902, AK=0.000213765, AL=0.000130887, AM=0.000103803, AN=7.95e-05, AO=0.000103973, AP=9.3e-05, AQ=9.41e-05, AR=0.000175697, AS=0.000243663
[129] E="Tetanus mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Tetanus",'GBD estimates'!$N$3:$N$1713="Under 5")   <- Google-only formula recovered from the export wrapper, as in I129; the stored result is all the export keeps  fmt #,##0
        values: I=54.52905687, J=21.61435705, K=31.34407661, L=47.15968207, M=85.3270538, N=60.64375318, O=57.68311257, P=113.7423618, Q=57.09325468, R=9.574368913, S=12.06153137, T=4.170890145, U=10.71030585, V=1.405803468, W=24.16772067, X=9.913937734, Y=4.182139598, Z=11.25158975, AA=13.29848504, AB=7.777809942, AC=3.896342869, AD=7.6557406, AE=17.29689736, AF=18.01740353, AG=6.221320837, AH=7.172326789, AI=8.736607085, AJ=17.84794665, AK=50.89545208, AL=33.58925374, AM=7.131687658, AN=7.341984829, AO=8.199715917, AP=30.21033403, AQ=8.185850082, AR=29.86877151, AS=22.7080095
[130] E="Early neonatal tetanus mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Tetanus",'GBD estimates'!$N$3:$N$1713="Early Neonatal")   <- Google-only formula recovered from the export wrapper, as in I130; the stored result is all the export keeps  fmt #,##0
        values: I=30.47888663, J=10.96428607, K=15.56390594, L=23.68307774, M=43.1227603, N=28.61757985, O=31.95701187, P=54.16983297, Q=23.68680904, R=5.79282685, S=6.176313845, T=2.448145769, U=6.455351306, V=0.783819609, W=14.18173748, X=5.691886711, Y=2.364898348, Z=6.378451158, AA=8.035664095, AB=4.553855496, AC=2.490712103, AD=4.105372745, AE=10.69612408, AF=12.47815421, AG=3.585001826, AH=4.086182425, AI=5.425082302, AJ=10.13230532, AK=24.81793769, AL=18.67628757, AM=4.360320599, AN=4.308711985, AO=5.979455422, AP=17.15657445, AQ=4.962703781, AR=15.13290745, AS=13.35720932
[131] E="Late neonatal tetanus mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Tetanus",'GBD estimates'!$N$3:$N$1713="Late Neonatal")   <- Google-only formula recovered from the export wrapper, as in I131; the stored result is all the export keeps  fmt #,##0
        values: I=13.78822446, J=5.840665, K=7.862766221, L=14.89126409, M=25.74459587, N=21.06859248, O=16.16964646, P=36.70287667, Q=20.01437074, R=2.612578044, S=3.601899175, T=1.359625785, U=3.257913338, V=0.417991705, W=7.373690901, X=3.112678576, Y=1.319127884, Z=3.834320554, AA=4.02433628, AB=2.453681959, AC=1.071696054, AD=2.942227922, AE=5.088316432, AF=3.924052851, AG=1.948413438, AH=2.546767408, AI=2.84886257, AJ=5.807692329, AK=18.32742634, AL=12.56677019, AM=2.098506261, AN=2.606632921, AO=1.351413197, AP=10.34257607, AQ=2.425935606, AR=8.190185532, AS=5.70125199
[132] E="Tetanus mortalities per year among people under age 1" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =SUM(FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Tetanus",'GBD estimates'!$N$3:$N$1713="Early Neonatal"),FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Tetanus",'GBD estimates'!$N$3:$N$1713="Late Neonatal"),FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Tetanus",'GBD estimates'!$N$3:$N$1713="Post Neonatal"))   <- Google-only formula recovered from the export wrapper, as in I132; the stored result is all the export keeps  fmt #,##0
        values: I=47.0020537, J=17.97923694, K=25.21442306, L=41.85500009, M=72.7546586, N=52.66273079, O=51.53625826, P=97.51605064, Q=47.90478002, R=8.996741352, S=10.59827222, T=4.015253149, U=10.29521031, V=1.275822268, W=23.03307008, X=9.245846069, Y=3.940436997, Z=10.81927196, AA=12.81358162, AB=7.301345555, AC=3.730227381, AD=7.379462363, AE=16.68042733, AF=17.24890252, AG=5.785430233, AH=6.902652745, AI=8.567912872, AJ=16.80640272, AK=46.13068297, AL=32.48270396, AM=6.704346197, AN=7.148989524, AO=7.661387766, AP=29.16460489, AQ=7.796745361, AR=25.70426119, AS=20.06678334
[133] E="Assumed ratio of tetanus mortalities among people under age 5 occurring after the neonatal period but before the age of Penta vaccination (6 weeks) to tetanus mortalities occurring in the neonatal period" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[135] C="Lower respiratory infections"
[136] E="Probability that a person will die of a lower respiratory infection before reaching age 5" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Lower respiratory infections",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I136; the stored result is all the export keeps  fmt 0.00%
        values: I=0.023390685, J=0.018787823, K=0.023068706, L=0.01387223, M=0.021079399, N=0.01695616, O=0.018438313, P=0.026957948, Q=0.021586078, R=0.008631043, S=0.017692972, T=0.006290583, U=0.007369406, V=0.00733338, W=0.010914292, X=0.007233136, Y=0.00653061, Z=0.008807684, AA=0.011309457, AB=0.008648343, AC=0.007752461, AD=0.004975645, AE=0.008219573, AF=0.005635233, AG=0.006925311, AH=0.005374371, AI=0.005648216, AJ=0.009993866, AK=0.012652618, AL=0.007272124, AM=0.00799731, AN=0.004606194, AO=0.004597797, AP=0.008021461, AQ=0.00814551, AR=0.018515733, AS=0.013456401
[137] E="Probability that a 5-year-old will die of a lower respiratory infection before reaching age 15" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Lower respiratory infections",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I137; the stored result is all the export keeps  fmt 0.00%
        values: I=0.001298445, J=0.001136902, K=0.001358999, L=0.000848418, M=0.001325756, N=0.001052452, O=0.001083798, P=0.001487164, Q=0.001579396, R=0.00054279, S=0.001159606, T=0.000438313, U=0.000477036, V=0.000461053, W=0.000839495, X=0.000604129, Y=0.000721752, Z=0.000601201, AA=0.000818631, AB=0.000492514, AC=0.000465323, AD=0.000394427, AE=0.00060762, AF=0.00042438, AG=0.000443956, AH=0.000388867, AI=0.000420064, AJ=0.000753327, AK=0.000857672, AL=0.000502423, AM=0.000580734, AN=0.000303436, AO=0.000294241, AP=0.00068802, AQ=0.000523182, AR=0.001213507, AS=0.000921898
[138] E="Probability that a 15-year-old will die of a lower respiratory infection before reaching age 50" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Lower respiratory infections",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I138; the stored result is all the export keeps  fmt 0.00%
        values: I=0.002586005, J=0.00203186, K=0.003081885, L=0.002004393, M=0.002148469, N=0.002520287, O=0.002528167, P=0.003306589, Q=0.002961165, R=0.001764135, S=0.002444501, T=0.001880042, U=0.001957972, V=0.002082136, W=0.002509839, X=0.00181658, Y=0.003680809, Z=0.00207159, AA=0.002309895, AB=0.002007432, AC=0.001824262, AD=0.00182818, AE=0.001742828, AF=0.001739745, AG=0.001960957, AH=0.002123181, AI=0.001496856, AJ=0.002433635, AK=0.002520823, AL=0.002077252, AM=0.001965618, AN=0.001386363, AO=0.001585732, AP=0.002490513, AQ=0.00194264, AR=0.002746134, AS=0.002595537
[139] E="Probability that a 50-year-old will die of a lower respiratory infection before reaching age 75" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Lower respiratory infections",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I139; the stored result is all the export keeps  fmt 0.00%
        values: I=0.023849512, J=0.02352892, K=0.024494371, L=0.016803436, M=0.018501934, N=0.02109105, O=0.025109776, P=0.024150318, Q=0.029711508, R=0.015782545, S=0.023351116, T=0.017447023, U=0.016405116, V=0.019350304, W=0.021737143, X=0.019471301, Y=0.032955525, Z=0.015790436, AA=0.019875108, AB=0.014327169, AC=0.015967831, AD=0.017175346, AE=0.011371433, AF=0.014655234, AG=0.019361124, AH=0.016970364, AI=0.011549145, AJ=0.015653005, AK=0.020421233, AL=0.018129064, AM=0.018137271, AN=0.014733298, AO=0.014182152, AP=0.015807042, AQ=0.015695869, AR=0.017242094, AS=0.022438887
[140] E="Lower respiratory infection mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Lower respiratory infections",'GBD estimates'!$N$3:$N$1713="Under 5")   <- Google-only formula recovered from the export wrapper, as in I140; the stored result is all the export keeps  fmt #,##0
        values: I=6666.160437, J=2486.36786, K=5391.465326, L=5468.270934, M=14601.87847, N=7218.508224, O=3722.428607, P=8155.291135, Q=3511.465494, R=1202.92937, S=2012.237586, T=378.814408, U=1398.002058, V=159.7895022, W=3330.832438, X=1209.228038, Y=415.8901035, Z=1061.768764, AA=1184.586367, AB=881.118419, AC=352.8307972, AD=629.688544, AE=1531.147811, AF=1744.136024, AG=582.2050582, AH=493.7507516, AI=758.7766907, AJ=1963.50028, AK=5381.905875, AL=2519.607052, AM=788.5256111, AN=522.2441219, AO=730.3035654, AP=3126.259236, AQ=789.6435423, AR=5542.047624, AS=2310.592523
[141] E="Early neonatal lower respiratory infection mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Lower respiratory infections",'GBD estimates'!$N$3:$N$1713="Early Neonatal")   <- Google-only formula recovered from the export wrapper, as in I141; the stored result is all the export keeps  fmt #,##0
        values: I=1061.467461, J=381.0681328, K=750.413681, L=981.2133565, M=2779.112992, N=1075.561854, O=697.047277, P=1055.148578, Q=335.622534, R=273.658547, S=319.0969645, T=99.18373242, U=357.6860169, V=33.50491455, W=886.0005902, X=300.3458283, Y=89.35648229, Z=272.6754375, AA=318.3975475, AB=195.6446153, AC=113.2588923, AD=160.875714, AE=465.8300061, AF=588.8475439, AG=162.1212496, AH=143.4555733, AI=307.9391204, AJ=498.6291859, AK=960.6172552, AL=703.5287218, AM=215.1188228, AN=185.6929629, AO=254.4659791, AP=803.0921082, AQ=215.7573264, AR=833.7026331, AS=517.0937589
[142] E="Late neonatal lower respiratory infection mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Lower respiratory infections",'GBD estimates'!$N$3:$N$1713="Late Neonatal")   <- Google-only formula recovered from the export wrapper, as in I142; the stored result is all the export keeps  fmt #,##0
        values: I=404.6041757, J=172.4965171, K=322.7686116, L=560.4574101, M=1432.33014, N=842.4771043, O=317.3714496, P=756.141429, Q=290.4911702, R=95.28330604, S=157.2835257, T=45.35458905, U=150.8925561, V=14.62465335, W=380.1906619, X=147.7294825, Y=42.64310619, Z=144.0685462, AA=132.6954545, AB=90.30950381, AC=36.88682191, AD=110.7200888, AE=160.3809941, AF=133.3791064, AG=67.57942849, AH=85.92015055, AI=119.6056327, AJ=245.6423763, AK=692.8217128, AL=453.9959429, AM=84.24543346, AN=98.76779349, AO=35.58003873, AP=449.0839803, AQ=77.82999324, AR=372.0457279, AS=188.4149133
[143] E="Assumed ratio of lower respiratory infection mortalities among people under age 5 occurring after the neonatal period but before the age of Penta and PCV vaccination (6 weeks) to lower respiratory infection mortalities occurring in the neonatal period" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[144] E="Proportion of lower respiratory infection deaths caused by pathogens addressed by the Penta vaccine (H. influenzae type B)" | F="%" | G="input" | I:AS="-" | AU="GW analysis" | AV="GW's analysis of disease etiology for lower respiratory infections and meningitis"
    H  entered values: H=0.0281715  fmt 0%
[145] E="Proportion of lower respiratory infection deaths caused by pathogens addressed by the PCV vaccine (S. pneumoniae)" | F="%" | G="input" | I:AS="-" | AU="GW analysis" | AV="GW's analysis of disease etiology for lower respiratory infections and meningitis"
    H  entered values: H=0.5041559  fmt 0%
[147] C="Meningitis"
[148] E="Probability that a person will die of meningitis before reaching age 5" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Meningitis",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I148; the stored result is all the export keeps  fmt 0.00%
        values: I=0.006177361, J=0.005211418, K=0.006472392, L=0.003542222, M=0.005411087, N=0.004841311, O=0.005304934, P=0.008024852, Q=0.009255404, R=0.001617762, S=0.004193349, T=0.001212024, U=0.00107499, V=0.00161615, W=0.002073541, X=0.001666184, Y=0.001242412, Z=0.001657807, AA=0.002014104, AB=0.0015937, AC=0.001259148, AD=0.000855174, AE=0.001555766, AF=0.000941128, AG=0.001190984, AH=0.00095864, AI=0.000818202, AJ=0.002113785, AK=0.003041217, AL=0.001363403, AM=0.00133794, AN=0.000678927, AO=0.000886172, AP=0.001575413, AQ=0.001552693, AR=0.004512629, AS=0.003392061
[149] E="Probability that a 5-year-old will die of meningitis before reaching age 15" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Meningitis",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I149; the stored result is all the export keeps  fmt 0.00%
        values: I=0.000920251, J=0.00078274, K=0.000975938, L=0.000543254, M=0.00085293, N=0.000744263, O=0.000848212, P=0.001182199, Q=0.001216374, R=0.000283224, S=0.00069414, T=0.000240103, U=0.000243766, V=0.000270451, W=0.000473177, X=0.00040184, Y=0.000249085, Z=0.000325336, AA=0.000445482, AB=0.000259059, AC=0.000237977, AD=0.000224853, AE=0.000322448, AF=0.000224958, AG=0.000238644, AH=0.000227058, AI=0.000225853, AJ=0.000428339, AK=0.000569156, AL=0.000309691, AM=0.000305717, AN=0.000165232, AO=0.000178382, AP=0.000398961, AQ=0.000279489, AR=0.000744871, AS=0.000678181
[150] E="Probability that a 15-year-old will die of meningitis before reaching age 50" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Meningitis",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I150; the stored result is all the export keeps  fmt 0.00%
        values: I=0.001870641, J=0.001396704, K=0.002364602, L=0.001256075, M=0.001435015, N=0.001813177, O=0.001952634, P=0.002694076, Q=0.002407406, R=0.000814486, S=0.001486466, T=0.000858825, U=0.000852011, V=0.001031929, W=0.001314864, X=0.001184471, Y=0.000896409, Z=0.000984157, AA=0.001159156, AB=0.000878335, AC=0.000771143, AD=0.000867108, AE=0.000886405, AF=0.000765457, AG=0.000900864, AH=0.000997862, AI=0.000690807, AJ=0.001291432, AK=0.001618747, AL=0.001119381, AM=0.000915458, AN=0.000610898, AO=0.000776371, AP=0.001314524, AQ=0.000877491, AR=0.001651731, AS=0.001933221
[151] E="Probability that a 50-year-old will die of meningitis before reaching age 75" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Meningitis",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I151; the stored result is all the export keeps  fmt 0.00%
        values: I=0.004939422, J=0.00469284, K=0.005174821, L=0.003177413, M=0.003663199, N=0.004443934, O=0.005659515, P=0.005851887, Q=0.006685653, R=0.002308496, S=0.00386879, T=0.002610774, U=0.002211325, V=0.003107491, W=0.003376875, X=0.003468907, Y=0.002667023, Z=0.002366756, AA=0.002996523, AB=0.002092001, AC=0.002224215, AD=0.002484024, AE=0.00176615, AF=0.002058023, AG=0.002707385, AH=0.00262762, AI=0.001698962, AJ=0.002590713, AK=0.003865714, AL=0.002996476, AM=0.00260227, AN=0.002077918, AO=0.002241338, AP=0.002582749, AQ=0.002348981, AR=0.003337364, AS=0.004682851
[152] E="Meningitis mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Meningitis",'GBD estimates'!$N$3:$N$1713="Under 5")   <- Google-only formula recovered from the export wrapper, as in I152; the stored result is all the export keeps  fmt #,##0
        values: I=1739.194164, J=683.0972966, K=1495.031252, L=1386.180635, M=3707.038833, N=2043.485593, O=1061.10668, P=2395.314093, Q=1492.521201, R=224.3632432, S=472.3934152, T=72.72755246, U=203.0302095, V=35.07375564, W=628.8831324, X=277.464135, Y=78.8276494, Z=198.8477264, AA=209.588632, AB=161.5680607, AC=57.04577686, AD=107.9134404, AE=288.455805, AF=290.3267632, AG=99.72279218, AH=87.79916158, AI=109.5447213, AJ=413.0022819, AK=1284.887491, AL=470.4288251, AM=131.3038019, AN=76.7641569, AO=140.3916862, AP=611.2231841, AQ=149.8260721, AR=1337.418391, AS=578.3361405
[153] E="Early neonatal meningitis mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Meningitis",'GBD estimates'!$N$3:$N$1713="Early Neonatal")   <- Google-only formula recovered from the export wrapper, as in I153; the stored result is all the export keeps  fmt #,##0
        values: I=106.4141194, J=39.26907751, K=72.15888587, L=94.85391153, M=232.5389148, N=108.2306589, O=74.78046252, P=112.9247982, Q=52.77654376, R=20.82072545, S=28.76934075, T=8.364610002, U=22.41188221, V=2.930334988, W=68.72042112, X=29.149782, Y=7.597028806, Z=22.0691039, AA=26.03058789, AB=15.21239842, AC=8.398213867, AD=12.76307736, AE=36.68629771, AF=43.57592011, AG=11.45004907, AH=11.61158209, AI=21.65063764, AJ=43.50322354, AK=92.28288516, AL=61.83767961, AM=16.32538475, AN=13.57805059, AO=20.95907005, AP=66.10390092, AQ=17.25377488, AR=79.06687657, AS=53.62660007
[154] E="Late neonatal meningitis mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Meningitis",'GBD estimates'!$N$3:$N$1713="Late Neonatal")   <- Google-only formula recovered from the export wrapper, as in I154; the stored result is all the export keeps  fmt #,##0
        values: I=52.03234816, J=22.47834852, K=40.57253079, L=68.29007617, M=157.4103247, N=105.1597916, O=44.52235959, P=105.0810759, Q=58.31154912, R=9.239309279, S=17.47134003, T=4.712088948, U=11.73715441, V=1.616658064, W=37.0440206, X=17.84102987, Y=4.592414057, Z=14.38200631, AA=13.62012144, AB=8.540034917, AC=3.405789601, AD=10.89327711, AE=16.43220052, AF=13.26588654, AG=6.007446286, AH=8.6705455, AI=10.25538763, AJ=27.30440462, AK=84.11014099, AL=47.05543466, AM=8.11726436, AN=9.057157988, AO=3.908863392, AP=47.21916433, AQ=7.757917506, AR=44.60534573, AS=24.43461597
[155] E="Assumed ratio of meningitis mortalities among people under age 5 occurring after the neonatal period but before the age of Penta and PCV vaccination (6 weeks) to meningitis mortalities occurring in the neonatal period" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[156] E="Proportion of meningitis deaths caused by pathogens addressed by the Penta vaccine (H. influenzae type B) according to GBD 2019" [note] | F="%" | G="input" | I:AS="-" | AU="GBD 2019"
    H  entered values: H=0.2189  fmt 0%
[157] E="Adjustment for alignment with Hib meningitis burden estimates from View-Hub" | F="%" | G="input" | I:AS="-" | AU="GW analysis" | AV="GW's analysis of disease etiology for lower respiratory infections and meningitis"
    H  entered values: H=0.11261  fmt 0%
[158] E="Proportion of meningitis deaths caused by pathogens addressed by the PCV vaccine (S. pneumoniae) according to GBD 2019" [note] | F="%" | G="input" | I:AS="-" | AU="GBD 2019"
    H  entered values: H=0.2672  fmt 0%
[159] E="Adjustment for alignment with pneumococcal meningitis burden estimates from View-Hub" | F="%" | G="input" | I:AS="-" | AU="GW analysis" | AV="GW's analysis of disease etiology for lower respiratory infections and meningitis"
    H  entered values: H=1.00085  fmt 0%
[161] C="Diarrheal disease"
[162] E="Probability that a person will die of diarrheal disease before reaching age 5" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diarrheal diseases",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I162; the stored result is all the export keeps  fmt 0.00%
        values: I=0.028953826, J=0.019935049, K=0.023778119, L=0.01066086, M=0.019142781, N=0.020195653, O=0.022145719, P=0.03220683, Q=0.038689546, R=0.008317334, S=0.017929219, T=0.003771386, U=0.003005545, V=0.008466792, W=0.011690826, X=0.009844375, Y=0.004539302, Z=0.00495511, AA=0.007927072, AB=0.004365989, AC=0.004120486, AD=0.00271251, AE=0.004333639, AF=0.002607964, AG=0.003592045, AH=0.002748778, AI=0.002528933, AJ=0.006564346, AK=0.011935639, AL=0.00391545, AM=0.004007555, AN=0.002237864, AO=0.002368033, AP=0.005945687, AQ=0.004619085, AR=0.019506681, AS=0.014523595
[163] E="Probability that a 5-year-old will die of diarrheal disease before reaching age 15" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diarrheal diseases",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I163; the stored result is all the export keeps  fmt 0.00%
        values: I=0.001404528, J=0.000853859, K=0.000897047, L=0.000336525, M=0.000638931, N=0.000930212, O=0.001073511, P=0.001322957, Q=0.001353697, R=0.000323519, S=0.000724649, T=0.000154387, U=0.000131084, V=0.000489032, W=0.000711628, X=0.00064437, Y=0.000305489, Z=0.000176048, AA=0.000381868, AB=0.000147834, AC=0.000148033, AD=0.000181021, AE=0.000143824, AF=0.000119542, AG=0.000220572, AH=0.000188882, AI=7.57e-05, AJ=0.000365466, AK=0.000588147, AL=0.000172906, AM=0.000221703, AN=0.000105538, AO=0.000168951, AP=0.000418418, AQ=0.000142167, AR=0.000845421, AS=0.000959022
[164] E="Probability that a 15-year-old will die of diarrheal disease before reaching age 50" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diarrheal diseases",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I164; the stored result is all the export keeps  fmt 0.00%
        values: I=0.004800212, J=0.002629884, K=0.003693331, L=0.001387744, M=0.002059414, N=0.003840535, O=0.004186265, P=0.005418147, Q=0.004713418, R=0.0009358, S=0.002464247, T=0.000956354, U=0.000762501, V=0.002117225, W=0.002781602, X=0.002375827, Y=0.001715319, Z=0.000967394, AA=0.001784197, AB=0.000891718, AC=0.000905281, AD=0.001086224, AE=0.000710434, AF=0.000683345, AG=0.001335379, AH=0.001365595, AI=0.000435125, AJ=0.00190647, AK=0.002810532, AL=0.001056943, AM=0.001194849, AN=0.000674307, AO=0.001094594, AP=0.002257257, AQ=0.000824424, AR=0.003444727, AS=0.004175441
[165] E="Probability that a 50-year-old will die of diarrheal disease before reaching age 75" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diarrheal diseases",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I165; the stored result is all the export keeps  fmt 0.00%
        values: I=0.036211497, J=0.026063001, K=0.025191224, L=0.009476781, M=0.01495977, N=0.026991937, O=0.035335125, P=0.033801047, Q=0.040274929, R=0.005661203, S=0.018103953, T=0.006871675, U=0.004802819, V=0.013675997, W=0.018155837, X=0.019158209, Y=0.011142639, Z=0.005654098, AA=0.012145436, AB=0.004878092, AC=0.005995222, AD=0.007440561, AE=0.003652784, AF=0.004392525, AG=0.009759322, AH=0.008120277, AI=0.002439656, AJ=0.00992103, AK=0.019015231, AL=0.007177345, AM=0.008441165, AN=0.0051643, AO=0.007085762, AP=0.011590778, AQ=0.005148075, AR=0.018454295, AS=0.030197009
[166] E="Diarrheal disease mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Diarrheal diseases",'GBD estimates'!$N$3:$N$1713="Under 5")   <- Google-only formula recovered from the export wrapper, as in I166; the stored result is all the export keeps  fmt #,##0
        values: I=8284.409952, J=2640.339554, K=5560.070956, L=4192.868343, M=13242.14664, N=8617.388016, O=4482.685739, P=9779.802062, Q=6371.181551, R=1158.951025, S=2039.447727, T=226.7086025, U=568.4169959, V=184.6330508, W=3569.77128, X=1648.8014, Y=288.6730333, Z=595.7234079, AA=828.3284596, AB=443.4822393, AC=187.053837, AD=342.7345588, AE=805.0707054, AF=805.4659353, AG=301.2737867, AH=252.0689133, AI=338.9915872, AJ=1286.590325, AK=5074.362776, AL=1353.408118, AM=394.033726, AN=253.304712, AO=375.5448951, AP=2313.872491, AQ=446.675248, AR=5842.760068, AS=2495.721895
[167] E="Diarrheal disease mortalities caused by rotavirus per year among people under age 5" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$AC$3:$AC$193,'GBD estimates'!$V$3:$V$193=I$3,'GBD estimates'!$Y$3:$Y$193="Under 5")   <- Google-only formula recovered from the export wrapper, as in I167; the stored result is all the export keeps  fmt #,##0
        values: I=3625.84195, J=1137.834685, K=2410.60305, L=1273.448484, M=5377.093494, N=3786.844637, O=2091.245025, P=4572.028262, Q=2970.120621, R=345.3519197, S=739.4865851, T=71.41582122, U=150.2886761, V=66.14280564, W=1294.586663, X=690.0244535, Y=93.3782931, Z=177.9011811, AA=263.2212521, AB=74.54850696, AC=48.08834941, AD=99.83601953, AE=239.3896887, AF=223.1192041, AG=102.1907455, AH=107.931083, AI=85.10946315, AJ=476.5676973, AK=2177.328018, AL=488.6068849, AM=115.2410781, AN=74.45673938, AO=134.9534832, AP=807.2348061, AQ=123.9583812, AR=2380.243036, AS=1117.05
[168] E="Early neonatal diarrheal disease mortalities caused by rotavirus per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$AC$3:$AC$193,'GBD estimates'!$V$3:$V$193=I$3,'GBD estimates'!$Y$3:$Y$193="Early Neonatal")   <- Google-only formula recovered from the export wrapper, as in I168; the stored result is all the export keeps  fmt #,##0
        values: I=96.03063654, J=28.65677424, K=50.36035612, L=30.22220588, M=144.822164, N=88.0938199, O=62.04717829, P=100.3682836, Q=45.55628334, R=13.63670803, S=19.9199481, T=4.026044539, U=9.323578194, V=2.258670114, W=54.1284809, X=23.56598928, Y=4.107578218, Z=9.718463401, AA=14.37802528, AB=4.227489024, AC=3.622453428, AD=6.25564421, AE=14.38416767, AF=16.91253031, AG=5.643334207, AH=6.095884171, AI=8.754156649, AJ=20.66530714, AK=60.25987435, AL=27.97002503, AM=7.69293674, AN=6.283501683, AO=8.293630658, AP=37.95574115, AQ=7.313247348, AR=53.52855002, AS=44.82340316
[169] E="Late neonatal diarrheal disease mortalities caused by rotavirus per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$AC$3:$AC$193,'GBD estimates'!$V$3:$V$193=I$3,'GBD estimates'!$Y$3:$Y$193="Late Neonatal")   <- Google-only formula recovered from the export wrapper, as in I169; the stored result is all the export keeps  fmt #,##0
        values: I=98.96516718, J=26.23729569, K=48.78350373, L=36.54373339, M=170.2882011, N=132.9720289, O=53.28450667, P=124.715188, Q=70.13753585, R=21.61580495, S=27.37456524, T=3.634324906, U=8.425251297, V=3.594939414, W=70.28343001, X=32.90400786, Y=4.058509018, Z=10.68371767, AA=12.83494185, AB=4.108390579, AC=2.740234995, AD=7.777543056, AE=12.46753535, AF=9.218298886, AG=4.688631751, AH=6.915606089, AI=8.469825947, AJ=21.54317609, AK=86.34534535, AL=34.02095421, AM=6.59126176, AN=6.517577825, AO=3.348123559, AP=46.4290133, AQ=5.946327088, AR=56.00350404, AS=33.0291859
[170] E="Assumed ratio of diarrheal disease mortalities caused by rotavirus among people under age 5 occurring after the neonatal period but before the age of rotavirus vaccination (6 weeks) to diarrheal disease mortalities caused by rotavirus occurring in the neonatal period" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[172] C="Measles"
[173] E="Probability that a person will die of measles before reaching age 5" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Measles",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I173; the stored result is all the export keeps  fmt 0.00%
        values: I=0.001684193, J=0.000921641, K=0.001855196, L=0.000622002, M=0.000637374, N=0.001680384, O=0.001550532, P=0.002217853, Q=0.00256188, R=0.000141832, S=0.000508638, T=0.000189306, U=0.000145828, V=0.000356325, W=0.000284489, X=0.000585515, Y=0.000227998, Z=0.00020488, AA=0.000259696, AB=0.000180419, AC=0.000173715, AD=0.000122419, AE=0.000135426, AF=0.000101351, AG=0.000245612, AH=0.000251249, AI=8.71e-05, AJ=0.000346226, AK=0.000547186, AL=0.000183463, AM=0.00017625, AN=0.00010284, AO=0.00017111, AP=0.00023164, AQ=0.000174496, AR=0.000564633, AS=0.001123738
[174] E="Probability that a 5-year-old will die of measles before reaching age 15" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Measles",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I174; the stored result is all the export keeps  fmt 0.00%
        values: I=0.000258566, J=0.000138837, K=0.000290386, L=0.000109043, M=0.000102012, N=0.000259127, O=0.000246282, P=0.000344136, Q=0.000360388, R=2.44e-05, S=8e-05, T=3.4e-05, U=2.65e-05, V=5.56e-05, W=4.97e-05, X=9.23e-05, Y=3.92e-05, Z=3.87e-05, AA=5.07e-05, AB=2.72e-05, AC=3.07e-05, AD=2.35e-05, AE=2.46e-05, AF=1.98e-05, AG=4.42e-05, AH=4.89e-05, AI=1.83e-05, AJ=5.95e-05, AK=8.68e-05, AL=3.22e-05, AM=3.34e-05, AN=1.93e-05, AO=2.84e-05, AP=4.82e-05, AQ=2.97e-05, AR=9.21e-05, AS=0.000172181
[175] E="Probability that a 15-year-old will die of measles before reaching age 50" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Measles",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I175; the stored result is all the export keeps  fmt 0.00%
        values: I=5.31e-05, J=2.4e-05, K=7.73e-05, L=2.23e-05, M=1.9e-05, N=5.92e-05, O=5.1e-05, P=8.11e-05, Q=7.78e-05, R=5.71e-06, S=1.86e-05, T=8.59e-06, U=7.19e-06, V=1.39e-05, W=1.25e-05, X=2.39e-05, Y=9.57e-06, Z=9.26e-06, AA=1.17e-05, AB=6.52e-06, AC=6.97e-06, AD=6.58e-06, AE=6.57e-06, AF=5.32e-06, AG=1.17e-05, AH=1.24e-05, AI=4.67e-06, AJ=1.51e-05, AK=2.22e-05, AL=9.41e-06, AM=8.05e-06, AN=5e-06, AO=7.49e-06, AP=1.34e-05, AQ=6.71e-06, AR=2e-05, AS=4.79e-05
[176] E="Probability that a 50-year-old will die of measles before reaching age 75" | F="%" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Measles",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I176; the stored result is all the export keeps  fmt 0.00%
        values: I=1.3e-05, J=6.97e-06, K=1.36e-05, L=5.24e-06, M=5.1e-06, N=1.35e-05, O=1.28e-05, P=1.72e-05, Q=1.78e-05, R=1.28e-06, S=3.65e-06, T=2.07e-06, U=1.49e-06, V=2.87e-06, W=2.53e-06, X=5.37e-06, Y=2.15e-06, Z=1.87e-06, AA=2.4e-06, AB=1.49e-06, AC=1.67e-06, AD=1.3e-06, AE=1.37e-06, AF=1.18e-06, AG=2.43e-06, AH=3.1e-06, AI=1.08e-06, AJ=3.03e-06, AK=5.11e-06, AL=1.99e-06, AM=1.67e-06, AN=1.2e-06, AO=1.74e-06, AP=2.55e-06, AQ=1.61e-06, AR=4.87e-06, AS=9.88e-06
[177] E="Measles mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Measles",'GBD estimates'!$N$3:$N$1713="Under 5")   <- Google-only formula recovered from the export wrapper, as in I177; the stored result is all the export keeps  fmt #,##0
        values: I=472.6800099, J=120.4429596, K=427.1372344, L=242.91073, M=435.1934643, N=707.7079348, O=309.3255788, P=659.3052148, Q=411.1880719, R=19.64992346, S=57.15170644, T=11.3511831, U=27.52427559, V=7.726148051, W=86.17436042, X=97.4300913, Y=14.45558554, Z=24.5496389, AA=26.99088502, AB=18.27260394, AC=7.864191713, AD=15.43996003, AE=25.08451142, AF=31.24723193, AG=20.55180154, AH=22.99981667, AI=11.65287169, AJ=67.56362384, AK=230.7773845, AL=63.24989724, AM=17.2829085, AN=11.62308299, AO=27.09449686, AP=89.78641677, AQ=16.82160947, AR=166.8788999, AS=191.2894986
[178] E="Measles mortalities per year among people under age 1" | F="#" | G="input" | H="-" | AU="GBD 2021"
    I:AS  =SUM(FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Measles",'GBD estimates'!$N$3:$N$1713="Early Neonatal"),FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Measles",'GBD estimates'!$N$3:$N$1713="Late Neonatal"),FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Measles",'GBD estimates'!$N$3:$N$1713="Post Neonatal"))   <- Google-only formula recovered from the export wrapper, as in I178; the stored result is all the export keeps  fmt #,##0
        values: I=123.6158501, J=32.77345624, K=116.0566233, L=74.96143679, M=116.1328452, N=209.1222026, O=86.07944075, P=175.7971347, Q=110.6578518, R=6.245814071, S=16.75551183, T=3.128830425, U=8.324464269, V=2.099747283, W=28.50790177, X=29.56511455, Y=3.708497067, Z=7.372635941, AA=9.30597901, AB=4.691736835, AC=2.190584213, AD=4.65032017, AE=8.222003395, AF=9.336035784, AG=5.181093854, AH=6.943144129, AI=3.804454448, AJ=21.01233846, AK=69.09166579, AL=18.58617067, AM=3.664630471, AN=3.407159141, AO=7.295412577, AP=29.76393726, AQ=4.950529953, AR=48.29191406, AS=53.76490975
[179] E="Assumed proportion of measles mortalities among people under age 1 occurring before the age of measles vaccination (6 months)" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.75  fmt 0%
[181] C="Probability of death among the unvaccinated population for older age groups"
[182] E="Adjustment for lower vaccine coverage among 5-14-year-olds represented in GBD 2021 disease burden estimates" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=-0.5  fmt 0%
[183] E="Adjustment for reduction in vaccine efficacy over time for 5-14-year-olds" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=-0.1  fmt 0%
[184] E="Adjustment for expected change in vaccine-preventable disease burden over time for 5-14-year-olds" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=-0.1  fmt 0%
[185] E="Adjustment for lower vaccine coverage among 15-49-year-olds represented in GBD 2021 disease burden estimates" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=-0.8  fmt 0%
[186] E="Adjustment for reduction in vaccine efficacy over time for 15-49-year-olds" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=-0.4  fmt 0%
[187] E="Adjustment for expected change in vaccine-preventable disease burden over time for 15-49-year-olds" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=-0.3  fmt 0%
[188] E="Adjustment for lower vaccine coverage among 50-74-year-olds represented in GBD 2021 disease burden estimates" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=-0.9  fmt 0%
[189] E="Adjustment for reduction in vaccine efficacy over time for 50-74-year-olds" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=-0.7  fmt 0%
[190] E="Adjustment for expected change in vaccine-preventable disease burden over time for 50-74-year-olds" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=-0.6  fmt 0%
[192] A="Treatment effect"
[194] C="Vaccination coverage rates for the control group of the New Incentives RCT"
[195] E="Proportion of children in the New Incentives RCT control group who reported receiving the BCG vaccine" | F="%" | G="input" | I:AS="-" | AU="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.63  fmt 0%
[196] E="Proportion of children in the New Incentives RCT control group who reported receiving the 1st dose of the Penta vaccine" | F="%" | G="input" | I:AS="-" | AU="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.5419  fmt 0%
[197] E="Proportion of children in the New Incentives RCT control group who reported receiving the 2nd dose of the Penta vaccine" | F="%" | G="input" | I:AS="-" | AU="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.3961  fmt 0%
[198] E="Proportion of children in the New Incentives RCT control group who reported receiving the 3rd dose of the Penta vaccine" | F="%" | G="input" | I:AS="-" | AU="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.2978  fmt 0%
[199] E="Proportion of children in the New Incentives RCT control group who reported receiving the 1st dose of the PCV vaccine" | F="%" | G="input" | I:AS="-" | AU="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.4954  fmt 0%
[200] E="Proportion of children in the New Incentives RCT control group who reported receiving the 2nd dose of the PCV vaccine" | F="%" | G="input" | I:AS="-" | AU="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.3554  fmt 0%
[201] E="Proportion of children in the New Incentives RCT control group who reported receiving the 3rd dose of the PCV vaccine" | F="%" | G="input" | I:AS="-" | AU="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.266  fmt 0%
[202] E="Proportion of children in the New Incentives RCT control group who reported receiving the measles vaccine" | F="%" | G="input" | I:AS="-" | AU="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.5894  fmt 0%
[204] C="Adjustment for self-report bias"
[205] E="Adjustment for self-report bias in the New Incentives RCT" [note] | F="%" | G="input" | I:AS="-" | AU="GW analysis" | AV="GW's analysis of self-report bias in vaccine coverage sources for New Incentives"
    H  entered values: H=-0.2768959  fmt 0%
[207] C="Treatment effects found by the New Incentives' RCT"
[208] E="Increase in the proportion of children receiving the BCG vaccine" | F="%" | G="input" | I:AS="-" | AU="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.1642  fmt 0%
[209] E="Increase in the proportion of children receiving the 1st dose of the Penta vaccine" | F="%" | G="input" | I:AS="-" | AU="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.2093  fmt 0%
[210] E="Increase in the proportion of children receiving the 2nd dose of the Penta vaccine" | F="%" | G="input" | I:AS="-" | AU="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.2659  fmt 0%
[211] E="Increase in the proportion of children receiving the 3rd dose of the Penta vaccine" | F="%" | G="input" | I:AS="-" | AU="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.275  fmt 0%
[212] E="Increase in the proportion of children receiving the 1st dose of the PCV vaccine" | F="%" | G="input" | I:AS="-" | AU="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.2227  fmt 0%
[213] E="Increase in the proportion of children receiving the 2nd dose of the PCV vaccine" | F="%" | G="input" | I:AS="-" | AU="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.2726  fmt 0%
[214] E="Increase in the proportion of children receiving the 3rd dose of the PCV vaccine" | F="%" | G="input" | I:AS="-" | AU="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.2471  fmt 0%
[215] E="Increase in the proportion of children receiving the measles vaccine" | F="%" | G="input" | I:AS="-" | AU="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.1432  fmt 0%
[217] A="Outputs"
[219] C="Counterfactual vaccination coverage"
[220] E="Proportion of vaccinated children who are enrolled in New Incentives' program" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.95  fmt 0%
[222] C="Effect of the program on vaccination coverage"
[223] E="Internal validity adjustment" | F="%" | G="input" | I:AS="-" | AU="GiveWell, New Incentives IV adjustment, 2024"
    H  entered values: H=-0.12  fmt 0%
[225] A="Outcomes"
[227] C="Mortality reduction among people under age 5"
[228] E="Mortalities indirectly attributable to vaccine-preventable disease per mortality directly caused by vaccine-preventable disease" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.75  fmt #,##0.00
[229] E="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease incidence" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=1  fmt 0%
[231] C="Mortality reduction among people over age 5"
[232] E="Discount rate for deaths averted in the future" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0.005  fmt 0.0%
[233] E="Average years between vaccination and a mortality occuring among 5-15-year-olds" | F="#" | G="input" | I:AS="-"
    H  =AVERAGE(5,15)   <- as written in H233  fmt #,##0.0
        values: H=10
[234] E="Average years between vaccination and a mortality occuring among 15-49-year-olds" | F="#" | G="input" | I:AS="-"
    H  =AVERAGE(15,50)   <- as written in H234  fmt #,##0.0
        values: H=32.5
[235] E="Average years between vaccination and a mortality occuring among 50-74-year-olds" | F="#" | G="input" | I:AS="-"
    H  =AVERAGE(50,75)   <- as written in H235  fmt #,##0.0
        values: H=62.5
[237] C="Long-term income increases for people under age 15"
[238] E="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by seasonal malaria chemoprevention (SMC)" [note] | F="#" | G="input" | I:AS="-" | AU="GW's SMC CEA" [note]
    H  entered values: H=0.30647  fmt 0.00
[239] E="Adjustment for income increases generated by New Incentives' program compared to SMC" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0  fmt 0%
[241] C="Consumption increases"
[242] E="Travel cost of bringing a child to a health clinic for vaccination" [note] | F="₦" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=200  fmt [$₦]#,##0
[243] E="Number of routine vaccination visits incentivized by New Incentives' program" | F="#" | G="input" | I:AS="-" | AU="New Incentives"
    H  entered values: H=5  fmt #,##0
[244] E="Size of cash transfer disbursed for the routine vaccination visit at birth" [note] | F="₦" | G="input" | I:AS="-" | AU="New Incentives Program Protocols, 2018-2020"
    H  entered values: H=500  fmt [$₦]#,##0
[245] E="Size of cash transfer disbursed for the routine vaccination visit at 6 weeks" [note] | F="₦" | G="input" | I:AS="-" | AU="New Incentives Program Protocols, 2018-2020"
    H  entered values: H=500  fmt [$₦]#,##0
[246] E="Size of cash transfer disbursed for the routine vaccination visit at 10 weeks" [note] | F="₦" | G="input" | I:AS="-" | AU="New Incentives Program Protocols, 2018-2020"
    H  entered values: H=500  fmt [$₦]#,##0
[247] E="Size of cash transfer disbursed for the routine vaccination visit at 14 weeks" [note] | F="₦" | G="input" | I:AS="-" | AU="New Incentives Program Protocols, 2018-2020"
    H  entered values: H=500  fmt [$₦]#,##0
[248] E="Size of cash transfer disbursed for the routine vaccination visit at 9 months" [note] | F="₦" | G="input" | I:AS="-" | AU="New Incentives Program Protocols, 2018-2020"
    H  entered values: H=2000  fmt [$₦]#,##0
[249] E="Nigerian naira per U.S. dollar" [note] | F="₦" | G="input" | I:AS="-" | AU="Exchange Rates UK, 2019"
    H  =1/0.00276   <- as written in H249  fmt [$₦]#,##0
        values: H=362.3188406
[250] E="Average number of people per household" [note] | F="#" | G="input" | I:AS="-" | AU="GW's analysis of average household size in Northwest Nigeria"
    H  entered values: H=6.8
[251] E="Baseline annual consumption per capita" [note] | F="$" | G="input" | I:AS="-" | AU="GiveDirectly CEA"
    H  entered values: H=285.92  fmt "$"#,##0
[253] A="Value of outcomes"
[255] C="Value of outcomes"
[256] E="Value assigned to averting a death from vaccine-preventable disease of a person under age 5" | F="UoV" | G="input" | I:AS="-" | AU="GW value judgment" | AV="GW's moral weights and discount rate"
    H  entered values: H=116.25262  fmt 0
[257] E="Value assigned to averting a death from vaccine-preventable disease of a person age 5-14" | F="UoV" | G="input" | I:AS="-" | AU="GW value judgment" | AV="GW's moral weights and discount rate"
    H  entered values: H=133.7  fmt 0
[258] E="Value assigned to averting a death from vaccine-preventable disease of a person age 15-49" | F="UoV" | G="input" | I:AS="-" | AU="GW value judgment" | AV="GW's moral weights and discount rate"
    H  entered values: H=103.58571  fmt 0
[259] E="Value assigned to averting a death from vaccine-preventable disease of a person age 50-74" | F="UoV" | G="input" | I:AS="-" | AU="GW value judgment" | AV="GW's moral weights and discount rate"
    H  entered values: H=42.44  fmt 0
[260] E="Value assigned to doubling consumption for one person for one year" | F="UoV" | G="input" | I:AS="-" | AU="GW value judgment" | AV="GW's moral weights and discount rate"
    H  entered values: H=1  fmt 0.0
[261] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="input" | I:AS="-" | AU="GW value judgment" | AV="GW's moral weights and discount rate"
    H  =H260/ln(2)   <- as written in H261  fmt 0.0
        values: H=1.442695041
[263] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[265] C="Cost-effectiveness of GiveDirectly"
[266] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" | F="UoV" | G="input" | I:AS="-" | AU="GW analysis" | AV="GW's GiveDirectly CEA"
    H  entered values: H=0.0033545  fmt 0.000
[268] A="Adjustments"
[270] C="Supplemental grantee-level adjustments" [note]
[271] D="Risk of wastage"
[272] E="Double treatment" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0  fmt 0%
[273] E="Ineffective goods" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0  fmt 0%
[274] E="Goods purchased and left in storage until they expire / recipients don't receive cash or it is taken back from them inappropriately" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0  fmt 0%
[275] D="Quality of monitoring and evaluation"
[276] E="Misappropriation without monitoring results" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0  fmt 0%
[277] E="False monitoring results" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=-0.02  fmt 0%
[278] D="Confidence in funds being used for intended purpose"
[279] E="Change of priorities" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0  fmt 0%
[280] E="Non-funding bottlenecks" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[281] E="Within-org fungibility" [note] | F="%" | G="input" | I:AS="-" | AU="GW guesstimate"
    H  entered values: H=0  fmt 0%
[283] C="Supplemental intervention-level adjustments" [note]
[284] E="Morbidity effects from directly incentivized vaccines and rotavirus" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate" | AV="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.06  fmt 0%
[285] E="Morbidity effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate" | AV="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.007  fmt 0%
[286] E="Inflation" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate" | AV="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.05  fmt 0%
[287] E="Treatment costs averted from prevention" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate" | AV="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.2  fmt 0%
[288] E="Investment of income increases" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate" | AV="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.05  fmt 0%
[289] E="Increased clinic utilization" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate" | AV="GW's supplemental intervention-level adjustments"
    H  entered values: H=0  fmt 0%
[290] E="Lower likelihood of infecting others" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate" | AV="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.06  fmt 0%
[291] E="Herd immunity" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate" | AV="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.125  fmt 0%
[292] E="Mortality effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate" | AV="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.036  fmt 0%
[293] E="Effects during outbreaks" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate" | AV="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.04  fmt 0%
[294] E="Increasing vaccination rates independent of New Incentives' program" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate" | AV="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.175  fmt 0%
[295] E="Vaccine-derived polio outbreaks" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate" | AV="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.02  fmt 0%
[296] E="Serotype replacement" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate" | AV="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.04  fmt 0%
[297] E="Increased timeliness of vaccination" | F="%" | G="input" | I:AS="-" | AU="GW guesstimate" | AV="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.035  fmt 0%
[299] A="Leverage and funging adjustment"
[301] C="Leveraged government and Gavi costs"
[302] E="Domestic government costs incurred per child counterfactually vaccinated" | F="$" | G="input" | I:AS="-" | AU="GW analysis" | AV="GW's analysis of New Incentives cost per infant immunized"
    H  entered values: H=34.28598  fmt "$"#,##0.00
[303] E="Gavi costs incurred per child counterfactually vaccinated" | F="$" | G="input" | I:AS="-" | AU="GW analysis" | AV="GW's analysis of New Incentives cost per infant immunized"
    H  entered values: H=28.63798  fmt "$"#,##0.00
[305] C="Probability of scenarios in the absence of philanthropic funding"
[306] E="Scenario 1: Domestic governments would replace the grantee's costs" [note] | F="%" | G="input" | H="-" | AU="GW analysis"
    I:AS  entered values: I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1, AK=0.1, AL=0.1, AM=0.1, AN=0.1, AO=0.1, AP=0.1, AQ=0.1, AR=0.1, AS=0.1  fmt 0%
[308] C="Proportion of the program that would still occur in each scenario"
[309] E="Scenario 1: Domestic governments would replace the grantee's costs" | F="%" | G="input" | I:AS="-" | AU="GW analysis"
    H  entered values: H=1  fmt 0%
[310] E="Scenario 2: Distributions would go unfunded" | F="%" | G="input" | I:AS="-" | AU="GW analysis"
    H  entered values: H=0  fmt 0%
[312] C="Counterfactual value of spending from non-philanthropic actors"
[313] E="Counterfactual value per dollar spent by domestic governments on immunization programs" | F="UoV" | G="input" | I:AS="-" | AU="GW analysis" | AV="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.005057  fmt 0.000
[314] E="Counterfactual value per dollar spent by Gavi" | F="UoV" | G="input" | I:AS="-" | AU="GW analysis" | AV="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.007  fmt 0.000
```
