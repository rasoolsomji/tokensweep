# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation"
[2] I="Chad" | J:L="DRC" | M="Nigeria" | N="Zambia"
[3] A="Inputs" | F="unit" | G="type" | H="All locations" | K="Ituri" | L="Kasai Oriental" | M="PMI states" [note] | P="Source" | Q="GW analysis and discussion"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:N  ='Main CEA'!F239   <- as written in F4
        values: F=xcash, H=-, I=11.173963, J=12.00897935, K=18.47067358, L=12.76175008, M=14.76606736, N=9.16033271
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" [note] | F="$" | G="input" | J="-"
    H:I,K:N  entered values: H=1000000, I=25889129, K=9980000, L=4880000, M=45800000, N=9760000  fmt "$"#,##0
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee" [note] | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of AMF cost per net [unpublished]" [note]
    I:N  entered values: I=0.957403, J=0.944143, K=0.944143, L=0.944143, M=0.962933, N=0.95396  fmt 0%
[12] E="Percentage of total costs covered by other philanthropic actors" [note] | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of AMF cost per net [unpublished]" [note]
    I:N  entered values: I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[13] E="Percentage of total costs covered by domestic governments" [note] | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of AMF cost per net [unpublished]" [note]
    I:M  entered values: I=0.042597, J=0.0560289, K=0.0560289, L=0.0560289, M=0.0386617  fmt 0%
    N  =100%-N11   <- as written in N13  fmt 0%
        values: N=0.04604
[15] C="Cost per net"
[16] E="Total cost per insecticide-treated net (ITN) distributed" [note] | F="$" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of AMF cost per net [unpublished]" [note]
    I:N  entered values: I=4.89, J=4.44, K=4.85, L=4.44, M=4.82, N=3.85  fmt "$"#,##0.00
[18] A="Outputs"
[20] C="Target population"
[21] E="People in the population per ITN distributed" [note] | F="#" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=1.8
[23] C="ITN usage"
[24] E="Proportion of distributed ITNs that are used" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of ITN usage following mass campaigns"
    I:N  entered values: I=0.68011, J=0.75403, K=0.75403, L=0.75403, M=0.72508, N=0.7  fmt 0%
[25] E="People sleeping under each used ITN" | F="#" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of ITN usage following mass campaigns"
    I:N  entered values: I=1.738, J=1.8492, K=1.8492, L=1.8492, M=1.7129, N=1.77  fmt #,##0.00
[26] E="Adjustment for higher ITN use among people under age 5" | F="%" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of ITN usage following mass campaigns"
    H  entered values: H=0.12381  fmt 0%
[28] C="Age distribution of population"
[29] E="Total population" | F="#" | G="input" | H="-" | P="GBD 2021" | Q="GW's subnational counterfactual mortality calculations"
    I:L,N  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$C$4:$C$1992=I$2,'GBD estimates'!$E$4:$E$1992="All Ages")   <- Google-only formula recovered from the export wrapper, as in I29; the stored result is all the export keeps  fmt #,##0
        values: I=17749358.63, J=90017763.66, K=90017763.66, L=90017763.66, N=19515270.82
    M  entered values: M=67057582  fmt #,##0
[30] E="Population under age 5" | F="#" | G="input" | H="-" | P="GBD 2021" | Q="GW's subnational counterfactual mortality calculations"
    I:L,N  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$C$4:$C$1992=I$2,'GBD estimates'!$E$4:$E$1992="<5 years")   <- Google-only formula recovered from the export wrapper, as in I30; the stored result is all the export keeps  fmt #,##0
        values: I=3635515.155, J=13560740.34, K=13560740.34, L=13560740.34, N=2925037.659
    M  entered values: M=11038555  fmt #,##0
[31] E="Population age 5-14" | F="#" | G="input" | H="-" | P="GBD 2021" | Q="GW's subnational counterfactual mortality calculations"
    I:L,N  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$C$4:$C$1992=I$2,'GBD estimates'!$E$4:$E$1992="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I31; the stored result is all the export keeps  fmt #,##0
        values: I=5379381.701, J=24438179.15, K=24438179.15, L=24438179.15, N=5346519.649
    M  entered values: M=18926020  fmt #,##0
[33] C="Effective net coverage"
[34] E="Adjustment for ITNs from routine channels disproportionally covering very young children" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of age skew in routine ITN coverage"
    I:N  entered values: I=-0.099322, J=-0.205166, K=-0.205166, L=-0.205166, M=-0.144614, N=-0.204316  fmt 0%
