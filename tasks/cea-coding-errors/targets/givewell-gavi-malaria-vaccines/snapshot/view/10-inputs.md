# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] H="Country:" | I="Angola" | J="Benin" | K="Burkina Faso" | L="Burundi" | M="Cameroon" | N="Central African Republic" | O="Chad" | P="Cote d'Ivoire" | Q="Democratic Republic of the Congo" | R="Ethiopia" | S="Gambia" | T="Ghana" | U="Guinea" | V="Guinea-Bissau" | W="Kenya" | X="Liberia" | Y="Malawi" | Z="Mali" | AA="Mozambique" | AB="Niger" | AC="Nigeria" | AD="Other eligible countries" | AE="Senegal" | AF="Sierra Leone" | AG="South Sudan" | AH="Sudan" | AI="Togo" | AJ="Uganda" | AK="Zambia"
[3] H="Subnational:" | I="Angola" | J="Benin" | K="Burkina Faso" | L="Burundi" | M="Cameroon" | N="Central African Republic" | O="Chad" | P="Cote d'Ivoire" | Q="Democratic Republic of the Congo" | R="Ethiopia" | S="Gambia" | T="Ghana" | U="Guinea" | V="Guinea-Bissau" | W="Kenya" | X="Liberia" | Y="Malawi" | Z="Mali" | AA="Mozambique" | AB="Niger" | AC="Nigeria" | AD="Other eligible countries" | AE="Senegal" | AF="Sierra Leone" | AG="South Sudan" | AH="Sudan" | AI="Togo" | AJ="Uganda" | AK="Zambia"
[4] A="Inputs" | F="unit" | G="type" | H="Overall" | AM="Source" | AN="GW analysis and discussion"
[5] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xbenchmark" | G="main"
    I:AC,AE:AK  =CEA!I5   <- as written in I5  fmt #,##0.0
        values: I=7.422440055, J=13.27960498, K=10.49055834, L=9.746202544, M=10.40782025, N=14.07824509, O=7.942254878, P=34.65630816, Q=12.95706922, R=3.94928351, S=4.308983091, T=11.26012524, U=11.46072398, V=3.785096511, W=13.32271691, X=11.01223294, Y=5.738737586, Z=8.165106517, AA=6.4861115, AB=12.839485, AC=57.8222616, AE=4.539689285, AF=16.6738709, AG=8.551130655, AH=4.840696663, AI=8.116310493, AJ=6.897377444, AK=5.871214714
    AD  entered values: AD=5.085784443  fmt #,##0.0
[6] A="Vaccination coverage"
[8] C="Vaccination coverage rates"
[9] E="Coverage of the 1st dose of the pentavalent vaccine, based on GiveWell's most recent estimates" | F="%" | G="input" | H="-" | AM="GW analysis" [note]
    I:AC,AE:AK  =IFERROR(INDEX('GW Estimates'!$E:$E,MATCH(I$2,'GW Estimates'!$A:$A,0)),"-")   <- as written in I9  fmt 0%
        values: I=0.664582, J=0.8074, K=0.9423, L=0.8522, M=0.8369, N=0.5102, O=0.84537, P=0.8176, Q=0.76685178, R=0.76495, S=-, T=0.9725, U=0.7884, V=-, W=0.9016, X=0.9121, Y=0.9673, Z=0.9105, AA=0.9581, AB=0.9409741706, AC=0.66574, AE=0.933331, AF=0.9592, AG=0.768, AH=0.753, AI=0.9647, AJ=0.9569, AK=0.9752
    AD  entered values: AD=0.8846099089  fmt 0%
[10] E="Coverage of the 2nd dose of the pentavalent vaccine, based on GiveWell's most recent estimates" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =IFERROR(INDEX('GW Estimates'!$F:$F,MATCH(I$2,'GW Estimates'!$A:$A,0)),"-")   <- as written in I10  fmt 0%
        values: I=0.57018, J=0.7333, K=0.91425, L=0.8515, M=0.7932, N=0.47215, O=0.7339995899, P=0.7329, Q=0.6857729495, R=0.689575, S=-, T=0.9634, U=0.6863, V=-, W=0.8789, X=0.821, Y=0.927025, Z=0.86615, AA=0.83675, AB=0.8877190129, AC=0.62149, AE=0.9080395, AF=0.92655, AG=0.596, AH=0.6818, AI=0.93515, AJ=0.91585, AK=0.949875
    AD  entered values: AD=0.8232093365  fmt 0%
[11] E="Coverage of the 3rd dose of the pentavalent vaccine, based on GiveWell's most recent estimates" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =IFERROR(INDEX('GW Estimates'!$G:$G,MATCH(I$2,'GW Estimates'!$A:$A,0)),"-")   <- as written in I11  fmt 0%
        values: I=0.467198, J=0.6592, K=0.8862, L=0.8508, M=0.7495, N=0.4341, O=0.6226291798, P=0.6482, Q=0.6039474802, R=0.5802, S=-, T=0.9543, U=0.5842, V=-, W=0.8562, X=0.7299, Y=0.86175, Z=0.8218, AA=0.7154, AB=0.7962192825, AC=0.5548, AE=0.873838, AF=0.8939, AG=0.42, AH=0.6106, AI=0.9056, AJ=0.8748, AK=0.89955
    AD  entered values: AD=0.7618087641  fmt 0%
[12] E="Coverage of the 1st dose of the measles vaccine, based on GiveWell's most recent estimates" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =IFERROR(INDEX('GW Estimates'!$M:$M,MATCH(I$2,'GW Estimates'!$A:$A,0)),"-")   <- as written in I12  fmt 0%
        values: I=0.617476, J=0.5033, K=0.8709, L=0.8656, M=0.6646, N=0.3966, O=0.645, P=0.6255, Q=0.559591846, R=0.61775, S=-, T=0.9489, U=0.6893, V=-, W=0.8049, X=0.7906, Y=0.8971, Z=0.6849, AA=0.7074, AB=0.7461537492, AC=0.55604, AE=0.83906, AF=0.8923, AG=0.595, AH=0.6611, AI=0.7883, AJ=0.8675, AK=0.88875
    AD  entered values: AD=0.8155855657  fmt 0%
[13] E="Coverage of the 2nd dose of the measles vaccine, based on GiveWell's most recent estimates" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =IFERROR(INDEX('GW Estimates'!$N:$N,MATCH(I$2,'GW Estimates'!$A:$A,0)),"-")   <- as written in I13  fmt 0%
        values: I=0.409596, J=0, K=0.7221, L=0.8049, M=0.5676, N=0, O=0.5459, P=0.4725, Q=0.2555111291, R=0.50125, S=-, T=0.9256, U=0.5463, V=-, W=0.7078, X=0.4985, Y=0.7189, Z=0.5564, AA=0.6409, AB=0.6114009825, AC=0.31388, AE=0.710402, AF=0.7797, AG=0.196, AH=0.5404, AI=0.5562, AJ=0.6061, AK=0.7197
    AD  entered values: AD=0.6506202546  fmt 0%
[15] C="IHME estimates"
[16] E="Coverage of the 1st dose of the pentavalent vaccine, based on IHME's most recent estimates" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =INDEX('IHME Coverage Data 2026 release'!$F:$F,MATCH(I$2&I$3&2025&"DTP1",'IHME Coverage Data 2026 release'!$C:$C&'IHME Coverage Data 2026 release'!$D:$D&'IHME Coverage Data 2026 release'!$B:$B&'IHME Coverage Data 2026 release'!$E:$E,0))   <- as written in I16  fmt 0%
        values: I=0.688, J=0.802, K=0.939, L=0.836, M=0.827, N=0.476, O=0.847, P=0.808, Q=0.775, R=0.817, S=0.878, T=0.965, U=0.792, V=0.953, W=0.898, X=0.913, Y=0.978, Z=0.915, AA=0.983, AB=0.93, AC=0.673, AE=0.949, AF=0.976, AG=0.539, AH=0.72, AI=0.971, AJ=0.947, AK=0.972
    AD  entered values: AD=0.878631328  fmt 0%
