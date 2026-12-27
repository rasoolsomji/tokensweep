# Malaria Consortium

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Seasonal malaria chemoprevention (SMC) - Malaria Consortium" | B="Burkina Faso" | C="Nigeria" | D="Togo" | E="Chad"
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B:E  =sumifs('Cost-effectiveness by funding g'!$M$3:$M$23,'Cost-effectiveness by funding g'!$A$3:$A$23,"Malaria Consortium",'Cost-effectiveness by funding g'!$E$3:$E$23,B1)/sumif('Cost-effectiveness by funding g'!$B$3:$B$23,"Malaria Consortium",'Cost-effectiveness by funding g'!$M$3:$M$23)   <- as written in B7  fmt 0%
        values: B=0.03743818965, C=0.2675229603, D=0, E=0.6950388501
[8] A="Percentage of total program costs covered by Malaria Consortium" [note]
    B:E  entered values: B=0.9088448938, C=0.8892588657, D=0.9043698047, E=0.911770131  fmt 0%
[9] A="Percentage of total program costs covered by domestic governments" [note]
    B:E  entered values: B=0.09115510622, C=0.1107411343, D=0.09563019534, E=0.08822986903  fmt 0%
[11] A="Number of children treated with SMC with a hypothetical donation"
[13] A="Donation to Malaria Consortium (arbitrary size)" [note]
    B:E  =if(100000*B7<>0,100000*B7,0.01)   <- as written in B13  fmt "$"#,##0
        values: B=3743.818965, C=26752.29603, D=0.01, E=69503.88501
[14] A="Total amount spent on the program by all contributors" [note]
    B:E  =B13/B8   <- as written in B14  fmt "$"#,##0
        values: B=4119.315617, C=30083.81143, D=0.01105742358, E=76229.61385
[15] A="Number of cycles of SMC per year"
    B:E  entered values: B=4, C=4, D=4, E=4  fmt #,##0
[16] A="Cost per equivalent child treated with all 4 cycles of SMC" [note]
    B:E  entered values: B=5.807956373, C=7.144529628, D=6.586507964, E=7.791738279  fmt "$"#,##0.00
[17] A="Total number of children treated in one year"
    B:E  =B14/B16   <- as written in B17  fmt #,##0
        values: B=709.2538842, C=4210.747662, D=0.00167879909, E=9783.389934
[18] A="Percentage of treated children who reside in each country"
    B:E  =B17/sum($B$17:$E$17)   <- as written in B18  fmt 0%
        values: B=0.04823742904, C=0.2863793151, D=1.141776644e-07, E=0.6653831417
[20] A="SMC effectiveness from RCTs"
[22] A="Rate ratio for malaria cases (intention to treat effect)" [note]
    B:E  entered values: B=0.25, C=0.25, D=0.25, E=0.25  fmt #,##0.00
[23] A="Corresponding reduction in clinical malaria among children targeted"
    B:E  =1-B22   <- as written in B23  fmt 0%
        values: B=0.75, C=0.75, D=0.75, E=0.75
[24] A="Internal validity adjustment — SMC" [note]
    B:E  entered values: B=0.95, C=0.95, D=0.95, E=0.95  fmt 0%
[25] A="External validity adjustment — SMC" [note]
    B:E  entered values: B=1, C=1, D=1, E=1  fmt 0%
[26] A="Estimated coverage in trials considered in GiveWell's meta-analysis" [note]
    B:E  entered values: B=0.8977, C=0.8977, D=0.8977, E=0.8977  fmt 0%
[27] A="Expected reduction in malaria cases among children treated"
    B:E  =B23/B26*B24*B25   <- as written in B27  fmt 0%
        values: B=0.7936949983, C=0.7936949983, D=0.7936949983, E=0.7936949983
[29] A="Baseline mortality rate"
[31] A="In this section, we estimate all-cause mortality rates and the fraction of all-cause mortality that is expected to come from malaria deaths in targeted populations."
[33] A="Percent of 3- to 59-month old deaths due to malaria—using 2019 GBD data"
[34] A="Number of under-5 deaths from malaria (per year)" [note]
    B:E  entered values: B=16395.37, C=95636.13, D=1880.41, E=4525.73  fmt #,##0
[35] A="Number of "Early neonatal" (0-6 days) deaths from malaria (per year)" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt #,##0
[36] A="Number of "Late neonatal" (7-27 days) deaths from malaria (per year)" [note]
    B:E  entered values: B=683.01, C=4224.07, D=82.14, E=207.99  fmt #,##0
