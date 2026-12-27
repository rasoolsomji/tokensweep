# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives – current states of operation" | R="New Incentives – prospective states" | AF="New Incentives – prospective states"
[2] I:AV="Nigeria"
[3] A="Inputs" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna - cohort 17" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kaduna" | AH="Kogi" | AI="Kwara" | AJ="Lagos" | AK="Nasarawa" | AL="Niger" | AM="Niger - cohorts 32 & 36" | AN="Niger - cohort 34" | AO="Ogun" | AP="Ondo" | AQ="Osun" | AR="Oyo" | AS="Plateau" | AT="Rivers" | AU="Taraba" | AV="Yobe" | AX="Source" | AY="GW analysis and discussion"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)"
    F:AV  ='Main CEA'!F242   <- as written in F4
        values: F=xbenchmark, G=calc, H=-, I=20.03960646, J=10.02083846, K=18.1775049, L=9.002767152, M=12.61282684, N=16.80973361, O=29.03701301, P=38.57993882, Q=31.32991169, R=1.694686289, S=3.935219868, T=1.609054963, U=1.790338065, V=2.664778133, W=2.997034537, X=5.069321927, Y=1.476570392, Z=2.079573564, AA=1.081805798, AB=1.530220442, AC=1.220357858, AD=1.083937019, AE=1.430095056, AF=1.168377171, AG=5.190946506, AH=2.260662053, AI=1.992350509, AJ=1.120746184, AK=3.261541663, AL=7.304670065, AM=8.772466493, AN=5.309486223, AO=2.397980114, AP=2.149756328, AQ=1.159477323, AR=1.730630738, AS=2.193617991, AT=1.550050732, AU=6.395027811, AV=11.47196265
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" [note] | F="$" | G="input" | I:AV="-" | AX="Arbitrary value"
    H  entered values: H=1000000  fmt "$"#,##0
[10] C="Cost per child covered"
[11] E="Cost per infant enrolled in the program" | F="$" | G="input" | I:AV="-" | AX="New Incentives, Summary of Funding Gap Estimates (unpublished)"
    H  entered values: H=16.26  fmt "$"#,##0.00
[12] E="Adjustment for repeat enrollments" | F="%" | G="input" | AX="GW analysis" | AY="GW's analysis of New Incentives cost per infant immunized"
    H  entered values: H=0.107211  fmt 0.00%
[14] A="Vaccine efficacy"
[16] C="Vaccine efficacy rates from meta-analyses"
[17] E="BCG vaccine efficacy rate from Abubakar et al. 2013" [note] | F="%" | G="input" | I:AV="-" | AX="Abubakar et al. 2013"
    H  entered values: H=0.66  fmt 0%
[18] E="DTP vaccine efficacy rate from the LiST meta-analysis (part of the Penta vaccine)" [note] | F="%" | G="input" | I:AV="-" | AX="Lives Saved Tool (LiST)" [note]
    H  entered values: H=0.94  fmt 0%
[19] E="Hib vaccine efficacy rate from Thumburu et al. 2015 (part of the Penta vaccine)" [note] | F="%" | G="input" | I:AV="-" | AX="Thumburu et al. 2015"
    H  entered values: H=0.82  fmt 0%
[20] E="PCV vaccine efficacy rate from the LiST meta-analysis" [note] | F="%" | G="input" | I:AV="-" | AX="Cutts et al. 2005 and Klugman et al. 2003"
    H  entered values: H=0.475  fmt 0%
[21] E="Rotavirus vaccine efficacy rate from the LiST meta-analysis" [note] | F="%" | G="input" | I:AV="-" | AX="Lives Saved Tool (LiST)" [note]
    H  entered values: H=0.46  fmt 0%
[22] E="Measles single dose vaccine efficacy rate from the LiST meta-analysis" [note] | F="%" | G="input" | I:AV="-" | AX="Lives Saved Tool (LiST)" [note]
    H  entered values: H=0.85  fmt 0%
[23] E="Measles two-dose vaccine efficacy rate, adjusted from the LiST meta-analysis" [note] | F="%" | G="input" | I:AV="-" | AX="Lives Saved Tool (LiST)" [note]
    H  entered values: H=0.9  fmt 0%
[25] C="Adjustment for geography-specific vaccine efficacy"
[26] E="Measles vaccine efficacy rate GiveWell infers from the results of IDinsight's biomarkers pilot, assuming the results are entirely explained by vaccine efficacy" [note] | F="%" | G="input" | I:AV="-" | AX="GW analysis" | AY="GW's analysis of the biomarkers pilot results for Nigeria"
    H  entered values: H=0.2572674  fmt 0%
[27] E="Measles vaccine efficacy rate implied by the results of Fowotade et al. 2015" [note] | F="%" | G="input" | I:AV="-" | AX="Fowotade et al. 2015"
    H  entered values: H=0.686  fmt 0%
[28] E="Measles vaccine efficacy rate from Uzicanin and Zimmerman 2011" [note] | F="%" | G="input" | I:AV="-" | AX="Uzicanin and Zimmerman 2011"
    H  entered values: H=0.73  fmt 0%
[29] E="Weight assigned to the vaccine efficacy rate from the LiST meta-analysis" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.2  fmt 0%
[30] E="Weight assigned to the vaccine efficacy rate GiveWell infers from the results of IDinsight's biomarkers pilot" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[31] E="Weight assigned to the vaccine efficacy rate implied by the results of Fowotade et al. 2015" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.35  fmt 0%
[32] E="Weight assigned to the vaccine efficacy rate from Uzicanin and Zimmerman 2011" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.35  fmt 0%
[33] E="Proportion of the adjustment for geography-specific measles vaccine efficacy that applies to other vaccines" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.75  fmt 0%
[35] C="Vaccine coverage in trials"
[36] E="Vaccination coverage rate in the trials informing our vaccine efficacy estimates" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.95  fmt 0%
[38] A="Baseline vaccination coverage"
[40] C="Populations targeted by New Incentives' coverage surveys"
[41] E="Number of local government areas (LGAs) within the state" | F="#" | G="input" | H="-" | AX="Local government areas of Nigeria"
    I:AV  entered values: I=20, J=11, K=27, L=6, M=44, N=34, O=21, P=23, Q=14, R=17, S=21, T=31, U=21, V=8, W=23, X=27, Y=18, Z=25, AA=12, AB=18, AC=16, AD=17, AE=6, AF=27, AG=23, AH=21, AI=16, AJ=20, AK=13, AL=25, AM=12, AN=6, AO=20, AP=18, AQ=30, AR=33, AS=17, AT=23, AU=16, AV=17  fmt 0
[42] E="Number of LGAs surveyed by New Incentives' coverage surveys" | F="#" | G="input" | H="-" | AX="GW analysis" | AY="GW's analysis of vaccination coverage found in New Incentives' rapid assessments"
    I:AV  entered values: I=20, J=11, K=23, L=6, M=44, N=12, O=16, P=14, Q=1, R=0, S=18, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=18, AH=0, AI=0, AJ=0, AK=0, AL=18, AM=12, AN=6, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=9, AV=10  fmt 0
[43] E="Starting year of New Incentives' coverage surveys" | F="#" | G="input" | H="-" | AV="2024" [note] | AX="New Incentives, data from coverage surveys"
    I:AU  entered values: I=2022, J=2022, K=2021, L=2023, M=2022, N=2021, O=2023, P=2022, Q=2022, R=0, S=2023, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=2023, AH=0, AI=0, AJ=0, AK=0, AL=2024, AM=2024, AN=2024, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=2023
[44] E="Ending year of New Incentives' coverage surveys" | F="#" | G="input" | H="-" | AX="New Incentives, data from coverage surveys"
    I:AV  entered values: I=2022, J=2023, K=2022, L=2023, M=2023, N=2022, O=2023, P=2022, Q=2022, R=0, S=2023, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=2023, AH=0, AI=0, AJ=0, AK=0, AL=2024, AM=2024, AN=2024, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=2023, AV=2024
[45] E="Adjustment for higher confidence in coverage survey results" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[47] C="Baseline vaccination coverage found in New Incentives' coverage surveys"
[48] E="Proportion of children reported to have received the BCG vaccine in New Incentives' coverage surveys" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-" | AX="GW analysis" | AY="GW's analysis of vaccination coverage found in New Incentives' rapid assessments"
    I:Q,S,AG,AL:AN,AU:AV  entered values: I=0.5521, J=0.7284, K=0.6074, L=0.6377, M=0.6149, N=0.4236, O=0.4004, P=0.3495, Q=0.214, S=0.8902, AG=0.77, AL=0.6645, AM=0.616, AN=0.7582, AU=0.7636, AV=0.6278  fmt 0%
[49] E="Proportion of children reported to have received the 1st dose of the Penta vaccine in New Incentives' coverage surveys" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-" | AX="GW analysis" | AY="GW's analysis of vaccination coverage found in New Incentives' rapid assessments"
    I:Q,S,AG,AL:AN,AU:AV  entered values: I=0.4931, J=0.6764, K=0.572, L=0.5973, M=0.5621, N=0.3916, O=0.3379, P=0.2712, Q=0.1376, S=0.8611, AG=0.74, AL=0.6285, AM=0.5652, AN=0.751, AU=0.7279, AV=0.5899  fmt 0%
[50] E="Proportion of children reported to have received the 2nd dose of the Penta vaccine in New Incentives' coverage surveys" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-" | AX="GW analysis" | AY="GW's analysis of vaccination coverage found in New Incentives' rapid assessments"
    I:Q,S,AG,AL:AN,AU:AV  entered values: I=0.4471, J=0.6332, K=0.5154, L=0.507, M=0.4824, N=0.374, O=0.2428, P=0.2598, Q=0.1256, S=0.7904, AG=0.67, AL=0.5276, AM=0.4625, AN=0.6535, AU=0.6596, AV=0.4777  fmt 0%
[51] E="Proportion of children reported to have received the 3rd dose of the Penta vaccine in New Incentives' coverage surveys" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-" | AX="GW analysis" | AY="GW's analysis of vaccination coverage found in New Incentives' rapid assessments"
    I:Q,S,AG,AL:AN,AU:AV  entered values: I=0.354, J=0.5015, K=0.3966, L=0.4094, M=0.3687, N=0.2963, O=0.1543, P=0.1881, Q=0.0876, S=0.6962, AG=0.58, AL=0.3906, AM=0.3363, AN=0.4955, AU=0.5581, AV=0.3791  fmt 0%
[52] E="Proportion of children reported to have received the 1st dose of the measles vaccine in New Incentives' coverage surveys" | F="%" | G="input" | H="-" | R="-" | T:AF="-" | AH:AK="-" | AO:AT="-" | AX="GW analysis" | AY="GW's analysis of vaccination coverage found in New Incentives' rapid assessments"
    I:Q,S,AG,AL:AN,AU:AV  entered values: I=0.3526, J=0.4886, K=0.3738, L=0.323, M=0.3228, N=0.2629, O=0.2326, P=0.2126, Q=0.1405, S=0.5884, AG=0.54, AL=0.3553, AM=0.308, AN=0.4466, AU=0.5086, AV=0.3495  fmt 0%
[54] C="Baseline vaccination coverage found in coverage surveys, adjusted for self-report bias"
[55] E="Adjustment for self-report bias in New Incentives' coverage surveys" [note] | F="%" | G="input" | I:AV="-" | AX="GW analysis" | AY="GW's analysis of vaccination coverage found in New Incentives' rapid assessments"
    H  entered values: H=0.00059  fmt 0.00%
[57] C="Baseline vaccination coverage found in 2021 MICS coverage surveys"
[58] E="Proportion of children reported to have received the BCG vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AX="Nigeria MICS report, 2021" [note]
    I:K,M:AV  entered values: I=0.491, J=0.59, K=0.635, M=0.603, N=0.569, O=0.636, P=0.337, Q=0.508, R=0.905, S=0.836, T=0.856, U=0.844, V=0.789, W=0.817, X=0.648, Y=0.931, Z=0.835, AA=0.993, AB=0.923, AC=0.99, AD=0.991, AE=0.952, AF=0.947, AG=0.781, AH=0.923, AI=0.723, AJ=0.944, AK=0.792, AL=0.667, AM=0.667, AN=0.667, AO=0.723, AP=0.751, AQ=0.93, AR=0.825, AS=0.877, AT=0.903, AU=0.711, AV=0.752  fmt 0%
    L  =AG58   <- as written in L58  fmt 0%
        values: L=0.781
[59] E="Proportion of children reported to have received the 1st dose of the Penta vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AX="Nigeria MICS report, 2021" [note]
    I:K,M:AV  entered values: I=0.423, J=0.542, K=0.614, M=0.549, N=0.53, O=0.595, P=0.288, Q=0.45, R=0.882, S=0.75, T=0.862, U=0.829, V=0.775, W=0.808, X=0.579, Y=0.931, Z=0.81, AA=0.991, AB=0.922, AC=0.946, AD=0.985, AE=0.905, AF=0.941, AG=0.726, AH=0.862, AI=0.663, AJ=0.924, AK=0.719, AL=0.621, AM=0.621, AN=0.621, AO=0.667, AP=0.734, AQ=0.914, AR=0.756, AS=0.8, AT=0.896, AU=0.715, AV=0.738  fmt 0%
    L  =AG59   <- as written in L59  fmt 0%
        values: L=0.726
