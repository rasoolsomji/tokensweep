# Malaria Consortium

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Seasonal malaria chemoprevention (SMC) - Malaria Consortium" | B="Burkina Faso" | C="Nigeria" | D="Togo" | E="Chad" | F="South Sudan"
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations (arbitrary)" [note]
    B:E  =B13/sum($B$13:$E$13)   <- as written in B7  fmt 0%
        values: B=0.267016522, C=0.2083740225, D=0.2344560609, E=0.2901533946
[8] A="Percentage of total program costs covered by Malaria Consortium" [note]
    B:E  entered values: B=0.9088448938, C=0.8892588657, D=0.9043698047, E=0.911770131  fmt 0%
[9] A="Percentage of total program costs covered by domestic governments" [note]
    B:E  entered values: B=0.09115510622, C=0.1107411343, D=0.09563019534, E=0.08822986903  fmt 0%
[11] A="Number of children treated with SMC with a hypothetical donation"
[13] A="Donation to Malaria Consortium (arbitrary size)" [note]
    B:E  =B14*B8   <- as written in B13  fmt "$"#,##0
        values: B=4572.594996, C=3568.356014, D=4015.004774, E=4968.808484
[14] A="Total amount spent on the program by all contributors" [note]
    B:E  =B15*B16   <- as written in B14  fmt "$"#,##0
        values: B=5031.216027, C=4012.730322, D=4439.560845, E=5449.628492
[15] A="Cost per equivalent child treated with all 4 cycles of SMC" [note]
    B:E  entered values: B=5.807956373, C=7.144529628, D=6.586507964, E=7.791738279  fmt "$"#,##0.00
[16] A="Total number of children treated in one year"
    B:F  =B17*B18   <- as written in B16  fmt #,##0
        values: B=866.2627099, C=561.6507357, D=674.0386361, E=699.4111323, F=674.0386361
[17] A="Effective coverage rate for 4-cycles of person-months of coverage" [note]
    B:E  entered values: B=0.8662627099, C=0.5616507357, D=0.6740386361, E=0.6994111323  fmt 0%
    F  =D17   <- as written in F17  fmt 0%
        values: F=0.6740386361
[18] A="Total children targeted in one year"
    B:F  entered values: B=1000, C=1000, D=1000, E=1000, F=1000  fmt #,##0
[19] A="Percentage of treated children who reside in each country"
    B:E  =B16/sum($B$16:$E$16)   <- as written in B19  fmt 0%
        values: B=0.3092289874, C=0.2004919365, D=0.24061094, E=0.2496681361
[21] A="SMC effectiveness from RCTs"
[23] A="Rate ratio for malaria cases (intention to treat effect)" [note]
    B:F  entered values: B=0.25, C=0.25, D=0.25, E=0.25, F=0.25  fmt #,##0.00
[24] A="Corresponding reduction in clinical malaria among children targeted"
    B:F  =1-B23   <- as written in B24  fmt 0%
        values: B=0.75, C=0.75, D=0.75, E=0.75, F=0.75
[25] A="Internal validity adjustment — SMC" [note]
    B:F  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95  fmt 0%
[26] A="External validity adjustment — SMC" [note]
    B:F  entered values: B=1, C=1, D=1, E=1, F=1  fmt 0%
[27] A="Estimated coverage in trials considered in GiveWell's meta-analysis" [note]
    B:F  entered values: B=0.8977, C=0.8977, D=0.8977, E=0.8977, F=0.8977  fmt 0%
[28] A="Expected reduction in malaria cases among children treated"
    B:F  =B24/B27*B25*B26   <- as written in B28  fmt 0%
        values: B=0.7936949983, C=0.7936949983, D=0.7936949983, E=0.7936949983, F=0.7936949983
[30] A="Baseline mortality rate"
[32] A="In this section, we estimate all-cause mortality rates and the fraction of all-cause mortality that is expected to come from malaria deaths in targeted populations."
[34] A="Percent of 3- to 59-month old deaths due to malaria—using 2019 GBD data"
[35] A="Number of under-5 deaths from malaria (per year)" [note]
    B:F  entered values: B=16395.37, C=95636.13, D=1880.41, E=4525.73, F=4010.3  fmt #,##0
[36] A="Number of "Early neonatal" (0-6 days) deaths from malaria (per year)" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt #,##0
[37] A="Number of "Late neonatal" (7-27 days) deaths from malaria (per year)" [note]
    B:F  entered values: B=683.01, C=4224.07, D=82.14, E=207.99, F=263.01  fmt #,##0
[38] A="Number of "Post neonatal" (28-364 days) deaths from malaria (per year)" [note]
    B:F  entered values: B=5135.61, C=22863.39, D=575.08, E=1402.47, F=1979.78  fmt #,##0
