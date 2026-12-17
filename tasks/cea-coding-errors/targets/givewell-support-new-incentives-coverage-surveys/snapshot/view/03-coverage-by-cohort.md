# Coverage by cohort

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="New Incentives, Baseline coverage results, August 2024" | D="Weighted coverage (qualified)" | J="Weighted coverage (planned)" | P="Difference between planned and qualified" | Q="Final coverage estimate" | W="Cohort contribution to state-level coverage"
[2] A="Cohort" | B="State" | C="LGAs" | D="BCG" | E="PENTA 1" | F="PENTA 2" | G="PENTA 3" | H="Measles" | I="BCG scar rate" | J="BCG" | K="PENTA 1" | L="PENTA 2" | M="PENTA 3" | N="Measles" | O="BCG scar rate" | Q="BCG" | R="PENTA 1" | S="PENTA 2" | T="PENTA 3" | U="Measles" | V="BCG scar rate" | W="Number of LGAs in cohort" | X="Total population in cohort" [note] | Y="Total population in state" | Z="State-level weight"
[3] B="Jigawa" | C="Miga, Malam Madori, Ringim & Kafin Hausa"
    A,W:X  entered values: A=1, W=4, X=1149628.559  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A3&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D3; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.514126278
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A3&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E3; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.450517478
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A3&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F3; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.420817876
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A3&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G3; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.306095763
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A3&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H3; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.284157537
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A3&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I3; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.404000774
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A3&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J3; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.542215709
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A3&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K3; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.47950543
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A3&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L3; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.441415593
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A3&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M3; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.32474531
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A3&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N3; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.316276601
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A3&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O3; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.421222699
    P  =AVERAGE(ABS(J3-D3),ABS(K3-E3),ABS(L3-F3),ABS(M3-G3),ABS(N3-H3))   <- as written in P3  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0256887422
    Q:V  =D3   <- as written in Q3  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.514126278, R=0.450517478, S=0.420817876, T=0.306095763, U=0.284157537, V=0.404000774
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B3)   <- as written in Y3  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4866714.989
    Z  =X3/Y3   <- as written in Z3  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.2362227009
[4] B="Katsina" | C="Charanchi, Ingawa, Kaita, Kusada, Mai'Adua & Sandamu"
    A,W:X  entered values: A=2, W=6, X=1341222.111  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A4&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D4; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.476291889
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A4&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E4; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.409722183
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A4&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F4; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.391230238
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A4&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G4; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.300251775
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A4&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H4; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.266691117
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A4&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I4; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.354776926
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A4&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J4; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.487484448
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A4&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K4; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.407742884
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A4&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L4; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.383032495
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A4&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M4; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.295103903
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A4&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N4; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.213053926
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A4&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O4; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.336980113
    P  =AVERAGE(ABS(J4-D4),ABS(K4-E4),ABS(L4-F4),ABS(M4-G4),ABS(N4-H4))   <- as written in P4  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0160309328
    Q:V  =D4   <- as written in Q4  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.476291889, R=0.409722183, S=0.391230238, T=0.300251775, U=0.266691117, V=0.354776926
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B4)   <- as written in Y4  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=2838270.399
    Z  =X4/Y4   <- as written in Z4  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.4725490958
[5] B="Jigawa" | C="Guri, Gwaram, Kazaure & Garki"
    A,W:X  entered values: A=3, W=4, X=955089.3014  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A5&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D5; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.477747413
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A5&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E5; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.466949114
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A5&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F5; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.428902109
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A5&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G5; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.347281887
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A5&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H5; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.297870215
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A5&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I5; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.344854142
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A5&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J5; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.538800327
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A5&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K5; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.488887355
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A5&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L5; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.476400275
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A5&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M5; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.415747404
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A5&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N5; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.371971801
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A5&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O5; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.39495243
    P  =AVERAGE(ABS(J5-D5),ABS(K5-E5),ABS(L5-F5),ABS(M5-G5),ABS(N5-H5))   <- as written in P5  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0546112848
    Q:V  =AVERAGE(D5,J5)   <- as written in Q5  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.50827387, R=0.4779182345, S=0.452651192, T=0.3815146455, U=0.334921008, V=0.369903286
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B5)   <- as written in Y5  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4866714.989
    Z  =X5/Y5   <- as written in Z5  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.1962492777
[6] B="Sokoto" | C="Kware, Sokoto North, Sokoto South & Wamakko"
    A,W:X  entered values: A=4, W=4, X=1943201.371  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A6&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D6; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.46922355
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A6&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E6; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.371843254
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A6&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F6; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.361849444
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A6&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G6; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.254576454
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A6&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H6; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.23507552
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A6&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I6; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.483022045
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A6&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J6; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.54185667
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A6&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K6; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.437593497
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A6&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L6; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.425909606
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A6&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M6; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.305188452
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A6&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N6; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.340043756
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A6&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O6; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.522559561
    P  =AVERAGE(ABS(J6-D6),ABS(K6-E6),ABS(L6-F6),ABS(M6-G6),ABS(N6-H6))   <- as written in P6  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0716047518
    Q:V  =AVERAGE(D6,J6)   <- as written in Q6  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.50554011, R=0.4047183755, S=0.393879525, T=0.279882453, U=0.287559638, V=0.502790803
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B6)   <- as written in Y6  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4454471.718
    Z  =X6/Y6   <- as written in Z6  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.4362361004
