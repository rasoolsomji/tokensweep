# RFMF (inputs) for all countries

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="CE values come from here: https://docs.google.com/spreadsheets/d/1T59PkE2NyOR1niGpxf8L4RP8vmyWB3vXK8fe30mPJ6s/edit#gid=0"
[3] A="Country" | B="SDI" | C="Vouchers CE" | D="DSW CE" | E="ILC CE" | F="Total weighted CE across all water (vouchers+DSW+ILC)" [note] | G="Non-urban population (2020)" [note]
[4] A="Chad"
    B,D:E  entered values: B=0.238, D=35.8, E=45.4
    C  entered values: C=68.11  fmt 0.0
    F  =(0.5*D4)+(0.25*C4)+(0.25*E4)   <- as written in F4  fmt 0.0
        values: F=46.2775
    G  entered values: G=12562497  fmt #,##0
[5] A="Niger"
    B:E  entered values: B=0.162, C=52, D=27, E=34.4
    F  =(0.5*D5)+(0.25*C5)+(0.25*E5)   <- as written in F5  fmt 0.0
        values: F=35.1
    G  entered values: G=20182041  fmt #,##0
[6] A="Central African Republic"
    B:E  entered values: B=0.274, C=48.8, D=26.5, E=33.3
    F  =(0.5*D6)+(0.25*C6)+(0.25*E6)   <- as written in F6  fmt 0.0
        values: F=33.775
    G  entered values: G=2791700  fmt #,##0
[7] A="Nigeria"
    B:E  entered values: B=0.515, C=40.6, D=20.8, E=26.5
    F  =(0.5*D7)+(0.25*C7)+(0.25*E7)   <- as written in F7  fmt 0.0
        values: F=27.175
    G  entered values: G=99033580  fmt #,##0
[8] A="Mali"
    B:E  entered values: B=0.263, C=33.6, D=17.4, E=22.1
    F  =(0.5*D8)+(0.25*C8)+(0.25*E8)   <- as written in F8  fmt 0.0
        values: F=22.625
    G  entered values: G=11358895  fmt #,##0
[9] A="Burkina Faso"
    B:E  entered values: B=0.257, C=32, D=16.7, E=21.2
    F  =(0.5*D9)+(0.25*C9)+(0.25*E9)   <- as written in F9  fmt 0.0
        values: F=21.65
    G  entered values: G=14505412  fmt #,##0
[10] A="South Sudan"
    B:E  entered values: B=0.363, C=27.5, D=14.4, E=18.3
    F  =(0.5*D10)+(0.25*C10)+(0.25*E10)   <- as written in F10  fmt 0.0
        values: F=18.65
    G  entered values: G=8932708  fmt #,##0
[11] A="Somalia"
    B:E  entered values: B=0.081, C=26.6, D=14.3, E=18
    F  =(0.5*D11)+(0.25*C11)+(0.25*E11)   <- as written in F11  fmt 0.0
        values: F=18.3
    G  entered values: G=8559929  fmt #,##0
[12] A="Togo"
    B:E  entered values: B=0.417, C=22.7, D=12.6, E=15.8
    F  =(0.5*D12)+(0.25*C12)+(0.25*E12)   <- as written in F12  fmt 0.0
        values: F=15.925
    G  entered values: G=4735438  fmt #,##0
[13] A="Burundi"
    B:E  entered values: B=0.284, C=22.2, D=12.3, E=15.4
    F  =(0.5*D13)+(0.25*C13)+(0.25*E13)   <- as written in F13  fmt 0.0
        values: F=15.55
    G  entered values: G=10260793  fmt #,##0
[14] A="Guinea"
    B:E  entered values: B=0.325, C=20.8, D=11.2, E=14.1
    F  =(0.5*D14)+(0.25*C14)+(0.25*E14)   <- as written in F14  fmt 0.0
        values: F=14.325
    G  entered values: G=8290075  fmt #,##0
[15] A="Sierra Leone"
    B:E  entered values: B=0.347, C=21, D=11, E=14
    F  =(0.5*D15)+(0.25*C15)+(0.25*E15)   <- as written in F15  fmt 0.0
        values: F=14.25
    G  entered values: G=4553024  fmt #,##0
[16] A="Cameroon"
    B:E  entered values: B=0.49, C=19.4, D=10.6, E=13.3
    F  =(0.5*D16)+(0.25*C16)+(0.25*E16)   <- as written in F16  fmt 0.0
        values: F=13.475
    G  entered values: G=11266065  fmt #,##0
