# Treatments by location

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="SCI" [note]
[2] A="Program area" | B="FY 2014-2015 actual treatments" | C="FY 2015-2016 actual treatments" | D="FY 2016-2017 actual treatments" | E="Planned treatments for April 2017 - March 2018" | F="Total treatments" | G="Weight"
[3] A="Burundi"
    B:E  entered values: B=698109, C=717141, D=0, E=951819  fmt #,##0
    F  =sum(B3:E3)   <- as written in F3  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=2367069
    G  =F3/F$21   <- as written in G3  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.01241836735
[4] A="Cote D'Ivoire"
    B:E  entered values: B=3072078, C=1409871, D=2045302, E=2625544  fmt #,##0
    F  =sum(B4:E4)   <- as written in F4  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=9152795
    G  =F4/F$21   <- as written in G4  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.04801835968
[5] A="DRC"
    B:E  entered values: B=2269788, C=1487821, D=5832884, E=11000000  fmt #,##0
    F  =sum(B5:E5)   <- as written in F5  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=20590493
    G  =F5/F$21   <- as written in G5  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1080240188
[6] A="Ethiopia"
    B  entered values: B=0
    C:E  entered values: C=8179236, D=9505147, E=16405436  fmt #,##0
    F  =sum(B6:E6)   <- as written in F6  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=34089819
    G  =F6/F$21   <- as written in G6  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1788456084
[7] A="Liberia"
    B  entered values: B=0
    C:E  entered values: C=0, D=502310, E=1362241  fmt #,##0
    F  =sum(B7:E7)   <- as written in F7  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=1864551
    G  =F7/F$21   <- as written in G7  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.009782004355
[8] A="Madagascar"
    B:E  entered values: B=151052, C=1278388, D=1491811, E=4460057  fmt #,##0
    F  =sum(B8:E8)   <- as written in F8  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=7381308
    G  =F8/F$21   <- as written in G8  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.03872459751
[9] A="Malawi"
    B:E  entered values: B=4305956, C=6188939, D=6012124, E=8480739  fmt #,##0
    F  =sum(B9:E9)   <- as written in F9  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=24987758
    G  =F9/F$21   <- as written in G9  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1310934148
[10] A="Mauritania"
    B  entered values: B=0
    C:E  entered values: C=0, D=131018, E=178734  fmt #,##0
    F  =sum(B10:E10)   <- as written in F10  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=309752
    G  =F10/F$21   <- as written in G10  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.001625053653
[11] A="Mozambique"
    B:E  entered values: B=4257365, C=4436484, D=8538326, E=7200000  fmt #,##0
    F  =sum(B11:E11)   <- as written in F11  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=24432175
    G  =F11/F$21   <- as written in G11  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1281786566
[12] A="Niger"
    B:E  entered values: B=1469666, C=89442, D=3574615, E=3585010  fmt #,##0
    F  =sum(B12:E12)   <- as written in F12  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=8718733
    G  =F12/F$21   <- as written in G12  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.04574113778
[13] A="Nigeria"
    B  entered values: B=0
    C:E  entered values: C=0, D=1098091, E=1600000  fmt #,##0
    F  =sum(B13:E13)   <- as written in F13  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=2698091
    G  =F13/F$21   <- as written in G13  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.01415500993
[14] A="Rwanda"
    B:E  entered values: B=309198, C=212224, D=0, E=0  fmt #,##0
    F  =sum(B14:E14)   <- as written in F14  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=521422
    G  =F14/F$21   <- as written in G14  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.002735539159
[15] A="Sudan"
    B  entered values: B=0
    C:E  entered values: C=3084874, D=3391100, E=7500000  fmt #,##0
    F  =sum(B15:E15)   <- as written in F15  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=13975974
    G  =F15/F$21   <- as written in G15  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.07332223068
[16] A="Tanzania"
    B:E  entered values: B=2100000, C=2920958, D=2423238, E=3950000  fmt #,##0
    F  =sum(B16:E16)   <- as written in F16  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=11394196
    G  =F16/F$21   <- as written in G16  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.0597774343
[17] A="Uganda"
    B:E  entered values: B=23017, C=890089, D=789052, E=6080504  fmt #,##0
    F  =sum(B17:E17)   <- as written in F17  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=7782662
    G  =F17/F$21   <- as written in G17  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.04083022324
[18] A="Yemen"
    B:E  entered values: B=7224480, C=356803, D=1318625, E=0  fmt #,##0
    F  =sum(B18:E18)   <- as written in F18  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=8899908
    G  =F18/F$21   <- as written in G18  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.04669163719
