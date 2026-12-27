# ACM Triangulation

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="All-cause mortality triangulations"
[3] A="IGME Estimates"
[4] A="Geographic area" | B="Indicator" | C="Cause of death" | D="Sex" | E="Age group" | F="SERIES_NAME" | G="Unit of measure" | H="TIME_PERIOD" | I="OBS_VALUE" | J="LOWER_BOUND" | K="UPPER_BOUND"
[5] A="Ghana" | B="Fraction" | C="Malaria" | D="Total" | E="1 to 59 months" | F="CA CODE" | G="%"
    H  entered values: H=2022
    I:K  entered values: I=8.23, J=7.73, K=8.73  fmt #,##0.00
[6] A="Kenya" | B="Fraction" | C="Malaria" | D="Total" | E="1 to 59 months" | F="CA CODE" | G="%"
    H  entered values: H=2022
    I:K  entered values: I=7.89, J=7.44, K=8.33  fmt #,##0.00
[7] A="Malawi" | B="Fraction" | C="Malaria" | D="Total" | E="1 to 59 months" | F="CA CODE" | G="%"
    H  entered values: H=2022
    I:K  entered values: I=17.76, J=16.62, K=18.91  fmt #,##0.00
[9] A="IHME Estimates"
[10] A="location" | B="sex" | C="age" | D="cause" | E="metric" | F="year" | G="val" | H="upper" | I="lower"
[11] A="Ghana" | B="Both" | C="<5 years" | D="All causes" | E="Number"
    F:I  entered values: F=2022, G=39863.12114, H=41095.66754, I=38582.23203
[12] A="Ghana" | B="Both" | C="<28 days" | D="All causes" | E="Number"
    F:I  entered values: F=2022, G=18345.08356, H=19229.88597, I=17408.04487
[13] A="Kenya" | B="Both" | C="<5 years" | D="All causes" | E="Number"
    F:I  entered values: F=2022, G=42579.21004, H=43912.54027, I=41188.32608
[14] A="Kenya" | B="Both" | C="<28 days" | D="All causes" | E="Number"
    F:I  entered values: F=2022, G=19364.03414, H=20494.53423, I=18317.09534
[15] A="Malawi" | B="Both" | C="<5 years" | D="Malaria" | E="Number"
    F:I  entered values: F=2022, G=5069.866704, H=10379.48937, I=1274.740172
[16] A="Malawi" | B="Both" | C="<28 days" | D="Malaria" | E="Number"
    F:I  entered values: F=2022, G=325.0286758, H=616.8643637, I=77.44092716
[17] A="Kenya" | B="Both" | C="<5 years" | D="Malaria" | E="Number"
    F:I  entered values: F=2022, G=2457.198681, H=4959.881118, I=626.3584842
[18] A="Kenya" | B="Both" | C="<28 days" | D="Malaria" | E="Number"
    F:I  entered values: F=2022, G=201.0951988, H=368.7036796, I=64.48120848
[19] A="Malawi" | B="Both" | C="<5 years" | D="All causes" | E="Number"
    F:I  entered values: F=2022, G=34522.22419, H=35569.99426, I=33498.04022
[20] A="Malawi" | B="Both" | C="<28 days" | D="All causes" | E="Number"
    F:I  entered values: F=2022, G=12974.1159, H=13641.8083, I=12319.25076
[21] A="Ghana" | B="Both" | C="<5 years" | D="Malaria" | E="Number"
    F:I  entered values: F=2022, G=7097.720556, H=11817.85044, I=2641.805662
[22] A="Ghana" | B="Both" | C="<28 days" | D="Malaria" | E="Number"
    F:I  entered values: F=2022, G=447.4395143, H=812.3252855, I=139.3647111
[23] A="Ghana" | C="1 to 59 months" | D="Malaria" | E="%"
    F  entered values: F=2022
    G  =(INDEX(G$11:G$22,MATCH(A23&"Malaria"&"<5 years",A$11:A$22&D$11:D$22&C$11:C$22,0))-INDEX(G$11:G$22,MATCH(A23&"Malaria"&"<28 days",A$11:A$22&D$11:D$22&C$11:C$22,0)))/(INDEX(G$11:G$22,MATCH(A23&"All causes"&"<5 years",A$11:A$22&D$11:D$22&C$11:C$22,0))-INDEX(G$11:G$22,MATCH(A23&"All causes"&"<28 days",A$11:A$22&D$11:D$22&C$11:C$22,0)))   <- as written in G23  fmt 0.0%
        values: G=0.3090561124
