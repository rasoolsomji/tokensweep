# DSW_May22 grant (lower-bound)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Dispensers for Safe Water" | B="Kenya" | C="Uganda"
[2] A="Under-5 deaths averted"
[3] A="Percent of population that is under 5, 2019" [note]
    B:C  entered values: B=0.1255, C=0.1362  fmt 0.0%
[4] A="Annual all-cause mortality in under-5s, DSW counties" [note]
    B  ='Baseline mortality'!$F17   <- as written in B4  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.01188230598
    C  ='Baseline mortality'!$F33   <- as written in C4  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.01093611839
[5] A="Relative risk of all-cause mortality"
    B  ='Mortality effect size'!B11   <- as written in B5  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.8847052989
    C  ='Mortality effect size'!B11   <- as written in C5  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.8847052989
[6] A="Internal validity adjustment, under-5 mortality"
    B:C  ='Internal validity adjustment'!B5   <- as written in B6  fmt 0.00
        values: B=0.7509372997, C=0.7509372997
[7] A="External validity adjustment"
    B  ='External validity adjustment'!B16   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.9343286743
    C  ='External validity adjustment'!E16   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.7060131121
[8] A="Percent reduction in under-5 all-cause mortality, initial estimate"
    B:C  =(1-B5)*B6*B7   <- as written in B8  fmt 0.0%
        values: B=0.08089332782, C=0.06112597386
[9] A="Maximum plausible percent reduction in under-5 all-cause mortality" [note]
    B  ='Internal validity adjustment'!B19   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.08241950227
    C  ='Internal validity adjustment'!B20   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.1392313238
[10] A="Percent reduction in under-5 all-cause mortality, final estimate"
    B:C  =MIN(B8,B9)   <- as written in B10  fmt 0.0%
        values: B=0.08089332782, C=0.06112597386
[11] A="Annual under-5 deaths averted per 100,000 people covered, adjusted"
    B:C  =B3*B4*B10*100000   <- as written in B11  fmt 0
        values: B=12.06305088, C=9.104709675
[12] A="Moral value per under-5 death averted"
    B  ='Moral weights'!B4   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0
        values: B=107.9874399
    C  ='Moral weights'!B5   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0
        values: C=111.4184423
[13] A="Units of value per 100,000 covered"
    B:C  =B11*B12   <- as written in B13  fmt 0
        values: B=1302.657982, C=1014.43257
[15] A="Over-5 deaths averted"
[16] A="Percent of population that is over 5, 2019"
    B:C  =1-B3   <- as written in B16  fmt 0.0%
        values: B=0.8745, C=0.8638
[17] A="Annual all-cause mortality in over-5s, 2019" [note]
    B  ='Baseline mortality'!$E57   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.005490364913
    C  ='Baseline mortality'!$F57   <- as written in C17  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.004440337846
[18] A="Relative risk of all-cause mortality" [note]
    B:C  =B5   <- as written in B18  fmt #,##0.00
        values: B=0.8847052989, C=0.8847052989
[19] A="Over-5 mortality scaling factor" [note]
    B  ='Over-5 mortality scaling factor'!$C17   <- as written in B19  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.3173973417
    C  ='Over-5 mortality scaling factor'!$D17   <- as written in C19  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.8917343791
[20] A="Internal validity adjustment, over-5 mortality"
    B:C  ='Internal validity adjustment'!B6   <- as written in B20  fmt 0.00
        values: B=0.5289214218, C=0.4480896144
[21] A="External validity adjustment"
    B  ='External validity adjustment'!B16   <- as written in B21  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.9343286743
    C  ='External validity adjustment'!E16   <- as written in C21  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.7060131121
[22] A="Plausibility cap adjustment" [note]
    B:C  =B10/B8   <- as written in B22  fmt #,##0.00
        values: B=1, C=1
[23] A="Annual over-5 deaths averted per 100,000 people covered, adjusted"
    B:C  =B16*B17*(1-B18)*B19*B20*B21*B22*100000   <- as written in B23  fmt #,##0
        values: B=8.682893844, C=12.47532067
[24] A="Implied reduction in over-5 all-cause mortality, for illustration only"
    B:C  =(1-B18)*B19*B20*B21*B22   <- as written in B24  fmt 0%
        values: B=0.01808437346, C=0.03252538929