[35] E="Adjustment for the effect of the grant being to speed up campaigns" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's CEA of ITN distributions [archive version]"
    I:N  entered values: I=0, J=0, K=0, L=0, M=-0.3366667, N=0  fmt 0%
[37] A="Durability"
[39] C="Physical durability of ITNs" [note]
[40] E="Average proportion of surviving ITNs that are severely damaged in the 1st year following a distribution" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    I:N  entered values: I=0.049732, J=0.042116, K=0.042116, L=0.042116, M=0.02981, N=0.05  fmt 0%
[41] E="Average proportion of surviving ITNs that are moderately damaged in the 1st year following a distribution" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    I:N  entered values: I=0.072487, J=0.073744, K=0.073744, L=0.073744, M=0.057466, N=0.07  fmt 0%
[42] E="Average proportion of surviving ITNs that are in good condition in the 1st year following a distribution" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    I:N  entered values: I=0.877781, J=0.88414, K=0.88414, L=0.88414, M=0.912724, N=0.88  fmt 0%
[43] E="Average proportion of surviving ITNs that are severely damaged in the 2nd year following a distribution" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    I:N  entered values: I=0.179904, J=0.202952, K=0.202952, L=0.202952, M=0.121202, N=0.18  fmt 0%
[44] E="Average proportion of surviving ITNs that are moderately damaged in the 2nd year following a distribution" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    I:N  entered values: I=0.189321, J=0.203786, K=0.203786, L=0.203786, M=0.183744, N=0.19  fmt 0%
[45] E="Average proportion of surviving ITNs that are in good condition in the 2nd year following a distribution" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    I:N  entered values: I=0.630774, J=0.593262, K=0.593262, L=0.593262, M=0.695054, N=0.63  fmt 0%
[46] E="Average proportion of surviving ITNs that are severely damaged in the 3rd year following a distribution" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    I:N  entered values: I=0.286744, J=0.342997, K=0.342997, L=0.342997, M=0.20808, N=0.29  fmt 0%
[47] E="Average proportion of surviving ITNs that are moderately damaged in the 3rd year following a distribution" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    I:N  entered values: I=0.248074, J=0.254662, K=0.254662, L=0.254662, M=0.294954, N=0.25  fmt 0%
[48] E="Average proportion of surviving ITNs that are in good condition in the 3rd year following a distribution" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    I:N  entered values: I=0.465182, J=0.402341, K=0.402341, L=0.402341, M=0.496966, N=0.47  fmt 0%
[50] C="Effective coverage retained by damaged ITNs"
[51] E="Proportion of physical protective effect retained by severely damaged ITNs" | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=0.1  fmt 0%
[52] E="Proportion of physical protective effect retained by moderately damaged ITNs" | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[53] E="Proportion of physical protective effect retained by ITNs in good condition" | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=0.9  fmt 0%
[54] E="Physical decay rate of CTNs from the Pryce et al. 2018 trials compared to distributed ITNs" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  =2/3   <- as written in H54  fmt 0%
        values: H=0.6666666667
[56] C="Pyrethroid content lost due to insecticide decay"
[57] E="Proportion of pyrethroid insecticide remaining on CTNs in the 1st year following a distribution" | F="%" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    H  entered values: H=0.6675  fmt 0%
[58] E="Proportion of pyrethroid insecticide remaining on standard nets during the 1st year following a distribution" | F="%" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    H  entered values: H=0.875  fmt 0%
[59] E="Proportion of pyrethroid insecticide remaining on standard nets during the 2nd year following a distribution" | F="%" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    H  entered values: H=0.625  fmt 0%
[60] E="Proportion of pyrethroid insecticide remaining on standard nets during the 3rd year following a distribution" | F="%" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    H  entered values: H=0.4  fmt 0%
[62] C="Net effectiveness in the absence of the physical or chemical component"
[63] E="Proportion of the protective effect of ITNs that would remain in the absence of the chemical content of the net" | F="%" | G="input" | I:N="-" | P="GW analysis" | Q="GW's insecticide resistance analysis"
    H  entered values: H=0.2702179  fmt 0%
[64] E="Proportion of the protective effect of ITNs that would remain in the absence of the physical barrier created by the net" | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=0.15  fmt 0%
[66] C="Relationship between insecticide content and effectiveness"
[67] E="Coefficient for x squared" | F="#" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    H  entered values: H=-1
[68] E="Coefficient for x" | F="#" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    H  entered values: H=2
[69] E="Y-intercept" | F="#" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    H  entered values: H=0
[71] A="Insecticide resistance"
[73] C="Resistance to pyrethroid insecticides"
[74] E="Average mosquito mortality rate found in pyrethroid bioassays (2015-2019)" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's insecticide resistance analysis"
    I:N  entered values: I=0.2369133, J=0.5206558, K=0.5206558, L=0.5206558, M=0.7498112, N=0.64  fmt 0%
