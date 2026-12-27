# DSW_long term (lower-bound)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Dispensers for Safe Water" | B="Kenya" | C="Uganda" | D="Malawi"
[2] A="Under-5 deaths averted"
[3] A="Percent of population that is under 5, 2019" [note]
    B:D  entered values: B=0.1255, C=0.1362, D=0.137  fmt 0.0%
[4] A="Annual all-cause mortality in under-5s, DSW counties" [note]
    B  ='Baseline mortality'!$F17   <- as written in B4  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.01188230598
    C  ='Baseline mortality'!$F33   <- as written in C4  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.01093611839
    D  ='Baseline mortality'!$F38   <- as written in D4  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.01342
[5] A="Relative risk of all-cause mortality"
    B  ='Mortality effect size'!B11   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.8847052989
    C  ='Mortality effect size'!B11   <- as written in C5  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.8847052989
    D  ='Mortality effect size'!B11   <- as written in D5  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.8847052989
[6] A="Internal validity adjustment, under-5 mortality"
    B:D  ='Internal validity adjustment'!B5   <- as written in B6  fmt 0.00
        values: B=0.7509372997, C=0.7509372997, D=0.7509372997
[7] A="External validity adjustment"
    B  ='External validity adjustment'!B16   <- as written in B7  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.6240872685
    C  ='External validity adjustment'!E16   <- as written in C7  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.5458809068
    D  ='External validity adjustment'!H16   <- as written in D7  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=0.8654014052
[8] A="Percent reduction in under-5 all-cause mortality, initial estimate"
    B:D  =(1-B5)*B6*B7   <- as written in B8  fmt 0.0%
        values: B=0.05403290875, C=0.047261873, D=0.07492566748
[9] A="Maximum plausible percent reduction in under-5 all-cause mortality" [note]
    B  ='Internal validity adjustment'!B19   <- as written in B9  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.08287832595
    C  ='Internal validity adjustment'!B20   <- as written in C9  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.107725768
    D  ='Internal validity adjustment'!B21   <- as written in D9  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.1133779709
[10] A="Percent reduction in under-5 all-cause mortality, final estimate"
    B:D  =MIN(B8,B9)   <- as written in B10  fmt 0.0%
        values: B=0.05403290875, C=0.047261873, D=0.07492566748
[11] A="Annual under-5 deaths averted per 100,000 people covered, adjusted"
    B:D  =B3*B4*B10*100000   <- as written in B11  fmt 0
        values: B=8.057546214, C=7.039652789, D=13.77538367
[12] A="Moral value per under-5 death averted"
    B  ='Moral weights'!B4   <- as written in B12  (pattern 1 of 3 in this row)  fmt 0
        values: B=107.9874399
    C  ='Moral weights'!B5   <- as written in C12  (pattern 2 of 3 in this row)  fmt 0
        values: C=111.4184423
    D  ='Moral weights'!B6   <- as written in D12  (pattern 3 of 3 in this row)  fmt 0
        values: D=112.9244859
[13] A="Units of value per 100,000 covered"
    B:D  =B11*B12   <- as written in B13  fmt 0
        values: B=870.1137878, C=784.3471481, D=1555.578119
[15] A="Over-5 deaths averted"
[16] A="Percent of population that is over 5, 2019"
    B:D  =1-B3   <- as written in B16  fmt 0.0%
        values: B=0.8745, C=0.8638, D=0.863
[17] A="Annual all-cause mortality in over-5s, 2019" [note]
    B  ='Baseline mortality'!$E57   <- as written in B17  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.005490364913
    C  ='Baseline mortality'!$F57   <- as written in C17  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.004440337846
    D  ='Baseline mortality'!$G57   <- as written in D17  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.005351292874
[18] A="Relative risk of all-cause mortality" [note]
    B:D  =B5   <- as written in B18  fmt #,##0.00
        values: B=0.8847052989, C=0.8847052989, D=0.8847052989
