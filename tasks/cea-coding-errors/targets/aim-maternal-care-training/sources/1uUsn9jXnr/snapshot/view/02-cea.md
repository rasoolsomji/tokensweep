# CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Afghanistan" | C="Central African Republic" | D="Côte d'Ivoire" | E="Guinea-Bissau" | F="Lesotho" | G="Liberia" | H="Nigeria" | I="Pakistan" | J="Sierra Leone" | K="South Sudan"
[2] A="Funding allocation"
[3] A="Percentage of total costs covered by NGO" [note]
    B:K  entered values: B=0.7, C=0.7, D=0.7, E=0.7, F=0.7, G=0.7, H=0.7, I=0.7, J=0.7, K=0.7  fmt 0%
[4] A="Percentage of total costs covered by other philanthropic actors" [note]
    B:K  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0  fmt 0%
[5] A="Percentage of total costs covered by domestic governments" [note]
    B:K  =1-SUM(B3:B4)   <- as written in B5  fmt 0%
        values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3
[7] A="Baseline population"
[8] A="Intervention area pregnancies" [note]
    B:K  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000  fmt #,##0
[10] A="Baseline stillbirths rate per births (overall)" [note]
    B:K  =INDEX(Source_data!$E:$E,MATCH(B$1&"Stillbirth rate",Source_data!$A:$A&Source_data!$B:$B,0))/1000   <- as written in B10  fmt 0.00%
        values: B=0.02837778068, C=0.02983303388, D=0.02324194052, E=0.03218563587, F=0.02790085841, G=0.02418432309, H=0.02224612086, I=0.0306252008, J=0.02372397826, K=0.02881322853
[11] A="Ratio of baseline stillbirth rate among facility births to stillbirth rate among home births" [note]
    B:K  entered values: B=0.71, C=0.71, D=0.71, E=0.71, F=0.71, G=0.71, H=0.71, I=0.71, J=0.71, K=0.71  fmt #,##0.0
[12] A="Percentage of all births that happen in facilities" [note]
    B:K  =INDEX(Source_data!$E:$E,MATCH(B$1&"Institutional deliveries - percentage of deliveries in a health facility",Source_data!$A:$A&Source_data!$B:$B,0))/100   <- as written in B12  fmt 0.00%
        values: B=0.625, C=0.583, D=0.698, E=0.504, F=0.894, G=0.798, H=0.394, I=0.7, J=0.834, K=0.115
[13] A="Baseline stillbirth rate (facility births)"
    B:K  =B10/(B12+(1-B12)/B11)   <- as written in B13  fmt #,##0.0000
        values: B=0.02460851821, C=0.02549126166, D=0.02068980888, E=0.02676356398, F=0.02674299953, G=0.02234103072, H=0.01783225982, I=0.02728217386, J=0.02221756478, K=0.02116318446
[14] A="Annual stillbirths covered (at facilities)"
    B:K  =B8*B13   <- as written in B14  fmt #,##0
        values: B=2460.851821, C=2549.126166, D=2068.980888, E=2676.356398, F=2674.299953, G=2234.103072, H=1783.225982, I=2728.217386, J=2221.756478, K=2116.318446
[15] A="Intervention area live births"
    B:K  =B8-B14   <- as written in B15  fmt #,##0
        values: B=97539.14818, C=97450.87383, D=97931.01911, E=97323.6436, F=97325.70005, G=97765.89693, H=98216.77402, I=97271.78261, J=97778.24352, K=97883.68155
[17] A="Costs"
[18] A="Cost per delivery, NGO implementer" [note]
    B:K  =Supplementary!$F$11   <- as written in B18  fmt "$"#,##0.00
        values: B=14.965075, C=14.965075, D=14.965075, E=14.965075, F=14.965075, G=14.965075, H=14.965075, I=14.965075, J=14.965075, K=14.965075
[20] A="Annual cost, NGO implementer"
    B:K  =B$8*B18   <- as written in B20  fmt "$"#,##0
        values: B=1496507.5, C=1496507.5, D=1496507.5, E=1496507.5, F=1496507.5, G=1496507.5, H=1496507.5, I=1496507.5, J=1496507.5, K=1496507.5
[21] A="Annual cost, other philanthropic actors"
    B:K  =(B$20/B$3)*B4   <- as written in B21  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0
