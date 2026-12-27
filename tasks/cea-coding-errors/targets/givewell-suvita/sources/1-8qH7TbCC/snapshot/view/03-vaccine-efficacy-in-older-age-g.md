# Vaccine efficacy in older age g

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="India" | C="Bihar" | D="Maharashtra"
[2] A="Probability of death from diseases prevented by vaccine, under 5, after the recommended age of vaccination"
[3] A="PCV vaccine (three doses)"
    B:D  =SUM('Probability of death'!B12,'Probability of death'!B32)   <- as written in B3  fmt 0.00%
        values: B=0.001489254702, C=0.001946530416, D=0.0005288063543
[4] A="DTP vaccine (three doses)"
    B:D  =SUM('Probability of death'!B46,'Probability of death'!B53,'Probability of death'!B60)   <- as written in B4  fmt 0.00%
        values: B=0.0006438859744, C=0.0006902209066, D=0.0004860894593
[5] A="HiB vaccine (three doses)"
    B:D  =SUM('Probability of death'!B18,'Probability of death'!B39)   <- as written in B5  fmt 0.00%
        values: B=8.428844347e-05, C=0.0001095870243, D=2.99099156e-05
[6] A="Measles vaccine"
    B:D  ='Probability of death'!B67   <- as written in B6  fmt 0.00%
        values: B=0.000131667561, C=0.0002299598323, D=7.530065468e-05
[7] A="BCG vaccine"
    B:D  ='Probability of death'!B74   <- as written in B7  fmt 0.00%
        values: B=0.0002131895141, C=0.0002431095397, D=8.108497569e-05
[8] A="Rotavirus vaccine (two doses)"
    B:D  ='Probability of death'!B87   <- as written in B8  fmt 0.00%
        values: B=7.339625139e-05, C=6.785240096e-05, D=3.758447267e-05
[9] A="Probability of death from diseases prevented by vaccine, 5-14 years"
[10] A="PCV vaccine (three doses)"
    B:D  =sum('Probability of death'!B13,'Probability of death'!B33)   <- as written in B10  fmt 0.00%
        values: B=0.0002023624819, C=0.0002099532027, D=0.0001581965727
[11] A="DTP vaccine (three doses)"
    B:D  =sum('Probability of death'!B47,'Probability of death'!B54,'Probability of death'!B61)   <- as written in B11  fmt 0.00%
        values: B=5.262428782e-05, C=5.658028428e-05, D=4.259007624e-05
[12] A="HiB vaccine (three doses)"
    B:D  =sum('Probability of death'!B19,'Probability of death'!B40)   <- as written in B12  fmt 0.00%
        values: B=1.174463825e-05, C=1.180862318e-05, D=9.065667237e-06
[13] A="Measles vaccine"
    B:D  ='Probability of death'!B68   <- as written in B13  fmt 0.00%
        values: B=2.51570647e-05, C=4.18075818e-05, D=1.366063625e-05
[14] A="BCG vaccine"
    B:D  ='Probability of death'!B75   <- as written in B14  fmt 0.00%
        values: B=0.0001138596986, C=0.0001045575632, D=8.272780617e-05
[15] A="Rotavirus vaccine (two doses)"
    B:D  ='Probability of death'!B88   <- as written in B15  fmt 0.00%
        values: B=2.366592836e-05, C=1.830220043e-05, D=2.096924766e-05
[16] A="Probability of death from diseases prevented by vaccine, 15-49 years"
[17] A="PCV vaccine (three doses)"
    B:D  =sum('Probability of death'!B14,'Probability of death'!B34)   <- as written in B17  fmt 0.00%
        values: B=0.0007163814913, C=0.000672675308, D=0.0006025113542
[18] A="DTP vaccine (three doses)"
    B:D  =sum('Probability of death'!B48,'Probability of death'!B55,'Probability of death'!B62)   <- as written in B18  fmt 0.00%
        values: B=6.988897929e-05, C=9.000167452e-05, D=3.910539811e-05
[19] A="HiB vaccine (three doses)"
    B:D  =sum('Probability of death'!B20,'Probability of death'!B41)   <- as written in B19  fmt 0.00%
        values: B=4.130207891e-05, C=3.787190852e-05, D=3.433214829e-05
[20] A="Measles vaccine"
    B:D  ='Probability of death'!B69   <- as written in B20  fmt 0.00%
        values: B=5.844890824e-06, C=1.052607029e-05, D=3.121189408e-06
[21] A="BCG vaccine"
    B:D  ='Probability of death'!B76   <- as written in B21  fmt 0.00%
        values: B=0.006480687507, C=0.005009024552, D=0.005267975653
