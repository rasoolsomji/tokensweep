# Malaria Consortium

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Seasonal malaria chemoprevention (SMC) - Malaria Consortium" | B="Burkina Faso" | C="Nigeria" | D="Togo" | E="Chad"
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations (arbitrary)" [note]
    B:E  =1/counta($B$1:$E$1)   <- as written in B7  fmt 0%
        values: B=0.25, C=0.25, D=0.25, E=0.25
[8] A="Percentage of total program costs covered by Malaria Consortium" [note]
    B:E  entered values: B=0.9088448938, C=0.8892588657, D=0.9043698047, E=0.911770131  fmt 0%
[9] A="Percentage of total program costs covered by domestic governments" [note]
    B:E  entered values: B=0.09115510622, C=0.1107411343, D=0.09563019534, E=0.08822986903  fmt 0%
[11] A="Number of children treated with SMC with a hypothetical donation"
[13] A="Donation to Malaria Consortium (arbitrary size)" [note]
    B:E  =if(100000*B7<>0,100000*B7,0.01)   <- as written in B13  fmt "$"#,##0
        values: B=25000, C=25000, D=25000, E=25000
[14] A="Total amount spent on the program by all contributors" [note]
    B:E  =B13/B8   <- as written in B14  fmt "$"#,##0
        values: B=27507.44398, C=28113.29857, D=27643.55894, E=27419.19169
[15] A="Cost per equivalent child treated with all 4 cycles of SMC" [note]
    B:E  entered values: B=5.807956373, C=7.144529628, D=6.586507964, E=7.791738279  fmt "$"#,##0.00
[16] A="Total number of children treated in one year"
    B:E  =B14/B15   <- as written in B16  fmt #,##0
        values: B=4736.165737, C=3934.940442, D=4196.997725, E=3519.008302
[17] A="Percentage of treated children who reside in each country"
    B:E  =B16/sum($B$16:$E$16)   <- as written in B17  fmt 0%
        values: B=0.2890177157, C=0.2401240922, D=0.2561157617, E=0.2147424304
[19] A="SMC effectiveness from RCTs"
[21] A="Rate ratio for malaria cases (intention to treat effect)" [note]
    B:E  entered values: B=0.25, C=0.25, D=0.25, E=0.25  fmt #,##0.00
[22] A="Corresponding reduction in clinical malaria among children targeted"
    B:E  =1-B21   <- as written in B22  fmt 0%
        values: B=0.75, C=0.75, D=0.75, E=0.75
[23] A="Internal validity adjustment — SMC" [note]
    B:E  entered values: B=0.95, C=0.95, D=0.95, E=0.95  fmt 0%
[24] A="External validity adjustment — SMC" [note]
    B:E  entered values: B=1, C=1, D=1, E=1  fmt 0%
[25] A="Estimated coverage in trials considered in GiveWell's meta-analysis" [note]
    B:E  entered values: B=0.8977, C=0.8977, D=0.8977, E=0.8977  fmt 0%
[26] A="Expected reduction in malaria cases among children treated"
    B:E  =B22/B25*B23*B24   <- as written in B26  fmt 0%
        values: B=0.7936949983, C=0.7936949983, D=0.7936949983, E=0.7936949983
[28] A="Baseline mortality rate"
[30] A="In this section, we estimate all-cause mortality rates and the fraction of all-cause mortality that is expected to come from malaria deaths in targeted populations."
[32] A="Percent of 3- to 59-month old deaths due to malaria—using 2019 GBD data"
[33] A="Number of under-5 deaths from malaria (per year)" [note]
    B:E  entered values: B=16395.37, C=95636.13, D=1880.41, E=4525.73  fmt #,##0
[34] A="Number of "Early neonatal" (0-6 days) deaths from malaria (per year)" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt #,##0
[35] A="Number of "Late neonatal" (7-27 days) deaths from malaria (per year)" [note]
    B:E  entered values: B=683.01, C=4224.07, D=82.14, E=207.99  fmt #,##0
[36] A="Number of "Post neonatal" (28-364 days) deaths from malaria (per year)" [note]
    B:E  entered values: B=5135.61, C=22863.39, D=575.08, E=1402.47  fmt #,##0
[37] A="Mortality rate from malaria in each month of life for 1-2 month olds compared to 3-11 month olds" [note]
    B:E  entered values: B=1, C=1, D=1, E=1  fmt #,##0.0
