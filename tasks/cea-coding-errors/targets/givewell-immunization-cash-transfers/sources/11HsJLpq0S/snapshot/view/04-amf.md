# AMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Long-lasting insecticide-treated net (LLIN) distributions - Against Malaria Foundation (AMF)" | B="DRC" | C="Guinea" | D="Togo" | E="Uganda" | F="Nigeria (PMI states)"
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index('Cost-effectiveness by funding g'!$A$2:$P$23,match("AMF"&B1,'Cost-effectiveness by funding g'!$B$2:$B$23&'Cost-effectiveness by funding g'!$E$2:$E$23,0),match("Total",'Cost-effectiveness by funding g'!$A$2:$P$2,0))/sumif('Cost-effectiveness by funding g'!$B$4:$B$23,"AMF",'Cost-effectiveness by funding g'!$M$4:$M$23)   <- as written in B7  fmt 0%
        values: B=1
    C:F  entered values: C=0, D=0, E=0, F=0  fmt 0%
[8] A="Percentage of total costs covered by AMF" [note]
    B:F  entered values: B=0.4633664367, C=0.52318548, D=0.4937973342, E=0.5375104793, F=0.5059746558  fmt 0%
[9] A="Percentage of total costs covered by other philanthropic actors" [note]
    B:F  entered values: B=0.03087727543, C=0, D=0, E=0, F=0  fmt 0%
[11] A="Number of people covered"
[13] A="Donation to AMF (arbitrary size)" [note]
    B:F  =if(100000*B7<>0,100000*B7,0.01)   <- as written in B13  fmt "$"#,##0
        values: B=100000, C=0.01, D=0.01, E=0.01, F=0.01
[14] A="Total spending by all contributors" [note]
    B:F  =B13/B8   <- as written in B14  fmt "$"#,##0
        values: B=215811.9192, C=0.01911368029, D=0.02025122314, E=0.01860428845, F=0.01976383577
[15] A="Cost per long-lasting insecticide-treated net (LLIN)" [note]
    B:F  entered values: B=5.540286842, C=4.497279902, D=4.858036491, E=4.292797675, F=5.352211143  fmt "$"#,##0.00
[16] A="Number of people covered with each net" [note]
    B:F  entered values: B=1.8, C=1.8, D=1.8, E=1.8, F=1.8  fmt #,##0.0
[17] A="Cost per person covered"
    B:F  =B15/B16   <- as written in B17  fmt "$"#,##0.00
        values: B=3.077937134, C=2.498488834, D=2.698909161, E=2.384887597, F=2.973450635
[18] A="Total number of people covered"
    B:F  =B14/B17   <- as written in B18  fmt #,##0
        values: B=70115.76579, C=0.007650096343, D=0.007503484528, E=0.007800907878, F=0.006646767743
[19] A="Of all people covered, percentage who reside in each country"
    B:F  =B18/sum($B$18:$F$18)   <- as written in B19  fmt 0%
        values: B=0.9999995778, C=1.091066043e-07, D=1.070156088e-07, E=1.112574968e-07, F=9.479700981e-08
[21] A="Age distribution of net coverage"
[23] A="Percent of population under 5 years old (used for mortality effects and development effects)" [note]
    B  =13629465.1519444/87670443.7766788   <- as written in B23  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.1554624862
    C  =2143394.87689442/12643148.9336671   <- as written in C23  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.1695301454
    D  =1114855.20710404/7921526.58517355   <- as written in D23  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.1407374191
    E  =7089749.81596238/41117856.2413241   <- as written in E23  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.172425084
    F  =33521637.830718/214823785.7115   <- as written in F23  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.1560424872
[24] A="Percent of population ages 5-9" [note]
    B  =12763832.6557654/87670443.7766788   <- as written in B24  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.1455887766
    C  =1933404.91137462/12643148.9336671   <- as written in C24  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.1529211529
    D  =1074824.79732476/7921526.58517355   <- as written in D24  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.1356840485
    E  =6314355.69254718/41117856.2413241   <- as written in E24  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.1535672399
    F  =31315804.4739165/214823785.7115   <- as written in F24  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.1457743814
