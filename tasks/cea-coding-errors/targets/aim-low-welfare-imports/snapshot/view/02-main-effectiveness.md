# Main - Effectiveness

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="DATA FOR CONVERSION CALCULATIONS"
[2] G="All countries" | H="Lower-welfare countries" | I="Non-agreement countries" | J="Lower-welfare, non-agreement countries"
[3] A="Proportion of finfish who are farmed" | G="Scenario 1" | H="Scenario 2" | I="Scenario 3" | J="Scenario 4"
[4] A="Uses fish production in China - a problematic assumption"
[5] B="Production (t)" | F="Imports from FAO data"
[6] A="Fish (farmed)" | C="Fishcount (2017)" | F="See tab: Intermediate - Import Numbers"
    B  entered values: B=26829152  fmt #,##0
[7] A="Fish (wild-caught)" | C="Fishcount (2007-16)" | F="Import (t)"
    B  entered values: B=11267868  fmt #,##0
[8] A="Percent farmed" | F="Cheese"
    B  =B6/(B6+B7)   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.7042322995
    G:J  ='Intermediate - Import Numbers'!I3   <- as written in G8  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=499421, H=42022, I=1610, J=63
    C:E  EMPTY (no value, no formula)
[9] F="Chickens"
    G:J  ='Intermediate - Import Numbers'!I4   <- as written in G9  fmt #,##0
        values: G=939000, H=241470.6281, I=256433.9364, J=208723.682
[10] A="Conversion of milk to cows" | F="Cows"
    G:J  ='Intermediate - Import Numbers'!I5   <- as written in G10  fmt #,##0
        values: G=303208, H=3080, I=27824, J=732
[11] A="From milk production in UK - possibly okay, most milk imports come from Europe" | F="Eggs"
    G:J  ='Intermediate - Import Numbers'!I6   <- as written in G11  fmt #,##0
        values: G=76457, H=1668, I=391, J=388
[12] A="Yield of milk per cow annual (L)" | C="House of Commons" | F="Goats"
    B  entered values: B=8200
    G:J  ='Intermediate - Import Numbers'!I7   <- as written in G12  fmt #,##0
        values: G=818, H=114, I=0, J=0
    D:E  EMPTY (no value, no formula)
[13] A="Density of milk (g/mL)" | C="Quora" | F="Milk"
    B  entered values: B=1.03
    G:J  ='Intermediate - Import Numbers'!I8   <- as written in G13  fmt #,##0
        values: G=217227, H=8199, I=13, J=13
    D:E  EMPTY (no value, no formula)
[14] A="Yield of milk per cow annual (kg)" | F="Milk (condensed)"
    B  =B13*B12   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=8446
    G:J  ='Intermediate - Import Numbers'!I9   <- as written in G14  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=51014, H=135, I=0, J=0
    C:E  EMPTY (no value, no formula)
[15] A="Yield of milk per cow annual (t)" | F="Milk (dried)"
    B  =B14/1000   <- as written in B15  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=8.446
    G:J  ='Intermediate - Import Numbers'!I10   <- as written in G15  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=44729, H=961, I=837, J=0
    C:E  EMPTY (no value, no formula)
[16] F="Non-chicken birds"
    G:J  ='Intermediate - Import Numbers'!I11   <- as written in G16  fmt #,##0
        values: G=0, H=0, I=0, J=0
[17] A="Conversion of dairy to milk" | F="Other meat"
    G:J  ='Intermediate - Import Numbers'!I12   <- as written in G17  fmt #,##0
        values: G=53785, H=3256, I=41536, J=3210
[18] A="Source: Defra" | F="Pigs"
    G:J  ='Intermediate - Import Numbers'!I13   <- as written in G18  fmt #,##0
        values: G=1008311, H=11909.78797, I=1862.24439, J=1796.085708
