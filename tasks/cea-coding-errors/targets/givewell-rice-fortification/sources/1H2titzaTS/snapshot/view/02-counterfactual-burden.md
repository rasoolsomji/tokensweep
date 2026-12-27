# Counterfactual burden

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Years Lived with Disability (YLDs) for dietary iron deficiency, India, both sexes, ages 6 months to 19 years old (total YLDs per 100,000 population)" [note]
[3] B="6 months - 19 years old" | C="Percent decline per year" | D="1 month - 1 year (proxy for 6 months to 1 year)" | E="1-4 years" | H="15-19" | J="Source: Institute for Health Metrics and Evaluation (IHME)" [note]
    F:G  entered values: F=44690, G=44848  fmt m-d
[4] A="Weight" [note] | B="-" | I="See "Source: children treated" tab"
    D  =0.5/14.5*'Source Targeted children'!$C$17   <- as written in D4  (pattern 1 of 4 in this row)  fmt 0%
        values: D=0.0287717324
    E  =4/14.5*'Source Targeted children'!$C$17   <- as written in E4  (pattern 2 of 4 in this row)  fmt 0%
        values: E=0.2301738592
    F:G  =5/14.5*'Source Targeted children'!$C$17   <- as written in F4  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.287717324, G=0.287717324
    H  ='Source Targeted children'!C18   <- as written in H4  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.1656197605
[5] I="IHME past estimate"
    A  entered values: A=2010
    B  =sumproduct($D$4:$H$4,D5:H5)   <- as written in B5  fmt #,##0.00
        values: B=1267.592115
    D:H  entered values: D=1440.39227, E=1391.27617, F=1642.43007, G=1061.84959, H=771.924931  fmt #,##0.00
    C  EMPTY (no value, no formula)
[6] I="IHME past estimate"
    A  entered values: A=2011
    B  =sumproduct($D$4:$H$4,D6:H6)   <- as written in B6  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1260.080065
    C  =B6/B5-1   <- as written in C6  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.005926236001
    D:H  entered values: D=1437.70848, E=1372.73839, F=1635.86545, G=1056.63622, H=773.258174  fmt #,##0.00
[7] I="IHME past estimate"
    A  entered values: A=2012
    B  =sumproduct($D$4:$H$4,D7:H7)   <- as written in B7  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1250.673813
    C  =B7/B6-1   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.007464805477
    D:H  entered values: D=1433.39908, E=1352.18309, F=1627.4347, G=1048.61391, H=774.362266  fmt #,##0.00
[8] I="IHME past estimate"
    A  entered values: A=2013
    B  =sumproduct($D$4:$H$4,D8:H8)   <- as written in B8  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1240.300885
    C  =B8/B7-1   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.008293871464
    D:H  entered values: D=1427.25103, E=1331.82824, F=1617.28719, G=1039.21319, H=775.047456  fmt #,##0.00
[9] I="IHME past estimate"
    A  entered values: A=2014
    B  =sumproduct($D$4:$H$4,D9:H9)   <- as written in B9  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1229.718929
    C  =B9/B8-1   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.008531765463
    D:H  entered values: D=1420.54426, E=1312.20931, F=1606.86329, G=1029.63854, H=774.327151  fmt #,##0.00
[10] I="IHME past estimate"
    A  entered values: A=2015
    B  =sumproduct($D$4:$H$4,D10:H10)   <- as written in B10  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1220.028063
    C  =B10/B9-1   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.007880553817
    D:H  entered values: D=1413.01395, E=1295.21228, F=1596.61553, G=1021.78001, H=772.199139  fmt #,##0.00
[11] I="IHME past estimate"
    A  entered values: A=2016
    B  =sumproduct($D$4:$H$4,D11:H11)   <- as written in B11  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1210.35974
    C  =B11/B10-1   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.007924672004
    D:H  entered values: D=1401.75261, E=1280.0418, F=1585.53538, G=1014.87491, H=768.106644  fmt #,##0.00