[37] A="Number of "Post neonatal" (28-364 days) deaths from malaria (per year)" [note]
    B:E  entered values: B=5135.61, C=22863.39, D=575.08, E=1402.47  fmt #,##0
[38] A="Mortality rate from malaria in each month of life for 1-2 month olds compared to 3-11 month olds" [note]
    B:E  entered values: B=1, C=1, D=1, E=1  fmt #,##0.0
[39] A="Number of annual malaria deaths in post-neonatal period in each monthly age bracket" [note]
    B:E  =B37/11   <- as written in B39  fmt #,##0
        values: B=466.8736364, C=2078.49, D=52.28, E=127.4972727
[40] A="Number of malaria deaths in 1-2 month olds (per year)" [note]
    B:E  =2*B39*B38   <- as written in B40  fmt #,##0
        values: B=933.7472727, C=4156.98, D=104.56, E=254.9945455
[41] A="Number of remaining malaria deaths in 3-59 months olds (per year)" [note]
    B:E  =B34-sum(B35:B36,B40)   <- as written in B41  fmt #,##0
        values: B=14778.61273, C=87255.08, D=1693.71, E=4062.745455
[42] A="Percentage of annual under-5 malaria deaths that occur in 3-59 month olds"
    B:E  =B41/B34   <- as written in B42  fmt 0%
        values: B=0.9013894, C=0.9123652327, D=0.9007131423, E=0.8976994771
[44] A="Under-5 mortality rate from malaria (per 100,000 child years)" [note]
    B:E  entered values: B=405.33, C=285.3, D=168.67, E=135.8  fmt #,##0
[45] A="Estimated population of 3-59 month olds" [note]
    B:E  =((56/59)*(B34/B44))*100000   <- as written in B45  fmt #,##0
        values: B=3839268.527, C=31816780.91, D=1058158.494, E=3163187.14
[46] A="Mortality rate from malaria for 3-59 month olds (per 1,000 child years)"
    B:E  =(B41/B45)*1000   <- as written in B46  fmt 0.0
        values: B=3.849330315, C=2.742423259, D=1.600620332, E=1.284383527
[48] A="Mortality by age group"
[49] A="Malaria deaths in 3- to 59-month olds" [note]
    B:E  =B41   <- as written in B49  fmt #,##0
        values: B=14778.61273, C=87255.08, D=1693.71, E=4062.745455
[50] A="Malaria deaths, all ages (GBD)" [note]
    B:E  entered values: B=26304.75, C=191106.09, D=5436.19, E=7194.2  fmt #,##0
[52] A="Ratio of malaria deaths at all ages to malaria deaths at 3- to 59-months"
    B:E  =B50/B49   <- as written in B52  fmt 0%
        values: B=1.779920111, C=2.190200158, D=3.209634471, E=1.770773011
[54] A="Malaria prevalence"
[55] A="Malaria prevalence (Age 1-4)" [note]
    B  =37156.13/100000   <- as written in B55  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3715613
    C  =23473.92/100000   <- as written in C55  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2347392
    D  =32680.46/100000   <- as written in D55  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3268046
    E  =10177.86/100000   <- as written in E55  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.1017786
[56] A="Malaria prevalence (Age 5-9)" [note]
    B  =38182.93/100000   <- as written in B56  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3818293
    C  =23955.54/100000   <- as written in C56  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2395554
    D  =33589.94/100000   <- as written in D56  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3358994
    E  =10467.14/100000   <- as written in E56  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.1046714
[57] A="Malaria prevalence (Age 10-14)" [note]
    B  =35590.3/100000   <- as written in B57  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.355903
    C  =22203.43/100000   <- as written in C57  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2220343
    D  =31313.64/100000   <- as written in D57  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3131364
    E  =9784.51/100000   <- as written in E57  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.0978451
[58] A="Malaria prevalence (Age 5-14)" [note]
    B  =36997.27/100000   <- as written in B58  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3699727
    C  =23114.47/100000   <- as written in C58  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2311447
    D  =32517.22/100000   <- as written in D58  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3251722
    E  =10161.84/100000   <- as written in E58  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.1016184
[60] A="Mortality reduction in treated population"
[62] A="3- to 59-month old mortality caused directly by malaria (per 1,000 child-years)"
    B:E  =B46   <- as written in B62  fmt 0.0
        values: B=3.849330315, C=2.742423259, D=1.600620332, E=1.284383527
[63] A="Ratio of indirect malaria deaths per direct malaria death" [note]
    B:E  entered values: B=0.5, C=0.5, D=0.5, E=0.5  fmt 0%
