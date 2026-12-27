# Amoxicillin procurement P2

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Amoxicillin procurement" | B="Andrew" | C="Caitlin" | D="Chelsea" | E="Chris" | F="Elie" | G="Holden" | H="Isabel" | I="James" | J="Josh" | K="Natalie" | L="Sophie" | M="Anyone"
[3] A="Intervention cost"
[4] A="Under the program"
[6] A="Scenario 1"
[7] A="Amox DT procurement paid by GoT" [note]
    B:L  =((0.15+0.5+0.6+0.7+0.4)*714000)   <- as written in B7  fmt "$"#,##0
        values: B=1677900, C=1677900, D=1677900, E=1677900, F=1677900, G=1677900, H=1677900, I=1677900, J=1677900, K=1677900, L=1677900
[8] A="Amox DT procurement paid by R4D" [note]
    B:L  =((0.35+0.5+0.4+0.3+0.1)*714000)   <- as written in B8  fmt "$"#,##0
        values: B=1178100, C=1178100, D=1178100, E=1178100, F=1178100, G=1178100, H=1178100, I=1178100, J=1178100, K=1178100, L=1178100
[9] A="Costs (storage and distribution) to the Government of Tanzania (as % of total product value)" [note]
    B:L  entered values: B=0.116, C=0.116, D=0.116, E=0.116, F=0.116, G=0.116, H=0.116, I=0.116, J=0.116, K=0.116, L=0.116  fmt 0.0%
[10] A="Storage and distribution (paid by GoT)"
    B:L  =B9*(B7+B8)   <- as written in B10  fmt "$"#,##0
        values: B=331296, C=331296, D=331296, E=331296, F=331296, G=331296, H=331296, I=331296, J=331296, K=331296, L=331296
[11] A="Technical assistance (including procurement support) (paid by R4D)" [note]
    B:L  entered values: B=3273651, C=3273651, D=3273651, E=3273651, F=3273651, G=3273651, H=3273651, I=3273651, J=3273651, K=3273651, L=3273651  fmt "$"#,##0
[12] A="Costs of M&E and sharing findings (paid by R4D)" [note]
    B:L  entered values: B=1806747, C=1806747, D=1806747, E=1806747, F=1806747, G=1806747, H=1806747, I=1806747, J=1806747, K=1806747, L=1806747  fmt "$"#,##0
[13] A="Total costs"
    B:L  =B7+B8+B10+B11+B12   <- as written in B13  fmt "$"#,##0
        values: B=8267694, C=8267694, D=8267694, E=8267694, F=8267694, G=8267694, H=8267694, I=8267694, J=8267694, K=8267694, L=8267694
[15] A="Scenario 2"
[16] A="Amox DT procurement paid by GoT" [note]
    B:L  =((0.3+0.3+0.3+0.3)*714000)   <- as written in B16  fmt "$"#,##0
        values: B=856800, C=856800, D=856800, E=856800, F=856800, G=856800, H=856800, I=856800, J=856800, K=856800, L=856800
[17] A="Amox DT procurement paid by R4D" [note]
    B:L  =((0.35+0.5+0.4+0.3+0.1)*714000)+525000   <- as written in B17  fmt "$"#,##0
        values: B=1703100, C=1703100, D=1703100, E=1703100, F=1703100, G=1703100, H=1703100, I=1703100, J=1703100, K=1703100, L=1703100
[18] A="Costs (storage and distribution) to the Government of Tanzania (as % of total product value)" [note]
    B:L  entered values: B=0.116, C=0.116, D=0.116, E=0.116, F=0.116, G=0.116, H=0.116, I=0.116, J=0.116, K=0.116, L=0.116  fmt 0.0%
[19] A="Storage and distribution (paid by GoT)"
    B:L  =B18*(B16+B17)   <- as written in B19  fmt "$"#,##0
        values: B=296948.4, C=296948.4, D=296948.4, E=296948.4, F=296948.4, G=296948.4, H=296948.4, I=296948.4, J=296948.4, K=296948.4, L=296948.4
[20] A="Technical assistance (including procurement support) (paid by R4D)" [note]
    B:L  entered values: B=3273651, C=3273651, D=3273651, E=3273651, F=3273651, G=3273651, H=3273651, I=3273651, J=3273651, K=3273651, L=3273651  fmt "$"#,##0
