# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="CFR by age group,Kaduna (GBD)" | E="CFR by age group,Nigeria (GBD)" | I="CFRs by country (GBD)"
[2] A="Age bracket" | B="CFR (not corrected for treatment)" | C="% of cases in age bracket" | E="Age bracket" | F="CFR (not corrected for treatment)" | G="% of cases in age bracket" | I="Country" | J="u5 CFR" | K="all ages CFR" | L="Share of pop receiving effective treatment (from MAP) website, in percent" | M="Treatment efficacy" | N="u5 untreated CFR, incl indirect deaths" | O="all ages untreated CFR, incl. indirect deaths"
[3] A="5 to 9" | E="5 to 9" | I="Sub-Saharan Africa"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A3, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A3, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B3; the stored result is all the export keeps  (pattern 1 of 8 in this row)  fmt 0.00%
        values: B=0.0007718427976
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A3, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C3; the stored result is all the export keeps  (pattern 2 of 8 in this row)  fmt 0%
        values: C=0.175629068
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A3, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A3, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F3; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0.00%
        values: F=0.0007648658851
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A3, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G3; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: G=0.1724540214
    J  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I3)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I3)   <- Google-only formula recovered from the export wrapper, as in J3; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0.00%
        values: J=0.004440743812
    K  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I3)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I3)   <- Google-only formula recovered from the export wrapper, as in K3; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0.00%
        values: K=0.003069896151
    L  =average(L4:L10)   <- as written in L3  (pattern 7 of 8 in this row)  fmt 0
        values: L=49.80285714
    M  entered values: M=0.7  fmt 0%
    N:O  =J3/(1-$L3/100*$M3)*(1+0.75)   <- as written in N3  (pattern 8 of 8 in this row)  fmt 0.00%
        values: N=0.01193051931, O=0.008247594745
    D,H  EMPTY (no value, no formula)
[4] A="10 to 14" | E="10 to 14" | I="Democratic Republic of the Congo"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A4, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A4, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B4; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt 0.00%
        values: B=0.0004026485398
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A4, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C4; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.1301841494
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A4, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A4, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F4; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0.00%
        values: F=0.0004046800844
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A4, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G4; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: G=0.1361754431
    J  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I4)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I4)   <- Google-only formula recovered from the export wrapper, as in J4; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0.00%
        values: J=0.004238347524
    K  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I4)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I4)   <- Google-only formula recovered from the export wrapper, as in K4; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt 0.00%
        values: K=0.002333813625
    L  entered values: L=43.12  fmt 0
    M  entered values: M=0.7  fmt 0%
    N:O  =J4/(1-$L4/100*$M4)*(1+0.75)   <- as written in N4  (pattern 7 of 7 in this row)  fmt 0.00%
        values: N=0.01062379421, O=0.005849910972
    D,H  EMPTY (no value, no formula)
[5] A="15 to 19" | E="15 to 19" | I="Mozambique"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A5, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A5, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B5; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt 0.00%
        values: B=0.0009246998329
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A5, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C5; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.07329264462
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A5, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A5, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F5; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0.00%
        values: F=0.0009583229245
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A5, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G5; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: G=0.08727663199
    J  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I5)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I5)   <- Google-only formula recovered from the export wrapper, as in J5; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0.00%
        values: J=0.002516245658
    K  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I5)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I5)   <- Google-only formula recovered from the export wrapper, as in K5; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt 0.00%
        values: K=0.002759226908
    L  entered values: L=54.24  fmt 0
    M  entered values: M=0.72  fmt 0%
    N:O  =J5/(1-$L5/100*$M5)*(1+0.75)   <- as written in N5  (pattern 7 of 7 in this row)  fmt 0.00%
        values: N=0.007224991305, O=0.007922672558
    D,H  EMPTY (no value, no formula)
