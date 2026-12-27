# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation" | V="Malaria Consortium/AMF"
[2] I="Chad" | J="Côte d'Ivoire" | K:M="DRC" | N="Ghana" | O="Guinea" | P:Q="Nigeria" | R="South Sudan" | S="Togo" | T="Uganda" | U="Zambia" | V:AH="Nigeria"
[3] A="Inputs" | F="unit" | G="type" | H="All locations" | L="Ituri" | M="Kasai Oriental" | P="GF states" [note] | Q="PMI states" [note] | V="Abia" | W="Anambra" | X="Bayelsa" | Y="Borno" | Z="Edo" | AA="Ekiti" | AB="Enugu" | AC="FCT" | AD="Imo" | AE="Kogi" | AF="Lagos" | AG="Ondo" | AH="Rivers" | AJ="Source" | AK="GW analysis and discussion"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AH  ='Main CEA'!F239   <- as written in F4
        values: F=xbenchmark, H=-, I=11.69648357, J=14.99934524, K=15.47104338, L=17.03192501, M=13.4441615, N=6.263384155, O=19.83900932, P=26.06005878, Q=15.38091501, R=13.81751614, S=9.191672825, T=21.30939782, U=8.709837798, V=17.07764648, W=7.608106722, X=14.47939377, Y=19.41460083, Z=9.799847742, AA=15.05153964, AB=9.444652476, AC=14.83791207, AD=9.866810079, AE=18.36011648, AF=5.714369176, AG=11.28997602, AH=13.4126089
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" [note] | F="$" | G="input" | I:AH="-" | AJ="AMF Budget"
    H  entered values: H=276000000  fmt "$"#,##0
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee" [note] | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of AMF cost per net (unpublished)" [note]
    I:AH  entered values: I=0.957403, J=0.956397, K=0.946536, L=0.944143, M=0.944143, N=0.9562847, O=0.9562847, P=0.9613383, Q=0.962933, R=0.936798, S=0.9595745, T=0.9553321, U=0.95396, V=0.958677, W=0.957101, X=0.957101, Y=0.959273, Z=0.957101, AA=0.957101, AB=0.957101, AC=0.95754, AD=0.957101, AE=0.957205, AF=0.957101, AG=0.957101, AH=0.957101  fmt 0%
[12] E="Percentage of total costs covered by other philanthropic actors" [note] | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of AMF cost per net (unpublished)" [note]
    I:AH  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0  fmt 0%
[13] E="Percentage of total costs covered by domestic governments" [note] | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of AMF cost per net (unpublished)" [note]
    I:T,V:AH  entered values: I=0.042597, J=0.043603, K=0.0534641, L=0.0560289, M=0.0560289, N=0.0437153, O=0.0437153, P=0.0386617, Q=0.0386617, R=0.0632021, S=0.0404255, T=0.0446679, V=0.041323, W=0.042899, X=0.042899, Y=0.040727, Z=0.042899, AA=0.042899, AB=0.042899, AC=0.04246, AD=0.042899, AE=0.042795, AF=0.042899, AG=0.042899, AH=0.042899  fmt 0%
    U  =100%-U11   <- as written in U13  fmt 0%
        values: U=0.04604
[15] C="Cost per net"
[16] E="Total cost per insecticide-treated net (ITN) distributed" [note] | F="$" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of AMF cost per net (unpublished)" [note]
    I:AH  entered values: I=4.89, J=4.79932, K=4.95, L=4.85, M=4.44, N=4.79, O=4.39, P=4.34117, Q=4.82, R=5.32824, S=3.66624, T=4.44504, U=3.85, V=4.84, W=4.91, X=4.19, Y=4.91, Z=4.19, AA=4.19, AB=4.19, AC=4.71, AD=4.19, AE=4.67, AF=4.91, AG=4.91, AH=4.19  fmt "$"#,##0.00
[18] A="Outputs"
[20] C="Target population"
[21] E="People in the population per ITN distributed" [note] | F="#" | G="input" | I:AH="-" | AJ="WHO guidelines"
    H  entered values: H=1.8
[23] C="ITN usage"
[24] E="Proportion of distributed ITNs that are used" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of ITN usage following mass campaigns"
    I:AH  entered values: I=0.68011, J=0.645514, K=0.75403, L=0.62, M=0.75403, N=0.7, O=0.71947, P=0.72508, Q=0.72508, R=0.70834, S=0.66388, T=0.71869, U=0.7, V=0.6018, W=0.4737, X=0.7564, Y=0.8273, Z=0.4538, AA=0.5391, AB=0.4584, AC=0.7485, AD=0.2807, AE=0.7289, AF=0.576, AG=0.5384, AH=0.5676  fmt 0%
[25] E="People sleeping under each used ITN" | F="#" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of ITN usage following mass campaigns"
    I:AH  entered values: I=1.738, J=1.88525, K=1.8492, L=1.81, M=1.8492, N=1.77, O=1.7399, P=1.7129, Q=1.7129, R=1.7388, S=1.6495, T=1.6812, U=1.77, V=1.7129, W=1.7129, X=1.7129, Y=1.7129, Z=1.7129, AA=1.7129, AB=1.7129, AC=1.7129, AD=1.7129, AE=1.7129, AF=1.7129, AG=1.7129, AH=1.7129  fmt #,##0.00
[26] E="Adjustment for higher ITN use among people under age 5" | F="%" | G="input" | H="-%" | AJ="GW analysis" | AK="GW's analysis of ITN usage following mass campaigns"
    I:AH  entered values: I=0.12381, J=0.125503, K=0.12381, L=0.12381, M=0.12381, N=0.12381, O=0.12381, P=0.12381, Q=0.12381, R=0.12381, S=0.12381, T=0.12381, U=0.12381, V=0.12381, W=0.12381, X=0.12381, Y=0.12381, Z=0.12381, AA=0.12381, AB=0.12381, AC=0.12381, AD=0.12381, AE=0.12381, AF=0.12381, AG=0.12381, AH=0.12381  fmt 0%
[28] C="Age distribution of population"
[29] E="Total population" | F="#" | G="input" | H="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)" | AK="GW's subnational counterfactual mortality calculations"
    I,K:O,R:U  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$C$4:$C$1992=I$2,'GBD estimates'!$E$4:$E$1992="All Ages")   <- Google-only formula recovered from the export wrapper, as in I29; the stored result is all the export keeps  fmt #,##0
        values: I=17749358.63, K=94250310.8, L=94250310.8, M=94250310.8, N=34245939.47, O=13429750.83, R=9672522.382, S=8370929.821, T=43315053, U=19515270.82
    J,P:Q,V:AH  entered values: J=33836062, P=99436814, Q=67057582, V=5414750, W=7506871, X=729838, Y=4613820, Z=3861890, AA=1692628, AB=5224428, AC=8034359, AD=12623922, AE=3011449, AF=5598175, AG=3884494, AH=3928741  fmt #,##0