[25] A="Moral value per over-5 death averted" [note]
    B  ='Moral weights'!B9   <- as written in B25  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=68.40005376
    C  ='Moral weights'!B10   <- as written in C25  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=70.6723783
[26] A="Units of value per 100,000 covered"
    B:C  =B23*B25   <- as written in B26  fmt 0
        values: B=593.9104057, C=881.660582
[28] A="Morbidity"
[29] A="Annual YLDs attributed to enteric infections per 100,000, 2019" [note]
    B:C  entered values: B=179.59, C=190.23  fmt 0
[30] A="Relative risk reduction for diarrhea episodes" [note]
    B  ='Morbidity effect size'!B7   <- as written in B30  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.737173913
    C  ='Morbidity effect size'!B7   <- as written in C30  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.737173913
[31] A="Internal validity adjustment"
    B  ='Internal validity adjustment'!B10   <- as written in B31  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.9
    C  ='Internal validity adjustment'!B10   <- as written in C31  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.9
[32] A="External validity adjustment"
    B  ='External validity adjustment'!B31   <- as written in B32  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.805570031
    C  ='External validity adjustment'!E31   <- as written in C32  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.9648801785
[33] A="Implied reduction in morbidity"
    B:C  =(1-B30)*B31*B32   <- as written in B33  fmt 0.0%
        values: B=0.1905523371, C=0.2282361135
[34] A="Annual YLDs averted per 100,000 people covered, adjusted"
    B:C  =B29*(1-B30)*B31*B32   <- as written in B34  fmt 0
        values: B=34.22129422, C=43.41735588
[35] A="Moral value per YLD averted" [note]
    B:C  ='Moral weights'!$B13   <- as written in B35  fmt 0.0
        values: B=2.3, C=2.3
[36] A="Units of value per 100,000 covered"
    B:C  =B34*B35   <- as written in B36  fmt 0
        values: B=78.70897672, C=99.85991851
[38] A="Development effects"
[39] A="Units of value for development effects per treatment-year from seasonal malaria chemoprevention" [note]
    B:C  entered values: B=0.126, C=0.126
[40] A="Development effects of in-line chlorination as a percentage of seasonal malaria chemoprevention" [note]
    B:C  entered values: B=0.44, C=0.44  fmt 0%
[41] A="Percent of population that is under 5, 2019" [note]
    B:C  =B3   <- as written in B41  fmt 0%
        values: B=0.1255, C=0.1362
[42] A="Percent of population that is 5-14, 2019" [note]
    B:C  entered values: B=0.254, C=0.292  fmt 0.0%
[43] A="YLD rate attributed to enteric infections in under-5s, 2019" [note]
    B:C  entered values: B=317.43, C=398.01  fmt 0
[44] A="YLD rate attributed to enteric infections in 5-14s, 2019" [note]
    B:C  entered values: B=124.83, C=116.35  fmt 0
[45] A="Per capita burden of enteric infection morbidity in 5-14s as a percentage of under-5 morbidity"
    B:C  =B44/B43   <- as written in B45  fmt 0%
        values: B=0.3932520556, C=0.2923293385
[46] A="Annual units of value per 100,000 covered"
    B:C  =((B39*B40*B41)+(B39*B40*B42*B45))*100000   <- as written in B46  fmt #,##0
        values: B=1249.540107, C=1228.329565
[47] A="Internal validity adjustment" [note]
    B:C  ='Internal validity adjustment'!B5   <- as written in B47  fmt #,##0.00
        values: B=0.7509372997, C=0.7509372997
[48] A="External validity adjustment" [note]
    B  ='External validity adjustment'!B16   <- as written in B48  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.9343286743
    C  ='External validity adjustment'!E16   <- as written in C48  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.7060131121
[49] A="Adjusted annual units of value per 100,000 covered"
    B:C  =B46*B47*B48   <- as written in B49  fmt #,##0
        values: B=876.7051432, C=651.2254261
[53] A="Costs"
[54] A="Annual cost per under-5 child served" [note]
    B:C  =B55/B3   <- as written in B54  fmt "$"#,##0.00
        values: B=15.44577685, C=11.52386466
[55] A="Annual cost per person served" [note]
    B  ='DSW_May22 costs'!D14   <- as written in B55  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.938444995
    C  ='DSW_May22 costs'!C14   <- as written in C55  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.569550367
