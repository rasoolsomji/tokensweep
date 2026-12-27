# Attrition Rates Discount from R

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="The purpose of this tab is to estimate the number of individuals who will complete the treatment."
[2] A="authors" [note] | B="title" | C="year of publication" | D="doi" | E="url" | F="Number of Sessions completed" | M="Purpose of the columns to the right (M:AD) : to compare attrition in treatment and control groups (responders vs non-responders) and inform an attrition discount." | P="Attrition (Non- Responders)" | R="Attrition (Non- Responders)" | T="Percent Attrition (Non Response) at 0 months" | V="Difference in attrition (non response) at 3 months between Treatment and Control" | W="Percent Attrition (Non Response) at 3 months" | Y="Difference in attrition (non response) at 3 months between Treatment and Control" | AA="Weight due to sample size" | AB="Total n" | AC="Attrition discount" | AD="Total Attrition Discount Due to Attrition in RCTs"
[3] M="n" | N="n in treatment" | O="n in control" | P="# Responders in Treatment (at 0 mo follow up)" | Q="# Responders in control (at 0mo follow up)" | R="# Responders in Treatment (at 0 mo follow up)" | S="# Responders in control ((at 0 mo follow up)" | T="Treatment" | U="Control" | W="Treatment" | X="Control"
    F:J  entered values: F=1, G=2, H=3, I=4, J=5
[4] A="Cuijpers et al. 2022a" | B="Effects of a WHO-guided digital health intervention for depression in Syrian refugees in Lebanon: A randomized controlled trial" | D="https://doi.org/10.1371/journal.pmed.1004025" | E="https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1004025"
    C  entered values: C=2022  fmt 0
    F,H  entered values: F=0.71, H=0.42  fmt 0%
    J  entered values: J=0.322  fmt 0.00%
    N:O  ='HLI data on Kaya Guides'!BA4   <- as written in N4  (pattern 1 of 10 in this row)  fmt #,##0
        values: N=283, O=286
    P:Q  ='HLI data on Kaya Guides'!BR4   <- as written in P4  (pattern 2 of 10 in this row)  fmt #,##0
        values: P=142, Q=180
    R:S  ='HLI data on Kaya Guides'!BR7   <- as written in R4  (pattern 3 of 10 in this row)  fmt #,##0
        values: R=121, S=159
    T:U  =P4/N4   <- as written in T4  (pattern 4 of 10 in this row)  fmt 0.00%
        values: T=0.5017667845, U=0.6293706294
    V,Y  =T4-U4   <- as written in V4  (pattern 5 of 10 in this row)  fmt 0.00%
        values: V=-0.1276038449, Y=-0.1283822185
    W:X  =R4/N4   <- as written in W4  (pattern 6 of 10 in this row)  fmt 0.00%
        values: W=0.4275618375, X=0.5559440559
    AA  =sum(N4:O4)/$AB$4   <- as written in AA4  (pattern 7 of 10 in this row)  fmt 0.00%
        values: AA=0.2574660633
    AB  =sum(N4:O8)   <- as written in AB4  (pattern 8 of 10 in this row)  fmt #,##0
        values: AB=2210
    AC  =AA4*Y4   <- as written in AC4  (pattern 9 of 10 in this row)  fmt 0%
        values: AC=-0.0330540644
    AD  =sum(AC4:AC8)   <- as written in AD4  (pattern 10 of 10 in this row)  fmt 0%
        values: AD=-0.06115565447
    G,I,K:M,Z  EMPTY (no value, no formula)
