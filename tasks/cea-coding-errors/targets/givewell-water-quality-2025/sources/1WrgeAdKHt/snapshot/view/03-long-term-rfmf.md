# Long term RFMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Summary"
[2] A="Note: this is a rough estimate of RFMF based on: (1) A list of countries where DSW would be >8x, based on under-5 mortality rates, all-age mortality rates, and under-5 enteric disease rates. This benchmarks on the Malawi program. See here for details. (2)% of rural population that DSW can target. Our best guess is 45%, based on maximum scale Evidence Action estimates reaching in Malawi, Uganda and…"
[3] B="DSW + ILC" | D="ILC only"
[4] A="All countries >8x, RFMF at scale, per year, $" | C="Calc" | D="-"
    B  =sumif(B11:B40, ">8",G11:G40)   <- as written in B4  fmt "$"#,##0
        values: B=170912136.5
[5] A="All countries >8x, scale-up cost, one-off, $" | C="Calc" | D="-"
    B  =sumif(B11:B40, ">8",H11:H40)   <- as written in B5  fmt "$"#,##0
        values: B=461011979.2
[6] A="All countries >9x, RFMF at scale, per year, $" | C="Calc" | E="See here for our estimate that ILC makes up 20% of DSW and ILC combined RFMF" [note]
    B  =sumif(B11:B40, ">9",G11:G40)   <- as written in B6  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=167790585.6
    D  =B6*0.2   <- as written in D6  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=33558117.12
[7] A="All countries >9x, scale-up cost, one-off, $" | C="Calc" | E="See here for our estimate that ILC makes up 20% of DSW and ILC combined RFMF" [note]
    B  =sumif(B11:B40, ">9",H11:H40)   <- as written in B7  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=452592025
    D  =B7*0.2   <- as written in D7  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=90518405
[9] A="Calculations"
[10] A="Country" | B="Cost-effectiveness" [note] | C="Population (2019)" [note] | D="% of population that is rural" [note] | E="% of rural population that DSW can target" | F="Total market, people, per country" | G="Recurring costs, by country, per year" [note] | H="One-off costs, by country" [note]
[11] A="Chad"
    B  entered values: B=35.7652933  fmt 0.0
    C  entered values: C=15946882  fmt #,##0
    D  entered values: D=77
    E  ='Long term RFMF'!B44   <- as written in E11  (pattern 1 of 4 in this row)  fmt 0%
        values: E=0.4461283133
    F  =C11*D11/100*$E$11   <- as written in F11  (pattern 2 of 4 in this row)  fmt #,##0
        values: F=5478053.788
    G  =F11*average(Costs!$B$75:$D$75)   <- as written in G11  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: G=8658431.212
    H  =F11*average(Costs!$B$76:$D$76)   <- as written in H11  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: H=23354927.22
[12] A="Niger"
    B  entered values: B=27.02079311  fmt 0.0
    C  entered values: C=23310719  fmt #,##0
    D  entered values: D=83
    F  =C12*D12/100*$E$11   <- as written in F12  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=8631644.551
    G  =F12*average(Costs!$B$75:$D$75)   <- as written in G12  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=13642892.8
    H  =F12*average(Costs!$B$76:$D$76)   <- as written in H12  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=36799826.75
    E  EMPTY (no value, no formula)
[13] A="Central African Republic"
    B  entered values: B=26.5286306  fmt 0.0
    C  entered values: C=4745179  fmt #,##0
    D  entered values: D=58
    F  =C13*D13/100*$E$11   <- as written in F13  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=1227836.048
    G  =F13*average(Costs!$B$75:$D$75)   <- as written in G13  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=1940677.177
    H  =F13*average(Costs!$B$76:$D$76)   <- as written in H13  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=5234709.745
    E  EMPTY (no value, no formula)
[14] A="Nigeria"
    B  entered values: B=20.78674407  fmt 0.0
    C  entered values: C=200963603  fmt #,##0
    D  entered values: D=49
    F  =C14*D14/100*$E$11   <- as written in F14  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=43931221.08
    G  =F14*average(Costs!$B$75:$D$75)   <- as written in G14  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=69436239.68
    H  =F14*average(Costs!$B$76:$D$76)   <- as written in H14  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=187294705.6
    E  EMPTY (no value, no formula)