[75] E="Average year pyrethroid bioassays were conducted" | F="year" | G="input" | H="-" | P="GW analysis" | Q="GW's insecticide resistance analysis"
    I:N  entered values: I=2014.93, J=2016.56, K=2016.56, L=2016.56, M=2017.41, N=2016  fmt 0
[76] E="Expected year of ITN distribution" | F="year" | G="input" | H="-" | P="Against Malaria Foundation"
    I:N  entered values: I=2026, J=2026, K=2026, L=2026, M=2026, N=2026  fmt 0
[77] E="Expected annual change in mosquito mortality rates over time" [note] | F="ppt" | G="input" | I:N="-" | P="WHO Global report on insecticide resistance in malaria vectors: 2010-2016"
    H  =-0.05/6   <- as written in H77  fmt 0.00%
        values: H=-0.008333333333
[79] C="Resistance to pyrethroid insecticides plus a piperonyl-butoxide (PBO) synergist"
[80] E="Average mosquito mortality rate found in bioassays of pyrethroid plus PBO (2015-2019)" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's insecticide resistance analysis"
    I  =average(54.575%, (average(K80,L80,M80,N80)))   <- as written in I80  fmt 0%
        values: I=0.7534879875
    J:N  entered values: J=0.9597, K=0.9597, L=0.9597, M=0.9255039, N=1  fmt 0%
[81] E="Average mosquito mortality rate found in the same bioassays of pyrethroid only" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's insecticide resistance analysis"
    I  =average(42.92125%, (average(K81,L81,M81,N81)))   <- as written in I81  fmt 0%
        values: I=0.4787725417
    J:N  entered values: J=0.5559, K=0.5559, L=0.5559, M=0.691197, N=0.3103333333  fmt 0%
[82] E="Adjustment for PBO washout in the 1st year following a distribution" | F="%" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of PBO content declines relative to standard ITNs"
    H  entered values: H=0  fmt 0%
[83] E="Adjustment for PBO washout in the 2nd year following a distribution" | F="%" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of PBO content declines relative to standard ITNs"
    H  entered values: H=-0.2  fmt 0%
[84] E="Adjustment for PBO washout in the 3rd year following a distribution" | F="%" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of PBO content declines relative to standard ITNs"
    H  entered values: H=-0.4  fmt 0%
[86] C="Proportion of net effectiveness lost due to insecticide resistance for chlorfenapyr nets"
[87] E="Insecticide resistance adjustment for chlorfenapyr nets in the 1st year following a distribution" | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[88] E="Insecticide resistance adjustment for chlorfenapyr nets in the 2nd year following a distribution" | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[89] E="Insecticide resistance adjustment for chlorfenapyr nets in the 3rd year following a distribution" | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[91] C="Breakdown of nets purchased" [note]
[92] E="Expected proportion of PBO nets purchased for distributions" | F="%" | G="input" | H="-" | P="GW guesstimate"
    I:N  entered values: I=0.42, J=1, K=1, L=1, M=0.24, N=1  fmt 0%
[93] E="Expected proportion of chlorfenapyr nets purchased for distributions" | F="%" | G="input" | H="-" | P="GW guesstimate"
    I:N  entered values: I=0.58, J=0, K=0, L=0, M=0.76, N=0  fmt 0%
[94] E="Expected proportion of other Dual AI nets purchased for distributions" | F="%" | G="input" | H="-" | P="GW guesstimate"
    I:N  entered values: I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[95] E="Expected proportion of standard ITNs purchased for distributions" | F="%" | G="input" | H="-" | P="GW guesstimate"
    I:M  =1-SUM(I92:I94)   <- as written in I95  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0
    N  entered values: N=0  fmt 0%
[97] A="Coverage"
[99] C="Net coverage in the Pryce et al. 2018 trials"
[100] E="Proportion of people sleeping under CTNs in the control groups of the trials from the Pryce et al. 2018 meta-analysis" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=0.05  fmt 0%
[101] E="Proportion of people sleeping under CTNs in the treatment groups of the trials from the Pryce et al. 2018 meta-analysis" | F="%" | G="input" | I:N="-" | P="GW analysis" | Q="Updated GiveWell summary of ITN RCTs"
    H  entered values: H=0.71894  fmt 0%