[5] A="Cuijpers et al. 2022b" | B="Guided digital health intervention for depression in Lebanon: randomised trial" | E="https://pubmed.ncbi.nlm.nih.gov/35577536/"
    C  entered values: C=2022  fmt 0
    F:J  entered values: F=0.4, G=0.31, H=0.27, I=0.24, J=0.19  fmt 0%
    N:O  ='HLI data on Kaya Guides'!BA16   <- as written in N5  (pattern 1 of 8 in this row)  fmt #,##0
        values: N=331, O=349
    P:Q  ='HLI data on Kaya Guides'!BR19   <- as written in P5  (pattern 2 of 8 in this row)  fmt #,##0
        values: P=96, Q=141
    R:S  ='HLI data on Kaya Guides'!BR16   <- as written in R5  (pattern 3 of 8 in this row)  fmt #,##0
        values: R=81, S=113
    T:U  =P5/N5   <- as written in T5  (pattern 4 of 8 in this row)  fmt 0.00%
        values: T=0.2900302115, U=0.4040114613
    V,Y  =T5-U5   <- as written in V5  (pattern 5 of 8 in this row)  fmt 0.00%
        values: V=-0.1139812498, Y=-0.07906924402
    W:X  =R5/N5   <- as written in W5  (pattern 6 of 8 in this row)  fmt 0.00%
        values: W=0.2447129909, X=0.323782235
    AA  =sum(N5:O5)/$AB$4   <- as written in AA5  (pattern 7 of 8 in this row)  fmt 0.00%
        values: AA=0.3076923077
    AC  =AA5*Y5   <- as written in AC5  (pattern 8 of 8 in this row)  fmt 0%
        values: AC=-0.02432899816
    D,K:M,Z,AB  EMPTY (no value, no formula)
[6] A="Heim et al. 2021" | B="Step-by-step: Feasibility randomised controlled trial of a mobile-based intervention for depression among populations affected by adversity in Lebanon" | D="https://doi.org/10.1016/j.invent.2021.100380" | E="https://pubmed.ncbi.nlm.nih.gov/33747798/"
    C  entered values: C=2021  fmt 0
    F  =average(50,80,54)% * 75%   <- as written in F6  (pattern 1 of 13 in this row)  fmt 0.00%
        values: F=0.46
    G  =52%*average(80%,17%)   <- as written in G6  (pattern 2 of 13 in this row)  fmt 0.00%
        values: G=0.2522
    H  =45%*average(70%,43%,33%)   <- as written in H6  (pattern 3 of 13 in this row)  fmt 0.00%
        values: H=0.219
    I  =35%*74%   <- as written in I6  (pattern 4 of 13 in this row)  fmt 0.00%
        values: I=0.259
    J  =31%*76%   <- as written in J6  (pattern 5 of 13 in this row)  fmt 0%
        values: J=0.2356
    N:O  ='HLI data on Kaya Guides'!BA28   <- as written in N6  (pattern 6 of 13 in this row)  fmt #,##0
        values: N=67, O=71
    P:Q  ='HLI data on Kaya Guides'!BR31   <- as written in P6  (pattern 7 of 13 in this row)  fmt #,##0
        values: P=25, Q=20
    R:S  ='HLI data on Kaya Guides'!BR28   <- as written in R6  (pattern 8 of 13 in this row)  fmt #,##0
        values: R=18, S=12
    T:U  =P6/N6   <- as written in T6  (pattern 9 of 13 in this row)  fmt 0.00%
        values: T=0.3731343284, U=0.2816901408
    V,Y  =T6-U6   <- as written in V6  (pattern 10 of 13 in this row)  fmt 0.00%
        values: V=0.09144418751, Y=0.09964263191
    W:X  =R6/N6   <- as written in W6  (pattern 11 of 13 in this row)  fmt 0.00%
        values: W=0.2686567164, X=0.1690140845
    AA  =sum(N6:O6)/$AB$4   <- as written in AA6  (pattern 12 of 13 in this row)  fmt 0.00%
        values: AA=0.06244343891
    AC  =AA6*Y6   <- as written in AC6  (pattern 13 of 13 in this row)  fmt 0%
        values: AC=0.006222028599
    K:M,Z,AB  EMPTY (no value, no formula)