[30] E="Population under age 5" | F="#" | G="input" | H="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)" | AK="GW's subnational counterfactual mortality calculations"
    I,K:O,R:U  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$C$4:$C$1992=I$2,'GBD estimates'!$E$4:$E$1992="<5 years")   <- Google-only formula recovered from the export wrapper, as in I30; the stored result is all the export keeps  fmt #,##0
        values: I=3635515.155, K=14606227.34, L=14606227.34, M=14606227.34, N=4640134.604, O=2250476.014, R=1562333.959, S=1172509.557, T=7317718.23, U=2925037.659
    J,P:Q,V:AH  entered values: J=4970275, P=17612741, Q=11038555, V=706040, W=877928, X=96707, Y=857055, Z=481105, AA=215112, AB=591204, AC=1012924, AD=1606419, AE=381222, AF=607067, AG=487136, AH=431954  fmt #,##0
[31] E="Population age 5-14" | F="#" | G="input" | H="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)" | AK="GW's subnational counterfactual mortality calculations"
    I,K:O,R:U  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$C$4:$C$1992=I$2,'GBD estimates'!$E$4:$E$1992="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I31; the stored result is all the export keeps  fmt #,##0
        values: I=5379381.701, K=25596507.3, L=25596507.3, M=25596507.3, N=8242947.721, O=3795277.014, R=2732617.204, S=2136532.336, T=12517987.02, U=5346519.649
    J,P:Q,V:AH  entered values: J=8202822, P=29101171, Q=18926020, V=1375589, W=1889964, X=183821, Y=1568098, Z=873743, AA=398408, AB=1351272, AC=1939847, AD=3185924, AE=764359, AF=1290540, AG=945810, AH=911227  fmt #,##0
[33] C="Effective net coverage"
[34] E="Adjustment for ITNs from routine channels disproportionally covering very young children" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of age skew in routine ITN coverage (unpublished)"
    I:J,L:AH  entered values: I=-0.099322, J=-0.15, L=-0.205166, M=-0.205166, N=-0.15, O=-0.21, P=0, Q=-0.144614, R=0, S=0, T=0, U=-0.204316, V=-0.1, W=-0.22854, X=-0.15413, Y=-0.1, Z=-0.20925, AA=-0.21595, AB=-0.22424, AC=-0.05, AD=-0.21678, AE=-0.05, AF=-0.22537, AG=-0.20408, AH=-0.20948  fmt 0%
    K  entered values: K=-0.2076579462  fmt 0.00%
[35] E="Adjustment for the effect of the grant being to speed up campaigns" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's CEA of ITN distributions [archive version]"
    I:U  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=-0.3366667, R=0, S=0, T=0, U=0  fmt 0%
[37] A="Durability"
[39] C="Physical durability of ITNs" [note]
[40] E="Average proportion of surviving ITNs that are severely damaged in the 1st year following a distribution" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    I:AH  entered values: I=0.07090806877, J=0.02960350528, K=0.041, L=0.03356425264, M=0.03356425264, N=0.02960350528, O=0.0259914021, P=0.01702675264, Q=0.01702675264, R=0.02960350528, S=0.0259914021, T=0.04065806877, U=0.02960350528, V=0.01702675264, W=0.01702675264, X=0.01702675264, Y=0.01702675264, Z=0.01702675264, AA=0.01702675264, AB=0.01702675264, AC=0.01702675264, AD=0.01702675264, AE=0.01702675264, AF=0.01702675264, AG=0.01702675264, AH=0.01702675264  fmt 0%
[41] E="Average proportion of surviving ITNs that are moderately damaged in the 1st year following a distribution" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    I:AH  entered values: I=0.07087210509, J=0.074047, K=0.073, L=0.07402462657, M=0.07402462657, N=0.074047, O=0.07429839544, P=0.067519, Q=0.067519, R=0.074047, S=0.07429839544, T=0.07317960675, U=0.074047, V=0.067519, W=0.06753871808, X=0.06753871808, Y=0.06753871808, Z=0.06753871808, AA=0.06753871808, AB=0.06753871808, AC=0.06753871808, AD=0.06753871808, AE=0.06753871808, AF=0.06753871808, AG=0.06753871808, AH=0.06753871808  fmt 0%
[42] E="Average proportion of surviving ITNs that are in good condition in the 1st year following a distribution" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    I:AH  entered values: I=0.8582198261, J=0.8963736343, K=0.886, L=0.8924111208, M=0.8924111208, N=0.8963736343, O=0.8997102025, P=0.9154345293, Q=0.9154345293, R=0.8963736343, S=0.8997102025, T=0.8861623245, U=0.8963736343, V=0.9154345293, W=0.9154345293, X=0.9154345293, Y=0.9154345293, Z=0.9154345293, AA=0.9154345293, AB=0.9154345293, AC=0.9154345293, AD=0.9154345293, AE=0.9154345293, AF=0.9154345293, AG=0.9154345293, AH=0.9154345293  fmt 0%
[43] E="Average proportion of surviving ITNs that are severely damaged in the 2nd year following a distribution" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    I:AH  entered values: I=0.2908735693, J=0.242290236, K=0.388, L=0.295745118, M=0.295745118, N=0.242290236, O=0.2221235693, P=0.168207618, Q=0.168207618, R=0.242290236, S=0.2166235693, T=0.2441235693, U=0.242290236, V=0.168207618, W=0.168207618, X=0.168207618, Y=0.168207618, Z=0.168207618, AA=0.168207618, AB=0.168207618, AC=0.168207618, AD=0.168207618, AE=0.168207618, AF=0.168207618, AG=0.168207618, AH=0.168207618  fmt 0%
[44] E="Average proportion of surviving ITNs that are moderately damaged in the 2nd year following a distribution" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    I:AH  entered values: I=0.1637038019, J=0.175016, K=0.146, L=0.1714824312, M=0.1714824312, N=0.175016, O=0.17957493, P=0.1834325, Q=0.1834325, R=0.175016, S=0.1808446202, T=0.174496169, U=0.175016, V=0.1834325, W=0.1834135703, X=0.1834135703, Y=0.1834135703, Z=0.1834135703, AA=0.1834135703, AB=0.1834135703, AC=0.1834135703, AD=0.1834135703, AE=0.1834135703, AF=0.1834135703, AG=0.1834135703, AH=0.1834135703  fmt 0%
[45] E="Average proportion of surviving ITNs that are in good condition in the 2nd year following a distribution" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    I:AH  entered values: I=0.5454226287, J=0.5827903649, K=0.466, L=0.5327724507, M=0.5327724507, N=0.5827903649, O=0.5983015007, P=0.6483788117, Q=0.6483788117, R=0.5827903649, S=0.6025318104, T=0.5813802617, U=0.5827903649, V=0.6483788117, W=0.6483788117, X=0.6483788117, Y=0.6483788117, Z=0.6483788117, AA=0.6483788117, AB=0.6483788117, AC=0.6483788117, AD=0.6483788117, AE=0.6483788117, AF=0.6483788117, AG=0.6483788117, AH=0.6483788117  fmt 0%
[46] E="Average proportion of surviving ITNs that are severely damaged in the 3rd year following a distribution" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    I:AH  entered values: I=0.522099245, J=0.4879970624, K=0.746, L=0.5758297812, M=0.5758297812, N=0.4879970624, O=0.4771825783, P=0.3391172812, Q=0.3391172812, R=0.4879970624, S=0.450599245, T=0.4771825783, U=0.4879970624, V=0.3391172812, W=0.3391172812, X=0.3391172812, Y=0.3391172812, Z=0.3391172812, AA=0.3391172812, AB=0.3391172812, AC=0.3391172812, AD=0.3391172812, AE=0.3391172812, AF=0.3391172812, AG=0.3391172812, AH=0.3391172812  fmt 0%
[47] E="Average proportion of surviving ITNs that are moderately damaged in the 3rd year following a distribution" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    I:AH  entered values: I=0.1662162518, J=0.17825, K=0.095, L=0.1592973936, M=0.1592973936, N=0.17825, O=0.1818384912, P=0.2387953, Q=0.2387953, R=0.17825, S=0.1910843063, T=0.1818384912, U=0.17825, V=0.2387953, W=0.2386423161, X=0.2386423161, Y=0.2386423161, Z=0.2386423161, AA=0.2386423161, AB=0.2386423161, AC=0.2386423161, AD=0.2386423161, AE=0.2386423161, AF=0.2386423161, AG=0.2386423161, AH=0.2386423161  fmt 0%
[48] E="Average proportion of surviving ITNs that are in good condition in the 3rd year following a distribution" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    I:AH  entered values: I=0.3116845032, J=0.3339257776, K=0.159, L=0.2648728252, M=0.2648728252, N=0.3339257776, O=0.3409789305, P=0.4222404027, Q=0.4222404027, R=0.3339257776, S=0.3583164487, T=0.3409789305, U=0.3339257776, V=0.4222404027, W=0.4222404027, X=0.4222404027, Y=0.4222404027, Z=0.4222404027, AA=0.4222404027, AB=0.4222404027, AC=0.4222404027, AD=0.4222404027, AE=0.4222404027, AF=0.4222404027, AG=0.4222404027, AH=0.4222404027  fmt 0%
[50] C="Effective coverage retained by damaged ITNs"
[51] E="Proportion of physical protective effect retained by severely damaged ITNs" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[52] E="Proportion of physical protective effect retained by moderately damaged ITNs" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[53] E="Proportion of physical protective effect retained by ITNs in good condition" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=0.9  fmt 0%
[54] E="Physical decay rate of CTNs from the Pryce et al. 2018 trials compared to distributed ITNs" [note] | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  =2/3   <- as written in H54  fmt 0%
        values: H=0.6666666667
