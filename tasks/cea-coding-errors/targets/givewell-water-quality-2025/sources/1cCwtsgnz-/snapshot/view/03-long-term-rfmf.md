# Long term RFMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Summary"
[2] A="Note: this is a rough estimate of RFMF based on: (1) A list of countries where DSW would be >8x, based on under-5 mortality rates, all-age mortality rates, and under-5 enteric disease rates. This benchmarks on the Malawi program. See here for details. (2)% of rural population that DSW can target. Our best guess is 45%, based on maximum scale Evidence Action estimates reaching in Malawi, Uganda and…"
[3] B="DSW + ILC" | D="ILC only"
[4] A="All countries >8x, RFMF at scale, per year, $" | C="Calc" | D="-"
    B  =sumif(B11:B40, ">8",G11:G40)   <- as written in B4  fmt "$"#,##0
        values: B=157311032.3
[5] A="All countries >8x, scale-up cost, one-off, $" | C="Calc" | D="-"
    B  =sumif(B11:B40, ">8",H11:H40)   <- as written in B5  fmt "$"#,##0
        values: B=437291378.6
[6] A="All countries >9x, RFMF at scale, per year, $" | C="Calc" | E="See here for our estimate that ILC makes up 20% of DSW and ILC combined RFMF" [note]
    B  =sumif(B11:B40, ">9",G11:G40)   <- as written in B6  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=154437892.9
    D  =B6*0.2   <- as written in D6  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=30887578.57
[7] A="All countries >9x, scale-up cost, one-off, $" | C="Calc" | E="See here for our estimate that ILC makes up 20% of DSW and ILC combined RFMF" [note]
    B  =sumif(B11:B40, ">9",H11:H40)   <- as written in B7  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=429304659.1
    D  =B7*0.2   <- as written in D7  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=85860931.81
[9] A="Calculations"
[10] A="Country" | B="Cost-effectiveness" [note] | C="Population (2019)" [note] | D="% of population that is rural" [note] | E="% of rural population that DSW can target" | F="Total market, people, per country" | G="Recurring costs, by country, per year" [note] | H="One-off costs, by country" [note]
[11] A="Chad"
    B  entered values: B=35.7652933  fmt 0.0
    C  entered values: C=15946882  fmt #,##0
    D  entered values: D=77
    E  ='Long term RFMF'!B44   <- as written in E11  (pattern 1 of 4 in this row)  fmt 0%
        values: E=0.4458663961
    F  =C11*D11/100*$E$11   <- as written in F11  (pattern 2 of 4 in this row)  fmt #,##0
        values: F=5474837.681
    G  =F11*average(Costs!$B$68:$D$68)   <- as written in G11  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: G=7969397.491
    H  =F11*average(Costs!$B$69:$D$69)   <- as written in H11  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: H=22153238.49
[12] A="Niger"
    B  entered values: B=27.02079311  fmt 0.0
    C  entered values: C=23310719  fmt #,##0
    D  entered values: D=83
    F  =C12*D12/100*$E$11   <- as written in F12  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=8626577.006
    G  =F12*average(Costs!$B$68:$D$68)   <- as written in G12  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=12557198.07
    H  =F12*average(Costs!$B$69:$D$69)   <- as written in H12  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=34906353.19
    E  EMPTY (no value, no formula)
[13] A="Central African Republic"
    B  entered values: B=26.5286306  fmt 0.0
    C  entered values: C=4745179  fmt #,##0
    D  entered values: D=58
    F  =C13*D13/100*$E$11   <- as written in F13  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=1227115.199
    G  =F13*average(Costs!$B$68:$D$68)   <- as written in G13  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=1786239.037
    H  =F13*average(Costs!$B$69:$D$69)   <- as written in H13  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=4965366.507
    E  EMPTY (no value, no formula)