[15] A="Mali"
    B  entered values: B=17.38348893  fmt 0.0
    C  entered values: C=19658031  fmt #,##0
    D  entered values: D=57
    F  =C15*D15/100*$E$11   <- as written in F15  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=4998902.401
    G  =F15*average(Costs!$B$75:$D$75)   <- as written in G15  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=7901100.327
    H  =F15*average(Costs!$B$76:$D$76)   <- as written in H15  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=21312131.33
    E  EMPTY (no value, no formula)
[16] A="Burkina Faso"
    B  entered values: B=16.73414784  fmt 0.0
    C  entered values: C=20321383  fmt #,##0
    D  entered values: D=70
    F  =C16*D16/100*$E$11   <- as written in F16  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=6346161.025
    G  =F16*average(Costs!$B$75:$D$75)   <- as written in G16  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=10030532.89
    H  =F16*average(Costs!$B$76:$D$76)   <- as written in H16  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=27055982.77
    E  EMPTY (no value, no formula)
[17] A="South Sudan"
    B  entered values: B=14.37071546  fmt 0.0
    C  entered values: C=11062114  fmt #,##0
    D  entered values: D=80
    F  =C17*D17/100*$E$11   <- as written in F17  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=3948097.808
    G  =F17*average(Costs!$B$75:$D$75)   <- as written in G17  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=6240233.231
    H  =F17*average(Costs!$B$76:$D$76)   <- as written in H17  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=16832170.8
    E  EMPTY (no value, no formula)
[18] A="Somalia"
    B  entered values: B=14.27955512  fmt 0.0
    C  entered values: C=15442906  fmt #,##0
    D  entered values: D=54
    F  =C18*D18/100*$E$11   <- as written in F18  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=3720339.507
    G  =F18*average(Costs!$B$75:$D$75)   <- as written in G18  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=5880245.969
    H  =F18*average(Costs!$B$76:$D$76)   <- as written in H18  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=15861154.67
    E  EMPTY (no value, no formula)
[19] A="Togo"
    B  entered values: B=12.63798078  fmt 0.0
    C  entered values: C=8082359  fmt #,##0
    D  entered values: D=58
    F  =C19*D19/100*$E$11   <- as written in F19  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=2091346.129
    G  =F19*average(Costs!$B$75:$D$75)   <- as written in G19  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=3305512.742
    H  =F19*average(Costs!$B$76:$D$76)   <- as written in H19  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=8916165.948
    E  EMPTY (no value, no formula)
[20] A="Burundi"
    B  entered values: B=12.29624883  fmt 0.0
    C  entered values: C=11530577  fmt #,##0
    D  entered values: D=87
    F  =C20*D20/100*$E$11   <- as written in F20  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=4475381.675
    G  =F20*average(Costs!$B$75:$D$75)   <- as written in G20  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=7073640.727
    H  =F20*average(Costs!$B$76:$D$76)   <- as written in H20  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=19080172.88
    E  EMPTY (no value, no formula)
[21] A="Guinea"
    B  entered values: B=11.21130369  fmt 0.0
    C  entered values: C=12771246  fmt #,##0
    D  entered values: D=64
    F  =C21*D21/100*$E$11   <- as written in F21  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=3646473.239
    G  =F21*average(Costs!$B$75:$D$75)   <- as written in G21  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=5763495.382
    H  =F21*average(Costs!$B$76:$D$76)   <- as written in H21  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=15546236.02
    E  EMPTY (no value, no formula)
[22] A="Sierra Leone"
    B  entered values: B=11.00496078  fmt 0.0
    C  entered values: C=7813207  fmt #,##0
    D  entered values: D=58
    F  =C22*D22/100*$E$11   <- as written in F22  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=2021701.859
    G  =F22*average(Costs!$B$75:$D$75)   <- as written in G22  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=3195435.305
    H  =F22*average(Costs!$B$76:$D$76)   <- as written in H22  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=8619247.202
    E  EMPTY (no value, no formula)
[23] A="Cameroon"
    B  entered values: B=10.60735125  fmt 0.0
    C  entered values: C=25876387  fmt #,##0
    D  entered values: D=43
    F  =C23*D23/100*$E$11   <- as written in F23  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=4964001.221
    G  =F23*average(Costs!$B$75:$D$75)   <- as written in G23  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=7845936.672
    H  =F23*average(Costs!$B$76:$D$76)   <- as written in H23  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=21163334.96
    E  EMPTY (no value, no formula)