[25] A="Percent of population ages 10-14" [note]
    B  =11301847.5012717/87670443.7766788   <- as written in B25  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.1289128584
    C  =1636389.58910505/12643148.9336671   <- as written in C25  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.1294289577
    D  =957955.990123928/7921526.58517355   <- as written in D25  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.1209307297
    E  =5673366.42359162/41117856.2413241   <- as written in E25  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.1379781667
    F  =28910632.0515107/214823785.7115   <- as written in F25  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.1345783567
[26] A="Percent of population ages 5-14 (used for development effects only)" [note]
    B  =24065680.1570372/87670443.7766788   <- as written in B26  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.274501635
    C  =3569794.50047968/12643148.9336671   <- as written in C26  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.2823501107
    D  =2032780.78744869/7921526.58517355   <- as written in D26  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.2566147782
    E  =11987722.1161388/41117856.2413241   <- as written in E26  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.2915454066
    F  =60226436.5254272/214823785.7115   <- as written in F26  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.2803527381
[28] A="Children under 5 covered"
    B:F  =B18*B23   <- as written in B28  fmt #,##0
        values: B=10900.37127, C=0.001296921945, D=0.001056021047, E=0.001345072196, F=0.00103717817
[29] A="Children 5-14 covered"
    B:F  =B18*B26   <- as written in B29  fmt #,##0
        values: B=19246.89235, C=0.002160005549, D=0.001925505018, E=0.002274318859, F=0.001863439536
[30] A="Equivalent coverage-years for an LLIN over a 36-month distribution" [note]
    B  =2.11*(1-0.173704447529312)   <- as written in B30  fmt 0.00
        values: B=1.743483616
    C:F  entered values: C=2.11, D=2.11, E=2.11, F=2.11
[32] A="Person-years of coverage for under 5s"
    B:F  =B28*B30   <- as written in B32  fmt #,##0
        values: B=19004.61871, C=0.002736505305, D=0.002228204409, E=0.002838102334, F=0.00218844594
[33] A="Person-years of coverage for ages 5-14"
    B:F  =B29*B30   <- as written in B33  fmt #,##0
        values: B=33556.64146, C=0.004557611708, D=0.004062815588, E=0.004798812793, F=0.003931857421
[34] A="Person-years of coverage for under 15s"
    B:F  =B33+B32   <- as written in B34  fmt #,##0
        values: B=52561.26017, C=0.007294117013, D=0.006291019997, E=0.007636915127, F=0.006120303361
[36] A="Mortality reduction in children under 5"
[38] A="Relative risk of death averted per protected 1-59 month-old child (summary effect from Pryce et al. 2018 meta-analysis)" [note]
    B:F  entered values: B=0.17, C=0.17, D=0.17, E=0.17, F=0.17  fmt #,##0.00
[40] A="Adjustment for counterfactual mortality if AMF distributions ceased"
[41] A="Baseline 1-59 month-old all-cause mortality in AMF countries before mass distribution of nets (per 1,000 child-years, GBD 2004)" [note]
    B:F  entered values: B=24.27862218, C=26.20755637, D=17.74836288, E=19.95944755, F=30.34367596  fmt 0.0
[42] A="1-59 month-old all-cause mortality in AMF countries (per 1,000 child-years, GBD 2019)" [note]
    B:F  entered values: B=7.741741232, C=14.60053821, D=8.279774515, E=7.305017922, F=15.04721908  fmt 0.0
[43] A="Mortality in AMF contexts today relative to pre-nets baseline"
    B:F  =B42/B41   <- as written in B43  fmt 0%
        values: B=0.3188706993, C=0.5571117736, D=0.4665091971, E=0.3659929918, F=0.4958930849
[44] A="Portion of mortality difference attributed to nets" [note]
    B:F  entered values: B=0.25, C=0.25, D=0.25, E=0.25, F=0.25  fmt 0%
