# Worm intensity adjustment calcu

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] G="Prevalence rate"
    A  ='Worm intensity by program'!A52   <- as written in A1  (pattern 1 of 2 in this row)
        values: A=Worm burden compared to Miguel and Kreme…
    B  ='Worm intensity by program'!D1   <- as written in B1  (pattern 2 of 2 in this row)  fmt 0
        values: B=Eggs per gram
[2]
    B:E  ='Worm intensity by program'!D2   <- as written in B2  (pattern 1 of 3 in this row)  fmt 0
        values: B=Ascaris, C=Whipworm, D=Hookworm, E=Schistosomiasis mansoni
    F:J  ='Worm intensity by program'!I2   <- as written in F2  (pattern 2 of 3 in this row)  fmt 0
        values: F=, G=Ascaris, H=Whipworm, I=Hookworm, J=Schistosomiasis mansoni
    K:L  ='Worm intensity by program'!O2   <- as written in K2  (pattern 3 of 3 in this row)  fmt 0
        values: K=Any infection, L=Any STH
[3]
    A  ='Worm intensity by program'!A53   <- as written in A3  (pattern 1 of 4 in this row)  fmt 0.00%
        values: A=SCI
    B:E  ='Worm intensity by program'!D53   <- as written in B3  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.1014003754, C=0.1127880427, D=0.0302487632, E=0.1812840753
    F:J  ='Worm intensity by program'!I53   <- as written in F3  (pattern 3 of 4 in this row)  fmt 0%
        values: F=, G=0.1097871486, H=0.040291524, I=0.08924805912, J=0.3799946812
    K:L  ='Worm intensity by program'!O53   <- as written in K3  (pattern 4 of 4 in this row)  fmt 0%
        values: K=, L=
[4]
    A  ='Worm intensity by program'!A54   <- as written in A4  (pattern 1 of 4 in this row)  fmt 0.00%
        values: A=Deworm the World
    B:E  ='Worm intensity by program'!D54   <- as written in B4  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.669765543, C=0.09170458645, D=0.1017199931, E=0.01718350158
    G:J  ='Worm intensity by program'!J54   <- as written in G4  (pattern 3 of 4 in this row)  fmt 0%
        values: G=0.7917588053, H=0.08466382769, I=0.2294967261, J=0.0454677091
    K:L  ='Worm intensity by program'!O54   <- as written in K4  (pattern 4 of 4 in this row)  fmt 0%
        values: K=0.5738291562, L=0.586504933
    F  EMPTY (no value, no formula)
[5] A="Sightsavers"
    B:E  ='Worm intensity by program'!D55   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0%
        values: B=#REF!, C=0, D=0, E=0
    G:K  ='Worm intensity by program'!J55   <- as written in G5  (pattern 2 of 2 in this row)  fmt 0%
        values: G=#REF!, H=0, I=0, J=0, K=
    F  EMPTY (no value, no formula)
[6]
    A  ='Worm intensity by program'!A56   <- as written in A6  (pattern 1 of 4 in this row)  fmt 0.00%
        values: A=END Fund
    B:E  ='Worm intensity by program'!D56   <- as written in B6  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.199468802, C=0.01686563036, D=0.03313280682, E=0.02492794807
    F:J  ='Worm intensity by program'!I56   <- as written in F6  (pattern 3 of 4 in this row)  fmt 0%
        values: F=, G=0.4987102084, H=0.08712877126, I=0.1734753275, J=0.2132344562
    K:L  ='Worm intensity by program'!O56   <- as written in K6  (pattern 4 of 4 in this row)  fmt 0%
        values: K=, L=
[7] A="The figures in rows 3-5 are pulled from the "Worm intensity by program" tab"
[8] A="Possible SCI & Deworm the World Adjustments" | B="SCI" | C="Deworm the World" | D="Sightsavers" | E="END Fund"
[9] A="Adjustments taking the average of ratios — All worm species:" [note]
[10] A="Average eggs per gram relative to Miguel & Kremer"
    B  =average(B3:E3)   <- as written in B10  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.1064303142
    C  =average(B4:E4)   <- as written in C10  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.220093406
    D  =average(B5:E5)   <- as written in D10  (pattern 3 of 4 in this row)  fmt 0%
        values: D=#REF!
    E  =average(B6:E6)   <- as written in E10  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.06859879682
