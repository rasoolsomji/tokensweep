# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] I="Chad" | J="Côte d'Ivoire" | K:M="DRC" | N:O="Nigeria" | P="Zambia" | Q:AC="Nigeria"
[3] A="Inputs" | F="unit" | G="type" | H="All locations" | L="Ituri" | M="Kasai Oriental" | N="GF states" [note] | O="PMI states" [note] | Q="Abia" | R="Anambra" | S="Bayelsa" | T="Borno" | U="Edo" | V="Ekiti" | W="Enugu" | X="FCT" | Y="Imo" | Z="Kogi" | AA="Lagos" | AB="Ondo" | AC="Rivers" | AE="Source" | AF="GW analysis and discussion"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AC  ='Main CEA'!F239   <- as written in F4
        values: F=xbenchmark, H=-, I=14.52683054, J=15.40929352, K=16.31792191, L=17.46647272, M=13.7276516, N=23.88780109, O=15.23918852, P=8.24394875, Q=19.48647881, R=7.089429813, S=14.57148898, T=18.03925933, U=9.861695031, V=15.12989594, W=9.489055484, X=14.90790508, Y=9.908934222, Z=18.45043611, AA=5.976111583, AB=11.28997602, AC=13.44414222
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" [note] | F="$" | G="input" | I:AC="-" | AE="Arbitrary value"
    H  entered values: H=1000000  fmt "$"#,##0
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee" [note] | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of AMF cost per net [unpublished]" [note]
    I:AC  entered values: I=0.957403, J=0.956397, K=0.944143, L=0.944143, M=0.944143, N=0.9613383, O=0.962933, P=0.95396, Q=0.958677, R=0.962056, S=0.957101, T=0.959273, U=0.957101, V=0.957101, W=0.957101, X=0.95754, Y=0.957101, Z=0.957205, AA=0.962523, AB=0.957101, AC=0.957101  fmt 0%
[12] E="Percentage of total costs covered by other philanthropic actors" [note] | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of AMF cost per net [unpublished]" [note]
    I:AC  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0  fmt 0%
[13] E="Percentage of total costs covered by domestic governments" [note] | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of AMF cost per net [unpublished]" [note]
    I:O,Q:AC  entered values: I=0.042597, J=0.043603, K=0.0560289, L=0.0560289, M=0.0560289, N=0.0386617, O=0.0386617, Q=0.041323, R=0.037944, S=0.042899, T=0.040727, U=0.042899, V=0.042899, W=0.042899, X=0.04246, Y=0.042899, Z=0.042795, AA=0.037477, AB=0.042899, AC=0.042899  fmt 0%
    P  =100%-P11   <- as written in P13  fmt 0%
        values: P=0.04604
[15] C="Cost per net"
[16] E="Total cost per insecticide-treated net (ITN) distributed" [note] | F="$" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of AMF cost per net [unpublished]" [note]
    I:AC  entered values: I=4.89, J=4.79932, K=4.95, L=4.85, M=4.44, N=4.34117, O=4.82, P=3.85, Q=4.84, R=5.27, S=4.18, T=4.91, U=4.18, V=4.18, W=4.18, X=4.71, Y=4.18, Z=4.67, AA=5.34, AB=4.91, AC=4.18  fmt "$"#,##0.00
[18] A="Outputs"
[20] C="Target population"
[21] E="People in the population per ITN distributed" [note] | F="#" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=1.8
[23] C="ITN usage"
[24] E="Proportion of distributed ITNs that are used" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of ITN usage following mass campaigns [unpublished]"
    I:AC  entered values: I=0.68011, J=0.645514, K=0.75403, L=0.62, M=0.75403, N=0.72508, O=0.72508, P=0.7, Q=0.6018, R=0.4737, S=0.7564, T=0.8273, U=0.4538, V=0.5391, W=0.4584, X=0.7485, Y=0.2807, Z=0.7289, AA=0.576, AB=0.5384, AC=0.5676  fmt 0%
[25] E="People sleeping under each used ITN" | F="#" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of ITN usage following mass campaigns [unpublished]"
    I:AC  entered values: I=1.738, J=1.88525, K=1.8492, L=1.81, M=1.8492, N=1.7129, O=1.7129, P=1.77, Q=1.7129, R=1.7129, S=1.7129, T=1.7129, U=1.7129, V=1.7129, W=1.7129, X=1.7129, Y=1.7129, Z=1.7129, AA=1.7129, AB=1.7129, AC=1.7129  fmt #,##0.00
[26] E="Adjustment for higher ITN use among people under age 5" | F="%" | G="input" | H="-%" | AE="GW analysis" | AF="GW's analysis of ITN usage following mass campaigns [unpublished]"
    I:AC  entered values: I=0.12381, J=0.125503, K=0.12381, L=0.12381, M=0.12381, N=0.12381, O=0.12381, P=0.12381, Q=0.12381, R=0.12381, S=0.12381, T=0.12381, U=0.12381, V=0.12381, W=0.12381, X=0.12381, Y=0.12381, Z=0.12381, AA=0.12381, AB=0.12381, AC=0.12381  fmt 0%
[28] C="Age distribution of population"
[29] E="Total population" | F="#" | G="input" | H="-" | AE="GBD 2023"
    I:M,P  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$D$4:$D$1992=I$2,'GBD estimates'!$E$4:$E$1992="All Ages")   <- Google-only formula recovered from the export wrapper, as in I29; the stored result is all the export keeps  fmt #,##0
        values: I=19287347.33, J=33836061.83, K=94250310.8, L=94250310.8, M=94250310.8, P=20949918.4
    N:O,Q:AC  entered values: N=107233073, O=71474961, Q=5414750, R=7506871, S=729838, T=4613820, U=3861890, V=1692628, W=5224428, X=8034359, Y=12623922, Z=3011449, AA=5598175, AB=3884494, AC=3928741  fmt #,##0
[30] E="Population under age 5" | F="#" | G="input" | H="-" | AE="GBD 2023"
    I:M,P  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$D$4:$D$1992=I$2,'GBD estimates'!$E$4:$E$1992="<5 years")   <- Google-only formula recovered from the export wrapper, as in I30; the stored result is all the export keeps  fmt #,##0
        values: I=3996775.92, J=4970274.94, K=14606227.34, L=14606227.34, M=14606227.34, P=3229105.56
    N:O,Q:AC  entered values: N=18931771, O=11498856, Q=706040, R=877928, S=96707, T=857055, U=481105, V=215112, W=591204, X=1012924, Y=1606419, Z=381222, AA=607067, AB=487136, AC=431954  fmt #,##0