[45] A="Counterfactual mortality in AMF contexts with no bednet distribution (per 1,000 child-years)" [note]
    B:F  =B42+B41*(1-B43)*B44   <- as written in B45  fmt #,##0.0
        values: B=11.87596147, C=17.50229275, D=10.64692161, E=10.46862533, F=18.8713333
[47] A="Pre-existing net adjustment"
[48] A="Adjustment for net coverage years lost due to residual nets from previous distributions" [note]
    B:F  entered values: B=0.97, C=0.97, D=0.97, E=0.97, F=0.98  fmt 0%
[50] A="Other adjustments"
[51] A="Net use adjustment" [note]
    B:F  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9  fmt 0%
[52] A="Internal validity adjustment — Nets" [note]
    B:F  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95  fmt 0%
[53] A="External validity adjustment — Nets" [note]
    B:F  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95  fmt 0%
[54] A="Proportion of mortality attributed to malaria in areas AMF works vs. the contexts of trials in the Cochrane Pryce et al. 2018 meta-analysis" [note]
    B:F  entered values: B=1.800492625, C=1.24496224, D=1.011658619, E=1.528406839, F=0.9499073452  fmt 0%
[55] A="Efficacy reduction due to insecticide resistance" [note]
    B:F  entered values: B=0.05170825737, C=0.3164877288, D=0.2791928529, E=0.2482803052, F=0.01466377341  fmt 0%
[57] A="Deaths averted per 1,000 person-years of coverage for under 5s"
    B:F  =B38*B45*B48*B51*B52*B53*B54*(1-B55)   <- as written in B57  fmt 0.00
        values: B=2.715891846, C=1.994838836, D=1.03989024, E=1.610997749, F=2.390193154
[59] A="Total number of under-5 deaths averted"
    B:F  =(B32/1000)*B57   <- as written in B59  fmt #,##0
        values: B=51.614489, C=5.458887057e-06, D=2.317088018e-06, E=4.57217647e-06, F=5.230808504e-06
[61] A="Comparable valuation"
[62] A="Value assigned to averting the death of an individual under 5 from malaria"
    B:F  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A62,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B62  fmt #,##0
        values: B=116.9, C=116.9, D=116.9, E=116.9, F=116.9
[63] A="Total units of value from under-5 deaths averted (before accounting for leverage and funging)"
    B:F  =B59*B62   <- as written in B63  fmt #,##0
        values: B=6033.733764, C=0.0006381438969, D=0.0002708675893, E=0.0005344874294, F=0.0006114815141
[65] A="Mortality reduction in individuals 5+ years old"
[67] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
[68] A="Number of malaria deaths per year (GBD 2019)" [note]
    B:F  entered values: B=57160.15, C=11336.5, D=5436.19, E=22586.59, F=191106.09  fmt #,##0
[69] A="Number of under-5 malaria deaths per year (GBD 2019)" [note]
    B:F  entered values: B=44077.95, C=8181.1, D=1880.41, E=17385.77, F=95636.13  fmt #,##0
[70] A="Number of age 5+ malaria deaths per year"
    B:F  =B68-B69   <- as written in B70  fmt #,##0
        values: B=13082.2, C=3155.4, D=3555.78, E=5200.82, F=95469.96
[71] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
    B:F  =B70/B69   <- as written in B71  fmt 0%
        values: B=0.2967969245, C=0.3856938553, D=1.89095995, E=0.2991423446, F=0.9982624767
[72] A="Relative efficacy of LLINs for reducing mortality of individuals age 5+" [note]
    B:F  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8  fmt 0%
[74] A="Total number of age 5+ deaths averted"
    B:F  =B59*B71*B72   <- as written in B74  fmt #,##0
        values: B=12.25521728, C=1.684367356e-06, D=3.505216514e-06, E=1.094185271e-06, F=4.177375882e-06
[76] A="Comparable valuation"
[77] A="Value assigned to averting the death of an individual 5 or older from malaria"
    B:F  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A77,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B77  fmt #,##0
        values: B=83.1, C=83.1, D=83.1, E=83.1, F=83.1