[56] C="Pyrethroid content lost due to insecticide decay"
[57] E="Proportion of pyrethroid insecticide remaining on CTNs in the 1st year following a distribution" | F="%" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    H  entered values: H=0.6675  fmt 0%
[58] E="Proportion of pyrethroid insecticide remaining on standard nets during the 1st year following a distribution" | F="%" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    H  entered values: H=0.875  fmt 0%
[59] E="Proportion of pyrethroid insecticide remaining on standard nets during the 2nd year following a distribution" | F="%" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    H  entered values: H=0.625  fmt 0%
[60] E="Proportion of pyrethroid insecticide remaining on standard nets during the 3rd year following a distribution" | F="%" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    H  entered values: H=0.4  fmt 0%
[62] C="Net effectiveness in the absence of the physical or chemical component"
[63] E="Proportion of the protective effect of ITNs that would remain in the absence of the chemical content of the net" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=0.3  fmt 0%
[64] E="Proportion of the protective effect of ITNs that would remain in the absence of the physical barrier created by the net" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=0.15  fmt 0%
[66] C="Relationship between insecticide content and effectiveness"
[67] E="Coefficient for x squared" | F="#" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    H  entered values: H=-1
[68] E="Coefficient for x" | F="#" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    H  entered values: H=2
[69] E="Y-intercept" | F="#" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    H  entered values: H=0
[71] A="Insecticide resistance"
[73] C="Resistance to pyrethroid insecticides"
[74] E="Projected mosquito mortality rate in pyrethroid bioassays" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's insecticide resistance analysis (unpublished)"
    I:AH  entered values: I=0.334526, J=0.060716, K=0.30366, L=0.30366, M=0.30366, N=0.220025, O=0.143392, P=0.474206, Q=0.474206, R=0.379368, S=0.220025, T=0.345077, U=0.476942, V=0.474206, W=0.474206, X=0.474206, Y=0.474206, Z=0.474206, AA=0.474206, AB=0.474206, AC=0.474206, AD=0.474206, AE=0.474206, AF=0.474206, AG=0.474206, AH=0.474206  fmt 0%
[75] E="Percentage point decline in insecticide efficacy per percentage point decline in mosquito mortality measured in pyrethroid bioassays" [note] | F="pp" | G="input" | H="-" | AJ="GW guesstimate"
    I:AH  =if(I74<0.2,0.75,if(I74<0.45,0.6,if(I74<0.7,0.45,0.3)))/100   <- as written in I75  fmt 0.00%
        values: I=0.006, J=0.0075, K=0.006, L=0.006, M=0.006, N=0.006, O=0.0075, P=0.0045, Q=0.0045, R=0.006, S=0.006, T=0.006, U=0.0045, V=0.0045, W=0.0045, X=0.0045, Y=0.0045, Z=0.0045, AA=0.0045, AB=0.0045, AC=0.0045, AD=0.0045, AE=0.0045, AF=0.0045, AG=0.0045, AH=0.0045
[77] C="Resistance to pyrethroid insecticides plus a piperonyl-butoxide (PBO) synergist"
[78] E="Projected mosquito mortality rate found in bioassays of pyrethroid plus PBO" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's insecticide resistance analysis (unpublished)"
    I:AH  entered values: I=0.823884, J=0.588386, K=0.810525, L=0.810525, M=0.810525, N=0.766066, O=0.70698, P=0.872036, Q=0.872036, R=0.841244, S=0.766066, T=0.82817, U=0.87283, V=0.872036, W=0.872036, X=0.872036, Y=0.872036, Z=0.872036, AA=0.872036, AB=0.872036, AC=0.872036, AD=0.872036, AE=0.872036, AF=0.872036, AG=0.872036, AH=0.872036  fmt 0%
[79] E="Adjustment for PBO washout in the 1st year following a distribution" | F="%" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GW's analysis of PBO content declines relative to standard ITNs"
    H  entered values: H=0  fmt 0%
[80] E="Adjustment for PBO washout in the 2nd year following a distribution" | F="%" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GW's analysis of PBO content declines relative to standard ITNs"
    H  entered values: H=-0.2  fmt 0%
[81] E="Adjustment for PBO washout in the 3rd year following a distribution" | F="%" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GW's analysis of PBO content declines relative to standard ITNs"
    H  entered values: H=-0.4  fmt 0%