[22] A="Annual cost, domestic government"
    B:K  =(B$20/B$3)*B5   <- as written in B22  fmt "$"#,##0
        values: B=641360.3571, C=641360.3571, D=641360.3571, E=641360.3571, F=641360.3571, G=641360.3571, H=641360.3571, I=641360.3571, J=641360.3571, K=641360.3571
[23] A="Total spending by all contributors"
    B:K  =SUM(B20:B22)   <- as written in B23  fmt "$"#,##0
        values: B=2137867.857, C=2137867.857, D=2137867.857, E=2137867.857, F=2137867.857, G=2137867.857, H=2137867.857, I=2137867.857, J=2137867.857, K=2137867.857
[25] A="Benefits: Neonatal mortality averted"
[26] A="Baseline neonatal mortality rate (NMR) per 1000 live births" [note]
    B:K  =INDEX(Source_data!$E:$E,MATCH(B$1&"Neonatal mortality rate",Source_data!$A:$A&Source_data!$B:$B,0))   <- as written in B26  fmt #,##0.0
        values: B=35.19227301, C=38.7581927, D=33.16007013, E=35.10277128, F=44.26341956, G=30.56109405, H=35.46409975, I=40.38814451, J=31.40405074, K=40.199951
[27] A="Ratio of baseline NMR among facility births to NMR among home births" [note]
    B:K  =$B$11   <- as written in B27  fmt #,##0.0
        values: B=0.71, C=0.71, D=0.71, E=0.71, F=0.71, G=0.71, H=0.71, I=0.71, J=0.71, K=0.71
[28] A="Percentage of all births that happen in facilities"
    B:K  =B$12   <- as written in B28  fmt 0.0%
        values: B=0.625, C=0.583, D=0.698, E=0.504, F=0.894, G=0.798, H=0.394, I=0.7, J=0.834, K=0.115
[29] A="Baseline NMR per 1000 live facility births"
    B:K  =B26/(B28+(1-B28)/B27)   <- as written in B29  fmt #,##0.00
        values: B=30.51787949, C=33.11749103, D=29.51885678, E=29.18927154, F=42.42653008, G=28.23177389, H=28.42765464, I=35.97940101, J=29.4099718, K=29.52667999
[31] A="Relative risk effect size on pre-discharge mortality rate" [note]
    B:K  entered values: B=0.67, C=0.67, D=0.67, E=0.67, F=0.67, G=0.67, H=0.67, I=0.67, J=0.67, K=0.67
[32] A="% mortality reduction"
    B:K  =1-B31   <- as written in B32  fmt 0%
        values: B=0.33, C=0.33, D=0.33, E=0.33, F=0.33, G=0.33, H=0.33, I=0.33, J=0.33, K=0.33
[33] A="IV adjustment" [note]
    B:K  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8
[34] A="EV adjustment" [note]
    B:K  entered values: B=0.77, C=0.77, D=0.77, E=0.77, F=0.77, G=0.77, H=0.77, I=0.77, J=0.77, K=0.77
[35] A="% pre-discharge neonatal mortality reduction, adjusted"
    B:K  =B32*B33*B34   <- as written in B35  fmt 0.0%
        values: B=0.20328, C=0.20328, D=0.20328, E=0.20328, F=0.20328, G=0.20328, H=0.20328, I=0.20328, J=0.20328, K=0.20328
[36] A="% of neonatal deaths possibly affected by intervention" [note]
    B:K  =INDEX(Supplementary!17:17, MATCH(B1,Supplementary!$14:$14,0))   <- as written in B36  fmt 0.0%
        values: B=0.7372788707, C=0.7543237822, D=0.8247918701, E=0.8307174248, F=0.8269792291, G=0.8032828912, H=0.8021955822, I=0.8019867338, J=0.7761353161, K=0.7746324476
[37] A="% neonatal mortality reduction, adjusted"
    B:K  =B35*B36   <- as written in B37  fmt 0.0%
        values: B=0.1498740488, C=0.1533389384, D=0.1676636913, E=0.1688682381, F=0.1681083377, G=0.1632913461, H=0.163070318, I=0.1630278632, J=0.1577727871, K=0.1574672839
