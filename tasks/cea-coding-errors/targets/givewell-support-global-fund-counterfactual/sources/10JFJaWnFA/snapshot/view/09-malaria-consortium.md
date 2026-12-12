# Malaria Consortium

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Seasonal malaria chemoprevention (SMC) - Malaria Consortium" | B="Burkina Faso" | C="Bauchi, Nigeria" | D="Borno, Nigeria" | E="Kebbi, Nigeria" | F="Kogi, Nigeria" | G="Nasarawa, Nigeria" | H="Plateau, Nigeria" | I="Sokoto, Nigeria" | J="Togo" | K="Chad" | L="FCT, Nigeria" | M="Oyo, Nigeria" | N="Mozambique"
[5] A="Funding allocation"
[7] A="Percentage of total program costs covered by Malaria Consortium" [note]
    B:M  entered values: B=0.8872139, C=0.8604484, D=0.8604484, E=0.8604484, F=0.8604484, G=0.8604484, H=0.8604484, I=0.8604484, J=0.874083, K=0.8943595, L=0.8604484, M=0.8604484  fmt 0%
    N  =$K7   <- as written in N7  fmt 0%
        values: N=0.8943595
[8] A="Percentage of total program costs covered by other philanthropic actors" [note]
    B:M  entered values: B=0.0081278, C=0.0384031, D=0.0384031, E=0.0384031, F=0.0384031, G=0.0384031, H=0.0384031, I=0.0384031, J=0.0244652, K=0, L=0.0384031, M=0.0384031  fmt 0%
    N  =$K8   <- as written in N8  fmt 0%
        values: N=0
[9] A="Percentage of total program costs covered by domestic governments" [note]
    B:M  entered values: B=0.1046583, C=0.1011485, D=0.1011485, E=0.1011485, F=0.1011485, G=0.1011485, H=0.1011485, I=0.1011485, J=0.1014518, K=0.1056405, L=0.1011485, M=0.1011485  fmt 0%
    N  =$K9   <- as written in N9  fmt 0%
        values: N=0.1056405
[11] A="Number of children treated with SMC with a hypothetical donation"
[13] A="Donation to Malaria Consortium (arbitrary size)" [note]
    B:N  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000  fmt "$"#,##0
[14] A="Total amount spent on the program by all contributors" [note]
    B:N  =B13/B7   <- as written in B14  fmt "$"#,##0
        values: B=112712.391, C=116218.474, D=116218.474, E=116218.474, F=116218.474, G=116218.474, H=116218.474, I=116218.474, J=114405.6114, K=111811.8609, L=116218.474, M=116218.474, N=111811.8609
[15] A="Cost per SMC cycle administered" [note]
    B:M  entered values: B=1.47763, C=1.40255, D=1.40255, E=1.40255, F=1.40255, G=1.40255, H=1.40255, I=1.40255, J=1.49507, K=1.81008, L=1.40255, M=1.40255  fmt "$"#,##0.00
    N  =$K15   <- as written in N15  fmt "$"#,##0.00
        values: N=1.81008
[16] A="Average number of SMC cycles per year" [note]
    B:N  entered values: B=4.3, C=4, D=4, E=4, F=5, G=5, H=5, I=4, J=4, K=4, L=5, M=5, N=4  fmt #,##0.0
[17] A="Cost per child treated with all cycles of SMC" [note]
    B:N  =B15*B16   <- as written in B17  fmt "$"#,##0.00
        values: B=6.353809, C=5.6102, D=5.6102, E=5.6102, F=7.01275, G=7.01275, H=7.01275, I=5.6102, J=5.98028, K=7.24032, L=7.01275, M=7.01275, N=7.24032
[18] A="Total number of children treated in one year"
    B:N  =B14/B17   <- as written in B18  fmt #,##0
        values: B=17739.34202, C=20715.567, D=20715.567, E=20715.567, F=16572.4536, G=16572.4536, H=16572.4536, I=20715.567, J=19130.4774, K=15442.94463, L=16572.4536, M=16572.4536, N=15442.94463
[20] A="SMC effectiveness from RCTs"
[22] A="Rate ratio for malaria cases (intention to treat effect)" [note]
    B:N  entered values: B=0.25, C=0.25, D=0.25, E=0.25, F=0.25, G=0.25, H=0.25, I=0.25, J=0.25, K=0.25, L=0.25, M=0.25, N=0.5  fmt #,##0.00
[23] A="Corresponding reduction in clinical malaria among children targeted"
    B:N  =1-B22   <- as written in B23  fmt 0%
        values: B=0.75, C=0.75, D=0.75, E=0.75, F=0.75, G=0.75, H=0.75, I=0.75, J=0.75, K=0.75, L=0.75, M=0.75, N=0.5
[24] A="Internal validity adjustment — SMC" [note]
    B:N  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95, J=0.95, K=0.95, L=0.95, M=0.95, N=0.95  fmt 0%
[25] A="External validity adjustment — SMC" [note]
    B:N  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1  fmt 0%
[26] A="Estimated coverage in trials considered in GiveWell's meta-analysis" [note]
    B:N  entered values: B=0.8977, C=0.8977, D=0.8977, E=0.8977, F=0.8977, G=0.8977, H=0.8977, I=0.8977, J=0.8977, K=0.8977, L=0.8977, M=0.8977, N=0.8977  fmt 0%
[27] A="Expected reduction in malaria cases among children treated"
    B:N  =B23/B26*B24*B25   <- as written in B27  fmt 0%
        values: B=0.7936949983, C=0.7936949983, D=0.7936949983, E=0.7936949983, F=0.7936949983, G=0.7936949983, H=0.7936949983, I=0.7936949983, J=0.7936949983, K=0.7936949983, L=0.7936949983, M=0.7936949983, N=0.5291299989
[29] A="Baseline mortality rate"
[31] A="In this section, we estimate all-cause mortality rates and the fraction of all-cause mortality that is expected to come from malaria deaths in targeted populations."
[33] A="Percent of 3- to 59-month old deaths due to malaria—using 2019 GBD data"
[34] A="Number of under-5 deaths from malaria (per year)" [note]
    B:N  entered values: B=16395.37, C=3593.57495, D=1707.80537, E=3140.50932, F=800.96795, G=2258.28828, H=3181.70496, I=4918.70879, J=1880.41, K=4525.73, L=1882.032542, M=1857.078678, N=3006.92809  fmt #,##0
[35] A="Number of "Early neonatal" (0-6 days) deaths from malaria (per year)" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt #,##0
[36] A="Number of "Late neonatal" (7-27 days) deaths from malaria (per year)" [note]
    B:N  entered values: B=683.01, C=77.56124, D=67.45051, E=84.23526, F=49.43917, G=97.97276, H=160.38771, I=107.78327, J=82.14, K=207.99, L=112.9551112, M=155.6540484, N=119.5600519  fmt #,##0
[37] A="Number of "Post neonatal" (28-364 days) deaths from malaria (per year)" [note]
    B:N  entered values: B=5135.61, C=514.11284, D=362.49238, E=501.34403, F=249.87579, G=584.21623, H=921.52883, I=726.88525, J=575.08, K=1402.47, L=590.6183608, M=658.0187831, N=1570.005636  fmt #,##0
[38] A="Mortality rate from malaria in each month of life for 1-2 month olds compared to 3-11 month olds" [note]
    B:N  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1  fmt #,##0.0
