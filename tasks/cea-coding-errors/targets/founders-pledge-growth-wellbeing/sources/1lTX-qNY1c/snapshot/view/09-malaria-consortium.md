# Malaria Consortium

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Seasonal malaria chemoprevention (SMC) - Malaria Consortium" | B="Burkina Faso" | C="Nigeria" | D="Togo" | E="Chad" | F="FCT, Nigeria" | G="Oyo, Nigeria" | H="Mozambique"
[5] A="Funding allocation"
[7] A="Percentage of total program costs covered by Malaria Consortium" [note]
    B:E  entered values: B=0.9048395507, C=0.8625818405, D=0.8907364957, E=0.9058364642  fmt 0%
    F  =C7   <- as written in F7  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.8625818405
    G  =C7   <- as written in G7  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.8625818405
    H  =$E7   <- as written in H7  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.9058364642
[8] A="Percentage of total program costs covered by other philanthropic actors" [note]
    B:E  entered values: B=0, C=0.03062828216, D=0.01299940541, E=0  fmt 0%
    F  =C8   <- as written in F8  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.03062828216
    G  =C8   <- as written in G8  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.03062828216
    H  =$E8   <- as written in H8  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0
[9] A="Percentage of total program costs covered by domestic governments" [note]
    B:E  entered values: B=0.09516044931, C=0.1067898773, D=0.09626409887, E=0.09416353577  fmt 0%
    F  =C9   <- as written in F9  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.1067898773
    G  =C9   <- as written in G9  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.1067898773
    H  =$E9   <- as written in H9  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.09416353577
[11] A="Number of children treated with SMC with a hypothetical donation"
[13] A="Donation to Malaria Consortium (arbitrary size)" [note]
    B:H  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000  fmt "$"#,##0
[14] A="Total amount spent on the program by all contributors" [note]
    B:H  =B13/B7   <- as written in B14  fmt "$"#,##0
        values: B=110516.8313, C=115931.0286, D=112266.6473, E=110395.2026, F=115931.0286, G=115931.0286, H=110395.2026
[15] A="Cost per SMC cycle administered" [note]
    B:G  entered values: B=1.457692683, C=1.710182366, D=1.658323216, E=1.975759321, F=1.828531008, G=1.828531008  fmt "$"#,##0.00
    H  =$E15   <- as written in H15  fmt "$"#,##0.00
        values: H=1.975759321
[16] A="Average number of SMC cycles per year" [note]
    B:H  entered values: B=4.3, C=4.55, D=4, E=4, F=5, G=5, H=4  fmt #,##0.0
[17] A="Cost per child treated with all cycles of SMC" [note]
    B:H  =B15*B16   <- as written in B17  fmt "$"#,##0.00
        values: B=6.268078537, C=7.781329766, D=6.633292865, E=7.903037286, F=9.142655042, G=9.142655042, H=7.903037286
[18] A="Total number of children treated in one year"
    B:H  =B14/B17   <- as written in B18  fmt #,##0
        values: B=17631.69218, C=14898.614, D=16924.72345, E=13968.70578, F=12680.23654, G=12680.23654, H=13968.70578
[20] A="SMC effectiveness from RCTs"
[22] A="Rate ratio for malaria cases (intention to treat effect)" [note]
    B:H  entered values: B=0.25, C=0.25, D=0.25, E=0.25, F=0.25, G=0.25, H=0.5  fmt #,##0.00
[23] A="Corresponding reduction in clinical malaria among children targeted"
    B:H  =1-B22   <- as written in B23  fmt 0%
        values: B=0.75, C=0.75, D=0.75, E=0.75, F=0.75, G=0.75, H=0.5
[24] A="Internal validity adjustment — SMC" [note]
    B:H  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95  fmt 0%
[25] A="External validity adjustment — SMC" [note]
    B:H  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1  fmt 0%
[26] A="Estimated coverage in trials considered in GiveWell's meta-analysis" [note]
    B:H  entered values: B=0.8977, C=0.8977, D=0.8977, E=0.8977, F=0.8977, G=0.8977, H=0.8977  fmt 0%
[27] A="Expected reduction in malaria cases among children treated"
    B:H  =B23/B26*B24*B25   <- as written in B27  fmt 0%
        values: B=0.7936949983, C=0.7936949983, D=0.7936949983, E=0.7936949983, F=0.7936949983, G=0.7936949983, H=0.5291299989
[29] A="Baseline mortality rate"
[31] A="In this section, we estimate all-cause mortality rates and the fraction of all-cause mortality that is expected to come from malaria deaths in targeted populations."
[33] A="Percent of 3- to 59-month old deaths due to malaria—using 2019 GBD data"
[34] A="Number of under-5 deaths from malaria (per year)" [note]
    B:H  entered values: B=16395.37, C=17893.75424, D=1880.41, E=4525.73, F=2207.918385, G=3534.070634, H=3006.92809  fmt #,##0
[35] A="Number of "Early neonatal" (0-6 days) deaths from malaria (per year)" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt #,##0
[36] A="Number of "Late neonatal" (7-27 days) deaths from malaria (per year)" [note]
    B:H  entered values: B=683.01, C=577.3794155, D=82.14, E=207.99, F=97.51963865, G=156.093311, H=119.5600519  fmt #,##0
[37] A="Number of "Post neonatal" (28-364 days) deaths from malaria (per year)" [note]
    B:H  entered values: B=5135.61, C=3497.962971, D=575.08, E=1402.47, F=527.839153, G=844.8776289, H=1570.005636  fmt #,##0
