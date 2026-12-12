# Model

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] C="Scenario A: current model" | D="Scenario B: worst case scenario" | E="Scenario C: skewed mortality only" | F="Scenario D: best guess" | G="Scenario E: IHME skewness robustness check"
[3] B="Headline parameters"
[4] B="Cohort (arbitrary)"
    C:G  entered values: C=1000000, D=1000000, E=1000000, F=1000000, G=1000000  fmt #,##0
[5] B="Expected reduction in annual malaria mortality from SMC"
    C  entered values: C=0.5  fmt 0%
    D:G  =$C$5   <- as written in D5  fmt 0%
        values: D=0.5, E=0.5, F=0.5, G=0.5
[6] B="Overlap in deaths averted"
    C:G  entered values: C=0, D=1, E=1, F=0.2, G=0.2  fmt 0%
[7] B="Probability children die from malaria without treatment"
[8] B="Year 1"
    C  =Malaria!C12   <- as written in C8  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.005
    D:E  =Malaria!C12   <- as written in D8  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.005, E=0.01130728775
    F:G  =Malaria!D12   <- as written in F8  (pattern 3 of 3 in this row)  fmt 0.00%
        values: F=0.01130728775, G=0.007457618068
[9] B="Year 2"
    C  =Malaria!C13   <- as written in C9  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.005
    D:E  =Malaria!C13   <- as written in D9  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.005, E=0.007368251583
    F:G  =Malaria!D13   <- as written in F9  (pattern 3 of 3 in this row)  fmt 0.00%
        values: F=0.007368251583, G=0.005490288758
[10] B="Year 3"
    C  =Malaria!C14   <- as written in C10  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.005
    D:E  =Malaria!C14   <- as written in D10  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.005, E=0.00346946442
    F:G  =Malaria!D14   <- as written in F10  (pattern 3 of 3 in this row)  fmt 0.00%
        values: F=0.00346946442, G=0.007001063427
[11] B="Year 4"
    C  =Malaria!C15   <- as written in C11  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.005
    D:E  =Malaria!C15   <- as written in D11  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.005, E=0.001805838789
    F:G  =Malaria!D15   <- as written in F11  (pattern 3 of 3 in this row)  fmt 0.00%
        values: F=0.001805838789, G=0.004667375618
[12] B="Year 5"
    C  =Malaria!C16   <- as written in C12  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.005
    D:E  =Malaria!C16   <- as written in D12  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.005, E=0.001049157454
    F:G  =Malaria!D16   <- as written in F12  (pattern 3 of 3 in this row)  fmt 0.00%
        values: F=0.001049157454, G=0.0003836541286
[13] B="Probability we avert a death given treatment effect assumpion"
[14] B="Year 1"
    C:G  =$C$5*C8   <- as written in C14  fmt 0.00%
        values: C=0.0025, D=0.0025, E=0.005653643877, F=0.005653643877, G=0.003728809034
[15] B="Year 2"
    C:G  =$C$5*C9   <- as written in C15  fmt 0.00%
        values: C=0.0025, D=0.0025, E=0.003684125792, F=0.003684125792, G=0.002745144379
[16] B="Year 3"
    C:G  =$C$5*C10   <- as written in C16  fmt 0.00%
        values: C=0.0025, D=0.0025, E=0.00173473221, F=0.00173473221, G=0.003500531714
[17] B="Year 4"
    C:G  =$C$5*C11   <- as written in C17  fmt 0.00%
        values: C=0.0025, D=0.0025, E=0.0009029193947, F=0.0009029193947, G=0.002333687809
[18] B="Year 5"
    C:G  =$C$5*C12   <- as written in C18  fmt 0.00%
        values: C=0.0025, D=0.0025, E=0.0005245787271, F=0.0005245787271, G=0.0001918270643
[19] B="New deaths averted each year given overlap assumption"
[20] B="Year 1"
    C:G  =$C$4*C14   <- as written in C20  fmt #,##0
        values: C=2500, D=2500, E=5653.643877, F=5653.643877, G=3728.809034
[21] B="Year 2"
    C:E  =$C$4*C15*(1-C$6)   <- as written in C21  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=2500, D=0, E=0
    F:G  =$C$4*F15*(1-$F$6)   <- as written in F21  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=2947.300633, G=2196.115503
[22] B="Year 3"
    C:E  =$C$4*C16*(1-C$6)   <- as written in C22  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=2500, D=0, E=0
    F:G  =$C$4*F16*(1-$F$6)   <- as written in F22  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=1387.785768, G=2800.425371
[23] B="Year 4"
    C:E  =$C$4*C17*(1-C$6)   <- as written in C23  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=2500, D=0, E=0
    F:G  =$C$4*F17*(1-$F$6)   <- as written in F23  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=722.3355157, G=1866.950247
[24] B="Year 5"
    C:E  =$C$4*C18*(1-C$6)   <- as written in C24  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=2500, D=0, E=0
    F:G  =$C$4*F18*(1-$F$6)   <- as written in F24  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=419.6629816, G=153.4616514
[25] B="Cumulative deaths averted"
    C:G  =SUM(C20:C24)   <- as written in C25  fmt #,##0
        values: C=12500, D=2500, E=5653.643877, F=11130.72878, G=10745.76181