[6] A="20 to 24" | E="20 to 24" | I="Uganda"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A6, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A6, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B6; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt 0.00%
        values: B=0.001287287108
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A6, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C6; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.04958389539
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A6, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A6, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F6; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0.00%
        values: F=0.001399147361
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A6, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G6; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: G=0.05941874916
    J  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I6)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I6)   <- Google-only formula recovered from the export wrapper, as in J6; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0.00%
        values: J=0.007689195256
    K  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I6)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I6)   <- Google-only formula recovered from the export wrapper, as in K6; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt 0.00%
        values: K=0.004422187782
    L  entered values: L=71.66  fmt 0
    M  entered values: M=0.75  fmt 0%
    N:O  =J6/(1-$L6/100*$M6)*(1+0.75)   <- as written in N6  (pattern 7 of 7 in this row)  fmt 0.00%
        values: N=0.02909110734, O=0.01673079368
    D,H  EMPTY (no value, no formula)
[7] A="25 to 29" | E="25 to 29" | I="Burkina Faso"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A7, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A7, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B7; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt 0.00%
        values: B=0.00172039677
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A7, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C7; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.03295238179
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A7, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A7, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F7; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0.00%
        values: F=0.001831297996
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A7, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G7; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: G=0.04059904133
    J  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I7)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I7)   <- Google-only formula recovered from the export wrapper, as in J7; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0.00%
        values: J=0.005144217196
    K  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I7)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I7)   <- Google-only formula recovered from the export wrapper, as in K7; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt 0.00%
        values: K=0.004190348424
    L  entered values: L=61.9  fmt 0
    M  entered values: M=0.75  fmt 0%
    N:O  =J7/(1-$L7/100*$M7)*(1+0.75)   <- as written in N7  (pattern 7 of 7 in this row)  fmt 0.00%
        values: N=0.01680332262, O=0.01368755901
    D,H  EMPTY (no value, no formula)
[8] A="30 to 34" | E="30 to 34" | I="Chad"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A8, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A8, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B8; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt 0.00%
        values: B=0.002350682938
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A8, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C8; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.02181802079
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A8, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A8, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F8; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0.00%
        values: F=0.002510364027
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A8, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G8; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: G=0.02739142344
    J  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I8)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I8)   <- Google-only formula recovered from the export wrapper, as in J8; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0.00%
        values: J=0.00345792555
    K  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I8)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I8)   <- Google-only formula recovered from the export wrapper, as in K8; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt 0.00%
        values: K=0.002434937457
    L  entered values: L=24.75  fmt 0
    M  entered values: M=0.7  fmt 0%
    N:O  =J8/(1-$L8/100*$M8)*(1+0.75)   <- as written in N8  (pattern 7 of 7 in this row)  fmt 0.00%
        values: N=0.007319467448, O=0.005154085939
    D,H  EMPTY (no value, no formula)
[9] A="35 to 39" | E="35 to 39" | I="Nigeria"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A9, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A9, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B9; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt 0.00%
        values: B=0.003783588638
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A9, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C9; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.01477182996
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A9, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A9, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F9; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0.00%
        values: F=0.003875448384
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A9, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G9; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: G=0.01884855375
    J  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I9)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I9)   <- Google-only formula recovered from the export wrapper, as in J9; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0.00%
        values: J=0.004166743948
    K  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I9)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I9)   <- Google-only formula recovered from the export wrapper, as in K9; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt 0.00%
        values: K=0.003189896612
    L  entered values: L=47.56  fmt 0
    M  entered values: M=0.75  fmt 0%
    N:O  =J9/(1-$L9/100*$M9)*(1+0.75)   <- as written in N9  (pattern 7 of 7 in this row)  fmt 0.00%
        values: N=0.01133499442, O=0.008677629521
    D,H  EMPTY (no value, no formula)
[10] A="40 to 44" | E="40 to 44" | I="Togo"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A10, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A10, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B10; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt 0.00%
        values: B=0.006315404106
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A10, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C10; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.01000569253
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A10, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A10, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F10; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0.00%
        values: F=0.006298286504
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A10, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G10; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: G=0.01283936794
    J  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I10)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="Under 5", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I10)   <- Google-only formula recovered from the export wrapper, as in J10; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0.00%
        values: J=0.003071841567
    K  =FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Deaths", 'Additional GBD data'!D:D=I10)/FILTER('Additional GBD data'!I:I, 'Additional GBD data'!C:C="All ages", 'Additional GBD data'!E:E="Incidence", 'Additional GBD data'!D:D=I10)   <- Google-only formula recovered from the export wrapper, as in K10; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt 0.00%
        values: K=0.002915319447
    L  entered values: L=45.39  fmt 0
    M  entered values: M=0.75  fmt 0%
    N:O  =J10/(1-$L10/100*$M10)*(1+0.75)   <- as written in N10  (pattern 7 of 7 in this row)  fmt 0.00%
        values: N=0.008150282747, O=0.007734994553
    D,H  EMPTY (no value, no formula)