[21] A="Costs of M&E and sharing findings (paid by R4D)" [note]
    B:L  entered values: B=1806747, C=1806747, D=1806747, E=1806747, F=1806747, G=1806747, H=1806747, I=1806747, J=1806747, K=1806747, L=1806747  fmt "$"#,##0
[22] A="Total costs"
    B:L  =B16+B17+B19+B20+B21   <- as written in B22  fmt "$"#,##0
        values: B=7937246.4, C=7937246.4, D=7937246.4, E=7937246.4, F=7937246.4, G=7937246.4, H=7937246.4, I=7937246.4, J=7937246.4, K=7937246.4, L=7937246.4
[24] A="Counterfactual"
[25] A="Amox DT procurement (paid by GoT)" [note]
    B:L  =4*(((8.08/12)/0.7102)*714000)   <- as written in B25  fmt "$"#,##0
        values: B=2707744.297, C=2707744.297, D=2707744.297, E=2707744.297, F=2707744.297, G=2707744.297, H=2707744.297, I=2707744.297, J=2707744.297, K=2707744.297, L=2707744.297
[26] A="Costs (storage and distribution) to the Government of Tanzania (as % of total product value)" [note]
    B:L  entered values: B=0.116, C=0.116, D=0.116, E=0.116, F=0.116, G=0.116, H=0.116, I=0.116, J=0.116, K=0.116, L=0.116  fmt 0.0%
[27] A="Storage and distribution (paid by GoT)"
    B:L  =B26*B25   <- as written in B27  fmt "$"#,##0
        values: B=314098.3385, C=314098.3385, D=314098.3385, E=314098.3385, F=314098.3385, G=314098.3385, H=314098.3385, I=314098.3385, J=314098.3385, K=314098.3385, L=314098.3385
[28] A="Procurement support (paid by GoT)" [note]
    B:L  =(100000/6)*4   <- as written in B28  fmt "$"#,##0
        values: B=66666.66667, C=66666.66667, D=66666.66667, E=66666.66667, F=66666.66667, G=66666.66667, H=66666.66667, I=66666.66667, J=66666.66667, K=66666.66667, L=66666.66667
[29] A="Total costs"
    B:L  =B25+B27+B28   <- as written in B29  fmt "$"#,##0
        values: B=3088509.303, C=3088509.303, D=3088509.303, E=3088509.303, F=3088509.303, G=3088509.303, H=3088509.303, I=3088509.303, J=3088509.303, K=3088509.303, L=3088509.303
[31] A="Difference in costs between program and counterfactual in scenario 1"
    B:L  =B13-B29   <- as written in B31  fmt "$"#,##0
        values: B=5179184.697, C=5179184.697, D=5179184.697, E=5179184.697, F=5179184.697, G=5179184.697, H=5179184.697, I=5179184.697, J=5179184.697, K=5179184.697, L=5179184.697
[32] A="Difference in costs between program and counterfactual in scenario 2"
    B:L  =B22-B29   <- as written in B32  fmt "$"#,##0
        values: B=4848737.097, C=4848737.097, D=4848737.097, E=4848737.097, F=4848737.097, G=4848737.097, H=4848737.097, I=4848737.097, J=4848737.097, K=4848737.097, L=4848737.097
[34] A="Pediatric amoxicillin coverage"
[36]
    B:E  entered values: B=2019, C=2020, D=2021, E=2022
[37] A="Care-seeking rate in public sector" [note]
    B:E  entered values: B=0.58, C=0.58, D=0.58, E=0.58  fmt 0.0%
[38] A="Percentage of pneumonia positive cases correctly diagnosed by provider" [note]
    B:E  entered values: B=0.18, C=0.18, D=0.18, E=0.18  fmt 0.0%
[39] A="Percentage of correctly diagnosed cases prescribed peds amox" [note]
    B:E  entered values: B=0.76, C=0.78, D=0.8, E=0.82  fmt 0.0%
[40] A="Percentage of incorrectly diagnosed cases prescribed peds amox" [note]
    B:E  entered values: B=0.46, C=0.46, D=0.46, E=0.46  fmt 0.0%
[42] A="Under the program"
[44] A="Scenario 1"
[45] A="Treatment availability in YEAR" [note]
    B:E  entered values: B=0.6968, C=0.7102, D=0.7236, E=0.737  fmt 0.0%