[17] E="Coverage of the 3rd dose of the pentavalent vaccine, based on IHME's most recent estimates" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =INDEX('IHME Coverage Data 2026 release'!$F:$F,MATCH(I$2&I$3&2025&"DTP3",'IHME Coverage Data 2026 release'!$C:$C&'IHME Coverage Data 2026 release'!$D:$D&'IHME Coverage Data 2026 release'!$B:$B&'IHME Coverage Data 2026 release'!$E:$E,0))   <- as written in I17  fmt 0%
        values: I=0.482, J=0.646, K=0.876, L=0.834, M=0.715, N=0.423, O=0.675, P=0.626, Q=0.586, R=0.742, S=0.82, T=0.939, U=0.556, V=0.848, W=0.846, X=0.687, Y=0.865, Z=0.814, AA=0.722, AB=0.83, AC=0.568, AE=0.892, AF=0.887, AG=0.534, AH=0.568, AI=0.908, AJ=0.834, AK=0.923
    AD  entered values: AD=0.7304182752  fmt 0%
[18] E="Coverage of the 1st dose of the measles vaccine, based on IHME's most recent estimates" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =INDEX('IHME Coverage Data 2026 release'!$F:$F,MATCH(I$2&I$3&2025&"MCV1",'IHME Coverage Data 2026 release'!$C:$C&'IHME Coverage Data 2026 release'!$D:$D&'IHME Coverage Data 2026 release'!$B:$B&'IHME Coverage Data 2026 release'!$E:$E,0))   <- as written in I18  fmt 0%
        values: I=0.664, J=0.509, K=0.867, L=0.868, M=0.628, N=0.378, O=0.67, P=0.645, Q=0.632, R=0.705, S=0.79, T=0.957, U=0.719, V=0.788, W=0.807, X=0.778, Y=0.926, Z=0.687, AA=0.732, AB=0.656, AC=0.56, AE=0.86, AF=0.889, AG=0.458, AH=0.653, AI=0.779, AJ=0.845, AK=0.885
    AD  entered values: AD=0.8073677006  fmt 0%
[19] E="Coverage of the 2nd dose of the measles vaccine, based on IHME's most recent estimates" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =INDEX('IHME Coverage Data 2026 release'!$F:$F,MATCH(I$2&I$3&2025&"MCV2",'IHME Coverage Data 2026 release'!$C:$C&'IHME Coverage Data 2026 release'!$D:$D&'IHME Coverage Data 2026 release'!$B:$B&'IHME Coverage Data 2026 release'!$E:$E,0))   <- as written in I19  fmt 0%
        values: I=0.444, J=0.165, K=0.753, L=0.807, M=0.528, N=0, O=0.557, P=0.465, Q=0.558, R=0.645, S=0.789, T=0.928, U=0.579, V=0.561, W=0.664, X=0.455, Y=0.714, Z=0.572, AA=0.727, AB=0.635, AC=0.335, AE=0.728, AF=0.801, AG=0.053, AH=0.532, AI=0.546, AJ=0.583, AK=0.712
    AD  entered values: AD=0.6421725725  fmt 0%
[21] C="WUENIC estimates"
[22] E="Coverage of the 1st dose of the pentavalent vaccine, based on most recent WHO/UNICEF estimates" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =INDEX('WHO Routine vaccination coverag'!$G:$G,MATCH(I$2&I$3&2025&"dtp1",'WHO Routine vaccination coverag'!$C:$C&'WHO Routine vaccination coverag'!$C:$C&'WHO Routine vaccination coverag'!$E:$E&'WHO Routine vaccination coverag'!$D:$D,0))/100   <- as written in I22  fmt 0%
        values: I=0.67, J=0.82, K=0.95, L=0.89, M=0.86, N=0.59, O=0.86, P=0.84, Q=0.82, R=0.84, S=0.84, T=0.99, U=0.78, V=0.9, W=0.91, X=0.91, Y=0.94, Z=0.9, AA=0.9, AB=0.95, AC=0.7, AE=0.94, AF=0.92, AG=0.76, AH=0.83, AI=0.95, AJ=0.98, AK=0.96
    AD  entered values: AD=0.8985599312  fmt 0%
[23] E="Coverage of the 3rd dose of the pentavalent vaccine, based on most recent WHO/UNICEF estimates" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =INDEX('WHO Routine vaccination coverag'!$G:$G,MATCH(I$2&I$3&2025&"dtp3",'WHO Routine vaccination coverag'!$C:$C&'WHO Routine vaccination coverag'!$C:$C&'WHO Routine vaccination coverag'!$E:$E&'WHO Routine vaccination coverag'!$D:$D,0))/100   <- as written in I23  fmt 0%
        values: I=0.52, J=0.69, K=0.91, L=0.89, M=0.83, N=0.46, O=0.71, P=0.7, Q=0.65, R=0.81, S=0.82, T=0.99, U=0.65, V=0.84, W=0.88, X=0.83, Y=0.9, Z=0.84, AA=0.7, AB=0.87, AC=0.62, AE=0.91, AF=0.91, AG=0.73, AH=0.71, AI=0.9, AJ=0.97, AK=0.91
    AD  entered values: AD=0.8350532381  fmt 0%
[24] E="Coverage of the 1st dose of the measles vaccine, based on most recent WHO/UNICEF estimates" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =INDEX('WHO Routine vaccination coverag'!$G:$G,MATCH(I$2&I$3&2025&"mcv1",'WHO Routine vaccination coverag'!$C:$C&'WHO Routine vaccination coverag'!$C:$C&'WHO Routine vaccination coverag'!$E:$E&'WHO Routine vaccination coverag'!$D:$D,0))/100   <- as written in I24  fmt 0%
        values: I=0.71, J=0.49, K=0.88, L=0.86, M=0.75, N=0.44, O=0.68, P=0.58, Q=0.55, R=0.77, S=0.78, T=0.93, U=0.62, V=0.69, W=0.8, X=0.82, Y=0.88, Z=0.68, AA=0.65, AB=0.82, AC=0.56, AE=0.92, AF=0.9, AG=0.72, AH=0.68, AI=0.81, AJ=0.92, AK=0.92
    AD  entered values: AD=0.8347605842  fmt 0%
[25] E="Coverage of the 2nd dose of the measles vaccine, based on most recent WHO/UNICEF estimates" | F="%" | G="input" | H="-" | N="-"
    I:M,O:AC,AE:AK  =INDEX('WHO Routine vaccination coverag'!$G:$G,MATCH(I$2&I$3&2025&"mcv2",'WHO Routine vaccination coverag'!$C:$C&'WHO Routine vaccination coverag'!$C:$C&'WHO Routine vaccination coverag'!$E:$E&'WHO Routine vaccination coverag'!$D:$D,0))/100   <- as written in I25  fmt 0%
        values: I=0.46, J=0.23, K=0.65, L=0.8, M=0.66, O=0.52, P=0.49, Q=0.51, R=0.72, S=0.78, T=0.92, U=0.47, V=0.36, W=0.81, X=0.6, Y=0.68, Z=0.52, AA=0.44, AB=0.8, AC=0.35, AE=0.78, AF=0.73, AG=0.07, AH=0.56, AI=0.58, AJ=0.66, AK=0.79
    AD  entered values: AD=0.6703315127  fmt 0%
[27] C="Weight to put on different sources of coverage estimates for estimating coverage rates"
[28] E="GiveWell's estimates" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =IF(I9="-",0%,100%)   <- as written in I28  fmt 0%
        values: I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=0, T=1, U=1, V=0, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AE=1, AF=1, AG=1, AH=1, AI=1, AJ=1, AK=1
    AD  entered values: AD=1  fmt 0%
[29] E="IHME" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =IF(I9="-",70%,0%)   <- as written in I29  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0.7, T=0, U=0, V=0.7, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    AD  entered values: AD=0  fmt 0%
[30] E="WUENIC" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =1-I29-I28   <- as written in I30  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0.3, T=0, U=0, V=0.3, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    AD  entered values: AD=0  fmt 0%
[32] C="Malaria vaccine coverage"
[33] E="Best guess of coverage of the 1st dose of the malaria vaccine, relative to Penta3/Measles1" | F="%" | G="input" | AM="Guesstimate. See Surveys with malaria vaccine coverage tab" | AN="Read more in our intervention report"
    H,AD  entered values: H=0.9, AD=0.9  fmt 0%
    I:AC,AE:AK  =$H33   <- as written in I33  fmt 0%
        values: I=0.9, J=0.9, K=0.9, L=0.9, M=0.9, N=0.9, O=0.9, P=0.9, Q=0.9, R=0.9, S=0.9, T=0.9, U=0.9, V=0.9, W=0.9, X=0.9, Y=0.9, Z=0.9, AA=0.9, AB=0.9, AC=0.9, AE=0.9, AF=0.9, AG=0.9, AH=0.9, AI=0.9, AJ=0.9, AK=0.9