[83] C="Proportion of net effectiveness lost due to insecticide resistance for chlorfenapyr nets"
[84] E="Insecticide resistance adjustment for chlorfenapyr nets in the 1st year following a distribution" | F="%" | G="input" | I="-" | K:AH="-" | AJ="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[85] E="Insecticide resistance adjustment for chlorfenapyr nets in the 2nd year following a distribution" | F="%" | G="input" | I="-" | K:AH="-" | AJ="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[86] E="Insecticide resistance adjustment for chlorfenapyr nets in the 3rd year following a distribution" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[88] C="Breakdown of nets purchased" [note]
[89] E="Expected proportion of PBO nets purchased for distributions" | F="%" | G="input" | H="-" | AJ="GW guesstimate"
    I:AH  entered values: I=0.42, J=0, K=0.1, L=1, M=1, N=0, O=0.79, P=1, Q=0.24, R=0.19, S=0.5, T=1, U=1, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0  fmt 0%
[90] E="Expected proportion of chlorfenapyr nets purchased for distributions" | F="%" | G="input" | H="-" | AJ="GW guesstimate"
    I:AH  entered values: I=0.58, J=1, K=0.9, L=0, M=0, N=1, O=0.21, P=0, Q=0.76, R=0, S=0, T=0, U=0, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1  fmt 0%
[91] E="Expected proportion of other Dual AI nets purchased for distributions" | F="%" | G="input" | H="-" | AJ="GW guesstimate"
    I:AH  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0  fmt 0%
[92] E="Expected proportion of standard ITNs purchased for distributions" | F="%" | G="input" | H="-" | AJ="GW guesstimate"
    I,K:M,O:T  =1-SUM(I89:I91)   <- as written in I92  fmt 0%
        values: I=0, K=0, L=0, M=0, O=0, P=0, Q=0, R=0.81, S=0.5, T=0
    J,N,U:AH  entered values: J=0, N=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0  fmt 0%
[94] A="Coverage"
[96] C="Net coverage in the Pryce et al. 2018 trials"
[97] E="Proportion of people sleeping under CTNs in the control groups of the trials from the Pryce et al. 2018 meta-analysis" [note] | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=0.05  fmt 0%
[98] E="Proportion of people sleeping under CTNs in the treatment groups of the trials from the Pryce et al. 2018 meta-analysis" | F="%" | G="input" | I:AH="-" | AJ="GW analysis" | AK="Updated GiveWell summary of ITN RCTs"
    H  entered values: H=0.71894  fmt 0%
[100] C="ITNs lost to attrition" [note]
[101] E="Percentage of nets remaining in use one year after the CTN distributions in trials from the Pryce et al. 2018 meta-analysis" [note] | F="%" | G="input" | I:AH="-"
    H  entered values: H=1  fmt 0%
[102] E="Average proportion of distributed ITNs remaining in use during the 1st year after an ITN distribution" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    I:J,L:AH  entered values: I=0.8567165176, J=0.8680376144, L=0.8941858031, M=0.8941858031, N=0.8680376144, O=0.8630693633, P=0.8831102534, Q=0.8831102534, R=0.8680376144, S=0.8713769307, T=0.8640467241, U=0.8680376144, V=0.8831102534, W=0.8831102534, X=0.8831102534, Y=0.8831102534, Z=0.8831102534, AA=0.8831102534, AB=0.8831102534, AC=0.8831102534, AD=0.8831102534, AE=0.8831102534, AF=0.8831102534, AG=0.8831102534, AH=0.8831102534  fmt 0%
    K  entered values: K=0.8998462603  fmt 0.0%
[103] E="Average proportion of distributed ITNs remaining in use during the 2nd year after an ITN distribution" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    I:J,L:AH  entered values: I=0.7011394415, J=0.7150553857, L=0.6771532179, M=0.6771532179, N=0.7150553857, O=0.7060921793, P=0.7821520528, Q=0.7821520528, R=0.7150553857, S=0.7255223751, T=0.7205797428, U=0.7150553857, V=0.7821520528, W=0.7821520528, X=0.7821520528, Y=0.7821520528, Z=0.7821520528, AA=0.7821520528, AB=0.7821520528, AC=0.7821520528, AD=0.7821520528, AE=0.7821520528, AF=0.7821520528, AG=0.7821520528, AH=0.7821520528  fmt 0%
    K  entered values: K=0.6728343405  fmt 0.0%
[104] E="Average proportion of distributed ITNs remaining in use during the 3rd year after an ITN distribution" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of ITN durability and retention (unpublished)"
    I:J,L:AH  entered values: I=0.5623015013, J=0.5778753664, L=0.502251753, M=0.502251753, N=0.5778753664, O=0.5651454948, P=0.6793240985, Q=0.6793240985, R=0.5778753664, S=0.5956010376, T=0.5939130713, U=0.5778753664, V=0.6793240985, W=0.6793240985, X=0.6793240985, Y=0.6793240985, Z=0.6793240985, AA=0.6793240985, AB=0.6793240985, AC=0.6793240985, AD=0.6793240985, AE=0.6793240985, AF=0.6793240985, AG=0.6793240985, AH=0.6793240985  fmt 0%
    K  entered values: K=0.4730845679  fmt 0.0%
[106] C="ITN coverage in the counterfactual"
[107] E="Proportion of infants in targeted areas whose mothers received an ITN at an ANC visit" | F="%" | G="input" | H:I="-" | P:U="-" | AJ="GW analysis" | AK="GW's analysis of routine ITN coverage"
    J:O,V:AH  entered values: J=0.67, K=0.53093, L=0.53093, M=0.53093, N=0.83331, O=0.53093, V=0.28, W=0.6304, X=0.34176, Y=0.28, Z=0.57152, AA=0.59648, AB=0.62208, AC=0.09, AD=0.60032, AE=0.07, AF=0.62144, AG=0.54528, AH=0.5696  fmt 0%
[108] E="Proportion of infants in targeted areas who receive an ITN at an EPI visit" | F="%" | G="input" | H:I="-" | P:U="-" | AJ="GW analysis" | AK="GW's analysis of routine ITN coverage"
    J:O,V:AH  entered values: J=0.47, K=0.35401, L=0.35401, M=0.35401, N=0.6424, O=0.35401, V=0.38, W=0.3822, X=0.3822, Y=0.2, Z=0.3822, AA=0.3822, AB=0.3822, AC=0.09, AD=0.3822, AE=0.04, AF=0.3822, AG=0.3822, AH=0.3822  fmt 0%
[109] E="Assumed correlation between ITN coverage from ANC visits and EPI visits" [note] | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[110] E="Adjustment for proportion of infants with access to routine ITNs, relative to DRC" | F="%" | G="input" | H="-"
    I:U  entered values: I=-0.15, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=-0.15, R=0, S=0, T=0, U=0.2  fmt 0%
[111] E="Adjustment for differences in effective coverage provided by ITNs from routine channels compared to ITNs from mass distributions" [note] | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=0  fmt 0%
[112] E="Adjustment for differences in effective coverage provided by ITNs from sources other than routine channels compared to ITNs from mass distributions" [note] | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=0  fmt 0%
[113] E="Proportion of children under age 5 who are in the age cohort that could have access to ITNs from routine channels in the 3-year period following a distribution" [note] | F="%" | G="input" | H="-%" | AJ="GW guesstimate"
    I:AH  entered values: I=0.55, J=0.62, K=0.55, L=0.55, M=0.55, N=0.7716, O=0.55, P=0.55, Q=0.55, R=0.55, S=0.55, T=0.55, U=0.55, V=0.62, W=0.55, X=0.55, Y=0.62, Z=0.55, AA=0.55, AB=0.55, AC=0.62, AD=0.55, AE=0.62, AF=0.55, AG=0.55, AH=0.55  fmt 0%