[46] A="Treatment coverage"
    B:E  =(B37*B38*B39*B45)+(B37*(1-B38)*B40*B45)   <- as written in B46  fmt 0.0%
        values: B=0.207730016, C=0.2132077216, D=0.2187413856, E=0.224331008
[48] A="Scenario 2"
[49] A="Treatment availability in YEAR" [note]
    B:E  =((B16+B17)/(B7+B8))*B45   <- as written in B49  fmt 0.00%
        values: B=0.6245582353, C=0.6365689706, D=0.6485797059, E=0.6605904412
[50] A="Treatment coverage"
    B:E  =(B37*B38*B39*B49)+(B37*(1-B38)*B40*B49)   <- as written in B50  fmt 0.0%
        values: B=0.1861933011, C=0.1911030975, D=0.1960630508, E=0.2010731608
[52] A="Counterfactual"
[53] A="Treatment procured in YEAR" [note]
    B:E  =8.08/12   <- as written in B53  fmt 0.0%
        values: B=0.6733333333, C=0.6733333333, D=0.6733333333, E=0.6733333333
[54] A="Availability discount due to inefficiencies in allocation"
    B:E  =(B53-B55)/B53   <- as written in B54  fmt 0%
        values: B=0.4059405941, C=0.3762376238, D=0.3613861386, E=0.3465346535
[55] A="Treatment availability after accounting for inefficiencies in allocation in YEAR" [note]
    B:E  entered values: B=0.4, C=0.42, D=0.43, E=0.44  fmt 0%
[56] A="Improvement in availability due to other country-wide influences" [note]
    B:E  entered values: B=0.05, C=0.05, D=0.05, E=0.05  fmt 0%
[57] A="Treatment availability in YEAR"
    B:E  =(1+B56)*B55   <- as written in B57  fmt 0.0%
        values: B=0.42, C=0.441, D=0.4515, E=0.462
[58] A="Treatment coverage"
    B:E  =(B37*B38*B39*B57)+(B37*(1-B38)*B40*B57)   <- as written in B58  fmt 0.0%
        values: B=0.1252104, C=0.132391728, D=0.136486644, E=0.140625408
[60] A="Deaths averted by the program"
[62]
    B:E  entered values: B=2019, C=2020, D=2021, E=2022
[63] A="Antibiotic efficacy at preventing death in children under 5 with symptoms of ALRI" [note]
    B:E  =D117   <- as written in B63  fmt 0%
        values: B=0.7, C=0.7, D=0.7, E=0.7
[64] A="Deaths with no access to peds amox"
    B:E  =D120   <- as written in B64  fmt #,##0;(#,##0)
        values: B=13759.83872, C=14352.81302, D=13572.77624, E=12835.13236
[65] A="Reduction in pneumonia case fatality rate due to access to antibiotics in the counterfactual"
    B:E  =B58*B63   <- as written in B65  fmt 0.0%
        values: B=0.08764728, C=0.0926742096, D=0.0955406508, E=0.0984377856
[66] A="Reduction in pneumonia case fatality rate due to access to antibiotics with the program (Scenario 1)"
    B:E  =B46*B63   <- as written in B66  fmt 0.0%
        values: B=0.1454110112, C=0.1492454051, D=0.1531189699, E=0.1570317056
[67] A="Reduction in pneumonia case fatality rate due to access to antibiotics with the program (Scenario 2)"
    B:E  =B50*B63   <- as written in B67  fmt 0.0%
        values: B=0.1303353108, C=0.1337721683, D=0.1372441355, E=0.1407512126
[68] A="Deaths in the counterfactual"
    B:E  =B64*(1-B65)   <- as written in B68  fmt #,##0
        values: B=12553.82628, C=13022.67742, D=12276.02436, E=11571.67035
[69] A="Deaths with program (Scenario 1)"
    B:E  =B64*(1-B66)   <- as written in B69  fmt #,##0
        values: B=11759.00666, C=12210.72162, D=11494.52672, E=10819.60963
[70] A="Deaths with the program (Scenario 2)"
    B:E  =B64*(1-B67)   <- as written in B70  fmt #,##0
        values: B=11966.44586, C=12432.8061, D=11709.9923, E=11028.57191