[17] A="Madagascar"
    B:E  entered values: B=0.396, C=18.8, D=10.5, E=13.1
    F  =(0.5*D17)+(0.25*C17)+(0.25*E17)   <- as written in F17  fmt 0.0
        values: F=13.225
    G  entered values: G=17020562  fmt #,##0
[18] A="Guinea-Bissau"
    B:E  entered values: B=0.355, C=18.1, D=10.1, E=12.6
    F  =(0.5*D18)+(0.25*C18)+(0.25*E18)   <- as written in F18  fmt 0.0
        values: F=12.725
    G  entered values: G=1098222  fmt #,##0
[19] A="Benin"
    B:E  entered values: B=0.352, C=17.7, D=9.4, E=11.9
    F  =(0.5*D19)+(0.25*C19)+(0.25*E19)   <- as written in F19  fmt 0.0
        values: F=12.1
    G  entered values: G=6253752  fmt #,##0
[20] A="Liberia"
    B:E  entered values: B=0.37, C=16, D=8.8, E=11
    F  =(0.5*D20)+(0.25*C20)+(0.25*E20)   <- as written in F20  fmt 0.0
        values: F=11.15
    G  entered values: G=2423184  fmt 0.0
[21] A="Eritrea"
    B:E  entered values: B=0.396, C=14.5, D=8.5, E=10.5
    F  =(0.5*D21)+(0.25*C21)+(0.25*E21)   <- as written in F21  fmt 0.0
        values: F=10.5
    G  entered values: G=2064300  fmt 0.0
[22] A="Ethiopia"
    B:E  entered values: B=0.343, C=14.4, D=7.8, E=9.8
    F  =(0.5*D22)+(0.25*C22)+(0.25*E22)   <- as written in F22  fmt 0.0
        values: F=9.95
    G  entered values: G=90022234  fmt 0.0
[23] A="Lesotho"
    B:E  entered values: B=0.507, C=10.1, D=6.8, E=8.1
    F  =(0.5*D23)+(0.25*C23)+(0.25*E23)   <- as written in F23  fmt 0.0
        values: F=7.95
    G  entered values: G=1520399  fmt 0.0
[24] A="Pakistan"
    B:E  entered values: B=0.449, C=12.6, D=6.9, E=8.7
    F  =(0.5*D24)+(0.25*C24)+(0.25*E24)   <- as written in F24  fmt 0.0
        values: F=8.775
    G  entered values: G=138797696  fmt 0.0
[25] A="Senegal"
    B:E  entered values: B=0.389, C=12, D=6.8, E=8.5
    F  =(0.5*D25)+(0.25*C25)+(0.25*E25)   <- as written in F25  fmt 0.0
        values: F=8.525
    G  entered values: G=8686416  fmt 0.0
[26] A="Malawi"
    B:E  entered values: B=0.384, C=12.2, D=6.8, E=8.5
    F  =(0.5*D26)+(0.25*C26)+(0.25*E26)   <- as written in F26  fmt 0.0
        values: F=8.575
    G  entered values: G=15796178  fmt 0.0
[27] A="Angola"
    B:E  entered values: B=0.47, C=11.7, D=6.6, E=8.2
    F  =(0.5*D27)+(0.25*C27)+(0.25*E27)   <- as written in F27  fmt 0.0
        values: F=8.275
    G  entered values: G=10903384  fmt 0.0
[28] A="DR Congo"
    B:E  entered values: B=0.382, C=11.6, D=6.5, E=8.1
    F  =(0.5*D28)+(0.25*C28)+(0.25*E28)   <- as written in F28  fmt 0.0
        values: F=8.175
    G  entered values: G=48687370  fmt 0.0
[29] A="Côte d'Ivoire"
    B:E  entered values: B=0.408, C=11.5, D=6.2, E=7.8
    F  =(0.5*D29)+(0.25*C29)+(0.25*E29)   <- as written in F29  fmt 0.0
        values: F=7.925
    G  entered values: G=12739124  fmt 0.0
[30] A="Zambia"
    B:E  entered values: B=0.505, C=9.7, D=5.6, E=6.9
    F  =(0.5*D30)+(0.25*C30)+(0.25*E30)   <- as written in F30  fmt 0.0
        values: F=6.95
    G  entered values: G=10179380  fmt 0.0
[31] A="Mauritania"
    B:E  entered values: B=0.496, C=9.6, D=5.6, E=6.9
    F  =(0.5*D31)+(0.25*C31)+(0.25*E31)   <- as written in F31  fmt 0.0
        values: F=6.925
    G  entered values: G=2077143  fmt 0.0