[57] A="Results"
[58] A="Units of value per dollar donated"
    B:C  =((B13+B26+B36+B49)/100000)/B55   <- as written in B58  fmt #,##0.00
        values: B=0.01471273374, C=0.01686583975
[59] A="Total units of value per $10,000 donated"
    B:C  =B58*10000   <- as written in B59  fmt #,##0
        values: B=147.1273374, C=168.6583975
[60] A="Units of value per $10,000 donated, GiveDirectly"
    B:C  entered values: B=33.5, C=33.5  fmt #,##0.0
[61] A="DSW vs. cash before adjustments"
    B:C  =B59/B60   <- as written in B61  fmt #,##0.0
        values: B=4.391860818, C=5.034579029
[63] A="Downside adjustments" [note]
[65] A="Risk of wastage"
[66] A="Double treatment" [note]
    B:C  entered values: B=0, C=0  fmt 0%
[67] A="Ineffective goods" [note]
    B:C  entered values: B=0, C=0  fmt 0%
[68] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B:C  entered values: B=0, C=0  fmt 0%
[69] A="Total adjustment for risk of wastage"
    B:C  =sum(B66:B68)   <- as written in B69  fmt 0%
        values: B=0, C=0
[71] A="Quality of monitoring and evaluation"
[72] A="Unrepresentative monitoring results" [note]
    B:C  entered values: B=0.1, C=0.1  fmt 0%
[73] A="False monitoring results" [note]
    B:C  entered values: B=0, C=0  fmt 0%
[74] A="Total adjustment for quality of monitoring and evaluation"
    B:C  =sum(B72:B73)   <- as written in B74  fmt 0%
        values: B=0.1, C=0.1
[76] A="Confidence in funds being used for intended purpose"
[77] A="Change of priorities" [note]
    B:C  entered values: B=0, C=0  fmt 0%
[78] A="Non-funding bottlenecks" [note]
    B:C  entered values: B=0, C=0  fmt 0%
[79] A="Within-org fungibility" [note]
    B:C  entered values: B=0, C=0  fmt 0%
[80] A="Total adjustment for confidence in funds being used for intended purpose"
    B:C  =sum(B77:B79)   <- as written in B80  fmt 0%
        values: B=0, C=0
[82] A="Total downside adjustment factor"
    B:C  =1-sum(B69,B74,B80)   <- as written in B82  fmt 0%
        values: B=0.9, C=0.9
[84] A="Inclusion/exclusion"
[85] A="Adjustments for excluded effects"
[86] A="Treatment costs averted" [note]
    B:C  entered values: B=0.06, C=0.06  fmt 0%
[87] A="Spillover effects on neighbouring communities"
    B:C  entered values: B=0.05, C=0.05  fmt 0%
[89] A="Total adjustment factor for excluded effects"
    B:C  =sum(1,B86:B87)   <- as written in B89  fmt 0%
        values: B=1.11, C=1.11
[90] A="Total units of value after adjustments for downside adjustments and excluded effects"
    B:C  =B59*B82*B89   <- as written in B90  fmt 0.00
        values: B=146.9802101, C=168.4897391
[92] A="Leverage / Funging"
[93] A="Government costs"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1489192849","Costs!d65:d65")   <- Google-only formula recovered from the export wrapper, as in B93; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1489192849","Costs!C65:C65")   <- Google-only formula recovered from the export wrapper, as in C93; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.03289856102
[95] A="Upstream / downstream expenditure"
[96] A="How much of government spending is upstream of IRC"
    B:C  entered values: B=0, C=0  fmt "$"#,##0.00
[97] A="Expenditure causally upstream of our donation - GW"
    B:C  =B55   <- as written in B97  fmt "$"#,##0.00
        values: B=1.938444995, C=1.569550367
[98] A="Expenditure causally upstream of our donation - other donors"
    B:C  entered values: B=0, C=0  fmt "$"#,##0.00
[99] A="Expenditure causally downstream of our donation"
    B:C  =B93   <- as written in B99  fmt "$"#,##0.00
        values: B=0, C=0.03289856102
[100] A="What would happen in absence of DSW's funding?"
[101] A="Government costs would replace DSW's costs"
    B:C  entered values: B=0, C=0  fmt 0%
