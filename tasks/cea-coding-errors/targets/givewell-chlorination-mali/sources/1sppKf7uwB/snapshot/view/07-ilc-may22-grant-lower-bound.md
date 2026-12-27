# ILC_May22 grant (lower-bound)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="In-line chlorination" | B="Kenya" | C="Uganda" | D="Malawi"
[2] A="Fully adjusted cost-effectiveness estimate, ILC vs. cash"
    B:D  =B125   <- as written in B2  fmt #,##0.0
        values: B=6.477255137, C=4.57884827, D=9.551413342
[3] A="Under-5 deaths averted"
[4] A="Percent of population that is under 5, 2019" [note]
    B:D  entered values: B=0.1255, C=0.1362, D=0.137  fmt 0.0%
[5] A="Annual all-cause mortality in under-5s, DSW counties" [note]
    B  ='Baseline mortality'!$F17   <- as written in B5  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.01188230598
    C  ='Baseline mortality'!$F33   <- as written in C5  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.01093611839
    D  ='Baseline mortality'!$F38   <- as written in D5  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.01342
[6] A="Relative risk of all-cause mortality" [note]
    B  ='Mortality effect size'!B11   <- as written in B6  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.8847052989
    C  ='Mortality effect size'!B11   <- as written in C6  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.8847052989
    D  ='Mortality effect size'!B11   <- as written in D6  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.8847052989
[7] A="Internal validity adjustment, under-5 mortality"
    B:D  ='Internal validity adjustment'!B5   <- as written in B7  fmt 0.00
        values: B=0.7509372997, C=0.7509372997, D=0.7509372997
[8] A="External validity adjustment"
    B  ='External validity adjustment'!$B$11   <- as written in B8  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=1.519680378
    C  ='External validity adjustment'!$E$11   <- as written in C8  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.8879012398
    D  ='External validity adjustment'!$H$11   <- as written in D8  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=1.325844025
[9] A="Percent reduction in under-5 all-cause mortality, initial estimate"
    B:D  =(1-B6)*B7*B8   <- as written in B9  fmt 0.0%
        values: B=0.1315725465, C=0.07687368272, D=0.1147903712
[10] A="Maximum plausible percent reduction in under-5 all-cause mortality" [note]
    B  ='Internal validity adjustment'!B16   <- as written in B10  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.1710493711
    C  ='Internal validity adjustment'!B17   <- as written in C10  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.1733374154
    D  ='Internal validity adjustment'!B18   <- as written in D10  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.1787344087
[11] A="Percent reduction in under-5 all-cause mortality, final estimate"
    B:D  =MIN(B9,B10)   <- as written in B11  fmt 0.0%
        values: B=0.1315725465, C=0.07687368272, D=0.1147903712
[12] A="Annual under-5 deaths averted per 100,000 people covered, adjusted"
    B:D  =B4*B5*B11*100000   <- as written in B12  fmt 0
        values: B=19.62048497, C=11.45032984, D=21.10466891
[13] A="Moral value per under-5 death averted"
    B  ='Moral weights'!B4   <- as written in B13  (pattern 1 of 3 in this row)  fmt 0
        values: B=107.9874399
    C  ='Moral weights'!B5   <- as written in C13  (pattern 2 of 3 in this row)  fmt 0
        values: C=111.4184423
    D  ='Moral weights'!B6   <- as written in D13  (pattern 3 of 3 in this row)  fmt 0
        values: D=112.9244859
[14] A="Units of value per 100,000 people covered"
    B:D  =B12*B13   <- as written in B14  fmt #,##0
        values: B=2118.765942, C=1275.777915, D=2383.233888
[16] A="Over-5 deaths averted"
[17] A="Percent of population that is over 5, 2019"
    B:D  =1-B4   <- as written in B17  fmt 0.0%
        values: B=0.8745, C=0.8638, D=0.863