[64] A="Malaria-attributable deaths in target population (per 1,000 child-years)" [note]
    B:E  =B62*(1+B63)   <- as written in B64  fmt 0.0
        values: B=5.773995473, C=4.113634889, D=2.400930498, E=1.92657529
[65] A="Proportion of annual direct malaria mortality occurring in high-transmission season" [note]
    B:E  entered values: B=0.7, C=0.7, D=0.7, E=0.7  fmt 0%
[66] A="Malaria-attributable deaths per 1000 under-5's during high-transmission season"
    B:E  =B64*B65   <- as written in B66  fmt 0.0
        values: B=4.041796831, C=2.879544422, D=1.680651348, E=1.348602703
[67] A="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note]
    B:E  entered values: B=1, C=1, D=1, E=1  fmt 0%
[68] A="Malaria-attributable deaths prevented per 1000 under-5's treated"
    B:E  =B66*B27*B67   <- as written in B68  fmt 0.0
        values: B=3.207953929, C=2.285480005, D=1.333924569, E=1.07037922
[69] A="Malaria-attributable deaths averted in treated population (after internal and external validity adjustments)" [note]
    B:E  =B17*B68/1000   <- as written in B69  fmt #,##0
        values: B=2.275253785, C=9.62357959, D=2.239391353e-06, E=10.47193729
[70] A="Value assigned to averting the death of an individual under 5 from malaria" [note]
    B:E  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A70,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B70  fmt 0
        values: B=116.9, C=116.9, D=116.9, E=116.9
[72] A="Total units of value from mortality reduction among treated population" [note]
    B:E  =B69*B70   <- as written in B72  fmt #,##0
        values: B=265.9771674, C=1124.996454, D=0.0002617848491, E=1224.169469
[74] A="Mortality reduction in untreated population" [note]
[76] A="Reduction in malaria incidence for treated population in Cisse et al. 2016" [note]
    B:E  entered values: B=0.6, C=0.6, D=0.6, E=0.6  fmt 0%
[77] A="Reduction in malaria incidence for untreated population in Cisse et al. 2016" [note]
    B:E  entered values: B=0.26, C=0.26, D=0.26, E=0.26  fmt 0%
[78] A="Unadjusted expected reduction in malaria cases in untreated population as a percentage of the reduction in the treated population" [note]
    B:E  =B77/B76   <- as written in B78  fmt 0%
        values: B=0.4333333333, C=0.4333333333, D=0.4333333333, E=0.4333333333
[79] A="Ratio of malaria deaths at all ages to malaria deaths in 3- to 59-month olds"
    B:E  =B52   <- as written in B79  fmt 0%
        values: B=1.779920111, C=2.190200158, D=3.209634471, E=1.770773011
[80] A="Malaria-attributable deaths averted in the untreated population per 1000 under-5's treated (before adjustments)"
    B:E  =B68*B78*(B79-1)   <- as written in B80  fmt 0.0
        values: B=1.084177373, C=1.178744088, D=1.277243807, E=0.3575084128
[81] A="Malaria-attributable deaths averted in untreated population (before adjustments)"
    B:E  =B17*B80/1000   <- as written in B81  fmt 0.0
        values: B=0.7689570128, C=4.963393911, D=2.144235742e-06, E=3.497644207
[82] A="Adjustment to account for higher proportion of people being covered in the trial than in targeted population" [note]
    B:E  entered values: B=0.31, C=0.31, D=0.31, E=0.31  fmt 0%
[83] A="Malaria-attributable deaths averted in untreated population (after adjustments)"
    B:E  =B81*B82   <- as written in B83  fmt #,##0.0
        values: B=0.238376674, C=1.538652112, D=6.647130799e-07, E=1.084269704
[84] A="Value assigned to averting the death of an individual 5 or older from malaria" [note]
    B:E  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A84,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B84  fmt 0
        values: B=83.1, C=83.1, D=83.1, E=83.1
[86] A="Total units of value from mortality reduction among untargeted population" [note]
    B:E  =B83*B84   <- as written in B86  fmt #,##0
        values: B=19.80910161, C=127.8619905, D=5.523765694e-05, E=90.10281242
[88] A="Total mortality reduction"
[89] A="Malaria-attributable deaths averted in treated and untreated populations"
    B:E  =B83+B69   <- as written in B89  fmt #,##0.0
        values: B=2.513630459, C=11.1622317, D=2.904104432e-06, E=11.55620699
[91] A="Long-term income increases for children currently aged 14 and under"
[93] A="Malaria prevalence (Age 1-4)" [note]
    B:E  =B55   <- as written in B93  fmt 0%
        values: B=0.3715613, C=0.2347392, D=0.3268046, E=0.1017786