[39] A="Mortality rate from malaria in each month of life for 1-2 month olds compared to 3-11 month olds" [note]
    B:F  entered values: B=1, C=1, D=1, E=1, F=1  fmt #,##0.0
[40] A="Number of annual malaria deaths in post-neonatal period in each monthly age bracket" [note]
    B:F  =B38/11   <- as written in B40  fmt #,##0
        values: B=466.8736364, C=2078.49, D=52.28, E=127.4972727, F=179.98
[41] A="Number of malaria deaths in 1-2 month olds (per year)" [note]
    B:F  =2*B40*B39   <- as written in B41  fmt #,##0
        values: B=933.7472727, C=4156.98, D=104.56, E=254.9945455, F=359.96
[42] A="Number of remaining malaria deaths in 3-59 months olds (per year)" [note]
    B:F  =B35-sum(B36:B37,B41)   <- as written in B42  fmt #,##0
        values: B=14778.61273, C=87255.08, D=1693.71, E=4062.745455, F=3387.33
[43] A="Percentage of annual under-5 malaria deaths that occur in 3-59 month olds"
    B:F  =B42/B35   <- as written in B43  fmt 0%
        values: B=0.9013894, C=0.9123652327, D=0.9007131423, E=0.8976994771, F=0.8446575069
[45] A="Under-5 mortality rate from malaria (per 100,000 child years)" [note]
    B:E  entered values: B=405.33, C=285.3, D=168.67, E=135.8  fmt #,##0
    F  entered values: F=264.47  fmt 0
[46] A="Estimated population of 3-59 month olds" [note]
    B:F  =((56/59)*(B35/B45))*100000   <- as written in B46  fmt #,##0
        values: B=3839268.527, C=31816780.91, D=1058158.494, E=3163187.14, F=1439250.743
[47] A="Mortality rate from malaria for 3-59 month olds (per 1,000 child years)"
    B:F  =(B42/B46)*1000   <- as written in B47  fmt 0.0
        values: B=3.849330315, C=2.742423259, D=1.600620332, E=1.284383527, F=2.353537086
[49] A="Mortality by age group"
[50] A="Malaria deaths in 3- to 59-month olds" [note]
    B:F  =B42   <- as written in B50  fmt #,##0
        values: B=14778.61273, C=87255.08, D=1693.71, E=4062.745455, F=3387.33
[51] A="Malaria deaths, all ages (GBD)" [note]
    B:F  entered values: B=26304.75, C=191106.09, D=5436.19, E=7194.2, F=5109.31  fmt #,##0
[53] A="Ratio of malaria deaths at all ages to malaria deaths at 3- to 59-months"
    B:F  =B51/B50   <- as written in B53  fmt 0%
        values: B=1.779920111, C=2.190200158, D=3.209634471, E=1.770773011, F=1.508359091
[55] A="Malaria prevalence"
[56] A="Malaria prevalence (Age 1-4)" [note]
    B  =37156.13/100000   <- as written in B56  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3715613
    C  =23473.92/100000   <- as written in C56  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.2347392
    D  =32680.46/100000   <- as written in D56  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3268046
    E  =10177.86/100000   <- as written in E56  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.1017786
    F  =19818.89/100000   <- as written in F56  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.1981889
[57] A="Malaria prevalence (Age 5-9)" [note]
    B  =38182.93/100000   <- as written in B57  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3818293
    C  =23955.54/100000   <- as written in C57  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.2395554
    D  =33589.94/100000   <- as written in D57  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3358994
    E  =10467.14/100000   <- as written in E57  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.1046714
    F  =20351.11/100000   <- as written in F57  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.2035111
[58] A="Malaria prevalence (Age 10-14)" [note]
    B  =35590.3/100000   <- as written in B58  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.355903
    C  =22203.43/100000   <- as written in C58  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.2220343
    D  =31313.64/100000   <- as written in D58  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3131364
    E  =9784.51/100000   <- as written in E58  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.0978451
    F  =18971.28/100000   <- as written in F58  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.1897128
[59] A="Malaria prevalence (Age 5-14)" [note]
    B  =36997.27/100000   <- as written in B59  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3699727
    C  =23114.47/100000   <- as written in C59  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.2311447
    D  =32517.22/100000   <- as written in D59  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3251722
    E  =10161.84/100000   <- as written in E59  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.1016184
    F  =19669.69/100000   <- as written in F59  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.1966969
[61] A="Mortality reduction in treated population"
[63] A="3- to 59-month old mortality caused directly by malaria (per 1,000 child-years)"
    B:F  =B47   <- as written in B63  fmt 0.0
        values: B=3.849330315, C=2.742423259, D=1.600620332, E=1.284383527, F=2.353537086