[7] B="Katsina" | C="Danja, Funtua, Kankia, Katsina, Mani & Musawa"
    A,W:X  entered values: A=5, W=6, X=1497048.289  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A7&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D7; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.37645237
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A7&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E7; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.375393684
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A7&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F7; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.358506206
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A7&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G7; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.292729232
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A7&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H7; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.259563357
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A7&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I7; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.339787625
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A7&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J7; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.406412798
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A7&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K7; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.409624512
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A7&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L7; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.387969065
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A7&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M7; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.331247899
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A7&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N7; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.291539669
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A7&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O7; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.351446865
    P  =AVERAGE(ABS(J7-D7),ABS(K7-E7),ABS(L7-F7),ABS(M7-G7),ABS(N7-H7))   <- as written in P7  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0328298188
    Q:V  =D7   <- as written in Q7  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.37645237, R=0.375393684, S=0.358506206, T=0.292729232, U=0.259563357, V=0.339787625
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B7)   <- as written in Y7  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=2838270.399
    Z  =X7/Y7   <- as written in Z7  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.5274509042
[8] B="Sokoto" | C="Bodinga, Dange Shuni, Shagari, Silame & Tambuwal"
    A,W:X  entered values: A=6, W=5, X=1418158.692  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A8&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D8; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.214021317
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A8&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E8; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.137574398
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A8&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F8; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.125610376
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A8&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G8; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.087618811
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A8&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H8; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.140494088
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A8&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I8; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.213775551
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A8&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J8; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.207869277
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A8&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K8; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.127373136
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A8&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L8; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.117724107
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A8&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M8; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.082580712
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A8&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N8; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.159044415
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A8&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O8; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.190712782
    P  =AVERAGE(ABS(J8-D8),ABS(K8-E8),ABS(L8-F8),ABS(M8-G8),ABS(N8-H8))   <- as written in P8  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0095655994
    Q:V  =D8   <- as written in Q8  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.214021317, R=0.137574398, S=0.125610376, T=0.087618811, U=0.140494088, V=0.213775551
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B8)   <- as written in Y8  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4454471.718
    Z  =X8/Y8   <- as written in Z8  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.3183674253
[9] B="Zamfara" | C="Gusau"
    A,W:X  entered values: A=6, W=1, X=1418158.692  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A9&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D9; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.214021317
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A9&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E9; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.137574398
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A9&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F9; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.125610376
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A9&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G9; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.087618811
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A9&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H9; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.140494088
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A9&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I9; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.213775551
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A9&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J9; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.207869277
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A9&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K9; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.127373136
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A9&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L9; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.117724107
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A9&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M9; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.082580712
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A9&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N9; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.159044415
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A9&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O9; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.190712782
    P  =AVERAGE(ABS(J9-D9),ABS(K9-E9),ABS(L9-F9),ABS(M9-G9),ABS(N9-H9))   <- as written in P9  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0095655994
    Q:V  =D9   <- as written in Q9  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.214021317, R=0.137574398, S=0.125610376, T=0.087618811, U=0.140494088, V=0.213775551
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B9)   <- as written in Y9  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=1418158.692
    Z  =X9/Y9   <- as written in Z9  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=1
[10] B="Jigawa" | C="Gumel, Kiri Kasama, Dutse, Auyo, Biriniwa, Maigatari, Kiyawa & Jahun"
    A,W:X  entered values: A=7, W=7, X=1888111.207  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A10&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D10; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.674473286
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A10&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E10; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.639348998
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A10&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F10; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.553213707
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A10&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G10; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.422900637
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A10&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H10; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.438924895
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A10&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I10; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.506764835
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A10&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J10; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.661527145
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A10&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K10; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.636274562
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A10&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L10; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.552468605
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A10&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M10; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.435298769
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A10&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N10; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.438501057
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A10&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O10; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.517025597
    P  =AVERAGE(ABS(J10-D10),ABS(K10-E10),ABS(L10-F10),ABS(M10-G10),ABS(N10-H10))   <- as written in P10  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0059175298
    Q:V  =D10   <- as written in Q10  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.674473286, R=0.639348998, S=0.553213707, T=0.422900637, U=0.438924895, V=0.506764835
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B10)   <- as written in Y10  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4866714.989
    Z  =X10/Y10   <- as written in Z10  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.387964204
[11] B="Bauchi" | C="Darazo, Katagum, Misau, Ningi, Shira & Zaki"
    A,W:X  entered values: A=8, W=6, X=2434220.298  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A11&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D11; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.406514883
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A11&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E11; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.316673933
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A11&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F11; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.272118923
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A11&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G11; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.202906114
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A11&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H11; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.201260467
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A11&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I11; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.325189007
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A11&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J11; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.415837566
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A11&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K11; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.32412247
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A11&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L11; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.279489619
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A11&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M11; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.208315409
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A11&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N11; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.20400341
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A11&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O11; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.33190258
    P  =AVERAGE(ABS(J11-D11),ABS(K11-E11),ABS(L11-F11),ABS(M11-G11),ABS(N11-H11))   <- as written in P11  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0064588308
    Q:V  =D11   <- as written in Q11  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.406514883, R=0.316673933, S=0.272118923, T=0.202906114, U=0.201260467, V=0.325189007
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B11)   <- as written in Y11  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=6948998.564
    Z  =X11/Y11   <- as written in Z11  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.3502979999
[12] B="Sokoto" | C="Binji, Gwadabawa, Illela, Wurno & Yabo"
    A,W:X  entered values: A=9, W=5, X=1093111.655  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A12&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D12; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.248055748
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A12&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E12; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.207119081
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A12&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F12; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.195650102
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A12&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G12; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.155270289
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A12&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H12; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.172960225
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A12&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I12; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.194427505
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A12&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J12; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.264669003
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A12&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K12; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.232932226
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A12&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L12; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.220886992
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A12&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M12; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.179442101
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A12&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N12; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.177802384
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A12&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O12; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.199779515
    P  =AVERAGE(ABS(J12-D12),ABS(K12-E12),ABS(L12-F12),ABS(M12-G12),ABS(N12-H12))   <- as written in P12  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0193354522
    Q:V  =D12   <- as written in Q12  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.248055748, R=0.207119081, S=0.195650102, T=0.155270289, U=0.172960225, V=0.194427505
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B12)   <- as written in Y12  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4454471.718
    Z  =X12/Y12   <- as written in Z12  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.2453964744