[78] A="Total units of value from age 5+ deaths averted (before accounting for leverage and funging)"
    B:F  =B77*B74   <- as written in B78  fmt #,##0
        values: B=1018.408556, C=0.0001399709273, D=0.0002912834923, E=9.092679605e-05, F=0.0003471399358
[80] A="Overall mortality reduction"
[82] A="Total deaths averted"
    B:F  =B74+B59   <- as written in B82  fmt #,##0
        values: B=63.86970627, C=7.143254412e-06, D=5.822304532e-06, E=5.666361742e-06, F=9.408184385e-06
[84] A="Reduction in malaria prevalence (used for estimating income increases)"
[86] A="Relative reduction in malaria prevalence"
[87] A="Reduction in malaria incidence for children under 5 (from Pryce et al. 2018 meta-analysis)" [note]
    B:F  entered values: B=0.45, C=0.45, D=0.45, E=0.45, F=0.45  fmt 0%
[88] A="Expected reduction in malaria prevalence in current day distributions" [note]
    B:F  =B87*B51*B52*B53*B54*(1-B55)*B48   <- as written in B88  fmt 0%
        values: B=0.6053510272, C=0.301700801, D=0.2585395796, E=0.4073510773, F=0.3352694682
[90] A="Baseline malaria prevalence"
[91] A="Malaria prevalence in AMF context (Age <5) (GBD 2019)" [note]
    B  =28309.33/100000   <- as written in B91  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.2830933
    C  =33757.61/100000   <- as written in C91  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3375761
    D  =30426.94/100000   <- as written in D91  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3042694
    E  =38599.14/100000   <- as written in E91  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.3859914
    F  =21795.84/100000   <- as written in F91  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.2179584
[92] A="Malaria prevalence in AMF context (Age 5-9) (GBD 2019)" [note]
    B  =31278.98/100000   <- as written in B92  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3127898
    C  =37364.59/100000   <- as written in C92  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3736459
    D  =33589.94/100000   <- as written in D92  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3358994
    E  =42709.18/100000   <- as written in E92  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.4270918
    F  =23955.54/100000   <- as written in F92  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.2395554
[93] A="Malaria prevalence in AMF context (Age 10-14) (GBD 2019)" [note]
    B  =29161.94/100000   <- as written in B93  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.2916194
    C  =34825.88/100000   <- as written in C93  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3482588
    D  =31313.64/100000   <- as written in D93  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3131364
    E  =39785.54/100000   <- as written in E93  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.3978554
    F  =22203.43/100000   <- as written in F93  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.2220343
[94] A="Malaria prevalence in AMF context (Age 5-14) (GBD 2019)" [note]
    B  =30284.77/100000   <- as written in B94  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3028477
    C  =36200.85/100000   <- as written in C94  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3620085
    D  =32517.22/100000   <- as written in D94  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.3251722
    E  =41325.53/100000   <- as written in E94  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.4132553
    F  =23114.47/100000   <- as written in F94  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.2311447
[95] A="Expected increase in malaria prevalence in the absence of an LLIN distribution" [note]
    B:F  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2  fmt 0%
[96] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Age <5)"
    B:F  =B91*(1+B95)   <- as written in B96  fmt 0%
        values: B=0.33971196, C=0.40509132, D=0.36512328, E=0.46318968, F=0.26155008
[97] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Ages 5-14)"
    B:F  =B94*(1+B95)   <- as written in B97  fmt 0%
        values: B=0.36341724, C=0.4344102, D=0.39020664, E=0.49590636, F=0.27737364
[99] A="Absolute reduction in malaria prevalence"
[100] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age <5)"
    B:F  =B88*B96   <- as written in B100  fmt 0%
        values: B=0.2056449839, C=0.1222163757, D=0.0943988193, E=0.1886808151, F=0.08768975623