[22] A="Rotavirus vaccine (two doses)"
    B:D  ='Probability of death'!B89   <- as written in B22  fmt 0.00%
        values: B=8.952297687e-05, C=7.646451194e-05, D=7.928798623e-05
[23] A="Probability of death from diseases prevented by vaccine, 50 to 74 years"
[24] A="PCV vaccine (three doses)"
    B:D  =sum('Probability of death'!B15,'Probability of death'!B35)   <- as written in B24  fmt 0.00%
        values: B=0.00737085957, C=0.006136478712, D=0.006283054834
[25] A="DTP vaccine (three doses)"
    B:D  =sum('Probability of death'!B49,'Probability of death'!B56,'Probability of death'!B63)   <- as written in B25  fmt 0.00%
        values: B=0.0001124705373, C=0.0001741742804, D=5.432153674e-05
[26] A="HiB vaccine (three doses)"
    B:D  =sum('Probability of death'!B21,'Probability of death'!B42)   <- as written in B26  fmt 0.00%
        values: B=0.0004142431169, C=0.0003433358159, D=0.0003523328294
[27] A="Measles vaccine"
    B:D  ='Probability of death'!B70   <- as written in B27  fmt 0.00%
        values: B=4.277201917e-07, C=8.428058589e-07, D=2.519643443e-07
[28] A="BCG vaccine"
    B:D  ='Probability of death'!B77   <- as written in B28  fmt 0.00%
        values: B=0.02071637462, C=0.02091045589, D=0.01555792211
[29] A="Rotavirus vaccine (two doses)"
    B:D  ='Probability of death'!B90   <- as written in B29  fmt 0.00%
        values: B=0.0008238379965, C=0.0007040008397, D=0.0007640843643
[30] A="Percent of all vaccine-preventable deaths from diseases targeted by vaccine, under 5, after the recommended age of vaccination"
[31] A="PCV vaccine (three doses)"
    B:D  =B3/SUM(B3:B8)   <- as written in B31  fmt 0%
        values: B=0.5650357098, C=0.5921437139, D=0.4268781651
[32] A="DTP vaccine (three doses)"
    B:D  =B4/SUM(B3:B8)   <- as written in B32  fmt 0%
        values: B=0.2442957327, C=0.2099684484, D=0.3923950134
[33] A="HiB vaccine (three doses)"
    B:D  =B5/SUM(B3:B8)   <- as written in B33  fmt 0%
        values: B=0.03197974156, C=0.03333688858, D=0.02414473613
[34] A="Measles vaccine"
    B:D  =B6/SUM(B3:B8)   <- as written in B34  fmt 0%
        values: B=0.04995577567, C=0.06995486331, D=0.06078634465
[35] A="BCG vaccine"
    B:D  =B7/SUM(B3:B8)   <- as written in B35  fmt 0%
        values: B=0.08088588761, C=0.07395506618, D=0.06545572942
[36] A="Rotavirus vaccine (two doses)"
    B:D  =B8/SUM(B3:B8)   <- as written in B36  fmt 0%
        values: B=0.02784715264, C=0.02064101972, D=0.03034001124
[37] A="Percent of all vaccine-preventable deaths from diseases targeted by vaccine, 5-14 years"
[38] A="PCV vaccine (three doses)"
    B:D  =B10/SUM(B10:B15)   <- as written in B38  fmt 0%
        values: B=0.4712525325, C=0.4739248792, D=0.4834710726
[39] A="DTP vaccine (three doses)"
    B:D  =B11/SUM(B10:B15)   <- as written in B39  fmt 0%
        values: B=0.122549045, C=0.1277180059, D=0.1301612892
[40] A="HiB vaccine (three doses)"
    B:D  =B12/SUM(B10:B15)   <- as written in B40  fmt 0%
        values: B=0.02735037871, C=0.02665546531, D=0.02770595967
[41] A="Measles vaccine"
    B:D  =B13/SUM(B10:B15)   <- as written in B41  fmt 0%
        values: B=0.05858462664, C=0.09437175949, D=0.04174883405
[42] A="BCG vaccine"
    B:D  =B14/SUM(B10:B15)   <- as written in B42  fmt 0%
        values: B=0.2651512809, C=0.2360165497, D=0.2528278616
[43] A="Rotavirus vaccine (two doses)"
    B:D  =B15/SUM(B10:B15)   <- as written in B43  fmt 0%
        values: B=0.05511213624, C=0.04131334037, D=0.06408498292
