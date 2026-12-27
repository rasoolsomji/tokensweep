# Supplementary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Costs" [note]
[4] A="Study Wave" | F="Total"
    B:E  entered values: B=1, C=2, D=3, E=4
[5] A="Mean # births per month per facility" [note]
    B:E  entered values: B=194, C=117, D=136, E=110
    F  =SUMPRODUCT(B5:E5,B7:E7)/sum(B7:E7)   <- as written in F5
        values: F=139
[6] A="Mean # births per year per facility"
    B:F  =B5*12   <- as written in B6
        values: B=2328, C=1404, D=1632, E=1320, F=1668
[7] A="# facilities" [note]
    B:E  entered values: B=10, C=16, D=8, E=6
    F  =SUM(B7:E7)   <- as written in F7
        values: F=40
[9] A="Total costs (2015 US Dollars)" [note]
    B:F  entered values: B=187101, C=268545, D=197261, E=170226, F=823134  fmt "$"#,##0
[10] A="Inflation from 2015 to March 2022" [note]
    B  =287.504/average(236.265,237.769)-1   <- as written in B10  fmt 0.00%
        values: B=0.2130100373
[11] A="Cost per delivery"
    B:F  =B9/(B7*B6)*(1+$B$10)   <- as written in B11  fmt "$"#,##0.00
        values: B=9.748942912, C=14.50088054, D=18.32717317, E=26.07144528, F=14.965075
[13] A="% of neonatal deaths that occur that are plausibly targeted by intervention" [note]
[14] B="Zambia" | C="Bangladesh" | D="Lesotho" | E="Sudan" | F="Nepal" | G="Ghana" | H="Eswatini" | I="Liberia" | J="Kenya" | K="Sri Lanka" | L="Guinea" | M="Eritrea" | N="Mali" | O="Mauritius" | P="Madagascar" | Q="Maldives" | R="Namibia" | S="Sierra Leone" | T="Burundi" | U="Afghanistan" | V="Nigeria" | W="Mozambique" | X="Chad" | Y="Guinea-Bissau" | Z="Pakistan" | AA="Zimbabwe" | AB="Botswana" | AC="Somalia" | AD="Comoros" | AE="Malawi" | AF="Burkina Faso" | AG="Bhutan" | AH="India" | AI="Sao Tome and Principe" | AJ="South Sudan" | AK="Mauritania" | AL="Angola" | AM="South Africa" | AN="Congo" | AO="Togo" | AP="Ethiopia" | AQ="United Republic of Tanzania" | AR="Rwanda" | AS="Central African Republic" | AT="Niger" | AU="Democratic Republic of the Congo" | AV="Equatorial Guinea" | AW="Senegal" | AX="Cameroon" | AY="Gabon" | AZ="Benin" | BA="Côte d'Ivoire" | BB="Cabo Verde" | BC="Seychelles" | BD="Gambia" | BE="Uganda" | BF="Notes"
[15] A="Early neonatal mortality" [note] | BF="https://vizhub.healthdata.org/gbd-results?params=gbd-api-2019-permalink/a44fa5022b7e5925bf8990bdc53a9a94"
    B:BE  entered values: B=10325.6, C=43793.95, D=1116.117, E=20207.76, F=9472.316, G=16441.24, H=397.8299, I=2583.515, J=20427.11, K=950.9454, L=11002.66, M=3125.668, N=31228.72, O=70.90353, P=15934.39, Q=69.64271, R=855.5326, S=6231.043, T=8320.445, U=27578.75, V=222358.2, W=24336.95, X=19471, Y=1642.925, Z=222278.8, AA=8230.103, AB=857.8525, AC=18753.3, AD=402.4615, AE=11109, AF=19940.75, AG=234.1595, AH=456929.1, AI=42.26599, AJ=9317.827, AK=2072.288, AL=20694.59, AM=17522.84, AN=2224.238, AO=5107.64, AP=75397.26, AQ=41455.01, AR=5404.031, AS=5864.48, AT=22912.71, AU=53762.7, AV=580.6546, AW=9067.698, AX=17016.72, AY=554.6574, AZ=13037.68, BA=25085.6, BB=86.25056, BC=7.961434, BD=1244.185, BE=33674.57  fmt #,##0.00