[101] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age 5-14)"
    B:F  =B88*B97   <- as written in B101  fmt 0%
        values: B=0.2199949995, C=0.1310619053, D=0.1008838606, E=0.20200799, F=0.09299491278
[103] A="Long-term income increases for children currently aged 14 and under"
[105] A="Prevalence reduction"
[106] A="Reduction in the number of people infected with malaria at a single point of time (Age<5)" [note]
    B:F  =B32*B100   <- as written in B106  fmt #,##0
        values: B=3908.20451, C=0.0003344457605, D=0.0002103398654, E=0.0005354954618, F=0.000191904291
[107] A="Reduction in the number of people infected with malaria at a single point of time (Age 5-14)" [note]
    B:F  =B33*B101   <- as written in B107  fmt #,##0
        values: B=7382.293323, C=0.0005973292742, D=0.0004098725216, E=0.0009693985266, F=0.0003656427379
[109] A="Increase in income from prevalence reduction"
[110] A="Increase in income from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B:F  entered values: B=0.023, C=0.023, D=0.023, E=0.023, F=0.023  fmt 0.00%
[111] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B:F  entered values: B=0.52, C=0.52, D=0.52, E=0.52, F=0.52  fmt 0%
[112] A="Adjusted increase in ln(income) from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:F  =(ln(1+B110)-ln(1))*B111   <- as written in B112  fmt 0.000
        values: B=0.01182453322, C=0.01182453322, D=0.01182453322, E=0.01182453322, F=0.01182453322
[114] A="Duration of long term benefits"
[115] A="Average number of years between nets being distributed and the beginning of long term benefits" [note]
    B:F  entered values: B=10, C=10, D=10, E=10, F=10  fmt 0
[116] A="Discount rate"
    B:F  =index('Moral weights and discount rate'!$1:$39,match("Overall discount rate",'Moral weights and discount rate'!$A:$A,0), match("Active",'Moral weights and discount rate'!$1:$1,0))   <- as written in B116  fmt 0.0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04
[117] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B:F  =B112/(1+B116)^B115   <- as written in B117  fmt 0.000
        values: B=0.007988230959, C=0.007988230959, D=0.007988230959, E=0.007988230959, F=0.007988230959
[118] A="Duration of long term benefits of AMF (in years)" [note]
    B:F  entered values: B=40, C=40, D=40, E=40, F=40  fmt 0
[119] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14"
    B:F  =pv(B116,B118,-B117,,1)   <- as written in B119  fmt #,##0.00
        values: B=0.1644336191, C=0.1644336191, D=0.1644336191, E=0.1644336191, F=0.1644336191
[120] A="Multiplier for resource sharing within households" [note]
    B:F  entered values: B=2, C=2, D=2, E=2, F=2  fmt #,##0
[122] A="Present value of benefits from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B:F  =B120*B119   <- as written in B122  fmt #,##0.00
        values: B=0.3288672381, C=0.3288672381, D=0.3288672381, E=0.3288672381, F=0.3288672381
[124] A="Total units of increase in units of annual ln(income) (Age<5) — Present value"
    B:F  =B106*B122   <- as written in B124  fmt #,##0
        values: B=1285.280423, C=0.0001099882536, D=6.917389059e-05, E=0.0001761069136, F=6.311103416e-05
[125] A="Total units of increase in units of annual ln(income) (Ages 5-14) — Present value"
    B:F  =B107*B122   <- as written in B125  fmt #,##0
        values: B=2427.794416, C=0.0001964420287, D=0.0001347936442, E=0.0003188034161, F=0.0001202479174
[127] A="Comparable valuation"
[128] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:F  =index('Moral weights and discount rate'!$A$1:$ZW$39,match($A128,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZW1,0))   <- as written in B128  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041
[129] A="Total units of value from development benefits generated, before accounting for leverage and funging"
    B:F  =B128*sum(B124:B125)   <- as written in B129  fmt #,##0
        values: B=5356.834658, C=0.0004420854485, D=0.0002942629509, E=0.0007140046783, F=0.0002645310501