[12] I="IHME past estimate"
    A  entered values: A=2017
    B  =sumproduct($D$4:$H$4,D12:H12)   <- as written in B12  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1198.811366
    C  =B12/B11-1   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.009541274663
    D:H  entered values: D=1387.0914, E=1264.85394, F=1571.15975, G=1006.19434, H=762.086651  fmt #,##0.00
[13] I="IHME past estimate"
    A  entered values: A=2018
    B  =sumproduct($D$4:$H$4,D13:H13)   <- as written in B13  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1183.255565
    C  =B13/B12-1   <- as written in C13  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.01297602022
    D:H  entered values: D=1370.90087, E=1247.7291, F=1551.28449, G=992.932592, H=752.340295  fmt #,##0.00
[14] I="IHME past estimate"
    A  entered values: A=2019
    B  =sumproduct($D$4:$H$4,D14:H14)   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1163.398594
    C  =B14/B13-1   <- as written in C14  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.01678164205
    D:H  entered values: D=1352.1227, E=1228.04175, F=1526.01974, G=975.027304, H=738.064162  fmt #,##0.00
[15] I="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2020
    B  =sumproduct($D$4:$H$4,D15:H15)   <- as written in B15  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1155.316892
    C  =B15/B14-1   <- as written in C15  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.006946631869
    D:H  entered values: D=1344.23538, E=1220.24003, F=1515.81856, G=967.416083, H=732.424246  fmt #,##0.00
[16] I="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2021
    B  =sumproduct($D$4:$H$4,D16:H16)   <- as written in B16  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1148.005793
    C  =B16/B15-1   <- as written in C16  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.006328219803
    D:H  entered values: D=1337.05159, E=1213.13224, F=1506.5221, G=960.571481, H=727.447071  fmt #,##0.00
[17] I="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2022
    B  =sumproduct($D$4:$H$4,D17:H17)   <- as written in B17  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1140.386027
    C  =B17/B16-1   <- as written in C17  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.00663739271
    D:H  entered values: D=1329.51727, E=1205.68759, F=1496.78224, G=953.44258, H=722.399417  fmt #,##0.00
[18] I="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2023
    B  =sumproduct($D$4:$H$4,D18:H18)   <- as written in B18  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1132.190157
    C  =B18/B17-1   <- as written in C18  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.007186926789
    D:H  entered values: D=1321.38351, E=1197.66159, F=1486.28588, G=945.754582, H=717.070836  fmt #,##0.00
[19] I="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2024
    B  =sumproduct($D$4:$H$4,D19:H19)   <- as written in B19  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1123.821279
    C  =B19/B18-1   <- as written in C19  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.007391759726
    D:H  entered values: D=1313.0678, E=1189.47003, F=1475.57172, G=937.868207, H=711.682342  fmt #,##0.00
[20] I="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2025
    B  =sumproduct($D$4:$H$4,D20:H20)   <- as written in B20  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1114.087249
    C  =B20/B19-1   <- as written in C20  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.008661546437
    D:H  entered values: D=1303.37298, E=1179.93674, F=1463.10918, G=928.639045, H=705.525463  fmt #,##0.00
[21] I="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2026
    B  =sumproduct($D$4:$H$4,D21:H21)   <- as written in B21  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1104.905708
    C  =B21/B20-1   <- as written in C21  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.00824131194
    D:H  entered values: D=1294.19516, E=1170.92385, F=1451.33844, G=919.897976, H=699.841695  fmt #,##0.00
[22] I="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2027
    B  =sumproduct($D$4:$H$4,D22:H22)   <- as written in B22  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1095.204893
    C  =B22/B21-1   <- as written in C22  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.008779767151
    D:H  entered values: D=1284.47044, E=1161.38593, F=1438.89751, G=910.660714, H=693.873527  fmt #,##0.00