[19] A="Over-5 mortality scaling factor" [note]
    B  ='Over-5 mortality scaling factor'!$C17   <- as written in B19  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.3173973417
    C  ='Over-5 mortality scaling factor'!$D17   <- as written in C19  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.8917343791
    D  ='Over-5 mortality scaling factor'!$E17   <- as written in D19  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.6011232958
[20] A="Internal validity adjustment, over-5 mortality"
    B:D  ='Internal validity adjustment'!B6   <- as written in B20  fmt 0.00
        values: B=0.5289214218, C=0.4480896144, D=0.4708114412
[21] A="External validity adjustment"
    B  ='External validity adjustment'!B16   <- as written in B21  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.6240872685
    C  ='External validity adjustment'!E16   <- as written in C21  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.5458809068
    D  ='External validity adjustment'!H16   <- as written in D21  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=0.8654014052
[22] A="Plausibility cap adjustment" [note]
    B:D  =B10/B8   <- as written in B22  fmt #,##0.00
        values: B=1, C=1, D=1
[23] A="Annual over-5 deaths averted per 100,000 people covered, adjusted"
    B:D  =B16*B17*(1-B18)*B19*B20*B21*B22*100000   <- as written in B23  fmt #,##0
        values: B=5.79976153, C=9.64576896, D=13.04088385
[24] A="Implied reduction in over-5 all-cause mortality, for illustration only"
    B:D  =(1-B18)*B19*B20*B21*B22   <- as written in B24  fmt 0%
        values: B=0.0120795043, C=0.02514824257, D=0.02823823258
[25] A="Moral value per over-5 death averted" [note]
    B  ='Moral weights'!B9   <- as written in B25  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=68.40005376
    C  ='Moral weights'!B10   <- as written in C25  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=70.6723783
    D  ='Moral weights'!B11   <- as written in D25  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: D=66.07771501
[26] A="Units of value per 100,000 covered"
    B:D  =B23*B25   <- as written in B26  fmt 0
        values: B=396.7040005, C=681.6894329, D=861.7118067
[28] A="Morbidity"
[29] A="Annual YLDs attributed to enteric infections per 100,000, 2019" [note]
    B:D  entered values: B=179.59, C=190.23, D=218.97  fmt 0
[30] A="Relative risk reduction for diarrhea episodes" [note]
    B  ='Morbidity effect size'!B7   <- as written in B30  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.737173913
    C  ='Morbidity effect size'!B7   <- as written in C30  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.737173913
    D  ='Morbidity effect size'!B7   <- as written in D30  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=0.737173913
[31] A="Internal validity adjustment"
    B  ='Internal validity adjustment'!B10   <- as written in B31  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.9
    C  ='Internal validity adjustment'!B10   <- as written in C31  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.9
    D  ='Internal validity adjustment'!B10   <- as written in D31  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=0.9
[32] A="External validity adjustment"
    B  ='External validity adjustment'!B31   <- as written in B32  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.5380825978
    C  ='External validity adjustment'!E31   <- as written in C32  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.7460338311
    D  ='External validity adjustment'!H31   <- as written in D32  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=0.7824213798
[33] A="Implied reduction in morbidity"
    B:D  =(1-B30)*B31*B32   <- as written in B33  fmt 0.0%
        values: B=0.1272799293, C=0.1764694373, D=0.1850766746
[34] A="Annual YLDs averted per 100,000 people covered, adjusted"
    B:D  =B29*(1-B30)*B31*B32   <- as written in B34  fmt 0
        values: B=22.8582025, C=33.56978106, D=40.52623944
[35] A="Moral value per YLD averted" [note]
    B:D  ='Moral weights'!$B13   <- as written in B35  fmt 0.0
        values: B=2.3, C=2.3, D=2.3
[36] A="Units of value per 100,000 covered"
    B:D  =B34*B35   <- as written in B36  fmt 0
        values: B=52.57386575, C=77.21049643, D=93.21035072