[38] A="Neonatal deaths averted in cohort"
    B:K  =B15*(B29/1000)*B37   <- as written in B38  fmt 0.0
        values: B=446.1282782, C=494.875117, D=484.6841652, E=479.721948, F=694.1515595, G=450.7012113, H=455.3041555, I=570.5617324, J=453.7001647, K=455.1088169
[40] A="Moral weight for neonatal death" [note]
    B:K  entered values: B=84, C=84, D=84, E=84, F=84, G=84, H=84, I=84, J=84, K=84
[41] A="Value from neonatal deaths averted in cohort"
    B:K  =B38*B40   <- as written in B41  fmt #,##0.0
        values: B=37474.77537, C=41569.50982, D=40713.46988, E=40296.64363, F=58308.731, G=37858.90175, H=38245.54906, I=47927.18552, J=38110.81383, K=38229.14062
[43] A="Benefits: Fresh stillbirths averted"
[44] A="Relative risk effect size on fresh stillbirths" [note]
    B:K  entered values: B=0.65, C=0.65, D=0.65, E=0.65, F=0.65, G=0.65, H=0.65, I=0.65, J=0.65, K=0.65
[45] A="% mortality reduction"
    B:K  =1-B44   <- as written in B45  fmt 0%
        values: B=0.35, C=0.35, D=0.35, E=0.35, F=0.35, G=0.35, H=0.35, I=0.35, J=0.35, K=0.35
[46] A="Fresh stillbirth as percent of all stillbirths" [note]
    B:K  =0.49   <- as written in B46
        values: B=0.49, C=0.49, D=0.49, E=0.49, F=0.49, G=0.49, H=0.49, I=0.49, J=0.49, K=0.49
[47] A="IV adjustment" [note]
    B:K  entered values: B=0.75, C=0.75, D=0.75, E=0.75, F=0.75, G=0.75, H=0.75, I=0.75, J=0.75, K=0.75
[48] A="EV adjustment" [note]
    B:K  entered values: B=0.77, C=0.77, D=0.77, E=0.77, F=0.77, G=0.77, H=0.77, I=0.77, J=0.77, K=0.77
[49] A="% fresh stillbirth mortality reduction, adjusted"
    B:K  =product(B45,B47:B48)   <- as written in B49  fmt 0.0%
        values: B=0.202125, C=0.202125, D=0.202125, E=0.202125, F=0.202125, G=0.202125, H=0.202125, I=0.202125, J=0.202125, K=0.202125
[50] A="Stillbirths averted in cohort"
    B:K  =B8*(B13*B46)*B49   <- as written in B50  fmt 0
        values: B=243.7258404, C=252.4686419, D=204.9144534, E=265.0696831, F=264.8660102, G=221.2683609, H=176.6129303, I=270.2060602, J=220.0455388, K=209.6028243
[52] A="Moral weight for fresh stillbirth" [note]
    B:K  entered values: B=84, C=84, D=84, E=84, F=84, G=84, H=84, I=84, J=84, K=84
[53] A="Value from stillbirths averted in cohort"
    B:K  =B50*B52   <- as written in B53  fmt #,##0
        values: B=20472.97059, C=21207.36592, D=17212.81409, E=22265.85338, F=22248.74486, G=18586.54232, H=14835.48614, I=22697.30906, J=18483.82526, K=17606.63724
[55] A="Benefits: Maternal mortality averted"
[56] A="Baseline maternal mortality ratio per 100,000 live births" [note]
    B:K  =INDEX(Source_data!$E:$E,MATCH(B$1&"Maternal mortality ratio (number of maternal deaths per 100,000 live births)",Source_data!$A:$A&Source_data!$B:$B,0))   <- as written in B56  fmt #,##0
        values: B=638, C=829, D=617, E=667, F=544, G=661, H=917, I=140, J=1120, K=1150
[57] A="Ratio of baseline MMR among facility births to MMR among home births" [note]
    B:K  =$B$11   <- as written in B57  fmt #,##0.0
        values: B=0.71, C=0.71, D=0.71, E=0.71, F=0.71, G=0.71, H=0.71, I=0.71, J=0.71, K=0.71