[131] A="Initial results"
[133] A="Initial cost per death averted estimate"
    B:F  =B14/(B59+B74)   <- as written in B133  fmt "$"#,##0
        values: B=3378.940218, C=2675.766421, D=3478.214344, E=3283.2864, F=2100.706678
[135] A="Total units of value generated"
    B:F  =sum(B63,B78,B129)   <- as written in B135  fmt #,##0
        values: B=12408.97698, C=0.001220200273, D=0.0008564140325, E=0.001339418904, F=0.0012231525
[136] A="Units of value generated per dollar spent"
    B:F  =B135/B14   <- as written in B136  fmt #,##0.00
        values: B=0.05749903444, C=0.06383910654, D=0.04228949663, E=0.07199516969, F=0.06188841651
[138] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:F  =B136/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B138  fmt #,##0.0
        values: B=16.71560324, C=18.5587321, D=12.29402291, E=20.92978957, F=17.991645
[140] A="Percent of total units of value generated from mortality reduction in children under 5"
    B:F  =B63/B$135   <- as written in B140  fmt 0%
        values: B=0.4862394196, C=0.5229829161, D=0.3162811199, E=0.3990442631, F=0.4999225478
[141] A="Percent of total units of value generated from mortality reduction in individuals older than 5"
    B:F  =B78/B$135   <- as written in B141  fmt 0%
        values: B=0.08207030745, C=0.1147114375, D=0.3401199435, E=0.06788525666, F=0.2838075676
[142] A="Percent of total units of value generated from development benefits"
    B:F  =B129/B$135   <- as written in B142  fmt 0%
        values: B=0.4316902729, C=0.3623056464, D=0.3435989366, E=0.5330704803, F=0.2162698847
[144] A="Downside adjustments — AMF" [note]
[146] A="Risk of wastage"
[147] A="Double treatment" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[148] A="Ineffective goods" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[149] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:F  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05  fmt 0%
[150] A="Total adjustment for risk of wastage"
    B:F  =SUM(B147:B149)   <- as written in B150  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05
[152] A="Quality of monitoring and evaluation"
[153] A="Misappropriation without monitoring results" [note]
    B:F  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02  fmt 0%
[154] A="False monitoring results" [note]
    B:F  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02  fmt 0%
[155] A="Total adjustment for quality of monitoring and evaluation"
    B:F  =sum(B152:B154)   <- as written in B155  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04
[157] A="Confidence in funds being used for intended purpose"
[158] A="Change of priorities" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[159] A="Non-funding bottlenecks" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[160] A="Within-org fungibility" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[161] A="Total adjustment for confidence in funds being used for intended purpose"
    B:F  =sum(B158:B160)   <- as written in B161  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0
[163] A="Total downside adjustment factor"
    B:F  =1-sum(B150,B155,B161)   <- as written in B163  fmt 0%
        values: B=0.91, C=0.91, D=0.91, E=0.91, F=0.91
[165] A="Results after downside adjustments"
[167] A="Number of deaths averted"
    B:F  =B82*B163   <- as written in B167  fmt #,##0
        values: B=58.12143271, C=6.500361515e-06, D=5.298297124e-06, E=5.156389185e-06, F=8.561447791e-06
[168] A="Cost per life saved, after downside adjustments"
    B:F  =B14/B167   <- as written in B168  fmt "$"#,##0
        values: B=3713.121119, C=2940.402661, D=3822.213564, E=3608.007034, F=2308.468877
[170] A="Total units of value generated, after downside adjustments"
    B:F  =B135*B163   <- as written in B170  fmt #,##0
        values: B=11292.16905, C=0.001110382248, D=0.0007793367696, E=0.001218871202, F=0.001113068775
[171] A="Units of value generated per dollar spent, after downside adjustments"
    B:F  =B170/B14   <- as written in B171  fmt #,##0.00
        values: B=0.05232412134, C=0.05809358695, D=0.03848344193, E=0.06551560442, F=0.05631845903