[64] A="Ratio of indirect malaria deaths per direct malaria death" [note]
    B:F  entered values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5  fmt 0%
[65] A="Malaria-attributable deaths in target population (per 1,000 child-years)" [note]
    B:F  =B63*(1+B64)   <- as written in B65  fmt 0.0
        values: B=5.773995473, C=4.113634889, D=2.400930498, E=1.92657529, F=3.530305629
[66] A="Proportion of annual direct malaria mortality occurring in high-transmission season" [note]
    B:F  entered values: B=0.7, C=0.7, D=0.7, E=0.7, F=0.7  fmt 0%
[67] A="Malaria-attributable deaths per 1000 under-5's during high-transmission season"
    B:F  =B65*B66   <- as written in B67  fmt 0.0
        values: B=4.041796831, C=2.879544422, D=1.680651348, E=1.348602703, F=2.47121394
[68] A="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note]
    B:F  entered values: B=1, C=1, D=1, E=1, F=1  fmt 0%
[69] A="Malaria-attributable deaths prevented per 1000 under-5's treated"
    B:F  =B67*B28*B68   <- as written in B69  fmt 0.0
        values: B=3.207953929, C=2.285480005, D=1.333924569, E=1.07037922, F=1.961390144
[70] A="Malaria-attributable deaths averted in treated population (after internal and external validity adjustments)" [note]
    B:F  =B16*B69/1000   <- as written in B70  fmt #,##0.0
        values: B=2.778930864, C=1.283641526, D=0.8991166972, E=0.7486351424, F=1.322052738
[71] A="Direct malaria deaths averted (after internal and external validity adjustments)"
    B:F  =B70/(1+B64)   <- as written in B71  fmt #,##0.0
        values: B=1.852620576, C=0.8557610176, D=0.5994111314, E=0.4990900949, F=0.8813684917
[72] A="Value assigned to averting the death of an individual under 5 from malaria" [note]
    B:F  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A72,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B72  fmt 0
        values: B=116.2526158, C=116.2526158, D=116.2526158, E=116.2526158, F=116.2526158
[74] A="Total units of value from mortality reduction among treated population" [note]
    B:F  =B70*B72   <- as written in B74  fmt #,##0
        values: B=323.057982, C=149.2266852, D=104.5246679, E=87.03079358, F=153.6920889
[76] A="Mortality reduction in untreated population" [note]
[78] A="Reduction in malaria incidence for treated population in Cisse et al. 2016" [note]
    B:E  entered values: B=0.6, C=0.6, D=0.6, E=0.6  fmt 0%
[79] A="Reduction in malaria incidence for untreated population in Cisse et al. 2016" [note]
    B:E  entered values: B=0.26, C=0.26, D=0.26, E=0.26  fmt 0%
[80] A="Unadjusted expected reduction in malaria cases in untreated population as a percentage of the reduction in the treated population" [note]
    B:E  =B79/B78   <- as written in B80  fmt 0%
        values: B=0.4333333333, C=0.4333333333, D=0.4333333333, E=0.4333333333
[81] A="Ratio of malaria deaths at all ages to malaria deaths in 3- to 59-month olds"
    B:E  =B53   <- as written in B81  fmt 0%
        values: B=1.779920111, C=2.190200158, D=3.209634471, E=1.770773011
[82] A="Malaria-attributable deaths averted in the untreated population per 1000 under-5's treated (before adjustments)"
    B:E  =B69*B80*(B81-1)   <- as written in B82  fmt 0.0
        values: B=1.084177373, C=1.178744088, D=1.277243807, E=0.3575084128
[83] A="Malaria-attributable deaths averted in untreated population (before adjustments)"
    B:E  =B16*B82/1000   <- as written in B83  fmt 0.0
        values: B=0.9391824289, C=0.6620424839, D=0.860911674, E=0.2500453638
[84] A="Adjustment to account for higher proportion of people being covered in the trial than in targeted population" [note]
    B:E  entered values: B=0.31, C=0.31, D=0.31, E=0.31  fmt 0%
[85] A="Malaria-attributable deaths averted in untreated population (after adjustments)"
    B:E  =B83*B84   <- as written in B85  fmt #,##0.0
        values: B=0.2911465529, C=0.20523317, D=0.2668826189, E=0.07751406277
[86] A="Value assigned to averting the death of an individual 5 or older from malaria" [note]
    B:E  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A86,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B86  fmt 0
        values: B=73.19140463, C=73.19140463, D=73.19140463, E=73.19140463