[35] C="Adjustments to dropout rates for malaria vaccines"
[36] E="Adjustment for dropout between the 1st and 2nd dose (malaria series, relative to the penta series)" | F="%" | G="input" | AM="Guesstimate. See Surveys with malaria vaccine coverage tab" | AN="Read more in our intervention report"
    H,AD  entered values: H=-0.2, AD=-0.2  fmt 0%
    I:AC,AE:AK  =$H36   <- as written in I36  fmt 0%
        values: I=-0.2, J=-0.2, K=-0.2, L=-0.2, M=-0.2, N=-0.2, O=-0.2, P=-0.2, Q=-0.2, R=-0.2, S=-0.2, T=-0.2, U=-0.2, V=-0.2, W=-0.2, X=-0.2, Y=-0.2, Z=-0.2, AA=-0.2, AB=-0.2, AC=-0.2, AE=-0.2, AF=-0.2, AG=-0.2, AH=-0.2, AI=-0.2, AJ=-0.2, AK=-0.2
[37] E="Adjustment for dropout between the 2nd and 3rd dose (malaria series, relative to the penta series)" | F="%" | G="input" | AM="Guesstimate. See Surveys with malaria vaccine coverage tab" | AN="Read more in our intervention report"
    H,AD  entered values: H=-0.2, AD=-0.2  fmt 0%
    I:AC,AE:AK  =$H37   <- as written in I37  fmt 0%
        values: I=-0.2, J=-0.2, K=-0.2, L=-0.2, M=-0.2, N=-0.2, O=-0.2, P=-0.2, Q=-0.2, R=-0.2, S=-0.2, T=-0.2, U=-0.2, V=-0.2, W=-0.2, X=-0.2, Y=-0.2, Z=-0.2, AA=-0.2, AB=-0.2, AC=-0.2, AE=-0.2, AF=-0.2, AG=-0.2, AH=-0.2, AI=-0.2, AJ=-0.2, AK=-0.2
[38] E="Adjustment for dropout between the 3rd and 4th dose (malaria 4 dropout, relative to malaria 3 dropout)" [note] | F="%" | G="input" | AM="Guesstimate. See Surveys with malaria vaccine coverage tab" | AN="Read more in our intervention report"
    H,AD  entered values: H=-0.4, AD=-0.4  fmt 0%
    I:AC,AE:AK  =$H38   <- as written in I38  fmt 0%
        values: I=-0.4, J=-0.4, K=-0.4, L=-0.4, M=-0.4, N=-0.4, O=-0.4, P=-0.4, Q=-0.4, R=-0.4, S=-0.4, T=-0.4, U=-0.4, V=-0.4, W=-0.4, X=-0.4, Y=-0.4, Z=-0.4, AA=-0.4, AB=-0.4, AC=-0.4, AE=-0.4, AF=-0.4, AG=-0.4, AH=-0.4, AI=-0.4, AJ=-0.4, AK=-0.4
[41] A="Costs"
[43] C="Grant parameters"
[44] E="Estimated number of doses (Gavi)" | F="#" | G="input" | AM="Gavi, Grant budget, 2026 (unpublished)"
    I:AK  entered values: I=7490126, J=1508580, K=1579304, L=964121, M=1848466, N=339693, O=1189762, P=4310421, Q=7587062, R=563263, S=130040, T=5877874, U=1194193, V=70228, W=2354376, X=177462, Y=1083982, Z=1610269, AA=2796037, AB=1586462, AC=10659774.85, AD=2716759, AE=42550, AF=1173624, AG=816951, AH=3346049, AI=556193, AJ=3141825, AK=5343920  fmt #,##0
[45] E="Estimated wastage rate" | F="%" | G="input" | AM="Guesstimate" [note] | AN="Based on Baral et al. 2023"
    I:AK  entered values: I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1, AK=0.1  fmt 0%
[46] E="Gavi Status" | G="input" | I:J="Preparatory Transition" | K:L="Initial Self-Financing" | M="Preparatory Transition" | N:O="Initial Self-Financing" | P="Accelerated Transition" | Q:S="Initial Self-Financing" | T="Accelerated Transition" | U="Preparatory Transition" | V="Initial Self-Financing" | W="Preparatory Transition" | X:AB="Initial Self-Financing" | AC="Preparatory Transition" | AD="-" | AE="Preparatory Transition" | AF:AJ="Initial Self-Financing" | AK="Preparatory Transition" | AM="Gavi Eligibility Policy"
[47] E="Gavi contribution per dose" [note] | F="$" | G="input" | AM="Guesstimate"
    I:AK  entered values: I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04, Q=0.04, R=0.04, S=0.04, T=0.04, U=0.04, V=0.04, W=0.04, X=0.04, Y=0.04, Z=0.04, AA=0.04, AB=0.04, AC=0.04, AD=0.04, AE=0.04, AF=0.04, AG=0.04, AH=0.04, AI=0.04, AJ=0.04, AK=0.04  fmt "$"#,##0.00
[48] E="Delivery and syringe costs per dose" [note] | F="$" | G="input" | AM="GW analysis" [note] | AN="Supplemental analysis, based on Baral et al. 2023"
    I:AK  entered values: I=0.56, J=0.56, K=0.56, L=0.56, M=0.56, N=0.56, O=0.56, P=0.56, Q=0.56, R=0.56, S=0.56, T=0.56, U=0.56, V=0.56, W=0.56, X=0.56, Y=0.56, Z=0.56, AA=0.56, AB=0.56, AC=0.56, AD=0.56, AE=0.56, AF=0.56, AG=0.56, AH=0.56, AI=0.56, AJ=0.56, AK=0.56
[50] C="Gavi-provided budget estimates"
[51] E="Country budget (Gavi estimate before indirects)" [note] | F="$" | G="input"
    H  =SUM(I51:AK51)   <- as written in H51  fmt "$"#,##0
        values: H=203311494.9
    I:AK  entered values: I=21823136.76, J=5469575.35, K=6167995.09, L=3897242.74, M=6697349.48, N=1334323.99, O=4669462.03, P=3275074, Q=29776936.82, R=2178692.36, S=527271.18, T=6256654.22, U=4505031.89, V=282901.74, W=2187952.78, X=717355.97, Y=4394982.64, Z=6227628.62, AA=10982532.16, AB=6412649.55, AC=10811178, AD=10628685.29, AE=161283.1, AF=4744260.34, AG=3209033, AH=13132083.91, AI=2089748, AJ=12270771.64, AK=18479702.24  fmt "$"#,##0
[52] E="Country co-financing estimate (Gavi averages)" | F="$" | G="input" | AM="Gavi, Estimate of co-financing associated with GiveWell grant, 2026 (unpublished)" [note]
    H  =SUM(I52:AK52)   <- as written in H52  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: H=98546145.26
    I:AB,AD:AK  entered values: I=9455353, J=830199, K=427121, L=128892, M=1021778, N=84220, O=298938, P=14725085, Q=1906352, R=173474, S=15772, T=18289132, U=481873, V=10124, W=7643834, X=23720, Y=131686, Z=496795, AA=693616, AB=212357, AD=742246, AE=16405, AF=156750, AG=202526, AH=840894, AI=207051, AJ=849373, AK=3836311  fmt "$"#,##0
    AC  =3.25*AC44   <- as written in AC52  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: AC=34644268.26
[53] E="Calculated cost per dose (using Gavi-provided estimates)" | F="$" | G="calc"
    I:AC,AE:AK  =I51/I44   <- as written in I53  fmt "$"#,##0.00
        values: I=2.913587403, J=3.625644878, K=3.905514765, L=4.042275544, M=3.623193221, N=3.928029103, O=3.924702613, P=0.7598037407, Q=3.924699287, R=3.867984157, S=4.054684559, T=1.064441705, U=3.77244875, V=4.028332574, W=0.9293132363, X=4.04230748, Y=4.054479355, Z=3.867446135, AA=3.927892285, AB=4.042107249, AC=1.014203222, AE=3.790437133, AF=4.042402286, AG=3.928060557, AH=3.924653796, AI=3.757235348, AJ=3.905619072, AK=3.458079881
    AD  entered values: AD=3.912266524  fmt "$"#,##0.00