[103] C="ITNs lost to attrition" [note]
[104] E="Percentage of nets remaining in use one year after the CTN distributions in trials from the Pryce et al. 2018 meta-analysis" [note] | F="%" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    H  entered values: H=1  fmt 0%
[105] E="Average proportion of distributed ITNs remaining in use during the 1st year after an ITN distribution" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    I:N  entered values: I=0.92885, J=0.92662, K=0.92662, L=0.92662, M=0.94857, N=0.93  fmt 0%
[106] E="Average proportion of distributed ITNs remaining in use during the 2nd year after an ITN distribution" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    I:N  entered values: I=0.7655, J=0.71244, K=0.71244, L=0.71244, M=0.84079, N=0.77  fmt 0%
[107] E="Average proportion of distributed ITNs remaining in use during the 3rd year after an ITN distribution" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of ITN durability"
    I:N  entered values: I=0.61046, J=0.53752, K=0.53752, L=0.53752, M=0.75767, N=0.61  fmt 0%
[109] C="ITN coverage in the counterfactual"
[110] E="Proportion of infants in targeted areas whose mothers received an ITN at an ANC visit" | F="%" | G="input" | H:I="-" | M:N="-" | P="GW analysis" | Q="GW's analysis of routine ITN coverage"
    J:L  entered values: J=0.53093, K=0.53093, L=0.53093  fmt 0%
[111] E="Proportion of infants in targeted areas who receive an ITN at an EPI visit" | F="%" | G="input" | H:I="-" | M:N="-" | P="GW analysis" | Q="GW's analysis of routine ITN coverage"
    J:L  entered values: J=0.35401, K=0.35401, L=0.35401  fmt 0%
[112] E="Assumed correlation between ITN coverage from ANC visits and EPI visits" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[113] E="Adjustment for proportion of infants with access to routine ITNs, relative to DRC" | F="%" | G="input" | H="-"
    I:N  entered values: I=-0.15, J=0, K=0, L=0, M=-0.15, N=0.2  fmt 0%
[114] E="Adjustment for differences in effective coverage provided by ITNs from routine channels compared to ITNs from mass distributions" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=0  fmt 0%
[115] E="Adjustment for differences in effective coverage provided by ITNs from sources other than routine channels compared to ITNs from mass distributions" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=0  fmt 0%
[116] E="Proportion of children under age 5 who are in the age cohort that could have access to ITNs from routine channels in the 3-year period following a distribution" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=0.55  fmt 0%
[117] E="Proportion of people under age 5 who would sleep under ITNs from sources other than routine channels in the absence of a distribution" | F="%" | G="input" | H:I="-" | M:N="-" | P="GW guesstimate"
    J:L  entered values: J=0.1, K=0.1, L=0.1  fmt 0%
[118] E="Adjustment for proportion of people under age 5 with access to ITNs from other sources, relative to DRC" | F="%" | G="input" | H="-" | P="GW guesstimate"
    I:N  entered values: I=0.3, J=0, K=0, L=0, M=-0.5, N=-0.3  fmt 0%
[119] E="Adjustment for funding gaps for routine ITN distribution" | F="%" | G="input" | H:N="-" | P="GW analysis" | Q="GW's analysis of routine ITN coverage"
[121] A="Malaria mortality"
[123] C="Population estimates"
[124] E="Population age 1-5 months" | F="#" | G="input" | H="-" | M="-" | P="GBD 2021"
    I:L,N  =SUM(FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$C$4:$C$1992=I$2,'GBD estimates'!$E$4:$E$1992="1-5 months"))   <- Google-only formula recovered from the export wrapper, as in I124; the stored result is all the export keeps  fmt #,##0
        values: I=348179.8928, J=1176114.68, K=1176114.68, L=1176114.68, N=250468.0602
[125] E="Population age 6-11 months" | F="#" | G="input" | H="-" | M="-" | P="GBD 2021"
    I:L,N  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$C$4:$C$1992=I$2,'GBD estimates'!$E$4:$E$1992="6-11 months")   <- Google-only formula recovered from the export wrapper, as in I125; the stored result is all the export keeps  fmt #,##0
        values: I=394608.2, J=1363017.038, K=1363017.038, L=1363017.038, N=292466.3823