[24] A="Madagascar"
    B  entered values: B=10.45029882  fmt 0.0
    C  entered values: C=26969306  fmt #,##0
    D  entered values: D=62
    F  =C24*D24/100*$E$11   <- as written in F24  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=7459698.017
    G  =F24*average(Costs!$B$75:$D$75)   <- as written in G24  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=11790552.75
    H  =F24*average(Costs!$B$76:$D$76)   <- as written in H24  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=31803394.25
    E  EMPTY (no value, no formula)
[25] A="Guinea-Bissau"
    B  entered values: B=10.06720002  fmt 0.0
    C  entered values: C=1920917  fmt #,##0
    D  entered values: D=56
    F  =C25*D25/100*$E$11   <- as written in F25  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=479906.2582
    G  =F25*average(Costs!$B$75:$D$75)   <- as written in G25  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=758524.0098
    H  =F25*average(Costs!$B$76:$D$76)   <- as written in H25  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=2046014.181
    E  EMPTY (no value, no formula)
[26] A="Benin"
    B  entered values: B=9.372224177  fmt 0.0
    C  entered values: C=11801151  fmt #,##0
    D  entered values: D=52
    F  =C26*D26/100*$E$11   <- as written in F26  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=2737710.347
    G  =F26*average(Costs!$B$75:$D$75)   <- as written in G26  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=4327134.715
    H  =F26*average(Costs!$B$76:$D$76)   <- as written in H26  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=11671850.7
    E  EMPTY (no value, no formula)
[27] A="Liberia"
    B  entered values: B=8.792290656  fmt 0.0
    C  entered values: C=4937374  fmt #,##0
    D  entered values: D=48
    F  =C27*D27/100*$E$11   <- as written in F27  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=1057297.121
    G  =F27*average(Costs!$B$75:$D$75)   <- as written in G27  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=1671128.971
    H  =F27*average(Costs!$B$76:$D$76)   <- as written in H27  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=4507640.535
    E  EMPTY (no value, no formula)
[28] A="Eritrea"
    B  entered values: B=8.501482556  fmt 0.0
    C  entered values: C=3213969  fmt #,##0
    D  entered values: D=64
    F  =C28*D28/100*$E$11   <- as written in F28  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=917659.244
    G  =F28*average(Costs!$B$75:$D$75)   <- as written in G28  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=1450421.947
    H  =F28*average(Costs!$B$76:$D$76)   <- as written in H28  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=3912313.696
    E  EMPTY (no value, no formula)
[29] A="Ethiopia"
    B  entered values: B=7.825305972  fmt 0.0
    C:D  entered values: C=112078727, D=79  fmt #,##0
    F  =C29*D29/100*$E$11   <- as written in F29  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=39501179.81
    G  =F29*average(Costs!$B$75:$D$75)   <- as written in G29  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=62434262.5
    H  =F29*average(Costs!$B$76:$D$76)   <- as written in H29  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=168407835.2
    E  EMPTY (no value, no formula)
[30] A="Lesotho"
    B  entered values: B=6.78562459  fmt 0.0
    C  entered values: C=2125267  fmt #,##0
    D  entered values: D=71
    F  =C30*D30/100*$E$11   <- as written in F30  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=673180.6652
    G  =F30*average(Costs!$B$75:$D$75)   <- as written in G30  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=1064007.165
    H  =F30*average(Costs!$B$76:$D$76)   <- as written in H30  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=2870012.974
    E  EMPTY (no value, no formula)
[31] A="Pakistan"
    B  entered values: B=6.931582744  fmt 0.0
    C:D  entered values: C=216565317, D=63  fmt #,##0
    F  =C31*D31/100*$E$11   <- as written in F31  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=60868029.34
    G  =F31*average(Costs!$B$75:$D$75)   <- as written in G31  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=96206000.42
    H  =F31*average(Costs!$B$76:$D$76)   <- as written in H31  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=259502453
    E  EMPTY (no value, no formula)
[32] A="Senegal"
    B  entered values: B=6.823810112  fmt 0.0
    C  entered values: C=16296362  fmt #,##0
    D  entered values: D=52
    F  =C32*D32/100*$E$11   <- as written in F32  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=3780539.615
    G  =F32*average(Costs!$B$75:$D$75)   <- as written in G32  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=5975396.276
    H  =F32*average(Costs!$B$76:$D$76)   <- as written in H32  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=16117809.54
    E  EMPTY (no value, no formula)