[23] I="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2028
    B  =sumproduct($D$4:$H$4,D23:H23)   <- as written in B23  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1084.904555
    C  =B23/B22-1   <- as written in C23  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.009404942297
    D:H  entered values: D=1274.12143, E=1151.2489, F=1425.69183, G=900.881704, H=687.496226  fmt #,##0.00
[24] I="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2029
    B  =sumproduct($D$4:$H$4,D24:H24)   <- as written in B24  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1073.973359
    C  =B24/B23-1   <- as written in C24  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.01007572056
    D:H  entered values: D=1263.12349, E=1140.49137, F=1411.70238, G=890.543961, H=680.617166  fmt #,##0.00
[25] I="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2030
    B  =sumproduct($D$4:$H$4,D25:H25)   <- as written in B25  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1062.464405
    C  =B25/B24-1   <- as written in C25  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.01071623781
    D:H  entered values: D=1251.52705, E=1129.16479, F=1396.99812, G=879.709457, H=673.249224  fmt #,##0.00
[26] I="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2031
    B  =sumproduct($D$4:$H$4,D26:H26)   <- as written in B26  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1052.196327
    C  =B26/B25-1   <- as written in C26  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-0.009664397696
    D:H  entered values: D=1241.16276, E=1119.05602, F=1383.88834, G=870.083795, H=666.59709  fmt #,##0.00
[28] A="Trend best guess" | C="This is a rough guess. In the most recent years for which we have data, iron deficiency declines by 1%-2% per year. Because we anticipate there will be changes over time in iron deficiency due to other policy changes, we apply a stricter downward trend. We're highly uncertain about the appropriate value for this adjustment."
    B  entered values: B=-0.04  fmt 0%
[30] A="Forecast" | C="vs. IHME forecast (for reference only)"
[31] D="Calculation"
    A  entered values: A=2020
    B  =B14*(1+$B$28)   <- as written in B31  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1116.86265
    C  =B31/B15   <- as written in C31  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.9667154161
[32] D="Calculation"
    A  entered values: A=2021
    B  =B31*(1+$B$28)   <- as written in B32  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1072.188144
    C  =B32/B16   <- as written in C32  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.9339570852
[33] D="Calculation"
    A  entered values: A=2022
    B  =B32*(1+$B$28)   <- as written in B33  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1029.300618
    C  =B33/B17   <- as written in C33  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.9025896437
[34] D="Calculation"
    A  entered values: A=2023
    B  =B33*(1+$B$28)   <- as written in B34  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=988.1285935
    C  =B34/B18   <- as written in C34  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.8727585095
[35] D="Calculation"
    A  entered values: A=2024
    B  =B34*(1+$B$28)   <- as written in B35  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=948.6034497
    C  =B35/B19   <- as written in C35  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.8440874608
[36] D="Calculation"
    A  entered values: A=2025
    B  =B35*(1+$B$28)   <- as written in B36  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=910.6593117
    C  =B36/B20   <- as written in C36  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.8174039446
[37] D="Calculation"
    A  entered values: A=2026
    B  =B36*(1+$B$28)   <- as written in B37  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=874.2329393
    C  =B37/B21   <- as written in C37  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.7912285481
[38] D="Calculation"
    A  entered values: A=2027
    B  =B37*(1+$B$28)   <- as written in B38  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=839.2636217
    C  =B38/B22   <- as written in C38  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.7663074068
[39] D="Calculation"
    A  entered values: A=2028
    B  =B38*(1+$B$28)   <- as written in B39  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=805.6930768
    C  =B39/B23   <- as written in C39  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.742639593
[40] D="Calculation"
    A  entered values: A=2029
    B  =B39*(1+$B$28)   <- as written in B40  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=773.4653537
    C  =B40/B24   <- as written in C40  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.720190447
[41] D="Calculation"
    A  entered values: A=2030
    B  =B40*(1+$B$28)   <- as written in B41  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=742.5267396
    C  =B41/B25   <- as written in C41  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.6988721088