[13] B="Bauchi" | C="Bauchi, Gamawa, Giade, Itas/Gadau, Jama'Are, Toro & Warji"
    A,W:X  entered values: A=10, W=7, X=2500361.901  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A13&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D13; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.596670221
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A13&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E13; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.577944439
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A13&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F13; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.531982182
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A13&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G13; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.451022684
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A13&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H13; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.440988403
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A13&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I13; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.585885067
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A13&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J13; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.578622723
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A13&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K13; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.564555541
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A13&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L13; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.533309751
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A13&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M13; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.451431998
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A13&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N13; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.454166415
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A13&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O13; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.56718579
    P  =AVERAGE(ABS(J13-D13),ABS(K13-E13),ABS(L13-F13),ABS(M13-G13),ABS(N13-H13))   <- as written in P13  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0092702582
    Q:V  =D13   <- as written in Q13  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.596670221, R=0.577944439, S=0.531982182, T=0.451022684, U=0.440988403, V=0.585885067
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B13)   <- as written in Y13  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=6948998.564
    Z  =X13/Y13   <- as written in Z13  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.3598161487
[14] B="Jigawa" | C="Gwiwa, Hadejia, Roni, Gagarawa, Buji, Yankwashi & Sule Tankarkar"
    A,W:X  entered values: A=11, W=7, X=873885.9219  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A14&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D14; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.693423198
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A14&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E14; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.688950729
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A14&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F14; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.62692665
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A14&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G14; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.475499326
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A14&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H14; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.393352061
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A14&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I14; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.531424545
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A14&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J14; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.681784241
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A14&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K14; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.690366771
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A14&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L14; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.635127641
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A14&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M14; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.488935587
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A14&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N14; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.403184273
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A14&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O14; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.511533115
    P  =AVERAGE(ABS(J14-D14),ABS(K14-E14),ABS(L14-F14),ABS(M14-G14),ABS(N14-H14))   <- as written in P14  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0089048926
    Q:V  =D14   <- as written in Q14  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.693423198, R=0.688950729, S=0.62692665, T=0.475499326, U=0.393352061, V=0.531424545
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B14)   <- as written in Y14  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4866714.989
    Z  =X14/Y14   <- as written in Z14  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.1795638175
[15] B="Gombe" | C="Akko, Balanga, Dukku, Gombe, Kwami & Yamaltu/Deba"
    A,W:X  entered values: A=12, W=6, X=2119882.01  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A15&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D15; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.680912754
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A15&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E15; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.62258797
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A15&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F15; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.590691661
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A15&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G15; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.466115534
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A15&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H15; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.455454728
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A15&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I15; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.62382147
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A15&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J15; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.658562068
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A15&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K15; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.585169663
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A15&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L15; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.551636619
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A15&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M15; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.428458688
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A15&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N15; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.459938917
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A15&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O15; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.620859782
    P  =AVERAGE(ABS(J15-D15),ABS(K15-E15),ABS(L15-F15),ABS(M15-G15),ABS(N15-H15))   <- as written in P15  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.028193014
    Q:V  =D15   <- as written in Q15  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.680912754, R=0.62258797, S=0.590691661, T=0.466115534, U=0.455454728, V=0.62382147
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B15)   <- as written in Y15  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=3248956.001
    Z  =X15/Y15   <- as written in Z15  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.6524809845
[16] B="Bauchi" | C="Alkaleri, Bogoro, Dambam, Dass, Ganjuwa, Kirfi & Tafawa-Balewa"
    A,W:X  entered values: A=13, W=7, X=2014416.365  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A16&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D16; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.672629857
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A16&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E16; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.600886545
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A16&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F16; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.553294453
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A16&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G16; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.416303031
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A16&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H16; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.425597155
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A16&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I16; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.599701875
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A16&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J16; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.650102203
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A16&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K16; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.619994599
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A16&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L16; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.542864375
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A16&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M16; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.380047784
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A16&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N16; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.389962477
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A16&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O16; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.576169505
    P  =AVERAGE(ABS(J16-D16),ABS(K16-E16),ABS(L16-F16),ABS(M16-G16),ABS(N16-H16))   <- as written in P16  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0247911422
    Q:V  =D16   <- as written in Q16  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.672629857, R=0.600886545, S=0.553294453, T=0.416303031, U=0.425597155, V=0.599701875
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B16)   <- as written in Y16  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=6948998.564
    Z  =X16/Y16   <- as written in Z16  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.2898858514
[17] B="Kano" | C="Tsanyawa, Gabasawa, Dawakin Tofa, Dambatta, Bichi, Makoda, Minjibir & Kunchi"
    A,W:X  entered values: A=14, W=7, X=2288479.886  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A17&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D17; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.593106567
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A17&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.550353329
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A17&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.485859348
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A17&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G17; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.346369627
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A17&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H17; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.273360202
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A17&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I17; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.493294681
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A17&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J17; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.578728984
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A17&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K17; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.541725037
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A17&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L17; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.457961913
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A17&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M17; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.321970424
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A17&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N17; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.23955386
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A17&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O17; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.441383199
    P  =AVERAGE(ABS(J17-D17),ABS(K17-E17),ABS(L17-F17),ABS(M17-G17),ABS(N17-H17))   <- as written in P17  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.021821771
    Q:V  =D17   <- as written in Q17  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.593106567, R=0.550353329, S=0.485859348, T=0.346369627, U=0.273360202, V=0.493294681
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B17)   <- as written in Y17  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=13999389.88
    Z  =X17/Y17   <- as written in Z17  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.163469973