[38] A="Number of annual malaria deaths in post-neonatal period in each monthly age bracket" [note]
    B:E  =B36/11   <- as written in B38  fmt #,##0
        values: B=466.8736364, C=2078.49, D=52.28, E=127.4972727
[39] A="Number of malaria deaths in 1-2 month olds (per year)" [note]
    B:E  =2*B38*B37   <- as written in B39  fmt #,##0
        values: B=933.7472727, C=4156.98, D=104.56, E=254.9945455
[40] A="Number of remaining malaria deaths in 3-59 months olds (per year)" [note]
    B:E  =B33-sum(B34:B35,B39)   <- as written in B40  fmt #,##0
        values: B=14778.61273, C=87255.08, D=1693.71, E=4062.745455
[41] A="Percentage of annual under-5 malaria deaths that occur in 3-59 month olds"
    B:E  =B40/B33   <- as written in B41  fmt 0%
        values: B=0.9013894, C=0.9123652327, D=0.9007131423, E=0.8976994771
[43] A="Under-5 mortality rate from malaria (per 100,000 child years)" [note]
    B:E  entered values: B=405.33, C=285.3, D=168.67, E=135.8  fmt #,##0
[44] A="Estimated population of 3-59 month olds" [note]
    B:E  =((56/59)*(B33/B43))*100000   <- as written in B44  fmt #,##0
        values: B=3839268.527, C=31816780.91, D=1058158.494, E=3163187.14
[45] A="Mortality rate from malaria for 3-59 month olds (per 1,000 child years)"
    B:E  =(B40/B44)*1000   <- as written in B45  fmt 0.0
        values: B=3.849330315, C=2.742423259, D=1.600620332, E=1.284383527
[47] A="Mortality by age group"
[48] A="Malaria deaths in 3- to 59-month olds" [note]
    B:E  =B40   <- as written in B48  fmt #,##0
        values: B=14778.61273, C=87255.08, D=1693.71, E=4062.745455
[49] A="Malaria deaths, all ages (GBD)" [note]
    B:E  entered values: B=26304.75, C=191106.09, D=5436.19, E=7194.2  fmt #,##0
[51] A="Ratio of malaria deaths at all ages to malaria deaths at 3- to 59-months"
    B:E  =B49/B48   <- as written in B51  fmt 0%
        values: B=1.779920111, C=2.190200158, D=3.209634471, E=1.770773011
[53] A="Malaria prevalence"
[54] A="Malaria prevalence (Age 1-4)" [note]
    B  =37156.13/100000   <- as written in B54  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3715613
    C  =23473.92/100000   <- as written in C54  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2347392
    D  =32680.46/100000   <- as written in D54  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3268046
    E  =10177.86/100000   <- as written in E54  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.1017786
[55] A="Malaria prevalence (Age 5-9)" [note]
    B  =38182.93/100000   <- as written in B55  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3818293
    C  =23955.54/100000   <- as written in C55  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2395554
    D  =33589.94/100000   <- as written in D55  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3358994
    E  =10467.14/100000   <- as written in E55  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.1046714
[56] A="Malaria prevalence (Age 10-14)" [note]
    B  =35590.3/100000   <- as written in B56  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.355903
    C  =22203.43/100000   <- as written in C56  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2220343
    D  =31313.64/100000   <- as written in D56  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3131364
    E  =9784.51/100000   <- as written in E56  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.0978451
[57] A="Malaria prevalence (Age 5-14)" [note]
    B  =36997.27/100000   <- as written in B57  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.3699727
    C  =23114.47/100000   <- as written in C57  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2311447
    D  =32517.22/100000   <- as written in D57  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.3251722
    E  =10161.84/100000   <- as written in E57  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.1016184
[59] A="Mortality reduction in treated population"
[61] A="3- to 59-month old mortality caused directly by malaria (per 1,000 child-years)"
    B:E  =B45   <- as written in B61  fmt 0.0
        values: B=3.849330315, C=2.742423259, D=1.600620332, E=1.284383527
[62] A="Ratio of indirect malaria deaths per direct malaria death" [note]
    B:E  entered values: B=0.5, C=0.5, D=0.5, E=0.5  fmt 0%
[63] A="Malaria-attributable deaths in target population (per 1,000 child-years)" [note]
    B:E  =B61*(1+B62)   <- as written in B63  fmt 0.0
        values: B=5.773995473, C=4.113634889, D=2.400930498, E=1.92657529
[64] A="Proportion of annual direct malaria mortality occurring in high-transmission season" [note]
    B:E  entered values: B=0.7, C=0.7, D=0.7, E=0.7  fmt 0%