[38] A="Mortality rate from malaria in each month of life for 1-2 month olds compared to 3-11 month olds" [note]
    B:H  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1  fmt #,##0.0
[39] A="Number of annual malaria deaths in post-neonatal period in each monthly age bracket" [note]
    B:H  =B37/11   <- as written in B39  fmt #,##0
        values: B=466.8736364, C=317.9966337, D=52.28, E=127.4972727, F=47.98537755, G=76.80705717, H=142.7277851
[40] A="Number of malaria deaths in 1-2 month olds (per year)" [note]
    B:H  =2*B39*B38   <- as written in B40  fmt #,##0
        values: B=933.7472727, C=635.9932675, D=104.56, E=254.9945455, F=95.97075509, G=153.6141143, H=285.4555702
[41] A="Number of remaining malaria deaths in 3-59 months olds (per year)" [note]
    B:H  =B34-sum(B35:B36,B40)   <- as written in B41  fmt #,##0
        values: B=14778.61273, C=16680.38156, D=1693.71, E=4062.745455, F=2014.427992, G=3224.363209, H=2601.912468
[42] A="Percentage of annual under-5 malaria deaths that occur in 3-59 month olds"
    B:H  =B41/B34   <- as written in B42  fmt 0%
        values: B=0.9013894, C=0.932190156, D=0.9007131423, E=0.8976994771, F=0.9123652418, G=0.9123652418, H=0.8653058503
[44] A="Under-5 mortality rate from malaria (per 100,000 child years)" [note]
    B:E,G:H  entered values: B=405.33, C=282.8592073, D=168.67, E=135.8, G=387.6351241, H=304.7597655  fmt #,##0
    F  =242.46781864501*(1-AMF!$F$87)   <- as written in F44  fmt #,##0
        values: F=167.3668299
[45] A="Estimated population of 3-59 month olds" [note]
    B:H  =((56/59)*(B34/B44))*100000   <- as written in B45  fmt #,##0
        values: B=3839268.527, C=6004366.091, D=1058158.494, E=3163187.14, F=1252130.634, G=865342.6686, H=936486.2965
[46] A="Mortality rate from malaria for 3-59 month olds (per 1,000 child years)"
    B:H  =(B41/B45)*1000   <- as written in B46  fmt 0.0
        values: B=3.849330315, C=2.778042062, D=1.600620332, E=1.284383527, F=1.608800181, G=3.726111431, H=2.778377513
[48] A="Mortality by age group"
[49] A="Malaria deaths in 3- to 59-month olds" [note]
    B:H  =B41   <- as written in B49  fmt #,##0
        values: B=14778.61273, C=16680.38156, D=1693.71, E=4062.745455, F=2014.427992, G=3224.363209, H=2601.912468
[50] A="Malaria deaths, all ages (GBD)" [note]
    B:H  entered values: B=26304.75, C=29212.73329, D=5436.19, E=7194.2, F=4412, G=7062, H=6890  fmt #,##0
[52] A="Ratio of malaria deaths at all ages to malaria deaths at 3- to 59-months"
    B:H  =B50/B49   <- as written in B52  fmt 0%
        values: B=1.779920111, C=1.751322845, D=3.209634471, E=1.770773011, F=2.190199907, G=2.190199907, H=2.648052187
[54] A="Malaria prevalence"
[55] A="Malaria prevalence (Age 1-4)" [note]
    B  =37156.13/100000   <- as written in B55  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3715613
    C,G:H  entered values: C=0.2848099183, G=0.4595, H=0.3486  fmt 0%
    D  =32680.46/100000   <- as written in D55  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.3268046
    E  =10177.86/100000   <- as written in E55  (pattern 3 of 4 in this row)  fmt 0%
        values: E=0.1017786
    F  =0.2518*(1-AMF!$F$87)   <- as written in F55  (pattern 4 of 4 in this row)  fmt 0%
        values: F=0.1738084996
[56] A="Malaria prevalence (Age 5-9)" [note]
    B  =38182.93/100000   <- as written in B56  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3818293
    C,G:H  entered values: C=0.2927096004, G=0.4595, H=0.3486  fmt 0%
    D  =33589.94/100000   <- as written in D56  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.3358994
    E  =10467.14/100000   <- as written in E56  (pattern 3 of 4 in this row)  fmt 0%
        values: E=0.1046714
    F  =0.2518*(1-AMF!$F$87)   <- as written in F56  (pattern 4 of 4 in this row)  fmt 0%
        values: F=0.1738084996
[57] A="Malaria prevalence (Age 10-14)" [note]
    B  =35590.3/100000   <- as written in B57  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.355903
    C,G:H  entered values: C=0.2729030731, G=0.4595, H=0.3486  fmt 0%
    D  =31313.64/100000   <- as written in D57  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.3131364
    E  =9784.51/100000   <- as written in E57  (pattern 3 of 4 in this row)  fmt 0%
        values: E=0.0978451
    F  =0.2518*(1-AMF!$F$87)   <- as written in F57  (pattern 4 of 4 in this row)  fmt 0%
        values: F=0.1738084996
[58] A="Malaria prevalence (Age 5-14)" [note]
    B  =36997.27/100000   <- as written in B58  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3699727
    C,G:H  entered values: C=0.2835211157, G=0.4595, H=0.3486  fmt 0%
    D  =32517.22/100000   <- as written in D58  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.3251722
    E  =10161.84/100000   <- as written in E58  (pattern 3 of 4 in this row)  fmt 0%
        values: E=0.1016184
    F  =0.2518*(1-AMF!$F$87)   <- as written in F58  (pattern 4 of 4 in this row)  fmt 0%
        values: F=0.1738084996