[19] A="From milk production in UK - possibly okay, most milk imports come from Europe" | F="Rabbit"
    G:J  ='Intermediate - Import Numbers'!I14   <- as written in G19  fmt #,##0
        values: G=53, H=0, I=0, J=0
[20] A="Dairy product" | B="L milk/kg product" | C="wt milk/wt product" | F="Sheep"
    G:J  ='Intermediate - Import Numbers'!I15   <- as written in G20  fmt #,##0
        values: G=71400, H=11263.69529, I=1686.064618, J=535.0836877
[21] A="Butter" | F="Wool"
    B  entered values: B=2.04
    C  =B21*B$13   <- as written in C21  (pattern 1 of 2 in this row)
        values: C=2.1012
    G:J  ='Intermediate - Import Numbers'!I16   <- as written in G21  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=22226, H=5617, I=9880, J=4688
    D:E  EMPTY (no value, no formula)
[22] A="Cheese"
    B  entered values: B=9.5
    C  =B22*B$13   <- as written in C22
        values: C=9.785
[23] A="Condensed milk" | F="Finfish imports"
    B  entered values: B=2.7
    C  =B23*B$13   <- as written in C23
        values: C=2.781
[24] A="Milk powder" | F="See tab: Data - Fish"
    B  entered values: B=10.1
    C  =B24*B$13   <- as written in C24
        values: C=10.403
[25] A="Cream" | F="Import (t)"
    B  entered values: B=1
    C  =B25*B$13   <- as written in C25
        values: C=1.03
[26] A="Yoghurt" | F="Finfish (farmed + wild-caught)"
    B  entered values: B=1.1
    C  =B26*B$13   <- as written in C26  (pattern 1 of 2 in this row)
        values: C=1.133
    G:J  ='Data - Fish'!E53   <- as written in G26  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=568568.979, H=260855.517, I=326551.591, J=240855.212
    D:E  EMPTY (no value, no formula)
[28] A="Conversion of eggs to chickens" | F="Converting finfish to farmed finfish only"
[29] A="Eggs per case" | C="Source: Defra" | F="Import (t)"
    B  entered values: B=360
[30] F="Finfish (farmed)"
    G:J  =G26*$B$8   <- as written in G30  fmt #,##0
        values: G=400404.6395, H=183702.8806, I=229968.1778, J=169618.0198
[31] A="Source: UK egg statistics"
[32] A="Thousand cases (arbitrary datapoint)" | F="Converting dairy to milk equivalent"
    B  entered values: B=1244  fmt #,##0
[33] A="Thousand tonnes (the same datapoint)" | F="Import (t)"
    B  entered values: B=27.3  fmt #,##0.00
[34] A="Cases (the same datapoint)" | F="Cheese"
    B  =B32*1000   <- as written in B34  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1244000
    G:J  =G8*$C$22   <- as written in G34  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=4886834.485, H=411185.27, I=15753.85, J=616.455
    C:E  EMPTY (no value, no formula)
[35] A="Tonnes (the same datapoint)" | F="Milk"
    B  =B33*1000   <- as written in B35  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=27300
    G:J  =G13   <- as written in G35  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=217227, H=8199, I=13, J=13
    C:E  EMPTY (no value, no formula)
[36] A="Eggs (the same datapoint)" | F="Milk (condensed)"
    B  =B34*B29   <- as written in B36  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=447840000
    G:J  =G14*$C$23   <- as written in G36  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=141869.934, H=375.435, I=0, J=0
    C:E  EMPTY (no value, no formula)
[37] A="Tonnes per egg" | F="Milk (dried)"
    B  =B35/B36   <- as written in B37  (pattern 1 of 2 in this row)  fmt #,##0.000000000
        values: B=6.095927117e-05
    G:J  =G15*$C$24   <- as written in G37  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=465315.787, H=9997.283, I=8707.311, J=0
    C:E  EMPTY (no value, no formula)
[38] A="Eggs per tonne"
    B  =B36/B35   <- as written in B38  fmt #,##0
        values: B=16404.3956