[65] A="Malaria-attributable deaths per 1000 under-5's during high-transmission season"
    B:E  =B63*B64   <- as written in B65  fmt 0.0
        values: B=4.041796831, C=2.879544422, D=1.680651348, E=1.348602703
[66] A="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note]
    B:E  entered values: B=1, C=1, D=1, E=1  fmt 0%
[67] A="Malaria-attributable deaths prevented per 1000 under-5's treated"
    B:E  =B65*B26*B66   <- as written in B67  fmt 0.0
        values: B=3.207953929, C=2.285480005, D=1.333924569, E=1.07037922
[68] A="Malaria-attributable deaths averted in treated population (after internal and external validity adjustments)" [note]
    B:E  =B16*B67/1000   <- as written in B68  fmt #,##0
        values: B=15.19340148, C=8.993227702, D=5.598478381, E=3.766673362
[69] A="Value assigned to averting the death of an individual under 5 from malaria" [note]
    B:E  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A69,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B69  fmt 0
        values: B=116.9, C=116.9, D=116.9, E=116.9
[71] A="Total units of value from mortality reduction among treated population" [note]
    B:E  =B68*B69   <- as written in B71  fmt #,##0
        values: B=1776.108634, C=1051.308318, D=654.4621228, E=440.3241161
[73] A="Mortality reduction in untreated population" [note]
[75] A="Reduction in malaria incidence for treated population in Cisse et al. 2016" [note]
    B:E  entered values: B=0.6, C=0.6, D=0.6, E=0.6  fmt 0%
[76] A="Reduction in malaria incidence for untreated population in Cisse et al. 2016" [note]
    B:E  entered values: B=0.26, C=0.26, D=0.26, E=0.26  fmt 0%
[77] A="Unadjusted expected reduction in malaria cases in untreated population as a percentage of the reduction in the treated population" [note]
    B:E  =B76/B75   <- as written in B77  fmt 0%
        values: B=0.4333333333, C=0.4333333333, D=0.4333333333, E=0.4333333333
[78] A="Ratio of malaria deaths at all ages to malaria deaths in 3- to 59-month olds"
    B:E  =B51   <- as written in B78  fmt 0%
        values: B=1.779920111, C=2.190200158, D=3.209634471, E=1.770773011
[79] A="Malaria-attributable deaths averted in the untreated population per 1000 under-5's treated (before adjustments)"
    B:E  =B67*B77*(B78-1)   <- as written in B79  fmt 0.0
        values: B=1.084177373, C=1.178744088, D=1.277243807, E=0.3575084128
[80] A="Malaria-attributable deaths averted in untreated population (before adjustments)"
    B:E  =B16*B79/1000   <- as written in B80  fmt 0.0
        values: B=5.134843725, C=4.63828778, D=5.360589354, E=1.258075073
[81] A="Adjustment to account for higher proportion of people being covered in the trial than in targeted population" [note]
    B:E  entered values: B=0.31, C=0.31, D=0.31, E=0.31  fmt 0%
[82] A="Malaria-attributable deaths averted in untreated population (after adjustments)"
    B:E  =B80*B81   <- as written in B82  fmt #,##0.0
        values: B=1.591801555, C=1.437869212, D=1.6617827, E=0.3900032725
[83] A="Value assigned to averting the death of an individual 5 or older from malaria" [note]
    B:E  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A83,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B83  fmt 0
        values: B=83.1, C=83.1, D=83.1, E=83.1
[85] A="Total units of value from mortality reduction among untargeted population" [note]
    B:E  =B82*B83   <- as written in B85  fmt #,##0
        values: B=132.2787092, C=119.4869315, D=138.0941423, E=32.40927195
[87] A="Total mortality reduction"
[88] A="Malaria-attributable deaths averted in treated and untreated populations"
    B:E  =B82+B68   <- as written in B88  fmt #,##0.0
        values: B=16.78520304, C=10.43109691, D=7.260261081, E=4.156676635
[90] A="Long-term income increases for children currently aged 14 and under"
[92] A="Malaria prevalence (Age 1-4)" [note]
    B:E  =B54   <- as written in B92  fmt 0%
        values: B=0.3715613, C=0.2347392, D=0.3268046, E=0.1017786
[93] A="Malaria prevalence (Age 5-14)" [note]
    B:E  =B57   <- as written in B93  fmt 0%
        values: B=0.3699727, C=0.2311447, D=0.3251722, E=0.1016184