[11] A="45 to 49" | E="45 to 49" | I="Mean (excl. SSA)"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A11, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A11, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.00%
        values: B=0.01125726971
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A11, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C11; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.006663525546
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A11, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A11, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F11; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0.00%
        values: F=0.0109008416
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A11, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G11; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0%
        values: G=0.008633077744
    J:K,N:O  =AVERAGE(J4:J10)   <- as written in J11  (pattern 5 of 5 in this row)  fmt 0.00%
        values: J=0.004326359529, K=0.003177961465, N=0.01293542287, O=0.009393949463
    D,H,L:M  EMPTY (no value, no formula)
[12] A="50 to 54" | E="50 to 54" | I="stdev(excl. SSA)"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A12, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A12, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B12; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.00%
        values: B=0.02059202059
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A12, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C12; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.004198348697
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A12, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A12, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F12; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0.00%
        values: F=0.01883855446
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A12, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G12; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0%
        values: G=0.005577424319
    J:K,N:O  =STDEV(J4:J11)   <- as written in J12  (pattern 5 of 5 in this row)  fmt 0.00%
        values: J=0.001586338266, K=0.0007636527483, N=0.007279298802, O=0.003932119004
    D,H,L:M  EMPTY (no value, no formula)
[13] A="55 to 59" | E="55 to 59"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A13, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A13, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B13; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.03988849045
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A13, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C13; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.002366075655
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A13, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A13, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F13; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.03553079607
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A13, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G13; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.003282829122
    D  EMPTY (no value, no formula)
[14] A="60 to 64" | E="60 to 64" | I="Kaduna"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A14, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A14, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  (pattern 1 of 8 in this row)  fmt 0.00%
        values: B=0.08408693779
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A14, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C14; the stored result is all the export keeps  (pattern 2 of 8 in this row)  fmt 0%
        values: C=0.001179400302
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A14, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A14, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F14; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0.00%
        values: F=0.07039109731
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A14, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G14; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: G=0.001774888701
    J  =B20   <- as written in J14  (pattern 5 of 8 in this row)  fmt 0.00%
        values: J=0.003734970864
    K  =AVERAGE.WEIGHTED(B20:B22,C20:C22)   <- Google-only formula recovered from the export wrapper, as in K14; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0.00%
        values: K=0.002945006461
    L:M  =L9   <- as written in L14  (pattern 7 of 8 in this row)  fmt 0
        values: L=47.56, M=0.75
    N:O  =J14/(1-$L14/100*$M14)*(1+0.75)   <- as written in N14  (pattern 8 of 8 in this row)  fmt 0.00%
        values: N=0.01016042128, O=0.008011443039
    D,H  EMPTY (no value, no formula)
[15] A="65 to 69" | E="65 to 69"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A15, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A15, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B15; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.1614896862
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A15, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C15; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.0005363573842
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A15, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A15, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F15; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.1286873113
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A15, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G15; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.0008581041433
    D  EMPTY (no value, no formula)
[16] A="70 to 74" | E="70 to 74"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A16, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A16, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B16; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.4111606906
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A16, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C16; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.0002516970831
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A16, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A16, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F16; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.3204435405
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A16, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G16; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.0004032713761
    D  EMPTY (no value, no formula)
[17] A="75 to 79" | E="75 to 79"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A17, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A17, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B17; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.4980680071
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A17, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C17; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.0001017634881
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A17, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A17, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.3589509091
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A17, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G17; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.0001708075868
    D  EMPTY (no value, no formula)
[18] A="80 to 84" | E="80 to 84"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A18, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A18, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B18; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.5073046164
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A18, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C18; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: C=3.30097469e-05
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A18, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A18, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F18; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.4045016646
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A18, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G18; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0%
        values: G=5.822902307e-05
    D  EMPTY (no value, no formula)