[39] A="Number of annual malaria deaths in post-neonatal period in each monthly age bracket" [note]
    B:N  =B37/11   <- as written in B39  fmt #,##0
        values: B=466.8736364, C=46.73753091, D=32.95385273, E=45.57673, F=22.71598091, G=53.11056636, H=83.77534818, I=66.08047727, J=52.28, K=127.4972727, L=53.69257825, M=59.81988937, N=142.7277851
[40] A="Number of malaria deaths in 1-2 month olds (per year)" [note]
    B:N  =2*B39*B38   <- as written in B40  fmt #,##0
        values: B=933.7472727, C=93.47506182, D=65.90770545, E=91.15346, F=45.43196182, G=106.2211327, H=167.5506964, I=132.1609545, J=104.56, K=254.9945455, L=107.3851565, M=119.6397787, N=285.4555702
[41] A="Number of remaining malaria deaths in 3-59 months olds (per year)" [note]
    B:N  =B34-sum(B35:B36,B40)   <- as written in B41  fmt #,##0
        values: B=14778.61273, C=3422.538648, D=1574.447155, E=2965.1206, F=706.0968182, G=2054.094387, H=2853.766554, I=4678.764565, J=1693.71, K=4062.745455, L=1661.692274, M=1581.784851, N=2601.912468
[42] A="Percentage of annual under-5 malaria deaths that occur in 3-59 month olds"
    B:N  =B41/B34   <- as written in B42  fmt 0%
        values: B=0.9013894, C=0.9524049716, D=0.9219125213, E=0.9441527784, F=0.881554397, G=0.9095802363, H=0.8969299761, I=0.9512180463, J=0.9007131423, K=0.8976994771, L=0.8829243051, M=0.8517597394, N=0.8653058503
[44] A="Under-5 mortality rate from malaria (per 100,000 child years)" [note]
    B:K,M:N  entered values: B=405.33, C=255.6552, D=178.17425, E=331.53023, F=240.03659, G=298.66532, H=210.21578, I=361.05213, J=168.67, K=135.8, M=261.8332491, N=304.7597655  fmt #,##0
    L  =288.3183134*(1-AMF!$F$87)   <- as written in L44  fmt #,##0
        values: L=199.0157802
[45] A="Estimated population of 3-59 month olds" [note]
    B:N  =((56/59)*(B34/B44))*100000   <- as written in B45  fmt #,##0
        values: B=3839268.527, C=1334160.541, D=909765.4733, E=899110.2879, F=316718.6995, G=717679.5961, H=1436582.616, I=1293055.646, J=1058158.494, K=3163187.14, L=897585.0909, M=673195.9958, N=936486.2965
[46] A="Mortality rate from malaria for 3-59 month olds (per 1,000 child years)"
    B:N  =(B41/B45)*1000   <- as written in B46  fmt 0.0
        values: B=3.849330315, C=2.565312451, D=1.730607723, E=3.297838585, F=2.229413102, G=2.862132905, H=1.986496649, I=3.618378357, J=1.600620332, K=1.284383527, L=1.851292196, M=2.349664675, N=2.778377513
[48] A="Mortality by age group"
[49] A="Malaria deaths in 3- to 59-month olds" [note]
    B:N  =B41   <- as written in B49  fmt #,##0
        values: B=14778.61273, C=3422.538648, D=1574.447155, E=2965.1206, F=706.0968182, G=2054.094387, H=2853.766554, I=4678.764565, J=1693.71, K=4062.745455, L=1661.692274, M=1581.784851, N=2601.912468
[50] A="Malaria deaths, all ages (GBD)" [note]
    B:N  entered values: B=26304.75, C=4545.10648, D=3093.50475, E=4606.79408, F=2471.06761, G=4449.59884, H=6892.92499, I=6247.24128, J=5436.19, K=7194.2, L=4417.546406, M=7026.505839, N=6890  fmt #,##0
[52] A="Ratio of malaria deaths at all ages to malaria deaths at 3- to 59-months"
    B:N  =B50/B49   <- as written in B52  fmt 0%
        values: B=1.779920111, C=1.327992741, D=1.964819677, E=1.553661622, F=3.499615841, G=2.166209531, H=2.415378014, I=1.335233093, J=3.209634471, K=1.770773011, L=2.658462385, M=4.442137522, N=2.648052187
[54] A="Malaria prevalence"
[55] A="Malaria prevalence (Age 1-4)" [note]
    B  =37156.13/100000   <- as written in B55  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3715613
    C:I,N  entered values: C=0.1209773, D=0.143233, E=0.5335744, F=0.1732672, G=0.2622715, H=0.1928495, I=0.4259196, N=0.3486  fmt 0%
    J  =32680.46/100000   <- as written in J55  (pattern 2 of 5 in this row)  fmt 0%
        values: J=0.3268046
    K  =10177.86/100000   <- as written in K55  (pattern 3 of 5 in this row)  fmt 0%
        values: K=0.1017786
    L  =(16049.58/100000)*(1-AMF!$F$87)   <- as written in L55  (pattern 4 of 5 in this row)  fmt 0%
        values: L=0.1107844885
    M  =35645.52/100000   <- as written in M55  (pattern 5 of 5 in this row)  fmt 0%
        values: M=0.3564552
[56] A="Malaria prevalence (Age 5-9)" [note]
    B  =38182.93/100000   <- as written in B56  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3818293
    C:I,N  entered values: C=0.1244985, D=0.147442, E=0.5480915, F=0.1781398, G=0.2696215, H=0.1982939, I=0.4376124, N=0.3486  fmt 0%
    J  =33589.94/100000   <- as written in J56  (pattern 2 of 5 in this row)  fmt 0%
        values: J=0.3358994
    K  =10467.14/100000   <- as written in K56  (pattern 3 of 5 in this row)  fmt 0%
        values: K=0.1046714
    L  =(16386.98/100000)*(1-AMF!$F$87)   <- as written in L56  (pattern 4 of 5 in this row)  fmt 0%
        values: L=0.1131134395
    M  =36627.26/100000   <- as written in M56  (pattern 5 of 5 in this row)  fmt 0%
        values: M=0.3662726
[57] A="Malaria prevalence (Age 10-14)" [note]
    B  =35590.3/100000   <- as written in B57  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.355903
    C:I,N  entered values: C=0.1163456, D=0.1376618, E=0.5106193, F=0.1662221, G=0.2514292, H=0.1850021, I=0.4078003, N=0.3486  fmt 0%
    J  =31313.64/100000   <- as written in J57  (pattern 2 of 5 in this row)  fmt 0%
        values: J=0.3131364
    K  =9784.51/100000   <- as written in K57  (pattern 3 of 5 in this row)  fmt 0%
        values: K=0.0978451
    L  =(15295.06/100000)*(1-AMF!$F$87)   <- as written in L57  (pattern 4 of 5 in this row)  fmt 0%
        values: L=0.1055763078
    M  =34134.79/100000   <- as written in M57  (pattern 5 of 5 in this row)  fmt 0%
        values: M=0.3413479
[58] A="Malaria prevalence (Age 5-14)" [note]
    B  =36997.27/100000   <- as written in B58  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3699727
    C:I,N  entered values: C=0.1208521, D=0.1430097, E=0.5314294, F=0.1722131, G=0.2608299, H=0.1915822, I=0.42422, N=0.3486  fmt 0%
    J  =32517.22/100000   <- as written in J58  (pattern 2 of 5 in this row)  fmt 0%
        values: J=0.3251722
    K  =10161.84/100000   <- as written in K58  (pattern 3 of 5 in this row)  fmt 0%
        values: K=0.1016184
    L  =(15807.07/100000)*(1-AMF!$F$87)   <- as written in L58  (pattern 4 of 5 in this row)  fmt 0%
        values: L=0.109110529
    M  =35391.63/100000   <- as written in M58  (pattern 5 of 5 in this row)  fmt 0%
        values: M=0.3539163