[16] A="Neonatal mortality" [note] | BF="https://vizhub.healthdata.org/gbd-results?params=gbd-api-2019-permalink/5eb6ceac99c4bd6385a820fe1088210b"
    B:BE  entered values: B=13070.68052, C=52625.22324, D=1349.631237, E=25700.77657, F=11716.98865, G=19832.0848, H=506.4885662, I=3216.195724, J=25648.22752, K=1303.648325, L=14636.51798, M=3866.808069, N=38036.78408, O=103.6846259, P=19819.81026, Q=81.88908171, R=1019.441591, S=8028.294642, T=11190.52033, U=37406.13097, V=277187.0164, W=29034.71274, X=25406.05858, Y=1977.718236, Z=277160.1956, AA=10532.7742, AB=1004.032064, AC=27005.27962, AD=469.003766, AE=13654.07127, AF=26890.21581, AG=287.2492399, AH=557073.1009, AI=56.75904346, AJ=12028.70733, AK=2609.957387, AL=23970.20867, AM=20887.29387, AN=2678.088448, AO=5926.850735, AP=97919.88101, AQ=49985.75812, AR=7029.26434, AS=7774.486419, AT=30566.03263, AU=64656.15877, AV=683.4070634, AW=11658.05146, AX=21735.61824, AY=680.2827884, AZ=15409.48944, BA=30414.4608, BB=103.0132273, BC=10.69625253, BD=1405.576325, BE=40778.17085  fmt #,##0.00
[17] A="% of neonatal deaths that occur that are early" | BF="Calc"
    B:BE  =B15/B16   <- as written in B17  fmt 0.00%
        values: B=0.7899818211, C=0.8321855434, D=0.8269792291, E=0.7862704049, F=0.8084258066, G=0.829022272, H=0.7854666947, I=0.8032828912, J=0.7964335931, K=0.7294493321, L=0.751726607, M=0.8083328534, N=0.8210136781, O=0.6838384127, P=0.8039627923, Q=0.8504517152, R=0.8392168885, S=0.7761353161, T=0.7435261949, U=0.7372788707, V=0.8021955822, W=0.8382018523, X=0.7663919981, Y=0.8307174248, Z=0.8019867338, AA=0.7813803699, AB=0.8544074744, AC=0.6944308766, AD=0.8581199751, AE=0.8136034872, AF=0.7415615457, AG=0.8151788324, AH=0.8202318498, AI=0.7446564886, AJ=0.7746324476, AK=0.79399304, AL=0.8633462597, AM=0.8389234196, AN=0.8305319422, AO=0.8617797593, AP=0.7699892935, AQ=0.8293364262, AR=0.768790408, AS=0.7543237822, AT=0.7496134771, AU=0.8315170747, AV=0.8496467641, AW=0.7778056248, AX=0.7828956054, AY=0.8153335781, AZ=0.8460812443, BA=0.8247918701, BB=0.8372765543, BC=0.7443199361, BD=0.8851778291, BE=0.8257989335
[19] A="Downside adjustments"
[20] B="Adjustment" | C="Notes"
[21] A="Risk of wastage"
[22] A="Training not held" [note]
    B  entered values: B=0.02  fmt 0%
[23] A="Ineffective goods" [note]
    B  entered values: B=0  fmt 0%
[24] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B  entered values: B=0  fmt 0%
[25] A="Total adjustment for risk of wastage"
    B  =SUM(B22:B24)   <- as written in B25  fmt 0%
        values: B=0.02
[27] A="Quality of monitoring and evaluation"
[28] A="Misappropriation without monitoring results" [note]
    B  entered values: B=0  fmt 0%
[29] A="False monitoring results" [note]
    B  entered values: B=0.02  fmt 0%
[30] A="Total adjustment for quality of monitoring and evaluation"
    B  =sum(B27:B29)   <- as written in B30  fmt 0%
        values: B=0.02
[32] A="Confidence in funds being used for intended purpose"
[33] A="Change of priorities" [note]
    B  entered values: B=0.02  fmt 0%
[34] A="Non-funding bottlenecks" [note]
    B  entered values: B=0  fmt 0%
[35] A="Within-org fungibility" [note]
    B  entered values: B=0.05  fmt 0%
[36] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =sum(B33:B35)   <- as written in B36  fmt 0%
        values: B=0.07
[38] A="Total downside adjustment factor" [note]
    B  =1-sum(B25,B30,B36)   <- as written in B38  fmt 0%
        values: B=0.89
[40] A="Excluded effects"
[41] A="Child disability and developmental effects"
    B  entered values: B=0.1  fmt 0%