[19] A="85 and above" | E="85 and above"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A19, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A19, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B19; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.627491651
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A19, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C19; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: C=1.019029761e-05
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A19, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A19, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F19; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.3927272047
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A19, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G19; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0%
        values: G=1.575052095e-05
    D  EMPTY (no value, no formula)
[20] A="Under 5" | E="Under 5"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A20, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A20, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")   <- Google-only formula recovered from the export wrapper, as in B20; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.003734970864
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A20, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Kaduna")   <- Google-only formula recovered from the export wrapper, as in C20; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.4764219494
    F  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A20, 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria")/FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A20, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")   <- Google-only formula recovered from the export wrapper, as in F20; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0.00%
        values: F=0.00416674549
    G  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C=A20, 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria")/SUMIFS('GBD 2021'!I:I, 'GBD 2021'!E:E,"Incidence", 'GBD 2021'!D:D,"Nigeria")   <- Google-only formula recovered from the export wrapper, as in G20; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.4242223854
    D  EMPTY (no value, no formula)
[21] A="5 to 14" | E="5 to 14"
    B,F  =AVERAGE.WEIGHTED(B3:B4,C3:C4)   <- Google-only formula recovered from the export wrapper, as in B21; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0006146774507, F=0.0006059424295
    C,G  =sum(C3:C4)   <- as written in C21  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3058132174, G=0.3086294645
    D  EMPTY (no value, no formula)
[22] A="15 and above" | E="15 and above"
    B,F  =sumproduct(B5:B19,C5:C19)/SUM(C5:C19)   <- as written in B22  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.004489282579, F=0.004623872038
    C,G  =1-sum(C20:C21)   <- as written in C22  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2177648333, G=0.2671481501
    D  EMPTY (no value, no formula)
[23] A="over 5" | E="over 5"
    B,F  =AVERAGE.WEIGHTED(B21:B22,C21:C22)   <- Google-only formula recovered from the export wrapper, as in B23; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.002226190269, F=0.002470173402
    C,G  =1-C20   <- as written in C23  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.5235780506, G=0.5757776146
    D  EMPTY (no value, no formula)
[27] A="CFR by country, WHO"
[28] A="COUNTRY" | B="INCIDENCE" | C="MORTALITY RATE" | D="POP ESTIMATE" | E="CFR (with current treatment levels)"
[29] A="Benin"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A29)/1000   <- Google-only formula recovered from the export wrapper, as in B29; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.383
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A29)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A29)   <- Google-only formula recovered from the export wrapper, as in C29; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0008315550773
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A29)   <- Google-only formula recovered from the export wrapper, as in D29; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=13413423
    E  =C29/B29   <- as written in E29  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002171162082
[30] A="Burkina Faso"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A30)/1000   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.354
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A30)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A30)   <- Google-only formula recovered from the export wrapper, as in C30; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0008627317654
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A30)   <- Google-only formula recovered from the export wrapper, as in D30; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=21995249
    E  =C30/B30   <- as written in E30  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002437095382
[31] A="Burundi"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A31)/1000   <- Google-only formula recovered from the export wrapper, as in B31; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.261
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A31)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A31)   <- Google-only formula recovered from the export wrapper, as in C31; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0004594505397
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A31)   <- Google-only formula recovered from the export wrapper, as in D31; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=12965487
    E  =C31/B31   <- as written in E31  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.001760346896
[32] A="Cameroon"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A32)/1000   <- Google-only formula recovered from the export wrapper, as in B32; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.231
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A32)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A32)   <- Google-only formula recovered from the export wrapper, as in C32; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0005141596575
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A32)   <- Google-only formula recovered from the export wrapper, as in D32; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=26915764
    E  =C32/B32   <- as written in E32  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002225799383
[33] A="Central African Republic"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A33)/1000   <- Google-only formula recovered from the export wrapper, as in B33; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.311
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A33)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A33)   <- Google-only formula recovered from the export wrapper, as in C33; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.001007609003
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A33)   <- Google-only formula recovered from the export wrapper, as in D33; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=5112102
    E  =C33/B33   <- as written in E33  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.003239900332