[126] E="Population under age 5" | F="#" | G="input" | H="-" | M="-" | P="GBD 2021"
    I:L,N  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$C$4:$C$1992=I$2,'GBD estimates'!$E$4:$E$1992="<5 years")   <- Google-only formula recovered from the export wrapper, as in I126; the stored result is all the export keeps  fmt #,##0
        values: I=3635515.155, J=13560740.34, K=13560740.34, L=13560740.34, N=2925037.659
[127] E="Population under age 1" | F="#" | G="input" | H="-" | M="-" | P="GBD 2021"
    I:L,N  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$C$4:$C$1992=I$2,'GBD estimates'!$E$4:$E$1992="<1 year")   <- Google-only formula recovered from the export wrapper, as in I127; the stored result is all the export keeps  fmt #,##0
        values: I=807490.1309, J=2753987.711, K=2753987.711, L=2753987.711, N=588502.3523
[129] C="Baseline malaria mortality for people under age 5"
[130] E="Annual malaria mortalities among 1-5-month-olds" | F="#" | G="input" | H="-" | M="-" | P="GBD 2021"
    I:L,N  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$M$4:$M$2145=I$2,'GBD estimates'!$O$4:$O$2145="1-5 months")   <- Google-only formula recovered from the export wrapper, as in I130; the stored result is all the export keeps  fmt #,##0
        values: I=650.3517367, J=8484.531616, K=8484.531616, L=8484.531616, N=450.1029591
[131] E="Annual malaria mortalities among 6-11-month-olds" | F="#" | G="input" | H="-" | M="-" | P="GBD 2021"
    I:L,N  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$M$4:$M$2145=I$2,'GBD estimates'!$O$4:$O$2145="6-11 months")   <- Google-only formula recovered from the export wrapper, as in I131; the stored result is all the export keeps  fmt #,##0
        values: I=978.1746059, J=11070.35108, K=11070.35108, L=11070.35108, N=733.0507259
[132] E="Annual malaria mortalities among people under age 5" | F="#" | G="input" | H="-" | M="-" | P="GBD 2021"
    I:L,N  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$M$4:$M$2145=I$2,'GBD estimates'!$O$4:$O$2145="<5 years")   <- Google-only formula recovered from the export wrapper, as in I132; the stored result is all the export keeps  fmt #,##0
        values: I=5530.913131, J=47816.38361, K=47816.38361, L=47816.38361, N=3223.687175
[133] E="Annual malaria mortalities among people under age 1" | F="#" | G="input" | H="-" | M="-" | P="GBD 2021"
    I:L,N  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$M$4:$M$2145=I$2,'GBD estimates'!$O$4:$O$2145="<1 year")   <- Google-only formula recovered from the export wrapper, as in I133; the stored result is all the export keeps  fmt #,##0
        values: I=1860.809084, J=22403.93795, K=22403.93795, L=22403.93795, N=1399.70808
[134] E="Annual malaria mortality rate among 1-59-month-olds (Nigerian states)" | F="%" | G="input" | H:L="-" | N="-" | P="GBD 2021" | Q="GW's subnational counterfactual mortality calculations"
    M  entered values: M=0.0031619  fmt 0.00%
[135] E="Adjustment for differences between all-cause mortality estimates for people under age 5 in GBD 2021 and other sources" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW analysis of all-cause under-5 mortality [unpublished]"
    I:N  entered values: I=-0.02439, J=0.31415, K=0.31415, L=0.31415, M=0.067341, N=0.1206  fmt 0%
[136] E="Adjustment for differences between the estimated share of deaths among people under age 5 that are caused by malaria in GBD 2021 and other sources" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW analysis of share of deaths caused by malaria"
    I:N  entered values: I=0.75998, J=-0.16079, K=-0.16079, L=-0.16079, M=0.09, N=-0.10936  fmt 0%
[137] E="Adjustment for malaria mortality in targeted subnational areas" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of subnational malaria burden"
    I:N  entered values: I=0.0343, J=-0.4, K=0.2637, L=-0.3384, M=0, N=-0.0756  fmt 0%
[139] C="Adjusting for deaths averted by seasonal malaria chemoprevention (SMC)" [note]
[140] E="Target population of 3-59 month-olds for seasonal malaria chemoprevention programs (SMC)" | F="#" | G="input" | H:L="-" | N="-" | P="GW analysis & Malaria Consortium" | Q="GW's analysis of Nigerian state-level population estimates"
    M  entered values: M=8960943  fmt #,##0
[141] E="Total population age 1-59-months (Nigerian states)" | F="#" | G="input" | H:L="-" | N="-" | P="GBD 2021" | Q="GW's subnational counterfactual mortality calculations"
    M  entered values: M=10853571  fmt #,##0
