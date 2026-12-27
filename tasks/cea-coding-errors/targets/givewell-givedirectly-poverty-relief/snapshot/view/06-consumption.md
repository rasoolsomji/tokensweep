# Consumption

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="What is this? This tab constructs an investment returns function given assumptions about amount invested and ROI"
[3] A="Consumption returns assumptions" | B="Kenya" | C="Malawi" | D="Mozambique" | E="Rwanda" | F="Uganda"
[4] A="Amount of transfer invested" [note]
    B:F  ='New CEA'!B15   <- as written in B4  fmt 0%
        values: B=0.43, C=0.43, D=0.43, E=0.43, F=0.43
[5] A="Year 2 ROI"
    B:F  entered values: B=0.4, C=0.4, D=0.4, E=0.4, F=0.4  fmt 0%
[6] A="Decay in consumption returns"
    B  entered values: B=-0.2  fmt 0%
    C:F  =$B6   <- as written in C6  fmt 0%
        values: C=-0.2, D=-0.2, E=-0.2, F=-0.2
[7] A="Counterfactual growth in recipient consumption"
    B:F  =Baseline!B15   <- as written in B7  fmt 0%
        values: B=0.02, C=0.01, D=0.01, E=0.02, F=0.02
[8] A="Moral weights"
[9] A="Discount rate"
    B  entered values: B=0.04  fmt 0%
[10] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  ='New CEA'!$B$20   <- as written in B10  fmt #,##0.00
        values: B=1.442695041
[12] A="Kenya"
    B  entered values: B=2024
    C:K  =B12+1   <- as written in C12
        values: C=2025, D=2026, E=2027, F=2028, G=2029, H=2030, I=2031, J=2032, K=2033
[13] A="Number of people reached"
    B  ='New CEA'!B12   <- as written in B13  fmt #,##0
        values: B=4078.612717
[14] A="Transfer size per person"
    B  ='New CEA'!B11   <- as written in B14  fmt "$"#,##0
        values: B=487.899622
[15] A="Year 1 increase in consumption"
    B  =B14*(1-B$4)   <- as written in B15  fmt "$"#,##0
        values: B=278.1027846
[16] A="Amount invested/saved"
    B  =B14-B15   <- as written in B16  fmt "$"#,##0
        values: B=209.7968375
[17] A="Baseline/counterfactual consumption"
    B  ='New CEA'!$B$14   <- as written in B17  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=651.9660358
    C:K  =B17*(1+$B$7)   <- as written in C17  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=665.0053566, D=678.3054637, E=691.871573, F=705.7090044, G=719.8231845, H=734.2196482, I=748.9040412, J=763.882122, K=779.1597644
[18] A="Counterfactual increase in consumption"
    B  =B15   <- as written in B18  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=278.1027846
    C  =B16*$B$5   <- as written in C18  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=83.91873499
    D:K  =C18*(1+$B$6)   <- as written in D18  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=67.13498799, E=53.70799039, F=42.96639231, G=34.37311385, H=27.49849108, I=21.99879287, J=17.59903429, K=14.07922743
[19] A="Increase in ln(consumption)"
    B:K  =ln(B17+B18)-ln(B17)   <- as written in B19  fmt 0.00
        values: B=0.3552661155, C=0.1188425364, D=0.0943775311, E=0.07476150314, F=0.0591025299, G=0.046647072, H=0.03676835922, I=0.02895148035, J=0.02277755065, K=0.01790843914
[20] A="Discounted increase in ln(consumption)"
    B:K  =B19/(1+$B$9)^(B$12-2024)   <- as written in B20  fmt 0.00
        values: B=0.3552661155, C=0.1142716696, D=0.08725733275, E=0.06646270406, F=0.05052109026, G=0.03834049293, H=0.02905856838, I=0.02200074563, J=0.01664333316, K=0.01258223179
[21] A="Discounted units of value"
    B:K  =B20*$B$10   <- as written in B21  fmt #,##0.00
        values: B=0.5125406631, C=0.164859171, D=0.1258857212, E=0.09588541356, F=0.07288652638, G=0.05531363901, H=0.0419226525, I=0.03174036662, J=0.02401125421, K=0.01815232341