[114] E="Proportion of people under age 5 who would sleep under ITNs from sources other than routine channels in the absence of a distribution" [note] | F="%" | G="input" | H:I="-" | P:U="-" | AJ="GW guesstimate"
    J:O,V:AH  entered values: J=0.0454, K=0.1, L=0.1, M=0.1, N=0.0899, O=0.05, V=0.116, W=0.066772, X=0.069773, Y=0.318, Z=0.035543, AA=0.031354, AB=0.045069, AC=0.28, AD=0.027879, AE=0.2, AF=0.06068, AG=0.070283, AH=0.047188  fmt 0%
[115] E="Adjustment for proportion of people under age 5 with access to ITNs from other sources, relative to DRC" | F="%" | G="input" | H="-" | P="-" | R:T="-" | AJ="GW guesstimate"
    I:O,Q,U  entered values: I=0.3, J=0, K=0, L=0, M=0, N=0, O=0, Q=-0.5, U=-0.3  fmt 0%
[116] E="Adjustment for funding gaps for routine ITN distribution" | F="%" | G="input" | H:U="-" | AJ="GW analysis" | AK="GW's analysis of routine ITN coverage"
    V:AH  entered values: V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0  fmt 0%
[118] A="Malaria mortality"
[120] C="Population estimates"
[121] E="Population age 1-5 months" | F="#" | G="input" | H="-" | P:Q="-" | V:AH="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)"
    I,K:O,R:U  =SUM(FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$C$4:$C$1992=I$2,'GBD estimates'!$E$4:$E$1992="1-5 months"))   <- Google-only formula recovered from the export wrapper, as in I121; the stored result is all the export keeps  fmt #,##0
        values: I=348179.8928, K=1289532.68, L=1289532.68, M=1289532.68, N=400679.2934, O=202721.3191, R=153356.4554, S=100441.3988, T=650512.7709, U=250468.0602
    J  entered values: J=460639  fmt #,##0
[122] E="Population age 6-11 months" | F="#" | G="input" | H="-" | P:Q="-" | V:AH="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)"
    I,K:O,R:U  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$C$4:$C$1992=I$2,'GBD estimates'!$E$4:$E$1992="6-11 months")   <- Google-only formula recovered from the export wrapper, as in I122; the stored result is all the export keeps  fmt #,##0
        values: I=394608.2, K=1493352.94, L=1493352.94, M=1493352.94, N=466965.2368, O=233068.6589, R=173928.3589, S=117273.9087, T=754689.6702, U=292466.3823
    J  entered values: J=528819  fmt #,##0
[123] E="Population under age 5" | F="#" | G="input" | H="-" | P:Q="-" | V:AH="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)"
    I,K:O,R:U  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$C$4:$C$1992=I$2,'GBD estimates'!$E$4:$E$1992="<5 years")   <- Google-only formula recovered from the export wrapper, as in I123; the stored result is all the export keeps  fmt #,##0
        values: I=3635515.155, K=14606227.34, L=14606227.34, M=14606227.34, N=4640134.604, O=2250476.014, R=1562333.959, S=1172509.557, T=7317718.23, U=2925037.659
    J  entered values: J=4970275  fmt #,##0
[124] E="Population under age 1" | F="#" | G="input" | H="-" | P:Q="-" | V:AH="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)"
    I,K:O,R:U  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$C$4:$C$1992=I$2,'GBD estimates'!$E$4:$E$1992="<1 year")   <- Google-only formula recovered from the export wrapper, as in I124; the stored result is all the export keeps  fmt #,##0
        values: I=807490.1309, K=3018667.5, L=3018667.5, M=3018667.5, N=940668.212, O=473098.3641, R=355855.6909, S=235998.2267, T=1524054.291, U=588502.3523
    J  entered values: J=1074191  fmt #,##0
[125] AJ="GBD 2023 (DRC); GBD 2021 (rest)"
[126] C="Baseline malaria mortality for people under age 5" | AJ="GBD 2023 (DRC); GBD 2021 (rest)"
[127] E="Annual malaria mortalities among 1-5-month-olds" | F="#" | G="input" | H="-" | P:Q="-" | V:AH="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)"
    I,K:O,R:U  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$M$4:$M$2145=I$2,'GBD estimates'!$O$4:$O$2145="1-5 months")   <- Google-only formula recovered from the export wrapper, as in I127; the stored result is all the export keeps  fmt #,##0
        values: I=650.3517367, K=10650.16, L=10650.16, M=10650.16, N=1047.472994, O=1349.261615, R=1237.543817, S=265.0778583, T=6513.85671, U=450.1029591
    J  entered values: J=2574  fmt #,##0
[128] E="Annual malaria mortalities among 6-11-month-olds" | F="#" | G="input" | H="-" | P:Q="-" | V:AH="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)"
    I,K:O,R:U  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$M$4:$M$2145=I$2,'GBD estimates'!$O$4:$O$2145="6-11 months")   <- Google-only formula recovered from the export wrapper, as in I128; the stored result is all the export keeps  fmt #,##0
        values: I=978.1746059, K=15293.35, L=15293.35, M=15293.35, N=1357.031388, O=1907.276627, R=1414.655933, S=426.2000588, T=8128.453763, U=733.0507259
    J  entered values: J=3065  fmt #,##0
[129] E="Annual malaria mortalities among people under age 5" | F="#" | G="input" | H="-" | P:Q="-" | V:AH="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)"
    I,K:O,R:U  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$M$4:$M$2145=I$2,'GBD estimates'!$O$4:$O$2145="<5 years")   <- Google-only formula recovered from the export wrapper, as in I129; the stored result is all the export keeps  fmt #,##0
        values: I=5530.913131, K=60666.62, L=60666.62, M=60666.62, N=7314.956735, O=8827.404592, R=5489.937084, S=2278.182123, T=33276.60431, U=3223.687175
    J  entered values: J=13760  fmt #,##0
[130] E="Annual malaria mortalities among people under age 1" | F="#" | G="input" | H="-" | P:Q="-" | V:AH="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)"
    I,K:O,R:U  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$M$4:$M$2145=I$2,'GBD estimates'!$O$4:$O$2145="<1 year")   <- Google-only formula recovered from the export wrapper, as in I130; the stored result is all the export keeps  fmt #,##0
        values: I=1860.809084, K=28251.44, L=28251.44, M=28251.44, N=2788.053574, O=3838.034164, R=3056.621134, S=787.5353792, T=16709.06993, U=1399.70808
    J  entered values: J=6297  fmt #,##0
[131] E="Annual malaria mortality rate among 1-59-month-olds (Nigerian states)" | F="%" | G="input" | H:O="-" | R:U="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)" | AK="GW's subnational counterfactual mortality calculations"
    P:Q,V:AH  entered values: P=0.0036724, Q=0.0031619, V=0.0043, W=0.0028, X=0.0028, Y=0.0031, Z=0.0032, AA=0.0042, AB=0.0029, AC=0.0032, AD=0.0041, AE=0.0027, AF=0.0026, AG=0.0033, AH=0.005  fmt 0.00%