[94] A="Malaria prevalence (Age 5-14)" [note]
    B:E  =B58   <- as written in B94  fmt 0%
        values: B=0.3699727, C=0.2311447, D=0.3251722, E=0.1016184
[95] A="Percentage point reduction in malaria prevalence in treated population after adherence and coverage adjustments (Age <5)" [note]
    B:E  =B93*B67*(B23/B26)   <- as written in B95  fmt 0%
        values: B=0.310427732, C=0.1961171884, D=0.2730349226, E=0.08503280606
[96] A="Percentage point reduction in malaria prevalence in untreated population after adherence and coverage adjustments (Age 5-14)" [note]
    B:E  =B94*((B23/B26)*B78*B82)*B65   <- as written in B96  fmt 0%
        values: B=0.02906575099, C=0.01815916227, D=0.02554613947, E=0.007983332583
[97] A="Population in country age 1-4" [note]
    B:E  entered values: B=3159819.734, C=26401071.4, D=887125.4327, E=2593740.178  fmt #,##0
[98] A="Population in country age 5-14" [note]
    B:E  entered values: B=6348445.622, C=60226436.53, D=2032780.787, E=4977421.002  fmt #,##0
[99] A="Size of untreated population (5-14 year-olds exposed to spillovers)"
    B:E  =(B98/B97)*B17   <- as written in B99  fmt #,##0
        values: B=1424.973605, C=9605.6074, D=0.003846841056, E=18774.45202
[100] A="Reduction in the number of people infected with malaria at a single point of time (Age<5)"
    B:E  =B95*B17   <- as written in B100  fmt #,##0
        values: B=220.1720747, C=825.7999925, D=0.0004583707795, E=831.9090989
[101] A="Reduction in the number of people infected with malaria at a single point of time (Age 5-14)"
    B:E  =B96*B99   <- as written in B101  fmt #,##0
        values: B=41.41792797, C=174.4297835, D=9.827193814e-05, E=149.8826945
[103] A="Increase in income from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B:E  entered values: B=0.023, C=0.023, D=0.023, E=0.023  fmt 0.00%
[104] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B:E  entered values: B=0.52, C=0.52, D=0.52, E=0.52  fmt 0%
[105] A="Increase in ln(income) from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:E  =(ln(1+B103)-ln(1))*B104   <- as written in B105  fmt 0.000
        values: B=0.01182453322, C=0.01182453322, D=0.01182453322, E=0.01182453322
[106] A="Average number of years between program implementation and the beginning of long-term benefits" [note]
    B:E  entered values: B=10, C=10, D=10, E=10  fmt #,##0
[107] A="Discount rate"
    B:E  =index('Moral weights and discount rate'!$1:$39,match("Overall discount rate",'Moral weights and discount rate'!$A:$A,0), match("Active",'Moral weights and discount rate'!$1:$1,0))   <- as written in B107  fmt 0.0%
        values: B=0.04, C=0.04, D=0.04, E=0.04
[108] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B:E  =B105/(1+B107)^B106   <- as written in B108  fmt #,##0.0000
        values: B=0.007988230959, C=0.007988230959, D=0.007988230959, E=0.007988230959
[109] A="Duration of long term benefits of SMC (in years)"
    B:E  ='Deworm the World'!$B$19   <- as written in B109  fmt #,##0
        values: B=40, C=40, D=40, E=40
[110] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14 (in terms of increases in ln(income))"
    B:E  =pv(B107,B109,-B108,,1)   <- as written in B110  fmt #,##0.00
        values: B=0.1644336191, C=0.1644336191, D=0.1644336191, E=0.1644336191
[111] A="Multiplier for resource sharing within households" [note]
    B:E  ='Deworm the World'!$B$23   <- as written in B111  fmt #,##0
        values: B=2, C=2, D=2, E=2
[112] A="Present value of benefits from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:E  =B110*B111   <- as written in B112  fmt #,##0.00
        values: B=0.3288672381, C=0.3288672381, D=0.3288672381, E=0.3288672381
[113] A="Total units of increase in units of annual ln(income) for children currently under 5 — Present value"
    B:E  =B112*B100   <- as written in B113  fmt #,##0
        values: B=72.40738212, C=271.5785628, D=0.0001507431323, E=273.5876477
[114] A="Total units of increase in units of annual ln(income) for children currently aged 5-14 — Present value"
    B:E  =B112*B101   <- as written in B114  fmt #,##0
        values: B=13.62099958, C=57.36424113, D=3.231842088e-05, E=49.2915078