[22] A="Total units of value given people reached"
    B:K  =B21*$B$13   <- as written in B22  fmt #,##0
        values: B=2090.454866, C=672.3967115, D=513.4391035, E=391.0794671, F=297.2759134, G=225.6029115, H=170.9862636, I=129.4566629, J=97.93260676, K=74.0362971
[23] A="Year 2-10 consumption gains (as % of year 1 consumption gains)"
    B  =SUM(C22:K22)/B22   <- as written in B23  fmt 0%
        values: B=1.230452749
[24] A="Relative consumption gains (%)"
    B:K  =B18/B17   <- as written in B24  fmt 0%
        values: B=0.4265602336, C=0.12619257, D=0.09897456468, E=0.07762710956, F=0.0608840075, G=0.04775216274, H=0.03745267666, I=0.02937464836, J=0.02303893989, K=0.01806975678
[26] A="Malawi"
    B  entered values: B=2024
    C:K  =B26+1   <- as written in C26
        values: C=2025, D=2026, E=2027, F=2028, G=2029, H=2030, I=2031, J=2032, K=2033
[27] A="Number of people reached"
    B  ='New CEA'!C12   <- as written in B27  fmt #,##0
        values: B=3780
[28] A="Transfer size per person"
    B  ='New CEA'!C11   <- as written in B28  fmt "$"#,##0
        values: B=651.4636114
[29] A="Year 1 increase in consumption"
    B  =B28*(1-C$4)   <- as written in B29  fmt "$"#,##0
        values: B=371.3342585
[30] A="Amount invested/saved"
    B  =B28-B29   <- as written in B30  fmt "$"#,##0
        values: B=280.1293529
[31] A="Baseline/counterfactual consumption"
    B  ='New CEA'!C14   <- as written in B31  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=469.9848552
    C  =B31*(1+$C$7)   <- as written in C31  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=474.6847038
    D:K  =C31*(1+$B$7)   <- as written in D31  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=484.1783979, E=493.8619658, F=503.7392051, G=513.8139892, H=524.090269, I=534.5720744, J=545.2635159, K=556.1687862
[32] A="Counterfactual increase in consumption"
    B  =B29   <- as written in B32  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=371.3342585
    C  =B30*$C$5   <- as written in C32  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=112.0517412
    D:K  =C32*(1+$C$6)   <- as written in D32  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=89.64139293, E=71.71311435, F=57.37049148, G=45.89639318, H=36.71711455, I=29.37369164, J=23.49895331, K=18.79916265
[33] A="Increase in ln(consumption)"
    B:K  =ln(B31+B32)-ln(B31)   <- as written in B33  fmt 0.00
        values: B=0.5822705623, C=0.2119249304, D=0.1698619643, E=0.1355869978, F=0.10785774, G=0.08555816438, H=0.06771356316, I=0.05349152146, J=0.04219370069, K=0.03324247762
[34] A="Discounted increase in ln(consumption)"
    B:K  =B33/(1+$B$9)^(B$12-2024)   <- as written in B34  fmt 0.00
        values: B=0.5822705623, C=0.2037739716, D=0.1570469344, E=0.1205363473, F=0.0921972482, G=0.07032257451, H=0.05351501255, I=0.04064916001, J=0.03083052381, K=0.02335572384
[35] A="Discounted units of value"
    B:K  =B34*$B$10   <- as written in B35  fmt #,##0.00
        values: B=0.8400388527, C=0.2939836982, D=0.2265708335, E=0.1738971905, F=0.1330125128, G=0.1014540295, H=0.07720584322, I=0.05864434157, J=0.0444790438, K=0.03369518695
[36] A="Total units of value given people reached"
    B:K  =B35*$B$13   <- as written in B36  fmt #,##0
        values: B=3426.193147, C=1199.04565, D=924.0946827, E=709.2592926, F=542.5065261, G=413.7916949, H=314.892734, I=239.1875573, J=181.4127937, K=137.429618
[37] A="Year 2-10 consumption gains (as % of year 1 consumption gains)"
    B  =SUM(C36:K36)/B36   <- as written in B37  fmt 0%
        values: B=1.360583116
