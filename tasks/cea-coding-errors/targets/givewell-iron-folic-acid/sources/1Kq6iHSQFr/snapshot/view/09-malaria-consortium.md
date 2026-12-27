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
    B:H  =B93*B67*(B23/B26)*B65   <- as written in B95  fmt 0%
        values: B=0.2172994124, C=0.1665647846, D=0.1911244458, E=0.05952296424, F=0.08712690746, G=0.2303386432, H=0.09999387323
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
        values: B=3831.35635, C=2481.584431, D=3234.72839, E=831.4587746, F=1104.789796, G=2920.748481, H=1396.784995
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
        values: B=1260.007581, C=816.1118182, D=1063.796192, E=273.4395508, F=363.3291689, G=960.5384863, H=459.3568236
[114] A="Total units of increase in units of annual ln(income) for children currently aged 5-14 — Present value"
    B:H  =B112*B101   <- as written in B114  fmt #,##0
        values: B=338.6111478, C=248.9598848, D=325.8164357, E=70.37832229, F=111.3396041, G=294.3500934, H=132.3344448
[115] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:H  =index('Moral weights and discount rate'!$A$1:$ZW$39,match($A115,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZW1,0))   <- as written in B115  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041
[116] A="Total units of value from development benefits (before internal and external validity adjustments)"
    B:H  =B115*sum(B113:B114)   <- as written in B116  fmt 0
        values: B=2306.319312, C=1536.573664, D=2004.787246, E=496.0243405, F=684.802285, G=1810.421531, H=853.6300586
[117] A="Units of value per treatment-year (before internal and external validity adjustments)"
    B:H  =B116/B18   <- as written in B117  fmt #,##0.00
        values: B=0.1308053299, C=0.1031353429, D=0.118453176, E=0.03550968489, F=0.05400548188, G=0.1427750598, H=0.06111017528
[118] A="Internal validity adjustment — SMC" [note]
    B:H  =B24   <- as written in B118  fmt 0%
        values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95
[119] A="External validity adjustment — SMC" [note]
    B:H  =B25   <- as written in B119  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1
[121] A="Total units of value from development benefits (before accounting for leverage and funging)"
    B:H  =B116*B118*B119   <- as written in B121  fmt #,##0
        values: B=2191.003347, C=1459.744981, D=1904.547884, E=471.2231235, F=650.5621707, G=1719.900454, H=810.9485557
[123] A="Initial results" [note]
[124] A="Initial cost per life saved estimate"
    B:H  =B14/B89   <- as written in B124  fmt "$"#,##0
        values: B=1768.620775, C=3052.904796, D=3834.561147, E=6690.646461, F=6858.982523, G=2961.460635, H=5697.549828
[125] A="Total units of value generated"
    B:H  =sum(B72,B86,B121)   <- as written in B125  fmt #,##0
        values: B=9200.170486, C=5724.414836, D=5019.577653, E=2322.719375, F=2515.145982, G=6038.427475, H=2912.214623
[126] A="Units of value generated per dollar spent"
    B:H  =B125/B14   <- as written in B126  fmt #,##0.00
        values: B=0.08324678128, C=0.04937776285, D=0.04471121009, E=0.02104003906, F=0.02169519251, G=0.05208637885, H=0.02637990197
[128] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:H  =B126/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B128  fmt #,##0.0
        values: B=24.81619885, C=14.71970883, D=13.32859076, E=6.272119894, F=6.46742376, G=15.52715811, H=7.86395441
[130] A="Percent of total units of value generated from mortality reduction in treated populations (children aged 3- to 59-months)"
    B:H  =B72/B125   <- as written in B130  fmt 0%
        values: B=0.7147085477, C=0.7004856827, D=0.5228636006, E=0.7483415005, F=0.6735427274, G=0.6497678601, H=0.6332681609