[71] A="Number of under 5 deaths averted by the program in YEAR (Scenario 1)"
    B:E  =B68-B69   <- as written in B71  fmt #,##0
        values: B=794.8196252, C=811.9557915, D=781.4976415, E=752.0607185
[72] A="Number of under 5 deaths averted by the program in YEAR (Scenario 2)"
    B:E  =B68-B70   <- as written in B72  fmt #,##0
        values: B=587.3804187, C=589.8713161, D=566.0320667, E=543.098436
[74] A="Results"
[76] A="Scenario 1"
[77] B="Andrew" | C="Caitlin" | D="Chelsea" | E="Chris" | F="Elie" | G="Holden" | H="Isabel" | I="James" | J="Josh" | K="Natalie" | L="Sophie" | M="Anyone"
[78]
    A:L  ='Moral weights'!A19   <- as written in A78  fmt 0
        values: A=Value assigned to averting a death of an…, B=8, C=40, D=80, E=50, F=15, G=10, H=36, I=30.52, J=10, K=50, L=0.1428571429
[79] A="Total under-5 deaths averted 2019-2022"
    B  =SUM(B71:E71)   <- as written in B79  (pattern 1 of 11 in this row)  fmt #,##0
        values: B=3140.333777
    C  =SUM(B71:E71)   <- as written in C79  (pattern 2 of 11 in this row)  fmt #,##0
        values: C=3140.333777
    D  =SUM(B71:E71)   <- as written in D79  (pattern 3 of 11 in this row)  fmt #,##0
        values: D=3140.333777
    E  =SUM(B71:E71)   <- as written in E79  (pattern 4 of 11 in this row)  fmt #,##0
        values: E=3140.333777
    F  =SUM(B71:E71)   <- as written in F79  (pattern 5 of 11 in this row)  fmt #,##0
        values: F=3140.333777
    G  =SUM(B71:E71)   <- as written in G79  (pattern 6 of 11 in this row)  fmt #,##0
        values: G=3140.333777
    H  =SUM(B71:E71)   <- as written in H79  (pattern 7 of 11 in this row)  fmt #,##0
        values: H=3140.333777
    I  =SUM(B71:E71)   <- as written in I79  (pattern 8 of 11 in this row)  fmt #,##0
        values: I=3140.333777
    J  =SUM(B71:E71)   <- as written in J79  (pattern 9 of 11 in this row)  fmt #,##0
        values: J=3140.333777
    K  =SUM(B71:E71)   <- as written in K79  (pattern 10 of 11 in this row)  fmt #,##0
        values: K=3140.333777
    L  =SUM(B71:E71)   <- as written in L79  (pattern 11 of 11 in this row)  fmt #,##0
        values: L=3140.333777
[80] A="Time discounted total under-5 deaths averted 2019-2022"
    B:L  =SUM(B125:B128)   <- as written in B80  fmt #,##0
        values: B=2887.790455, C=2887.790455, D=2946.479864, E=2966.664088, F=3008.004793, G=3008.004793, H=2946.479864, I=2887.790455, J=2966.664088, K=2966.664088, L=2887.790455
[81] A="Total units of value from instances of under-5 deaths averted 2019-2022"
    B:L  =B80*B78   <- as written in B81  fmt #,##0
        values: B=23102.32364, C=115511.6182, D=235718.3891, E=148333.2044, F=45120.07189, G=30080.04793, H=106073.2751, I=88135.36469, J=29666.64088, K=148333.2044, L=412.5414936
[82] A="Units of value per dollar donated"
    B:L  =B81/B31   <- as written in B82  fmt #,##0.00
        values: B=0.004460610113, C=0.02230305057, D=0.04551264396, E=0.02864026156, F=0.008711809778, G=0.005807873185, H=0.02048068978, I=0.01701722758, J=0.005728052312, K=0.02864026156, L=7.965375202e-05
[83] A="Units of value per $10,000 donated"
    B:L  =B82*10000   <- as written in B83  fmt #,##0
        values: B=44.60610113, C=223.0305057, D=455.1264396, E=286.4026156, F=87.11809778, G=58.07873185, H=204.8068978, I=170.1722758, J=57.28052312, K=286.4026156, L=0.7965375202