[39] F="Total dairy imports, milk equivalent"
[40] A="Eggs per chicken" | F="Import (t)"
[41] A="From egg production in UK - possibly okay, most egg imports come from Europe" | F="Dairy"
    G:J  =sum(G34:G37)   <- as written in G41  fmt #,##0
        values: G=5711247.206, H=429756.988, I=24474.161, J=629.455
[42] B="Source: OWID"
[43] A="Kg eggs per chicken per year" | F="Converting dairy imports to cows required"
    B  entered values: B=13.71  fmt #,##0.00
[44] A="t eggs per chicken per year" | F="Implied number of animals supplying (animal-years)"
    B  =B43/1000   <- as written in B44  fmt #,##0.0000
        values: B=0.01371
[45] A="Eggs per chicken per year" | F="Cows (dairy)"
    B  =B44*B38   <- as written in B45  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=224.9042637
    G:J  =G41/$B$15   <- as written in G45  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=676207.3415, H=50882.90173, I=2897.722117, J=74.52699503
    C:E  EMPTY (no value, no formula)
[47] A="Conversion of wool to sheep" | F="Converting egg imports to laying chickens required"
[48] A="From wool production in Aus due to data quality - similar to blogs etc elsewhere" | F="Import (eggs)"
[49] A="Source: Australian wool industry" | F="Eggs"
    G:J  =G11*$B$38   <- as written in G49  fmt #,##0
        values: G=1254230875, H=27362531.87, I=6414118.681, J=6364905.495
[50] A="Wool yield (kg/sheep/year)"
    B  entered values: B=4.45
[51] F="Implied number of animals supplying for eggs (animal-years)"
[52] A="Mean weights of animals" | F="Chickens (eggs)"
    G:J  =G49/$B$45   <- as written in G52  fmt #,##0
        values: G=5576732.312, H=121663.0197, I=28519.32896, J=28300.51058
[53] B="Weight (kg)" | C="Country"
[54] A="Chickens and other birds (meat)" | C="UK" | D="Source: OWID" | F="Converting wool imports to sheep required"
    B  entered values: B=1.66
[55] A="Cows (meat)" | C="UK" | D="Source: OWID" | F="Implied number of animals supplying (animal-years)"
    B  entered values: B=328
[56] A="Goats" | C="Assuming equal to sheep due to time constraints" | F="Sheep (wool)"
    B  =B60   <- as written in B56  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=14.11362
    G:J  =G21*1000/$B$50   <- as written in G56  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=4994606.742, H=1262247.191, I=2220224.719, J=1053483.146
    D:E  EMPTY (no value, no formula)
[57] A="Other meat" | C="Assuming equal to pigs due to time constraints"
    B  =B58   <- as written in B57
        values: B=84.8
[58] A="Pigs" | C="UK" | D="Source: OWID" | F="Converting imports (t) to imports (individuals)"
    B  entered values: B=84.8
[59] A="Rabbit" | C="EU" | D="Source: Global Trade Mag" | F="Import (individuals)"
    B  =1631/1000   <- as written in B59
        values: B=1.631
[60] A="Sheep (meat)" | C="UK" | D="Source: ADHB" | F="Chickens and other birds (meat)"
    B  =40.05*0.3524   <- as written in B60  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=14.11362
    G:J  =G9*1000/$B$54   <- as written in G60  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=565662650.6, H=145464233.8, I=154478274.9, J=125737157.8
    E  EMPTY (no value, no formula)
[61] A="Finfish (farmed)" | C="UK Imports" | D="See tab: Intermediate - Fish Biology" | F="Cows (meat)"
    B  ='Intermediate - Fish Biology'!G14   <- as written in B61  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=4.547459015
    G:J  =G10*1000/$B$55   <- as written in G61  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=924414.6341, H=9390.243902, I=84829.26829, J=2231.707317
    E  EMPTY (no value, no formula)