[60] A="Mortality reduction in treated population"
[62] A="3- to 59-month old mortality caused directly by malaria (per 1,000 child-years)"
    B:H  =B46   <- as written in B62  fmt 0.0
        values: B=3.849330315, C=2.778042062, D=1.600620332, E=1.284383527, F=1.608800181, G=3.726111431, H=2.778377513
[63] A="Ratio of indirect malaria deaths per direct malaria death" [note]
    B:H  entered values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5  fmt 0%
[64] A="Malaria-attributable deaths in target population (per 1,000 child-years)" [note]
    B:H  =B62*(1+B63)   <- as written in B64  fmt 0.0
        values: B=5.773995473, C=4.167063094, D=2.400930498, E=1.92657529, F=2.413200272, G=5.589167146, H=4.16756627
[65] A="Proportion of annual direct malaria mortality occurring in high-transmission season" [note]
    B:G  entered values: B=0.7, C=0.7, D=0.7, E=0.7, F=0.6, G=0.6  fmt 0%
    H  =average(0.33,0.7)   <- as written in H65  fmt 0%
        values: H=0.515
[66] A="Malaria-attributable deaths per 1000 under-5's during high-transmission season"
    B:H  =B64*B65   <- as written in B66  fmt 0.0
        values: B=4.041796831, C=2.916944165, D=1.680651348, E=1.348602703, F=1.447920163, G=3.353500288, H=2.146296629
[67] A="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note]
    B:H  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1  fmt 0%
[68] A="Malaria-attributable deaths prevented per 1000 under-5's treated"
    B:H  =B66*B27*B67   <- as written in B68  fmt 0.0
        values: B=3.207953929, C=2.315163995, D=1.333924569, E=1.07037922, F=1.149206991, G=2.661656405, H=1.135669933
[69] A="Malaria-attributable deaths averted in treated population (after internal and external validity adjustments)" [note]
    B:H  =B18*B68/1000   <- as written in B69  fmt #,##0.0
        values: B=56.5616562, C=34.4927347, D=22.57630443, E=14.9518124, F=14.57221649, G=33.75043282, H=15.86383916
[70] A="Value assigned to averting the death of an individual under 5 from malaria" [note]
    B:H  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A70,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B70  fmt 0
        values: B=116.2526158, C=116.2526158, D=116.2526158, E=116.2526158, F=116.2526158, G=116.2526158, H=116.2526158
[72] A="Total units of value from mortality reduction among treated population" [note]
    B:H  =B69*B70   <- as written in B72  fmt #,##0
        values: B=6575.440487, C=4009.870634, D=2624.554445, E=1738.187302, F=1694.058285, G=3923.576099, H=1844.212798
[74] A="Mortality reduction in untreated population" [note]
[76] A="Reduction in malaria incidence for treated population in Cisse et al. 2016" [note]
    B:H  entered values: B=0.6, C=0.6, D=0.6, E=0.6, F=0.6, G=0.6, H=0.6  fmt 0%
[77] A="Reduction in malaria incidence for untreated population in Cisse et al. 2016" [note]
    B:H  entered values: B=0.26, C=0.26, D=0.26, E=0.26, F=0.26, G=0.26, H=0.26  fmt 0%
[78] A="Unadjusted expected reduction in malaria cases in untreated population as a percentage of the reduction in the treated population" [note]
    B:H  =B77/B76   <- as written in B78  fmt 0%
        values: B=0.4333333333, C=0.4333333333, D=0.4333333333, E=0.4333333333, F=0.4333333333, G=0.4333333333, H=0.4333333333
[79] A="Ratio of malaria deaths at all ages to malaria deaths in 3- to 59-month olds"
    B:H  =B52   <- as written in B79  fmt 0%
        values: B=1.779920111, C=1.751322845, D=3.209634471, E=1.770773011, F=2.190199907, G=2.190199907, H=2.648052187
[80] A="Malaria-attributable deaths averted in the untreated population per 1000 under-5's treated (before adjustments)"
    B:H  =B68*B78*(B79-1)   <- as written in B80  fmt 0.0
        values: B=1.084177373, C=0.7537554266, D=1.277243807, E=0.3575084128, F=0.5927072902, G=1.372758056, H=0.8110454372
[81] A="Malaria-attributable deaths averted in untreated population (before adjustments)"
    B:H  =B18*B80/1000   <- as written in B81  fmt 0.0
        values: B=19.1158817, C=11.22991115, D=21.61699822, E=4.993929832, F=7.515668641, G=17.40689687, H=11.32925509
[82] A="Adjustment to account for higher proportion of people being covered in the trial than in targeted population" [note]
    B:H  entered values: B=0.31, C=0.31, D=0.31, E=0.31, F=0.31, G=0.31, H=0.31  fmt 0%
[83] A="Malaria-attributable deaths averted in untreated population (after adjustments)"
    B:H  =B81*B82   <- as written in B83  fmt #,##0.0
        values: B=5.925923328, C=3.481272456, D=6.701269448, E=1.548118248, F=2.329857279, G=5.396138029, H=3.512069077
[84] A="Value assigned to averting the death of an individual 5 or older from malaria" [note]
    B:H  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A84,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B84  fmt 0
        values: B=73.19140463, C=73.19140463, D=73.19140463, E=73.19140463, F=73.19140463, G=73.19140463, H=73.19140463
[86] A="Total units of value from mortality reduction among untargeted population" [note]
    B:H  =B83*B84   <- as written in B86  fmt #,##0
        values: B=433.7266521, C=254.799221, D=490.4753237, E=113.3089491, F=170.5255268, G=394.9509219, H=257.0532689