[60] A="Mortality reduction in treated population"
[62] A="3- to 59-month old mortality caused directly by malaria (per 1,000 child-years)"
    B:N  =B46   <- as written in B62  fmt 0.0
        values: B=3.849330315, C=2.565312451, D=1.730607723, E=3.297838585, F=2.229413102, G=2.862132905, H=1.986496649, I=3.618378357, J=1.600620332, K=1.284383527, L=1.851292196, M=2.349664675, N=2.778377513
[63] A="Ratio of indirect malaria deaths per direct malaria death" [note]
    B:N  entered values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5, M=0.5, N=0.5  fmt 0%
[64] A="Malaria-attributable deaths in target population (per 1,000 child-years)" [note]
    B:N  =B62*(1+B63)   <- as written in B64  fmt 0.0
        values: B=5.773995473, C=3.847968677, D=2.595911585, E=4.946757878, F=3.344119653, G=4.293199357, H=2.979744974, I=5.427567536, J=2.400930498, K=1.92657529, L=2.776938294, M=3.524497013, N=4.16756627
[65] A="Proportion of annual direct malaria mortality occurring in high-transmission season" [note]
    B:M  entered values: B=0.7, C=0.7, D=0.7, E=0.7, F=0.7, G=0.7, H=0.7, I=0.7, J=0.7, K=0.7, L=0.7, M=0.7  fmt 0%
    N  =average(0.33,0.7)   <- as written in N65  fmt 0%
        values: N=0.515
[66] A="Malaria-attributable deaths per 1000 under-5's during high-transmission season"
    B:N  =B64*B65   <- as written in B66  fmt 0.0
        values: B=4.041796831, C=2.693578074, D=1.81713811, E=3.462730515, F=2.340883757, G=3.00523955, H=2.085821482, I=3.799297275, J=1.680651348, K=1.348602703, L=1.943856806, M=2.467147909, N=2.146296629
[67] A="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note]
    B:N  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1  fmt 0%
[68] A="Malaria-attributable deaths prevented per 1000 under-5's treated"
    B:N  =B66*B27*B67   <- as written in B68  fmt 0.0
        values: B=3.207953929, C=2.137879445, D=1.442253429, E=2.74835189, F=1.85794773, G=2.3852436, H=1.655506078, I=3.015483244, J=1.333924569, K=1.07037922, L=1.542829424, M=1.958162956, N=1.135669933
[69] A="Malaria-attributable deaths averted in treated population (after internal and external validity adjustments)" [note]
    B:N  =B18*B68/1000   <- as written in B69  fmt #,##0.0
        values: B=56.90699194, C=44.28738488, D=29.87709754, E=56.93366772, F=30.79075254, G=39.52933889, H=27.43579766, I=62.46744519, J=25.51861382, K=16.52980704, L=25.56846905, M=32.45156473, N=17.5380879
[70] A="Value assigned to averting the death of an individual under 5 from malaria" [note]
    B:N  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A70,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B70  fmt 0
        values: B=116.2526158, C=116.2526158, D=116.2526158, E=116.2526158, F=116.2526158, G=116.2526158, H=116.2526158, I=116.2526158, J=116.2526158, K=116.2526158, L=116.2526158, M=116.2526158, N=116.2526158
[72] A="Total units of value from mortality reduction among treated population" [note]
    B:N  =B69*B70   <- as written in B72  fmt #,##0
        values: B=6615.58667, C=5148.524339, D=3473.290741, E=6618.6878, F=3579.505525, G=4595.389046, H=3189.483244, I=7262.003905, J=2966.605608, K=1921.633306, L=2972.401409, M=3772.579286, N=2038.848594
[74] A="Mortality reduction in untreated population" [note]
[76] A="Reduction in malaria incidence for treated population in Cisse et al. 2016" [note]
    B:N  entered values: B=0.6, C=0.6, D=0.6, E=0.6, F=0.6, G=0.6, H=0.6, I=0.6, J=0.6, K=0.6, L=0.6, M=0.6, N=0.6  fmt 0%
[77] A="Reduction in malaria incidence for untreated population in Cisse et al. 2016" [note]
    B:N  entered values: B=0.26, C=0.26, D=0.26, E=0.26, F=0.26, G=0.26, H=0.26, I=0.26, J=0.26, K=0.26, L=0.26, M=0.26, N=0.26  fmt 0%
[78] A="Unadjusted expected reduction in malaria cases in untreated population as a percentage of the reduction in the treated population" [note]
    B:N  =B77/B76   <- as written in B78  fmt 0%
        values: B=0.4333333333, C=0.4333333333, D=0.4333333333, E=0.4333333333, F=0.4333333333, G=0.4333333333, H=0.4333333333, I=0.4333333333, J=0.4333333333, K=0.4333333333, L=0.4333333333, M=0.4333333333, N=0.4333333333
[79] A="Ratio of malaria deaths at all ages to malaria deaths in 3- to 59-month olds"
    B:N  =B52   <- as written in B79  fmt 0%
        values: B=1.779920111, C=1.327992741, D=1.964819677, E=1.553661622, F=3.499615841, G=2.166209531, H=2.415378014, I=1.335233093, J=3.209634471, K=1.770773011, L=2.658462385, M=4.442137522, N=2.648052187
[80] A="Malaria-attributable deaths averted in the untreated population per 1000 under-5's treated (before adjustments)"
    B:N  =B68*B78*(B79-1)   <- as written in B80  fmt 0.0
        values: B=1.084177373, C=0.3038572067, D=0.6029896113, E=0.6593846846, F=2.012467416, G=1.205400656, H=1.015372325, I=0.4380522352, J=1.277243807, K=0.3575084128, L=1.108780645, M=2.920782013, N=0.8110454372
[81] A="Malaria-attributable deaths averted in untreated population (before adjustments)"
    B:N  =B18*B80/1000   <- as written in B81  fmt 0.0
        values: B=19.23259323, C=6.294574325, D=12.49127169, E=13.65952761, F=33.35152288, G=19.97644644, H=16.82721074, I=9.074500429, J=24.43428379, K=5.520982625, L=18.3752158, M=48.4045244, N=12.52492978
[82] A="Adjustment to account for higher proportion of people being covered in the trial than in targeted population" [note]
    B:N  entered values: B=0.31, C=0.31, D=0.31, E=0.31, F=0.31, G=0.31, H=0.31, I=0.31, J=0.31, K=0.31, L=0.31, M=0.31, N=0.31  fmt 0%
[83] A="Malaria-attributable deaths averted in untreated population (after adjustments)"
    B:N  =B81*B82   <- as written in B83  fmt #,##0.0
        values: B=5.962103901, C=1.951318041, D=3.872294225, E=4.234453561, F=10.33897209, G=6.192698395, H=5.216435331, I=2.813095133, J=7.574627975, K=1.711504614, L=5.696316898, M=15.00540256, N=3.882728232
[84] A="Value assigned to averting the death of an individual 5 or older from malaria" [note]
    B:N  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A84,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B84  fmt 0
        values: B=73.19140463, C=73.19140463, D=73.19140463, E=73.19140463, F=73.19140463, G=73.19140463, H=73.19140463, I=73.19140463, J=73.19140463, K=73.19140463, L=73.19140463, M=73.19140463, N=73.19140463