[18] B="Gombe" | C="Billiri, Funakaye, Kaltungo, Nafada & Shomgom"
    A,W:X  entered values: A=15, W=5, X=1129073.991  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A18&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D18; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.817477091
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A18&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E18; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.777342623
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A18&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F18; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.71291246
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A18&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G18; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.567970985
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A18&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H18; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.550749645
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A18&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I18; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.749523474
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A18&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J18; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.77392984
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A18&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K18; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.745049748
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A18&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L18; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.678888538
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A18&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M18; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.530274892
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A18&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N18; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.511492671
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A18&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O18; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.710002438
    P  =AVERAGE(ABS(J18-D18),ABS(K18-E18),ABS(L18-F18),ABS(M18-G18),ABS(N18-H18))   <- as written in P18  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.037363423
    Q:V  =D18   <- as written in Q18  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.817477091, R=0.777342623, S=0.71291246, T=0.567970985, U=0.550749645, V=0.749523474
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B18)   <- as written in Y18  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=3248956.001
    Z  =X18/Y18   <- as written in Z18  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.3475190155
[19] B="Kano" | C="Rimin Gado, Shanono, Tofa, Gwarzo, Kabo, Madobi, Bagwai & Karaye"
    A,W:X  entered values: A=16, W=7, X=1791740.203  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A19&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D19; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.603285494
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A19&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E19; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.571324321
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A19&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F19; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.514210926
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A19&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G19; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.369829938
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A19&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H19; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.359646921
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A19&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I19; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.511686558
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A19&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J19; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.599701899
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A19&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K19; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.563352469
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A19&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L19; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.499881599
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A19&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M19; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.366729649
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A19&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N19; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.345996308
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A19&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O19; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.500423177
    P  =AVERAGE(ABS(J19-D19),ABS(K19-E19),ABS(L19-F19),ABS(M19-G19),ABS(N19-H19))   <- as written in P19  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0085271352
    Q:V  =D19   <- as written in Q19  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.603285494, R=0.571324321, S=0.514210926, T=0.369829938, U=0.359646921, V=0.511686558
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B19)   <- as written in Y19  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=13999389.88
    Z  =X19/Y19   <- as written in Z19  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.1279870208
[20] B="Kaduna" | C="Ikara, Kudan, Makarfi, Sabon Gari, Soba & Zaria"
    A,W:X  entered values: A=17, W=6, X=2194458.434  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A20&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D20; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.637738971
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A20&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E20; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.597299913
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A20&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F20; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.507020465
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A20&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G20; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.409361313
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A20&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H20; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.322980903
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A20&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I20; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.579400764
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A20&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J20; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.636552885
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A20&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K20; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.609159866
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A20&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L20; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.514684856
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A20&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M20; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.407718643
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A20&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N20; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.316686309
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A20&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O20; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.560671546
    P  =AVERAGE(ABS(J20-D20),ABS(K20-E20),ABS(L20-F20),ABS(M20-G20),ABS(N20-H20))   <- as written in P20  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0057295388
    Q:V  =D20   <- as written in Q20  (pattern 14 of 16 in this row)  fmt 0.00%
        values: Q=0.637738971, R=0.597299913, S=0.507020465, T=0.409361313, U=0.322980903, V=0.579400764
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B20)   <- as written in Y20  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=7056827.531
    Z  =X20/Y20   <- as written in Z20  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.3109695432
[21] B="Adamawa" | C="Fufore, Ganye, Jada, Song, Toungo"
    A,W:X  entered values: A=18, W=5, X=1322205.819  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A21&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D21; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.804892417
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A21&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E21; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.777996298
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A21&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F21; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.675839432
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A21&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G21; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.574635818
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A21&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H21; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.455430901
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A21&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I21; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.779048505
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A21&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J21; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.793664509
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A21&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K21; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.774729267
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A21&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L21; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.67093048
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A21&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M21; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.56692346
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A21&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N21; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.477032253
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A21&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O21; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.762129781
    P  =AVERAGE(ABS(J21-D21),ABS(K21-E21),ABS(L21-F21),ABS(M21-G21),ABS(N21-H21))   <- as written in P21  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0097435202
    Q:V  =D21   <- as written in Q21  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.804892417, R=0.777996298, S=0.675839432, T=0.574635818, U=0.455430901, V=0.779048505
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B21)   <- as written in Y21  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4189523.711
    Z  =X21/Y21   <- as written in Z21  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.3155981229
[22] B="Kano" | C="Ajingi, Gaya, Gezawa, Warawa, Dawakin Kudu, Wudil, Bunkure & Kura"
    A,W:X  entered values: A=19, W=8, X=1924705.009  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A22&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D22; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.531364652
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A22&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E22; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.487561231
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A22&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F22; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.454231402
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A22&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G22; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.376182337
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A22&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H22; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.221421036
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A22&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I22; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.470462048
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A22&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J22; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.520527749
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A22&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K22; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.470512845
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A22&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L22; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.433599836
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A22&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M22; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.366570701
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A22&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N22; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.209820441
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A22&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O22; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.458657266
    P  =AVERAGE(ABS(J22-D22),ABS(K22-E22),ABS(L22-F22),ABS(M22-G22),ABS(N22-H22))   <- as written in P22  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0139458172
    Q:V  =D22   <- as written in Q22  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.531364652, R=0.487561231, S=0.454231402, T=0.376182337, U=0.221421036, V=0.470462048
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B22)   <- as written in Y22  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=13999389.88
    Z  =X22/Y22   <- as written in Z22  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.1374849208