[115] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:E  =index('Moral weights and discount rate'!$A$1:$ZW$39,match($A115,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZW1,0))   <- as written in B115  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041
[116] A="Total units of value from development benefits (before internal and external validity adjustments)"
    B:E  =B115*sum(B113:B114)   <- as written in B116  fmt 0
        values: B=124.1127197, C=474.5641519, D=0.000264101995, E=465.8161565
[117] A="Units of value per treatment-year (before internal and external validity adjustments)"
    B:E  =B116/B17   <- as written in B117  fmt #,##0.00
        values: B=0.1749905392, C=0.1127030613, D=0.1573160222, E=0.0476129603
[118] A="Internal validity adjustment — SMC" [note]
    B:E  =B24   <- as written in B118  fmt 0%
        values: B=0.95, C=0.95, D=0.95, E=0.95
[119] A="External validity adjustment — SMC" [note]
    B:E  =B25   <- as written in B119  fmt 0%
        values: B=1, C=1, D=1, E=1
[121] A="Total units of value from development benefits (before accounting for leverage and funging)"
    B:E  =B116*B118*B119   <- as written in B121  fmt #,##0
        values: B=117.9070837, C=450.8359443, D=0.0002508968952, E=442.5253487
[123] A="Initial results" [note]
[124] A="Initial cost per life saved estimate"
    B:E  =B14/B89   <- as written in B124  fmt "$"#,##0
        values: B=1638.791256, C=2695.143071, D=3807.515822, E=6596.421637
[125] A="Total units of value generated"
    B:E  =sum(B72,B86,B121)   <- as written in B125  fmt #,##0
        values: B=403.6933527, C=1703.694389, D=0.0005679194013, E=1756.79763
[126] A="Units of value generated per dollar spent"
    B:E  =B125/B14   <- as written in B126  fmt #,##0.00
        values: B=0.09800010249, C=0.05663160045, D=0.0513609158, E=0.02304613052
[128] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:E  =B126/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B128  fmt #,##0.0
        values: B=28.48971024, C=16.46343061, D=14.93118448, E=6.699764225
[130] A="Percent of total units of value generated from mortality reduction in treated populations (children aged 3- to 59-months)"
    B:E  =B72/B125   <- as written in B130  fmt 0%
        values: B=0.658859418, C=0.6603276159, D=0.4609542279, E=0.6968187161
[131] A="Percent of total units of value generated from mortality reduction in untreated populations"
    B:E  =B86/B125   <- as written in B131  fmt 0%
        values: B=0.04906967497, C=0.07504983955, D=0.09726319759, E=0.05128809993
[132] A="Percent of total units of value generated from development benefits"
    B:E  =B121/B125   <- as written in B132  fmt 0%
        values: B=0.292070907, C=0.2646225446, D=0.4417825745, E=0.251893184
[134] A="Downside adjustments — Malaria Consortium" [note]
[136] A="Risk of wastage"
[137] A="Double treatment" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[138] A="Ineffective goods" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[139] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[140] A="Total adjustment for risk of wastage"
    B:E  =SUM(B137:B139)   <- as written in B140  fmt 0%
        values: B=0, C=0, D=0, E=0
[142] A="Quality of monitoring and evaluation"
[143] A="Misappropriation without monitoring results" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[144] A="False monitoring results" [note]
    B:E  entered values: B=0.02, C=0.02, D=0.02, E=0.02  fmt 0%
[145] A="Total adjustment for quality of monitoring and evaluation"
    B:E  =sum(B142:B144)   <- as written in B145  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02
[147] A="Confidence in funds being used for intended purpose"
[148] A="Change of priorities" [note]
    B:E  entered values: B=0.02, C=0.02, D=0.02, E=0.02  fmt 0%
[149] A="Non-funding bottlenecks" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[150] A="Within-org fungibility" [note]
    B:E  entered values: B=0.05, C=0.05, D=0.05, E=0.05  fmt 0%
[151] A="Total adjustment for confidence in funds being used for intended purpose"
    B:E  =sum(B148:B150)   <- as written in B151  fmt 0%
        values: B=0.07, C=0.07, D=0.07, E=0.07
[153] A="Total downside adjustment factor"
    B:E  =1-sum(B140,B145,B151)   <- as written in B153  fmt 0%
        values: B=0.91, C=0.91, D=0.91, E=0.91
[155] A="Results after downside adjustments"
[156] A="Malaria-attributable deaths averted"
    B:E  =B89*B153   <- as written in B156  fmt #,##0
        values: B=2.287403717, C=10.15763085, D=2.642735033e-06, E=10.51614836