[132] E="Adjustment for differences between all-cause mortality estimates for people under age 5 in GBD and other sources" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW analysis of all-cause under-5 mortality (unpublished)"
    I,K:AH  entered values: I=-0.02439, K=0.231226, L=0.31415, M=0.31415, N=-0.0513, O=0.06828, P=0, Q=0.067341, R=0, S=0, T=0, U=0.1206, V=0.08295, W=0.10615, X=-0.19855, Y=0.25548, Z=-0.14894, AA=0.00843, AB=0.1465, AC=-0.06711, AD=0.25025, AE=0.38902, AF=-0.19452, AG=-0.02181, AH=-0.14897  fmt 0%
    J  entered values: J=0.006685768863  fmt 0.000%
[133] E="Adjustment for differences between the estimated share of deaths among people under age 5 that are caused by malaria in GBD and other sources" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of share of deaths caused by malaria (unpublished)"
    I:AH  entered values: I=0.75998, J=-0.04314, K=-0.07614, L=-0.16079, M=-0.16079, N=-0.28396, O=-0.05621, P=0, Q=0.09, R=0, S=0, T=0, U=-0.10936, V=0.05474, W=0.05474, X=0.05474, Y=0.05474, Z=0.05474, AA=0.05474, AB=0.05474, AC=0.05474, AD=0.05474, AE=0.05474, AF=0.05474, AG=0.05474, AH=0.05474  fmt 0%
[134] E="Adjustment for rurality in Ghana campaign" [note]
    N:O  entered values: N=0.2, O=0  fmt 0%
[135] E="Adjustment for malaria mortality in targeted subnational areas" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of subnational malaria burden"
    I:AH  entered values: I=0.0343, J=-0.092, K=-0.21, L=0.2637, M=-0.3384, N=0.07, O=0, P=0, Q=0, R=0, S=0, T=0, U=-0.0756, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0  fmt 0%
[137] C="Adjusting for deaths averted by seasonal malaria chemoprevention (SMC)" [note]
[138] E="Target population of 3-59 month-olds for seasonal malaria chemoprevention programs (SMC)" | F="#" | G="input" | H:N="-" | R="-" | T:X="-" | Z:AB="-" | AD="-" | AF:AH="-" | AJ="GW analysis & Malaria Consortium" | AK="GW's analysis of Nigerian state-level population estimates"
    O:Q,S,Y,AC,AE  entered values: O=1187354, P=6450000, Q=8960943, S=490000, Y=2051770, AC=1107681, AE=384155  fmt #,##0
[139] E="Total population age 1-59-months (Nigerian states)" | F="#" | G="input" | H:O="-" | R:X="-" | Z:AB="-" | AD="-" | AF:AH="-" | AJ="GBD 2021" | AK="GW's subnational counterfactual mortality calculations"
    P:Q,Y,AC,AE  entered values: P=17313778, Q=10853571, Y=857054.8368, AC=1012923.763, AE=381222.1366  fmt #,##0
[140] E="Proportion of total population age 1-59 months living in areas where SMC is implemented" | F="%" | G="input" | H:Q="-" | S:AH="-" | AJ="GW guesstimate"
    R  entered values: R=0.3  fmt 0%
[141] E="Probability that available bed nets would be targeted across the country evenly in the absence of grantee support" | F="%" | G="input" | H:I="-" | K:R="-" | T:AH="-" | AJ="GW guesstimate"
    S  entered values: S=0.7  fmt 0%
[142] E="Probability that available bed nets would be targeted at non-SMC areas in the absence of grantee support" | F="%" | G="input" | H:I="-" | K:R="-" | T:AH="-" | AJ="GW guesstimate"
    S  entered values: S=0.3  fmt 0%
[143] E="Malaria-attributable deaths averted by SMC per year among 1-59-month-olds living in areas where SMC is implemented" [note] | F="per 1k" | G="input" | H="-" | AJ="GW analysis" [note]
    I,K:AH  entered values: I=1.5615, K=0, L=0, M=0, N=0, O=2.3, P=1.57538, Q=1.904, R=1.44814, S=1.15931, T=0, U=0, V=0, W=0, X=0, Y=2.3, Z=0, AA=0, AB=0, AC=1.3, AD=0, AE=2.1, AF=0, AG=0, AH=0  fmt 0.0
    J  entered values: J=1.221251492  fmt #,##0.0
[144] E="Proportion of deaths averted by SMC that are already captured by GBD mortality estimates" | F="%" | G="input" | I:AH="-" | AJ="GW analysis" [note]
    H  entered values: H=0.75  fmt 0%
[146] C="Baseline malaria mortality for people age 5 and older"
[147] E="Malaria deaths among people under age 5 per year according to GBD" [note] | F="#" | G="input" | H="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)" | AK="GW's subnational counterfactual mortality calculations"
    I,K:O,R:U  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$M$4:$M$2145=I$2,'GBD estimates'!$O$4:$O$2145="<5 years")   <- Google-only formula recovered from the export wrapper, as in I147; the stored result is all the export keeps  fmt #,##0
        values: I=5530.913131, K=60666.62, L=60666.62, M=60666.62, N=7314.956735, O=8827.404592, R=5489.937084, S=2278.182123, T=33276.60431, U=3223.687175
    J,P:Q,V:AH  entered values: J=13760, P=66102.3, Q=35706.2, V=3634.460948, W=2554.891137, X=276.2287377, Y=2476.100258, Z=1565.604419, AA=936.0201636, AB=1755.669988, AC=3373.566995, AD=6733.634097, AE=1060.868486, AF=1659.333075, AG=1652.918387, AH=2178.390498  fmt #,##0
[148] E="Total malaria deaths per year across all age groups according to GBD" [note] | F="#" | G="input" | H="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)" | AK="GW's subnational counterfactual mortality calculations"
    I,K:O,R:U  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$M$4:$M$2145=I$2,'GBD estimates'!$O$4:$O$2145="All ages")   <- Google-only formula recovered from the export wrapper, as in I148; the stored result is all the export keeps  fmt #,##0
        values: I=8798.15584, K=74976.99, L=74976.99, M=74976.99, N=15733.63782, O=12582.80609, R=7457.541571, S=5776.359003, T=45361.02134, U=6521.253983
    J,P:Q,V:AH  entered values: J=27317, P=107424.47, Q=63075.53, V=6380.469856, W=5566.54024, X=492.6056365, Y=3875.191713, Z=3235.416458, AA=1773.231258, AB=3797.686291, AC=6718.356525, AD=14328.91246, AE=2452.487762, AF=3996.650206, AG=3163.215201, AH=4350.277117  fmt #,##0
[149] E="Global malaria deaths among people age 5 and older per malaria death among people under age 5 according to GBD 2023" | F="#" | G="input" | I:AH="-" | AJ="GBD 2023"
    H  entered values: H=0.63958  fmt #,##0.00