[62] F="Goats"
    G:J  =G12*1000/$B$56   <- as written in G62  fmt #,##0
        values: G=57958.19924, H=8077.304051, I=0, J=0
[63] A="Lifespans of animals" | F="Other meat"
    G:J  =G17*1000/$B$57   <- as written in G63  fmt #,##0
        values: G=634257.0755, H=38396.22642, I=489811.3208, J=37853.77358
[64] B="Lifespan (years)" | C="Country" | F="Pigs"
    G:J  =G18*1000/$B$58   <- as written in G64  fmt #,##0
        values: G=11890459.91, H=140445.6129, I=21960.42913, J=21180.25599
[65] A="Chickens and other birds (meat)" | C="UK" | D="Source: BBC" | F="Rabbit"
    B  =average(33,38)/365.25   <- as written in B65  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.09719370294
    G:J  =G19*1000/$B$59   <- as written in G65  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=32495.40159, H=0, I=0, J=0
    E  EMPTY (no value, no formula)
[66] A="Cows (meat)" | C="UK" | D="Source: Moran et al" | F="Sheep (meat)"
    B  =715/365.25   <- as written in B66  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.957563313
    G:J  =G20*1000/$B$60   <- as written in G66  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=5058943.064, H=798072.7336, I=119463.6541, J=37912.57578
    E  EMPTY (no value, no formula)
[67] A="Goats" | C="Assuming equal to sheep due to time constraints" | F="Finfish (farmed)"
    B  =B71   <- as written in B67  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.5416666667
    G:J  =G30*1000/$B$61   <- as written in G67  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=88050192.02, H=40396819.4, I=50570698.29, J=37299515.89
    D:E  EMPTY (no value, no formula)
[68] A="Other meat" | C="Assuming equal to cows due to time constraints"
    B  =B66   <- as written in B68  fmt #,##0.00
        values: B=1.957563313
[69] A="Pigs" | C="UK" | D="Source: Crossan et al 2014" | F="Animal-years imported annually, if ask successful"
    B  =average(22,23)/52   <- as written in B69  fmt #,##0.00
        values: B=0.4326923077
[70] A="Rabbit" | C="US" | D="Source: FEP" | F="Import (animal-years)"
    B  entered values: B=0.25
[71] A="Sheep (meat)" | C="UK" | D="Source: Texel" | F="Chickens and other birds (meat)"
    B  =average(6,7)/12   <- as written in B71  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.5416666667
    G:J  =G60*$B$65   <- as written in G71  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=54978847.63, H=14138207.53, I=15014315.56, J=12220859.97
    E  EMPTY (no value, no formula)
[72] A="Finfish (farmed)" | C="UK Imports" | D="See tab: Intermediate - Fish Biology" | F="Cows (meat)"
    B  ='Intermediate - Fish Biology'!E11   <- as written in B72  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.99269702
    G:J  =G61*$B$66   <- as written in G72  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=1809600.174, H=18381.99696, I=166058.6635, J=4368.708369
    E  EMPTY (no value, no formula)
[73] F="Goats"
    G:J  =G62*$B$67   <- as written in G73  fmt #,##0
        values: G=31394.02459, H=4375.206361, I=0, J=0
[74] A="Probabilities of success" | F="Other meat"
    G:J  =G63*$B$68   <- as written in G74  fmt #,##0
        values: G=1241598.382, H=75163.04418, I=958836.6717, J=74101.15842
[75] A="Probability of success currently" | F="Pigs"
    B  entered values: B=0.1  fmt 0%
    G:J  =G64*$B$69   <- as written in G75  fmt #,##0
        values: G=5144910.536, H=60769.73635, I=9502.108759, J=9164.533842
    C:E  EMPTY (no value, no formula)
[76] A="Probability of success with further help" | F="Rabbit"
    B  entered values: B=0.15  fmt 0%
    G:J  =G65*$B$70   <- as written in G76  fmt #,##0
        values: G=8123.850399, H=0, I=0, J=0
    C:E  EMPTY (no value, no formula)