[42] D="Calculation"
    A  entered values: A=2031
    B  =B41*(1+$B$28)   <- as written in B42  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=712.82567
    C  =B42/B26   <- as written in C42  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.6774645109
[44] A="Average YLDs due to iron deficiency over period during which we expect to see program benefits, ages 6 months to 19 years old" | C="Calculation" [note]
    B  =average(average(B14,B31:B39),average(B33:B42))   <- as written in B44  fmt 0
        values: B=918.6515186
[46] A="Adjustment for technical assistance (TA) being done in states with above-average iron deficiency" | C="Calculation"
    B  ='Supplementary calcs for counter'!B11/'Supplementary calcs for counter'!B5   <- as written in B46  fmt 0.00
        values: B=1.230735807
[47] A="Adjustment for higher iron deficiency among children not receiving supplementation" | C="Calculation"
    B  ='Supplementary calcs for counter'!B19   <- as written in B47  fmt #,##0.00
        values: B=1.208709616
[49] A="Average YLDs due to iron deficiency over period during which we expect to see program benefits, ages 6 months to 19 years old, with adjustments" | C="Calculation"
    B  =B44*B46*B47   <- as written in B49  fmt #,##0
        values: B=1366.588024
[51] A="Prevalence of dietary iron deficiency, India, both sexes, ages 6 months to 19 years old (total cases per 100,000 population)"
[53] B="6 months - 14 years old" | C="1 month - 1 year (proxy for 6 months to 1 year)" | D="1-4 years" | G="15-19" | I="Source: Institute for Health Metrics and Evaluation (IHME)" [note]
    E:F  entered values: E=44690, F=44848  fmt m-d
[54] A="Weight" [note] | B="-" | H="See "Source: children treated" tab"
    C  =0.5/14.5*'Source Targeted children'!$C$17   <- as written in C54  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.0287717324
    D  =4/14.5*'Source Targeted children'!$C$17   <- as written in D54  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.2301738592
    E:F  =5/14.5*'Source Targeted children'!$C$17   <- as written in E54  (pattern 3 of 4 in this row)  fmt 0%
        values: E=0.287717324, F=0.287717324
    G  ='Source Targeted children'!C18   <- as written in G54  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.1656197605
[55] H="IHME past estimate"
    A  entered values: A=2010
    B  =sumproduct($D$4:$G$4,C55:F55)/sum($C$54:$F$54)   <- as written in B55  fmt #,##0.00
        values: B=34242.32522
    C:G  entered values: C=44558.1123, D=41805.165, E=37053.6521, F=24349.1478, G=28221.461  fmt #,##0.00
[56] H="IHME past estimate"
    A  entered values: A=2011
    B  =sumproduct($D$4:$G$4,C56:F56)/sum($C$54:$F$54)   <- as written in B56  fmt #,##0.00
        values: B=34049.7095
    C:G  entered values: C=44633.684, D=41364.6207, E=36930.6278, F=24258.4648, G=28308.0507  fmt #,##0.00
[57] H="IHME past estimate"
    A  entered values: A=2012
    B  =sumproduct($D$4:$G$4,C57:F57)/sum($C$54:$F$54)   <- as written in B57  fmt #,##0.00
        values: B=33826.33197
    C:G  entered values: C=44684.904, D=40902.0014, E=36777.4387, F=24128.8325, G=28417.9912  fmt #,##0.00
[58] H="IHME past estimate"
    A  entered values: A=2013
    B  =sumproduct($D$4:$G$4,C58:F58)/sum($C$54:$F$54)   <- as written in B58  fmt #,##0.00
        values: B=33591.15275
    C:G  entered values: C=44701.2339, D=40445.6651, E=36606.5132, F=23981.1743, G=28525.2502  fmt #,##0.00
[59] H="IHME past estimate"
    A  entered values: A=2014
    B  =sumproduct($D$4:$G$4,C59:F59)/sum($C$54:$F$54)   <- as written in B59  fmt #,##0.00
        values: B=33363.78102
    C:G  entered values: C=44676.8261, D=40025.0892, E=36430.5941, F=23836.6169, G=28605.4273  fmt #,##0.00