[94] A="Percentage point reduction in malaria prevalence in treated population after adherence and coverage adjustments (Age <5)" [note]
    B:E  =B92*B66*(B22/B25)   <- as written in B94  fmt 0%
        values: B=0.310427732, C=0.1961171884, D=0.2730349226, E=0.08503280606
[95] A="Percentage point reduction in malaria prevalence in untreated population after adherence and coverage adjustments (Age 5-14)" [note]
    B:E  =B93*((B22/B25)*B77*B81)*B64   <- as written in B95  fmt 0%
        values: B=0.02906575099, C=0.01815916227, D=0.02554613947, E=0.007983332583
[96] A="Population in country age 1-4" [note]
    B:E  entered values: B=3159819.734, C=26401071.4, D=887125.4327, E=2593740.178  fmt #,##0
[97] A="Population in country age 5-14" [note]
    B:E  entered values: B=6348445.622, C=60226436.53, D=2032780.787, E=4977421.002  fmt #,##0
[98] A="Size of untreated population (5-14 year-olds exposed to spillovers)"
    B:E  =(B97/B96)*B16   <- as written in B98  fmt #,##0
        values: B=9515.508217, C=8976.432704, D=9617.102639, E=6753.022517
[99] A="Reduction in the number of people infected with malaria at a single point of time (Age<5)"
    B:E  =B94*B16   <- as written in B99  fmt #,##0
        values: B=1470.237188, C=771.7094558, D=1145.926949, E=299.2311505
[100] A="Reduction in the number of people infected with malaria at a single point of time (Age 5-14)"
    B:E  =B95*B98   <- as written in B100  fmt #,##0
        values: B=276.5753924, C=163.0044981, D=245.6798453, E=53.9116247
[102] A="Increase in income from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B:E  entered values: B=0.023, C=0.023, D=0.023, E=0.023  fmt 0.00%
[103] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B:E  entered values: B=0.52, C=0.52, D=0.52, E=0.52  fmt 0%
[104] A="Increase in ln(income) from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:E  =(ln(1+B102)-ln(1))*B103   <- as written in B104  fmt 0.000
        values: B=0.01182453322, C=0.01182453322, D=0.01182453322, E=0.01182453322
[105] A="Average number of years between program implementation and the beginning of long-term benefits" [note]
    B:E  entered values: B=10, C=10, D=10, E=10  fmt #,##0
[106] A="Discount rate"
    B:E  =index('Moral weights and discount rate'!$1:$39,match("Overall discount rate",'Moral weights and discount rate'!$A:$A,0), match("Active",'Moral weights and discount rate'!$1:$1,0))   <- as written in B106  fmt 0.0%
        values: B=0.04, C=0.04, D=0.04, E=0.04
[107] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B:E  =B104/(1+B106)^B105   <- as written in B107  fmt #,##0.0000
        values: B=0.007988230959, C=0.007988230959, D=0.007988230959, E=0.007988230959
[108] A="Duration of long term benefits of SMC (in years)"
    B:E  ='Deworm the World'!$B$19   <- as written in B108  fmt #,##0
        values: B=40, C=40, D=40, E=40
[109] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14 (in terms of increases in ln(income))"
    B:E  =pv(B106,B108,-B107,,1)   <- as written in B109  fmt #,##0.00
        values: B=0.1644336191, C=0.1644336191, D=0.1644336191, E=0.1644336191
[110] A="Multiplier for resource sharing within households" [note]
    B:E  ='Deworm the World'!$B$23   <- as written in B110  fmt #,##0
        values: B=2, C=2, D=2, E=2
[111] A="Present value of benefits from reducing point in time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:E  =B109*B110   <- as written in B111  fmt #,##0.00
        values: B=0.3288672381, C=0.3288672381, D=0.3288672381, E=0.3288672381
[112] A="Total units of increase in units of annual ln(income) for children currently under 5 — Present value"
    B:E  =B111*B99   <- as written in B112  fmt #,##0
        values: B=483.5128435, C=253.7899574, D=376.8578308, E=98.40732202
[113] A="Total units of increase in units of annual ln(income) for children currently aged 5-14 — Present value"
    B:E  =B111*B100   <- as written in B113  fmt #,##0
        values: B=90.95658544, C=53.60683908, D=80.79605221, E=17.72976712
[114] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:E  =index('Moral weights and discount rate'!$A$1:$ZW$39,match($A114,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZW1,0))   <- as written in B114  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041
[115] A="Total units of value from development benefits (before internal and external validity adjustments)"
    B:E  =B114*sum(B112:B113)   <- as written in B115  fmt 0
        values: B=828.7841962, C=443.4798339, D=660.2549874, E=167.5504026