[85] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF"
    B:L  =iferror((index('Moral weights'!$A$1:$ZX$69,match(CONCATENATE("Value assigned to ",mid($A85, 30,1000)),'Moral weights'!$A$1:$A$69,0),match(B$1,'Moral weights'!$A$1:$ZX$1,0))/B83)*10000," ")   <- as written in B85  fmt "$"#,##0
        values: B=1793.476631, C=1793.476631, D=1757.753298, E=1745.794112, F=1721.80068, G=1721.80068, H=1757.753298, I=1793.476631, J=1745.794112, K=1745.794112, L=1793.476631
[87] A="Scenario 2"
[88] B="Andrew" | C="Caitlin" | D="Chelsea" | E="Chris" | F="Elie" | G="Holden" | H="Isabel" | I="James" | J="Josh" | K="Natalie" | L="Sophie" | M="Anyone"
[89]
    A:L  ='Moral weights'!A19   <- as written in A89  fmt 0
        values: A=Value assigned to averting a death of an…, B=8, C=40, D=80, E=50, F=15, G=10, H=36, I=30.52, J=10, K=50, L=0.1428571429
[90] A="Total under-5 deaths averted 2019-2022"
    B  =SUM(B72:E72)   <- as written in B90  (pattern 1 of 11 in this row)  fmt #,##0
        values: B=2286.382237
    C  =SUM(B72:E72)   <- as written in C90  (pattern 2 of 11 in this row)  fmt #,##0
        values: C=2286.382237
    D  =SUM(B72:E72)   <- as written in D90  (pattern 3 of 11 in this row)  fmt #,##0
        values: D=2286.382237
    E  =SUM(B72:E72)   <- as written in E90  (pattern 4 of 11 in this row)  fmt #,##0
        values: E=2286.382237
    F  =SUM(B72:E72)   <- as written in F90  (pattern 5 of 11 in this row)  fmt #,##0
        values: F=2286.382237
    G  =SUM(B72:E72)   <- as written in G90  (pattern 6 of 11 in this row)  fmt #,##0
        values: G=2286.382237
    H  =SUM(B72:E72)   <- as written in H90  (pattern 7 of 11 in this row)  fmt #,##0
        values: H=2286.382237
    I  =SUM(B72:E72)   <- as written in I90  (pattern 8 of 11 in this row)  fmt #,##0
        values: I=2286.382237
    J  =SUM(B72:E72)   <- as written in J90  (pattern 9 of 11 in this row)  fmt #,##0
        values: J=2286.382237
    K  =SUM(B72:E72)   <- as written in K90  (pattern 10 of 11 in this row)  fmt #,##0
        values: K=2286.382237
    L  =SUM(B72:E72)   <- as written in L90  (pattern 11 of 11 in this row)  fmt #,##0
        values: L=2286.382237
[91] A="Time discounted total under-5 deaths averted 2019-2022"
    B:L  =SUM(B133:B)   <- as written in B91  fmt #,##0
        values: B=2103.625236, C=2103.625236, D=2146.09841, E=2160.705373, F=2190.622531, G=2190.622531, H=2146.09841, I=2103.625236, J=2160.705373, K=2160.705373, L=2103.625236
[92] A="Total units of value from instances of under-5 deaths averted 2019-2022"
    B:L  =B91*B89   <- as written in B92  fmt #,##0
        values: B=16829.00189, C=84145.00944, D=171687.8728, E=108035.2686, F=32859.33797, G=21906.22531, H=77259.54275, I=64202.64221, J=21607.05373, K=108035.2686, L=300.5178909
[93] A="Units of value per dollar donated"
    B:L  =B92/B32   <- as written in B93  fmt #,##0.00
        values: B=0.003470801066, C=0.01735400533, D=0.03540878157, E=0.02228111495, F=0.006776885879, G=0.00451792392, H=0.01593395171, I=0.01324110607, J=0.00445622299, K=0.02228111495, L=6.197859047e-05
[94] A="Units of value per $10,000 donated"
    B:L  =B93*10000   <- as written in B94  fmt #,##0
        values: B=34.70801066, C=173.5400533, D=354.0878157, E=222.8111495, F=67.76885879, G=45.1792392, H=159.3395171, I=132.4110607, J=44.5622299, K=222.8111495, L=0.6197859047