[54] E="Country co-financing estimate per dose (calculated from Gavi averages)" | F="$" | G="calc"
    I:AC,AE:AK  =I$52/I$44   <- as written in I54
        values: I=1.262375693, J=0.55031818, K=0.2704488813, L=0.1336886138, M=0.552770784, N=0.2479297483, O=0.2512586551, P=3.41615935, Q=0.2512635326, R=0.3079804638, S=0.1212857582, T=3.111521615, U=0.4035135024, V=0.1441590249, W=3.246649643, X=0.1336624179, Y=0.1214835671, Z=0.3085167758, AA=0.2480711092, AB=0.1338557116, AC=3.25, AE=0.385546416, AF=0.1335606634, AG=0.2479047091, AH=0.2513095295, AI=0.3722646635, AJ=0.2703438288, AK=0.7178833141
    AD  entered values: AD=0.2732101007
[56] C="Final budget estimates"
[57] E="Grant budget excluding indirect costs" | F="$" | G="feed"
    H  =SUM(I57:AK57)   <- as written in H57  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: H=203311494.9
    I:AC,AE:AK  =I51   <- as written in I57  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=21823136.76, J=5469575.35, K=6167995.09, L=3897242.74, M=6697349.48, N=1334323.99, O=4669462.03, P=3275074, Q=29776936.82, R=2178692.36, S=527271.18, T=6256654.22, U=4505031.89, V=282901.74, W=2187952.78, X=717355.97, Y=4394982.64, Z=6227628.62, AA=10982532.16, AB=6412649.55, AC=10811178, AE=161283.1, AF=4744260.34, AG=3209033, AH=13132083.91, AI=2089748, AJ=12270771.64, AK=18479702.24
    AD  entered values: AD=10628685.29  fmt "$"#,##0
[58] E="Indirect cost rate" [note] | F="%" | G="input"
    H,AD  entered values: H=0.055, AD=0.055  fmt 0.0%
    I:AC,AE:AK  =$H58   <- as written in I58  fmt 0.0%
        values: I=0.055, J=0.055, K=0.055, L=0.055, M=0.055, N=0.055, O=0.055, P=0.055, Q=0.055, R=0.055, S=0.055, T=0.055, U=0.055, V=0.055, W=0.055, X=0.055, Y=0.055, Z=0.055, AA=0.055, AB=0.055, AC=0.055, AE=0.055, AF=0.055, AG=0.055, AH=0.055, AI=0.055, AJ=0.055, AK=0.055
[59] E="Grant budget including indirect costs" | F="$" | G="calc"
    H  =SUM(I59:AK59)   <- as written in H59  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: H=214493627.1
    I:AC,AE:AK  =I57*(1+I58)   <- as written in I59  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=23023409.28, J=5770401.994, K=6507234.82, L=4111591.091, M=7065703.701, N=1407711.809, O=4926282.442, P=3455203.07, Q=31414668.35, R=2298520.44, S=556271.0949, T=6600770.202, U=4752808.644, V=298461.3357, W=2308290.183, X=756810.5484, Y=4636706.685, Z=6570148.194, AA=11586571.43, AB=6765345.275, AC=11405792.79, AE=170153.6705, AF=5005194.659, AG=3385529.815, AH=13854348.53, AI=2204684.14, AJ=12945664.08, AK=19496085.86
    AD  entered values: AD=11213262.98  fmt "$"#,##0
[60] E="Additional research costs" [note]
    H  entered values: H=15000000  fmt "$"#,##0
[61] E="Grant budget including indirect costs and research costs" | F="$" | G="calc"
    H  =SUM(I61:AK61)   <- as written in H61  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: H=229493627.1
    I:AC,AE:AK  =I59+$H$60*(I57/SUM($I57:$AK57))   <- as written in I61  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=24633485.74, J=6173938.598, K=6962299.726, L=4399123.486, M=7559823.536, N=1506156.12, O=5270787.953, P=3696832.841, Q=33611563.57, R=2459260.911, S=595172.3272, T=7062376.238, U=5085182.76, V=319333.3779, W=2469713.873, X=809735.9354, Y=4960961.542, Z=7029612.768, AA=12396845.25, AB=7238460.4, AC=12203424.38, AE=182052.8821, AF=5355218.671, AG=3622287.186, AH=14823212.87, AI=2358862.437, AJ=13850982.17, AK=20859489.02
    AD  entered values: AD=11997430.54  fmt "$"#,##0
[63] C="Tabulations for the Summary tab"
[64] E="Grant budget including indirect costs - Gavi-provided budget" | F="$" | G="calc"
    H  =SUM(I64:AK64)   <- as written in H64  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: H=214493627.1
    I:AC,AE:AK  =I51*(1+I58)   <- as written in I64  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=23023409.28, J=5770401.994, K=6507234.82, L=4111591.091, M=7065703.701, N=1407711.809, O=4926282.442, P=3455203.07, Q=31414668.35, R=2298520.44, S=556271.0949, T=6600770.202, U=4752808.644, V=298461.3357, W=2308290.183, X=756810.5484, Y=4636706.685, Z=6570148.194, AA=11586571.43, AB=6765345.275, AC=11405792.79, AE=170153.6705, AF=5005194.659, AG=3385529.815, AH=13854348.53, AI=2204684.14, AJ=12945664.08, AK=19496085.86
    AD  entered values: AD=11213262.98  fmt "$"#,##0
[65] E="Grant budget including indirect costs and research costs - Gavi-provided budget" | F="$" | G="calc"
    H  =SUM(I65:AK65)   <- as written in H65  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: H=229493627.1
    I:AC,AE:AK  =I64+$H$60*(I51/SUM($I51:$AK51))   <- as written in I65  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=24633485.74, J=6173938.598, K=6962299.726, L=4399123.486, M=7559823.536, N=1506156.12, O=5270787.953, P=3696832.841, Q=33611563.57, R=2459260.911, S=595172.3272, T=7062376.238, U=5085182.76, V=319333.3779, W=2469713.873, X=809735.9354, Y=4960961.542, Z=7029612.768, AA=12396845.25, AB=7238460.4, AC=12203424.38, AE=182052.8821, AF=5355218.671, AG=3622287.186, AH=14823212.87, AI=2358862.437, AJ=13850982.17, AK=20859489.02
    AD  entered values: AD=11997430.54  fmt "$"#,##0
[67] C="Likelihood that each country takes up the funding"
[68] E="Likelihood of taking up the grant funding" | F="%" | G="input" | AM="GW estimate" [note]
    I:AK  entered values: I=0.6, J=0.9, K=1, L=1, M=0.9, N=1, O=0.8, P=1, Q=1, R=0.5, S=0.9, T=1, U=1, V=0.25, W=1, X=0.9, Y=0.8, Z=0.9, AA=1, AB=1, AC=0.2, AD=0.5030644211, AE=0.8, AF=1, AG=1, AH=0.6, AI=1, AJ=1, AK=1  fmt 0%
[70] A="Malaria burden data"
[72] C="Age distribution of malaria mortality (Carneiro et al 2010)"
[73] E="Share of under-5 malaria mortality for children under 6 months (high transmission settings)" | F="%" | G="input" | I:AK="-" | AM="GW analysis" | AN="Based on Carneiro et al. 2010. Read more in our intervention report"
    H  entered values: H=0.211  fmt 0%
[74] E="Share of under-5 malaria mortality for children aged 6-18 months (high transmission settings)" | F="%" | G="input" | I:AK="-" | AM="GW analysis" | AN="Based on Carneiro et al. 2010. Read more in our intervention report"
    H  entered values: H=0.416  fmt 0%
[75] E="Share of under-5 malaria mortality for children aged 19-30 months (high transmission settings)" | F="%" | G="input" | I:AK="-" | AM="GW analysis" | AN="Based on Carneiro et al. 2010. Read more in our intervention report"
    H  entered values: H=0.201  fmt 0%
[76] E="Share of under-5 malaria mortality for children aged 31-42 months (high transmission settings)" | F="%" | G="input" | I:AK="-" | AM="GW analysis" | AN="Based on Carneiro et al. 2010. Read more in our intervention report"
    H  entered values: H=0.099  fmt 0%
[77] E="Share of under-5 malaria mortality for children aged 43-54 months (high transmission settings)" | F="%" | G="input" | I:AK="-" | AM="GW analysis" | AN="Based on Carneiro et al. 2010. Read more in our intervention report"
    H  entered values: H=0.055  fmt 0%