[60] E="Proportion of children reported to have received the 2nd dose of the Penta vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AX="Nigeria MICS report, 2021" [note]
    I:K,M:AV  entered values: I=0.376, J=0.512, K=0.564, M=0.47, N=0.466, O=0.584, P=0.184, Q=0.353, R=0.86, S=0.666, T=0.823, U=0.754, V=0.76, W=0.745, X=0.453, Y=0.918, Z=0.755, AA=0.99, AB=0.908, AC=0.943, AD=0.967, AE=0.872, AF=0.932, AG=0.665, AH=0.74, AI=0.641, AJ=0.901, AK=0.647, AL=0.497, AM=0.497, AN=0.497, AO=0.58, AP=0.682, AQ=0.882, AR=0.642, AS=0.779, AT=0.871, AU=0.653, AV=0.712  fmt 0%
    L  =AG60   <- as written in L60  fmt 0%
        values: L=0.665
[61] E="Proportion of children reported to have received the 3rd dose of the Penta vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AX="Nigeria MICS report, 2021" [note]
    I:K,M:AV  entered values: I=0.313, J=0.38, K=0.488, M=0.424, N=0.412, O=0.551, P=0.115, Q=0.248, R=0.75, S=0.539, T=0.731, U=0.736, V=0.702, W=0.628, X=0.301, Y=0.75, Z=0.699, AA=0.987, AB=0.827, AC=0.849, AD=0.908, AE=0.796, AF=0.888, AG=0.603, AH=0.632, AI=0.551, AJ=0.847, AK=0.54, AL=0.394, AM=0.394, AN=0.394, AO=0.413, AP=0.626, AQ=0.815, AR=0.569, AS=0.654, AT=0.781, AU=0.524, AV=0.642  fmt 0%
    L  =AG61   <- as written in L61  fmt 0%
        values: L=0.603
[62] E="Proportion of children reported to have received the 1st dose of the PCV vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AX="Nigeria MICS report, 2021" [note]
    I:K,M:AV  entered values: I=0.415, J=0.522, K=0.606, M=0.544, N=0.518, O=0.596, P=0.218, Q=0.459, R=0.888, S=0.747, T=0.843, U=0.829, V=0.771, W=0.788, X=0.539, Y=0.931, Z=0.792, AA=0.992, AB=0.895, AC=0.956, AD=0.985, AE=0.913, AF=0.935, AG=0.72, AH=0.847, AI=0.636, AJ=0.924, AK=0.709, AL=0.575, AM=0.575, AN=0.575, AO=0.647, AP=0.721, AQ=0.906, AR=0.751, AS=0.786, AT=0.895, AU=0.708, AV=0.72  fmt 0%
    L  =AG62   <- as written in L62  fmt 0%
        values: L=0.72
[63] E="Proportion of children reported to have received the 2nd dose of the PCV vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AX="Nigeria MICS report, 2021" [note]
    I:K,M:AV  entered values: I=0.38, J=0.467, K=0.555, M=0.466, N=0.439, O=0.569, P=0.142, Q=0.355, R=0.851, S=0.669, T=0.816, U=0.75, V=0.751, W=0.711, X=0.378, Y=0.918, Z=0.734, AA=0.99, AB=0.855, AC=0.895, AD=0.959, AE=0.872, AF=0.912, AG=0.647, AH=0.719, AI=0.607, AJ=0.886, AK=0.634, AL=0.498, AM=0.498, AN=0.498, AO=0.566, AP=0.656, AQ=0.828, AR=0.626, AS=0.687, AT=0.853, AU=0.619, AV=0.681  fmt 0%
    L  =AG63   <- as written in L63  fmt 0%
        values: L=0.647
[64] E="Proportion of children reported to have received the 3rd dose of the PCV vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AX="Nigeria MICS report, 2021" [note]
    I:K,M:AV  entered values: I=0.313, J=0.369, K=0.483, M=0.399, N=0.391, O=0.539, P=0.1, Q=0.268, R=0.665, S=0.538, T=0.705, U=0.736, V=0.665, W=0.563, X=0.305, Y=0.732, Z=0.693, AA=0.987, AB=0.774, AC=0.83, AD=0.906, AE=0.796, AF=0.855, AG=0.59, AH=0.621, AI=0.532, AJ=0.799, AK=0.507, AL=0.396, AM=0.396, AN=0.396, AO=0.396, AP=0.61, AQ=0.689, AR=0.57, AS=0.61, AT=0.789, AU=0.504, AV=0.631  fmt 0%
    L  =AG64   <- as written in L64  fmt 0%
        values: L=0.59
[65] E="Proportion of children reported to have received the 1st dose of the measles vaccine in the 2021 MICS survey" | F="%" | G="input" | H="-" | AX="Nigeria MICS report, 2021" [note]
    I:K,M:AV  entered values: I=0.308, J=0.367, K=0.559, M=0.405, N=0.437, O=0.632, P=0.191, Q=0.46, R=0.749, S=0.613, T=0.72, U=0.671, V=0.664, W=0.68, X=0.387, Y=0.796, Z=0.732, AA=0.923, AB=0.798, AC=0.945, AD=0.796, AE=0.895, AF=0.753, AG=0.567, AH=0.723, AI=0.642, AJ=0.863, AK=0.566, AL=0.546, AM=0.546, AN=0.546, AO=0.56, AP=0.66, AQ=0.804, AR=0.611, AS=0.703, AT=0.846, AU=0.654, AV=0.713  fmt 0%
    L  =AG65   <- as written in L65  fmt 0%
        values: L=0.567
[66] E="Proportion of children reported to have received the 2nd dose of the measles vaccine in the 2021 MICS survey" [note] | F="%" | G="input" | H="-" | AX="Nigeria MICS report, 2021" [note]
    I:K,M:AL,AO:AV  entered values: I=0.108, J=0.178, K=0.327, M=0.142, N=0.247, O=0.549, P=0.185, Q=0.325, R=0.609, S=0.305, T=0.451, U=0.648, V=0.567, W=0.324, X=0.175, Y=0.534, Z=0.511, AA=0.664, AB=0.491, AC=0.655, AD=0.655, AE=0.463, AF=0.405, AG=0.309, AH=0.571, AI=0.34, AJ=0.675, AK=0.268, AL=0.2, AO=0.415, AP=0.497, AQ=0.542, AR=0.443, AS=0.26, AT=0.536, AU=0.386, AV=0.484  fmt 0%
    L  =AG66   <- as written in L66  (pattern 1 of 3 in this row)  fmt 0%
        values: L=0.309
    AM  =AL66   <- as written in AM66  (pattern 2 of 3 in this row)  fmt 0%
        values: AM=0.2
    AN  =AL66   <- as written in AN66  (pattern 3 of 3 in this row)  fmt 0%
        values: AN=0.2
[68] C="Baseline vaccination coverage found in 2017 MICS coverage surveys"
[69] E="Proportion of children reported to have received the 1st dose of the Penta vaccine in the 2017 MICS survey" | F="%" | G="input" | H="-" | AX="Nigeria MICS report, 2017" [note]
    I:K,M:AV  entered values: I=0.353, J=0.447, K=0.195, M=0.279, N=0.282, O=0.202, P=0.094, Q=0.147, R=0.816, S=0.566, T=0.802, U=0.895, V=0.612, W=0.683, X=0.729, Y=0.835, Z=0.757, AA=0.797, AB=0.886, AC=0.871, AD=0.849, AE=0.877, AF=0.881, AG=0.437, AH=0.637, AI=0.708, AJ=0.936, AK=0.564, AL=0.363, AM=0.363, AN=0.363, AO=0.711, AP=0.764, AQ=0.831, AR=0.691, AS=0.699, AT=0.82, AU=0.359, AV=0.175  fmt 0%
    L  =AG69   <- as written in L69  fmt 0%
        values: L=0.437
[70] E="Proportion of children reported to have received the 2nd dose of the Penta vaccine in the 2017 MICS survey" | F="%" | G="input" | H="-" | AX="Nigeria MICS report, 2017" [note]
    I:K,M:AV  entered values: I=0.252, J=0.291, K=0.09, M=0.209, N=0.183, O=0.167, P=0.052, Q=0.095, R=0.686, S=0.503, T=0.734, U=0.824, V=0.503, W=0.595, X=0.639, Y=0.769, Z=0.637, AA=0.662, AB=0.861, AC=0.801, AD=0.786, AE=0.719, AF=0.717, AG=0.325, AH=0.476, AI=0.613, AJ=0.856, AK=0.447, AL=0.306, AM=0.306, AN=0.306, AO=0.589, AP=0.714, AQ=0.657, AR=0.649, AS=0.571, AT=0.728, AU=0.2, AV=0.113  fmt 0%
    L  =AG70   <- as written in L70  fmt 0%
        values: L=0.325
[71] E="Proportion of children reported to have received the 3rd dose of the Penta vaccine in the 2017 MICS survey" | F="%" | G="input" | H="-" | AX="Nigeria MICS report, 2017" [note]
    I:K,M:AV  entered values: I=0.185, J=0.25, K=0.071, M=0.159, N=0.121, O=0.113, P=0.029, Q=0.089, R=0.548, S=0.379, T=0.684, U=0.762, V=0.426, W=0.574, X=0.477, Y=0.695, Z=0.572, AA=0.544, AB=0.745, AC=0.722, AD=0.738, AE=0.657, AF=0.656, AG=0.295, AH=0.384, AI=0.491, AJ=0.802, AK=0.349, AL=0.2, AM=0.2, AN=0.2, AO=0.521, AP=0.662, AQ=0.6, AR=0.541, AS=0.452, AT=0.66, AU=0.164, AV=0.087  fmt 0%
    L  =AG71   <- as written in L71  fmt 0%
        values: L=0.295
[72] E="Proportion of children reported to have received the BCG vaccine in the 2017 MICS survey" | F="%" | G="input" | H="-" | AX="Nigeria MICS report, 2017" [note]
    I:K,M:AV  entered values: I=0.412, J=0.544, K=0.256, M=0.337, N=0.285, O=0.226, P=0.163, Q=0.19, R=0.871, S=0.674, T=0.824, U=0.885, V=0.659, W=0.664, X=0.806, Y=0.882, Z=0.809, AA=0.825, AB=0.967, AC=0.865, AD=0.932, AE=0.875, AF=0.956, AG=0.514, AH=0.733, AI=0.721, AJ=0.929, AK=0.638, AL=0.381, AM=0.381, AN=0.381, AO=0.8, AP=0.831, AQ=0.875, AR=0.771, AS=0.801, AT=0.82, AU=0.397, AV=0.163  fmt 0%
    L  =AG72   <- as written in L72  fmt 0%
        values: L=0.514
[73] E="Proportion of children reported to have received the 1st dose of the measles vaccine in the 2017 MICS survey" | F="%" | G="input" | H="-" | AX="Nigeria MICS report, 2017" [note]
    I:K,M:AV  entered values: I=0.222, J=0.324, K=0.104, M=0.241, N=0.211, O=0.255, P=0.098, Q=0.162, R=0.704, S=0.488, T=0.637, U=0.75, V=0.516, W=0.536, X=0.581, Y=0.737, Z=0.637, AA=0.576, AB=0.861, AC=0.801, AD=0.812, AE=0.763, AF=0.746, AG=0.431, AH=0.65, AI=0.669, AJ=0.88, AK=0.497, AL=0.312, AM=0.312, AN=0.312, AO=0.587, AP=0.722, AQ=0.67, AR=0.531, AS=0.653, AT=0.707, AU=0.292, AV=0.147  fmt 0%
    L  =AG73   <- as written in L73  fmt 0%
        values: L=0.431
[75] C="Self-report adjustments for MICS surveys"
[76] E="Proportion of positive responses that came from self-report in the 2021 MICS survey" [note] | F="%" | G="input" | I:AV="-" | AX="GW analysis" | AY="GW's analysis of self-report bias in vaccine coverage sources for New Incentives"
    H  entered values: H=0.217176  fmt 0%
[77] E="Proportion of positive responses that came from self-report in the 2017 MICS survey" [note] | F="%" | G="input" | I:AV="-" | AX="GW analysis" | AY="GW's analysis of self-report bias in vaccine coverage sources for New Incentives"
    H  entered values: H=0.4415068  fmt 0%
[79] C="Estimated change in counterfactual vaccination coverage over time"
[80] E="Estimated change per year in the proportion of children that are unvaccinated, in the absence of New Incentives" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate" [note]
    H  entered values: H=-0.05  fmt 0%
[82] C="Weighting of coverage estimates from different sources for the rotavirus vaccine"
[83] E="Weight placed on estimated coverage for the Penta vaccine for estimating rotavirus vaccine coverage" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[84] E="Weight placed on estimated coverage for the PCV vaccine for estimating rotavirus vaccine coverage" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  =1-H83   <- as written in H84  fmt 0%
        values: H=0.5
[86] C="Baseline coverage for the rotavirus vaccine"
[87] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 1st dose of the rotavirus vaccine" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0  fmt 0%
[88] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 2nd dose of the rotavirus vaccine" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0  fmt 0%
[89] E="Proportion of people under age 5 represented in GBD 2021 disease burden estimates who received the 3rd dose of the rotavirus vaccine" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0  fmt 0%
[91] C="Weighting of vaccination coverage estimates from different sources for the measles vaccine"
[92] E="Weight placed on the results of New Incentives' coverage surveys for estimating measles vaccine coverage" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0  fmt 0%
[93] E="Weight placed on the results of the 2021 MICS survey for estimating measles vaccine coverage" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=1  fmt 0%
[95] C="Proportion of vaccine efficacy provided by individual doses"
[96] E="Proportion of total Penta vaccine efficacy provided by the 1st dose" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.35  fmt 0%
[97] E="Proportion of total Penta vaccine efficacy provided by the 2nd dose" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.55  fmt 0%
[98] E="Proportion of total Penta vaccine efficacy provided by the 3rd dose" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[99] E="Proportion of total PCV vaccine efficacy provided by the 1st dose" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.35  fmt 0%
[100] E="Proportion of total PCV vaccine efficacy provided by the 2nd dose" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.55  fmt 0%
[101] E="Proportion of total PCV vaccine efficacy provided by the 3rd dose" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[102] E="Proportion of total rotavirus vaccine efficacy provided by the 1st dose" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.75  fmt 0%
[103] E="Proportion of total rotavirus vaccine efficacy provided by the 2nd dose" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.15  fmt 0%
[104] E="Proportion of total rotavirus vaccine efficacy provided by the 3rd dose" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[105] E="Proportion of total measles vaccine efficacy provided by the 1st dose" [note] | F="%" | G="calc" | I:AV="-" | AX="GW guesstimate"
    H  =H22/H23   <- as written in H105  fmt 0%
        values: H=0.9444444444