[23] B="Kebbi" | C="Fakai, Koko-Besse, Maiyama, Suru & Yauri"
    A,W:X  entered values: A=20, W=5, X=991975.8425  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A23&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D23; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.28114904
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A23&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E23; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.25978728
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A23&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F23; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.209176963
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A23&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G23; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.144469362
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A23&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H23; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.125876673
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A23&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I23; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.268082722
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A23&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J23; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.243545505
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A23&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K23; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.247987679
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A23&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L23; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.208969175
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A23&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M23; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.147527512
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A23&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N23; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.125966668
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A23&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O23; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.226126256
    P  =AVERAGE(ABS(J23-D23),ABS(K23-E23),ABS(L23-F23),ABS(M23-G23),ABS(N23-H23))   <- as written in P23  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0105518138
    Q:V  =D23   <- as written in Q23  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.28114904, R=0.25978728, S=0.209176963, T=0.144469362, U=0.125876673, V=0.268082722
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B23)   <- as written in Y23  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4592467.247
    Z  =X23/Y23   <- as written in Z23  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.2160006352
[24] B="Taraba" | C="Ibi, Karim Lamido, Kurmi, Sardauna, Zing"
    A,W:X  entered values: A=21, W=5, X=937714.5093  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A24&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D24; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.713408779
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A24&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E24; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.697189128
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A24&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F24; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.60566386
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A24&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G24; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.509508058
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A24&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H24; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.466129817
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A24&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I24; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.757036918
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A24&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J24; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.729941969
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A24&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K24; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.712561033
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A24&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L24; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.622279321
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A24&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M24; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.520476756
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A24&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N24; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.478678365
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A24&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O24; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.774534113
    P  =AVERAGE(ABS(J24-D24),ABS(K24-E24),ABS(L24-F24),ABS(M24-G24),ABS(N24-H24))   <- as written in P24  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0144075604
    Q:V  =D24   <- as written in Q24  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.713408779, R=0.697189128, S=0.60566386, T=0.509508058, U=0.466129817, V=0.757036918
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B24)   <- as written in Y24  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=2296729.499
    Z  =X24/Y24   <- as written in Z24  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.4082825207
[25] B="Kaduna" | C="Jaba, Jema'A, Kachia, Kaura, Sanga, Zangon Kataf"
    A,W:X  entered values: A=22, W=6, X=1869964.459  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A25&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D25; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.912646748
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A25&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E25; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.890044316
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A25&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F25; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.832941369
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A25&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G25; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.73488386
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A25&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H25; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.694464788
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A25&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I25; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.849744247
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A25&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J25; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.922038437
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A25&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K25; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.901699891
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A25&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L25; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.854964443
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A25&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M25; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.76385647
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A25&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N25; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.703655313
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A25&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O25; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.862776303
    P  =AVERAGE(ABS(J25-D25),ABS(K25-E25),ABS(L25-F25),ABS(M25-G25),ABS(N25-H25))   <- as written in P25  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0162466946
    Q:V  =D25   <- as written in Q25  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.912646748, R=0.890044316, S=0.832941369, T=0.73488386, U=0.694464788, V=0.849744247
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B25)   <- as written in Y25  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=7056827.531
    Z  =X25/Y25   <- as written in Z25  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.264986561
[26] B="Adamawa" | C="Demsa, Gombi, Guyuk, Lamurde, Numan, Shelleng, Yola South, Yola North"
    A,W:X  entered values: A=23, W=8, X=1761649.132  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A26&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D26; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.926263073
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A26&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E26; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.887992894
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A26&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F26; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.827784933
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A26&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G26; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.742264009
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A26&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H26; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.632644228
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A26&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I26; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.870271149
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A26&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J26; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.919982303
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A26&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K26; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.885063727
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A26&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L26; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.829432934
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A26&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M26; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.744940921
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A26&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N26; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.636222569
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A26&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O26; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.858931185
    P  =AVERAGE(ABS(J26-D26),ABS(K26-E26),ABS(L26-F26),ABS(M26-G26),ABS(N26-H26))   <- as written in P26  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0034226382
    Q:V  =D26   <- as written in Q26  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.926263073, R=0.887992894, S=0.827784933, T=0.742264009, U=0.632644228, V=0.870271149
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B26)   <- as written in Y26  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4189523.711
    Z  =X26/Y26   <- as written in Z26  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.4204891185
[27] B="Kebbi" | C="Arewa Dandi, Argungu, Augie, Bagudu, Bunza, Dandi"
    A,W:X  entered values: A=24, W=6, X=2521439.396  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A27&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D27; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.438237878
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A27&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E27; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.358808311
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A27&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F27; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.245602293
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A27&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G27; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.150773375
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A27&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H27; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.269649361
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A27&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I27; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.418638263
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A27&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J27; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.418674174
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A27&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K27; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.345432515
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A27&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L27; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.236284605
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A27&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M27; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.139872788
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A27&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N27; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.267864256
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A27&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O27; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.392842119
    P  =AVERAGE(ABS(J27-D27),ABS(K27-E27),ABS(L27-F27),ABS(M27-G27),ABS(N27-H27))   <- as written in P27  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.010988576
    Q:V  =D27   <- as written in Q27  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.438237878, R=0.358808311, S=0.245602293, T=0.150773375, U=0.269649361, V=0.418638263
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B27)   <- as written in Y27  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4592467.247
    Z  =X27/Y27   <- as written in Z27  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.5490380791
[28] B="Kebbi" | C="Aleiro, Birnin Kebbi, Gwandu, Jega, Kalgo"
    A,W:X  entered values: A=25, W=5, X=1079052.009  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A28&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D28; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.421807591
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A28&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E28; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.360765002
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A28&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F28; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.267004811
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A28&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G28; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.171712158
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A28&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H28; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.243984274
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A28&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I28; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.343432998
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A28&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J28; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.431066583
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A28&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K28; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.376592616
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A28&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L28; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.295042169
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A28&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M28; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.21093174
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A28&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N28; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.24735043
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A28&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O28; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.374942166
    P  =AVERAGE(ABS(J28-D28),ABS(K28-E28),ABS(L28-F28),ABS(M28-G28),ABS(N28-H28))   <- as written in P28  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0191419404
    Q:V  =D28   <- as written in Q28  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.421807591, R=0.360765002, S=0.267004811, T=0.171712158, U=0.243984274, V=0.343432998
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B28)   <- as written in Y28  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4592467.247
    Z  =X28/Y28   <- as written in Z28  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.2349612857
