# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Malaria Consortium" | S="Malaria Consortium"
[2] I="Burkina Faso" | J="Chad" | K="Côte d'Ivoire" | L:O="DRC" | P="Mozambique" | Q:Y="Nigeria" | Z="South Sudan" | AA="Togo" | AB="Uganda"
[3] A="Inputs" | F="unit" | G="type" | H="Overall" | L="Haut-Katanga" | M="Haut-Lomami" | N="Lualaba" | O="Tanganyika" | P="Nampula" | Q="Bauchi" | R="Borno" | S="FCT (Abuja)" | T="Kebbi" | U="Kogi" | V="Nasarawa" | W="Oyo" | X="Plateau" | Y="Sokoto" | Z="Northern Bahr El Ghazal" | AB="Karamoja" | AD="Source" | AE="GW analysis and discussion"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AB  ='Main CEA'!F193   <- as written in F4
        values: F=xcash, H=-, I=13.31086766, J=14.65302985, K=8.518485599, L=10.22702529, M=11.22452985, N=12.20027136, O=12.82122216, P=8.764840478, Q=49.5320273, R=55.53456784, S=14.61278558, T=61.52736635, U=27.73213049, V=26.60101901, W=16.51671098, X=25.17766224, Y=55.98446773, Z=5.230381871, AA=8.013238575, AB=6.778067282
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" | F="$" | G="input" | H="-" | AD="Arbitrary value"
    I:AB  entered values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=17456907.13, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000  fmt "$"#,##0
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee" | F="%" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of Malaria Consortium's cost per SMC cycle administration"
    I:K,P:AB  entered values: I=0.8944838, J=0.90224903, K=0.906659, P=0.8944838, Q=0.81586554, R=0.8944838, S=0.8944838, T=0.8944838, U=0.8944838, V=0.8944838, W=0.8944838, X=0.8944838, Y=0.8944838, Z=0.91399685, AA=0.5014996177, AB=0.89331272  fmt 0%
    L:O  =$AA11   <- as written in L11  fmt 0%
        values: L=0.5014996177, M=0.5014996177, N=0.5014996177, O=0.5014996177
[12] E="Percentage of total costs covered by other philanthropic actors" | F="%" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of Malaria Consortium's cost per SMC cycle administration"
    I:K,P:AB  entered values: I=0, J=0, K=0, P=0, Q=0.08789232, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0.439374142, AB=0  fmt 0%
    L:O  =$AA12   <- as written in L12  fmt 0%
        values: L=0.439374142, M=0.439374142, N=0.439374142, O=0.439374142
[13] E="Percentage of total costs covered by domestic governments" | F="%" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of Malaria Consortium's cost per SMC cycle administration"
    I:K,P:AB  entered values: I=0.1055162, J=0.09775097, K=0.093341, P=0.1055162, Q=0.09624214, R=0.1055162, S=0.1055162, T=0.1055162, U=0.1055162, V=0.1055162, W=0.1055162, X=0.1055162, Y=0.1055162, Z=0.08600315, AA=0.0591262403, AB=0.10668728  fmt 0%
    L:O  =$AA13   <- as written in L13  fmt 0%
        values: L=0.0591262403, M=0.0591262403, N=0.0591262403, O=0.0591262403
[15] C="Cost per child covered"
[16] E="Cost per seasonal malaria chemoprevention (SMC) cycle administered" | F="$" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of Malaria Consortium's cost per SMC cycle administration"
    I,Q:Y,AA  entered values: I=1.641799, Q=0.884114, R=0.738607, S=1.517807, T=1.128167, U=1.361817, V=1.151538, W=1.808616, X=1.246252, Y=0.991878, AA=1.932602162  fmt "$"#,##0.00
    J  =2.15969*0.9   <- as written in J16  (pattern 1 of 6 in this row)  fmt "$"#,##0.00
        values: J=1.943721
    K  =2.80633*0.9   <- as written in K16  (pattern 2 of 6 in this row)  fmt "$"#,##0.00
        values: K=2.525697
    L:O  =max($I$16:$J$16,$Q$16:$Y$16,$AA$16)   <- as written in L16  (pattern 3 of 6 in this row)  fmt "$"#,##0.00
        values: L=1.943721, M=1.943721, N=1.943721, O=1.943721
    P  =2.3036866*0.9   <- as written in P16  (pattern 4 of 6 in this row)  fmt "$"#,##0.00
        values: P=2.07331794
    Z  =5.155467*0.9   <- as written in Z16  (pattern 5 of 6 in this row)  fmt "$"#,##0.00
        values: Z=4.6399203
    AB  =2.2058284*0.9   <- as written in AB16  (pattern 6 of 6 in this row)  fmt "$"#,##0.00
        values: AB=1.98524556
