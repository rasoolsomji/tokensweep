# Source Past spending by categor

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, SMC philanthropic financial report, 2021"
[2] B="Burkina Faso" | C="Chad" | D="Mozambique" | E="Nigeria (excl. Borno)" | F="Borno" | G="Togo" | H="Uganda" | I="Above-country" | J="TOTAL" | K="%"
[3] A="Staff"
    B:I  entered values: B=502224.16, C=639078.27, D=213260.18, E=2423610.91, F=99047.9, G=233816.74, H=220676.8, I=561376.47  fmt #,##0
    J  =SUM(B3:I3)   <- as written in J3  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=4893091.43
    K  =J3/$J$48   <- as written in K3  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.1084919488
[4] A="Sub-total"
    B:J  =B3   <- as written in B4  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=502224.16, C=639078.27, D=213260.18, E=2423610.91, F=99047.9, G=233816.74, H=220676.8, I=561376.47, J=4893091.43
    K  =J4/$J$48   <- as written in K4  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.1084919488
[6] A="Commodities"
[7] A="SPAQ"
    B:I  entered values: B=2548980, C=1166640, D=157270, E=7968738.28, F=2100060, G=0, H=118380, I=0  fmt #,##0
    J  =SUM(B7:I7)   <- as written in J7  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=14060068.28
    K  =J7/$J$48   <- as written in K7  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.3117465164
[8] A="Freight"
    B:I  entered values: B=149443.71, C=107900.56, D=3671.81, E=688747, F=508681.96, G=0, H=17933.26, I=2583.5  fmt #,##0
    J  =SUM(B8:I8)   <- as written in J8  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=1478961.8
    K  =J8/$J$48   <- as written in K8  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.03279224396
[9] A="COVID-19 commodities"
    B:I  entered values: B=627222.84, C=102961.39, D=28661, E=597432.35, F=30421.88, G=12112, H=27379.46, I=0  fmt #,##0
    J  =SUM(B9:I9)   <- as written in J9  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=1426190.92
    K  =J9/$J$48   <- as written in K9  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.03162218292
[10] A="Other SMC commodities"
    B:I  entered values: B=62573.68, C=17417, D=57564, E=2501.61, F=21428.33, G=118523.73, H=60021.14, I=0  fmt #,##0
    J  =SUM(B10:I10)   <- as written in J10  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=340029.49
    K  =J10/$J$48   <- as written in K10  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.007539295463
[11] A="Stock management"
    B:I  entered values: B=172535.19, C=71667.22, D=9102, E=256728.71, F=1195.91, G=0, H=18103.16, I=5210.13  fmt #,##0
    J  =SUM(B11:I11)   <- as written in J11  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=534542.32
    K  =J11/$J$48   <- as written in K11  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.01185212638
[12] A="Sub-total"
    B:H,J  =SUM(B7:B11)   <- as written in B12  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3560755.42, C=1466586.17, D=256268.81, E=9514147.95, F=2661788.08, G=130635.73, H=241817.02, J=17839792.81
    I  =SUM(I6:I11)   <- as written in I12  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=7793.63
    K  =J12/$J$48   <- as written in K12  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.3955523651
[14] A="SMC delivery"
[15] A="Planning"
    B:I  entered values: B=92184.04, C=20081.4, D=63983, E=140643.57, F=9112.53, G=49104.4, H=30077.84, I=0  fmt #,##0
    J  =SUM(B15:I15)   <- as written in J15  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=405186.78
    K  =J15/$J$48   <- as written in K15  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.008983993865
[16] A="Community engagement"
    B:I  entered values: B=328592.58, C=141812.06, D=44834, E=821607.44, F=135356.16, G=5143, H=38253.71, I=0  fmt #,##0
    J  =SUM(B16:I16)   <- as written in J16  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=1515598.95
    K  =J16/$J$48   <- as written in K16  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.03360458026
[17] A="Training & implementation tools"
    B:I  entered values: B=467529.95, C=284812.16, D=141807, E=1644276.71, F=509756.21, G=303422.88, H=138667.18, I=0  fmt #,##0
    J  =SUM(B17:I17)   <- as written in J17  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=3490272.09
    K  =J17/$J$48   <- as written in K17  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.07738797165
[18] A="SPAQ administration"
    B:I  entered values: B=2088964.21, C=1268058.54, D=92745, E=4181175.18, F=615282.63, G=319636, H=124691.61, I=0  fmt #,##0
    J  =SUM(B18:I18)   <- as written in J18  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=8690553.17
    K  =J18/$J$48   <- as written in K18  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.1926910754
