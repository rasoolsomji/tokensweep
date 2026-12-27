# DSW 2022 to 2023 estimates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Dispensers for Safe Water" [note] | B="Kenya" | C="Uganda" | D="Malawi" | E="Nigeria"
[2] A="Under-5 deaths averted"
[3] A="Percent of population that is under 5" [note]
    B:D  entered values: B=0.1255, C=0.1362, D=0.137  fmt 0.0%
    E  entered values: E=0.163  fmt 0.00%
[4] A="Annual all-cause mortality in under-5s, DSW counties" [note]
    B  ='Baseline mortality'!$F17   <- as written in B4  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.01188230598
    C  ='Baseline mortality'!$F33   <- as written in C4  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.01093611839
    D  ='Baseline mortality'!$F38   <- as written in D4  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.01342
    E  =773095/((211.4*10^6)*E3)   <- as written in E4  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.02243573373
[5] A="Relative risk of all-cause mortality" [note]
    B  ='Mortality effect size'!B11   <- as written in B5  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: B=0.8847052989
    C  ='Mortality effect size'!B11   <- as written in C5  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.8847052989
    D  ='Mortality effect size'!B11   <- as written in D5  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: D=0.8847052989
    E  =D5   <- as written in E5  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: E=0.8847052989
[6] A="Internal validity adjustment, under-5 mortality" [note]
    B:E  ='Internal validity adjustment'!B5   <- as written in B6  fmt 0.00
        values: B=0.7509372997, C=0.7509372997, D=0.7509372997, E=0.7509372997
[7] A="External validity adjustment" [note]
    B  ='External validity adjustment'!B16   <- as written in B7  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.6240872685
    C  ='External validity adjustment'!E16   <- as written in C7  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.5458809068
    D  ='External validity adjustment'!H16   <- as written in D7  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=0.8654014052
    E  ='External validity adjustment'!K16   <- as written in E7  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=
[8] A="Percent reduction in under-5 all-cause mortality, initial estimate"
    B:E  =(1-B5)*B6*B7   <- as written in B8  fmt 0.0%
        values: B=0.05403290875, C=0.047261873, D=0.07492566748, E=0
[9] A="Maximum plausible percent reduction in under-5 all-cause mortality" [note]
    B  ='Internal validity adjustment'!B19   <- as written in B9  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.08287832595
    C  ='Internal validity adjustment'!B20   <- as written in C9  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.107725768
    D:E  ='Internal validity adjustment'!B21   <- as written in D9  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.1133779709, E=
[10] A="Percent reduction in under-5 all-cause mortality, final estimate"
    B:E  =MIN(B8,B9)   <- as written in B10  fmt 0.0%
        values: B=0.05403290875, C=0.047261873, D=0.07492566748, E=0
[11] A="Annual under-5 deaths averted per 100,000 people covered, adjusted"
    B:E  =B3*B4*B10*100000   <- as written in B11  fmt 0
        values: B=8.057546214, C=7.039652789, D=13.77538367, E=0
[12] A="Moral value per under-5 death averted"
    B  ='Moral weights'!B4   <- as written in B12  (pattern 1 of 3 in this row)  fmt 0
        values: B=107.9874399
    C  ='Moral weights'!B5   <- as written in C12  (pattern 2 of 3 in this row)  fmt 0
        values: C=111.4184423
    D  ='Moral weights'!B6   <- as written in D12  (pattern 3 of 3 in this row)  fmt 0
        values: D=112.9244859
    E  entered values: E=114
[13] A="Units of value per 100,000 covered"
    B:E  =B11*B12   <- as written in B13  fmt 0
        values: B=870.1137878, C=784.3471481, D=1555.578119, E=0
[14] A="Cost per 100,000 covered"
    B:E  =sum(100000*B57)   <- as written in B14  fmt "$"#,##0.00
        values: B=172432.6502, C=248936.234, D=415378.6557, E=174186.1487
[15] A="Deaths averted per $1m spent"
    B:E  =B11/B14*1000000   <- as written in B15  fmt #,##0.0
        values: B=46.72865728, C=28.27893985, D=33.16343649, E=0