[17] E="Number of SMC cycles per year" | F="#" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of Malaria Consortium's cost per SMC cycle administration"
    I:AB  entered values: I=4.312275, J=4, K=5, L=4, M=4, N=4, O=4, P=4, Q=5, R=4, S=5, T=4, U=5, V=5, W=5, X=5, Y=4, Z=5, AA=4, AB=5  fmt #,##0.0
[19] A="Counterfactual malaria"
[21] C="Malaria mortalities among the SMC-eligible population"
[22] E="Malaria mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of malaria burden in SMC-eligible countries"
    I:P,Z,AB  entered values: I=6910, J=582, K=2780, L=2766, M=2408, N=1753, O=2509, P=3726, Z=99, AB=4689  fmt #,##0
    Q:Y  =FILTER('GBD estimates'!$BA$4:$BA$258,'GBD estimates'!$AV$4:$AV$258=Q$3,'GBD estimates'!$AU$4:$AU$258="Under 5")   <- Google-only formula recovered from the export wrapper, as in Q22; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: Q=6310.369098, R=1946.768516, S=2525.95462, T=3863.160124, U=1159.106488, V=2235.297195, W=2153.286251, X=4770.056621, Y=5952.332882
    AA  =FILTER('GBD estimates'!$S$4:$S$309,'GBD estimates'!$M$4:$M$309=AA$2,'GBD estimates'!$O$4:$O$309="<5 years")   <- Google-only formula recovered from the export wrapper, as in AA22; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: AA=2278.182123
[23] E="Early neonatal malaria mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of malaria burden in SMC-eligible countries"
    I:Z,AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AB=0  fmt #,##0
    AA  =FILTER('GBD estimates'!$S$4:$S$309,'GBD estimates'!$M$4:$M$309=AA$2,'GBD estimates'!$O$4:$O$309="0-6 days")   <- Google-only formula recovered from the export wrapper, as in AA23; the stored result is all the export keeps  fmt #,##0
        values: AA=0