[86] A="Total units of value from mortality reduction among untargeted population" [note]
    B:N  =B83*B84   <- as written in B86  fmt #,##0
        values: B=436.374759, C=142.8197083, D=283.4186535, E=309.9256039, F=756.7238899, G=453.252294, H=381.798229, I=205.8943841, J=554.397661, K=125.2674267, L=416.921435, M=1098.266491, N=284.1823331
[88] A="Total mortality reduction"
[89] A="Malaria-attributable deaths averted in treated and untreated populations"
    B:N  =B83+B69   <- as written in B89  fmt #,##0.0
        values: B=62.86909584, C=46.23870292, D=33.74939176, E=61.16812129, F=41.12972463, G=45.72203728, H=32.65223299, I=65.28054033, J=33.09324179, K=18.24131165, L=31.26478595, M=47.45696729, N=21.42081613
[91] A="Long-term income increases for children currently aged 14 and under"
[93] A="Malaria prevalence (Age 1-4)" [note]
    B:N  =B55   <- as written in B93  fmt 0%
        values: B=0.3715613, C=0.1209773, D=0.143233, E=0.5335744, F=0.1732672, G=0.2622715, H=0.1928495, I=0.4259196, J=0.3268046, K=0.1017786, L=0.1107844885, M=0.3564552, N=0.3486
[94] A="Malaria prevalence (Age 5-14)" [note]
    B:N  =B58   <- as written in B94  fmt 0%
        values: B=0.3699727, C=0.1208521, D=0.1430097, E=0.5314294, F=0.1722131, G=0.2608299, H=0.1915822, I=0.42422, J=0.3251722, K=0.1016184, L=0.109110529, M=0.3539163, N=0.3486
[95] A="Percentage point reduction in malaria prevalence in treated population after adherence and coverage adjustments (Age <5)" [note]
    B:N  =B93*B67*(B23/B26)*B65   <- as written in B95  fmt 0%
        values: B=0.2172994124, C=0.07075089952, D=0.08376665367, E=0.3120491924, F=0.1013314916, G=0.1533836889, H=0.1127837668, I=0.2490896625, J=0.1911244458, K=0.05952296424, L=0.06478985902, M=0.2084649437, N=0.09999387323
[96] A="Percentage point reduction in malaria prevalence in untreated population after adherence and coverage adjustments (Age 5-14)" [note]
    B:N  =B94*((B23/B26)*B78*B82)*B65   <- as written in B96  fmt 0%
        values: B=0.02906575099, C=0.009494368222, D=0.01123511094, E=0.04175009294, F=0.01352938496, G=0.0204912874, H=0.01505105788, I=0.03332752089, J=0.02554613947, K=0.007983332583, L=0.008571928325, M=0.02780433002, N=0.0134325103
[97] A="Population in country age 1-4" [note]
    B:N  entered values: B=3159819.734, C=26401071.4, D=26401071.4, E=26401071.4, F=26401071.4, G=26401071.4, H=26401071.4, I=26401071.4, J=887125.4327, K=2593740.178, L=26401071.4, M=26401071.4, N=4037237.425  fmt #,##0
[98] A="Population in country age 5-14" [note]
    B:N  entered values: B=6348445.622, C=60226436.53, D=60226436.53, E=60226436.53, F=60226436.53, G=60226436.53, H=60226436.53, I=60226436.53, J=2032780.787, K=4977421.002, L=60226436.53, M=60226436.53, N=8658112.544  fmt #,##0
[99] A="Size of untreated population (5-14 year-olds exposed to spillovers)"
    B:N  =(B98/B97)*B18   <- as written in B99  fmt #,##0
        values: B=35640.40284, C=47256.59661, D=47256.59661, E=47256.59661, F=37805.27729, G=37805.27729, H=37805.27729, I=47256.59661, J=43836.04108, K=29635.2108, L=37805.27729, M=37805.27729, N=33118.37739
[100] A="Reduction in the number of people infected with malaria at a single point of time (Age<5)"
    B:N  =B95*B18   <- as written in B100  fmt #,##0.00
        values: B=3854.748598, C=1465.644999, D=1735.273727, E=6464.275953, F=1679.311443, G=2541.944067, H=1869.103743, I=5160.033592, J=3656.30189, K=919.2098412, L=1073.726932, M=3454.775608, N=1544.199848
[101] A="Reduction in the number of people infected with malaria at a single point of time (Age 5-14)"
    B:N  =B96*B99   <- as written in B101  fmt #,##0
        values: B=1035.915074, C=448.6715291, D=530.9331056, E=1972.967301, F=511.4821499, G=774.678802, H=569.0094164, I=1574.94521, J=1119.841619, K=236.587744, L=324.0641272, M=1051.150406, N=444.8629455
[103] A="Increase in income from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B:N  entered values: B=0.023, C=0.023, D=0.023, E=0.023, F=0.023, G=0.023, H=0.023, I=0.023, J=0.023, K=0.023, L=0.023, M=0.023, N=0.023  fmt 0.00%
[104] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B:N  entered values: B=0.52, C=0.52, D=0.52, E=0.52, F=0.52, G=0.52, H=0.52, I=0.52, J=0.52, K=0.52, L=0.52, M=0.52, N=0.52  fmt 0%
[105] A="Increase in ln(income) from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:N  =(ln(1+B103)-ln(1))*B104   <- as written in B105  fmt 0.000
        values: B=0.01182453322, C=0.01182453322, D=0.01182453322, E=0.01182453322, F=0.01182453322, G=0.01182453322, H=0.01182453322, I=0.01182453322, J=0.01182453322, K=0.01182453322, L=0.01182453322, M=0.01182453322, N=0.01182453322
[106] A="Average number of years between program implementation and the beginning of long-term benefits" [note]
    B:N  entered values: B=10, C=10, D=10, E=10, F=10, G=10, H=10, I=10, J=10, K=10, L=10, M=10, N=10  fmt #,##0
[107] A="Discount rate"
    B:N  =index('Moral weights and discount rate'!$1:$39,match("Overall discount rate",'Moral weights and discount rate'!$A:$A,0), match("Active",'Moral weights and discount rate'!$1:$1,0))   <- as written in B107  fmt 0.0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04
[108] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B:N  =B105/(1+B107)^B106   <- as written in B108  fmt #,##0.0000
        values: B=0.007988230959, C=0.007988230959, D=0.007988230959, E=0.007988230959, F=0.007988230959, G=0.007988230959, H=0.007988230959, I=0.007988230959, J=0.007988230959, K=0.007988230959, L=0.007988230959, M=0.007988230959, N=0.007988230959
[109] A="Duration of long term benefits of SMC (in years)"
    B:N  ='Deworm the World'!$B$19   <- as written in B109  fmt #,##0
        values: B=40, C=40, D=40, E=40, F=40, G=40, H=40, I=40, J=40, K=40, L=40, M=40, N=40
[110] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14 (in terms of increases in ln(income))"
    B:N  =pv(B107,B109,-B108,,1)   <- as written in B110  fmt #,##0.00
        values: B=0.1644336191, C=0.1644336191, D=0.1644336191, E=0.1644336191, F=0.1644336191, G=0.1644336191, H=0.1644336191, I=0.1644336191, J=0.1644336191, K=0.1644336191, L=0.1644336191, M=0.1644336191, N=0.1644336191
[111] A="Multiplier for resource sharing within households" [note]
    B:N  ='Deworm the World'!$B$25   <- as written in B111  fmt #,##0
        values: B=2, C=2, D=2, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2, M=2, N=2
[112] A="Present value of benefits from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:N  =B110*B111   <- as written in B112  fmt #,##0.00
        values: B=0.3288672381, C=0.3288672381, D=0.3288672381, E=0.3288672381, F=0.3288672381, G=0.3288672381, H=0.3288672381, I=0.3288672381, J=0.3288672381, K=0.3288672381, L=0.3288672381, M=0.3288672381, N=0.3288672381