[106] E="Proportion of total measles vaccine efficacy provided by the 2nd dose" [note] | F="%" | G="calc" | I:AV="-" | AX="GW guesstimate"
    H  =1-H105   <- as written in H106  fmt 0%
        values: H=0.05555555556
[108] A="Disease burden"
[110] C="Tuberculosis"
[111] E="Probability that a person will die of tuberculosis before reaching age 5" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tuberculosis",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I111; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.003629763, J=0.001693533, K=0.004321809, M=0.001723095, N=0.002687563, O=0.002755632, P=0.004692335, Q=0.005920174, R=0.000340487, S=0.001242071, T=0.000232857, U=0.000236873, V=0.000342083, W=0.000561141, X=0.000540748, Y=0.000308884, Z=0.00034876, AA=0.000484387, AB=0.000327009, AC=0.000293915, AD=0.000173117, AE=0.000302269, AF=0.000186819, AG=0.000876042, AH=0.000243976, AI=0.000189327, AJ=0.000125611, AK=0.000519729, AL=0.000903152, AO=0.00024853, AP=0.000298102, AQ=0.000132551, AR=0.000138701, AS=0.000383821, AT=0.000322044, AU=0.001380717, AV=0.00187352
    L  =AG111   <- as written in L111  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.000876042
    AM:AN  =AL111   <- as written in AM111  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.000903152, AN=0.000903152
[112] E="Probability that a 5-year-old will die of tuberculosis before reaching age 15" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tuberculosis",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I112; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.000531146, J=0.000260845, K=0.000599109, M=0.000283003, N=0.000411465, O=0.000446374, P=0.000662009, Q=0.000743129, R=6.21e-05, S=0.000209726, T=5.57e-05, U=6.09e-05, V=6.31e-05, W=0.000151165, X=0.000139579, Y=6.49e-05, Z=7.6e-05, AA=0.000116521, AB=6.15e-05, AC=5.64e-05, AD=5.95e-05, AE=7.68e-05, AF=5.32e-05, AG=0.000139527, AH=5.79e-05, AI=5.45e-05, AJ=4.73e-05, AK=0.000116059, AL=0.000179674, AO=7.43e-05, AP=6.96e-05, AQ=3.91e-05, AR=3.29e-05, AS=0.000114084, AT=6.51e-05, AU=0.000235176, AV=0.000388626
    L  =AG112   <- as written in L112  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.000139527
    AM:AN  =AL112   <- as written in AM112  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.000179674, AN=0.000179674
[113] E="Probability that a 15-year-old will die of tuberculosis before reaching age 50" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tuberculosis",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I113; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.007150253, J=0.004007767, K=0.008685948, M=0.003815045, N=0.006867301, O=0.007345394, P=0.010104002, Q=0.008822924, R=0.001712444, S=0.003254575, T=0.001947567, U=0.001891574, V=0.002199333, W=0.00325216, X=0.002925094, Y=0.002153522, Z=0.002148009, AA=0.002777193, AB=0.002017867, AC=0.001820839, AD=0.00191537, AE=0.001753646, AF=0.00167821, AG=0.002843472, AH=0.002003066, AI=0.002403157, AJ=0.001213453, AK=0.003105895, AL=0.003950397, AO=0.00235567, AP=0.002089846, AQ=0.001299033, AR=0.001446772, AS=0.00310694, AT=0.001856172, AU=0.004273474, AV=0.006708114
    L  =AG113   <- as written in L113  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.002843472
    AM:AN  =AL113   <- as written in AM113  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.003950397, AN=0.003950397
[114] E="Probability that a 50-year-old will die of tuberculosis before reaching age 75" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tuberculosis",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I114; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.049361812, J=0.030242318, K=0.052337352, M=0.024547523, N=0.043092487, O=0.052878712, P=0.055929714, Q=0.065277222, R=0.012599879, S=0.023004763, T=0.013029136, U=0.012334946, V=0.014655927, W=0.021009252, X=0.022167906, Y=0.014441764, Z=0.011944601, AA=0.01787577, AB=0.01091559, AC=0.012048696, AD=0.013674896, AE=0.00979287, AF=0.011610331, AG=0.017468647, AH=0.015085468, AI=0.013966852, AJ=0.007392705, AK=0.015409974, AL=0.024823515, AO=0.015866669, AP=0.01415755, AQ=0.011586001, AR=0.008549682, AS=0.015257187, AT=0.011869172, AU=0.020851106, AV=0.043770944
    L  =AG114   <- as written in L114  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.017468647
    AM:AN  =AL114   <- as written in AM114  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.024823515, AN=0.024823515
[115] E="Proportion of tuberculosis mortalities among people under age 5 that occur prior to the age of BCG vaccination (birth)" | F="%" | G="input" | I:K="-" | M:AV="-" | AX="GW guesstimate"
    H  entered values: H=0  fmt 0%
    L  =AG115   <- as written in L115  fmt 0.00%
        values: L=-
[117] C="Diphtheria"
[118] E="Probability that a person will die of diphtheria before reaching age 5" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diphtheria",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I118; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.000501357, J=0.000347103, K=0.000579052, M=0.000247733, N=0.000380731, O=0.000728763, P=0.001418658, Q=0.001618551, R=8.6e-06, S=6.78e-05, T=6.75e-06, U=3.9e-06, V=1.97e-05, W=1.97e-05, X=4.71e-05, Y=6.97e-06, Z=9.24e-06, AA=1.09e-05, AB=7.59e-06, AC=4.02e-06, AD=3.45e-06, AE=7.94e-06, AF=3.61e-06, AG=0.000105863, AH=1.13e-05, AI=6.94e-06, AJ=1.67e-06, AK=3.13e-05, AL=0.00011796, AO=1.32e-05, AP=7.03e-06, AQ=2.14e-06, AR=9.46e-06, AS=1.22e-05, AT=7.55e-06, AU=0.000140862, AV=0.000257334
    L  =AG118   <- as written in L118  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.000105863
    AM:AN  =AL118   <- as written in AM118  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.00011796, AN=0.00011796
[119] E="Probability that a 5-year-old will die of diphtheria before reaching age 15" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diphtheria",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I119; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=5.88e-05, J=4.39e-05, K=6.71e-05, M=3.53e-05, N=4.59e-05, O=0.000109744, P=0.000181069, Q=0.000177977, R=1.73e-06, S=1.08e-05, T=1.72e-06, U=1.09e-06, V=3.69e-06, W=5.81e-06, X=1.11e-05, Y=1.8e-06, Z=2.39e-06, AA=3.31e-06, AB=1.29e-06, AC=9.22e-07, AD=1.21e-06, AE=2.29e-06, AF=1.1e-06, AG=1.99e-05, AH=2.65e-06, AI=2.12e-06, AJ=7.23e-07, AK=7.4e-06, AL=2.42e-05, AO=3.91e-06, AP=1.75e-06, AQ=7.36e-07, AR=2.21e-06, AS=4.13e-06, AT=1.64e-06, AU=2.6e-05, AV=4.46e-05
    L  =AG119   <- as written in L119  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=1.99e-05
    AM:AN  =AL119   <- as written in AM119  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=2.42e-05, AN=2.42e-05
[120] E="Probability that a 15-year-old will die of diphtheria before reaching age 50" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diphtheria",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I120; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=2.77e-05, J=2.01e-05, K=3.52e-05, M=1.33e-05, N=2.68e-05, O=5.9e-05, P=9.35e-05, Q=8.01e-05, R=1.33e-06, S=5.37e-06, T=1.61e-06, U=9.81e-07, V=3.66e-06, W=3.95e-06, X=8.26e-06, Y=1.75e-06, Z=1.85e-06, AA=2.24e-06, AB=1.15e-06, AC=8.56e-07, AD=1.27e-06, AE=1.5e-06, AF=1.01e-06, AG=1.12e-05, AH=2.62e-06, AI=2.66e-06, AJ=5.6e-07, AK=5.77e-06, AL=1.63e-05, AO=3.58e-06, AP=1.37e-06, AQ=7.63e-07, AR=2.52e-06, AS=3.35e-06, AT=1.33e-06, AU=1.36e-05, AV=3.04e-05
    L  =AG120   <- as written in L120  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=1.12e-05
    AM:AN  =AL120   <- as written in AM120  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=1.63e-05, AN=1.63e-05
[121] E="Probability that a 50-year-old will die of diphtheria before reaching age 75" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diphtheria",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I121; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=4.12e-05, J=3.15e-05, K=4.55e-05, M=2.15e-05, N=3.93e-05, O=8.1e-05, P=0.000127981, Q=0.000112303, R=1.62e-06, S=6.74e-06, T=1.93e-06, U=1.22e-06, V=3.89e-06, W=4.12e-06, X=1.26e-05, Y=1.97e-06, Z=2.21e-06, AA=2.4e-06, AB=1.45e-06, AC=9.39e-07, AD=1.53e-06, AE=2.1e-06, AF=1.21e-06, AG=1.6e-05, AH=2.93e-06, AI=3.27e-06, AJ=8.27e-07, AK=6.82e-06, AL=2.05e-05, AO=4.03e-06, AP=1.48e-06, AQ=9.36e-07, AR=3.23e-06, AS=4.25e-06, AT=1.58e-06, AU=2.03e-05, AV=4.25e-05
    L  =AG121   <- as written in L121  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=1.6e-05
    AM:AN  =AL121   <- as written in AM121  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=2.05e-05, AN=2.05e-05
[122] E="Diphtheria mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$R$3:$R$1371,'GBD estimates'!$K$3:$K$1371=I$3,'GBD estimates'!$L$3:$L$1371="Diphtheria",'GBD estimates'!$N$3:$N$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I122; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=140.5925717, J=45.34226006, K=133.2007348, M=169.1040064, N=160.2021903, O=145.3019295, P=421.4909505, Q=259.6096777, R=1.190982076, S=7.614581744, T=0.404695933, U=0.736387658, V=0.427061552, W=5.977126705, X=7.83703306, Y=0.442144401, Z=1.107272456, AA=1.131173934, AB=0.768267778, AC=0.18189512, AD=0.435656185, AE=1.471213539, AF=1.111986737, AG=41.32786631, AH=0.946029637, AI=0.634968963, AJ=0.222869375, AK=6.108897635, AL=49.73510111, AO=4.554478784, AP=0.689545242, AQ=0.242134115, AR=1.497399123, AS=4.711166399, AT=0.727269737, AU=41.61988576, AV=43.77835685
    L  =AG122   <- as written in L122  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=41.32786631
    AM:AN  =AL122   <- as written in AM122  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=49.73510111, AN=49.73510111
[123] E="Diphtheria mortalities per year among people under age 1" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =SUM(FILTER('GBD estimates'!$R$3:$R$1371,'GBD estimates'!$K$3:$K$1371=I$3,'GBD estimates'!$L$3:$L$1371="Diphtheria",'GBD estimates'!$N$3:$N$1371="Early Neonatal"),FILTER('GBD estimates'!$R$3:$R$1371,'GBD estimates'!$K$3:$K$1371=I$3,'GBD estimates'!$L$3:$L$1371="Diphtheria",'GBD estimates'!$N$3:$N$1371="Late Neonatal"),FILTER('GBD estimates'!$R$3:$R$1371,'GBD estimates'!$K$3:$K$1371=I$3,'GBD estimates'!$L$3:$L$1371="Diphtheria",'GBD estimates'!$N$3:$N$1371="Post Neonatal"))   <- Google-only formula recovered from the export wrapper, as in I123; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=17.73593433, J=7.34543864, K=17.62269744, M=24.367067, N=29.1714306, O=26.00676359, P=63.04011149, Q=45.4811006, R=0.372585776, S=1.846267923, T=0.09461251, U=0.226625696, V=0.082234531, W=2.270374832, X=2.079454236, Y=0.108272675, Z=0.316802014, AA=0.44419353, AB=0.113344909, AC=0.044328215, AD=0.134094899, AE=0.481958407, AF=0.325161876, AG=10.45679282, AH=0.168110394, AI=0.164143709, AJ=0.075080269, AK=1.656832671, AL=12.71493864, AO=1.144057378, AP=0.084029561, AQ=0.066767652, AR=0.288561387, AS=1.722023852, AT=0.195401276, AU=10.43434373, AV=7.820044894
    L  =AG123   <- as written in L123  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=10.45679282
    AM:AN  =AL123   <- as written in AM123  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=12.71493864, AN=12.71493864
[124] E="Assumed proportion of diphtheria mortalities among people under age 1 occurring before the age of Penta vaccination (6 weeks)" | F="%" | G="input" | I:K="-" | M:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.15  fmt 0%
    L  =AG124   <- as written in L124  fmt 0.00%
        values: L=-
