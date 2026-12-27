# DSW_short term

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Dispensers for Safe Water" | B="Kenya" | C="Uganda" | D="Malawi"
[2] A="Under-5 deaths averted"
[3] A="Percent of population that is under 5, 2019" [note]
    B:D  entered values: B=0.1255, C=0.1362, D=0.137  fmt 0.0%
[4] A="Annual all-cause mortality in under-5s, DSW counties" [note]
    B  ='Baseline mortality'!$F17   <- as written in B4  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.01188230598
    C  ='Baseline mortality'!$F33   <- as written in C4  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.01093611839
    D  ='Baseline mortality'!$F38   <- as written in D4  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.01342
[5] A="Relative risk of all-cause mortality"
    B  ='Mortality effect size'!B11   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.8638932195
    C  ='Mortality effect size'!B11   <- as written in C5  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.8638932195
    D  ='Mortality effect size'!B11   <- as written in D5  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.8638932195
[6] A="Internal validity adjustment, under-5 mortality"
    B  ='Internal validity adjustment'!B6   <- as written in B6  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.7957578162
    C  ='Internal validity adjustment'!B6   <- as written in C6  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.7957578162
    D  ='Internal validity adjustment'!B6   <- as written in D6  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=0.7957578162
[7] A="External validity adjustment"
    B  ='External validity adjustment'!B11   <- as written in B7  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.5582511733
    C  ='External validity adjustment'!B16   <- as written in C7  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.5660223142
    D  ='External validity adjustment'!B21   <- as written in D7  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=1.108251354
[8] A="Percent reduction in under-5 all-cause mortality, initial estimate"
    B:D  =(1-B5)*B6*B7   <- as written in B8  fmt 0.0%
        values: B=0.06046308729, C=0.06130476429, D=0.1200325258
[9] A="Maximum plausible percent reduction in under-5 all-cause mortality" [note]
    B  ='Internal validity adjustment'!B12   <- as written in B9  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.056
    C  ='Internal validity adjustment'!B13   <- as written in C9  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.084
    D  ='Internal validity adjustment'!B14   <- as written in D9  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.109
[10] A="Percent reduction in under-5 all-cause mortality, final estimate"
    B:D  =MIN(B8,B9)   <- as written in B10  fmt 0.0%
        values: B=0.056, C=0.06130476429, D=0.109
[11] A="Annual under-5 deaths averted per 100,000 people covered, adjusted"
    B:D  =B3*B4*B10*100000   <- as written in B11  fmt 0
        values: B=8.350884645, C=9.131340498, D=20.040086
[12] A="Moral value per under-5 death averted"
    B  ='Moral weights'!B3   <- as written in B12  (pattern 1 of 3 in this row)  fmt 0
        values: B=107.9874399
    C  ='Moral weights'!B4   <- as written in C12  (pattern 2 of 3 in this row)  fmt 0
        values: C=111.4184423
    D  ='Moral weights'!B5   <- as written in D12  (pattern 3 of 3 in this row)  fmt 0
        values: D=112.9244859
[13] A="Units of value per 100,000 covered"
    B:D  =B11*B12   <- as written in B13  fmt 0
        values: B=901.790654, C=1017.399734, D=2263.01641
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
        values: B=0.8638932195, C=0.8638932195, D=0.8638932195
[19] A="Over-5 mortality scaling factor" [note]
    B  ='Adult mortality scaling factor'!$B17   <- as written in B19  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.3173973417
    C  ='Adult mortality scaling factor'!$C17   <- as written in C19  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.8917343791
    D  ='Adult mortality scaling factor'!$D17   <- as written in D19  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.6011232958
[20] A="Internal validity adjustment, over-5 mortality"
    B  ='Internal validity adjustment'!B7   <- as written in B20  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.504149833
    C  ='Internal validity adjustment'!B7   <- as written in C20  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.504149833
    D  ='Internal validity adjustment'!B7   <- as written in D20  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=0.504149833
[21] A="External validity adjustment"
    B  ='External validity adjustment'!B11   <- as written in B21  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.5582511733
    C  ='External validity adjustment'!B16   <- as written in C21  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.5660223142
    D  ='External validity adjustment'!B21   <- as written in D21  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=1.108251354