[38] A="Development effects"
[39] A="Units of value for development effects per treatment-year from seasonal malaria chemoprevention" [note]
    B:D  entered values: B=0.126, C=0.126, D=0.126
[40] A="Development effects of in-line chlorination as a percentage of seasonal malaria chemoprevention" [note]
    B:D  entered values: B=0.44, C=0.44, D=0.44  fmt 0%
[41] A="Percent of population that is under 5, 2019" [note]
    B:D  =B3   <- as written in B41  fmt 0%
        values: B=0.1255, C=0.1362, D=0.137
[42] A="Percent of population that is 5-14, 2019" [note]
    B:D  entered values: B=0.254, C=0.292, D=0.287  fmt 0.0%
[43] A="YLD rate attributed to enteric infections in under-5s, 2019" [note]
    B:D  entered values: B=317.43, C=398.01, D=460.79  fmt 0
[44] A="YLD rate attributed to enteric infections in 5-14s, 2019" [note]
    B:D  entered values: B=124.83, C=116.35, D=140.43  fmt 0
[45] A="Per capita burden of enteric infection morbidity in 5-14s as a percentage of under-5 morbidity"
    B:D  =B44/B43   <- as written in B45  fmt 0%
        values: B=0.3932520556, C=0.2923293385, D=0.3047592179
[46] A="Annual units of value per 100,000 covered"
    B:D  =((B39*B40*B41)+(B39*B40*B42*B45))*100000   <- as written in B46  fmt #,##0
        values: B=1249.540107, C=1228.329565, D=1244.438925
[47] A="Internal validity adjustment" [note]
    B:D  ='Internal validity adjustment'!B5   <- as written in B47  fmt #,##0.00
        values: B=0.7509372997, C=0.7509372997, D=0.7509372997
[48] A="External validity adjustment" [note]
    B  ='External validity adjustment'!B16   <- as written in B48  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.6240872685
    C  ='External validity adjustment'!E16   <- as written in C48  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.5458809068
    D  ='External validity adjustment'!H16   <- as written in D48  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.8654014052
[49] A="Adjusted annual units of value per 100,000 covered"
    B:D  =B46*B47*B48   <- as written in B49  fmt #,##0
        values: B=585.597481, C=503.5197223, D=808.7138104
[53] A="Costs"
[55] A="Annual cost per person served" [note]
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1489192849","Costs!d61")   <- Google-only formula recovered from the export wrapper, as in B55; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=1.676032735
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1489192849","Costs!c61")   <- Google-only formula recovered from the export wrapper, as in C55; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=1.216049303
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1489192849","Costs!b61")   <- Google-only formula recovered from the export wrapper, as in D55; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=1.857356006
[56] A="Annual cost per under-5 child served"
    B:D  =B55/B3   <- as written in B56  fmt "$"#,##0.00
        values: B=13.35484251, C=8.928408981, D=13.55734311
[57] A="Results"
[58] A="Units of value per dollar donated"
    B:D  =((B13+B26+B36+B49)/100000)/B55   <- as written in B58  fmt #,##0.00
        values: B=0.01136606163, C=0.01683128138, D=0.01787064018
[59] A="Total units of value per $10,000 donated"
    B:D  =B58*10000   <- as written in B59  fmt #,##0
        values: B=113.6606163, C=168.3128138, D=178.7064018
[60] A="Units of value per $10,000 donated, GiveDirectly"
    B:D  entered values: B=33.5, C=33.5, D=33.5  fmt #,##0.0
[61] A="DSW vs. cash before adjustments"
    B:D  =B59/B60   <- as written in B61  fmt #,##0.0
        values: B=3.392854217, C=5.024263099, D=5.334519456
[63] A="Downside adjustments" [note]
[65] A="Risk of wastage"
[66] A="Double treatment" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[67] A="Ineffective goods" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[68] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[69] A="Total adjustment for risk of wastage"
    B:D  =sum(B66:B68)   <- as written in B69  fmt 0%
        values: B=0, C=0, D=0