[18] A="Annual all-cause mortality in over-5s, 2019" [note]
    B:D  ='Baseline mortality'!E57   <- as written in B18  fmt 0.00%
        values: B=0.005490364913, C=0.004440337846, D=0.005351292874
[19] A="Relative risk of all-cause mortality" [note]
    B:D  =B6   <- as written in B19  fmt #,##0.00
        values: B=0.8847052989, C=0.8847052989, D=0.8847052989
[20] A="Over-5 mortality scaling factor" [note]
    B:D  ='Over-5 mortality scaling factor'!C17   <- as written in B20  fmt #,##0.00
        values: B=0.3173973417, C=0.8917343791, D=0.6011232958
[21] A="Internal validity adjustment, over-5 mortality"
    B:D  ='Internal validity adjustment'!B$6   <- as written in B21  fmt #,##0.00
        values: B=0.5289214218, C=0.4480896144, D=0.4708114412
[22] A="External validity adjustment"
    B  ='External validity adjustment'!$B$11   <- as written in B22  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=1.519680378
    C  ='External validity adjustment'!$E$11   <- as written in C22  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.8879012398
    D  ='External validity adjustment'!$H$11   <- as written in D22  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=1.325844025
[23] A="Plausibility cap adjustment" [note]
    B:D  =B11/B9   <- as written in B23  fmt #,##0.00
        values: B=1, C=1, D=1
[24] A="Annual over-5 deaths averted per 100,000 people covered, adjusted"
    B:D  =B17*B18*(1-B19)*B20*B21*B22*B23*100000   <- as written in B24  fmt #,##0
        values: B=14.12267841, C=15.68930166, D=19.97937354
[25] A="Implied reduction in over-5 all-cause mortality, for illustration only"
    B:D  =(1-B19)*B20*B21*B22*B23   <- as written in B25  fmt 0%
        values: B=0.02941413257, C=0.04090481179, D=0.04326257355
[26] A="Moral value per over-5 death averted" [note]
    B  ='Moral weights'!B9   <- as written in B26  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=68.40005376
    C  ='Moral weights'!B10   <- as written in C26  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=70.6723783
    D  ='Moral weights'!B11   <- as written in D26  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: D=66.07771501
[27] A="Units of value per 100,000 covered"
    B:D  =B24*B26   <- as written in B27  fmt 0
        values: B=965.9919624, C=1108.800262, D=1320.191351
[29] A="Morbidity"
[30] A="Annual YLDs attributed to enteric infections per 100,000, 2019" [note]
    B:D  entered values: B=179.59, C=190.23, D=218.97  fmt 0
[31] A="Relative risk of diarrhea incidence/prevalence from in-line chlorination" [note]
    B  ='Morbidity effect size'!B7   <- as written in B31  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.737173913
    C  ='Morbidity effect size'!B7   <- as written in C31  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.737173913
    D  ='Morbidity effect size'!B7   <- as written in D31  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=0.737173913
[32] A="Internal validity adjustment"
    B  ='Internal validity adjustment'!B10   <- as written in B32  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.9
    C  ='Internal validity adjustment'!B10   <- as written in C32  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.9
    D  ='Internal validity adjustment'!B10   <- as written in D32  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=0.9
[33] A="External validity adjustment"
    B  ='External validity adjustment'!B27   <- as written in B33  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=1.310255162
    C  ='External validity adjustment'!E27   <- as written in C33  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=1.213459484
    D  ='External validity adjustment'!H27   <- as written in D33  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=1.198713921
[34] A="Implied reduction in morbidity"
    B:D  =(1-B31)*B32*B33   <- as written in B34  fmt 0.0%
        values: B=0.3099323135, C=0.2870359271, D=0.2835479603
[35] A="Annual YLDs averted per 100,000 people covered, adjusted"
    B:D  =B30*(1-B31)*B32*B33   <- as written in B35  fmt 0
        values: B=55.66074419, C=54.60284441, D=62.08849686