[126] C="Pertussis"
[127] E="Probability that a person will die of pertussis before reaching age 5" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Pertussis",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I127; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.001926586, J=0.001715755, K=0.002305103, M=0.001434608, N=0.001871217, O=0.002022091, P=0.002327154, Q=0.002749402, R=0.000328459, S=0.001064752, T=0.000357013, U=0.000476822, V=0.000791876, W=0.000626519, X=0.000996955, Y=0.000432579, Z=0.000463026, AA=0.000463607, AB=0.000329156, AC=0.000215045, AD=0.00026046, AE=0.000333012, AF=0.000186305, AG=0.001196296, AH=0.001066403, AI=0.00039724, AJ=0.000158837, AK=0.000753801, AL=0.001116255, AO=0.000471182, AP=0.000323322, AQ=0.000185004, AR=0.000430089, AS=0.00041336, AT=0.000357551, AU=0.001203361, AV=0.001569238
    L  =AG127   <- as written in L127  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.001196296
    AM:AN  =AL127   <- as written in AM127  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.001116255, AN=0.001116255
[128] E="Probability that a 5-year-old will die of pertussis before reaching age 15" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Pertussis",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I128; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.000230744, J=0.000206465, K=0.000290793, M=0.000177755, N=0.000245196, O=0.00027482, P=0.000297079, Q=0.000315217, R=5.06e-05, S=0.000128866, T=5.64e-05, U=9.33e-05, V=0.000116541, W=8.28e-05, X=0.000125805, Y=5.94e-05, Z=7.84e-05, AA=7.19e-05, AB=4.67e-05, AC=3.46e-05, AD=4.08e-05, AE=5.01e-05, AF=3e-05, AG=0.000172137, AH=0.000207429, AI=7.59e-05, AJ=2.91e-05, AK=0.000108955, AL=0.000139744, AO=6.64e-05, AP=5.5e-05, AQ=2.99e-05, AR=7.09e-05, AS=7.02e-05, AT=5.5e-05, AU=0.000146813, AV=0.000187811
    L  =AG128   <- as written in L128  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.000172137
    AM:AN  =AL128   <- as written in AM128  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.000139744, AN=0.000139744
[129] E="Probability that a 15-year-old will die of pertussis before reaching age 50" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Pertussis",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I129; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=4.74e-05, J=3.78e-05, K=6.91e-05, M=3.37e-05, N=5.12e-05, O=5.8e-05, P=6.76e-05, Q=6.69e-05, R=1.07e-05, S=2.92e-05, T=1.4e-05, U=2.08e-05, V=3.01e-05, W=2.31e-05, X=3.33e-05, Y=1.53e-05, Z=1.7e-05, AA=1.64e-05, AB=1.04e-05, AC=7.72e-06, AD=1.11e-05, AE=1.12e-05, AF=7.78e-06, AG=3.12e-05, AH=4.61e-05, AI=1.74e-05, AJ=6.99e-06, AK=2.56e-05, AL=3.68e-05, AO=1.91e-05, AP=1.23e-05, AQ=7.68e-06, AR=1.7e-05, AS=1.81e-05, AT=1.23e-05, AU=3.29e-05, AV=5.25e-05
    L  =AG129   <- as written in L129  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=3.12e-05
    AM:AN  =AL129   <- as written in AM129  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=3.68e-05, AN=3.68e-05
[130] E="Probability that a 50-year-old will die of pertussis before reaching age 75" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Pertussis",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I130; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=4.66e-05, J=3.85e-05, K=5.41e-05, M=3.67e-05, N=4.68e-05, O=5.17e-05, P=6.07e-05, Q=5.99e-05, R=7.78e-06, S=2.21e-05, T=9.84e-06, U=1.33e-05, V=1.89e-05, W=1.42e-05, X=2.91e-05, Y=1e-05, Z=1.16e-05, AA=1.1e-05, AB=8.02e-06, AC=5.39e-06, AD=7.3e-06, AE=8.41e-06, AF=5.45e-06, AG=2.93e-05, AH=2.71e-05, AI=1.29e-05, AJ=5.48e-06, AK=1.87e-05, AL=2.96e-05, AO=1.28e-05, AP=7.79e-06, AQ=5.38e-06, AR=1.23e-05, AS=1.31e-05, AT=9.29e-06, AU=3.27e-05, AV=4.43e-05
    L  =AG130   <- as written in L130  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=2.93e-05
    AM:AN  =AL130   <- as written in AM130  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=2.96e-05, AN=2.96e-05
[131] E="Pertussis mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Pertussis",'GBD estimates'!$N$3:$N$1713="Under 5")   <- Google-only formula recovered from the export wrapper, as in I131; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=540.8011157, J=224.345146, K=530.8905851, M=980.0860812, N=788.1841524, O=403.5331121, P=691.8503844, Q=441.3439874, R=45.51206907, S=119.6846827, T=21.4097731, U=90.01817195, V=17.17539435, W=189.8240928, X=165.9417811, Y=27.43035327, Z=55.49172414, AA=48.19076233, AB=33.34002946, AC=9.735488309, AD=32.85350986, AE=61.69118541, AF=57.44254279, AG=467.3780154, AH=89.28366102, AI=36.36779927, AJ=21.25609156, AK=147.1413366, AL=470.9719226, AO=162.4752605, AP=31.70792364, AQ=20.91062685, AR=68.1150623, AS=160.2433634, AT=34.47277344, AU=355.815953, AV=267.2085607
    L  =AG131   <- as written in L131  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=467.3780154
    AM:AN  =AL131   <- as written in AM131  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=470.9719226, AN=470.9719226
[132] E="Pertussis mortalities per year among people under age 1" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =SUM(FILTER('GBD estimates'!$R$3:$R$1371,'GBD estimates'!$K$3:$K$1371=I$3,'GBD estimates'!$L$3:$L$1371="Pertussis",'GBD estimates'!$N$3:$N$1371="Early Neonatal"),FILTER('GBD estimates'!$R$3:$R$1371,'GBD estimates'!$K$3:$K$1371=I$3,'GBD estimates'!$L$3:$L$1371="Pertussis",'GBD estimates'!$N$3:$N$1371="Late Neonatal"),FILTER('GBD estimates'!$R$3:$R$1371,'GBD estimates'!$K$3:$K$1371=I$3,'GBD estimates'!$L$3:$L$1371="Pertussis",'GBD estimates'!$N$3:$N$1371="Post Neonatal"))   <- Google-only formula recovered from the export wrapper, as in I132; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=189.8339379, J=81.0002238, K=199.569061, M=363.1260394, N=306.1586707, O=151.4564727, P=250.6856765, Q=155.0955003, R=18.67439503, S=45.45611919, T=8.546008622, U=39.5919197, V=6.177657033, W=83.11093737, X=67.36193672, Y=10.73802738, Z=23.25069983, AA=21.17100073, AB=11.7975463, AC=3.796313255, AD=13.54920366, AE=27.25101399, AF=23.74188118, AG=197.5509697, AH=35.1694165, AI=15.15255535, AJ=9.340011027, AK=59.51532439, AL=192.6364774, AO=68.78692763, AP=10.67714035, AQ=8.796109199, AR=25.89045487, AS=69.51014856, AT=13.6339952, AU=138.0998402, AV=102.6045024
    L  =AG132   <- as written in L132  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=197.5509697
    AM:AN  =AL132   <- as written in AM132  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=192.6364774, AN=192.6364774
[133] E="Assumed proportion of pertussis mortalities among people under age 1 occurring before the age of Penta vaccination (6 weeks)" | F="%" | G="input" | I:K="-" | M:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.15  fmt 0%
    L  =AG133   <- as written in L133  fmt 0.00%
        values: L=-
[135] C="Tetanus"
[136] E="Probability that a person will die of tetanus before reaching age 5" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tetanus",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I136; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.000194494, J=0.000165483, K=0.000136302, M=0.000125013, N=0.000144148, O=0.000289399, P=0.000383113, Q=0.000356266, R=6.91e-05, S=0.000107375, T=6.96e-05, U=5.67e-05, V=6.48e-05, W=7.98e-05, X=5.96e-05, Y=6.6e-05, Z=9.39e-05, AA=0.000127965, AB=7.68e-05, AC=8.61e-05, AD=6.07e-05, AE=9.34e-05, AF=5.84e-05, AG=0.0001208, AH=7.44e-05, AI=7.84e-05, AJ=6.53e-05, AK=9.15e-05, AL=0.000120712, AO=9.74e-05, AP=7.27e-05, AQ=6.5e-05, AR=5.18e-05, AS=7.79e-05, AT=8.49e-05, AU=0.000101093, AV=0.000133492
    L  =AG136   <- as written in L136  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.0001208
    AM:AN  =AL136   <- as written in AM136  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.000120712, AN=0.000120712
[137] E="Probability that a 5-year-old will die of tetanus before reaching age 15" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tetanus",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I137; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=4.07e-05, J=4.22e-05, K=4.08e-05, M=2.96e-05, N=3.15e-05, O=5e-05, P=7.96e-05, Q=7.61e-05, R=9.49e-06, S=2.35e-05, T=7.33e-06, U=6.22e-06, V=1.07e-05, W=1.14e-05, X=1.16e-05, Y=7.74e-06, Z=9.08e-06, AA=1.38e-05, AB=8.51e-06, AC=7.81e-06, AD=6.88e-06, AE=1e-05, AF=7.27e-06, AG=2.54e-05, AH=1.02e-05, AI=8.73e-06, AJ=5.24e-06, AK=1.32e-05, AL=2.49e-05, AO=1.05e-05, AP=9.4e-06, AQ=5.24e-06, AR=7.28e-06, AS=1.07e-05, AT=8.63e-06, AU=2.69e-05, AV=2.88e-05
    L  =AG137   <- as written in L137  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=2.54e-05
    AM:AN  =AL137   <- as written in AM137  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=2.49e-05, AN=2.49e-05
[138] E="Probability that a 15-year-old will die of tetanus before reaching age 50" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tetanus",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I138; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=7.96e-05, J=7.32e-05, K=9.69e-05, M=4.9e-05, N=7.43e-05, O=0.000110427, P=0.000183691, Q=0.000144104, R=2.93e-05, S=5.09e-05, T=2.8e-05, U=2.31e-05, V=3.97e-05, W=3.32e-05, X=3.02e-05, Y=2.75e-05, Z=2.88e-05, AA=3.84e-05, AB=3.04e-05, AC=2.61e-05, AD=2.74e-05, AE=2.85e-05, AF=2.63e-05, AG=5.84e-05, AH=3.78e-05, AI=3.87e-05, AJ=1.7e-05, AK=4.11e-05, AL=7.03e-05, AO=3.94e-05, AP=2.99e-05, AQ=1.99e-05, AR=3.24e-05, AS=3.64e-05, AT=2.83e-05, AU=6.25e-05, AV=7.93e-05
    L  =AG138   <- as written in L138  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=5.84e-05
    AM:AN  =AL138   <- as written in AM138  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=7.03e-05, AN=7.03e-05
[139] E="Probability that a 50-year-old will die of tetanus before reaching age 75" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Tetanus",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I139; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.000285466, J=0.000340228, K=0.000269698, M=0.000175487, N=0.000234563, O=0.000414794, P=0.000479564, Q=0.000503219, R=0.000100875, S=0.000174205, T=9.71e-05, U=7.32e-05, V=0.000138815, W=0.000113005, X=0.000120993, Y=0.000100775, Z=8.46e-05, AA=0.000137671, AB=8.71e-05, AC=9.21e-05, AD=0.000101209, AE=6.95e-05, AF=8.62e-05, AG=0.00019924, AH=0.000147611, AI=0.000117909, AJ=4.66e-05, AK=0.000111902, AL=0.000213765, AO=0.000130887, AP=0.000103803, AQ=7.95e-05, AR=0.000103973, AS=9.3e-05, AT=9.41e-05, AU=0.000175697, AV=0.000243663
    L  =AG139   <- as written in L139  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.00019924
    AM:AN  =AL139   <- as written in AM139  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.000213765, AN=0.000213765
[140] E="Tetanus mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Tetanus",'GBD estimates'!$N$3:$N$1713="Under 5")   <- Google-only formula recovered from the export wrapper, as in I140; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=54.52905687, J=21.61435705, K=31.34407661, M=85.3270538, N=60.64375318, O=57.68311257, P=113.7423618, Q=57.09325468, R=9.574368913, S=12.06153137, T=4.170890145, U=10.71030585, V=1.405803468, W=24.16772067, X=9.913937734, Y=4.182139598, Z=11.25158975, AA=13.29848504, AB=7.777809942, AC=3.896342869, AD=7.6557406, AE=17.29689736, AF=18.01740353, AG=47.15968207, AH=6.221320837, AI=7.172326789, AJ=8.736607085, AK=17.84794665, AL=50.89545208, AO=33.58925374, AP=7.131687658, AQ=7.341984829, AR=8.199715917, AS=30.21033403, AT=8.185850082, AU=29.86877151, AV=22.7080095
    L  =AG140   <- as written in L140  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=47.15968207
    AM:AN  =AL140   <- as written in AM140  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=50.89545208, AN=50.89545208
[141] E="Early neonatal tetanus mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Tetanus",'GBD estimates'!$N$3:$N$1713="Early Neonatal")   <- Google-only formula recovered from the export wrapper, as in I141; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=30.47888663, J=10.96428607, K=15.56390594, M=43.1227603, N=28.61757985, O=31.95701187, P=54.16983297, Q=23.68680904, R=5.79282685, S=6.176313845, T=2.448145769, U=6.455351306, V=0.783819609, W=14.18173748, X=5.691886711, Y=2.364898348, Z=6.378451158, AA=8.035664095, AB=4.553855496, AC=2.490712103, AD=4.105372745, AE=10.69612408, AF=12.47815421, AG=23.68307774, AH=3.585001826, AI=4.086182425, AJ=5.425082302, AK=10.13230532, AL=24.81793769, AO=18.67628757, AP=4.360320599, AQ=4.308711985, AR=5.979455422, AS=17.15657445, AT=4.962703781, AU=15.13290745, AV=13.35720932
    L  =AG141   <- as written in L141  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=23.68307774
    AM:AN  =AL141   <- as written in AM141  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=24.81793769, AN=24.81793769
