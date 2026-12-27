# IRC Treatment change

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="DRC" | C="Burkina Faso" | D="Somalia" | E="Niger" | F="Chad (Guera)"
[3] A="Projected number treated"
[4] A="Number of MAM cases treated, annual"
    D  =(1184+2236)/(1870+3207)*D29   <- as written in D4  fmt #,##0
        values: D=7691.732913
[5] A="Number of SAM cases treated, annual"
    B:C,E:F  =B29   <- as written in B5  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=10574.4, C=13880, E=15746.22222, F=16295.11111
    D  =D29-D4   <- as written in D5  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=3726.667087
[6] A="Number of children treated as a percent of number of cases treated" [note]
    B:F  entered values: B=0.85, C=0.85, D=0.85, E=0.85, F=0.85  fmt 0%
[7] A="Number of MAM children treated, annual"
    B:F  =B4*B$6   <- as written in B7  fmt #,##0
        values: B=0, C=0, D=6537.972976, E=0, F=0
[8] A="Number of SAM children treated, annual"
    B:F  =B5*B$6   <- as written in B8  fmt #,##0
        values: B=8988.24, C=11798, D=3167.667024, E=13384.28889, F=13850.84444
[10] A="Estimated counterfactual number treated in the absence of IRC" [note]
[11] A="Percentage of MAM cases treated by IRC that would be treated without IRC"
    D  =average(5,20)/average(40,50)*0.925   <- as written in D11  fmt 0%
        values: D=0.2569444444
[12] A="Percentage of SAM cases treated by IRC that would be treated without IRC"
    B,E:F  entered values: B=0.01, E=0.35, F=0.4  fmt 0%
    C  =average.weighted(13%,'IRC Untreated mortality'!I84,5.3%,'IRC Untreated mortality'!I85,13%,'IRC Untreated mortality'!I86)/average.weighted('IRC Untreated mortality'!E84:E86,'IRC Untreated mortality'!I84:I86)   <- Google-only formula recovered from the export wrapper, as in C12; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.2073095425
    D  =average(5,20)/average(40,50)   <- as written in D12  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.2777777778
[13] A="Number of MAM cases treated in the absence of IRC, annually, government"
    B:F  =B4*B11   <- as written in B13  fmt #,##0
        values: B=0, C=0, D=1976.34804, E=0, F=0
[14] A="Number of SAM cases treated in the absence of IRC, annually, government"
    B:F  =B5*B12   <- as written in B14  fmt #,##0
        values: B=105.744, C=2877.456451, D=1035.185302, E=5511.177778, F=6518.044444
[15] A="Number of MAM cases untreated in the absence of IRC, annually, government"
    B:F  =B4-B13   <- as written in B15  fmt #,##0
        values: B=0, C=0, D=5715.384873, E=0, F=0
[16] A="Number of SAM cases untreated in the absence of IRC, annually, government"
    B:F  =B5-B14   <- as written in B16  fmt #,##0
        values: B=10468.656, C=11002.54355, D=2691.481785, E=10235.04444, F=9777.066667
[17] A="Number of MAM children treated in the absence of IRC, annually, government"
    B:F  =B13*B$6   <- as written in B17  fmt #,##0
        values: B=0, C=0, D=1679.895834, E=0, F=0
[18] A="Number of SAM children treated in the absence of IRC, annually, government"
    B:F  =B14*B$6   <- as written in B18  fmt #,##0
        values: B=89.8824, C=2445.837983, D=879.9075066, E=4684.501111, F=5540.337778
[19] A="Number of MAM children untreated in the absence of IRC, annually, government"
    B:F  =B15*B$6   <- as written in B19  fmt #,##0
        values: B=0, C=0, D=4858.077142, E=0, F=0
[20] A="Number of SAM children untreated in the absence of IRC, annually, government"
    B:F  =B16*B$6   <- as written in B20  fmt #,##0
        values: B=8898.3576, C=9352.162017, D=2287.759517, E=8699.787778, F=8310.506667
[22] A="Treatment change due to IRC program"
[23] A="Number of children with MAM who change from no treatment to IRC, annually"
    B:F  =B19   <- as written in B23  fmt #,##0
        values: B=0, C=0, D=4858.077142, E=0, F=0
[24] A="Number of children with SAM who change from no treatment to IRC, annually"
    B:F  =B20   <- as written in B24  fmt #,##0
        values: B=8898.3576, C=9352.162017, D=2287.759517, E=8699.787778, F=8310.506667
[25] A="Number of children with MAM who change from government treatment to IRC, annually"
    B:F  =B17   <- as written in B25  fmt #,##0
        values: B=0, C=0, D=1679.895834, E=0, F=0