[31] E="Population age 5-14" | F="#" | G="input" | H="-" | AE="GBD 2023"
    I:M,P  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$D$4:$D$1992=I$2,'GBD estimates'!$E$4:$E$1992="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I31; the stored result is all the export keeps  fmt #,##0
        values: I=5865073.64, J=8202821.68, K=25596507.3, L=25596507.3, M=25596507.3, P=5961078.94
    N:O,Q:AC  entered values: N=30997641, O=19899387, Q=1375589, R=1889964, S=183821, T=1568098, U=873743, V=398408, W=1351272, X=1939847, Y=3185924, Z=764359, AA=1290540, AB=945810, AC=911227  fmt #,##0
[33] C="Effective net coverage"
[34] E="Adjustment for ITNs from routine channels disproportionally covering very young children" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of age skew in routine ITN coverage [unpublished]"
    I:J,L:AC  entered values: I=-0.099322, J=-0.15, L=-0.205166, M=-0.205166, N=0, O=-0.144614, P=-0.204316, Q=-0.1, R=-0.22854, S=-0.15413, T=-0.1, U=-0.20925, V=-0.21595, W=-0.22424, X=-0.05, Y=-0.21678, Z=-0.05, AA=-0.22537, AB=-0.20408, AC=-0.20948  fmt 0%
    K  entered values: K=-0.2076579462  fmt 0.00%
[35] E="Adjustment for the effect of the grant being to speed up campaigns" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's CEA of ITN distributions"
    I:P  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=-0.3366667, P=0  fmt 0%
[37] A="Durability"
[39] C="Physical durability of ITNs" [note]
[40] E="Average proportion of surviving ITNs that are severely damaged in the 1st year following a distribution" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    I:AC  entered values: I=0.07090806877, J=0.02960350528, K=0.041, L=0.03356425264, M=0.03356425264, N=0.01702675264, O=0.01702675264, P=0.02960350528, Q=0.01702675264, R=0.01702675264, S=0.01702675264, T=0.01702675264, U=0.01702675264, V=0.01702675264, W=0.01702675264, X=0.01702675264, Y=0.01702675264, Z=0.01702675264, AA=0.01702675264, AB=0.01702675264, AC=0.01702675264  fmt 0%
[41] E="Average proportion of surviving ITNs that are moderately damaged in the 1st year following a distribution" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    I:AC  entered values: I=0.07087210509, J=0.074047, K=0.073, L=0.07402462657, M=0.07402462657, N=0.067519, O=0.067519, P=0.074047, Q=0.067519, R=0.06753871808, S=0.06753871808, T=0.06753871808, U=0.06753871808, V=0.06753871808, W=0.06753871808, X=0.06753871808, Y=0.06753871808, Z=0.06753871808, AA=0.06753871808, AB=0.06753871808, AC=0.06753871808  fmt 0%
[42] E="Average proportion of surviving ITNs that are in good condition in the 1st year following a distribution" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    I:AC  entered values: I=0.8582198261, J=0.8963736343, K=0.886, L=0.8924111208, M=0.8924111208, N=0.9154345293, O=0.9154345293, P=0.8963736343, Q=0.9154345293, R=0.9154345293, S=0.9154345293, T=0.9154345293, U=0.9154345293, V=0.9154345293, W=0.9154345293, X=0.9154345293, Y=0.9154345293, Z=0.9154345293, AA=0.9154345293, AB=0.9154345293, AC=0.9154345293  fmt 0%
[43] E="Average proportion of surviving ITNs that are severely damaged in the 2nd year following a distribution" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    I:AC  entered values: I=0.2908735693, J=0.242290236, K=0.388, L=0.295745118, M=0.295745118, N=0.168207618, O=0.168207618, P=0.242290236, Q=0.168207618, R=0.168207618, S=0.168207618, T=0.168207618, U=0.168207618, V=0.168207618, W=0.168207618, X=0.168207618, Y=0.168207618, Z=0.168207618, AA=0.168207618, AB=0.168207618, AC=0.168207618  fmt 0%
[44] E="Average proportion of surviving ITNs that are moderately damaged in the 2nd year following a distribution" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    I:AC  entered values: I=0.1637038019, J=0.175016, K=0.146, L=0.1714824312, M=0.1714824312, N=0.1834325, O=0.1834325, P=0.175016, Q=0.1834325, R=0.1834135703, S=0.1834135703, T=0.1834135703, U=0.1834135703, V=0.1834135703, W=0.1834135703, X=0.1834135703, Y=0.1834135703, Z=0.1834135703, AA=0.1834135703, AB=0.1834135703, AC=0.1834135703  fmt 0%
[45] E="Average proportion of surviving ITNs that are in good condition in the 2nd year following a distribution" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    I:AC  entered values: I=0.5454226287, J=0.5827903649, K=0.466, L=0.5327724507, M=0.5327724507, N=0.6483788117, O=0.6483788117, P=0.5827903649, Q=0.6483788117, R=0.6483788117, S=0.6483788117, T=0.6483788117, U=0.6483788117, V=0.6483788117, W=0.6483788117, X=0.6483788117, Y=0.6483788117, Z=0.6483788117, AA=0.6483788117, AB=0.6483788117, AC=0.6483788117  fmt 0%
[46] E="Average proportion of surviving ITNs that are severely damaged in the 3rd year following a distribution" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    I:AC  entered values: I=0.522099245, J=0.4879970624, K=0.746, L=0.5758297812, M=0.5758297812, N=0.3391172812, O=0.3391172812, P=0.4879970624, Q=0.3391172812, R=0.3391172812, S=0.3391172812, T=0.3391172812, U=0.3391172812, V=0.3391172812, W=0.3391172812, X=0.3391172812, Y=0.3391172812, Z=0.3391172812, AA=0.3391172812, AB=0.3391172812, AC=0.3391172812  fmt 0%
[47] E="Average proportion of surviving ITNs that are moderately damaged in the 3rd year following a distribution" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    I:AC  entered values: I=0.1662162518, J=0.17825, K=0.095, L=0.1592973936, M=0.1592973936, N=0.2387953, O=0.2387953, P=0.17825, Q=0.2387953, R=0.2386423161, S=0.2386423161, T=0.2386423161, U=0.2386423161, V=0.2386423161, W=0.2386423161, X=0.2386423161, Y=0.2386423161, Z=0.2386423161, AA=0.2386423161, AB=0.2386423161, AC=0.2386423161  fmt 0%
[48] E="Average proportion of surviving ITNs that are in good condition in the 3rd year following a distribution" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    I:AC  entered values: I=0.3116845032, J=0.3339257776, K=0.159, L=0.2648728252, M=0.2648728252, N=0.4222404027, O=0.4222404027, P=0.3339257776, Q=0.4222404027, R=0.4222404027, S=0.4222404027, T=0.4222404027, U=0.4222404027, V=0.4222404027, W=0.4222404027, X=0.4222404027, Y=0.4222404027, Z=0.4222404027, AA=0.4222404027, AB=0.4222404027, AC=0.4222404027  fmt 0%
[50] C="Effective coverage retained by damaged ITNs"
[51] E="Proportion of physical protective effect retained by severely damaged ITNs" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[52] E="Proportion of physical protective effect retained by moderately damaged ITNs" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[53] E="Proportion of physical protective effect retained by ITNs in good condition" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=0.9  fmt 0%
[54] E="Physical decay rate of CTNs from the Pryce et al. 2018 trials compared to distributed ITNs" [note] | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  =2/3   <- as written in H54  fmt 0%
        values: H=0.6666666667
