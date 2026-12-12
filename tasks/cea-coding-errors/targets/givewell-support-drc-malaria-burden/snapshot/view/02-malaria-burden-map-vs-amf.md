# Malaria burden (MAP vs AMF)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Name of province" | B="Former province" | C="Population" | D="Prevalence (AMF)" | E="Incidence (AMF) per 1k" | F="Mortality (AMF) per 100k" | G="Prevalence (MAP) per 100" | H="Incidence (MAP) per 1k" | I="Mortality (MAP) per 100k" | J="Δ Prevalence" | K="Δ Incidence" | L="Δ Mortality" | M="Least funded province?"
[2] A:B="Kinshasa"
    C  =sumif('AMF Source Data'!C:C,A2,'AMF Source Data'!D:D)   <- as written in C2  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=14079080
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A2)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C2   <- as written in D2  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.1369200985
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A2)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C2   <- as written in E2  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=160.130891
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A2)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C2   <- as written in F2  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=9.32390194
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A2,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G2; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.1442180879
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A2,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H2; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=178.1385966
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A2,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I2; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=29.7357
    J:L  =(G2-D2)/D2   <- as written in J2  (pattern 8 of 9 in this row)  fmt 0%
        values: J=0.05330108208, K=0.1124561632, L=2.189190555
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A2, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M2  (pattern 9 of 9 in this row)  fmt 0%
        values: M=Yes
[3] A:B="Sud-Kivu"
    C  =sumif('AMF Source Data'!C:C,A3,'AMF Source Data'!D:D)   <- as written in C3  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=10063575
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A3)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C3   <- as written in D3  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.1112272587
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A3)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C3   <- as written in E3  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=191.4163598
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A3)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C3   <- as written in F3  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=11.96100304
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A3,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G3; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.1600994354
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A3,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H3; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=183.62713
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A3,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I3; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=40.2635
    J:L  =(G3-D3)/D3   <- as written in J3  (pattern 8 of 9 in this row)  fmt 0%
        values: J=0.4393902829, K=-0.0406926023, L=2.366231066
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A3, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M3  (pattern 9 of 9 in this row)  fmt 0%
        values: M=Yes
[4] A:B="Nord-Kivu"
    C  =sumif('AMF Source Data'!C:C,A4,'AMF Source Data'!D:D)   <- as written in C4  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=11670830
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A4)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C4   <- as written in D4  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.1565591185
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A4)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C4   <- as written in E4  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=164.9954512
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A4)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C4   <- as written in F4  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=8.979279717
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A4,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G4; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.1068673647
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A4,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H4; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=134.175381
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A4,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I4; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=41.8212
    J:L  =(G4-D4)/D4   <- as written in J4  (pattern 8 of 9 in this row)  fmt 0%
        values: J=-0.3173992949, K=-0.1867934538, L=3.657522799
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A4, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M4  (pattern 9 of 9 in this row)  fmt 0%
        values: M=Yes
[5] A:B="Kasaï-Oriental"
    C  =sumif('AMF Source Data'!C:C,A5,'AMF Source Data'!D:D)   <- as written in C5  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=6014149
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A5)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C5   <- as written in D5  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.266329729
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A5)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C5   <- as written in E5  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=214.0990685
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A5)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C5   <- as written in F5  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=7.199019728
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A5,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G5; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.1990646613
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A5,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H5; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=228.2971953
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A5,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I5; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=48.2801
    J:L  =(G5-D5)/D5   <- as written in J5  (pattern 8 of 9 in this row)  fmt 0%
        values: J=-0.2525631216, K=0.06631568679, L=5.706482525
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A5, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M5  (pattern 9 of 9 in this row)  fmt 0%
        values: M=Yes
[6] A="Haut-Katanga" | B="Katanga"
    C  =sumif('AMF Source Data'!C:C,A6,'AMF Source Data'!D:D)   <- as written in C6  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=9849758
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A6)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C6   <- as written in D6  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.2574473289
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A6)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C6   <- as written in E6  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=130.7620775
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A6)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C6   <- as written in F6  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=8.145784661
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A6,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G6; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.2331285383
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A6,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H6; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=253.73448
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A6,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I6; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=37.3814
    J:L  =(G6-D6)/D6   <- as written in J6  (pattern 8 of 9 in this row)  fmt 0%
        values: J=-0.09446122716, K=0.9404286382, L=3.589048392
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A6, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M6  (pattern 9 of 9 in this row)  fmt 0%
        values: M=Yes