[131] A="Percent of total units of value generated from mortality reduction in untreated populations"
    B:H  =B86/B125   <- as written in B131  fmt 0%
        values: B=0.0471433277, C=0.0445109637, D=0.09771246858, E=0.04878288368, F=0.06779945499, G=0.06540625411, H=0.08826728183
[132] A="Percent of total units of value generated from development benefits"
    B:H  =B121/B125   <- as written in B132  fmt 0%
        values: B=0.2381481246, C=0.2550033536, D=0.3794239308, E=0.2028756158, F=0.2586578176, G=0.2848258858, H=0.2784645573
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
        values: B=8372.155142, C=5209.217501, D=4567.815664, E=2113.674631, F=2288.782844, G=5494.969002, H=2650.115307
[160] A="Units of value generated per dollar spent"
    B:H  =B159/B14   <- as written in B160  fmt #,##0.000
        values: B=0.07575457097, C=0.0449337642, D=0.04068720118, E=0.01914643555, F=0.01974262518, G=0.04739860476, H=0.02400571079
[161] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:H  =B160/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B161  fmt #,##0.0
        values: B=22.58274095, C=13.39493503, D=12.12901759, E=5.707629104, F=5.885355622, G=14.12971388, H=7.156198513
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
        values: B=8665.180572, C=5391.540113, D=5184.470779, E=2293.336975, F=2712.20767, G=6511.538268, H=3140.386639
[189] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:H  =B188/B14   <- as written in B189  fmt #,##0.000
        values: B=0.07840598095, C=0.04650644594, D=0.04617997334, E=0.02077388257, F=0.02339501084, G=0.05616734664, H=0.02844676729
[191] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:H  =B189/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B191  fmt #,##0.0
        values: B=23.37313688, C=13.86375776, D=13.76643497, E=6.192777578, F=6.974146412, G=16.74371094, H=8.480095238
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
        values: B=7840.598095, C=4815.778206, D=4685.392371, E=2077.388257, F=2422.571346, G=5816.171895, H=2844.676729
[227] A="Scenario 2: Global Fund and/or PMI costs would replace philanthropic costs"
    B:H  =B220*B$189   <- as written in B227  fmt #,##0
        values: B=7840.598095, C=4815.778206, D=4685.392371, E=2077.388257, F=2422.571346, G=5816.171895, H=2844.676729
[228] A="Scenario 3: Government financial costs would stay the same"
    B:H  =B221*B$189   <- as written in B228  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[229] A="Scenario 4: Distributions would go unfunded"
    B:H  =B222*B$189   <- as written in B229  fmt #,##0
        values: B=-824.5824766, C=-575.7619073, D=-499.0784077, E=-215.9487183, F=-289.6363243, G=-695.3663728, H=-295.7099096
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
        values: B=7333.49424, C=4290.668268, D=4170.887844, E=1570.284401, F=1897.461407, G=5291.061957, H=2337.572873
[239] A="Scenario 2: Global Fund and/or PMI costs would replace philanthropic costs"
    B:H  =B227+B233   <- as written in B239  fmt #,##0
        values: B=6074.301499, C=2986.764511, D=2893.318449, E=311.0916606, F=593.5576508, G=3987.1582, H=1078.380133
[240] A="Scenario 3: Government financial costs would stay the same"
    B:H  =B228+B234   <- as written in B240  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0
[241] A="Scenario 4: Distributions would go unfunded"
    B:H  =B229+B235   <- as written in B241  fmt #,##0
        values: B=-771.2512194, C=-512.9811299, D=-444.2744382, E=-163.234245, F=-226.8555469, G=-632.5855954, H=-242.9954363
[243] A="Net units of value created by philanthropic spending"
[244] A="Scenario 1: Government costs would replace philanthropic costs"
    B:H  =(B$188*B$7)-B238   <- as written in B244  fmt #,##0
        values: B=507.1038557, C=359.9763265, D=447.1094901, E=507.1038557, F=442.0396766, G=325.672707, H=507.1038557