[142] E="Late neonatal tetanus mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Tetanus",'GBD estimates'!$N$3:$N$1713="Late Neonatal")   <- Google-only formula recovered from the export wrapper, as in I142; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=13.78822446, J=5.840665, K=7.862766221, M=25.74459587, N=21.06859248, O=16.16964646, P=36.70287667, Q=20.01437074, R=2.612578044, S=3.601899175, T=1.359625785, U=3.257913338, V=0.417991705, W=7.373690901, X=3.112678576, Y=1.319127884, Z=3.834320554, AA=4.02433628, AB=2.453681959, AC=1.071696054, AD=2.942227922, AE=5.088316432, AF=3.924052851, AG=14.89126409, AH=1.948413438, AI=2.546767408, AJ=2.84886257, AK=5.807692329, AL=18.32742634, AO=12.56677019, AP=2.098506261, AQ=2.606632921, AR=1.351413197, AS=10.34257607, AT=2.425935606, AU=8.190185532, AV=5.70125199
    L  =AG142   <- as written in L142  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=14.89126409
    AM:AN  =AL142   <- as written in AM142  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=18.32742634, AN=18.32742634
[143] E="Tetanus mortalities per year among people under age 1" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =SUM(FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Tetanus",'GBD estimates'!$N$3:$N$1713="Early Neonatal"),FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Tetanus",'GBD estimates'!$N$3:$N$1713="Late Neonatal"),FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Tetanus",'GBD estimates'!$N$3:$N$1713="Post Neonatal"))   <- Google-only formula recovered from the export wrapper, as in I143; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=47.0020537, J=17.97923694, K=25.21442306, M=72.7546586, N=52.66273079, O=51.53625826, P=97.51605064, Q=47.90478002, R=8.996741352, S=10.59827222, T=4.015253149, U=10.29521031, V=1.275822268, W=23.03307008, X=9.245846069, Y=3.940436997, Z=10.81927196, AA=12.81358162, AB=7.301345555, AC=3.730227381, AD=7.379462363, AE=16.68042733, AF=17.24890252, AG=41.85500009, AH=5.785430233, AI=6.902652745, AJ=8.567912872, AK=16.80640272, AL=46.13068297, AO=32.48270396, AP=6.704346197, AQ=7.148989524, AR=7.661387766, AS=29.16460489, AT=7.796745361, AU=25.70426119, AV=20.06678334
    L  =AG143   <- as written in L143  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=41.85500009
    AM:AN  =AL143   <- as written in AM143  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=46.13068297, AN=46.13068297
[144] E="Assumed ratio of tetanus mortalities among people under age 5 occurring after the neonatal period but before the age of Penta vaccination (6 weeks) to tetanus mortalities occurring in the neonatal period" | F="%" | G="input" | I:K="-" | M:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
    L  =AG144   <- as written in L144  fmt 0.00%
        values: L=-
[146] C="Lower respiratory infections"
[147] E="Probability that a person will die of a lower respiratory infection before reaching age 5" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Lower respiratory infections",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I147; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.023390685, J=0.018787823, K=0.023068706, M=0.021079399, N=0.01695616, O=0.018438313, P=0.026957948, Q=0.021586078, R=0.008631043, S=0.017692972, T=0.006290583, U=0.007369406, V=0.00733338, W=0.010914292, X=0.007233136, Y=0.00653061, Z=0.008807684, AA=0.011309457, AB=0.008648343, AC=0.007752461, AD=0.004975645, AE=0.008219573, AF=0.005635233, AG=0.01387223, AH=0.006925311, AI=0.005374371, AJ=0.005648216, AK=0.009993866, AL=0.012652618, AO=0.007272124, AP=0.00799731, AQ=0.004606194, AR=0.004597797, AS=0.008021461, AT=0.00814551, AU=0.018515733, AV=0.013456401
    L  =AG147   <- as written in L147  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.01387223
    AM:AN  =AL147   <- as written in AM147  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.012652618, AN=0.012652618
[148] E="Probability that a 5-year-old will die of a lower respiratory infection before reaching age 15" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Lower respiratory infections",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I148; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.001298445, J=0.001136902, K=0.001358999, M=0.001325756, N=0.001052452, O=0.001083798, P=0.001487164, Q=0.001579396, R=0.00054279, S=0.001159606, T=0.000438313, U=0.000477036, V=0.000461053, W=0.000839495, X=0.000604129, Y=0.000721752, Z=0.000601201, AA=0.000818631, AB=0.000492514, AC=0.000465323, AD=0.000394427, AE=0.00060762, AF=0.00042438, AG=0.000848418, AH=0.000443956, AI=0.000388867, AJ=0.000420064, AK=0.000753327, AL=0.000857672, AO=0.000502423, AP=0.000580734, AQ=0.000303436, AR=0.000294241, AS=0.00068802, AT=0.000523182, AU=0.001213507, AV=0.000921898
    L  =AG148   <- as written in L148  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.000848418
    AM:AN  =AL148   <- as written in AM148  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.000857672, AN=0.000857672
[149] E="Probability that a 15-year-old will die of a lower respiratory infection before reaching age 50" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Lower respiratory infections",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I149; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.002586005, J=0.00203186, K=0.003081885, M=0.002148469, N=0.002520287, O=0.002528167, P=0.003306589, Q=0.002961165, R=0.001764135, S=0.002444501, T=0.001880042, U=0.001957972, V=0.002082136, W=0.002509839, X=0.00181658, Y=0.003680809, Z=0.00207159, AA=0.002309895, AB=0.002007432, AC=0.001824262, AD=0.00182818, AE=0.001742828, AF=0.001739745, AG=0.002004393, AH=0.001960957, AI=0.002123181, AJ=0.001496856, AK=0.002433635, AL=0.002520823, AO=0.002077252, AP=0.001965618, AQ=0.001386363, AR=0.001585732, AS=0.002490513, AT=0.00194264, AU=0.002746134, AV=0.002595537
    L  =AG149   <- as written in L149  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.002004393
    AM:AN  =AL149   <- as written in AM149  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.002520823, AN=0.002520823
[150] E="Probability that a 50-year-old will die of a lower respiratory infection before reaching age 75" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Lower respiratory infections",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I150; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.023849512, J=0.02352892, K=0.024494371, M=0.018501934, N=0.02109105, O=0.025109776, P=0.024150318, Q=0.029711508, R=0.015782545, S=0.023351116, T=0.017447023, U=0.016405116, V=0.019350304, W=0.021737143, X=0.019471301, Y=0.032955525, Z=0.015790436, AA=0.019875108, AB=0.014327169, AC=0.015967831, AD=0.017175346, AE=0.011371433, AF=0.014655234, AG=0.016803436, AH=0.019361124, AI=0.016970364, AJ=0.011549145, AK=0.015653005, AL=0.020421233, AO=0.018129064, AP=0.018137271, AQ=0.014733298, AR=0.014182152, AS=0.015807042, AT=0.015695869, AU=0.017242094, AV=0.022438887
    L  =AG150   <- as written in L150  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.016803436
    AM:AN  =AL150   <- as written in AM150  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.020421233, AN=0.020421233
[151] E="Lower respiratory infection mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Lower respiratory infections",'GBD estimates'!$N$3:$N$1713="Under 5")   <- Google-only formula recovered from the export wrapper, as in I151; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=6666.160437, J=2486.36786, K=5391.465326, M=14601.87847, N=7218.508224, O=3722.428607, P=8155.291135, Q=3511.465494, R=1202.92937, S=2012.237586, T=378.814408, U=1398.002058, V=159.7895022, W=3330.832438, X=1209.228038, Y=415.8901035, Z=1061.768764, AA=1184.586367, AB=881.118419, AC=352.8307972, AD=629.688544, AE=1531.147811, AF=1744.136024, AG=5468.270934, AH=582.2050582, AI=493.7507516, AJ=758.7766907, AK=1963.50028, AL=5381.905875, AO=2519.607052, AP=788.5256111, AQ=522.2441219, AR=730.3035654, AS=3126.259236, AT=789.6435423, AU=5542.047624, AV=2310.592523
    L  =AG151   <- as written in L151  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=5468.270934
    AM:AN  =AL151   <- as written in AM151  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=5381.905875, AN=5381.905875
[152] E="Early neonatal lower respiratory infection mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Lower respiratory infections",'GBD estimates'!$N$3:$N$1713="Early Neonatal")   <- Google-only formula recovered from the export wrapper, as in I152; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=1061.467461, J=381.0681328, K=750.413681, M=2779.112992, N=1075.561854, O=697.047277, P=1055.148578, Q=335.622534, R=273.658547, S=319.0969645, T=99.18373242, U=357.6860169, V=33.50491455, W=886.0005902, X=300.3458283, Y=89.35648229, Z=272.6754375, AA=318.3975475, AB=195.6446153, AC=113.2588923, AD=160.875714, AE=465.8300061, AF=588.8475439, AG=981.2133565, AH=162.1212496, AI=143.4555733, AJ=307.9391204, AK=498.6291859, AL=960.6172552, AO=703.5287218, AP=215.1188228, AQ=185.6929629, AR=254.4659791, AS=803.0921082, AT=215.7573264, AU=833.7026331, AV=517.0937589
    L  =AG152   <- as written in L152  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=981.2133565
    AM:AN  =AL152   <- as written in AM152  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=960.6172552, AN=960.6172552
[153] E="Late neonatal lower respiratory infection mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Lower respiratory infections",'GBD estimates'!$N$3:$N$1713="Late Neonatal")   <- Google-only formula recovered from the export wrapper, as in I153; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=404.6041757, J=172.4965171, K=322.7686116, M=1432.33014, N=842.4771043, O=317.3714496, P=756.141429, Q=290.4911702, R=95.28330604, S=157.2835257, T=45.35458905, U=150.8925561, V=14.62465335, W=380.1906619, X=147.7294825, Y=42.64310619, Z=144.0685462, AA=132.6954545, AB=90.30950381, AC=36.88682191, AD=110.7200888, AE=160.3809941, AF=133.3791064, AG=560.4574101, AH=67.57942849, AI=85.92015055, AJ=119.6056327, AK=245.6423763, AL=692.8217128, AO=453.9959429, AP=84.24543346, AQ=98.76779349, AR=35.58003873, AS=449.0839803, AT=77.82999324, AU=372.0457279, AV=188.4149133
    L  =AG153   <- as written in L153  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=560.4574101
    AM:AN  =AL153   <- as written in AM153  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=692.8217128, AN=692.8217128
[154] E="Assumed ratio of lower respiratory infection mortalities among people under age 5 occurring after the neonatal period but before the age of Penta and PCV vaccination (6 weeks) to lower respiratory infection mortalities occurring in the neonatal period" | F="%" | G="input" | I:K="-" | M:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
    L  =AG154   <- as written in L154  fmt 0.00%
        values: L=-
[155] E="Proportion of lower respiratory infection deaths caused by pathogens addressed by the Penta vaccine (H. influenzae type B)" | F="%" | G="input" | I:K="-" | M:AV="-" | AX="GW analysis" | AY="GW's analysis of disease etiology for lower respiratory infections and meningitis"
    H  entered values: H=0.0281715  fmt 0%
    L  =AG155   <- as written in L155  fmt 0.00%
        values: L=-
[156] E="Proportion of lower respiratory infection deaths caused by pathogens addressed by the PCV vaccine (S. pneumoniae)" | F="%" | G="input" | I:K="-" | M:AV="-" | AX="GW analysis" | AY="GW's analysis of disease etiology for lower respiratory infections and meningitis"
    H  entered values: H=0.3951260017  fmt 0%
    L  =AG156   <- as written in L156  fmt 0.00%
        values: L=-
[158] C="Meningitis"
[159] E="Probability that a person will die of meningitis before reaching age 5" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Meningitis",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I159; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.006177361, J=0.005211418, K=0.006472392, M=0.005411087, N=0.004841311, O=0.005304934, P=0.008024852, Q=0.009255404, R=0.001617762, S=0.004193349, T=0.001212024, U=0.00107499, V=0.00161615, W=0.002073541, X=0.001666184, Y=0.001242412, Z=0.001657807, AA=0.002014104, AB=0.0015937, AC=0.001259148, AD=0.000855174, AE=0.001555766, AF=0.000941128, AG=0.003542222, AH=0.001190984, AI=0.00095864, AJ=0.000818202, AK=0.002113785, AL=0.003041217, AO=0.001363403, AP=0.00133794, AQ=0.000678927, AR=0.000886172, AS=0.001575413, AT=0.001552693, AU=0.004512629, AV=0.003392061
    L  =AG159   <- as written in L159  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.003542222
    AM:AN  =AL159   <- as written in AM159  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.003041217, AN=0.003041217
[160] E="Probability that a 5-year-old will die of meningitis before reaching age 15" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Meningitis",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I160; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.000920251, J=0.00078274, K=0.000975938, M=0.00085293, N=0.000744263, O=0.000848212, P=0.001182199, Q=0.001216374, R=0.000283224, S=0.00069414, T=0.000240103, U=0.000243766, V=0.000270451, W=0.000473177, X=0.00040184, Y=0.000249085, Z=0.000325336, AA=0.000445482, AB=0.000259059, AC=0.000237977, AD=0.000224853, AE=0.000322448, AF=0.000224958, AG=0.000543254, AH=0.000238644, AI=0.000227058, AJ=0.000225853, AK=0.000428339, AL=0.000569156, AO=0.000309691, AP=0.000305717, AQ=0.000165232, AR=0.000178382, AS=0.000398961, AT=0.000279489, AU=0.000744871, AV=0.000678181
    L  =AG160   <- as written in L160  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.000543254
    AM:AN  =AL160   <- as written in AM160  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.000569156, AN=0.000569156