[56] C="Pyrethroid content lost due to insecticide decay"
[57] E="Proportion of pyrethroid insecticide remaining on CTNs in the 1st year following a distribution" | F="%" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    H  entered values: H=0.6675  fmt 0%
[58] E="Proportion of pyrethroid insecticide remaining on standard nets during the 1st year following a distribution" | F="%" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    H  entered values: H=0.875  fmt 0%
[59] E="Proportion of pyrethroid insecticide remaining on standard nets during the 2nd year following a distribution" | F="%" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    H  entered values: H=0.625  fmt 0%
[60] E="Proportion of pyrethroid insecticide remaining on standard nets during the 3rd year following a distribution" | F="%" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    H  entered values: H=0.4  fmt 0%
[62] C="Net effectiveness in the absence of the physical or chemical component"
[63] E="Proportion of the protective effect of ITNs that would remain in the absence of the chemical content of the net" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=0.3  fmt 0%
[64] E="Proportion of the protective effect of ITNs that would remain in the absence of the physical barrier created by the net" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=0.15  fmt 0%
[66] C="Relationship between insecticide content and effectiveness"
[67] E="Coefficient for x squared" | F="#" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    H  entered values: H=-1
[68] E="Coefficient for x" | F="#" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    H  entered values: H=2
[69] E="Y-intercept" | F="#" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    H  entered values: H=0
[71] A="Insecticide resistance"
[73] C="Resistance to pyrethroid insecticides"
[74] E="Projected mosquito mortality rate in pyrethroid bioassays" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's insecticide resistance analysis"
    I:AC  entered values: I=0.334526, J=0.060716, K=0.30366, L=0.30366, M=0.30366, N=0.474206, O=0.474206, P=0.476942, Q=0.474206, R=0.474206, S=0.474206, T=0.474206, U=0.474206, V=0.474206, W=0.474206, X=0.474206, Y=0.474206, Z=0.474206, AA=0.474206, AB=0.474206, AC=0.474206  fmt 0%
[75] E="Percentage point decline in insecticide efficacy per percentage point decline in mosquito mortality measured in pyrethroid bioassays" [note] | F="pp" | G="input" | H="-" | AE="GW guesstimate"
    I:AC  =if(I74<0.2,0.75,if(I74<0.45,0.6,if(I74<0.7,0.45,0.3)))/100   <- as written in I75  fmt 0.00%
        values: I=0.006, J=0.0075, K=0.006, L=0.006, M=0.006, N=0.0045, O=0.0045, P=0.0045, Q=0.0045, R=0.0045, S=0.0045, T=0.0045, U=0.0045, V=0.0045, W=0.0045, X=0.0045, Y=0.0045, Z=0.0045, AA=0.0045, AB=0.0045, AC=0.0045
[77] C="Resistance to pyrethroid insecticides plus a piperonyl-butoxide (PBO) synergist"
[78] E="Projected mosquito mortality rate found in bioassays of pyrethroid plus PBO" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's insecticide resistance analysis"
    I:AC  entered values: I=0.823884, J=0.588386, K=0.810525, L=0.810525, M=0.810525, N=0.872036, O=0.872036, P=0.87283, Q=0.872036, R=0.872036, S=0.872036, T=0.872036, U=0.872036, V=0.872036, W=0.872036, X=0.872036, Y=0.872036, Z=0.872036, AA=0.872036, AB=0.872036, AC=0.872036  fmt 0%
[79] E="Adjustment for PBO washout in the 1st year following a distribution" | F="%" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's analysis of PBO content declines relative to standard ITNs"
    H  entered values: H=0  fmt 0%
[80] E="Adjustment for PBO washout in the 2nd year following a distribution" | F="%" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's analysis of PBO content declines relative to standard ITNs"
    H  entered values: H=-0.2  fmt 0%
[81] E="Adjustment for PBO washout in the 3rd year following a distribution" | F="%" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's analysis of PBO content declines relative to standard ITNs"
    H  entered values: H=-0.4  fmt 0%
[83] C="Proportion of net effectiveness lost due to insecticide resistance for chlorfenapyr nets"
[84] E="Insecticide resistance adjustment for chlorfenapyr nets in the 1st year following a distribution" | F="%" | G="input" | I="-" | K:AC="-" | AE="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[85] E="Insecticide resistance adjustment for chlorfenapyr nets in the 2nd year following a distribution" | F="%" | G="input" | I="-" | K:AC="-" | AE="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[86] E="Insecticide resistance adjustment for chlorfenapyr nets in the 3rd year following a distribution" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[88] C="Breakdown of nets purchased" [note]
[89] E="Expected proportion of PBO nets purchased for distributions" | F="%" | G="input" | H="-" | AE="GW guesstimate"
    I:AC  entered values: I=0.42, J=0, K=0.1, L=1, M=1, N=1, O=0.24, P=1, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0  fmt 0%
