# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation"
[2] I="Chad" | J="DRC" | K="Guinea" | L:M="Nigeria" | N="South Sudan" | O="Togo" | P="Uganda"
[3] A="Inputs" | F="unit" | G="type" | H="Overall" | L="GF states" [note] | M="PMI states" [note] | R="Source" | S="GW analysis and discussion"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:P  ='Main CEA'!F203   <- as written in F4
        values: F=xbenchmark, H=-, I=4.820299402, J=14.62902526, K=22.79223041, L=16.77873555, M=13.25042655, N=7.163000428, O=8.806165397, P=15.60303965
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" [note] | F="$" | G="input" | I:P="-" | R="Arbitrary value"
    H  entered values: H=1000000  fmt "$"#,##0
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee" [note] | F="%" | G="input" | H="-" | R="GW analysis" | S="GW's analysis of AMF cost per net [unpublished]" [note]
    I:P  entered values: I=0.9562847, J=0.9449092, K=0.9562847, L=0.9613383, M=0.9613383, N=0.936798, O=0.9595745, P=0.9553321  fmt 0%
[12] E="Percentage of total costs covered by other philanthropic actors" [note] | F="%" | G="input" | H="-" | R="GW analysis" | S="GW's analysis of AMF cost per net [unpublished]" [note]
    I  =K12   <- as written in I12  fmt 0%
        values: I=0
    J:P  entered values: J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[13] E="Percentage of total costs covered by domestic governments" [note] | F="%" | G="input" | H="-" | R="GW analysis" | S="GW's analysis of AMF cost per net [unpublished]" [note]
    I  =K13   <- as written in I13  fmt 0%
        values: I=0.0437153
    J:P  entered values: J=0.0550908, K=0.0437153, L=0.0386617, M=0.0386617, N=0.0632021, O=0.0404255, P=0.0446679  fmt 0%
[15] C="Cost per net"
[16] E="Total cost per insecticide-treated net (ITN) distributed" [note] | F="$" | G="input" | H="-" | R="GW analysis" | S="GW's analysis of AMF cost per net [unpublished]" [note]
    I  =K16   <- as written in I16  fmt "$"#,##0.00
        values: I=3.93785
    J:P  entered values: J=5.85033, K=3.93785, L=4.34117, M=4.34117, N=5.32824, O=3.66624, P=4.44504  fmt "$"#,##0.00
[18] A="Outputs"
[20] C="Net usage"
[21] E="Proportion of distributed nets that were used in trials from the Pryce et al. 2018 meta-analysis" [note] | F="%" | G="input" | I:P="-" | R="GW analysis" | S="Updated GiveWell summary of ITN RCTs"
    H  entered values: H=0.7  fmt 0%
[22] E="Adjustment for net usage in program contexts" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=-0.1  fmt 0%
[24] C="Net coverage"
[25] E="Number of people sleeping under each used net" [note] | F="#" | G="input" | H="-" | R="GW analysis" | S="GW's analysis of the number of people covered per net"
    I:P  entered values: I=1.93645, J=2.15114, K=1.99095, L=1.93645, M=1.93645, N=1.93645, O=1.72163, P=1.76505  fmt #,##0.0
[27] C="Age distribution of population"
[28] E="Total national population" | F="#" | G="input" | H="-" | R="GBD 2019"
    I:P  =FILTER('GBD estimates'!$H$4:$H$2400,'GBD estimates'!$B$4:$B$2400=I$2,'GBD estimates'!$D$4:$D$2400="All Ages")   <- Google-only formula recovered from the export wrapper, as in I28; the stored result is all the export keeps  fmt #,##0
        values: I=16398859.74, J=87670443.78, K=12643148.93, L=214823785.7, M=214823785.7, N=9282963.047, O=7921526.585, P=41117856.24