[22] A="Plausibility cap adjustment" [note]
    B:D  =B10/B8   <- as written in B22  fmt #,##0.00
        values: B=0.9261849256, C=1, D=0.9080871976
[23] A="Annual over-5 deaths averted per 100,000 people covered, adjusted"
    B:D  =B16*B17*(1-B18)*B19*B20*B21*B22*100000   <- as written in B23  fmt #,##0
        values: B=5.406684791, C=13.28426916, D=19.17071397
[24] A="Implied reduction in over-5 all-cause mortality, for illustration only"
    B:D  =(1-B18)*B19*B20*B21*B22   <- as written in B24  fmt 0%
        values: B=0.01126082026, C=0.03463446248, D=0.04151153294
[25] A="Moral value per over-5 death averted" [note]
    B  ='Moral weights'!B7   <- as written in B25  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=68.40005376
    C  ='Moral weights'!B8   <- as written in C25  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=70.6723783
    D  ='Moral weights'!B9   <- as written in D25  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: D=66.07771501
[26] A="Units of value per 100,000 covered"
    B:D  =B23*B25   <- as written in B26  fmt 0
        values: B=369.8175304, C=938.8308955, D=1266.756974
[28] A="Morbidity"
[29] A="Annual YLDs attributed to enteric infections per 100,000, 2019" [note]
    B:D  entered values: B=179.59, C=190.23, D=218.97  fmt 0
[30] A="Relative risk reduction for diarrhea episodes" [note]
    B  ='Morbidity effect size'!B7   <- as written in B30  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.805
    C  ='Morbidity effect size'!B7   <- as written in C30  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.805
    D  ='Morbidity effect size'!B7   <- as written in D30  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=0.805
[31] A="Internal validity adjustment"
    B  ='Internal validity adjustment'!E3   <- as written in B31  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.9
    C  ='Internal validity adjustment'!E3   <- as written in C31  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.9
    D  ='Internal validity adjustment'!E3   <- as written in D31  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=0.9
[32] A="External validity adjustment"
    B  ='External validity adjustment'!B33   <- as written in B32  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.4885766261
    C  ='External validity adjustment'!B37   <- as written in C32  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.7852240424
    D  ='External validity adjustment'!B41   <- as written in D32  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=1.017093319
[33] A="Implied reduction in morbidity"
    B:D  =(1-B30)*B31*B32   <- as written in B33  fmt 0.0%
        values: B=0.08574519788, C=0.1378068194, D=0.1784998775
[34] A="Annual YLDs averted per 100,000 people covered, adjusted"
    B:D  =B29*(1-B30)*B31*B32   <- as written in B34  fmt 0
        values: B=15.39898009, C=26.21499126, D=39.08611818
[35] A="Moral value per YLD averted" [note]
    B:D  ='Moral weights'!$B11   <- as written in B35  fmt 0.0
        values: B=2.3, C=2.3, D=2.3
[36] A="Units of value per 100,000 covered"
    B:D  =B34*B35   <- as written in B36  fmt 0
        values: B=35.4176542, C=60.2944799, D=89.89807182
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
    B  ='Internal validity adjustment'!$B6   <- as written in B47  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.7957578162
    C  ='Internal validity adjustment'!B6   <- as written in C47  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.7957578162
    D  ='Internal validity adjustment'!B6   <- as written in D47  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.7957578162
[48] A="External validity adjustment" [note]
    B  ='External validity adjustment'!B11   <- as written in B48  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.5582511733
    C  ='External validity adjustment'!B16   <- as written in C48  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.5660223142
    D  ='External validity adjustment'!B21   <- as written in D48  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.108251354
[49] A="Adjusted annual units of value per 100,000 covered"
    B:D  =B46*B47*B48   <- as written in B49  fmt #,##0
        values: B=555.0866184, C=553.2601254, D=1097.470286
[51] A="Medical costs averted"
[52] A="Baseline annual diarrhea incidence per under-5 child"
    B  ='Costs averted supp calculations'!G13   <- as written in B52  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=4.017337674
    C  ='Costs averted supp calculations'!H31   <- as written in C52  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=3.568323628
    D  ='Costs averted supp calculations'!H45   <- as written in D52  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: D=4.125390599
[53] A="Morbidity reduction"
    B:D  =B33   <- as written in B53  fmt 0.0%
        values: B=0.08574519788, C=0.1378068194, D=0.1784998775