[14] A="Nigeria"
    B  entered values: B=20.78674407  fmt 0.0
    C  entered values: C=200963603  fmt #,##0
    D  entered values: D=49
    F  =C14*D14/100*$E$11   <- as written in F14  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=43905429.54
    G  =F14*average(Costs!$B$68:$D$68)   <- as written in G14  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=63910537.7
    H  =F14*average(Costs!$B$69:$D$69)   <- as written in H14  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=177657769.6
    E  EMPTY (no value, no formula)
[15] A="Mali"
    B  entered values: B=17.38348893  fmt 0.0
    C  entered values: C=19658031  fmt #,##0
    D  entered values: D=57
    F  =C15*D15/100*$E$11   <- as written in F15  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=4995967.599
    G  =F15*average(Costs!$B$68:$D$68)   <- as written in G15  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=7272334.628
    H  =F15*average(Costs!$B$69:$D$69)   <- as written in H15  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=20215551.25
    E  EMPTY (no value, no formula)
[16] A="Burkina Faso"
    B  entered values: B=16.73414784  fmt 0.0
    C  entered values: C=20321383  fmt #,##0
    D  entered values: D=70
    F  =C16*D16/100*$E$11   <- as written in F16  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=6342435.262
    G  =F16*average(Costs!$B$68:$D$68)   <- as written in G16  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=9232307.989
    H  =F16*average(Costs!$B$69:$D$69)   <- as written in H16  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=25663862.41
    E  EMPTY (no value, no formula)
[17] A="South Sudan"
    B  entered values: B=14.37071546  fmt 0.0
    C  entered values: C=11062114  fmt #,##0
    D  entered values: D=80
    F  =C17*D17/100*$E$11   <- as written in F17  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=3945779.922
    G  =F17*average(Costs!$B$68:$D$68)   <- as written in G17  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=5743638.523
    H  =F17*average(Costs!$B$69:$D$69)   <- as written in H17  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=15966099.59
    E  EMPTY (no value, no formula)
[18] A="Somalia"
    B  entered values: B=14.27955512  fmt 0.0
    C  entered values: C=15442906  fmt #,##0
    D  entered values: D=54
    F  =C18*D18/100*$E$11   <- as written in F18  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=3718155.336
    G  =F18*average(Costs!$B$68:$D$68)   <- as written in G18  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=5412298.872
    H  =F18*average(Costs!$B$69:$D$69)   <- as written in H18  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=15045045.48
    E  EMPTY (no value, no formula)
[19] A="Togo"
    B  entered values: B=12.63798078  fmt 0.0
    C  entered values: C=8082359  fmt #,##0
    D  entered values: D=58
    F  =C19*D19/100*$E$11   <- as written in F19  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=2090118.322
    G  =F19*average(Costs!$B$68:$D$68)   <- as written in G19  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=3042461.655
    H  =F19*average(Costs!$B$69:$D$69)   <- as written in H19  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=8457399.536
    E  EMPTY (no value, no formula)
[20] A="Burundi"
    B  entered values: B=12.29624883  fmt 0.0
    C  entered values: C=11530577  fmt #,##0
    D  entered values: D=87
    F  =C20*D20/100*$E$11   <- as written in F20  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=4472754.227
    G  =F20*average(Costs!$B$68:$D$68)   <- as written in G20  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=6510723.858
    H  =F20*average(Costs!$B$69:$D$69)   <- as written in H20  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=18098434.49
    E  EMPTY (no value, no formula)
[21] A="Guinea"
    B  entered values: B=11.21130369  fmt 0.0
    C  entered values: C=12771246  fmt #,##0
    D  entered values: D=64
    F  =C21*D21/100*$E$11   <- as written in F21  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=3644332.434
    G  =F21*average(Costs!$B$68:$D$68)   <- as written in G21  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=5304839.239
    H  =F21*average(Costs!$B$69:$D$69)   <- as written in H21  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=14746330.44
    E  EMPTY (no value, no formula)