[88] A="Total units of value from mortality reduction among untargeted population" [note]
    B:E  =B85*B86   <- as written in B88  fmt #,##0
        values: B=21.30942516, C=15.02130399, D=19.53351375, E=5.673363133
[90] A="Total mortality reduction"
[91] A="Malaria-attributable deaths averted in treated and untreated populations"
    B:E  =B85+B70   <- as written in B91  fmt #,##0.0
        values: B=3.070077417, C=1.488874696, D=1.165999316, E=0.8261492052
[93] A="Long-term income increases for children currently aged 14 and under"
[95] A="Malaria prevalence (Age 1-4)" [note]
    B:E  =B56   <- as written in B95  fmt 0%
        values: B=0.3715613, C=0.2347392, D=0.3268046, E=0.1017786
[96] A="Malaria prevalence (Age 5-14)" [note]
    B:E  =B59   <- as written in B96  fmt 0%
        values: B=0.3699727, C=0.2311447, D=0.3251722, E=0.1016184
[97] A="Percentage point reduction in malaria prevalence in treated population after adherence and coverage adjustments (Age <5)" [note]
    B:E  =B95*B68*(B24/B27)   <- as written in B97  fmt 0%
        values: B=0.310427732, C=0.1961171884, D=0.2730349226, E=0.08503280606
[98] A="Percentage point reduction in malaria prevalence in untreated population after adherence and coverage adjustments (Age 5-14)" [note]
    B:E  =B96*((B24/B27)*B80*B84)*B66   <- as written in B98  fmt 0%
        values: B=0.02906575099, C=0.01815916227, D=0.02554613947, E=0.007983332583
[99] A="Population in country age 1-4" [note]
    B:E  entered values: B=3159819.734, C=26401071.4, D=887125.4327, E=2593740.178  fmt #,##0
[100] A="Population in country age 5-14" [note]
    B:E  entered values: B=6348445.622, C=60226436.53, D=2032780.787, E=4977421.002  fmt #,##0
[101] A="Size of untreated population (5-14 year-olds exposed to spillovers)"
    B:E  =(B100/B99)*B16   <- as written in B101  fmt #,##0
        values: B=1740.42261, C=1281.244305, D=1544.50852, E=1342.179023
[102] A="Reduction in the number of people infected with malaria at a single point of time (Age<5)"
    B:E  =B97*B16   <- as written in B102  fmt #,##0
        values: B=268.9119683, C=110.1493631, D=184.0360868, E=59.47289117
[103] A="Reduction in the number of people infected with malaria at a single point of time (Age 5-14)"
    B:E  =B98*B101   <- as written in B103  fmt #,##0
        values: B=50.58669021, C=23.26632324, D=39.45623008, E=10.71506153
[105] A="Increase in income from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B:E  entered values: B=0.023, C=0.023, D=0.023, E=0.023  fmt 0.00%
[106] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B:E  entered values: B=0.52, C=0.52, D=0.52, E=0.52  fmt 0%
[107] A="Increase in ln(income) from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:E  =(ln(1+B105)-ln(1))*B106   <- as written in B107  fmt 0.000
        values: B=0.01182453322, C=0.01182453322, D=0.01182453322, E=0.01182453322
[108] A="Average number of years between program implementation and the beginning of long-term benefits" [note]
    B:E  entered values: B=10, C=10, D=10, E=10  fmt #,##0
[109] A="Discount rate"
    B:E  =index('Moral weights and discount rate'!$1:$39,match("Overall discount rate",'Moral weights and discount rate'!$A:$A,0), match("Active",'Moral weights and discount rate'!$1:$1,0))   <- as written in B109  fmt 0.0%
        values: B=0.04, C=0.04, D=0.04, E=0.04
[110] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B:E  =B107/(1+B109)^B108   <- as written in B110  fmt #,##0.0000
        values: B=0.007988230959, C=0.007988230959, D=0.007988230959, E=0.007988230959
[111] A="Duration of long term benefits of SMC (in years)"
    B:E  ='Deworm the World'!$B$19   <- as written in B111  fmt #,##0
        values: B=40, C=40, D=40, E=40
[112] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14 (in terms of increases in ln(income))"
    B:E  =pv(B109,B111,-B110,,1)   <- as written in B112  fmt #,##0.00
        values: B=0.1644336191, C=0.1644336191, D=0.1644336191, E=0.1644336191
[113] A="Multiplier for resource sharing within households" [note]
    B:E  ='Deworm the World'!$B$23   <- as written in B113  fmt #,##0
        values: B=2, C=2, D=2, E=2
[114] A="Present value of benefits from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:E  =B112*B113   <- as written in B114  fmt #,##0.00
        values: B=0.3288672381, C=0.3288672381, D=0.3288672381, E=0.3288672381