[90] E="Expected proportion of chlorfenapyr nets purchased for distributions" | F="%" | G="input" | H="-" | AE="GW guesstimate"
    I:AC  entered values: I=0.58, J=1, K=0.9, L=0, M=0, N=0, O=0.76, P=0, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1  fmt 0%
[91] E="Expected proportion of other Dual AI nets purchased for distributions" | F="%" | G="input" | H="-" | AE="GW guesstimate"
    I:AC  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0  fmt 0%
[92] E="Expected proportion of standard ITNs purchased for distributions" | F="%" | G="input" | H="-" | AE="GW guesstimate"
    I,K:O  =1-SUM(I89:I91)   <- as written in I92  fmt 0%
        values: I=0, K=0, L=0, M=0, N=0, O=0
    J,P:AC  entered values: J=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0  fmt 0%
[94] A="Coverage"
[96] C="Net coverage in the Pryce et al. 2018 trials"
[97] E="Proportion of people sleeping under CTNs in the control groups of the trials from the Pryce et al. 2018 meta-analysis" [note] | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=0.05  fmt 0%
[98] E="Proportion of people sleeping under CTNs in the treatment groups of the trials from the Pryce et al. 2018 meta-analysis" | F="%" | G="input" | I:AC="-" | AE="GW analysis" | AF="Updated GiveWell summary of ITN RCTs"
    H  entered values: H=0.71894  fmt 0%
[100] C="ITNs lost to attrition" [note]
[101] E="Percentage of nets remaining in use one year after the CTN distributions in trials from the Pryce et al. 2018 meta-analysis" [note] | F="%" | G="input" | I:AC="-"
    H  entered values: H=1  fmt 0%
[102] E="Average proportion of distributed ITNs remaining in use during the 1st year after an ITN distribution" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    I:J,L:AC  entered values: I=0.8567165176, J=0.8680376144, L=0.8941858031, M=0.8941858031, N=0.8831102534, O=0.8831102534, P=0.8680376144, Q=0.8831102534, R=0.8831102534, S=0.8831102534, T=0.8831102534, U=0.8831102534, V=0.8831102534, W=0.8831102534, X=0.8831102534, Y=0.8831102534, Z=0.8831102534, AA=0.8831102534, AB=0.8831102534, AC=0.8831102534  fmt 0%
    K  entered values: K=0.8998462603  fmt 0.0%
[103] E="Average proportion of distributed ITNs remaining in use during the 2nd year after an ITN distribution" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    I:J,L:AC  entered values: I=0.7011394415, J=0.7150553857, L=0.6771532179, M=0.6771532179, N=0.7821520528, O=0.7821520528, P=0.7150553857, Q=0.7821520528, R=0.7821520528, S=0.7821520528, T=0.7821520528, U=0.7821520528, V=0.7821520528, W=0.7821520528, X=0.7821520528, Y=0.7821520528, Z=0.7821520528, AA=0.7821520528, AB=0.7821520528, AC=0.7821520528  fmt 0%
    K  entered values: K=0.6728343405  fmt 0.0%
[104] E="Average proportion of distributed ITNs remaining in use during the 3rd year after an ITN distribution" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of ITN durability and retention"
    I:J,L:AC  entered values: I=0.5623015013, J=0.5778753664, L=0.502251753, M=0.502251753, N=0.6793240985, O=0.6793240985, P=0.5778753664, Q=0.6793240985, R=0.6793240985, S=0.6793240985, T=0.6793240985, U=0.6793240985, V=0.6793240985, W=0.6793240985, X=0.6793240985, Y=0.6793240985, Z=0.6793240985, AA=0.6793240985, AB=0.6793240985, AC=0.6793240985  fmt 0%
    K  entered values: K=0.4730845679  fmt 0.0%
[106] C="ITN coverage in the counterfactual"
[107] E="Proportion of infants in targeted areas whose mothers received an ITN at an ANC visit" | F="%" | G="input" | H:I="-" | N:P="-" | AE="GW analysis" | AF="GW's analysis of routine ITN coverage"
    J:M,Q:AC  entered values: J=0.67, K=0.53093, L=0.53093, M=0.53093, Q=0.28, R=0.6304, S=0.34176, T=0.28, U=0.57152, V=0.59648, W=0.62208, X=0.09, Y=0.60032, Z=0.07, AA=0.62144, AB=0.54528, AC=0.5696  fmt 0%
[108] E="Proportion of infants in targeted areas who receive an ITN at an EPI visit" | F="%" | G="input" | H:I="-" | N:P="-" | AE="GW analysis" | AF="GW's analysis of routine ITN coverage"
    J:M,Q:AC  entered values: J=0.47, K=0.35401, L=0.35401, M=0.35401, Q=0.38, R=0.3822, S=0.3822, T=0.2, U=0.3822, V=0.3822, W=0.3822, X=0.09, Y=0.3822, Z=0.04, AA=0.3822, AB=0.3822, AC=0.3822  fmt 0%
[109] E="Assumed correlation between ITN coverage from ANC visits and EPI visits" [note] | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[110] E="Adjustment for proportion of infants with access to routine ITNs, relative to DRC" | F="%" | G="input" | H="-"
    I:P  entered values: I=-0.15, J=0, K=0, L=0, M=0, N=0, O=-0.15, P=0.2  fmt 0%
[111] E="Adjustment for differences in effective coverage provided by ITNs from routine channels compared to ITNs from mass distributions" [note] | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=0  fmt 0%
[112] E="Adjustment for differences in effective coverage provided by ITNs from sources other than routine channels compared to ITNs from mass distributions" [note] | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=0  fmt 0%
[113] E="Proportion of children under age 5 who are in the age cohort that could have access to ITNs from routine channels in the 3-year period following a distribution" [note] | F="%" | G="input" | H="-%" | AE="GW guesstimate"
    I:AC  entered values: I=0.55, J=0.62, K=0.55, L=0.55, M=0.55, N=0.55, O=0.55, P=0.55, Q=0.62, R=0.55, S=0.55, T=0.62, U=0.55, V=0.55, W=0.55, X=0.62, Y=0.55, Z=0.62, AA=0.55, AB=0.55, AC=0.55  fmt 0%