[88] A="Total mortality reduction"
[89] A="Malaria-attributable deaths averted in treated and untreated populations"
    B:H  =B83+B69   <- as written in B89  fmt #,##0.0
        values: B=62.48757953, C=37.97400715, D=29.27757388, E=16.49993065, F=16.90207377, G=39.14657085, H=19.37590823
[91] A="Long-term income increases for children currently aged 14 and under"
[93] A="Malaria prevalence (Age 1-4)" [note]
    B:H  =B55   <- as written in B93  fmt 0%
        values: B=0.3715613, C=0.2848099183, D=0.3268046, E=0.1017786, F=0.1738084996, G=0.4595, H=0.3486
[94] A="Malaria prevalence (Age 5-14)" [note]
    B:H  =B58   <- as written in B94  fmt 0%
        values: B=0.3699727, C=0.2835211157, D=0.3251722, E=0.1016184, F=0.1738084996, G=0.4595, H=0.3486
[95] A="Percentage point reduction in malaria prevalence in treated population after adherence and coverage adjustments (Age <5)" [note]
    B:H  =B93*B67*(B23/B26)   <- as written in B95  fmt 0%
        values: B=0.310427732, C=0.2379496923, D=0.2730349226, E=0.08503280606, F=0.1452115124, G=0.3838977387, H=0.1941628606
[96] A="Percentage point reduction in malaria prevalence in untreated population after adherence and coverage adjustments (Age 5-14)" [note]
    B:H  =B94*((B23/B26)*B78*B82)*B65   <- as written in B96  fmt 0%
        values: B=0.02906575099, C=0.02227395197, D=0.02554613947, E=0.007983332583, F=0.0117040479, G=0.03094215774, H=0.0134325103
[97] A="Population in country age 1-4" [note]
    B:H  entered values: B=3159819.734, C=26401071.4, D=887125.4327, E=2593740.178, F=26401071.4, G=26401071.4, H=4037237.425  fmt #,##0
[98] A="Population in country age 5-14" [note]
    B:H  entered values: B=6348445.622, C=60226436.53, D=2032780.787, E=4977421.002, F=60226436.53, G=60226436.53, H=8658112.544  fmt #,##0
[99] A="Size of untreated population (5-14 year-olds exposed to spillovers)"
    B:H  =(B98/B97)*B18   <- as written in B99  fmt #,##0
        values: B=35424.12177, C=33986.89457, D=38781.72285, E=26806.12735, F=28926.30567, G=28926.30567, H=29956.77836
[100] A="Reduction in the number of people infected with malaria at a single point of time (Age<5)"
    B:H  =B95*B18   <- as written in B100  fmt #,##0
        values: B=5473.366214, C=3545.120616, D=4621.040557, E=1187.798249, F=1841.316327, G=4867.914135, H=2712.203874
[101] A="Reduction in the number of people infected with malaria at a single point of time (Age 5-14)"
    B:H  =B96*B99   <- as written in B101  fmt #,##0
        values: B=1029.628703, C=757.0224574, D=990.7233009, E=214.0022299, F=338.5548672, G=895.0423128, H=402.394734
[103] A="Increase in income from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B:H  entered values: B=0.023, C=0.023, D=0.023, E=0.023, F=0.023, G=0.023, H=0.023  fmt 0.00%
[104] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B:H  entered values: B=0.52, C=0.52, D=0.52, E=0.52, F=0.52, G=0.52, H=0.52  fmt 0%
[105] A="Increase in ln(income) from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:H  =(ln(1+B103)-ln(1))*B104   <- as written in B105  fmt 0.000
        values: B=0.01182453322, C=0.01182453322, D=0.01182453322, E=0.01182453322, F=0.01182453322, G=0.01182453322, H=0.01182453322
[106] A="Average number of years between program implementation and the beginning of long-term benefits" [note]
    B:H  entered values: B=10, C=10, D=10, E=10, F=10, G=10, H=10  fmt #,##0
[107] A="Discount rate"
    B:H  =index('Moral weights and discount rate'!$1:$39,match("Overall discount rate",'Moral weights and discount rate'!$A:$A,0), match("Active",'Moral weights and discount rate'!$1:$1,0))   <- as written in B107  fmt 0.0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04
[108] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B:H  =B105/(1+B107)^B106   <- as written in B108  fmt #,##0.0000
        values: B=0.007988230959, C=0.007988230959, D=0.007988230959, E=0.007988230959, F=0.007988230959, G=0.007988230959, H=0.007988230959
[109] A="Duration of long term benefits of SMC (in years)"
    B:H  ='Deworm the World'!$B$19   <- as written in B109  fmt #,##0
        values: B=40, C=40, D=40, E=40, F=40, G=40, H=40
[110] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14 (in terms of increases in ln(income))"
    B:H  =pv(B107,B109,-B108,,1)   <- as written in B110  fmt #,##0.00
        values: B=0.1644336191, C=0.1644336191, D=0.1644336191, E=0.1644336191, F=0.1644336191, G=0.1644336191, H=0.1644336191
[111] A="Multiplier for resource sharing within households" [note]
    B:H  ='Deworm the World'!$B$23   <- as written in B111  fmt #,##0
        values: B=2, C=2, D=2, E=2, F=2, G=2, H=2
[112] A="Present value of benefits from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:H  =B110*B111   <- as written in B112  fmt #,##0.00
        values: B=0.3288672381, C=0.3288672381, D=0.3288672381, E=0.3288672381, F=0.3288672381, G=0.3288672381, H=0.3288672381