[22] A="Sierra Leone"
    B  entered values: B=11.00496078  fmt 0.0
    C  entered values: C=7813207  fmt #,##0
    D  entered values: D=58
    F  =C22*D22/100*$E$11   <- as written in F22  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=2020514.94
    G  =F22*average(Costs!$B$68:$D$68)   <- as written in G22  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=2941144.126
    H  =F22*average(Costs!$B$69:$D$69)   <- as written in H22  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=8175758.248
    E  EMPTY (no value, no formula)
[23] A="Cameroon"
    B  entered values: B=10.60735125  fmt 0.0
    C  entered values: C=25876387  fmt #,##0
    D  entered values: D=43
    F  =C23*D23/100*$E$11   <- as written in F23  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=4961086.909
    G  =F23*average(Costs!$B$68:$D$68)   <- as written in G23  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=7221560.87
    H  =F23*average(Costs!$B$69:$D$69)   <- as written in H23  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=20074410.95
    E  EMPTY (no value, no formula)
[24] A="Madagascar"
    B  entered values: B=10.45029882  fmt 0.0
    C  entered values: C=26969306  fmt #,##0
    D  entered values: D=62
    F  =C24*D24/100*$E$11   <- as written in F24  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=7455318.509
    G  =F24*average(Costs!$B$68:$D$68)   <- as written in G24  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=10852266.33
    H  =F24*average(Costs!$B$69:$D$69)   <- as written in H24  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=30167003.77
    E  EMPTY (no value, no formula)
[25] A="Guinea-Bissau"
    B  entered values: B=10.06720002  fmt 0.0
    C  entered values: C=1920917  fmt #,##0
    D  entered values: D=56
    F  =C25*D25/100*$E$11   <- as written in F25  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=479624.5104
    G  =F25*average(Costs!$B$68:$D$68)   <- as written in G25  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=698161.0401
    H  =F25*average(Costs!$B$69:$D$69)   <- as written in H25  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=1940739.942
    E  EMPTY (no value, no formula)
[26] A="Benin"
    B  entered values: B=9.372224177  fmt 0.0
    C  entered values: C=11801151  fmt #,##0
    D  entered values: D=52
    F  =C26*D26/100*$E$11   <- as written in F26  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=2736103.067
    G  =F26*average(Costs!$B$68:$D$68)   <- as written in G26  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=3982783.451
    H  =F26*average(Costs!$B$69:$D$69)   <- as written in H26  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=11071295.13
    E  EMPTY (no value, no formula)
[27] A="Liberia"
    B  entered values: B=8.792290656  fmt 0.0
    C  entered values: C=4937374  fmt #,##0
    D  entered values: D=48
    F  =C27*D27/100*$E$11   <- as written in F27  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=1056676.393
    G  =F27*average(Costs!$B$68:$D$68)   <- as written in G27  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=1538141.345
    H  =F27*average(Costs!$B$69:$D$69)   <- as written in H27  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=4275707.428
    E  EMPTY (no value, no formula)
[28] A="Eritrea"
    B  entered values: B=8.501482556  fmt 0.0
    C  entered values: C=3213969  fmt #,##0
    D  entered values: D=64
    F  =C28*D28/100*$E$11   <- as written in F28  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=917120.4962
    G  =F28*average(Costs!$B$68:$D$68)   <- as written in G28  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=1334998.078
    H  =F28*average(Costs!$B$69:$D$69)   <- as written in H28  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=3711012.136
    E  EMPTY (no value, no formula)
[29] A="Ethiopia"
    B  entered values: B=7.825305972  fmt 0.0
    C:D  entered values: C=112078727, D=79  fmt #,##0
    F  =C29*D29/100*$E$11   <- as written in F29  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=39477989.09
    G  =F29*average(Costs!$B$68:$D$68)   <- as written in G29  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=57465774.43
    H  =F29*average(Costs!$B$69:$D$69)   <- as written in H29  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=159742691.6
    E  EMPTY (no value, no formula)