[150] E="Global malaria deaths among people age 5 and older per malaria death among people under age 5 according to WHO" | F="#" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GW's analysis of subnational mortality adjustments for Nigeria (unpublished)"
    H  entered values: H=0.3157894737  fmt #,##0.00
[151] E="Weight placed on GBD 2023's location-specific estimates of malaria mortality for people age 5 and older" | F="%" | G="input" | I:O="-" | R:U="-" | AJ="GW guesstimate"
    H,P,V:AH  entered values: H=0.5, P=1, V=0.5, W=0.5, X=0.5, Y=0.5, Z=0.5, AA=0.5, AB=0.5, AC=0.5, AD=0.5, AE=0.5, AF=0.5, AG=0.5, AH=0.5  fmt 0%
    Q  EMPTY (no value, no formula)
[152] E="Weight placed on GBD 2023's global estimates of malaria mortality for people age 5 and older" | F="%" | G="input" | I:O="-" | R:U="-" | AJ="GW guesstimate"
    H,P,V:AH  entered values: H=0.25, P=0, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25  fmt 0%
    Q  EMPTY (no value, no formula)
[153] E="Weight placed on WHO's estimates of malaria mortality for people age 5 and older" | F="%" | G="input" | I:O="-" | R:U="-" | AJ="GW guesstimate"
    H,P,V:AH  entered values: H=0.25, P=0, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25  fmt 0%
    Q  EMPTY (no value, no formula)
[155] A="Outcomes"
[157] C="Mortality reduction among people under age 5"
[158] E="Reduction in malaria incidence for children under age 5 receiving nets found in the Pryce et al. 2018 meta-analysis" [note] | F="%" | G="input" | I:AH="-" | AJ="Pryce et al. 2018"
    H  entered values: H=0.45  fmt 0%
[159] E="Internal validity adjustment" [note] | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[160] E="External validity adjustment" [note] | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[161] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note] | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=1  fmt 0%
[162] E="Indirect malaria deaths per direct malaria death" | F="#" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of share of deaths caused by malaria (unpublished)"
    I:N,P:AH  entered values: I=0.75401, J=0.65, K=0.5687, L=0.573562193, M=0.573562193, N=0.68, P=0.63247, Q=0.63857, R=0.75, S=0.75, T=0.75, U=0.73408, V=0.51305, W=0.53133, X=0.63781, Y=0.6326, Z=0.5305, AA=0.51189, AB=0.54884, AC=0.59379, AD=0.48128, AE=0.60157, AF=0.55457, AG=0.51858, AH=0.53329  fmt 0.00
    O  entered values: O=0.63
[163] E="Adjustment for malaria-attributable mortality averted by malaria vaccines" | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of malaria mortality averted by vaccine rollout"
    I:AH  entered values: I=-0.024504, J=-0.108555, K=-0.051488, L=-0.107855, M=-0.107855, N=-0.1, O=-0.07, P=0, Q=-0.107855, R=0, S=0, T=0, U=0, V=-0.029405, W=-0.07, X=-0.11, Y=-0.065106, Z=-0.07, AA=-0.07, AB=-0.07, AC=-0.065106, AD=-0.07, AE=-0.029405, AF=-0.07, AG=-0.07, AH=-0.07  fmt 0%
[164] E="Baseline proportion of people under age 5 represented by GBD burden estimates sleeping under nets" [note] | F="%" | G="input" | H="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)" | AK="Updated net coverage estimates from GBD 2023 (unpublished)"
    I:AH  entered values: I=0.44971, J=0.6350548306, K=0.6475995611, L=0.67518, M=0.67518, N=0.53928, O=0.6, P=0.4632, Q=0.50267, R=0.4257, S=0.6509, T=0.6584, U=0.53928, V=0.21, W=0.15, X=0.28, Y=0.5, Z=0.28, AA=0.21, AB=0.18, AC=0.32, AD=0.15, AE=0.33, AF=0.13, AG=0.32, AH=0.19  fmt 0%
[166] C="Mortality reduction among people age 5 and older"
[167] E="Relative efficacy of ITNs for reducing mortality of people age 5 and older" [note] | F="%" | G="input" | I:U="-" | AG="-" | AJ="GW guesstimate"
    H  entered values: H=1  fmt 0%
[169] C="Malaria incidence among people under age 15"
[170] E="Malaria incidence among people under age 5" | F="per 100k" | G="input" | H="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)" | AK="GW's subnational counterfactual mortality calculations"
    I:J,P:Q,V:AH  entered values: I=22099.69987, J=81456, P=86224.4, Q=80815.34, V=91693, W=66619, X=74316, Y=68970, Z=76803, AA=92254, AB=67632, AC=72808, AD=93639, AE=79021, AF=38700, AG=90712, AH=79056  fmt #,##0
    K:O,R:U  =FILTER('GBD estimates'!$AD$4:$AD$1992,'GBD estimates'!$X$4:$X$1992=K$2,'GBD estimates'!$Z$4:$Z$1992="<5 years")   <- Google-only formula recovered from the export wrapper, as in K170; the stored result is all the export keeps  fmt #,##0
        values: K=83147.28, L=83147.28, M=83147.28, N=40439.04861, O=86789.91307, R=70024.86165, S=63337.56905, T=59212.37644, U=43799.87333
[171] E="Malaria incidence among people age 5 to 14" | F="per 100k" | G="input" | H="-" | AJ="GBD 2023 (DRC); GBD 2021 (rest)" | AK="GW's subnational counterfactual mortality calculations"
    I:J,P:Q,V:AH  entered values: I=22099.69987, J=33602, P=36257.98, Q=34001.63, V=38179, W=29044, X=30774, Y=30319, Z=32471, AA=39200, AB=29309, AC=30408, AD=39112, AE=33286, AF=17508, AG=37787, AH=32540  fmt #,##0
    K:O,R:U  =FILTER('GBD estimates'!$AD$4:$AD$1992,'GBD estimates'!$X$4:$X$1992=K$2,'GBD estimates'!$Z$4:$Z$1992="5-14 years")   <- Google-only formula recovered from the export wrapper, as in K171; the stored result is all the export keeps  fmt #,##0
        values: K=34122.31, L=34122.31, M=34122.31, N=18247.98826, O=36170.21849, R=29369.73005, S=26979.99336, T=25211.34042, U=19439.57051
[172] E="Adjustment for malaria incidence in targeted subnational areas (DRC)" [note] | F="%" | G="input" | H="-" | AJ="GW analysis" | AK="GW's analysis of subnational malaria burden and stratification for DRC 2024-26 distributions"
    I:AH  entered values: I=0, J=-0.09, K=-0.25, L=-0.25, M=-0.25, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0  fmt 0%
[174] C="Long-term income increases for people under age 15"
[175] E="Increase in annual income per malaria case averted among people under age 15" [note] | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate" | AK="GW's analysis of malaria developement effects size"
    H  entered values: H=0.0058088  fmt 0.0%
[176] E="Average number of years between nets being distributed and the beginning of long term benefits" [note] | F="#" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=10
[177] E="Discount rate for future benefits" | F="%" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GW's moral weights and discount rate"
    H  entered values: H=0.04  fmt 0.0%