[172] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B:F  =B171/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B172  fmt #,##0.0
        values: B=15.21119895, C=16.88844621, D=11.18756085, E=19.04610851, F=16.37239695
[174] A="Adjustments for effects excluded from our core model — AMF" [note]
[175] A="Effects included in our core model (above)"
[176]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="AMF",'Adjustments for excluded effect'!D:D="Included")   <- Google-only formula recovered from the export wrapper, as in A176; the stored result is all the export keeps
        values: A=Malaria child mortality
[177] A="Malaria adult mortality"
[178] A="Developmental effects"
[180] A="Adjustments for excluded effects"
[181]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="AMF",'Adjustments for excluded effect'!D:D="Excluded")   <- Google-only formula recovered from the export wrapper, as in A181; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Malaria morbidity
    B:F  =iferror(if(isblank($A181),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A181)*('Adjustments for excluded effect'!$A:$A="AMF"),0))),"Not specified")   <- as written in B181  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09
[182] A="Short-term anemia effects"
    B:F  =iferror(if(isblank($A182),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A182)*('Adjustments for excluded effect'!$A:$A="AMF"),0))),"Not specified")   <- as written in B182  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09
[183] A="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)"
    B:F  =iferror(if(isblank($A183),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A183)*('Adjustments for excluded effect'!$A:$A="AMF"),0))),"Not specified")   <- as written in B183  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02
[184] A="Prevention of stillbirths"
    B:F  =iferror(if(isblank($A184),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A184)*('Adjustments for excluded effect'!$A:$A="AMF"),0))),"Not specified")   <- as written in B184  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09
[185] A="Investment of income increases"
    B:F  =iferror(if(isblank($A185),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A185)*('Adjustments for excluded effect'!$A:$A="AMF"),0))),"Not specified")   <- as written in B185  fmt 0%
        values: B=0.025, C=0.025, D=0.025, E=0.025, F=0.025
[186] A="Rebound effects / decreased immunity development"
    B:F  =iferror(if(isblank($A186),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A186)*('Adjustments for excluded effect'!$A:$A="AMF"),0))),"Not specified")   <- as written in B186  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04
[187] A="Effect on fertility"
    B:F  =iferror(if(isblank($A187),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A187)*('Adjustments for excluded effect'!$A:$A="AMF"),0))),"Not specified")   <- as written in B187  fmt 0%
        values: B=Not specified, C=Not specified, D=Not specified, E=Not specified, F=Not specified
[188] A="Treatment costs averted from prevention"
    B:F  =iferror(if(isblank($A188),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A188)*('Adjustments for excluded effect'!$A:$A="AMF"),0))),"Not specified")   <- as written in B188  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06
[189] A="Subnational adjustments"
    B:F  =iferror(if(isblank($A189),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A189)*('Adjustments for excluded effect'!$A:$A="AMF"),0))),"Not specified")   <- as written in B189  fmt 0%
        values: B=0.024, C=0.024, D=0.024, E=0.024, F=0.024
[190] A="Marginal funding goes to lower priority areas" [note]
    B:F  entered values: B=-0.05, C=-0.15, D=-0.15, E=-0.15, F=-0.05  fmt 0%
[191] A="Mosquito insecticide resistance in trials underlying our estimates"
    B:F  =iferror(if(isblank($A191),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A191)*('Adjustments for excluded effect'!$A:$A="AMF"),0))),"Not specified")   <- as written in B191  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05
[192] A="Differences in mosquito species"
    B:F  =iferror(if(isblank($A192),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A192)*('Adjustments for excluded effect'!$A:$A="AMF"),0))),"Not specified")   <- as written in B192  fmt 0%
        values: B=-0.02, C=-0.02, D=-0.02, E=-0.02, F=-0.02
[193] A="Adjustment for program impact being to move distributions closer together" [note]
    B,F  entered values: B=-0.4060606309, F=-0.3509953899  fmt 0%
    C:E  =iferror(if(isblank($A193),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A193)*('Adjustments for excluded effect'!$A:$A="AMF"),0))),"Not specified")   <- as written in C193  fmt 0%
        values: C=Not specified, D=Not specified, E=Not specified