[16] A="Initial cost-effectiveness estimate"
    B:D  =sum(B13/B14)/IMPORTRANGE("https://docs.google.com/spreadsheets/d/1ZWoQhJwsSkM01rvnDPrKd0wSG7aayK5RMiHdNAAKoL4/", "Main calcs!H92")   <- Google-only formula recovered from the export wrapper, as in B16; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=1.504254245, C=0.9392580045, D=1.116380771
    E  =sum(E13/E14)/0.00335   <- as written in E16  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: E=0
[18] A="Over-5 deaths averted"
[19] A="Percent of population that is over 5"
    B:E  =1-B3   <- as written in B19  fmt 0.0%
        values: B=0.8745, C=0.8638, D=0.863, E=0.837
[20] A="Annual all-cause mortality in over-5s" [note]
    B  ='Baseline mortality'!$E57   <- as written in B20  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.005490364913
    C  ='Baseline mortality'!$F57   <- as written in C20  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.004440337846
    D  ='Baseline mortality'!$G57   <- as written in D20  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.005351292874
    E  entered values: E=0.0045  fmt 0.00%
[21] A="Relative risk of all-cause mortality" [note]
    B:E  =B5   <- as written in B21  fmt #,##0.00
        values: B=0.8847052989, C=0.8847052989, D=0.8847052989, E=0.8847052989
[22] A="Over-5 mortality scaling factor" [note]
    B  ='Over-5 mortality scaling factor'!$C17   <- as written in B22  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: B=0.3173973417
    C  ='Over-5 mortality scaling factor'!$D17   <- as written in C22  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.8917343791
    D  ='Over-5 mortality scaling factor'!$E17   <- as written in D22  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: D=0.6011232958
    E  ='Over-5 mortality scaling factor'!F17   <- as written in E22  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: E=
[23] A="Internal validity adjustment, over-5 mortality" [note]
    B:D  ='Internal validity adjustment'!B6   <- as written in B23  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.5289214218, C=0.4480896144, D=0.4708114412
    E  ='Internal validity adjustment'!H6   <- as written in E23  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=
[24] A="External validity adjustment" [note]
    B  ='External validity adjustment'!B16   <- as written in B24  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.6240872685
    C  ='External validity adjustment'!E16   <- as written in C24  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.5458809068
    D  ='External validity adjustment'!H16   <- as written in D24  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=0.8654014052
    E  ='External validity adjustment'!K16   <- as written in E24  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=
[25] A="Plausibility cap adjustment" [note]
    B:E  =B10/B8   <- as written in B25  fmt #,##0.00
        values: B=1, C=1, D=1, E=#DIV/0!
[26] A="Annual over-5 deaths averted per 100,000 people covered, adjusted"
    B:E  =B19*B20*(1-B21)*B22*B23*B24*B25*100000   <- as written in B26  fmt #,##0
        values: B=5.79976153, C=9.64576896, D=13.04088385, E=#DIV/0!
[27] A="Implied reduction in over-5 all-cause mortality, for illustration only"
    B:E  =(1-B21)*B22*B23*B24*B25   <- as written in B27  fmt 0%
        values: B=0.0120795043, C=0.02514824257, D=0.02823823258, E=#DIV/0!
[28] A="Moral value per over-5 death averted" [note]
    B  ='Moral weights'!B9   <- as written in B28  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=68.40005376
    C  ='Moral weights'!B10   <- as written in C28  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=70.6723783
    D  ='Moral weights'!B11   <- as written in D28  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: D=66.07771501
    E  entered values: E=72  fmt #,##0
[29] A="Units of value per 100,000 covered"
    B:E  =B26*B28   <- as written in B29  fmt 0
        values: B=396.7040005, C=681.6894329, D=861.7118067, E=#DIV/0!
[31] A="Morbidity"
[32] A="Annual YLDs attributed to enteric infections per 100,000, 2019" [note]
    B:E  entered values: B=179.59, C=190.23, D=218.97, E=194  fmt 0
[33] A="Relative risk reduction for diarrhea episodes" [note]
    B  ='Morbidity effect size'!B7   <- as written in B33  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.737173913
    C  ='Morbidity effect size'!B7   <- as written in C33  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.737173913
    D  ='Morbidity effect size'!B7   <- as written in D33  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=0.737173913
    E  ='Morbidity effect size'!B7   <- as written in E33  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=0.737173913
