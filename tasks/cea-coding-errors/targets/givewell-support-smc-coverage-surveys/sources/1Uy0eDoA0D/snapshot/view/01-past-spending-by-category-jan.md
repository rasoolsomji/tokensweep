# Past spending by category, Jan-

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Malaria Consortium spending of GiveWell-directed funds on SMC in the period January to December 2021" [note]
[3] A="Category" | B="Expenditure (USD)"
[4] B="Burkina Faso" | C="Chad" | D="Mozambique" | E="Nigeria (excl. Borno)" | F="Borno" | G="Togo" | H="Uganda" | I="Above-country" | J="Total" | K="Percentage of total spending" [note]
[5] A="SPAQ"
    B:I  ='Source Past spending by categor'!B7   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2548980, C=1166640, D=157270, E=7968738.28, F=2100060, G=0, H=118380, I=0
    J  =sum(B5:I5)   <- as written in J5  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=14060068.28
    K  =J5/J$23   <- as written in K5  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.2783451039
[6] A="Freight"
    B:I  ='Source Past spending by categor'!B8   <- as written in B6  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=149443.71, C=107900.56, D=3671.81, E=688747, F=508681.96, G=0, H=17933.26, I=2583.5
    J  =sum(B6:I6)   <- as written in J6  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=1478961.8
    K  =J6/J$23   <- as written in K6  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.02927878925
[7] A="Other commodities and management"
    B:I  =SUM('Source Past spending by categor'!B9:B11)   <- as written in B7  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=862331.71, C=192045.61, D=95327, E=856662.67, F=53046.12, G=130635.73, H=105503.76, I=5210.13
    J  =sum(B7:I7)   <- as written in J7  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=2300762.73
    K  =J7/J$23   <- as written in K7  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.0455478614
[8] A="Total commodities costs"
    B:I  =sum(B5:B7)   <- as written in B8  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3560755.42, C=1466586.17, D=256268.81, E=9514147.95, F=2661788.08, G=130635.73, H=241817.02, I=7793.63
    J  =sum(B8:I8)   <- as written in J8  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=17839792.81
    K  =J8/J$23   <- as written in K8  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.3531717546
[9] A="Planning"
    B:I  ='Source Past spending by categor'!B15   <- as written in B9  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=92184.04, C=20081.4, D=63983, E=140643.57, F=9112.53, G=49104.4, H=30077.84, I=0
    J  =sum(B9:I9)   <- as written in J9  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=405186.78
    K  =J9/J$23   <- as written in K9  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.008021423093
[10] A="Community engagement"
    B:I  ='Source Past spending by categor'!B16   <- as written in B10  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=328592.58, C=141812.06, D=44834, E=821607.44, F=135356.16, G=5143, H=38253.71, I=0
    J  =sum(B10:I10)   <- as written in J10  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=1515598.95
    K  =J10/J$23   <- as written in K10  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.03000408952
[11] A="Training and implementation tools"
    B:I  ='Source Past spending by categor'!B17   <- as written in B11  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=467529.95, C=284812.16, D=141807, E=1644276.71, F=509756.21, G=303422.88, H=138667.18, I=0
    J  =sum(B11:I11)   <- as written in J11  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=3490272.09
    K  =J11/J$23   <- as written in K11  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.06909640326
[12] A="SPAQ administration"
    B:I  ='Source Past spending by categor'!B18   <- as written in B12  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2088964.21, C=1268058.54, D=92745, E=4181175.18, F=615282.63, G=319636, H=124691.61, I=0
    J  =sum(B12:I12)   <- as written in J12  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=8690553.17
    K  =J12/J$23   <- as written in K12  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.172045603
[13] A="Supervision"
    B:I  ='Source Past spending by categor'!B19   <- as written in B13  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=811219.66, C=357820.28, D=44060, E=2396255.03, F=187479.93, G=64603.54, H=55730.24, I=0
    J  =sum(B13:I13)   <- as written in J13  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=3917168.68
    K  =J13/J$23   <- as written in K13  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.07754761227
[14] A="Monitoring and evaluation"
    B:I  ='Source Past spending by categor'!B20   <- as written in B14  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=415461.22, C=217062.35, D=75844, E=468026.42, F=39277.18, G=57026, H=49359.84, I=21185.47
    J  =sum(B14:I14)   <- as written in J14  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=1343242.48
    K  =J14/J$23   <- as written in K14  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.02659197383
[15] A="Digital"
    B:I  ='Source Past spending by categor'!B21   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=190503.55
    J  =sum(B15:I15)   <- as written in J15  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=190503.55
    K  =J15/J$23   <- as written in K15  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.003771370762