[33] A="Malawi"
    B  entered values: B=6.821130366  fmt 0.0
    C  entered values: C=18628749  fmt #,##0
    D  entered values: D=83
    F  =C33*D33/100*$E$11   <- as written in F33  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=6897974.267
    G  =F33*average(Costs!$B$75:$D$75)   <- as written in G33  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=10902710.71
    H  =F33*average(Costs!$B$76:$D$76)   <- as written in H33  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=29408562.46
    E  EMPTY (no value, no formula)
[34] A="Angola"
    B  entered values: B=6.582461799  fmt 0.0
    C  entered values: C=31825299  fmt #,##0
    D  entered values: D=34
    F  =C34*D34/100*$E$11   <- as written in F34  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=4827376.767
    G  =F34*average(Costs!$B$75:$D$75)   <- as written in G34  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=7629992.565
    H  =F34*average(Costs!$B$76:$D$76)   <- as written in H34  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=20580855.44
    E  EMPTY (no value, no formula)
[35] A="DR Congo"
    B  entered values: B=6.517709645  fmt 0.0
    C  entered values: C=86790568  fmt #,##0
    D  entered values: D=55
    F  =C35*D35/100*$E$11   <- as written in F35  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=21295851.34
    G  =F35*average(Costs!$B$75:$D$75)   <- as written in G35  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=33659520.53
    H  =F35*average(Costs!$B$76:$D$76)   <- as written in H35  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=90791926.75
    E  EMPTY (no value, no formula)
[36] A="Côte d'Ivoire"
    B  entered values: B=6.19666758  fmt 0.0
    C  entered values: C=25716554  fmt #,##0
    D  entered values: D=49
    F  =C36*D36/100*$E$11   <- as written in F36  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=5621712.601
    G  =F36*average(Costs!$B$75:$D$75)   <- as written in G36  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=8885493.595
    H  =F36*average(Costs!$B$76:$D$76)   <- as written in H36  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=23967396.77
    E  EMPTY (no value, no formula)
[37] A="Zambia"
    B  entered values: B=5.594645317  fmt 0.0
    C  entered values: C=17861034  fmt #,##0
    D  entered values: D=56
    F  =C37*D37/100*$E$11   <- as written in F37  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=4462255.264
    G  =F37*average(Costs!$B$75:$D$75)   <- as written in G37  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=7052893.555
    H  =F37*average(Costs!$B$76:$D$76)   <- as written in H37  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=19024210.24
    E  EMPTY (no value, no formula)
[38] A="Mauritania"
    B  entered values: B=5.55976673  fmt 0.0
    C  entered values: C=4525700  fmt #,##0
    D  entered values: D=45
    F  =C38*D38/100*$E$11   <- as written in F38  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=908569.3083
    G  =F38*average(Costs!$B$75:$D$75)   <- as written in G38  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=1436054.694
    H  =F38*average(Costs!$B$76:$D$76)   <- as written in H38  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=3873560.008
    E  EMPTY (no value, no formula)
[39] A="Kenya"
    B  entered values: B=5.503183769  fmt 0.0
    C  entered values: C=52573967  fmt #,##0
    D  entered values: D=72
    F  =C39*D39/100*$E$11   <- as written in F39  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=16887409.36
    G  =F39*average(Costs!$B$75:$D$75)   <- as written in G39  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=26691682.47
    H  =F39*average(Costs!$B$76:$D$76)   <- as written in H39  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=71997142.02
    E  EMPTY (no value, no formula)
[40] A="India"
    B  entered values: B=5.344109785  fmt 0.0
    C:D  entered values: C=1366417760, D=66  fmt #,##0
    F  =C40*D40/100*$E$11   <- as written in F40  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=402334449.3
    G  =F40*average(Costs!$B$75:$D$75)   <- as written in G40  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=635916566.1
    H  =F40*average(Costs!$B$76:$D$76)   <- as written in H40  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=1715297467
    E  EMPTY (no value, no formula)
[44] A="% of total rural population reached at scale, average across Kenya, Malawi and Uganda" | C="Calc"
    B  =average(B56:D56)   <- as written in B44  fmt 0%
        values: B=0.4461283133
[47] B="Kenya" | C="Uganda" | D="Malawi" | E="Source"
[48] A="Total population" | E="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=TZ-MW-MZ-SD-KE-ET-UG-ZM-ZW-RW-NG"
    B:D  entered values: B=52573973, C=44269594, D=18628747  fmt #,##0