[142] E="Proportion of total population age 1-59 months living in areas where SMC is implemented" | F="%" | G="input" | H:N="-" | P="GW guesstimate"
[143] E="Probability that available bed nets would be targeted across the country evenly in the absence of grantee support" | F="%" | G="input" | H:N="-" | P="GW guesstimate"
[144] E="Probability that available bed nets would be targeted at non-SMC areas in the absence of grantee support" | F="%" | G="input" | H:N="-" | P="GW guesstimate"
[145] E="Malaria-attributable deaths averted by SMC per year among 1-59-month-olds living in areas where SMC is implemented" [note] | F="per 1k" | G="input" | H="-" | P="GW analysis" [note]
    I:N  entered values: I=1.5615, J=0, K=0, L=0, M=1.904, N=0  fmt 0.0
[146] E="Proportion of deaths averted by SMC that are already captured by GBD mortality estimates" | F="%" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of subnational mortality adjustments for Nigeria [unpublished]"
    H  entered values: H=0.5  fmt 0%
[148] C="Baseline malaria mortality for people age 5 and older"
[149] E="Malaria deaths among people under age 5 per year according to GBD 2021" | F="#" | G="input" | H="-" | P="GBD 2021" | Q="GW's subnational counterfactual mortality calculations"
    I:L,N  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$M$4:$M$2145=I$2,'GBD estimates'!$O$4:$O$2145="<5 years")   <- Google-only formula recovered from the export wrapper, as in I149; the stored result is all the export keeps  fmt #,##0
        values: I=5530.913131, J=47816.38361, K=47816.38361, L=47816.38361, N=3223.687175
    M  entered values: M=35706.2  fmt #,##0
[150] E="Total malaria deaths per year across all age groups according to GBD 2021" | F="#" | G="input" | H="-" | P="GBD 2021" | Q="GW's subnational counterfactual mortality calculations"
    I:L,N  =FILTER('GBD estimates'!$S$4:$S$2145,'GBD estimates'!$M$4:$M$2145=I$2,'GBD estimates'!$O$4:$O$2145="All ages")   <- Google-only formula recovered from the export wrapper, as in I150; the stored result is all the export keeps  fmt #,##0
        values: I=8798.15584, J=62358.60893, K=62358.60893, L=62358.60893, N=6521.253983
    M  entered values: M=63075.53  fmt #,##0
[151] E="Global malaria deaths among people age 5 and older per malaria death among people under age 5 according to GBD 2021" | F="#" | G="input" | I:N="-" | P="GBD 2021"
    H  entered values: H=0.76285  fmt #,##0.00
[152] E="Global malaria deaths among people age 5 and older per malaria death among people under age 5 according to WHO" | F="#" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of subnational mortality adjustments for Nigeria [unpublished]"
    H  entered values: H=0.3157894737  fmt #,##0.00
[153] E="Weight placed on GBD 2021's location-specific estimates of malaria mortality for people age 5 and older" | F="%" | G="input" | I:L="-" | N="-" | P="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[154] E="Weight placed on GBD 2021's global estimates of malaria mortality for people age 5 and older" | F="%" | G="input" | I:L="-" | N="-" | P="GW guesstimate"
    H  entered values: H=0.25  fmt 0%
[155] E="Weight placed on WHO's estimates of malaria mortality for people age 5 and older" | F="%" | G="input" | I:L="-" | N="-" | P="GW guesstimate"
    H  entered values: H=0.25  fmt 0%
[157] A="Outcomes"
[159] C="Mortality reduction among people under age 5"
[160] E="Reduction in malaria incidence for children under age 5 receiving nets found in the Pryce et al. 2018 meta-analysis" [note] | F="%" | G="input" | I:N="-" | P="Pryce et al. 2018"
    H  entered values: H=0.45  fmt 0%
[161] E="Internal validity adjustment" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[162] E="External validity adjustment" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[163] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=1  fmt 0%
[164] E="Indirect malaria deaths per direct malaria death" [note] | F="#" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of share of deaths caused by malaria"
    I:N  entered values: I=0.75401, J=0.55741, K=0.55741, L=0.55741, M=0.63857, N=0.73408  fmt 0.00
[165] E="Adjustment for malaria-attributable mortality averted by malaria vaccines" | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of malaria mortality averted by vaccine rollout"
    I:N  entered values: I=-0.024504, J=-0.107855, K=-0.107855, L=-0.107855, M=-0.107855, N=0  fmt 0%