[19] A="Supervision"
    B:I  entered values: B=811219.66, C=357820.28, D=44060, E=2396255.03, F=187479.93, G=64603.54, H=55730.24, I=0  fmt #,##0
    J  =SUM(B19:I19)   <- as written in J19  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=3917168.68
    K  =J19/$J$48   <- as written in K19  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.08685332574
[20] A="Technical and M&E"
    B:I  entered values: B=415461.22, C=217062.35, D=75844, E=468026.42, F=39277.18, G=57026, H=49359.84, I=21185.47  fmt #,##0
    J  =SUM(B20:I20)   <- as written in J20  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=1343242.48
    K  =J20/$J$48   <- as written in K20  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.02978301069
[21] A="Digital"
    B:C,E:I  entered values: B=0, C=0, E=0, F=0, G=0, H=0, I=190503.55  fmt #,##0
    D  entered values: D=0
    J  =SUM(B21:I21)   <- as written in J21  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=190503.55
    K  =J21/$J$48   <- as written in K21  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.004223935254
[22] A="Sub-total"
    B:J  =SUM(B15:B21)   <- as written in B22  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4203951.66, C=2289646.79, D=463273, E=9651984.35, F=1496264.64, G=798935.82, H=436780.42, I=211689.02, J=19552525.7
    K  =J22/$J$48   <- as written in K22  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.4335278928
[24] A="Malaria Consortium operational costs"
[25] A="Travel"
    B:I  entered values: B=4859.82, C=0, D=5419.73, E=215804.54, F=0, G=6942.2, H=0, I=6127.94  fmt #,##0
    J  =SUM(B25:I25)   <- as written in J25  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=239154.23
    K  =J25/$J$48   <- as written in K25  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.005302641254
[26] A="Equipment"
    B:I  entered values: B=46127.5, C=37388.15, D=7127.75, E=0, F=0, G=11545.5, H=80898.13, I=0  fmt #,##0
    J  =SUM(B26:I26)   <- as written in J26  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=183087.03
    K  =J26/$J$48   <- as written in K26  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.004059492647
[27] A="Overheads"
    B:I  entered values: B=145443.61, C=220519.81, D=51143.26, E=436145.56, F=22917.56, G=43298.83, H=88798.41, I=68036.56  fmt #,##0
    J  =SUM(B27:I27)   <- as written in J27  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=1076303.6
    K  =J27/$J$48   <- as written in K27  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.02386431497
[28] A="Sub-total"
    B:J  =SUM(B25:B27)   <- as written in B28  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=196430.93, C=257907.96, D=63690.74, E=651950.1, F=22917.56, G=61786.53, H=169696.54, I=74164.5, J=1498544.86
    K  =J28/$J$48   <- as written in K28  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.03322644887
[30] A="Research"
[31] A="Staff"
    B:I  entered values: B=36284.97, C=54202.14, D=58937.86, E=41736.93, F=0, G=17113.42, H=49362.96, I=190829.76  fmt #,##0
    J  =SUM(B31:I31)   <- as written in J31  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=448468.04
    K  =J31/$J$48   <- as written in K31  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=0.009943646532
[32] A="5 cycles"
    B:I  entered values: B=3121.77, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt #,##0
    J  =SUM(B32:I32)   <- as written in J32  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=3121.77
    K  =J32/$J$48   <- as written in K32  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=6.921736816e-05
[33] A="Vitamin A supplementation"
    B:I  entered values: B=0, C=0, D=0, E=1944.68, F=0, G=0, H=0, I=0  fmt #,##0
    J  =SUM(B33:I33)   <- as written in J33  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=1944.68
    K  =J33/$J$48   <- as written in K33  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=4.311836923e-05
[34] A="Reveal usability"
    B:I  entered values: B=0, C=0, D=0, E=10786.82, F=0, G=0, H=0, I=0  fmt #,##0
    J  =SUM(B34:I34)   <- as written in J34  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=10786.82
    K  =J34/$J$48   <- as written in K34  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=0.0002391704998
[35] A="COVID-19 compliance"
    B:I  entered values: B=34452.12, C=0, D=0, E=105597.95, F=0, G=0, H=0, I=0  fmt #,##0
    J  =SUM(B35:I35)   <- as written in J35  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=140050.07
    K  =J35/$J$48   <- as written in K35  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=0.003105256715