[39] A="Mozambique"
    B  entered values: B=2024
    C:K  =B39+1   <- as written in C39
        values: C=2025, D=2026, E=2027, F=2028, G=2029, H=2030, I=2031, J=2032, K=2033
[40] A="Number of people reached"
    B  ='New CEA'!D12   <- as written in B40  fmt #,##0
        values: B=3300
[41] A="Transfer size per person"
    B  ='New CEA'!D11   <- as written in B41  fmt "$"#,##0
        values: B=639.0874636
[42] A="Year 1 increase in consumption"
    B  =B41*(1-D$4)   <- as written in B42  fmt "$"#,##0
        values: B=364.2798543
[43] A="Amount invested/saved"
    B  =B41-B42   <- as written in B43  fmt "$"#,##0
        values: B=274.8076093
[44] A="Baseline/counterfactual consumption"
    B  ='New CEA'!D14   <- as written in B44  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=449.7814891
    C:K  =B44*(1+$D$7)   <- as written in C44  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=454.279304, D=458.822097, E=463.410318, F=468.0444212, G=472.7248654, H=477.452114, I=482.2266352, J=487.0489015, K=491.9193905
[45] A="Counterfactual increase in consumption"
    B  =B42   <- as written in B45  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=364.2798543
    C  =B43*$D$5   <- as written in C45  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=109.9230437
    D:K  =C45*(1+$D$6)   <- as written in D45  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=87.93843499, E=70.35074799, F=56.28059839, G=45.02447872, H=36.01958297, I=28.81566638, J=23.0525331, K=18.44202648
[46] A="Increase in ln(consumption)"
    B:K  =ln(B44+B45)-ln(B44)   <- as written in B46  fmt 0.00
        values: B=0.5932738385, C=0.2167007438, D=0.1753483756, E=0.1413354193, F=0.1135485499, G=0.09097769415, H=0.0727310399, I=0.05803816768, J=0.04624506552, K=0.03680427286
[47] A="Discounted increase in ln(consumption)"
    B:K  =B46/(1+$B$9)^(B$12-2024)   <- as written in B47  fmt 0.00
        values: B=0.5932738385, C=0.2083660998, D=0.1621194301, E=0.1256466731, F=0.09706177637, G=0.07477703293, H=0.0574803973, I=0.04410423747, J=0.0337908164, K=0.02585819393
[48] A="Discounted units of value"
    B:K  =B47*$B$10   <- as written in B48  fmt #,##0.00
        values: B=0.8559132247, C=0.3006087389, D=0.2338888978, E=0.1812698322, F=0.1400305434, G=0.1078804546, H=0.08292668414, I=0.06362896468, J=0.04874984325, K=0.03730548814
[49] A="Total units of value given people reached"
    B:K  =B48*$B$13   <- as written in B49  fmt #,##0
        values: B=3490.938563, C=1226.066625, D=953.9422329, E=739.3294426, F=571.1303552, G=440.0025939, H=338.2258285, I=259.5179045, J=198.8317306, K=152.1546383
[50] A="Year 2-10 consumption gains (as % of year 1 consumption gains)"
    B  =SUM(C49:K49)/B49   <- as written in B50  fmt 0%
        values: B=1.397676087
[52] A="Rwanda"
    B  entered values: B=2024
    C:K  =B52+1   <- as written in C52
        values: C=2025, D=2026, E=2027, F=2028, G=2029, H=2030, I=2031, J=2032, K=2033
[53] A="Number of people reached"
    B  ='New CEA'!E12   <- as written in B53  fmt #,##0
        values: B=3322.727273
[54] A="Transfer size per person"
    B  ='New CEA'!E11   <- as written in B54  fmt "$"#,##0
        values: B=714.7502831
[55] A="Year 1 increase in consumption"
    B  =B54*(1-E$4)   <- as written in B55  fmt "$"#,##0
        values: B=407.4076614
[56] A="Amount invested/saved"
    B  =B54-B55   <- as written in B56  fmt "$"#,##0
        values: B=307.3426217