[32] A="Kenya"
    B:E  entered values: B=0.508, C=9.2, D=5.5, E=6.7
    F  =(0.5*D32)+(0.25*C32)+(0.25*E32)   <- as written in F32  fmt 0.0
        values: F=6.725
    G  entered values: G=38718025  fmt 0.0
[33] A="India"
    B:E  entered values: B=0.566, C=8.3, D=5.3, E=6.4
    F  =(0.5*D33)+(0.25*C33)+(0.25*E33)   <- as written in F33  fmt 0.0
        values: F=6.325
    G  entered values: G=898024053  fmt 0.0
[34] A="Papua New Guinea"
    B:E  entered values: B=0.394, C=8.5, D=4.9, E=6
    F  =(0.5*D34)+(0.25*C34)+(0.25*E34)   <- as written in F34  fmt 0.0
        values: F=6.075
    G  entered values: G=7753046  fmt 0.0
[35] A="Tanzania"
    B:E  entered values: B=0.423, C=8.6, D=4.8, E=6
    F  =(0.5*D35)+(0.25*C35)+(0.25*E35)   <- as written in F35  fmt 0.0
        values: F=6.05
    G  entered values: G=38691642  fmt 0.0
[36] A="Haiti"
    B:E  entered values: B=0.432, C=8.4, D=4.7, E=5.9
    F  =(0.5*D36)+(0.25*C36)+(0.25*E36)   <- as written in F36  fmt 0.0
        values: F=5.925
    G  entered values: G=4893055  fmt 0.0
[37] A="Mozambique"
    B:E  entered values: B=0.307, C=8.2, D=4.7, E=5.8
    F  =(0.5*D37)+(0.25*C37)+(0.25*E37)   <- as written in F37  fmt 0.0
        values: F=5.85
    G  entered values: G=19667795  fmt 0.0
[38] A="Uganda"
    B:E  entered values: B=0.404, C=8.3, D=4.5, E=5.7
    F  =(0.5*D38)+(0.25*C38)+(0.25*E38)   <- as written in F38  fmt 0.0
        values: F=5.75
    G  entered values: G=34326791  fmt 0.0
[39] A="Rwanda"
    B:E  entered values: B=0.429, C=7.7, D=4.4, E=5.4
    F  =(0.5*D39)+(0.25*C39)+(0.25*E39)   <- as written in F39  fmt 0.0
        values: F=5.475
    G  entered values: G=10694380  fmt #,##0
[40] A="Congo (Brazzaville)"
    B:E  entered values: B=0.568, C=6.9, D=4.3, E=5.2
    F  =(0.5*D40)+(0.25*C40)+(0.25*E40)   <- as written in F40  fmt 0.0
        values: F=5.175
    G  entered values: G=1775225  fmt #,##0
[41] A="Djibouti"
    B:E  entered values: B=0.459, C=6.6, D=3.8, E=4.7
    F  =(0.5*D41)+(0.25*C41)+(0.25*E41)   <- as written in F41  fmt 0.0
        values: F=4.725
    G  entered values: G=216748  fmt #,##0
[42] A="The Gambia"
    B:E  entered values: B=0.399, C=6.3, D=3.8, E=4.7
    F  =(0.5*D42)+(0.25*C42)+(0.25*E42)   <- as written in F42  fmt 0.0
        values: F=4.65
    G  entered values: G=904267  fmt #,##0
[43] A="Zimbabwe"
    B:E  entered values: B=0.476, C=6.3, D=3.8, E=4.7
    F  =(0.5*D43)+(0.25*C43)+(0.25*E43)   <- as written in F43  fmt 0.0
        values: F=4.65
    G  entered values: G=10070822  fmt #,##0
[44] A="Ghana"
    B:E  entered values: B=0.557, C=6.3, D=3.6, E=4.5
    F  =(0.5*D44)+(0.25*C44)+(0.25*E44)   <- as written in F44  fmt 0.0
        values: F=4.5
    G  entered values: G=13252922  fmt #,##0
[45] A="Kiribati"
    B:E  entered values: B=0.527, C=4.6, D=3.3, E=3.9
    F  =(0.5*D45)+(0.25*C45)+(0.25*E45)   <- as written in F45  fmt 0.0
        values: F=3.775
    G  entered values: G=53041  fmt #,##0
[46] A="Yemen"
    B:E  entered values: B=0.412, C=5.5, D=3.1, E=3.9
    F  =(0.5*D46)+(0.25*C46)+(0.25*E46)   <- as written in F46  fmt 0.0
        values: F=3.9
    G  entered values: G=18519540  fmt #,##0