[30] A="Lesotho"
    B  entered values: B=6.78562459  fmt 0.0
    C  entered values: C=2125267  fmt #,##0
    D  entered values: D=71
    F  =C30*D30/100*$E$11   <- as written in F30  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=672785.4481
    G  =F30*average(Costs!$B$68:$D$68)   <- as written in G30  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=979333.9956
    H  =F30*average(Costs!$B$69:$D$69)   <- as written in H30  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=2722341.255
    E  EMPTY (no value, no formula)
[31] A="Pakistan"
    B  entered values: B=6.931582744  fmt 0.0
    C:D  entered values: C=216565317, D=63  fmt #,##0
    F  =C31*D31/100*$E$11   <- as written in F31  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=60832294.38
    G  =F31*average(Costs!$B$68:$D$68)   <- as written in G31  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=88549973.97
    H  =F31*average(Costs!$B$69:$D$69)   <- as written in H31  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=246150188.1
    E  EMPTY (no value, no formula)
[32] A="Senegal"
    B  entered values: B=6.823810112  fmt 0.0
    C  entered values: C=16296362  fmt #,##0
    D  entered values: D=52
    F  =C32*D32/100*$E$11   <- as written in F32  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=3778320.102
    G  =F32*average(Costs!$B$68:$D$68)   <- as written in G32  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=5499877.163
    H  =F32*average(Costs!$B$69:$D$69)   <- as written in H32  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=15288494.6
    E  EMPTY (no value, no formula)
[33] A="Malawi"
    B  entered values: B=6.821130366  fmt 0.0
    C  entered values: C=18628749  fmt #,##0
    D  entered values: D=83
    F  =C33*D33/100*$E$11   <- as written in F33  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=6893924.541
    G  =F33*average(Costs!$B$68:$D$68)   <- as written in G33  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=10035078.32
    H  =F33*average(Costs!$B$69:$D$69)   <- as written in H33  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=27895394.05
    E  EMPTY (no value, no formula)
[34] A="Angola"
    B  entered values: B=6.582461799  fmt 0.0
    C  entered values: C=31825299  fmt #,##0
    D  entered values: D=34
    F  =C34*D34/100*$E$11   <- as written in F34  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=4824542.666
    G  =F34*average(Costs!$B$68:$D$68)   <- as written in G34  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=7022801.489
    H  =F34*average(Costs!$B$69:$D$69)   <- as written in H34  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=19521901.93
    E  EMPTY (no value, no formula)
[35] A="DR Congo"
    B  entered values: B=6.517709645  fmt 0.0
    C  entered values: C=86790568  fmt #,##0
    D  entered values: D=55
    F  =C35*D35/100*$E$11   <- as written in F35  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=21283348.78
    G  =F35*average(Costs!$B$68:$D$68)   <- as written in G35  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=30980912.35
    H  =F35*average(Costs!$B$69:$D$69)   <- as written in H35  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=86120379.95
    E  EMPTY (no value, no formula)
[36] A="Côte d'Ivoire"
    B  entered values: B=6.19666758  fmt 0.0
    C  entered values: C=25716554  fmt #,##0
    D  entered values: D=49
    F  =C36*D36/100*$E$11   <- as written in F36  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=5618412.154
    G  =F36*average(Costs!$B$68:$D$68)   <- as written in G36  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=8178390.362
    H  =F36*average(Costs!$B$69:$D$69)   <- as written in H36  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=22734194.44
    E  EMPTY (no value, no formula)
[37] A="Zambia"
    B  entered values: B=5.594645317  fmt 0.0
    C  entered values: C=17861034  fmt #,##0
    D  entered values: D=56
    F  =C37*D37/100*$E$11   <- as written in F37  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=4459635.522
    G  =F37*average(Costs!$B$68:$D$68)   <- as written in G37  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=6491627.736
    H  =F37*average(Costs!$B$69:$D$69)   <- as written in H37  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=18045351.31
    E  EMPTY (no value, no formula)