[34] A="Internal validity adjustment" [note]
    B  ='Internal validity adjustment'!B10   <- as written in B34  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.9
    C  ='Internal validity adjustment'!B10   <- as written in C34  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.9
    D  ='Internal validity adjustment'!B10   <- as written in D34  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=0.9
    E  ='Internal validity adjustment'!B10   <- as written in E34  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=0.9
[35] A="External validity adjustment" [note]
    B  ='External validity adjustment'!B31   <- as written in B35  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.5380825978
    C  ='External validity adjustment'!E31   <- as written in C35  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.7460338311
    D  ='External validity adjustment'!H31   <- as written in D35  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=0.7824213798
    E  ='External validity adjustment'!K31   <- as written in E35  (pattern 4 of 4 in this row)  fmt 0.00
        values: E=
[36] A="Implied reduction in morbidity"
    B:E  =(1-B33)*B34*B35   <- as written in B36  fmt 0.0%
        values: B=0.1272799293, C=0.1764694373, D=0.1850766746, E=0
[37] A="Annual YLDs averted per 100,000 people covered, adjusted"
    B:E  =B32*(1-B33)*B34*B35   <- as written in B37  fmt 0
        values: B=22.8582025, C=33.56978106, D=40.52623944, E=0
[38] A="Moral value per YLD averted" [note]
    B:E  ='Moral weights'!$B13   <- as written in B38  fmt 0.0
        values: B=2.3, C=2.3, D=2.3, E=2.3
[39] A="Units of value per 100,000 covered"
    B:E  =B37*B38   <- as written in B39  fmt 0
        values: B=52.57386575, C=77.21049643, D=93.21035072, E=0
[41] A="Development effects"
[42] A="Units of value for development effects per treatment-year from seasonal malaria chemoprevention" [note]
    B:E  entered values: B=0.126, C=0.126, D=0.126, E=0.126
[43] A="Development effects of in-line chlorination as a percentage of seasonal malaria chemoprevention" [note]
    B:E  entered values: B=0.44, C=0.44, D=0.44, E=0.44  fmt 0%
[44] A="Percent of population that is under 5, 2019" [note]
    B:E  =B3   <- as written in B44  fmt 0%
        values: B=0.1255, C=0.1362, D=0.137, E=0.163
[45] A="Percent of population that is 5-14, 2019" [note]
    B:E  entered values: B=0.254, C=0.292, D=0.287, E=0.3  fmt 0.0%
[46] A="YLD rate attributed to enteric infections in under-5s, 2019" [note]
    B:E  entered values: B=317.43, C=398.01, D=460.79, E=376  fmt 0
[47] A="YLD rate attributed to enteric infections in 5-14s, 2019" [note]
    B:E  entered values: B=124.83, C=116.35, D=140.43, E=140  fmt 0
[48] A="Per capita burden of enteric infection morbidity in 5-14s as a percentage of under-5 morbidity"
    B:E  =B47/B46   <- as written in B48  fmt 0%
        values: B=0.3932520556, C=0.2923293385, D=0.3047592179, E=0.3723404255
[49] A="Annual units of value per 100,000 covered"
    B:E  =((B42*B43*B44)+(B42*B43*B45*B48))*100000   <- as written in B49  fmt #,##0
        values: B=1249.540107, C=1228.329565, D=1244.438925, E=1522.948596
[50] A="Internal validity adjustment" [note]
    B:D  ='Internal validity adjustment'!B5   <- as written in B50  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.7509372997, C=0.7509372997, D=0.7509372997
    E  ='Internal validity adjustment'!H5   <- as written in E50  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=
[51] A="External validity adjustment" [note]
    B  ='External validity adjustment'!B16   <- as written in B51  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: B=0.6240872685
    C  ='External validity adjustment'!E16   <- as written in C51  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.5458809068
    D  ='External validity adjustment'!H16   <- as written in D51  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: D=0.8654014052
    E  ='External validity adjustment'!K16   <- as written in E51  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: E=
[52] A="Adjusted annual units of value per 100,000 covered"
    B:E  =B49*B50*B51   <- as written in B52  fmt #,##0
        values: B=585.597481, C=503.5197223, D=808.7138104, E=0