[116] A="Units of value per treatment-year (before internal and external validity adjustments)"
    B:E  =B115/B16   <- as written in B116  fmt #,##0.00
        values: B=0.1749905392, C=0.1127030613, D=0.1573160222, E=0.0476129603
[117] A="Internal validity adjustment — SMC" [note]
    B:E  =B23   <- as written in B117  fmt 0%
        values: B=0.95, C=0.95, D=0.95, E=0.95
[118] A="External validity adjustment — SMC" [note]
    B:E  =B24   <- as written in B118  fmt 0%
        values: B=1, C=1, D=1, E=1
[120] A="Total units of value from development benefits (before accounting for leverage and funging)"
    B:E  =B115*B117*B118   <- as written in B120  fmt #,##0
        values: B=787.3449864, C=421.3058422, D=627.242238, E=159.1728824
[122] A="Initial results" [note]
[123] A="Initial cost per life saved estimate"
    B:E  =B14/B88   <- as written in B123  fmt "$"#,##0
        values: B=1638.791256, C=2695.143071, D=3807.515822, E=6596.421637
[124] A="Total units of value generated"
    B:E  =sum(B71,B85,B120)   <- as written in B124  fmt #,##0
        values: B=2695.732329, C=1592.101092, D=1419.798503, E=631.9062704
[125] A="Units of value generated per dollar spent"
    B:E  =B124/B14   <- as written in B125  fmt #,##0.00
        values: B=0.09800010249, C=0.05663160045, D=0.0513609158, E=0.02304613052
[127] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:E  =B125/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B127  fmt #,##0.0
        values: B=28.48971024, C=16.46343061, D=14.93118448, E=6.699764225
[129] A="Percent of total units of value generated from mortality reduction in treated populations (children aged 3- to 59-months)"
    B:E  =B71/B124   <- as written in B129  fmt 0%
        values: B=0.658859418, C=0.6603276159, D=0.4609542279, E=0.6968187161
[130] A="Percent of total units of value generated from mortality reduction in untreated populations"
    B:E  =B85/B124   <- as written in B130  fmt 0%
        values: B=0.04906967497, C=0.07504983955, D=0.09726319759, E=0.05128809993
[131] A="Percent of total units of value generated from development benefits"
    B:E  =B120/B124   <- as written in B131  fmt 0%
        values: B=0.292070907, C=0.2646225446, D=0.4417825745, E=0.251893184
[133] A="Downside adjustments — Malaria Consortium" [note]
[135] A="Risk of wastage"
[136] A="Double treatment" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[137] A="Ineffective goods" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[138] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[139] A="Total adjustment for risk of wastage"
    B:E  =SUM(B136:B138)   <- as written in B139  fmt 0%
        values: B=0, C=0, D=0, E=0
[141] A="Quality of monitoring and evaluation"
[142] A="Misappropriation without monitoring results" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[143] A="False monitoring results" [note]
    B:E  entered values: B=0.02, C=0.02, D=0.02, E=0.02  fmt 0%
[144] A="Total adjustment for quality of monitoring and evaluation"
    B:E  =sum(B141:B143)   <- as written in B144  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02
[146] A="Confidence in funds being used for intended purpose"
[147] A="Change of priorities" [note]
    B:E  entered values: B=0.02, C=0.02, D=0.02, E=0.02  fmt 0%
[148] A="Non-funding bottlenecks" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[149] A="Within-org fungibility" [note]
    B:E  entered values: B=0.05, C=0.05, D=0.05, E=0.05  fmt 0%
[150] A="Total adjustment for confidence in funds being used for intended purpose"
    B:E  =sum(B147:B149)   <- as written in B150  fmt 0%
        values: B=0.07, C=0.07, D=0.07, E=0.07
[152] A="Total downside adjustment factor"
    B:E  =1-sum(B139,B144,B150)   <- as written in B152  fmt 0%
        values: B=0.91, C=0.91, D=0.91, E=0.91
[154] A="Results after downside adjustments"
[155] A="Malaria-attributable deaths averted"
    B:E  =B88*B152   <- as written in B155  fmt #,##0
        values: B=15.27453477, C=9.492298192, D=6.606837584, E=3.782575738
[156] A="Cost per death averted, after downside adjustments"
    B:E  =B14/B155   <- as written in B156  fmt "$"#,##0
        values: B=1800.869512, C=2961.695682, D=4184.083321, E=7248.814986