[38] A="Mauritania"
    B  entered values: B=5.55976673  fmt 0.0
    C  entered values: C=4525700  fmt #,##0
    D  entered values: D=45
    F  =C38*D38/100*$E$11   <- as written in F38  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=908035.8971
    G  =F38*average(Costs!$B$68:$D$68)   <- as written in G38  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=1321774.164
    H  =F38*average(Costs!$B$69:$D$69)   <- as written in H38  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=3674252.454
    E  EMPTY (no value, no formula)
[39] A="Kenya"
    B  entered values: B=5.503183769  fmt 0.0
    C  entered values: C=52573967  fmt #,##0
    D  entered values: D=72
    F  =C39*D39/100*$E$11   <- as written in F39  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=16877494.94
    G  =F39*average(Costs!$B$68:$D$68)   <- as written in G39  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=24567571.44
    H  =F39*average(Costs!$B$69:$D$69)   <- as written in H39  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=68292649.45
    E  EMPTY (no value, no formula)
[40] A="India"
    B  entered values: B=5.344109785  fmt 0.0
    C:D  entered values: C=1366417760, D=66  fmt #,##0
    F  =C40*D40/100*$E$11   <- as written in F40  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=402098243.1
    G  =F40*average(Costs!$B$68:$D$68)   <- as written in G40  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=585310636.8
    H  =F40*average(Costs!$B$69:$D$69)   <- as written in H40  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=1627039703
    E  EMPTY (no value, no formula)
[44] A="% of total rural population reached at scale, average across Kenya, Malawi and Uganda" | C="Calc"
    B  =average(B56:D56)   <- as written in B44  fmt 0%
        values: B=0.4458663961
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
        values: B=17754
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
        values: B=0.05602501533
    C:D  =((C54+C55)*C52*C53)/C50   <- as written in C56  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.7684394113, D=0.5131347619
[58] A="Countries Evidence Action currently works in"
[59] A="Country" | B="Cost-effectiveness (x cash)" | C="Maintenance RFMF, per year ($m)" | D="Scale up and exit, one-off, RFMF ($m)"
[60]
    A:B,E  =A14   <- as written in A60  (pattern 1 of 2 in this row)
        values: A=Nigeria, B=20.78674407, E=
    C:D  =G14/1000000   <- as written in C60  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=63.9105377, D=177.6577696
[61]
    A:B,E  =A29   <- as written in A61  (pattern 1 of 2 in this row)
        values: A=Ethiopia, B=7.825305972, E=
    C:D  =G29/1000000   <- as written in C61  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=57.46577443, D=159.7426916
[62]
    A:B,E  =A31   <- as written in A62  (pattern 1 of 2 in this row)
        values: A=Pakistan, B=6.931582744, E=
    C:D  =G31/1000000   <- as written in C62  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=88.54997397, D=246.1501881
[63]
    A:B,E  =A27   <- as written in A63  (pattern 1 of 2 in this row)
        values: A=Liberia, B=8.792290656, E=
    C:D  =G27/1000000   <- as written in C63  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1.538141345, D=4.275707428
[64]
    A:B,E  =A40   <- as written in A64  (pattern 1 of 2 in this row)
        values: A=India, B=5.344109785, E=
    C:D  =G40/1000000   <- as written in C64  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=585.3106368, D=1627.039703
[65] A="Total above 8x"
    C  =SUMIF(B60:B64,">8",C60:C64)   <- as written in C65  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=65.44867904
    D  =SUMIF(B60:B64,">8",D60:D64)   <- as written in D65  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=181.9334771
[66] A="Total above 7x"
    C  =SUMIF(B60:B64,">7",C60:C64)   <- as written in C66  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=122.9144535
    D  =SUMIF(B60:B64,">7",D60:D64)   <- as written in D66  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=341.6761687
```