[36] A="Mozambique SMC implementation study"
    B:I  entered values: B=0, C=0, D=131910.9, E=0, F=0, G=0, H=0, I=0  fmt #,##0
    J  =SUM(B36:I36)   <- as written in J36  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=131910.9
    K  =J36/$J$48   <- as written in K36  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=0.00292479117
[37] A="Uganda SMC implementation study"
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=321057.81, I=0  fmt #,##0
    J  =SUM(B37:I37)   <- as written in J37  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=321057.81
    K  =J37/$J$48   <- as written in K37  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=0.007118646357
[38] A="Role models"
    B:I  entered values: B=8180.45, C=31930.1, D=0, E=0, F=0, G=14323.24, H=0, I=0  fmt #,##0
    J  =SUM(B38:I38)   <- as written in J38  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=54433.79
    K  =J38/$J$48   <- as written in K38  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=0.001206931863
[39] A="Lead mothers"
    B:I  entered values: B=0, C=0, D=0, E=19290.45, F=0, G=0, H=0, I=0  fmt #,##0
    J  =SUM(B39:I39)   <- as written in J39  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=19290.45
    K  =J39/$J$48   <- as written in K39  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=0.0004277170258
[40] A="Other research costs"
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=14707.55  fmt #,##0
    J  =SUM(B40:I40)   <- as written in J40  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=14707.55
    K  =J40/$J$48   <- as written in K40  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=0.0003261027889
[41] A="Sub-total"
    B:J  =SUM(B31:B40)   <- as written in B41  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=82039.31, C=86132.24, D=190848.76, E=179356.83, F=0, G=31436.66, H=370420.77, I=205537.31, J=1145771.88
    K  =J41/$J$48   <- as written in K41  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=0.02540459869
[43] A="External relations"
[44] A="Staff"
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=57847.88  fmt #,##0
    J  =SUM(B44:I44)   <- as written in J44  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=57847.88
    K  =J44/$J$48   <- as written in K44  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=0.001282630689
[45] A="External relations activities"
    B:I  entered values: B=78103.07, C=3204.22, D=23379.1, E=0, F=0, G=0, H=4989, I=3713.62  fmt #,##0
    J  =SUM(B45:I45)   <- as written in J45  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=113389.01
    K  =J45/$J$48   <- as written in K45  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=0.002514115022
[46] A="Sub-total"
    B:J  =SUM(B44:B45)   <- as written in B46  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=78103.07, C=3204.22, D=23379.1, E=0, F=0, G=0, H=4989, I=61561.5, J=171236.89
    K  =J46/$J$48   <- as written in K46  (pattern 2 of 2 in this row)  fmt 0.0%
        values: K=0.003796745711
[48] A="TOTAL (excl. management fee)"
    B:J  =B46+B41+B28+B22+B12+B4   <- as written in B48  fmt #,##0
        values: B=8623504.55, C=4742555.65, D=1210720.59, E=22421050.14, F=4280018.18, G=1256611.48, H=1444380.55, I=1122122.43, J=45100963.57
[49] A="Management fee (12%)"
    B:I  =B48*0.12   <- as written in B49  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1034820.546, C=569106.678, D=145286.4708, E=2690526.017, F=513602.1816, G=150793.3776, H=173325.666, I=134654.6916
    J  =SUM(B49:I49)   <- as written in J49  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=5412115.628
[50] A="TOTAL (incl. management fee)"
    B:J  =B48+B49   <- as written in B50  fmt #,##0
        values: B=9658325.096, C=5311662.328, D=1356007.061, E=25111576.16, F=4793620.362, G=1407404.858, H=1617706.216, I=1256777.122, J=50513079.2
[52] A="Country budget (excl. SPAQ & freight)"
    B:H  =B4+B9+B10+B11+B22+B28+B41+B46   <- as written in B52  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5925080.84, C=3468015.09, D=1049778.78, E=13763564.86, F=1671276.22, G=1256611.48, H=1308067.29
    I  =I4+I8+I9+I10+I11+I22+I28+I41+I46   <- as written in I52  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=1122122.43
[54] A="Per Country report"
    B,D:I  entered values: B=5925080.84, D=1049778.32, E=13763564.86, F=1671276.22, G=1256611.86, H=1308067.29, I=1122122.43  fmt #,##0
    C  entered values: C=3468015.09  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[56] A="Check 0"
    B:I  =B54-B52   <- as written in B56  fmt #,##0
        values: B=0, C=-4.656612873e-10, D=-0.46, E=-1.862645149e-09, F=2.328306437e-10, G=0.3800000001, H=2.328306437e-10, I=0
```