[158] A="Total units of value generated"
    B:E  =sum(B71,B85,B120)*B152   <- as written in B158  fmt #,##0
        values: B=2453.11642, C=1448.811994, D=1292.016638, E=575.0347061
[159] A="Units of value generated per dollar spent"
    B:E  =B158/B14   <- as written in B159  fmt #,##0.000
        values: B=0.08918009327, C=0.05153475641, D=0.04673843338, E=0.02097197877
[160] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B:E  =B159/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B160  fmt #,##0.0
        values: B=25.92563632, C=14.98172186, D=13.58737787, E=6.096785445
[162] A="Adjustments for effects excluded from our core model — SMC"
[163] A="Effects included in our core model (above)"
[164]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="SMC",'Adjustments for excluded effect'!D:D="Included")   <- Google-only formula recovered from the export wrapper, as in A164; the stored result is all the export keeps
        values: A=Malaria child mortality
[165] A="Developmental effects"
[166] A="Malaria adult mortality"
[168] A="Adjustments for excluded effects"
[169]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="SMC",'Adjustments for excluded effect'!D:D="Excluded")   <- Google-only formula recovered from the export wrapper, as in A169; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Malaria morbidity
    B:E  =iferror(if(isblank($A169),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A169)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B169  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09
[170] A="Short-term anemia effects"
    B:E  =iferror(if(isblank($A170),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A170)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B170  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09
[171] A="Investment of income increases"
    B:E  =iferror(if(isblank($A171),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A171)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B171  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05
[172] A="Rebound effects / decreased immunity development"
    B:E  =iferror(if(isblank($A172),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A172)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B172  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04
[173] A="Drug resistance"
    B:E  =iferror(if(isblank($A173),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A173)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B173  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04
[174] A="Effect on fertility"
    B:E  =iferror(if(isblank($A174),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A174)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B174  fmt 0%
        values: B=Not specified, C=Not specified, D=Not specified, E=Not specified
[175] A="Treatment costs averted from prevention"
    B:E  =iferror(if(isblank($A175),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A175)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B175  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06
[176] A="Subnational adjustments"
    B:E  =iferror(if(isblank($A176),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A176)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B176  fmt 0%
        values: B=0.032, C=0.032, D=0.032, E=0.032
[177] A="Marginal funding goes to lower priority areas"
    B:E  entered values: B=-0.15, C=-0.1, D=-0.05, E=-0.1  fmt 0%
[178] A="Counterfactual mortality rates"
    B:E  =iferror(if(isblank($A178),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A178)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B178  fmt 0%
        values: B=-0.016, C=-0.016, D=-0.016, E=-0.016
[179] A="Serious adverse events due to side effects of treatment"
    B:E  =iferror(if(isblank($A179),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A179)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B179  fmt 0%
        values: B=-0.006, C=-0.006, D=-0.006, E=-0.006
[180] A="Failure to ingest first day of treatment of SMC"
    B:E  =iferror(if(isblank($A180),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A180)*('Adjustments for excluded effect'!$A:$A="SMC"),0))),"Not specified")   <- as written in B180  fmt 0%
        values: B=-0.035, C=-0.035, D=-0.035, E=-0.035
[181] A="Adjustment for impact relative to the counterfactual to be moving from 4 cycles to 5" [note]
    B:E  entered values: B=-0.03976744186, C=-0.06671838967, D=0, E=0  fmt 0%
[183] A="Total adjustment factor for excluded effects"
    B:E  =1+sum(B166:B182)   <- as written in B183  fmt 0%
        values: B=0.9952325581, C=1.01828161, D=1.135, E=1.085
[185] A="Results after adjustments for excluded effects"
[187] A="Total units of value generated, before accounting for leverage/funging" [note]
    B:E  =B158*B183   <- as written in B187  fmt #,##0
        values: B=2441.42133, C=1475.29861, D=1466.438884, E=623.9126561
[188] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:E  =B187/B14   <- as written in B188  fmt #,##0.000
        values: B=0.08875493236, C=0.05247689474, D=0.05304812188, E=0.02275459697
[190] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B:E  =B188/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B190  fmt #,##0.0
        values: B=25.80203736, C=15.25561186, D=15.42167389, E=6.615012208
[192] A="Leverage/Funging adjustment" [note]
[194] A="Cost per treatment breakdown:"
[195] A="Philanthropic actors" [note]
    B:E  =B15*B8   <- as written in B195  fmt "$"#,##0.00
        values: B=5.278531493, C=6.353336314, D=5.956638921, E=7.104274232
[196] A="Domestic government" [note]
    B:E  =B15*B9   <- as written in B196  fmt "$"#,##0.00
        values: B=0.5294248801, C=0.7911933148, D=0.6298690432, E=0.6874640479
[197] A="Total costs"
    B:E  =sum(B195:B196)   <- as written in B197  fmt "$"#,##0.00
        values: B=5.807956373, C=7.144529628, D=6.586507965, E=7.791738279
[198] A="CHECKSUM"
    B:E  =B197-B15   <- as written in B198  fmt #,##0.00
        values: B=0, C=0, D=2.634603646e-10, E=0
[200] A="Total expenditure attributable to different actors:"
[201] A="Philanthropic actors"
    B:E  =B13   <- as written in B201  fmt "$"#,##0
        values: B=25000, C=25000, D=25000, E=25000
[202] A="Domestic government"
    B:E  =B196/B195*B201   <- as written in B202  fmt "$"#,##0
        values: B=2507.443978, C=3113.298572, D=2643.558941, E=2419.191692
[203] A="Total expenditure"
    B:E  =sum(B201:B202)   <- as written in B203  fmt "$"#,##0
        values: B=27507.44398, C=28113.29857, D=27643.55894, E=27419.19169
[205] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[206] A="Domestic government"
    B:E  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$33   <- as written in B206  fmt 0.00000
        values: B=0.004962190749, C=0.004962190749, D=0.004962190749, E=0.004962190749
[207] A="The Global Fund"
    B:E  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$35   <- as written in B207  fmt 0.00000
        values: B=0.02013223638, C=0.02013223638, D=0.02013223638, E=0.02013223638
[209] A="Probability of scenarios in absence of philanthropic funding"
[210] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:E  entered values: B=0, C=0.05, D=0, E=0  fmt 0%
[211] A="Scenario 2: Global Fund and/or PMI would replace Malaria Consortium's costs" [note]
    B:E  entered values: B=0.6, C=0.55, D=0.7, E=0.55  fmt 0%
[212] A="Scenario 3: Government financial costs would stay the same" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[213] A="Scenario 4: Distributions would go unfunded" [note]
    B:E  =1-sum(B210:B212)   <- as written in B213  fmt 0%
        values: B=0.4, C=0.4, D=0.3, E=0.45
[215] A="Expected change in amount of funding spent on SMC by non-philanthropic actors in absence of philanthropic funding"
[216] A="Scenario 1: Government costs would replace philanthropic costs"
    B:E  =B201   <- as written in B216  fmt "$"#,##0
        values: B=25000, C=25000, D=25000, E=25000
[217] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B:E  =B201   <- as written in B217  fmt "$"#,##0
        values: B=25000, C=25000, D=25000, E=25000
[218] A="Scenario 3: Government financial costs would stay the same"
    B:E  entered values: B=0, C=0, D=0, E=0  fmt "$"#,##0
[219] A="Scenario 4: Distributions would go unfunded"
    B:E  =-B202   <- as written in B219  fmt "$"#,##0
        values: B=-2507.443978, C=-3113.298572, D=-2643.558941, E=-2419.191692
[222] A="Units of value generated by changes in amount of funding spent on SMC by other actors in absence of philanthropic spending"
[223] A="Scenario 1: Government costs would replace philanthropic costs"
    B:E  =B216*B$188   <- as written in B223  fmt #,##0
        values: B=2218.873309, C=1311.922369, D=1326.203047, E=568.8649242
[224] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B:E  =B217*B$188   <- as written in B224  fmt #,##0
        values: B=2218.873309, C=1311.922369, D=1326.203047, E=568.8649242
[225] A="Scenario 3: Government financial costs would stay the same"
    B:E  =B218*B$188   <- as written in B225  fmt #,##0
        values: B=0, C=0, D=0, E=0
[226] A="Scenario 4: Distributions would go unfunded"
    B:E  =B219*B$188   <- as written in B226  fmt #,##0
        values: B=-222.5480206, C=-163.3762414, D=-140.2358369, E=-55.04773193
[228] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[229] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =-B216*B$206   <- as written in B229  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-124.0547687
    C:E  =-C216*C206   <- as written in C229  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-124.0547687, D=-124.0547687, E=-124.0547687
[230] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B:E  =-B217*B$207   <- as written in B230  fmt #,##0
        values: B=-503.3059095, C=-503.3059095, D=-503.3059095, E=-503.3059095
[231] A="Scenario 3: Government financial costs would stay the same"
    B:E  =-B218*B$206   <- as written in B231  fmt #,##0
        values: B=0, C=0, D=0, E=0
[232] A="Scenario 4: Distributions would go unfunded"
    B:E  =-B219*B$206   <- as written in B232  fmt #,##0
        values: B=12.44241531, C=15.44878137, D=13.11784372, E=12.00449063
[234] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[235] A="Scenario 1: Government costs would replace philanthropic costs"
    B:E  =B223+B229   <- as written in B235  fmt #,##0
        values: B=2094.81854, C=1187.8676, D=1202.148278, E=444.8101555
[236] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B:E  =B224+B230   <- as written in B236  fmt #,##0
        values: B=1715.5674, C=808.6164591, D=822.8971376, E=65.5590147
[237] A="Scenario 3: Government financial costs would stay the same"
    B:E  =B225+B231   <- as written in B237  fmt #,##0
        values: B=0, C=0, D=0, E=0
[238] A="Scenario 4: Distributions would go unfunded"
    B:E  =B226+B232   <- as written in B238  fmt #,##0
        values: B=-210.1056053, C=-147.9274601, D=-127.1179932, E=-43.0432413
[240] A="Net units of value created by philanthropic spending"
[241] A="Scenario 1: Government costs would replace philanthropic costs"
    B:E  =(B$187*B$8)-B235   <- as written in B241  fmt #,##0
        values: B=124.0547687, C=124.0547687, D=124.0547687, E=124.0547687
[242] A="Scenario 2: Global Fund and/or PMI costs would replace Malaria Consortium costs"
    B:E  =(B$187*B$8)-B236   <- as written in B242  fmt #,##0
        values: B=503.3059095, C=503.3059095, D=503.3059095, E=503.3059095
[243] A="Scenario 3: Government financial costs would stay the same"
    B:E  =(B$187*B$8)-B237   <- as written in B243  fmt #,##0
        values: B=2218.873309, C=1311.922369, D=1326.203047, E=568.8649242
[244] A="Scenario 4: Distributions would go unfunded"
    B:E  =(B$187*B$8)-B238   <- as written in B244  fmt #,##0
        values: B=2428.978914, C=1459.849829, D=1453.32104, E=611.9081655
[245] A="Overall"
    B:E  =SUMPRODUCT(B241:B244,B210:B213)   <- as written in B245  fmt #,##0
        values: B=1273.575111, C=866.9609201, D=788.3104487, E=552.1769247
[248] A="Results after leverage / funging adjustment"
[250] A="Total units of value generated, after accounting for leverage/funging"
    B:E  =B245   <- as written in B250  fmt #,##0
        values: B=1273.575111, C=866.9609201, D=788.3104487, E=552.1769247
[251] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:E  =B250/B201   <- as written in B251  fmt 0.00
        values: B=0.05094300446, C=0.03467843681, D=0.03153241795, E=0.02208707699
[253] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B:E  =B251/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B253  fmt #,##0.0
        values: B=14.80969304, C=10.08140391, D=9.166821542, E=6.42095679
[254] A="% change in cost-effectiveness from leverage and funging"
    B:E  =(B253-B190)/B190   <- as written in B254  fmt 0%
        values: B=-0.4260262151, C=-0.3391675141, D=-0.4055884199, E=-0.0293356099
[256] A="Cost per life saved estimates"
[257] A="Number of deaths averted, after downside adjustments"
    B:E  =B155   <- as written in B257  fmt #,##0
        values: B=15.27453477, C=9.492298192, D=6.606837584, E=3.782575738
[258] A="Adjustments for excluded effects that impact cost per life saved"
    B:E  =sum(arrayformula(SUMIF($A$169:$A$180,filter('Adjustments for excluded effect'!$C$51:$C$66,'Adjustments for excluded effect'!$N$51:$N$66="Yes"),B169:B180)))   <- Google-only formula recovered from the export wrapper, as in B258; the stored result is all the export keeps  fmt 0%
        values: B=-0.214, C=-0.164, D=-0.114, E=-0.164
[259] A="Funging adjustment"
    B:E  =if(B254<0,B254,0)   <- as written in B259  fmt 0%
        values: B=-0.4260262151, C=-0.3391675141, D=-0.4055884199, E=-0.0293356099
[260] A="Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments"
    B:E  =B14/(B257*(1+B258)*(1+B259))   <- as written in B260  fmt "$"#,##0
        values: B=3991.789601, C=5360.962514, D=7944.733633, E=8932.88289
```