[19] A="Zambia"
    B:E  entered values: B=988023, C=0, D=759958, E=2426224  fmt #,##0
    F  =sum(B19:E19)   <- as written in F19  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=4174205
    G  =F19/F$21   <- as written in G19  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.02189915507
[20] A="Zanzibar"
    B:E  entered values: B=1610281, C=1499429, D=1825269, E=2334432  fmt #,##0
    F  =sum(B20:E20)   <- as written in F20  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=7269411
    G  =F20/F$21   <- as written in G20  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.03813755165
[21] A="Total"
    B:F  =SUM(B3:B20)   <- as written in B21  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=28479013, C=32751699, D=49238870, E=80140740, F=190610322
    G  =sum(G3:G20)   <- as written in G21  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[24] A="Deworm the World"
[25] A="Program area" | B="2013-2014 treatments" | C="2014-2015 treatments" | D="2015-2016 treatments" | E="2017-2020 projected treatments" [note] | F="Total treatments" | G="Proportion of total treatments" | H="Estimated proportion of total costs paid for by DtWI" [note] | I="Weight" | J="Proportion of 2017-2020 treatments" | K="Weight for 2017-2020 only"
[26] A="Bihar"
    B:D  entered values: B=16225546, C=15343670, D=34644288  fmt #,##0
    E  =168996327*(D26/sum(D$26:D$31))   <- as written in E26  (pattern 1 of 7 in this row)  fmt #,##0
        values: E=69307632.73
    F  =sum(B26:E26)   <- as written in F26  (pattern 2 of 7 in this row)  fmt #,##0
        values: F=135521136.7
    G  =F26/$F$35   <- as written in G26  (pattern 3 of 7 in this row)  fmt 0%
        values: G=0.3226124267
    H  =D42   <- as written in H26  (pattern 4 of 7 in this row)  fmt 0%
        values: H=0.5195663886
    I  =(G26*H26)/sumproduct($G$26:$G$34,$H$26:$H$34)   <- as written in I26  (pattern 5 of 7 in this row)  fmt 0%
        values: I=0.3014181156
    J  =E26/E$35   <- as written in J26  (pattern 6 of 7 in this row)  fmt 0%
        values: J=0.2864975059
    K  =(J26*H26)/sumproduct($J$26:$J$34,$H$26:$H$34)   <- as written in K26  (pattern 7 of 7 in this row)  fmt 0%
        values: K=0.2510780519
[27] A="Rajasthan"
    B:D  entered values: B=10842705, C=10311792, D=17580936  fmt #,##0
    E  =168996327*(D27/sum(D$26:D$31))   <- as written in E27  (pattern 1 of 7 in this row)  fmt #,##0
        values: E=35171542.72
    F  =sum(B27:E27)   <- as written in F27  (pattern 2 of 7 in this row)  fmt #,##0
        values: F=73906975.72
    G  =F27/$F$35   <- as written in G27  (pattern 3 of 7 in this row)  fmt 0%
        values: G=0.1759379338
    H  =D43   <- as written in H27  (pattern 4 of 7 in this row)  fmt 0%
        values: H=0.4126657229
    I  =(G27*H27)/sumproduct($G$26:$G$34,$H$26:$H$34)   <- as written in I27  (pattern 5 of 7 in this row)  fmt 0%
        values: I=0.1305584827
    J  =E27/E$35   <- as written in J27  (pattern 6 of 7 in this row)  fmt 0%
        values: J=0.1453888825
    K  =(J27*H27)/sumproduct($J$26:$J$34,$H$26:$H$34)   <- as written in K27  (pattern 7 of 7 in this row)  fmt 0%
        values: K=0.1011990537
[28] A="Delhi"
    B:C  entered values: B=2382517, C=2900755  fmt #,##0
    F  =sum(B28:E28)   <- as written in F28  (pattern 1 of 6 in this row)  fmt #,##0
        values: F=5283272
    G  =F28/$F$35   <- as written in G28  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.012576999
    H  =D41   <- as written in H28  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.4352941847
    I  =(G28*H28)/sumproduct($G$26:$G$34,$H$26:$H$34)   <- as written in I28  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.009844804624
    J  =E28/E$35   <- as written in J28  (pattern 5 of 6 in this row)  fmt 0%
        values: J=0
    K  =(J28*H28)/sumproduct($J$26:$J$34,$H$26:$H$34)   <- as written in K28  (pattern 6 of 6 in this row)  fmt 0%
        values: K=0
    D:E  EMPTY (no value, no formula)