[24] A="Kenya" | C="1 to 59 months" | D="Malaria" | E="%"
    F  entered values: F=2022
    G  =(INDEX(G$11:G$22,MATCH(A24&"Malaria"&"<5 years",A$11:A$22&D$11:D$22&C$11:C$22,0))-INDEX(G$11:G$22,MATCH(A24&"Malaria"&"<28 days",A$11:A$22&D$11:D$22&C$11:C$22,0)))/(INDEX(G$11:G$22,MATCH(A24&"All causes"&"<5 years",A$11:A$22&D$11:D$22&C$11:C$22,0))-INDEX(G$11:G$22,MATCH(A24&"All causes"&"<28 days",A$11:A$22&D$11:D$22&C$11:C$22,0)))   <- as written in G24  fmt 0.0%
        values: G=0.09718226956
[25] A="Malawi" | C="1 to 59 months" | D="Malaria" | E="%"
    F  entered values: F=2022
    G  =(INDEX(G$11:G$22,MATCH(A25&"Malaria"&"<5 years",A$11:A$22&D$11:D$22&C$11:C$22,0))-INDEX(G$11:G$22,MATCH(A25&"Malaria"&"<28 days",A$11:A$22&D$11:D$22&C$11:C$22,0)))/(INDEX(G$11:G$22,MATCH(A25&"All causes"&"<5 years",A$11:A$22&D$11:D$22&C$11:C$22,0))-INDEX(G$11:G$22,MATCH(A25&"All causes"&"<28 days",A$11:A$22&D$11:D$22&C$11:C$22,0)))   <- as written in G25  fmt 0.0%
        values: G=0.2201974282
[27] A="MVIP coverage at endline" [note]
[28] A="location" | B="RTS,S 1" | C="RTS,S 2" | D="RTS,S 3" | E="RTS,S 4"
[29] A="Ghana"
    B:E  entered values: B=0.856, C=0.817, D=0.754, E=0.527  fmt 0.00%
[30] A="Kenya"
    B:D  entered values: B=0.827, C=0.781, D=0.689  fmt 0.00%
    E  entered values: E=0.34  fmt 0%
[31] A="Malawi"
    B,D:E  entered values: B=0.738, D=0.627, E=0.329  fmt 0.00%
    C  entered values: C=0.68  fmt 0%
[32] A="Overall"
    B:E  entered values: B=0.828, C=0.785, D=0.711, E=0.399  fmt 0.00%
[34] A="Ghana"
    C:E  =C29/B29   <- as written in C34  fmt 0%
        values: C=0.9544392523, D=0.9228886169, E=0.698938992
[35] A="Kenya"
    C:E  =C30/B30   <- as written in C35  fmt 0%
        values: C=0.9443772672, D=0.8822023047, E=0.4934687954
[36] A="Malawi"
    C:E  =C31/B31   <- as written in C36  fmt 0%
        values: C=0.9214092141, D=0.9220588235, E=0.5247208931
[37] A="Overall"
    C:E  =C32/B32   <- as written in C37  fmt 0%
        values: C=0.9480676329, D=0.9057324841, E=0.5611814346
[39] A="Calcs"
[40] A="location" | B="Average % 1-59 deaths that are due to malaria" | C="indirect deaths" | D="vaccine efficacy in vaccinated children in the period 5 years following vaccination (given dropout rates)" | E="first dose vaccine coverage" | F="expected all-cause mortality effects in total pop" | G="Observed ACM effects" [note] | H="Implied efficacy"
[41] A="Ghana"
    B  =AVerage(G23,I5/100)   <- as written in B41  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.1956780562
    C  entered values: C=1.6
    D,G  entered values: D=0.3, G=0.17  fmt 0%
    E  =B29   <- as written in E41  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.856
    F  =B41*C41*D41*E41   <- as written in F41  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.08040019974
    H  =G41/(B41*C41)   <- as written in H41  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.5429837257
[42] A="Kenya"
    B  =AVerage(G24,I6/100)   <- as written in B42  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.08804113478
    C  entered values: C=1.6
    D,G  entered values: D=0.28, G=0.042  fmt 0%
    E  =B30   <- as written in E42  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.827
    F  =B42*C42*D42*E42   <- as written in F42  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.03261888827
    H  =G42/(B42*C42)   <- as written in H42  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.2981560843
[43] A="Malawi"
    B  =AVerage(G25,I7/100)   <- as written in B43  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.1988987141
    C  entered values: C=1.6
    D,G  entered values: D=0.28, G=0.204  fmt 0%
    E  =B31   <- as written in E43  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.738
    F  =B43*C43*D43*E43   <- as written in F43  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.06576068845
    H  =G43/(B43*C43)   <- as written in H43  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.6410297853
[44] A="Overall"
    B  =AVERAGE(B41:B43)   <- as written in B44  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.160872635
    C  entered values: C=1.6
    D,G  entered values: D=0.29, G=0.132  fmt 0%
    E  =B32   <- as written in E44  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.828
    F  =B44*C44*D44*E44   <- as written in F44  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.0618059794
    H  =G44/(B44*C44)   <- as written in H44  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.5128280517
```