[58] A="Percentage of all births that happen in facilities"
    B:K  =B$12   <- as written in B58  fmt 0.0%
        values: B=0.625, C=0.583, D=0.698, E=0.504, F=0.894, G=0.798, H=0.394, I=0.7, J=0.834, K=0.115
[59] A="Baseline MMR per 100,000 facility births"
    B:K  =B56/(B58+(1-B58)/B57)   <- as written in B59  fmt #,##0.00
        values: B=553.2580153, C=708.3508839, D=549.2489782, E=554.6355289, F=521.4245214, G=610.6195842, H=735.0576919, I=124.7176913, J=1048.882792, K=844.6697357
[61] A="Relative risk effect size on maternal mortality" [note]
    B:K  entered values: B=0.68, C=0.68, D=0.68, E=0.68, F=0.68, G=0.68, H=0.68, I=0.68, J=0.68, K=0.68
[62] A="% maternal mortality reduction"
    B:K  =1-B61   <- as written in B62  fmt 0%
        values: B=0.32, C=0.32, D=0.32, E=0.32, F=0.32, G=0.32, H=0.32, I=0.32, J=0.32, K=0.32
[63] A="IV adjustment" [note]
    B:K  entered values: B=0.6, C=0.6, D=0.6, E=0.6, F=0.6, G=0.6, H=0.6, I=0.6, J=0.6, K=0.6
[64] A="EV adjustment" [note]
    B:K  entered values: B=0.6, C=0.6, D=0.6, E=0.6, F=0.6, G=0.6, H=0.6, I=0.6, J=0.6, K=0.6
[65] A="% maternal mortality reduction, adjusted"
    B:K  =B62*B63*B64   <- as written in B65  fmt 0.00%
        values: B=0.1152, C=0.1152, D=0.1152, E=0.1152, F=0.1152, G=0.1152, H=0.1152, I=0.1152, J=0.1152, K=0.1152
[66] A="Maternal deaths averted in cohort"
    B:K  =B15*(B59/100000)*B65   <- as written in B66  fmt #,##0
        values: B=62.16689149, C=79.52188334, D=61.96436603, E=62.18398143, F=58.46170357, G=68.77183257, H=83.16863449, I=13.97550201, J=118.1467205, K=95.24664971
[68] A="Moral weight for maternal death" [note]
    B:K  entered values: B=125, C=125, D=125, E=125, F=125, G=125, H=125, I=125, J=125, K=125
[69] A="Value from maternal deaths averted in cohort"
    B:K  =B66*B68   <- as written in B69  fmt #,##0
        values: B=7770.861437, C=9940.235418, D=7745.545754, E=7772.997678, F=7307.712946, G=8596.479071, H=10396.07931, I=1746.937751, J=14768.34006, K=11905.83121
[71] A="Initial results"
[72] A="Total stillbirths averted"
    B:K  =B50   <- as written in B72  fmt 0.0
        values: B=243.7258404, C=252.4686419, D=204.9144534, E=265.0696831, F=264.8660102, G=221.2683609, H=176.6129303, I=270.2060602, J=220.0455388, K=209.6028243
[73] A="Total neonatal deaths averted"
    B:K  =B38   <- as written in B73  fmt 0.0
        values: B=446.1282782, C=494.875117, D=484.6841652, E=479.721948, F=694.1515595, G=450.7012113, H=455.3041555, I=570.5617324, J=453.7001647, K=455.1088169
[74] A="Total maternal deaths averted"
    B:K  =B66   <- as written in B74  fmt #,##0
        values: B=62.16689149, C=79.52188334, D=61.96436603, E=62.18398143, F=58.46170357, G=68.77183257, H=83.16863449, I=13.97550201, J=118.1467205, K=95.24664971
[75] A="Initial cost per death averted (stillbirths + neonatal deaths)"
    B:K  =B23/(B72+B73+B74)   <- as written in B75  fmt "$"#,##0
        values: B=2842.829959, C=2585.50815, D=2844.562466, E=2649.234777, F=2101.141432, G=2886.11902, H=2989.666548, I=2501.181198, J=2699.694797, K=2813.138409
[77] A="Total units of value generated"
    B:K  =(B41+B53+B69)   <- as written in B77  fmt #,##0
        values: B=65718.6074, C=72717.11116, D=65671.82972, E=70335.49469, F=87865.1888, G=65041.92314, H=63477.11452, I=72371.43233, J=71362.97915, K=67741.60907
