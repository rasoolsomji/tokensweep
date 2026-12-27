# Supplementary calcs for counter

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Years Lived with Disability (YLDs) for dietary iron deficiency, 2019, both sexes, ages 6 months to 19 years old (total YLDs per 100,000 population)" [note]
[2] I="Source: Institute for Health Metrics and Evaluation (IHME)" [note]
[3] B="6 months - 19 years old" | C="1 month - 1 year (proxy for 6 months to 1 year)" | D="1-4 years" | G="15-19"
    E:F  entered values: E=44690, F=44848  fmt m-d
[4] A="Weight" [note] | B="-" | H="See "Source: children treated" tab"
    C  =0.5/14.5*'Source Targeted children'!$C$17   <- as written in C4  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.0287717324
    D  =4/14.5*'Source Targeted children'!$C$17   <- as written in D4  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.2301738592
    E:F  =5/14.5*'Source Targeted children'!$C$17   <- as written in E4  (pattern 3 of 4 in this row)  fmt 0%
        values: E=0.287717324, F=0.287717324
    G  ='Source Targeted children'!$C$18   <- as written in G4  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.1656197605
[5] A="India" | H="IHME past estimate"
    B  =sumproduct($C$4:$G$4,C5:G5)   <- as written in B5  fmt #,##0.00
        values: B=1163.398594
    C:G  entered values: C=1352.1227, D=1228.04175, E=1526.01974, F=975.027304, G=738.064162  fmt #,##0.00
[6] A="Haryana" | H="IHME past estimate"
    B  =sumproduct($C$4:$G$4,C6:G6)   <- as written in B6  fmt #,##0.00
        values: B=1374.134928
    C:G  entered values: C=1760.54832, D=1663.34597, E=1815.13369, F=1006.1454, G=778.236069  fmt #,##0.00
[7] A="Jharkhand" | H="IHME past estimate"
    B  =sumproduct($C$4:$G$4,C7:G7)   <- as written in B7  fmt #,##0.00
        values: B=1365.642371
    C:G  entered values: C=1788.00762, D=1405.7963, E=1717.55922, F=1194.93901, G=921.656556  fmt #,##0.00
[8] A="Madhya Pradesh" | H="IHME past estimate"
    B  =sumproduct($C$4:$G$4,C8:G8)   <- as written in B8  fmt #,##0.00
        values: B=1527.704447
    C:G  entered values: C=1543.48155, D=1592.73075, E=2053.26455, F=1365.00951, G=804.216596  fmt #,##0.00
[9] A="Rajasthan" | H="IHME past estimate"
    B  =sumproduct($C$4:$G$4,C9:G9)   <- as written in B9  fmt #,##0.00
        values: B=1441.598797
    C:G  entered values: C=1492.92759, D=1550.78555, E=1887.79624, F=1280.03486, G=786.467157  fmt #,##0.00
[10] A="Uttarakhand" | H="IHME past estimate"
    B  =sumproduct($C$4:$G$4,C10:G10)   <- as written in B10  fmt #,##0.00
        values: B=1185.068321
    C:G  entered values: C=1617.69542, D=1368.19434, E=1496.80103, F=984.745273, G=661.865395  fmt #,##0.00
[11] A="5-state average" | H="Calculation"
    B  =sumproduct(B6:B10,'Source Targeted children'!$C$29:$C$33)   <- as written in B11  fmt #,##0.00
        values: B=1431.836307
[14] A="Estimates of iron deficiency among those not receiving supplementation"
[15] A="Iron deficiency among all" | C="Arbitrary"
    B  entered values: B=1  fmt 0
[16] A="Reduction in iron deficiency from supplementation" | C="See "IFA India" tab"
    B  =(1-'IFA supplementation India'!B6)*'IFA supplementation India'!B7*'IFA supplementation India'!B8*'IFA supplementation India'!B9   <- as written in B16  fmt 0%
        values: B=0.48348