[113] A="Total units of increase in units of annual ln(income) for children currently under 5 — Present value"
    B:H  =B112*B100   <- as written in B113  fmt #,##0
        values: B=1800.01083, C=1165.874026, D=1519.708845, E=390.6279298, F=605.5486149, G=1600.897477, H=891.9549972
[114] A="Total units of increase in units of annual ln(income) for children currently aged 5-14 — Present value"
    B:H  =B112*B101   <- as written in B114  fmt #,##0
        values: B=338.6111478, C=248.9598848, D=325.8164357, E=70.37832229, F=111.3396041, G=294.3500934, H=132.3344448
[115] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:H  =index('Moral weights and discount rate'!$A$1:$ZW$39,match($A115,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZW1,0))   <- as written in B115  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041
[116] A="Total units of value from development benefits (before internal and external validity adjustments)"
    B:H  =B115*sum(B113:B114)   <- as written in B116  fmt 0
        values: B=3085.379322, C=2041.173867, D=2662.530171, E=665.0914337, F=1034.251078, G=2734.264271, H=1477.737298
[117] A="Units of value per treatment-year (before internal and external validity adjustments)"
    B:H  =B116/B18   <- as written in B117  fmt #,##0.00
        values: B=0.1749905392, C=0.1370042788, D=0.1573160222, E=0.0476129603, F=0.0815640209, G=0.2156319609, H=0.1057891348
[118] A="Internal validity adjustment — SMC" [note]
    B:H  =B24   <- as written in B118  fmt 0%
        values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95
[119] A="External validity adjustment — SMC" [note]
    B:H  =B25   <- as written in B119  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1
[121] A="Total units of value from development benefits (before accounting for leverage and funging)"
    B:H  =B116*B118*B119   <- as written in B121  fmt #,##0
        values: B=2931.110356, C=1939.115173, D=2529.403662, E=631.836862, F=982.5385245, G=2597.551058, H=1403.850434
[123] A="Initial results" [note]
[124] A="Initial cost per life saved estimate"
    B:H  =B14/B89   <- as written in B124  fmt "$"#,##0
        values: B=1768.620775, C=3052.904796, D=3834.561147, E=6690.646461, F=6858.982523, G=2961.460635, H=5697.549828
[125] A="Total units of value generated"
    B:H  =sum(B72,B86,B121)   <- as written in B125  fmt #,##0
        values: B=9940.277495, C=6203.785029, D=5644.433431, E=2483.333113, F=2847.122336, G=6916.078079, H=3505.116501
[126] A="Units of value generated per dollar spent"
    B:H  =B125/B14   <- as written in B126  fmt #,##0.00
        values: B=0.08994356222, C=0.05351272308, D=0.05027702855, E=0.02249493687, F=0.02455876025, G=0.05965683358, H=0.03175062338
[128] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:H  =B126/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B128  fmt #,##0.0
        values: B=26.81253606, C=15.95235703, D=14.98778353, E=6.705830757, F=7.321064771, G=17.78394097, H=9.464987967
[130] A="Percent of total units of value generated from mortality reduction in treated populations (children aged 3- to 59-months)"
    B:H  =B72/B125   <- as written in B130  fmt 0%
        values: B=0.6614946605, C=0.6463587336, D=0.4649810255, E=0.6999412576, F=0.5950071984, G=0.5673122909, H=0.5261487879
[131] A="Percent of total units of value generated from mortality reduction in untreated populations"
    B:H  =B86/B125   <- as written in B131  fmt 0%
        values: B=0.04363325393, C=0.04107157482, D=0.08689540406, E=0.04562776878, F=0.05989399354, G=0.05710619767, H=0.07333658348
[132] A="Percent of total units of value generated from development benefits"
    B:H  =B121/B125   <- as written in B132  fmt 0%
        values: B=0.2948720856, C=0.3125696916, D=0.4481235704, E=0.2544309737, F=0.345098808, G=0.3755815114, H=0.4005146286
[134] A="Supplemental charity-level adjustments — Malaria Consortium" [note]
[136] A="Risk of wastage"
[137] A="Double treatment" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[138] A="Ineffective goods" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[139] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[140] A="Total adjustment for risk of wastage"
    B:H  =SUM(B137:B139)   <- as written in B140  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[142] A="Quality of monitoring and evaluation"
[143] A="Misappropriation without monitoring results" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[144] A="False monitoring results" [note]
    B:H  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02  fmt 0%
[145] A="Total adjustment for quality of monitoring and evaluation"
    B:H  =sum(B142:B144)   <- as written in B145  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02
[147] A="Confidence in funds being used for intended purpose"
[148] A="Change of priorities" [note]
    B:H  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02  fmt 0%
[149] A="Non-funding bottlenecks" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[150] A="Within-org fungibility" [note]
    B:H  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05  fmt 0%
[151] A="Total adjustment for confidence in funds being used for intended purpose"
    B:H  =sum(B148:B150)   <- as written in B151  fmt 0%
        values: B=0.07, C=0.07, D=0.07, E=0.07, F=0.07, G=0.07, H=0.07
[153] A="Total downside adjustment factor"
    B:H  =1-sum(B140,B145,B151)   <- as written in B153  fmt 0%
        values: B=0.91, C=0.91, D=0.91, E=0.91, F=0.91, G=0.91, H=0.91
[155] A="Results after supplemental charity-level adjustments"
[156] A="Malaria-attributable deaths averted"
    B:H  =B89*B153   <- as written in B156  fmt #,##0
        values: B=56.86369737, C=34.55634651, D=26.64259223, E=15.01493689, F=15.38088713, G=35.62337947, H=17.63207649