[96] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF"
    B:L  =iferror((index('Moral weights'!$A$1:$ZX$69,match(CONCATENATE("Value assigned to ",mid($A96, 30,1000)),'Moral weights'!$A$1:$A$69,0),match(B$1,'Moral weights'!$A$1:$ZX$1,0))/B94)*10000," ")   <- as written in B96  fmt "$"#,##0
        values: B=2304.943397, C=2304.943397, D=2259.326541, E=2244.052872, F=2213.40602, G=2213.40602, H=2259.326541, I=2304.943397, J=2244.052872, K=2244.052872, L=2304.943397
[98] A="Supplementary calculations"
[100] A="Decreasing all-cause mortality is modeled" [note]
[101] A="Under-5 mortality, deaths per 1000 live births, 2016" [note]
    B  entered values: B=56.7  fmt #,##0.0
[102] A="Neonatal mortality, deaths per 1000 live births, 2016" [note]
    B  entered values: B=21.7  fmt #,##0.0
[103] A="1-59mo mortality rate, deaths per 1000 live births, 2016"
    B  =B101-B102   <- as written in B103  fmt #,##0.0
        values: B=35
[104] A="Under-5 mortality, deaths per 1000 live births, 2006" [note]
    B  entered values: B=88.5  fmt #,##0.0
[105] A="Neonatal mortality, deaths per 1000 live births, 2006" [note]
    B  entered values: B=27.3  fmt #,##0.0
[106] A="1-59mo mortality rate, deaths per 1000 live births, 2006"
    B  =B104-B105   <- as written in B106  fmt #,##0.0
        values: B=61.2
[107] A="Annual ratio of decrease in 1-59mo mortality rate"
    B  =(B103/B106)^(1/10)   <- as written in B107  fmt #,##0.00
        values: B=0.9456526899
[108] A="Lower cap to mortality rate, 1-59mo, deaths per 1000 live births" [note]
    B  entered values: B=7  fmt #,##0
[110] A="Deaths over time" | B="2017" | C="2018"
    D:Y  =C110+1   <- as written in D110  fmt @
        values: D=2019, E=2020, F=2021, G=2022, H=2023, I=2024, J=2025, K=2026, L=2027, M=2028, N=2029, O=2030, P=2031, Q=2032, R=2033, S=2034, T=2035, U=2036, V=2037, W=2038, X=2039, Y=2040
[111] A="Projected 1-59mo all-cause mortality rate, deaths per 1000 live births" [note]
    B:Y  =MAX($B$103*$B$107^(B110-2016),$B$108)   <- as written in B111  fmt 0
        values: B=33.09784414, C=31.29906534, D=29.59804533, E=27.98947118, F=26.46831871, G=25.02983679, H=23.66953248, I=22.38315706, J=21.16669268, K=20.01633987, L=18.92850564, M=17.89979227, N=16.92698671, O=16.00705051, P=15.13711037, Q=14.31444914, R=13.53649733, S=12.80082512, T=12.1051347, U=11.44725319, V=10.82512577, W=10.23680931, X=9.680466256, Y=9.154358954
[112] A="Population estimate: annual live births in Tanzania, 2015-2020" [note]
    B:D  =10947000/5   <- as written in B112  (pattern 1 of 6 in this row)  fmt #,##0
        values: B=2189400, C=2189400, D=2189400
    E:I  =12075000/5   <- as written in E112  (pattern 2 of 6 in this row)  fmt #,##0
        values: E=2415000, F=2415000, G=2415000, H=2415000, I=2415000
    J:N  =13334000/5   <- as written in J112  (pattern 3 of 6 in this row)  fmt #,##0
        values: J=2666800, K=2666800, L=2666800, M=2666800, N=2666800
    O:S  =14634000/5   <- as written in O112  (pattern 4 of 6 in this row)  fmt #,##0
        values: O=2926800, P=2926800, Q=2926800, R=2926800, S=2926800
    T:X  =15867000/5   <- as written in T112  (pattern 5 of 6 in this row)  fmt #,##0
        values: T=3173400, U=3173400, V=3173400, W=3173400, X=3173400
    Y  =17025000/5   <- as written in Y112  (pattern 6 of 6 in this row)  fmt #,##0
        values: Y=3405000