[17] A="Proportion of children 6 months to 19 years old covered by IFA supplementation in India, 2019-2031" | C="Rough guess" [note]
    B  =0.25/0.7   <- as written in B17  fmt 0%
        values: B=0.3571428571
[18] A="Iron deficiency among uncovered"
    B  =B15/((1-B16)*B17+(1-B17))   <- as written in B18  fmt 0.00
        values: B=1.208709616
[19] A="Upward adjustment"
    B  =B18/B15   <- as written in B19  fmt 0.00
        values: B=1.208709616
[21] A="Prevalence of dietary iron deficiency, 2019, both sexes, ages 6 months to 19 years old (total cases per 100,000 population)"
[22] I="Source: Institute for Health Metrics and Evaluation (IHME)" [note]
[23] B="6 months - 14 years old" | C="1 month - 1 year (proxy for 6 months to 1 year)" | D="1-4 years" | G="15-19"
    E:F  entered values: E=44690, F=44848  fmt m-d
[24] A="Weight" [note] | B="-" | H="See "Source: children treated" tab"
    C  =0.5/14.5*'Source Targeted children'!$C$17   <- as written in C24  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.0287717324
    D  =4/14.5*'Source Targeted children'!$C$17   <- as written in D24  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.2301738592
    E:F  =5/14.5*'Source Targeted children'!$C$17   <- as written in E24  (pattern 3 of 4 in this row)  fmt 0%
        values: E=0.287717324, F=0.287717324
    G  ='Source Targeted children'!$C$18   <- as written in G24  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.1656197605
[25] A="India" | H="IHME past estimate"
    B  =sumproduct($C$24:$F$24,C25:F25)/sum($C$24:$F$24)   <- as written in B25  fmt #,##0.00
        values: B=32235.70358
    C:G  entered values: C=43575.0751, D=38573.6827, E=35262.593, F=23004.4937, G=28166.1624  fmt #,##0.00
[26] A="Haryana" | H="IHME past estimate"
    B  =sumproduct($C$24:$F$24,C26:F26)/sum($C$24:$F$24)   <- as written in B26  fmt #,##0.00
        values: B=39192.20454
    C:G  entered values: C=52127.1834, D=50094.6194, E=43116.1224, F=25252.8569, G=29118.5316  fmt #,##0.00
[27] A="Jharkhand" | H="IHME past estimate"
    B  =sumproduct($C$24:$F$24,C27:F27)/sum($C$24:$F$24)   <- as written in B27  fmt #,##0.00
        values: B=36772.71961
    C:G  entered values: C=54539.958, D=44160.3851, E=38819.3169, F=27039.2661, G=33223.0157  fmt #,##0.00
[28] A="Madhya Pradesh" | H="IHME past estimate"
    B  =sumproduct($C$24:$F$24,C28:F28)/sum($C$24:$F$24)   <- as written in B28  fmt #,##0.00
        values: B=37414.11228
    C:G  entered values: C=45675.8311, D=43695.661, E=40814.2337, F=28162.58, G=29028.1431  fmt #,##0.00
[29] A="Rajasthan" | H="IHME past estimate"
    B  =sumproduct($C$24:$F$24,C29:F29)/sum($C$24:$F$24)   <- as written in B29  fmt #,##0.00
        values: B=34446.93626
    C:G  entered values: C=42949.5357, D=40135.7811, E=37343.6682, F=26148.8685, G=26498.0391  fmt #,##0.00
[30] A="Uttarakhand" | H="IHME past estimate"
    B  =sumproduct($C$24:$F$24,C30:F30)/sum($C$24:$F$24)   <- as written in B30  fmt #,##0.00
        values: B=31916.86103
    C:G  entered values: C=49027.9097, D=40138.9664, E=33177.6045, F=22367.3284, G=24945.7387  fmt #,##0.00
[31] A="5-state average" | H="Calculation"
    B  =sumproduct(B26:B30,'Source Targeted children'!$C$29:$C$33)   <- as written in B31  fmt #,##0.00
        values: B=36365.11403
```