[113] A="Total units of increase in units of annual ln(income) for children currently under 5 — Present value"
    B:N  =B112*B100   <- as written in B113  fmt #,##0
        values: B=1267.700525, C=482.0026231, D=570.6746779, E=2125.888579, F=552.2705162, G=835.9621249, H=614.6869858, I=1696.965996, J=1202.437905, K=302.2980018, L=353.1136108, M=1136.162513, N=507.8367392
[114] A="Total units of increase in units of annual ln(income) for children currently aged 5-14 — Present value"
    B:N  =B112*B101   <- as written in B114  fmt #,##0
        values: B=340.6785294, C=147.5533666, D=174.6065041, E=648.8443071, F=168.209722, G=254.7664781, H=187.1285553, I=517.9478816, J=368.2792205, K=77.80595795, L=106.5740745, M=345.6889309, N=146.3008482
[115] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:N  =index('Moral weights and discount rate'!$A$1:$ZW$39,match($A115,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZW1,0))   <- as written in B115  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041
[116] A="Total units of value from development benefits (before internal and external validity adjustments)"
    B:N  =B115*sum(B113:B114)   <- as written in B116  fmt 0
        values: B=2320.400486, C=908.2573043, D=1075.213465, E=4003.093375, F=1039.433267, G=1573.588746, H=1156.775305, I=3195.445268, J=2266.065807, K=548.3740977, L=663.1891439, M=2137.859729, N=943.7210534
[117] A="Units of value per treatment-year (before internal and external validity adjustments)"
    B:N  =B116/B18   <- as written in B117  fmt #,##0.00
        values: B=0.1308053299, C=0.04384419235, D=0.05190364643, E=0.1932408306, F=0.06272054167, G=0.09495206831, H=0.06980108876, I=0.1542533336, J=0.118453176, K=0.03550968489, L=0.04001755925, M=0.1290007974, N=0.06111017528
[118] A="Internal validity adjustment — SMC" [note]
    B:N  =B24   <- as written in B118  fmt 0%
        values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95, J=0.95, K=0.95, L=0.95, M=0.95, N=0.95
[119] A="External validity adjustment — SMC" [note]
    B:N  =B25   <- as written in B119  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1
[121] A="Total units of value from development benefits (before accounting for leverage and funging)"
    B:N  =B116*B118*B119   <- as written in B121  fmt #,##0
        values: B=2204.380462, C=862.8444391, D=1021.452792, E=3802.938706, F=987.4616033, G=1494.909309, H=1098.93654, I=3035.673004, J=2152.762517, K=520.9553928, L=630.0296867, M=2030.966742, N=896.5350007
[123] A="Initial results" [note]
[124] A="Initial cost per life saved estimate"
    B:N  =B14/B89   <- as written in B124  fmt "$"#,##0
        values: B=1792.810752, C=2513.445807, D=3443.5724, E=1899.984364, F=2825.656506, G=2541.848109, H=3559.281046, I=1780.29277, J=3457.06873, K=6129.59545, L=3717.232358, M=2448.923322, N=5219.775952
[125] A="Total units of value generated"
    B:N  =sum(B72,B86,B121)   <- as written in B125  fmt #,##0
        values: B=9256.34189, C=6154.188486, D=4778.162187, E=10731.55211, F=5323.691018, G=6543.550649, H=4670.218013, I=10503.57129, J=5673.765785, K=2567.856126, L=4019.352531, M=6901.812519, N=3219.565928
[126] A="Units of value generated per dollar spent"
    B:N  =B125/B14   <- as written in B126  fmt 0.000
        values: B=0.08212355188, C=0.05295361636, D=0.04111362008, E=0.09233946842, F=0.04580761419, G=0.05630387686, H=0.04018481617, I=0.09037781114, J=0.04959342219, K=0.02296586521, L=0.03458445454, M=0.05938653539, N=0.02879449373
[128] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:N  =B126/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B128  fmt #,##0.0
        values: B=24.48135966, C=15.78568508, D=12.25613478, E=27.52676529, F=13.65543322, G=16.78441115, H=11.97925461, I=26.9419874, J=14.78399774, K=6.846216381, L=10.30976438, M=17.703364, N=8.583753883
[130] A="Percent of total units of value generated from mortality reduction in treated populations (children aged 3- to 59-months)"
    B:N  =B72/B125   <- as written in B130  fmt 0%
        values: B=0.7147085477, C=0.8365886665, D=0.7269093441, E=0.6167502829, F=0.6723728918, G=0.7022776001, H=0.6829409752, I=0.6913842637, J=0.5228636006, K=0.7483415005, L=0.7395224446, M=0.5466070363, N=0.6332681609
[131] A="Percent of total units of value generated from mortality reduction in untreated populations"
    B:N  =B86/B125   <- as written in B131  fmt 0%
        values: B=0.0471433277, C=0.02320691162, D=0.05931541091, E=0.02887984895, F=0.142142714, G=0.06926702616, H=0.08175169295, I=0.01960232176, J=0.09771246858, K=0.04878288368, L=0.1037285065, M=0.1591272564, N=0.08826728183
[132] A="Percent of total units of value generated from development benefits"
    B:N  =B121/B125   <- as written in B132  fmt 0%
        values: B=0.2381481246, C=0.1402044219, D=0.213775245, E=0.3543698681, F=0.1854843942, G=0.2284553737, H=0.2353073318, I=0.2890134145, J=0.3794239308, K=0.2028756158, L=0.156749049, M=0.2942657073, N=0.2784645573
[134] A="Supplemental charity-level adjustments — Malaria Consortium" [note]
[136] A="Risk of wastage"
[137] A="Double treatment" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[138] A="Ineffective goods" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[139] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[140] A="Total adjustment for risk of wastage"
    B:N  =SUM(B137:B139)   <- as written in B140  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[142] A="Quality of monitoring and evaluation"
[143] A="Misappropriation without monitoring results" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[144] A="False monitoring results" [note]
    B:N  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02  fmt 0%
[145] A="Total adjustment for quality of monitoring and evaluation"
    B:N  =sum(B142:B144)   <- as written in B145  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02
[147] A="Confidence in funds being used for intended purpose"
[148] A="Change of priorities" [note]
    B:N  entered values: B=0.01, C=0.01, D=0.01, E=0.01, F=0.01, G=0.01, H=0.01, I=0.01, J=0.01, K=0.01, L=0.01, M=0.01, N=0.01  fmt 0%
[149] A="Non-funding bottlenecks" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[150] A="Within-org fungibility" [note]
    B:N  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05  fmt 0%
[151] A="Total adjustment for confidence in funds being used for intended purpose"
    B:N  =sum(B148:B150)   <- as written in B151  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06
[153] A="Total adjustment factor"
    B:N  =1-sum(B140,B145,B151)   <- as written in B153  fmt 0%
        values: B=0.92, C=0.92, D=0.92, E=0.92, F=0.92, G=0.92, H=0.92, I=0.92, J=0.92, K=0.92, L=0.92, M=0.92, N=0.92
[155] A="Results after supplemental charity-level adjustments"
[156] A="Malaria-attributable deaths averted"
    B:N  =B89*B153   <- as written in B156  fmt #,##0
        values: B=57.83956817, C=42.53960669, D=31.04944042, E=56.27467158, F=37.83934666, G=42.0642743, H=30.04005435, I=60.0580971, J=30.44578245, K=16.78200672, L=28.76360307, M=43.6604099, N=19.70715084