[54] A="Averted diarrhea cases per under-five child per year"
    B:D  =B52*B53   <- as written in B54  fmt #,##0.00
        values: B=0.3444674138, C=0.4917393299, D=0.7363817167
[55] A="Annual cost of diarrhea illness averted, per under-5"
    B:D  ='Costs averted supp calculations'!C76   <- as written in B55  fmt "$"#,##0.00
        values: B=8.149982753, C=5.700287798, D=8.053742402
[56] A="Percentage of the population that is under 5, 2019"
    B:D  =B3   <- as written in B56  fmt 0.0%
        values: B=0.1255, C=0.1362, D=0.137
[57] A="Annual cost of diarrhea illness averted, per person served"
    B:D  =B55*B56   <- as written in B57  fmt "$"#,##0.00
        values: B=1.022822836, C=0.7763791981, D=1.103362709
[58] A="Non-diarrheal illness averted multiplier" [note]
    B  ='Internal validity adjustment'!B23   <- as written in B58  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=3.744005318
    C  ='Internal validity adjustment'!B23   <- as written in C58  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=3.744005318
    D  ='Internal validity adjustment'!B23   <- as written in D58  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: D=3.744005318
[59] A="Total annual cost of illness averted, per person served"
    B:D  =B57*B58   <- as written in B59  fmt "$"#,##0.00
        values: B=3.829454136, C=2.906767846, D=4.130995851
[60] A="Internal validity adjustment for medical costs averted" [note]
    B:D  entered values: B=1, C=1, D=1  fmt 0.0
[61] A="External validity adjustment for medical costs averted" [note]
    B:D  entered values: B=1.1, C=1.1, D=1.1  fmt 0.0
[62] A="Adjusted total annual cost of illness averted, per person served"
    B:D  =B59*B60*B61   <- as written in B62  fmt "$"#,##0.00
        values: B=4.212399549, C=3.197444631, D=4.544095436
[63] A="Average consumption per capita, national average" [note]
    B  =99.82*12   <- as written in B63  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=1197.84
    C  =97.43*12   <- as written in C63  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=1169.16
    D  =62.79*12   <- as written in D63  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=753.48
[64] A="Adjustment for lower than average consumption in DSW beneficiaries" [note]
    B:D  entered values: B=0.558, C=0.534, D=0.53  fmt 0.0%
[65] A="DSW beneficiary annual consumption per capita, rough estimate"
    B:D  =B63*B64   <- as written in B65  fmt "$"#,##0
        values: B=668.39472, C=624.33144, D=399.3444
[66] A="Per capita increase in ln(consumption) resulting from intervention"
    B:D  =ln(B65+B62)-LN(B65)   <- as written in B66  fmt 0.0000
        values: B=0.006282487138, C=0.005108320028, D=0.01131463599
[67] A="Value assigned to doubling consumption for one person for one year" [note]
    B:D  entered values: B=1, C=1, D=1  fmt 0.0
[68] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:D  =B67/ln(2)   <- as written in B68  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041
[69] A="Units of value from medical costs averted per person, per year"
    B:D  =B66*B68   <- as written in B69  fmt #,##0.0000
        values: B=0.009063713038, C=0.007369747971, D=0.01632356923
[70] A="Units of value per 100,000 covered"
    B:D  =B69*100000   <- as written in B70  fmt #,##0
        values: B=906.3713038, C=736.9747971, D=1632.356923
[72] A="Costs"
[73] A="Annual cost per under-5 child served" [note]
    B:D  entered values: B=17.68, C=8.1, D=15.56  fmt "$"#,##0.00
[74] A="Annual cost per person served" [note]
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1489192849","Costs!d33")   <- Google-only formula recovered from the export wrapper, as in B74; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=2.490513526
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1489192849","Costs!c33")   <- Google-only formula recovered from the export wrapper, as in C74; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=1.37774438
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1489192849","Costs!b33")   <- Google-only formula recovered from the export wrapper, as in D74; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=2.096077357
[76] A="Results"
[77] A="Units of value per dollar donated"
    B:D  =((B13+B26+B36+B49+B70)/100000)/B74   <- as written in B77  fmt #,##0.00
        values: B=0.01111611614, C=0.02400125946, D=0.03029229167