[34] A="Chad"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A34)/1000   <- Google-only formula recovered from the export wrapper, as in B34; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.207
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A34)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A34)   <- Google-only formula recovered from the export wrapper, as in C34; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0006587289381
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A34)   <- Google-only formula recovered from the export wrapper, as in D34; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=17828274
    E  =C34/B34   <- as written in E34  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.003182265401
[35] A="Congo"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A35)/1000   <- Google-only formula recovered from the export wrapper, as in B35; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.212
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A35)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A35)   <- Google-only formula recovered from the export wrapper, as in C35; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0003891594732
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A35)   <- Google-only formula recovered from the export wrapper, as in D35; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=5892186
    E  =C35/B35   <- as written in E35  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.001835657893
[36] A="Cote d'Ivoire"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A36)/1000   <- Google-only formula recovered from the export wrapper, as in B36; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.261
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A36)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A36)   <- Google-only formula recovered from the export wrapper, as in C36; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0005029059808
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A36)   <- Google-only formula recovered from the export wrapper, as in D36; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=29639735
    E  =C36/B36   <- as written in E36  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.001926842838
[37] A="Democratic Republic of Congo"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A37)/1000   <- Google-only formula recovered from the export wrapper, as in B37; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.31
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A37)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A37)   <- Google-only formula recovered from the export wrapper, as in C37; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0007952380243
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A37)   <- Google-only formula recovered from the export wrapper, as in D37; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=99148931
    E  =C37/B37   <- as written in E37  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002565283949
[38] A="Djibouti"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A38)/1000   <- Google-only formula recovered from the export wrapper, as in B38; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.048
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A38)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A38)   <- Google-only formula recovered from the export wrapper, as in C38; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.000104347733
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A38)   <- Google-only formula recovered from the export wrapper, as in D38; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=1121251
    E  =C38/B38   <- as written in E38  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002173911105
[39] A="Equatorial Guinea"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A39)/1000   <- Google-only formula recovered from the export wrapper, as in B39; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.232
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A39)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A39)   <- Google-only formula recovered from the export wrapper, as in C39; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0004463280562
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A39)   <- Google-only formula recovered from the export wrapper, as in D39; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=1758796
    E  =C39/B39   <- as written in E39  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.001923827829
[40] A="Eritrea"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A40)/1000   <- Google-only formula recovered from the export wrapper, as in B40; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.038
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A40)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A40)   <- Google-only formula recovered from the export wrapper, as in C40; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=6.298161534e-05
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A40)   <- Google-only formula recovered from the export wrapper, as in D40; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=3350184
    E  =C40/B40   <- as written in E40  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.00165741093
[41] A="Ethiopia"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A41)/1000   <- Google-only formula recovered from the export wrapper, as in B41; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.061
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A41)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A41)   <- Google-only formula recovered from the export wrapper, as in C41; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=6.583504853e-05
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A41)   <- Google-only formula recovered from the export wrapper, as in D41; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=122138590
    E  =C41/B41   <- as written in E41  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.001079263091
[42] A="Gabon"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A42)/1000   <- Google-only formula recovered from the export wrapper, as in B42; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.231
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A42)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A42)   <- Google-only formula recovered from the export wrapper, as in C42; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.000161566658
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A42)   <- Google-only formula recovered from the export wrapper, as in D42; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=2376728
    E  =C42/B42   <- as written in E42  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.000699422762
[43] A="Gambia"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A43)/1000   <- Google-only formula recovered from the export wrapper, as in B43; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.093
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A43)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A43)   <- Google-only formula recovered from the export wrapper, as in C43; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0002387409385
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A43)   <- Google-only formula recovered from the export wrapper, as in D43; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=2576014
    E  =C43/B43   <- as written in E43  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002567106866
[44] A="Ghana"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A44)/1000   <- Google-only formula recovered from the export wrapper, as in B44; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.159
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A44)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A44)   <- Google-only formula recovered from the export wrapper, as in C44; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0003861474989
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A44)   <- Google-only formula recovered from the export wrapper, as in D44; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=32518662
    E  =C44/B44   <- as written in E44  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002428600622