[29] B="Kano" | C="Dala, Fagge, Gwale, Kano Municipal, Kumbotso, Nassarawa, Tarauni, Ungogo"
    A,W:X  entered values: A=26, W=8, X=4538190.18  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A29&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D29; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.791889688
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A29&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E29; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.724786125
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A29&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F29; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.599547301
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A29&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G29; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.460497957
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A29&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H29; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.449460548
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A29&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I29; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.729078577
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A29&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J29; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.810135188
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A29&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K29; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.748880091
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A29&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L29; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.619297255
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A29&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M29; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.471240197
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A29&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N29; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.449628299
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A29&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O29; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.746035606
    P  =AVERAGE(ABS(J29-D29),ABS(K29-E29),ABS(L29-F29),ABS(M29-G29),ABS(N29-H29))   <- as written in P29  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0145998822
    Q:V  =D29   <- as written in Q29  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.791889688, R=0.724786125, S=0.599547301, T=0.460497957, U=0.449460548, V=0.729078577
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B29)   <- as written in Y29  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=13999389.88
    Z  =X29/Y29   <- as written in Z29  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.3241705688
[30] B="Taraba" | C="Ibi, Donga, Gashaka, Kurmi, Sardauna, Ussa, Wukari"
    A,W:X  entered values: A=27, W=7, X=1359014.99  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A30&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D30; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.798276644
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A30&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E30; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.749020294
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A30&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F30; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.696791653
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A30&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G30; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.591701537
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A30&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H30; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.537823125
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A30&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I30; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.798479631
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A30&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J30; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.785375364
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A30&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K30; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.740376405
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A30&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L30; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.682912637
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A30&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M30; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.592408577
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A30&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N30; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.53202976
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A30&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O30; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.803027884
    P  =AVERAGE(ABS(J30-D30),ABS(K30-E30),ABS(L30-F30),ABS(M30-G30),ABS(N30-H30))   <- as written in P30  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.008384918
    Q:V  =D30   <- as written in Q30  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.798276644, R=0.749020294, S=0.696791653, T=0.591701537, U=0.537823125, V=0.798479631
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B30)   <- as written in Y30  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=2296729.499
    Z  =X30/Y30   <- as written in Z30  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.5917174793
[31] B="Kaduna" | C="Chikun, Kaduna North, Kaduna South, Kauru, Kubau, Lere"
    A,W:X  entered values: A=28, W=6, X=2992404.638  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A31&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D31; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.786765356
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A31&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E31; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.757166343
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A31&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F31; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.688065878
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A31&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G31; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.60059472
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A31&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H31; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.59576227
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A31&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I31; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.790258835
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A31&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J31; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.763050537
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A31&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K31; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.73116777
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A31&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L31; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.656118044
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A31&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M31; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.559302515
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A31&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N31; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.584787722
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A31&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O31; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.769285673
    P  =AVERAGE(ABS(J31-D31),ABS(K31-E31),ABS(L31-F31),ABS(M31-G31),ABS(N31-H31))   <- as written in P31  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0267855958
    Q:V  =D31   <- as written in Q31  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.786765356, R=0.757166343, S=0.688065878, T=0.60059472, U=0.59576227, V=0.790258835
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B31)   <- as written in Y31  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=7056827.531
    Z  =X31/Y31   <- as written in Z31  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.4240438958
[32] B="Adamawa" | C="Mubi South, Hong, Maiha, Michika, Mubi North"
    A,W:X  entered values: A=29, W=5, X=1105668.76  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A32&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D32; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.934942107
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A32&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E32; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.917708848
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A32&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F32; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.867797925
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A32&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G32; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.768232804
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A32&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H32; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.676822402
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A32&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I32; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.864004225
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A32&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J32; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.942958275
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A32&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K32; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.927451706
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A32&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L32; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.885040451
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A32&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M32; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.772448828
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A32&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N32; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.70998838
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A32&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O32; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.879593733
    P  =AVERAGE(ABS(J32-D32),ABS(K32-E32),ABS(L32-F32),ABS(M32-G32),ABS(N32-H32))   <- as written in P32  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0144767108
    Q:V  =D32   <- as written in Q32  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.934942107, R=0.917708848, S=0.867797925, T=0.768232804, U=0.676822402, V=0.864004225
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B32)   <- as written in Y32  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4189523.711
    Z  =X32/Y32   <- as written in Z32  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.2639127587
[33] B="Kano" | C="Bebeji, Doguwa, Garun Malam, Kibiya, Kiru, Rano, Rogo, Tudun Wada"
    A,W:X  entered values: A=30, W=8, X=2246543.539  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A33&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D33; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.470277378
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A33&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E33; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.408655659
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A33&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F33; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.335271691
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A33&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G33; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.263773101
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A33&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H33; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.243083492
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A33&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I33; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.395931613
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A33&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J33; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.471404846
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A33&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K33; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.409711203
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A33&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L33; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.336946278
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A33&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M33; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.264222199
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A33&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N33; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.245717123
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A33&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O33; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.396006168
    P  =AVERAGE(ABS(J33-D33),ABS(K33-E33),ABS(L33-F33),ABS(M33-G33),ABS(N33-H33))   <- as written in P33  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.0013880656
    Q:V  =D33   <- as written in Q33  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.470277378, R=0.408655659, S=0.335271691, T=0.263773101, U=0.243083492, V=0.395931613
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B33)   <- as written in Y33  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=13999389.88
    Z  =X33/Y33   <- as written in Z33  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.1604743891