[78] E="Share of under-5 malaria mortality for children aged 55-59 months (high transmission settings)" | F="%" | G="input" | I:AK="-" | AM="GW analysis" | AN="Based on Carneiro et al. 2010. Read more in our intervention report"
    H  entered values: H=0.018  fmt 0%
[79] E="Share of under-5 malaria mortality for children under 6 months (medium transmission settings)" | F="%" | G="input" | I:AK="-" | AM="GW analysis" | AN="Based on Carneiro et al. 2010. Read more in our intervention report"
    H  entered values: H=0.0757  fmt 0%
[80] E="Share of under-5 malaria mortality for children aged 6-18 months (medium transmission settings)" | F="%" | G="input" | I:AK="-" | AM="GW analysis" | AN="Based on Carneiro et al. 2010. Read more in our intervention report"
    H  entered values: H=0.3231  fmt 0%
[81] E="Share of under-5 malaria mortality for children aged 19-30 months (medium transmission settings)" | F="%" | G="input" | I:AK="-" | AM="GW analysis" | AN="Based on Carneiro et al. 2010. Read more in our intervention report"
    H  entered values: H=0.2562  fmt 0%
[82] E="Share of under-5 malaria mortality for children aged 31-42 months (medium transmission settings)" | F="%" | G="input" | I:AK="-" | AM="GW analysis" | AN="Based on Carneiro et al. 2010. Read more in our intervention report"
    H  entered values: H=0.1763  fmt 0%
[83] E="Share of under-5 malaria mortality for children aged 43-54 months (medium transmission settings)" | F="%" | G="input" | I:AK="-" | AM="GW analysis" | AN="Based on Carneiro et al. 2010. Read more in our intervention report"
    H  entered values: H=0.1219  fmt 0%
[84] E="Share of under-5 malaria mortality for children aged 55-59 months (medium transmission settings)" | F="%" | G="input" | I:AK="-" | AM="GW analysis" | AN="Based on Carneiro et al. 2010. Read more in our intervention report"
    H  entered values: H=0.0468  fmt 0%
[86] C="GiveWell estimates of malaria mortality"
[87] E="Probability of dying from malaria before age 5" | F="%" | G="input" | H="-" | AM="GW analysis"
    I:AC,AE:AK  =FILTER('GiveWell estimates of malaria b'!$AR:$AR, 'GiveWell estimates of malaria b'!$C:$C=I2)   <- Google-only formula recovered from the export wrapper, as in I87; the stored result is all the export keeps  fmt 0.00%
        values: I=0.01160704073, J=0.02415172662, K=0.02033001021, L=0.02192310928, M=0.01695017988, N=0.03080684471, O=0.02089710617, P=0.01669942467, Q=0.02991734585, R=0.003362207902, S=0.003011987564, T=0.007536829808, U=0.02431217862, V=0.007008028356, W=0.002493498459, X=0.022221057, Y=0.01176135555, Z=0.0188077879, AA=0.01432163455, AB=0.03403254497, AC=0.03058325617, AE=0.002018239809, AF=0.03528958225, AG=0.02302302476, AH=0.003397914799, AI=0.01486123363, AJ=0.01485278122, AK=0.01040999195
    AD  entered values: AD=0.007974001437  fmt 0.00%
[89] C="GiveWell age-specific estimates of malaria mortality"
[90] E="Probability of dying from malaria 0-27 days" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =FILTER('GiveWell estimates of malaria b'!$AM:$AM, 'GiveWell estimates of malaria b'!$C:$C=I2)   <- Google-only formula recovered from the export wrapper, as in I90; the stored result is all the export keeps  fmt 0.00%
        values: I=0.0008919860934, J=0.001780560455, K=0.001675139989, L=0.002139268069, M=0.001302266551, N=0.002170844933, O=0.0008933114691, P=0.001576244251, Q=0.001698172702, R=0.0004042495405, S=0.0002522259055, T=0.000868983126, U=0.001838615782, V=0.0004915452388, W=0.0002846338914, X=0.001365671163, Y=0.001377570131, Z=0.001363318145, AA=0.001248379737, AB=0.00159786002, AC=0.001875155487, AE=0.0002529642858, AF=0.001828874898, AG=0.002017569353, AH=0.0001784610085, AI=0.00119892909, AJ=0.001293300229, AK=0.001109174808
    AD  entered values: AD=0.0007487241377  fmt 0.00%
[91] E="Probability of dying from malaria 1-5 months" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =FILTER('GiveWell estimates of malaria b'!$AN:$AN, 'GiveWell estimates of malaria b'!$C:$C=I2)   <- Google-only formula recovered from the export wrapper, as in I91; the stored result is all the export keeps  fmt 0.00%
        values: I=0.001358749189, J=0.002206699122, K=0.002294777782, L=0.0032437836, M=0.001625294192, N=0.00435668329, O=0.001885100582, P=0.002351773764, Q=0.004383795578, R=0.0005865587639, S=0.0004112483908, T=0.001128751812, U=0.003291486774, V=0.0007220091303, W=0.0004530756136, X=0.003952515334, Y=0.001660324272, Z=0.001952801071, AA=0.002246934217, AB=0.002757379364, AC=0.002843403645, AE=0.00037428876, AF=0.004439772003, AG=0.004589923751, AH=0.000207200463, AI=0.001307076401, AJ=0.002214044575, AK=0.001191715304
    AD  entered values: AD=0.001096832049  fmt 0.00%
[92] E="Probability of dying from malaria 6-11 months" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =FILTER('GiveWell estimates of malaria b'!$AO:$AO, 'GiveWell estimates of malaria b'!$C:$C=I2)   <- Google-only formula recovered from the export wrapper, as in I92; the stored result is all the export keeps  fmt 0.00%
        values: I=0.002322371829, J=0.004549216852, K=0.003162391909, L=0.004154611389, M=0.002942729335, N=0.006567688803, O=0.00361090817, P=0.003248341124, Q=0.007256616074, R=0.0006318706266, S=0.0005516599356, T=0.001195217269, U=0.004816146911, V=0.0008038108734, W=0.0007322383511, X=0.005439466651, Y=0.002481425827, Z=0.002952133791, AA=0.003479231235, AB=0.005287692902, AC=0.005161491209, AE=0.0003435714941, AF=0.007752449828, AG=0.004762185058, AH=0.0003611172327, AI=0.002278066874, AJ=0.00345975023, AK=0.002130950143
    AD  entered values: AD=0.001647474762  fmt 0.00%
[93] E="Probability of dying from malaria 12-23 months" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =FILTER('GiveWell estimates of malaria b'!$AP:$AP, 'GiveWell estimates of malaria b'!$C:$C=I2)   <- Google-only formula recovered from the export wrapper, as in I93; the stored result is all the export keeps  fmt 0.00%
        values: I=0.002401122619, J=0.00469510602, K=0.005117662363, L=0.004667112269, M=0.003939940064, N=0.004309936283, O=0.004672443244, P=0.003705232774, Q=0.00549797513, R=0.000630689711, S=0.0005882035736, T=0.001390560522, U=0.005411065347, V=0.001412785065, W=0.000435604598, X=0.005131626064, Y=0.002366986739, Z=0.003604185573, AA=0.003058980129, AB=0.008734709303, AC=0.006497269439, AE=0.0003493688916, AF=0.00851734721, AG=0.004938854318, AH=0.001192791267, AI=0.003032330734, AJ=0.003472855816, AK=0.002624865262
    AD  entered values: AD=0.001744702012  fmt 0.00%
[94] E="Probability of dying from malaria 2-4 years" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =FILTER('GiveWell estimates of malaria b'!$AQ:$AQ, 'GiveWell estimates of malaria b'!$C:$C=I2)   <- Google-only formula recovered from the export wrapper, as in I94; the stored result is all the export keeps  fmt 0.00%
        values: I=0.00501433107, J=0.0119385569, K=0.008883943757, L=0.00855049385, M=0.007845450477, N=0.01531427905, O=0.01119985901, P=0.006545224574, Q=0.01245274575, R=0.001226934323, S=0.001312276678, T=0.003152869476, U=0.01025091145, V=0.003912802056, W=0.0006500538917, X=0.007591549091, Y=0.004263659835, Z=0.009896780971, AA=0.004852954029, AB=0.01800983233, AC=0.01611661754, AE=0.0007528725575, AF=0.01493382023, AG=0.008143164921, AH=0.001568381531, AI=0.00759610883, AJ=0.004896909569, AK=0.003678051571
    AD  entered values: AD=0.002963637361  fmt 0.00%