[45] A="Guinea"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A45)/1000   <- Google-only formula recovered from the export wrapper, as in B45; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.315
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A45)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A45)   <- Google-only formula recovered from the export wrapper, as in C45; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0006884496543
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A45)   <- Google-only formula recovered from the export wrapper, as in D45; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=13710516
    E  =C45/B45   <- as written in E45  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002185554458
[46] A="Guinea-Bissau"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A46)/1000   <- Google-only formula recovered from the export wrapper, as in B46; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.107
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A46)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A46)   <- Google-only formula recovered from the export wrapper, as in C46; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0004997955161
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A46)   <- Google-only formula recovered from the export wrapper, as in D46; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=2058842
    E  =C46/B46   <- as written in E46  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.004670986132
[47] A="Kenya"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A47)/1000   <- Google-only formula recovered from the export wrapper, as in B47; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.063
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A47)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A47)   <- Google-only formula recovered from the export wrapper, as in C47; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0002256893734
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A47)   <- Google-only formula recovered from the export wrapper, as in D47; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=53219165
    E  =C47/B47   <- as written in E47  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.003582371006
[48] A="Liberia"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A48)/1000   <- Google-only formula recovered from the export wrapper, as in B48; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.349
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A48)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A48)   <- Google-only formula recovered from the export wrapper, as in C48; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0006803153104
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A48)   <- Google-only formula recovered from the export wrapper, as in D48; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=5259326
    E  =C48/B48   <- as written in E48  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.001949327537
[49] A="Madagascar"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A49)/1000   <- Google-only formula recovered from the export wrapper, as in B49; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.12
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A49)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A49)   <- Google-only formula recovered from the export wrapper, as in C49; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0004233930539
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A49)   <- Google-only formula recovered from the export wrapper, as in D49; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=29691087
    E  =C49/B49   <- as written in E49  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.00352827545
[50] A="Malawi"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A50)/1000   <- Google-only formula recovered from the export wrapper, as in B50; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.219
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A50)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A50)   <- Google-only formula recovered from the export wrapper, as in C50; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0003687286389
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A50)   <- Google-only formula recovered from the export wrapper, as in D50; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=20047263
    E  =C50/B50   <- as written in E50  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.001683692415
[51] A="Mali"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A51)/1000   <- Google-only formula recovered from the export wrapper, as in B51; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.354
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A51)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A51)   <- Google-only formula recovered from the export wrapper, as in C51; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0008903176692
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A51)   <- Google-only formula recovered from the export wrapper, as in D51; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=22388638
    E  =C51/B51   <- as written in E51  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002515021664
[52] A="Mozambique"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A52)/1000   <- Google-only formula recovered from the export wrapper, as in B52; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.317
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A52)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A52)   <- Google-only formula recovered from the export wrapper, as in C52; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0007030132052
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A52)   <- Google-only formula recovered from the export wrapper, as in D52; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=31707797
    E  =C52/B52   <- as written in E52  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002217707272
[53] A="Niger"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A53)/1000   <- Google-only formula recovered from the export wrapper, as in B53; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.295
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A53)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A53)   <- Google-only formula recovered from the export wrapper, as in C53; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.001020196437
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A53)   <- Google-only formula recovered from the export wrapper, as in D53; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=24502144
    E  =C53/B53   <- as written in E53  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.003458293006
[54] A="Nigeria"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A54)/1000   <- Google-only formula recovered from the export wrapper, as in B54; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.305
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A54)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A54)   <- Google-only formula recovered from the export wrapper, as in C54; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.00088551976
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A54)   <- Google-only formula recovered from the export wrapper, as in D54; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=218529285
    E  =C54/B54   <- as written in E54  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002903343475
[55] A="Rwanda"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A55)/1000   <- Google-only formula recovered from the export wrapper, as in B55; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.085
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A55)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A55)   <- Google-only formula recovered from the export wrapper, as in C55; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0002439488262
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A55)   <- Google-only formula recovered from the export wrapper, as in D55; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=13355260
    E  =C55/B55   <- as written in E55  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.00286998619
[56] A="Senegal"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A56)/1000   <- Google-only formula recovered from the export wrapper, as in B56; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.048
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A56)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A56)   <- Google-only formula recovered from the export wrapper, as in C56; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0002540522643
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A56)   <- Google-only formula recovered from the export wrapper, as in D56; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=17220866
    E  =C56/B56   <- as written in E56  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.005292755506