[34] B="Kano" | C="Albasu, Garko, Sumaila, Takai"
    A,W:X  entered values: A=31, W=4, X=1209731.064  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A34&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D34; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.410462128
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A34&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E34; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.363539618
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A34&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F34; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.306744372
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A34&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G34; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.248402155
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A34&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H34; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.196062087
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A34&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I34; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.325322923
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A34&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J34; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.407979087
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A34&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K34; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.361916161
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A34&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L34; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.304931329
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A34&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M34; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.246392759
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A34&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N34; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.194080479
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A34&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O34; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.322831182
    P  =AVERAGE(ABS(J34-D34),ABS(K34-E34),ABS(L34-F34),ABS(M34-G34),ABS(N34-H34))   <- as written in P34  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.001982109
    Q:V  =D34   <- as written in Q34  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.410462128, R=0.363539618, S=0.306744372, T=0.248402155, U=0.196062087, V=0.325322923
    Y  =SUMIFS($X$3:$X$35,$B$3:$B$35,B34)   <- as written in Y34  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=13999389.88
    Z  =X34/Y34   <- as written in Z34  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.08641312759
[35] B="Niger" | C="Edati, Kontagora, Mokwa, Magama, Borgu"
    A,W:X  entered values: A=32, W=5, X=1320452  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A35&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D35; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.5692570731
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A35&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E35; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.465920996
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A35&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F35; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.3938306644
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A35&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G35; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.3278211824
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A35&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H35; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.3135258545
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A35&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I35; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.4519765434
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A35&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J35; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.5509367522
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A35&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K35; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.4546169668
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A35&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L35; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.3856118375
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A35&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M35; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.3195459709
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A35&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N35; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.2884761128
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A35&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O35; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.4391316292
    P  =AVERAGE(ABS(J35-D35),ABS(K35-E35),ABS(L35-F35),ABS(M35-G35),ABS(N35-H35))   <- as written in P35  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.01423362603
    Q:V  =D35   <- as written in Q35  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.5692570731, R=0.465920996, S=0.3938306644, T=0.3278211824, U=0.3135258545, V=0.4519765434
    Y  =SUMIFS($X$3:$X$40,$B$3:$B$40,B35)   <- as written in Y35  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4271401.02
    Z  =X35/Y35   <- as written in Z35  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.3091379137
[36] B="Yobe" | C="Damaturu, Fika, Fune, Nangere, Potiskum"
    A,W:X  entered values: A=33, W=5, X=1385872.29  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A36&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D36; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.6471620224
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A36&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E36; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.6311540031
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A36&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F36; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.5093885119
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A36&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G36; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.4052108679
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A36&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H36; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.3930456986
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A36&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I36; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.5976778211
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A36&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J36; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.658873343
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A36&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K36; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.6477059856
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A36&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L36; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.5279103656
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A36&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M36; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.41996726
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A36&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N36; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.41937274
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A36&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O36; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.6101480171
    P  =AVERAGE(ABS(J36-D36),ABS(K36-E36),ABS(L36-F36),ABS(M36-G36),ABS(N36-H36))   <- as written in P36  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.01757371809
    Q:V  =D36   <- as written in Q36  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.6471620224, R=0.6311540031, S=0.5093885119, T=0.4052108679, U=0.3930456986, V=0.5976778211
    Y  =SUMIFS($X$3:$X$40,$B$3:$B$40,B36)   <- as written in Y36  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=2391512.907
    Z  =X36/Y36   <- as written in Z36  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.5794960527
[37] B="Niger" | C="Gurara, Lapai, Chanchaga, Paikoro, Suleja, Tafa"
    A,W:X  entered values: A=34, W=6, X=1456497.02  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A37&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D37; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.7582340827
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A37&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E37; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.7510011742
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A37&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F37; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.6534978559
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A37&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G37; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.4955038154
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A37&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H37; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.4465861058
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A37&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I37; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.710078346
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A37&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J37; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.7536416756
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A37&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K37; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.7529674057
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A37&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L37; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.6564187642
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A37&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M37; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.4913115649
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A37&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N37; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.4522383504
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A37&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O37; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.7045004744
    P  =AVERAGE(ABS(J37-D37),ABS(K37-E37),ABS(L37-F37),ABS(M37-G37),ABS(N37-H37))   <- as written in P37  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.003864808399
    Q:V  =D37   <- as written in Q37  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.7582340827, R=0.7510011742, S=0.6534978559, T=0.4955038154, U=0.4465861058, V=0.710078346
    Y  =SUMIFS($X$3:$X$40,$B$3:$B$40,B37)   <- as written in Y37  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4271401.02
    Z  =X37/Y37   <- as written in Z37  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.3409881239
[38] B="Yobe" | C="Bade, Jakusko, Karasuwa, Machina, Nguru"
    A,W:X  entered values: A=35, W=5, X=1005640.618  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A38&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D38; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.6010297849
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A38&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E38; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.5329344903
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A38&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F38; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.4339238205
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A38&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G38; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.3431494265
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A38&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H38; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.2895480049
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A38&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I38; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.5265565712
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A38&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J38; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.5932017102
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A38&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K38; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.5266843455
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A38&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L38; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.4305476841
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A38&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M38; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.3364753059
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A38&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N38; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.2852463237
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A38&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O38; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.5240016215
    P  =AVERAGE(ABS(J38-D38),ABS(K38-E38),ABS(L38-F38),ABS(M38-G38),ABS(N38-H38))   <- as written in P38  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.005686031548
    Q:V  =D38   <- as written in Q38  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.6010297849, R=0.5329344903, S=0.4339238205, T=0.3431494265, U=0.2895480049, V=0.5265565712
    Y  =SUMIFS($X$3:$X$40,$B$3:$B$40,B38)   <- as written in Y38  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=2391512.907
    Z  =X38/Y38   <- as written in Z38  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.4205039473