[60] H="IHME past estimate"
    A  entered values: A=2015
    B  =sumproduct($D$4:$G$4,C60:F60)/sum($C$54:$F$54)   <- as written in B60  fmt #,##0.00
        values: B=33164.3411
    C:G  entered values: C=44604.9902, D=39671.9887, E=36263.8311, F=23714.6681, G=28636.4944  fmt #,##0.00
[61] H="IHME past estimate"
    A  entered values: A=2016
    B  =sumproduct($D$4:$G$4,C61:F61)/sum($C$54:$F$54)   <- as written in B61  fmt #,##0.00
        values: B=32982.0984
    C:G  entered values: C=44409.8219, D=39381.6531, E=36092.0328, F=23609.7479, G=28625.4562  fmt #,##0.00
[62] H="IHME past estimate"
    A  entered values: A=2017
    B  =sumproduct($D$4:$G$4,C62:F62)/sum($C$54:$F$54)   <- as written in B62  fmt #,##0.00
        values: B=32783.74258
    C:G  entered values: C=44143.0066, D=39114.4809, E=35883.4974, F=23483.4707, G=28566.8429  fmt #,##0.00
[63] H="IHME past estimate"
    A  entered values: A=2018
    B  =sumproduct($D$4:$G$4,C63:F63)/sum($C$54:$F$54)   <- as written in B63  fmt #,##0.00
        values: B=32535.92478
    C:G  entered values: C=43875.3047, D=38846.0966, E=35606.508, F=23283.2661, G=28412.4784  fmt #,##0.00
[64] H="IHME past estimate"
    A  entered values: A=2019
    B  =sumproduct($D$4:$G$4,C64:F64)/sum($C$54:$F$54)   <- as written in B64  fmt #,##0.00
        values: B=32235.70358
    C:G  entered values: C=43575.0751, D=38573.6827, E=35262.593, F=23004.4937, G=28166.1624  fmt #,##0.00
[65] H="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2020
    B  =sumproduct($D$4:$G$4,C65:F65)/sum($C$54:$F$54)   <- as written in B65  fmt #,##0.00
        values: B=32016.11919
    C:G  entered values: C=43322.1149, D=38328.7202, E=35026.8512, F=22824.7068, G=27954.2551  fmt #,##0.00
[66] H="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2021
    B  =sumproduct($D$4:$G$4,C66:F66)/sum($C$54:$F$54)   <- as written in B66  fmt #,##0.00
        values: B=31816.74174
    C:G  entered values: C=43090.7958, D=38105.5902, E=34812.0715, F=22662.9278, G=27764.428  fmt #,##0.00
[67] H="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2022
    B  =sumproduct($D$4:$G$4,C67:F67)/sum($C$54:$F$54)   <- as written in B67  fmt #,##0.00
        values: B=31608.19327
    C:G  entered values: C=42848.1475, D=37871.8469, E=34587.0711, F=22494.3971, G=27568.8506  fmt #,##0.00
[68] H="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2023
    B  =sumproduct($D$4:$G$4,C68:F68)/sum($C$54:$F$54)   <- as written in B68  fmt #,##0.00
        values: B=31383.35939
    C:G  entered values: C=42586.1555, D=37619.8096, E=34344.5909, F=22312.6881, G=27360.3128  fmt #,##0.00
[69] H="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2024
    B  =sumproduct($D$4:$G$4,C69:F69)/sum($C$54:$F$54)   <- as written in B69  fmt #,##0.00
        values: B=31153.55149
    C:G  entered values: C=42318.2742, D=37362.498, E=34097.0871, F=22126.3864, G=27148.5961  fmt #,##0.00