[113] A="Number of all-cause 1-59mo deaths"
    B:Y  =B112*(B111/1000)   <- as written in B113  fmt #,##0
        values: B=72464.41997, C=68526.17366, D=64801.96045, E=67594.57291, F=63920.98969, G=60447.05584, H=57161.92095, I=54055.3243, J=56447.33604, K=53379.57516, L=50478.53884, M=47735.16603, N=45140.88816, O=46849.43544, P=44303.29464, Q=41895.52975, R=39618.6204, S=37465.45495, T=38414.43447, U=36326.71328, V=34352.45413, W=32485.49065, X=30719.99162, Y=31170.59224
[114] A="Proportion of 1-59mo deaths attributed to ALRI, 2016" [note]
    B:Y  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2, R=0.2, S=0.2, T=0.2, U=0.2, V=0.2, W=0.2, X=0.2, Y=0.2  fmt 0%
[115] A="Number of ALRI deaths if proportion of deaths attributed to ALRI remains at the same level as in 2016"
    B:Y  =B113*B114   <- as written in B115  fmt #,##0;(#,##0)
        values: B=14492.88399, C=13705.23473, D=12960.39209, E=13518.91458, F=12784.19794, G=12089.41117, H=11432.38419, I=10811.06486, J=11289.46721, K=10675.91503, L=10095.70777, M=9547.033206, N=9028.177631, O=9369.887088, P=8860.658929, Q=8379.10595, R=7923.72408, S=7493.09099, T=7682.886893, U=7265.342657, V=6870.490826, W=6497.09813, X=6143.998323, Y=6234.118447
[117] A="Antibiotic efficacy at preventing death in children under 5 with symptoms of ALRI" [note]
    B:Y  entered values: B=0.7, C=0.7, D=0.7, E=0.7, F=0.7, G=0.7, H=0.7, I=0.7, J=0.7, K=0.7, L=0.7, M=0.7, N=0.7, O=0.7, P=0.7, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7  fmt 0%
[118] A="Assumed coverage in 2016: proportion of children with ALRI symptoms who receive antibiotic treatment" [note]
    B:Y  entered values: B=0.083, C=0.083, D=0.083, E=0.083, F=0.083, G=0.083, H=0.083, I=0.083, J=0.083, K=0.083, L=0.083, M=0.083, N=0.083, O=0.083, P=0.083, Q=0.083, R=0.083, S=0.083, T=0.083, U=0.083, V=0.083, W=0.083, X=0.083, Y=0.083  fmt 0.0%
[119] A="Reduction in pneumonia case fatality rate due to access to peds amox in 2016"
    B:Y  =B118*B117   <- as written in B119  fmt 0.0%
        values: B=0.0581, C=0.0581, D=0.0581, E=0.0581, F=0.0581, G=0.0581, H=0.0581, I=0.0581, J=0.0581, K=0.0581, L=0.0581, M=0.0581, N=0.0581, O=0.0581, P=0.0581, Q=0.0581, R=0.0581, S=0.0581, T=0.0581, U=0.0581, V=0.0581, W=0.0581, X=0.0581, Y=0.0581
[120] A="Deaths with no access to peds amox"
    B:Y  =B115/(1-B119)   <- as written in B120  fmt #,##0;(#,##0)
        values: B=15386.86059, C=14550.62611, D=13759.83872, E=14352.81302, F=13572.77624, G=12835.13236, H=12137.57744, I=11477.93275, J=11985.84479, K=11334.44637, L=10718.44969, M=10135.93078, N=9585.070211, O=9947.857616, P=9407.218313, Q=8895.961301, R=8412.489734, S=7955.293545, T=8156.796787, U=7713.496822, V=7294.289018, W=6897.86403, X=6522.983675, Y=6618.662753
[122] A="Time discounted deaths table"
[123] A="Scenario 1" | M="TRANSPOSITION (no time-discount)"
    B:L  =B1   <- as written in B123
        values: B=Andrew, C=Caitlin, D=Chelsea, E=Chris, F=Elie, G=Holden, H=Isabel, I=James, J=Josh, K=Natalie, L=Sophie
[124] A="Discount rate"
    B:L  =Parameters!B3   <- as written in B124  fmt 0.0%
        values: B=0.06, C=0.06, D=0.045, E=0.04, F=0.03, G=0.03, H=0.045, I=0.06, J=0.04, K=0.04, L=0.06