[114] E="Proportion of people under age 5 who would sleep under ITNs from sources other than routine channels in the absence of a distribution" [note] | F="%" | G="input" | H="-" | AE="GW analysis; GW guesstimate" | AF="GW's analysis of routine net parameters [Abia; Borno; FCT; Kogi] [unpublished]"
    I:AC  entered values: I=0.1, J=0.0454, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.116, R=0.066772, S=0.069773, T=0.318, U=0.035543, V=0.031354, W=0.045069, X=0.28, Y=0.027879, Z=0.2, AA=0.06068, AB=0.070283, AC=0.047188  fmt 0%
[115] E="Adjustment for proportion of people under age 5 with access to ITNs from other sources, relative to DRC" | F="%" | G="input" | H="-" | N="-" | AE="GW guesstimate"
    I:M,O:P  entered values: I=0.3, J=0, K=0, L=0, M=0, O=-0.5, P=-0.3  fmt 0%
[116] E="Adjustment for funding gaps for routine ITN distribution" | F="%" | G="input" | H:P="-" | AE="GW analysis" | AF="GW's analysis of routine ITN coverage"
    Q:AC  entered values: Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0  fmt 0%
[118] A="Malaria mortality"
[120] C="Population estimates"
[121] E="Population age 1-5 months" | F="#" | G="input" | H="-" | N:O="-" | Q:AC="-" | AE="GBD 2023"
    I:M,P  =SUM(FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$D$4:$D$1992=I$2,'GBD estimates'!$E$4:$E$1992="1-5 months"))   <- Google-only formula recovered from the export wrapper, as in I121; the stored result is all the export keeps  fmt #,##0
        values: I=380509.25, J=460638.79, K=1289532.68, L=1289532.68, M=1289532.68, P=277072.53
[122] E="Population age 6-11 months" | F="#" | G="input" | H="-" | N:O="-" | Q:AC="-" | AE="GBD 2023"
    I:M,P  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$D$4:$D$1992=I$2,'GBD estimates'!$E$4:$E$1992="6-11 months")   <- Google-only formula recovered from the export wrapper, as in I122; the stored result is all the export keeps  fmt #,##0
        values: I=431450.68, J=528818.87, K=1493352.94, L=1493352.94, M=1493352.94, P=322654.46
[123] E="Population under age 5" | F="#" | G="input" | H="-" | N:O="-" | Q:AC="-" | AE="GBD 2023"
    I:M,P  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$D$4:$D$1992=I$2,'GBD estimates'!$E$4:$E$1992="<5 years")   <- Google-only formula recovered from the export wrapper, as in I123; the stored result is all the export keeps  fmt #,##0
        values: I=3996775.92, J=4970274.94, K=14606227.34, L=14606227.34, M=14606227.34, P=3229105.56
[124] E="Population under age 1" | F="#" | G="input" | H="-" | N:O="-" | Q:AC="-" | AE="GBD 2023"
    I:M,P  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$D$4:$D$1992=I$2,'GBD estimates'!$E$4:$E$1992="<1 year")   <- Google-only formula recovered from the export wrapper, as in I124; the stored result is all the export keeps  fmt #,##0
        values: I=882620.84, J=1074191.36, K=3018667.5, L=3018667.5, M=3018667.5, P=650208.67
[126] C="Baseline malaria mortality for people under age 5"
[127] E="Annual malaria mortalities among 1-5-month-olds" | F="#" | G="input" | H="-" | N:O="-" | Q:AC="-" | AE="GBD 2023"
    I:M,P  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$O$4:$O$2145=I$2,'GBD estimates'!$P$4:$P$2145="1-5 months")   <- Google-only formula recovered from the export wrapper, as in I127; the stored result is all the export keeps  fmt #,##0
        values: I=654.45, J=2573.82, K=10650.16, L=10650.16, M=10650.16, P=466.56
[128] E="Annual malaria mortalities among 6-11-month-olds" | F="#" | G="input" | H="-" | N:O="-" | Q:AC="-" | AE="GBD 2023"
    I:M,P  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$O$4:$O$2145=I$2,'GBD estimates'!$P$4:$P$2145="6-11 months")   <- Google-only formula recovered from the export wrapper, as in I128; the stored result is all the export keeps  fmt #,##0
        values: I=964.42, J=3065.2, K=15293.35, L=15293.35, M=15293.35, P=790.2
[129] E="Annual malaria mortalities among people under age 5" | F="#" | G="input" | H="-" | N:O="-" | Q:AC="-" | AE="GBD 2023"
    I:M,P  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$O$4:$O$2145=I$2,'GBD estimates'!$P$4:$P$2145="<5 years")   <- Google-only formula recovered from the export wrapper, as in I129; the stored result is all the export keeps  fmt #,##0
        values: I=4838.38, J=13760.45, K=60666.62, L=60666.62, M=60666.62, P=3440.18
[130] E="Annual malaria mortalities among people under age 1" | F="#" | G="input" | H="-" | N:O="-" | Q:AC="-" | AE="GBD 2023"
    I:M,P  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$O$4:$O$2145=I$2,'GBD estimates'!$P$4:$P$2145="<1 year")   <- Google-only formula recovered from the export wrapper, as in I130; the stored result is all the export keeps  fmt #,##0
        values: I=1878.83, J=6297.28, K=28251.44, L=28251.44, M=28251.44, P=1488.9
[131] E="Annual malaria mortality rate among 1-59-month-olds (Nigerian states)" | F="%" | G="input" | H:M="-" | P="-" | AE="GBD 2023" | AF="GW's subnational counterfactual mortality calculations [unpublished]"
    N:O,Q:AC  entered values: N=0.0031444, O=0.0031757, Q=0.0051, R=0.0028, S=0.0028, T=0.0028, U=0.0032, V=0.0042, W=0.0029, X=0.0032, Y=0.0041, Z=0.0027, AA=0.0026, AB=0.0033, AC=0.005  fmt 0.00%
[132] E="Adjustment for differences between all-cause mortality estimates for people under age 5 in GBD and other sources" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW analysis of all-cause under-5 mortality"
    I,K:AC  entered values: I=-0.0310274, K=0.231226, L=0.231226, M=0.231226, N=0, O=0.067341, P=-0.0746566, Q=0.08295, R=0.10615, S=-0.19855, T=0.25548, U=-0.14894, V=0.00843, W=0.1465, X=-0.06711, Y=0.25025, Z=0.38902, AA=-0.19452, AB=-0.02181, AC=-0.14897  fmt 0%
    J  entered values: J=-0.0182324  fmt 0.000%
