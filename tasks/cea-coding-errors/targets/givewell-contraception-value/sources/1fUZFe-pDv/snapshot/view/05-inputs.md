# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Malaria Consortium" | R="Malaria Consortium"
[2] I="Burkina Faso" | J="Chad" | K:N="DRC" | O="Mozambique" | P:X="Nigeria" | Y="Togo" | Z="Uganda"
[3] A="Inputs" | F="unit" | G="type" | H="Overall" | K="Haut-Katanga" | L="Haut-Lomami" | M="Lualaba" | N="Tanganyika" | O="Nampula" | P="Bauchi" | Q="Borno" | R="FCT (Abuja)" | S="Kebbi" | T="Kogi" | U="Nasarawa" | V="Oyo" | W="Plateau" | X="Sokoto" | Z="Karamoja" | AB="Source" | AC="GW analysis and discussion"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:Z  ='Main CEA'!F191   <- as written in F4
        values: F=xbenchmark, H=-, I=18.0174674, J=8.019128417, K=7.852125556, L=9.246029712, M=9.101271824, N=12.5733096, O=11.49583583, P=21.23317512, Q=18.02657078, R=16.09673298, S=29.42816881, T=21.04785894, U=22.32938367, V=24.33012971, W=16.04591397, X=29.83296948, Y=10.567669, Z=10.36078258
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" | F="$" | G="input" | I:Z="-" | AB="Arbitrary value"
    H  entered values: H=1000000  fmt "$"#,##0
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee" | F="%" | G="input" | H="-" | AB="GW analysis" | AC="GW's analysis of Malaria Consortium's cost per SMC cycle administration"
    I:Z  entered values: I=0.8872139, J=0.8943595, K=0.8943595, L=0.8943595, M=0.8943595, N=0.8943595, O=0.8943595, P=0.8604484, Q=0.8604484, R=0.8604484, S=0.8604484, T=0.8604484, U=0.8604484, V=0.8604484, W=0.8604484, X=0.8604484, Y=0.874083, Z=0.8943595  fmt 0%
[12] E="Percentage of total costs covered by other philanthropic actors" | F="%" | G="input" | H="-" | AB="GW analysis" | AC="GW's analysis of Malaria Consortium's cost per SMC cycle administration"
    I:Z  entered values: I=0.0081278, J=0, K=0, L=0, M=0, N=0, O=0, P=0.0384031, Q=0.0384031, R=0.0384031, S=0.0384031, T=0.0384031, U=0.0384031, V=0.0384031, W=0.0384031, X=0.0384031, Y=0.0244652, Z=0  fmt 0%
[13] E="Percentage of total costs covered by domestic governments" | F="%" | G="input" | H="-" | AB="GW analysis" | AC="GW's analysis of Malaria Consortium's cost per SMC cycle administration"
    I:Z  entered values: I=0.1046583, J=0.1056405, K=0.1056405, L=0.1056405, M=0.1056405, N=0.1056405, O=0.1056405, P=0.1011485, Q=0.1011485, R=0.1011485, S=0.1011485, T=0.1011485, U=0.1011485, V=0.1011485, W=0.1011485, X=0.1011485, Y=0.1014518, Z=0.1056405  fmt 0%
[15] C="Cost per child covered"
[16] E="Cost per seasonal malaria chemoprevention (SMC) cycle administered" | F="$" | G="input" | H="-" | AB="GW analysis" | AC="GW's analysis of Malaria Consortium's cost per SMC cycle administration"
    I:Z  entered values: I=1.47763, J=1.81008, K=1.81008, L=1.81008, M=1.81008, N=1.81008, O=1.81008, P=1.40255, Q=1.40255, R=1.40255, S=1.40255, T=1.40255, U=1.40255, V=1.40255, W=1.40255, X=1.40255, Y=1.49507, Z=1.81008  fmt "$"#,##0.00
[17] E="Number of SMC cycles per year" | F="#" | G="input" | H="-" | AB="GW analysis" | AC="GW's analysis of the number of SMC cycles delivered per year"
    I:Z  entered values: I=4.3, J=4, K=4, L=4, M=4, N=4, O=4, P=4, Q=4, R=5, S=4, T=5, U=5, V=5, W=5, X=4, Y=4, Z=5  fmt #,##0.0