[49] A="% of population that is rural" | E="https://data.worldbank.org/indicator/SP.RUR.TOTL.ZS?locations=TZ-MW-UG-NG"
    B:D  entered values: B=0.72, C=0.76, D=0.83  fmt 0%
[50] A="Rural population"
    B:D  =B48*B49   <- as written in B50  fmt #,##0
        values: B=37853260.56, C=33644891.44, D=15461860.01
[52] A="HH per water source" | E="DSW program and M&E_2021 (public)"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0","Program_calcs!B5:B5")   <- Google-only formula recovered from the export wrapper, as in B52; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=23.06
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0","Program_calcs!c5:c5")   <- Google-only formula recovered from the export wrapper, as in C52; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=44.85
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0","Program_calcs!d5:d5")   <- Google-only formula recovered from the export wrapper, as in D52; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=39.43
[53] A="People per HH" | E="DSW program and M&E_2021 (public)"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0","Program_calcs!B3:B3")   <- Google-only formula recovered from the export wrapper, as in B53; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=5.18
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0","Program_calcs!c3:c3")   <- Google-only formula recovered from the export wrapper, as in C53; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=5.8
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0","Program_calcs!d3:d3")   <- Google-only formula recovered from the export wrapper, as in D53; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=4.6
[54] A="Current footprint, # dispensers"
    B  =Costs!D3   <- as written in B54  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=18003
    C  =Costs!C3   <- as written in C54  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5389
    D  =Costs!B3   <- as written in D54  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3743
[55] A="Additional footprint, # dispensers max" | B="N/A" | E="We multiply the average of number of additional offices in each country (see RFMF in Malawi and Uganda sheet) by the estimated number of dispensers per office (4,000). "Each new office will install and maintain 4,000 dispensers." https://www.givewell.org/research/grants/evidence-action-dispensers-for-safe-water-January-2022" [note]
    C  =4000*average('RFMF in Malawi and Uganda'!B3:B4)   <- as written in C55  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=94000
    D  =4000*'RFMF in Malawi and Uganda'!B2   <- as written in D55  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=40000
[56] A="% of total rural population reached at scale" | E="Calc"
    B  =(B54*B52*B53)/B50   <- as written in B56  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.05681076664
    C:D  =((C54+C55)*C52*C53)/C50   <- as written in C56  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.7684394113, D=0.5131347619
[58] A="Countries Evidence Action currently works in"
[59] A="Country" | B="Cost-effectiveness (x cash)" | C="Maintenance RFMF, per year ($m)" | D="Scale up and exit, one-off, RFMF ($m)"
[60]
    A:B,E  =A14   <- as written in A60  (pattern 1 of 2 in this row)
        values: A=Nigeria, B=20.78674407, E=
    C:D  =G14/1000000   <- as written in C60  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=69.43623968, D=187.2947056
[61]
    A:B,E  =A29   <- as written in A61  (pattern 1 of 2 in this row)
        values: A=Ethiopia, B=7.825305972, E=
    C:D  =G29/1000000   <- as written in C61  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=62.4342625, D=168.4078352
[62]
    A:B,E  =A31   <- as written in A62  (pattern 1 of 2 in this row)
        values: A=Pakistan, B=6.931582744, E=
    C:D  =G31/1000000   <- as written in C62  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=96.20600042, D=259.502453
[63]
    A:B,E  =A27   <- as written in A63  (pattern 1 of 2 in this row)
        values: A=Liberia, B=8.792290656, E=
    C:D  =G27/1000000   <- as written in C63  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1.671128971, D=4.507640535
[64]
    A:B,E  =A40   <- as written in A64  (pattern 1 of 2 in this row)
        values: A=India, B=5.344109785, E=
    C:D  =G40/1000000   <- as written in C64  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=635.9165661, D=1715.297467
[65] A="Total above 8x"
    C  =SUMIF(B60:B64,">8",C60:C64)   <- as written in C65  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=71.10736865
    D  =SUMIF(B60:B64,">8",D60:D64)   <- as written in D65  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=191.8023461
[66] A="Total above 7x"
    C  =SUMIF(B60:B64,">7",C60:C64)   <- as written in C66  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=133.5416311
    D  =SUMIF(B60:B64,">7",D60:D64)   <- as written in D66  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=360.2101814
```