[57] A="Baseline/counterfactual consumption"
    B  ='New CEA'!E14   <- as written in B57  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=532.6413912
    C:K  =B57*(1+$E$7)   <- as written in C57  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=543.294219, D=554.1601034, E=565.2433055, F=576.5481716, G=588.079135, H=599.8407177, I=611.8375321, J=624.0742827, K=636.5557683
[58] A="Counterfactual increase in consumption"
    B  =B55   <- as written in B58  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=407.4076614
    C  =B56*$E$5   <- as written in C58  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=122.9370487
    D:K  =C58*(1+$E$6)   <- as written in D58  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: D=98.34963895, E=78.67971116, F=62.94376893, G=50.35501514, H=40.28401211, I=32.22720969, J=25.78176775, K=20.6254142
    L  =B58/sum(B58:K58)   <- as written in L58  (pattern 4 of 4 in this row)
        values: L=0.4336009538
[59] A="Increase in ln(consumption)"
    B:K  =ln(B57+B58)-ln(B57)   <- as written in B59  fmt 0.00
        values: B=0.5680836718, C=0.2039858461, D=0.1633724296, E=0.130322912, F=0.1036151232, G=0.08215701586, H=0.06499889823, I=0.05133247494, J=0.04048147345, K=0.03188772163
[60] A="Discounted increase in ln(consumption)"
    B:K  =B59/(1+$B$9)^(B$12-2024)   <- as written in B60  fmt 0.00
        values: B=0.5680836718, C=0.1961402366, D=0.1510469948, E=0.1158565942, F=0.0885706416, G=0.06752707835, H=0.05136957343, I=0.03900846211, J=0.02957941613, K=0.02240389025
[61] A="Discounted units of value"
    B:K  =B60*$B$10   <- as written in B61  fmt #,##0.00
        values: B=0.8195714961, C=0.2829705467, D=0.2179147504, E=0.1671457339, F=0.1277804254, G=0.09742098106, H=0.07411062883, I=0.05627731483, J=0.04267407697, K=0.03232198136
[62] A="Total units of value given people reached"
    B:K  =B61*$B$13   <- as written in B62  fmt #,##0
        values: B=3342.714726, C=1154.12727, D=888.789872, E=681.7227158, F=521.166868, G=397.3424522, H=302.2685532, I=229.5333719, J=174.051033, K=131.8288442
[63] A="Year 2-10 consumption gains (as % of year 1 consumption gains)"
    B  =SUM(C62:K62)/B62   <- as written in B63  fmt 0%
        values: B=1.340476633
[65] A="Uganda"
    B  entered values: B=2024
    C:K  =B65+1   <- as written in C65
        values: C=2025, D=2026, E=2027, F=2028, G=2029, H=2030, I=2031, J=2032, K=2033
[66] A="Number of people reached"
    B  ='New CEA'!F12   <- as written in B66  fmt #,##0
        values: B=3568.586387
[67] A="Transfer size per person"
    B  ='New CEA'!F11   <- as written in B67  fmt "$"#,##0
        values: B=589.3137785
[68] A="Year 1 increase in consumption"
    B  =B67*(1-F$4)   <- as written in B68  fmt "$"#,##0
        values: B=335.9088537
[69] A="Amount invested/saved"
    B  =B67-B68   <- as written in B69  fmt "$"#,##0
        values: B=253.4049247
[70] A="Baseline/counterfactual consumption"
    B  ='New CEA'!F14   <- as written in B70  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=625.5532756
    C:K  =B70*(1+$F$7)   <- as written in C70  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=638.0643411, D=650.8256279, E=663.8421405, F=677.1189833, G=690.661363, H=704.4745902, I=718.564082, J=732.9353637, K=747.5940709
[71] A="Counterfactual increase in consumption"
    B  =B68   <- as written in B71  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=335.9088537
    C  =B69*$F$5   <- as written in C71  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=101.3619699
    D:K  =C71*(1+$F$6)   <- as written in D71  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=81.08957592, E=64.87166074, F=51.89732859, G=41.51786287, H=33.2142903, I=26.57143224, J=21.25714579, K=17.00571663