[133] E="Adjustment for differences between the estimated share of deaths among people under age 5 that are caused by malaria in GBD and other sources" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of share of deaths caused by malaria"
    I:AC  entered values: I=1.42696, J=-0.21367, K=-0.07614, L=-0.07614, M=-0.07614, N=0, O=0.09, P=-0.00254, Q=0.05474, R=0.05474, S=0.05474, T=0.05474, U=0.05474, V=0.05474, W=0.05474, X=0.05474, Y=0.05474, Z=0.05474, AA=0.05474, AB=0.05474, AC=0.05474  fmt 0%
[134] E="Adjustment for rurality in Ghana campaign" [note]
[135] E="Adjustment for malaria mortality in targeted subnational areas" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of subnational malaria burden"
    I:AC  entered values: I=0.0343, J=-0.092, K=-0.21, L=0.2637, M=-0.3384, N=0, O=0, P=-0.0756, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0.18746, AB=0, AC=0  fmt 0%
[137] C="Adjusting for deaths averted by seasonal malaria chemoprevention (SMC)" [note]
[138] E="Target population of 3-59 month-olds for seasonal malaria chemoprevention programs (SMC)" | F="#" | G="input" | H:M="-" | P:S="-" | U:W="-" | Y="-" | AA:AC="-" | AE="GW analysis & Malaria Consortium" | AF="GW's analysis of Nigerian state-level population estimates"
    N:O,T,X,Z  entered values: N=6450000, O=8960943, T=2051770, X=1107681, Z=384155  fmt #,##0
[139] E="Total population age 1-59-months (Nigerian states)" | F="#" | G="input" | H:M="-" | P:S="-" | U:W="-" | Y="-" | AA:AC="-" | AE="GBD 2023" | AF="GW's subnational counterfactual mortality calculations [unpublished]"
    N:O,T,X,Z  entered values: N=18615632, O=11309555, T=843151.7275, X=996089, Z=375520  fmt #,##0
[140] E="Proportion of total population age 1-59 months living in areas where SMC is implemented" | F="%" | G="input" | H:AC="-" | AE="GW guesstimate"
[141] E="Probability that available bed nets would be targeted across the country evenly in the absence of grantee support" | F="%" | G="input" | H:I="-" | K:AC="-" | AE="GW guesstimate"
[142] E="Probability that available bed nets would be targeted at non-SMC areas in the absence of grantee support" | F="%" | G="input" | H:I="-" | K:AC="-" | AE="GW guesstimate"
[143] E="Malaria-attributable deaths averted by SMC per year among 1-59-month-olds living in areas where SMC is implemented" [note] | F="per 1k" | G="input" | H="-" | AE="GW analysis" [note]
    I,K:AC  entered values: I=1.5615, K=0, L=0, M=0, N=1.57538, O=1.904, P=0, Q=0, R=0, S=0, T=2.3, U=0, V=0, W=0, X=1.3, Y=0, Z=2.1, AA=0, AB=0, AC=0  fmt 0.0
    J  entered values: J=1.221251492  fmt #,##0.0
[144] E="Proportion of deaths averted by SMC that are already captured by GBD mortality estimates" | F="%" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's analysis of subnational mortality adjustments for Nigeria"
    H  entered values: H=0.75  fmt 0%
[146] C="Baseline malaria mortality for people age 5 and older"
[147] E="Malaria deaths among people under age 5 per year according to GBD" | F="#" | G="input" | H="-" | AE="GBD 2023" | AF="GW's subnational counterfactual mortality calculations"
    I:M,P  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$O$4:$O$2145=I$2,'GBD estimates'!$P$4:$P$2145="<5 years")   <- Google-only formula recovered from the export wrapper, as in I147; the stored result is all the export keeps  fmt #,##0
        values: I=4838.38, J=13760.45, K=60666.62, L=60666.62, M=60666.62, P=3440.18
    N:O,Q:AC  entered values: N=66102.3, O=35706.2, Q=3634.460948, R=2554.891137, S=276.2287377, T=2476.100258, U=1565.604419, V=936.0201636, W=1755.669988, X=3373.566995, Y=6733.634097, Z=1060.868486, AA=1659.333075, AB=1652.918387, AC=2178.390498  fmt #,##0
[148] E="Total malaria deaths per year across all age groups according to GBD" | F="#" | G="input" | H="-" | AE="GBD 2023" | AF="GW's subnational counterfactual mortality calculations"
    I:M,P  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$O$4:$O$2145=I$2,'GBD estimates'!$P$4:$P$2145="All ages")   <- Google-only formula recovered from the export wrapper, as in I148; the stored result is all the export keeps  fmt #,##0
        values: I=7988.05, J=27317.17, K=74976.99, L=74976.99, M=74976.99, P=6163.58
    N:O,Q:AC  entered values: N=107424.47, O=63075.53, Q=6380.469856, R=5566.54024, S=492.6056365, T=3875.191713, U=3235.416458, V=1773.231258, W=3797.686291, X=6718.356525, Y=14328.91246, Z=2452.487762, AA=3996.650206, AB=3163.215201, AC=4350.277117  fmt #,##0
[149] E="Global malaria deaths among people age 5 and older per malaria death among people under age 5 according to GBD" | F="#" | G="input" | I:AC="-" | AE="GBD 2021"
    H  entered values: H=0.63958  fmt #,##0.00
[150] E="Global malaria deaths among people age 5 and older per malaria death among people under age 5 according to WHO" | F="#" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's analysis of subnational mortality adjustments for Nigeria"
    H  entered values: H=0.3157894737  fmt #,##0.00
[151] E="Weight placed on GBD location-specific estimates of malaria mortality for people age 5 and older" | F="%" | G="input" | I:M="-" | P="-" | AE="GW guesstimate"
    H,N,Q:AC  entered values: H=0.5, N=1, Q=0.5, R=0.5, S=0.5, T=0.5, U=0.5, V=0.5, W=0.5, X=0.5, Y=0.5, Z=0.5, AA=0.5, AB=0.5, AC=0.5  fmt 0%
    O  EMPTY (no value, no formula)
[152] E="Weight placed on GBD global estimates of malaria mortality for people age 5 and older" | F="%" | G="input" | I:M="-" | P="-" | AE="GW guesstimate"
    H,N,Q:AC  entered values: H=0.25, N=0, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25  fmt 0%
    O  EMPTY (no value, no formula)