[11] A="Average of prevalences relative to Miguel & Kremer"
    B  =average(G3:J3)   <- as written in B11  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.1548303532
    C  =average(G4:J4)   <- as written in C11  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.287846767
    D  =average(G5:J5)   <- as written in D11  (pattern 3 of 4 in this row)  fmt 0%
        values: D=#REF!
    E  =average(G6:J6)   <- as written in E11  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.2431371908
[13] A="Adjustments taking the average of ratios — Hookworm and Schistosomiasis only:" [note]
[14] A="Average eggs per gram relative to Miguel & Kremer"
    B  =average(D3:E3)   <- as written in B14  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.1057664192
    C  =average(D4:E4)   <- as written in C14  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.05945174734
    D  =average(D5:E5)   <- as written in D14  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0
    E  =average(D6:E6)   <- as written in E14  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.02903037745
[15] A="Average of prevalences relative to Miguel & Kremer"
    B  =average(I3:J3)   <- as written in B15  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.2346213702
    C  =average(I4:J4)   <- as written in C15  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.1374822176
    D  =average(I5:J5)   <- as written in D15  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0
    E  =average(I6:J6)   <- as written in E15  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.1933548918
[17] A="Sum of prevalance rates for each worm type relative to Miguel & Kremer"
[18] A="Sum of prevalance rates for each worm type relative to Miguel & Kremer — All worm species"
    B  =sum('Worm intensity by program'!J16:M16)/sum('Worm intensity by program'!J4:M4)   <- as written in B18  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.1125463143
    C  =sum('Worm intensity by program'!J27:M27)/sum('Worm intensity by program'!J4:M4)   <- as written in C18  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2886832544
    D  =sum('Worm intensity by program'!J32:M32)/sum('Worm intensity by program'!J4:M4)   <- as written in D18  (pattern 3 of 4 in this row)  fmt 0%
        values: D=#REF!
    E  =sum('Worm intensity by program'!J39:M39)/sum('Worm intensity by program'!J4:M4)   <- as written in E18  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.2234013746
[19] A="Sum of prevalance rates for each worm type relative to Miguel & Kremer — Hookworm and schistosomiasis"
    B  =sum('Worm intensity by program'!L16:M16)/sum('Worm intensity by program'!L4:M4)   <- as written in B19  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.1538584196
    C  =sum('Worm intensity by program'!L27:M27)/sum('Worm intensity by program'!L4:M4)   <- as written in C19  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.188601389
    D  =sum('Worm intensity by program'!L32:M32)/sum('Worm intensity by program'!L4:M4)   <- as written in D19  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0
    E  =sum('Worm intensity by program'!L39:M39)/sum('Worm intensity by program'!L4:M4)   <- as written in E19  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.1823106894
[21] A="Normalized intensity relative to Miguel & Kremer"
[22] A="Normalized intensity relative to Miguel & Kremer — All worm species"
    B  =average('Worm intensity by program'!D61:G61)/AVERAGE('Worm intensity by program'!D60:G60)   <- as written in B22  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.09765271301
    C  =average('Worm intensity by program'!D62:G62)/AVERAGE('Worm intensity by program'!D60:G60)   <- as written in C22  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2297526286
    D  =average('Worm intensity by program'!D63:G63)/AVERAGE('Worm intensity by program'!D60:G60)   <- as written in D22  (pattern 3 of 4 in this row)  fmt 0%
        values: D=#REF!
    E  =average('Worm intensity by program'!D64:G64)/AVERAGE('Worm intensity by program'!D60:G60)   <- as written in E22  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.07098803577
[23] A="Normalized intensity relative to Miguel & Kremer — Hookworm and schistosomiasis"
    B  =average('Worm intensity by program'!F61:G61)/average('Worm intensity by program'!F60:G60)   <- as written in B23  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.08923680353
    C  =average('Worm intensity by program'!F62:G62)/AVERAGE('Worm intensity by program'!F60:G60)   <- as written in C23  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.06870359512
    D  =average('Worm intensity by program'!F63:G63)/AVERAGE('Worm intensity by program'!F60:G60)   <- as written in D23  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0
    E  =average('Worm intensity by program'!F64:G64)/AVERAGE('Worm intensity by program'!F60:G60)   <- as written in E23  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.02992833409
```