[24] E="Late neonatal malaria mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of malaria burden in SMC-eligible countries"
    I:P,Z,AB  entered values: I=315, J=24, K=135, L=165, M=143, N=104, O=150, P=164, Z=7, AB=281  fmt #,##0
    Q:Y  =FILTER('GBD estimates'!$BA$4:$BA$258,'GBD estimates'!$AV$4:$AV$258=Q$3,'GBD estimates'!$AU$4:$AU$258="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q24; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: Q=159.3470041, R=95.61855998, S=143.5773073, T=129.0610436, U=69.97392707, V=102.3979599, W=117.5898727, X=256.0142374, Y=152.644696
    AA  =FILTER('GBD estimates'!$S$4:$S$309,'GBD estimates'!$M$4:$M$309=AA$2,'GBD estimates'!$O$4:$O$309="7-27 days")   <- Google-only formula recovered from the export wrapper, as in AA24; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: AA=96.25746212
[25] E="Post-neonatal malaria mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of malaria burden in SMC-eligible countries"
    I:P,Z,AB  entered values: I=2269, J=171, K=1048, L=1131, M=985, N=717, O=1026, P=1741, Z=48, AB=2056  fmt #,##0
    Q:Y  =FILTER('GBD estimates'!$BA$4:$BA$258,'GBD estimates'!$AV$4:$AV$258=Q$3,'GBD estimates'!$AU$4:$AU$258="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in Q25; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: Q=1316.323721, R=579.8918146, S=967.3492147, T=912.8296952, U=391.0566835, V=739.9298848, W=751.4804856, X=1789.39109, Y=1280.356355
    AA  =FILTER('GBD estimates'!$S$4:$S$309,'GBD estimates'!$M$4:$M$309=AA$2,'GBD estimates'!$O$4:$O$309="<1 year")-FILTER('GBD estimates'!$S$4:$S$309,'GBD estimates'!$M$4:$M$309=AA$2,'GBD estimates'!$O$4:$O$309="<28 days")   <- Google-only formula recovered from the export wrapper, as in AA25; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: AA=691.2779171
[26] E="Number of post-neonatal months of life in which children are under 1 year old" | F="#" | G="input" | I:AB="-"
    H  entered values: H=11  fmt 0
[27] E="Number of post-neonatal months of life in which children are under 3 months old" | F="#" | G="input" | I:AB="-"
    H  entered values: H=2  fmt 0
[29] C="Malaria mortality rate among the SMC-eligible population"
[30] E="Annual malaria mortality rate among people under age 5" | F="per 100k" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of malaria burden in SMC-eligible countries"
    I:K,Q:Z  entered values: I=335, J=293, K=295, Q=554, R=357, S=333, T=716, U=373, V=361, W=289, X=366, Y=588, Z=280  fmt 0
    L:P,AB  entered values: L=379, M=407, N=449, O=485, P=351, AB=248  fmt #,##0
    AA  =FILTER('GBD estimates'!$AD$4:$AD$54,'GBD estimates'!$X$4:$X$54=AA$2)   <- Google-only formula recovered from the export wrapper, as in AA30; the stored result is all the export keeps  fmt 0
        values: AA=194.2996635
[31] E="Total number of months of life in which children are under 5 years old" | F="#" | G="input" | I:AB="-"
    H  entered values: H=60  fmt 0
[32] E="Number of months of life in which children are under 3 months old" | F="#" | G="input" | I:AB="-"
    H  entered values: H=3  fmt 0
[33] E="Adjustment for malaria averted by ITN distributions not accounted for in GBD 2019" [note] | F="%" | G="input" | H="-" | AD="GW guesstimate"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=-0.05, R=-0.05, S=-0.3512063, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=0, AA=0, AB=0  fmt 0%
[35] C="Proportion of malaria mortalities that are among the SMC-eligible population"
[36] E="Total malaria mortalities per year" | F="#" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of malaria burden in SMC-eligible countries"
    I:P,Z,AB  entered values: I=11943, J=926, K=5829, L=3607, M=3140, N=2286, O=3272, P=9444, Z=135, AB=6280  fmt #,##0
    Q:Y  =FILTER('GBD estimates'!$BA$4:$BA$258,'GBD estimates'!$AV$4:$AV$258=Q$3,'GBD estimates'!$AU$4:$AU$258="All ages")   <- Google-only formula recovered from the export wrapper, as in Q36; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: Q=8241.349008, R=3790.634534, S=5429.375255, T=6060.643259, U=3106.693896, V=4403.622657, W=6495.373611, X=9889.762202, Y=8078.866903
    AA  =FILTER('GBD estimates'!$S$4:$S$309,'GBD estimates'!$M$4:$M$309=AA$2,'GBD estimates'!$O$4:$O$309="All ages")   <- Google-only formula recovered from the export wrapper, as in AA36; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: AA=5776.359003
[38] C="Malaria incidence among people under age 15"
[39] E="Malaria incidence among people under 5" [note] | F="per 100k" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of malaria burden in SMC-eligible countries"
    I:P,Z,AB  entered values: I=72800, J=47873, K=78599, L=76062, M=91107, N=96207, O=93495, P=82270, Z=46489, AB=90318  fmt #,##0
    Q:Y  =FILTER('GBD estimates'!$CA$4:$CA$105,'GBD estimates'!$BV$4:$BV$105=Q$3,'GBD estimates'!$BU$4:$BU$105="Under 5")   <- Google-only formula recovered from the export wrapper, as in Q39; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: Q=92549.9, R=66346.67, S=77203.83, T=98746.64, U=90253.5, V=72018.194, W=93840.62, X=77809.67, Y=69826.126
    AA  =FILTER('GBD estimates'!$AO$4:$AO$156,'GBD estimates'!$AI$4:$AI$156=AA$2,'GBD estimates'!$AK$4:$AK$156="<5 years")   <- Google-only formula recovered from the export wrapper, as in AA39; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: AA=63337.56905
[40] E="Malaria incidence among people age 5 to 14" | F="per 100k" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of malaria burden in SMC-eligible countries"
    I:P,Z,AB  entered values: I=30179, J=21805, K=32926, L=31197, M=37367, N=39459, O=38347, P=34580, Z=19498, AB=38439  fmt #,##0
    Q:Y  =FILTER('GBD estimates'!$CA$4:$CA$105,'GBD estimates'!$BV$4:$BV$105=Q$3,'GBD estimates'!$BU$4:$BU$105="5 to 14")   <- Google-only formula recovered from the export wrapper, as in Q40; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: Q=39110.878, R=29057.47, S=32687.145, T=40692.243, U=36989.745, V=30377.278, W=38318.27, X=33155.254, Y=30076.665
    AA  =FILTER('GBD estimates'!$AO$4:$AO$156,'GBD estimates'!$AI$4:$AI$156=AA$2,'GBD estimates'!$AK$4:$AK$156="5-14 years")   <- Google-only formula recovered from the export wrapper, as in AA40; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: AA=26979.99336
[42] A="Outcomes"
[44] C="Mortality reduction among people under age 5"
[45] E="Reduction in malaria incidence for children under age 5 targeted for SMC found in GiveWell's adjusted version of the Meremikwu et al. 2012 meta-analysis" [note] | F="%" | G="input" | I:AB="-" | AD="GW analysis" | AE="GW's report on seasonal malaria chemoprevention (SMC)"
    H  entered values: H=0.75  fmt 0%
[46] E="Estimated proportion of children targeted for SMC in trials that received SMC" | F="%" | G="input" | I:AB="-" | AD="GW analysis" | AE="GW's analysis of SMC coverage in trials"
    H  entered values: H=0.8977  fmt 0%
[47] E="Internal validity adjustment" [note] | F="%" | G="input" | I:AB="-" | AD="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[48] E="External validity adjustment" [note] | F="%" | G="input" | I:AB="-" | AD="GW guesstimate"
    H  entered values: H=0  fmt 0%
[49] E="Adjustment for lower effectiveness outside the Sahel region of Africa" [note] | F="%" | G="input" | H="-" | AD="GW analysis"
    I:AB  entered values: I=0, J=0, K=0, L=-0.25, M=-0.25, N=-0.25, O=-0.25, P=-0.25, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=-0.25  fmt 0%
[50] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note] | F="%" | G="input" | I:AB="-" | AD="GW guesstimate"
    H  entered values: H=1  fmt 0%
[51] E="Relative reduction in mortality rate due to vaccine rollout" | F="%" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of malaria mortality averted due to vaccine rollout"
    I:AB  entered values: I=-0.14, J=-0.02, K=-0.12, L=-0.11, M=-0.11, N=-0.11, O=-0.11, P=-0.17, Q=-0.11, R=-0.11, S=-0.11, T=-0.11, U=-0.11, V=-0.11, W=-0.11, X=-0.11, Y=-0.11, Z=-0.14, AA=-0.13, AB=-0.17  fmt 0%
[52] E="Indirect malaria deaths per direct malaria death" [note] | F="#" | G="input" | I:AB="-" | AD="GW guesstimate"
    H  entered values: H=0.75
[53] E="Proportion of annual malaria mortality that occurs during the SMC season" [note] | F="%" | G="input" | H="-" | AD="GW guesstimate"
    I:K,Q:AB  entered values: I=0.7, J=0.7, K=0.7, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7, Z=0.7, AA=0.7, AB=0.62  fmt 0%
    L:P  =AVERAGE(33%, 70%)   <- as written in L53  fmt 0%
        values: L=0.515, M=0.515, N=0.515, O=0.515, P=0.515
[55] C="Mortality reduction among people over age 5" [note]
[56] E="Reduction in malaria incidence among the SMC-eligible population found in Cisse et al. 2016" [note] | F="%" | G="input" | I:AB="-" | AD="Cisse et al. 2016"
    H  entered values: H=0.6  fmt 0%
[57] E="Reduction in malaria incidence among the population too old to be eligible for SMC found in Cisse et al. 2016" [note] | F="%" | G="input" | I:AB="-" | AD="Cisse et al. 2016"
    H  entered values: H=0.26  fmt 0%
[58] E="Adjustment for differences in program coverage and transmission intensity in the populations studied by the Cisse et al. 2016 trial and the populations targeted by grantee programs" [note] | F="%" | G="input" | I:AB="-" | AD="GW analysis" | AE="GW's analysis of the indirect effects of Malaria Consortium's SMC programs relative to Cisse et al. 2016"
    H  entered values: H=-0.6912579  fmt 0%
[60] C="Malaria prevalence reduction among people under age 15"
[61] E="National population under 5" | F="#" | G="input" | H="-" | AD="GBD 2021" [note]
    I:AB  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$B$4:$B$1992=I$2,'GBD estimates'!$D$4:$D$1992="<5 years")   <- Google-only formula recovered from the export wrapper, as in I61; the stored result is all the export keeps  fmt #,##0
        values: I=4106465, J=3635515, K=4354391, L=13560740, M=13560740, N=13560740, O=13560740, P=5179217, Q=37117842, R=37117842, S=37117842, T=37117842, U=37117842, V=37117842, W=37117842, X=37117842, Y=37117842, Z=1562334, AA=1172510, AB=7317718