[44] A="Percent of all vaccine-preventable deaths from diseases targeted by vaccine, 15-49 years"
[45] A="PCV vaccine (three doses)"
    B:D  =B17/SUM(B17:B22)   <- as written in B45  fmt 0%
        values: B=0.09676087165, C=0.1140792002, D=0.09997975241
[46] A="DTP vaccine (three doses)"
    B:D  =B18/SUM(B17:B22)   <- as written in B46  fmt 0%
        values: B=0.00943982869, C=0.01526341003, D=0.006489086046
[47] A="HiB vaccine (three doses)"
    B:D  =B19/SUM(B17:B22)   <- as written in B47  fmt 0%
        values: B=0.005578627037, C=0.006422707929, D=0.005697020748
[48] A="Measles vaccine"
    B:D  =B20/SUM(B17:B22)   <- as written in B48  fmt 0%
        values: B=0.0007894630692, C=0.001785119308, D=0.0005179250848
[49] A="BCG vaccine"
    B:D  =B21/SUM(B17:B22)   <- as written in B49  fmt 0%
        values: B=0.8753394381, C=0.8494819238, D=0.8741592965
[50] A="Rotavirus vaccine (two doses)"
    B:D  =B22/SUM(B17:B22)   <- as written in B50  fmt 0%
        values: B=0.01209177147, C=0.01296763871, D=0.01315691925
[51] A="Percent of all vaccine-preventable deaths from diseases targeted by vaccine, 50 to 74 years"
[52] A="PCV vaccine (three doses)"
    B:D  =B24/SUM(B24:B29)   <- as written in B52  fmt 0%
        values: B=0.2503840648, C=0.2170722743, D=0.2730342286
[53] A="DTP vaccine (three doses)"
    B:D  =B25/SUM(B24:B29)   <- as written in B53  fmt 0%
        values: B=0.003820562586, C=0.006161254514, D=0.002360577661
[54] A="HiB vaccine (three doses)"
    B:D  =B26/SUM(B24:B29)   <- as written in B54  fmt 0%
        values: B=0.01407161192, C=0.0121451878, D=0.01531085194
[55] A="Measles vaccine"
    B:D  =B27/SUM(B24:B29)   <- as written in B55  fmt 0%
        values: B=1.452942078e-05, C=2.981347987e-05, D=1.094927423e-05
[56] A="BCG vaccine"
    B:D  =B28/SUM(B24:B29)   <- as written in B56  fmt 0%
        values: B=0.7037239055, C=0.7396880896, D=0.6760796102
[57] A="Rotavirus vaccine (two doses)"
    B:D  =B29/SUM(B24:B29)   <- as written in B57  fmt 0%
        values: B=0.02798532577, C=0.02490338035, D=0.03320378232
[58] A="Weighted vaccine efficacy and risk ratios"
[59] A="Weighted vaccine efficacy, under age 5, after the recommended age of vaccination"
    B:D  =sumproduct(B31:B36,'Vaccine efficacy'!B$3:B$8)   <- as written in B59  fmt 0.00
        values: B=0.6831776192, C=0.6789714084, D=0.7182619988
[60] A="Weighted vaccine efficacy, 5-14 years"
    B:D  =sumproduct(B38:B43,'Vaccine efficacy'!B$3:B$8)   <- as written in B60  fmt 0.00
        values: B=0.6992220813, C=0.7038512359, D=0.6923368754
[61] A="Weighted vaccine efficacy, 15-49 years"
    B:D  =sumproduct(B45:B50,'Vaccine efficacy'!B$3:B$8)   <- as written in B61  fmt 0.00
        values: B=0.8188970167, C=0.8137959215, D=0.8176384669
[62] A="Weighted vaccine efficacy, 50-74 years"
    B:D  =sumproduct(B52:B57,'Vaccine efficacy'!B$3:B$8)   <- as written in B62  fmt 0.00
        values: B=0.7710216715, C=0.7812521994, D=0.7628483518
[63] A="Weighted risk ratio, under age 5, after the recommended age of vaccination"
    B:D  =1-B59   <- as written in B63  fmt 0.00
        values: B=0.3168223808, C=0.3210285916, D=0.2817380012
[64] A="Weighted risk ratio, 5-14 years"
    B:D  =1-B60   <- as written in B64  fmt 0.00
        values: B=0.3007779187, C=0.2961487641, D=0.3076631246
[65] A="Weighted risk ratio, 15-49 years"
    B:D  =1-B61   <- as written in B65  fmt 0.00
        values: B=0.1811029833, C=0.1862040785, D=0.1823615331
[66] A="Weighted risk ratio, 50-74 years"
    B:D  =1-B62   <- as written in B66  fmt 0.00
        values: B=0.2289783285, C=0.2187478006, D=0.2371516482
```