[7] A="Tshopo" | B="Orientale"
    C  =sumif('AMF Source Data'!C:C,A7,'AMF Source Data'!D:D)   <- as written in C7  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=4758279
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A7)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C7   <- as written in D7  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.5442538367
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A7)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C7   <- as written in E7  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=202.206289
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A7)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C7   <- as written in F7  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=9.539909247
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A7,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G7; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.4630273284
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A7,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H7; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=390.8638717
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A7,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I7; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=130.2329
    J:L  =(G7-D7)/D7   <- as written in J7  (pattern 8 of 9 in this row)  fmt 0%
        values: J=-0.1492437955, K=0.9329956234, L=12.65137724
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A7, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M7  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[8] A="Kongo-Central" | B="Bas-Congo"
    C  =sumif('AMF Source Data'!C:C,A8,'AMF Source Data'!D:D)   <- as written in C8  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=6311156
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A8)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C8   <- as written in D8  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.3105335992
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A8)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C8   <- as written in E8  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=335.709682
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A8)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C8   <- as written in F8  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=37.06211957
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A8,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G8; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.2891020464
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A8,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H8; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=293.2656268
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A8,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I8; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=68.4848
    J:L  =(G8-D8)/D8   <- as written in J8  (pattern 8 of 9 in this row)  fmt 0%
        values: J=-0.06901524632, K=-0.1264308344, L=0.8478381913
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A8, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M8  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[9] A="Kwilu" | B="Bandundu"
    C  =sumif('AMF Source Data'!C:C,A9,'AMF Source Data'!D:D)   <- as written in C9  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=6930949
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A9)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C9   <- as written in D9  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.3288435056
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A9)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C9   <- as written in E9  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=199.1855645
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A9)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C9   <- as written in F9  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=10.79424701
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A9,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G9; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.4140610619
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A9,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H9; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=366.4821544
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A9,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I9; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=38.6904
    J:L  =(G9-D9)/D9   <- as written in J9  (pattern 8 of 9 in this row)  fmt 0%
        values: J=0.2591431939, K=0.8399031843, L=2.584353773
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A9, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M9  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[10] A:B="Equateur"
    C  =sumif('AMF Source Data'!C:C,A10,'AMF Source Data'!D:D)   <- as written in C10  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=3130675
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A10)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C10   <- as written in D10  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.3200327569
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A10)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C10   <- as written in E10  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=256.5860044
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A10)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C10   <- as written in F10  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=11.7852678
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A10,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G10; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.4077500166
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A10,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H10; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=363.1084513
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A10,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I10; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=72.7218
    J:L  =(G10-D10)/D10   <- as written in J10  (pattern 8 of 9 in this row)  fmt 0%
        values: J=0.2740883793, K=0.4151529898, L=5.170568309
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A10, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M10  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[11] A="Lomami" | B="Kasaï-Oriental"
    C  =sumif('AMF Source Data'!C:C,A11,'AMF Source Data'!D:D)   <- as written in C11  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=5197105
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A11)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C11   <- as written in D11  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.4413770414
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A11)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C11   <- as written in E11  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=220.0138384
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A11)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C11   <- as written in F11  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=12.15663031
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A11,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G11; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.4038139643
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A11,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H11; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=366.9066294
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A11,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I11; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=72.4169
    J:L  =(G11-D11)/D11   <- as written in J11  (pattern 8 of 9 in this row)  fmt 0%
        values: J=-0.08510428409, K=0.6676525083, L=4.956987929
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A11, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M11  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[12] A="Ituri" | B="Orientale"
    C  =sumif('AMF Source Data'!C:C,A12,'AMF Source Data'!D:D)   <- as written in C12  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=7027255
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A12)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C12   <- as written in D12  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.3771884541
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A12)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C12   <- as written in E12  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=229.4252506
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A12)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C12   <- as written in F12  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=16.08247423
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A12,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G12; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.3441087954
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A12,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H12; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=319.1579985
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A12,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I12; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=121.503
    J:L  =(G12-D12)/D12   <- as written in J12  (pattern 8 of 9 in this row)  fmt 0%
        values: J=-0.08770061308, K=0.3911197554, L=6.554994231
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A12, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M12  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[13] A="Kasaï-Central" | B="Kasaï-Occidental"
    C  =sumif('AMF Source Data'!C:C,A13,'AMF Source Data'!D:D)   <- as written in C13  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=6324158
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A13)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C13   <- as written in D13  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.4232616377
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A13)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C13   <- as written in E13  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=290.313719
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A13)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C13   <- as written in F13  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=12.05523654
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A13,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G13; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.4111981898
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A13,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H13; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=366.9396369
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A13,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I13; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=55.1475
    J:L  =(G13-D13)/D13   <- as written in J13  (pattern 8 of 9 in this row)  fmt 0%
        values: J=-0.02850116058, K=0.2639417736, L=3.574568059
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A13, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M13  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[14] A="Lualaba" | B="Katanga"
    C  =sumif('AMF Source Data'!C:C,A14,'AMF Source Data'!D:D)   <- as written in C14  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=3827203
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A14)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C14   <- as written in D14  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.366245675
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A14)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C14   <- as written in E14  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=212.836347
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A14)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C14   <- as written in F14  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=10.54118972
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A14,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G14; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.3494593019
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A14,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H14; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=330.0029192
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A14,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I14; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=55.054
    J:L  =(G14-D14)/D14   <- as written in J14  (pattern 8 of 9 in this row)  fmt 0%
        values: J=-0.04583364176, K=0.5505007664, L=4.222750134
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A14, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M14  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[15] A="Mai Ndombe" | B="Bandundu"
    C  =sumif('AMF Source Data'!C:C,A15,'AMF Source Data'!D:D)   <- as written in C15  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=2878407
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A15)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C15   <- as written in D15  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.289404081
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A15)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C15   <- as written in E15  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=262.5530882
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A15)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C15   <- as written in F15  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=30.36594176
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A15,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G15; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.3526742215
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A15,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H15; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=330.7497419
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A15,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I15; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=60.3169
    J:L  =(G15-D15)/D15   <- as written in J15  (pattern 8 of 9 in this row)  fmt 0%
        values: J=0.2186221436, K=0.259744245, L=0.9863339159
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A15, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M15  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[16] A="Kasaï" | B="Kasaï-Occidental"
    C  =sumif('AMF Source Data'!C:C,A16,'AMF Source Data'!D:D)   <- as written in C16  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=5811105
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A16)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C16   <- as written in D16  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.314668746
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A16)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C16   <- as written in E16  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=287.1223064
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A16)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C16   <- as written in F16  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=19.68349472
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A16,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G16; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.3994449057
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A16,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H16; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=365.8071562
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A16,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I16; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=49.4628
    J:L  =(G16-D16)/D16   <- as written in J16  (pattern 8 of 9 in this row)  fmt 0%
        values: J=0.2694139814, K=0.2740464534, L=1.512907423
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A16, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M16  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[17] A="Bas-Uele" | B="Orientale"
    C  =sumif('AMF Source Data'!C:C,A17,'AMF Source Data'!D:D)   <- as written in C17  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=1575055
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A17)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C17   <- as written in D17  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.5636991788
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A17)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C17   <- as written in E17  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=218.9193694
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A17)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C17   <- as written in F17  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=19.72730605
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A17,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G17; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.4518647813
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A17,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H17; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=387.8283157
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A17,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I17; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=125.4085
    J:L  =(G17-D17)/D17   <- as written in J17  (pattern 8 of 9 in this row)  fmt 0%
        values: J=-0.1983937563, K=0.7715577965, L=5.357102163
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A17, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M17  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[18] A="Haut-Lomami" | B="Katanga"
    C  =sumif('AMF Source Data'!C:C,A18,'AMF Source Data'!D:D)   <- as written in C18  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=5133173
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A18)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C18   <- as written in D18  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.3727757315
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A18)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C18   <- as written in E18  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=239.2936527
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A18)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C18   <- as written in F18  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=13.61216303
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A18,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G18; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.3069471715
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A18,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H18; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=305.4084158
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A18,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I18; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=43.8695
    J:L  =(G18-D18)/D18   <- as written in J18  (pattern 8 of 9 in this row)  fmt 0%
        values: J=-0.1765902511, K=0.2762913362, L=2.222816235
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A18, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M18  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[19] A="Haut-Uele" | B="Orientale"
    C  =sumif('AMF Source Data'!C:C,A19,'AMF Source Data'!D:D)   <- as written in C19  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=2213390
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A19)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C19   <- as written in D19  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.4889249495
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A19)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C19   <- as written in E19  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=311.3192727
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A19)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C19   <- as written in F19  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=28.62707379
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A19,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G19; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.4574687189
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A19,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H19; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=391.9889272
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A19,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I19; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=99.2107
    J:L  =(G19-D19)/D19   <- as written in J19  (pattern 8 of 9 in this row)  fmt 0%
        values: J=-0.06433754439, K=0.2591219419, L=2.465624909
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A19, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M19  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[20] A="Kwango" | B="Bandundu"
    C  =sumif('AMF Source Data'!C:C,A20,'AMF Source Data'!D:D)   <- as written in C20  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=2887443
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A20)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C20   <- as written in D20  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.3887672423
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A20)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C20   <- as written in E20  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=260.0021159
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A20)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C20   <- as written in F20  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=16.63895981
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A20,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G20; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.4025168551
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A20,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H20; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=362.5451833
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A20,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I20; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=30.3875
    J:L  =(G20-D20)/D20   <- as written in J20  (pattern 8 of 9 in this row)  fmt 0%
        values: J=0.03536721024, K=0.3943932037, L=0.8262860386
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A20, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M20  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[21] A:B="Maniema"
    C  =sumif('AMF Source Data'!C:C,A21,'AMF Source Data'!D:D)   <- as written in C21  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=3665361
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A21)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C21   <- as written in D21  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.27726539
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A21)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C21   <- as written in E21  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=255.3251745
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A21)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C21   <- as written in F21  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=43.5525766
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A21,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G21; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.2785178872
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A21,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H21; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=283.8593158
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A21,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I21; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=103.1489
    J:L  =(G21-D21)/D21   <- as written in J21  (pattern 8 of 9 in this row)  fmt 0%
        values: J=0.004517322698, K=0.1117560826, L=1.368376524
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A21, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M21  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[22] A="Mongala" | B="Equateur"
    C  =sumif('AMF Source Data'!C:C,A22,'AMF Source Data'!D:D)   <- as written in C22  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=3353442
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A22)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C22   <- as written in D22  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.398229517
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A22)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C22   <- as written in E22  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=305.1591175
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A22)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C22   <- as written in F22  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=10.22219065
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A22,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G22; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.4346940068
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A22,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H22; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=377.6656389
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A22,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I22; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=71.5945
    J:L  =(G22-D22)/D22   <- as written in J22  (pattern 8 of 9 in this row)  fmt 0%
        values: J=0.09156651687, K=0.2376023432, L=6.003831417
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A22, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M22  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[23] A="Nord-Ubangi" | B="Equateur"
    C  =sumif('AMF Source Data'!C:C,A23,'AMF Source Data'!D:D)   <- as written in C23  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=1969991
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A23)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C23   <- as written in D23  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.5121903387
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A23)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C23   <- as written in E23  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=369.8173994
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A23)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C23   <- as written in F23  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=30.35903637
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A23,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G23; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.4570640493
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A23,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H23; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=393.5269741
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A23,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I23; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=75.6018
    J:L  =(G23-D23)/D23   <- as written in J23  (pattern 8 of 9 in this row)  fmt 0%
        values: J=-0.1076285225, K=0.0641115716, L=1.490256907
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A23, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M23  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[24] A="Sankuru" | B="Kasaï-Oriental"
    C  =sumif('AMF Source Data'!C:C,A24,'AMF Source Data'!D:D)   <- as written in C24  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=2899712
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A24)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C24   <- as written in D24  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.3175079991
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A24)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C24   <- as written in E24  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=244.7979646
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A24)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C24   <- as written in F24  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=51.24610107
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A24,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G24; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.3516470621
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A24,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H24; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=331.8622948
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A24,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I24; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=44.9013
    J:L  =(G24-D24)/D24   <- as written in J24  (pattern 8 of 9 in this row)  fmt 0%
        values: J=0.1075218991, K=0.355657901, L=-0.1238104157
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A24, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M24  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[25] A="Sud-Ubangi" | B="Equateur"
    C  =sumif('AMF Source Data'!C:C,A25,'AMF Source Data'!D:D)   <- as written in C25  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=3464190
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A25)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C25   <- as written in D25  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.4449396224
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A25)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C25   <- as written in E25  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=385.7266103
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A25)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C25   <- as written in F25  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=16.50256093
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A25,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G25; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.4802370693
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A25,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H25; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=401.9653623
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A25,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I25; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=65.3718
    J:L  =(G25-D25)/D25   <- as written in J25  (pattern 8 of 9 in this row)  fmt 0%
        values: J=0.07933086897, K=0.04209912292, L=2.961312447
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A25, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M25  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[26] A="Tanganyika" | B="Katanga"
    C  =sumif('AMF Source Data'!C:C,A26,'AMF Source Data'!D:D)   <- as written in C26  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=4368000
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A26)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C26   <- as written in D26  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.358997732
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A26)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C26   <- as written in E26  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=197.3667326
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A26)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C26   <- as written in F26  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=16.01832495
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A26,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G26; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.318129154
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A26,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H26; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=316.5615181
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A26,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I26; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=65.5545
    J:L  =(G26-D26)/D26   <- as written in J26  (pattern 8 of 9 in this row)  fmt 0%
        values: J=-0.1138407693, K=0.6039254134, L=3.092469108
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A26, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M26  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[27] A="Tshuapa" | B="Equateur"
    C  =sumif('AMF Source Data'!C:C,A27,'AMF Source Data'!D:D)   <- as written in C27  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=2591171
    D  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A27)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!E$5:E$523))/C27   <- as written in D27  (pattern 2 of 9 in this row)  fmt 0%
        values: D=0.6358783979
    E  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A27)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!F$5:F$523))/C27   <- as written in E27  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=179.4866886
    F  =SUMPRODUCT(('AMF Source Data'!$C$5:$C$523=A27)*('AMF Source Data'!$D$5:$D$523), ('AMF Source Data'!G$5:G$523))/C27   <- as written in F27  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=27.62775936
    G  =(FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A27,'MAP Source Data'!E:E="Infection Prevalence"))/100   <- Google-only formula recovered from the export wrapper, as in G27; the stored result is all the export keeps  (pattern 5 of 9 in this row)  fmt 0%
        values: G=0.6073718522
    H  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A27,'MAP Source Data'!E:E="Incidence Rate")   <- Google-only formula recovered from the export wrapper, as in H27; the stored result is all the export keeps  (pattern 6 of 9 in this row)  fmt 0
        values: H=449.1885272
    I  =FILTER('MAP Source Data'!H:H, 'MAP Source Data'!C:C=A27,'MAP Source Data'!E:E="Mortality Rate")   <- Google-only formula recovered from the export wrapper, as in I27; the stored result is all the export keeps  (pattern 7 of 9 in this row)  fmt 0
        values: I=98.6699
    J:L  =(G27-D27)/D27   <- as written in J27  (pattern 8 of 9 in this row)  fmt 0%
        values: J=-0.04483018424, K=1.502628639, L=2.571404351
    M  =IF(INDEX('Least funded provinces'!N:N, MATCH(A27, 'Least funded provinces'!A:A, 0)) < 0.28, "Yes", "No")   <- as written in M27  (pattern 9 of 9 in this row)  fmt 0%
        values: M=No
[28] A="TOTALS" | M="-"
    C  =sum(C2:C27)   <- as written in C28  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=137994612
    D:F  ='AMF Source Data'!O17   <- as written in D28  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.3085019807, E=223.5678459, F=15.79003865
    G:I  =average.weighted(G2:G27,'Least funded provinces'!$C3:$C28)   <- Google-only formula recovered from the export wrapper, as in G28; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: G=0.3031668942, H=290.3687648, I=59.16721526
    J:L  =(G28-D28)/D28   <- as written in J28  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.01729352426, K=0.2987948406, L=2.747122889
```
