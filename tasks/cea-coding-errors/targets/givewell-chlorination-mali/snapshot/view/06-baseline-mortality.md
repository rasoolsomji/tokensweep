# Baseline mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Baseline mortality"
[2] A="Under-five mortality"
[3] A="Percent of population that is under 5"
[4] A="Country" | B="Population under five, 2021 (GBD)" [note] | C="Total population, 2021 (GBD)" [note] | D="Percentage"
[5] A="Mali"
    B:C  entered values: B=4580380.25, C=24104148.77  fmt #,##0
    D  =B5/C5   <- as written in D5  fmt 0.0%
        values: D=0.1900245594
[6] A="Burkina Faso"
    B:C  entered values: B=4106465, C=22761130.07  fmt #,##0
    D  =B6/C6   <- as written in D6  fmt 0.0%
        values: D=0.1804156906
[7] A="Cote d'Ivoire"
    B:C  entered values: B=4354391.28, C=27861875.54  fmt #,##0
    D  =B7/C7   <- as written in D7  fmt 0.0%
        values: D=0.1562849304
[9] A="Mortality rate (national estimates)"
[10] A="Country" | B="Under-5 mortality rate, 2021 (GBD)" [note] | C="Under-5 mortality rate, 2022 (GBD)" [note] | D="Annualized rate, 2022" | E="Adjustment for all-cause mortality in different data sources" [note]
[11] A="Mali"
    B:C  entered values: B=2207.967701, C=2125.047343  fmt 0.0
    D  =C11/100000   <- as written in D11  (pattern 1 of 2 in this row)  fmt 0.00%
        values: D=0.02125047343
    E  entered values: E=0  fmt 0%
    F  =SUM(D11*(1+E11))   <- as written in F11  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.02125047343
[12] A="Burkina Faso"
    B:C  entered values: B=2137.974703, C=2068.373419  fmt 0.0
    D  =C12/100000   <- as written in D12  (pattern 1 of 3 in this row)  fmt 0.00%
        values: D=0.02068373419
    E  =(9.4/15.2)-1   <- as written in E12  (pattern 2 of 3 in this row)  fmt 0%
        values: E=-0.3815789474
    F  =SUM(D12*(1+E12))   <- as written in F12  (pattern 3 of 3 in this row)  fmt 0.00%
        values: F=0.01279125667
[13] A="Cote d'Ivoire"
    B:C  entered values: B=1478.068399, C=1407.889136  fmt 0.0
    D  =C13/100000   <- as written in D13  (pattern 1 of 2 in this row)  fmt 0.00%
        values: D=0.01407889136
    E  entered values: E=0  fmt 0%
    F  =SUM(D13*(1+E13))   <- as written in F13  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.01407889136
[15] A="Over five mortality"
[16] A="Population"
[17] A="Country" | B="Population aged 5-19, 2021 (GBD)" [note] | C="Population aged 20+, 2021 (GBD)" [note] | E="Population calculation check"
[18] A="Mali"
    B  =6995406.9+2657295.3   <- as written in B18  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=9652702.2
    C  =2156158.23+7714908.08   <- as written in C18  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=9871066.31
    E  =IF((B18+C18+B5)=C5,ROUNDUP(0.01,0), "OK")   <- as written in E18  (pattern 3 of 3 in this row)
        values: E=OK
    D  EMPTY (no value, no formula)
[19] A="Burkina Faso"
    B  =6265702.15+2433645.33   <- as written in B19  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=8699347.48
    C  =1962444.22+7992873.37   <- as written in C19  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=9955317.59
    E  =IF((B19+C19+B6)=C6, "OK")   <- as written in E19  (pattern 3 of 3 in this row)
        values: E=OK
    D  EMPTY (no value, no formula)
[20] A="Cote d'Ivoire"
    B  =7217392.83+2812858.04   <- as written in B20  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=10030250.87
    C  =2459225.15+11018008.23   <- as written in C20  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=13477233.38
    E  =IF((B20+C20+B7)=C7,ROUNDUP(0.01,0), "OK")   <- as written in E20  (pattern 3 of 3 in this row)
        values: E=OK
    D  EMPTY (no value, no formula)