[57] A="Sierra Leone"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A57)/1000   <- Google-only formula recovered from the export wrapper, as in B57; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.308
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A57)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A57)   <- Google-only formula recovered from the export wrapper, as in C57; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.001027104109
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A57)   <- Google-only formula recovered from the export wrapper, as in D57; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=8094603
    E  =C57/B57   <- as written in E57  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.0033347536
[58] A="Somalia"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A58)/1000   <- Google-only formula recovered from the export wrapper, as in B58; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.059
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A58)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A58)   <- Google-only formula recovered from the export wrapper, as in C58; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0001450950659
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A58)   <- Google-only formula recovered from the export wrapper, as in D58; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=17271435
    E  =C58/B58   <- as written in E58  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002459238406
[59] A="South Sudan"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A59)/1000   <- Google-only formula recovered from the export wrapper, as in B59; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.255
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A59)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A59)   <- Google-only formula recovered from the export wrapper, as in C59; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0006758829964
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A59)   <- Google-only formula recovered from the export wrapper, as in D59; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=10865786
    E  =C59/B59   <- as written in E59  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002650521555
[60] A="Sudan"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A60)/1000   <- Google-only formula recovered from the export wrapper, as in B60; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.072
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A60)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A60)   <- Google-only formula recovered from the export wrapper, as in C60; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0001619408705
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A60)   <- Google-only formula recovered from the export wrapper, as in D60; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=48066927
    E  =C60/B60   <- as written in E60  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002249178757
[61] A="Tanzania"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A61)/1000   <- Google-only formula recovered from the export wrapper, as in B61; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.122
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A61)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A61)   <- Google-only formula recovered from the export wrapper, as in C61; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0004104222584
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A61)   <- Google-only formula recovered from the export wrapper, as in D61; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=62830413
    E  =C61/B61   <- as written in E61  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.003364116872
[62] A="Togo"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A62)/1000   <- Google-only formula recovered from the export wrapper, as in B62; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.231
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A62)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A62)   <- Google-only formula recovered from the export wrapper, as in C62; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0004184320029
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A62)   <- Google-only formula recovered from the export wrapper, as in D62; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=8878384
    E  =C62/B62   <- as written in E62  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.001811393952
[63] A="Uganda"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A63)/1000   <- Google-only formula recovered from the export wrapper, as in B63; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.268
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A63)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A63)   <- Google-only formula recovered from the export wrapper, as in C63; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0004282857948
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A63)   <- Google-only formula recovered from the export wrapper, as in D63; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=45910932
    E  =C63/B63   <- as written in E63  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.001598081324
[64] A="Zambia"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A64)/1000   <- Google-only formula recovered from the export wrapper, as in B64; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.18
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A64)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A64)   <- Google-only formula recovered from the export wrapper, as in C64; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.0004492029784
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A64)   <- Google-only formula recovered from the export wrapper, as in D64; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=19603610
    E  =C64/B64   <- as written in E64  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.002495572102
[65] A="Zimbabwe"
    B  =filter('WHO Malaria Incidence'!C:C,'WHO Malaria Incidence'!A:A = A65)/1000   <- Google-only formula recovered from the export wrapper, as in B65; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.028
    C  =filter('WHO Malaria Deaths'!C:C,'WHO Malaria Deaths'!A:A=A65)/filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A65)   <- Google-only formula recovered from the export wrapper, as in C65; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=5.545279486e-05
    D  =filter('WHO Malaria Deaths'!D:D,'WHO Malaria Deaths'!A:A=A65)   <- Google-only formula recovered from the export wrapper, as in D65; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=15797220
    E  =C65/B65   <- as written in E65  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.001980456959
[66] A="Population-weighted average"
    B  =AVERAGE.WEIGHTED(B29:B65,D29:D65)   <- Google-only formula recovered from the export wrapper, as in B66; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.2103031646
    C  =AVERAGE.WEIGHTED(C29:C65,D29:D65)   <- Google-only formula recovered from the export wrapper, as in C66; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.0005375795484
    E  =C66/B66   <- as written in E66  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.002556212359
    D  EMPTY (no value, no formula)
```