[71] A="Quality of monitoring and evaluation"
[72] A="Unrepresentative monitoring results" [note]
    B:D  entered values: B=0.1, C=0.1, D=0.1  fmt 0%
[73] A="False monitoring results" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[74] A="Total adjustment for quality of monitoring and evaluation"
    B:D  =sum(B72:B73)   <- as written in B74  fmt 0%
        values: B=0.1, C=0.1, D=0.1
[76] A="Confidence in funds being used for intended purpose"
[77] A="Change of priorities" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[78] A="Non-funding bottlenecks" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[79] A="Within-org fungibility" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[80] A="Total adjustment for confidence in funds being used for intended purpose"
    B:D  =sum(B77:B79)   <- as written in B80  fmt 0%
        values: B=0, C=0, D=0
[82] A="Total downside adjustment factor"
    B:D  =1-sum(B69,B74,B80)   <- as written in B82  fmt 0%
        values: B=0.9, C=0.9, D=0.9
[84] A="Inclusion/exclusion"
[85] A="Adjustments for excluded effects"
[86] A="Treatment costs averted" [note]
    B:D  entered values: B=0.06, C=0.06, D=0.06  fmt 0%
[87] A="Spillover effects on neighbouring communities" [note]
    B:D  entered values: B=0.05, C=0.05, D=0.05  fmt 0%
[89] A="Total adjustment factor for excluded effects"
    B:D  =sum(1,B86:B87)   <- as written in B89  fmt 0%
        values: B=1.11, C=1.11, D=1.11
[90] A="Total units of value after adjustments for downside adjustments and excluded effects"
    B:D  =B59*B82*B89   <- as written in B90  fmt 0
        values: B=113.5469557, C=168.144501, D=178.5276954
[92] A="Leverage / Funging"
[93] A="Government costs" [note]
    B:D  entered values: B=0, C=0.03289856102, D=0.2218871082  fmt "$"#,##0.00
[95] A="Upstream / downstream expenditure"
[96] A="How much of government spending is upstream of DSW"
    B:D  entered values: B=0, C=0, D=0  fmt "$"#,##0.00
[97] A="Expenditure causally upstream of our donation - GW"
    B:D  =B55   <- as written in B97  fmt "$"#,##0.00
        values: B=1.676032735, C=1.216049303, D=1.857356006
[98] A="Expenditure causally upstream of our donation - other donors"
    B:D  entered values: B=0, C=0, D=0  fmt "$"#,##0.00
[99] A="Expenditure causally downstream of our donation"
    B:D  =B93   <- as written in B99  fmt "$"#,##0.00
        values: B=0, C=0.03289856102, D=0.2218871082
[100] A="What would happen in absence of DSW's funding?"
[101] A="Government costs would replace DSW's costs"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[102] A="Other philanthropic actors would replace DSW's costs"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1az4JbTZ95Xdhf3NTwNABUqUL7pkM6WlLRTmCAB8Q7zg/edit#gid=1103475127", "Funging!B17")   <- Google-only formula recovered from the export wrapper, as in B102; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2072283457
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1az4JbTZ95Xdhf3NTwNABUqUL7pkM6WlLRTmCAB8Q7zg/edit#gid=1103475127", "Funging!c17:c17")   <- Google-only formula recovered from the export wrapper, as in C102; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1179736068
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1az4JbTZ95Xdhf3NTwNABUqUL7pkM6WlLRTmCAB8Q7zg/edit#gid=1103475127", "Funging!d17:d17")   <- Google-only formula recovered from the export wrapper, as in D102; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1116052388
[103] A="Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[104] A="The program would not exist"
    B:D  =1-sum(B101:B103)   <- as written in B104  fmt 0%
        values: B=0.7927716543, C=0.8820263932, D=0.8883947612