[78] A="Total units of value per $10,000 donated"
    B:D  =B77*10000   <- as written in B78  fmt #,##0
        values: B=111.1611614, C=240.0125946, D=302.9229167
[79] A="Units of value per $10,000 donated, GiveDirectly"
    B:D  entered values: B=33.5, C=33.5, D=33.5  fmt #,##0.0
[80] A="DSW vs. cash before adjustments"
    B:D  =B78/B79   <- as written in B80  fmt #,##0.0
        values: B=3.318243625, C=7.164555063, D=9.042475125
[82] A="Downside adjustments" [note]
[84] A="Risk of wastage"
[85] A="Double treatment" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[86] A="Ineffective goods" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[87] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[88] A="Total adjustment for risk of wastage"
    B:D  =sum(B85:B87)   <- as written in B88  fmt 0%
        values: B=0, C=0, D=0
[90] A="Quality of monitoring and evaluation"
[91] A="Unrepresentative monitoring results" [note]
    B:D  entered values: B=0.1, C=0.1, D=0.1  fmt 0%
[92] A="False monitoring results" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[93] A="Total adjustment for quality of monitoring and evaluation"
    B:D  =sum(B91:B92)   <- as written in B93  fmt 0%
        values: B=0.1, C=0.1, D=0.1
[95] A="Confidence in funds being used for intended purpose"
[96] A="Change of priorities" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[97] A="Non-funding bottlenecks" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[98] A="Within-org fungibility" [note]
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[99] A="Total adjustment for confidence in funds being used for intended purpose"
    B:D  =sum(B96:B98)   <- as written in B99  fmt 0%
        values: B=0, C=0, D=0
[101] A="Total downside adjustment factor"
    B:D  =1-sum(B88,B93,B99)   <- as written in B101  fmt 0%
        values: B=0.9, C=0.9, D=0.9
[103] A="Inclusion/exclusion"
[104] A="Adjustments for excluded effects"
[105] A="Treatment costs averted"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[106] A="Spillover effects on neighbouring communities"
    B:D  entered values: B=0.05, C=0.05, D=0.05  fmt 0%
[108] A="Total adjustment factor for excluded effects"
    B:D  =sum(1,B105:B106)   <- as written in B108  fmt 0%
        values: B=1.05, C=1.05, D=1.05
[109] A="Total units of value after adjustments for downside adjustments and excluded effects"
    B:D  =B78*B101*B108   <- as written in B109  fmt 0.00
        values: B=105.0472975, C=226.8119019, D=286.2621563
[111] A="Leverage / Funging"
[112] A="Government costs"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1489192849","Costs!d65:d65")   <- Google-only formula recovered from the export wrapper, as in B112; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=0
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1489192849","Costs!C65:C65")   <- Google-only formula recovered from the export wrapper, as in C112; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.03289856102
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1489192849","Costs!B65")   <- Google-only formula recovered from the export wrapper, as in D112; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=0.2218871082
[114] A="Upstream / downstream expenditure"
[115] A="How much of government spending is upstream of IRC"
    B:D  entered values: B=0, C=0, D=0  fmt "$"#,##0.00
[116] A="Expenditure causally upstream of our donation - GW"
    B:D  =B74   <- as written in B116  fmt "$"#,##0.00
        values: B=2.490513526, C=1.37774438, D=2.096077357
[117] A="Expenditure causally upstream of our donation - other donors"
    B:D  entered values: B=0, C=0, D=0  fmt "$"#,##0.00
[118] A="Expenditure causally downstream of our donation"
    B:D  =B112   <- as written in B118  fmt "$"#,##0.00
        values: B=0, C=0.03289856102, D=0.2218871082
[119] A="What would happen in absence of DSW's funding?"
[120] A="Government costs would replace DSW's costs"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[121] A="Other philanthropic actors would replace DSW's costs"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1103475127", "Funging!B17:B17")   <- Google-only formula recovered from the export wrapper, as in B121; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2072283457
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1103475127", "Funging!c17:c17")   <- Google-only formula recovered from the export wrapper, as in C121; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1179736068
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1103475127", "Funging!d17:d17")   <- Google-only formula recovered from the export wrapper, as in D121; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1116052388
[122] A="Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:C  entered values: B=0, C=0  fmt 0%
[123] A="The program would not exist"
    B:D  =1-sum(B120:B122)   <- as written in B123  fmt 0%
        values: B=0.7927716543, C=0.8820263932, D=0.8883947612