[26] B="Year 1"
    C:G  =C20   <- as written in C26  fmt #,##0
        values: C=2500, D=2500, E=5653.643877, F=5653.643877, G=3728.809034
[27] B="Year 2"
    C:G  =SUM(C$20:C21)   <- as written in C27  fmt #,##0
        values: C=5000, D=2500, E=5653.643877, F=8600.94451, G=5924.924537
[28] B="Year 3"
    C:G  =SUM(C$20:C22)   <- as written in C28  fmt #,##0
        values: C=7500, D=2500, E=5653.643877, F=9988.730278, G=8725.349908
[29] B="Year 4"
    C:G  =SUM(C$20:C23)   <- as written in C29  fmt #,##0
        values: C=10000, D=2500, E=5653.643877, F=10711.06579, G=10592.30016
[30] B="Year 5"
    C:G  =SUM(C$20:C24)   <- as written in C30  fmt #,##0
        values: C=12500, D=2500, E=5653.643877, F=11130.72878, G=10745.76181
[31] B="Implied adjustment"
    D:G  =D30/$C$30-1   <- as written in D31  fmt 0%
        values: D=-0.8, E=-0.5477084899, F=-0.109541698, G=-0.1403390555
[35] A="Sense checks on Scenario B"
[36] C="Lives saved w/o overlap" | F="Lives who were also saved before" | G="Total lives saved" | H="Mortality rate among kids whose deaths weren't averted last year" | I="Mortality rate among kids whose deaths were averted last year" | J="Mortality ratio"
[37] B="Year 1" | H:I="-"
    C  =$F$4*F14   <- as written in C37  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=5653.643877
    F  entered values: F=0
    G  =C37-F37   <- as written in G37  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=5653.643877
    D:E  EMPTY (no value, no formula)
[38] B="Year 2"
    C  =$F$4*F15   <- as written in C38  (pattern 1 of 6 in this row)  fmt #,##0
        values: C=3684.125792
    F  =C38*$F$6   <- as written in F38  (pattern 2 of 6 in this row)  fmt 0
        values: F=736.8251583
    G  =C38-F38   <- as written in G38  (pattern 3 of 6 in this row)  fmt #,##0
        values: G=2947.300633
    H  =G38/($F$4-F38)   <- as written in H38  (pattern 4 of 6 in this row)  fmt 0.00%
        values: H=0.00294947388
    I  =F38/C37   <- as written in I38  (pattern 5 of 6 in this row)  fmt 0.00%
        values: I=0.1303274798
    J  =I38/H38   <- as written in J38  (pattern 6 of 6 in this row)  fmt #,##0
        values: J=44.18668723
    D:E  EMPTY (no value, no formula)
[39] B="Year 3"
    C  =$F$4*F16   <- as written in C39  (pattern 1 of 6 in this row)  fmt #,##0
        values: C=1734.73221
    F  =C39*$F$6   <- as written in F39  (pattern 2 of 6 in this row)  fmt 0
        values: F=346.946442
    G  =C39-F39   <- as written in G39  (pattern 3 of 6 in this row)  fmt #,##0
        values: G=1387.785768
    H  =G39/($F$4-F39)   <- as written in H39  (pattern 4 of 6 in this row)  fmt 0.00%
        values: H=0.001388267422
    I  =F39/C38   <- as written in I39  (pattern 5 of 6 in this row)  fmt 0.00%
        values: I=0.09417334304
    J  =I39/H39   <- as written in J39  (pattern 6 of 6 in this row)  fmt #,##0
        values: J=67.83516023
    D:E  EMPTY (no value, no formula)
[40] B="Year 4"
    C  =$F$4*F17   <- as written in C40  (pattern 1 of 6 in this row)  fmt #,##0
        values: C=902.9193947
    F  =C40*$F$6   <- as written in F40  (pattern 2 of 6 in this row)  fmt 0
        values: F=180.5838789
    G  =C40-F40   <- as written in G40  (pattern 3 of 6 in this row)  fmt #,##0
        values: G=722.3355157
    H  =G40/($F$4-F40)   <- as written in H40  (pattern 4 of 6 in this row)  fmt 0.00%
        values: H=0.0007224659814
    I  =F40/C39   <- as written in I40  (pattern 5 of 6 in this row)  fmt 0.00%
        values: I=0.1040989946
    J  =I40/H40   <- as written in J40  (pattern 6 of 6 in this row)  fmt #,##0
        values: J=144.0884377
    D:E  EMPTY (no value, no formula)
[41] B="Year 5"
    C  =$F$4*F18   <- as written in C41  (pattern 1 of 6 in this row)  fmt #,##0
        values: C=524.5787271
    F  =C41*$F$6   <- as written in F41  (pattern 2 of 6 in this row)  fmt 0
        values: F=104.9157454
    G  =C41-F41   <- as written in G41  (pattern 3 of 6 in this row)  fmt #,##0
        values: G=419.6629816
    H  =G41/($F$4-F41)   <- as written in H41  (pattern 4 of 6 in this row)  fmt 0.00%
        values: H=0.0004197070155
    I  =F41/C40   <- as written in I41  (pattern 5 of 6 in this row)  fmt 0.00%
        values: I=0.1161961367
    J  =I41/H41   <- as written in J41  (pattern 6 of 6 in this row)  fmt #,##0
        values: J=276.8505944
    D:E  EMPTY (no value, no formula)
```