[153] E="Weight placed on WHO's estimates of malaria mortality for people age 5 and older" | F="%" | G="input" | I:M="-" | P="-" | AE="GW guesstimate"
    H,N,Q:AC  entered values: H=0.25, N=0, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25  fmt 0%
    O  EMPTY (no value, no formula)
[155] A="Outcomes"
[157] C="Mortality reduction among people under age 5"
[158] E="Reduction in malaria incidence for children under age 5 receiving nets found in the Pryce et al. 2018 meta-analysis" [note] | F="%" | G="input" | I:AC="-" | AE="Pryce et al. 2018"
    H  entered values: H=0.45  fmt 0%
[159] E="Internal validity adjustment" [note] | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[160] E="External validity adjustment" [note] | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[161] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note] | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=1  fmt 0%
[162] E="Indirect malaria deaths per direct malaria death" [note] | F="#" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of share of deaths caused by malaria"
    I:AC  entered values: I=0.73149, J=0.6897116304, K=0.5686773177, L=0.573562193, M=0.573562193, N=0.63247, O=0.63857, P=0.7551462331, Q=0.51305, R=0.53133, S=0.63781, T=0.6326, U=0.5305, V=0.51189, W=0.54884, X=0.59379, Y=0.48128, Z=0.60157, AA=0.55457, AB=0.51858, AC=0.53329  fmt 0.00
[163] E="Adjustment for malaria-attributable mortality averted by malaria vaccines" | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of malaria mortality averted by vaccine rollout [unpublished]"
    I:AC  entered values: I=-0.024504, J=-0.108555, K=-0.051488, L=-0.107855, M=-0.107855, N=0, O=-0.107855, P=0, Q=-0.029405, R=-0.07, S=-0.11, T=-0.065106, U=-0.07, V=-0.07, W=-0.07, X=-0.065106, Y=-0.07, Z=-0.029405, AA=-0.07, AB=-0.07, AC=-0.07  fmt 0%
[164] E="Baseline proportion of people under age 5 represented by GBD burden estimates sleeping under nets" [note] | F="%" | G="input" | H="-" | AE="GBD 2023 (DRC); GBD 2021 (rest)" | AF="Updated net coverage estimates from GBD 2023 [unpublished]"
    I:AC  entered values: I=0.44971, J=0.6350548306, K=0.6475995611, L=0.67518, M=0.67518, N=0.4632, O=0.50267, P=0.53928, Q=0.21, R=0.15, S=0.28, T=0.5, U=0.28, V=0.21, W=0.18, X=0.32, Y=0.15, Z=0.33, AA=0.13, AB=0.32, AC=0.19  fmt 0%
[166] C="Mortality reduction among people age 5 and older"
[167] E="Relative efficacy of ITNs for reducing mortality of people age 5 and older" [note] | F="%" | G="input" | I:P="-" | AB="-" | AE="GW guesstimate"
    H  entered values: H=1  fmt 0%
[169] C="Malaria incidence among people under age 15"
[170] E="Malaria incidence among people under age 5" | F="per 100k" | G="input" | H="-" | AE="GBD 2021 (calculations for Nigeria GF and PMI states); GBD 2023 (rest)" | AF="GW's subnational counterfactual mortality calculations"
    I,N:O,Q:AC  entered values: I=22099.69987, N=86224.4, O=80815.34, Q=91693, R=66619, S=74316, T=68970, U=76803, V=92254, W=67632, X=72808, Y=93639, Z=79021, AA=38700, AB=90712, AC=79056  fmt #,##0
    J:M,P  =FILTER('GBD estimates'!$AD$4:$AD$1992,'GBD estimates'!$Z$4:$Z$1992=J$2,'GBD estimates'!$AA$4:$AA$1992="<5 years")   <- Google-only formula recovered from the export wrapper, as in J170; the stored result is all the export keeps  fmt #,##0
        values: J=81455.54, K=83147.28, L=83147.28, M=83147.28, P=43308.24
[171] E="Malaria incidence among people age 5 to 14" | F="per 100k" | G="input" | H="-" | AE="GBD 2021 (calculations for Nigeria GF and PMI states); GBD 2023 (rest)" | AF="GW's subnational counterfactual mortality calculations"
    I,N:O,Q:AC  entered values: I=22099.69987, N=36257.98, O=34001.63, Q=38179, R=29044, S=30774, T=30319, U=32471, V=39200, W=29309, X=30408, Y=39112, Z=33286, AA=17508, AB=37787, AC=32540  fmt #,##0
    J:M,P  =FILTER('GBD estimates'!$AD$4:$AD$1992,'GBD estimates'!$Z$4:$Z$1992=J$2,'GBD estimates'!$AA$4:$AA$1992="5-14 years")   <- Google-only formula recovered from the export wrapper, as in J171; the stored result is all the export keeps  fmt #,##0
        values: J=33601.84, K=34122.31, L=34122.31, M=34122.31, P=19302.99
[172] E="Adjustment for malaria incidence in targeted subnational areas (DRC)" [note] | F="%" | G="input" | H="-" | AE="GW analysis" | AF="GW's analysis of subnational malaria burden and stratification for DRC 2024-26 distributions"
    I:AC  entered values: I=0, J=-0.09, K=-0.25, L=-0.25, M=-0.25, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0  fmt 0%
[174] C="Long-term income increases for people under age 15"
[175] E="Increase in annual income per malaria case averted among people under age 15" [note] | F="%" | G="input" | I:AC="-" | AE="GW guesstimate" | AF="GW's analysis of malaria developement effects size"
    H  entered values: H=0.0058088  fmt 0.0%
[176] E="Average number of years between nets being distributed and the beginning of long term benefits" [note] | F="#" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=10
[177] E="Discount rate for future benefits" | F="%" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's moral weights and discount rate"
    H  entered values: H=0.04  fmt 0.0%
[178] E="Expected number of years the long-term benefits of receiving nets will last" [note] | F="#" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=40
[179] E="Multiplier for resource sharing within households" [note] | F="#" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's analysis on estimating multiplier for benefits experienced by other household members"
    H  entered values: H=2
[181] A="Value of outcomes"
[183] C="Value of outcomes"
[184] E="Value assigned to averting a malaria-attributable death of a person under age 5" | F="UoV" | G="input" | I:AC="-" | AE="GW value judgment" | AF="GW's moral weights and discount rate"
    H  entered values: H=116.25262  fmt 0