[7] A="Li et al. 2024" | B="A WHO digital intervention to address depression among young Chinese adults: a type 1 effectiveness-implementation randomized controlled trial" | D="https://doi.org/10.1038/s41398-024-02812-3" | E="https://pubmed.ncbi.nlm.nih.gov/38378687/"
    C  entered values: C=2024  fmt 0
    F,J  entered values: F=0.538, J=0.242  fmt 0.00%
    N:O  ='HLI data on Kaya Guides'!BA40   <- as written in N7  (pattern 1 of 8 in this row)  fmt #,##0
        values: N=132, O=153
    P:Q  ='HLI data on Kaya Guides'!BR43   <- as written in P7  (pattern 2 of 8 in this row)  fmt #,##0
        values: P=58, Q=89
    R:S  ='HLI data on Kaya Guides'!BR40   <- as written in R7  (pattern 3 of 8 in this row)  fmt #,##0
        values: R=36, S=62
    T:U  =P7/N7   <- as written in T7  (pattern 4 of 8 in this row)  fmt 0.00%
        values: T=0.4393939394, U=0.5816993464
    V,Y  =T7-U7   <- as written in V7  (pattern 5 of 8 in this row)  fmt 0.00%
        values: V=-0.142305407, Y=-0.1325014854
    W:X  =R7/N7   <- as written in W7  (pattern 6 of 8 in this row)  fmt 0.00%
        values: W=0.2727272727, X=0.4052287582
    AA  =sum(N7:O7)/$AB$4   <- as written in AA7  (pattern 7 of 8 in this row)  fmt 0.00%
        values: AA=0.128959276
    AC  =AA7*Y7   <- as written in AC7  (pattern 8 of 8 in this row)  fmt 0%
        values: AC=-0.01708729563
    G:I,K:M,Z,AB  EMPTY (no value, no formula)
[8] A="Buchert et al. 2024" | B="Effects of a self-guided digital mental health self-help intervention for Syrian refugees in Egypt: A pragmatic randomized controlled trial" | D="https://doi.org/10.1371/journal.pmed.1004460" | E="https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1004460"
    C  entered values: C=2024  fmt 0
    F  =177/266   <- as written in F8  (pattern 1 of 13 in this row)  fmt 0.00%
        values: F=0.6654135338
    G  =133/266   <- as written in G8  (pattern 2 of 13 in this row)  fmt 0.00%
        values: G=0.5
    H  =102/266   <- as written in H8  (pattern 3 of 13 in this row)  fmt 0.00%
        values: H=0.3834586466
    I  =98/266   <- as written in I8  (pattern 4 of 13 in this row)  fmt 0.00%
        values: I=0.3684210526
    J  =68/266   <- as written in J8  (pattern 5 of 13 in this row)  fmt 0.00%
        values: J=0.2556390977
    N:O  ='HLI data on Kaya Guides'!BA46   <- as written in N8  (pattern 6 of 13 in this row)  fmt #,##0
        values: N=266, O=272
    P:Q  ='HLI data on Kaya Guides'!BR46   <- as written in P8  (pattern 7 of 13 in this row)  fmt #,##0
        values: P=207, Q=186
    R:S  ='HLI data on Kaya Guides'!BR47   <- as written in R8  (pattern 8 of 13 in this row)  fmt #,##0
        values: R=174, S=170
    T:U  =P8/N8   <- as written in T8  (pattern 9 of 13 in this row)  fmt 0.00%
        values: T=0.7781954887, U=0.6838235294
    V,Y  =T8-U8   <- as written in V8  (pattern 10 of 13 in this row)  fmt 0.00%
        values: V=0.09437195931, Y=0.02913533835
    W:X  =R8/N8   <- as written in W8  (pattern 11 of 13 in this row)  fmt 0.00%
        values: W=0.6541353383, X=0.625
    AA  =sum(N8:O8)/$AB$4   <- as written in AA8  (pattern 12 of 13 in this row)  fmt 0.00%
        values: AA=0.243438914
    AC  =AA8*Y8   <- as written in AC8  (pattern 13 of 13 in this row)  fmt 0%
        values: AC=0.007092675127
    K:M,Z,AB  EMPTY (no value, no formula)
[9] A="Average of studies above"
    F:J  =average(F4:F8)   <- as written in F9  fmt 0.00%
        values: F=0.5546827068, G=0.3540666667, H=0.3231146617, I=0.2891403509, J=0.2490478195
[10] A="Percent of people who completed 1 session - percent of people who completed 2 sessions"
    F:I  =F9-G9   <- as written in F10  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.2006160401, G=0.03095200501, H=0.03397431078, I=0.04009253133
    J  =average(J4:J8)   <- as written in J10  (pattern 2 of 2 in this row)  fmt 0.00%
        values: J=0.2490478195
```