[19] A="Counterfactual malaria"
[21] C="Malaria mortalities among the SMC-eligible population"
[22] E="Malaria mortalities per year among people under age 5" | F="#" | G="input" | H="-" | AB="GBD 2019" [note]
    I:J,Y  =FILTER('GBD estimates'!$S$4:$S$309,'GBD estimates'!$M$4:$M$309=I$2,'GBD estimates'!$O$4:$O$309="<5 years")   <- Google-only formula recovered from the export wrapper, as in I22; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=16395.36949, J=4525.732446, Y=1880.407943
    K:O,Z  entered values: K=4108.13667, L=3604.38625, M=1046.91257, N=3752.05856, O=3006.92809, Z=3723.99317  fmt #,##0
    P:X  =FILTER('GBD estimates'!$BA$4:$BA$258,'GBD estimates'!$AV$4:$AV$258=P$3,'GBD estimates'!$AU$4:$AU$258="Under 5")   <- Google-only formula recovered from the export wrapper, as in P22; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: P=3593.574945, Q=1707.805365, R=1882.032542, S=3140.509316, T=800.9679515, U=2258.288279, V=1857.078678, W=3181.704964, X=4918.708785
[23] E="Early neonatal malaria mortalities per year (babies under 7 days old)" | F="#" | G="input" | H="-" | AB="GBD 2019" [note]
    I:J,Y  =FILTER('GBD estimates'!$S$4:$S$309,'GBD estimates'!$M$4:$M$309=I$2,'GBD estimates'!$O$4:$O$309="0-6 days")   <- Google-only formula recovered from the export wrapper, as in I23; the stored result is all the export keeps  fmt #,##0
        values: I=0, J=0, Y=0
    K:X,Z  entered values: K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Z=0  fmt #,##0
