# Côte dIvoire

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Cote d'Ivore" | C="Denguele" | D="Savanes" | E="Valle Du Bandama" | F="Woroba" | G="Zanzan" | H="SMC-eligible areas"
[2] A="Population" [note] | B="-" | H="-"
    C:G  entered values: C=436015, D=2159434, E=1964929, F=1184813, G=1344865  fmt #,##0
[3] A="Proportion of region eligible for SMC" [note] | B="-" | H="-"
    C:G  entered values: C=1, D=1, E=0.65, F=0.75, G=0.55  fmt 0%
[4] A="Population in areas eligible for SMC" | B="-" | H="-"
    C:G  =C2*C3   <- as written in C4  fmt #,##0
        values: C=436015, D=2159434, E=1277203.85, F=888609.75, G=739675.75
[5] A="Weight assigned to each region" | B="-" | H="-"
    C:G  =C4/SUM($C4:$G4)   <- as written in C5  fmt 0%
        values: C=0.07926193174, D=0.3925573898, E=0.2321792699, F=0.1615378493, G=0.1344635593
[7] A="Malaria deaths per year, all-ages" [note]
    B:G  entered values: B=27762.93, C=312.3143726, D=1334.555763, E=1470.865586, F=1348.884839, G=1362.542873  fmt #,##0
    H  =SUM(C7:G7)   <- as written in H7  fmt #,##0
        values: H=5829.163434
[8] A="Malaria deaths per year, early neonatal" [note]
    B  entered values: B=0  fmt #,##0
    C:G  =$B8/$B$7*C$7   <- as written in C8  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0
    H  =SUM(C8:G8)   <- as written in H8  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=0
[9] A="Malaria deaths per year, late neonatal" [note]
    B  entered values: B=645.2  fmt #,##0
    C:G  =$B9/$B$7*C$7   <- as written in C9  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=7.258067978, D=31.01457153, E=34.18236029, F=31.34757384, G=31.66498139
    H  =SUM(C9:G9)   <- as written in H9  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=135.467555
[10] A="Malaria deaths per year, post neonatal" [note]
    B  =5638.9-sum(B8:B9)   <- as written in B10  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4993.7
    C:G  =$B10/$B$7*C$7   <- as written in C10  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=56.17578125, D=240.0456693, E=264.5636277, F=242.6230308, G=245.0796924
    H  =SUM(C10:G10)   <- as written in H10  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=1048.487801
[11] A="Malaria deaths per year, 1 to 4 years of age" [note]
    B  =13238.12-5638.9   <- as written in B11  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7599.22
    C:G  =$B11/$B$7*C$7   <- as written in C11  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=85.48613661, D=365.2922384, E=402.6027216, F=369.2143677, G=372.9528206
    H  =SUM(C11:G11)   <- as written in H11  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=1595.548285
[13] A="Malaria deaths per year, under 5 years of age"
    B:G  =sum(B8:B11)   <- as written in B13  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=13238.12, C=148.9199858, D=636.3524793, E=701.3487096, F=643.1849724, G=649.6974944
    H  =SUM(C13:G13)   <- as written in H13  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=2779.503641
[14] A="Malaria deaths per year, 5 years of age and older"
    B  =B7-sum(B8:B11)   <- as written in B14  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=14524.81
    C:G  =$B14/$B$7*C$7   <- as written in C14  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=163.3943868, D=698.2032837, E=769.5168764, F=705.6998666, G=712.8453786
    H  =SUM(C14:G14)   <- as written in H14  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=3049.659792
[16] A="Malaria mortality rate per 100,000 people per year" [note]
    B:G  entered values: B=102.9021471, C=87.94, D=65.3508, E=88.4775, F=128.0516, G=124.0199  fmt #,##0
    H  =SUMPRODUCT(C16:G16,C$5:G$5)   <- as written in H16  fmt #,##0
        values: H=90.52821234
[17] A="Estimated under-5 malaria mortality rate per 100,000 people per year" [note]
    B  entered values: B=304.02  fmt #,##0
    C:G  =$B17*(C16/$B$16)   <- as written in C17  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=259.8149752, D=193.0761483, E=261.402996, F=378.3229848, G=366.4114993
    H  =SUMPRODUCT(C17:G17,C$5:G$5)   <- as written in H17  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=267.4617381
[19] A="Malaria incidence rate, all ages, per 100,000 people per year" [note]
    B  =285.09887*100   <- as written in B19  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=28509.887
    C  =307.0542281*100   <- as written in C19  (pattern 2 of 7 in this row)  fmt #,##0
        values: C=30705.42281
    D  =235.4893842*100   <- as written in D19  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=23548.93842
    E  =252.0175453*100   <- as written in E19  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=25201.75453
    F  =371.6057088*100   <- as written in F19  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=37160.57088
    G  =362.9858125*100   <- as written in G19  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=36298.58125
    H  =SUMPRODUCT(C19:G19,C$5:G$5)   <- as written in H19  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=28413.08102
[20] A="Malaria incidence rate, under 5, per 100,000 people per year" [note]
    B  entered values: B=73308.84  fmt #,##0
    C:G  =($B20/$B19)*C19   <- as written in C20  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=78954.32654, D=60552.51495, E=64802.4803, F=95552.75842, G=93336.28313
    H  =SUMPRODUCT(C20:G20,C$5:G$5)   <- as written in H20  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=73059.91815
[21] A="Malaria incidence rate, 5-14, per 100,000 people per year" [note]
    B  entered values: B=30710.08  fmt #,##0
    C:G  =($B21/$B19)*C19   <- as written in C21  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=33075.05186, D=25366.28022, E=27146.64908, F=40028.36295, G=39099.85101
    H  =SUMPRODUCT(C21:G21,C$5:G$5)   <- as written in H21  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=30605.80322
```