[161] E="Probability that a 15-year-old will die of meningitis before reaching age 50" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Meningitis",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I161; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.001870641, J=0.001396704, K=0.002364602, M=0.001435015, N=0.001813177, O=0.001952634, P=0.002694076, Q=0.002407406, R=0.000814486, S=0.001486466, T=0.000858825, U=0.000852011, V=0.001031929, W=0.001314864, X=0.001184471, Y=0.000896409, Z=0.000984157, AA=0.001159156, AB=0.000878335, AC=0.000771143, AD=0.000867108, AE=0.000886405, AF=0.000765457, AG=0.001256075, AH=0.000900864, AI=0.000997862, AJ=0.000690807, AK=0.001291432, AL=0.001618747, AO=0.001119381, AP=0.000915458, AQ=0.000610898, AR=0.000776371, AS=0.001314524, AT=0.000877491, AU=0.001651731, AV=0.001933221
    L  =AG161   <- as written in L161  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.001256075
    AM:AN  =AL161   <- as written in AM161  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.001618747, AN=0.001618747
[162] E="Probability that a 50-year-old will die of meningitis before reaching age 75" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Meningitis",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I162; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.004939422, J=0.00469284, K=0.005174821, M=0.003663199, N=0.004443934, O=0.005659515, P=0.005851887, Q=0.006685653, R=0.002308496, S=0.00386879, T=0.002610774, U=0.002211325, V=0.003107491, W=0.003376875, X=0.003468907, Y=0.002667023, Z=0.002366756, AA=0.002996523, AB=0.002092001, AC=0.002224215, AD=0.002484024, AE=0.00176615, AF=0.002058023, AG=0.003177413, AH=0.002707385, AI=0.00262762, AJ=0.001698962, AK=0.002590713, AL=0.003865714, AO=0.002996476, AP=0.00260227, AQ=0.002077918, AR=0.002241338, AS=0.002582749, AT=0.002348981, AU=0.003337364, AV=0.004682851
    L  =AG162   <- as written in L162  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.003177413
    AM:AN  =AL162   <- as written in AM162  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.003865714, AN=0.003865714
[163] E="Meningitis mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Meningitis",'GBD estimates'!$N$3:$N$1713="Under 5")   <- Google-only formula recovered from the export wrapper, as in I163; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=1739.194164, J=683.0972966, K=1495.031252, M=3707.038833, N=2043.485593, O=1061.10668, P=2395.314093, Q=1492.521201, R=224.3632432, S=472.3934152, T=72.72755246, U=203.0302095, V=35.07375564, W=628.8831324, X=277.464135, Y=78.8276494, Z=198.8477264, AA=209.588632, AB=161.5680607, AC=57.04577686, AD=107.9134404, AE=288.455805, AF=290.3267632, AG=1386.180635, AH=99.72279218, AI=87.79916158, AJ=109.5447213, AK=413.0022819, AL=1284.887491, AO=470.4288251, AP=131.3038019, AQ=76.7641569, AR=140.3916862, AS=611.2231841, AT=149.8260721, AU=1337.418391, AV=578.3361405
    L  =AG163   <- as written in L163  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=1386.180635
    AM:AN  =AL163   <- as written in AM163  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=1284.887491, AN=1284.887491
[164] E="Early neonatal meningitis mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Meningitis",'GBD estimates'!$N$3:$N$1713="Early Neonatal")   <- Google-only formula recovered from the export wrapper, as in I164; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=106.4141194, J=39.26907751, K=72.15888587, M=232.5389148, N=108.2306589, O=74.78046252, P=112.9247982, Q=52.77654376, R=20.82072545, S=28.76934075, T=8.364610002, U=22.41188221, V=2.930334988, W=68.72042112, X=29.149782, Y=7.597028806, Z=22.0691039, AA=26.03058789, AB=15.21239842, AC=8.398213867, AD=12.76307736, AE=36.68629771, AF=43.57592011, AG=94.85391153, AH=11.45004907, AI=11.61158209, AJ=21.65063764, AK=43.50322354, AL=92.28288516, AO=61.83767961, AP=16.32538475, AQ=13.57805059, AR=20.95907005, AS=66.10390092, AT=17.25377488, AU=79.06687657, AV=53.62660007
    L  =AG164   <- as written in L164  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=94.85391153
    AM:AN  =AL164   <- as written in AM164  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=92.28288516, AN=92.28288516
[165] E="Late neonatal meningitis mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Meningitis",'GBD estimates'!$N$3:$N$1713="Late Neonatal")   <- Google-only formula recovered from the export wrapper, as in I165; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=52.03234816, J=22.47834852, K=40.57253079, M=157.4103247, N=105.1597916, O=44.52235959, P=105.0810759, Q=58.31154912, R=9.239309279, S=17.47134003, T=4.712088948, U=11.73715441, V=1.616658064, W=37.0440206, X=17.84102987, Y=4.592414057, Z=14.38200631, AA=13.62012144, AB=8.540034917, AC=3.405789601, AD=10.89327711, AE=16.43220052, AF=13.26588654, AG=68.29007617, AH=6.007446286, AI=8.6705455, AJ=10.25538763, AK=27.30440462, AL=84.11014099, AO=47.05543466, AP=8.11726436, AQ=9.057157988, AR=3.908863392, AS=47.21916433, AT=7.757917506, AU=44.60534573, AV=24.43461597
    L  =AG165   <- as written in L165  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=68.29007617
    AM:AN  =AL165   <- as written in AM165  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=84.11014099, AN=84.11014099
[166] E="Assumed ratio of meningitis mortalities among people under age 5 occurring after the neonatal period but before the age of Penta and PCV vaccination (6 weeks) to meningitis mortalities occurring in the neonatal period" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[167] E="Proportion of meningitis deaths caused by pathogens addressed by the Penta vaccine (H. influenzae type B) according to GBD 2019" [note] | F="%" | G="input" | I:AV="-" | AX="GBD 2019"
    H  entered values: H=0.2189  fmt 0%
[168] E="Adjustment for alignment with Hib meningitis burden estimates from View-Hub" | F="%" | G="input" | I:AV="-" | AX="GW analysis" | AY="GW's analysis of disease etiology for lower respiratory infections and meningitis"
    H  entered values: H=0.11261  fmt 0%
[169] E="Proportion of meningitis deaths caused by pathogens addressed by the PCV vaccine (S. pneumoniae) according to GBD 2019" [note] | F="%" | G="input" | I:AV="-" | AX="GBD 2019"
    H  entered values: H=0.2672  fmt 0%
[170] E="Adjustment for alignment with pneumococcal meningitis burden estimates from View-Hub" | F="%" | G="input" | I:AV="-" | AX="GW analysis" | AY="GW's analysis of disease etiology for lower respiratory infections and meningitis"
    H  entered values: H=1.00085  fmt 0%
[172] C="Diarrheal disease"
[173] E="Probability that a person will die of diarrheal disease before reaching age 5" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diarrheal diseases",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I173; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.028953826, J=0.019935049, K=0.023778119, M=0.019142781, N=0.020195653, O=0.022145719, P=0.03220683, Q=0.038689546, R=0.008317334, S=0.017929219, T=0.003771386, U=0.003005545, V=0.008466792, W=0.011690826, X=0.009844375, Y=0.004539302, Z=0.00495511, AA=0.007927072, AB=0.004365989, AC=0.004120486, AD=0.00271251, AE=0.004333639, AF=0.002607964, AG=0.01066086, AH=0.003592045, AI=0.002748778, AJ=0.002528933, AK=0.006564346, AL=0.011935639, AO=0.00391545, AP=0.004007555, AQ=0.002237864, AR=0.002368033, AS=0.005945687, AT=0.004619085, AU=0.019506681, AV=0.014523595
    L  =AG173   <- as written in L173  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.01066086
    AM:AN  =AL173   <- as written in AM173  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.011935639, AN=0.011935639
[174] E="Probability that a 5-year-old will die of diarrheal disease before reaching age 15" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diarrheal diseases",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I174; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.001404528, J=0.000853859, K=0.000897047, M=0.000638931, N=0.000930212, O=0.001073511, P=0.001322957, Q=0.001353697, R=0.000323519, S=0.000724649, T=0.000154387, U=0.000131084, V=0.000489032, W=0.000711628, X=0.00064437, Y=0.000305489, Z=0.000176048, AA=0.000381868, AB=0.000147834, AC=0.000148033, AD=0.000181021, AE=0.000143824, AF=0.000119542, AG=0.000336525, AH=0.000220572, AI=0.000188882, AJ=7.57e-05, AK=0.000365466, AL=0.000588147, AO=0.000172906, AP=0.000221703, AQ=0.000105538, AR=0.000168951, AS=0.000418418, AT=0.000142167, AU=0.000845421, AV=0.000959022
    L  =AG174   <- as written in L174  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.000336525
    AM:AN  =AL174   <- as written in AM174  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.000588147, AN=0.000588147
[175] E="Probability that a 15-year-old will die of diarrheal disease before reaching age 50" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diarrheal diseases",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I175; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.004800212, J=0.002629884, K=0.003693331, M=0.002059414, N=0.003840535, O=0.004186265, P=0.005418147, Q=0.004713418, R=0.0009358, S=0.002464247, T=0.000956354, U=0.000762501, V=0.002117225, W=0.002781602, X=0.002375827, Y=0.001715319, Z=0.000967394, AA=0.001784197, AB=0.000891718, AC=0.000905281, AD=0.001086224, AE=0.000710434, AF=0.000683345, AG=0.001387744, AH=0.001335379, AI=0.001365595, AJ=0.000435125, AK=0.00190647, AL=0.002810532, AO=0.001056943, AP=0.001194849, AQ=0.000674307, AR=0.001094594, AS=0.002257257, AT=0.000824424, AU=0.003444727, AV=0.004175441
    L  =AG175   <- as written in L175  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.001387744
    AM:AN  =AL175   <- as written in AM175  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.002810532, AN=0.002810532
[176] E="Probability that a 50-year-old will die of diarrheal disease before reaching age 75" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Diarrheal diseases",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I176; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.036211497, J=0.026063001, K=0.025191224, M=0.01495977, N=0.026991937, O=0.035335125, P=0.033801047, Q=0.040274929, R=0.005661203, S=0.018103953, T=0.006871675, U=0.004802819, V=0.013675997, W=0.018155837, X=0.019158209, Y=0.011142639, Z=0.005654098, AA=0.012145436, AB=0.004878092, AC=0.005995222, AD=0.007440561, AE=0.003652784, AF=0.004392525, AG=0.009476781, AH=0.009759322, AI=0.008120277, AJ=0.002439656, AK=0.00992103, AL=0.019015231, AO=0.007177345, AP=0.008441165, AQ=0.0051643, AR=0.007085762, AS=0.011590778, AT=0.005148075, AU=0.018454295, AV=0.030197009
    L  =AG176   <- as written in L176  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.009476781
    AM:AN  =AL176   <- as written in AM176  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.019015231, AN=0.019015231
[177] E="Diarrheal disease mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Diarrheal diseases",'GBD estimates'!$N$3:$N$1713="Under 5")   <- Google-only formula recovered from the export wrapper, as in I177; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=8284.409952, J=2640.339554, K=5560.070956, M=13242.14664, N=8617.388016, O=4482.685739, P=9779.802062, Q=6371.181551, R=1158.951025, S=2039.447727, T=226.7086025, U=568.4169959, V=184.6330508, W=3569.77128, X=1648.8014, Y=288.6730333, Z=595.7234079, AA=828.3284596, AB=443.4822393, AC=187.053837, AD=342.7345588, AE=805.0707054, AF=805.4659353, AG=4192.868343, AH=301.2737867, AI=252.0689133, AJ=338.9915872, AK=1286.590325, AL=5074.362776, AO=1353.408118, AP=394.033726, AQ=253.304712, AR=375.5448951, AS=2313.872491, AT=446.675248, AU=5842.760068, AV=2495.721895
    L  =AG177   <- as written in L177  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=4192.868343
    AM:AN  =AL177   <- as written in AM177  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=5074.362776, AN=5074.362776
[178] E="Diarrheal disease mortalities caused by rotavirus per year among people under age 5" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$AC$3:$AC$193,'GBD estimates'!$V$3:$V$193=I$3,'GBD estimates'!$Y$3:$Y$193="Under 5")   <- Google-only formula recovered from the export wrapper, as in I178; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=3625.84195, J=1137.834685, K=2410.60305, M=5377.093494, N=3786.844637, O=2091.245025, P=4572.028262, Q=2970.120621, R=345.3519197, S=739.4865851, T=71.41582122, U=150.2886761, V=66.14280564, W=1294.586663, X=690.0244535, Y=93.3782931, Z=177.9011811, AA=263.2212521, AB=74.54850696, AC=48.08834941, AD=99.83601953, AE=239.3896887, AF=223.1192041, AG=1273.448484, AH=102.1907455, AI=107.931083, AJ=85.10946315, AK=476.5676973, AL=2177.328018, AO=488.6068849, AP=115.2410781, AQ=74.45673938, AR=134.9534832, AS=807.2348061, AT=123.9583812, AU=2380.243036, AV=1117.05
    L  =AG178   <- as written in L178  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=1273.448484
    AM:AN  =AL178   <- as written in AM178  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=2177.328018, AN=2177.328018