[62] E="National population age 5 to 14" | F="#" | G="input" | H="-" | AD="GBD 2021" [note]
    I:AB  =FILTER('GBD estimates'!$H$4:$H$1992,'GBD estimates'!$B$4:$B$1992=I$2,'GBD estimates'!$D$4:$D$1992="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I62; the stored result is all the export keeps  fmt #,##0
        values: I=6265702, J=5379382, K=7217393, L=24438179, M=24438179, N=24438179, O=24438179, P=9086792, Q=64471220, R=64471220, S=64471220, T=64471220, U=64471220, V=64471220, W=64471220, X=64471220, Y=64471220, Z=2732617, AA=2136532, AB=12517987
[64] C="Long-term income increases for people under age 15"
[65] E="Increase in annual income per malaria case averted among people under age 15" [note] | F="%" | G="input" | I:AB="-" | AD="GW guesstimate" | AE="GW's analysis of malaria income effect size"
    H  entered values: H=0.0064543  fmt 0.0%
[66] E="Average number of years between receiving SMC and the beginning of long-term benefits" [note] | F="#" | G="input" | I:AB="-" | AD="GW guesstimate"
    H  entered values: H=12.5  fmt 0.0
[67] E="Discount rate for future benefits" | F="%" | G="input" | I:AB="-" | AD="GW analysis" | AE="GW's moral weights and discount rate"
    H  entered values: H=0.04  fmt 0.0%
[68] E="Expected number of years the long-term benefits of receiving SMC will last" [note] | F="#" | G="input" | I:AB="-" | AD="GW guesstimate"
    H  entered values: H=40  fmt 0
[69] E="Multiplier for resource sharing within households" [note] | F="#" | G="input" | I:AB="-" | AD="GW analysis" | AE="GW's analysis on estimating multiplier for benefits experienced by other household members"
    H  entered values: H=2  fmt #,##0
[71] A="Value of outcomes"
[73] C="Value of outcomes"
[74] E="Value assigned to averting a malaria-attributable death of a person under age 5" | F="UoV" | G="input" | I:AB="-" | AD="GW value judgment" | AE="GW's moral weights and discount rate"
    H  entered values: H=116.25262  fmt 0
[75] E="Value assigned to averting a malaria-attributable death of a person age 5 or older" | F="UoV" | G="input" | I:AB="-" | AD="GW value judgment" | AE="GW's moral weights and discount rate"
    H  entered values: H=73.1914  fmt 0
[76] E="Value assigned to doubling consumption for one person for one year" | F="UoV" | G="input" | I:AB="-" | AD="GW value judgment" | AE="GW's moral weights and discount rate"
    H  entered values: H=1  fmt 0.0
[77] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="input" | I:AB="-" | AD="GW value judgment" | AE="GW's moral weights and discount rate"
    H  =H76/ln(2)   <- as written in H77  fmt 0.0
        values: H=1.442695041
[79] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[81] C="Cost-effectiveness of GiveDirectly"
[82] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" [note] | F="UoV" | G="input" | I:AB="-" | AD="GW analysis" | AE="GW's CEA for GiveDirectly's unconditional cash transfers"
    H  entered values: H=0.0033545  fmt 0.000
[84] A="Adjustments"
[86] C="Supplemental grantee-level adjustments" [note]
[87] D="Risk of wastage"
[88] E="Double treatment" [note] | F="%" | G="input" | I:AB="-" | AD="GW guesstimate"
    H  entered values: H=0  fmt 0%
[89] E="Ineffective goods" [note] | F="%" | G="input" | I:AB="-" | AD="GW guesstimate"
    H  entered values: H=0  fmt 0%
[90] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" [note] | F="%" | G="input" | I:AB="-" | AD="GW guesstimate"
    H  entered values: H=0  fmt 0%
[91] D="Quality of monitoring and evaluation"
[92] E="Incomplete or unrepresentative monitoring results" [note] | F="%" | G="input" | I:AB="-" | AD="GW guesstimate"
    H  entered values: H=0  fmt 0%
[93] E="Biased monitoring results" [note] | F="%" | G="input" | I:AB="-" | AD="GW guesstimate"
    H  entered values: H=-0.02  fmt 0%
[94] D="Confidence in funds being used for intended purpose"
[95] E="Change of priorities" [note] | F="%" | G="input" | I:AB="-" | AD="GW guesstimate"
    H  entered values: H=-0.01  fmt 0%
[96] E="Non-funding bottlenecks" [note] | F="%" | G="input" | I:AB="-" | AD="GW guesstimate"
    H  entered values: H=0  fmt 0%
[97] E="Within-org fungibility" [note] | F="%" | G="input" | I:AB="-" | AD="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[99] C="Supplemental intervention-level adjustments" [note]
[100] E="Malaria morbidity" | F="%" | G="input" | I:AB="-" | AD="GW guesstimate" | AE="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[101] E="Short-term anemia effects" | F="%" | G="input" | I:AB="-" | AD="GW guesstimate" | AE="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[102] E="Investment of income increases" | F="%" | G="input" | I:AB="-" | AD="GW guesstimate" | AE="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.05  fmt 0%
[103] E="Treatment costs averted from prevention" | F="%" | G="input" | I:AB="-" | AD="GW guesstimate" | AE="GW's write-up on treatment costs averted by health-improving interventions"
    H  entered values: H=0.2  fmt 0%
[104] E="Serious adverse events due to side effects of treatment" | F="%" | G="input" | I:AB="-" | AD="GW guesstimate" | AE="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.006  fmt 0%
[105] E="Failure to ingest first day of treatment of SMC" | F="%" | G="input" | I:AB="-" | AD="GW guesstimate" | AE="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.035  fmt 0%
[106] E="Rebound effects / decreased immunity development" | F="%" | G="input" | I:AB="-" | AD="GW guesstimate" | AE="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.04  fmt 0%
[107] E="Drug resistance" | F="%" | G="input" | H="-" | AD="GW guesstimate" | AE="GW's supplemental intervention-level adjustments"
    I:AB  entered values: I=-0.04, J=-0.04, K=-0.04, L=-0.2, M=-0.2, N=-0.2, O=-0.2, P=-0.2, Q=-0.04, R=-0.04, S=-0.04, T=-0.04, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.04, Z=-0.04, AA=-0.04, AB=-0.2  fmt 0%
[108] E="Subnational adjustments" | F="%" | G="input" | I:AB="-" | AD="GW guesstimate" | AE="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.032  fmt 0%
[109] E="Marginal funding goes to lower priority areas" | F="%" | G="input" | H="-" | AD="GW guesstimate" | AE="GW's supplemental intervention-level adjustments"
    I:AB  entered values: I=-0.15, J=-0.1, K=-0.2, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=-0.05, AB=0  fmt 0%
[111] A="Leverage and funging adjustment"
[113] C="Probability of scenarios in the absence of philanthropic funding"
[114] E="Scenario 1: Domestic governments would replace the grantee's costs" [note] | F="%" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of leverage and funging risk for SMC"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt 0%
[115] E="Scenario 2: Global Fund and/or PMI would replace the grantee's costs" [note] | F="%" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of leverage and funging risk for SMC"
    I:AB  entered values: I=0.5, J=0.3, K=0.4, L=0.15, M=0.15, N=0.15, O=0.15, P=0.35, Q=0.2, R=0.1, S=0.1, T=0.2, U=0.1, V=0.2, W=0.2, X=0.2, Y=0.2, Z=0.15, AA=0.65, AB=0.4  fmt 0%
[116] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note] | F="%" | G="input" | H="-" | AD="GW analysis" | AE="GW's analysis of leverage and funging risk for SMC"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt 0%
[118] C="Proportion of the program that would still occur in each scenario"
[119] E="Scenario 1: Domestic governments would replace the grantee's costs" | F="%" | G="input" | I:AB="-" | AD="GW analysis"
    H  entered values: H=1  fmt 0%
[120] E="Scenario 2: Global Fund and/or PMI would replace the grantee's costs" | F="%" | G="input" | I:AB="-" | AD="GW analysis"
    H  entered values: H=1  fmt 0%
[121] E="Scenario 4: Distributions would go unfunded" | F="%" | G="input" | I:AB="-" | AD="GW analysis"
    H  entered values: H=0  fmt 0%
[123] C="Counterfactual value of spending from non-philanthropic actors"
[124] E="Counterfactual value per dollar spent by domestic governments on malaria programs" | F="UoV" | G="input" | I:AB="-" | AD="GW analysis" | AE="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.005057  fmt 0.000
[125] E="Counterfactual value per dollar spent by the Global Fund or PMI" [note] | F="UoV" | G="input" | I:AB="-" | AD="GW analysis" | AE="GW's analysis of the counterfactual value of Global Fund spending"
    H  entered values: H=0.015433  fmt 0.000
```