[115] A="Total units of increase in units of annual ln(income) for children currently under 5 — Present value"
    B:E  =B114*B102   <- as written in B115  fmt #,##0
        values: B=88.43633633, C=36.22451683, D=60.52343959, E=19.55868546
[116] A="Total units of increase in units of annual ln(income) for children currently aged 5-14 — Present value"
    B:E  =B114*B103   <- as written in B116  fmt #,##0
        values: B=16.6363051, C=7.651531466, D=12.97586141, E=3.523832691
[117] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:E  =index('Moral weights and discount rate'!$A$1:$ZW$39,match($A117,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZW1,0))   <- as written in B117  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041
[118] A="Total units of value from development benefits (before internal and external validity adjustments)"
    B:E  =B117*sum(B115:B116)   <- as written in B118  fmt 0
        values: B=151.5877787, C=63.2997573, D=106.0370771, E=33.30103447
[119] A="Units of value per treatment-year (before internal and external validity adjustments)"
    B:E  =B118/B16   <- as written in B119  fmt #,##0.00
        values: B=0.1749905392, C=0.1127030613, D=0.1573160222, E=0.0476129603
[120] A="Internal validity adjustment — SMC" [note]
    B:E  =B25   <- as written in B120  fmt 0%
        values: B=0.95, C=0.95, D=0.95, E=0.95
[121] A="External validity adjustment — SMC" [note]
    B:E  =B26   <- as written in B121  fmt 0%
        values: B=1, C=1, D=1, E=1
[123] A="Total units of value from development benefits (before accounting for leverage and funging)"
    B:E  =B118*B120*B121   <- as written in B123  fmt #,##0
        values: B=144.0083898, C=60.13476943, D=100.7352232, E=31.63598275
[125] A="Initial results" [note]
[126] A="Initial cost per life saved estimate"
    B:E  =B14/B91   <- as written in B126  fmt "$"#,##0
        values: B=1638.791256, C=2695.143071, D=3807.515822, E=6596.421637
[127] A="Total units of value generated"
    B:E  =sum(B74,B88,B123)   <- as written in B127  fmt #,##0
        values: B=488.375797, C=224.3827586, D=224.7934049, E=124.3401395
[128] A="Units of value generated per dollar spent"
    B:E  =B127/B14   <- as written in B128  fmt #,##0.00
        values: B=0.09706913683, C=0.05591772699, D=0.05063415341, E=0.02281625979
[130] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:E  =B128/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B130  fmt #,##0.0
        values: B=28.93669838, C=16.66929833, D=15.09424389, E=6.801618407
[132] A="Percent of total units of value generated from mortality reduction in treated populations (children aged 3- to 59-months)"
    B:E  =B74/B127   <- as written in B132  fmt 0%
        values: B=0.6614946605, C=0.6650541517, D=0.4649810255, E=0.6999412576
[133] A="Percent of total units of value generated from mortality reduction in untreated populations"
    B:E  =B88/B127   <- as written in B133  fmt 0%
        values: B=0.04363325393, C=0.06694500096, D=0.08689540406, E=0.04562776878
[134] A="Percent of total units of value generated from development benefits"
    B:E  =B123/B127   <- as written in B134  fmt 0%
        values: B=0.2948720856, C=0.2680008473, D=0.4481235704, E=0.2544309737
[136] A="Supplemental charity-level adjustments — Malaria Consortium" [note]
[138] A="Risk of wastage"
[139] A="Double treatment" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[140] A="Ineffective goods" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[141] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[142] A="Total adjustment for risk of wastage"
    B:E  =SUM(B139:B141)   <- as written in B142  fmt 0%
        values: B=0, C=0, D=0, E=0
[144] A="Quality of monitoring and evaluation"
[145] A="Misappropriation without monitoring results" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[146] A="False monitoring results" [note]
    B:E  entered values: B=0.02, C=0.02, D=0.02, E=0.02  fmt 0%
[147] A="Total adjustment for quality of monitoring and evaluation"
    B:E  =sum(B144:B146)   <- as written in B147  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02
[149] A="Confidence in funds being used for intended purpose"
[150] A="Change of priorities" [note]
    B:E  entered values: B=0.02, C=0.02, D=0.02, E=0.02  fmt 0%
[151] A="Non-funding bottlenecks" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[152] A="Within-org fungibility" [note]
    B:E  entered values: B=0.05, C=0.05, D=0.05, E=0.05  fmt 0%
[153] A="Total adjustment for confidence in funds being used for intended purpose"
    B:E  =sum(B150:B152)   <- as written in B153  fmt 0%
        values: B=0.07, C=0.07, D=0.07, E=0.07