[55] A="Costs"
[57] A="Annual cost per person served" [note]
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1WrgeAdKHtUS03HaxriT6k4RFJCIwI41e3UDLUUhPgm4/","Costs!D91")   <- Google-only formula recovered from the export wrapper, as in B57; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: B=1.724326502
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1WrgeAdKHtUS03HaxriT6k4RFJCIwI41e3UDLUUhPgm4/","Costs!C91")   <- Google-only formula recovered from the export wrapper, as in C57; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: C=2.48936234
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1WrgeAdKHtUS03HaxriT6k4RFJCIwI41e3UDLUUhPgm4/","Costs!B91")   <- Google-only formula recovered from the export wrapper, as in D57; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: D=4.153786557
    E  =3900000/2238984   <- as written in E57  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: E=1.741861487
[58] A="Annual cost per under-5 child served"
    B:E  =B57/B3   <- as written in B58  fmt "$"#,##0.00
        values: B=13.7396534, C=18.27725654, D=30.3196099, E=10.68626679
[59] A="Results"
[60] A="Units of value per dollar donated"
    B:E  =((B13+B29+B39+B52)/100000)/B57   <- as written in B60  fmt #,##0.00
        values: B=0.01104772868, C=0.008222052558, D=0.007990815228, E=#DIV/0!
[61] A="Total units of value per $10,000 donated"
    B:E  =B60*10000   <- as written in B61  fmt #,##0
        values: B=110.4772868, C=82.22052558, D=79.90815228, E=#DIV/0!
[62] A="Units of value per $10,000 donated, GiveDirectly"
    B:D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1ZWoQhJwsSkM01rvnDPrKd0wSG7aayK5RMiHdNAAKoL4/", "Main calcs!H92")*10000   <- Google-only formula recovered from the export wrapper, as in B62; the stored result is all the export keeps  fmt #,##0.0
        values: B=33.54557974, C=33.54557974, D=33.54557974
    E  entered values: E=33.5  fmt #,##0.0
[63] A="Initial cost-effectiveness estimate, before adjustments"
    B:E  =B61/B62   <- as written in B63  fmt #,##0.0
        values: B=3.293348562, C=2.45100923, D=2.38207695, E=#DIV/0!
[65] A="Downside adjustments" [note]
[67] A="Risk of wastage"
[68] A="Double treatment" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[69] A="Ineffective goods" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[70] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[71] A="Total adjustment for risk of wastage"
    B:E  =sum(B68:B70)   <- as written in B71  fmt 0%
        values: B=0, C=0, D=0, E=0
[73] A="Quality of monitoring and evaluation"
[74] A="Unrepresentative monitoring results" [note]
    B:E  entered values: B=0, C=0, D=0, E=0.1  fmt 0%
[75] A="False monitoring results" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[76] A="Total adjustment for quality of monitoring and evaluation"
    B:E  =sum(B74:B75)   <- as written in B76  fmt 0%
        values: B=0, C=0, D=0, E=0.1
[78] A="Confidence in funds being used for intended purpose"
[79] A="Change of priorities" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[80] A="Non-funding bottlenecks" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[81] A="Within-org fungibility" [note]
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[82] A="Total adjustment for confidence in funds being used for intended purpose"
    B:E  =sum(B79:B81)   <- as written in B82  fmt 0%
        values: B=0, C=0, D=0, E=0
[84] A="Total downside adjustment factor"
    B:E  =1-sum(B71,B76,B82)   <- as written in B84  fmt 0%
        values: B=1, C=1, D=1, E=0.9
[86] A="Inclusion/exclusion"
[87] A="Adjustments for excluded effects"
[88] A="Treatment costs averted" [note]
    B:E  entered values: B=0.2, C=0.2, D=0.2, E=0.2  fmt 0%
[89] A="Spillover effects on neighbouring communities" [note]
    B:E  entered values: B=0.05, C=0.05, D=0.05, E=0.05  fmt 0%
[91] A="Total adjustment factor for excluded effects"
    B:E  =sum(1,B88:B89)   <- as written in B91  fmt 0%
        values: B=1.25, C=1.25, D=1.25, E=1.25