[42] A="Infant morbidity"
    B  entered values: B=0.03  fmt 0%
[43] A="Maternal morbidity"
    B  entered values: B=0.03  fmt 0%
[44] A="Cost savings from treatment averted"
    B  entered values: B=0.06  fmt 0%
[45] A="Increased clinic utilization"
    B  entered values: B=0.03  fmt 0%
[47] A="Total adjustment factor for excluded effects" [note]
    B  =1+sum(B41:B45)   <- as written in B47  fmt 0%
        values: B=1.25
[49] A="Leverage/Funging adjustment" [note]
[51] A="Total expenditure attributable to different actors:"
[52] A="NGO"
    B  =CEA!B20   <- as written in B52  fmt "$"#,##0
        values: B=1496507.5
[53] A="Other philanthropic actors"
    B  =CEA!B21   <- as written in B53  fmt "$"#,##0
        values: B=0
[54] A="Domestic government"
    B  =CEA!B22   <- as written in B54  fmt "$"#,##0
        values: B=641360.3571
[55] A="Total expenditure"
    B  =sum(B52:B54)   <- as written in B55  fmt "$"#,##0
        values: B=2137867.857
[57] A="Upstream / downstream expenditure"
[58] A="Expenditure causally upstream of our donation" [note]
    B  =sum(B52:B53)   <- as written in B58  fmt "$"#,##0
        values: B=1496507.5
[59] A="Expenditure causally downstream of our donation" [note]
    B  =B54   <- as written in B59  fmt "$"#,##0
        values: B=641360.3571
[61] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[62] A="Domestic government" [note]
    B  entered values: B=0.0056  fmt #,##0.0000
[63] A="Other philanthropic actors" [note]
    B  entered values: B=0.01766296596  fmt 0.0000
[65] A="Probability of scenarios in absence of philanthropic funding"
[66] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B  entered values: B=0.05  fmt 0%
[67] A="Scenario 2: Other philanthropic actors would replace philanthropic costs" [note]
    B  entered values: B=0.15  fmt 0%
[68] A="Scenario 3: Program would go unfunded" [note]
    B  entered values: B=0.8  fmt 0%
[70] A="What fraction of the program would still happen?"
[71] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B  entered values: B=0.8  fmt 0%
[72] A="Scenario 2: Other philanthropic actors would replace philanthropic costs" [note]
    B  entered values: B=1  fmt 0%
[73] A="Scenario 3: Program would go unfunded" [note]
    B  entered values: B=0  fmt 0%
[75] A="Expected change in amount of funding spent on community health program by other actors in absence of philanthropic spending"
[76] A="Scenario 1: Government costs would replace philanthropic costs"
[77] A="Other philanthropic actors"
    B  entered values: B=0  fmt "$"#,##0
[78] A="Government financial costs"
    B  =-sum(B52:B53)*B71   <- as written in B78  fmt "$"#,##0
        values: B=-1197206
[79] A="Government in-kind costs"
    B  entered values: B=0  fmt "$"#,##0
[81] A="Scenario 2: Other philanthropic actors would replace philanthropic costs"
[82] A="Other philanthropic actors"
    B  =-sum(B52:B53)*B72   <- as written in B82  fmt "$"#,##0
        values: B=-1496507.5
[83] A="Government financial costs"
    B  entered values: B=0  fmt "$"#,##0
[84] A="Government in-kind costs"
    B  entered values: B=0  fmt "$"#,##0
[86] A="Scenario 3: Program would go unfunded"
[87] A="Other philanthropic actors"
    B  =-B53   <- as written in B87  fmt "$"#,##0
        values: B=0
[88] A="Government financial costs"
    B  entered values: B=0  fmt "$"#,##0
[89] A="Government in-kind costs"
    B  =B54   <- as written in B89  fmt "$"#,##0
        values: B=641360.3571
[91] A="Expected $ crowded in (out)"
[92] A="Other philanthropic actors"
    B  =(B$66*B77)+(B$67*B82)+(B$68*B87)   <- as written in B92  fmt #,##0.00
        values: B=-224476.125
[93] A="Government financial costs"
    B  =(B$66*B78)+(B$67*B83)+(B$68*B88)   <- as written in B93  fmt #,##0.00
        values: B=-59860.3
[94] A="Government in-kind costs"
    B  =(B$66*B79)+(B$67*B84)+(B$68*B89)   <- as written in B94  fmt #,##0.00
        values: B=513088.2857
```