[39] B="Niger" | C="Agaie, Bida, Katcha, Lavun, Gbako, Bosso, Wushishi"
    A,W:X  entered values: A=36, W=7, X=1494452  fmt #,##0
    D  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A39&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in D39; the stored result is all the export keeps  (pattern 1 of 16 in this row)  fmt 0.0%
        values: D=0.657324983
    E  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A39&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in E39; the stored result is all the export keeps  (pattern 2 of 16 in this row)  fmt 0.0%
        values: E=0.6528819729
    F  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A39&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in F39; the stored result is all the export keeps  (pattern 3 of 16 in this row)  fmt 0.0%
        values: F=0.5232071834
    G  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A39&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in G39; the stored result is all the export keeps  (pattern 4 of 16 in this row)  fmt 0.0%
        values: G=0.3438505336
    H  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A39&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in H39; the stored result is all the export keeps  (pattern 5 of 16 in this row)  fmt 0.0%
        values: H=0.3032097569
    I  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A39&"B' and C = 'Weighted 3/15' and D = 'Qualified' ",0)   <- Google-only formula recovered from the export wrapper, as in I39; the stored result is all the export keeps  (pattern 6 of 16 in this row)  fmt 0.0%
        values: I=0.5297712543
    J  =QUERY('Cohort Coverage NI'!$A:$P, "select H where B = '"&$A39&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in J39; the stored result is all the export keeps  (pattern 7 of 16 in this row)  fmt 0.0%
        values: J=0.678386478
    K  =QUERY('Cohort Coverage NI'!$A:$P, "select I where B = '"&$A39&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in K39; the stored result is all the export keeps  (pattern 8 of 16 in this row)  fmt 0.0%
        values: K=0.6664925264
    L  =QUERY('Cohort Coverage NI'!$A:$P, "select J where B = '"&$A39&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in L39; the stored result is all the export keeps  (pattern 9 of 16 in this row)  fmt 0.0%
        values: L=0.5360549583
    M  =QUERY('Cohort Coverage NI'!$A:$P, "select K where B = '"&$A39&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in M39; the stored result is all the export keeps  (pattern 10 of 16 in this row)  fmt 0.0%
        values: M=0.3623589644
    N  =QUERY('Cohort Coverage NI'!$A:$P, "select L where B = '"&$A39&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in N39; the stored result is all the export keeps  (pattern 11 of 16 in this row)  fmt 0.0%
        values: N=0.3237723409
    O  =QUERY('Cohort Coverage NI'!$A:$P, "select O where B = '"&$A39&"B' and C = 'Weighted' and D = 'Planned' ",0)   <- Google-only formula recovered from the export wrapper, as in O39; the stored result is all the export keeps  (pattern 12 of 16 in this row)  fmt 0.0%
        values: O=0.5482448055
    P  =AVERAGE(ABS(J39-D39),ABS(K39-E39),ABS(L39-F39),ABS(M39-G39),ABS(N39-H39))   <- as written in P39  (pattern 13 of 16 in this row)  fmt 0.0%
        values: P=0.01731816764
    Q:V  =D39   <- as written in Q39  (pattern 14 of 16 in this row)  fmt 0.0%
        values: Q=0.657324983, R=0.6528819729, S=0.5232071834, T=0.3438505336, U=0.3032097569, V=0.5297712543
    Y  =SUMIFS($X$3:$X$40,$B$3:$B$40,B39)   <- as written in Y39  (pattern 15 of 16 in this row)  fmt #,##0
        values: Y=4271401.02
    Z  =X39/Y39   <- as written in Z39  (pattern 16 of 16 in this row)  fmt 0.0%
        values: Z=0.3498739624
[41] D="Weighted coverage (qualified)" | J="Weighted coverage (planned)" | P="Difference between planned and qualified" | Q="Final coverage estimate" | W="Cohort contribution to state-level coverage"
[42] A="GW Calcs" | D="BCG" | E="PENTA 1" | F="PENTA 2" | G="PENTA 3" | H="Measles" | I="BCG scar rate" | J="BCG" | K="PENTA 1" | L="PENTA 2" | M="PENTA 3" | N="Measles" | O="BCG scar rate" | Q="BCG" | R="PENTA 1" | S="PENTA 2" | T="PENTA 3" | U="Measles" | V="BCG scar rate" | W="Number of LGAs in cohorts" | X="Total population in cohort" [note] | Y="Total population in state" | Z="State-level weight"
[43] A="32 & 36" [note] | B="Niger" | C="Edati, Kontagora, Mokwa, Magama, Borgu; Agaie, Bida, Katcha, Lavun, Gbako, Bosso, Wushishi"
    D:O,Q:V  =D35*($X$35/($X$35+$X$39))+D39*($X$39/($X$35+$X$39))   <- as written in D43  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.6160129355, E=0.5651798715, F=0.462517553, G=0.3363312758, H=0.3080489669, I=0.4932782934, J=0.618600693, K=0.5671031666, L=0.4654831307, M=0.3422756853, N=0.3072151244, O=0.4970605691, Q=0.6160129355, R=0.5651798715, S=0.462517553, T=0.3363312758, U=0.3080489669, V=0.4932782934
    P  =AVERAGE(ABS(J43-D43),ABS(K43-E43),ABS(L43-F43),ABS(M43-G43),ABS(N43-H43))   <- as written in P43  (pattern 2 of 5 in this row)  fmt 0.0%
        values: P=0.002850976452
    W:X  =W35+W39   <- as written in W43  (pattern 3 of 5 in this row)  fmt #,##0
        values: W=12, X=2814904
    Y  =Y39   <- as written in Y43  (pattern 4 of 5 in this row)  fmt #,##0
        values: Y=4271401.02
    Z  =X43/Y43   <- as written in Z43  (pattern 5 of 5 in this row)  fmt 0.0%
        values: Z=0.6590118761
```