[24] E="Late neonatal malaria mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input" | H="-" | AB="GBD 2019" [note]
    I:J,Y  =FILTER('GBD estimates'!$S$4:$S$309,'GBD estimates'!$M$4:$M$309=I$2,'GBD estimates'!$O$4:$O$309="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I24; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=683.0121005, J=207.9859133, Y=82.14384564
    K:O,Z  entered values: K=288.24933, L=252.90345, M=73.45711, N=263.26495, O=119.56005, Z=214.2493  fmt #,##0
    P:X  =FILTER('GBD estimates'!$BA$4:$BA$258,'GBD estimates'!$AV$4:$AV$258=P$3,'GBD estimates'!$AU$4:$AU$258="7 to 27 days (late neonatal)")   <- Google-only formula recovered from the export wrapper, as in P24; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: P=77.56124047, Q=67.45050889, R=112.9551112, S=84.23526307, T=49.43917069, U=97.97276234, V=155.6540484, W=160.3877065, X=107.7832724
[25] E="Post-neonatal malaria mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input" | H="-" | AB="GBD 2019" [note]
    I:J,Y  =FILTER('GBD estimates'!$S$4:$S$309,'GBD estimates'!$M$4:$M$309=I$2,'GBD estimates'!$O$4:$O$309="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I25; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=5135.61437, J=1402.471659, Y=575.0844424
    K:O,Z  entered values: K=1632.34355, L=1432.18133, M=415.98445, N=1490.85804, O=1570.00564, Z=1595.46372  fmt #,##0
    P:X  =FILTER('GBD estimates'!$BA$4:$BA$258,'GBD estimates'!$AV$4:$AV$258=P$3,'GBD estimates'!$AU$4:$AU$258="28 to 364 days (post neonatal)")   <- Google-only formula recovered from the export wrapper, as in P25; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: P=514.1128436, Q=362.4923754, R=590.6183608, S=501.3440327, T=249.8757855, U=584.2162297, V=658.0187831, W=921.5288306, X=726.8852489
[26] E="Number of post-neonatal months of life in which children are under 1 year old" | F="#" | G="input" | I:Z="-"
    H  entered values: H=11  fmt 0
[27] E="Number of post-neonatal months of life in which children are under 3 months old" | F="#" | G="input" | I:Z="-"
    H  entered values: H=2  fmt 0
[29] C="Malaria mortality rate among the SMC-eligible population"
[30] E="Annual malaria mortality rate among people under age 5" | F="per 100k" | G="input" | H="-" | AB="GBD 2019" [note]
    I:J,Y  =FILTER('GBD estimates'!$AD$4:$AD$54,'GBD estimates'!$X$4:$X$54=I$2)   <- Google-only formula recovered from the export wrapper, as in I30; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0
        values: I=405.3286161, J=135.7991375, Y=168.6683554
    K:O,Z  entered values: K=203.80315, L=241.29295, M=239.62599, N=360.30833, O=304.75977, Z=339.43659  fmt 0
    P:X  =FILTER('GBD estimates'!$BN$4:$BN$54,'GBD estimates'!$BI$4:$BI$54=P$3)   <- Google-only formula recovered from the export wrapper, as in P30; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0
        values: P=255.6551987, Q=178.1742523, R=288.3183134, S=331.5302296, T=240.036585, U=298.6653229, V=261.8332491, W=210.2157784, X=361.0521294
[31] E="Total number of months of life in which children are under 5 years old" | F="#" | G="input" | I:Z="-"
    H  entered values: H=60  fmt 0
[32] E="Number of months of life in which children are under 3 months old" | F="#" | G="input" | I:Z="-"
    H  entered values: H=3  fmt 0
[33] E="Adjustment for malaria averted by ITN distributions not accounted for in GBD 2019" [note] | F="%" | G="input" | H="-" | AB="GW guesstimate"
    I:Z  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=-0.05, Q=-0.05, R=-0.3512063, S=-0.05, T=-0.05, U=-0.05, V=-0.05, W=-0.05, X=-0.05, Y=0, Z=0  fmt 0%
[35] C="Proportion of malaria mortalities that are among the SMC-eligible population"
[36] E="Total malaria mortalities per year" | F="#" | G="input" | H="-" | AB="GBD 2019" [note]
    I:J,Y  =FILTER('GBD estimates'!$S$4:$S$309,'GBD estimates'!$M$4:$M$309=I$2,'GBD estimates'!$O$4:$O$309="All ages")   <- Google-only formula recovered from the export wrapper, as in I36; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=26304.7468, J=7194.19944, Y=5436.187861
    K:O,Z  entered values: K=5327.419, L=4674.157, M=1357.633, N=4865.658, O=6890, Z=4838  fmt #,##0
    P:X  =FILTER('GBD estimates'!$BA$4:$BA$258,'GBD estimates'!$AV$4:$AV$258=P$3,'GBD estimates'!$AU$4:$AU$258="All ages")   <- Google-only formula recovered from the export wrapper, as in P36; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: P=4545.106485, Q=3093.504749, R=4417.546406, S=4606.794083, T=2471.067612, U=4449.598839, V=7026.505839, W=6892.924992, X=6247.24128
[38] C="Malaria incidence among people under age 15"
[39] E="Malaria incidence among people age 1 to 4" [note] | F="per 100k" | G="input" | H="-" | AB="GBD 2019" [note]
    I:J,Y  =FILTER('GBD estimates'!$AO$4:$AO$105,'GBD estimates'!$AI$4:$AI$105=I$2,'GBD estimates'!$AK$4:$AK$105="1-4 years")   <- Google-only formula recovered from the export wrapper, as in I39; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=60060.98378, J=37423.26557, Y=79106.01535
    K:O,Z  entered values: K=30731.36, L=37447.9, M=35364.66, N=35102.89, O=36327.33, Z=34522.23  fmt #,##0
    P:X  =FILTER('GBD estimates'!$CA$4:$CA$105,'GBD estimates'!$BV$4:$BV$105=P$3,'GBD estimates'!$BU$4:$BU$105="1 to 4")   <- Google-only formula recovered from the export wrapper, as in P39; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: P=47661.90624, Q=49206.23234, R=81529.9384, S=85869.02616, T=76182.96693, U=89798.63281, V=130288.462, W=63655.29509, X=69580.73086
[40] E="Malaria incidence among people age 5 to 14" | F="per 100k" | G="input" | H="-" | AB="GBD 2019" [note]
    I:J,Y  =FILTER('GBD estimates'!$AO$4:$AO$105,'GBD estimates'!$AI$4:$AI$105=I$2,'GBD estimates'!$AK$4:$AK$105="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I40; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=24693.60871, J=16222.6214, Y=30845.0741
    K:O,Z  entered values: K=30731.36, L=37447.9, M=35364.66, N=35102.89, O=36327.33, Z=34522.23  fmt #,##0
    P:X  =FILTER('GBD estimates'!$CA$4:$CA$105,'GBD estimates'!$BV$4:$BV$105=P$3,'GBD estimates'!$BU$4:$BU$105="5 to 14")   <- Google-only formula recovered from the export wrapper, as in P40; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: P=19593.14817, Q=20783.80124, R=31209.9027, S=33795.62909, T=29812.0385, U=33528.33274, V=48687.08739, W=25166.99536, X=28680.35419
[42] A="Outcomes"
[44] C="Mortality reduction among people under age 5"
[45] E="Reduction in malaria incidence for children under age 5 targeted for SMC found in GiveWell's adjusted version of the Meremikwu et al. 2012 meta-analysis" [note] | F="%" | G="input" | I:Z="-" | AB="GW analysis" | AC="GW's report on seasonal malaria chemoprevention (SMC)"
    H  entered values: H=0.75  fmt 0%
[46] E="Estimated proportion of children targeted for SMC in trials that received SMC" | F="%" | G="input" | I:Z="-" | AB="GW analysis" | AC="GW's analysis of SMC coverage in trials"
    H  entered values: H=0.8977  fmt 0%
[47] E="Internal validity adjustment" [note] | F="%" | G="input" | I:Z="-" | AB="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[48] E="External validity adjustment" [note] | F="%" | G="input" | I:Z="-" | AB="GW guesstimate"
    H  entered values: H=0  fmt 0%
[49] E="Adjustment for lower effectiveness outside the Sahel region of Africa" [note] | F="%" | G="input" | H="-" | AB="GW analysis"
    I:Z  entered values: I=0, J=0, K=-0.1955888, L=-0.1955888, M=-0.1955888, N=-0.1955888, O=-0.1955888, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=-0.1955888  fmt 0%
[50] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note] | F="%" | G="input" | I:Z="-" | AB="GW guesstimate"
    H  entered values: H=1  fmt 0%
[51] E="Indirect malaria deaths per direct malaria death" [note] | F="#" | G="input" | I:Z="-" | AB="GW guesstimate"
    H  entered values: H=0.75
[52] E="Proportion of annual malaria mortality that occurs during the SMC season" [note] | F="%" | G="input" | H="-" | AB="GW guesstimate"
    I:J,P:Z  entered values: I=0.7, J=0.7, P=0.7, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7, Z=0.62  fmt 0%
    K:O  =AVERAGE(33%, 70%)   <- as written in K52  fmt 0%
        values: K=0.515, L=0.515, M=0.515, N=0.515, O=0.515
[54] C="Mortality reduction among people over age 5" [note]
[55] E="Reduction in malaria incidence among the SMC-eligible population found in Cisse et al. 2016" [note] | F="%" | G="input" | I:Z="-" | AB="Cisse et al. 2016"
    H  entered values: H=0.6  fmt 0%
[56] E="Reduction in malaria incidence among the population too old to be eligible for SMC found in Cisse et al. 2016" [note] | F="%" | G="input" | I:Z="-" | AB="Cisse et al. 2016"
    H  entered values: H=0.26  fmt 0%
[57] E="Adjustment for differences in program coverage and transmission intensity in the populations studied by the Cisse et al. 2016 trial and the populations targeted by grantee programs" [note] | F="%" | G="input" | I:Z="-" | AB="GW analysis" | AC="GW's analysis of the indirect effects of Malaria Consortium's SMC programs relative to Cisse et al. 2016"
    H  entered values: H=-0.6912579  fmt 0%
[59] C="Malaria prevalence reduction among people under age 15"
[60] E="National population age 1 to 4" | F="#" | G="input" | H="-" | AB="GBD 2019" [note]
    I:Z  =FILTER('GBD estimates'!$H$4:$H$2400,'GBD estimates'!$B$4:$B$2400=I$2,'GBD estimates'!$D$4:$D$2400="1 to 4")   <- Google-only formula recovered from the export wrapper, as in I60; the stored result is all the export keeps  fmt #,##0
        values: I=3159819.734, J=2593740.178, K=10821148.61, L=10821148.61, M=10821148.61, N=10821148.61, O=4037237.425, P=26401071.4, Q=26401071.4, R=26401071.4, S=26401071.4, T=26401071.4, U=26401071.4, V=26401071.4, W=26401071.4, X=26401071.4, Y=887125.4327, Z=5581405.246
[61] E="National population age 5 to 14" | F="#" | G="input" | H="-" | AB="GBD 2019" [note]
    I:Z  =FILTER('GBD estimates'!$H$4:$H$2400,'GBD estimates'!$B$4:$B$2400=I$2,'GBD estimates'!$D$4:$D$2400="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I61; the stored result is all the export keeps  fmt #,##0
        values: I=6348445.622, J=4977421.002, K=24065680.16, L=24065680.16, M=24065680.16, N=24065680.16, O=8658112.544, P=60226436.53, Q=60226436.53, R=60226436.53, S=60226436.53, T=60226436.53, U=60226436.53, V=60226436.53, W=60226436.53, X=60226436.53, Y=2032780.787, Z=11987722.12
[63] C="Long-term income increases for people under age 15"
[64] E="Increase in annual income per malaria case averted among people under age 15" [note] | F="%" | G="input" | I:Z="-" | AB="GW guesstimate" | AC="GW's analysis of malaria income effect size"
    H  entered values: H=0.0064543  fmt 0.0%
[65] E="Average number of years between receiving SMC and the beginning of long-term benefits" [note] | F="#" | G="input" | I:Z="-" | AB="GW guesstimate"
    H  entered values: H=12.5  fmt 0.0
[66] E="Discount rate for future benefits" | F="%" | G="input" | I:Z="-" | AB="GW analysis" | AC="GW's moral weights and discount rate"
    H  entered values: H=0.04  fmt 0.0%
[67] E="Expected number of years the long-term benefits of receiving SMC will last" [note] | F="#" | G="input" | I:Z="-" | AB="GW guesstimate"
    H  entered values: H=40  fmt 0
[68] E="Multiplier for resource sharing within households" [note] | F="#" | G="input" | I:Z="-" | AB="GW analysis" | AC="GW's analysis on estimating multiplier for benefits experienced by other household members"
    H  entered values: H=2  fmt #,##0
[70] A="Value of outcomes"
[72] C="Value of outcomes"
[73] E="Value assigned to averting a malaria-attributable death of a person under age 5" | F="UoV" | G="input" | I:Z="-" | AB="GW value judgment" | AC="GW's moral weights and discount rate"
    H  entered values: H=116.25262  fmt 0
[74] E="Value assigned to averting a malaria-attributable death of a person age 5 or older" | F="UoV" | G="input" | I:Z="-" | AB="GW value judgment" | AC="GW's moral weights and discount rate"
    H  entered values: H=73.1914  fmt 0
[75] E="Value assigned to doubling consumption for one person for one year" | F="UoV" | G="input" | I:Z="-" | AB="GW value judgment" | AC="GW's moral weights and discount rate"
    H  entered values: H=1  fmt 0.0
[76] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="input" | I:Z="-" | AB="GW value judgment" | AC="GW's moral weights and discount rate"
    H  =H75/ln(2)   <- as written in H76  fmt 0.0
        values: H=1.442695041
[78] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[80] C="Cost-effectiveness benchmark"
[81] E="Units of value per dollar spent, benchmark" | F="UoV" | G="input" | I:Z="-" | AB="GW analysis" | AC="GWs benchmark for evaluating cost effectiveness"
    H  entered values: H=0.00333  fmt 0.000
[83] A="Adjustments"
[85] C="Supplemental grantee-level adjustments" [note]
[86] D="Risk of wastage"
[87] E="Double treatment" [note] | F="%" | G="input" | I:Z="-" | AB="GW guesstimate"
    H  entered values: H=0  fmt 0%
[88] E="Ineffective goods" [note] | F="%" | G="input" | I:Z="-" | AB="GW guesstimate"
    H  entered values: H=0  fmt 0%
[89] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" [note] | F="%" | G="input" | I:Z="-" | AB="GW guesstimate"
    H  entered values: H=0  fmt 0%
[90] D="Quality of monitoring and evaluation"
[91] E="Misappropriation without monitoring results" [note] | F="%" | G="input" | I:Z="-" | AB="GW guesstimate"
    H  entered values: H=0  fmt 0%
[92] E="False monitoring results" [note] | F="%" | G="input" | I:Z="-" | AB="GW guesstimate"
    H  entered values: H=-0.02  fmt 0%
[93] D="Confidence in funds being used for intended purpose"
[94] E="Change of priorities" [note] | F="%" | G="input" | I:Z="-" | AB="GW guesstimate"
    H  entered values: H=-0.01  fmt 0%
[95] E="Non-funding bottlenecks" [note] | F="%" | G="input" | I:Z="-" | AB="GW guesstimate"
    H  entered values: H=0  fmt 0%
[96] E="Within-org fungibility" [note] | F="%" | G="input" | I:Z="-" | AB="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[98] C="Supplemental intervention-level adjustments" [note]
[99] E="Malaria morbidity" | F="%" | G="input" | I:Z="-" | AB="GW guesstimate" | AC="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[100] E="Short-term anemia effects" | F="%" | G="input" | I:Z="-" | AB="GW guesstimate" | AC="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[101] E="Investment of income increases" | F="%" | G="input" | I:Z="-" | AB="GW guesstimate" | AC="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.05  fmt 0%
[102] E="Treatment costs averted from prevention" | F="%" | G="input" | I:Z="-" | AB="GW guesstimate" | AC="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.2  fmt 0%
[103] E="Serious adverse events due to side effects of treatment" | F="%" | G="input" | I:Z="-" | AB="GW guesstimate" | AC="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.006  fmt 0%
[104] E="Failure to ingest first day of treatment of SMC" | F="%" | G="input" | I:Z="-" | AB="GW guesstimate" | AC="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.035  fmt 0%
[105] E="Rebound effects / decreased immunity development" | F="%" | G="input" | I:Z="-" | AB="GW guesstimate" | AC="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.04  fmt 0%
[106] E="Drug resistance" | F="%" | G="input" | H="-" | AB="GW guesstimate" | AC="GW's supplemental intervention-level adjustments"
    I:Z  entered values: I=-0.04, J=-0.04, K=-0.1, L=-0.1, M=-0.1, N=-0.1, O=-0.1, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.04, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.04, Z=-0.1  fmt 0%
[107] E="Subnational adjustments" | F="%" | G="input" | I:Z="-" | AB="GW guesstimate" | AC="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.032  fmt 0%
[108] E="Marginal funding goes to lower priority areas" | F="%" | G="input" | H="-" | AB="GW guesstimate" | AC="GW's supplemental intervention-level adjustments"
    I:Z  entered values: I=-0.15, J=-0.1, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=-0.05, Z=0  fmt 0%
[110] A="Leverage and funging adjustment"
[112] C="Probability of scenarios in the absence of philanthropic funding"
[113] E="Scenario 1: Domestic governments would replace the grantee's costs" [note] | F="%" | G="input" | H="-" | AB="GW analysis" | AC="GW's analysis of leverage and funging risk for SMC"
    I:Z  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0  fmt 0%
[114] E="Scenario 2: Global Fund and/or PMI would replace the grantee's costs" [note] | F="%" | G="input" | H="-" | AB="GW analysis" | AC="GW's analysis of leverage and funging risk for SMC"
    I:Z  entered values: I=0.5, J=0.45, K=0.15, L=0.15, M=0.15, N=0.15, O=0.2, P=0.2, Q=0.1, R=0.1, S=0.2, T=0.1, U=0.2, V=0.2, W=0.2, X=0.2, Y=0.65, Z=0.3  fmt 0%
[115] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note] | F="%" | G="input" | H="-" | AB="GW analysis" | AC="GW's analysis of leverage and funging risk for SMC"
    I:Z  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0  fmt 0%
[117] C="Proportion of the program that would still occur in each scenario"
[118] E="Scenario 1: Domestic governments would replace the grantee's costs" | F="%" | G="input" | I:Z="-" | AB="GW analysis"
    H  entered values: H=1  fmt 0%
[119] E="Scenario 2: Global Fund and/or PMI would replace the grantee's costs" | F="%" | G="input" | I:Z="-" | AB="GW analysis"
    H  entered values: H=1  fmt 0%
[120] E="Scenario 4: Distributions would go unfunded" | F="%" | G="input" | I:Z="-" | AB="GW analysis"
    H  entered values: H=0  fmt 0%
[122] C="Counterfactual value of spending from non-philanthropic actors"
[123] E="Counterfactual value per dollar spent by domestic governments" | F="UoV" | G="input" | I:Z="-" | AB="GW analysis" | AC="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.005057  fmt 0.000
[124] E="Counterfactual value per dollar spent by the Global Fund or PMI" [note] | F="UoV" | G="input" | I:Z="-" | AB="GW analysis" | AC="GW's analysis of the counterfactual value of Global Fund spending"
    H  entered values: H=0.015433  fmt 0.000
```