[70] H="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2025
    B  =sumproduct($D$4:$G$4,C70:F70)/sum($C$54:$F$54)   <- as written in B70  fmt #,##0.00
        values: B=30885.73141
    C:G  entered values: C=42005.9274, D=37062.9587, E=33809.1749, F=21908.4865, G=26904.5947  fmt #,##0.00
[71] H="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2026
    B  =sumproduct($D$4:$G$4,C71:F71)/sum($C$54:$F$54)   <- as written in B71  fmt #,##0.00
        values: B=30632.49992
    C:G  entered values: C=41710.219, D=36779.7627, E=33537.2329, F=21702.1848, G=26676.8094  fmt #,##0.00
[72] H="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2027
    B  =sumproduct($D$4:$G$4,C72:F72)/sum($C$54:$F$54)   <- as written in B72  fmt #,##0.00
        values: B=30364.73325
    C:G  entered values: C=41396.8832, D=36480.0635, E=33249.7819, F=21484.2054, G=26436.9866  fmt #,##0.00
[73] H="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2028
    B  =sumproduct($D$4:$G$4,C73:F73)/sum($C$54:$F$54)   <- as written in B73  fmt #,##0.00
        values: B=30080.5707
    C:G  entered values: C=41063.4297, D=36161.5377, E=32944.6382, F=21253.4437, G=26181.8606  fmt #,##0.00
[74] H="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2029
    B  =sumproduct($D$4:$G$4,C74:F74)/sum($C$54:$F$54)   <- as written in B74  fmt #,##0.00
        values: B=29779.50353
    C:G  entered values: C=40709.071, D=35823.5163, E=32621.3355, F=21009.5046, G=25909.4726  fmt #,##0.00
[75] H="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2030
    B  =sumproduct($D$4:$G$4,C75:F75)/sum($C$54:$F$54)   <- as written in B75  fmt #,##0.00
        values: B=29463.08653
    C:G  entered values: C=40335.422, D=35467.6193, E=32281.4692, F=20753.8441, G=25620.8101  fmt #,##0.00
[76] H="IHME forecast. Not used in calculations. For illustrative purposes only."
    A  entered values: A=2031
    B  =sumproduct($D$4:$G$4,C76:F76)/sum($C$54:$F$54)   <- as written in B76  fmt #,##0.00
        values: B=29181.13704
    C:G  entered values: C=40001.4717, D=35149.9898, E=31978.4528, F=20526.7056, G=25362.1547  fmt #,##0.00
[78] A="Trend best guess" | C="We use the same value as above"
    B  =B28   <- as written in B78  fmt 0%
        values: B=-0.04
[80] A="Forecast" | C="vs. IHME forecast (for reference only)" | H="vs. IHME forecast (for reference only)"
[81] D="Calculation" | I="Calculation"
    A  entered values: A=2020
    B,G  =B64*(1+$B$28)   <- as written in B81  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=30946.27543, G=27039.5159
    C,H  =B81/B65   <- as written in C81  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.966584215, H=0.9672772824
    E:F  EMPTY (no value, no formula)
[82] D="Calculation" | I="Calculation"
    A  entered values: A=2021
    B,G  =B81*(1+$B$28)   <- as written in B82  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=29708.42442, G=25957.93527
    C,H  =B82/B66   <- as written in C82  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.9337355993, H=0.9349349919
    E:F  EMPTY (no value, no formula)
[83] D="Calculation" | I="Calculation"
    A  entered values: A=2022
    B,G  =B82*(1+$B$28)   <- as written in B83  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=28520.08744, G=24919.61786
    C,H  =B83/B67   <- as written in C83  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.9023004637, H=0.9039048533
    E:F  EMPTY (no value, no formula)
[84] D="Calculation" | I="Calculation"
    A  entered values: A=2023
    B,G  =B83*(1+$B$28)   <- as written in B84  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=27379.28394, G=23922.83314
    C,H  =B84/B68   <- as written in C84  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.8724140587, H=0.87436256
    E:F  EMPTY (no value, no formula)