[29] A="Madhya Pradesh"
    C:D  entered values: C=16502771, D=13888604  fmt #,##0
    E  =168996327*(D29/sum(D$26:D$31))   <- as written in E29  (pattern 1 of 7 in this row)  fmt #,##0
        values: E=27784847.68
    F  =sum(B29:E29)   <- as written in F29  (pattern 2 of 7 in this row)  fmt #,##0
        values: F=58176222.68
    G  =F29/$F$35   <- as written in G29  (pattern 3 of 7 in this row)  fmt 0%
        values: G=0.1384903701
    H  =D44   <- as written in H29  (pattern 4 of 7 in this row)  fmt 0%
        values: H=0.4018835708
    I  =(G29*H29)/sumproduct($G$26:$G$34,$H$26:$H$34)   <- as written in I29  (pattern 5 of 7 in this row)  fmt 0%
        values: I=0.1000845494
    J  =E29/E$35   <- as written in J29  (pattern 6 of 7 in this row)  fmt 0%
        values: J=0.1148544432
    K  =(J29*H29)/sumproduct($J$26:$J$34,$H$26:$H$34)   <- as written in K29  (pattern 7 of 7 in this row)  fmt 0%
        values: K=0.07785650593
[30] A="Chhattisgarh"
    D  =D55   <- as written in D30  (pattern 1 of 8 in this row)  fmt #,##0
        values: D=5537048
    E  =168996327*(D30/sum(D$26:D$31))   <- as written in E30  (pattern 2 of 8 in this row)  fmt #,##0
        values: E=11077141.76
    F  =sum(B30:E30)   <- as written in F30  (pattern 3 of 8 in this row)  fmt #,##0
        values: F=16614189.76
    G  =F30/$F$35   <- as written in G30  (pattern 4 of 8 in this row)  fmt 0%
        values: G=0.03955061331
    H  =D41   <- as written in H30  (pattern 5 of 8 in this row)  fmt 0%
        values: H=0.4352941847
    I  =(G30*H30)/sumproduct($G$26:$G$34,$H$26:$H$34)   <- as written in I30  (pattern 6 of 8 in this row)  fmt 0%
        values: I=0.0309587415
    J  =E30/E$35   <- as written in J30  (pattern 7 of 8 in this row)  fmt 0%
        values: J=0.0457896679
    K  =(J30*H30)/sumproduct($J$26:$J$34,$H$26:$H$34)   <- as written in K30  (pattern 8 of 8 in this row)  fmt 0%
        values: K=0.03361996178
[31] A="Uttar Pradesh"
    D  =D56   <- as written in D31  (pattern 1 of 8 in this row)  fmt #,##0
        values: D=12824054
    E  =168996327*(D31/sum(D$26:D$31))   <- as written in E31  (pattern 2 of 8 in this row)  fmt #,##0
        values: E=25655162.11
    F  =sum(B31:E31)   <- as written in F31  (pattern 3 of 8 in this row)  fmt #,##0
        values: F=38479216.11
    G  =F31/$F$35   <- as written in G31  (pattern 4 of 8 in this row)  fmt 0%
        values: G=0.09160101211
    H  =D41   <- as written in H31  (pattern 5 of 8 in this row)  fmt 0%
        values: H=0.4352941847
    I  =(G31*H31)/sumproduct($G$26:$G$34,$H$26:$H$34)   <- as written in I31  (pattern 6 of 8 in this row)  fmt 0%
        values: I=0.07170184777
    J  =E31/E$35   <- as written in J31  (pattern 7 of 8 in this row)  fmt 0%
        values: J=0.1060509452
    K  =(J31*H31)/sumproduct($J$26:$J$34,$H$26:$H$34)   <- as written in K31  (pattern 8 of 8 in this row)  fmt 0%
        values: K=0.07786535449
[32] A="Kenya" [note]
    B:E  entered values: B=6405462, C=6351491, D=6418934, E=16283178  fmt #,##0
    F  =sum(B32:E32)   <- as written in F32  (pattern 1 of 6 in this row)  fmt #,##0
        values: F=35459065
    G  =F32/$F$35   <- as written in G32  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.08441144521
    H  =D45   <- as written in H32  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.9015915561
    I  =(G32*H32)/sumproduct($G$26:$G$34,$H$26:$H$34)   <- as written in I32  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.1368542792
    J  =E32/E$35   <- as written in J32  (pattern 5 of 6 in this row)  fmt 0%
        values: J=0.06730990082
    K  =(J32*H32)/sumproduct($J$26:$J$34,$H$26:$H$34)   <- as written in K32  (pattern 6 of 6 in this row)  fmt 0%
        values: K=0.1023612646