[95] E="Probability of dying from all causes 0-27 days" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =FILTER('GiveWell estimates of malaria b'!$L:$L, 'GiveWell estimates of malaria b'!$C:$C=I2)   <- Google-only formula recovered from the export wrapper, as in I95; the stored result is all the export keeps  fmt 0.00%
        values: I=0.01835034794, J=0.02414654111, K=0.02219645742, L=0.02272235106, M=0.02417236443, N=0.03190188727, O=0.03093140933, P=0.02708546097, Q=0.02133545273, R=0.02631952873, S=0.02485547569, T=0.01942560875, U=0.02824085606, V=0.03231999621, W=0.01853593859, X=0.03207702421, Y=0.02234653702, Z=0.03005828456, AA=0.02375895621, AB=0.0313775568, AC=0.03385488993, AE=0.02188500542, AF=0.02860165753, AG=0.03253953522, AH=0.01828635879, AI=0.02300542872, AJ=0.02078902004, AK=0.01967392857
    AD  entered values: AD=0.01897479616  fmt 0.00%
[96] E="Probability of dying from all causes 1-5 months" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =FILTER('GiveWell estimates of malaria b'!$M:$M, 'GiveWell estimates of malaria b'!$C:$C=I2)   <- Google-only formula recovered from the export wrapper, as in I96; the stored result is all the export keeps  fmt 0.00%
        values: I=0.009396231013, J=0.009020377471, K=0.01022521945, L=0.01107604262, M=0.009349606057, N=0.0205121163, O=0.01594220518, P=0.01198847915, Q=0.01502621072, R=0.009256415057, S=0.007280067027, T=0.006739365752, U=0.01551950832, V=0.009214290054, W=0.006843001443, X=0.01724810903, Y=0.008891409934, Z=0.01148121717, AA=0.01206151412, AB=0.01560951334, AC=0.01434718174, AE=0.006156658816, AF=0.01836039607, AG=0.02522138365, AH=0.008235207222, AI=0.007822289025, AJ=0.008593334836, AK=0.008265654379
    AD  entered values: AD=0.007214224962  fmt 0.00%
[97] E="Probability of dying from all causes 6-11 months" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =FILTER('GiveWell estimates of malaria b'!$N:$N, 'GiveWell estimates of malaria b'!$C:$C=I2)   <- Google-only formula recovered from the export wrapper, as in I97; the stored result is all the export keeps  fmt 0.00%
        values: I=0.007836415149, J=0.009877431717, K=0.007957911471, L=0.008162504338, M=0.008903834425, N=0.01600567515, O=0.01620554741, P=0.008690584501, Q=0.01452758718, R=0.005053301278, S=0.004931299645, T=0.00388503953, U=0.01271351734, V=0.005695942368, W=0.005751387109, X=0.0133375892, Y=0.007082120462, Z=0.01003482955, AA=0.009464317639, AB=0.01672492602, AC=0.01318136956, AE=0.00349728182, AF=0.0169129723, AG=0.01333802775, AH=0.00585872367, AI=0.006931642941, AJ=0.00743061346, AK=0.006912459291
    AD  entered values: AD=0.005702297547  fmt 0.00%
[98] E="Probability of dying from all causes 12-23 months" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =FILTER('GiveWell estimates of malaria b'!$O:$O, 'GiveWell estimates of malaria b'!$C:$C=I2)   <- Google-only formula recovered from the export wrapper, as in I98; the stored result is all the export keeps  fmt 0.00%
        values: I=0.006524797497, J=0.009472987478, K=0.01084979123, L=0.008711735894, M=0.009896002011, N=0.008403333739, O=0.01496833072, P=0.008817542531, Q=0.01002133237, R=0.004791112722, S=0.004727267171, T=0.003607085875, U=0.01295640571, V=0.007975829831, W=0.002726417383, X=0.01203377127, Y=0.005649686633, Z=0.01011930191, AA=0.007434344645, AB=0.02087595721, AC=0.01355007277, AE=0.003481959699, AF=0.01632106275, AG=0.01302783112, AH=0.005374953485, AI=0.007417435003, AJ=0.006826088517, AK=0.006953692492
    AD  entered values: AD=0.004989703705  fmt 0.00%
[99] E="Probability of dying from all causes 2-4 years" | F="%" | G="input" | H="-"
    I:AC,AE:AK  =FILTER('GiveWell estimates of malaria b'!$P:$P, 'GiveWell estimates of malaria b'!$C:$C=I2)   <- Google-only formula recovered from the export wrapper, as in I99; the stored result is all the export keeps  fmt 0.00%
        values: I=0.01269468234, J=0.02133988188, K=0.01696362892, L=0.01498380447, M=0.01692646285, N=0.02755704069, O=0.02812929049, P=0.0133314689, Q=0.02130334531, R=0.007976405993, S=0.008156816022, T=0.007266918996, U=0.02138014459, V=0.0176432661, W=0.003654891531, X=0.01363577609, Y=0.009321136613, Z=0.02246566404, AA=0.01041728827, AB=0.0362099134, AC=0.03048942409, AE=0.006106690939, AF=0.0219905725, AG=0.01970668816, AH=0.007935705237, AI=0.01607549675, AJ=0.008976498985, AK=0.009154588599
    AD  entered values: AD=0.007633800938  fmt 0.00%
[101] C="Other adjustments to malaria mortality"
[102] E="% of population in high- to moderate- burden areas (HMBAs)" [note] | F="%" | G="input"
    I:AC,AE:AK  =FILTER('Subnational burden adjustment'!$D:$D, 'Subnational burden adjustment'!$B:$B=I2)   <- Google-only formula recovered from the export wrapper, as in I102; the stored result is all the export keeps  fmt 0.00%
        values: I=1, J=1, K=1, L=0.9304902086, M=1, N=1, O=0.8932677673, P=1, Q=1, R=0, S=0, T=1, U=1, V=0, W=0.03882696346, X=0.6589346436, Y=1, Z=0.868015492, AA=1, AB=0.9719900125, AC=1, AE=0, AF=1, AG=1, AH=0, AI=1, AJ=1, AK=0.8930337188
    AD  entered values: AD=0.6027519871  fmt 0.00%
[103] E="Adjustment for within-country targeting to date" [note] | F="%" | G="input"
    I:AC,AE:AK  =FILTER('Subnational burden adjustment'!$I:$I, 'Subnational burden adjustment'!$B:$B=I3)   <- Google-only formula recovered from the export wrapper, as in I103; the stored result is all the export keeps  fmt 0.0%
        values: I=0, J=0, K=-0.1, L=-0.2, M=0, N=-0.1, O=-0.2, P=0, Q=-0.1, R=-0.1, S=-0.1, T=0, U=0, V=-0.2, W=0, X=-0.1, Y=-0.2, Z=-0.2, AA=-0.1, AB=-0.2, AC=0, AE=0, AF=-0.1, AG=-0.1, AH=0, AI=-0.1, AJ=-0.1, AK=0
    AD  entered values: AD=-0.003045503852  fmt 0.0%
[104] E="Adjustment for other GiveWell grants" [note] | F="%" | G="input"
    I:AK  entered values: I=-0.05, J=-0.05, K=-0.05, L=-0.05, M=-0.05, N=-0.05, O=-0.05, P=-0.05, Q=-0.1, R=-0.05, S=-0.05, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05, AD=-0.05, AE=-0.05, AF=-0.05, AG=-0.05, AH=-0.05, AI=-0.05, AJ=-0.05, AK=-0.05  fmt 0.0%
[106] C="Malaria incidence among people under age 15"
[107] E="Malaria incidence among people under 5 years" | F="per 100k" | G="input" | H="-" | AM="GBD2023"
    I:AC,AE:AK  =INDEX('GBD estimates'!$BA:$BA,MATCH(I$2&I$3&"<5 years",'GBD estimates'!$AT:$AT&'GBD estimates'!$AU:$AU&'GBD estimates'!$AW:$AW,0))   <- as written in I107  fmt #,##0
        values: I=54249.66641, J=97534.70117, K=71846.82537, L=65951.68891, M=68994.39054, N=87411.93667, O=44598.52247, P=81455.54156, Q=83147.27727, R=6417.00267, S=15983.72862, T=41167.99695, U=66075.75, V=20711.98497, W=13477.20222, X=93568.65644, Y=59093.09357, Z=54482.23132, AA=80222.01447, AB=52739.86283, AC=79093.60172, AE=6312.604, AF=82183.91, AG=65089.28344, AH=15544.52387, AI=60491.7432, AJ=62958.34, AK=43308.24383
    AD  entered values: AD=47811.30196  fmt #,##0