[157] A="Cost per death averted, after supplemental charity-level adjustments"
    B:N  =B14/B156   <- as written in B157  fmt "$"#,##0
        values: B=1948.707339, C=2732.006312, D=3743.013478, E=2065.200395, F=3071.365767, G=2762.878379, H=3868.783746, I=1935.100837, J=3757.683402, K=6662.60375, L=4040.469954, M=2661.873176, N=5673.669513
[159] A="Total units of value generated"
    B:N  =sum(B72,B86,B121)*B153   <- as written in B159  fmt #,##0
        values: B=8515.834539, C=5661.853407, D=4395.909212, E=9873.027941, F=4897.795737, G=6020.066597, H=4296.600572, I=9663.28559, J=5219.864522, K=2362.427636, L=3697.804328, M=6349.667517, N=2962.000653
[160] A="Units of value generated per dollar spent"
    B:N  =B159/B14   <- as written in B160  fmt #,##0.000
        values: B=0.07555366773, C=0.04871732705, D=0.03782453048, E=0.08495231095, F=0.04214300505, G=0.05179956671, H=0.03697003087, I=0.08314758625, J=0.04562594841, K=0.02112859599, L=0.03181769818, M=0.05463561256, N=0.02649093423
[161] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:N  =B160/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B161  fmt #,##0.0
        values: B=22.52285089, C=14.52283027, D=11.275644, E=25.32462407, F=12.56299856, G=15.44165826, H=11.02091424, I=24.78662841, J=13.60127792, K=6.29851907, L=9.484983234, M=16.28709488, N=7.897053573
[163] A="Supplemental intervention-level adjustments — SMC" [note]
[164] A="Outcomes included in our core model (above)"
[165]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="SMC",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A165; the stored result is all the export keeps
        values: A=Malaria child mortality
[166]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A166; the stored result is all the export keeps
        values: A=Developmental effects
[167]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A167; the stored result is all the export keeps
        values: A=Malaria adult mortality