[179] E="Early neonatal diarrheal disease mortalities caused by rotavirus per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$AC$3:$AC$193,'GBD estimates'!$V$3:$V$193=I$3,'GBD estimates'!$Y$3:$Y$193="Early Neonatal")   <- Google-only formula recovered from the export wrapper, as in I179; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=96.03063654, J=28.65677424, K=50.36035612, M=144.822164, N=88.0938199, O=62.04717829, P=100.3682836, Q=45.55628334, R=13.63670803, S=19.9199481, T=4.026044539, U=9.323578194, V=2.258670114, W=54.1284809, X=23.56598928, Y=4.107578218, Z=9.718463401, AA=14.37802528, AB=4.227489024, AC=3.622453428, AD=6.25564421, AE=14.38416767, AF=16.91253031, AG=30.22220588, AH=5.643334207, AI=6.095884171, AJ=8.754156649, AK=20.66530714, AL=60.25987435, AO=27.97002503, AP=7.69293674, AQ=6.283501683, AR=8.293630658, AS=37.95574115, AT=7.313247348, AU=53.52855002, AV=44.82340316
    L  =AG179   <- as written in L179  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=30.22220588
    AM:AN  =AL179   <- as written in AM179  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=60.25987435, AN=60.25987435
[180] E="Late neonatal diarrheal disease mortalities caused by rotavirus per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$AC$3:$AC$193,'GBD estimates'!$V$3:$V$193=I$3,'GBD estimates'!$Y$3:$Y$193="Late Neonatal")   <- Google-only formula recovered from the export wrapper, as in I180; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=98.96516718, J=26.23729569, K=48.78350373, M=170.2882011, N=132.9720289, O=53.28450667, P=124.715188, Q=70.13753585, R=21.61580495, S=27.37456524, T=3.634324906, U=8.425251297, V=3.594939414, W=70.28343001, X=32.90400786, Y=4.058509018, Z=10.68371767, AA=12.83494185, AB=4.108390579, AC=2.740234995, AD=7.777543056, AE=12.46753535, AF=9.218298886, AG=36.54373339, AH=4.688631751, AI=6.915606089, AJ=8.469825947, AK=21.54317609, AL=86.34534535, AO=34.02095421, AP=6.59126176, AQ=6.517577825, AR=3.348123559, AS=46.4290133, AT=5.946327088, AU=56.00350404, AV=33.0291859
    L  =AG180   <- as written in L180  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=36.54373339
    AM:AN  =AL180   <- as written in AM180  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=86.34534535, AN=86.34534535
[181] E="Assumed ratio of diarrheal disease mortalities caused by rotavirus among people under age 5 occurring after the neonatal period but before the age of rotavirus vaccination (6 weeks) to diarrheal disease mortalities caused by rotavirus occurring in the neonatal period" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[183] C="Measles"
[184] E="Probability that a person will die of measles before reaching age 5" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Measles",'GBD estimates'!$D$3:$D$1371="Under 5")   <- Google-only formula recovered from the export wrapper, as in I184; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.001684193, J=0.000921641, K=0.001855196, M=0.000637374, N=0.001680384, O=0.001550532, P=0.002217853, Q=0.00256188, R=0.000141832, S=0.000508638, T=0.000189306, U=0.000145828, V=0.000356325, W=0.000284489, X=0.000585515, Y=0.000227998, Z=0.00020488, AA=0.000259696, AB=0.000180419, AC=0.000173715, AD=0.000122419, AE=0.000135426, AF=0.000101351, AG=0.000622002, AH=0.000245612, AI=0.000251249, AJ=8.71e-05, AK=0.000346226, AL=0.000547186, AO=0.000183463, AP=0.00017625, AQ=0.00010284, AR=0.00017111, AS=0.00023164, AT=0.000174496, AU=0.000564633, AV=0.001123738
    L  =AG184   <- as written in L184  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.000622002
    AM:AN  =AL184   <- as written in AM184  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=0.000547186, AN=0.000547186
[185] E="Probability that a 5-year-old will die of measles before reaching age 15" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Measles",'GBD estimates'!$D$3:$D$1371="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I185; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=0.000258566, J=0.000138837, K=0.000290386, M=0.000102012, N=0.000259127, O=0.000246282, P=0.000344136, Q=0.000360388, R=2.44e-05, S=8e-05, T=3.4e-05, U=2.65e-05, V=5.56e-05, W=4.97e-05, X=9.23e-05, Y=3.92e-05, Z=3.87e-05, AA=5.07e-05, AB=2.72e-05, AC=3.07e-05, AD=2.35e-05, AE=2.46e-05, AF=1.98e-05, AG=0.000109043, AH=4.42e-05, AI=4.89e-05, AJ=1.83e-05, AK=5.95e-05, AL=8.68e-05, AO=3.22e-05, AP=3.34e-05, AQ=1.93e-05, AR=2.84e-05, AS=4.82e-05, AT=2.97e-05, AU=9.21e-05, AV=0.000172181
    L  =AG185   <- as written in L185  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.000109043
    AM:AN  =AL185   <- as written in AM185  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=8.68e-05, AN=8.68e-05
[186] E="Probability that a 15-year-old will die of measles before reaching age 50" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Measles",'GBD estimates'!$D$3:$D$1371="15-49 years")   <- Google-only formula recovered from the export wrapper, as in I186; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=5.31e-05, J=2.4e-05, K=7.73e-05, M=1.9e-05, N=5.92e-05, O=5.1e-05, P=8.11e-05, Q=7.78e-05, R=5.71e-06, S=1.86e-05, T=8.59e-06, U=7.19e-06, V=1.39e-05, W=1.25e-05, X=2.39e-05, Y=9.57e-06, Z=9.26e-06, AA=1.17e-05, AB=6.52e-06, AC=6.97e-06, AD=6.58e-06, AE=6.57e-06, AF=5.32e-06, AG=2.23e-05, AH=1.17e-05, AI=1.24e-05, AJ=4.67e-06, AK=1.51e-05, AL=2.22e-05, AO=9.41e-06, AP=8.05e-06, AQ=5e-06, AR=7.49e-06, AS=1.34e-05, AT=6.71e-06, AU=2e-05, AV=4.79e-05
    L  =AG186   <- as written in L186  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=2.23e-05
    AM:AN  =AL186   <- as written in AM186  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=2.22e-05, AN=2.22e-05
[187] E="Probability that a 50-year-old will die of measles before reaching age 75" | F="%" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$G$3:$G$1371,'GBD estimates'!$B$3:$B$1371=I$3,'GBD estimates'!$E$3:$E$1371="Measles",'GBD estimates'!$D$3:$D$1371="50 to 74 years")   <- Google-only formula recovered from the export wrapper, as in I187; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: I=1.3e-05, J=6.97e-06, K=1.36e-05, M=5.1e-06, N=1.35e-05, O=1.28e-05, P=1.72e-05, Q=1.78e-05, R=1.28e-06, S=3.65e-06, T=2.07e-06, U=1.49e-06, V=2.87e-06, W=2.53e-06, X=5.37e-06, Y=2.15e-06, Z=1.87e-06, AA=2.4e-06, AB=1.49e-06, AC=1.67e-06, AD=1.3e-06, AE=1.37e-06, AF=1.18e-06, AG=5.24e-06, AH=2.43e-06, AI=3.1e-06, AJ=1.08e-06, AK=3.03e-06, AL=5.11e-06, AO=1.99e-06, AP=1.67e-06, AQ=1.2e-06, AR=1.74e-06, AS=2.55e-06, AT=1.61e-06, AU=4.87e-06, AV=9.88e-06
    L  =AG187   <- as written in L187  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=5.24e-06
    AM:AN  =AL187   <- as written in AM187  (pattern 3 of 3 in this row)  fmt 0.00%
        values: AM=5.11e-06, AN=5.11e-06
[188] E="Measles mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Measles",'GBD estimates'!$N$3:$N$1713="Under 5")   <- Google-only formula recovered from the export wrapper, as in I188; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=472.6800099, J=120.4429596, K=427.1372344, M=435.1934643, N=707.7079348, O=309.3255788, P=659.3052148, Q=411.1880719, R=19.64992346, S=57.15170644, T=11.3511831, U=27.52427559, V=7.726148051, W=86.17436042, X=97.4300913, Y=14.45558554, Z=24.5496389, AA=26.99088502, AB=18.27260394, AC=7.864191713, AD=15.43996003, AE=25.08451142, AF=31.24723193, AG=242.91073, AH=20.55180154, AI=22.99981667, AJ=11.65287169, AK=67.56362384, AL=230.7773845, AO=63.24989724, AP=17.2829085, AQ=11.62308299, AR=27.09449686, AS=89.78641677, AT=16.82160947, AU=166.8788999, AV=191.2894986
    L  =AG188   <- as written in L188  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=242.91073
    AM:AN  =AL188   <- as written in AM188  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=230.7773845, AN=230.7773845
[189] E="Measles mortalities per year among people under age 1" | F="#" | G="input" | H="-" | AX="GBD 2021"
    I:K,M:AL,AO:AV  =SUM(FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Measles",'GBD estimates'!$N$3:$N$1713="Early Neonatal"),FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Measles",'GBD estimates'!$N$3:$N$1713="Late Neonatal"),FILTER('GBD estimates'!$R$3:$R$1713,'GBD estimates'!$K$3:$K$1713=I$3,'GBD estimates'!$L$3:$L$1713="Measles",'GBD estimates'!$N$3:$N$1713="Post Neonatal"))   <- Google-only formula recovered from the export wrapper, as in I189; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=123.6158501, J=32.77345624, K=116.0566233, M=116.1328452, N=209.1222026, O=86.07944075, P=175.7971347, Q=110.6578518, R=6.245814071, S=16.75551183, T=3.128830425, U=8.324464269, V=2.099747283, W=28.50790177, X=29.56511455, Y=3.708497067, Z=7.372635941, AA=9.30597901, AB=4.691736835, AC=2.190584213, AD=4.65032017, AE=8.222003395, AF=9.336035784, AG=74.96143679, AH=5.181093854, AI=6.943144129, AJ=3.804454448, AK=21.01233846, AL=69.09166579, AO=18.58617067, AP=3.664630471, AQ=3.407159141, AR=7.295412577, AS=29.76393726, AT=4.950529953, AU=48.29191406, AV=53.76490975
    L  =AG189   <- as written in L189  (pattern 2 of 3 in this row)  fmt #,##0
        values: L=74.96143679
    AM:AN  =AL189   <- as written in AM189  (pattern 3 of 3 in this row)  fmt #,##0
        values: AM=69.09166579, AN=69.09166579
[190] E="Assumed proportion of measles mortalities among people under age 1 occurring before the age of measles vaccination (9 months)" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.75  fmt 0%
[192] C="Probability of death among the unvaccinated population for older age groups"
[193] E="Adjustment for lower vaccine coverage among 5-14-year-olds represented in GBD 2021 disease burden estimates" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=-0.5  fmt 0%
[194] E="Adjustment for reduction in vaccine efficacy over time for 5-14-year-olds" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=-0.1  fmt 0%
[195] E="Adjustment for expected change in vaccine-preventable disease burden over time for 5-14-year-olds" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=-0.1  fmt 0%
[196] E="Adjustment for lower vaccine coverage among 15-49-year-olds represented in GBD 2021 disease burden estimates" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=-0.8  fmt 0%
[197] E="Adjustment for reduction in non-BCG vaccine efficacy over time for 15-49-year-olds" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=-0.4  fmt 0%
[198] E="Adjustment for reduction in BCG vaccine efficacy over time for 15-49-year-olds" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=-0.8  fmt 0%
[199] E="Adjustment for expected change in vaccine-preventable disease burden over time for 15-49-year-olds" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=-0.3  fmt 0%
[200] E="Adjustment for lower vaccine coverage among 50-74-year-olds represented in GBD 2021 disease burden estimates" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=-0.9  fmt 0%
[201] E="Adjustment for reduction in non-BCG vaccine efficacy over time for 50-74-year-olds" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=-0.7  fmt 0%
[202] E="Adjustment for reduction in BCG vaccine efficacy over time for 50-74-year-olds" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=-0.9  fmt 0%
[203] E="Adjustment for expected change in vaccine-preventable disease burden over time for 50-74-year-olds" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=-0.6  fmt 0%
[205] A="Treatment effect"
[207] C="Vaccination coverage rates for the control group of the New Incentives RCT"
[208] E="Proportion of children in the New Incentives RCT control group who reported receiving the BCG vaccine" | F="%" | G="input" | I:AV="-" | AX="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.63  fmt 0%
[209] E="Proportion of children in the New Incentives RCT control group who reported receiving the 1st dose of the Penta vaccine" | F="%" | G="input" | I:AV="-" | AX="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.5419  fmt 0%
[210] E="Proportion of children in the New Incentives RCT control group who reported receiving the 2nd dose of the Penta vaccine" | F="%" | G="input" | I:AV="-" | AX="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.3961  fmt 0%
[211] E="Proportion of children in the New Incentives RCT control group who reported receiving the 3rd dose of the Penta vaccine" | F="%" | G="input" | I:AV="-" | AX="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.2978  fmt 0%
[212] E="Proportion of children in the New Incentives RCT control group who reported receiving the 1st dose of the PCV vaccine" | F="%" | G="input" | I:AV="-" | AX="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.4954  fmt 0%
[213] E="Proportion of children in the New Incentives RCT control group who reported receiving the 2nd dose of the PCV vaccine" | F="%" | G="input" | I:AV="-" | AX="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.3554  fmt 0%
[214] E="Proportion of children in the New Incentives RCT control group who reported receiving the 3rd dose of the PCV vaccine" | F="%" | G="input" | I:AV="-" | AX="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.266  fmt 0%
[215] E="Proportion of children in the New Incentives RCT control group who reported receiving the measles vaccine" | F="%" | G="input" | I:AV="-" | AX="Endline control group coverage from the New Incentives RCT"
    H  entered values: H=0.5894  fmt 0%
[217] C="Adjustment for self-report bias"
[218] E="Adjustment for self-report bias in the New Incentives RCT" [note] | F="%" | G="input" | I:AV="-" | AX="GW analysis" | AY="GW's analysis of self-report bias in vaccine coverage sources for New Incentives"
    H  entered values: H=-0.2768959  fmt 0%