[108] E="Adjustment for within-country targeting to date" [note] | F="%" | G="input"
    I:AC,AE:AK  =FILTER('Subnational burden adjustment'!$J:$J, 'Subnational burden adjustment'!$B:$B=I3)   <- Google-only formula recovered from the export wrapper, as in I108; the stored result is all the export keeps  fmt 0.0%
        values: I=0, J=0, K=-0.05, L=-0.1, M=0, N=-0.05, O=-0.1, P=0, Q=-0.05, R=-0.05, S=-0.05, T=0, U=0, V=-0.1, W=0, X=-0.05, Y=-0.1, Z=-0.1, AA=-0.05, AB=-0.1, AC=0, AE=0, AF=-0.05, AG=-0.05, AH=0, AI=-0.05, AJ=-0.05, AK=0
    AD  entered values: AD=-0.001522751926  fmt 0.00%
[109] E="Adjustment for other GiveWell grants" [note] | F="%" | G="input"
    I:AK  entered values: I=-0.05, J=-0.05, K=-0.05, L=-0.05, M=-0.05, N=-0.05, O=-0.05, P=-0.05, Q=-0.1, R=-0.05, S=-0.05, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05, AD=-0.05, AE=-0.05, AF=-0.05, AG=-0.05, AH=-0.05, AI=-0.05, AJ=-0.05, AK=-0.05  fmt 0.0%
[111] A="Outcomes"
[113] C="Malaria transmission intensity"
[114] E="Malaria transmission intensity" | F="char" | G="input" | H="-" | I:AK="Medium" | AM="GW guesstimate" [note] | AN="Read more in our intervention report"
[116] C="Mortality reduction among people under age 5"
[117] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, 0-12 months after primary series" | F="%" | G="input" | I:AK="-" | AM="RTS,S Clinical Partnership 2011" | AN="Read more in our intervention report"
    H  entered values: H=0.551  fmt 0%
[118] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, 0-6 months after primary series" | F="%" | G="input" | AM="WHO RTS,S full evidence report" [note] | AN="Read more in our intervention report"
    H  entered values: H=0.68  fmt 0%
[119] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, 0-6 months after primary series, high transmission" | F="%" | G="input" | AM="Case-control studies of the effectiveness of the RTS,S/AS01 malaria vaccine against hospital admission with severe malaria, and associations with safety signals" [note] | AN="Read more in our intervention report"
    H  entered values: H=0.62  fmt 0%
[120] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, 0-6 months after primary series, low/moderate transmission" | F="%" | G="input" | AM="Case-control studies of the effectiveness of the RTS,S/AS01 malaria vaccine against hospital admission with severe malaria, and associations with safety signals" [note] | AN="Read more in our intervention report"
    H  entered values: H=0.75  fmt 0%
[121] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, 6-18 months after primary series, high transmission" | F="%" | G="input" | AM="Case-control studies of the effectiveness of the RTS,S/AS01 malaria vaccine against hospital admission with severe malaria, and associations with safety signals" [note] | AN="Read more in our intervention report"
    H  entered values: H=0.28  fmt 0%
[122] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, 6-18 months after primary series, low/moderate transmission" | F="%" | G="input" | AM="Case-control studies of the effectiveness of the RTS,S/AS01 malaria vaccine against hospital admission with severe malaria, and associations with safety signals" [note] | AN="Read more in our intervention report"
    H  entered values: H=0.45  fmt 0%
[123] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, over 18 months after primary series, high transmission" | F="%" | G="input" | AM="Case-control studies of the effectiveness of the RTS,S/AS01 malaria vaccine against hospital admission with severe malaria, and associations with safety signals" [note] | AN="Read more in our intervention report"
    H  entered values: H=0.05  fmt 0%
[124] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, over 18 months after primary series, low/moderate transmission" | F="%" | G="input" | AM="Case-control studies of the effectiveness of the RTS,S/AS01 malaria vaccine against hospital admission with severe malaria, and associations with safety signals" [note] | AN="Read more in our intervention report"
    H  entered values: H=0.25  fmt 0%
[125] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, 0-18 months after primary series" | F="%" | G="input" | I:AK="-" | AM="RTS,S Clinical Partnership 2015" | AN="Read more in our intervention report"
    H  entered values: H=0.451  fmt 0%
[126] E="Efficacy of RTS,S malaria vaccine, 19-30 months after primary series, three dose group" [note] | F="%" | G="input" | I:AK="-" | AM="RTS,S Clinical Partnership 2015" | AN="Read more in our intervention report"
    H  entered values: H=0.161  fmt 0%
[127] E="Efficacy of RTS,S malaria vaccine, 31-46 months after primary series, three dose group" [note] | F="%" | G="input" | I:AK="-" | AM="RTS,S Clinical Partnership 2015" | AN="Read more in our intervention report"
    H  entered values: H=0.029  fmt 0%
[128] E="Efficacy of RTS,S malaria vaccine, 19-30 months after primary series, four dose group" | F="%" | G="input" | I:AK="-" | AM="RTS,S Clinical Partnership 2015" | AN="Read more in our intervention report"
    H  entered values: H=0.374  fmt 0%
[129] E="Efficacy of RTS,S malaria vaccine, 31-46 months after primary series, four dose group" | F="%" | G="input" | I:AK="-" | AM="RTS,S Clinical Partnership 2015" | AN="Read more in our intervention report"
    H  entered values: H=0.123  fmt 0%
[130] E="Efficacy of R21 vaccine against multiple episodes of clinical malaria, 0-12 months after primary series, standard sites" [note] | F="%" | G="input" | I:AK="-" | AM="Datoo et al 2024" | AN="Read more in our intervention report"
    H  entered values: H=0.67  fmt 0%
[131] E="Efficacy of R21 vaccine against multiple episodes of clinical malaria, 1–3 months after primary series, standard sites" [note] | F="%" | G="input" | I:AK="-" | AM="Datoo et al 2024" | AN="Read more in our intervention report"
    H  entered values: H=0.79  fmt 0%
[132] E="Efficacy of R21 vaccine against multiple episodes of clinical malaria, 4–6 months after primary series, standard sites" [note] | F="%" | G="input" | AM="Datoo et al 2024" | AN="Read more in our intervention report"
    H  entered values: H=0.68  fmt 0%
[133] E="Efficacy of R21 vaccine against multiple episodes of clinical malaria, 10–12 months after primary series, standard sites" [note] | F="%" | G="input" | I:AK="-" | AM="Datoo et al 2024" | AN="Read more in our intervention report"
    H  entered values: H=0.63  fmt 0%
[134] E="Partial efficacy from receiving 2 doses (relative to receiving 3), 0-6 months after receiving the second dose" | F="%" | G="input" | I:AK="-" | AM="GW guesstimate" | AN="Read more in our intervention report"
    H  entered values: H=0.4  fmt 0%
[135] E="Weight on the 6–18 month window for months 7–12 after primary series" | F="%" | G="input" | AM="GW guesstimate"
    H  entered values: H=0.8  fmt 0%
[136] E="Weight on the 18+ month window for months 13–24" | F="%" | G="input" | AM="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[137] E="Weight on the 18+ month window for months 25–36" | F="%" | G="input" | AM="GW guesstimate"
    H  entered values: H=1  fmt 0%
[138] E="Share of the year-2 dose-4 increment left in months 37–48" | F="%" | G="input" | AM="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[139] E="Internal validity adjustment" | F="%" | G="input" | I:AK="-" | AM="GW guesstimate" | AN="Read more in our intervention report"
    H  entered values: H=0  fmt 0%
[140] E="External validity adjustment" | F="%" | G="input" | I:AK="-" | AM="GW guesstimate" | AN="Read more in our intervention report"
    H  entered values: H=-0.05  fmt 0%
[141] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" | F="%" | G="input" | I:AK="-" | AM="GW guesstimate" | AN="Read more in our intervention report"
    H  entered values: H=1  fmt 0%