[178] E="Expected number of years the long-term benefits of receiving nets will last" [note] | F="#" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=40
[179] E="Multiplier for resource sharing within households" [note] | F="#" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GW's analysis on estimating multiplier for benefits experienced by other household members"
    H  entered values: H=2
[181] A="Value of outcomes"
[183] C="Value of outcomes"
[184] E="Value assigned to averting a malaria-attributable death of a person under age 5" | F="UoV" | G="input" | I:AH="-" | AJ="GW value judgment" | AK="GW's moral weights and discount rate"
    H  entered values: H=116.25262  fmt 0
[185] E="Value assigned to averting a malaria-attributable death of a person age 5 or older" | F="UoV" | G="input" | I:AH="-" | AJ="GW value judgment" | AK="GW's moral weights and discount rate"
    H  entered values: H=73.1914  fmt 0
[186] E="Value assigned to doubling consumption for one person for one year" | F="UoV" | G="input" | I:AH="-" | AJ="GW value judgment" | AK="GW's moral weights and discount rate"
    H  entered values: H=1  fmt 0.0
[187] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="input" | I:AH="-" | AJ="GW value judgment" | AK="GW's moral weights and discount rate"
    H  =H186/ln(2)   <- as written in H187  fmt 0.00
        values: H=1.442695041
[189] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[191] C="Cost-effectiveness benchmark"
[192] E="Units of value per dollar spent, benchmark" | F="UoV" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GWs benchmark for evaluating cost effectiveness"
    H  entered values: H=0.00333  fmt 0.000
[194] A="Adjustments"
[196] C="Supplemental grantee-level adjustments" [note]
[197] D="Risk of wastage"
[198] E="Double treatment" [note] | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=0  fmt 0%
[199] E="Ineffective goods" [note] | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=0  fmt 0%
[200] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" [note] | F="%" | G="input" | AJ="GW guesstimate"
    I:T,V:AH  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, V=0, W=0, X=0, Y=-0.15, Z=0, AA=0, AB=0, AC=0, AD=0, AE=-0.15, AF=0, AG=0, AH=0  fmt 0%
    U  entered values: U=0
[201] D="Quality of monitoring and evaluation"
[202] E="Incomplete or unrepresentative monitoring results" [note] | F="%" | G="input" | H="-" | AJ="GW guesstimate"
    I:AH  entered values: I=-0.02, J=-0.02, K=-0.02, L=-0.1, M=-0.1, N=-0.02, O=-0.02, P=-0.02, Q=-0.02, R=-0.02, S=-0.02, T=-0.02, U=-0.02, V=-0.02, W=-0.02, X=-0.02, Y=-0.02, Z=-0.02, AA=-0.02, AB=-0.02, AC=-0.02, AD=-0.02, AE=-0.02, AF=-0.02, AG=-0.02, AH=-0.02  fmt 0%
[203] E="Biased monitoring results" [note] | F="%" | G="input" | H="-" | AJ="GW guesstimate"
    I:AH  entered values: I=-0.02, J=-0.02, K=-0.1, L=-0.15, M=-0.1, N=-0.02, O=-0.02, P=-0.02, Q=-0.02, R=-0.02, S=-0.02, T=-0.02, U=-0.02, V=-0.02, W=-0.02, X=-0.02, Y=-0.02, Z=-0.02, AA=-0.02, AB=-0.02, AC=-0.02, AD=-0.02, AE=-0.02, AF=-0.02, AG=-0.02, AH=-0.02  fmt 0%
[204] D="Confidence in funds being used for intended purpose"
[205] E="Change of priorities" [note] | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=0  fmt 0%
[206] E="Non-funding bottlenecks" [note] | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=0  fmt 0%
[207] E="Within-org fungibility" [note] | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate"
    H  entered values: H=0  fmt 0%
[209] C="Supplemental intervention-level adjustments" [note]
[210] E="Malaria morbidity" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate" | AK="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[211] E="Short-term anemia effects" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate" | AK="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[212] E="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate" | AK="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.02  fmt 0%
[213] E="Prevention of stillbirths" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate" | AK="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[214] E="Investment of income increases" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate" | AK="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.025  fmt 0%
[215] E="Treatment costs averted from prevention" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate" | AK="GW's write-up on treatment costs averted by health-improving interventions"
    H  entered values: H=0.2  fmt 0%
[216] E="Rebound effects / decreased immunity development" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate" | AK="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.04  fmt 0%
[217] E="Subnational adjustments" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate" | AK="GW's supplemental intervention-level adjustments"
    H  entered values: H=0  fmt 0%
[218] E="Marginal funding going to lower priority areas" [note] | F="%" | G="input" | H="-" | AJ="GW guesstimate" | AK="GW's subnational analysis of malaria burden"
    I:AH  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=-0.15, P=-0.05, Q=0, R=-0.15, S=-0.15, T=-0.15, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0  fmt 0%
[219] E="Mosquito insecticide resistance in trials underlying our estimates" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate" | AK="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.05  fmt 0%
[220] E="Differences in mosquito species" | F="%" | G="input" | I:AH="-" | AJ="GW guesstimate" | AK="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.02  fmt 0%
[222] A="Leverage and funging adjustment"
[224] C="Probability of scenarios in the absence of philanthropic funding"
[225] E="Scenario 1: Domestic governments would replace philanthropic costs" [note] | F="%" | G="input" | H="-" | AJ="GW analysis"
    I:AH  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1  fmt 0%
[226] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note] | F="%" | G="input" | H="-" | AJ="GW analysis"
    I:AH  entered values: I=0.25, J=0, K=0.15, L=0.05, M=0.15, N=0.15, O=0, P=0.35, Q=0.2, R=0.15, S=0.6, T=0.4, U=0.25, V=0.03, W=0.03, X=0.03, Y=0.03, Z=0.03, AA=0.03, AB=0.03, AC=0.03, AD=0.03, AE=0.03, AF=0.03, AG=0.03, AH=0.03  fmt 0%
[227] E="Scenario 3: Other upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note] | F="%" | G="input" | H="-" | AJ="GW analysis"
    I:AH  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0  fmt 0%
[229] C="Proportion of the program that would still occur in each scenario"
[230] E="Scenario 1: Domestic governments would replace philanthropic costs" [note] | F="%" | G="input" | I:AH="-" | AJ="GW analysis"
    H  entered values: H=1  fmt 0%
[231] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note] | F="%" | G="input" | I:AH="-" | AJ="GW analysis"
    H  entered values: H=1  fmt 0%
[232] E="Scenario 4: Distributions would go unfunded" [note] | F="%" | G="input" | I:AH="-" | AJ="GW analysis"
    H  entered values: H=0  fmt 0%
[234] C="Counterfactual value of spending from non-philanthropic actors"
[235] E="Counterfactual value per dollar spent by domestic governments on malaria programs" | F="UoV" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.005057  fmt 0.000
[236] E="Counterfactual value per dollar spent by the Global Fund or PMI" [note] | F="UoV" | G="input" | I:AH="-" | AJ="GW analysis" | AK="GW's analysis of the counterfactual value of Global Fund spending"
    H  entered values: H=0.015433  fmt 0.000
```