[47] A="Solomon Islands"
    B:E  entered values: B=0.407, C=4.1, D=3.1, E=3.6
    F  =(0.5*D47)+(0.25*C47)+(0.25*E47)   <- as written in F47  fmt 0.0
        values: F=3.475
    G  entered values: G=517425  fmt #,##0
[48] A="Bangladesh"
    B:E  entered values: B=0.483, C=4.3, D=2.8, E=3.3
    F  =(0.5*D48)+(0.25*C48)+(0.25*E48)   <- as written in F48  fmt 0.0
        values: F=3.3
    G  entered values: G=101815917  fmt #,##0
[49] A="Sudan"
    B:E  entered values: B=0.515, C=4.5, D=2.5, E=3.2
    F  =(0.5*D49)+(0.25*C49)+(0.25*E49)   <- as written in F49  fmt 0.0
        values: F=3.175
    G  entered values: G=28391086  fmt #,##0
[50] A="Nepal"
    B:E  entered values: B=0.422, C=3.4, D=2.3, E=2.7
    F  =(0.5*D50)+(0.25*C50)+(0.25*E50)   <- as written in F50  fmt 0.0
        values: F=2.675
    G  entered values: G=23141618  fmt #,##0
[51] A="Timor-Leste"
    B:E  entered values: B=0.514, C=3.6, D=2.2, E=2.7
    F  =(0.5*D51)+(0.25*C51)+(0.25*E51)   <- as written in F51  fmt 0.0
        values: F=2.675
    G  entered values: G=905506  fmt #,##0
[52] A="Bhutan"
    B:E  entered values: B=0.455, C=3.6, D=2.2, E=2.7
    F  =(0.5*D52)+(0.25*C52)+(0.25*E52)   <- as written in F52  fmt 0.0
        values: F=2.675
    G  entered values: G=445097  fmt #,##0
[53] A="Laos"
    B:E  entered values: B=0.49, C=3.7, D=2.2, E=2.7
    F  =(0.5*D53)+(0.25*C53)+(0.25*E53)   <- as written in F53  fmt 0.0
        values: F=2.7
    G  entered values: G=4635257  fmt #,##0
[54] A="Vanuatu"
    B:E  entered values: B=0.485, C=2.9, D=2.1, E=2.4
    F  =(0.5*D54)+(0.25*C54)+(0.25*E54)   <- as written in F54  fmt 0.0
        values: F=2.375
    G  entered values: G=228750  fmt #,##0
[55] A="Afghanistan"
    B:E  entered values: B=0.343, C=3.5, D=2, E=2.4
    F  =(0.5*D55)+(0.25*C55)+(0.25*E55)   <- as written in F55  fmt 0.0
        values: F=2.475
    G  entered values: G=28796851  fmt #,##0
[56] A="Myanmar"
    B:E  entered values: B=0.521, C=2.5, D=1.6, E=1.9
    F  =(0.5*D56)+(0.25*C56)+(0.25*E56)   <- as written in F56  fmt 0.0
        values: F=1.9
    G  entered values: G=37466040  fmt #,##0
[57] A="Guatemala"
    B:E  entered values: B=0.526, C=2.3, D=1.6, E=1.9
    F  =(0.5*D57)+(0.25*C57)+(0.25*E57)   <- as written in F57  fmt 0.0
        values: F=1.85
    G  entered values: G=8119648  fmt #,##0
[58] A="Cambodia"
    B:E  entered values: B=0.469, C=2, D=1.3, E=1.5
    F  =(0.5*D58)+(0.25*C58)+(0.25*E58)   <- as written in F58  fmt 0.0
        values: F=1.525
    G  entered values: G=12667630  fmt #,##0
[59] A="Honduras"
    B:E  entered values: B=0.496, C=1.4, D=1, E=1.2
    F  =(0.5*D59)+(0.25*C59)+(0.25*E59)   <- as written in F59  fmt 0.0
        values: F=1.15
    G  entered values: G=4124378  fmt #,##0
[60] A="Tajikistan"
    B:E  entered values: B=0.539, C=1.7, D=1, E=1.2
    F  =(0.5*D60)+(0.25*C60)+(0.25*E60)   <- as written in F60  fmt 0.0
        values: F=1.225
    G  entered values: G=6914218  fmt #,##0
[61] A="São Tomé and PrÍncipe"
    B:E  entered values: B=0.502, C=1.5, D=1, E=1.2
    F  =(0.5*D61)+(0.25*C61)+(0.25*E61)   <- as written in F61  fmt 0.0
        values: F=1.175
    G  entered values: G=56206  fmt #,##0