[33] A="Pakistan"
    E  entered values: E=20838363  fmt #,##0
    F  =sum(B33:E33)   <- as written in F33  (pattern 1 of 6 in this row)  fmt #,##0
        values: F=20838363
    G  =F33/$F$35   <- as written in G33  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.04960639364
    H  =H32   <- as written in H33  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.9015915561
    I  =(G33*H33)/sumproduct($G$26:$G$34,$H$26:$H$34)   <- as written in I33  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.08042567249
    J  =E33/E$35   <- as written in J33  (pattern 5 of 6 in this row)  fmt 0%
        values: J=0.08613970484
    K  =(J33*H33)/sumproduct($J$26:$J$34,$H$26:$H$34)   <- as written in K33  (pattern 6 of 6 in this row)  fmt 0%
        values: K=0.1309966144
[34] A="Nigeria"
    E  entered values: E=35795696  fmt #,##0
    F  =sum(B34:E34)   <- as written in F34  (pattern 1 of 6 in this row)  fmt #,##0
        values: F=35795696
    G  =F34/$F$35   <- as written in G34  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.08521280614
    H  =H32   <- as written in H34  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.9015915561
    I  =(G34*H34)/sumproduct($G$26:$G$34,$H$26:$H$34)   <- as written in I34  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.1381535067
    J  =E34/E$35   <- as written in J34  (pattern 5 of 6 in this row)  fmt 0%
        values: J=0.1479689498
    K  =(J34*H34)/sumproduct($J$26:$J$34,$H$26:$H$34)   <- as written in K34  (pattern 6 of 6 in this row)  fmt 0%
        values: K=0.2250231933
[35] A="Total"
    B:G,I:K  =sum(B26:B34)   <- as written in B35  fmt #,##0
        values: B=35856230, C=51410479, D=90893864, E=241913564, F=420074137, G=1, I=1, J=1, K=1
    H  EMPTY (no value, no formula)
[38] A="Supplementary calculations"
[39] A="Estimated proportion of total costs paid for by DtWI in 2014-2015" [note]
[40] A="Location" | B="DtWI's cost" | C="Total cost" [note] | D="Portion paid by DtWI" [note]
[41] A="India — overall" [note]
    B:C  entered values: B=1602778, C=3682057  fmt "$"#,##0
    D  =B41/C41   <- as written in D41  fmt 0%
        values: D=0.4352941847
[42] A="Bihar" [note]
    B:C  entered values: B=488926, C=941027  fmt "$"#,##0
    D  =B42/C42   <- as written in D42  fmt 0%
        values: D=0.5195663886
[43] A="Rajasthan" [note]
    B:C  entered values: B=469881, C=1138648  fmt "$"#,##0
    D  =B43/C43   <- as written in D43  fmt 0%
        values: D=0.4126657229
[44] A="Madhya Pradesh" [note]
    B:C  entered values: B=643971, C=1602382  fmt "$"#,##0
    D  =B44/C44   <- as written in D44  fmt 0%
        values: D=0.4018835708
[45] A="Kenya" [note]
    B:C  entered values: B=3157187, C=3501793  fmt "$"#,##0
    D  =B45/C45   <- as written in D45  fmt 0%
        values: D=0.9015915561
[47] A="Sightsavers total treatments in Nigeria" [note]
[48] A="Location" | B="2017" | C="2018" | D="2019"
[49] A="Nigeria — 4 states project"
    B:D  entered values: B=2269079, C=2019917, D=3537995  fmt #,##0
[50] A="Nigeria - Benue State"
    B:D  entered values: B=1074108, C=904804, D=1128484  fmt #,##0
[51] A="Nigeria — Overall"
    B:D  =sum(B49:B50)   <- as written in B51  fmt #,##0
        values: B=3343187, C=2924721, D=4666479
[53] A="Estimated treatments in Chhattisgarh and Uttar Pradesh"
[54] A="Location" | B="February 2016 treatments" | C="August 2016 treatments" | D="Assumed total child-years of treatment"
[55] A="Chhattisgarh" [note]
    B:C  entered values: B=2321789, C=5537048  fmt #,##0
    D  =MAX(B55:C55)   <- as written in D55  fmt #,##0
        values: D=5537048
[56] A="Uttar Pradesh" [note]
    B:C  entered values: B=8240036, C=12824054  fmt #,##0
    D  =MAX(B56:C56)   <- as written in D56  fmt #,##0
        values: D=12824054
```