[220] C="Treatment effects found by the New Incentives' RCT"
[221] E="Increase in the proportion of children receiving the BCG vaccine" | F="%" | G="input" | I:AV="-" | AX="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.1642  fmt 0%
[222] E="Increase in the proportion of children receiving the 1st dose of the Penta vaccine" | F="%" | G="input" | I:AV="-" | AX="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.2093  fmt 0%
[223] E="Increase in the proportion of children receiving the 2nd dose of the Penta vaccine" | F="%" | G="input" | I:AV="-" | AX="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.2659  fmt 0%
[224] E="Increase in the proportion of children receiving the 3rd dose of the Penta vaccine" | F="%" | G="input" | I:AV="-" | AX="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.275  fmt 0%
[225] E="Increase in the proportion of children receiving the 1st dose of the PCV vaccine" | F="%" | G="input" | I:AV="-" | AX="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.2227  fmt 0%
[226] E="Increase in the proportion of children receiving the 2nd dose of the PCV vaccine" | F="%" | G="input" | I:AV="-" | AX="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.2726  fmt 0%
[227] E="Increase in the proportion of children receiving the 3rd dose of the PCV vaccine" | F="%" | G="input" | I:AV="-" | AX="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.2471  fmt 0%
[228] E="Increase in the proportion of children receiving the 1st dose of the measles vaccine" | F="%" | G="input" | I:AV="-" | AX="IDinsight report on the New Incentives RCT (see tables 3, 6, and 13)"
    H  entered values: H=0.1432  fmt 0%
[230] C="Adjustments for vaccines not included in the RCT"
[231] E="Reduction in the proportion of children who do not receive the second dose of the measles vaccine as a result of New Incentives' program, relative to the program's impact on the first dose" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.85  fmt 0%
[233] A="Outputs"
[235] C="Effect of the program on vaccination coverage"
[236] E="Internal validity adjustment" | F="%" | G="input" | I:AV="-" | AX="GiveWell, New Incentives IV adjustment, 2024"
    H  entered values: H=-0.12  fmt 0%
[238] A="Outcomes"
[240] C="Mortality reduction among people under age 5"
[241] E="Mortalities indirectly attributable to vaccine-preventable disease per mortality directly caused by vaccine-preventable disease" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.75  fmt #,##0.00
[242] E="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease incidence" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=1  fmt 0%
[244] C="Mortality reduction among people over age 5"
[245] E="Discount rate for deaths averted in the future" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0.005  fmt 0.0%
[246] E="Average years between vaccination and a mortality occuring among 5-15-year-olds" | F="#" | G="input" | I:AV="-"
    H  =AVERAGE(5,15)   <- as written in H246  fmt #,##0.0
        values: H=10
[247] E="Average years between vaccination and a mortality occuring among 15-49-year-olds" | F="#" | G="input" | I:AV="-"
    H  =AVERAGE(15,50)   <- as written in H247  fmt #,##0.0
        values: H=32.5
[248] E="Average years between vaccination and a mortality occuring among 50-74-year-olds" | F="#" | G="input" | I:AV="-"
    H  =AVERAGE(50,75)   <- as written in H248  fmt #,##0.0
        values: H=62.5
[250] C="Long-term income increases for people under age 15"
[251] E="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by seasonal malaria chemoprevention (SMC)" [note] | F="#" | G="input" | I:AV="-" | AX="GW's SMC CEA" [note]
    H  entered values: H=0.30647  fmt 0.00
[252] E="Adjustment for income increases generated by New Incentives' program compared to SMC" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0  fmt 0%
[254] C="Consumption increases"
[255] E="Travel cost of bringing a child to a health clinic for vaccination (when travel is not free)" [note] | F="₦" | G="input" | I:AV="-" | AX="New Incentives monitoring results"
    H  entered values: H=298  fmt [$₦]#,##0
[256] E="Percentage of disbursements where a caregiver reported no transportation cost" [note] | F="%" | G="input" | I:AV="-" | AX="New Incentives monitoring results"
    H  entered values: H=0.6772  fmt 0%
[257] E="Number of routine vaccination visits incentivized by New Incentives' program" | F="#" | G="input" | I:AV="-" | AX="New Incentives Vaccine Timeline"
    H  entered values: H=6  fmt #,##0
[258] E="Size of cash transfer disbursed for the routine vaccination visit at birth" | F="₦" | G="input" | I:AV="-" | AX="New Incentives Vaccine Timeline"
    H  entered values: H=1000  fmt [$₦]#,##0
[259] E="Size of cash transfer disbursed for the routine vaccination visit at 6 weeks" | F="₦" | G="input" | I:AV="-" | AX="New Incentives Vaccine Timeline"
    H  entered values: H=1000  fmt [$₦]#,##0
[260] E="Size of cash transfer disbursed for the routine vaccination visit at 10 weeks" | F="₦" | G="input" | I:AV="-" | AX="New Incentives Vaccine Timeline"
    H  entered values: H=1000  fmt [$₦]#,##0
[261] E="Size of cash transfer disbursed for the routine vaccination visit at 14 weeks" | F="₦" | G="input" | I:AV="-" | AX="New Incentives Vaccine Timeline"
    H  entered values: H=1000  fmt [$₦]#,##0
[262] E="Size of cash transfer disbursed for the routine vaccination visit at 9 months" | F="₦" | G="input" | I:AV="-" | AX="New Incentives Vaccine Timeline"
    H  entered values: H=1000  fmt [$₦]#,##0
[263] E="Size of cash transfer disbursed for the routine vaccination visit at 15 months" | F="₦" | G="input" | I:AV="-" | AX="New Incentives Vaccine Timeline"
    H  entered values: H=1000  fmt [$₦]#,##0
[264] E="Size of cash transfer for completion of the full routine immunization schedule" | F="₦" | G="input" | I:AV="-" | AX="New Incentives, Program Additions Proposal"
    H  entered values: H=5000  fmt [$₦]#,##0
[265] E="Nigerian naira per U.S. dollar" [note] | F="₦" | G="input" | I:AV="-" | AX="Central Bank of Nigeria, Foreign Exchange Rates"
    H  entered values: H=1165  fmt [$₦]#,##0
[266] E="Average number of people per household" [note] | F="#" | G="input" | I:AV="-" | AX="GW's analysis of average household size in Northern Nigeria"
    H  entered values: H=6.7
[267] E="Baseline annual consumption per capita" [note] | F="$" | G="input" | I:AV="-" | AX="GiveDirectly CEA"
    H  entered values: H=285.92  fmt "$"#,##0
[269] A="Value of outcomes"
[271] C="Value of outcomes"
[272] E="Value assigned to averting a death from vaccine-preventable disease of a person under age 5" | F="UoV" | G="input" | I:AV="-" | AX="GW value judgment" | AY="GW's moral weights and discount rate"
    H  entered values: H=116.25262  fmt 0
[273] E="Value assigned to averting a death from vaccine-preventable disease of a person age 5-14" | F="UoV" | G="input" | I:AV="-" | AX="GW value judgment" | AY="GW's moral weights and discount rate"
    H  entered values: H=133.7  fmt 0
[274] E="Value assigned to averting a death from vaccine-preventable disease of a person age 15-49" | F="UoV" | G="input" | I:AV="-" | AX="GW value judgment" | AY="GW's moral weights and discount rate"
    H  entered values: H=103.58571  fmt 0
[275] E="Value assigned to averting a death from vaccine-preventable disease of a person age 50-74" | F="UoV" | G="input" | I:AV="-" | AX="GW value judgment" | AY="GW's moral weights and discount rate"
    H  entered values: H=42.44  fmt 0
[276] E="Value assigned to doubling consumption for one person for one year" | F="UoV" | G="input" | I:AV="-" | AX="GW value judgment" | AY="GW's moral weights and discount rate"
    H  entered values: H=1  fmt 0.0
[277] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="input" | I:AV="-" | AX="GW value judgment" | AY="GW's moral weights and discount rate"
    H  =H276/ln(2)   <- as written in H277  fmt 0.0
        values: H=1.442695041
[279] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[281] C="Cost-effectiveness benchmark"
[282] E="Units of value per dollar spent, benchmark" | F="UoV" | G="input" | I:AV="-" | AX="GW analysis" | AY="GWs benchmark for evaluating cost effectiveness"
    H  entered values: H=0.00333  fmt 0.000
[284] A="Adjustments"
[286] C="Supplemental grantee-level adjustments" [note]
[287] D="Risk of wastage"
[288] E="Double treatment" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0  fmt 0%
[289] E="Ineffective goods" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0  fmt 0%
[290] E="Goods purchased and left in storage until they expire / recipients don't receive cash or it is taken back from them inappropriately" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0  fmt 0%
[291] D="Quality of monitoring and evaluation" | K:L="-"
[292] E="Incomplete or unrepresentative monitoring results" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0  fmt 0%
[293] E="Biased monitoring results" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=-0.02  fmt 0%
[294] D="Confidence in funds being used for intended purpose" | K:L="-"
[295] E="Change of priorities" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0  fmt 0%
[296] E="Non-funding bottlenecks" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[297] E="Within-org fungibility" [note] | F="%" | G="input" | I:AV="-" | AX="GW guesstimate"
    H  entered values: H=0  fmt 0%
[299] C="Supplemental intervention-level adjustments" [note]
[300] E="Morbidity effects from directly incentivized vaccines and rotavirus" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate" | AY="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.06  fmt 0%
[301] E="Morbidity effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate" | AY="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.007  fmt 0%
[302] E="Inflation" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate" | AY="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.05  fmt 0%
[303] E="Treatment costs averted from prevention" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate" | AY="GW's write-up on treatment costs averted by health-improving interventions"
    H  entered values: H=0.2  fmt 0%
[304] E="Investment of income increases" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate" | AY="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.05  fmt 0%
[305] E="Increased clinic utilization" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate" | AY="GW's supplemental intervention-level adjustments"
    H  entered values: H=0  fmt 0%
[306] E="Lower likelihood of infecting others" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate" | AY="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.06  fmt 0%
[307] E="Herd immunity" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate" | AY="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.125  fmt 0%
[308] E="Mortality effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate" | AY="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.036  fmt 0%
[309] E="Effects during outbreaks" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate" | AY="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.04  fmt 0%
[310] E="Vaccine-derived polio outbreaks" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate" | AY="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.02  fmt 0%
[311] E="Serotype replacement" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate" | AY="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.04  fmt 0%
[312] E="Increased timeliness of vaccination" | F="%" | G="input" | I:AV="-" | AX="GW guesstimate" | AY="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.035  fmt 0%
[313] E="Post-program effects" | F="%" | G="input" | H="-" | AX="GW analysis" | AY="GW's analysis of post-program effects for New Incentives"
    I:Q,AL:AM,AU:AV  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, AL=-0.15, AM=-0.11, AU=-0.3, AV=-0.11  fmt 0%
    R:AK,AO:AT  =AVERAGE($AL$313,$AU$313,$AV$313)   <- as written in R313  (pattern 1 of 2 in this row)  fmt 0%
        values: R=-0.1866666667, S=-0.1866666667, T=-0.1866666667, U=-0.1866666667, V=-0.1866666667, W=-0.1866666667, X=-0.1866666667, Y=-0.1866666667, Z=-0.1866666667, AA=-0.1866666667, AB=-0.1866666667, AC=-0.1866666667, AD=-0.1866666667, AE=-0.1866666667, AF=-0.1866666667, AG=-0.1866666667, AH=-0.1866666667, AI=-0.1866666667, AJ=-0.1866666667, AK=-0.1866666667, AO=-0.1866666667, AP=-0.1866666667, AQ=-0.1866666667, AR=-0.1866666667, AS=-0.1866666667, AT=-0.1866666667
    AN  =AL313   <- as written in AN313  (pattern 2 of 2 in this row)  fmt 0%
        values: AN=-0.15
[315] A="Leverage and funging adjustment"
[317] C="Leveraged government and Gavi costs"
[318] E="Domestic government costs incurred per child counterfactually vaccinated" | F="$" | G="input" | I:AV="-" | AX="GW analysis" | AY="GW's analysis of New Incentives cost per infant immunized"
    H  entered values: H=34.28598  fmt "$"#,##0.00
[319] E="Gavi costs incurred per child counterfactually vaccinated" | F="$" | G="input" | I:AV="-" | AX="GW analysis" | AY="GW's analysis of New Incentives cost per infant immunized"
    H  entered values: H=28.63798  fmt "$"#,##0.00
[321] C="Probability of scenarios in the absence of philanthropic funding"
[322] E="Scenario 1: Domestic governments would replace the grantee's costs" [note] | F="%" | G="input" | H="-" | AX="GW analysis"
    I:AV  entered values: I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1, AK=0.1, AL=0.1, AM=0.1, AN=0.1, AO=0.1, AP=0.1, AQ=0.1, AR=0.1, AS=0.1, AT=0.1, AU=0.1, AV=0.1  fmt 0%
[324] C="Proportion of the program that would still occur in each scenario"
[325] E="Scenario 1: Domestic governments would replace the grantee's costs" | F="%" | G="input" | I:AV="-" | AX="GW analysis"
    H  entered values: H=1  fmt 0%
[326] E="Scenario 2: Distributions would go unfunded" | F="%" | G="input" | I:AV="-" | AX="GW analysis"
    H  entered values: H=0  fmt 0%
[328] C="Counterfactual value of spending from non-philanthropic actors"
[329] E="Counterfactual value per dollar spent by domestic governments on immunization programs" | F="UoV" | G="input" | I:AV="-" | AX="GW analysis" | AY="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.005057  fmt 0.000
[330] E="Counterfactual value per dollar spent by Gavi" | F="UoV" | G="input" | I:AV="-" | AX="GW analysis" | AY="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.007  fmt 0.000
```