[166] E="Baseline proportion of people under age 5 represented by GBD burden estimates sleeping under nets" [note] | F="%" | G="input" | H="-" | P="GBD 2021" | Q="Updated net coverage estimates from GBD 2021 [unpublished]"
    I:N  entered values: I=0.44971, J=0.67518, K=0.67518, L=0.67518, M=0.50267, N=0.53928  fmt 0%
[168] C="Mortality reduction among people age 5 and older"
[169] E="Relative efficacy of ITNs for reducing mortality of people age 5 and older" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=1  fmt 0%
[171] C="Malaria incidence among people under age 15"
[172] E="Malaria incidence among people under age 5" | F="per 100k" | G="input" | H="-" | P="GBD 2021" | Q="GW's subnational counterfactual mortality calculations"
    I,M  entered values: I=22099.69987, M=80815.34  fmt #,##0
    J:L,N  =FILTER('GBD estimates'!$AD$4:$AD$1992,'GBD estimates'!$X$4:$X$1992=J$2,'GBD estimates'!$Z$4:$Z$1992="<5 years")   <- Google-only formula recovered from the export wrapper, as in J172; the stored result is all the export keeps  fmt #,##0
        values: J=83305.67948, K=83305.67948, L=83305.67948, N=43799.87333
[173] E="Malaria incidence among people age 5 to 14" | F="per 100k" | G="input" | H="-" | P="GBD 2021" | Q="GW's subnational counterfactual mortality calculations"
    I,M  entered values: I=22099.69987, M=34001.63  fmt #,##0
    J:L,N  =FILTER('GBD estimates'!$AD$4:$AD$1992,'GBD estimates'!$X$4:$X$1992=J$2,'GBD estimates'!$Z$4:$Z$1992="5-14 years")   <- Google-only formula recovered from the export wrapper, as in J173; the stored result is all the export keeps  fmt #,##0
        values: J=34167.68785, K=34167.68785, L=34167.68785, N=19439.57051
[174] E="Adjustment for malaria incidence in targeted subnational areas (DRC)" [note] | F="%" | G="input" | H="-" | P="GW analysis" | Q="GW's analysis of subnational malaria burden and stratification for DRC 2024-26 distributions"
    I:N  entered values: I=0, J=-0.25, K=-0.25, L=-0.25, M=0, N=0  fmt 0%
[176] C="Long-term income increases for people under age 15"
[177] E="Increase in annual income per malaria case averted among people under age 15" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate" | Q="GW's analysis of malaria development effects size"
    H  entered values: H=0.0058088  fmt 0.0%
[178] E="Average number of years between nets being distributed and the beginning of long term benefits" [note] | F="#" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=10
[179] E="Discount rate for future benefits" | F="%" | G="input" | I:N="-" | P="GW analysis" | Q="GW's moral weights and discount rate"
    H  entered values: H=0.04  fmt 0.0%
[180] E="Expected number of years the long-term benefits of receiving nets will last" [note] | F="#" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=40
[181] E="Multiplier for resource sharing within households" [note] | F="#" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis on estimating multiplier for benefits experienced by other household members"
    H  entered values: H=2
[183] A="Value of outcomes"
[185] C="Value of outcomes"
[186] E="Value assigned to averting a malaria-attributable death of a person under age 5" | F="UoV" | G="input" | I:N="-" | P="GW value judgment" | Q="GW's moral weights and discount rate"
    H  entered values: H=116.25262  fmt 0
[187] E="Value assigned to averting a malaria-attributable death of a person age 5 or older" | F="UoV" | G="input" | I:N="-" | P="GW value judgment" | Q="GW's moral weights and discount rate"
    H  entered values: H=73.1914  fmt 0
[188] E="Value assigned to doubling consumption for one person for one year" | F="UoV" | G="input" | I:N="-" | P="GW value judgment" | Q="GW's moral weights and discount rate"
    H  entered values: H=1  fmt 0.0
[189] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="input" | I:N="-" | P="GW value judgment" | Q="GW's moral weights and discount rate"
    H  =H188/ln(2)   <- as written in H189  fmt 0.00
        values: H=1.442695041
[191] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[193] C="Cost-effectiveness of GiveDirectly"
[194] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" [note] | F="UoV" | G="input" | I:N="-" | P="GW analysis" | Q="GW's GiveDirectly CEA"
    H  entered values: H=0.0033545  fmt 0.000