[157] A="Cost per death averted, after supplemental charity-level adjustments"
    B:H  =B14/B156   <- as written in B157  fmt "$"#,##0
        values: B=1943.539313, C=3354.840435, D=4213.803459, E=7352.358749, F=7537.343431, G=3254.352347, H=6261.043767
[159] A="Total units of value generated"
    B:H  =sum(B72,B86,B121)*B153   <- as written in B159  fmt #,##0
        values: B=9045.65252, C=5645.444376, D=5136.434422, E=2259.833133, F=2590.881326, G=6293.631052, H=3189.656016
[160] A="Units of value generated per dollar spent"
    B:H  =B159/B14   <- as written in B160  fmt #,##0.000
        values: B=0.08184864162, C=0.048696578, D=0.04575209598, E=0.02047039255, F=0.02234847183, G=0.05428771856, H=0.02889306727
[161] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:H  =B160/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B161  fmt #,##0.0
        values: B=24.39940781, C=14.5166449, D=13.63888302, E=6.102305989, F=6.662168941, G=16.18338629, H=8.61313905
[163] A="Supplemental intervention-level adjustments — SMC" [note]
[164] A="Outcomes included in our core model (above)"
[165]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="SMC",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A165; the stored result is all the export keeps
        values: A=Malaria child mortality