[125] A="What fraction of the program would still happen in absence of DSW's funding? (by scenario)"
[126] A="Government costs would replace DSW's costs"
    B:D  entered values: B=1, C=1, D=1  fmt 0%
[127] A="Other philanthropic actors would replace DSW's costs"
    B:D  entered values: B=1, C=1, D=1  fmt 0%
[128] A="Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:D  =B117/(B116+B117)   <- as written in B128  fmt 0%
        values: B=0, C=0, D=0
[129] A="The program would not exist"
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[130] A="Overall"
    B:D  =sumproduct(B120:B123,B126:B129)   <- as written in B130  fmt 0%
        values: B=0.2072283457, C=0.1179736068, D=0.1116052388
[132] A="Counterfactual value of spending from other actors (units of value per dollar)"
[133] A="Government costs" [note]
    B:D  =117/20005   <- as written in B133  fmt #,##0.000
        values: B=0.005848537866, C=0.005848537866, D=0.005848537866
[134] A="Other water quality philanthropic funders" [note]
    B:D  =B133*1.2   <- as written in B134  fmt #,##0.000
        values: B=0.007018245439, C=0.007018245439, D=0.007018245439
[136] A="Units of value created in absence of DSW's spending (by scenario)"
[137] A="Government costs would replace DSW's costs"
    B:D  =(B109*B126)-B133*B74*B126*10000   <- as written in B137  fmt #,##0.00
        values: B=-40.61132906, C=146.2340002, D=163.6722784
[138] A="Other philanthropic actors would replace DSW's costs"
    B:D  =(B109*B127)-B134*B74*B127*10000   <- as written in B138  fmt #,##0.00
        values: B=-69.74305438, C=130.1184198, D=139.1543028
[139] A="Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:D  =(B109*B128)+((B117*B133*10000)*(1-B128))   <- as written in B139  fmt #,##0
        values: B=0, C=0, D=0
[140] A="The program would not exist"
    B:D  =(B109*B129)+B133*B112*10000   <- as written in B140  fmt #,##0
        values: B=0, C=1.924084798, D=12.97715154
[141] A="Overall"
    B:D  =SUMPRODUCT(B120:B123,B137:B140)   <- as written in B141  fmt #,##0
        values: B=-14.45273779, C=17.04763288, D=27.05918264
[143] A="Units of value attributed to 10K of DSW's spending"
    B:D  =B109-B141   <- as written in B143  fmt #,##0.00
        values: B=119.5000353, C=209.764269, D=259.2029736
[144] A="Units of value per $10,000 donated, GiveDirectly"
    B:D  entered values: B=33.5, C=33.5, D=33.5  fmt #,##0.0
[145] A="DSW vs. cash"
    B:D  =B143/B144   <- as written in B145  fmt #,##0.0
        values: B=3.567165234, C=6.261619971, D=7.737402198
[147] A="Contribution of each outcome to overall cost-effectiveness"
[148] A="Percent of cost-effectiveness coming from under-5 mortality reduction"
    B:D  =B13/(B$13+B$26+B$36+B$49+B$70)   <- as written in B148  fmt 0%
        values: B=0.3257344929, C=0.307672684, D=0.3564086756
[149] A="Percent of cost-effectiveness coming from over-5 mortality reduction"
    B:D  =B26/(B$13+B$26+B$36+B$49+B$70)   <- as written in B149  fmt 0%
        values: B=0.1335812532, C=0.2839126173, D=0.1995050382
[150] A="Percent of cost-effectiveness coming from morbidity reduction"
    B:D  =B36/(B$13+B$26+B$36+B$49+B$70)   <- as written in B150  fmt 0%
        values: B=0.01279315946, C=0.01823370287, D=0.01415829447
[151] A="Percent of cost-effectiveness coming from development effects"
    B:D  =B$49/(B$13+B$26+B$36+B$49+B$70)   <- as written in B151  fmt 0%
        values: B=0.2005020316, C=0.167311846, D=0.1728436124
[152] A="Percent of cost-effectiveness coming from medical costs averted"
    B:D  =B70/(B$13+B$26+B$36+B$49+B$70)   <- as written in B152  fmt 0%
        values: B=0.3273890628, C=0.2228691498, D=0.2570843793
```