[92] A="Total units of value after adjustments for downside adjustments and excluded effects"
    B:E  =B61*B84*B91   <- as written in B92  fmt 0
        values: B=138.0966085, C=102.775657, D=99.88519035, E=#DIV/0!
[94] A="Leverage / Funging"
[95] A="Government costs" [note]
    B:D  entered values: B=0, C=0.03289856102, D=0.2218871082  fmt "$"#,##0.00
    E  =average(B95:D95)   <- as written in E95  fmt "$"#,##0.00
        values: E=0.08492855641
[97] A="Upstream / downstream expenditure"
[98] A="How much of government spending is upstream of DSW"
    B:E  entered values: B=0, C=0, D=0, E=0  fmt "$"#,##0.00
[99] A="Expenditure causally upstream of our donation - GW"
    B:E  =B57   <- as written in B99  fmt "$"#,##0.00
        values: B=1.724326502, C=2.48936234, D=4.153786557, E=1.741861487
[100] A="Expenditure causally upstream of our donation - other donors"
    B:E  entered values: B=0, C=0, D=0, E=0  fmt "$"#,##0.00
[101] A="Expenditure causally downstream of our donation"
    B:E  =B95   <- as written in B101  fmt "$"#,##0.00
        values: B=0, C=0.03289856102, D=0.2218871082, E=0.08492855641
[102] A="What would happen in absence of DSW's funding?"
[103] A="Government costs would replace DSW's costs"
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[104] A="Other philanthropic actors would replace DSW's costs"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1az4JbTZ95Xdhf3NTwNABUqUL7pkM6WlLRTmCAB8Q7zg/edit#gid=1103475127", "Funging!B17")   <- Google-only formula recovered from the export wrapper, as in B104; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.2072283457
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1az4JbTZ95Xdhf3NTwNABUqUL7pkM6WlLRTmCAB8Q7zg/edit#gid=1103475127", "Funging!c17:c17")   <- Google-only formula recovered from the export wrapper, as in C104; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.1179736068
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1az4JbTZ95Xdhf3NTwNABUqUL7pkM6WlLRTmCAB8Q7zg/edit#gid=1103475127", "Funging!d17:d17")   <- Google-only formula recovered from the export wrapper, as in D104; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.1116052388
    E  =average(B104:D104)   <- as written in E104  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.1456023971
[105] A="Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[106] A="The program would not exist"
    B:E  =1-sum(B103:B105)   <- as written in B106  fmt 0%
        values: B=0.7927716543, C=0.8820263932, D=0.8883947612, E=0.8543976029
[108] A="What fraction of the program would still happen in absence of DSW's funding? (by scenario)"
[109] A="Government costs would replace DSW's costs"
    B:E  entered values: B=1, C=1, D=1, E=1  fmt 0%
[110] A="Other philanthropic actors would replace DSW's costs"
    B:E  entered values: B=1, C=1, D=1, E=1  fmt 0%
[111] A="Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)"
    B:E  =B100/(B99+B100)   <- as written in B111  fmt 0%
        values: B=0, C=0, D=0, E=0
[112] A="The program would not exist"
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[113] A="Overall"
    B:E  =sumproduct(B103:B106,B109:B112)   <- as written in B113  fmt 0%
        values: B=0.2072283457, C=0.1179736068, D=0.1116052388, E=0.1456023971
[115] A="Counterfactual value of spending from other actors (units of value per dollar)"
[116] A="Government costs" [note]
    B:E  =117/20005   <- as written in B116  fmt #,##0.000
        values: B=0.005848537866, C=0.005848537866, D=0.005848537866, E=0.005848537866
[117] A="Other water quality philanthropic funders" [note]
    B:E  =B116*1.2   <- as written in B117  fmt #,##0.000
        values: B=0.007018245439, C=0.007018245439, D=0.007018245439, E=0.007018245439
[119] A="Units of value created in absence of DSW's spending (by scenario)"
[120] A="Government costs would replace DSW's costs"
    B:E  =(B92*B109)-B116*B57*B109*10000   <- as written in B120  fmt #,##0.00
        values: B=37.24872012, C=-42.8156421, D=-143.0505893, E=#DIV/0!