[245] A="Scenario 2: Global Fund and/or PMI costs would replace philanthropic costs"
    B:H  =(B$188*B$7)-B239   <- as written in B245  fmt #,##0
        values: B=1766.296596, C=1663.880083, D=1724.678885, E=1766.296596, F=1745.943433, G=1629.576464, H=1766.296596
[246] A="Scenario 3: Government financial costs would stay the same"
    B:H  =(B$188*B$7)-B240   <- as written in B246  fmt #,##0
        values: B=7840.598095, C=4650.644594, D=4617.997334, E=2077.388257, F=2339.501084, G=5616.734664, H=2844.676729
[247] A="Scenario 4: Distributions would go unfunded"
    B:H  =(B$188*B$7)-B241   <- as written in B247  fmt #,##0
        values: B=8611.849315, C=5163.625724, D=5062.271772, E=2240.622502, F=2566.356631, G=6249.320259, H=3087.672165
[248] A="Overall"
    B:H  =SUMPRODUCT(B244:B247,B213:B216)   <- as written in B248  fmt #,##0
        values: B=4504.517684, C=4048.506844, D=2725.956751, E=1979.743254, F=2402.273991, G=4863.39712, H=2823.397051
[251] A="Results after leverage / funging adjustment"
[253] A="Total units of value generated, after accounting for leverage/funging"
    B:H  =B248   <- as written in B253  fmt #,##0
        values: B=4504.517684, C=4048.506844, D=2725.956751, E=1979.743254, F=2402.273991, G=4863.39712, H=2823.397051
[254] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:H  =B253/SUM(B203:B204)   <- as written in B254  fmt 0.00
        values: B=0.04504517684, C=0.03909683059, D=0.02686746384, E=0.01979743254, F=0.02319899728, G=0.0469663065, H=0.02823397051
[256] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:H  =B254/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B256  fmt #,##0.0
        values: B=13.42814759, C=11.65492175, D=8.009298554, E=5.901693914, F=6.915713985, G=14.00084404, H=8.416659667
[257] A="% change in cost-effectiveness from leverage and funging"
    B:H  =(B256-B191)/B191   <- as written in B257  fmt 0%
        values: B=-0.4254880012, C=-0.1593244808, D=-0.4182009669, E=-0.04700373305, F=-0.008378434116, G=-0.1638147551, H=-0.007480525749
[259] A="Cost per life saved estimates"
[260] A="Number of deaths averted, after supplemental charity-level adjustments"
    B:H  =B156   <- as written in B260  fmt #,##0
        values: B=56.86369737, C=34.55634651, D=26.64259223, E=15.01493689, F=15.38088713, G=35.62337947, H=17.63207649
[261] A="Supplemental intervention-level adjustments that impact cost per life saved"
    B:H  =sum(arrayformula(SUMIF($A$170:$A$181,filter('Supplemental intervention-level'!$C$51:$C$66,'Supplemental intervention-level'!$N$51:$N$66="Yes"),B170:B181)))   <- Google-only formula recovered from the export wrapper, as in B261; the stored result is all the export keeps  fmt 0%
        values: B=-0.214, C=-0.164, D=-0.114, E=-0.164, F=-0.064, G=-0.064, H=-0.064
[262] A="Funging adjustment"
    B:H  =if(B257<0,B257,0)   <- as written in B262  fmt 0%
        values: B=-0.4254880012, C=-0.1593244808, D=-0.4182009669, E=-0.04700373305, F=-0.008378434116, G=-0.1638147551, H=-0.007480525749
[263] A="Cost per life saved, after all adjustments"
    B:H  =B14/(B260*(1+B261)*(1+B262))   <- as written in B263  fmt "$"#,##0
        values: B=4303.994228, C=4773.502899, D=8174.619713, E=9228.459548, F=8120.756565, G=4158.016643, H=6739.564812
```