[196] A="Adjustments"
[198] C="Supplemental grantee-level adjustments" [note]
[199] D="Risk of wastage"
[200] E="Double treatment" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=0  fmt 0%
[201] E="Ineffective goods" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=0  fmt 0%
[202] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=0  fmt 0%
[203] D="Quality of monitoring and evaluation"
[204] E="Incomplete or unrepresentative monitoring results" [note] | F="%" | G="input" | H="-" | P="GW guesstimate"
    I:N  entered values: I=-0.02, J=-0.1, K=-0.1, L=-0.1, M=-0.02, N=-0.02  fmt 0%
[205] E="Biased monitoring results" [note] | F="%" | G="input" | H="-" | P="GW guesstimate"
    I:N  entered values: I=-0.02, J=-0.1, K=-0.1, L=-0.1, M=-0.02, N=-0.02  fmt 0%
[206] D="Confidence in funds being used for intended purpose"
[207] E="Change of priorities" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=0  fmt 0%
[208] E="Non-funding bottlenecks" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=0  fmt 0%
[209] E="Within-org fungibility" [note] | F="%" | G="input" | I:N="-" | P="GW guesstimate"
    H  entered values: H=0  fmt 0%
[211] C="Supplemental intervention-level adjustments" [note]
[212] E="Malaria morbidity" | F="%" | G="input" | I:N="-" | P="GW guesstimate" | Q="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[213] E="Short-term anemia effects" | F="%" | G="input" | I:N="-" | P="GW guesstimate" | Q="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[214] E="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)" | F="%" | G="input" | I:N="-" | P="GW guesstimate" | Q="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.02  fmt 0%
[215] E="Prevention of stillbirths" | F="%" | G="input" | I:N="-" | P="GW guesstimate" | Q="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[216] E="Investment of income increases" | F="%" | G="input" | I:N="-" | P="GW guesstimate" | Q="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.025  fmt 0%
[217] E="Treatment costs averted from prevention" | F="%" | G="input" | I:N="-" | P="GW guesstimate" | Q="GW's write-up on treatment costs averted by health-improving interventions"
    H  entered values: H=0.2  fmt 0%
[218] E="Rebound effects / decreased immunity development" | F="%" | G="input" | I:N="-" | P="GW guesstimate" | Q="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.04  fmt 0%
[219] E="Subnational adjustments" | F="%" | G="input" | I:N="-" | P="GW guesstimate" | Q="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.024  fmt 0%
[220] E="Marginal funding going to lower priority areas" [note] | F="%" | G="input" | H="-" | P="GW guesstimate" | Q="GW's subnational analysis of malaria burden"
    I:N  entered values: I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[221] E="Mosquito insecticide resistance in trials underlying our estimates" | F="%" | G="input" | I:N="-" | P="GW guesstimate" | Q="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.05  fmt 0%
[222] E="Differences in mosquito species" | F="%" | G="input" | I:N="-" | P="GW guesstimate" | Q="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.02  fmt 0%
[224] A="Leverage and funging adjustment"
[226] C="Probability of scenarios in the absence of philanthropic funding"
[227] E="Scenario 1: Domestic governments would replace philanthropic costs" [note] | F="%" | G="input" | H="-" | P="GW analysis"
    I:N  entered values: I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[228] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note] | F="%" | G="input" | H="-" | P="GW analysis"
    I:N  entered values: I=0.25, J=0.15, K=0.15, L=0.15, M=0.2, N=0.25  fmt 0%
[229] E="Scenario 3: Other upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note] | F="%" | G="input" | H="-" | P="GW analysis"
    I:N  entered values: I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[231] C="Proportion of the program that would still occur in each scenario"
[232] E="Scenario 1: Domestic governments would replace philanthropic costs" [note] | F="%" | G="input" | I:N="-" | P="GW analysis"
    H  entered values: H=1  fmt 0%
[233] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note] | F="%" | G="input" | I:N="-" | P="GW analysis"
    H  entered values: H=1  fmt 0%
[234] E="Scenario 4: Distributions would go unfunded" [note] | F="%" | G="input" | I:N="-" | P="GW analysis"
    H  entered values: H=0  fmt 0%
[236] C="Counterfactual value of spending from non-philanthropic actors"
[237] E="Counterfactual value per dollar spent by domestic governments on malaria programs" | F="UoV" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.005057  fmt 0.000
[238] E="Counterfactual value per dollar spent by the Global Fund or PMI" [note] | F="UoV" | G="input" | I:N="-" | P="GW analysis" | Q="GW's analysis of the counterfactual value of Global Fund spending"
    H  entered values: H=0.015433  fmt 0.000
```