[26] A="Number of children with SAM who change from government treatment to IRC, annually"
    B:F  =B18   <- as written in B26  fmt #,##0
        values: B=89.8824, C=2445.837983, D=879.9075066, E=4684.501111, F=5540.337778
[29] A="IRC target"
    B  =sum('IRC Costs'!I12,'IRC Costs'!I22)/15*12   <- as written in B29  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=10574.4
    C  =sum('IRC Costs'!I9,'IRC Costs'!I19,'IRC Costs'!I29)/27*12   <- as written in C29  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=13880
    D  =sum('IRC Costs'!I10,'IRC Costs'!I20)/15*12   <- as written in D29  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=11418.4
    E  =(sum('IRC Costs'!I8,'IRC Costs'!I18,'IRC Costs'!I28)/27*12)   <- as written in E29  (pattern 4 of 5 in this row)  fmt #,##0
        values: E=15746.22222
    F  =sum('IRC Costs'!I11,'IRC Costs'!I21,'IRC Costs'!I31)/27*12   <- as written in F29  (pattern 5 of 5 in this row)  fmt #,##0
        values: F=16295.11111
[31] A="Sense-checks"
[32] A="Y1 caseload" | G="IRC, CMAM Avancé, Year 1 Report to GiveWell, June 1, 2021-August 31, 2022"
    B  =7132/11*12   <- as written in B32  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=7780.363636
    C,E:F  entered values: C=8595, E=10822, F=10737  fmt #,##0
    D  =14636 /15*12   <- as written in D32  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=11708.8
[33] A="Y1, Sept- Feb" | G="IRC, GiveWell Biannual Progress Report, June 1, 2021-February 28, 2022"
    C,E:F  entered values: C=2468, E=3991, F=4245  fmt #,##0
    D  EMPTY (no value, no formula)
[34] A="Y2, Sept- Feb" | G="IRC, GiveWell Biannual Progress Report - Year 2, September 1, 2022-February 28, 2023"
    C,E:F  entered values: C=4086, E=4590, F=6109  fmt #,##0
    D  EMPTY (no value, no formula)
[35] A="Y2 caseload, estimate"
    C,E:F  =C32*(C34/C33)   <- as written in C35  fmt #,##0
        values: C=14229.80956, E=12446.24906, F=15451.66855
    D  EMPTY (no value, no formula)
[36] A="Increase from Y1 to Y2"
    C,E:F  =C35-C32   <- as written in C36  fmt #,##0
        values: C=5634.809562, E=1624.24906, F=4714.668551
    D  EMPTY (no value, no formula)
[37] A="Increase in year 2 to 3, as a % of increase in year 1 to 2"
    C,E:F  entered values: C=0.8, E=0.8, F=0.8  fmt 0%
    D  EMPTY (no value, no formula)
[38] A="Increase in year 3 to 4, as a % of increase in year 1 to 2"
    C,E:F  entered values: C=0.6, E=0.6, F=0.6  fmt 0%
    D  EMPTY (no value, no formula)
[39] A="Increase in year 4 to 5, as a % of increase in year 1 to 2"
    C,E:F  entered values: C=0.4, E=0.4, F=0.4  fmt 0%
    D  EMPTY (no value, no formula)
[41] A="Y3"
    C,F  =C$35+C$36*C37   <- as written in C41  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=18737.65721, F=19223.40339
    E  =$E$35+$E$36*E37   <- as written in E41  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=13745.64831
    D  EMPTY (no value, no formula)
[42] A="Y4"
    C  =C41+$C$36*C38   <- as written in C42  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=22118.54295
    E  =E41+$E$36*E38   <- as written in E42  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=14720.19774
    F  =F41+$F$36*F38   <- as written in F42  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=22052.20452
    D  EMPTY (no value, no formula)
[43] A="Y5"
    C  =C42+$C$36*C39   <- as written in C43  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=24372.46677
    E  =E42+$E$36*E39   <- as written in E43  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=15369.89737
    F  =F42+$F$36*F39   <- as written in F43  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=23938.07194
    D  EMPTY (no value, no formula)
[44] A="Average Y4 and Y5"
    C,E:F  =average(C42,C43)   <- as written in C44  fmt #,##0
        values: C=23245.50486, E=15045.04756, F=22995.13823
    D  EMPTY (no value, no formula)
[46] A="% target met in Y1" | G="IRC, CMAM Avancé, Year 1 Report to GiveWell, June 1, 2021-August 31, 2022"
    B:F  entered values: B=0.96, C=0.63, D=1.46, E=1.09, F=1.06  fmt 0%
[47] A="Y4 vs Y1"
    B:F  =B29/B32   <- as written in B47  fmt 0%
        values: B=1.359113853, C=1.614892379, D=0.9751981416, E=1.45501961, F=1.517659599
```