[62] A="Cape Verde"
    B:E  entered values: B=0.525, C=1.1, D=0.8, E=1
    F  =(0.5*D62)+(0.25*C62)+(0.25*E62)   <- as written in F62  fmt 0.0
        values: F=0.925
    G  entered values: G=185411  fmt #,##0
[63] A="Marshall Islands"
    B:E  entered values: B=0.544, C=1.1, D=0.8, E=1
    F  =(0.5*D63)+(0.25*C63)+(0.25*E63)   <- as written in F63  fmt 0.0
        values: F=0.925
    G  entered values: G=13145  fmt #,##0
[64] A="Federated States of Micronesia"
    B:E  entered values: B=0.58, C=0.8, D=0.7, E=0.8
    F  =(0.5*D64)+(0.25*C64)+(0.25*E64)   <- as written in F64  fmt 0.0
        values: F=0.75
    G  entered values: G=88643  fmt #,##0
[65] A="Bolivia"
    B:E  entered values: B=0.566, C=0.9, D=0.6, E=0.7
    F  =(0.5*D65)+(0.25*C65)+(0.25*E65)   <- as written in F65  fmt 0.0
        values: F=0.7
    G  entered values: G=3487551  fmt #,##0
[66] A="Dominican Republic"
    B:E  entered values: B=0.592, C=0.7, D=0.5, E=0.6
    F  =(0.5*D66)+(0.25*C66)+(0.25*E66)   <- as written in F66  fmt 0.0
        values: F=0.575
    G  entered values: G=1894044  fmt #,##0
[67] A="Maldives"
    B:E  entered values: B=0.562, C=0.6, D=0.4, E=0.5
    F  =(0.5*D67)+(0.25*C67)+(0.25*E67)   <- as written in F67  fmt 0.0
        values: F=0.475
    G  entered values: G=320709  fmt #,##0
[68] A="Morocco"
    B:E  entered values: B=0.548, C=0.5, D=0.4, E=0.4
    F  =(0.5*D68)+(0.25*C68)+(0.25*E68)   <- as written in F68  fmt 0.0
        values: F=0.425
    G  entered values: G=13460542  fmt #,##0
[69] A="El Salvador"
    B:E  entered values: B=0.573, C=0.4, D=0.4, E=0.4
    F  =(0.5*D69)+(0.25*C69)+(0.25*E69)   <- as written in F69  fmt 0.0
        values: F=0.4
    G  entered values: G=1722476  fmt #,##0
[70] A="Nicaragua"
    B:E  entered values: B=0.517, C=0.4, D=0.3, E=0.3
    F  =(0.5*D70)+(0.25*C70)+(0.25*E70)   <- as written in F70  fmt 0.0
        values: F=0.325
    G  entered values: G=2715272  fmt #,##0
[71] A="Palestine"
    B:E  entered values: B=0.588, C=0.2, D=0.1, E=0.2
    F  =(0.5*D71)+(0.25*C71)+(0.25*E71)   <- as written in F71  fmt 0.0
        values: F=0.15
    G  entered values: G=1118249  fmt #,##0
[72] A="Kyrgyzstan"
    B:E  entered values: B=0.596, C=0.2, D=0.1, E=0.1
    F  =(0.5*D72)+(0.25*C72)+(0.25*E72)   <- as written in F72  fmt 0.0
        values: F=0.125
    G  entered values: G=4154812  fmt #,##0
[73] A="North Korea"
    B:E  entered values: B=0.558, C=0.1, D=0.1, E=0.1
    F  =(0.5*D73)+(0.25*C73)+(0.25*E73)   <- as written in F73  fmt 0.0
        values: F=0.1
    G  entered values: G=9697732  fmt #,##0
[74]
    G  =SUM(G4:G73)   <- as written in G74  fmt #,##0
        values: G=1979947066
[75]
    G  =SUM(G4:G38)   <- as written in G75  fmt #,##0
        values: G=1627375908
[76] A="Average CE by intervention for countries whose pooled estimate across all three interventions is ≥6 (rounded up)"
[77] A="DSW"
    B  =AVERAGE(D4:D38)   <- as written in B77  fmt #,##0.0
        values: B=10.79714286
[78] A="ILC"
    B  =AVERAGE(E4:E38)   <- as written in B78  fmt #,##0.0
        values: B=13.56857143
[79] A="Vouchers"
    B  =AVERAGE(C4:C38)   <- as written in B79  fmt #,##0.0
        values: B=19.866
[80] A="Combined"
    B  =AVERAGE(F4:F38)   <- as written in B80  fmt #,##0.0
        values: B=13.75721429
```