[125]
    A  entered values: A=2019
    B:L  =$M125/(1+B$124)^($A125-2019)   <- as written in B125  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=794.8196252, C=794.8196252, D=794.8196252, E=794.8196252, F=794.8196252, G=794.8196252, H=794.8196252, I=794.8196252, J=794.8196252, K=794.8196252, L=794.8196252
    M  =TRANSPOSE(B71:E71)   <- as written in M125  (pattern 2 of 2 in this row)  fmt #,##0
        values: M=794.8196252
[126]
    A  entered values: A=2020
    B:L  =$M126/(1+B$124)^($A126-2019)   <- as written in B126  fmt #,##0
        values: B=765.9960297, C=765.9960297, D=776.991188, E=780.7267226, F=788.3065937, G=788.3065937, H=776.991188, I=765.9960297, J=780.7267226, K=780.7267226, L=765.9960297
    M  entered values: M=811.9557915  fmt #,##0
[127]
    A  entered values: A=2021
    B:L  =$M127/(1+B$124)^($A127-2019)   <- as written in B127  fmt #,##0
        values: B=695.5301188, C=695.5301188, D=715.6407972, E=722.5384999, F=736.6364799, G=736.6364799, H=715.6407972, I=695.5301188, J=722.5384999, K=722.5384999, L=695.5301188
    M  entered values: M=781.4976415  fmt #,##0
[128]
    A  entered values: A=2022
    B:L  =$M128/(1+B$124)^($A128-2019)   <- as written in B128  fmt #,##0
        values: B=631.4446813, C=631.4446813, D=659.0282537, E=668.5792403, F=688.2420939, G=688.2420939, H=659.0282537, I=631.4446813, J=668.5792403, K=668.5792403, L=631.4446813
    M  entered values: M=752.0607185  fmt #,##0
[131] A="Scenario 2" | M="TRANSPOSITION (no time-discount)"
    B:L  =B1   <- as written in B131
        values: B=Andrew, C=Caitlin, D=Chelsea, E=Chris, F=Elie, G=Holden, H=Isabel, I=James, J=Josh, K=Natalie, L=Sophie
[132] A="Discount rate"
    B:L  =Parameters!B3   <- as written in B132  fmt 0.0%
        values: B=0.06, C=0.06, D=0.045, E=0.04, F=0.03, G=0.03, H=0.045, I=0.06, J=0.04, K=0.04, L=0.06
[133]
    A  entered values: A=2019
    B:L  =$M133/(1+B$132)^($A133-2019)   <- as written in B133  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=587.3804187, C=587.3804187, D=587.3804187, E=587.3804187, F=587.3804187, G=587.3804187, H=587.3804187, I=587.3804187, J=587.3804187, K=587.3804187, L=587.3804187
    M  =TRANSPOSE(B72:E72)   <- as written in M133  (pattern 2 of 2 in this row)  fmt #,##0
        values: M=587.3804187
[134]
    A  entered values: A=2020
    B:L  =$M134/(1+B$132)^($A134-2019)   <- as written in B134  fmt #,##0
        values: B=556.4823737, C=556.4823737, D=564.470159, E=567.1839578, F=572.6905982, G=572.6905982, H=564.470159, I=556.4823737, J=567.1839578, K=567.1839578, L=556.4823737
    M  entered values: M=589.8713161  fmt #,##0
[135]
    A  entered values: A=2021
    B:L  =$M135/(1+B$132)^($A135-2019)   <- as written in B135  fmt #,##0
        values: B=503.7665243, C=503.7665243, D=518.3325168, E=523.328464, F=533.5395105, G=533.5395105, H=518.3325168, I=503.7665243, J=523.328464, K=523.328464, L=503.7665243
    M  entered values: M=566.0320667  fmt #,##0
[136]
    A  entered values: A=2022
    B:L  =$M136/(1+B$132)^($A136-2019)   <- as written in B136  fmt #,##0
        values: B=455.9959194, C=455.9959194, D=475.9153151, E=482.812532, F=497.0120039, G=497.0120039, H=475.9153151, I=455.9959194, J=482.812532, K=482.812532, L=455.9959194
    M  entered values: M=543.098436  fmt #,##0
```