[78] A="Units of value generated per dollar spent"
    B:K  =B77/B23   <- as written in B78  fmt #,##0.0000
        values: B=0.03074025702, C=0.03401384745, D=0.03071837649, E=0.03289983263, F=0.04109944799, G=0.03042373406, H=0.02969178582, I=0.03385215418, J=0.03338044441, K=0.0316865277
[80] A="Initial cost-effectiveness estimate in multiples of cash transfers" [note]
    B:K  =B78/0.00335   <- as written in B80  fmt 0.0
        values: B=9.176196125, C=10.1533873, D=9.169664623, E=9.820845562, F=12.26849194, G=9.081711659, H=8.863219646, I=10.10512065, J=9.964311763, K=9.458664985
[82] A="Downside adjustments"
[84] A="Total downside adjustment factor" [note]
    B:K  =Supplementary!$B$38   <- as written in B84  fmt 0%
        values: B=0.89, C=0.89, D=0.89, E=0.89, F=0.89, G=0.89, H=0.89, I=0.89, J=0.89, K=0.89
[86] A="Cost per death averted, after downside adjustments"
    B:K  =B23/((B72+B73+B74)*B84)   <- as written in B86  fmt "$"#,##0
        values: B=3194.190965, C=2905.065337, D=3196.137603, E=2976.668289, F=2360.833069, G=3242.830359, H=3359.175897, I=2810.315952, J=3033.364941, K=3160.829673
[88] A="Total units of value generated"
    B:K  =B77*B84   <- as written in B88  fmt #,##0
        values: B=58489.56059, C=64718.22894, D=58447.92845, E=62598.59027, F=78200.01803, G=57887.31159, H=56494.63192, I=64410.57477, J=63513.05145, K=60290.03208
[89] A="Units of value generated per dollar spent"
    B:K  =B88/B23   <- as written in B89  fmt #,##0.0000
        values: B=0.02735882875, C=0.03027232423, D=0.02733935507, E=0.02928085104, F=0.03657850871, G=0.02707712331, H=0.02642568938, I=0.03012841722, J=0.02970859552, K=0.02820100965
[90] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B:K  =B89/0.00335   <- as written in B90  fmt 0.00
        values: B=8.166814551, C=9.036514696, D=8.161001515, E=8.74055255, F=10.91895782, G=8.082723377, H=7.888265485, I=8.99355738, J=8.868237469, K=8.418211837
[92] A="Excluded effects"
[94] A="Total adjustment factor for excluded effects" [note]
    B:K  =Supplementary!$B$47   <- as written in B94  fmt 0%
        values: B=1.25, C=1.25, D=1.25, E=1.25, F=1.25, G=1.25, H=1.25, I=1.25, J=1.25, K=1.25
[96] A="Total units of value generated, before accounting for leverage/funging"
    B:K  =B88*B94   <- as written in B96  fmt #,##0
        values: B=73111.95073, C=80897.78617, D=73059.91056, E=78248.23784, F=97750.02254, G=72359.13949, H=70618.2899, I=80513.21846, J=79391.31431, K=75362.54009
[97] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:K  =B96/B23   <- as written in B97  fmt #,##0.0000
        values: B=0.03419853593, C=0.03784040529, D=0.03417419384, E=0.0366010638, F=0.04572313589, G=0.03384640414, H=0.03303211172, I=0.03766052153, J=0.0371357444, K=0.03525126207
[98] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B:K  =B97/0.00335   <- as written in B98  fmt 0.00
        values: B=10.20851819, C=11.29564337, D=10.20125189, E=10.92569069, F=13.64869728, G=10.10340422, H=9.860331856, I=11.24194673, J=11.08529684, K=10.5227648
[100] A="Leverage/Funging adjustment" [note]
[101] A="Expected $ crowded in (out)"
[102] A="Other philanthropic actors" [note]
    B:K  =Supplementary!$B$92   <- as written in B102  fmt #,##0.000
        values: B=-224476.125, C=-224476.125, D=-224476.125, E=-224476.125, F=-224476.125, G=-224476.125, H=-224476.125, I=-224476.125, J=-224476.125, K=-224476.125