[36] A="Moral value per YLD averted" [note]
    B:D  ='Moral weights'!$B$13   <- as written in B36  fmt 0.0
        values: B=2.3, C=2.3, D=2.3
[37] A="Units of value per 100,000 covered"
    B:D  =B35*B36   <- as written in B37  fmt 0
        values: B=128.0197116, C=125.5865421, D=142.8035428
[39] A="Development effects"
[40] A="Units of value for development effects per treatment-year from seasonal malaria chemoprevention" [note]
    B:D  entered values: B=0.126, C=0.126, D=0.126
[41] A="Development effects of in-line chlorination as a percentage of seasonal malaria chemoprevention" [note]
    B:D  ='DSW_long term'!B40   <- as written in B41  fmt 0%
        values: B=0.44, C=0.44, D=0.44
[42] A="Percent of population that is under 5, 2019" [note]
    B:D  ='DSW_long term'!B41   <- as written in B42  fmt 0%
        values: B=0.1255, C=0.1362, D=0.137
[43] A="Percent of population that is 5-14, 2019" [note]
    B:D  ='DSW_long term'!B42   <- as written in B43  fmt 0%
        values: B=0.254, C=0.292, D=0.287
[44] A="YLD rate attributed to enteric infections in under-5s, 2019" [note]
    B:D  ='DSW_long term'!B43   <- as written in B44  fmt #,##0
        values: B=317.43, C=398.01, D=460.79
[45] A="YLD rate attributed to enteric infections in 5-14s, 2019" [note]
    B:D  ='DSW_long term'!B44   <- as written in B45  fmt #,##0
        values: B=124.83, C=116.35, D=140.43
[46] A="Per capita burden of enteric infection morbidity in 5-14s as a percentage of under-5 morbidity"
    B:D  =B45/B44   <- as written in B46  fmt 0%
        values: B=0.3932520556, C=0.2923293385, D=0.3047592179
[47] A="Annual units of value per 100,000 covered"
    B:D  =((B40*B41*B42)+(B40*B41*B43*B46))*100000   <- as written in B47  fmt #,##0
        values: B=1249.540107, C=1228.329565, D=1244.438925
[48] A="Internal validity adjustment" [note]
    B:D  ='Internal validity adjustment'!B5   <- as written in B48  fmt #,##0.00
        values: B=0.7509372997, C=0.7509372997, D=0.7509372997
[49] A="External validity adjustment" [note]
    B  ='External validity adjustment'!$B$11   <- as written in B49  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=1.519680378
    C  ='External validity adjustment'!$E$11   <- as written in C49  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.8879012398
    D  ='External validity adjustment'!$H$11   <- as written in D49  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=1.325844025
[50] A="Adjusted annual units of value per 100,000 covered"
    B:D  =B47*B48*B49   <- as written in B50  fmt #,##0
        values: B=1425.956026, C=818.9987598, D=1238.995415
[52] A="Costs"
[53] A="Annual cost per person served"
    B:D  ='ILC costs'!C18   <- as written in B53  fmt "$"#,##0.00
        values: B=1.717808487, C=1.780052947, D=1.249521271
[54] A="Annual cost per under-5 child served"
    B:D  =B53/B4   <- as written in B54  fmt "$"#,##0.00
        values: B=13.68771703, C=13.0694049, D=9.12059322
[56] A="Results"
[57] A="Units of value per dollar donated"
    B:D  =((B14+B27+B37+B50)/100000)/B53   <- as written in B57  fmt #,##0.00
        values: B=0.02700378812, C=0.01870260929, D=0.04069737998
[58] A="Total units of value per $10,000 donated"
    B:D  =B57*10000   <- as written in B58  fmt #,##0
        values: B=270.0378812, C=187.0260929, D=406.9737998