[106] A="What fraction of the program would still happen in absence of DSW's funding? (by scenario)"
[107] A="Government costs would replace DSW's costs"
    B:D  entered values: B=1, C=1, D=1  fmt 0%
[108] A="Other philanthropic actors would replace DSW's costs"
    B:D  entered values: B=1, C=1, D=1  fmt 0%
[109] A="Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:D  =B98/(B97+B98)   <- as written in B109  fmt 0%
        values: B=0, C=0, D=0
[110] A="The program would not exist"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[111] A="Overall"
    B:D  =sumproduct(B101:B104,B107:B110)   <- as written in B111  fmt 0%
        values: B=0.2072283457, C=0.1179736068, D=0.1116052388
[113] A="Counterfactual value of spending from other actors (units of value per dollar)"
[114] A="Government costs" [note]
    B:D  =117/20005   <- as written in B114  fmt #,##0.000
        values: B=0.005848537866, C=0.005848537866, D=0.005848537866
[115] A="Other water quality philanthropic funders" [note]
    B:D  =B114*1.2   <- as written in B115  fmt #,##0.000
        values: B=0.007018245439, C=0.007018245439, D=0.007018245439
[117] A="Units of value created in absence of DSW's spending (by scenario)"
[118] A="Government costs would replace DSW's costs"
    B:D  =(B90*B107)-B114*B55*B107*10000   <- as written in B118  fmt #,##0.00
        values: B=15.52354654, C=97.02339705, D=69.89952606
[119] A="Other philanthropic actors would replace DSW's costs"
    B:D  =(B90*B108)-B115*B55*B108*10000   <- as written in B119  fmt #,##0.00
        values: B=-4.081135282, C=82.79917626, D=48.1738922
[120] A="Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B:D  =(B90*B109)+((B98*B114*10000)*(1-B109))   <- as written in B120  fmt #,##0
        values: B=0, C=0, D=0
[121] A="The program would not exist"
    B:D  =(B90*B110)+B114*B93*10000   <- as written in B121  fmt #,##0
        values: B=0, C=1.924084798, D=12.97715154
[122] A="Overall"
    B:D  =SUMPRODUCT(B101:B104,B118:B121)   <- as written in B122  fmt #,##0
        values: B=-0.8457269132, C=11.46521104, D=16.90529219
[124] A="Units of value attributed to 10K of DSW's spending"
    B:D  =B90-B122   <- as written in B124  fmt #,##0.00
        values: B=114.3926826, C=156.67929, D=161.6224032
[125] A="Units of value per $10,000 donated, GiveDirectly"
    B:D  entered values: B=33.5, C=33.5, D=33.5  fmt #,##0.0
[126] A="DSW vs. cash"
    B:D  =B124/B125   <- as written in B126  fmt #,##0.0
        values: B=3.414706942, C=4.676993731, D=4.824549349
[128] A="Contribution of each outcome to overall cost-effectiveness"
[129] A="Percent of cost-effectiveness coming from under-5 mortality reduction"
    B:D  =B13/(B$13+B$26+B$36+B$49)   <- as written in B129  fmt 0%
        values: B=0.4567552496, C=0.3832127569, D=0.4686585675
[130] A="Percent of cost-effectiveness coming from over-5 mortality reduction"
    B:D  =B26/(B$13+B$26+B$36+B$49)   <- as written in B130  fmt 0%
        values: B=0.2082447575, C=0.333056718, D=0.2596132048
[131] A="Percent of cost-effectiveness coming from morbidity reduction"
    B:D  =B36/(B$13+B$26+B$36+B$49)   <- as written in B131  fmt 0%
        values: B=0.02759798719, C=0.03772315265, D=0.02808205445
[132] A="Percent of cost-effectiveness coming from development effects"
    B:D  =B$49/(B$13+B$26+B$36+B$49)   <- as written in B132  fmt 0%
        values: B=0.3074020057, C=0.2460073724, D=0.2436461732
```