[155] A="Total downside adjustment factor"
    B:E  =1-sum(B142,B147,B153)   <- as written in B155  fmt 0%
        values: B=0.91, C=0.91, D=0.91, E=0.91
[157] A="Results after supplemental charity-level adjustments"
[158] A="Malaria-attributable deaths averted"
    B:E  =B91*B155   <- as written in B158  fmt #,##0
        values: B=2.793770449, C=1.354875974, D=1.061059378, E=0.7517957767
[159] A="Cost per death averted, after supplemental charity-level adjustments"
    B:E  =B14/B158   <- as written in B159  fmt "$"#,##0
        values: B=1800.869512, C=2961.695682, D=4184.083321, E=7248.814986
[161] A="Total units of value generated"
    B:E  =sum(B74,B88,B123)*B155   <- as written in B161  fmt #,##0
        values: B=444.4219752, C=204.1883103, D=204.5619985, E=113.1495269
[162] A="Units of value generated per dollar spent"
    B:E  =B161/B14   <- as written in B162  fmt #,##0.000
        values: B=0.08833291452, C=0.05088513156, D=0.04607707961, E=0.02076279641
[163] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:E  =B162/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B163  fmt #,##0.0
        values: B=26.33239553, C=15.16906148, D=13.73576194, E=6.189472751
[165] A="Supplemental intervention-level adjustments — SMC" [note]
[166] A="Outcomes included in our core model (above)"
[167]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="SMC",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A167; the stored result is all the export keeps
        values: A=Malaria child mortality