[22] A="Mortality rate (national estimates)" [note]
[23] A="Country" | B="Mortality rate, 5-19, 2021 (GBD)" | C="Mortality rate, 20+, 2021 (GBD)" | D="Mortality rate, 5-19, 2022 (GBD)" | E="Mortality rate, 20+, 2022 (GBD)" | F="Annual mortality rate" | G="Percentage"
[24] A="Mali"
    B:E  entered values: B=137.623196, C=1209.75352, D=123.9950591, E=810.677504  fmt #,##0.00
    F  =AVERAGE.WEIGHTED(D24:E24,B18:C18)   <- Google-only formula recovered from the export wrapper, as in F24; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=471.1763906
    G  =F24/100000   <- as written in G24  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.004711763906
[25] A="Burkina Faso"
    B:E  entered values: B=138.1867007, C=1191.278569, D=123.7829635, E=913.0867317  fmt #,##0.00
    F  =AVERAGE.WEIGHTED(D25:E25,B19:C19)   <- Google-only formula recovered from the export wrapper, as in F25; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=545.0057332
    G  =F25/100000   <- as written in G25  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.005450057332
[26] A="Cote d'Ivoire"
    B:E  entered values: B=109.1980971, C=988.4886033, D=102.9955433, E=789.2687812  fmt #,##0.00
    F  =AVERAGE.WEIGHTED(D26:E26,B20:C20)   <- Google-only formula recovered from the export wrapper, as in F26; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=496.4474538
    G  =F26/100000   <- as written in G26  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.004964474538
[28] A="5 - 14 year old deaths averted" [note]
[29] A="Country" | B="Mortality rate, 5-14, 2022 (GBD)" | C="Population aged 5-14, 2021 (GBD)" [note] | D="Implied share of population aged 5-14, 2021 (GBD)" [note]
[30] A="Mali"
    B  =SUM(118.55/100000)   <- as written in B30  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0011855
    C  entered values: C=6995406.9  fmt #,##0
    D  =C30/C5   <- as written in D30  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.2902158864
[31] A="Burkina Faso"
    B  =SUM(115.48/100000)   <- as written in B31  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0011548
    C  entered values: C=6265702.15  fmt #,##0
    D  =C31/C6   <- as written in D31  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.2752808024
[32] A="Cote d'Ivoire"
    B  =SUM(93.15 /100000)   <- as written in B32  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0009315
    C  entered values: C=7217392.83  fmt #,##0
    D  =C32/C7   <- as written in D32  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.2590418875
[34] A="Calculations" | B="Mali" | C="Burkina Faso" | D="Cote d'Ivoire"
[35] A="Percent of population that is aged 5 - 14, 2021"
    B  =D30   <- as written in B35  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2902158864
    C  =D31   <- as written in C35  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2752808024
    D  =D32   <- as written in D35  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.2590418875
[36] A="Annual all-cause mortality in 5 - 14 year olds, 2022"
    B  =B30   <- as written in B36  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.0011855
    C  =B31   <- as written in C36  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.0011548
    D  =B32   <- as written in D36  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.0009315
[37] A="Relative risk of all-cause mortality"
    B:D  ='Uduma CEA'!G7   <- as written in B37  fmt #,##0.00
        values: B=0.8847052989, C=0.8847052989, D=0.8847052989
[38] A="5 - 14 year old mortality scaling factor"
    B:D  ='Over-5 mortality scaling'!B21   <- as written in B38  fmt #,##0.00
        values: B=2.480975199, C=1.545731869, D=1.651298266
[39] A="Internal validity adjustment, 5 - 14 year old mortality"
    B:D  ='Uduma CEA'!G22   <- as written in B39  fmt 0.00
        values: B=0.5925730391, C=0.6445179901, D=0.6147612258
[40] A="External validity adjustment"
    B:D  ='Uduma CEA'!G23   <- as written in B40  fmt 0.00
        values: B=1.031724642, C=1.328047277, D=1.000011191
[41] A="% reduction in 5 - 14 year old mortality"
    B:D  =(1-B37)*B38*B39*B40   <- as written in B41  fmt 0%
        values: B=0.1748789198, C=0.1525429316, D=0.1170432037
[42] A="Annual 5-14 deaths averted per 100,000 people covered"
    B:D  =B35*B36*B41*100000   <- as written in B42  fmt #,##0
        values: B=6.016725557, C=4.8492524, D=2.824223459
```