[185] E="Value assigned to averting a malaria-attributable death of a person age 5 or older" | F="UoV" | G="input" | I:AC="-" | AE="GW value judgment" | AF="GW's moral weights and discount rate"
    H  entered values: H=73.1914  fmt 0
[186] E="Value assigned to doubling consumption for one person for one year" | F="UoV" | G="input" | I:AC="-" | AE="GW value judgment" | AF="GW's moral weights and discount rate"
    H  entered values: H=1  fmt 0.0
[187] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="input" | I:AC="-" | AE="GW value judgment" | AF="GW's moral weights and discount rate"
    H  =H186/ln(2)   <- as written in H187  fmt 0.00
        values: H=1.442695041
[189] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[191] C="Cost-effectiveness benchmark"
[192] E="Units of value per dollar spent, benchmark" | F="UoV" | G="input" | I:AC="-" | AE="GW analysis" | AF="GWs benchmark for evaluating cost effectiveness"
    H  entered values: H=0.00333  fmt 0.000
[194] A="Adjustments"
[196] C="Supplemental grantee-level adjustments" [note]
[197] D="Risk of wastage"
[198] E="Double treatment" [note] | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=0  fmt 0%
[199] E="Ineffective goods" [note] | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=0  fmt 0%
[200] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" [note] | F="%" | G="input" | AE="GW guesstimate"
    I:O,Q:AC  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, Q=0, R=0, S=0, T=-0.15, U=0, V=0, W=0, X=0, Y=0, Z=-0.15, AA=0, AB=0, AC=0  fmt 0%
    P  entered values: P=0
[201] D="Quality of monitoring and evaluation"
[202] E="Incomplete or unrepresentative monitoring results" [note] | F="%" | G="input" | H="-" | AE="GW guesstimate"
    I:AC  entered values: I=-0.02, J=-0.02, K=-0.02, L=-0.1, M=-0.1, N=-0.02, O=-0.02, P=-0.02, Q=-0.02, R=-0.02, S=-0.02, T=-0.02, U=-0.02, V=-0.02, W=-0.02, X=-0.02, Y=-0.02, Z=-0.02, AA=-0.02, AB=-0.02, AC=-0.02  fmt 0%
[203] E="Biased monitoring results" [note] | F="%" | G="input" | H="-" | AE="GW guesstimate"
    I:AC  entered values: I=-0.02, J=-0.02, K=-0.1, L=-0.15, M=-0.1, N=-0.02, O=-0.02, P=-0.02, Q=-0.02, R=-0.02, S=-0.02, T=-0.02, U=-0.02, V=-0.02, W=-0.02, X=-0.02, Y=-0.02, Z=-0.02, AA=-0.02, AB=-0.02, AC=-0.02  fmt 0%
[204] D="Confidence in funds being used for intended purpose"
[205] E="Change of priorities" [note] | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=0  fmt 0%
[206] E="Non-funding bottlenecks" [note] | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=0  fmt 0%
[207] E="Within-org fungibility" [note] | F="%" | G="input" | I:AC="-" | AE="GW guesstimate"
    H  entered values: H=0  fmt 0%
[209] C="Supplemental intervention-level adjustments" [note]
[210] E="Malaria morbidity" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate" | AF="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[211] E="Short-term anemia effects" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate" | AF="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[212] E="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate" | AF="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.02  fmt 0%
[213] E="Prevention of stillbirths" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate" | AF="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[214] E="Investment of income increases" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate" | AF="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.025  fmt 0%
[215] E="Treatment costs averted from prevention" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate" | AF="GW's write-up on treatment costs averted by health-improving interventions"
    H  entered values: H=0.2  fmt 0%
[216] E="Rebound effects / decreased immunity development" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate" | AF="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.04  fmt 0%
[217] E="Subnational adjustments" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate" | AF="GW's supplemental intervention-level adjustments"
    H  entered values: H=0  fmt 0%
[218] E="Marginal funding going to lower priority areas" [note] | F="%" | G="input" | H="-" | AE="GW guesstimate" | AF="GW's subnational analysis of malaria burden"
    I:AC  entered values: I=0, J=0, K=0, L=0, M=0, N=-0.05, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0  fmt 0%
[219] E="Mosquito insecticide resistance in trials underlying our estimates" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate" | AF="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.05  fmt 0%
[220] E="Differences in mosquito species" | F="%" | G="input" | I:AC="-" | AE="GW guesstimate" | AF="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.02  fmt 0%
[222] A="Leverage and funging adjustment"
[224] C="Probability of scenarios in the absence of philanthropic funding"
[225] E="Scenario 1: Domestic governments would replace philanthropic costs" [note] | F="%" | G="input" | H="-" | AE="GW analysis"
    I:AC  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1  fmt 0%
[226] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note] | F="%" | G="input" | H="-" | AE="GW analysis"
    I:AC  entered values: I=0.25, J=0, K=0.15, L=0.05, M=0.15, N=0.35, O=0.2, P=0.25, Q=0.03, R=0.03, S=0.03, T=0.03, U=0.03, V=0.03, W=0.03, X=0.03, Y=0.03, Z=0.03, AA=0.03, AB=0.03, AC=0.03  fmt 0%
[227] E="Scenario 3: Other upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note] | F="%" | G="input" | H="-" | AE="GW analysis"
    I:AC  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0  fmt 0%
[229] C="Proportion of the program that would still occur in each scenario"
[230] E="Scenario 1: Domestic governments would replace philanthropic costs" [note] | F="%" | G="input" | I:AC="-" | AE="GW analysis"
    H  entered values: H=1  fmt 0%
[231] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note] | F="%" | G="input" | I:AC="-" | AE="GW analysis"
    H  entered values: H=1  fmt 0%
[232] E="Scenario 4: Distributions would go unfunded" [note] | F="%" | G="input" | I:AC="-" | AE="GW analysis"
    H  entered values: H=0  fmt 0%
[234] C="Counterfactual value of spending from non-philanthropic actors"
[235] E="Counterfactual value per dollar spent by domestic governments on malaria programs" | F="UoV" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.005057  fmt 0.000
[236] E="Counterfactual value per dollar spent by the Global Fund or PMI" [note] | F="UoV" | G="input" | I:AC="-" | AE="GW analysis" | AF="GW's analysis of the counterfactual value of Global Fund spending"
    H  entered values: H=0.015433  fmt 0.000
```