[59] A="Units of value per $10,000 donated, GiveDirectly"
    B:D  entered values: B=33.5, C=33.5, D=33.5  fmt #,##0.0
[60] A="ILC vs. cash"
    B:D  =B58/B59   <- as written in B60  fmt #,##0.0
        values: B=8.060832276, C=5.582868446, D=12.14847164
[62] A="Downside adjustments" [note]
[64] A="Risk of wastage"
[65] A="Double treatment" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[66] A="Ineffective goods" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[67] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[68] A="Total adjustment for risk of wastage"
    B:D  =sum(B65:B67)   <- as written in B68  fmt 0%
        values: B=0, C=0, D=0
[70] A="Quality of monitoring and evaluation"
[71] A="Unrepresentative monitoring results" [note]
    B:D  entered values: B=0.1, C=0.1, D=0.1  fmt 0%
[72] A="False monitoring results" [note]
    B:D  entered values: B=0.15, C=0.15, D=0.15  fmt 0%
[73] A="Total adjustment for quality of monitoring and evaluation"
    B:D  =sum(B71:B72)   <- as written in B73  fmt 0%
        values: B=0.25, C=0.25, D=0.25
[75] A="Confidence in funds being used for intended purpose"
[76] A="Change of priorities" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[77] A="Non-funding bottlenecks" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[78] A="Within-org fungibility" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[79] A="Total adjustment for confidence in funds being used for intended purpose"
    B:D  =sum(B76:B78)   <- as written in B79  fmt 0%
        values: B=0, C=0, D=0
[81] A="Total downside adjustment factor"
    B:D  =1-sum(B68,B73,B79)   <- as written in B81  fmt 0%
        values: B=0.75, C=0.75, D=0.75
[83] A="Inclusion/exclusion"
[84] A="Adjustments for excluded effects"
[85] A="Treatment costs averted" [note]
    B:D  entered values: B=0.06, C=0.06, D=0.06  fmt 0%
[86] A="Spillover effects on neighbouring communities" [note]
    B:D  entered values: B=0.05, C=0.05, D=0.05  fmt 0%
[88] A="Total adjustment factor for excluded effects"
    B:D  =sum(1,B85:B86)   <- as written in B88  fmt 0%
        values: B=1.11, C=1.11, D=1.11
[89] A="Total units of value after adjustments for downside adjustments and excluded effects"
    B:D  =B58*B81*B88   <- as written in B89  fmt 0
        values: B=224.8065361, C=155.6992224, D=338.8056884
[91] A="Leverage / Funging"
[92] A="Government costs" [note]
    B  ='DSW_long term'!B93   <- as written in B92  fmt "$"#,##0.00
        values: B=0
    C:D  entered values: C=0, D=0  fmt "$"#,##0.00
[94] A="Upstream / downstream expenditure"
[95] A="How much of government spending is upstream of ILC"
    B:D  entered values: B=0, C=0, D=0  fmt "$"#,##0.00
[96] A="Expenditure causally upstream of our donation - GW"
    B:D  =B53   <- as written in B96  fmt "$"#,##0.00
        values: B=1.717808487, C=1.780052947, D=1.249521271
[97] A="Expenditure causally upstream of our donation - other donors"
    B:D  entered values: B=0, C=0, D=0  fmt "$"#,##0.00
[98] A="Expenditure causally downstream of our donation"
    B:D  =B92   <- as written in B98  fmt "$"#,##0.00
        values: B=0, C=0, D=0
[99] A="What would happen in absence of ILC's funding?"
[100] A="Government costs would replace ILC's costs"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[101] A="Other philanthropic actors would replace ILC's costs" [note]
    B:D  entered values: B=0.075, C=0.075, D=0.075  fmt 0.0%
[102] A="Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[103] A="The program would not exist"
    B:D  =1-sum(B100:B102)   <- as written in B103  fmt 0%
        values: B=0.925, C=0.925, D=0.925