[77] A="Change in probability due to further help" | F="Sheep (meat)"
    B  =B76-B75   <- as written in B77  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    G:J  =G66*$B$71   <- as written in G77  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=2740260.826, H=432289.3974, I=64709.47931, J=20535.97855
    C:E  EMPTY (no value, no formula)
[78] F="Finfish (farmed)"
    G:J  =G67*$B$72   <- as written in G78  fmt #,##0
        values: G=175457355.3, H=80498621.65, I=100772079.8, J=74326634.17
[79] F="Cows (dairy)"
    G:J  =G45   <- as written in G79  fmt #,##0
        values: G=676207.3415, H=50882.90173, I=2897.722117, J=74.52699503
[80] F="Chickens (eggs)"
    G:J  =G52   <- as written in G80  fmt #,##0
        values: G=5576732.312, H=121663.0197, I=28519.32896, J=28300.51058
[81] F="Sheep (wool)"
    G:J  =G56   <- as written in G81  fmt #,##0
        values: G=4994606.742, H=1262247.191, I=2220224.719, J=1053483.146
[83] F="Sum of animal-years imported annually, if ask successful"
[84] F="Import (animal-years)"
[85] F="Non-fish"
    G:J  =sum(G71:G77,G79:G81)   <- as written in G85  fmt #,##0
        values: G=77202281.82, H=16163980.02, I=18465064.26, J=13410888.53
[86] F="Fish"
    G:J  =G78   <- as written in G86  fmt #,##0
        values: G=175457355.3, H=80498621.65, I=100772079.8, J=74326634.17
[88] F="Sum of animal-years imported annually, in expectation"
[89] F="Import (animal-years)"
[90] F="Non-fish"
    G:J  =G85*$B$77   <- as written in G90  fmt #,##0
        values: G=3860114.091, H=808199.0011, I=923253.2129, J=670544.4265
[91] F="Fish"
    G:J  =G86*$B$77   <- as written in G91  fmt #,##0
        values: G=8772867.764, H=4024931.083, I=5038603.99, J=3716331.709
[93] F="Species percentages, regrouped for graphing"
[94] F="NOTE: REORDERED AND RECATEGORISED!"
[95] F="Chickens and other birds (meat)"
    G:J  =G71/G85   <- as written in G95  fmt 0.0%
        values: G=0.7121401898, H=0.8746736577, I=0.8131201362, J=0.9112640031
[96] F="Sheep (wool)"
    G:J  =G81/G85   <- as written in G96  fmt 0.0%
        values: G=0.06469506631, H=0.07809012318, I=0.1202392089, J=0.07855431381
[97] F="Sheep (meat)"
    G:J  =G77/G85   <- as written in G97  fmt 0.0%
        values: G=0.03549455744, H=0.02674399478, I=0.003504427518, J=0.00153129142
[98] F="Chickens (eggs)"
    G:J  =G80/G85   <- as written in G98  fmt 0.0%
        values: G=0.07223533011, H=0.007526798445, I=0.001544502015, J=0.00211026365
[99] F="Other"
    G:J  =(G73+G74+G76)/G85   <- as written in G99  fmt 0.0%
        values: G=0.01659427969, H=0.00492070953, I=0.05192706932, J=0.005525447345
[100] F="Pigs"
    G:J  =G75/G85   <- as written in G100  fmt 0.0%
        values: G=0.06664194911, H=0.003759577546, I=0.0005145992793, J=0.0006833651493
[101] F="Cows (dairy)"
    G:J  =G79/G85   <- as written in G101  fmt 0.0%
        values: G=0.008758903565, H=0.003147919117, I=0.0001569299774, J=5.557200394e-06
[102] F="Cows (meat)"
    G:J  =G72/G85   <- as written in G102  fmt 0.0%
        values: G=0.02343972394, H=0.001137219728, I=0.008993126758, J=0.0003257583089
```