[195] A="Total adjustment factor for excluded effects"
    B:F  =1+sum(B179:B193)   <- as written in B195  fmt 0%
        values: B=0.9329393691, C=1.239, D=1.239, E=1.239, F=0.9880046101
[197] A="Results after adjustments for excluded effects"
[199] A="Total units of value generated"
    B:F  =B170*B195   <- as written in B199  fmt #,##0
        values: B=10534.90907, C=0.001375763606, D=0.0009655982575, E=0.00151018142, F=0.001099717081
[200] A="Units of value generated per dollar spent"
    B:F  =B199/B14   <- as written in B200  fmt #,##0.00
        values: B=0.04881523275, C=0.07197795423, D=0.04768098455, E=0.08117383387, F=0.05564289715
[201] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B:F  =B200/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B201  fmt #,##0.0
        values: B=14.19112635, C=20.92478485, D=13.86138789, E=23.59812845, F=16.17600366
[203] A="Leverage/Funging adjustment" [note]
[205] A="Probability of scenarios in absence of philanthropic funding"
[206] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[207] A="Scenario 2: Global Fund and/or PMI would replace philanthropic costs" [note]
    B:F  entered values: B=0.25, C=0.35, D=0.6, E=0.4, F=0.2  fmt 0%
[208] A="Scenario 3: The Global Fund's costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B:F  =1-sum(B206:B207)   <- as written in B208  fmt 0%
        values: B=0.75, C=0.65, D=0.4, E=0.6, F=0.8
[209] A="Scenario 4: Distributions would go unfunded" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[211] A="Results after leverage/funging"
[213] A="Total units of value generated by philanthropic spending, after accounting for leverage/funging" [note]
    B:F  entered values: B=4666.370354, C=0.000564434494, D=0.0003219347343, E=0.0005929090457, F=0.0005094650825  fmt #,##0
[214] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:F  =B213/(sum(B8:B9)*B14)   <- as written in B214  fmt #,##0.00
        values: B=0.04374844535, C=0.0564434494, D=0.03219347343, E=0.05929090457, F=0.05094650825
[215] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B:F  =B214/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B215  fmt #,##0.0
        values: B=12.71815539, C=16.40873303, D=9.358997658, E=17.23651964, F=14.81071163
[216] A="% change in cost-effectiveness from leverage/funging"
    B:F  =(B215-B201)/B201   <- as written in B216  fmt 0%
        values: B=-0.1037952114, C=-0.2158230947, D=-0.3248152543, E=-0.2695810739, F=-0.0844023072
[218] A="Cost per life saved estimates"
[219] A="Number of deaths averted, after downside adjustments"
    B:F  =B167   <- as written in B219  fmt #,##0
        values: B=58.12143271, C=6.500361515e-06, D=5.298297124e-06, E=5.156389185e-06, F=8.561447791e-06
[220] A="Adjustments for excluded effects that impact cost per life saved"
    B:F  =sum(arrayformula(SUMIF($A$181:$A$193,filter('Adjustments for excluded effect'!$C$19:$C$34,'Adjustments for excluded effect'!$N$19:$N$34="Yes"),B181:B193)))   <- Google-only formula recovered from the export wrapper, as in B220; the stored result is all the export keeps  fmt 0%
        values: B=-0.4420606309, C=-0.136, D=-0.136, E=-0.136, F=-0.3869953899
[221] A="Funging adjustment"
    B:F  =if(B216<0,B216,0)   <- as written in B221  fmt 0%
        values: B=-0.1037952114, C=-0.2158230947, D=-0.3248152543, E=-0.2695810739, F=-0.0844023072
[222] A="Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments"
    B:F  =B14/((B219)*(1+B220)*(1+B221))   <- as written in B222  fmt "$"#,##0
        values: B=7425.827366, C=4339.892946, D=6552.070853, E=5717.176701, F=4112.97049
```