[72] A="Increase in ln(consumption)"
    B:K  =ln(B70+B71)-ln(B70)   <- as written in B72  fmt 0.00
        values: B=0.4298186781, C=0.1474355037, D=0.1174229118, E=0.09323668303, F=0.07384909918, G=0.05837569245, H=0.04606990173, I=0.03631121001, J=0.02859013554, K=0.02249239867
[73] A="Discounted increase in ln(consumption)"
    B:K  =B72/(1+$B$9)^(B$12-2024)   <- as written in B73  fmt 0.00
        values: B=0.4298186781, C=0.1417649074, D=0.1085640827, E=0.08288707171, F=0.06312651948, G=0.047980564, H=0.03640971254, I=0.02759353531, J=0.020890532, K=0.01580286096
[74] A="Discounted units of value"
    B:K  =B73*$B$10   <- as written in B74  fmt #,##0.00
        values: B=0.6200972754, C=0.2045235289, D=0.1566248637, E=0.1195807673, F=0.09107231661, G=0.06922132175, H=0.05252811172, I=0.03980905655, J=0.03013866692, K=0.02279870914
[75] A="Total units of value given people reached"
    B:K  =B74*$B$13   <- as written in B75  fmt #,##0
        values: B=2529.136633, C=834.172266, D=638.8121609, E=487.7236382, F=371.4487087, G=282.3269631, H=214.2418244, I=162.3657243, J=122.9239501, K=92.98710502
[76] A="Year 2-10 consumption gains (as % of year 1 consumption gains)"
    B  =SUM(C75:K75)/B75   <- as written in B76  fmt 0%
        values: B=1.268022573
[77] A="Relative consumption gains (%)"
    B:K  =B71/B70   <- as written in B77  fmt 0%
        values: B=0.5369788103, C=0.1588585404, D=0.1245949336, E=0.09772151658, F=0.07664432673, G=0.06011319743, H=0.04714760583, I=0.03697851438, J=0.02900275637, K=0.0227472599
[79] A="Sense checks"
[81] A="What do our assumptions imply about the marginal propensity to consume?"
[82] B="Kenya" | C="Malawi" | D="Mozambique" | E="Rwanda" | F="Uganda"
[83] A="Implied marginal propensity to consume (year 2)"
    B  =SUM(B18:C18)/B14   <- as written in B83  (pattern 1 of 5 in this row)  fmt 0.00
        values: B=0.742
    C  =SUM(B32:C32)/B28   <- as written in C83  (pattern 2 of 5 in this row)  fmt 0.00
        values: C=0.742
    D  =SUM(B45:C45)/B41   <- as written in D83  (pattern 3 of 5 in this row)  fmt 0.00
        values: D=0.742
    E  =SUM(B58:C58)/B54   <- as written in E83  (pattern 4 of 5 in this row)  fmt 0.00
        values: E=0.742
    F  =SUM(B71:C71)/B67   <- as written in F83  (pattern 5 of 5 in this row)  fmt 0.00
        values: F=0.742
[84] A="MPC (year 1)"
    B  =B15/B14   <- as written in B84
        values: B=0.57
[86] A="How do our relative consumption gains compare to experimental estimates?"
[87] A="Kenya" | B="Year 1" | C="Year 2" | D="Year 3" | E="Year 4" | F="Year 5" | G="Year 6" | H="Year 7" | I="Year 8" | J="Year 9" | K="Year 10"
[88] A="GiveWell estimates"
    B:K  =B24   <- as written in B88  fmt 0%
        values: B=0.4265602336, C=0.12619257, D=0.09897456468, E=0.07762710956, F=0.0608840075, G=0.04775216274, H=0.03745267666, I=0.02937464836, J=0.02303893989, K=0.01806975678
[89] A="Egger et al."
    C,G  entered values: C=0.13, G=0.12  fmt 0%
[90] A="Haushofer and Shapiro"
    B  =36/157   <- as written in B90  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2292993631
    D  =17/187   <- as written in D90  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.09090909091
[91] A="Blattman et al. Uganda"
    E  =21.6/201   <- as written in E91  fmt 0%
        values: E=0.1074626866
    J  entered values: J=0.01  fmt 0%
[92] A="Blattman et al. Ethiopia"
    B,F  entered values: B=0.1, F=0  fmt 0%
```