[121] A="Other philanthropic actors would replace DSW's costs"
    B:E  =(B92*B110)-B117*B57*B110*10000   <- as written in B121  fmt #,##0.00
        values: B=17.07914244, C=-71.93390191, D=-191.6377452, E=#DIV/0!
[122] A="Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note]
    B:E  =(B92*B111)+((B100*B116*10000)*(1-B111))   <- as written in B122  fmt #,##0
        values: B=0, C=0, D=0, E=#DIV/0!
[123] A="The program would not exist"
    B:E  =(B92*B112)+B116*B95*10000   <- as written in B123  fmt #,##0
        values: B=0, C=1.924084798, D=12.97715154, E=#DIV/0!
[124] A="Overall"
    B:E  =SUMPRODUCT(B103:B106,B120:B123)   <- as written in B124  fmt #,##0
        values: B=3.539282435, C=-6.789208288, D=-9.858942865, E=#DIV/0!
[126] A="Units of value attributed to 10K of DSW's spending"
    B:E  =B92-B124   <- as written in B126  fmt #,##0.00
        values: B=134.5573261, C=109.5648653, D=109.7441332, E=#DIV/0!
[127] A="Implied adjustment to account for leverage and funging"
    B:D  =SUM(B126/B92)-1   <- as written in B127  fmt 0%
        values: B=-0.02562903226, C=0.06605852482, D=0.09870274893
[128] A="Units of value per $10,000 donated, GiveDirectly"
    B:D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1ZWoQhJwsSkM01rvnDPrKd0wSG7aayK5RMiHdNAAKoL4/", "Main calcs!H92")*10000   <- Google-only formula recovered from the export wrapper, as in B128; the stored result is all the export keeps  fmt #,##0.0
        values: B=33.54557974, C=33.54557974, D=33.54557974
    E  entered values: E=33.5  fmt #,##0.0
[129] A="Final cost-effectiveness estimate, after adjustments"
    B:E  =B126/B128   <- as written in B129  fmt #,##0.0
        values: B=4.011179032, C=3.266149106, D=3.271493117, E=#DIV/0!
[131] A="Contribution of each outcome to overall cost-effectiveness"
[132] A="Percent of cost-effectiveness coming from under-5 mortality reduction"
    B:E  =B13/(B$13+B$29+B$39+B$52)   <- as written in B132  fmt 0%
        values: B=0.4567552496, C=0.3832127569, D=0.4686585675, E=#DIV/0!
[133] A="Percent of cost-effectiveness coming from over-5 mortality reduction"
    B:E  =B29/(B$13+B$29+B$39+B$52)   <- as written in B133  fmt 0%
        values: B=0.2082447575, C=0.333056718, D=0.2596132048, E=#DIV/0!
[134] A="Percent of cost-effectiveness coming from morbidity reduction"
    B:E  =B39/(B$13+B$29+B$39+B$52)   <- as written in B134  fmt 0%
        values: B=0.02759798719, C=0.03772315265, D=0.02808205445, E=#DIV/0!
[135] A="Percent of cost-effectiveness coming from development effects"
    B:E  =B$52/(B$13+B$29+B$39+B$52)   <- as written in B135  fmt 0%
        values: B=0.3074020057, C=0.2460073724, D=0.2436461732, E=#DIV/0!
[137] A="Deaths averted"
[138] A="Costs projected, 2022 to 2023, whole program" [note]
    B  =6579522   <- as written in B138  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=6579522
    C  =SUM(6502407+5516885)   <- as written in C138  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=12019292
    D  =SUM(6042914+5366822)   <- as written in D138  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: D=11409736
    E  =SUM(B138:D138)   <- as written in E138  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: E=30008550
[139] A="Spending per country, 2022 through 2023, costs attributed to GiveWell" [note]
    B:E  =SUM(64723380/77416486)*B138   <- as written in B139  fmt "$"#,##0
        values: B=5500752.161, C=10048624.57, D=9539010.578, E=25088387.31
[140] A="Deaths averted, 2022 through 2023"
    B:D  =SUM(B11+B26)/100000/B57*SUM(1+B89)*SUM(1+B127)*B139   <- as written in B140  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=452.267178, C=753.9213475, D=710.4393261
    E  =SUM(B140:D140)   <- as written in E140  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=1916.627852
```