[166] A="Developmental effects"
[167] A="Malaria adult mortality"
[169] A="Supplemental intervention-level adjustments"
[170]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="SMC",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A170; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Malaria morbidity
    B:H  =iferror(if(isblank($A170),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A170)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B170  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[171] A="Short-term anemia effects"
    B:H  =iferror(if(isblank($A171),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A171)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B171  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[172] A="Investment of income increases"
    B:H  =iferror(if(isblank($A172),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A172)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B172  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05
[173] A="Rebound effects / decreased immunity development"
    B:H  =iferror(if(isblank($A173),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A173)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B173  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04
[174] A="Drug resistance"
    B:H  =iferror(if(isblank($A174),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A174)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B174  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04
[175] A="Effect on fertility"
    B:H  =iferror(if(isblank($A175),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A175)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B175  fmt 0%
        values: B=Not specified, C=Not specified, D=Not specified, E=Not specified, F=Not specified, G=Not specified, H=Not specified
[176] A="Treatment costs averted from prevention"
    B:H  =iferror(if(isblank($A176),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A176)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B176  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06
[177] A="Subnational adjustments"
    B:H  =iferror(if(isblank($A177),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A177)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B177  fmt 0%
        values: B=0.032, C=0.032, D=0.032, E=0.032, F=0.032, G=0.032, H=0.032
[178] A="Marginal funding goes to lower priority areas"
    B:H  entered values: B=-0.15, C=-0.1, D=-0.05, E=-0.1, F=0, G=0, H=0  fmt 0%
[179] A="Counterfactual mortality rates"
    B:H  =iferror(if(isblank($A179),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A179)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B179  fmt 0%
        values: B=-0.016, C=-0.016, D=-0.016, E=-0.016, F=-0.016, G=-0.016, H=-0.016
[180] A="Serious adverse events due to side effects of treatment"
    B:H  =iferror(if(isblank($A180),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A180)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B180  fmt 0%
        values: B=-0.006, C=-0.006, D=-0.006, E=-0.006, F=-0.006, G=-0.006, H=-0.006
[181] A="Failure to ingest first day of treatment of SMC"
    B:H  =iferror(if(isblank($A181),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A181)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B181  fmt 0%
        values: B=-0.035, C=-0.035, D=-0.035, E=-0.035, F=-0.035, G=-0.035, H=-0.035
[182] A="Long-lasting insecticide-treated net (LLIN) distributions not accounted for in GBD 2019 estimates"
    B:H  entered values: B=0, C=-0.05, D=0, E=0, F=0, G=0, H=0  fmt 0%
[184] A="Total adjustment factor"
    B:H  =1+sum(B167:B183)   <- as written in B184  fmt 0%
        values: B=1.035, C=1.035, D=1.135, E=1.085, F=1.185, G=1.185, H=1.185
[186] A="Results after supplemental intervention-level adjustments"
[188] A="Total units of value generated, before accounting for leverage/funging" [note]
    B:H  =B159*B184   <- as written in B188  fmt #,##0
        values: B=9362.250358, C=5843.034929, D=5829.853069, E=2451.91895, F=3070.194371, G=7457.952796, H=3779.742378
[189] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:H  =B188/B14   <- as written in B189  fmt #,##0.000
        values: B=0.08471334408, C=0.05040095823, D=0.05192862894, E=0.02221037592, F=0.02648293911, G=0.06433094649, H=0.03423828472
[191] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:H  =B189/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B191  fmt #,##0.0
        values: B=25.25338709, C=15.02472747, D=15.48013222, E=6.621001998, F=7.894670195, G=19.17731275, H=10.20656977
[193] A="Leverage/Funging adjustment" [note]
[195] A="Cost per treatment breakdown:"
[196] A="Malaria Consortium" [note]
    B:H  =B17*B7   <- as written in B196  fmt "$"#,##0.00
        values: B=5.671605367, C=6.712033751, D=5.908516041, E=7.158859351, F=7.886288213, G=7.886288213, H=7.158859351
[197] A="Other philanthropic actors" [note]
    B:H  =B17*B8   <- as written in B197  fmt "$"#,##0.00
        values: B=0, C=0.2383287636, D=0.08622886317, E=0, F=0.2800238183, G=0.2800238183, H=0
[198] A="Domestic government" [note]
    B:H  =B17*B9   <- as written in B198  fmt "$"#,##0.00
        values: B=0.5964731699, C=0.8309672511, D=0.6385479602, E=0.7441779341, F=0.9763430103, G=0.9763430103, H=0.7441779341
[199] A="Total costs"
    B:H  =sum(B196:B198)   <- as written in B199  fmt "$"#,##0.00
        values: B=6.268078537, C=7.781329766, D=6.633292865, E=7.903037286, F=9.142655042, G=9.142655042, H=7.903037286
[200] A="CHECKSUM"
    B:H  =B199-B17   <- as written in B200  fmt #,##0.00
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[202] A="Total expenditure attributable to different actors:"
[203] A="Malaria Consortium"
    B:H  =B13   <- as written in B203  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000
[204] A="Other philanthropic actors"
    B:H  =B197/B196*B203   <- as written in B204  fmt "$"#,##0
        values: B=0, C=3550.768254, D=1459.399662, E=0, F=3550.768254, G=3550.768254, H=0
[205] A="Domestic government"
    B:H  =B198/B196*B203   <- as written in B205  fmt "$"#,##0
        values: B=10516.83133, C=12380.26032, D=10807.24764, E=10395.20261, F=12380.26032, G=12380.26032, H=10395.20261
[206] A="Total expenditure"
    B:H  =sum(B203:B205)   <- as written in B206  fmt "$"#,##0
        values: B=110516.8313, C=115931.0286, D=112266.6473, E=110395.2026, F=115931.0286, G=115931.0286, H=110395.2026
[208] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[209] A="Domestic government"
    B:H  ='Value of counterfactual spendin'!$B$42   <- as written in B209  fmt 0.00000
        values: B=0.005071038557, C=0.005071038557, D=0.005071038557, E=0.005071038557, F=0.005071038557, G=0.005071038557, H=0.005071038557
[210] A="The Global Fund"
    B:H  ='Value of counterfactual spendin'!$B$44   <- as written in B210  fmt 0.00000
        values: B=0.01766296596, C=0.01766296596, D=0.01766296596, E=0.01766296596, F=0.01766296596, G=0.01766296596, H=0.01766296596
[212] A="Probability of scenarios in absence of philanthropic funding"
[213] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:H  entered values: B=0, C=0.05, D=0, E=0, F=0, G=0, H=0  fmt 0%
[214] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note]
    B:H  entered values: B=0.6, C=0.25, D=0.7, E=0.55, F=0.2, G=0.3, H=0.2  fmt 0%
[215] A="Scenario 3: Government financial costs would stay the same" [note]
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[216] A="Scenario 4: Distributions would go unfunded" [note]
    B:H  =1-sum(B213:B215)   <- as written in B216  fmt 0%
        values: B=0.4, C=0.7, D=0.3, E=0.45, F=0.8, G=0.7, H=0.8
[218] A="Expected change in amount of funding spent on SMC by non-philanthropic actors in absence of philanthropic funding"
[219] A="Scenario 1: Government costs would replace philanthropic costs"
    B:H  =SUM(B203:B204)   <- as written in B219  fmt "$"#,##0
        values: B=100000, C=103550.7683, D=101459.3997, E=100000, F=103550.7683, G=103550.7683, H=100000
[220] A="Scenario 2: Global Fund and/or PMI costs would replace philanthropic costs"
    B:H  =SUM(B203,B204)   <- as written in B220  fmt "$"#,##0
        values: B=100000, C=103550.7683, D=101459.3997, E=100000, F=103550.7683, G=103550.7683, H=100000
[221] A="Scenario 3: Government financial costs would stay the same"
    B:H  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[222] A="Scenario 4: Distributions would go unfunded"
    B:H  =-B205   <- as written in B222  fmt "$"#,##0
        values: B=-10516.83133, C=-12380.26032, D=-10807.24764, E=-10395.20261, F=-12380.26032, G=-12380.26032, H=-10395.20261
[225] A="Units of value generated by changes in amount of funding spent on SMC by other actors in absence of philanthropic spending"
[226] A="Scenario 1: Government costs would replace philanthropic costs"
    B:H  =B219*B$189   <- as written in B226  fmt #,##0
        values: B=8471.334408, C=5219.057946, D=5268.647517, E=2221.037592, F=2742.328691, G=6661.518932, H=3423.828472
[227] A="Scenario 2: Global Fund and/or PMI costs would replace philanthropic costs"
    B:H  =B220*B$189   <- as written in B227  fmt #,##0
        values: B=8471.334408, C=5219.057946, D=5268.647517, E=2221.037592, F=2742.328691, G=6661.518932, H=3423.828472
[228] A="Scenario 3: Government financial costs would stay the same"
    B:H  =B221*B$189   <- as written in B228  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[229] A="Scenario 4: Distributions would go unfunded"
    B:H  =B222*B$189   <- as written in B229  fmt #,##0
        values: B=-890.9159506, C=-623.9769833, D=-561.2055523, E=-230.8813577, F=-327.8656802, G=-796.4338641, H=-355.9139066
[231] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[232] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =-B219*B$209   <- as written in B232  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-507.1038557
    C:H  =-C219*C209   <- as written in C232  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-525.1099384, D=-514.5045276, E=-507.1038557, F=-525.1099384, G=-525.1099384, H=-507.1038557
[233] A="Scenario 2: Global Fund and/or PMI costs would replace philanthropic costs"
    B:H  =-B220*B$210   <- as written in B233  fmt #,##0
        values: B=-1766.296596, C=-1829.013695, D=-1792.073923, E=-1766.296596, F=-1829.013695, G=-1829.013695, H=-1766.296596
[234] A="Scenario 3: Government financial costs would stay the same"
    B:H  =-B221*B$209   <- as written in B234  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[235] A="Scenario 4: Distributions would go unfunded"
    B:H  =-B222*B$209   <- as written in B235  fmt #,##0
        values: B=53.33125714, C=62.78077742, D=54.80396945, E=52.71447324, F=62.78077742, G=62.78077742, H=52.71447324
[237] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[238] A="Scenario 1: Government costs would replace philanthropic costs"
    B:H  =B226+B232   <- as written in B238  fmt #,##0
        values: B=7964.230552, C=4693.948008, D=4754.14299, E=1713.933736, F=2217.218753, G=6136.408994, H=2916.724616
[239] A="Scenario 2: Global Fund and/or PMI costs would replace philanthropic costs"
    B:H  =B227+B233   <- as written in B239  fmt #,##0
        values: B=6705.037812, C=3390.044251, D=3476.573594, E=454.7409958, F=913.314996, G=4832.505237, H=1657.531876
[240] A="Scenario 3: Government financial costs would stay the same"
    B:H  =B228+B234   <- as written in B240  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[241] A="Scenario 4: Distributions would go unfunded"
    B:H  =B229+B235   <- as written in B241  fmt #,##0
        values: B=-837.5846935, C=-561.1962058, D=-506.4015828, E=-178.1668845, F=-265.0849028, G=-733.6530867, H=-303.1994334
[243] A="Net units of value created by philanthropic spending"
[244] A="Scenario 1: Government costs would replace philanthropic costs"
    B:H  =(B$188*B$7)-B238   <- as written in B244  fmt #,##0
        values: B=507.1038557, C=346.1478159, D=438.7199041, E=507.1038557, F=431.0751589, G=296.6856558, H=507.1038557
[245] A="Scenario 2: Global Fund and/or PMI costs would replace philanthropic costs"
    B:H  =(B$188*B$7)-B239   <- as written in B245  fmt #,##0
        values: B=1766.296596, C=1650.051572, D=1716.289299, E=1766.296596, F=1734.978915, G=1600.589412, H=1766.296596
[246] A="Scenario 3: Government financial costs would stay the same"
    B:H  =(B$188*B$7)-B240   <- as written in B246  fmt #,##0
        values: B=8471.334408, C=5040.095823, D=5192.862894, E=2221.037592, F=2648.293911, G=6433.094649, H=3423.828472
[247] A="Scenario 4: Distributions would go unfunded"
    B:H  =(B$188*B$7)-B241   <- as written in B247  fmt #,##0
        values: B=9308.919101, C=5601.292029, D=5699.264476, E=2399.204476, F=2913.378814, G=7166.747736, H=3727.027905
[248] A="Overall"
    B:H  =SUMPRODUCT(B244:B247,B213:B216)   <- as written in B248  fmt #,##0
        values: B=4783.345598, C=4350.724704, D=2911.181852, E=2051.105142, F=2677.698834, G=5496.900239, H=3334.881643
[251] A="Results after leverage / funging adjustment"
[253] A="Total units of value generated, after accounting for leverage/funging"
    B:H  =B248   <- as written in B253  fmt #,##0
        values: B=4783.345598, C=4350.724704, D=2911.181852, E=2051.105142, F=2677.698834, G=5496.900239, H=3334.881643
[254] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:H  =B253/SUM(B203:B204)   <- as written in B254  fmt 0.00
        values: B=0.04783345598, C=0.04201537833, D=0.02869307193, E=0.02051105142, F=0.02585880221, G=0.05308410871, H=0.03334881643
[256] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:H  =B254/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B256  fmt #,##0.0
        values: B=14.25934477, C=12.52495252, D=8.553519637, E=6.114426561, F=7.708612484, G=15.82458537, H=9.941415717
[257] A="% change in cost-effectiveness from leverage and funging"
    B:H  =(B256-B191)/B191   <- as written in B257  fmt 0%
        values: B=-0.435349218, C=-0.1663773904, D=-0.4474517715, E=-0.0765103888, F=-0.02356750912, G=-0.174827799, H=-0.025978763
[259] A="Cost per life saved estimates"
[260] A="Number of deaths averted, after supplemental charity-level adjustments"
    B:H  =B156   <- as written in B260  fmt #,##0
        values: B=56.86369737, C=34.55634651, D=26.64259223, E=15.01493689, F=15.38088713, G=35.62337947, H=17.63207649
[261] A="Supplemental intervention-level adjustments that impact cost per life saved"
    B:H  =sum(arrayformula(SUMIF($A$170:$A$181,filter('Supplemental intervention-level'!$C$51:$C$66,'Supplemental intervention-level'!$N$51:$N$66="Yes"),B170:B181)))   <- Google-only formula recovered from the export wrapper, as in B261; the stored result is all the export keeps  fmt 0%
        values: B=-0.214, C=-0.164, D=-0.114, E=-0.164, F=-0.064, G=-0.064, H=-0.064
[262] A="Funging adjustment"
    B:H  =if(B257<0,B257,0)   <- as written in B262  fmt 0%
        values: B=-0.435349218, C=-0.1663773904, D=-0.4474517715, E=-0.0765103888, F=-0.02356750912, G=-0.174827799, H=-0.025978763
[263] A="Cost per life saved, after all adjustments"
    B:H  =B14/(B260*(1+B261)*(1+B262))   <- as written in B263  fmt "$"#,##0
        values: B=4379.160369, C=4813.889381, D=8607.367827, E=9523.320449, F=8247.080486, G=4213.511024, H=6867.560038
```