[102] A="Other philanthropic actors would replace DSW's costs"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1az4JbTZ95Xdhf3NTwNABUqUL7pkM6WlLRTmCAB8Q7zg/edit#gid=1103475127", "Funging!B17:B17")   <- Google-only formula recovered from the export wrapper, as in B102; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2072283457
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1az4JbTZ95Xdhf3NTwNABUqUL7pkM6WlLRTmCAB8Q7zg/edit#gid=1103475127", "Funging!c17:c17")   <- Google-only formula recovered from the export wrapper, as in C102; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1179736068
[103] A="Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:C  entered values: B=0, C=0  fmt 0%
[104] A="The program would not exist"
    B:C  =1-sum(B101:B103)   <- as written in B104  fmt 0%
        values: B=0.7927716543, C=0.8820263932
[106] A="What fraction of the program would still happen in absence of DSW's funding? (by scenario)"
[107] A="Government costs would replace DSW's costs"
    B:C  entered values: B=1, C=1  fmt 0%
[108] A="Other philanthropic actors would replace DSW's costs"
    B:C  entered values: B=1, C=1  fmt 0%
[109] A="Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:C  =B98/(B97+B98)   <- as written in B109  fmt 0%
        values: B=0, C=0
[110] A="The program would not exist"
    B:C  entered values: B=0, C=0  fmt 0%
[111] A="Overall"
    B:C  =sumproduct(B101:B104,B107:B110)   <- as written in B111  fmt 0%
        values: B=0.2072283457, C=0.1179736068
[113] A="Counterfactual value of spending from other actors (units of value per dollar)"
[114] A="Government costs" [note]
    B:C  =117/20005   <- as written in B114  fmt #,##0.000
        values: B=0.005848537866, C=0.005848537866
[115] A="Other water quality philanthropic funders" [note]
    B:C  =B114*1.2   <- as written in B115  fmt #,##0.000
        values: B=0.007018245439, C=0.007018245439
[117] A="Units of value created in absence of DSW's spending (by scenario)"
[118] A="Government costs would replace DSW's costs"
    B:C  =(B90*B107)-B114*B55*B107*10000   <- as written in B118  fmt #,##0.00
        values: B=33.60952057, C=76.69399155
[119] A="Other philanthropic actors would replace DSW's costs"
    B:C  =(B90*B108)-B115*B55*B108*10000   <- as written in B119  fmt #,##0.00
        values: B=10.93538267, C=58.33484204
[120] A="Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B:C  =(B90*B109)+((B98*B114*10000)*(1-B109))   <- as written in B120  fmt #,##0
        values: B=0, C=0
[121] A="The program would not exist"
    B:C  =(B90*B110)+B114*B93*10000   <- as written in B121  fmt #,##0
        values: B=0, C=1.924084798
[122] A="Overall"
    B:C  =SUMPRODUCT(B101:B104,B118:B121)   <- as written in B122  fmt #,##0
        values: B=2.26612126, C=8.579065295
[124] A="Units of value attributed to 10K of DSW's spending"
    B:C  =B90-B122   <- as written in B124  fmt #,##0.00
        values: B=144.7140888, C=159.9106738
[125] A="Units of value per $10,000 donated, GiveDirectly"
    B:C  entered values: B=33.5, C=33.5  fmt #,##0.0
[126] A="DSW vs. cash"
    B:C  =B124/B125   <- as written in B126  fmt #,##0.0
        values: B=4.319823547, C=4.773452949
[128] A="Contribution of each outcome to overall cost-effectiveness"
[129] A="Percent of cost-effectiveness coming from under-5 mortality reduction"
    B:C  =B13/(B$13+B$26+B$36+B$49)   <- as written in B129  fmt 0%
        values: B=0.4567552496, C=0.3832127569
[130] A="Percent of cost-effectiveness coming from over-5 mortality reduction"
    B:C  =B26/(B$13+B$26+B$36+B$49)   <- as written in B130  fmt 0%
        values: B=0.2082447575, C=0.333056718
[131] A="Percent of cost-effectiveness coming from morbidity reduction"
    B:C  =B36/(B$13+B$26+B$36+B$49)   <- as written in B131  fmt 0%
        values: B=0.02759798719, C=0.03772315265
[132] A="Percent of cost-effectiveness coming from development effects"
    B:C  =B$49/(B$13+B$26+B$36+B$49)   <- as written in B132  fmt 0%
        values: B=0.3074020057, C=0.2460073724
```