[157] A="Cost per death averted, after downside adjustments"
    B:E  =B14/B156   <- as written in B157  fmt "$"#,##0
        values: B=1800.869512, C=2961.695682, D=4184.083321, E=7248.814986
[159] A="Total units of value generated"
    B:E  =sum(B72,B86,B121)*B153   <- as written in B159  fmt #,##0
        values: B=367.3609509, C=1550.361894, D=0.0005168066552, E=1598.685843
[160] A="Units of value generated per dollar spent"
    B:E  =B159/B14   <- as written in B160  fmt #,##0.000
        values: B=0.08918009327, C=0.05153475641, D=0.04673843338, E=0.02097197877
[161] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B:E  =B160/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B161  fmt #,##0.0
        values: B=25.92563632, C=14.98172186, D=13.58737787, E=6.096785445
[163] A="Adjustments for effects excluded from our core model — SMC"
[164] A="Effects included in our core model (above)"
[165]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="SMC",'Adjustments for excluded effect'!D:D="Included")   <- Google-only formula recovered from the export wrapper, as in A165; the stored result is all the export keeps
        values: A=Malaria child mortality
[166] A="Developmental effects"
[167] A="Malaria adult mortality"
[169] A="Adjustments for excluded effects"
[170]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="SMC",'Adjustments for excluded effect'!D:D="Excluded")   <- Google-only formula recovered from the export wrapper, as in A170; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Malaria morbidity
    B:E  =iferror(if(isblank($A170),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A170)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B170  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09
[171] A="Short-term anemia effects"
    B:E  =iferror(if(isblank($A171),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A171)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B171  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09
[172] A="Investment of income increases"
    B:E  =iferror(if(isblank($A172),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A172)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B172  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05
[173] A="Rebound effects / decreased immunity development"
    B:E  =iferror(if(isblank($A173),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A173)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B173  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04
[174] A="Drug resistance"
    B:E  =iferror(if(isblank($A174),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A174)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B174  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04
[175] A="Effect on fertility"
    B:E  =iferror(if(isblank($A175),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A175)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B175  fmt 0%
        values: B=Not specified, C=Not specified, D=Not specified, E=Not specified
[176] A="Treatment costs averted from prevention"
    B:E  =iferror(if(isblank($A176),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A176)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B176  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06
[177] A="Subnational adjustments"
    B:E  =iferror(if(isblank($A177),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A177)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B177  fmt 0%
        values: B=0.032, C=0.032, D=0.032, E=0.032
[178] A="Marginal funding goes to lower priority areas"
    B:E  entered values: B=-0.15, C=-0.1, D=-0.05, E=-0.1  fmt 0%
[179] A="Counterfactual mortality rates"
    B:E  =iferror(if(isblank($A179),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A179)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B179  fmt 0%
        values: B=-0.016, C=-0.016, D=-0.016, E=-0.016
[180] A="Serious adverse events due to side effects of treatment"
    B:E  =iferror(if(isblank($A180),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A180)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B180  fmt 0%
        values: B=-0.006, C=-0.006, D=-0.006, E=-0.006
[181] A="Failure to ingest first day of treatment of SMC"
    B:E  =iferror(if(isblank($A181),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A181)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B181  fmt 0%
        values: B=-0.035, C=-0.035, D=-0.035, E=-0.035
[182] A="Adjustment for impact relative to the counterfactual to be moving from 4 rounds to 5" [note]
    B:E  entered values: B=-0.0513, C=-0.0513, D=0, E=-0.0627  fmt 0%
[184] A="Total adjustment factor for excluded effects"
    B:E  =1+sum(B167:B183)   <- as written in B184  fmt 0%
        values: B=0.9837, C=1.0337, D=1.135, E=1.0223
[186] A="Results after adjustments for excluded effects"
[188] A="Total units of value generated, before accounting for leverage/funging" [note]
    B:E  =B159*B184   <- as written in B188  fmt #,##0
        values: B=361.3729674, C=1602.60909, D=0.0005865755536, E=1634.336538
[189] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:E  =B188/B14   <- as written in B189  fmt #,##0.000
        values: B=0.08772645775, C=0.0532714777, D=0.05304812188, E=0.0214396539
[191] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B:E  =B189/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B191  fmt #,##0.0
        values: B=25.50304845, C=15.48660588, D=15.42167389, E=6.23274376
[193] A="Leverage/Funging adjustment" [note]
[195] A="Cost per treatment breakdown:"
[196] A="Philanthropic actors" [note]
    B:E  =B16*B8   <- as written in B196  fmt "$"#,##0.00
        values: B=5.278531493, C=6.353336314, D=5.956638921, E=7.104274232
[197] A="Domestic government" [note]
    B:E  =B16*B9   <- as written in B197  fmt "$"#,##0.00
        values: B=0.5294248801, C=0.7911933148, D=0.6298690432, E=0.6874640479
[198] A="Total costs"
    B:E  =sum(B196:B197)   <- as written in B198  fmt "$"#,##0.00
        values: B=5.807956373, C=7.144529628, D=6.586507965, E=7.791738279
[199] A="CHECKSUM"
    B:E  =B198-B16   <- as written in B199  fmt #,##0.00
        values: B=0, C=0, D=2.634603646e-10, E=0
[201] A="Total expenditure attributable to different actors:"
[202] A="Philanthropic actors"
    B:E  =B13   <- as written in B202  fmt "$"#,##0
        values: B=3743.818965, C=26752.29603, D=0.01, E=69503.88501
[203] A="Domestic government"
    B:E  =B197/B196*B202   <- as written in B203  fmt "$"#,##0
        values: B=375.4966526, C=3331.515401, D=0.001057423577, E=6725.728846
[204] A="Total expenditure"
    B:E  =sum(B202:B203)   <- as written in B204  fmt "$"#,##0
        values: B=4119.315617, C=30083.81143, D=0.01105742358, E=76229.61385
[206] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[207] A="Domestic government"
    B:E  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$33   <- as written in B207  fmt 0.00000
        values: B=0.004962190749, C=0.004962190749, D=0.004962190749, E=0.004962190749
[208] A="The Global Fund"
    B:E  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$35   <- as written in B208  fmt 0.00000
        values: B=0.02013223638, C=0.02013223638, D=0.02013223638, E=0.02013223638
[210] A="Probability of scenarios in absence of philanthropic funding"
[211] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:E  entered values: B=0, C=0.05, D=0, E=0  fmt 0%
[212] A="Scenario 2: Global Fund and/or PMI would replace Malaria Consortium's costs" [note]
    B:E  entered values: B=0.6, C=0.55, D=0.7, E=0.55  fmt 0%
[213] A="Scenario 3: Government financial costs would stay the same" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[214] A="Scenario 4: Distributions would go unfunded" [note]
    B:E  =1-sum(B211:B213)   <- as written in B214  fmt 0%
        values: B=0.4, C=0.4, D=0.3, E=0.45
[216] A="Expected change in amount of funding spent on SMC by non-philanthropic actors in absence of philanthropic funding"
[217] A="Scenario 1: Government costs would replace philanthropic costs"
    B:E  =B202   <- as written in B217  fmt "$"#,##0
        values: B=3743.818965, C=26752.29603, D=0.01, E=69503.88501
[218] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B:E  =B202   <- as written in B218  fmt "$"#,##0
        values: B=3743.818965, C=26752.29603, D=0.01, E=69503.88501
[219] A="Scenario 3: Government financial costs would stay the same"
    B:E  entered values: B=0, C=0, D=0, E=0  fmt "$"#,##0
[220] A="Scenario 4: Distributions would go unfunded"
    B:E  =-B203   <- as written in B220  fmt "$"#,##0
        values: B=-375.4966526, C=-3331.515401, D=-0.001057423577, E=-6725.728846
[223] A="Units of value generated by changes in amount of funding spent on SMC by other actors in absence of philanthropic spending"
[224] A="Scenario 1: Government costs would replace philanthropic costs"
    B:E  =B217*B$189   <- as written in B224  fmt #,##0
        values: B=328.4319762, C=1425.134341, D=0.0005304812188, E=1490.139239
[225] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B:E  =B218*B$189   <- as written in B225  fmt #,##0
        values: B=328.4319762, C=1425.134341, D=0.0005304812188, E=1490.139239
[226] A="Scenario 3: Government financial costs would stay the same"
    B:E  =B219*B$189   <- as written in B226  fmt #,##0
        values: B=0, C=0, D=0, E=0
[227] A="Scenario 4: Distributions would go unfunded"
    B:E  =B220*B$189   <- as written in B227  fmt #,##0
        values: B=-32.94099123, C=-177.4747484, D=-5.609433477e-05, E=-144.1972987
[229] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[230] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =-B217*B$207   <- as written in B230  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-18.57754383
    C:E  =-C217*C207   <- as written in C230  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-132.7499959, D=-4.962190749e-05, E=-344.8915352
[231] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B:E  =-B218*B$208   <- as written in B231  fmt #,##0
        values: B=-75.37144835, C=-538.5835474, D=-0.0002013223638, E=-1399.268642
[232] A="Scenario 3: Government financial costs would stay the same"
    B:E  =-B219*B$207   <- as written in B232  fmt #,##0
        values: B=0, C=0, D=0, E=0
[233] A="Scenario 4: Distributions would go unfunded"
    B:E  =-B220*B$207   <- as written in B233  fmt #,##0
        values: B=1.863286016, C=16.5316149, D=5.247137489e-06, E=33.37434946
[235] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[236] A="Scenario 1: Government costs would replace philanthropic costs"
    B:E  =B224+B230   <- as written in B236  fmt #,##0
        values: B=309.8544324, C=1292.384346, D=0.0004808593114, E=1145.247704
[237] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B:E  =B225+B231   <- as written in B237  fmt #,##0
        values: B=253.0605279, C=886.5507941, D=0.0003291588551, E=90.8705969
[238] A="Scenario 3: Government financial costs would stay the same"
    B:E  =B226+B232   <- as written in B238  fmt #,##0
        values: B=0, C=0, D=0, E=0
[239] A="Scenario 4: Distributions would go unfunded"
    B:E  =B227+B233   <- as written in B239  fmt #,##0
        values: B=-31.07770522, C=-160.9431335, D=-5.084719728e-05, E=-110.8229492
[241] A="Net units of value created by philanthropic spending"
[242] A="Scenario 1: Government costs would replace philanthropic costs"
    B:E  =(B$188*B$8)-B236   <- as written in B242  fmt #,##0
        values: B=18.57754383, C=132.7499959, D=4.962190749e-05, E=344.8915352
[243] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B:E  =(B$188*B$8)-B237   <- as written in B243  fmt #,##0
        values: B=75.37144835, C=538.5835474, D=0.0002013223638, E=1399.268642
[244] A="Scenario 3: Government financial costs would stay the same"
    B:E  =(B$188*B$8)-B238   <- as written in B244  fmt #,##0
        values: B=328.4319762, C=1425.134341, D=0.0005304812188, E=1490.139239
[245] A="Scenario 4: Distributions would go unfunded"
    B:E  =(B$188*B$8)-B239   <- as written in B245  fmt #,##0
        values: B=359.5096814, C=1586.077475, D=0.0005813284161, E=1600.962188
[246] A="Overall"
    B:E  =SUMPRODUCT(B242:B245,B211:B214)   <- as written in B246  fmt #,##0
        values: B=189.0267416, C=937.2894408, D=0.0003153241795, E=1490.030738
[249] A="Results after leverage / funging adjustment"
[251] A="Total units of value generated, after accounting for leverage/funging"
    B:E  =B246   <- as written in B251  fmt #,##0
        values: B=189.0267416, C=937.2894408, D=0.0003153241795, E=1490.030738
[252] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:E  =B251/B202   <- as written in B252  fmt 0.00
        values: B=0.05049035313, C=0.03503585037, D=0.03153241795, E=0.02143809282
[254] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B:E  =B252/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B254  fmt #,##0.0
        values: B=14.67810231, C=10.18530797, D=9.166821542, E=6.232289937
[255] A="% change in cost-effectiveness from leverage and funging"
    B:E  =(B254-B191)/B191   <- as written in B255  fmt 0%
        values: B=-0.4244569492, C=-0.342315027, D=-0.4055884199, E=-7.281275718e-05
[257] A="Cost per life saved estimates"
[258] A="Number of deaths averted, after downside adjustments"
    B:E  =B156   <- as written in B258  fmt #,##0
        values: B=2.287403717, C=10.15763085, D=2.642735033e-06, E=10.51614836
[259] A="Adjustments for excluded effects that impact cost per life saved"
    B:E  =sum(arrayformula(SUMIF($A$170:$A$181,filter('Adjustments for excluded effect'!$C$51:$C$66,'Adjustments for excluded effect'!$N$51:$N$66="Yes"),B170:B181)))   <- Google-only formula recovered from the export wrapper, as in B259; the stored result is all the export keeps  fmt 0%
        values: B=-0.214, C=-0.164, D=-0.114, E=-0.164
[260] A="Funging adjustment"
    B:E  =if(B255<0,B255,0)   <- as written in B260  fmt 0%
        values: B=-0.4244569492, C=-0.342315027, D=-0.4055884199, E=-7.281275718e-05
[261] A="Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments"
    B:E  =B14/(B258*(1+B259)*(1+B260))   <- as written in B261  fmt "$"#,##0
        values: B=3980.905655, C=5386.618716, D=7944.733633, E=8671.462716
```