[105] A="What fraction of the program would still happen in absence of ILC's funding? (by scenario)"
[106] A="Government costs would replace ILC's costs"
    B:D  entered values: B=1, C=1, D=1  fmt 0%
[107] A="Other philanthropic actors would replace ILC's costs"
    B:D  entered values: B=1, C=1, D=1  fmt 0%
[108] A="Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:D  =B97/(B96+B97)   <- as written in B108  fmt 0%
        values: B=0, C=0, D=0
[109] A="The program would not exist"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[110] A="Overall"
    B:D  =sumproduct(B100:B103,B106:B109)   <- as written in B110  fmt 0%
        values: B=0.075, C=0.075, D=0.075
[112] A="Counterfactual value of spending from other actors (units of value per dollar)"
[113] A="Government costs" [note]
    B:D  =117/20005   <- as written in B113  fmt #,##0.000
        values: B=0.005848537866, C=0.005848537866, D=0.005848537866
[114] A="Other water quality philanthropic funders" [note]
    B:D  =B113*1.2   <- as written in B114  fmt #,##0.000
        values: B=0.007018245439, C=0.007018245439, D=0.007018245439
[116] A="Units of value created in absence of ILC's spending (by scenario)"
[117] A="Government costs would replace ILC's costs"
    B:D  =(B89*B106)-B113*B53*B106*10000   <- as written in B117  fmt #,##0.00
        values: B=124.3398563, C=51.59215172, D=265.7269637
[118] A="Other philanthropic actors would replace ILC's costs"
    B:D  =(B89*B107)-B114*B53*B107*10000   <- as written in B118  fmt #,##0.00
        values: B=104.2465203, C=30.77073759, D=251.1112187
[119] A="Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B:D  =(B89*B108)+((B97*B113*10000)*(1-B108))   <- as written in B119  fmt #,##0
        values: B=0, C=0, D=0
[120] A="The program would not exist"
    B:D  =(B89*B109)+B113*B92*10000   <- as written in B120  fmt #,##0
        values: B=0, C=0, D=0
[121] A="Overall"
    B:D  =SUMPRODUCT(B100:B103,B117:B120)   <- as written in B121  fmt #,##0
        values: B=7.818489026, C=2.30780532, D=18.83334141
[123] A="Units of value attributed to $10,000 of ILC's spending"
    B:D  =B89-B121   <- as written in B123  fmt #,##0
        values: B=216.9880471, C=153.3914171, D=319.972347
[124] A="Units of value per $10,000 donated, GiveDirectly"
    B:D  entered values: B=33.5, C=33.5, D=33.5  fmt #,##0
[125] A="ILC vs. cash"
    B:D  =B123/B124   <- as written in B125  fmt #,##0.0
        values: B=6.477255137, C=4.57884827, D=9.551413342
[127] A="Contribution of each outcome to overall cost-effectiveness (excluding excluded effects)"
[128] A="Percent of cost-effectiveness coming from under-5 mortality reduction"
    B:D  =B14/(B$14+B$27+B$37+B$50)   <- as written in B128  fmt 0%
        values: B=0.4567552496, C=0.3832127569, D=0.4686585675
[129] A="Percent of cost-effectiveness coming from over-5 mortality reduction"
    B:D  =B27/(B$14+B$27+B$37+B$50)   <- as written in B129  fmt 0%
        values: B=0.2082447575, C=0.333056718, D=0.2596132048
[130] A="Percent of cost-effectiveness coming from morbidity reduction"
    B:D  =B37/(B$14+B$27+B$37+B$50)   <- as written in B130  fmt 0%
        values: B=0.02759798719, C=0.03772315265, D=0.02808205445
[131] A="Percent of cost-effectiveness coming from development effects"
    B:D  =B50/(B$14+B$27+B$37+B$50)   <- as written in B131  fmt 0%
        values: B=0.3074020057, C=0.2460073724, D=0.2436461732
```