[143] D="Vaccination timeliness"
[144] E="% of doses received 6 months late" | F="%" | G="input" | AM="GW guesstimate" | AN="Read more in our intervention report"
    H,AD  entered values: H=0.25, AD=0.25  fmt 0%
    I:AC,AE:AK  =$H144   <- as written in I144  fmt 0%
        values: I=0.25, J=0.25, K=0.25, L=0.25, M=0.25, N=0.25, O=0.25, P=0.25, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25, AI=0.25, AJ=0.25, AK=0.25
[146] C="Long-term income increases for people under age 15"
[147] E="Increase in annual income per malaria case averted among people under age 15" [note] | F="%" | G="input" | I:AK="-" | AM="GW guesstimate" | AN="GW's analysis of malaria income effect size"
    H  entered values: H=0.0058088  fmt 0.0%
[148] E="Average number of years between getting vaccinated and the beginning of long-term benefits" [note] | F="#" | G="input" | I:AK="-" | AM="GW guesstimate" | AN="Read more in our intervention report"
    H  entered values: H=15  fmt 0.0
[149] E="Discount rate for future benefits" | F="%" | G="input" | I:AK="-" | AM="GW analysis" | AN="GW's moral weights and discount rate"
    H  entered values: H=0.04  fmt 0.0%
[150] E="Expected number of years the long-term benefits of getting vaccinated will last" [note] | F="#" | G="input" | I:AK="-" | AM="GW guesstimate" | AN="Read more in our intervention report"
    H  entered values: H=40  fmt 0
[151] E="Multiplier for resource sharing within households" [note] | F="#" | G="input" | I:AK="-" | AM="GW analysis" | AN="GW's analysis on estimating multiplier for benefits experienced by other household members"
    H  entered values: H=2  fmt #,##0
[153] A="Value of outcomes"
[155] C="Value of outcomes"
[156] E="Value assigned to averting a malaria-attributable death of a person under age 5" | F="UoV" | G="input" | I:AK="-" | AM="GW value judgment" | AN="GW's moral weights and discount rate"
    H  entered values: H=116.25262  fmt 0
[157] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="input" | I:AK="-" | AM="GW value judgment" | AN="GW's moral weights and discount rate"
    H  =1/ln(2)   <- as written in H157  fmt 0.0
        values: H=1.442695041
[159] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[161] C="Cost-effectiveness benchmark"
[162] E="Value generated per dollar donated, our benchmark" | F="UoV" | G="input" | I:AK="-" | AM="GW analysis" | AN="GiveWell, Cost-effectiveness benchmark - November 2025 (public)"
    H  entered values: H=0.00333  fmt 0.000
[164] A="Adjustments"
[166] C="Supplemental grantee-level adjustments"
[167] D="Risk of wastage"
[168] E="Double treatment" [note] | F="%" | G="input" | I:AK="-" | AM="GW guesstimate"
    H  entered values: H=0  fmt 0%
[169] E="Ineffective vaccines" [note] | F="%" | G="input" | I:AK="-" | AM="GW guesstimate"
    H  entered values: H=0  fmt 0%
[170] E="Vaccines purchased and left in storage until they expire" [note] | F="%" | G="input" | I:AK="-" | AM="GW guesstimate"
    H  entered values: H=0  fmt 0%
[171] D="Quality of monitoring and evaluation"
[172] E="Misappropriation without monitoring results" [note] | F="%" | G="input" | I:AK="-" | AM="GW guesstimate"
    H  entered values: H=0  fmt 0%
[173] E="False monitoring results" [note] | F="%" | G="input" | I:AK="-" | AM="GW guesstimate"
    H  entered values: H=0  fmt 0%
[174] D="Confidence in funds being used for intended purpose"
[175] E="Change of priorities" [note] | F="%" | G="input" | I:AK="-" | AM="GW guesstimate"
    H  entered values: H=0  fmt 0%
[176] E="Non-funding bottlenecks" [note] | F="%" | G="input" | I:AK="-" | AM="GW guesstimate"
    H  entered values: H=0  fmt 0%
[177] E="Within-org fungibility" [note] | F="%" | G="input" | I:AK="-" | AM="GW guesstimate"
    H  entered values: H=0  fmt 0%
[178] D="Total grantee-level adjustments" | F="%" | G="calc"
    H  =sum(H168:H177)   <- as written in H178  fmt 0%
        values: H=0
[180] C="Supplemental intervention-level adjustments" [note]
[181] E="Malaria morbidity" | F="%" | G="input" | I:AK="-" | AM="GW guesstimate" | AN="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[182] E="Short-term anemia effects" | F="%" | G="input" | I:AK="-" | AM="GW guesstimate" | AN="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[183] E="Investment of income increases" | F="%" | G="input" | I:AK="-" | AM="GW guesstimate" | AN="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.05  fmt 0%
[184] E="Drug resistance" | F="%" | G="input" | I:AK="-" | AM="GW guesstimate" | AN="GW's supplemental intervention-level adjustments"
    H  entered values: H=0  fmt 0%
[185] E="Subnational adjustments" | F="%" | G="input" | I:AK="-" | AM="GW guesstimate" | AN="GW's supplemental intervention-level adjustments"
    H  entered values: H=0  fmt 0%
[186] E="Treatment costs averted from prevention" | F="%" | G="input" | I:AK="-" | AM="GW guesstimate" | AN="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.2  fmt 0%
[187] E="Serious adverse events due to side effects of treatment" [note] | F="%" | G="input" | I:AK="-" | AM="GW guesstimate" | AN="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.03  fmt 0%
[188] E="Rebound effects / decreased immunity development" | F="%" | G="input" | I:AK="-" | AM="GW guesstimate" | AN="GW's supplemental intervention-level adjustments. Read more in our intervention report"
    H  entered values: H=0  fmt 0%
[189] E="Total supplemental intervention-level adjustments" | F="%" | G="calc" | I:AK="-"
    H  =SUM(H181:H188)   <- as written in H189  fmt 0%
        values: H=0.4
[191] A="Leverage and funging adjustment"
[193] C="Counterfactual value of spending from non-philanthropic actors"
[194] E="Counterfactual value per dollar spent by domestic governments" | F="UoV" | G="input" | I:AK="-" | AM="GW analysis" | AN="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.0051  fmt 0.000
[195] E="Counterfactual value per dollar spent by US government" [note] | F="UoV" | G="input" | I:AK="-" | AM="GW analysis"
    H  =H162*3   <- as written in H195  fmt 0.000
        values: H=0.00999
[196] E="Counterfactual value per dollar spent by the Global Fund" [note] | F="UoV" | G="input" | I:AK="-" | AM="GW analysis"
    H  =H197   <- as written in H196  fmt 0.000
        values: H=0.01665
[197] E="Counterfactual value per dollar spent by Gavi" [note] | F="UoV" | G="input" | I:AK="-" | AM="GW analysis"
    H  =H162*5   <- as written in H197  fmt 0.000
        values: H=0.01665
[199] C="Probability of scenarios in the absence of philanthropic funding"
[200] E="Scenario 1: Domestic government funding would otherwise support this" | F="%" | G="calc" | H="-"
    I:AK  entered values: I=0.15, J=0.15, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.25, Q=0.1, R=0.1, S=0.1, T=0.25, U=0.15, V=0.1, W=0.25, X=0.1, Y=0.1, Z=0.1, AA=0.25, AB=0.1, AC=0.05, AD=0.18, AE=0.15, AF=0.1, AG=0.1, AH=0.05, AI=0.1, AJ=0.25, AK=0.25  fmt 0%
[201] E="Scenario 2: USG funds would otherwise support this" | F="%" | G="calc" | H="-"
    I:AK  entered values: I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1, AK=0.1  fmt 0%
[202] E="Scenario 3: Other orgs would otherwise support this" | F="%" | G="input" | H="-"
    I:AK  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0  fmt 0%
[203] E="Scenario 4: Distributions would go unfunded" | F="%" | G="calc" | H="-"
    I:AC,AE:AK  =1-SUM(I200:I202)   <- as written in I203  fmt 0%
        values: I=0.75, J=0.75, K=0.8, L=0.8, M=0.8, N=0.8, O=0.8, P=0.65, Q=0.8, R=0.8, S=0.8, T=0.65, U=0.75, V=0.8, W=0.65, X=0.8, Y=0.8, Z=0.8, AA=0.65, AB=0.8, AC=0.85, AE=0.75, AF=0.8, AG=0.8, AH=0.85, AI=0.8, AJ=0.65, AK=0.65
    AD  entered values: AD=0.72  fmt 0%
```