[85] D="Calculation" | I="Calculation"
    A  entered values: A=2024
    B,G  =B84*(1+$B$28)   <- as written in B85  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=26284.11258, G=22965.91982
    C,H  =B85/B69   <- as written in C85  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.8436955444, H=0.8459339751
    E:F  EMPTY (no value, no formula)
[86] D="Calculation" | I="Calculation"
    A  entered values: A=2025
    B,G  =B85*(1+$B$28)   <- as written in B86  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=25232.74808, G=22047.28302
    C,H  =B86/B70   <- as written in C86  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.8169710389, H=0.8194616299
    E:F  EMPTY (no value, no formula)
[87] D="Calculation" | I="Calculation"
    A  entered values: A=2026
    B,G  =B86*(1+$B$28)   <- as written in B87  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=24223.43816, G=21165.3917
    C,H  =B87/B71   <- as written in C87  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.790775752, H=0.793400417
    E:F  EMPTY (no value, no formula)
[88] D="Calculation" | I="Calculation"
    A  entered values: A=2027
    B,G  =B87*(1+$B$28)   <- as written in B88  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=23254.50063, G=20318.77604
    C,H  =B88/B72   <- as written in C88  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.7658391213, H=0.7685738296
    E:F  EMPTY (no value, no formula)
[89] D="Calculation" | I="Calculation"
    A  entered values: A=2028
    B,G  =B88*(1+$B$28)   <- as written in B89  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=22324.32061, G=19506.02499
    C,H  =B89/B73   <- as written in C89  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.7421508331, H=0.7450205809
    E:F  EMPTY (no value, no formula)
[90] D="Calculation" | I="Calculation"
    A  entered values: A=2029
    B,G  =B89*(1+$B$28)   <- as written in B90  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=21431.34778, G=18725.78399
    C,H  =B90/B74   <- as written in C90  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.7196677325, H=0.7227389103
    E:F  EMPTY (no value, no formula)
[91] D="Calculation" | I="Calculation"
    A  entered values: A=2030
    B,G  =B90*(1+$B$28)   <- as written in B91  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=20574.09387, G=17976.75263
    C,H  =B91/B75   <- as written in C91  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.6983006973, H=0.7016465351
    E:F  EMPTY (no value, no formula)
[92] D="Calculation" | I="Calculation"
    A  entered values: A=2031
    B,G  =B91*(1+$B$28)   <- as written in B92  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=19751.13012, G=17257.68253
    C,H  =B92/B76   <- as written in C92  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.6768458025, H=0.680450172
    E:F  EMPTY (no value, no formula)
[94] A="Proportion of children 6 months to 14 years old with dietary iron deficiency" | C="Calculation" [note]
    B  =average(average(B64,B81:B89),average(B83:B92))/100000   <- as written in B94  fmt 0%
        values: B=0.254541979
[95] A="Proportion of working-age adults (15-19 years old) that have dietary iron deficiency" | C="Calculation"
    B  =average(average(G64,G81:G89),average(G83:G92))/100000   <- as written in B95  fmt 0%
        values: B=0.2224077629
[97] A="Adjustment for TA being done in states with above-average iron deficiency" | C="Calculation"
    B  ='Supplementary calcs for counter'!B31/'Supplementary calcs for counter'!B25   <- as written in B97  fmt 0.00
        values: B=1.128100522
[98] A="Adjustment for higher iron deficiency among children not receiving supplementation" | C="We use the same adjustment as above"
    B  =B47   <- as written in B98  fmt 0.00
        values: B=1.208709616
[100] A="Proportion of children 6 months to 14 years old with dietary iron deficiency, with adjustments" | C="Calculation"
    B  =B94*$B$97*$B$98   <- as written in B100  fmt 0%
        values: B=0.3470796844
[101] A="Proportion of working-age adults (15-19 years old) that have dietary iron deficiency, with adjustments" | C="Calculation"
    B  =B95*$B$97*$B$98   <- as written in B101  fmt 0%
        values: B=0.3032632042
```