[103] A="Government financial costs" [note]
    B:K  =Supplementary!$B$93   <- as written in B103  fmt #,##0.000
        values: B=-59860.3, C=-59860.3, D=-59860.3, E=-59860.3, F=-59860.3, G=-59860.3, H=-59860.3, I=-59860.3, J=-59860.3, K=-59860.3
[104] A="Government in-kind costs" [note]
    B:K  =Supplementary!$B$94   <- as written in B104  fmt #,##0.000
        values: B=513088.2857, C=513088.2857, D=513088.2857, E=513088.2857, F=513088.2857, G=513088.2857, H=513088.2857, I=513088.2857, J=513088.2857, K=513088.2857
[105] A="Total"
    B:K  =sum(B102:B104)   <- as written in B105  fmt #,##0.000
        values: B=228751.8607, C=228751.8607, D=228751.8607, E=228751.8607, F=228751.8607, G=228751.8607, H=228751.8607, I=228751.8607, J=228751.8607, K=228751.8607
[107] A="Counterfactual value of $ crowded in (out)"
[108] A="Other philanthropic actors" [note]
    B:K  =Supplementary!$B$63   <- as written in B108  fmt 0.0000
        values: B=0.01766296596, C=0.01766296596, D=0.01766296596, E=0.01766296596, F=0.01766296596, G=0.01766296596, H=0.01766296596, I=0.01766296596, J=0.01766296596, K=0.01766296596
[109] A="Government financial costs" [note]
    B:K  =Supplementary!$B$62   <- as written in B109  fmt #,##0.0000
        values: B=0.0056, C=0.0056, D=0.0056, E=0.0056, F=0.0056, G=0.0056, H=0.0056, I=0.0056, J=0.0056, K=0.0056
[110] A="Government in-kind costs" [note]
    B:K  =Supplementary!$B$62   <- as written in B110  fmt #,##0.0000
        values: B=0.0056, C=0.0056, D=0.0056, E=0.0056, F=0.0056, G=0.0056, H=0.0056, I=0.0056, J=0.0056, K=0.0056
[112] A="Additional benefit (loss) from leverage/funging"
    B:K  =(PRODUCT(B105,B97)-(SUMPRODUCT(B108:B110,B102:B104)))   <- as written in B112  fmt #,##0
        values: B=9249.816163, C=10082.90055, D=9244.247865, E=9799.398884, F=11886.08985, G=9169.26536, H=8982.994454, I=10041.75181, J=9921.708066, K=9490.629225
[114] A="Total value of outcomes (after leverage/funging)"
    B:K  =(B96*B3)+B112   <- as written in B114  fmt #,##0.00
        values: B=60428.18168, C=66711.35087, D=60386.18526, E=64573.16537, F=80311.10563, G=59820.663, H=58415.79738, I=66401.00473, J=65495.62808, K=62244.40729
[116] A="Results after leverage/funging"
[118] A="Total units of value generated by philanthropic spending, after accounting for leverage/funging"
    B:K  =B114   <- as written in B118  fmt #,##0
        values: B=60428.18168, C=66711.35087, D=60386.18526, E=64573.16537, F=80311.10563, G=59820.663, H=58415.79738, I=66401.00473, J=65495.62808, K=62244.40729
[119] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:K  =B118/B20   <- as written in B119  fmt #,##0.000
        values: B=0.04037947132, C=0.04457802642, D=0.04035140837, E=0.04314924273, F=0.0536656887, G=0.03997351367, H=0.03903475083, I=0.04437064614, J=0.04376565308, K=0.04159311416
[120] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:K  =B119/(335/100000)   <- as written in B120  fmt #,##0.0
        values: B=12.05357353, C=13.30687356, D=12.04519653, E=12.88037097, F=16.01960857, G=11.93239214, H=11.65216443, I=13.244969, J=13.06437405, K=12.41585497
[121] A="% change in cost-effectiveness from leverage/funging"
    B:K  =(B120-B98)/B98   <- as written in B121  fmt 0%
        values: B=0.180736842, C=0.1780536197, D=0.1807567006, E=0.1789067926, F=0.1737097129, G=0.1810268973, H=0.1817213251, I=0.1781739695, J=0.1785317297, K=0.1799042566
```