[16] A="Total SMC implementation costs"
    B:I  =SUM(B9:B15)   <- as written in B16  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4203951.66, C=2289646.79, D=463273, E=9651984.35, F=1496264.64, G=798935.82, H=436780.42, I=211689.02
    J  =sum(B16:I16)   <- as written in J16  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=19552525.7
    K  =J16/J$23   <- as written in K16  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.3870784757
[17] A="Staff"
    B:I  ='Source Past spending by categor'!B4   <- as written in B17  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=502224.16, C=639078.27, D=213260.18, E=2423610.91, F=99047.9, G=233816.74, H=220676.8, I=561376.47
    J  =SUM(B17:I17)   <- as written in J17  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=4893091.43
    K  =J17/J$23   <- as written in K17  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.09686781142
[18] A="Travel"
    B:I  ='Source Past spending by categor'!B25   <- as written in B18  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4859.82, C=0, D=5419.73, E=215804.54, F=0, G=6942.2, H=0, I=6127.94
    J  =SUM(B18:I18)   <- as written in J18  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=239154.23
    K  =J18/J$23   <- as written in K18  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.004734501119
[19] A="Equipment"
    B:I  ='Source Past spending by categor'!B26   <- as written in B19  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=46127.5, C=37388.15, D=7127.75, E=0, F=0, G=11545.5, H=80898.13, I=0
    J  =SUM(B19:I19)   <- as written in J19  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=183087.03
    K  =J19/J$23   <- as written in K19  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.003624547007
[20] A="Research"
    B:I  ='Source Past spending by categor'!B41   <- as written in B20  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=82039.31, C=86132.24, D=190848.76, E=179356.83, F=0, G=31436.66, H=370420.77, I=205537.31
    J  =SUM(B20:I20)   <- as written in J20  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=1145771.88
    K  =J20/J$23   <- as written in K20  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.0226826774
[21] A="Communications and advocacy"
    B:I  ='Source Past spending by categor'!B46   <- as written in B21  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=78103.07, C=3204.22, D=23379.1, E=0, F=0, G=0, H=4989, I=61561.5
    J  =SUM(B21:I21)   <- as written in J21  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=171236.89
    K  =J21/J$23   <- as written in K21  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.003389951528
[22] A="Overheads"
    B:I  ='Source Past spending by categor'!B27+'Source Past spending by categor'!B49   <- as written in B22  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1180264.156, C=789626.488, D=196429.7308, E=3126671.577, F=536519.7416, G=194092.2076, H=262124.076, I=202691.2516
    J  =SUM(B22:I22)   <- as written in J22  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=6488419.228
    K  =J22/J$23   <- as written in K22  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.1284502812
[23] A="Grand total"
    B:I  =B8+SUM(B16:B22)   <- as written in B23  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=9658325.096, C=5311662.328, D=1356007.061, E=25111576.16, F=4793620.362, G=1407404.858, H=1617706.216, I=1256777.122
    J  =SUM(B23:I23)   <- as written in J23  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=50513079.2
    K  =J23/J$23   <- as written in K23  (pattern 3 of 3 in this row)  fmt 0%
        values: K=1
[24] A="Percentage of total spending" | L="Nigeria total"
    B:I  =B23/$J$23   <- as written in B24  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1912044415, C=0.1051541979, D=0.02684467236, E=0.4971301801, F=0.09489859731, G=0.02786218698, H=0.03202549204, I=0.02488023184
    J  =SUM(B24:I24)   <- as written in J24  (pattern 2 of 2 in this row)  fmt 0%
        values: J=1
[25] A="Grand total, with above-country spending allocated proportionally" | I="-"
    B:H  =B23+(B23/sum($B$23:$H$23)*$I$23)   <- as written in B25  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=9904757.766, C=5447189.67, D=1390605.652, E=25752299.33, F=4915929.836, G=1443314.866, H=1658982.075
    J  =SUM(B25:I25)   <- as written in J25  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=50513079.2
    L  =E25+F25   <- as written in L25  (pattern 3 of 3 in this row)  fmt #,##0
        values: L=30668229.17
    K  EMPTY (no value, no formula)
[26] A="Percentage of total spending, with above-country spending allocated proportionally" | I="-"
    B:H  =B24/sum($B24:$H24)   <- as written in B26  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1960830328, C=0.1078372128, D=0.02752961557, E=0.5098144826, F=0.09731993998, G=0.02857309214, H=0.03284262415
    J  =SUM(B26:I26)   <- as written in J26  (pattern 2 of 3 in this row)  fmt 0%
        values: J=1
    L  =E26+F26   <- as written in L26  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0.6071344226
    K  EMPTY (no value, no formula)
[28] A="Difference in sums"
    B:J  =abs(B23-'Source Past spending by categor'!B50)   <- as written in B28  fmt "$"#,##0
        values: B=0, C=0, D=0, E=3.725290298e-09, F=9.313225746e-10, G=2.328306437e-10, H=0, I=2.328306437e-10, J=0
```