[29] E="National population under age 5" | F="#" | G="input" | H="-" | R="GBD 2019"
    I:P  =FILTER('GBD estimates'!$H$4:$H$2400,'GBD estimates'!$B$4:$B$2400=I$2,'GBD estimates'!$D$4:$D$2400="Under 5")   <- Google-only formula recovered from the export wrapper, as in I29; the stored result is all the export keeps  fmt #,##0
        values: I=3332666.562, J=13629465.15, K=2143394.877, L=33521637.83, M=33521637.83, N=1516375.155, O=1114855.207, P=7089749.816
[30] E="National population age 5-14" | F="#" | G="input" | H="-" | R="GBD 2019"
    I:P  =FILTER('GBD estimates'!$H$4:$H$2400,'GBD estimates'!$B$4:$B$2400=I$2,'GBD estimates'!$D$4:$D$2400="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I30; the stored result is all the export keeps  fmt #,##0
        values: I=4977421.002, J=24065680.16, K=3569794.5, L=60226436.53, M=60226436.53, N=2652127.884, O=2032780.787, P=11987722.12
[32] A="Effective coverage years provided per net"
[34] C="Net coverage years lost to attrition"
[35] E="Percentage of nets remaining in use two years after the CTN distributions in trials from the Pryce et al. 2018 meta-analysis" [note] | F="%" | G="input" | I:P="-" | R="GW analysis" | S="GW's model of ITN coverage years compared to CTNs"
    H  entered values: H=1  fmt 0%
[36] E="Average percentage of nets remaining in use during the 1st year after an ITN distribution" | F="%" | G="input" | I:P="-" | R="GW analysis" | S="GW's model of ITN coverage years compared to CTNs"
    H  entered values: H=0.9539455  fmt 0%
[37] E="Average percentage of nets remaining in use during the 2nd year after an ITN distribution" | F="%" | G="input" | I:P="-" | R="GW analysis" | S="GW's model of ITN coverage years compared to CTNs"
    H  entered values: H=0.8345774  fmt 0%
[38] E="Average percentage of nets remaining in use during the 3rd year after an ITN distribution" | F="%" | G="input" | I:P="-" | R="GW analysis" | S="GW's model of ITN coverage years compared to CTNs"
    H  entered values: H=0.6935533  fmt 0%
[40] C="Net coverage years lost due to physical decay"
[41] E="Percentage of remaining nets lost due to physical damage at the midpoint of the 1st year after an ITN distribution" | F="%" | G="input" | I:P="-" | R="GW analysis" | S="GW's model of ITN coverage years compared to CTNs"
    H  entered values: H=0.0346098  fmt 0%
[42] E="Percentage of remaining nets lost due to physical damage at the midpoint of the 2nd year after an ITN distribution" | F="%" | G="input" | I:P="-" | R="GW analysis" | S="GW's model of ITN coverage years compared to CTNs"
    H  entered values: H=0.1536925  fmt 0%
[43] E="Percentage of remaining nets lost due to physical damage at the midpoint of the 3rd year after an ITN distribution" | F="%" | G="input" | I:P="-" | R="GW analysis" | S="GW's model of ITN coverage years compared to CTNs"
    H  entered values: H=0.3453212  fmt 0%
[44] E="Ratio of physical net decay in trials of CTN distributions from the Pryce et al. 2018 meta-analysis compared to physical net decay from grantee ITN distributions" [note] | F="%" | G="input" | I:P="-" | R="GW analysis" | S="GW's model of ITN coverage years compared to CTNs"
    H  entered values: H=0.33  fmt 0%
[46] C="Net coverage years lost due to insecticide decay"
[47] E="Proportion of net coverage lost due to insecticide decay for CTNs distributed in trials from the Pryce et al. 2018 meta-analysis" [note] | F="%" | G="input" | I:P="-" | R="GW analysis" | S="GW's model of ITN coverage years compared to CTNs"
    H  entered values: H=0  fmt 0%
[48] E="Proportion of net coverage lost due to insecticide decay for ITNs distributed in grantee distributions" [note] | F="%" | G="input" | I:P="-" | R="GW analysis" | S="GW's model of ITN coverage years compared to CTNs"
    H  entered values: H=0  fmt 0%
[50] C="Trial-equivalent coverage years provided per distributed net"
[51] E="Effective net coverage years provided by a CTN distributed in a trial from the Pryce et al. 2018 meta-analysis (reference value)" | F="#" | G="input" | I:P="-" | R="Arbitrary value"
    H  entered values: H=1  fmt 0.00
[53] C="Adjustment for generic ITNs"
[54] E="Adjustment for reduced net coverage provided by generic ITNs" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=-0.15  fmt 0%
[56] C="Breakdown of net types purchased for distributions"
[57] E="Expected proportion of ITNs purchased that are generic ITNs" | F="%" | G="input" | I:P="-" | R="GW analysis" | S="GW's analysis of AMF net purchases by net type"
    H  entered values: H=0.465547  fmt 0%
[59] C="Adjustment for lower net durability in DRC"
[60] E="Adjustment for lower net durability in DRC than in other countries" [note] | F="%" | G="input" | H:I="-" | K:P="-" | R="GW analysis" | S="GW's analysis of DRC net durability"
    J  entered values: J=-0.1737044  fmt 0%
[62] C="Extrapolated net decay rate over a six-year period"
[63] E="Effective coverage years provided per net in the 4th year after a grantee ITN distribution" | F="#" | G="input" | I:P="-" | R="GW analysis" | S="GW's model of ITN coverage years compared to CTNs"
    H  entered values: H=0.218549  fmt 0.00
[64] E="Effective coverage years provided per net in the 5th year after a grantee ITN distribution" | F="#" | G="input" | I:P="-" | R="GW analysis" | S="GW's model of ITN coverage years compared to CTNs"
    H  entered values: H=0.065935  fmt 0.00
[65] E="Effective coverage years provided per net in the 6th year after a grantee ITN distribution" | F="#" | G="input" | I:P="-" | R="GW analysis" | S="GW's model of ITN coverage years compared to CTNs"
    H  entered values: H=0.010989  fmt 0.00
[67] C="Adjusted net decay rate adjusted for lower net durability in DRC"
[68] E="Adjustment for lower effective coverage years provided in the 1st year after a grantee ITN distribution in DRC" | F="%" | G="input" | H:I="-" | K:P="-" | R="GW analysis" | S="GW's analysis of DRC net durability"
    J  entered values: J=-0.1165152  fmt 0%
[69] E="Adjustment for lower effective coverage years provided in the 2nd year after a grantee ITN distribution in DRC" | F="%" | G="input" | H:I="-" | K:P="-" | R="GW analysis" | S="GW's analysis of DRC net durability"
    J  entered values: J=-0.1609735  fmt 0%
[70] E="Adjustment for lower effective coverage years provided in the 3rd year after a grantee ITN distribution in DRC" | F="%" | G="input" | H:I="-" | K:P="-" | R="GW analysis" | S="GW's analysis of DRC net durability"
    J  entered values: J=-0.3246594  fmt 0%
[72] C="Changes in net distribution intervals"
[73] E="Standard number of months between ITN distributions as modeled in this CEA" | F="#" | G="input" | I:P="-"
    H  entered values: H=36  fmt 0
[74] E="Expected number of months between the previous net distribution and the upcoming distribution in the absence of a grant" [note] | F="#" | G="input" | H:I="-" | K:L="-" | O:P="-" | R="GW analysis"
    J,M:N  entered values: J=42, M=45, N=45  fmt 0
[75] E="Expected number of months between the previous net distribution and the upcoming distribution if a grant is made" | F="#" | G="input" | H:I="-" | K:L="-" | O:P="-" | R="GW analysis"
    J,M:N  entered values: J=33, M=36, N=35  fmt 0
[77] C="Residual net retention and discard rate"
[78] E="Proportion of residual nets that is retained at start of a new distribution" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[79] E="Proportion of residual nets that is discarded at start of a new distribution" | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[80] E="Proportion of net durability studies that capture contributions from residual nets" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[82] A="Counterfactual malaria mortality and incidence"
[84] C="Population estimates"
[85] E="Population age 1-11 months (2019)" | F="#" | G="input" | H="-" | R="GBD 2019"
    I:K,N:P  =FILTER('GBD estimates'!$H$4:$H$2400,'GBD estimates'!$B$4:$B$2400=I$2,'GBD estimates'!$D$4:$D$2400="Post neonatal")   <- Google-only formula recovered from the export wrapper, as in I85; the stored result is all the export keeps  fmt #,##0
        values: I=679765.5845, J=2588275.621, K=418381.7553, N=312473.8751, O=209954.9274, P=1389726.819
    L:M  entered values: L=3254748, M=1982320  fmt #,##0
[86] E="Population age 12-59 months (2019)" | F="#" | G="input" | H="-" | R="GBD 2019"
    I:K,N:P  =FILTER('GBD estimates'!$H$4:$H$2400,'GBD estimates'!$B$4:$B$2400=I$2,'GBD estimates'!$D$4:$D$2400="1 to 4")   <- Google-only formula recovered from the export wrapper, as in I86; the stored result is all the export keeps  fmt #,##0
        values: I=2593740.178, J=10821148.61, K=1689051.292, N=1176806.224, O=887125.4327, P=5581405.246
    L:M  entered values: L=12757890, M=7939853  fmt #,##0
[88] C="Baseline malaria mortality"
[89] E="Annual malaria mortality rate among 1-11-month-olds (2019)" | F="per 100k" | G="input" | H="-" | R="GBD 2019"
    I:K,N:P  =FILTER('GBD estimates'!$AY$4:$AY$2400,'GBD estimates'!$AS$4:$AS$2400=I$2,'GBD estimates'!$AU$4:$AU$2400="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I89; the stored result is all the export keeps  fmt #,##0
        values: I=206.3169556, J=676.6709689, K=597.0245755, N=633.5822854, O=273.9085238, P=535.9722374
    L:M  entered values: L=279.38, M=339.26  fmt #,##0
[90] E="Annual malaria mortality rate among 12-59-month-olds (2019)" | F="per 100k" | G="input" | H="-" | R="GBD 2019"
    I:K,N:P  =FILTER('GBD estimates'!$AY$4:$AY$2400,'GBD estimates'!$AS$4:$AS$2400=I$2,'GBD estimates'!$AU$4:$AU$2400="1-4 YEARS")   <- Google-only formula recovered from the export wrapper, as in I90; the stored result is all the export keeps  fmt #,##0
        values: I=112.3965653, J=216.900166, K=310.5104231, N=150.1960967, O=137.8812522, P=160.1204666
    L:M  entered values: L=268.21, M=278.52  fmt #,##0
[92] C="Adjusting for deaths averted by seasonal malaria chemoprevention (SMC)" [note]
[93] E="Target population of 3-59 month-olds for seasonal malaria chemoprevention programs (SMC)" | F="#" | G="input" | H:K="-" | N="-" | P="-" | R="GW analysis & Malaria Consortium" | S="GW's analysis of Nigerian state-level population estimates"
    L:M,O  entered values: L=6450000, M=8960943, O=490000  fmt #,##0
[94] E="Proportion of total population age 1-59 months living in areas where SMC is implemented" | F="%" | G="input" | H:M="-" | O:P="-" | R="GW guesstimate"
    N  entered values: N=0.3  fmt 0%
[95] E="Probability that available bed nets would be targeted across the country evenly in the absence of grantee support" | F="%" | G="input" | H:N="-" | P="-" | R="GW guesstimate"
    O  entered values: O=0.7  fmt 0%
[96] E="Probability that available bed nets would be targeted at non-SMC areas in the absence of grantee support" | F="%" | G="input" | H:N="-" | P="-" | R="GW guesstimate"
    O  entered values: O=0.3  fmt 0%
[97] E="Malaria-attributable deaths averted by SMC per year among 1-59-month-olds living in areas where SMC is implemented" [note] | F="per 1k" | G="input" | H="-" | R="GW analysis" [note]
    I:P  entered values: I=0.91339, J=0, K=0, L=1.57538, M=1.57538, N=1.44814, O=1.15931, P=0  fmt 0.0
[99] C="Malaria incidence among people under age 15"
[100] E="Malaria incidence among people under age 5" | F="per 100k" | G="input" | H="-" | R="GBD 2019"
    I,L:M  entered values: I=22099.69987, L=61766.0557, M=75404.46357  fmt #,##0
    J:K,N:P  =FILTER('GBD estimates'!$BU$4:$BU$2400,'GBD estimates'!$BO$4:$BO$2400=J$2,'GBD estimates'!$BQ$4:$BQ$2400="<5 years")   <- Google-only formula recovered from the export wrapper, as in J100; the stored result is all the export keeps  fmt #,##0
        values: J=87914.33967, K=71510.2768, N=58925.09826, O=73532.86785, P=65525.52366
[101] E="Malaria incidence among people age 5 to 14" | F="per 100k" | G="input" | H="-" | R="GBD 2019"
    I,L:M  entered values: I=22099.69987, L=26873.55512, M=32080.31149  fmt #,##0
    J:K,N:P  =FILTER('GBD estimates'!$BU$4:$BU$2400,'GBD estimates'!$BO$4:$BO$2400=J$2,'GBD estimates'!$BQ$4:$BQ$2400="5-14 years")   <- Google-only formula recovered from the export wrapper, as in J101; the stored result is all the export keeps  fmt #,##0
        values: J=35845.96564, K=29839.07359, N=24977.74508, O=30845.0741, P=27394.99883
[103] A="Insecticide resistance adjustment"
[105] C="Resistance to pyrethroid insecticides"
[106] E="Average mosquito mortality rate found in pyrethroid bioassays (2015-2019)" | F="%" | G="input" | H="-" | R="GW analysis" | S="GW's insecticide resistance analysis"
    I:P  entered values: I=0.2369133, J=0.5206558, K=0.7017647, L=0.7498112, M=0.7498112, N=0.517, O=0.2285474, P=0.4379605  fmt 0%
[107] E="Average year pyrethroid bioassays were conducted" | F="year" | G="input" | H="-" | R="GW analysis" | S="GW's insecticide resistance analysis"
    I:P  entered values: I=2014.93, J=2016.56, K=2016.97, L=2017.41, M=2017.41, N=2020, O=2015.47, P=2016.11  fmt 0
[108] E="Expected year of ITN distribution" | F="year" | G="input" | H="-" | R="Against Malaria Foundation"
    I:P  entered values: I=2026, J=2024, K=2025, L=2023, M=2023, N=2023, O=2023, P=2023  fmt 0
[109] E="Expected annual change in mosquito mortality rates over time" [note] | F="ppt" | G="input" | I:P="-" | R="WHO Global report on insecticide resistance in malaria vectors: 2010-2016"
    H  =-0.05/6   <- as written in H109  fmt 0.00%
        values: H=-0.008333333333
[111] C="Role of insecticide in the protective effect of nets"
[112] E="Proportion of the protective effect of ITNs that is due to the physical barrier of the net" | F="%" | G="input" | I:P="-" | R="GW analysis" | S="GW's insecticide resistance analysis"
    H  entered values: H=0.2702179  fmt 0%
[114] C="Resistance to pyrethroid insecticides plus a piperonyl-butoxide (PBO) synergist"
[115] E="Average mosquito mortality rate found in bioassays of pyrethroid plus PBO (2015-2019)" | F="%" | G="input" | H="-" | R="GW analysis" | S="GW's insecticide resistance analysis"
    I:P  entered values: I=0.54575, J=0.9597, K=0.8975, L=0.9255039, M=0.9255039, N=0.9563198, O=0.928, P=0.9541395  fmt 0%
[116] E="Average mosquito mortality rate found in the same bioassays of pyrethroid only" | F="%" | G="input" | H="-" | R="GW analysis" | S="GW's insecticide resistance analysis"
    I:P  entered values: I=0.4292125, J=0.5559, K=0.6, L=0.691197, M=0.691197, N=0.5614558, O=0.1115, P=0.5084116  fmt 0%
[117] E="Proportion of bioassay test sites with confirmed pyrethroid insecticide resistance (2015-2019)" | F="%" | G="input" | H="-" | R="GW analysis" | S="GW's insecticide resistance analysis"
    I:P  entered values: I=1, J=0.8051948, K=0.7647059, L=0.6246787, M=0.6246787, N=0.8873604, O=1, P=0.9868421  fmt 0%
[118] E="Proportion of test sites detected to have relevant resistance mechanism (2015-2019)" [note] | F="%" | G="input" | H="-" | R="GW analysis" | S="GW's insecticide resistance analysis"
    I:P  entered values: I=0.7142857, J=1, K=0.7916667, L=0.7916667, M=0.7916667, N=0.9166667, O=0.7916667, P=0.8333333  fmt 0%
[120] C="Resistance to insecticides used in other Dual AI nets"
[121] E="Reduction in effectiveness due to insecticide resistance with chlorfenapyr nets" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=0  fmt 0%
[123] C="Breakdown of nets purchased" [note]
[124] E="Expected proportion of PBO nets purchased for distributions" | F="%" | G="input" | H="-" | R="GW guesstimate"
    I:P  entered values: I=0.3, J=0.5, K=0.3, L=1, M=1, N=0.19, O=0.5, P=1  fmt 0%
[125] E="Expected proportion of chlorfenapyr nets purchased for distributions" | F="%" | G="input" | H="-" | R="GW guesstimate"
    I:P  entered values: I=0, J=0.45, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[126] E="Expected proportion of other Dual AI nets purchased for distributions" | F="%" | G="input" | H="-" | R="GW guesstimate"
    I:P  entered values: I=0, J=0.05, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[127] E="Expected proportion of standard ITNs purchased for distributions" | F="%" | G="input" | H="-" | R="GW guesstimate"
    I:P  =1-SUM(I124:I126)   <- as written in I127  fmt 0%
        values: I=0.7, J=0, K=0.7, L=0, M=0, N=0.81, O=0.5, P=0
[129] A="Outcomes"
[131] C="Mortality reduction among people under age 5"
[132] E="Reduction in malaria incidence for children under age 5 receiving nets found in the Pryce et al. 2018 meta-analysis" [note] | F="%" | G="input" | I:P="-" | R="Pryce et al. 2018"
    H  entered values: H=0.45  fmt 0%
[133] E="Internal validity adjustment" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[134] E="External validity adjustment" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[135] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=1  fmt 0%
[136] E="Indirect malaria deaths per direct malaria death" [note] | F="#" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=0.75
[137] E="Baseline proportion of 1-59-month-old children sleeping under nets" [note] | F="%" | G="input" | H="-" | R="GBD 2019"
    I:P  entered values: I=0.313, J=0.591, K=0.586, L=0.51, M=0.471, N=0.494, O=0.795, P=0.704  fmt 0%
[139] C="Mortality reduction among people age 5 and older"
[140] E="Malaria deaths among people under age 5 per year" | F="#" | G="input" | H="-" | R="GBD 2019"
    I:K,N:P  =FILTER('GBD estimates'!$BJ$4:$BJ$2400,'GBD estimates'!$BD$4:$BD$2400=I$2,'GBD estimates'!$BF$4:$BF$2400="<5 years")   <- Google-only formula recovered from the export wrapper, as in I140; the stored result is all the export keeps  fmt #,##0
        values: I=4525.732446, J=44077.9481, K=8181.102532, N=4010.303592, O=1880.407943, P=17385.76538
    L:M  entered values: L=44919.36, M=30014.76  fmt #,##0
[141] E="Total malaria deaths per year across all age groups" | F="#" | G="input" | H="-" | R="GBD 2019"
    I:K,N:P  =FILTER('GBD estimates'!$BJ$4:$BJ$2400,'GBD estimates'!$BD$4:$BD$2400=I$2,'GBD estimates'!$BF$4:$BF$2400="All ages")   <- Google-only formula recovered from the export wrapper, as in I141; the stored result is all the export keeps  fmt #,##0
        values: I=7194.19944, J=57160.15456, K=11336.50112, N=5109.313152, O=5436.187861, P=22586.59252
    L:M  entered values: L=77647.61, M=55752.71  fmt #,##0
[142] E="Relative efficacy of ITNs for reducing mortality of people age 5 and older" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=0.8  fmt 0%
[144] C="Long-term income increases for people under age 15"
[145] E="Increase in annual income per malaria case averted among people under age 15" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate" | S="GW's analysis of malaria developement effects size"
    H  entered values: H=0.0058088  fmt 0.0%
[146] E="Average number of years between nets being distributed and the beginning of long term benefits" [note] | F="#" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=10
[147] E="Discount rate for future benefits" | F="%" | G="input" | I:P="-" | R="GW analysis" | S="GW's moral weights and discount rate"
    H  entered values: H=0.04  fmt 0.0%
[148] E="Expected number of years the long-term benefits of receiving nets will last" [note] | F="#" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=40
[149] E="Multiplier for resource sharing within households" [note] | F="#" | G="input" | I:P="-" | R="GW analysis" | S="GW's analysis on estimating multiplier for benefits experienced by other household members"
    H  entered values: H=2
[151] A="Value of outcomes"
[153] C="Value of outcomes"
[154] E="Value assigned to averting a malaria-attributable death of a person under age 5" | F="UoV" | G="input" | I:P="-" | R="GW value judgment" | S="GW's moral weights and discount rate"
    H  entered values: H=116.25262  fmt 0
[155] E="Value assigned to averting a malaria-attributable death of a person age 5 or older" | F="UoV" | G="input" | I:P="-" | R="GW value judgment" | S="GW's moral weights and discount rate"
    H  entered values: H=73.1914  fmt 0
[156] E="Value assigned to doubling consumption for one person for one year" | F="UoV" | G="input" | I:P="-" | R="GW value judgment" | S="GW's moral weights and discount rate"
    H  entered values: H=1  fmt 0.0
[157] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="input" | I:P="-" | R="GW value judgment" | S="GW's moral weights and discount rate"
    H  =H156/ln(2)   <- as written in H157  fmt 0.0
        values: H=1.442695041
[159] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[161] C="Cost-effectiveness benchmark"
[162] E="Units of value per dollar spent, benchmark" | F="UoV" | G="input" | I:P="-" | R="GW analysis" | S="GWs benchmark for evaluating cost effectiveness"
    H  entered values: H=0.00333  fmt 0.000
[164] A="Adjustments"
[166] C="Supplemental grantee-level adjustments" [note]
[167] D="Risk of wastage"
[168] E="Double treatment" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=0  fmt 0%
[169] E="Ineffective goods" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=0  fmt 0%
[170] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=0  fmt 0%
[171] D="Quality of monitoring and evaluation"
[172] E="Misappropriation without monitoring results" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=-0.02  fmt 0%
[173] E="False monitoring results" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=-0.02  fmt 0%
[174] D="Confidence in funds being used for intended purpose"
[175] E="Change of priorities" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=0  fmt 0%
[176] E="Non-funding bottlenecks" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=0  fmt 0%
[177] E="Within-org fungibility" [note] | F="%" | G="input" | I:P="-" | R="GW guesstimate"
    H  entered values: H=0  fmt 0%
[179] C="Supplemental intervention-level adjustments" [note]
[180] E="Malaria morbidity" | F="%" | G="input" | I:P="-" | R="GW guesstimate" | S="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[181] E="Short-term anemia effects" | F="%" | G="input" | I:P="-" | R="GW guesstimate" | S="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[182] E="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)" | F="%" | G="input" | I:P="-" | R="GW guesstimate" | S="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.02  fmt 0%
[183] E="Prevention of stillbirths" | F="%" | G="input" | I:P="-" | R="GW guesstimate" | S="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[184] E="Investment of income increases" | F="%" | G="input" | I:P="-" | R="GW guesstimate" | S="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.025  fmt 0%
[185] E="Treatment costs averted from prevention" | F="%" | G="input" | I:P="-" | R="GW guesstimate" | S="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.2  fmt 0%
[186] E="Rebound effects / decreased immunity development" | F="%" | G="input" | I:P="-" | R="GW guesstimate" | S="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.04  fmt 0%
[187] E="Subnational adjustments" | F="%" | G="input" | I:P="-" | R="GW guesstimate" | S="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.024  fmt 0%
[188] E="Marginal funding going to lower priority areas" [note] | F="%" | G="input" | H="-" | R="GW guesstimate" | S="GW's supplemental intervention-level adjustments"
    I:P  entered values: I=0, J=-0.05, K=-0.15, L=-0.05, M=-0.05, N=-0.15, O=-0.15, P=-0.15  fmt 0%
[189] E="Mosquito insecticide resistance in trials underlying our estimates" | F="%" | G="input" | I:P="-" | R="GW guesstimate" | S="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.05  fmt 0%
[190] E="Differences in mosquito species" | F="%" | G="input" | I:P="-" | R="GW guesstimate" | S="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.02  fmt 0%
[192] A="Leverage and funging adjustment"
[194] C="Probability of scenarios in the absence of philanthropic funding"
[195] E="Scenario 1: Domestic governments would replace philanthropic costs" [note] | F="%" | G="input" | H="-" | R="GW analysis"
    I:P  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[196] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note] | F="%" | G="input" | H="-" | R="GW analysis"
    I:P  entered values: I=0.4, J=0.2, K=0.35, L=0.35, M=0.2, N=0.15, O=0.6, P=0.4  fmt 0%
[197] E="Scenario 3: Other upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note] | F="%" | G="input" | H="-" | R="GW analysis"
    I:P  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[199] C="Proportion of the program that would still occur in each scenario"
[200] E="Scenario 1: Domestic governments would replace philanthropic costs" [note] | F="%" | G="input" | I:P="-" | R="GW analysis"
    H  entered values: H=1  fmt 0%
[201] E="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note] | F="%" | G="input" | I:P="-" | R="GW analysis"
    H  entered values: H=1  fmt 0%
[202] E="Scenario 4: Distributions would go unfunded" [note] | F="%" | G="input" | I:P="-" | R="GW analysis"
    H  entered values: H=0  fmt 0%
[204] C="Counterfactual value of spending from non-philanthropic actors"
[205] E="Counterfactual value per dollar spent by domestic governments" | F="UoV" | G="input" | I:P="-" | R="GW analysis" | S="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.005057  fmt 0.000
[206] E="Counterfactual value per dollar spent by the Global Fund or PMI" [note] | F="UoV" | G="input" | I:P="-" | R="GW analysis" | S="GW's analysis of the counterfactual value of Global Fund spending"
    H  entered values: H=0.015433  fmt 0.000
```