[169] A="Supplemental intervention-level adjustments"
[170]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="SMC",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A170; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Malaria morbidity
    B:N  =iferror(if(isblank($A170),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A170)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B170  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09
[171]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A171; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Short-term anemia effects
    B:N  =iferror(if(isblank($A171),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A171)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B171  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09
[172]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A172; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Investment of income increases
    B:N  =iferror(if(isblank($A172),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A172)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B172  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05
[173]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A173; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Rebound effects / decreased immunity dev…
    B:N  =iferror(if(isblank($A173),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A173)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B173  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04
[174]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A174; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Drug resistance
    B:N  =iferror(if(isblank($A174),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A174)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B174  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04
[175]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A175; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Effect on fertility
    B:N  =iferror(if(isblank($A175),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A175)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B175  (pattern 2 of 2 in this row)  fmt 0%
        values: B=Not specified, C=Not specified, D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified, I=Not specified, J=Not specified, K=Not specified, L=Not specified, M=Not specified, N=Not specified
[176]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A176; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Treatment costs averted from prevention
    B:N  =iferror(if(isblank($A176),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A176)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B176  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06
[177]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A177; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Subnational adjustments
    B:N  =iferror(if(isblank($A177),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A177)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B177  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.032, C=0.032, D=0.032, E=0.032, F=0.032, G=0.032, H=0.032, I=0.032, J=0.032, K=0.032, L=0.032, M=0.032, N=0.032
[178]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A178; the stored result is all the export keeps
        values: A=Marginal funding goes to lower priority …
    B:N  entered values: B=-0.15, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=-0.05, K=-0.1, L=0, M=0, N=0  fmt 0%
[179]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A179; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Counterfactual mortality rates
    B:N  =iferror(if(isblank($A179),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A179)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B179  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.016, C=-0.016, D=-0.016, E=-0.016, F=-0.016, G=-0.016, H=-0.016, I=-0.016, J=-0.016, K=-0.016, L=-0.016, M=-0.016, N=-0.016
[180]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A180; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Serious adverse events due to side effec…
    B:N  =iferror(if(isblank($A180),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A180)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B180  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.006, C=-0.006, D=-0.006, E=-0.006, F=-0.006, G=-0.006, H=-0.006, I=-0.006, J=-0.006, K=-0.006, L=-0.006, M=-0.006, N=-0.006
[181]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A181; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Failure to ingest first day of treatment…
    B:N  =iferror(if(isblank($A181),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A181)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B181  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.035, C=-0.035, D=-0.035, E=-0.035, F=-0.035, G=-0.035, H=-0.035, I=-0.035, J=-0.035, K=-0.035, L=-0.035, M=-0.035, N=-0.035
[182] A="Long-lasting insecticide-treated net (LLIN) distributions not accounted for in GBD 2019 estimates"
    B:N  entered values: B=0, C=-0.05, D=-0.05, E=-0.05, F=-0.05, G=-0.05, H=-0.05, I=-0.05, J=0, K=0, L=0, M=0, N=0  fmt 0%
[184] A="Total adjustment factor"
    B:N  =1+sum(B167:B183)   <- as written in B184  fmt 0%
        values: B=1.035, C=1.135, D=1.135, E=1.135, F=1.135, G=1.135, H=1.135, I=1.135, J=1.135, K=1.085, L=1.185, M=1.185, N=1.185
[186] A="Results after supplemental intervention-level adjustments"
[188] A="Total units of value generated, before accounting for leverage/funging" [note]
    B:N  =B159*B184   <- as written in B188  fmt #,##0
        values: B=8813.888748, C=6426.203617, D=4989.356955, E=11205.88671, F=5558.998161, G=6832.775588, H=4876.641649, I=10967.82914, J=5924.546233, K=2563.233985, L=4381.898129, M=7524.356008, N=3509.970774
[189] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:N  =B188/B14   <- as written in B189  fmt 0.000
        values: B=0.0781980461, C=0.0552941662, D=0.04293084209, E=0.09642087293, F=0.04783231073, G=0.05879250822, H=0.04196098504, I=0.09437251039, J=0.05178545145, K=0.02292452665, L=0.03770397234, M=0.06474320088, N=0.03139175707
[191] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:N  =B189/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B191  fmt #,##0.0
        values: B=23.31115067, C=16.48341236, D=12.79785594, E=28.74344832, F=14.25900336, G=17.52628212, H=12.50873766, I=28.13282324, J=15.43745044, K=6.833893191, L=11.23970513, M=19.30020743, N=9.358008483
[193] A="Leverage/Funging adjustment" [note]
[195] A="Cost per treatment breakdown:"
[196] A="Malaria Consortium" [note]
    B:N  =B17*B7   <- as written in B196  fmt "$"#,##0.00
        values: B=5.637187663, C=4.827287614, D=4.827287614, E=4.827287614, F=6.034109517, G=6.034109517, H=6.034109517, I=4.827287614, J=5.227261083, K=6.475448975, L=6.034109517, M=6.034109517, N=6.475448975
[197] A="Other philanthropic actors" [note]
    B:N  =B17*B8   <- as written in B197  fmt "$"#,##0.00
        values: B=0.05164248879, C=0.2154490716, D=0.2154490716, E=0.2154490716, F=0.2693113395, G=0.2693113395, H=0.2693113395, I=0.2154490716, J=0.1463087463, K=0, L=0.2693113395, M=0.2693113395, N=0
[198] A="Domestic government" [note]
    B:N  =B17*B9   <- as written in B198  fmt "$"#,##0.00
        values: B=0.6649788485, C=0.5674633147, D=0.5674633147, E=0.5674633147, F=0.7093291434, G=0.7093291434, H=0.7093291434, I=0.5674633147, J=0.6067101705, K=0.764871025, L=0.7093291434, M=0.7093291434, N=0.764871025
[199] A="Total costs"
    B:N  =sum(B196:B198)   <- as written in B199  fmt "$"#,##0.00
        values: B=6.353809, C=5.6102, D=5.6102, E=5.6102, F=7.01275, G=7.01275, H=7.01275, I=5.6102, J=5.98028, K=7.24032, L=7.01275, M=7.01275, N=7.24032
[200] A="CHECKSUM"
    B:N  =B199-B17   <- as written in B200  fmt #,##0.00
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[202] A="Total expenditure attributable to different actors:"
[203] A="Malaria Consortium"
    B:N  =B13   <- as written in B203  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000
[204] A="Other philanthropic actors"
    B:N  =B197/B196*B203   <- as written in B204  fmt "$"#,##0
        values: B=916.1037716, C=4463.149679, D=4463.149679, E=4463.149679, F=4463.149679, G=4463.149679, H=4463.149679, I=4463.149679, J=2798.956163, K=0, L=4463.149679, M=4463.149679, N=0
[205] A="Domestic government"
    B:N  =B198/B196*B203   <- as written in B205  fmt "$"#,##0
        values: B=11796.28723, C=11755.32432, D=11755.32432, E=11755.32432, F=11755.32432, G=11755.32432, H=11755.32432, I=11755.32432, J=11606.6552, K=11811.86089, L=11755.32432, M=11755.32432, N=11811.86089
[206] A="Total expenditure"
    B:N  =sum(B203:B205)   <- as written in B206  fmt "$"#,##0
        values: B=112712.391, C=116218.474, D=116218.474, E=116218.474, F=116218.474, G=116218.474, H=116218.474, I=116218.474, J=114405.6114, K=111811.8609, L=116218.474, M=116218.474, N=111811.8609
[208] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[209] A="Domestic government"
    B:N  ='Value of counterfactual spendin'!$B$42   <- as written in B209  fmt 0.00000
        values: B=0.005071038557, C=0.005071038557, D=0.005071038557, E=0.005071038557, F=0.005071038557, G=0.005071038557, H=0.005071038557, I=0.005071038557, J=0.005071038557, K=0.005071038557, L=0.005071038557, M=0.005071038557, N=0.005071038557
[210] A="The Global Fund"
    B:N  ='Value of counterfactual spendin'!$B$44   <- as written in B210  fmt 0.00000
        values: B=0.01665469029, C=0.01665469029, D=0.01665469029, E=0.01665469029, F=0.01665469029, G=0.01665469029, H=0.01665469029, I=0.01665469029, J=0.01665469029, K=0.01665469029, L=0.01665469029, M=0.01665469029, N=0.01665469029
[212] A="Probability of scenarios in absence of philanthropic funding"
[213] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:N  entered values: B=0, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0, K=0, L=0, M=0, N=0  fmt 0%
[214] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note]
    B:N  entered values: B=0.5, C=0.2, D=0.1, E=0.2, F=0.1, G=0.2, H=0.2, I=0.2, J=0.65, K=0.45, L=0.1, M=0.2, N=0.2  fmt 0%
[215] A="Scenario 3: Government financial costs would stay the same" [note]
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[216] A="Scenario 4: Distributions would go unfunded" [note]
    B:N  =1-sum(B213:B215)   <- as written in B216  fmt 0%
        values: B=0.5, C=0.75, D=0.85, E=0.75, F=0.85, G=0.75, H=0.75, I=0.75, J=0.35, K=0.55, L=0.9, M=0.8, N=0.8
[218] A="Expected change in amount of funding spent on SMC by non-philanthropic actors in absence of philanthropic funding"
[219] A="Scenario 1: Government costs would replace philanthropic costs"
    B:N  =SUM(B203:B204)   <- as written in B219  fmt "$"#,##0
        values: B=100916.1038, C=104463.1497, D=104463.1497, E=104463.1497, F=104463.1497, G=104463.1497, H=104463.1497, I=104463.1497, J=102798.9562, K=100000, L=104463.1497, M=104463.1497, N=100000
[220] A="Scenario 2: Global Fund and/or PMI costs would replace philanthropic costs"
    B:N  =SUM(B203,B204)   <- as written in B220  fmt "$"#,##0
        values: B=100916.1038, C=104463.1497, D=104463.1497, E=104463.1497, F=104463.1497, G=104463.1497, H=104463.1497, I=104463.1497, J=102798.9562, K=100000, L=104463.1497, M=104463.1497, N=100000
[221] A="Scenario 3: Government financial costs would stay the same"
    B:N  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt "$"#,##0
[222] A="Scenario 4: Distributions would go unfunded"
    B:N  =-B205   <- as written in B222  fmt "$"#,##0
        values: B=-11796.28723, C=-11755.32432, D=-11755.32432, E=-11755.32432, F=-11755.32432, G=-11755.32432, H=-11755.32432, I=-11755.32432, J=-11606.6552, K=-11811.86089, L=-11755.32432, M=-11755.32432, N=-11811.86089
[225] A="Units of value generated by changes in amount of funding spent on SMC by other actors in absence of philanthropic spending"
[226] A="Scenario 1: Government costs would replace philanthropic costs"
    B:N  =B219*B$189   <- as written in B226  fmt #,##0
        values: B=7891.442135, C=5776.20276, D=4484.690983, E=10072.42808, F=4996.713836, G=6141.650586, H=4383.376661, I=9858.449679, J=5323.490353, K=2292.452665, L=3938.675706, M=6763.278684, N=3139.175707
[227] A="Scenario 2: Global Fund and/or PMI costs would replace philanthropic costs"
    B:N  =B220*B$189   <- as written in B227  fmt #,##0
        values: B=7891.442135, C=5776.20276, D=4484.690983, E=10072.42808, F=4996.713836, G=6141.650586, H=4383.376661, I=9858.449679, J=5323.490353, K=2292.452665, L=3938.675706, M=6763.278684, N=3139.175707
[228] A="Scenario 3: Government financial costs would stay the same"
    B:N  =B221*B$189   <- as written in B228  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[229] A="Scenario 4: Distributions would go unfunded"
    B:N  =B222*B$189   <- as written in B229  fmt #,##0
        values: B=-922.4466128, C=-650.0008566, D=-504.665972, E=-1133.458632, F=-562.2843255, G=-691.1250015, H=-493.2649878, I=-1109.379466, J=-601.0558795, K=-270.7813198, L=-443.2224229, M=-761.0773237, N=-370.7950676
[231] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[232] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =-B219*B$209   <- as written in B232  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-511.7494532
    C:N  =-C219*C209   <- as written in C232  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-529.7366598, D=-529.7366598, E=-529.7366598, F=-529.7366598, G=-529.7366598, H=-529.7366598, I=-529.7366598, J=-521.2974703, K=-507.1038557, L=-529.7366598, M=-529.7366598, N=-507.1038557
[233] A="Scenario 2: Global Fund and/or PMI costs would replace philanthropic costs"
    B:N  =-B220*B$210   <- as written in B233  fmt #,##0
        values: B=-1680.726454, C=-1739.801405, D=-1739.801405, E=-1739.801405, F=-1739.801405, G=-1739.801405, H=-1739.801405, I=-1739.801405, J=-1712.084777, K=-1665.469029, L=-1739.801405, M=-1739.801405, N=-1665.469029
[234] A="Scenario 3: Government financial costs would stay the same"
    B:N  =-B221*B$209   <- as written in B234  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[235] A="Scenario 4: Distributions would go unfunded"
    B:N  =-B222*B$209   <- as written in B235  fmt #,##0
        values: B=59.81942737, C=59.61170286, D=59.61170286, E=59.61170286, F=59.61170286, G=59.61170286, H=59.61170286, I=59.61170286, J=58.85779605, K=59.898402, L=59.61170286, M=59.61170286, N=59.898402
[237] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[238] A="Scenario 1: Government costs would replace philanthropic costs"
    B:N  =B226+B232   <- as written in B238  fmt #,##0
        values: B=7379.692682, C=5246.466101, D=3954.954324, E=9542.691421, F=4466.977176, G=5611.913926, H=3853.640001, I=9328.713019, J=4802.192883, K=1785.348809, L=3408.939046, M=6233.542024, N=2632.071851
[239] A="Scenario 2: Global Fund and/or PMI costs would replace philanthropic costs"
    B:N  =B227+B233   <- as written in B239  fmt #,##0
        values: B=6210.715682, C=4036.401356, D=2744.889579, E=8332.626676, F=3256.912431, G=4401.849181, H=2643.575256, I=8118.648274, J=3611.405576, K=626.983636, L=2198.874301, M=5023.477279, N=1473.706678
[240] A="Scenario 3: Government financial costs would stay the same"
    B:N  =B228+B234   <- as written in B240  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[241] A="Scenario 4: Distributions would go unfunded"
    B:N  =B229+B235   <- as written in B241  fmt #,##0
        values: B=-862.6271854, C=-590.3891537, D=-445.0542691, E=-1073.846929, F=-502.6726227, G=-631.5132987, H=-433.653285, I=-1049.767763, J=-542.1980835, K=-210.8829178, L=-383.61072, M=-701.4656208, N=-310.8966656
[243] A="Net units of value created by philanthropic spending"
[244] A="Scenario 1: Government costs would replace philanthropic costs"
    B:N  =(B$188*B$7)-B238   <- as written in B244  fmt #,##0
        values: B=440.1119282, C=282.9505196, D=338.1298857, E=99.39587174, F=316.2538975, G=267.3368956, H=342.4585029, I=108.5380203, J=376.3522618, K=507.1038557, L=361.4581877, M=240.7780635, N=507.1038557
[245] A="Scenario 2: Global Fund and/or PMI costs would replace philanthropic costs"
    B:N  =(B$188*B$7)-B239   <- as written in B245  fmt #,##0
        values: B=1609.088929, C=1493.015265, D=1548.194631, E=1309.460617, F=1526.318642, G=1477.401641, H=1552.523248, I=1318.602765, J=1567.139569, K=1665.469029, L=1571.522933, M=1450.842809, N=1665.469029
[246] A="Scenario 3: Government financial costs would stay the same"
    B:N  =(B$188*B$7)-B240   <- as written in B246  fmt #,##0
        values: B=7819.80461, C=5529.41662, D=4293.084209, E=9642.087293, F=4783.231073, G=5879.250822, H=4196.098504, I=9437.251039, J=5178.545145, K=2292.452665, L=3770.397234, M=6474.320088, N=3139.175707
[247] A="Scenario 4: Distributions would go unfunded"
    B:N  =(B$188*B$7)-B241   <- as written in B247  fmt #,##0
        values: B=8682.431796, C=6119.805774, D=4738.138478, E=10715.93422, F=5285.903696, G=6510.764121, H=4629.751789, I=10487.0188, J=5720.743228, K=2503.335583, L=4154.007954, M=7175.785709, N=3450.072372
[248] A="Overall"
    B:N  =SUMPRODUCT(B244:B247,B213:B216)   <- as written in B248  fmt #,##0
        values: B=5145.760362, C=4902.604909, D=4199.143664, E=8303.812583, F=4661.462701, G=5191.920263, H=3799.941417, I=8134.411556, J=3020.90085, K=2126.295634, L=3895.759452, M=6030.797129, N=3093.151704
[251] A="Results after leverage / funging adjustment"
[253] A="Total units of value generated, after accounting for leverage/funging"
    B:N  =B248   <- as written in B253  fmt #,##0
        values: B=5145.760362, C=4902.604909, D=4199.143664, E=8303.812583, F=4661.462701, G=5191.920263, H=3799.941417, I=8134.411556, J=3020.90085, K=2126.295634, L=3895.759452, M=6030.797129, N=3093.151704
[254] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:N  =B253/SUM(B203:B204)   <- as written in B254  fmt 0.000
        values: B=0.05099047793, C=0.04693142916, D=0.04019736794, E=0.07949035242, F=0.0446230342, G=0.04970097378, H=0.03637590316, I=0.07786871812, J=0.02938649343, K=0.02126295634, L=0.03729314561, M=0.05773133538, N=0.03093151704
[256] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:N  =B254/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B256  fmt #,##0.0
        values: B=15.20046565, C=13.99044696, D=11.98299635, E=23.69639236, F=13.30230518, G=14.8160593, H=10.84380239, I=23.21297668, J=8.760231363, K=6.338572427, L=11.11723604, M=17.20994225, N=9.220809087
[257] A="% change in cost-effectiveness from leverage and funging"
    B:N  =(B256-B191)/B191   <- as written in B257  fmt 0%
        values: B=-0.34793156, C=-0.1512408562, D=-0.06367157078, E=-0.1755897866, F=-0.06709432358, G=-0.1546376352, H=-0.1331017819, I=-0.1748792334, J=-0.4325337985, K=-0.07248002715, L=-0.01089611264, M=-0.1083027315, N=-0.01466117457
[259] A="Cost per life saved estimates"
[260] A="Number of deaths averted, after supplemental charity-level adjustments"
    B:N  =B156   <- as written in B260  fmt #,##0
        values: B=57.83956817, C=42.53960669, D=31.04944042, E=56.27467158, F=37.83934666, G=42.0642743, H=30.04005435, I=60.0580971, J=30.44578245, K=16.78200672, L=28.76360307, M=43.6604099, N=19.70715084
[261] A="Supplemental intervention-level adjustments that impact cost per life saved"
    B:N  =sum(arrayformula(SUMIF($A$170:$A$181,filter('Supplemental intervention-level'!$C$51:$C$66,'Supplemental intervention-level'!$N$51:$N$66="Yes"),B170:B181)))   <- Google-only formula recovered from the export wrapper, as in B261; the stored result is all the export keeps  fmt 0%
        values: B=-0.214, C=-0.064, D=-0.064, E=-0.064, F=-0.064, G=-0.064, H=-0.064, I=-0.064, J=-0.114, K=-0.164, L=-0.064, M=-0.064, N=-0.064
[262] A="Funging adjustment"
    B:N  =if(B257<0,B257,0)   <- as written in B262  fmt 0%
        values: B=-0.34793156, C=-0.1512408562, D=-0.06367157078, E=-0.1755897866, F=-0.06709432358, G=-0.1546376352, H=-0.1331017819, I=-0.1748792334, J=-0.4325337985, K=-0.07248002715, L=-0.01089611264, M=-0.1083027315, N=-0.01466117457
[263] A="Cost per life saved, after all adjustments"
    B:N  =B14/(B260*(1+B261)*(1+B262))   <- as written in B263  fmt "$"#,##0
        values: B=3802.164423, C=3438.914543, D=4270.879639, E=2676.35049, F=3517.369189, G=3491.748939, H=4767.93686, I=2505.591313, J=7473.885922, K=8592.399025, L=4364.295257, M=3189.290468, N=6151.805421
```