[168] A="Developmental effects"
[169] A="Malaria adult mortality"
[171] A="Supplemental intervention-level adjustments"
[172]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="SMC",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A172; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Malaria morbidity
    B:E  =iferror(if(isblank($A172),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A172)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B172  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09
[173] A="Short-term anemia effects"
    B:E  =iferror(if(isblank($A173),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A173)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B173  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09
[174] A="Investment of income increases"
    B:E  =iferror(if(isblank($A174),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A174)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B174  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05
[175] A="Rebound effects / decreased immunity development"
    B:E  =iferror(if(isblank($A175),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A175)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B175  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04
[176] A="Drug resistance"
    B:E  =iferror(if(isblank($A176),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A176)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B176  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04
[177] A="Effect on fertility"
    B:E  =iferror(if(isblank($A177),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A177)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B177  fmt 0%
        values: B=Not specified, C=Not specified, D=Not specified, E=Not specified
[178] A="Treatment costs averted from prevention"
    B:E  =iferror(if(isblank($A178),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A178)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B178  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06
[179] A="Subnational adjustments"
    B:E  =iferror(if(isblank($A179),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A179)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B179  fmt 0%
        values: B=0.032, C=0.032, D=0.032, E=0.032
[180] A="Marginal funding goes to lower priority areas"
    B:E  entered values: B=-0.15, C=-0.1, D=-0.05, E=-0.1  fmt 0%
[181] A="Counterfactual mortality rates"
    B:E  =iferror(if(isblank($A181),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A181)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B181  fmt 0%
        values: B=-0.016, C=-0.016, D=-0.016, E=-0.016
[182] A="Serious adverse events due to side effects of treatment"
    B:E  =iferror(if(isblank($A182),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A182)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B182  fmt 0%
        values: B=-0.006, C=-0.006, D=-0.006, E=-0.006
[183] A="Failure to ingest first day of treatment of SMC"
    B:E  =iferror(if(isblank($A183),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A183)*('Supplemental intervention-level'!$A:$A="SMC"),0))),"Not specified")   <- as written in B183  fmt 0%
        values: B=-0.035, C=-0.035, D=-0.035, E=-0.035
[184] A="Adjustment for impact relative to the counterfactual to be moving from 4 cycles to 5" [note]
    B:E  entered values: B=-0.03976744186, C=-0.06671838967, D=0, E=0  fmt 0%
[186] A="Total adjustment factor"
    B:E  =1+sum(B169:B185)   <- as written in B186  fmt 0%
        values: B=0.9952325581, C=1.01828161, D=1.135, E=1.085
[188] A="Results after supplemental intervention-level adjustments"
[190] A="Total units of value generated, before accounting for leverage/funging" [note]
    B:E  =B161*B186   <- as written in B190  fmt #,##0
        values: B=442.3032193, C=207.9212015, D=232.1778683, E=122.7672367
[191] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:E  =B190/B14   <- as written in B191  fmt #,##0.000
        values: B=0.08791179249, C=0.0518153937, D=0.05229748535, E=0.02252763411
[193] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:E  =B191/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B193  fmt #,##0.0
        values: B=26.20685736, C=15.44637635, D=15.5900898, E=6.715577934
[195] A="Leverage/Funging adjustment" [note]
[197] A="Cost per treatment breakdown:"
[198] A="Philanthropic actors" [note]
    B:E  =B15*B8   <- as written in B198  fmt "$"#,##0.00
        values: B=5.278531493, C=6.353336314, D=5.956638921, E=7.104274232
[199] A="Domestic government" [note]
    B:E  =B15*B9   <- as written in B199  fmt "$"#,##0.00
        values: B=0.5294248801, C=0.7911933148, D=0.6298690432, E=0.6874640479
[200] A="Total costs"
    B:E  =sum(B198:B199)   <- as written in B200  fmt "$"#,##0.00
        values: B=5.807956373, C=7.144529628, D=6.586507965, E=7.791738279
[201] A="CHECKSUM"
    B:E  =B200-B15   <- as written in B201  fmt #,##0.00
        values: B=0, C=0, D=2.634603646e-10, E=0
[203] A="Total expenditure attributable to different actors:"
[204] A="Philanthropic actors"
    B:E  =B13   <- as written in B204  fmt "$"#,##0
        values: B=4572.594996, C=3568.356014, D=4015.004774, E=4968.808484
[205] A="Domestic government"
    B:E  =B199/B198*B204   <- as written in B205  fmt "$"#,##0
        values: B=458.6210313, C=444.3743073, D=424.5560708, E=480.8200081
[206] A="Total expenditure"
    B:E  =sum(B204:B205)   <- as written in B206  fmt "$"#,##0
        values: B=5031.216027, C=4012.730322, D=4439.560845, E=5449.628492
[208] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[209] A="Domestic government"
    B:E  ='Value of counterfactual spendin'!$B$42   <- as written in B209  fmt 0.00000
        values: B=0.005071038557, C=0.005071038557, D=0.005071038557, E=0.005071038557
[210] A="The Global Fund"
    B:E  ='Value of counterfactual spendin'!$B$44   <- as written in B210  fmt 0.00000
        values: B=0.0175664086, C=0.0175664086, D=0.0175664086, E=0.0175664086
[212] A="Probability of scenarios in absence of philanthropic funding"
[213] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:E  entered values: B=0, C=0.05, D=0, E=0  fmt 0%
[214] A="Scenario 2: Global Fund and/or PMI would replace Malaria Consortium's costs" [note]
    B:E  entered values: B=0.6, C=0.55, D=0.7, E=0.55  fmt 0%
[215] A="Scenario 3: Government financial costs would stay the same" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[216] A="Scenario 4: Distributions would go unfunded" [note]
    B:E  =1-sum(B213:B215)   <- as written in B216  fmt 0%
        values: B=0.4, C=0.4, D=0.3, E=0.45
[218] A="Expected change in amount of funding spent on SMC by non-philanthropic actors in absence of philanthropic funding"
[219] A="Scenario 1: Government costs would replace philanthropic costs"
    B:E  =B204   <- as written in B219  fmt "$"#,##0
        values: B=4572.594996, C=3568.356014, D=4015.004774, E=4968.808484
[220] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B:E  =B204   <- as written in B220  fmt "$"#,##0
        values: B=4572.594996, C=3568.356014, D=4015.004774, E=4968.808484
[221] A="Scenario 3: Government financial costs would stay the same"
    B:E  entered values: B=0, C=0, D=0, E=0  fmt "$"#,##0
[222] A="Scenario 4: Distributions would go unfunded"
    B:E  =-B205   <- as written in B222  fmt "$"#,##0
        values: B=-458.6210313, C=-444.3743073, D=-424.5560708, E=-480.8200081
[225] A="Units of value generated by changes in amount of funding spent on SMC by other actors in absence of philanthropic spending"
[226] A="Scenario 1: Government costs would replace philanthropic costs"
    B:E  =B219*B$191   <- as written in B226  fmt #,##0
        values: B=401.9850224, C=184.8957718, D=209.9746534, E=111.9354995
[227] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B:E  =B220*B$191   <- as written in B227  fmt #,##0
        values: B=401.9850224, C=184.8957718, D=209.9746534, E=111.9354995
[228] A="Scenario 3: Government financial costs would stay the same"
    B:E  =B221*B$191   <- as written in B228  fmt #,##0
        values: B=0, C=0, D=0, E=0
[229] A="Scenario 4: Distributions would go unfunded"
    B:E  =B222*B$191   <- as written in B229  fmt #,##0
        values: B=-40.31819694, C=-23.02542969, D=-22.2032149, E=-10.83173721
[231] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[232] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =-B219*B$209   <- as written in B232  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-23.18780553
    C:E  =-C219*C209   <- as written in C232  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-18.09527093, D=-20.36024401, E=-25.1970194
[233] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B:E  =-B220*B$210   <- as written in B233  fmt #,##0
        values: B=-80.32407207, C=-62.68319979, D=-70.52921441, E=-87.28412011
[234] A="Scenario 3: Government financial costs would stay the same"
    B:E  =-B221*B$209   <- as written in B234  fmt #,##0
        values: B=0, C=0, D=0, E=0
[235] A="Scenario 4: Distributions would go unfunded"
    B:E  =-B222*B$209   <- as written in B235  fmt #,##0
        values: B=2.325684933, C=2.253439246, D=2.152940205, E=2.4382568
[237] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[238] A="Scenario 1: Government costs would replace philanthropic costs"
    B:E  =B226+B232   <- as written in B238  fmt #,##0
        values: B=378.7972168, C=166.8005008, D=189.6144094, E=86.73848007
[239] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B:E  =B227+B233   <- as written in B239  fmt #,##0
        values: B=321.6609503, C=122.212572, D=139.445439, E=24.65137937
[240] A="Scenario 3: Government financial costs would stay the same"
    B:E  =B228+B234   <- as written in B240  fmt #,##0
        values: B=0, C=0, D=0, E=0
[241] A="Scenario 4: Distributions would go unfunded"
    B:E  =B229+B235   <- as written in B241  fmt #,##0
        values: B=-37.992512, C=-20.77199044, D=-20.05027469, E=-8.393480414
[243] A="Net units of value created by philanthropic spending"
[244] A="Scenario 1: Government costs would replace philanthropic costs"
    B:E  =(B$190*B$8)-B238   <- as written in B244  fmt #,##0
        values: B=23.18780553, C=18.09527093, D=20.36024401, E=25.1970194
[245] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B:E  =(B$190*B$8)-B239   <- as written in B245  fmt #,##0
        values: B=80.32407207, C=62.68319979, D=70.52921441, E=87.28412011
[246] A="Scenario 3: Government financial costs would stay the same"
    B:E  =(B$190*B$8)-B240   <- as written in B246  fmt #,##0
        values: B=401.9850224, C=184.8957718, D=209.9746534, E=111.9354995
[247] A="Scenario 4: Distributions would go unfunded"
    B:E  =(B$190*B$8)-B241   <- as written in B247  fmt #,##0
        values: B=439.9775344, C=205.6677622, D=230.0249281, E=120.3289799
[248] A="Overall"
    B:E  =SUMPRODUCT(B244:B247,B213:B216)   <- as written in B248  fmt #,##0
        values: B=224.185457, C=117.6476283, D=118.3779285, E=102.154307
[251] A="Results after leverage / funging adjustment"
[253] A="Total units of value generated, after accounting for leverage/funging"
    B:E  =B248   <- as written in B253  fmt #,##0
        values: B=224.185457, C=117.6476283, D=118.3779285, E=102.154307
[254] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:E  =B253/B204   <- as written in B254  fmt 0.00
        values: B=0.04902805895, C=0.03296970029, D=0.02948388238, E=0.0205591154
[256] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:E  =B254/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B256  fmt #,##0.0
        values: B=14.6154607, C=9.828399676, D=8.789263399, E=6.128754624
[257] A="% change in cost-effectiveness from leverage and funging"
    B:E  =(B256-B193)/B193   <- as written in B257  fmt 0%
        values: B=-0.4423039553, C=-0.3637083899, D=-0.4362275322, E=-0.08738239891
[259] A="Cost per life saved estimates"
[260] A="Number of deaths averted, after supplemental charity-level adjustments"
    B:E  =B158   <- as written in B260  fmt #,##0
        values: B=2.793770449, C=1.354875974, D=1.061059378, E=0.7517957767
[261] A="Supplemental intervention-level adjustments that impact cost per life saved"
    B:E  =sum(arrayformula(SUMIF($A$172:$A$183,filter('Supplemental intervention-level'!$C$51:$C$66,'Supplemental intervention-level'!$N$51:$N$66="Yes"),B172:B183)))   <- Google-only formula recovered from the export wrapper, as in B261; the stored result is all the export keeps  fmt 0%
        values: B=-0.214, C=-0.164, D=-0.114, E=-0.164
[262] A="Funging adjustment"
    B:E  =if(B257<0,B257,0)   <- as written in B262  fmt 0%
        values: B=-0.4423039553, C=-0.3637083899, D=-0.4362275322, E=-0.08738239891
[263] A="Cost per life saved, after all adjustments"
    B:E  =B14/(B260*(1+B261)*(1+B262))   <- as written in B263  fmt "$"#,##0
        values: B=4108.299867, C=5567.727326, D=8376.50283, E=9501.056425
```
